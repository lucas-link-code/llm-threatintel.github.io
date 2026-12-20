import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import datetime
from pathlib import Path
from unittest import mock


REPO_ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("collect", REPO_ROOT / "scripts" / "collect.py")
collect = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = collect
SPEC.loader.exec_module(collect)


class CollectIocNormalizationTests(unittest.TestCase):
    def setUp(self):
        collect._POLICY_CACHE = None

    def assertRejected(self, value, ioc_type):
        cleaned, cleaned_type, reason, note = collect.normalize_ioc_value(value, ioc_type)
        self.assertIsNone(cleaned)
        self.assertIsNone(cleaned_type)
        self.assertIsNotNone(reason)

    def assertAccepted(self, value, ioc_type, expected_value, expected_type=None, expected_note=None):
        cleaned, cleaned_type, reason, note = collect.normalize_ioc_value(value, ioc_type)
        self.assertIsNone(reason)
        self.assertEqual(cleaned, expected_value)
        self.assertEqual(cleaned_type, expected_type or ioc_type)
        if expected_note is not None:
            self.assertEqual(note, expected_note)

    def test_rejects_short_or_non_hex_hashes(self):
        self.assertRejected("438955bc", "hash")
        self.assertRejected("1e5110fa", "hash")
        self.assertRejected("IlzpWhlT3hHat", "hash")

    def test_keeps_full_sha1(self):
        sha1 = "28fbd81eff0debf4455c007d85615dcccc1d3d3a"
        self.assertAccepted(sha1, "hash", sha1, "sha1")

    def test_rejects_url_path_with_ip_host(self):
        self.assertRejected("http://109.238.87.4:46001/i126", "url_path")
        self.assertRejected("http://127.0.0.1:5173/_sw_rpc", "url_path")

    def test_accepts_domain_url_path(self):
        self.assertAccepted(
            "evil.example/payload",
            "url_path",
            "evil.example/payload",
        )

    def test_promotes_public_ip_from_rejected_url_path(self):
        finding = {
            "iocs": {
                "urls": ["http://109.238.87.4:46001/i126"],
                "ips": [],
            }
        }
        collect.sanitize_finding_iocs(finding)
        self.assertEqual(finding["iocs"]["urls"], [])
        self.assertEqual(finding["iocs"]["ips"], ["109.238.87.4"])

    def test_does_not_promote_loopback_url_path(self):
        finding = {
            "iocs": {
                "urls": ["http://127.0.0.1:5173/_sw_rpc"],
                "ips": [],
            }
        }
        collect.sanitize_finding_iocs(finding)
        self.assertEqual(finding["iocs"]["urls"], [])
        self.assertEqual(finding["iocs"]["ips"], [])

    def test_strips_hash_algorithm_prefix(self):
        digest = "1bbcb1443bc962e45f5aad53fe3d2c30600e0379715fb6c664cdd3ac126c339e"
        self.assertAccepted("sha256:" + digest, "hash", digest, "sha256")
        self.assertAccepted("SHA-256:" + digest, "hash", digest, "sha256")
        sha1 = "b69bc36fd4e23b23ea09f4ce63a92b07258f5044"
        self.assertAccepted("sha1:" + sha1, "hash", sha1, "sha1")
        md5 = "d41d8cd98f00b204e9800998ecf8427e"
        self.assertAccepted("md5:" + md5, "hash", md5, "md5")

    def test_prefixed_hash_is_not_added_when_bare_digest_exists(self):
        digest = "1bbcb1443bc962e45f5aad53fe3d2c30600e0379715fb6c664cdd3ac126c339e"
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = Path(tmp) / "data"
            data_dir.mkdir(parents=True)
            (data_dir / "iocs.json").write_text(
                json.dumps(
                    {
                        "last_updated": "2026-10-23",
                        "iocs": [
                            {
                                "value": digest,
                                "type": "hash",
                                "context": "Existing image index",
                                "first_seen": "2026-10-22",
                                "source": "LiteLLM",
                                "campaign": "litellm-release-pipeline-compromise-v1-107-0",
                                "status": "active",
                            }
                        ],
                    },
                    indent=2,
                )
            )
            finding = {
                "slug": "microsoft-litellm-follow-up",
                "title": "Microsoft follow up",
                "references": [{"source": "Microsoft Security Blog"}],
                "iocs": {"hashes": ["sha256:" + digest]},
            }
            with mock.patch.object(collect, "DATA_DIR", data_dir), mock.patch.object(
                collect, "save_json"
            ) as save_json_mock:
                collect.update_iocs(finding)
                self.assertFalse(save_json_mock.called)

    def test_rejects_cve_as_package(self):
        self.assertRejected("CVE-2026-30615 (Windsurf)", "package")

    def test_rejects_wildcard_url_path(self):
        self.assertRejected("chatgpt.com/s/*", "url_path")

    def test_rejects_prose_url_path_without_crashing(self):
        self.assertRejected(
            "PoC available at GitHub - researchers did not disclose specific malicious URLs",
            "url_path",
        )
        self.assertRejected(
            "[PoC available at GitHub - researchers did not disclose specific malicious URLs]",
            "url_path",
        )
        self.assertRejected("[not-an-ipv6]", "url_path")

    def test_rejects_malware_family_package(self):
        self.assertRejected("Odyssey Stealer", "package")

    def test_rejects_affected_product_package(self):
        self.assertRejected("FastAPI", "package")

    def test_rejects_aggregate_description(self):
        self.assertRejected("100+ malicious models", "package")

    def test_normalizes_npm_package_prefix(self):
        self.assertAccepted("npm:@scope/package@1.2.3", "package", "npm:@scope/package@1.2.3")

    def test_relocates_package_parenthetical_note(self):
        cleaned, typ, reason, note = collect.normalize_ioc_value(
            "@validate-sdk/v2 (payload, infostealer)", "package"
        )
        self.assertIsNone(reason)
        self.assertEqual(cleaned, "@validate-sdk/v2")
        self.assertEqual(note, "payload, infostealer")

    def test_rejects_version_range_package(self):
        self.assertRejected("litellm>=1.83.7", "package")

    def test_rejects_aggregate_namespace_package(self):
        self.assertRejected("29 additional packages in @redhat-cloud-services namespace", "package")

    def test_accepts_pypi_package(self):
        self.assertAccepted("pypi:package@1.2.3", "package", "pypi:package@1.2.3")

    def test_accepts_versioned_package(self):
        self.assertAccepted("litellm@1.82.7", "package", "litellm@1.82.7")

    def test_rejects_semantic_false_positive_packages(self):
        for value in ("ollama", "grok", "bankrbot", "grok-bankr-integration", "n8n", "LangFlow"):
            with self.subTest(value=value):
                self.assertRejected(value, "package")

    def test_rejects_reference_urls(self):
        values = [
            "https://thehackernews.com/2026/04/litellm-cve-2026-42208-sql-injection.html",
            "docs.litellm.ai/blog/security-update-march-2026",
            "github.com/adversa-ai/research/tree/main/artifacts/trustfall-mcp-settings-rce/poc",
            "https://openai.com/index/hugging-face-model-evaluation-security-incident/",
            "https://huggingface.co/blog/security-incident-july-2026",
            "https://www.stepsecurity.io/blog/mass-npm-supply-chain-attack-20-leo-platform-packages-compromised",
            "https://www.sonatype.com/blog/miasma-returns-leo-platform-compromise-in-npm",
            "https://novee.security/blog/cordyceps/",
        ]
        for value in values:
            with self.subTest(value=value):
                self.assertRejected(value, "url_path")

    def test_accepts_malicious_packages_and_hf_repo(self):
        self.assertAccepted("npm:@bankr/agent", "package", "npm:@bankr/agent")
        self.assertAccepted("pypi:xinference@2.6.0", "package", "pypi:xinference@2.6.0")
        self.assertAccepted("npm:namastex/automagik-genie", "package", "npm:namastex/automagik-genie")
        self.assertAccepted(
            "huggingface.co/Open-OSS/privacy-filter",
            "url_path",
            "huggingface.co/Open-OSS/privacy-filter",
        )
        self.assertAccepted(
            "malicious.example/blog/payload.js",
            "url_path",
            "malicious.example/blog/payload.js",
        )

    def test_rejects_bare_huggingface_domain(self):
        self.assertRejected("huggingface.co", "domain")
        self.assertRejected("https://huggingface.co/", "url_path")
        self.assertRejected("claude.ai", "domain")

    def test_rejects_bare_openrouter_domain(self):
        self.assertRejected("openrouter.com", "domain")
        self.assertRejected("openrouter.ai", "domain")
        self.assertRejected("https://openrouter.ai/", "url_path")
        self.assertRejected("openrouter.ai/api/v1/chat/completions", "url_path")
        self.assertAccepted(
            "openrouter.ai/user/attacker-controlled-id",
            "url_path",
            "openrouter.ai/user/attacker-controlled-id",
        )

    def test_rejects_openai_community_and_first_party_subdomains(self):
        self.assertRejected("community.openai.com", "domain")
        self.assertRejected("platform.openai.com", "domain")
        self.assertRejected("community.openai.com", "url_path")
        self.assertAccepted(
            "claude.ai/share/Xy7AbC9KqM",
            "url_path",
            "claude.ai/share/Xy7AbC9KqM",
        )

    def test_sanitize_finding_drops_bare_platform_before_markdown(self):
        finding = _minimal_finding(
            iocs={
                "domains": ["huggingface.co", "evil.example.com"],
                "urls": ["huggingface.co/Open-OSS/privacy-filter"],
                "packages": [],
            }
        )
        with mock.patch("builtins.print"):
            skipped = collect.sanitize_finding_iocs(finding)
        self.assertGreaterEqual(skipped, 1)
        self.assertEqual(finding["iocs"]["domains"], ["evil.example.com"])
        self.assertEqual(
            finding["iocs"]["urls"],
            ["huggingface.co/Open-OSS/privacy-filter"],
        )
        markdown = collect.generate_post_markdown(finding)
        self.assertNotRegex(markdown, r'(?m)^"?huggingface\.co"?$')
        self.assertIn("evil.example.com", markdown)
        self.assertIn("huggingface.co/Open-OSS/privacy-filter", markdown)

    def test_package_dict_renders_via_package_dict_to_value(self):
        finding = _minimal_finding(
            iocs={
                "packages": [
                    {
                        "name": "openclaw",
                        "registry": "npm",
                        "version": "2026.7.1-2",
                    }
                ]
            }
        )
        markdown = collect.generate_post_markdown(finding)
        self.assertIn("npm:openclaw@2026.7.1-2", markdown)
        self.assertNotIn("{'name':", markdown)

    def test_removes_ioc_url_that_duplicates_a_reference(self):
        finding = {
            "references": [
                {
                    "source": "Example",
                    "url": "https://www.security.example/advisories/incident/",
                }
            ],
            "iocs": {
                "urls": [
                    "security.example/advisories/incident",
                    "malicious.example/payload.exe",
                ]
            },
        }
        removed = collect.remove_reference_urls_from_finding_iocs(finding)
        self.assertEqual(removed, 1)
        self.assertEqual(finding["iocs"]["urls"], ["malicious.example/payload.exe"])

    def test_suppresses_packages_when_no_iocs_published(self):
        finding = {
            "slug": "intruder-example",
            "title": "Intruder example",
            "references": [{"source": "Intruder"}],
            "iocs": {
                "note": "No specific IOCs published due to responsible disclosure",
                "packages": ["ollama", "n8n"],
            },
        }
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = Path(tmp) / "data"
            data_dir.mkdir(parents=True)
            (data_dir / "iocs.json").write_text(
                json.dumps({"last_updated": "2026-06-09", "iocs": []}, indent=2) + "\n"
            )
            with mock.patch.object(collect, "DATA_DIR", data_dir), mock.patch.object(
                collect, "save_json"
            ) as save_json_mock:
                collect.update_iocs(finding)
                self.assertFalse(save_json_mock.called)

    def test_undefangs_domain(self):
        self.assertAccepted("openew[.]app", "domain", "openew.app")

    def test_duplicate_not_readded(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data_dir = root / "data"
            data_dir.mkdir(parents=True)
            iocs_path = data_dir / "iocs.json"
            iocs_path.write_text(
                json.dumps(
                    {
                        "last_updated": "2026-06-09",
                        "iocs": [
                            {
                                "value": "evil.example.com",
                                "type": "domain",
                                "context": "Existing",
                                "first_seen": "2026-06-01",
                                "source": "Example",
                                "campaign": "existing",
                                "status": "active",
                            }
                        ],
                    },
                    indent=2,
                )
                + "\n"
            )

            finding = {
                "slug": "example-campaign",
                "title": "Example finding",
                "references": [{"source": "Example Source"}],
                "iocs": {"domains": ["evil.example.com"]},
            }

            with mock.patch.object(collect, "DATA_DIR", data_dir), mock.patch.object(
                collect, "save_json"
            ) as save_json_mock:
                collect.update_iocs(finding)
                self.assertFalse(save_json_mock.called)

    def test_normalized_url_duplicate_not_readded(self):
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = Path(tmp) / "data"
            data_dir.mkdir(parents=True)
            (data_dir / "iocs.json").write_text(
                json.dumps(
                    {
                        "last_updated": "2026-06-09",
                        "iocs": [
                            {
                                "value": "huggingface.co/Open-OSS/privacy-filter",
                                "type": "url_path",
                                "context": "Existing",
                                "first_seen": "2026-05-07",
                                "source": "HiddenLayer",
                                "campaign": "existing",
                                "status": "removed",
                            }
                        ],
                    },
                    indent=2,
                )
                + "\n"
            )
            finding = {
                "slug": "duplicate-campaign",
                "title": "Duplicate finding",
                "references": [{"source": "Example Source"}],
                "iocs": {
                    "urls": [
                        "https://www.huggingface.co/Open-OSS/privacy-filter/"
                    ]
                },
            }
            with mock.patch.object(collect, "DATA_DIR", data_dir), mock.patch.object(
                collect, "save_json"
            ) as save_json_mock:
                collect.update_iocs(finding)
                self.assertFalse(save_json_mock.called)

    def test_exact_value_duplicate_with_conflicting_type_not_readded(self):
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = Path(tmp) / "data"
            data_dir.mkdir(parents=True)
            (data_dir / "iocs.json").write_text(
                json.dumps(
                    {
                        "last_updated": "2026-06-09",
                        "iocs": [
                            {
                                "value": "evil.example/path",
                                "type": "url_path",
                                "context": "Existing",
                                "first_seen": "2026-06-01",
                                "source": "Example",
                                "campaign": "existing",
                                "status": "active",
                            }
                        ],
                    },
                    indent=2,
                )
                + "\n"
            )
            finding = {
                "slug": "conflicting-type",
                "title": "Conflicting type",
                "references": [{"source": "Example Source"}],
                "iocs": {"packages": ["evil.example/path"]},
            }
            with mock.patch.object(collect, "DATA_DIR", data_dir), mock.patch.object(
                collect, "save_json"
            ) as save_json_mock:
                collect.update_iocs(finding)
                self.assertFalse(save_json_mock.called)

    def test_update_iocs_rejects_reference_url_overlap_defense_in_depth(self):
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = Path(tmp) / "data"
            data_dir.mkdir(parents=True)
            (data_dir / "iocs.json").write_text(
                json.dumps({"last_updated": "2026-06-09", "iocs": []}, indent=2)
                + "\n"
            )
            finding = {
                "slug": "reference-overlap",
                "title": "Reference overlap",
                "references": [
                    {
                        "source": "Example Source",
                        "url": "https://www.security.example/advisories/incident/",
                    }
                ],
                "iocs": {"urls": ["security.example/advisories/incident"]},
            }
            with mock.patch.object(collect, "DATA_DIR", data_dir), mock.patch.object(
                collect, "save_json"
            ) as save_json_mock:
                collect.update_iocs(finding)
                self.assertFalse(save_json_mock.called)

    def test_rejection_logs_reason(self):
        with mock.patch("builtins.print") as print_mock:
            cleaned, cleaned_type, reason, note = collect.normalize_ioc_value(
                "CVE-2026-30615 (Windsurf)", "package"
            )
            self.assertIsNone(cleaned)
            self.assertEqual(reason, "CVE ID is not an IOC value")

            finding = {
                "slug": "example-campaign",
                "title": "Example finding",
                "references": [{"source": "Example Source"}],
                "iocs": {"domains": ["CVE-2026-30615 (Windsurf)"]},
            }

            with tempfile.TemporaryDirectory() as tmp:
                data_dir = Path(tmp) / "data"
                data_dir.mkdir(parents=True)
                (data_dir / "iocs.json").write_text(
                    json.dumps({"last_updated": "2026-06-09", "iocs": []}, indent=2) + "\n"
                )
                with mock.patch.object(collect, "DATA_DIR", data_dir), mock.patch.object(
                    collect, "save_json"
                ):
                    collect.update_iocs(finding)

            printed = " ".join(str(call.args[0]) for call in print_mock.call_args_list)
            self.assertIn("Skipped malformed IOC", printed)
            self.assertIn("reason: CVE ID is not an IOC value", printed)


class CollectJsonExtractionTests(unittest.TestCase):
    def test_parses_jul11_prose_plus_fenced_json(self):
        payload = {
            "status": "new_intel",
            "collection_date": "2026-07-11",
            "search_summary": "Three findings",
            "findings": [{"title": "Example", "slug": "example"}],
        }
        text = (
            "I'll search for new GenAI and LLM security threats published in the last 14 days.\n"
            "Based on my comprehensive search I have identified three high-severity findings.\n\n"
            "```json\n"
            f"{json.dumps(payload, indent=2)}\n"
            "```\n"
        )
        result, path = collect.extract_collection_json(text, log=False)
        self.assertIsNotNone(result)
        self.assertEqual(path, "fenced")
        self.assertEqual(result["status"], "new_intel")
        self.assertEqual(result["findings"][0]["slug"], "example")

    def test_recovers_mixed_json_without_fence(self):
        payload = {
            "status": "no_new_intel",
            "collection_date": "2026-07-12",
            "search_summary": "Quiet day",
            "findings": [],
        }
        text = (
            "Continuing searches across remaining queries.\n"
            f"{json.dumps(payload)}\n"
            "End of notes."
        )
        result, path = collect.extract_collection_json(text, log=False)
        self.assertIsNotNone(result)
        self.assertEqual(path, "raw_decode")
        self.assertEqual(result["status"], "no_new_intel")

    def test_rejects_object_without_status(self):
        text = '{"findings": [], "search_summary": "missing status"}'
        result, path = collect.extract_collection_json(text, log=False)
        self.assertIsNone(result)
        self.assertIsNone(path)

    def test_rejects_prose_curly_blob_without_status(self):
        text = 'Notes about config {"foo": 1, "bar": 2} then more prose.'
        result, path = collect.extract_collection_json(text, log=False)
        self.assertIsNone(result)
        self.assertIsNone(path)

    def test_strips_citation_markers_before_parse(self):
        # Unescaped cite attributes break JSON until markers are stripped.
        text = (
            "Prefix\n"
            '{"status": "no_new_intel", '
            '"collection_date": "2026-07-12", '
            '"search_summary": "Source <cite index="1-2">Vendor</cite> confirmed quiet day.", '
            '"findings": []}'
        )
        result, path = collect.extract_collection_json(text, log=False)
        self.assertIsNotNone(result)
        self.assertIn(path, {"raw_decode", "direct"})
        self.assertEqual(result["status"], "no_new_intel")
        self.assertNotIn("<cite", result["search_summary"])
        self.assertIn("Vendor", result["search_summary"])

    def test_direct_clean_json(self):
        payload = {
            "status": "no_new_intel",
            "collection_date": "2026-07-08",
            "search_summary": "clean",
            "findings": [],
        }
        result, path = collect.extract_collection_json(json.dumps(payload), log=False)
        self.assertEqual(path, "direct")
        self.assertEqual(result["status"], "no_new_intel")


AUG19_DUPLICATE_SENTENCE = (
    "It has become a core component of how they discover vulnerabilities, "
    "build malware and move through compromised networks."
)

AUG19_DUPLICATE_PROSE = (
    "Generative AI is no longer an experimental tool for nation-state hackers. "
    f"{AUG19_DUPLICATE_SENTENCE} "
    f"{AUG19_DUPLICATE_SENTENCE} "
    "One AI agent independently ran its own reconnaissance and lateral movement "
    "inside a target network."
)


def _minimal_finding(**overrides):
    finding = {
        "title": "Example campaign",
        "tags": ["supply-chain"],
        "executive_summary": (
            "Operators pushed a malicious package. Defenders should pin versions."
        ),
        "detailed_findings": (
            "According to Example Source, the package stole credentials from developer hosts."
        ),
        "campaign_summary": {
            "campaign_name": "Example",
            "attribution": "Unknown",
            "attribution_confidence": "none",
            "target": "developers",
            "vector": "npm",
            "status": "active",
            "first_observed": "2026-08-01",
        },
        "iocs": {},
        "mitre_attack": [],
        "detection_recommendations": "Watch npm install of the named package.",
        "references": [
            {
                "source": "Example",
                "title": "Report",
                "url": "https://example.com/report",
                "date": "2026-08-01",
            }
        ],
    }
    finding.update(overrides)
    return finding


class CollectProseCollapseTests(unittest.TestCase):
    def test_collapses_aug19_exact_duplicate_sentence(self):
        cleaned, count = collect.collapse_consecutive_duplicate_sentences(
            AUG19_DUPLICATE_PROSE
        )
        self.assertEqual(count, 1)
        self.assertEqual(cleaned.count(AUG19_DUPLICATE_SENTENCE), 1)
        self.assertIn("Generative AI is no longer an experimental tool", cleaned)
        self.assertIn("One AI agent independently ran", cleaned)

    def test_leaves_abbreviations_and_versions_unchanged(self):
        samples = [
            "U.S. officials confirmed the campaign details in a briefing yesterday.",
            "Dr. Smith reported the finding to defenders yesterday evening.",
            "The package 1.2.3 was used in the dropper payload against developers.",
        ]
        for sample in samples:
            cleaned, count = collect.collapse_consecutive_duplicate_sentences(sample)
            self.assertEqual(count, 0)
            self.assertEqual(cleaned, sample)

    def test_leaves_near_paraphrase_consecutive_sentences(self):
        text = (
            "It has become a core component of how they discover vulnerabilities, "
            "build malware and move through compromised networks. "
            "It has become a central part of how they discover vulnerabilities, "
            "build malware and move through compromised networks."
        )
        cleaned, count = collect.collapse_consecutive_duplicate_sentences(text)
        self.assertEqual(count, 0)
        self.assertEqual(cleaned, text)

    def test_passthrough_empty_missing_and_non_string(self):
        self.assertEqual(collect.collapse_consecutive_duplicate_sentences(""), ("", 0))
        self.assertEqual(collect.collapse_consecutive_duplicate_sentences(None), (None, 0))
        self.assertEqual(collect.collapse_consecutive_duplicate_sentences(12), (12, 0))

        finding = {"title": "Keep me", "slug": "keep-me"}
        result = collect.collapse_duplicate_sentences_in_finding(finding)
        self.assertEqual(result["title"], "Keep me")
        self.assertEqual(result["slug"], "keep-me")

        finding = {"executive_summary": 7, "title": "Keep"}
        result = collect.collapse_duplicate_sentences_in_finding(finding)
        self.assertEqual(result["executive_summary"], 7)

        self.assertEqual(collect.collapse_duplicate_sentences_in_finding("x"), "x")

    def test_finding_collapse_only_touches_prose_fields(self):
        finding = {
            "title": f"{AUG19_DUPLICATE_SENTENCE} {AUG19_DUPLICATE_SENTENCE}",
            "executive_summary": AUG19_DUPLICATE_PROSE,
            "detailed_findings": AUG19_DUPLICATE_PROSE,
            "detection_recommendations": AUG19_DUPLICATE_PROSE,
        }
        with mock.patch("builtins.print") as print_mock:
            result = collect.collapse_duplicate_sentences_in_finding(finding)
        self.assertEqual(result["executive_summary"].count(AUG19_DUPLICATE_SENTENCE), 1)
        self.assertEqual(result["detailed_findings"].count(AUG19_DUPLICATE_SENTENCE), 1)
        self.assertEqual(
            result["detection_recommendations"].count(AUG19_DUPLICATE_SENTENCE), 1
        )
        self.assertEqual(result["title"].count(AUG19_DUPLICATE_SENTENCE), 2)
        printed = " ".join(str(call.args[0]) for call in print_mock.call_args_list)
        self.assertIn("Collapsed 3 consecutive duplicate sentence(s)", printed)


class CollectPostMarkdownTests(unittest.TestCase):
    def test_layout_lock_for_core_sections(self):
        markdown = collect.generate_post_markdown(_minimal_finding())
        self.assertIn("## Executive Summary", markdown)
        self.assertIn("## Detailed Findings", markdown)
        self.assertIn("| Attribution | Unknown (confidence: none) |", markdown)
        self.assertIn("_No domain IOCs published by source_", markdown)
        self.assertIn("_No URL IOCs published by source_", markdown)
        self.assertNotIn("## MITRE ATT&CK Mapping", markdown)
        self.assertIn(f"**Date:** {collect.TODAY}", markdown)

    def test_mitre_table_capped_at_two_rows(self):
        markdown = collect.generate_post_markdown(
            _minimal_finding(
                mitre_attack=[
                    {"technique": "Supply Chain Compromise", "id": "T1195.001", "context": "npm"},
                    {"technique": "Command and Scripting Interpreter", "id": "T1059.006", "context": "python"},
                    {"technique": "Ingress Tool Transfer", "id": "T1105", "context": "payload"},
                ]
            )
        )
        self.assertIn("## MITRE ATT&CK Mapping", markdown)
        self.assertIn("T1195.001", markdown)
        self.assertIn("T1059.006", markdown)
        self.assertNotIn("T1105", markdown)

    def test_empty_mitre_omits_section(self):
        markdown = collect.generate_post_markdown(_minimal_finding(mitre_attack=[]))
        self.assertNotIn("## MITRE ATT&CK Mapping", markdown)

    def test_object_campaign_summary_keeps_the_table(self):
        markdown = collect.generate_post_markdown(_minimal_finding())
        self.assertIn("| Campaign / Malware | Example |", markdown)
        self.assertIn("| First Observed | 2026-08-01 |", markdown)


class FindingShapeTests(unittest.TestCase):
    def test_bex_shaped_finding_writes_without_inventing_iocs(self):
        finding = _minimal_finding(
            title="Bex Supply Chain Attack",
            slug="bex",
            campaign_summary=(
                "Socket reported a seven commit intrusion into the public bex-co/bex repository."
            ),
            detailed_findings="According to Socket, the public Actions logs carried the stolen credentials.",
            detection_recommendations=[
                "Review public GitHub Actions logs for lines prefixed EXFILB64::.",
                "Rotate cloud and Kubernetes credentials exposed to those runners.",
            ],
            actors=[
                "Unattributed operator using the bex-co/bex maintainer Git identity",
            ],
            mitre_attack=[
                {
                    "technique": "T1195.002",
                    "name": "Supply Chain Compromise: Software Supply Chain",
                }
            ],
            iocs={
                "domains": [],
                "urls": [],
                "ips": [],
                "hashes": [],
                "package_identifiers": ["bex-co/bex"],
                "commits": ["1e5110fa"],
                "files": ["scripts/lib/public_log.py"],
                "markers": ["EXFILB64::"],
                "package_url": None,
            },
            references=[
                {
                    "title": "Bex Supply Chain Attack",
                    "url": "https://socket.dev/blog/bex-compromise",
                    "publisher": "Socket",
                    "published": "2026-12-15",
                }
            ],
        )
        finding = collect.normalize_finding_shape(finding)
        self.assertEqual(
            finding["actors"][0]["name"],
            "Unattributed operator using the bex-co/bex maintainer Git identity",
        )
        self.assertIn("Review public GitHub Actions logs", finding["detection_recommendations"])
        self.assertIn("Rotate cloud and Kubernetes credentials", finding["detection_recommendations"])
        markdown = collect.generate_post_markdown(finding)
        self.assertIn("## Campaign Summary", markdown)
        self.assertIn(
            "Socket reported a seven commit intrusion into the public bex-co/bex repository.",
            markdown,
        )
        self.assertNotIn("| Campaign / Malware |", markdown)
        self.assertIn("Review public GitHub Actions logs", markdown)
        self.assertIn("[Socket] Bex Supply Chain Attack (2026-12-15)", markdown)
        ioc_section = markdown.split("## IOCs", 1)[1].split("## Detection", 1)[0]
        self.assertNotIn("bex-co/bex", ioc_section)
        self.assertNotIn("1e5110fa", ioc_section)

    def test_swapped_mitre_keys_become_id_and_title(self):
        finding = collect.normalize_finding_shape(
            _minimal_finding(
                mitre_attack=[
                    {
                        "technique": "T1195.002",
                        "name": "Supply Chain Compromise: Software Supply Chain",
                    }
                ]
            )
        )
        row = finding["mitre_attack"][0]
        self.assertEqual(row["id"], "T1195.002")
        self.assertEqual(row["technique"], "Supply Chain Compromise: Software Supply Chain")
        markdown = collect.generate_post_markdown(finding)
        self.assertIn(
            "| Supply Chain Compromise: Software Supply Chain | T1195.002 |",
            markdown,
        )

    def test_publisher_prompt_includes_the_finding_schema(self):
        prompt = collect.build_publisher_proof_prompt()
        self.assertIn("campaign_name", prompt)
        self.assertIn('"id": "T1234.001"', prompt)
        self.assertIn('"packages": []', prompt)
        self.assertIn('"source": "Publisher"', prompt)


class CollectPromptTests(unittest.TestCase):
    def test_prompt_uses_window_and_publisher_queries(self):
        from datetime import datetime, timedelta

        prompt = collect.build_prompt()
        end = datetime.strptime(collect.TODAY, "%Y-%m-%d")
        start = (end - timedelta(days=collect.INTEL_LOOKBACK_DAYS)).strftime("%Y-%m-%d")
        self.assertEqual(collect.MODEL, "deepseek/deepseek-v4.1-flash-1214")
        self.assertIn(start, prompt)
        self.assertIn(collect.TODAY, prompt)
        self.assertIn("site:socket.dev", prompt)
        self.assertIn("site:blog.talosintelligence.com", prompt)
        self.assertIn("only local inventory", prompt)
        self.assertIn("Max 3", prompt)
        self.assertNotIn("posts/ directory", prompt)
        self.assertNotIn("existing posts/", prompt)

    def test_writing_rules_are_in_both_prompts(self):
        self.assertIn("Name every framework", collect.WRITING_RULES)
        self.assertIn(collect.WRITING_RULES, collect.build_prompt())
        self.assertIn(collect.WRITING_RULES, collect.build_publisher_proof_prompt())
        self.assertNotIn("Concise paragraphs", collect.build_prompt())
        self.assertNotIn("No filler", collect.build_prompt())


def _domains(count):
    return [f"ioc-{index:02d}.example.net" for index in range(1, count + 1)]


class IocFeedCapTests(unittest.TestCase):
    def test_twenty_indicators_stay_in_the_report_and_the_feed(self):
        domains = _domains(20)
        finding = _minimal_finding(
            slug="small-set",
            iocs={"domains": list(domains)},
            detailed_findings="According to Example, ioc-01.example.net was contacted.",
        )
        collect.sanitize_finding_iocs(finding)
        collect.apply_ioc_feed_cap(finding)
        self.assertEqual(collect.ioc_values_for_feed(finding), domains)
        self.assertFalse(finding["iocs"].get("feed_omitted"))
        markdown = collect.generate_post_markdown(finding)
        self.assertIn("ioc-01.example.net", markdown)
        self.assertIn("ioc-20.example.net", markdown)
        self.assertIn("ioc-01.example.net", finding["detailed_findings"])

    def test_duplicate_values_count_once(self):
        domains = _domains(20) + ["ioc-01.example.net"]
        finding = _minimal_finding(slug="dupes", iocs={"domains": domains})
        collect.apply_ioc_feed_cap(finding)
        self.assertEqual(len(collect.ioc_values_for_feed(finding)), 20)
        self.assertFalse(finding["iocs"].get("feed_omitted"))

    def test_more_than_twenty_indicators_link_out_instead_of_the_feed(self):
        domains = _domains(21)
        package = "https://collector.example.net/iocs.csv"
        finding = _minimal_finding(
            slug="large-set",
            iocs={"domains": list(domains), "package_url": package},
            detailed_findings=(
                "According to Example, the dump included ioc-21.example.net "
                "and ioc-01.example.net."
            ),
            detection_recommendations="Block ioc-21.example.net at the proxy.",
        )
        collect.sanitize_finding_iocs(finding)
        collect.apply_ioc_feed_cap(finding)
        self.assertEqual(collect.ioc_values_for_feed(finding), [])
        self.assertTrue(finding["iocs"].get("feed_omitted"))
        self.assertEqual(finding["iocs"]["published_count"], 21)
        self.assertNotIn("ioc-21.example.net", finding["detailed_findings"])
        self.assertNotIn("ioc-21.example.net", finding["detection_recommendations"])
        self.assertIn("According to Example", finding["detailed_findings"])
        markdown = collect.generate_post_markdown(finding)
        ioc_section = markdown.split("## IOCs", 1)[1].split("## Detection", 1)[0]
        fences = re.findall(r"```[\s\S]*?```", ioc_section)
        self.assertIn("21 unique indicators", ioc_section)
        self.assertIn(f"[indicator package]({package})", ioc_section)
        self.assertNotIn(package, "\n".join(fences))
        self.assertNotIn("ioc-21.example.net", markdown)
        self.assertNotIn("ioc-01.example.net", markdown)


class SourceRewriteTests(unittest.TestCase):
    def test_bad_rewrite_json_keeps_the_search_draft(self):
        finding = _minimal_finding(slug="example", detailed_findings="Draft text stays.")

        def fetch(_url):
            return "<p>" + ("Cairn was named in the report. " * 30) + "</p>"

        def complete(_prompt):
            return "not json", "stop"

        result = collect.rewrite_findings_from_sources(
            "key",
            [finding],
            fetch=fetch,
            complete=complete,
        )
        self.assertEqual(result[0]["detailed_findings"], "Draft text stays.")
        self.assertEqual(result[0]["title"], "Example campaign")

    def test_rewrite_fills_names_and_keeps_identity_fields(self):
        finding = _minimal_finding(slug="example", detailed_findings="Draft.")
        payload = {
            "status": "new_intel",
            "findings": [
                {
                    "slug": "example",
                    "title": "Should not replace the draft title",
                    "detailed_findings": "According to Example, Cairn and HexStrike were used.",
                    "iocs": {
                        "ips": ["203.0.113.10"],
                        "package_url": "https://collector.example.net/iocs.csv",
                    },
                }
            ],
        }

        def fetch(_url):
            return "<article>" + ("Cairn and HexStrike were used. " * 20) + "</article>"

        def complete(prompt):
            self.assertIn("Cairn and HexStrike", prompt)
            self.assertIn(collect.WRITING_RULES, prompt)
            return json.dumps(payload), "stop"

        result = collect.rewrite_findings_from_sources(
            "key",
            [finding],
            fetch=fetch,
            complete=complete,
        )
        self.assertEqual(
            result[0]["detailed_findings"],
            "According to Example, Cairn and HexStrike were used.",
        )
        self.assertEqual(result[0]["title"], "Example campaign")
        self.assertEqual(result[0]["slug"], "example")
        self.assertEqual(result[0]["references"][0]["url"], "https://example.com/report")
        self.assertEqual(result[0]["iocs"]["ips"], ["203.0.113.10"])


class PublisherProofGateTests(unittest.TestCase):
    def test_accepts_covered_in_window_url(self):
        today = datetime(2026, 9, 29).date()
        url = "https://thehackernews.com/2026/09/mcp-sdk-oauth.html"
        decision = collect.evaluate_publisher_checks(
            [{"url": url, "published": "2026-09-28"}],
            today=today,
            corpus=f"already posted {url}",
            fetch=lambda _url: "Published September 28, 2026",
        )
        self.assertTrue(decision["accept"])
        self.assertEqual(decision["uncovered"], [])
        self.assertIn(url, decision["verified"])

    def test_rejects_out_of_window_date(self):
        today = datetime(2026, 9, 29).date()

        def fetch(_url):
            raise AssertionError("out of window URL must not be fetched")

        decision = collect.evaluate_publisher_checks(
            [{"url": "https://socket.dev/blog/old-report", "published": "2026-01-02"}],
            today=today,
            corpus="",
            fetch=fetch,
        )
        self.assertFalse(decision["accept"])
        self.assertEqual(decision["uncovered"], [])

    def test_rejects_non_allowlist_host(self):
        today = datetime(2026, 9, 29).date()

        def fetch(_url):
            raise AssertionError("non allowlist URL must not be fetched")

        decision = collect.evaluate_publisher_checks(
            [{"url": "https://example.com/2026/09/story", "published": "2026-09-28"}],
            today=today,
            corpus="",
            fetch=fetch,
        )
        self.assertFalse(decision["accept"])
        self.assertEqual(decision["uncovered"], [])

    def test_rejects_no_new_intel_when_uncovered_url_verifies(self):
        today = datetime(2026, 9, 29).date()
        url = "https://www.bleepingcomputer.com/news/security/mcp-sdk-oauth/"
        decision = collect.evaluate_publisher_checks(
            [{"url": url, "published": "2026-09-28", "already_covered": True}],
            today=today,
            corpus="no matching article",
            fetch=lambda _url: "Updated 2026-09-28",
        )
        self.assertFalse(decision["accept"])
        self.assertIn(url, decision["uncovered"])

    def test_microsoft_url_must_be_security_blog(self):
        self.assertFalse(collect.url_on_publisher_allowlist("https://microsoft.com/en-us/security"))
        self.assertTrue(
            collect.url_on_publisher_allowlist(
                "https://www.microsoft.com/en-us/security/blog/2026/09/28/mcp-oauth"
            )
        )


BC_URL = "https://www.bleepingcomputer.com/news/security/new-closedquorum-windows-malware-uses-ai-for-attack-decisions/"
CQ_ID = "2026-09-27-closedquorum-llm-panel-c2"
MT_ID = "2026-09-27-memtensor-sckit-npm-pypi"


def story_catalog():
    return {
        "posts": {
            CQ_ID: {
                "date": datetime(2026, 9, 27).date(),
                "headline": {"closedquorum", "windows", "panel", "implant"},
            },
            MT_ID: {
                "date": datetime(2026, 9, 27).date(),
                "headline": {"memtensor", "sckit", "pypi"},
            },
            "2026-09-01-old-closedquorum-story": {
                "date": datetime(2026, 9, 1).date(),
                "headline": {"closedquorum"},
            },
        },
        "df": collect.Counter({"closedquorum": 1, "memtensor": 1, "windows": 56, "malware": 291, "implant": 17}),
    }


class StoryLevelGateTests(unittest.TestCase):
    today = datetime(2026, 9, 30).date()
    page = "Published September 22, 2026. ClosedQuorum uses several models."

    def evaluate(self, check, fetch=None, catalog="default"):
        if catalog == "default":
            catalog = story_catalog()
        base = {"url": BC_URL, "published": "2026-09-22", "title": "New ClosedQuorum Windows malware uses AI"}
        base.update(check)
        return collect.evaluate_publisher_checks(
            [base],
            today=self.today,
            corpus="no matching article",
            fetch=fetch or (lambda _url: self.page),
            catalog=catalog,
        )

    def test_accepts_named_post_with_rare_headline_word(self):
        decision = self.evaluate({"covered_by": CQ_ID})
        self.assertTrue(decision["accept"])
        self.assertEqual(decision["story_matches"], [{"url": BC_URL, "post": CQ_ID, "token": "closedquorum"}])

    def test_accepts_md_filename_and_list_forms(self):
        self.assertTrue(self.evaluate({"covered_by": CQ_ID + ".md"})["accept"])
        self.assertTrue(self.evaluate({"covered_by": "posts/" + CQ_ID + ".md"})["accept"])
        self.assertTrue(self.evaluate({"covered_by": [MT_ID, CQ_ID]})["accept"])

    def test_rejects_missing_covered_by(self):
        for value in (None, "", [], 5, {"id": CQ_ID}):
            decision = self.evaluate({"covered_by": value})
            self.assertFalse(decision["accept"])
            self.assertIn(BC_URL, decision["uncovered"])
        decision = self.evaluate({})
        self.assertFalse(decision["accept"])
        self.assertIn("missing", decision["notes"][BC_URL])

    def test_rejects_unknown_post_id(self):
        decision = self.evaluate({"covered_by": "2026-09-27-does-not-exist"})
        self.assertFalse(decision["accept"])
        self.assertIn("known post", decision["notes"][BC_URL])

    def test_rejects_wrong_post(self):
        decision = self.evaluate({"covered_by": MT_ID})
        self.assertFalse(decision["accept"])
        self.assertIn(BC_URL, decision["uncovered"])

    def test_rejects_generic_shared_words(self):
        catalog = story_catalog()
        catalog["posts"][CQ_ID]["headline"] = {"windows", "malware", "implant"}
        decision = self.evaluate(
            {
                "url": "https://www.bleepingcomputer.com/news/security/new-windows-malware-implant/",
                "title": "New Windows malware implant",
                "covered_by": CQ_ID,
            },
            catalog=catalog,
        )
        self.assertFalse(decision["accept"])

    def test_accepts_dotted_filename_when_shared_headline_words_are_common(self):
        catalog = story_catalog()
        pid = "2026-10-26-agentsmd-downloads-folder-hijacks"
        catalog["posts"][pid] = {
            "date": datetime(2026, 9, 27).date(),
            "headline": {"agentsmd", "downloads", "folder", "coding", "rogue"},
        }
        catalog["df"].update({"agentsmd": 1, "downloads": 69, "folder": 15, "coding": 76, "rogue": 10})
        page = "Published September 22, 2026. A malicious AGENTS.md file in the Downloads folder tricked a rogue agent."
        decision = collect.evaluate_publisher_checks(
            [{
                "url": "https://thehackernews.com/2026/10/malicious-file-in-downloads-folder.html",
                "published": "2026-09-22",
                "title": "Malicious File in Downloads Folder Tries to Trick AI Coding Agent",
                "covered_by": pid,
            }],
            today=self.today,
            corpus="",
            fetch=lambda _url: page,
            catalog=catalog,
        )
        self.assertTrue(decision["accept"])
        self.assertEqual(decision["story_matches"], [{"url": "https://thehackernews.com/2026/10/malicious-file-in-downloads-folder.html", "post": pid, "token": "agentsmd"}])

    def test_rejects_common_overlap_without_dotted_filename(self):
        catalog = story_catalog()
        pid = "2026-10-26-agentsmd-downloads-folder-hijacks"
        catalog["posts"][pid] = {
            "date": datetime(2026, 9, 27).date(),
            "headline": {"agentsmd", "downloads", "folder", "coding"},
        }
        catalog["df"].update({"agentsmd": 1, "downloads": 69, "folder": 15, "coding": 76})
        decision = collect.evaluate_publisher_checks(
            [{
                "url": "https://thehackernews.com/2026/10/malicious-file-in-downloads-folder.html",
                "published": "2026-09-22",
                "title": "Malicious File in Downloads Folder Tries to Trick AI Coding Agent",
                "covered_by": pid,
            }],
            today=self.today,
            corpus="",
            fetch=lambda _url: "Published September 22, 2026. A malicious PDF in the Downloads folder.",
            catalog=catalog,
        )
        self.assertFalse(decision["accept"])
        self.assertIn("rare headline", decision["notes"][decision["uncovered"][0]])

    def test_rejects_literal_rare_word_missing_from_publisher_title(self):
        decision = self.evaluate(
            {
                "title": "New Windows malware in the enterprise",
                "url": "https://www.bleepingcomputer.com/news/security/new-windows-malware-enterprise/",
                "covered_by": CQ_ID,
            },
            fetch=lambda _url: "Published September 22, 2026. ClosedQuorum uses several models on Windows.",
        )
        self.assertFalse(decision["accept"])

    def test_rejects_word_missing_from_page(self):
        decision = self.evaluate(
            {"covered_by": CQ_ID}, fetch=lambda _url: "Published September 22, 2026. Unrelated text."
        )
        self.assertFalse(decision["accept"])

    def test_rejects_post_outside_recency_limit(self):
        decision = self.evaluate({"covered_by": "2026-09-01-old-closedquorum-story"})
        self.assertFalse(decision["accept"])
        self.assertIn("recency", decision["notes"][BC_URL])

    def test_rejects_post_dated_after_today(self):
        catalog = story_catalog()
        catalog["posts"][CQ_ID]["date"] = datetime(2026, 10, 5).date()
        decision = self.evaluate({"covered_by": CQ_ID}, catalog=catalog)
        self.assertFalse(decision["accept"])

    def test_without_catalog_behaviour_is_unchanged(self):
        decision = self.evaluate({"covered_by": CQ_ID}, catalog=None)
        self.assertFalse(decision["accept"])
        self.assertEqual(decision["story_matches"], [])

    def test_cited_url_needs_no_covered_by(self):
        decision = collect.evaluate_publisher_checks(
            [{"url": BC_URL, "published": "2026-09-22"}],
            today=self.today,
            corpus="see " + BC_URL,
            fetch=lambda _url: self.page,
            catalog=story_catalog(),
        )
        self.assertTrue(decision["accept"])
        self.assertEqual(decision["story_matches"], [])

    def test_one_unproven_url_still_fails_the_run(self):
        checks = [
            {"url": BC_URL, "published": "2026-09-22", "title": "ClosedQuorum", "covered_by": CQ_ID},
            {"url": "https://socket.dev/blog/brand-new-story", "published": "2026-09-25"},
        ]
        decision = collect.evaluate_publisher_checks(
            checks,
            today=self.today,
            corpus="",
            fetch=lambda _url: "September 22, 2026 September 25, 2026 closedquorum",
            catalog=story_catalog(),
        )
        self.assertFalse(decision["accept"])
        self.assertEqual(decision["uncovered"], ["https://socket.dev/blog/brand-new-story"])
        self.assertEqual(len(decision["story_matches"]), 1)


class StoryCatalogAndPromptTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        (root / "data").mkdir()
        (root / "posts").mkdir()
        index = {
            "posts": [
                {"id": "2026-09-27-closedquorum-panel", "date": "2026-09-27", "title": "CLOSEDQUORUM panel",
                 "excerpt": "Windows implant", "file": "2026-09-27-closedquorum-panel.md"},
                {"id": "2026-09-26-nodate", "date": "bad", "title": "Skipped", "file": "missing.md"},
                {"id": "2026-09-25-nofile", "date": "2026-09-25", "title": "Nofile story", "file": "missing.md"},
            ]
        }
        (root / "data" / "posts-index.json").write_text(json.dumps(index))
        (root / "posts" / "2026-09-27-closedquorum-panel.md").write_text("Talos reported closedquorum malware.")
        patches = [
            mock.patch.object(collect, "DATA_DIR", root / "data"),
            mock.patch.object(collect, "POSTS_DIR", root / "posts"),
        ]
        for patch in patches:
            patch.start()
            self.addCleanup(patch.stop)
        self.addCleanup(self.tmp.cleanup)

    def test_catalog_skips_bad_dates_and_tolerates_missing_files(self):
        catalog = collect.load_story_catalog()
        self.assertEqual(set(catalog["posts"]), {"2026-09-27-closedquorum-panel", "2026-09-25-nofile"})
        self.assertIn("closedquorum", catalog["posts"]["2026-09-27-closedquorum-panel"]["headline"])
        self.assertEqual(catalog["df"]["closedquorum"], 1)

    def test_catalog_with_missing_index_is_empty(self):
        with mock.patch.object(collect, "DATA_DIR", Path(self.tmp.name) / "nowhere"):
            catalog = collect.load_story_catalog()
        self.assertEqual(catalog["posts"], {})

    def test_first_pass_context_has_no_ids_and_publisher_prompt_has_ids(self):
        self.assertNotIn("[id:", collect.build_prompt())
        self.assertNotIn("[id:", collect.get_existing_context())
        prompt = collect.build_publisher_proof_prompt()
        self.assertIn("[id: 2026-09-27-closedquorum-panel]", prompt)
        self.assertIn("covered_by", prompt)


class FakeResponse:
    def __init__(self, status_code=200, content="{}", finish="stop"):
        self.status_code = status_code
        self.text = "body"
        self._content = content
        self._finish = finish

    def json(self):
        return {
            "provider": "FakeProvider",
            "choices": [{"message": {"content": self._content}, "finish_reason": self._finish}],
            "usage": {"prompt_tokens": 1, "completion_tokens": 1},
        }


class WallClockLimitTests(unittest.TestCase):
    def test_returns_value_and_reraises_errors(self):
        self.assertEqual(collect.run_with_deadline(lambda: 7, 1, "x"), 7)
        with self.assertRaises(ValueError):
            collect.run_with_deadline(lambda: (_ for _ in ()).throw(ValueError("boom")), 1, "x")

    def test_raises_call_timeout_when_slow(self):
        started = time.monotonic()
        with self.assertRaises(collect.CallTimeout):
            collect.run_with_deadline(lambda: time.sleep(3), 0.2, "slow call")
        self.assertLess(time.monotonic() - started, 1.5)
        self.assertTrue(issubclass(collect.CallTimeout, collect.requests.RequestException))

    def test_chat_retries_once_after_a_hang(self):
        calls = []

        def post(*_args, **_kwargs):
            calls.append(1)
            if len(calls) == 1:
                time.sleep(3)
            return FakeResponse(content='{"status": "no_new_intel"}')

        with mock.patch.object(collect.requests, "post", post), mock.patch.object(collect, "CHAT_DEADLINE", 0.3):
            content, finish, _usage = collect.chat_completion("k", [{"role": "user", "content": "x"}])
        self.assertEqual(len(calls), 2)
        self.assertEqual(finish, "stop")
        self.assertIn("no_new_intel", content)

    def test_deadlines_cover_a_three_minute_run_and_one_retry(self):
        self.assertGreaterEqual(collect.CHAT_DEADLINE, 180)
        self.assertGreater(collect.CHAT_TIMEOUT, collect.CHAT_DEADLINE)
        two_calls = collect.CHAT_DEADLINE * collect.CHAT_ATTEMPTS * 2
        self.assertGreaterEqual(collect.SCRIPT_WATCHDOG_SECONDS, two_calls)
        text = (REPO_ROOT / ".github/workflows/collect.yml").read_text()
        minutes = None
        for line in text.splitlines():
            stripped = line.strip()
            if stripped.startswith("timeout-minutes:"):
                minutes = int(stripped.split(":", 1)[1].strip())
                break
        self.assertIsNotNone(minutes)
        self.assertGreaterEqual(minutes * 60, collect.SCRIPT_WATCHDOG_SECONDS + 120)

    def test_chat_retries_a_socket_timeout(self):
        calls = []

        def post(*_args, **_kwargs):
            calls.append(1)
            if len(calls) == 1:
                raise collect.requests.Timeout("read timed out")
            return FakeResponse(content="{}")

        with mock.patch.object(collect.requests, "post", post):
            content, finish, _usage = collect.chat_completion("k", [{"role": "user", "content": "x"}])
        self.assertEqual(len(calls), 2)
        self.assertEqual(content, "{}")
        self.assertEqual(finish, "stop")

    def test_chat_gives_up_after_two_hangs(self):
        calls = []

        def post(*_args, **_kwargs):
            calls.append(1)
            time.sleep(3)

        started = time.monotonic()
        with mock.patch.object(collect.requests, "post", post), mock.patch.object(collect, "CHAT_DEADLINE", 0.2):
            with self.assertRaises(collect.CallTimeout):
                collect.chat_completion("k", [{"role": "user", "content": "x"}])
        self.assertEqual(len(calls), 2)
        self.assertLess(time.monotonic() - started, 2)

    def test_chat_still_retries_without_response_format_on_400(self):
        seen = []

        def post(_url, headers=None, json=None, timeout=None):
            seen.append("response_format" in json)
            return FakeResponse(400) if len(seen) == 1 else FakeResponse(content="{}")

        with mock.patch.object(collect.requests, "post", post):
            collect.chat_completion("k", [{"role": "user", "content": "x"}])
        self.assertEqual(seen, [True, False])

    def test_request_carries_routing_and_reasoning_preferences(self):
        sent = []

        def post(_url, headers=None, json=None, timeout=None):
            sent.append(json)
            return FakeResponse()

        with mock.patch.object(collect.requests, "post", post):
            collect.chat_completion("k", [{"role": "user", "content": "x"}])
        self.assertEqual(sent[0]["provider"], {"sort": "throughput", "ignore": ["OpenInference"]})
        self.assertNotIn("reasoning", sent[0])
        self.assertEqual(sent[0]["model"], collect.MODEL)

    def test_chat_retries_when_the_stream_ends_with_an_error(self):
        answers = [FakeResponse(finish="error", content="{\"status\": \"new_"), FakeResponse(content="{}")]
        with mock.patch.object(collect.requests, "post", lambda *a, **k: answers.pop(0)):
            content, finish, _usage = collect.chat_completion("k", [{"role": "user", "content": "x"}])
        self.assertEqual((content, finish), ("{}", "stop"))

    def test_chat_raises_when_the_stream_errors_twice(self):
        with mock.patch.object(collect.requests, "post", lambda *a, **k: FakeResponse(finish="error")):
            with self.assertRaises(collect.OpenRouterError):
                collect.chat_completion("k", [{"role": "user", "content": "x"}])

    def test_page_fetch_returns_none_when_slow(self):
        def slow_get(*_args, **_kwargs):
            time.sleep(3)

        with mock.patch.object(collect.requests, "get", slow_get), mock.patch.object(collect, "PAGE_FETCH_DEADLINE", 0.2):
            self.assertIsNone(collect.fetch_publisher_page("https://socket.dev/blog/x"))

    def test_deeply_nested_braces_do_not_crash_the_parser(self):
        result, path = collect.extract_collection_json("{\"a\": " * 10000, log=False)
        self.assertIsNone(result)
        self.assertIsNone(path)

    def test_watchdog_dumps_stacks_and_exits(self):
        code = (
            "import importlib.util, sys, time\n"
            f"spec = importlib.util.spec_from_file_location('collect', r'{REPO_ROOT / 'scripts' / 'collect.py'}')\n"
            "c = importlib.util.module_from_spec(spec); sys.modules['collect'] = c; spec.loader.exec_module(c)\n"
            "c.SCRIPT_WATCHDOG_SECONDS = 1\n"
            "c.arm_watchdog()\n"
            "time.sleep(20)\n"
        )
        started = time.monotonic()
        proc = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=15)
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("Timeout", proc.stderr)
        self.assertLess(time.monotonic() - started, 10)


if __name__ == "__main__":
    unittest.main()

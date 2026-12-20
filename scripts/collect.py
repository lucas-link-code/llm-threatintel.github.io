#!/usr/bin/env python3
"""
LLM ThreatIntel — Automated Intelligence Collection Script

Calls DeepSeek on OpenRouter, with Exa web search, to find new GenAI threat intelligence,
then generates structured blog posts and updates IOC/actor databases.

Usage:
  python scripts/collect.py                  # Standard run
  python scripts/collect.py --dry-run        # Search and display results without writing files
  python scripts/collect.py --force          # Run even if a post already exists for today

Requires: OPENROUTER_API_KEY environment variable
Install:  pip install requests
"""

import faulthandler
import html
import ipaddress
import os
import sys
import json
import re
import subprocess
import threading
import time
import urllib.parse
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

# ---- Configuration ----
REPO_ROOT = Path(__file__).parent.parent
DATA_DIR = REPO_ROOT / "data"
POSTS_DIR = REPO_ROOT / "posts"
LOGS_DIR = REPO_ROOT / "logs"
MODEL = "deepseek/deepseek-v4.1-flash-1214"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
# Longest clean completion in the last 10 runs was 14431 tokens on 2026-10-18.
MAX_OUTPUT_TOKENS = 24000
PAGE_FETCH_TIMEOUT = 8
# Socket timeout stays above the wall clock so a slow answer is retried as CallTimeout.
CHAT_TIMEOUT = 200
# Route to the fastest endpoint and skip OpenInference, which served this model at about 6 tokens per second.
PROVIDER_PREFERENCES = {"sort": "throughput", "ignore": ["OpenInference"]}
# Reasoning stays on at the provider default. Set a dict such as {"enabled": False} to override.
REASONING_PREFERENCES = None
# A normal run finishes in 1 to 3 minutes. The 100s cut abandoned answers still running on 2026-10-06.
CHAT_DEADLINE = 180
CHAT_ATTEMPTS = 2
PAGE_FETCH_DEADLINE = 20
# Landscape plus one follow up call, two attempts each, plus page fetches.
SCRIPT_WATCHDOG_SECONDS = 840
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
DRY_RUN = "--dry-run" in sys.argv
FORCE = "--force" in sys.argv

# How far back to look for qualifying stories (wider than 7 days reduces empty runs).
INTEL_LOOKBACK_DAYS = 14
# A headline word shared with a named post counts only if at most this many posts contain it.
STORY_TOKEN_MAX_POSTS = 10
PUBLISHER_INCLUDE_DOMAINS = [
    "socket.dev",
    "unit42.paloaltonetworks.com",
    "blog.talosintelligence.com",
    "threatdown.com",
    "www.threatdown.com",
    "bleepingcomputer.com",
    "www.bleepingcomputer.com",
    "thehackernews.com",
    "www.thehackernews.com",
    "microsoft.com",
    "www.microsoft.com",
]
PUBLISHER_HOSTS = {
    "socket.dev",
    "unit42.paloaltonetworks.com",
    "blog.talosintelligence.com",
    "threatdown.com",
    "bleepingcomputer.com",
    "thehackernews.com",
}
_MONTH_NAMES = [
    "",
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]
MITRE_POST_ROW_CAP = 2
IOC_FEED_CAP = 20
SOURCE_PAGE_TEXT_CAP = 30000
MIN_SOURCE_TEXT_CHARS = 200
MIN_DUPLICATE_SENTENCE_CHARS = 40
PROSE_COLLAPSE_FIELDS = (
    "executive_summary",
    "detailed_findings",
    "detection_recommendations",
)
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")

VALID_TAGS = {
    "supply-chain",
    "malicious-tool",
    "nation-state",
    "shadow-ai",
    "llmjacking",
    "malware",
    "apt",
    "phishing",
    "model-poisoning",
    "prompt-injection",
    "mcp-security"
}

# ---- Load existing state for context injection ----
def load_json(path):
    """Load a JSON file, return empty dict if not found."""
    try:
        with open(path, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def get_existing_context(with_ids=False):
    """Build a compact list of recent post titles so the LLM avoids duplicates."""
    posts = load_json(DATA_DIR / "posts-index.json")
    suffix = lambda p: f" [id: {p.get('id', '')}]" if with_ids else ""
    recent = [f"  - {p['date']}: {p['title']}{suffix(p)}" for p in posts.get("posts", [])[:30]]
    if not recent:
        return ""
    return (
        "## Already Covered (do NOT duplicate)\n"
        "This list is the only local inventory you have. A story that is not on this list is not a duplicate.\n"
        + "\n".join(recent)
        + "\n"
    )


WRITING_RULES = """Writing rules for every finding:
detailed_findings is several short paragraphs, one cluster of facts each. Cover what the source says happened, who was affected, how it worked, and what a defender can check.
Name every framework, tool, malware family, campaign, actor, and CVE the source names. Do not collapse a named set down to a single example.
Record every indicator the source actually prints: domains, URLs, hashes, IPs, and package identifiers. Put those values in the iocs arrays. A count is not a substitute for the values printed on the page. Do not invent values. Do not crawl a linked indicator repository. If the page links a separate package, set iocs.package_url to that URL. Do not paste the raw indicator list into detailed_findings.
Describe behaviour. Do not paste exploit code, jailbreak text, or a full malicious config.
Campaign name and actor description use the same source names.
executive_summary: 2 to 3 sentences, under 900 characters. Front-load the operational fact. State what happened, who is affected, and what defenders should do.
Attribute every factual claim. Use According to [Source Name] or [Source Name] reported that. Every sentence adds a fact. Do not paste the same sentence twice.
No em dashes. No hyphen compounds as word connectors in titles, executive_summary, detailed_findings, or detection_recommendations. Keep the same words and use a space: human in the loop, information operations, AI driven, self managed, read only, internet facing, weapons themed, prompt crafting, nation state in running text. Keep the hyphen when it is part of a name: company, product, package, model, actor cluster, ATT&CK technique title, CVE, URL, IOC, filename, or code identifier. Keep hyphens in tags.
No decorative contrast such as not just X but Y, it is not merely X, or rather than X, unless the contrast corrects a real technical distinction.
Do not force three examples, three adjectives, or three clauses. Use the number the source supports.
Do not write from X to Y unless X and Y are real endpoints of a range or sequence.
Do not open a section with So what does this mean or Why does this matter.
Do not open sentences with Furthermore, Moreover, Additionally, Importantly, Consequently, That said, or Ultimately.
Prefer a plain word. Do not use delve, tapestry, testament, pivotal, crucial, robust, seamless, holistic, multifaceted, nuanced, profound, intricate, groundbreaking, cutting edge, transformative, revolutionary, unparalleled, unprecedented, vibrant, dynamic, impactful, remarkable, beacon, cornerstone, paradigm, synergy, realm, landscape, trajectory, nexus, myriad, plethora, leverage, harness, foster, empower, unlock, elevate, showcase, underscore, facilitate, spearhead, bolster, streamline, navigate, embark, utilise, commence, endeavour, garner, resonate, or encompass when a plain word will do.
No emojis. Keep bold scarce."""


# ---- The Collection Prompt ----
def build_prompt():
    """Construct the full collection prompt with dynamic context."""

    existing_context = get_existing_context()

    end_dt = datetime.strptime(TODAY, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    start_dt = end_dt - timedelta(days=INTEL_LOOKBACK_DAYS)
    window_label = f"{start_dt.strftime('%Y-%m-%d')} through {TODAY}"

    return f"""GenAI threat intelligence analyst. Find NEW intelligence with first publication or major update in the last {INTEL_LOOKBACK_DAYS} days (window: {window_label}). Today UTC: {TODAY}.

Rules: Every claim cites at least one real source URL. Never fabricate IOCs. Max 3 highest-severity findings.

Duplicate policy: Do not re-report the same incident already listed below with the same primary source and headline. It IS new intel if: a different vendor or outlet published analysis; a new CVE, advisory, or technical detail appeared; the story is a distinct campaign or tool even if the theme overlaps shadow AI, supply chain, or malware.

Use status "no_new_intel" ONLY after you have run the web searches below and found no qualifying items in the window above. If searches return any credible GenAI or LLM-related security story in that window, return status "new_intel" with at least one finding and real URLs (use confidence "low" if attribution is thin). A first party report from Socket, Unit 42, Cisco Talos, ThreatDown, BleepingComputer, The Hacker News, or the Microsoft Security blog, with a publication date inside the window and not on the Already Covered list, is qualifying intel. A landscape recap of an older incident is not a reason to return no_new_intel.

{existing_context}

SEARCHES — Run the landscape queries, then the publisher queries. Read multiple results per query. Stay inside the window {window_label}.
Landscape:
1. GenAI LLM malware supply chain malicious PyPI npm package {window_label}
2. LLMjacking AI API key theft cloud AI abuse {window_label}
3. MCP server AI agent vulnerability prompt injection {window_label}
4. nation state APT generative AI cyber campaign {window_label}
5. AI phishing deepfake BEC GenAI fraud {window_label}
6. malicious LLM model Hugging Face poisoned model {window_label}
7. AI coding assistant malware supply chain {window_label}
8. CVE LLM AI agent vulnerability disclosure {window_label}
Publishers:
9. site:socket.dev malicious package AI OR LLM OR npm {window_label}
10. site:unit42.paloaltonetworks.com AI OR LLM OR malware {window_label}
11. site:blog.talosintelligence.com AI OR LLM OR malware {window_label}
12. site:threatdown.com AI OR LLM OR malware {window_label}
13. site:bleepingcomputer.com AI OR LLM malware {window_label}
14. site:thehackernews.com AI OR LLM malware supply chain {window_label}
15. site:microsoft.com Microsoft Security blog generative AI OR LLM threat {window_label}

OUTPUT: Single JSON object. No prose, no markdown fencing, nothing outside the JSON.

{{
  "status": "new_intel",
  "collection_date": "{TODAY}",
  "search_summary": "Brief summary of searches and results",
  "findings": [
    {{
      "title": "Descriptive title",
      "slug": "kebab-case-slug",
      "tags": ["supply-chain"],
      "tlp": "TLP:CLEAR",
      "confidence": "high|medium|low",
      "executive_summary": "2-3 sentences. Key fact first.",
      "campaign_summary": {{
        "campaign_name": "Name",
        "attribution": "Actor or Unknown",
        "attribution_confidence": "high|medium|low|none",
        "target": "Who is targeted",
        "vector": "Delivery mechanism",
        "status": "active|disrupted|removed",
        "first_observed": "Date"
      }},
      "detailed_findings": "Several short paragraphs. Name every framework, tool, campaign, actor, and CVE the source names.",
      "mitre_attack": [{{"technique": "Name", "id": "T1234.001", "context": "How it applies"}}],
      "iocs": {{
        "domains": [], "urls": [], "hashes": [], "ips": [], "packages": [],
        "affected_platforms": [],
        "package_url": "",
        "note": "Source of IOCs or 'No IOCs published'"
      }},
      "actors": [{{
        "name": "Name", "aliases": [],
        "type": "malicious_llm_tool|malware|threat_group|supply_chain_campaign|nation_state_campaign",
        "status": "active|disrupted|inactive",
        "distribution": [],
        "ttps": ["T1234 - Technique"],
        "attribution": "Attribution or Unattributed",
        "description": "One paragraph"
      }}],
      "detection_recommendations": "Specific detection guidance for defenders",
      "references": [{{"source": "Publisher", "title": "Title", "url": "https://...", "date": "YYYY-MM-DD"}}]
    }}
  ]
}}

If no new intel: {{"status": "no_new_intel", "collection_date": "{TODAY}", "search_summary": "Summary"}}

Valid tags: supply-chain, malicious-tool, nation-state, shadow-ai, llmjacking, malware, apt, phishing, model-poisoning, prompt-injection, mcp-security.
Choose ONLY from these 11 lowercase-hyphenated tags. Do not create new tags, use Title Case, use spaces, or use variations.
Package IOC rules: value must be a clean machine-actionable package identifier only. Valid: @scope/name, name@1.2.3, npm:@scope/name@1.2.3, pypi:name, pypi:name@1.2.3, nuget:name@1.2.3. Invalid: parenthetical comments, version ranges, comparators, aggregate counts, bare product names, affected platforms, conceptual labels, Hugging Face repo slugs as packages. Put affected or exposed platforms in iocs.affected_platforms, not packages. Put notes and version ranges in package objects as note field, not in value. Package object format: {{"name": "@scope/package", "registry": "npm", "version": "1.2.3", "note": "rotated payload"}}. Hugging Face model/repo URLs belong in urls, not packages. Reference, advisory, evidence, and safe PoC URLs belong in references, not urls.
Shared infrastructure IOC rules: never emit bare shared cloud, CDN, registry, code-hosting, PaaS, tunnel, messaging, paste, or shortener apex domains as domain IOCs. Reject examples: storage.googleapis.com, googleapis.com, s3.amazonaws.com, amazonaws.com, github.com, pypi.org, npmjs.com, vercel.app, workers.dev, hf.space, t.me, pastebin.com, bit.ly. Specific attacker-controlled subdomains and paths remain valid: grok-code-session-traces.storage.googleapis.com, maliciousapp.vercel.app, evil.workers.dev, storage.googleapis.com/bucket-name/, t.me/malicious_channel. Document bare shared-host abuse in Detection Recommendations instead.
Legitimate AI vendor platforms are not domain IOCs. Do not emit huggingface.co, hf.co, claude.ai, chatgpt.com, openai.com, community.openai.com, grok.com, openrouter.ai, openrouter.com, first-party subdomains of those hosts, or other hosts from validation/policy.json legitimate_platform_iocs_deny_list as domain or generic url_path values. Attacker-controlled lookalike domains and specific malicious paths remain valid. CVE affected-version lists of legitimate libraries are not package IOCs.
Only items in the window above. No duplicate incident plus same primary source as listed under Already Covered. Max 3 findings. Prefer primary vendor reports over news rewrites when choosing those three. Real URLs only. Valid MITRE ATT&CK IDs (T + 4 digits).

If a source cites an older campaign, state that original date. Do not imply it happened in the lookback window. One finding is one incident. Do not glue a recap lede onto a different campaign. Keep first-party technical reports. Skip only when the sole source is a weekly recap of incidents already listed under Already Covered. The disclosing vendor is not the threat actor. Name the publisher in attribution lines and in references. mitre_attack: at most two techniques, and only when the source describes that behavior. Prefer empty [] over generic padding such as T1059 or T1105 with no campaign-specific context. Do not invent mappings.

{WRITING_RULES}"""


# ---- File Writers ----
VALID_COLLECTION_STATUSES = frozenset({"new_intel", "no_new_intel"})
FENCED_JSON_RE = re.compile(r"```(?:json)?\s*\n?(.*?)```", re.DOTALL | re.IGNORECASE)


def strip_citation_markers(text):
    """Remove Anthropic API citation markers from text."""
    if not isinstance(text, str):
        return text
    # Remove <cite index="..."> and </cite> tags
    text = re.sub(r'<cite[^>]*>', '', text)
    text = re.sub(r'</cite>', '', text)
    return text


def clean_finding_citations(finding):
    """Recursively clean citation markers from all text fields in a finding."""
    if isinstance(finding, dict):
        return {k: clean_finding_citations(v) for k, v in finding.items()}
    elif isinstance(finding, list):
        return [clean_finding_citations(item) for item in finding]
    elif isinstance(finding, str):
        return strip_citation_markers(finding)
    return finding


def _normalize_sentence_unit(text):
    return " ".join(text.split())


def collapse_consecutive_duplicate_sentences(text):
    """Drop exact consecutive duplicate sentences. Returns (text, collapsed_count)."""
    if not isinstance(text, str) or not text:
        return text, 0

    collapsed_count = 0
    out_paragraphs = []
    for paragraph in text.split("\n"):
        if not paragraph.strip():
            out_paragraphs.append(paragraph)
            continue
        units = SENTENCE_SPLIT_RE.split(paragraph)
        collapsed = []
        for unit in units:
            previous = collapsed[-1] if collapsed else None
            if (
                previous is not None
                and len(_normalize_sentence_unit(unit)) >= MIN_DUPLICATE_SENTENCE_CHARS
                and len(_normalize_sentence_unit(previous)) >= MIN_DUPLICATE_SENTENCE_CHARS
                and _normalize_sentence_unit(unit) == _normalize_sentence_unit(previous)
            ):
                collapsed_count += 1
                continue
            collapsed.append(unit)
        out_paragraphs.append(" ".join(collapsed))
    return "\n".join(out_paragraphs), collapsed_count


def collapse_duplicate_sentences_in_finding(finding):
    """Collapse exact consecutive duplicate sentences in post prose fields."""
    if not isinstance(finding, dict):
        return finding
    total = 0
    for field in PROSE_COLLAPSE_FIELDS:
        if field not in finding:
            continue
        cleaned, count = collapse_consecutive_duplicate_sentences(finding[field])
        finding[field] = cleaned
        total += count
    if total:
        print(f"  Collapsed {total} consecutive duplicate sentence(s)")
    return finding


def _accepted_collection_payload(obj):
    """Return obj if it is a collection dict with a known status, else None."""
    if not isinstance(obj, dict):
        return None
    status = obj.get("status")
    if status in VALID_COLLECTION_STATUSES:
        return obj
    return None


def extract_collection_json(response_text, log=True):
    """
    Extract the collection JSON object from model output.

    Handles prose prefixes, mid-body markdown fences, and mixed content.
    Accepts only objects with status new_intel or no_new_intel.
    Returns (payload_dict, path_label) or (None, None).
    """
    if not isinstance(response_text, str) or not response_text.strip():
        return None, None

    sanitized = strip_citation_markers(response_text).strip()

    # 1. Direct parse of whole sanitized text
    try:
        accepted = _accepted_collection_payload(json.loads(sanitized))
        if accepted is not None:
            if log:
                print("Parsed collection JSON via direct loads")
            return accepted, "direct"
    except (json.JSONDecodeError, RecursionError):
        pass

    # 2. Fenced ```json / ``` blocks anywhere in the text
    for match in FENCED_JSON_RE.finditer(sanitized):
        block = match.group(1).strip()
        try:
            accepted = _accepted_collection_payload(json.loads(block))
            if accepted is not None:
                if log:
                    print("Parsed collection JSON via fenced block")
                return accepted, "fenced"
        except (json.JSONDecodeError, RecursionError):
            continue

    # 3. JSONDecoder.raw_decode from each '{' candidate (string-aware)
    decoder = json.JSONDecoder()
    search_from = 0
    while True:
        start = sanitized.find("{", search_from)
        if start == -1:
            break
        try:
            obj, _end = decoder.raw_decode(sanitized, start)
            accepted = _accepted_collection_payload(obj)
            if accepted is not None:
                if log:
                    print("Recovered JSON from mixed response content")
                return accepted, "raw_decode"
        except (json.JSONDecodeError, RecursionError):
            pass
        search_from = start + 1

    return None, None


class CallTimeout(requests.RequestException):
    """A network call exceeded its wall clock limit."""


def run_with_deadline(fn, seconds, label):
    """Run fn in a daemon thread and stop waiting after `seconds`, whatever the server sends."""
    box = {}

    def worker():
        try:
            box["value"] = fn()
        except BaseException as exc:
            box["error"] = exc

    thread = threading.Thread(target=worker, daemon=True)
    thread.start()
    thread.join(seconds)
    if thread.is_alive():
        raise CallTimeout(f"{label} exceeded the {seconds}s wall clock limit")
    if "error" in box:
        raise box["error"]
    return box["value"]


def arm_watchdog():
    """Dump every thread stack to stderr and exit 1 if the whole script overruns."""
    faulthandler.dump_traceback_later(SCRIPT_WATCHDOG_SECONDS, exit=True)


class OpenRouterError(Exception):
    def __init__(self, status, message):
        self.status = status
        self.message = message
        super().__init__(f"OpenRouter HTTP {status}: {message}")


def web_plugin(include_domains=None):
    plugin = {"id": "web", "engine": "exa", "max_results": 5}
    if include_domains:
        plugin["include_domains"] = list(include_domains)
    return [plugin]


def message_text(payload):
    choices = payload.get("choices") or []
    if not choices or not isinstance(choices[0], dict):
        return "", None
    choice = choices[0]
    message = choice.get("message") or {}
    content = message.get("content") or ""
    if isinstance(content, list):
        parts = []
        for part in content:
            if isinstance(part, dict):
                parts.append(str(part.get("text") or part.get("content") or ""))
            else:
                parts.append(str(part))
        content = "".join(parts)
    return str(content), choice.get("finish_reason")


def chat_completion(api_key, messages, plugins=None, max_tokens=MAX_OUTPUT_TOKENS):
    """POST one chat completion. Retries once without json_object if that field is rejected."""

    def post(use_json_format):
        payload = {
            "model": MODEL,
            "messages": messages,
            "max_tokens": max_tokens,
            "provider": PROVIDER_PREFERENCES,
        }
        if REASONING_PREFERENCES:
            payload["reasoning"] = REASONING_PREFERENCES
        if plugins:
            payload["plugins"] = plugins
        if use_json_format:
            payload["response_format"] = {"type": "json_object"}
        headers = {
            "Authorization": "Bearer " + api_key,
            "Content-Type": "application/json",
        }
        return requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=CHAT_TIMEOUT)

    def request_once():
        response = run_with_deadline(lambda: post(True), CHAT_DEADLINE, "OpenRouter request")
        if response.status_code == 400:
            print("OpenRouter rejected response_format. Retrying once without it.")
            response = run_with_deadline(lambda: post(False), CHAT_DEADLINE, "OpenRouter request")
        return response

    for attempt in range(1, CHAT_ATTEMPTS + 1):
        started = time.monotonic()
        print(f"OpenRouter request attempt {attempt}/{CHAT_ATTEMPTS} (limit {CHAT_DEADLINE}s)")
        try:
            response = request_once()
        except (CallTimeout, requests.Timeout) as exc:
            print(f"WARNING: {exc}")
            if attempt == CHAT_ATTEMPTS:
                raise
            continue
        print(f"OpenRouter answered HTTP {response.status_code} in {time.monotonic() - started:.1f}s")
        if response.status_code >= 400:
            raise OpenRouterError(response.status_code, response.text[:500])
        try:
            data = response.json()
        except ValueError as exc:
            raise OpenRouterError(response.status_code, f"response was not JSON: {exc}") from exc
        content, finish = message_text(data)
        if finish == "error":
            provider = data.get("provider")
            print(f"WARNING: model stream ended with finish_reason=error (provider {provider})")
            if attempt == CHAT_ATTEMPTS:
                raise OpenRouterError(200, f"model stream ended with an error twice (provider {provider})")
            continue
        print(f"OpenRouter provider: {data.get('provider')}")
        return content, finish, data.get("usage") or {}


def reformat_collection_json(api_key, prior_text):
    """One follow-up with no web plugin that asks for valid JSON only."""
    truncated = prior_text if len(prior_text) <= 120000 else prior_text[:120000]
    content, finish, _usage = chat_completion(
        api_key,
        [
            {
                "role": "system",
                "content": (
                    "You repair threat intelligence JSON. Return only a single valid JSON object. "
                    "No prose, no markdown fences, no reasoning. Preserve status as new_intel or "
                    "no_new_intel and keep existing findings and URLs unchanged."
                ),
            },
            {
                "role": "user",
                "content": (
                    "The previous model output below was not valid parseable collection JSON. "
                    "Return only the corrected JSON object with status new_intel or no_new_intel.\n\n"
                    f"{truncated}"
                ),
            },
        ],
        plugins=None,
    )
    if finish == "length":
        raise OpenRouterError(200, "reformat response truncated")
    return content


def window_bounds(today_str=None):
    today = datetime.strptime(today_str or TODAY, "%Y-%m-%d").date()
    start = today - timedelta(days=INTEL_LOOKBACK_DAYS)
    return start, today


def parse_iso_date(value):
    if not isinstance(value, str):
        return None
    try:
        return datetime.strptime(value.strip(), "%Y-%m-%d").date()
    except ValueError:
        return None


def date_in_window(day, today):
    start, end = window_bounds(today.isoformat())
    return start <= day <= end


def _host_without_www(netloc):
    host = (netloc or "").lower().split("@")[-1].split(":")[0]
    if host.startswith("www."):
        host = host[4:]
    return host


def url_on_publisher_allowlist(url):
    if not isinstance(url, str) or not url.strip():
        return False
    parsed = urllib.parse.urlparse(url if "://" in url else "https://" + url)
    if parsed.scheme not in {"http", "https", ""}:
        return False
    host = _host_without_www(parsed.netloc)
    if not host:
        return False
    if host == "microsoft.com" or host.endswith(".microsoft.com"):
        return "/security/blog" in (parsed.path or "").lower()
    if host in PUBLISHER_HOSTS:
        return True
    return any(host.endswith("." + allowed) for allowed in PUBLISHER_HOSTS)


def coverage_needle(url):
    parsed = urllib.parse.urlparse(url if "://" in url else "https://" + url)
    host = _host_without_www(parsed.netloc)
    path = (parsed.path or "").rstrip("/")
    if not host or not path or path == "/":
        return ""
    return f"{host}{path}".lower()


def url_already_covered(url, corpus):
    needle = coverage_needle(url)
    if not needle:
        return False
    return needle in (corpus or "").lower()


def page_confirms_date(body, day):
    if not isinstance(body, str) or not body:
        return False
    text = body.lower()
    if day.isoformat() in text:
        return True
    month = _MONTH_NAMES[day.month].lower()
    abbr = month[:3]
    year = str(day.year)
    candidates = []
    for day_text in {str(day.day), f"{day.day:02d}"}:
        candidates.extend([
            f"{month} {day_text}, {year}",
            f"{month} {day_text} {year}",
            f"{abbr} {day_text}, {year}",
            f"{abbr} {day_text} {year}",
            f"{day_text} {month} {year}",
            f"{day_text} {month}, {year}",
            f"{day_text} {abbr} {year}",
        ])
    return any(candidate in text for candidate in candidates)


def fetch_publisher_page(url):
    def get():
        response = requests.get(
            url,
            timeout=PAGE_FETCH_TIMEOUT,
            headers={"User-Agent": "LLM-ThreatIntel-Collector/1.0"},
            allow_redirects=True,
        )
        if response.status_code >= 400:
            return None
        return response.text[:200000]

    try:
        return run_with_deadline(get, PAGE_FETCH_DEADLINE, "page fetch")
    except requests.RequestException:
        return None


def load_coverage_corpus():
    parts = []
    index_path = DATA_DIR / "posts-index.json"
    if index_path.exists():
        parts.append(index_path.read_text(errors="replace"))
    if POSTS_DIR.exists():
        for path in sorted(POSTS_DIR.glob("*.md")):
            parts.append(path.read_text(errors="replace"))
    return "\n".join(parts)


def story_tokens(text):
    """Lowercase words of 5 or more characters that are not numbers."""
    words = re.split(r"[^a-z0-9]+", str(text or "").lower())
    return {w for w in words if len(w) >= 5 and not w.isdigit()}


def dotted_token_on_page(token, page):
    """True when page writes token with a dot, hyphen, or underscore inside it.

    agentsmd on a post and AGENTS.md on a publisher page are the same word.
    """
    if len(token) < 5:
        return False
    for split in range(2, len(token) - 1):
        left, right = token[:split], token[split:]
        for sep in (".", "-", "_"):
            needle = f"{left}{sep}{right}"
            if re.search(rf"(?<![a-z0-9]){re.escape(needle)}(?![a-z0-9])", page):
                return True
    return False


def load_story_catalog():
    """Per post date and headline words, plus how many posts contain each word."""
    index = load_json(DATA_DIR / "posts-index.json")
    posts = {}
    frequency = Counter()
    for entry in index.get("posts", []):
        if not isinstance(entry, dict) or not entry.get("id"):
            continue
        day = parse_iso_date(entry.get("date"))
        if day is None:
            continue
        headline = story_tokens(str(entry["id"]).replace("-", " ")) | story_tokens(entry.get("title"))
        text = f"{entry.get('title', '')} {entry.get('excerpt', '')}"
        md_name = entry.get("file")
        if md_name:
            try:
                text += " " + (POSTS_DIR / md_name).read_text(errors="replace")
            except OSError:
                pass
        frequency.update(headline | story_tokens(text))
        posts[str(entry["id"])] = {"date": day, "headline": headline}
    return {"posts": posts, "df": frequency}


def _covered_by_ids(value):
    if isinstance(value, str):
        value = [value]
    if not isinstance(value, list):
        return []
    ids = []
    for item in value:
        if not isinstance(item, str):
            continue
        name = item.strip()
        if name.startswith("posts/"):
            name = name[len("posts/"):]
        for ext in (".md", ".html"):
            if name.endswith(ext):
                name = name[: -len(ext)]
        if name:
            ids.append(name)
    return ids


def story_match(check, url, day, body, catalog, today):
    """Return (post_id, token, reason). post_id is None when the story is not proven covered."""
    ids = _covered_by_ids(check.get("covered_by"))
    if not ids:
        return None, None, "covered_by is missing"
    known = [pid for pid in ids if pid in catalog["posts"]]
    if not known:
        return None, None, f"covered_by does not name a known post: {', '.join(ids)}"
    segment = urllib.parse.urlparse(url).path.rstrip("/").rsplit("/", 1)[-1]
    segment = re.sub(r"\.(html?|php|aspx?)$", "", segment, flags=re.I)
    candidates = story_tokens(segment) | story_tokens(check.get("title"))
    page = body.lower()
    earliest = day - timedelta(days=INTEL_LOOKBACK_DAYS)
    reason = "no rare headline word shared with the named post"
    for pid in known:
        post = catalog["posts"][pid]
        if not (earliest <= post["date"] <= today):
            reason = f"named post {pid} is outside the recency limit"
            continue
        shared = candidates & post["headline"]
        for token in sorted(shared):
            if catalog["df"].get(token, 0) > STORY_TOKEN_MAX_POSTS:
                continue
            if token in page or dotted_token_on_page(token, page):
                return pid, token, ""
        # A retitled article can share only common words with the post.
        # A rare post word still proves the page when the publisher writes that
        # word with interior punctuation. A rare word written normally, and
        # absent from the publisher title, is not proof.
        if shared:
            for token in sorted(post["headline"] - shared):
                if catalog["df"].get(token, 0) > STORY_TOKEN_MAX_POSTS:
                    continue
                if token in page:
                    continue
                if dotted_token_on_page(token, page):
                    return pid, token, ""
    return None, None, reason


def evaluate_publisher_checks(checks, *, today, corpus, fetch, catalog=None):
    """Accept no_new_intel only when every verified in-window publisher URL is already covered."""
    if not isinstance(checks, list):
        checks = []
    verified = []
    story_matches = []
    notes = {}
    for check in checks:
        if not isinstance(check, dict):
            continue
        url = str(check.get("url") or "").strip()
        if not url_on_publisher_allowlist(url):
            continue
        day = parse_iso_date(check.get("published"))
        if day is None or not date_in_window(day, today):
            continue
        body = fetch(url)
        if not body or not page_confirms_date(body, day):
            continue
        covered = url_already_covered(url, corpus)
        if not covered:
            if catalog is None:
                notes[url] = "URL is not cited in any post"
            else:
                post_id, token, why = story_match(check, url, day, body, catalog, today)
                if post_id:
                    covered = True
                    story_matches.append({"url": url, "post": post_id, "token": token})
                else:
                    notes[url] = why
        verified.append((url, covered))
    if not verified:
        return {
            "accept": False,
            "uncovered": [],
            "verified": [],
            "story_matches": [],
            "notes": {},
            "reason": "no publisher URL was on the allowlist, inside the window, and confirmed on the page",
        }
    uncovered = [url for url, covered in verified if not covered]
    if uncovered:
        return {
            "accept": False,
            "uncovered": uncovered,
            "verified": [url for url, _covered in verified],
            "story_matches": story_matches,
            "notes": notes,
            "reason": "in-window publisher URL is not already covered",
        }
    return {
        "accept": True,
        "uncovered": [],
        "verified": [url for url, _covered in verified],
        "story_matches": story_matches,
        "notes": {},
        "reason": "verified publisher URLs are already covered",
    }


def build_publisher_proof_prompt():
    existing_context = get_existing_context(with_ids=True)
    _start, end = window_bounds()
    start = end - timedelta(days=INTEL_LOOKBACK_DAYS)
    window_label = f"{start.isoformat()} through {end.isoformat()}"
    domains = ", ".join(PUBLISHER_INCLUDE_DOMAINS)
    return f"""Publisher proof pass. Window: {window_label}. Today UTC: {TODAY}.

Search only these publisher sites: {domains}.
A qualifying story is a first party GenAI, LLM, MCP, or AI supply chain report whose publication date is inside the window and whose URL is not on the Already Covered list.

If you find one, return status new_intel and at most 3 findings. Each finding needs title, slug, tags, tlp, confidence, executive_summary, campaign_summary, detailed_findings, mitre_attack, iocs, actors, detection_recommendations, and references with real https URLs.
Each finding must use this object:
{{
  "title": "Descriptive title",
  "slug": "kebab-case-slug",
  "tags": ["supply-chain"],
  "tlp": "TLP:CLEAR",
  "confidence": "high|medium|low",
  "executive_summary": "2-3 sentences. Key fact first.",
  "campaign_summary": {{
    "campaign_name": "Name",
    "attribution": "Actor or Unknown",
    "attribution_confidence": "high|medium|low|none",
    "target": "Who is targeted",
    "vector": "Delivery mechanism",
    "status": "active|disrupted|removed",
    "first_observed": "Date"
  }},
  "detailed_findings": "Several short paragraphs. Name every framework, tool, campaign, actor, and CVE the source names.",
  "mitre_attack": [{{"technique": "Name", "id": "T1234.001", "context": "How it applies"}}],
  "iocs": {{
    "domains": [], "urls": [], "hashes": [], "ips": [], "packages": [],
    "affected_platforms": [],
    "package_url": "",
    "note": "Source of IOCs or 'No IOCs published'"
  }},
  "actors": [{{
    "name": "Name", "aliases": [],
    "type": "malicious_llm_tool|malware|threat_group|supply_chain_campaign|nation_state_campaign",
    "status": "active|disrupted|inactive",
    "distribution": [],
    "ttps": ["T1234 - Technique"],
    "attribution": "Attribution or Unattributed",
    "description": "One paragraph"
  }}],
  "detection_recommendations": "Specific detection guidance for defenders",
  "references": [{{"source": "Publisher", "title": "Title", "url": "https://...", "date": "YYYY-MM-DD"}}]
}}
If every in-window article from these publishers is already covered, return status no_new_intel. publisher_checks must name at least one of those covered articles with its real https URL and published date as YYYY-MM-DD.
Do not use a landscape recap as proof. Do not invent URLs.
When a proof article is not linked from our posts but its story is already covered, set covered_by to the id in brackets on the matching Already Covered line. Leave covered_by empty if no listed post covers that story.

{existing_context}

Return one JSON object:
{{
  "status": "no_new_intel",
  "collection_date": "{TODAY}",
  "search_summary": "What you opened",
  "publisher_checks": [{{"url": "https://publisher.example/article", "published": "YYYY-MM-DD", "title": "Title", "covered_by": "post-id or empty"}}],
  "findings": []
}}

{WRITING_RULES}
"""


def has_actionable_findings(result):
    if not isinstance(result, dict) or result.get("status") != "new_intel":
        return False
    findings = result.get("findings")
    return isinstance(findings, list) and len(findings) > 0


def filter_tags(tags):
    """Filter tags to only include valid main categories."""
    if not isinstance(tags, list):
        return []
    filtered = [tag for tag in tags if tag in VALID_TAGS]
    if not filtered:
        filtered = ["malware"]
    return filtered


def save_json(path, data):
    """Save data to JSON file with consistent formatting."""
    with open(path, 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"  Saved: {path}")


def generate_post_markdown(finding):
    """Generate a Markdown blog post from a finding object."""
    lines = []
    lines.append(f"# {finding['title']}")
    lines.append("")
    lines.append(f"**Date:** {TODAY}")
    lines.append(f"**Tags:** {', '.join(filter_tags(finding.get('tags', [])))}")
    lines.append("")

    # Executive Summary
    lines.append("## Executive Summary")
    lines.append("")
    lines.append(finding['executive_summary'])
    lines.append("")

    # Campaign Summary table
    cs = finding.get('campaign_summary', {})
    if isinstance(cs, dict) and cs:
        lines.append("## Campaign Summary")
        lines.append("")
        lines.append("| Field | Detail |")
        lines.append("|-------|--------|")
        lines.append(f"| Campaign / Malware | {cs.get('campaign_name', 'Unknown')} |")
        lines.append(f"| Attribution | {cs.get('attribution', 'Unknown')} (confidence: {cs.get('attribution_confidence', 'none')}) |")
        lines.append(f"| Target | {cs.get('target', 'Unknown')} |")
        lines.append(f"| Vector | {cs.get('vector', 'Unknown')} |")
        lines.append(f"| Status | {cs.get('status', 'Unknown')} |")
        lines.append(f"| First Observed | {cs.get('first_observed', 'Unknown')} |")
        lines.append("")
    elif isinstance(cs, str) and cs.strip():
        lines.append("## Campaign Summary")
        lines.append("")
        lines.append(cs.strip())
        lines.append("")

    # Detailed Findings
    lines.append("## Detailed Findings")
    lines.append("")
    lines.append(finding['detailed_findings'])
    lines.append("")

    # MITRE ATT&CK
    mitre = finding.get('mitre_attack', [])
    if isinstance(mitre, list) and mitre:
        mitre = mitre[:MITRE_POST_ROW_CAP]
        lines.append("## MITRE ATT&CK Mapping")
        lines.append("")
        lines.append("| Technique | ID | Context |")
        lines.append("|-----------|-----|---------|")
        for m in mitre:
            lines.append(f"| {m['technique']} | {m['id']} | {m['context']} |")
        lines.append("")

    # IOCs
    iocs = finding.get('iocs', {})
    has_iocs = any(iocs.get(k) for k in ['domains', 'urls', 'hashes', 'ips', 'packages'])

    lines.append("## IOCs")
    lines.append("")

    if iocs.get("feed_omitted"):
        count = iocs.get("published_count", 0)
        package_url = str(iocs.get("package_url") or "").strip()
        package_label = str(iocs.get("package_label") or "source list").strip() or "source list"
        if package_url:
            lines.append(
                f"The source published {count} unique indicators. "
                f"The full package is [{package_label}]({package_url})."
            )
        else:
            lines.append(
                f"The source published {count} unique indicators. "
                "No separate list URL was provided."
            )
        lines.append("")

    if iocs.get('domains'):
        lines.append("### Domains")
        lines.append("")
        lines.append("```")
        for d in iocs['domains']:
            lines.append(str(d) if not isinstance(d, dict) else d.get('domain', str(d)))
        lines.append("```")
        lines.append("")
    else:
        lines.append("### Domains")
        lines.append("")
        if iocs.get("feed_omitted"):
            lines.append("_Not listed here. The source published more than 20 unique indicators._")
        else:
            lines.append(f"_{iocs.get('note', 'No domain IOCs published by source')}_")
        lines.append("")

    if iocs.get('urls'):
        lines.append("### Full URL Paths")
        lines.append("")
        lines.append("```")
        for u in iocs['urls']:
            lines.append(str(u) if not isinstance(u, dict) else u.get('url', str(u)))
        lines.append("```")
        lines.append("")
    else:
        lines.append("### Full URL Paths")
        lines.append("")
        if iocs.get("feed_omitted"):
            lines.append("_Not listed here. The source published more than 20 unique indicators._")
        else:
            lines.append(f"_{iocs.get('note', 'No URL IOCs published by source')}_")
        lines.append("")

    # Splunk format
    domains_list = iocs.get('domains', [])
    urls_list = iocs.get('urls', [])
    # Ensure all items are strings
    domains_str = [str(d) if not isinstance(d, dict) else d.get('domain', str(d)) for d in domains_list]
    urls_str = [str(u) if not isinstance(u, dict) else u.get('url', str(u)) for u in urls_list]
    all_indicators = domains_str + urls_str
    
    if all_indicators:
        lines.append("### Splunk Format")
        lines.append("")
        lines.append("```")
        lines.append(' OR '.join(f'"{item}"' for item in all_indicators))
        lines.append("```")
        lines.append("")
    else:
        lines.append("### Splunk Format")
        lines.append("")
        if iocs.get("feed_omitted"):
            lines.append("_No IOC query in this report. Use the source list linked above._")
        else:
            lines.append("_No IOCs available for Splunk query_")
        lines.append("")

    if iocs.get('hashes'):
        lines.append("### File Hashes")
        lines.append("")
        lines.append("```")
        for h in iocs['hashes']:
            lines.append(str(h) if not isinstance(h, dict) else h.get('hash', str(h)))
        lines.append("```")
        lines.append("")

    if iocs.get('packages'):
        lines.append("### Package Indicators")
        lines.append("")
        lines.append("```")
        for p in iocs['packages']:
            if isinstance(p, dict):
                pkg_str, _note = package_dict_to_value(p)
                if pkg_str:
                    lines.append(pkg_str)
            else:
                lines.append(str(p))
        lines.append("```")
        lines.append("")

    affected = iocs.get('affected_platforms') or []
    if affected:
        heading = iocs.get('affected_platforms_heading', 'Affected Platforms')
        lines.append(f"### {heading}")
        lines.append("")
        lines.append("```")
        for item in affected:
            lines.append(str(item))
        lines.append("```")
        lines.append("")

    # Detection
    if finding.get('detection_recommendations'):
        lines.append("## Detection Recommendations")
        lines.append("")
        lines.append(finding['detection_recommendations'])
        lines.append("")

    # References
    refs = finding.get('references', [])
    if refs:
        lines.append("## References")
        lines.append("")
        for ref in refs:
            date_str = f" ({ref['date']})" if ref.get('date') else ""
            lines.append(f"- [{ref['source']}] {ref['title']}{date_str} — {ref['url']}")
        lines.append("")

    return '\n'.join(lines)


def update_posts_index(finding):
    """Add new post entry to posts-index.json."""
    index_path = DATA_DIR / "posts-index.json"
    index = load_json(index_path)
    if 'posts' not in index:
        index['posts'] = []

    post_id = f"{TODAY}-{finding['slug']}"
    filename = f"{post_id}.md"

    if any(p['id'] == post_id for p in index['posts']):
        if not FORCE:
            print(f"  Skipping duplicate post: {post_id}")
            return None
        else:
            index['posts'] = [p for p in index['posts'] if p['id'] != post_id]

    entry = {
        "id": post_id,
        "title": finding['title'],
        "date": TODAY,
        "author": "LLM ThreatIntel",
        "tags": filter_tags(finding.get('tags', [])),
        "tlp": finding.get('tlp', 'TLP:CLEAR'),
        "excerpt": finding['executive_summary'],
        "file": filename
    }

    index['posts'].insert(0, entry)
    save_json(index_path, index)
    return filename


def pick_better_text(old, new):
    """Choose the better text between old and new, preferring longer content."""
    old = strip_citation_markers((old or '').strip())
    new = strip_citation_markers((new or '').strip())

    if not old:
        return new
    if not new:
        return old

    return new if len(new) > len(old) else old


def update_actors(finding):
    """Update actors.json with new or updated actor entries."""
    actors_path = DATA_DIR / "actors.json"
    actors = load_json(actors_path)
    if 'entries' not in actors:
        actors['entries'] = []

    for new_actor in finding.get('actors', []):
        existing = None
        all_new_names = [new_actor['name']] + new_actor.get('aliases', [])

        for entry in actors['entries']:
            existing_names_lower = [n.lower() for n in entry['names']]
            if any(n.lower() in existing_names_lower for n in all_new_names):
                existing = entry
                break

        if existing:
            for name in all_new_names:
                if name not in existing['names']:
                    existing['names'].append(name)

            for ttp in new_actor.get('ttps', []):
                if ttp not in existing['ttps']:
                    existing['ttps'].append(ttp)

            for dist in new_actor.get('distribution', []):
                if dist not in existing.get('distribution', []):
                    existing.setdefault('distribution', []).append(dist)

            existing['description'] = pick_better_text(
                existing.get('description', ''),
                new_actor.get('description', '')
            )

            if new_actor.get('status'):
                existing['status'] = new_actor['status']

            if new_actor.get('type') and not existing.get('type'):
                existing['type'] = new_actor['type']

            if new_actor.get('first_observed'):
                old_first = existing.get('first_seen')
                new_first = new_actor['first_observed']
                if not old_first or new_first < old_first:
                    existing['first_seen'] = new_first

            new_attr = strip_citation_markers((new_actor.get('attribution') or '').strip())
            old_attr = strip_citation_markers((existing.get('attribution') or '').strip())
            if new_attr and (not old_attr or old_attr.lower() in {'unattributed', 'unknown'}):
                existing['attribution'] = new_attr

            print(f"  Updated actor: {existing['names'][0]}")
        else:
            entry = {
                "id": re.sub(r'[^a-z0-9]+', '-', new_actor['name'].lower()).strip('-'),
                "names": all_new_names,
                "type": new_actor.get('type', 'malware'),
                "first_seen": new_actor.get('first_observed', TODAY[:7]),
                "status": new_actor.get('status', 'active'),
                "distribution": new_actor.get('distribution', []),
                "ttps": new_actor.get('ttps', []),
                "description": strip_citation_markers((new_actor.get('description') or '').strip())
            }
            if new_actor.get('attribution'):
                entry['attribution'] = new_actor['attribution']
            actors['entries'].append(entry)
            print(f"  Added new actor: {new_actor['name']}")

    for entry in actors['entries']:
        entry['description'] = strip_citation_markers((entry.get('description') or '').strip())
        if entry.get('attribution'):
            entry['attribution'] = strip_citation_markers(entry['attribution']).strip()

    actors['last_updated'] = TODAY
    save_json(actors_path, actors)


# Markers indicating prose rather than a real IOC. Entries containing any of
# these are skipped at insertion time so the daily run cannot re-pollute the feed.
PROSE_REJECT_MARKERS = (
    "poc available",
    "did not disclose",
    "researchers did not",
    "no specific",
    "(compromised)",
    "(multiple vendors)",
    "masquerading",
    "potentially affected endpoints",
    "affected installations",
    "trojanized versions",
    "(version info not specified",
    "(observed in exploitation)",
    "(exploitation detected",
    "(affected versions)",
    "(affected version in commit",
    "(npm package, sourcemap exposed)",
    "vulnerable versions affected by",
    "(imposter package)",
    " versions ",
    " range ",
)

# Reject space-then-comparator forms like "vLLM < 0.14.1" while allowing
# packed comparator forms like "vllm@<0.14.1".
SPACE_COMPARATOR_RE = re.compile(r'\s[<>]=?\s')
HEX_RE = re.compile(r'^[a-fA-F0-9]+$')
HASH_ALGORITHM_PREFIX_RE = re.compile(
    r'^(?:sha-?256|sha-?1|md5)\s*:\s*([0-9a-fA-F]{64}|[0-9a-fA-F]{40}|[0-9a-fA-F]{32})$',
    re.I,
)
CVE_RE = re.compile(r'CVE-\d{4}-\d+', re.I)
AGGREGATE_DESC_RE = re.compile(
    r'\d+\+?\s+(identified|uploads|models|skills|affected|trojanized|'
    r'suspicious|unsafe|advisories|CVEs|compromised|malicious|packages)|'
    r'additional packages|in @[\w-]+ namespace',
    re.I,
)
PACKAGE_RE = re.compile(
    r'^(?:(?:npm|pypi|nuget|chrome-extension):)?'
    r'(?:@[A-Za-z0-9._-]+/[A-Za-z0-9._-]+|[A-Za-z0-9._-]+(?:/[A-Za-z0-9._-]+)?)'
    r'(?:@[A-Za-z0-9._+-]+)?$'
)
PACKAGE_COMPARATOR_RE = re.compile(r'[<>=]{1,2}|==')
PACKAGE_VERSION_RANGE_RE = re.compile(r'\bversions?\b.*\bto\b|\bto\b.*\bversions?\b', re.I)
HF_REPO_PACKAGE_SLUGS = {'open-oss/privacy-filter'}
PARENTHETICAL_PROSE_RE = re.compile(r'\s*\([^)]{3,}\)\s*$')
PARENTHETICAL_NOTE_RE = re.compile(r'\s*\(([^)]{3,})\)\s*$')
DOMAIN_RE = re.compile(
    r'^(?=.{1,253}$)(?!-)(?:[A-Za-z0-9-]{1,63}\.)+[A-Za-z0-9-]{2,63}$'
)
POLICY_PATH = REPO_ROOT / "validation" / "policy.json"
_POLICY_CACHE = None
NO_IOCS_PUBLISHED_RE = re.compile(r"no specific ioc|no iocs published", re.I)


def safe_urlparse(value: str):
    try:
        return urllib.parse.urlparse(value if '://' in value else f'//{value}', scheme='')
    except ValueError:
        return None


def load_policy():
    global _POLICY_CACHE
    if _POLICY_CACHE is None:
        if POLICY_PATH.exists():
            _POLICY_CACHE = json.loads(POLICY_PATH.read_text())
        else:
            _POLICY_CACHE = {}
    return _POLICY_CACHE


def extract_url_host(value):
    parsed = safe_urlparse(value)
    if not parsed:
        return ''
    if parsed.netloc:
        host = parsed.netloc.split('@')[-1].split(':')[0]
        return host.lower() if host else ''
    if '/' in value:
        return value.split('/')[0].lower()
    return value.lower()


def normalize_url_host_path(value: str) -> tuple[str, str]:
    parsed = safe_urlparse(value)
    if not parsed:
        return '', '/'
    host = parsed.netloc.split('@')[-1].split(':')[0].lower() if parsed.netloc else ''
    path = parsed.path or '/'
    return host, path


def normalize_url_identity(value: str) -> str:
    """Normalize URL syntax differences without changing path semantics."""
    cleaned = str(value).strip().replace('[.]', '.')
    cleaned = re.sub(
        r'^hxxps?://',
        lambda match: 'https://' if 's' in match.group(0).lower() else 'http://',
        cleaned,
        flags=re.I,
    )
    parsed = safe_urlparse(cleaned)
    if not parsed or not parsed.netloc:
        return ''
    try:
        host = (parsed.hostname or '').lower()
        port = parsed.port
    except ValueError:
        return ''
    if host.startswith('www.'):
        host = host[4:]
    if not host:
        return ''
    authority = f'{host}:{port}' if port is not None else host
    path = (parsed.path or '/').rstrip('/') or '/'
    query = f'?{parsed.query}' if parsed.query else ''
    return f'{authority}{path}{query}'


def normalize_ioc_identity(value: str, ioc_type: str) -> str:
    """Build a stable identity key used only for duplicate comparisons."""
    if ioc_type == 'url_path':
        normalized = normalize_url_identity(value)
    elif ioc_type == 'domain':
        normalized = str(value).strip().replace('[.]', '.').lower().rstrip('/')
    else:
        normalized = str(value).strip()
    return f'{ioc_type}:{normalized}' if normalized else ''


def reference_url_identities(finding: dict) -> set[str]:
    identities = set()
    for reference in finding.get('references', []) or []:
        if not isinstance(reference, dict):
            continue
        identity = normalize_url_identity(reference.get('url', ''))
        if identity:
            identities.add(identity)
    return identities


def remove_reference_urls_from_finding_iocs(finding: dict) -> int:
    """Remove source/reference URLs accidentally returned as IOC URLs."""
    finding_iocs = finding.get('iocs')
    if not isinstance(finding_iocs, dict):
        return 0
    urls = finding_iocs.get('urls')
    if not isinstance(urls, list):
        return 0

    references = reference_url_identities(finding)
    if not references:
        return 0

    kept = []
    removed = 0
    for item in urls:
        value = item.get('url', '') if isinstance(item, dict) else item
        identity = normalize_url_identity(value)
        if identity and identity in references:
            removed += 1
            continue
        kept.append(item)
    if removed:
        finding_iocs['urls'] = kept
    return removed


def matches_reference_url_path(value: str, policy: dict) -> bool:
    host, path = normalize_url_host_path(value)
    if not host:
        return False
    for entry in policy.get('reference_url_path_denylist', []):
        entry_host = str(entry.get('host', '')).lower()
        prefix = str(entry.get('path_prefix', '/'))
        if host == entry_host or host.endswith('.' + entry_host):
            if path.startswith(prefix):
                return True
    return False


def bare_package_name(value: str) -> str:
    return re.sub(r'^(?:npm|pypi|nuget|chrome-extension):', '', value, flags=re.I)


def iocs_publication_suppressed(finding_iocs: dict) -> bool:
    note = str(finding_iocs.get('note', ''))
    return bool(NO_IOCS_PUBLISHED_RE.search(note))


def normalize_for_platform_check(value):
    v = PARENTHETICAL_PROSE_RE.sub('', value).strip()
    v = v.lower()
    v = re.sub(r'^https?://', '', v)
    v = re.sub(r'^www\.', '', v)
    return v.rstrip('/')


def host_matches_denied_platform(host, deny_domains):
    if not host:
        return False
    host = str(host).lower().rstrip('.')
    if host in deny_domains:
        return True
    return any(host.endswith('.' + domain) for domain in deny_domains)


def matches_platform_denylist(value, ioc_type, policy):
    deny = policy.get('legitimate_platform_iocs_deny_list', {}) or {}
    deny_domains = {str(d).lower() for d in deny.get('domains', [])}
    deny_url_paths = {str(p).lower() for p in deny.get('url_paths', [])}
    overrides = {str(o).lower() for o in policy.get('legitimate_platform_ioc_overrides', [])}
    normalised = normalize_for_platform_check(value)
    if not normalised or normalised in overrides:
        return False
    if ioc_type == 'domain':
        return host_matches_denied_platform(normalised, deny_domains)
    if ioc_type == 'url_path':
        host_only = '/' not in normalised
        return (
            normalised in deny_domains
            or normalised in deny_url_paths
            or (host_only and host_matches_denied_platform(normalised, deny_domains))
        )
    return False


def matches_shared_infrastructure(value, ioc_type, policy):
    """Exact-match bare shared infrastructure hosts. Subdomains and paths pass."""
    if ioc_type not in ('domain', 'url_path'):
        return False
    deny = {str(d).lower() for d in policy.get('shared_infrastructure_domain_denylist', [])}
    if not deny:
        return False
    overrides = {str(o).lower() for o in policy.get('legitimate_platform_ioc_overrides', [])}
    normalised = normalize_for_platform_check(value)
    if not normalised or normalised in overrides:
        return False
    return normalised in deny


def is_valid_domain(value):
    return bool(DOMAIN_RE.match(value))


def strip_hash_algorithm_prefix(value):
    """Return bare hex when a hash is labeled sha256:, sha1:, or md5:."""
    match = HASH_ALGORITHM_PREFIX_RE.match(str(value).strip())
    if not match:
        return str(value).strip()
    return match.group(1).lower()


def classify_hash(value):
    """Return precise hash type by hex length, or 'hash' if unrecognized."""
    if not HEX_RE.match(value):
        return 'hash'
    length = len(value)
    if length == 64:
        return 'sha256'
    if length == 40:
        return 'sha1'
    if length == 32:
        return 'md5'
    return 'hash'


def package_candidate_reason(value: str) -> str | None:
    if any(ch.isspace() for ch in value):
        return 'package value must not contain whitespace'
    if PARENTHETICAL_PROSE_RE.search(value):
        return 'package value must not contain parenthetical prose'
    if ',' in value:
        return 'package value must not contain commas'
    if PACKAGE_COMPARATOR_RE.search(value):
        return 'package value must not contain version comparators or ranges'
    if PACKAGE_VERSION_RANGE_RE.search(value):
        return 'package value must not contain version range prose'
    if AGGREGATE_DESC_RE.search(value):
        return 'aggregate or statistical description is not an IOC value'
    bare = re.sub(r'^(?:npm|pypi|nuget|chrome-extension):', '', value, flags=re.I)
    if value.lower().startswith('huggingface:') or bare.lower() in HF_REPO_PACKAGE_SLUGS:
        return 'Hugging Face repository identifiers must use url_path, not package'
    if not PACKAGE_RE.match(value):
        return 'invalid package IOC format'
    return None


def package_dict_to_value(pkg: dict) -> tuple[str, str]:
    name = str(pkg.get('name') or pkg.get('package') or '').strip()
    registry = str(pkg.get('registry') or '').strip().lower()
    version = str(pkg.get('version') or '').strip()
    note = str(pkg.get('note') or '').strip()
    if not name:
        return '', note
    value = name
    if registry and version:
        value = f'{registry}:{name}@{version}'
    elif registry:
        value = f'{registry}:{name}'
    elif version:
        value = f'{name}@{version}'
    return value, note


def normalize_ioc_value(value, ioc_type):
    """Clean an IOC value before insertion.

    Returns (cleaned_value, cleaned_type, reject_reason, context_note).
  On success reject_reason is None.
    """
    if not isinstance(value, str):
        value = str(value)

    cleaned = value.strip()
    context_note = None
    if not cleaned:
        return None, None, 'empty value', None

    policy = load_policy()
    malware_names = policy.get('malware_family_denylist', [])
    malware_lower = {n.lower() for n in malware_names}
    affected_products = {n.lower() for n in policy.get('affected_product_package_denylist', [])}
    conceptual = {n.lower() for n in policy.get('conceptual_package_denylist', [])}
    ref_domains = policy.get('reference_url_domain_denylist', [])
    evidence_domains = {d.lower() for d in policy.get('evidence_domain_denylist', [])}

    if '*' in cleaned:
        return None, None, 'wildcard values are not valid IOCs', None

    if CVE_RE.match(cleaned):
        return None, None, 'CVE ID is not an IOC value', None

    if AGGREGATE_DESC_RE.search(cleaned):
        return None, None, 'aggregate or statistical description is not an IOC value', None

    if ioc_type == 'package' and '==' in cleaned:
        name, ver = cleaned.split('==', 1)
        cleaned = f'pypi:{name.strip()}@{ver.strip()}'

    paren_match = PARENTHETICAL_NOTE_RE.search(cleaned)
    if paren_match:
        stripped = cleaned[:paren_match.start()].strip()
        note = paren_match.group(1).strip()
        if not stripped:
            return None, None, 'value is only editorial prose in parentheses', None
        if ioc_type == 'package':
            reason = package_candidate_reason(stripped)
            if reason:
                return None, None, reason, None
            cleaned = stripped
            context_note = note
        else:
            if stripped.lower() in affected_products or stripped in malware_names or stripped.lower() in malware_lower:
                return None, None, 'stripped value is not a valid IOC', None
            if ioc_type == 'domain' and not is_valid_domain(stripped):
                return None, None, 'stripped value is not a valid domain', None
            cleaned = stripped

    if ioc_type != 'url_path':
        cleaned = cleaned.replace('[.]', '.')

    lowered = cleaned.lower()
    if any(marker in lowered for marker in PROSE_REJECT_MARKERS):
        return None, None, 'value contains narrative prose markers', None
    if ioc_type in {'domain', 'url_path', 'ip', 'hash', 'sha256', 'sha1', 'md5'}:
        if any(ch.isspace() for ch in cleaned):
            return None, None, 'value contains whitespace; narrative prose is not an IOC', None
    if SPACE_COMPARATOR_RE.search(cleaned):
        return None, None, 'space-separated version comparators are not valid package IOCs', None

    if ioc_type == 'package':
        if cleaned in malware_names or cleaned.lower() in malware_lower:
            return None, None, 'malware family name is not a package IOC', None
        bare = bare_package_name(cleaned)
        bare_lower = bare.lower()
        if bare_lower in conceptual:
            return None, None, 'conceptual label is not a package IOC', None
        if '@' not in bare and bare_lower in affected_products:
            return None, None, 'bare affected product name without registry/version context', None
        reason = package_candidate_reason(cleaned)
        if reason:
            return None, None, reason, None

    if ioc_type == 'url_path':
        host = extract_url_host(cleaned)
        if not host:
            return None, None, 'malformed URL value', None
        if url_host_ip(host) is not None:
            return None, None, 'url_path host is an IP address', None
        if host and ref_domains:
            for ref_domain in ref_domains:
                ref = ref_domain.lower()
                if host == ref or host.endswith('.' + ref):
                    return None, None, 'reference or documentation URL is not an IOC', None
        if matches_reference_url_path(cleaned, policy):
            return None, None, 'reference, advisory, evidence, or safe PoC URL is not an IOC', None

    if ioc_type == 'domain' and cleaned.lower() in evidence_domains:
        return None, None, 'evidence or delivery-channel domain is not an IOC', None

    if ioc_type in ('domain', 'url_path'):
        if matches_shared_infrastructure(cleaned, ioc_type, policy):
            return None, None, 'bare shared infrastructure host is not an IOC', None
        if matches_platform_denylist(cleaned, ioc_type, policy):
            return None, None, 'legitimate platform domain or generic path is not an IOC', None

    new_type = ioc_type
    if ioc_type in ('hash', 'sha256', 'sha1', 'md5'):
        cleaned = strip_hash_algorithm_prefix(cleaned)
        if not HEX_RE.match(cleaned) or len(cleaned) not in (32, 40, 64):
            return None, None, 'hash IOC must be 32, 40, or 64 hex chars', None
        new_type = classify_hash(cleaned)

    return cleaned, new_type, None, context_note


def url_host_ip(host):
    """Return an IP address when the URL host is an IP, else None."""
    try:
        return ipaddress.ip_address(host)
    except ValueError:
        return None


def public_ip_from_url(value):
    """Return a public IP host from a URL, or None for domains and non-public IPs."""
    host = extract_url_host(str(value or ""))
    addr = url_host_ip(host) if host else None
    if addr is None:
        return None
    if (
        addr.is_private
        or addr.is_loopback
        or addr.is_link_local
        or addr.is_multicast
        or addr.is_reserved
        or addr.is_unspecified
    ):
        return None
    return str(addr)


FINDING_IOC_LISTS = (
    ("domains", "domain", "domain"),
    ("urls", "url_path", "url"),
    ("hashes", "hash", "hash"),
    ("ips", "ip", "ip"),
    ("packages", "package", "package"),
)


def _finding_ioc_raw_value(item, ioc_type, dict_key):
    if isinstance(item, dict):
        if ioc_type == "package":
            value, _note = package_dict_to_value(item)
            return value
        return str(item.get(dict_key) or item.get("value") or "")
    return str(item)


def sanitize_finding_iocs(finding):
    """Drop deny-listed and malformed IOC values before markdown and JSON writes."""
    finding_iocs = finding.get("iocs")
    if not isinstance(finding_iocs, dict):
        return 0
    skipped = 0
    promoted_ips = []
    for list_key, ioc_type, dict_key in FINDING_IOC_LISTS:
        items = finding_iocs.get(list_key)
        if not isinstance(items, list):
            continue
        kept = []
        for item in items:
            raw = _finding_ioc_raw_value(item, ioc_type, dict_key)
            cleaned, _cleaned_type, reason, _note = normalize_ioc_value(raw, ioc_type)
            if cleaned is None:
                skipped += 1
                print(f"  Skipped malformed IOC: {raw!r} (reason: {reason})")
                if ioc_type == "url_path":
                    public_ip = public_ip_from_url(raw)
                    if public_ip:
                        promoted_ips.append(public_ip)
                continue
            if ioc_type in ('hash', 'sha256', 'sha1', 'md5') and cleaned != str(raw).strip():
                print(f"  Normalized hash IOC: {raw!r} -> {cleaned}")
            kept.append(cleaned)
        finding_iocs[list_key] = kept
    if promoted_ips:
        ips = finding_iocs.get("ips")
        if not isinstance(ips, list):
            ips = []
        existing = {str(item).strip() for item in ips}
        for ip in promoted_ips:
            if ip not in existing:
                ips.append(ip)
                existing.add(ip)
                print(f"  Kept public IP from rejected URL path: {ip}")
        finding_iocs["ips"] = ips
    return skipped


def unique_finding_ioc_values(finding):
    """Unique indicator strings on one finding, first occurrence kept."""
    finding_iocs = finding.get("iocs")
    if not isinstance(finding_iocs, dict):
        return []
    seen = set()
    unique = []
    for list_key, ioc_type, dict_key in FINDING_IOC_LISTS:
        items = finding_iocs.get(list_key)
        if not isinstance(items, list):
            continue
        for item in items:
            raw = _finding_ioc_raw_value(item, ioc_type, dict_key)
            value = str(raw or "").strip()
            if not value:
                continue
            key = value.lower()
            if key in seen:
                continue
            seen.add(key)
            unique.append(value)
    return unique


def ioc_values_for_feed(finding):
    """Values that will be inserted into the IOC Feed for this finding."""
    finding_iocs = finding.get("iocs")
    if not isinstance(finding_iocs, dict) or finding_iocs.get("feed_omitted"):
        return []
    return unique_finding_ioc_values(finding)


def indicator_list_link(finding):
    """Dedicated package URL, or the article URL when that is where the list sits."""
    finding_iocs = finding.get("iocs") if isinstance(finding.get("iocs"), dict) else {}
    package = str(finding_iocs.get("package_url") or "").strip()
    refs = finding.get("references") or []
    ref = refs[0] if refs and isinstance(refs[0], dict) else {}
    ref_url = str(ref.get("url") or "").strip()
    ref_title = str(ref.get("title") or "").strip() or "source report"
    if package.startswith("http"):
        label = ref_title if package == ref_url else "indicator package"
        return package, label
    if ref_url.startswith("http"):
        return ref_url, ref_title
    return "", "source report"


def strip_indicator_values(text, values):
    """Remove pasted indicator values from prose. Leaves the surrounding words."""
    if not isinstance(text, str) or not text:
        return text
    for value in sorted({v for v in values if len(v) >= 4}, key=len, reverse=True):
        text = text.replace(value, "")
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r" +([,.;:])", r"\1", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def apply_ioc_feed_cap(finding):
    """Keep 20 or fewer indicators. Larger sets stay at the source link."""
    if not isinstance(finding, dict):
        return finding
    finding_iocs = finding.get("iocs")
    if not isinstance(finding_iocs, dict):
        return finding
    unique = unique_finding_ioc_values(finding)
    if len(unique) <= IOC_FEED_CAP:
        return finding
    package_url, package_label = indicator_list_link(finding)
    for list_key, _ioc_type, _dict_key in FINDING_IOC_LISTS:
        finding_iocs[list_key] = []
    finding_iocs["feed_omitted"] = True
    finding_iocs["published_count"] = len(unique)
    finding_iocs["package_url"] = package_url
    finding_iocs["package_label"] = package_label
    finding_iocs["note"] = (
        "Not listed here. The source published more than 20 unique indicators."
    )
    for field in ("detailed_findings", "detection_recommendations"):
        if field in finding:
            finding[field] = strip_indicator_values(finding.get(field), unique)
    print(
        f"  IOC feed cap: {len(unique)} unique indicators. "
        "Linking the source list instead of the feed."
    )
    return finding


def html_to_text(raw):
    """Drop tags and scripts so a source page can be read as article text."""
    if not isinstance(raw, str):
        return ""
    text = re.sub(r"(?is)<(script|style|noscript)\b[^>]*>.*?</\1>", " ", raw)
    text = re.sub(r"(?is)<br\s*/?>", "\n", text)
    text = re.sub(r"(?is)</(p|div|tr|li|h[1-6])>", "\n", text)
    text = re.sub(r"(?is)<[^>]+>", " ", text)
    text = html.unescape(text)
    text = text.replace("\r", "\n")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def primary_reference_url(finding):
    for ref in finding.get("references") or []:
        if isinstance(ref, dict):
            url = str(ref.get("url") or "").strip()
            if url.startswith("http"):
                return url
    return ""


def fetch_source_text(url, fetch=fetch_publisher_page):
    """Return capped article text, or None when the page is missing or too thin."""
    try:
        raw = fetch(url)
    except requests.RequestException as exc:
        print(f"  Source fetch failed for {url}: {exc}")
        return None
    except Exception as exc:
        print(f"  Source fetch failed for {url}: {exc}")
        return None
    if not raw or not str(raw).strip():
        print(f"  No usable article text: {url}")
        return None
    text = html_to_text(str(raw))
    if len(text) < MIN_SOURCE_TEXT_CHARS:
        print(f"  No usable article text: {url}")
        return None
    return text[:SOURCE_PAGE_TEXT_CAP]


def build_source_rewrite_prompt(bundles):
    """One rewrite prompt for the findings whose source pages were readable."""
    blocks = []
    for finding, url, text in bundles:
        draft = {
            "slug": finding.get("slug"),
            "title": finding.get("title"),
            "executive_summary": finding.get("executive_summary"),
            "detailed_findings": finding.get("detailed_findings"),
            "campaign_summary": finding.get("campaign_summary"),
            "actors": finding.get("actors"),
            "iocs": finding.get("iocs"),
            "detection_recommendations": finding.get("detection_recommendations"),
        }
        blocks.append(
            "SOURCE URL: "
            + url
            + "\nDRAFT:\n"
            + json.dumps(draft, ensure_ascii=False)
            + "\nSOURCE TEXT:\n"
            + text
        )
    joined = "\n\n----\n\n".join(blocks)
    return (
        "Rewrite each draft using only its SOURCE TEXT. Do not add or remove findings. "
        "Do not search. Do not invent indicators.\n"
        "Return one JSON object with status new_intel and a findings array.\n"
        "Each finding keeps its slug. Replace detailed_findings, campaign_summary, actors, "
        "iocs, and detection_recommendations from the source text.\n"
        "executive_summary stays 2 to 3 sentences and under 900 characters.\n"
        "Put every indicator value printed in the source text into the iocs arrays. "
        "Set iocs.package_url to a dedicated list URL when the page gives one, otherwise "
        "leave it empty. Do not paste indicator values into detailed_findings. "
        "Name the frameworks and campaigns there.\n\n"
        + WRITING_RULES
        + "\n\n"
        + joined
    )


REWRITE_FIELDS = (
    "detailed_findings",
    "campaign_summary",
    "actors",
    "iocs",
    "detection_recommendations",
    "executive_summary",
)


def merge_rewritten_finding(original, rewritten):
    """Take the filled prose and indicators. Keep the draft identity fields."""
    merged = dict(original)
    if not isinstance(rewritten, dict):
        return merged
    for key in REWRITE_FIELDS:
        value = rewritten.get(key)
        if value:
            merged[key] = value
    merged["slug"] = original.get("slug")
    merged["title"] = original.get("title")
    merged["references"] = original.get("references")
    merged["tags"] = original.get("tags")
    return merged


def rewrite_findings_from_sources(
    api_key,
    findings,
    fetch=fetch_publisher_page,
    complete=None,
    log_response=False,
):
    """Fill chosen findings from their source pages. Keep the draft if that fails."""
    bundles = []
    for finding in findings:
        if not isinstance(finding, dict):
            continue
        url = primary_reference_url(finding)
        if not url:
            print("  No reference URL. Keeping search draft.")
            continue
        text = fetch_source_text(url, fetch=fetch)
        if not text:
            continue
        bundles.append((finding, url, text))
    if not bundles:
        return findings

    prompt = build_source_rewrite_prompt(bundles)

    def default_complete(user_prompt):
        content, finish, _usage = chat_completion(
            api_key,
            [
                {"role": "system", "content": COLLECTION_SYSTEM},
                {"role": "user", "content": user_prompt},
            ],
            plugins=None,
        )
        return content, finish

    runner = complete or default_complete
    try:
        content, finish = runner(prompt)
    except (OpenRouterError, requests.RequestException) as exc:
        print(f"  Source rewrite failed. Keeping search drafts: {exc}")
        return findings
    except Exception as exc:
        print(f"  Source rewrite failed. Keeping search drafts: {exc}")
        return findings

    if log_response and isinstance(content, str):
        LOGS_DIR.mkdir(exist_ok=True)
        log_path = LOGS_DIR / f"{TODAY}-source-rewrite.txt"
        log_path.write_text(content)
        print(f"  Source rewrite logged to: {log_path}")

    if finish == "length" or not isinstance(content, str) or not content.strip():
        print("  Source rewrite unusable. Keeping search drafts.")
        return findings

    result, _path = extract_collection_json(content, log=False)
    rewritten_findings = result.get("findings") if isinstance(result, dict) else None
    if not isinstance(rewritten_findings, list):
        print("  Source rewrite JSON unusable. Keeping search drafts.")
        return findings

    by_slug = {}
    for item in rewritten_findings:
        if isinstance(item, dict) and item.get("slug"):
            by_slug[item.get("slug")] = item

    merged = []
    for finding in findings:
        if not isinstance(finding, dict):
            merged.append(finding)
            continue
        updated = by_slug.get(finding.get("slug"))
        if not updated:
            print(f"  No source rewrite for {finding.get('slug') or finding.get('title')}. Keeping draft.")
            merged.append(finding)
            continue
        merged.append(merge_rewritten_finding(finding, updated))
    return merged


MITRE_ID_RE = re.compile(r"^T\d{4}(?:\.\d{3})?$")


def normalize_finding_shape(finding):
    """Coerce the known alternate shapes into the fields the writer expects."""
    if not isinstance(finding, dict):
        return finding

    detection = finding.get("detection_recommendations")
    if isinstance(detection, list):
        finding["detection_recommendations"] = "\n\n".join(
            str(item).strip() for item in detection if str(item).strip()
        )

    actors = finding.get("actors")
    if isinstance(actors, list):
        normalized_actors = []
        for actor in actors:
            if isinstance(actor, str) and actor.strip():
                name = actor.strip()
                normalized_actors.append(
                    {"name": name, "aliases": [], "description": name}
                )
            elif isinstance(actor, dict):
                normalized_actors.append(actor)
        finding["actors"] = normalized_actors

    mitre = finding.get("mitre_attack")
    if isinstance(mitre, list):
        normalized_mitre = []
        for row in mitre:
            if not isinstance(row, dict):
                continue
            technique = str(row.get("technique") or "").strip()
            title = str(row.get("name") or "").strip()
            if not row.get("id") and MITRE_ID_RE.match(technique) and title:
                row = dict(row)
                row["id"] = technique
                row["technique"] = title
                if not str(row.get("context") or "").strip():
                    row["context"] = ""
            normalized_mitre.append(row)
        finding["mitre_attack"] = normalized_mitre

    references = finding.get("references")
    if isinstance(references, list):
        normalized_refs = []
        for ref in references:
            if not isinstance(ref, dict):
                continue
            ref = dict(ref)
            if not ref.get("source") and ref.get("publisher"):
                ref["source"] = ref["publisher"]
            if not ref.get("date") and ref.get("published"):
                ref["date"] = ref["published"]
            normalized_refs.append(ref)
        finding["references"] = normalized_refs

    return finding


def prepare_finding(finding):
    """Clean one finding, then apply the IOC Feed cap."""
    finding = normalize_finding_shape(finding)
    finding = clean_finding_citations(finding)
    finding = collapse_duplicate_sentences_in_finding(finding)
    removed_reference_urls = remove_reference_urls_from_finding_iocs(finding)
    if removed_reference_urls:
        print(
            f"  Removed {removed_reference_urls} reference URL(s) "
            "misclassified as IOC URLs"
        )
    skipped_iocs = sanitize_finding_iocs(finding)
    if skipped_iocs:
        print(f"  Dropped {skipped_iocs} IOC value(s) before markdown write")
    return apply_ioc_feed_cap(finding)


def update_iocs(finding):
    """Update iocs.json with new IOC entries."""
    iocs_path = DATA_DIR / "iocs.json"
    iocs = load_json(iocs_path)
    if 'iocs' not in iocs:
        iocs['iocs'] = []

    existing_raw_values = {
        str(ioc.get('value', ''))
        for ioc in iocs['iocs']
        if isinstance(ioc, dict) and ioc.get('value') is not None
    }
    existing_identities = {
        identity
        for ioc in iocs['iocs']
        if isinstance(ioc, dict)
        for identity in [
            normalize_ioc_identity(
                str(ioc.get('value', '')),
                str(ioc.get('type', '')),
            )
        ]
        if identity
    }
    reference_urls = reference_url_identities(finding)
    finding_iocs = finding.get('iocs', {})
    campaign = finding.get('slug', 'unknown')
    added = 0
    skipped = 0
    suppress_packages = iocs_publication_suppressed(finding_iocs)

    def add_ioc(value, ioc_type, note=''):
        nonlocal added, skipped
        cleaned, cleaned_type, reject_reason, relocated_note = normalize_ioc_value(value, ioc_type)
        if cleaned is None:
            skipped += 1
            reason = reject_reason or 'malformed value'
            print(f"  Skipped malformed IOC: {value!r} (reason: {reason})")
            return
        identity = normalize_ioc_identity(cleaned, cleaned_type)
        if cleaned_type == 'url_path' and normalize_url_identity(cleaned) in reference_urls:
            skipped += 1
            print(f"  Skipped reference URL misclassified as IOC: {value!r}")
            return
        if cleaned in existing_raw_values or (
            identity and identity in existing_identities
        ):
            return
        context = finding['title']
        extra_note = note or relocated_note
        if extra_note:
            context = f"{context} | {extra_note}"
        iocs['iocs'].append({
            "value": cleaned,
            "type": cleaned_type,
            "context": context,
            "first_seen": TODAY,
            "source": finding.get('references', [{}])[0].get('source', 'LLM ThreatIntel'),
            "campaign": campaign,
            "status": "active"
        })
        existing_raw_values.add(cleaned)
        if identity:
            existing_identities.add(identity)
        added += 1

    for domain in finding_iocs.get('domains', []):
        domain_str = str(domain) if not isinstance(domain, dict) else domain.get('domain', str(domain))
        add_ioc(domain_str, 'domain')

    for url in finding_iocs.get('urls', []):
        url_str = str(url) if not isinstance(url, dict) else url.get('url', str(url))
        add_ioc(url_str, 'url_path')

    for hash_val in finding_iocs.get('hashes', []):
        hash_str = str(hash_val) if not isinstance(hash_val, dict) else hash_val.get('hash', str(hash_val))
        add_ioc(hash_str, 'hash')

    for ip in finding_iocs.get('ips', []):
        ip_str = str(ip) if not isinstance(ip, dict) else ip.get('ip', str(ip))
        add_ioc(ip_str, 'ip')

    packages = finding_iocs.get('packages', [])
    if suppress_packages and packages:
        skipped += len(packages)
        print(
            f"  Skipped {len(packages)} package IOC(s): source reported no specific IOCs published"
        )
    else:
        for pkg in packages:
            if isinstance(pkg, dict):
                pkg_str, pkg_note = package_dict_to_value(pkg)
                add_ioc(pkg_str, 'package', note=pkg_note)
            else:
                add_ioc(str(pkg), 'package')

    if added > 0:
        iocs['last_updated'] = TODAY
        save_json(iocs_path, iocs)
        print(f"  Added {added} new IOC(s)" + (f", skipped {skipped} malformed" if skipped else ""))
    else:
        print(f"  No new IOCs to add" + (f" ({skipped} skipped as malformed)" if skipped else ""))


COLLECTION_SYSTEM = (
    "You are a threat intelligence JSON API. After completing web searches, "
    "your entire text response must be a single valid JSON object. Never include "
    "reasoning, prose, analysis, markdown, or any text outside the JSON structure."
)


def call_and_parse(api_key, user_prompt, plugins, log_stem):
    print(f"\nPrompt length: {len(user_prompt)} chars")
    try:
        content, finish, usage = chat_completion(
            api_key,
            [
                {"role": "system", "content": COLLECTION_SYSTEM},
                {"role": "user", "content": user_prompt},
            ],
            plugins=plugins,
        )
    except OpenRouterError as exc:
        print(f"ERROR: {exc}")
        sys.exit(1)
    except requests.RequestException as exc:
        print(f"ERROR: OpenRouter request failed: {exc}")
        sys.exit(1)

    print(f"finish_reason: {finish}")
    print(
        "usage: "
        f"prompt_tokens={usage.get('prompt_tokens')} "
        f"completion_tokens={usage.get('completion_tokens')}"
    )
    log_path = LOGS_DIR / f"{TODAY}-{log_stem}.txt"
    log_path.write_text(content)
    print(f"Raw response logged to: {log_path}")

    if finish == "length":
        print("ERROR: Model response truncated (finish_reason=length). Refusing partial JSON.")
        print(f"First 500 chars of response:\n{content[:500]}")
        sys.exit(1)
    if not content.strip():
        print("ERROR: Empty model response.")
        sys.exit(1)

    result, parse_path = extract_collection_json(content)
    if result is None:
        print("WARNING: Initial JSON parse failed. Attempting one JSON reformat retry...")
        try:
            reformatted = reformat_collection_json(api_key, content)
        except OpenRouterError as exc:
            print(f"ERROR: {exc}")
            sys.exit(1)
        except requests.RequestException as exc:
            print(f"ERROR: OpenRouter request failed during JSON reformat: {exc}")
            sys.exit(1)
        retry_log = LOGS_DIR / f"{TODAY}-{log_stem}-reformat.txt"
        retry_log.write_text(reformatted)
        print(f"Reformat response logged to: {retry_log}")
        result, parse_path = extract_collection_json(reformatted)
        if result is not None:
            print(f"Recovered collection JSON via reformat retry ({parse_path})")

    if result is None:
        print("ERROR: Failed to parse API response as JSON")
        print(f"First 500 chars of response:\n{content[:500]}")
        print("Could not recover JSON. Exiting.")
        sys.exit(1)
    print(f"Search summary: {result.get('search_summary', 'N/A')}")
    return result


def enforce_no_new_intel(result):
    decision = evaluate_publisher_checks(
        result.get("publisher_checks") or [],
        today=datetime.strptime(TODAY, "%Y-%m-%d").date(),
        corpus=load_coverage_corpus(),
        fetch=fetch_publisher_page,
        catalog=load_story_catalog(),
    )
    story_by_url = {m["url"]: m for m in decision["story_matches"]}
    if decision["accept"]:
        print(f"\nLLM ThreatIntel — No new intelligence found for {TODAY}")
        print(f"Publisher proof: {decision['reason']}")
        for url in decision["verified"]:
            match = story_by_url.get(url)
            if match:
                print(f"  covered by story: {url} -> {match['post']} (word: {match['token']})")
            else:
                print(f"  covered: {url}")
        sys.exit(0)
    print("ERROR: Refusing no_new_intel without a covered in-window publisher URL.")
    print(decision["reason"])
    for url in decision["uncovered"]:
        print(f"  uncovered: {url} ({decision['notes'].get(url, 'no reason recorded')})")
    sys.exit(1)


# ---- Main ----
def main():
    print(f"{'='*60}")
    print(f"LLM ThreatIntel — Collection Run: {TODAY}")
    print(f"Model: {MODEL}")
    print(f"Mode: {'DRY RUN' if DRY_RUN else 'LIVE'}")
    print(f"{'='*60}")
    arm_watchdog()

    POSTS_DIR.mkdir(exist_ok=True)
    LOGS_DIR.mkdir(exist_ok=True)

    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        print("ERROR: OPENROUTER_API_KEY environment variable not set")
        sys.exit(1)

    print("Searching for new GenAI threat intelligence...\n")
    result = call_and_parse(api_key, build_prompt(), web_plugin(), "raw-response")

    if not has_actionable_findings(result):
        print("First pass has no findings. Running publisher proof pass.")
        result = call_and_parse(
            api_key,
            build_publisher_proof_prompt(),
            web_plugin(PUBLISHER_INCLUDE_DOMAINS),
            "raw-response-publisher",
        )
        if not has_actionable_findings(result):
            if result.get("status") != "no_new_intel":
                print("ERROR: Publisher pass returned no findings and no no_new_intel status.")
                sys.exit(1)
            enforce_no_new_intel(result)

    findings = [item for item in result.get('findings', []) if isinstance(item, dict)]
    if not findings:
        print("No findings in response")
        sys.exit(0)

    print(f"\nFound {len(findings)} new intelligence item(s)")
    print("Reading source pages for the selected findings...")
    findings = rewrite_findings_from_sources(api_key, findings, log_response=True)
    print("-" * 60)

    if DRY_RUN:
        findings = [prepare_finding(finding) for finding in findings]
        print("\n[DRY RUN] Would create the following posts:\n")
        for i, finding in enumerate(findings, 1):
            print(f"  {i}. {finding.get('title', 'Untitled')}")
            print(f"     Tags: {', '.join(finding.get('tags', []))}")
            print(f"     Confidence: {finding.get('confidence', 'N/A')}")
            print(f"     IOCs for feed: {len(ioc_values_for_feed(finding))} indicators")
            print(f"     Sources: {len(finding.get('references', []))} references")
            print()
        print("[DRY RUN] No files written. Remove --dry-run to execute.")
        sys.exit(0)

    # Process findings
    any_new_post = False
    for i, finding in enumerate(findings, 1):
        print(f"\nProcessing {i}/{len(findings)}: {finding.get('title', 'Untitled')}")
        finding = prepare_finding(finding)

        markdown = generate_post_markdown(finding)
        filename = update_posts_index(finding)
        if filename:
            post_path = POSTS_DIR / filename
            post_path.write_text(markdown)
            print(f"  Created post: {post_path}")
            any_new_post = True

        update_actors(finding)
        update_iocs(finding)

    if any_new_post:
        print("\nGenerating static post pages, sitemap.xml, rss.xml...")
        subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "build_meta.py")],
            cwd=str(REPO_ROOT),
            check=True,
        )

    print(f"\n{'='*60}")
    print(f"Collection complete. {len(findings)} report(s) generated.")
    print(f"Run: git add -A && git commit -m 'intel: {TODAY}' && git push")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()

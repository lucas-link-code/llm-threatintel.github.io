# LLM ThreatIntel Validation Report

- Run time UTC: `2026-12-01T12:04:46+00:00`
- Commit SHA: `4d63553d89467462f387d52d0098300136e5593a`
- Mode: `full`
- Validation version: `1.0.0`
- Overall result: `fail`
- Hard failures: `1`
- Warnings: `4`
- Review required: `0`
- Reports checked: `3`
- Reports skipped: `421`
- Reports newly validated: `3`
- IOC duplicates found: `0`
- Source URLs checked: `3`

No files were removed or destructively modified.

## Findings

- **WARN** `post-excerpt-long` `data/posts-index.json` `2026-08-19-hugging-face-autonomous-agent-breach-openai-gpt`: post excerpt is long (911 characters)
- **WARN** `post-tlp-public-warning` `data/posts-index.json` `2026-08-15-taiwan-autonomous-ai-agent-nuclear-attack-hermes-openclaw`: public feed post uses non-clear TLP: TLP:AMBER
- **WARN** `post-tlp-public-warning` `data/posts-index.json` `2026-07-26-nation-state-llm-operationalization-gtig-2026`: public feed post uses non-clear TLP: TLP:AMBER
- **WARN** `post-excerpt-long` `data/posts-index.json` `2026-06-30-cordyceps-cicd-github-actions-supply-chain-vulnerability-june-2026`: post excerpt is long (1205 characters)
- **FAIL** `ioc-hash-format` `data/iocs.json` `797`: hash IOC must be hex: SHA256:mv3U4QYpcwhOUm+s2TBhtxecUdtmm0jFiOiq8A8jDUQ

## Hard Failure Queue

```text
File: data/iocs.json
Record: 797
Problem: ioc-hash-format
Validator finding: hash IOC must be hex: SHA256:mv3U4QYpcwhOUm+s2TBhtxecUdtmm0jFiOiq8A8jDUQ
IOC value: SHA256:mv3U4QYpcwhOUm+s2TBhtxecUdtmm0jFiOiq8A8jDUQ
IOC type: hash
Status: active
Campaign: phala-kms-root-key-compromise-openrouter-deepseek
Source: Phala
Context: Phala Discloses KMS Root Key Compromise and OpenRouter DeepSeek Request Exposure
Recommended action:
[ ] Correct the structured value/type
[ ] Remove non-actionable narrative labels from IOC data
[ ] Add a policy exception only if Lucas explicitly approves it
```

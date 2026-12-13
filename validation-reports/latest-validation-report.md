# LLM ThreatIntel Validation Report

- Run time UTC: `2026-12-13T17:06:34+00:00`
- Commit SHA: `23762cd3f2943d66a61857a7bd6aff55948cfd8a`
- Mode: `full`
- Validation version: `1.0.0`
- Overall result: `fail`
- Hard failures: `2`
- Warnings: `4`
- Review required: `1`
- Reports checked: `2`
- Reports skipped: `448`
- Reports newly validated: `1`
- IOC duplicates found: `0`
- Source URLs checked: `2`

No files were removed or destructively modified.

## Findings

- **WARN** `post-excerpt-long` `data/posts-index.json` `2026-08-19-hugging-face-autonomous-agent-breach-openai-gpt`: post excerpt is long (911 characters)
- **WARN** `post-tlp-public-warning` `data/posts-index.json` `2026-08-15-taiwan-autonomous-ai-agent-nuclear-attack-hermes-openclaw`: public feed post uses non-clear TLP: TLP:AMBER
- **WARN** `post-tlp-public-warning` `data/posts-index.json` `2026-07-26-nation-state-llm-operationalization-gtig-2026`: public feed post uses non-clear TLP: TLP:AMBER
- **WARN** `post-excerpt-long` `data/posts-index.json` `2026-06-30-cordyceps-cicd-github-actions-supply-chain-vulnerability-june-2026`: post excerpt is long (1205 characters)
- **FAIL** `ioc-hash-format` `data/iocs.json` `828`: generic hash IOC must be 32, 40, or 64 hex chars: 438955bc
- **FAIL** `ioc-hash-format` `data/iocs.json` `829`: generic hash IOC must be 32, 40, or 64 hex chars: 5ee06c5e
- **REVIEW** `evidence-source-review-required` `posts/2026-12-06-whtns-rat-abuses-codex-antigravity-ai-coding-agents.md` `2026-12-06-whtns-rat-abuses-codex-antigravity-ai-coding-agents`: no source URL was accessible; manual review or alternate evidence is required

## Hard Failure Queue

```text
File: data/iocs.json
Record: 828
Problem: ioc-hash-format
Validator finding: generic hash IOC must be 32, 40, or 64 hex chars: 438955bc
IOC value: 438955bc
IOC type: hash
Status: active
Campaign: socket-zotero-mcp-server-compromise
Source: Socket
Context: Socket Analyzes Compromised zotero-mcp-server 0.18.1 Release Delivering Native Windows and macOS Malware
Recommended action:
[ ] Correct the structured value/type
[ ] Remove non-actionable narrative labels from IOC data
[ ] Add a policy exception only if Lucas explicitly approves it
```

```text
File: data/iocs.json
Record: 829
Problem: ioc-hash-format
Validator finding: generic hash IOC must be 32, 40, or 64 hex chars: 5ee06c5e
IOC value: 5ee06c5e
IOC type: hash
Status: active
Campaign: socket-zotero-mcp-server-compromise
Source: Socket
Context: Socket Analyzes Compromised zotero-mcp-server 0.18.1 Release Delivering Native Windows and macOS Malware
Recommended action:
[ ] Correct the structured value/type
[ ] Remove non-actionable narrative labels from IOC data
[ ] Add a policy exception only if Lucas explicitly approves it
```

## Human Review Queue

```text
Report: 2026-12-06-whtns-rat-abuses-codex-antigravity-ai-coding-agents
Problem: evidence-source-review-required
Validator finding: no source URL was accessible; manual review or alternate evidence is required
Recommended options:
[ ] Keep report and add/confirm valid source
[ ] Add manual evidence override
[ ] Rewrite report with supported claims only
[ ] Mark report as unverified
[ ] Remove report from feed after Lucas approval
```

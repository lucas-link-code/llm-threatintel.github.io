# LLM ThreatIntel Validation Report

- Run time UTC: `2026-12-20T10:55:52+00:00`
- Commit SHA: `329f0ae55003c79f48ee2e19a1c1e636b7a49551`
- Mode: `full`
- Validation version: `1.0.0`
- Overall result: `fail`
- Hard failures: `8`
- Warnings: `4`
- Review required: `2`
- Reports checked: `3`
- Reports skipped: `460`
- Reports newly validated: `1`
- IOC duplicates found: `0`
- Source URLs checked: `3`

No files were removed or destructively modified.

## Findings

- **WARN** `post-excerpt-long` `data/posts-index.json` `2026-08-19-hugging-face-autonomous-agent-breach-openai-gpt`: post excerpt is long (911 characters)
- **WARN** `post-tlp-public-warning` `data/posts-index.json` `2026-08-15-taiwan-autonomous-ai-agent-nuclear-attack-hermes-openclaw`: public feed post uses non-clear TLP: TLP:AMBER
- **WARN** `post-tlp-public-warning` `data/posts-index.json` `2026-07-26-nation-state-llm-operationalization-gtig-2026`: public feed post uses non-clear TLP: TLP:AMBER
- **WARN** `post-excerpt-long` `data/posts-index.json` `2026-06-30-cordyceps-cicd-github-actions-supply-chain-vulnerability-june-2026`: post excerpt is long (1205 characters)
- **FAIL** `ioc-hash-format` `data/iocs.json` `828`: generic hash IOC must be 32, 40, or 64 hex chars: 438955bc
- **FAIL** `ioc-hash-format` `data/iocs.json` `829`: generic hash IOC must be 32, 40, or 64 hex chars: 5ee06c5e
- **FAIL** `ioc-url-path-format` `data/iocs.json` `832`: url_path IOC must start with a valid domain: http://127.0.0.1:5173/_sw_rpc
- **FAIL** `ioc-hash-format` `data/iocs.json` `833`: hash IOC must be hex: IlzpWhlT3hHat
- **FAIL** `ioc-url-path-format` `data/iocs.json` `851`: url_path IOC must start with a valid domain: http://109.238.87.4:46001/i126
- **FAIL** `ioc-hash-format` `data/iocs.json` `859`: generic hash IOC must be 32, 40, or 64 hex chars: 28fbd81ef
- **FAIL** `ioc-hash-format` `data/iocs.json` `860`: generic hash IOC must be 32, 40, or 64 hex chars: f89cd4f28
- **FAIL** `ioc-hash-format` `data/iocs.json` `861`: generic hash IOC must be 32, 40, or 64 hex chars: 1e5110fa
- **REVIEW** `evidence-source-review-required` `posts/2026-12-18-ai-hulud-shai-hulud-variant-agent-config-poisoning.md` `2026-12-18-ai-hulud-shai-hulud-variant-agent-config-poisoning`: no source URL was accessible; manual review or alternate evidence is required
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

```text
File: data/iocs.json
Record: 832
Problem: ioc-url-path-format
Validator finding: url_path IOC must start with a valid domain: http://127.0.0.1:5173/_sw_rpc
IOC value: http://127.0.0.1:5173/_sw_rpc
IOC type: url_path
Status: active
Campaign: lupovis-vite-sw-rpc-backdoor-ai-coding-credentials
Source: Lupovis
Context: Lupovis Documents Second Vite Implant Hidden at /_sw_rpc that Steals Claude Code, Codex and Antigravity Credentials
Recommended action:
[ ] Correct the structured value/type
[ ] Remove non-actionable narrative labels from IOC data
[ ] Add a policy exception only if Lucas explicitly approves it
```

```text
File: data/iocs.json
Record: 833
Problem: ioc-hash-format
Validator finding: hash IOC must be hex: IlzpWhlT3hHat
IOC value: IlzpWhlT3hHat
IOC type: hash
Status: active
Campaign: lupovis-vite-sw-rpc-backdoor-ai-coding-credentials
Source: Lupovis
Context: Lupovis Documents Second Vite Implant Hidden at /_sw_rpc that Steals Claude Code, Codex and Antigravity Credentials
Recommended action:
[ ] Correct the structured value/type
[ ] Remove non-actionable narrative labels from IOC data
[ ] Add a policy exception only if Lucas explicitly approves it
```

```text
File: data/iocs.json
Record: 851
Problem: ioc-url-path-format
Validator finding: url_path IOC must start with a valid domain: http://109.238.87.4:46001/i126
IOC value: http://109.238.87.4:46001/i126
IOC type: url_path
Status: active
Campaign: socket-bex-supply-chain-github-actions-log-exfiltration
Source: Socket
Context: Bex Supply Chain Attack Exfiltrates Cloud and Kubernetes Credentials Through Public GitHub Actions Logs
Recommended action:
[ ] Correct the structured value/type
[ ] Remove non-actionable narrative labels from IOC data
[ ] Add a policy exception only if Lucas explicitly approves it
```

```text
File: data/iocs.json
Record: 859
Problem: ioc-hash-format
Validator finding: generic hash IOC must be 32, 40, or 64 hex chars: 28fbd81ef
IOC value: 28fbd81ef
IOC type: hash
Status: active
Campaign: socket-bex-supply-chain-github-actions-log-exfiltration
Source: Socket
Context: Bex Supply Chain Attack Exfiltrates Cloud and Kubernetes Credentials Through Public GitHub Actions Logs
Recommended action:
[ ] Correct the structured value/type
[ ] Remove non-actionable narrative labels from IOC data
[ ] Add a policy exception only if Lucas explicitly approves it
```

```text
File: data/iocs.json
Record: 860
Problem: ioc-hash-format
Validator finding: generic hash IOC must be 32, 40, or 64 hex chars: f89cd4f28
IOC value: f89cd4f28
IOC type: hash
Status: active
Campaign: socket-bex-supply-chain-github-actions-log-exfiltration
Source: Socket
Context: Bex Supply Chain Attack Exfiltrates Cloud and Kubernetes Credentials Through Public GitHub Actions Logs
Recommended action:
[ ] Correct the structured value/type
[ ] Remove non-actionable narrative labels from IOC data
[ ] Add a policy exception only if Lucas explicitly approves it
```

```text
File: data/iocs.json
Record: 861
Problem: ioc-hash-format
Validator finding: generic hash IOC must be 32, 40, or 64 hex chars: 1e5110fa
IOC value: 1e5110fa
IOC type: hash
Status: active
Campaign: socket-bex-supply-chain-github-actions-log-exfiltration
Source: Socket
Context: Bex Supply Chain Attack Exfiltrates Cloud and Kubernetes Credentials Through Public GitHub Actions Logs
Recommended action:
[ ] Correct the structured value/type
[ ] Remove non-actionable narrative labels from IOC data
[ ] Add a policy exception only if Lucas explicitly approves it
```

## Human Review Queue

```text
Report: 2026-12-18-ai-hulud-shai-hulud-variant-agent-config-poisoning
Problem: evidence-source-review-required
Validator finding: no source URL was accessible; manual review or alternate evidence is required
Recommended options:
[ ] Keep report and add/confirm valid source
[ ] Add manual evidence override
[ ] Rewrite report with supported claims only
[ ] Mark report as unverified
[ ] Remove report from feed after Lucas approval
```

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

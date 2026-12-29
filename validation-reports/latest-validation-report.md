# LLM ThreatIntel Validation Report

- Run time UTC: `2026-12-29T10:30:26+00:00`
- Commit SHA: `940f26f49dd0492fc5f9338c3ef1db6e45ca60ac`
- Mode: `full`
- Validation version: `1.0.0`
- Overall result: `fail`
- Hard failures: `1`
- Warnings: `4`
- Review required: `2`
- Reports checked: `3`
- Reports skipped: `472`
- Reports newly validated: `1`
- IOC duplicates found: `0`
- Source URLs checked: `3`

No files were removed or destructively modified.

## Findings

- **WARN** `post-excerpt-long` `data/posts-index.json` `2026-08-19-hugging-face-autonomous-agent-breach-openai-gpt`: post excerpt is long (911 characters)
- **WARN** `post-tlp-public-warning` `data/posts-index.json` `2026-08-15-taiwan-autonomous-ai-agent-nuclear-attack-hermes-openclaw`: public feed post uses non-clear TLP: TLP:AMBER
- **WARN** `post-tlp-public-warning` `data/posts-index.json` `2026-07-26-nation-state-llm-operationalization-gtig-2026`: public feed post uses non-clear TLP: TLP:AMBER
- **WARN** `post-excerpt-long` `data/posts-index.json` `2026-06-30-cordyceps-cicd-github-actions-supply-chain-vulnerability-june-2026`: post excerpt is long (1205 characters)
- **FAIL** `ioc-url-path-format` `data/iocs.json` `872`: url_path IOC must start with a valid domain: .git/config
- **REVIEW** `evidence-source-review-required` `posts/2026-12-29-unit42-crypto-mining-campaign-targets-claude-code-cursor-logins.md` `2026-12-29-unit42-crypto-mining-campaign-targets-claude-code-cursor-logins`: no source URL was accessible; manual review or alternate evidence is required
- **REVIEW** `evidence-source-review-required` `posts/2026-12-06-whtns-rat-abuses-codex-antigravity-ai-coding-agents.md` `2026-12-06-whtns-rat-abuses-codex-antigravity-ai-coding-agents`: no source URL was accessible; manual review or alternate evidence is required

## Hard Failure Queue

```text
File: data/iocs.json
Record: 872
Problem: ioc-url-path-format
Validator finding: url_path IOC must start with a valid domain: .git/config
IOC value: .git/config
IOC type: url_path
Status: active
Campaign: lupovis-litellm-master-key-theft-react2shell-sqli
Source: The Hacker News, citing Lupovis
Context: Lupovis Details React2Shell and SQL Injection Campaigns That Stole a LiteLLM Master Key and Minted a Million Dollar Virtual Key
Recommended action:
[ ] Correct the structured value/type
[ ] Remove non-actionable narrative labels from IOC data
[ ] Add a policy exception only if Lucas explicitly approves it
```

## Human Review Queue

```text
Report: 2026-12-29-unit42-crypto-mining-campaign-targets-claude-code-cursor-logins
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

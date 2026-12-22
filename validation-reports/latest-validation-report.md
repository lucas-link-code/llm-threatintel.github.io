# LLM ThreatIntel Validation Report

- Run time UTC: `2026-12-22T09:53:43+00:00`
- Commit SHA: `68b06c670c12dd2444f7beac4992eee45ce0cb9f`
- Mode: `full`
- Validation version: `1.0.0`
- Overall result: `fail`
- Hard failures: `1`
- Warnings: `4`
- Review required: `1`
- Reports checked: `2`
- Reports skipped: `463`
- Reports newly validated: `1`
- IOC duplicates found: `0`
- Source URLs checked: `2`

No files were removed or destructively modified.

## Findings

- **WARN** `post-excerpt-long` `data/posts-index.json` `2026-08-19-hugging-face-autonomous-agent-breach-openai-gpt`: post excerpt is long (911 characters)
- **WARN** `post-tlp-public-warning` `data/posts-index.json` `2026-08-15-taiwan-autonomous-ai-agent-nuclear-attack-hermes-openclaw`: public feed post uses non-clear TLP: TLP:AMBER
- **WARN** `post-tlp-public-warning` `data/posts-index.json` `2026-07-26-nation-state-llm-operationalization-gtig-2026`: public feed post uses non-clear TLP: TLP:AMBER
- **WARN** `post-excerpt-long` `data/posts-index.json` `2026-06-30-cordyceps-cicd-github-actions-supply-chain-vulnerability-june-2026`: post excerpt is long (1205 characters)
- **FAIL** `ioc-shared-infrastructure` `posts/2026-12-22-leaderboardcoup-skills-sh-windows-infostealer.md` `2026-12-22-leaderboardcoup-skills-sh-windows-infostealer`: IOC names a bare shared infrastructure host (cloud storage, CDN, registry, code hosting, PaaS, tunnel, messaging, paste, or shortener apex). Blocking it would break legitimate traffic. Publish attacker-controlled subdomains or specific paths instead: surge.sh
- **REVIEW** `evidence-source-review-required` `posts/2026-12-06-whtns-rat-abuses-codex-antigravity-ai-coding-agents.md` `2026-12-06-whtns-rat-abuses-codex-antigravity-ai-coding-agents`: no source URL was accessible; manual review or alternate evidence is required

## Hard Failure Queue

```text
File: posts/2026-12-22-leaderboardcoup-skills-sh-windows-infostealer.md
Record: 2026-12-22-leaderboardcoup-skills-sh-windows-infostealer
Problem: ioc-shared-infrastructure
Validator finding: IOC names a bare shared infrastructure host (cloud storage, CDN, registry, code hosting, PaaS, tunnel, messaging, paste, or shortener apex). Blocking it would break legitimate traffic. Publish attacker-controlled subdomains or specific paths instead: surge.sh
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

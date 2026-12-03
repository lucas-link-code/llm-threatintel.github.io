# LLM ThreatIntel Validation Report

- Run time UTC: `2026-12-03T01:43:03+00:00`
- Commit SHA: `6ba7b0436976280d419b397f442dadbb1263f54c`
- Mode: `full`
- Validation version: `1.0.0`
- Overall result: `pass`
- Hard failures: `0`
- Warnings: `4`
- Review required: `1`
- Reports checked: `2`
- Reports skipped: `427`
- Reports newly validated: `2`
- IOC duplicates found: `0`
- Source URLs checked: `4`

No files were removed or destructively modified.

## Findings

- **WARN** `post-excerpt-long` `data/posts-index.json` `2026-08-19-hugging-face-autonomous-agent-breach-openai-gpt`: post excerpt is long (911 characters)
- **WARN** `post-tlp-public-warning` `data/posts-index.json` `2026-08-15-taiwan-autonomous-ai-agent-nuclear-attack-hermes-openclaw`: public feed post uses non-clear TLP: TLP:AMBER
- **WARN** `post-tlp-public-warning` `data/posts-index.json` `2026-07-26-nation-state-llm-operationalization-gtig-2026`: public feed post uses non-clear TLP: TLP:AMBER
- **WARN** `post-excerpt-long` `data/posts-index.json` `2026-06-30-cordyceps-cicd-github-actions-supply-chain-vulnerability-june-2026`: post excerpt is long (1205 characters)
- **REVIEW** `evidence-url-review` `posts/2026-12-03-perplexity-autonomous-ai-agent-bedrock-credential-theft.md` `2026-12-03-perplexity-autonomous-ai-agent-bedrock-credential-theft`: 1 source URL(s) require review

## Human Review Queue

```text
Report: 2026-12-03-perplexity-autonomous-ai-agent-bedrock-credential-theft
Problem: evidence-url-review
Validator finding: 1 source URL(s) require review
Recommended options:
[ ] Keep report and add/confirm valid source
[ ] Add manual evidence override
[ ] Rewrite report with supported claims only
[ ] Mark report as unverified
[ ] Remove report from feed after Lucas approval
```

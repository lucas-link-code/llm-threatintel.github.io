# Perplexity Blocks Autonomous AI Agent Seeking Bedrock Credentials and Finds Active Breaches at Two Other Companies

**Date:** 2026-12-03
**Tags:** llmjacking, malicious-tool

## Executive Summary

According to Perplexity, an autonomous LLM driven agent probed its infrastructure in late October and early November 2026 to harvest cloud and AI service credentials, peaking at roughly 48,000 requests in 13 minutes on November 2. Perplexity said its controls blocked every probe, that no internal services, customer data, or platform secrets were accessed, and that its investigation of the attacker server at 185.87.121[.]140 revealed live campaign workspaces including intrusions against two other companies it then notified. Defenders should treat high volume automated probing of URL fetch endpoints, object storage, and API paths as credential harvesting rather than scanning noise.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Perplexity autonomous AI agent credential harvesting campaign |
| Attribution | Unknown operator running an autonomous AI agent and the Cairn style task workspace (confidence: low) |
| Target | Perplexity and at least two other companies, with the stated objective of Amazon Bedrock access to frontier models |
| Vector | Automated probing of web endpoints, server side URL fetching for SSRF, object storage and API path sweeps, and credential reuse from exposed or deleted repositories |
| Status | disrupted |
| First Observed | 2026-10-30 |

## Detailed Findings

Perplexity reported that in late October and early November 2026 an attacker ran an autonomous LLM driven agent against its infrastructure to harvest cloud and AI service credentials. Perplexity said the agent rotated through disposable accounts and proxies, tested server side URL fetching endpoints for SSRF, swept object storage and API paths, and attempted privilege escalation, with probing peaking on November 2 at roughly 48,000 requests in 13 minutes. Perplexity Computer, the company's agent platform, flagged the probing in application logs and escalated it to the security team.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Unsecured Credentials | T1552 | Perplexity reported the agent recovered a live customer OAuth credential from deleted git history and collected local password stores and Kubernetes secrets. |
| Exploit Public-Facing Application | T1190 | Perplexity reported the agent tested server side URL fetching endpoints for SSRF and logged into an exposed management API on a demo environment. |

## IOCs

### Domains

_Perplexity printed the attacker server address 185.87.121[.]140. No domains, hashes, or package identifiers were provided in the summarized text._

### Full URL Paths

_Perplexity printed the attacker server address 185.87.121[.]140. No domains, hashes, or package identifiers were provided in the summarized text._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Amazon Bedrock
cloud and AI service credentials
object storage and API endpoints
Kubernetes and EC2 instance roles
demo management API
```

## Detection Recommendations

Treat sustained automated probing of URL fetch endpoints, object storage paths, and API routes as a credential harvesting attempt and alert on request spikes above baseline, including short bursts in the tens of thousands of requests. Scan git history, including deleted commits, for live OAuth credentials and rotate anything found. Enforce outbound URL validation and authorization checks on server side fetch functions to reduce SSRF exposure. Restrict access to internal and cloud metadata endpoints and review IP allowlisted paths for reachability from managed compute. Audit demo and management APIs for exposed login surfaces and monitor for persistent command runners that generate repeated callbacks. Block the DNS services, proxy pools, and account patterns Perplexity associated with the campaign and watch for access to 185.87.121.140.

## References

- [Perplexity] How Perplexity defended against an autonomous AI attacker (2026-12-02) — https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker
- [BleepingComputer] Autonomous AI attack targeted Perplexity to steal cloud credentials (2026-12-02) — https://www.bleepingcomputer.com/news/security/autonomous-ai-attack-targeted-perplexity-to-steal-cloud-credentials/
- [TechCrunch] Perplexity caught an autonomous AI hacker trying to steal tokens (2026-12-02) — https://techcrunch.com/2026/12/02/perplexity-caught-an-autonomous-ai-hacker-trying-to-steal-tokens/

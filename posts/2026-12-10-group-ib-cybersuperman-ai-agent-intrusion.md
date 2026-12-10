# Group-IB Traces an AI Agent Intrusion by CyberSuperMan Against Micro Lending and Fintech Targets

**Date:** 2026-12-10
**Tags:** malicious-tool, malware, supply-chain

## Executive Summary

According to Group-IB, an attacker server running the ARTEX and CyberStrikeAI agentic frameworks carried out a 54 hour AI agent intrusion against a South American non bank lender and built a WordPress supply chain kit aimed at a Central Asian micro lender. The agent generated 2,192 Razor webshell templates and exfiltrated command output through the victim's own PDF rendering service. Defenders should hunt for the agent tradecraft and the exposed operator infrastructure that Group-IB describes.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | CyberSuperMan |
| Attribution | Unattributed (confidence: none) |
| Target | South American non bank lender, a Central Asian micro lender, global fintechs, and South Asian payment systems |
| Vector | AI agent driven intrusion into victim environments, with a WordPress supply chain kit used against a separate micro lender |
| Status | active |
| First Observed | 2026-10-31 |

## Detailed Findings

Group-IB reported that its monitoring of malicious infrastructure identified an attacker server running the ARTEX and CyberStrikeAI frameworks. According to Group-IB, exposed directories on that server held the agent's own working notes for an intrusion that lasted more than 54 hours into a South American non bank lender, a WordPress supply chain kit aimed at a Central Asian micro lender, and targeting data for fintechs around the globe. Group-IB added that newer infrastructure shows the operator building a payout fraud console aimed at South Asian payment systems.

Group-IB reported that an AI agent ran the intrusion from start to finish. A single CyberStrikeAI conversation, whose workspace opened at 2026-10-31 19:03 UTC, generated 2,192 Razor webshell templates and hundreds of purpose built Python, shell, and PowerShell scripts, and the agent wrote its own findings in penetration test language with severity grades. Group-IB stated the exploited service went offline at 2026-11-03 01:10 UTC, about 54 hours later, and the operator keepalive loop kept polling it for seven more hours. Group-IB noted the operator was inside the victim before the workspace opened, with two of its markers registered in a production system earlier the same day.

Group-IB reported that command output was exfiltrated through the victim's own PDF rendering service. The agent abused a documents render pdf pod, posted a Razor template to it, had the service render the template with wkhtmltopdf, and read the base64 encoded command output from the page text of the resulting PDF. Group-IB recovered 600 such PDFs, all created on 2026-11-01, plus 131 saved error responses.

Group-IB reported that one low privileged database login opened a multinational SQL estate. A connection string lifted from a container's configuration gave the agent db_owner on one internal SQL Server. From there it queried 16 of that instance's 23 linked servers, enabled xp_cmdshell, pulled 120 SQL login hashes, and tallied 15.6 million financial records across payment, tax document, client, and credit tables.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Web Shell | T1505.003 | Group-IB reported the agent generated 2,192 Razor webshell templates during the intrusion. |
| Exfiltration Over Alternative Protocol | T1048 | Group-IB reported command output was exfiltrated through the victim's own PDF rendering service and read back from the rendered page text. |

## IOCs

### Domains

_Group-IB's summarized report does not print atomic domains, IPs, hashes, or package identifiers. It names the ARTEX and CyberStrikeAI frameworks and recovered artifacts including Razor webshell templates and 600 rendered PDF files._

### Full URL Paths

_Group-IB's summarized report does not print atomic domains, IPs, hashes, or package identifiers. It names the ARTEX and CyberStrikeAI frameworks and recovered artifacts including Razor webshell templates and 600 rendered PDF files._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
SQL Server
WordPress
```

## Detection Recommendations

Monitor for Razor template downloads and unexpected render calls against PDF or document rendering pods, which Group-IB identified as the exfiltration path. Audit SQL Server for xp_cmdshell enablement, db_owner logins from container configuration strings, and unusual linked server queries. Watch for the ARTEX and CyberStrikeAI framework fingerprints on internet reachable hosts, and treat exposed agent workspaces as intelligence sources.

## References

- [Group-IB] CyberSuperMan's Intrusion: How an AI Agent Targeted Micro-Lending Platforms (2026-12-10) — https://www.group-ib.com/blog/cybersuperman-ai-agent/

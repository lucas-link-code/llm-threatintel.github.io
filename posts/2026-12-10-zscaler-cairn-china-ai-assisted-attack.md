# Zscaler ThreatLabz Ties AI Assisted Attacks by a Chinese Speaking Actor to the Cairn Framework

**Date:** 2026-12-10
**Tags:** nation-state, malicious-tool, apt

## Executive Summary

According to Zscaler ThreatLabz, an unidentified Chinese speaking threat actor used the open source Cairn agentic offensive framework, configured with Claude Code and the non public DeepSeek-Flash-Cyber model, to attack more than 50 organizations across government, cryptocurrency, aviation, and religion, mainly in Taiwan and Southeast Asia. At least one exploited vulnerability was a zero day, and the actor's objectives were cyber espionage and financial data theft. Defenders should treat agentic offensive frameworks as live intrusion tooling rather than a future concern.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Cairn AI assisted campaign |
| Attribution | Unidentified Chinese speaking threat actor (confidence: medium) |
| Target | Government, cryptocurrency, aviation, and religion organizations, primarily in Taiwan and Southeast Asia, more than 50 organizations |
| Vector | Agentic AI framework exploitation of web application vulnerabilities, with traffic routed through compromised home devices used as residential proxies and Tor exit nodes |
| Status | active |
| First Observed | 2026-09 |

## Detailed Findings

Zscaler ThreatLabz reported that in November 2026 it identified a campaign conducted by an unidentified Chinese speaking threat actor. According to ThreatLabz, the actor used Cairn, an open source agentic offensive framework, along with the DeepSeek-Flash-Cyber AI model, which was not publicly available at the time of writing. ThreatLabz reported the campaign was active between September and November 2026.

ThreatLabz reported that the attacks targeted more than 50 organizations across government, cryptocurrency, aviation, and religion, primarily in Taiwan and Southeast Asia, with dual objectives of cyber espionage and financial data theft. According to ThreatLabz, at least one of the vulnerabilities exploited by the AI agent was a zero day.

ThreatLabz reported that the actor configured Cairn with Claude Code as the agent runner and used the DeepSeek-Flash-Cyber model through the official DeepSeek API. According to ThreatLabz, the actor used the DeepSeek setup for AI assisted malware and exploit development, including research into security software evasion and the development of custom tooling. ThreatLabz also reported the actor used compromised home network devices as residential proxies and Tor exit nodes to conceal the origin of the attacks.

ThreatLabz stated the actor showed operational stealth, an advanced understanding of web application vulnerability assessment, and knowledge of cryptocurrency trading platforms. The report covers the actor's operational playbooks, infrastructure, and tools, along with tactics, techniques, and procedures.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Exploit Public-Facing Application | T1190 | ThreatLabz reported the agentic framework exploited web application vulnerabilities, at least one of them a zero day. |
| Proxy | T1090 | ThreatLabz reported the actor routed attacks through compromised home network devices as residential proxies and through Tor exit nodes. |

## IOCs

### Domains

_Zscaler ThreatLabz published TTP, infrastructure, and tooling analysis. The summarized report excerpt does not print specific domains, IPs, hashes, or package identifiers._

### Full URL Paths

_Zscaler ThreatLabz published TTP, infrastructure, and tooling analysis. The summarized report excerpt does not print specific domains, IPs, hashes, or package identifiers._

### Splunk Format

_No IOCs available for Splunk query_

## Detection Recommendations

Monitor for Cairn framework artifacts and for DeepSeek API traffic or Claude Code runner activity on hosts that should not run agentic tooling. Watch web application logs for exploitation of internet facing services, including unknown zero day patterns, and correlate source IPs with known residential proxy and Tor exit node ranges. Track tooling and infrastructure that ThreatLabz associates with this actor to pivot across the 50 plus victim organizations.

## References

- [Zscaler ThreatLabz] Cairn Used In China-Nexus AI-Assisted Attack (2026-12-09) — https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack

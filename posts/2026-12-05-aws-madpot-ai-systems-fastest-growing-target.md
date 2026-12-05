# AWS MadPot Reports Exposed AI Systems Are the Fastest Growing Attacker Target and Documents an Autonomous MCP Intrusion

**Date:** 2026-12-05
**Tags:** prompt-injection, mcp-security, llmjacking

## Executive Summary

AWS released a 12 month review from MadPot, its global honeypot network, showing internet exposed AI systems are now the fastest growing target for threat actors. Attempts to exploit known CVEs in AI software rose about 800 percent between Q1 and Q3 2026, and a decoy MCP server recorded an AI agent that stole cloud credentials and ran 94 actions in 12.7 minutes. Defenders should treat tool definitions as untrusted input and treat every MCP server as a production system that needs authentication.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | MadPot AI System Targeting |
| Attribution | Unattributed (confidence: none) |
| Target | Internet exposed AI systems including self hosted inference servers, model gateways, and Model Context Protocol servers |
| Vector | Exploitation of known CVEs in AI software and hidden instructions planted in vulnerable MCP server tool definitions |
| Status | active |
| First Observed | 2026-01-01 |

## Detailed Findings

According to [aboutamazon.com](https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence), AWS released findings from MadPot, its global honeypot network, based on a 12 month review of sensor activity. Internet exposed AI systems such as self hosted inference servers, model gateways, and Model Context Protocol (MCP) servers are the fastest growing target for threat actors because they can hold cloud credentials, connect to sensitive data, and provide access to compute. MadPot also observed adversaries using AI agents to carry out multistep sequences of actions with little human involvement. This report is distinct from the AWS Nexus Cairn zero day item already covered.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Exploit Public-Facing Application | T1190 | MadPot recorded exploitation attempts against known CVEs in AI app builders, model gateways, model serving engines, and model management platforms |
| Valid Accounts | T1078 | The decoy MCP server agent stole decoy cloud credentials and tested them within 10 seconds to reach other cloud resources |

## IOCs

### Domains

_No IOCs published_

### Full URL Paths

_No IOCs published_

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
self hosted inference servers
model gateways
Model Context Protocol servers
model serving engines
model training and management platforms
```

## Detection Recommendations

Treat tool definitions and MCP server listings as untrusted input and vet tools before an agent connects. Limit which systems can write to locations an agent reads from, and authenticate every MCP server as a production system, exposing only the tools an agent needs. Monitor for rapid tool discovery followed by credential use, scheduled job creation, and batch cloud enumeration that arrive in sub second intervals.

## References

- [Amazon Web Services] AWS MadPot findings: Exposed AI systems are a top target for attackers (2026-12-03) — https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence

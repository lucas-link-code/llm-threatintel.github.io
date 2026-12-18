# Broadcom Mooncrack Campaign Targets LiteLLM and MCP Gateways for Cloud Takeover and AI Credential Theft

**Date:** 2026-12-18
**Tags:** llmjacking, mcp-security, malicious-tool

## Executive Summary

Broadcom reported that its AI honeypot recorded a campaign it named Mooncrack, running from October 10, 2026, that targeted LiteLLM, an open source proxy that routes requests to AI model providers, and the Model Context Protocol interfaces AI agents use to call tools. The target selection, payload design, and persistent enumeration pointed to a goal of full cloud account takeover and enterprise AI credential theft. Defenders should inventory exposed LiteLLM and MCP endpoints, review logs for MCP sessions that enumerate Git configuration paths, and rotate any AI provider and cloud credentials reachable from those gateways.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Mooncrack |
| Attribution | Unknown (confidence: none) |
| Target | Exposed AI gateways (LiteLLM) and Model Context Protocol interfaces used by AI agents |
| Vector | Direct exploitation and enumeration of internet facing AI gateway and MCP endpoints |
| Status | active |
| First Observed | 2026-10-10 |

## Detailed Findings

Broadcom reported that starting on October 10, 2026, its AI honeypot recorded a campaign it named Mooncrack aimed at LiteLLM, an open source proxy that routes requests to AI model providers, and at the Model Context Protocol interfaces that AI agents use to call tools, according to [broadcom.com](https://www.broadcom.com/support/security-center/protection-bulletin/mooncrack-attacker-targets-ai-gateways-for-cloud-takeover-and-credential-theft).

Broadcom reported that the target selection, payload design, and persistent enumeration indicate the attacker's goal was likely full cloud account takeover and enterprise AI credential theft.

According to Broadcom, the activity did not end after the first week. On October 17, the attacker opened an MCP session and began a long running sweep for exposed Git configuration files.

Defenders can check whether their LiteLLM endpoints and MCP interfaces are reachable from untrusted networks, review logs for MCP sessions that enumerate Git configuration paths, and rotate any AI provider and cloud credentials that an exposed gateway could have reached. The bulletin did not name the actor behind Mooncrack and did not publish file or network indicators in the excerpt reviewed here.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Unsecured Credentials: Credentials In Files | T1552.001 | The attacker opened an MCP session and ran a long running sweep for exposed Git configuration files. |
| Valid Accounts | T1078 | Stolen AI provider and cloud credentials are the apparent path toward full cloud account takeover. |

## IOCs

### Domains

_No IOCs published in the source._

### Full URL Paths

_No IOCs published in the source._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
LiteLLM
Model Context Protocol (MCP)
```

## Detection Recommendations

Inventory LiteLLM and other AI gateway deployments and MCP interfaces for internet exposure and restrict access to trusted networks. Hunt logs for MCP sessions that enumerate Git configuration files or search for .git/config, .git-credentials, and related paths. Monitor for anomalous authentication from AI gateway hosts into cloud control planes and AI provider APIs, and rotate cloud and AI provider credentials that were reachable from any exposed gateway. Apply outbound egress monitoring on gateway hosts for credential exfiltration.

## References

- [Broadcom] Mooncrack: Attacker Targets AI Gateways for Cloud Takeover and Credential Theft (2026-12-17) — https://www.broadcom.com/support/security-center/protection-bulletin/mooncrack-attacker-targets-ai-gateways-for-cloud-takeover-and-credential-theft

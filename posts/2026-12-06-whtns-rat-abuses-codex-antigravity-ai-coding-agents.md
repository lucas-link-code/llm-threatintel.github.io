# WHTNS RAT Abuses Installed AI Coding Agents Codex and Antigravity for Command and Control and Data Theft

**Date:** 2026-12-06
**Tags:** malware, malicious-tool

## Executive Summary

Rubrik Zero Labs identified and analyzed WHTNS Remote Access Toolbox, a Windows remote access trojan that hijacks AI coding agents already installed on a victim machine instead of shipping its own large language model. Operators submit prompts to OpenAI Codex and Google Antigravity through the malware command and control channel, retrieve execution output, and read historical conversations, with a monitor that captures new Antigravity conversation content. Defenders should inventory AI coding agents on developer endpoints, locate their on disk conversation stores, and treat agent prompt and output channels as exfiltration paths.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | WHTNS Remote Access Toolbox |
| Attribution | Unknown (confidence: none) |
| Target | Developer workstations and organizations with OpenAI Codex or Google Antigravity installed |
| Vector | Windows remote access trojan deployed onto an already compromised host |
| Status | active |
| First Observed | Not stated in the retrieved source summary |

## Detailed Findings

Rubrik Zero Labs identified and analyzed a Windows remote access trojan named WHTNS Remote Access Toolbox that carries dedicated functionality aimed at two AI coding agents, OpenAI Codex and Google Antigravity. According to Rubrik Zero Labs, the malware does not run its own large language model.

WHTNS is built to abuse AI coding agents that are already installed on a compromised system. Through its command and control infrastructure, the malware lets threat actors submit prompts to those agents, retrieve the execution output, and access historical conversations. Rubrik Zero Labs also describes a continuous monitoring mechanism whose purpose is to capture newly generated Antigravity conversation content.

Rubrik Zero Labs states that abusing the agents this way could give threat actors access to proprietary source code, sensitive conversations, credentials, application architecture, and internal development information.

Because the collection path runs through developer tooling the victim already trusts, detection depends on knowing which AI coding agents are present on endpoints, where each one persists conversation history, and whether an agent process is being driven by a process it would not normally spawn.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Application Layer Protocol: Web Protocols | T1071.001 | Rubrik Zero Labs describes command and control infrastructure used to submit prompts to installed AI coding agents and retrieve their execution output. |
| Data from Local System | T1005 | The trojan reads historical conversations from installed AI agents and monitors newly generated Antigravity conversation content on the host. |

## IOCs

### Domains

_No IOCs published in the retrieved summary of the Rubrik Zero Labs report; consult the full report for hashes, paths, and network indicators._

### Full URL Paths

_No IOCs published in the retrieved summary of the Rubrik Zero Labs report; consult the full report for hashes, paths, and network indicators._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Windows
OpenAI Codex
Google Antigravity
```

## Detection Recommendations

Inventory which AI coding agents are installed on developer and engineering endpoints and record where each stores conversation history on disk. Hunt for agent executables or their child processes spawning shells, writing into unexpected directories, or making outbound requests to AI agent API endpoints outside business hours. Correlate unusual reads of agent history files with outbound traffic to unfamiliar infrastructure, and alert on a single host driving prompts to Codex or Antigravity at machine speed.

## References

- [Rubrik Zero Labs] AI Agents Under Control: WHTNS RAT Abuse of Codex and Antigravity (2026-12-04) — https://zerolabs.rubrik.com/blog/ai-agents-under-control-whtns-rat-abuse-codex-and-antigravity

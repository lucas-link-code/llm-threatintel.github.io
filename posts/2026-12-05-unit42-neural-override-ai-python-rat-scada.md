# Unit 42 Analyzes Neural Override, an AI Powered Python RAT With a SCADA Attack Module

**Date:** 2026-12-05
**Tags:** malware, malicious-tool

## Executive Summary

Unit 42 identified and analyzed Neural Override, a Python based remote access Trojan for Windows controlled through Telegram that contains an AI powered autopilot able to run attacks without attacker input. The malware uses the OpenRouter API to reach large language models and autonomously runs ransomware, distributed denial of service attacks, credential theft, persistence routines, and SCADA commands. Defenders should review Windows hosts for Telegram mediated command and control traffic and for references to the external module scada_commander.py.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Neural Override |
| Attribution | Unknown malware author (confidence: low) |
| Target | Windows systems and supervisory control and data acquisition environments |
| Vector | Python based remote access Trojan distributed as a Windows payload and controlled through Telegram |
| Status | active |
| First Observed | 2026-11-01 |

## Detailed Findings

According to [unit42.paloaltonetworks.com](https://unit42.paloaltonetworks.com/neural-override-ai-telegram-rat/), Unit 42 identified and analyzed Neural Override, a Python based remote access Trojan (RAT) for Windows controlled through Telegram. The code contains an AI powered autopilot that can execute attacks without attacker input and uses the OpenRouter API to access large language models to analyze compromised systems.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Data Encrypted for Impact | T1486 | The framework autonomously runs ransomware based on the AI's recommendations |
| Network Denial of Service | T1498 | The framework autonomously runs distributed denial of service attacks against targets |

## IOCs

### Domains

_No IOCs published. The external module referenced is the filename scada_commander.py, not a published package identifier._

### Full URL Paths

_No IOCs published. The external module referenced is the filename scada_commander.py, not a published package identifier._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Windows
supervisory control and data acquisition systems
industrial control systems
```

## Detection Recommendations

Hunt for Telegram API traffic from enterprise Windows hosts and for Python processes that call the OpenRouter API on endpoints that should not run AI workloads. Watch for the module name scada_commander.py and for the SCADA trigger path noted in the report, and alert on ransomware, persistence, credential theft, and DDoS behavior that correlate to LLM prompted decisions. Unit 42 also referenced CISA advisory AA26-231A on actors using AI to generate exploitation scripts targeting programmable logic controllers.

## References

- [Unit 42] Neural Override: The Evolution of a Python RAT That Uses AI to Plan Its Own Attacks and Target SCADA Systems (2026-12-02) — https://unit42.paloaltonetworks.com/neural-override-ai-telegram-rat/

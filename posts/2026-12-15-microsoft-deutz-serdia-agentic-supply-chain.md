# Microsoft Reports Agentic Offensive Framework Supply Chain Attack on DEUTZ SerDia Updater Hitting Hundreds of Organizations

**Date:** 2026-12-15
**Tags:** supply-chain, malware

## Executive Summary

Microsoft Threat Intelligence reports an agentic offensive framework, potentially an ARTEX derivative, was used to breach the DEUTZ SerDia update channel and push malicious updates that harvested credentials from over a thousand devices across hundreds of enterprises. The operator revised and re delivered the collection script seven times in under two hours. Defenders should identify affected endpoints, contain execution and treat any exposed credentials and sessions as stolen, since removing the payload does not invalidate them.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | DEUTZ SerDia updater supply chain attack |
| Attribution | Unattributed (agentic offensive framework, potentially an ARTEX derivative) (confidence: low) |
| Target | Organizations running DEUTZ SerDia engine diagnostic software |
| Vector | Compromised DeutzUpdateTool updater channel delivering malicious updates |
| Status | active |
| First Observed | 2026-12-02 |

## Detailed Findings

Microsoft Threat Intelligence reported that it investigated a software supply chain attack in early December 2026 that delivered credential stealing malware to endpoints across hundreds of organizations. According to Microsoft, the campaign was initially reported by Field Effect and involved the updater for SerDia, the official engine diagnostic software of German industrial engine manufacturer DEUTZ AG. Microsoft said the actors used an agentic offensive framework, potentially an ARTEX derivative, breached the hosting service for the update channel and pushed a rapidly adaptive series of malicious updates to harvest and exfiltrate credentials.

Microsoft reported that the collection script was revised and re delivered seven times in under two hours. According to Microsoft that pace is consistent with agentic tooling, and each re delivery came through the compromised updater, which let the operator change and re-run collection logic at scale without a new intrusion step.

Microsoft reported that starting 2 December 2026 at 19:00 UTC the official updater at C:\Program Files (x86)\Sontheim\DeutzUpdateTool\DeutzUpdateTool.exe began installing the first beacons, with widespread distribution starting 3 December 2026 at 01:00 UTC. Microsoft said over a thousand devices across hundreds of enterprises were impacted. Microsoft also reported that the official installer has been seen originating from serdia.deutz.com and that deutz.com itself showed no sign of compromise, and that the installed updater pulled updates from deutz-diagnose.de, which the attackers breached to host malicious content and collect the exfiltrated stolen credentials.

Microsoft noted that ARTEX is a formerly open source framework used by multiple unrelated actors, so its use does not by itself link the operation to a single campaign or threat actor. Microsoft advised organizations to identify affected endpoints, contain malicious execution and assess which credentials and sessions may have been exposed, noting that removing the payload alone does not invalidate stolen authentication material and that iterative scripts and naming patterns alone do not prove an agentic framework directed the operation. Microsoft mapped the activity to T1195.002 Compromise Software Supply Chain and T1552.001 Credentials In Files.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Compromise Software Supply Chain | T1195.002 | Attackers breached the DEUTZ update hosting service and pushed malicious updates through the trusted updater |
| Unsecured Credentials: Credentials In Files | T1552.001 | Collection scripts harvested credentials from affected endpoints for exfiltration |

## IOCs

### Domains

```
deutz-diagnose.de
serdia.deutz.com
deutz.com
```

### Full URL Paths

```
https://deutz-diagnose.de/Update-Server/Deutz/scripts/GetContentListWildcard.php
```

### Splunk Format

```
"deutz-diagnose.de" OR "serdia.deutz.com" OR "deutz.com" OR "https://deutz-diagnose.de/Update-Server/Deutz/scripts/GetContentListWildcard.php"
```

### Affected Platforms

```
Windows
DEUTZ SerDia diagnostic software
DeutzUpdateTool
```

## Detection Recommendations

Identify endpoints that ran DeutzUpdateTool.exe after 2 December 2026 19:00 UTC and look for network connections to deutz-diagnose.de and requests to the GetContentListWildcard.php update path. Block and log that host. Microsoft advised that removing the payload does not invalidate stolen authentication material, so rotate every credential and session that passed through affected devices, including sessions tied to SerDia and related engineering tools. Because the collection script was re delivered seven times, review process creation for scripted credential access instead of depending on a single file hash.

## References

- [Microsoft Security Blog] Agentic offensive framework used in software supply chain attack affecting hundreds (2026-12-14) — https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/

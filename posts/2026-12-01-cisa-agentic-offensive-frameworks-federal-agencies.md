# CISA Warns Agentic Offensive Frameworks Are Hitting US Federal Agencies

**Date:** 2026-12-01
**Tags:** malicious-tool

## Executive Summary

CISA warned on December 1, 2026 that attackers are using agentic offensive frameworks (AOFs) such as ARTEX, Cairn, PentAGI, HexStrike, and Cyber Strike AI to target federal agencies' networks. CISA said it had observed numerous AOF incidents as of November 2026 across Federal Civilian Executive Branch agencies, state, local, tribal, and territorial governments, and critical infrastructure organizations. The FBI's November FLASH advisory said ARTEX reduces the time required to chain attack techniques, with some intrusions reaching privileged access in under three hours, and CISA advised securing Internet exposed devices, patching or removing the highest risk flaws, adopting phishing resistant MFA, applying least privilege, and segmenting networks.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Agentic Offensive Framework (AOF) attacks on US federal agencies |
| Attribution | Unknown (confidence: none) |
| Target | US Federal Civilian Executive Branch agencies, state, local, tribal, and territorial governments, and critical infrastructure organizations |
| Vector | Large language model driven offensive automation frameworks |
| Status | active |
| First Observed | 2026-11 |

## Detailed Findings

According to BleepingComputer, CISA warned on December 1, 2026 that attackers are using AI tools to target federal agencies' networks. CISA describes agentic offensive frameworks (AOFs) such as ARTEX, Cairn, PentAGI, HexStrike, and Cyber Strike AI as large language model driven offensive tools designed to automate cyberattacks.

CISA said that as of November 2026 it had observed and responded to numerous incidents involving AOFs in the United States across Federal Civilian Executive Branch (FCEB) agencies, state, local, tribal, and territorial (SLTT) governments, and critical infrastructure organizations. CISA stated that AOFs do not change the tactics, techniques, and procedures threat actors use or the vulnerabilities they target, but they enable actors to operate at greater speed and scale, increasing the number of organizations targeted and the variety of attack paths pursued.

CISA advised federal agencies to secure Internet exposed devices and prioritize patches for the highest risk security flaws or remove systems if patches are not available. It also asked security teams to switch to modern authentication methods and adopt phishing resistant multifactor authentication (MFA), use the principle of least privilege for all accounts, roles, and processes, and segment their networks to limit attackers' ability to move laterally after a breach.

The warning follows advisories and reports from the Canadian Centre for Cyber Security (Cyber Centre), the United Kingdom National Cyber Security Centre's (NCSC-UK), the Google Threat Intelligence Group, and Microsoft regarding a surge of AI enabled cyberattacks. In a November FLASH advisory, the FBI warned that threat actors have been using the ARTEX AI powered penetration testing framework in cyberattacks against organizations worldwide. The FBI said ARTEX significantly reduces the time required to chain attack techniques, with some intrusions progressing from initial targeting to privileged access in under three hours, and enables threat actors with minimal technical expertise to conduct complex, multi target operations simultaneously.

BleepingComputer reported that breaches at the Central Intelligence Agency (CIA), the Office of the Director of National Intelligence (ODNI), and the National Geospatial-Intelligence Agency were linked to threat actors using the ARTEX framework. Days earlier, the European Commission disclosed that attackers breached its EU Academy online learning hub using the ARTEX AI assisted tool.

## IOCs

### Domains

_No IOCs published. The source names the frameworks ARTEX, Cairn, PentAGI, HexStrike, and Cyber Strike AI but prints no domains, URLs, hashes, IPs, or package identifiers._

### Full URL Paths

_No IOCs published. The source names the frameworks ARTEX, Cairn, PentAGI, HexStrike, and Cyber Strike AI but prints no domains, URLs, hashes, IPs, or package identifiers._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
US federal agencies
SLTT governments
critical infrastructure organizations
CIA
ODNI
National Geospatial-Intelligence Agency
European Commission EU Academy
```

## Detection Recommendations

Prioritize patching or removal of Internet exposed systems with the highest risk flaws, since AOFs speed up exploitation of known vulnerabilities. Enforce phishing resistant MFA and least privilege across accounts and roles to blunt the privileged access step the FBI described for ARTEX. Segment networks to contain lateral movement and watch for unusually fast exploitation sequences and simultaneous multi target activity.

## References

- [BleepingComputer] CISA warns of hackers using AI tools to target federal agencies (2026-12-01) — https://www.bleepingcomputer.com/news/security/cisa-warns-of-hackers-using-ai-tools-to-target-federal-agencies/

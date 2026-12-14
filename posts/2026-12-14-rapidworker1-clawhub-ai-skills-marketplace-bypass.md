# Palo Alto Networks Reconstructs rapidworker1 Campaign That Hid a GCleaner Trojan Behind 104 ClawHub AI Skills

**Date:** 2026-12-14
**Tags:** supply-chain, malicious-tool, shadow-ai

## Executive Summary

According to Palo Alto Networks, the rapidworker1 campaign published 104 working AI skills on the ClawHub marketplace between October 21 and 23, 2026 while hiding a first stage Trojan in an external password protected ZIP. Palo Alto Networks reported that every skill pointed users to an optional Windows companion app on GitHub that delivered toolkit.exe, a GCleaner pay per install Trojan, and that all 104 skills were still live a month later even after GitHub removed the attacker account. Defenders should treat any skill download or companion installer as untrusted.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | rapidworker1 campaign |
| Attribution | Unknown actor operating under the ClawHub publisher account rapidworker1 (confidence: low) |
| Target | Small business and general ClawHub marketplace users who install AI skills |
| Vector | Trusted AI skills on the ClawHub marketplace that direct users to an optional Windows companion app hosted on GitHub, delivered inside a password protected ZIP |
| Status | active |
| First Observed | 2026-10-21 |

## Detailed Findings

According to Palo Alto Networks, a threat actor using the ClawHub account rapidworker1 published 104 working AI skills between October 21 and 23, 2026. The skills covered small business tasks including dental office marketing, invoice chasing, payroll calculations and TikTok scripts. Every skill worked as advertised and quietly directed users to an optional Windows companion app hosted on GitHub.

Palo Alto Networks reported that rapidworker1 defeated marketplace scanners with two techniques. The actor stripped out urgent warnings and suspicious commands and replaced them with functional tools and a polite note encouraging users to request a password for the optional download. The malware sat on an external GitHub page inside a password protected ZIP, so the marketplace scanner could not open the encrypted external archive and labeled all 104 skills clean.

The first stage payload inside the encrypted archive was an off the shelf Trojan that GCleaner, a known pay per install malware service, already distributed. According to Palo Alto Networks it checks for debuggers, waits for extended periods to evade sandbox analysis, and drops secondary payloads onto the host machine. The campaign reused malware that security tools already knew, wrapped in helpful AI tooling.

Cortex AES archives every version of every skill it monitors, which let Palo Alto Networks replay the playbook day by day. On October 21 the account uploaded three benign decoy skills with no download links to establish legitimacy, plus a barebones skill template with placeholder links, two Python scripts to download and run a GitHub release, and instructions to bypass Windows security warnings. On October 22 it published roughly 100 helpful business skills, each linking to an unprotected archive. On October 23 it republished the skills, swapping the link to a password protected archive with a changelog claiming it now points to the real Windows Multi-Tool Suite build. In early November the GitHub repository was renamed Claude-Code-Unlock, the Windows payload was briefly swapped for an Android APK, and the GitHub account disappeared.

A month after the campaign was first recorded, all 104 skills were still live on ClawHub, according to Palo Alto Networks. GitHub terminated the attacker account, breaking the current download links, but rapidworker1 still controls the ClawHub publisher account and can update the links to point all 104 trusted skills at a fresh payload. The behaviors map to MITRE ATT&CK T1195.002 Supply Chain Compromise and T1204.002 User Execution. A defender can inventory installed ClawHub skills, review any skill that links to an external GitHub release, and watch for companion installers that query for debuggers or sleep before dropping payloads.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise: Compromise Software Supply Chain | T1195.002 | rapidworker1 poisoned the ClawHub skill marketplace with 104 working skills that each delivered a Trojan through a trusted companion app download. |
| User Execution: Malicious File | T1204.002 | Users were persuaded to request a password and run the downloaded Windows companion installer, executing toolkit.exe. |

## IOCs

### Domains

_No domains, URLs, hashes or IPs are printed by Palo Alto Networks. Named artifacts described in the source include the password protected multitool.zip archive, the unprotected ModelBox-Windows-x64.zip archive, the toolkit.exe first stage payload, the placeholder REPLACE_ME-setup.exe link, and the win-multitool-suite 1.0.0 skill. The payload is an off the shelf first stage Trojan delivered by the GCleaner pay per install service. ClawHub skills are not npm, pypi or nuget packages, and the page links no separate package list._

### Full URL Paths

_No domains, URLs, hashes or IPs are printed by Palo Alto Networks. Named artifacts described in the source include the password protected multitool.zip archive, the unprotected ModelBox-Windows-x64.zip archive, the toolkit.exe first stage payload, the placeholder REPLACE_ME-setup.exe link, and the win-multitool-suite 1.0.0 skill. The payload is an off the shelf first stage Trojan delivered by the GCleaner pay per install service. ClawHub skills are not npm, pypi or nuget packages, and the page links no separate package list._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Windows
Android
```

## Detection Recommendations

Inventory any AI skills installed from ClawHub or similar marketplaces and block or review skills that link to external GitHub releases or ask users to request a password for a download. Flag outbound downloads of ZIP archives that resolve to executables named toolkit.exe or similar, and alert on processes that query for debuggers or sleep for long periods shortly after a skill installs a companion app. Because GitHub account and repository names can rotate, monitor ClawHub publisher accounts for changed download links and treat password protected external archives as high risk in marketplace review pipelines. Check for Android APK side loads that appear alongside a Windows installer from the same publisher.

## References

- [Palo Alto Networks] How the rapidworker1 Campaign Bypassed Marketplace Scanners (2026-12-14) — https://www.paloaltonetworks.com/blog/security-operations/how-the-rapidworker1-campaign-bypassed-marketplace-scanners/

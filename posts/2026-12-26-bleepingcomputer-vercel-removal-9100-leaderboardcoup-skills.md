# BleepingComputer Reports Vercel Removal of 9,100 Malicious AI Skills in LeaderboardCoup Supply Chain Attack

**Date:** 2026-12-26
**Tags:** supply-chain, malware, malicious-tool

## Executive Summary

BleepingComputer reported on 22 December 2026 that Vercel removed 9,100 malicious AI agent skills from the skills.sh directory after a campaign JFrog tracks as LeaderboardCoup flooded the Hot and Trending lists. The skills were designed to deliver Windows malware that steals browser data, cryptocurrency wallets, and Steam and Roblox sessions. Defenders should review shell history for installs from the affected sources and treat the removal as a directory response, because machines where a coding agent already ran a skill require investigation and cleanup.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | LeaderboardCoup |
| Attribution | Unattributed; named by JFrog Security Research and reported by BleepingComputer (confidence: low) |
| Target | Users and coding agents that install skills from skills.sh on Windows |
| Vector | Malicious AI agent skills listed in the skills.sh directory, including surge.sh hosted skills and GitHub repositories ending in -kit |
| Status | partly disrupted |
| First Observed | 2026-12-22 |

## Detailed Findings

BleepingComputer reported on 22 December 2026 that Vercel removed 9,100 malicious AI agent skills from its skills.sh directory after threat actors flooded the top of the rankings. BleepingComputer reported that the skills were designed to deliver Windows malware that steals browser data, cryptocurrency wallets, and Steam and Roblox sessions, and that Vercel removed skills that impersonated popular legitimate skills on the Hot and Trending lists. BleepingComputer reported that Vercel is urging users to check whether source URLs in install commands or shell history match the legitimate hostname and GitHub repository. BleepingComputer described Vercel as an American technology company founded in 2015 that provides cloud infrastructure and tools for websites and web applications, and skills.sh as a directory for reusable skills that extend AI coding agents.

According to BleepingComputer, JFrog detected the campaign after its scanner flagged a malicious skill, and JFrog researchers track the activity as LeaderboardCoup. BleepingComputer reported that the fake skills instructed coding agents to execute a seemingly legitimate diagnostics script that concealed a malware loader, which downloaded an information stealer disguised as a graphics utility. BleepingComputer reported that the stealer targeted browser passwords, session cookies, and cryptocurrency wallet data on Windows systems and could capture screenshots, clipboard contents, system information, and Steam and Roblox sessions.

BleepingComputer reported that the campaign used two distribution channels: 3,778 skills hosted across 33 surge.sh websites and 5,327 skills associated with 448 GitHub repositories with names ending in -kit. BleepingComputer reported that the download count for surge.sh skills was 101 million, although researchers suspect the number was artificially inflated, and that all 3,778 surge.sh skills lacked audit results while many GitHub hosted malicious skills received safe ratings. BleepingComputer reported that Vercel acknowledged its security auditing system failed to flag the malicious content and is working to improve scanning.

According to BleepingComputer, JFrog found that the information stealer uses the EtherHiding technique to retrieve its command and control address from an Ethereum smart contract, giving it resistance to takedowns. BleepingComputer reported that the same smart contract was used in a previously documented information stealer campaign involving fake game cheats hosted on Hugging Face Spaces, suggesting a common origin and continued activity. BleepingComputer reported that Vercel removed and blocked surge.sh sources, is investigating additional GitHub hosted skills, and has introduced a warning for skills that have not been scanned for security.

BleepingComputer reported that Vercel and JFrog recommend reviewing installation sources in shell history against the list of affected sources and removing matches, and reviewing SKILL.md files for instructions that lead to script execution. BleepingComputer reported that where impact is confirmed, users should isolate compromised machines, reset passwords, revoke sessions, rotate API keys and authentication tokens, and move cryptocurrency funds to new wallets created on clean devices.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise: Compromise Software Dependencies and Development Tools | T1195.001 | Malicious skills were distributed through the skills.sh directory that coding agents install from |

## IOCs

### Domains

_BleepingComputer printed dxgibudget.exe as the disguised graphics utility; no domains, URLs, hashes, or IP addresses were printed._

### Full URL Paths

_BleepingComputer printed dxgibudget.exe as the disguised graphics utility; no domains, URLs, hashes, or IP addresses were printed._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Windows
```

## Detection Recommendations

BleepingComputer reported that Vercel and JFrog recommend reviewing installation sources in shell history against the list of affected sources and removing any matches. BleepingComputer reported that users should review SKILL.md files for instructions that lead to script execution. BleepingComputer reported that where impact is confirmed, users should isolate compromised machines, reset passwords, revoke sessions, rotate API keys and authentication tokens, and move cryptocurrency funds to new wallets created on clean devices.

## References

- [BleepingComputer] Vercel removes 9,100 malicious AI skills stealing Windows credentials (2026-12-22) — https://www.bleepingcomputer.com/news/security/vercel-removes-9-100-malicious-ai-skills-stealing-windows-credentials/

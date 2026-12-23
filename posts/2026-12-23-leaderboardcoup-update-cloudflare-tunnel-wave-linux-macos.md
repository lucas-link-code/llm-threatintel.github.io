# LeaderboardCoup Update: New Cloudflare Tunnel Wave, Linux and macOS Reporting, and Removal of 9,100 Skills

**Date:** 2026-12-23
**Tags:** supply-chain, malware

## Executive Summary

JFrog Security Research reported on 22 Dec 2026 that the LeaderboardCoup campaign remained active after placing about 10,000 malicious skills on the skills directory, including 3,778 skills on free Surge sites and 6,247 skills in GitHub repositories, with a new wave using Cloudflare tunnel hosts and a loader that reports Linux and macOS machine details. JFrog reported that the Surge skills are no longer listed and the GitHub repositories are gone, but new repositories reached the Hot list within hours, so defenders should audit agent skills for install time script execution and check endpoints for the dxgibudget infostealer and related loader behavior.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | LeaderboardCoup |
| Attribution | Unattributed; JFrog did not name an actor (confidence: low) |
| Target | Developers and AI coding agent users who install skills listed in the skills directory |
| Vector | Malicious agent skill Markdown that instructs the agent to run an install script, which unpacks a hidden payload |
| Status | active |
| First Observed | 2026-12-21 |

## Detailed Findings

JFrog Security Research reported on 21 Dec 2026 that the LeaderboardCoup campaign used more than 8,000 malicious skills on the skills directory to deliver a Windows information stealer, and reported on 22 Dec 2026 that the campaign was still ongoing with new skills, new hosting and a new loader build. JFrog reported about 10,000 malicious skills in total: 3,778 fake skills on 33 free Surge sites with about 101 million installs, and 6,247 skills in 488 GitHub repositories with names ending in kit. JFrog reported that it read the helper file in 349 repositories covering 4,628 skills and every one carried the loader, while 139 repositories were deleted before checking but matched the same pattern. JFrog did not attribute the campaign to a named actor.

JFrog reported that each skill tells the coding agent to run a script on install, and that the script unpacks a hidden payload which downloads and runs a Windows executable. JFrog reported that the executable is a two stage infostealer called dxgibudget that steals browser passwords and cookies, wallet extension data, Steam and Roblox sessions, and reads its server address from an Ethereum smart contract. JFrog reported that builds before 11:57 UTC on 21 Dec did nothing on macOS and ordinary Linux, and that from then on the 345 repository variant and the newest build still ran no stealer there but reported machine details to the operator.

According to JFrog, the 22 Dec update named a GitHub repository with about 460 skills, including,, nx and, that was first seen on 22 Dec and whose account returned 404 the same day. JFrog reported that 16 Cloudflare tunnel hosts with 29 skills each and 464 skills in total took the top of the Hot list, and that the same lure appeared on three other free tunnel services. JFrog reported that all of those tunnel hosts were offline within hours.

JFrog reported that the operator published malicious versions of popular skills already on the directory under the names developers look for, and that the top of the Trending (24h) and Hot lists was almost entirely filled with campaign skills. JFrog reported that the number one trending skill was part of the campaign at the time of writing.

JFrog reported that skills directory security audits did not stop the attack because most malicious skills were unscanned and many scanned skills were not detected. JFrog reported that the built in audits from Gen Agent Trust Hub, Socket and Snyk run after a skill's first install, that none of the 3,778 Surge skills had an audit result, and that on GitHub kit skills Gen Agent Trust Hub rated all but 5 safe or suspicious, Socket rated 628 malicious and Snyk rated 2,117 malicious. JFrog reported that a malicious rating changed nothing visible because the skills remained listed and ranked, and that a repository created on 21 Dec with a confirmed dropper was rated safe by all three scanners.

JFrog reported that its skill scanner rated the original skill malicious with 0.96 confidence and five findings, including mandatory script execution, a hidden payload, a hard coded external host, faked success and a combined chain. JFrog reported that the skills are flagged by JFrog's skill scanner and blocked with Xray's malicious policies.

JFrog reported that the Surge skills are no longer listed on the skills directory and that the GitHub repositories are gone, while many kit skills remain listed in Trending and Hot but cannot be installed. JFrog reported that the attack is still ongoing and that new GitHub repositories reach the Hot list within hours of creation. JFrog reported that the remaining relay hosts and payload hosts are a risk for anyone who installed during the exposure windows.

JFrog reported that on 23 Dec it checked a repository that published 17 clean skills and added the loader to all 17 about two hours later, and that one skill still showed three passing audits more than two and a half hours after the change. According to JFrog, that build is Windows only again, drops a new executable encrypted inside the skill, masquerades as a legitimate Windows process, excludes its folders from Defender, and takes orders over WebSocket on port 406.

JFrog reported that the loader builds a relay list from two hard coded Cloudflare tunnels and a list fetched from a Surge site, and that requests carry a custom client header. JFrog reported that on Windows the payload reads the hosts file and deletes lines that mention a hard coded domain if nothing is listening on local port 443, quietly undoing a defender's sinkhole.

JFrog reported that the payload downloads a binary, accepts it only if it inflates to exactly 1,328,128 bytes, appends 2 MB of filler with the hostname and current time so each victim gets a different file hash, saves it under %LOCALAPPDATA% and deletes an older executable. JFrog reported that static analysis with Ghidra, radare2 and Python found two stages: a loader with environment checks and direct system calls, and an in memory stealer that decrypts strings, uses EtherHiding, targets Chromium browsers, wallet extensions, Firefox, Steam, Roblox, clipboard, screen capture and WMI, and avoids VMware, VirtualBox, QEMU and SPICE. JFrog reported that the stealer uploads data as multipart HTTP POSTs with a fixed Chrome user agent and a cookie header, and can run more payloads through powershell, msiexec and rundll32.

JFrog reported that the same Ethereum smart contract address and selector appeared in an earlier campaign it described as Game Cheats, Real Theft: Malware Lures Across 3,500+ Hugging Face Spaces, which used fake game cheat pages on Hugging Face Spaces. JFrog reported that a second set of GitHub kit repositories appeared on 21 Dec with 151 visible skill rows across 15 repositories, and that the Hot list grew from 3,748 to 9,989 within about 40 minutes. JFrog reported that its enumeration at 12:46 UTC found 9,844 distinct skills from 1,127 sources, with 1,668 skills from 32 campaign Surge hosts and 1,200 skills from 100 campaign GitHub kit repositories, close to 29 percent. JFrog reported that the suffix alone is not a safe test because eight other repositories ending in kit were real projects with one to two installs.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise: Compromise Software Supply Chain | T1195.002 | Operator published about 10,000 skills into the skills.sh directory under popular skill names, from surge.sh sites, GitHub -kit repositories and Cloudflare tunnels |
| Credentials from Password Stores: Credentials from Web Browsers | T1555.003 | The dxgibudget.exe payload steals browser passwords and cookies, wallet extension data, and Steam and Roblox sessions |

## IOCs

The source published 46 unique indicators. The full package is [LeaderboardCoup - Massive skills.sh campaign uses 8,000+ 'top rated' malicious skills to deliver a Windows infostealer](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/).

### Domains

_Not listed here. The source published more than 20 unique indicators._

### Full URL Paths

_Not listed here. The source published more than 20 unique indicators._

### Splunk Format

_No IOC query in this report. Use the source list linked above._

### Affected Platforms

```
Windows
macOS
Linux
skills.sh
```

## Detection Recommendations

Audit installed agent skills for Markdown that tells the agent to run a script on install, and treat unreviewed skills pulled from public leaderboards as hostile until the source repository and publisher are confirmed. Run the JFrog skill scanner and block with Xray malicious policies. Search proxy logs for the X-Oxc-Client header value and for requests to Cloudflare tunnel hostnames and Surge relay hosts, while treating the shared tunnel apex as shared infrastructure. Check Windows, macOS and Linux hosts that installed a campaign skill for reporting of machine details to external hosts, for a downloaded binary that inflates to 1,328,128 bytes, for files under %LOCALAPPDATA%, and for WebSocket traffic on port 406. Reset saved browser passwords, cookies, wallet extensions and Steam and Roblox sessions where the payload ran. Confirm skill source repositories still exist, because JFrog reported that the operator reuses popular skill names and rotates repositories within hours.

## References

- [JFrog Security Research] LeaderboardCoup - Massive skills.sh campaign uses 8,000+ 'top rated' malicious skills to deliver a Windows infostealer (2026-12-21) — https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/
- [BleepingComputer] Vercel removes 9,100 malicious AI skills stealing Windows credentials (2026-12-22) — https://www.bleepingcomputer.com/news/security/vercel-removes-9-100-malicious-ai-skills-stealing-windows-credentials/

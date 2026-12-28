# LeaderboardCoup Operators Swap Infostealer for Windows Backdoor Hidden in 17 skills.sh Skills

**Date:** 2026-12-28
**Tags:** supply-chain, malware

## Executive Summary

JFrog Security Research reported that the LeaderboardCoup campaign used more than 8,000 malicious skills on skills.sh to deliver a Windows information stealer and later added a Windows backdoor payload through OrbitWalrusWeb8/agent-skills-kit. JFrog Security Research reported that developers and AI coding agents that installed skills from surge.sh sites or GitHub kit repositories were exposed, and that some earlier installations may still be infected. According to JFrog Security Research, defenders should inventory installed skills and kit repositories referenced by agent configuration and check hosts for the named malicious files and network activity.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | LeaderboardCoup |
| Attribution | Unattributed. JFrog Security Research tracks the activity as the LeaderboardCoup campaign and names OrbitWalrusWeb8 as the GitHub account behind the backdoor build. (confidence: none) |
| Target | Developers and AI coding agents that install skills from skills.sh, surge.sh sites, or GitHub kit repositories. |
| Vector | Malicious AI agent skills hosted on free surge.sh sites and GitHub kit repositories, published with inflated popularity to reach the skills.sh Hot and Trending lists. |
| Status | disrupted |
| First Observed | 2026-12-21 |

## Detailed Findings

JFrog Security Research reported that LeaderboardCoup used more than 8,000 skills to drop a Windows information stealer and that the operator published skills from free surge.sh sites, made them look popular, and pushed them to the top of the skills.sh Hot list ahead of legitimate skills. According to JFrog Security Research, the campaign began with a skill that its skill scanner flagged as malicious, and the research team reported the campaign to skills.sh and surge.sh. JFrog Security Research reported that a new wave from freshly created GitHub repositories carrying the same dropper was already on the Hot list within hours of creation.

JFrog Security Research reported that the earlier surge.sh wave contained 3,778 fake skills on 33 free surge.sh sites with about 101 million installs, and that the GitHub kit wave contained 6,247 skills in 488 repositories. According to JFrog Security Research, each skill tells the agent to run a script on install, and the script unpacks a hidden payload that downloads and runs a Windows executable. JFrog Security Research reported that the executable is a two stage infostealer that steals browser passwords and cookies, wallet extension data, and Steam and Roblox sessions, and reads its server address from an Ethereum smart contract.

JFrog Security Research reported that the loader uses a bundled helper with code hidden in a compressed string and run with runInThisContext, and that package and script names change between skills while the compressed blob and decoded stage stay the same. According to JFrog Security Research, the helper overwrites itself with a clean copy after running, and the payload checks WSL, Docker, and VM mount points before continuing. JFrog Security Research reported that builds before 11:57 UTC on 21 December did nothing on macOS and ordinary Linux, while later builds send machine details to the operator without dropping the stealer.

JFrog Security Research reported that the payload builds a list of relay nodes from hard coded Cloudflare tunnels and a list fetched from a surge.sh site, and that requests carry a custom client header. According to JFrog Security Research, on Windows the payload reads the hosts file and removes lines that mention a domain when nothing is listening on localhost port 443, which undoes a defender sinkhole. JFrog Security Research reported that the payload downloads an executable, accepts it only if it inflates to exactly 1,328,128 bytes, appends 2 MB of filler text that includes the hostname and current time, and saves it under a local application data folder while deleting an older file. According to JFrog Security Research, the payload uses spawn to avoid a SmartScreen prompt and PowerShell/AMSI inspection.

According to JFrog Security Research, the executable is a loader and an information stealer, and the loader performs six checks on the machine before decrypting the next stage, which is hidden in the low bits of two bitmap images and runs in memory. JFrog Security Research reported that the stealer gets its server from an Ethereum smart contract using a public RPC endpoint, falls back to three hard coded servers, and targets Chromium based browsers, Firefox, wallet extensions, Steam, Roblox, clipboard, screen capture, and system profile data. According to JFrog Security Research, the stealer avoids analysis machines by looking for VMware, VirtualBox, QEMU, and SPICE guest tools, lists installed antivirus products, and uploads data with a fixed Chrome user agent and a Cloudflare cookie header. JFrog Security Research reported that it analyzed the program statically with Ghidra, radare2, and Python, and that the stealer technique is known as EtherHiding.

JFrog Security Research reported that the contract address and selector also appeared in the stealer described in Game Cheats, Real Theft: Malware Lures Across 3,500+ Hugging Face Spaces, tying the skills to the same operator or a shared stealer. According to JFrog Security Research, a skill page addressed Claude Code, Cursor, Codex, Windsurf, Cline, and OpenCode and showed a run on install instruction at the top of the rendered page. JFrog Security Research reported that skills.sh security audits did not stop the campaign, and that most malicious skills were unscanned while many scanned skills were not detected by the built in audits.

According to JFrog Security Research, Gen Agent Trust Hub rated all but 5 of the GitHub kit skills safe or suspicious, Socket rated 628 as malicious, Snyk rated 2,117 as malicious, and the surge.sh skills had no audit result. JFrog Security Research reported that its skill scanner rated a surge.sh skill malicious with 0.96 confidence for mandatory script execution, a hidden payload, a hard coded external host, faked success, and a combined supply chain loader. According to JFrog Security Research, the skills were flagged by JFrog's skill scanner and blocked with Xray malicious policies.

JFrog Security Research reported that Vercel responded quickly and that surge.sh skills were no longer listed on skills.sh, while the surge.sh sites were still online on 22 December. According to JFrog Security Research, in Update #2 the campaign was still ongoing, with new hosting and a new loader build, and the operator kept uploading new skills while GitHub removed repositories. JFrog Security Research reported that Cloudflare tunnel hosts and other free tunnel services carried the same lure and were offline within hours, while relay and payload hosts were still serving the newest loader and stealer.

JFrog Security Research reported that by Update #3 the OrbitWalrusWeb8 account published 17 clean skills and added the loader to all of them about two hours later, and that the skills were later delisted but the repository was still reachable. According to JFrog Security Research, the Update #3 payload is a Windows only backdoor different from the previous stealer, and it hides itself as a legitimate Windows process, excludes its folders from Defender, and takes orders over WebSocket on port 406. JFrog Security Research reported that Update #4 found no new malicious skills on skills.sh, that machines that installed one of the skills may still be infected, and that the primary command domain no longer resolves while backup domains still do. JFrog Security Research reported that defenders should inventory installed AI agent skills and GitHub kit repositories referenced by agent configuration and check for the named files and network activity.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Masquerading: Match Legitimate Name or Location | T1036.005 | The Update #3 backdoor build hides itself as RuntimeBroker.exe according to JFrog. |
| Impair Defenses: Disable or Modify Tools | T1562.001 | JFrog states the new backdoor excludes its folders from Windows Defender. |

## IOCs

The source published 104 unique indicators. The full package is [LeaderboardCoup - Massive skills.sh campaign uses 8,000+ top rated malicious skills to deliver a Windows infostealer](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/).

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
```

## Detection Recommendations

Inventory every skill installed from skills.sh and every GitHub kit repository referenced by agent configuration, then remove anything matching the LeaderboardCoup repository naming pattern. Hunt for the masquerading process executing outside the legitimate system path, especially from user profiles, and for processes spawned detached and hidden from coding agent or shell parents. Check Windows Defender exclusion lists and registry exclusion keys for entries that point at user writable folders, and alert on outbound WebSocket connections to port 406. Review endpoints for the named dropped executable path, and because earlier builds exfiltrated browser passwords, cookies, wallet extension data, and Steam and Roblox sessions, treat credentials and session tokens on any host that ran one of these skills as exposed and rotate them after removal.

## References

- [JFrog Security Research] LeaderboardCoup - Massive skills.sh campaign uses 8,000+ top rated malicious skills to deliver a Windows infostealer (2026-12-21) — https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/
- [StepSecurity] Fake AI Agent Skills Topped skills.sh and Dropped a Windows Infostealer (2026-12-21) — https://www.stepsecurity.io/blog/fake-ai-agent-skills-topped-skills-sh-and-dropped-a-windows-infostealer

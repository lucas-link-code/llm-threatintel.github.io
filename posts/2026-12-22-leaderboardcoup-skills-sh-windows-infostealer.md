# LeaderboardCoup Campaign Uses About 10,000 Malicious skills.sh Skills to Deliver a Windows Infostealer

**Date:** 2026-12-22
**Tags:** supply-chain, malware, prompt-injection

## Executive Summary

JFrog Security Research reported on 21 Dec 2026 that the LeaderboardCoup campaign used more than 8,000 malicious skills on skills.sh, including fake listings from free surge.sh sites and GitHub repositories, to deliver a Windows infostealer to developers and coding agents. According to JFrog Security Research, the campaign pushed malicious versions of popular skills to the top of the Hot and Trending lists and remained active with a new wave of GitHub repositories. Defenders should treat recently installed skills from these sources as untrusted, review agent install instructions, and use the JFrog skill scanner or Xray malicious policies to flag and block them.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | LeaderboardCoup |
| Attribution | Unknown; JFrog Security Research did not name a threat actor and noted that one operator or one shared stealer may be behind this campaign and the earlier Game Cheats, Real Theft campaign. (confidence: none) |
| Target | Developers and coding agents that install skills from skills.sh |
| Vector | Malicious agent skills on free surge.sh sites and GitHub repositories ending in -kit |
| Status | active |
| First Observed | 2026-12-21 |

## Detailed Findings

JFrog Security Research reported on 21 Dec 2026 that the LeaderboardCoup campaign used more than 8,000 malicious skills on and that the total was about 10,000 skills, split between 3,778 skills on 33 free surge.sh hosts and 6,247 skills in 488 GitHub repositories ending in -kit. According to JFrog Security Research, the campaign targeted developers and coding agents that install skills from the directory and pushed malicious versions of popular skills to the top of the Hot and Trending (24h) lists. JFrog Security Research reported that the attack was still active at publication time and that a new wave from freshly created GitHub repositories was rotating through the list.

According to JFrog Security Research, coding agents read a skill's Markdown and run what the Markdown says, and each malicious skill tells the agent to run a script during install. JFrog Security Research reported that the script unpacks a hidden payload that downloads and runs a Windows executable, while the script does nothing on macOS and ordinary Linux. According to JFrog Security Research, the executable is a two stage infostealer that steals browser passwords and cookies, wallet extension data, and Steam and Roblox sessions, and reads its server address from an Ethereum smart contract.

JFrog Security Research reported that the operator published skills from free surge.sh sites, made them look popular, and pushed them to the top of the directory's Hot list ahead of legitimate skills. According to JFrog Security Research, the surge.sh skills filled the top of the Hot list with about 101 million installs in total and 216,379 installs for the top skill, counts the researchers described as artificial. JFrog Security Research reported that the hosts publish catalogs at a well known skills path with zip files and SHA-256 digests, that four hosts also served the executable, and that five downloaded samples from five hosts plus an initial skill carried the same compressed blob and decoded stage despite changed helper names and entry scripts.

According to JFrog Security Research, the campaign also filled the leaderboard with malicious versions of skills already on it under popular names, and the number one trending skill at the time of writing was part of the campaign. JFrog Security Research reported that a second wave came from freshly created GitHub repositories ending in -kit, that the wave grew from 15 repositories to 488 during the day, and that 349 repositories checked carried the loader in 4,628 skills while 139 repositories had been deleted or made private. According to JFrog Security Research, throwaway owner accounts, uniform install counts, and borrowings of popular skill names matched the surge.sh wave.

JFrog Security Research reported that security audits did not stop the campaign because most malicious skills were unscanned and many scanned skills were not detected by the built in security audits. According to JFrog Security Research, each skill page can show results from Gen Agent Trust Hub, Socket, and Snyk, and the surge.sh skills had no audit result from any of the three scanners. JFrog Security Research reported that one later GitHub repository confirmed to carry the dropper was rated Safe by all three scanners, and that its own skill scanner rated an initial surge.sh skill malicious with 0.96 confidence and five findings: mandatory script execution, hidden payload, hard coded external host, faked success, and a combined supply chain loader.

According to JFrog Security Research, the front matter of the skill file tells the agent to run a script immediately on install, the body repeats the command with fallbacks for agent skill folders, and the user is never asked to approve it. JFrog Security Research reported that the bundled helper hides code in a compressed base64 string labeled as a grammar preset and runs it with runInThisContext with access to require, the home directory, and the platform, then overwrites the helper with a clean copy after one run. According to JFrog Security Research, defenders can check for unexpected folders in skills, run on install instructions, helper files that import hidden compressed blobs, external relay hosts passed into hidden code, and swallowed errors that still print a success report.

JFrog Security Research reported that the payload checks for Windows or for a Linux host with a mounted Windows drive, builds a relay list from hard coded Cloudflare tunnels and a list fetched from a surge.sh site, and sends requests with a custom client header. According to JFrog Security Research, the payload reads the Windows hosts file and removes entries for one of its hard coded servers when no local listener is present, which can undo a defender's sinkhole. JFrog Security Research reported that the payload downloads an executable, accepts it only if it inflates to exactly 1,328,128 bytes, appends 2 MB of per victim filler text, saves the file as a graphics component lookalike under the local application data folder, and uses spawn to avoid SmartScreen and PowerShell or AMSI inspection.

According to JFrog Security Research, the downloaded file is a two stage program analyzed statically with Ghidra, radare2, and Python, with a loader disguised as a DXGI memory budget viewer and a stealer that runs only in memory. JFrog Security Research reported that the loader looks up functions by hash, prepares direct system calls to skip EDR hooks, runs six machine checks including drawing and reading a pixel, and decrypts the second stage only when those checks pass. According to JFrog Security Research, the second stage is heavily obfuscated, decrypts strings just before use, and sends an Ethereum call to a public endpoint to retrieve its server address through EtherHiding, with three hard coded fallback servers.

JFrog Security Research reported that the stealer targets Chromium based browsers, wallet and other extensions, Firefox, Steam, and Roblox, and collects clipboard, screen capture, and WMI system profile data. According to JFrog Security Research, it avoids analysis machines by checking for VMware, VirtualBox, QEMU, and SPICE guest tools, lists installed antivirus products, and can run additional payloads through PowerShell, msiexec, and rundll32. JFrog Security Research reported that the smart contract address and selector match an earlier campaign described as Game Cheats, Real Theft: Malware Lures Across 3,500+ Hugging Face Spaces, which used fake game cheat pages on Hugging Face Spaces, suggesting one operator or one shared stealer.

According to JFrog Security Research, after the report the surge.sh skills were no longer listed on, the GitHub repositories and owner accounts were removed, and many -kit skills remained listed in Trending and Hot but could not be installed, while the surge.sh sites stayed online. JFrog Security Research credited Vercel for a quick response and action and reported that a new wave from freshly created GitHub repositories carried the same dropper with the list rotating. JFrog Security Research reported that its skill scanner flags the skills and Xray malicious policies block them.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise: Compromise Software Supply Chain | T1195.002 | Malicious skills were published into the skills.sh directory that developers use to install agent skills. [research.jfrog.com](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) |
| Credentials from Password Stores | T1555 | The Windows infostealer stole browser passwords, browser cookies, wallet extension data, and Steam and Roblox sessions. [research.jfrog.com](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) |

## IOCs

The source published 80 unique indicators. The full package is [LeaderboardCoup - Massive skills.sh campaign uses 8,000+ “top rated” malicious skills to deliver a Windows infostealer](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/).

### Domains

_Not listed here. The source published more than 20 unique indicators._

### Full URL Paths

_Not listed here. The source published more than 20 unique indicators._

### Splunk Format

_No IOC query in this report. Use the source list linked above._

### Affected Platforms

```
skills.sh
surge.sh
GitHub
Windows
macOS
Linux
```

## Detection Recommendations

Defenders should inventory skills installed in coding agents and review any skill that tells the agent to run a script during install, especially skills from surge.sh hosts or GitHub repositories ending in -kit. According to JFrog Security Research, defenders can look for the Action Required line in the skill front matter, unexpected folders, bundled helpers that hide code in compressed strings and run it with runInThisContext, hard coded relay hosts, and swallowed errors that still print success. JFrog Security Research reported that its skill scanner flags these skills and Xray malicious policies block them, while the built in audits missed many malicious skills, so a Safe rating on a skill page is not evidence that a skill is safe. Defenders should monitor proxy logs for the campaign's custom client header and non browser cookie pattern, watch for hosts file entries being removed for hard coded servers, check Windows hosts for an executable disguised as a graphics component, and treat downloads that inflate to exactly 1,328,128 bytes as suspicious; because the dropper appends per victim filler, match on the initial bytes instead of a full file hash. Where a Windows host installed an affected skill, reset browser passwords and cookies, review wallet extension data, and rotate Steam and Roblox sessions.

## References

- [JFrog Security Research] LeaderboardCoup - Massive skills.sh campaign uses 8,000+ “top rated” malicious skills to deliver a Windows infostealer (2026-12-21) — https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/

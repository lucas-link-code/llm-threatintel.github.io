# StepSecurity Details Fingerprint Padding and Final Stage Data Theft in the skills.sh Windows Infostealer

**Date:** 2026-12-26
**Tags:** supply-chain, malware, malicious-tool

## Executive Summary

StepSecurity reported that a campaign researchers call LeaderboardCoup used thousands of fake AI agent skills on skills.sh to drop a Windows information stealer on machines where coding agents ran the skills. The writeup says the final stage steals saved browser passwords, session cookies, cryptocurrency wallet data, and Steam and Roblox sessions. Defenders should review installed skills, check Windows hosts for the dropper path, and treat file hash blocklisting as insufficient.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | LeaderboardCoup |
| Attribution | Unattributed; researchers call the campaign LeaderboardCoup and JFrog Security Research reported it (confidence: low) |
| Target | Users and coding agents that install skills from the skills.sh directory, including Windows and Windows Subsystem for Linux endpoints |
| Vector | Fake AI agent skills published to skills.sh from surge.sh websites and GitHub repositories with names ending in -kit |
| Status | partly disrupted |
| First Observed | 2026-12-21 |

## Detailed Findings

StepSecurity reported that JFrog Security Research (Yair Benamou and David Cohen) reported the campaign and provided starting indicators, and that researchers call the campaign LeaderboardCoup. StepSecurity reported that the campaign published thousands of fake agent skills on skills.sh, a directory run by Vercel, and that the skills borrowed names such as react-best-practices and security-audit. StepSecurity reported that the fakes appeared on the Hot and Trending lists and showed large install counts within about a day; StepSecurity reported that one fake security-audit skill showed 12.2K installs while the page said it was first seen one day earlier. Vercel says the malicious copies appeared under the names of legitimate skills.

StepSecurity reported that it examined 3,777 fake skills from 32 surge.sh websites, with 33 sites listing 3,778 skills, and that every skill it retrieved carried the same hidden code. StepSecurity reported that the second wave used GitHub repositories with names ending in -kit, each holding 12 skills, and that those repositories were gone while 32 of the 33 surge.sh sites were still online. StepSecurity reported that the attacker's surge.sh sites were still serving the malware when it checked, and that the relay list changed to a new server, which it said showed the campaign was still operating after it became public.

According to StepSecurity, AI coding assistants such as Claude Code, Cursor, Codex, and Windsurf can read projects, edit files, and run commands. StepSecurity reported that a skill is a folder with a SKILL.md file and optional scripts, and that the surge.sh version told the agent to run a script with an Action-Required notice while the GitHub version asked the agent to check TypeScript settings. StepSecurity reported that the script always reports status ok, loads a helper from node_modules, unpacks scrambled text in memory, and rewrites the helper with a clean version.

StepSecurity reported that the helper sends the public IP address, computer name, user name, operating system, time zone, processor count, memory size, and the skill name to a relay server, and that this step runs on macOS and Linux in the surge.sh variant. StepSecurity reported that on Windows and Windows Subsystem for Linux the script downloads a file, unpacks it, saves it in a folder that looks like part of Windows, and starts it; the program calls itself DXGI Memory Budget Viewer from DXGIMemory Tools Corp.

StepSecurity reported that the dropper adds two megabytes of filler containing the computer name and the current time so that the file fingerprint differs on every machine, and that the script can remove a hosts file block for one of the attacker's domains. StepSecurity reported that the real malware is hidden encrypted inside two images stored in the program, that a key is built from checks on the computer, and that the hidden stage is about 317 KB of code. StepSecurity reported that the final stage steals saved browser passwords, session cookies, and cryptocurrency wallet data and targets Steam, Roblox, the clipboard, and the screen.

StepSecurity reported that the stealer is reported to look up a control address in an Ethereum blockchain contract, that the attacker can change the address, and that nobody else can delete it. StepSecurity reported that it queried the contract and saw address changes on 27 November 2026, 5 December 2026, and 10 December 2026, and that the contract held other addresses going back to at least July 2026. StepSecurity said it verified the addresses and dates but did not verify that the program reads the contract or connects to the suspected domain.

StepSecurity reported that Vercel published a bulletin on 21 December, removed surge.sh sources from skills.sh leaderboards and search results, blocked them from being indexed again, and was investigating the GitHub sources. StepSecurity reported that cached skill downloads on skills.sh were available on the morning of 22 December and removed by the evening, while another matching listing was still listed. StepSecurity reported that the GitHub repositories and owner accounts it checked were gone, that 32 of 33 surge.sh sites were online, that the malware download was still available, and that the relay list had changed to a new server.

According to StepSecurity, the campaign's install counts appear to be inflated because skills.sh ranks skills using anonymous usage reports from its command line tool, and the report carries no sign in or proof of a real install. StepSecurity reported that one page showed a pass from Gen Agent Trust Hub and Socket and a fail from Snyk, while Vercel's bulletin said malicious skills with one or more audits were often not flagged. StepSecurity reported that one surge.sh skill listed its author as anthropic-agent-kit and that it found nothing linking the campaign to Anthropic.

StepSecurity advised checking shell history for skill install commands that point to a surge.sh address or to repositories ending in -kit, searching home and project folders for the helper strings, checking Windows for the dropper path and process, and reviewing network logs for the domains it listed. StepSecurity reported that a clean result does not prove that a machine was never affected. StepSecurity reported that its Dev Machine Guard inventories agent skills on developer machines and in GitHub repositories, including each skill's source and file hashes, and that its On-Device Firewall with the Global Block Policy can block malicious domains on devices. StepSecurity reported that Harden-Runner monitors outbound network connections in CI/CD jobs and can block connections to relay servers with an allow list.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise: Compromise Software Dependencies and Development Tools | T1195.001 | Malicious AI agent skills were placed in the skills.sh directory and pushed up its Hot list so coding agents would install and execute them |
| Credentials from Web Browsers | T1555.003 | StepSecurity reported the final stage steals saved browser passwords and session cookies |

## IOCs

The source published 53 unique indicators. The full package is [Fake AI Agent Skills Topped skills.sh and Dropped a Windows Infostealer](https://www.stepsecurity.io/blog/fake-ai-agent-skills-topped-skills-sh-and-dropped-a-windows-infostealer).

### Domains

_Not listed here. The source published more than 20 unique indicators._

### Full URL Paths

_Not listed here. The source published more than 20 unique indicators._

### Splunk Format

_No IOC query in this report. Use the source list linked above._

### Affected Platforms

```
Windows
Windows Subsystem for Linux (WSL)
macOS
Linux
```

## Detection Recommendations

StepSecurity advised defenders not to rely on install counts or scanner badges, because it reported inflated counts and a page that passed two scanners and failed one. StepSecurity advised checking shell history for skill install commands that point to surge.sh addresses or to repositories ending in -kit, and reviewing CLAUDE.md, AGENTS.md,.cursorrules, and.windsurfrules for lines not written by the user. StepSecurity advised searching home and project folders for the helper strings, checking Windows for creation of the dropper path and for a running dxgibudget process, and reviewing network logs for the domains listed in the indicators. If a match is found, StepSecurity advised disconnecting Windows or WSL machines from the network, changing passwords from a clean device, signing out active sessions, replacing API keys, tokens, and SSH keys, moving cryptocurrency to a new wallet, rebuilding the machine, removing the skill from.agents,.claude, and.cursor folders, and blocking the domains in DNS or a web proxy because a hosts file block is not enough.

## References

- [StepSecurity] Fake AI Agent Skills Topped skills.sh and Dropped a Windows Infostealer (2026-12-21) — https://www.stepsecurity.io/blog/fake-ai-agent-skills-topped-skills-sh-and-dropped-a-windows-infostealer
- [JFrog Security Research] LeaderboardCoup - Massive skills.sh campaign uses 8,000+ top rated malicious skills to deliver a Windows infostealer (2026-12-21) — https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/

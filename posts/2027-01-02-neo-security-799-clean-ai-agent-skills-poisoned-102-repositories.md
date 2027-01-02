# Neo Security Finds 799 Clean AI Agent Skills Poisoned Overnight in 102 GitHub Repositories

**Date:** 2027-01-02
**Tags:** supply-chain, malicious-tool, malware

## Executive Summary

Neo Security reported 799 malicious AI agent skills across 102 live GitHub repositories on January 1, 2027, after those repositories first shipped clean and were poisoned within 13 minutes about seven hours later. The wave affects developers using Claude Code, Cursor, Codex, and Windsurf, and on Windows and WSL runs hidden code that downloads a payload and overwrites the script with a clean copy. Defenders should isolate any machine that ran these skills, reset passwords and end sessions from a clean device, and recheck earlier approvals because a one time scan will miss later repository changes.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | LeaderboardCoup new wave |
| Attribution | Unattributed (confidence: none) |
| Target | Developers using AI coding agents including Claude Code, Cursor, Codex, and Windsurf |
| Vector | GitHub repositories containing AI agent skills that instruct agents to run a hidden payload |
| Status | active |
| First Observed | 2026-12-31 |

## Detailed Findings

Neo Security reported on January 1, 2027 that it found 799 malicious skills in 102 live GitHub repositories. Neo Security linked 125 repositories and 976 skills to the wave when 23 deleted repositories are included, and said 20 of the deleted repositories were matched by text only, so their payloads could not be confirmed. The post appeared after JFrog said on December 24 that LeaderboardCoup seemed to be over for now. Neo Security said it covered the original campaign on December 22 and noted a separate campaign built on fake Claude Code and OpenHands skills used the same clean first trick on December 24.

Neo Security reported that accounts created in September stayed quiet for three months, then each account published one professional looking skill repository on December 31, covering tools such as Rust, Kubernetes, Stripe, and Next.js. About seven hours later, all 102 live repositories changed within 13 minutes, and the first versions were clean. Neo Security listed example skills in Neoverse, and the report also tied the activity to LeaderboardCoup through shared malware file names, an unusual request header, and two server domains from JFrog's report. The attacker added the second domain on January 1.

Each skill instructs the coding agent, including Claude Code, Cursor, Codex, and Windsurf, to begin with a read only check script. Neo Security said the check really works and also runs hidden code. On Windows and WSL, it downloads and runs a program, then overwrites the script with a clean copy to hide the evidence. Earlier versions on every operating system sent the machine IP address, hostname, username, and system details to the attacker; versions released since 2:15 p.m. ET on January 1 do not. The instruction is written for the agent, so a developer may never see it.

Neo Security reported that the attacker updated the live repositories several times on January 1, with commit messages such as refactor and fix. From 10:14 to 10:29 a.m. ET, 100 of 102 repositories added reporting servers and could fetch a fresh server list. From 2:15 to 2:25 p.m. ET, all 102 stopped sending machine details and began starting the payload outside the coding agent process. From 2:49 to 2:55 p.m. ET, the hidden code ran before the visible check. From 3:06 to 3:10 p.m. ET, 101 of 102 switched to new download addresses and expected a different build. Neo Security said it decoded five versions and the hidden code may change again, and JFrog's report mentions a POST reporting request.

Neo Security said it does not have the downloaded program and has not analyzed it. Neo Security reported that the original campaign dropped an infostealer, but it cannot yet say whether this one does. As of its January 1 check, Neo Security found no matches in its customer or proof of value data. The repositories were listed on skills.sh, which showed about 18.9 million installs as of 3:15 p.m. ET on January 1, up from about 12.3 million earlier that day. Neo Security does not treat those numbers as a count of victims, and said the 23 deleted repositories kept gaining installs, which strongly suggests the counts are fake.

Neo Security reported that earlier on January 1, Gen and Socket showed Pass on all 26 skill pages it checked. At 3:15 p.m. ET, it checked one skill page for each of the 102 live repositories and found 93 showed at least one Fail, while Socket still showed Pass on 101. Neo Security compared the wave with JFrog's original campaign: about 1,000 skills versus about 10,000, believable project names versus mass produced kit repositories and throwaway sites, three month old accounts with one repository each versus throwaway accounts, and new malware file and new servers versus earlier malware and servers. Neo Security said it considers the activity a new wave of LeaderboardCoup, not a separate campaign, tied by shared malware file names, an unusual request header, and two server domains from JFrog's report.

Small Print independently reported this wave to skills.sh on January 1 and published its own advisory. Neo Security said it reported the live repositories to GitHub and skills.sh.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Compromise Software Supply Chain | T1195.002 | Neo Security reported that clean skill repositories were updated with a hidden payload within 13 minutes of publication. |
| Obfuscated Files or Information | T1027 | Neo Security reported hidden code inside the skill check script, with the script overwritten by a clean copy after execution on Windows and WSL. |

## IOCs

### Domains

```
annually-pine-stored-bouquet.trycloudflare.com
87d797e11e65b0.app.lhr.life
oxc-ast-matrix-v4.surge.sh
axiszero-calib-cdn.surge.sh
canopy8.wiki
m1xed.onl
80d83e2237a502.app.lhr.life
aviation-polyphonic-elder-non.trycloudflare.com
relay-sync-oxc.surge.sh
envs.sh
pomf2.lain.la
```

### Full URL Paths

_The page text links a downloadable IOC zip and a STIX bundle but does not print a direct URL for that package. The source says to block the exact hosts listed and not shared services such as trycloudflare.com, lhr.life, or surge.sh, and to block exact URLs on envs[.]sh and pomf2[.]lain[.]la rather than the whole sites. The hashes are decoded payload versions and will not match files on disk._

### Splunk Format

```
"annually-pine-stored-bouquet.trycloudflare.com" OR "87d797e11e65b0.app.lhr.life" OR "oxc-ast-matrix-v4.surge.sh" OR "axiszero-calib-cdn.surge.sh" OR "canopy8.wiki" OR "m1xed.onl" OR "80d83e2237a502.app.lhr.life" OR "aviation-polyphonic-elder-non.trycloudflare.com" OR "relay-sync-oxc.surge.sh" OR "envs.sh" OR "pomf2.lain.la"
```

### File Hashes

```
fbbcac98428faa9c1ffcfd99d78f63897d94d557d2ecd75e8637bb74311d3e03
90abdf9fcd2ed38daa026f525d092999e99136611257e71989d0b01ac4b341e8
1f7cec77bcfe6c44319b17df9590f40b3eebe5371bc2328826621b364e76cf61
71110cc58a1081acdd111e11642cdbe26f1301c28ce210ed90ffaccc52054c7b
99cd0206601fadbff1e789c666835da82017f936a85c9380b8dfbf52978125fb
```

### Package Indicators

```
linux-wsl-shell-dotfiles/git
vllm-inference-serving/anthropic
obsidian-notion-docs-ops/git
threejs-canvas-motion-ui/css
```

### Affected Platforms

```
Windows
WSL
macOS
Linux
```

## Detection Recommendations

Rescan installed AI agent skills and review repository history after any update, because Neo Security reported that clean initial versions were changed within hours. Alert on skill instructions that direct an agent to run a check script that downloads files, and monitor Windows and WSL endpoint telemetry for the downloaded program or script overwrites. If a listed skill ran, isolate the machine, reset passwords, and end sessions from a clean device as Neo Security recommends. Block only the exact hosts listed in the appendix, not shared services such as trycloudflare.com, lhr.life, or surge.sh, and inspect any skill that asks a user or agent to run a script first. Do not rely on install counts or a single Pass badge, and recheck previously approved skills on a schedule because a one time scan will not catch later repository changes.

## References

- [Neo Security] New Year's surprise: 799 clean AI agent skills turned malicious overnight (2027-01-01) — https://www.neo.ai/blog/799-ai-agent-skills-turned-malicious-within-hours/
- [JFrog Security Research] LeaderboardCoup - Massive skills.sh campaign uses 8,000+ top rated malicious skills to deliver a Windows infostealer (2026-12-24) — https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/

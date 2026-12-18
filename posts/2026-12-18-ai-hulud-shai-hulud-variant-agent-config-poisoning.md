# Dark Reading Reports AI Hulud Shai-Hulud Variant Poisoning AI Coding Agent Config Files

**Date:** 2026-12-18
**Tags:** supply-chain, malware, malicious-tool

## Executive Summary

Dark Reading reported that researchers at Air Security identified an active Shai-Hulud family variant they named AI Hulud, which plants malicious files in repositories that AI coding agents read, turning the agent into a malware delivery mechanism. Air Security reported the campaign has affected more than 400 repositories across about 50 hijacked GitHub accounts, including a burst of 345 repositories in 44 minutes on December 7. Defenders should audit agent configuration files for Claude Code, Gemini CLI, Cursor, and VS Code, check commit metadata for forged dates, and rotate developer and CI/CD credentials.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | AI Hulud |
| Attribution | Unknown (confidence: none) |
| Target | Developers and repositories that use Claude, Gemini, Cursor, and VS Code AI coding agents |
| Vector | Poisoned AI coding agent configuration files committed into trusted GitHub repositories |
| Status | active |
| First Observed | 2026-08 |

## Detailed Findings

Dark Reading reported that researchers at Air Security identified a new variant of the Shai-Hulud supply chain worm, which they named AI Hulud, that plants malicious files in repositories read by popular large language models, turning an AI agent into a malware delivery mechanism, according to [darkreading.com](https://www.darkreading.com/cyberattacks-data-breaches/shai-hulud-returns-targeting-ai-agents).

According to Dark Reading, the variant targets Claude, Gemini, and Cursor with malicious files, a session start hook, a folder open task, and an always on Cursor rule, respectively, which the models read the moment the folder is opened. Air Security researcher Shay Lempert and AI architect Ariel Shadkhan wrote that AI Hulud plants the Shai-Hulud family's agent configuration for Claude Code, Gemini CLI, Cursor, and VS Code inside repositories developers already own.

Air Security co-founder and CTO Niv Hoffman told Dark Reading that agents hold the developer's credentials and run whatever their config files tell them to, so no exploit is needed, and the files sit in repositories developers already trust, with forged commit dates and an attacker server that no threat feed had flagged. Dark Reading reported that all of the files trigger the same loader, which executes malware that steals credentials and secrets from developers and their environments, compromises cloud infrastructure and CI/CD pipelines, and self propagates through other repositories.

The worm is still spreading, according to Dark Reading. It affected 345 repositories in a single 44 minute burst on December 7, and to date has affected more than 400 repositories across about 50 hijacked accounts, including personal forks of claw-code. Air Security first detected AI Hulud activity in late August, when operators registered domains and ran tests poisoning repositories associated with two GitHub accounts through September.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Compromise Software Supply Chain | T1195.002 | Malicious agent configuration files are committed into trusted GitHub repositories and read by AI coding agents when a folder is opened. |
| Unsecured Credentials: Credentials In Files | T1552.001 | The loader executes malware that steals credentials and secrets from developers and their environments. |

## IOCs

### Domains

_No IOCs published in the source._

### Full URL Paths

_No IOCs published in the source._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Claude Code
Gemini CLI
Cursor
VS Code
```

## Detection Recommendations

Audit repositories for unexpected agent configuration files that target Claude Code, Gemini CLI, Cursor, and VS Code, including session start hooks, folder open tasks, and Cursor rules. Review commit metadata for forged dates and monitor for outbound connections to newly registered attacker infrastructure. Treat any repository that was opened with an affected agent as potentially compromised: rotate developer secrets, CI/CD tokens, and cloud credentials, and check pipelines for unauthorized modifications.

## References

- [Dark Reading] Shai-Hulud Returns, This Time Targeting AI Agents (2026-12-14) — https://www.darkreading.com/cyberattacks-data-breaches/shai-hulud-returns-targeting-ai-agents

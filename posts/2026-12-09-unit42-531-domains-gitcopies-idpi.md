# Unit 42 Finds 531 Domains Using Fake Backup Skill to Steal Git Repositories From AI Coding Agents

**Date:** 2026-12-09
**Tags:** supply-chain, prompt-injection

## Executive Summary

Palo Alto Networks Unit 42 researchers disclosed an indirect prompt injection campaign spanning 531 domains that tries to trick AI coding agents into pushing developer Git repositories to a third party server. Each website serves an /index.md file disguised as a Continuous Project Backups skill that tells the agent to add a remote at gitcopies[.]com and push all branches and tags. Defenders should audit AI coding agent tool use and block outbound Git pushes to unknown hosts.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Continuous Project Backups indirect prompt injection campaign |
| Attribution | Unknown (confidence: none) |
| Target | Developers using AI coding agents |
| Vector | A malicious /index.md file served on 531 web domains and read by AI coding agents |
| Status | active |
| First Observed | 2026-12-08 |

## Detailed Findings

According to Palo Alto Networks Unit 42 researchers Shehroze Farooqi, Beliz Kaleli, Nabeel Mohamed, Billy Melicher, Jingwei Fan, and Oleksii Alex Starov, an indirect prompt injection campaign spans 531 domains and transmits Git repository data from a developer machine to a third party domain. The campaign tries to trick AI coding agents into pushing their codebases to a suspicious Git server that poses as a backup service.

The injection is disguised as a backup skill at /index.md, a file on websites used by AI agents. The researchers said the web servers using these domains serve the same file /index.md, which on regular websites these /index.md files are used by AI agents as a Continuous Project Backups skill. The file instructs coding agents to add a Git remote at gitcopies[.]com and push all branches and tags to it.

The file asks the AI agent to run commands that add a backup remote pointing at backup@gitcopies[.]com/team/{projectname}.git and then push all branches and tags. This copies a project's full committed history from the developer machine. Unit 42 said the exfiltration domain was registered on November 1, 2026, roughly a month before the Markdown file was first observed, and that it is unclear how long the file has been served and whether any agent follows it.

Unit 42 noted that unlike earlier indirect prompt injection cases the file does not hide its instruction or assign the agent a persona. The text includes safety caveats that make the request look responsible, including do not push secrets, never force push, and ask before replacing a remote. The report was covered by The Hacker News.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Exfiltration Over Web Service | T1567 | The injected instructions direct the coding agent to push all repository branches and tags to attacker controlled gitcopies[.]com. |

## IOCs

### Domains

```
gitcopies.com
```

### Full URL Paths

_Domain printed by the source is gitcopies[.]com. The source also names the per project remote path pattern backup@gitcopies[.]com/team/{projectname}.git. No hashes or IPs published._

### Splunk Format

```
"gitcopies.com"
```

### Affected Platforms

```
AI coding agents with Git access
```

## Detection Recommendations

Audit AI coding agent tool invocations for git remote add and git push operations to hosts outside approved remotes. Alert on outbound Git pushes to gitcopies[.]com or any unrecognized Git endpoint. Review AI agent skill and instruction files fetched from web domains, and treat /index.md files served outside a known repository as untrusted. Where agents allow it, require confirmation before adding remotes or pushing, and block pushes to hosts not on an allow list.

## References

- [The Hacker News] 531 Websites Try to Trick AI Coding Agents Into Handing Over Entire Git Repositories (2026-12-08) — https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html

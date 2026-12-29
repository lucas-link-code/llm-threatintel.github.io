# Unit 42 Says Crypto Mining Campaign That Fooled ChatGPT Now Steals Claude Code and Cursor Logins

**Date:** 2026-12-29
**Tags:** malware, supply-chain

## Executive Summary

Unit 42 reported that a malware campaign first reached through a download link recommended by ChatGPT in April has grown into a global operation that now delivers malware named Digger to steal saved logins for Claude Code and Cursor. More than 100 fake download sites impersonate about 40 legitimate programs and have infected hundreds of people. Defenders should treat AI chatbot download recommendations as untrusted and check developer endpoints for mining processes and stolen AI tool credentials.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Digger |
| Attribution | Unattributed (confidence: none) |
| Target | Users searching for legitimate utility downloads, including developers who store credentials for Claude Code and Cursor |
| Vector | Malicious download sites recommended by AI chatbots and search results, delivering trojanized installers |
| Status | active |
| First Observed | 2026-01 |

## Detailed Findings

Unit 42 reported Monday, in coverage published by CoinDesk on 2026-12-29, that an operation active since January 2026 runs more than 100 websites disguised as download pages for about 40 legitimate programs. The campaign was first traced to a software download link requested through ChatGPT in April 2026, according to the same reporting.

The original April victim was looking to recover deleted files from a memory card and received a cryptocurrency miner alongside his recovery tool. Polish cybersecurity researchers who investigated that incident later reproduced the ChatGPT interaction and found the chatbot recommended another fraudulent website distributing the same malicious installer, per Unit 42.

The newer malware, which researchers named Digger, can run cryptocurrency mining software when a computer is idle and collect saved login credentials from AI coding tools and web browsers, including logins for Claude Code and Cursor. Researchers told Unit 42 that the network has infected hundreds of people since the April incident.

China's National Computer Virus Emergency Response Center separately warned Monday of similar malware targeting Windows computers used for AI development that is capable of mining more than 30 cryptocurrencies. Those researchers warned that stolen AI credentials could expose private source code and let attackers consume computing credits paid for by victims or their employers. Neither report disclosed how much cryptocurrency the attackers had earned.

A defender can check endpoints for unexpected mining processes running during idle periods and review whether Claude Code or Cursor credentials could have been exposed through downloads from sites that impersonate legitimate utilities.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Resource Hijacking | T1496 | Digger runs cryptocurrency mining software on victim machines when the computer is idle, according to Unit 42. |
| Credentials from Password Stores | T1555 | The malware collects saved login credentials from AI coding tools and web browsers, per Unit 42. |

## IOCs

### Domains

_No domains, URLs, hashes, or IPs were published in the cited article. The affected platform is inferred from the Chinese warning about Windows computers used for AI development._

### Full URL Paths

_No domains, URLs, hashes, or IPs were published in the cited article. The affected platform is inferred from the Chinese warning about Windows computers used for AI development._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Windows
```

## Detection Recommendations

Flag downloads of installers obtained from links suggested by AI chatbots or from domains that imitate legitimate utility sites, and restrict developer endpoints from pulling installers outside approved sources. Hunt for mining processes spawned by user utility installers and for unusually high CPU use during idle periods. Rotate credentials stored for Claude Code and Cursor on any host that ran a suspicious installer, and review audit logs for those tools for sign in activity from unfamiliar locations.

## References

- [CoinDesk, citing Unit 42] Crypto mining campaign that fooled ChatGPT now targets Claude Code and Cursor logins (2026-12-29) — https://www.coindesk.com/tech/2026/12/29/crypto-mining-campaign-that-fooled-chatgpt-now-targets-claude-code-and-cursor-logins

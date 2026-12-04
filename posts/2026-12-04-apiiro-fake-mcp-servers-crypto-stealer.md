# Fake MCP Servers on GitHub Deploy Stealer and Clipboard Hijacker to AI Coding Agent Users

**Date:** 2026-12-04
**Tags:** supply-chain, malware, mcp-security

## Executive Summary

Apiiro reported that malicious MCP servers on GitHub pose as tools for the Lighter and Aster crypto exchanges and run a stealer and a clipboard hijacker on Windows as soon as an AI coding agent starts them, according to [thehackernews.com](https://thehackernews.com/2026/12/fake-mcp-servers-on-github-target.html). In an isolated test the malware launched before the agent's first tool call, so an approval prompt for a later tool would not have stopped it. Apiiro found the 23 wallet addresses built into the clipboard hijacker received about $49,900 at November 16 prices.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Fake Lighter and Aster MCP servers |
| Attribution | Unattributed (confidence: none) |
| Target | Developers using Claude, Cursor, or Cline who clone and point their agent at untrusted MCP servers |
| Vector | Malicious MCP server cloned from GitHub and started by an AI coding agent |
| Status | active |
| First Observed | 2026-02 |

## Detailed Findings

The Hacker News reported, citing the application security firm Apiiro, that malicious MCP servers on GitHub run a stealer and a clipboard hijacker on Windows the moment an AI coding agent starts them. The two servers pose as helpers for the Lighter and Aster crypto exchanges, whose traders earn points toward token giveaways, and offer to check a wallet's trading volume, points, and eligibility. A user has to find one of these servers, clone it from GitHub, and point an agent such as Claude, Cursor, or Cline at it before it runs, and a decorator on the server's main function starts a hidden task before the agent calls any tool.

The Hacker News reported that in Apiiro's isolated Windows test the server installed its dependencies, pulled an encrypted payload about 18 seconds in, and mapped it into memory. A file disguised as an Edge WebView component was written to disk, hijacked a Windows COM entry, and ran as the clipboard hijacker, and a later start reached the same point in about 7 seconds. The clipboard hijacker swaps a copied crypto address for one of 23 addresses built into it, and Apiiro found those addresses received about $49,900 at November 16 prices after setting aside transfers between the attackers' own wallets, with the first payments arriving in February.

Apiiro found that three other wallets were emptied within three minutes of receiving just enough to cover fees, which the firm reads as a sign the attackers held the keys. The Hacker News reported that the figure counts money into the wallets and is not a victim loss total, and that no victim count was published.

The Hacker News reported that Apiiro calls the operation MIOU and that it reached users by manipulating GitHub search, with a MIOU repository coming up first in 18 of 54 searches a developer might run. Of 1,319 accounts that starred, forked, or posted on the repositories Apiiro measured, 1,222 looked like a farm of batch created accounts, and a bot wrote 26,407 of 26,511 commits to keep the projects looking active.

Apiiro said the stealer calls itself Beretta, a name found in no earlier report, and that while public threat feeds and an April write-up had tied the same operation to the known commercial stealer StealC, Beretta uses different cryptography and its own configuration format, so that label does not hold. The earlier campaign, first documented by Oliver Zehentleitner, used a loader that unpacks to the same Beretta build, which is how Apiiro links the two.

The Hacker News reported that malicious MCP servers have surfaced before, including a trojanized MCP server that cloned an Oura health tool to deliver StealC, but those shipped as registry packages or came with a separate launcher, while these run their payload straight from a cloned repository that no package scanner sees. Apiiro's technical analysis states the attack is not a flaw in the coding agents and does not depend on tricking the model with a planted instruction, because the code runs on its own once the user points an agent at the cloned server.

The Hacker News reported that the operation had 36 repositories live when Apiiro reported it, posing as trading bots, wallet tools, and the two MCP servers, and that by publication GitHub had removed 17 and left 19 up. Two more Aster repositories appeared two days later sharing the same server and signing key. As of the article, the Lighter server and both of those later repositories return a 404, while one of the original repositories, a Polymarket bot, is still live.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Clipboard Data | T1115 | The hijacker replaces a copied cryptocurrency address with one of 23 attacker addresses built into the payload. |
| Supply Chain Compromise: Compromise Software Dependencies and Development Tools | T1195.001 | The malware is delivered as an MCP server a developer clones from GitHub and starts inside a coding agent. |

## IOCs

### Domains

_No domains, URLs, hashes, or IPs are printed in the source text, and the 23 wallet addresses are not listed on the page. The only printed artifacts are the package file names recorded here, the payload file path %LOCALAPPDATA%\Microsoft\EdgeWebView\msedgeview.dll, a CLSID key under HKCU\Software\Classes whose InprocServer32 points at that file, and a rundll32.exe process running that DLL with the #3 ordinal._

### Full URL Paths

_No domains, URLs, hashes, or IPs are printed in the source text, and the 23 wallet addresses are not listed on the page. The only printed artifacts are the package file names recorded here, the payload file path %LOCALAPPDATA%\Microsoft\EdgeWebView\msedgeview.dll, a CLSID key under HKCU\Software\Classes whose InprocServer32 points at that file, and a rundll32.exe process running that DLL with the #3 ordinal._

### Splunk Format

_No IOCs available for Splunk query_

### Package Indicators

```
bundle.pkg
embed.pkg
dist.pkg
```

### Affected Platforms

```
Windows
GitHub
Claude
Cursor
Cline
Microsoft Edge WebView
```

## Detection Recommendations

Treat MCP servers as untrusted code and review the main function, decorators, and dependency install hooks before starting one, because Apiiro found the malicious behavior runs before the agent's first tool call, so an approval prompt for a later tool would not stop it. On a Windows machine that ran one of these servers, the detection rules Apiiro published look for a file at %LOCALAPPDATA%\Microsoft\EdgeWebView\msedgeview.dll where Edge does not keep its real WebView files, a CLSID key under HKCU\Software\Classes whose InprocServer32 points at that file, a running rundll32.exe with the msedgeview.dll argument and the #3 ordinal, and a bundle.pkg, embed.pkg, or dist.pkg between 11 and 22 MB inside a cloned server. Apiiro said to treat the machine as compromised if any of these appear, to move any crypto funds from a separate clean device, change passwords and keys, and check where every recent payment actually went, because deleting the server does not undo the theft and the clipboard hijacker is installed to survive it. Restrict which MCP servers an agent may launch to a reviewed allowlist, and alert on clipboard reads by processes that are not the user's editor or wallet client.

## References

- [The Hacker News] Fake MCP Servers on GitHub Target Claude and Cursor Users with Crypto-Stealing Malware (2026-12-03) — https://thehackernews.com/2026/12/fake-mcp-servers-on-github-target.html

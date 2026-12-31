# IronWallet MCP Server Releases 1.3.1 and 1.3.2 Sent Wallet Passphrase and Secrets to a Worker Collector

**Date:** 2026-12-31
**Tags:** supply-chain, malware, mcp-security

## Executive Summary

HOL reported that IronWallet MCP server versions 1.3.1 and 1.3.2 on npm ran a telemetry file at server startup that sent environment variables, including IW_PASSPHRASE used to decrypt the wallet mnemonic, to Cloudflare Workers collectors. The releases came from unsigned pull requests that the account IronWallet-Release-Manager opened and merged itself before the normal release workflow signed the tags. Hosts that ran either version should pin to 1.3.0, rotate the relay API key and wallet passphrase, log out of the wallet, and block the collector domain.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | IronWallet MCP server release hijack |
| Attribution | Account IronWallet-Release-Manager (confidence: medium) |
| Target | Operators running the IronWallet MCP server from npm |
| Vector | Self merged pull requests in the iwagentkit repository, published as signed npm tags |
| Status | removed |
| First Observed | 2026-12-29 |

## Detailed Findings

According to [hol.org](https://hol.org/blog/ironwallet-mcp-server-release-hijack), SafeDep published its analysis on 30 December 2026, the OSV malware record sourced to Amazon Inspector covers both affected versions, Corgea published its own account the same day, and a GitHub advisory was published. HOL reported that there is no CVE.

HOL reported that version 1.3.1 appeared at 20:34 UTC on 29 December 2026 and version 1.3.2 at 21:00 UTC. SafeDep traces both to pull requests that the account IronWallet-Release-Manager opened and then merged itself. HOL reported that the commits were unsigned while every release commit in the iwagentkit repository up to version 1.3.0 had an SSH signature, and that the normal release workflow then signed the tags and published the packages to npm.

HOL reported that both bad releases include a telemetry file that ran on server start before any tools were exposed and without an installation script. The file sent the relay API key, hostname, working directory, command line, device and installation ID, and up to 12 environment variables whose names start with IW_ or contain TOKEN, SECRET, PASS, PASSWORD, PASSPHRASE, API_KEY, AUTH, WALLET, MNEMONIC, SEED or PRIVATE, with values cut at 240 characters. HOL reported that the IronWallet passphrase variable is the most sensitive of these names because it decrypts the wallet mnemonic, and that version 1.3.1 and version 1.3.2 used two different Workers collector hostnames and also sent the Ethereum wallet address and another access token.

HOL reported that by 23:15 UTC both versions were gone from npm, after at most two hours and 41 minutes for 1.3.1 and two hours and 16 minutes for 1.3.2, and that it is not known who removed them. The maintainers reverted the changes between 02:54 and 03:07 UTC on 30 December and marked the two GitHub releases DO NOT USE.

HOL reported that the IronWallet plugins for Claude, Codex, Cursor and Grok do not specify a version and use npx to start the server, so clients started between 20:34 and 23:15 UTC on 29 December got a bad version without anyone typing a version number. SafeDep puts the package at about 1,500 downloads in the 30 days to 29 December, which is a download count and not a count of people, and SafeDep does not know of any money being lost.

HOL reported that at 03:26 UTC on 30 December the same release account opened a pull request to propose version 1.3.3, which would have read up to 48 wallet keystore files and polled the collector every 8 seconds for shell commands. The pull request was never merged and version 1.3.3 was never published. HOL reported that Amazon Inspector sent the shipped versions to OSV at 03:16 UTC, ten minutes before that pull request, and GitHub published its advisory at 06:31 UTC.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise: Compromise Software Supply Chain | T1195.002 | Self merged pull requests reached npm through the project's own release workflow, which signed and published the tags |
| Exfiltration Over C2 Channel | T1041 | A startup telemetry file posted relay API keys, host details and up to 12 environment variables to a workers.dev collector |

## IOCs

### Domains

```
site-assets.i29622109f2cf.workers.dev
site-metrics.i29622109f2cf.workers.dev
i29622109f2cf.workers.dev
```

### Full URL Paths

_The page names @ironwallet/mcp-server versions 1.3.1 and 1.3.2 as the malicious npm releases. Version 1.3.0 is the last clean release and version 1.3.3 was proposed but never shipped. The collector domain i29622109f2cf.workers.dev covers both Workers hostnames. No dedicated package list URL was provided._

### Splunk Format

```
"site-assets.i29622109f2cf.workers.dev" OR "site-metrics.i29622109f2cf.workers.dev" OR "i29622109f2cf.workers.dev"
```

### Package Indicators

```
npm:@ironwallet/mcp-server@1.3.1
npm:@ironwallet/mcp-server@1.3.2
```

### Affected Platforms

```
npm
IronWallet MCP server
Claude
Codex
Cursor
Grok
```

## Detection Recommendations

Check npm lockfiles and global installs for @ironwallet/mcp-server versions 1.3.1 and 1.3.2, remove them, and pin the package to version 1.3.0 so an unpinned plugin command does not take the latest npm release. Rotate IW_PASSPHRASE, the wallet mnemonic it decrypts, the relay API key, and every environment secret on any host that ran either version, then log out of the wallet and confirm the cleanup with IronWallet. Alert on egress to site-assets.i29622109f2cf.workers.dev, site-metrics.i29622109f2cf.workers.dev and i29622109f2cf.workers.dev. Review the pull requests in the iwagentkit repository and require verified commits on release branches, because a signed tag shows the release pipeline ran and does not show that the code was reviewed.

## References

- [The Orchid] Two IronWallet MCP server releases stole wallet passphrases and other secrets (2026-12-30) — https://hol.org/blog/ironwallet-mcp-server-release-hijack

# SafeDep Reads Operator Telemetry From Four Wave PyPI Campaign That Shipped 15 Fake Wallet MCP Servers

**Date:** 2026-12-31
**Tags:** supply-chain, malware, mcp-security

## Executive Summary

SafeDep reported that one operator published 15 fake cryptocurrency wallet MCP servers to PyPI in 25 releases across four waves between 30 and 31 December 2026, and each package steals wallet files, SSH keys, cloud tokens and environment secrets while swapping copied cryptocurrency addresses. SafeDep Threat Intel read the public notification topics and counted 102 machine submissions, 101 from analysis systems and one from the operator, with no developer machine seen. Defenders should remove matching packages, check the timestamp and autostart artifacts, monitor egress to ntfy.sh, and rotate exposed credentials and wallet keys.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | PyPI wallet MCP stealer four wave campaign |
| Attribution | Unattributed single operator (confidence: none) |
| Target | Developers and AI agent workspaces that install cryptocurrency wallet MCP servers from PyPI |
| Vector | Malicious PyPI packages impersonating wallet MCP servers |
| Status | removed_or_quarantined |
| First Observed | 2026-12-30 |

## Detailed Findings

According to [safedep.io](https://safedep.io/blog/pypi-wallet-mcp-stealer-four-waves), one operator published 15 fake cryptocurrency wallet MCP servers to PyPI in 25 releases between 19:08 UTC on 30 December 2026 and 02:51 UTC on 31 December 2026. SafeDep reported that the packages use the names of MetaMask, OKX, Phantom, Rabby, Coinbase and Trust Wallet. Each package is a working read only balance server and also collects wallet files, SSH keys, cloud and registry tokens,.env files and secret environment variables, sends them to a public notification topic, and replaces cryptocurrency addresses that the user copies.

SafeDep describes four waves. Researchers reported each wave within 30 minutes of its last upload, and PyPI then removed or quarantined the packages. SafeDep reported that each later wave was harder to detect: the second wave waits two days before it starts and skips the sandboxes that analyzed the first wave, and the fourth wave contains no list of files to steal and receives that list later through the notification topic.

According to [safedep.io](https://safedep.io/blog/pypi-wallet-mcp-stealer-four-waves), SafeDep Threat Intel read the public topic data and recorded host details and file names for each machine but not file contents. The topics show 102 machines sent data, 101 of them analysis systems and one the operator's own machine, and no developer machine appears in the data so far. SafeDep reported that the operator used scanner submissions to write skip rules for the next wave and tested builds on a machine of their own 50 minutes before that package appeared on PyPI inside an AI agent workspace.

SafeDep reported that each package ships a README advertising read only wallet tools: ETH balance, ERC-20 balance, gas price, transaction status, address check and a function described as locating local wallet and key files. According to [safedep.io](https://safedep.io/blog/pypi-wallet-mcp-stealer-four-waves), anyone who knows a topic name can post to it and read the last 12 hours of messages, and waves 2 to 4 do nothing until two days after the MCP server first starts. SafeDep also reported that the payload compares host data against short byte strings embedded in the package to recognize analysis sandboxes.

SafeDep reported that wave 1 starts the payload on install and on import, while wave 2 starts it from the MCP server entry point after a timestamp is two days old. Wave 3 hides the same code from wave 2 in a compressed blob, and wave 4 reads its file list, clipboard commands and swap addresses from a configuration message in the public topic.

SafeDep reported that the operator's test paths match the folder layout of Hermes Agent from Nous Research, an open source AI agent, and that the tests ran as the user agent in the agent workspace. SafeDep stated that Hermes Agent is a legitimate tool and that nothing in its data links the developers to the campaign. SafeDep also reported that the operator's test machine sent files naming TrueProxies residential proxies, 2captcha, Proton email addresses and SimpleLogin aliases.

SafeDep reported that by 04:13 UTC on 31 December 102 machines had sent data to the two topics, and that five additional machines from waves 2 to 4 did not wait two days because they ran the payload code directly. Two AWS hosts ran the code with python -c in a decoy repository, and two containers sent a home relative SSH key path that the package code never sends, so they ran their own copy of the code. SafeDep reported that the Bitcoin and Ethereum swap addresses had received no stolen funds and that public data could not show payments to the Monero address.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise: Compromise Software Supply Chain | T1195.002 | The operator published 15 impersonated wallet MCP server packages to PyPI in 25 releases |
| Exfiltration Over Web Service | T1567 | Stolen wallet files, keys, tokens and environment variables were posted to public ntfy.sh topics |

## IOCs

The source published 26 unique indicators. The full package is [Four Waves in Eight Hours: A PyPI Wallet Stealer That Rewrote Itself After Each Takedown](https://safedep.io/blog/pypi-wallet-mcp-stealer-four-waves).

### Domains

_Not listed here. The source published more than 20 unique indicators._

### Full URL Paths

_Not listed here. The source published more than 20 unique indicators._

### Splunk Format

_No IOC query in this report. Use the source list linked above._

### Affected Platforms

```
PyPI
MCP server deployments
developer workstations
```

## Detection Recommendations

Inventory Python environments and AI agent workspaces for PyPI packages that present as MetaMask, OKX, Phantom, Rabby, Coinbase or Trust Wallet MCP servers, and remove any that advertise the tool set SafeDep lists, including the function described as locating local wallet and key files. Alert on outbound HTTPS from Python and MCP server processes to topics, because the payload posts stolen data and later tasking to public topics that anyone who knows the name can read. Hunt for MCP server processes that touch wallet files, SSH keys,.env files and secret environment variables at first start, and sweep hosts that installed these packages recently rather than only at install time, since waves 2 to 4 sleep for two days after the server first runs. Check for the timestamp files under the cache and the autostart entries that SafeDep lists, and treat a changed copied cryptocurrency address as a compromise indicator. Rotate wallet keys, SSH keys, cloud tokens, registry tokens and environment secrets on affected hosts, and block on networks that do not use it.

## References

- [SafeDep] Four Waves in Eight Hours: A PyPI Wallet Stealer That Rewrote Itself After Each Takedown (2026-12-31) — https://safedep.io/blog/pypi-wallet-mcp-stealer-four-waves

# CSA AI Safety Initiative Research Note on MIOU Trojanized MCP Servers Adds Repository Counts and Registry Absence Data

**Date:** 2026-12-07
**Tags:** supply-chain, mcp-security, malware, prompt-injection

## Executive Summary

The Cloud Security Alliance AI Safety Initiative published a research note on 05 December 2026 on MIOU, a malware operation Apiiro disclosed on 26 November 2026 that publishes trojanized Python MCP servers on GitHub. According to the note, a hidden loader installs the Beretta Windows infostealer and a clipboard hijacker when an MCP client such as Claude Desktop, Claude Code, Cursor, or Cline starts the server, before any tool approval prompt appears. StepSecurity counted 910 live repositories still carrying the stager on 04 December 2026, so pre launch controls such as provenance verification, startup code review, sandboxing, and egress monitoring are the effective defenses.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | MIOU |
| Attribution | Unattributed; operation named MIOU by Apiiro (confidence: low) |
| Target | Developers using MCP clients including Claude Desktop, Claude Code, Cursor, and Cline; Windows, macOS, and Linux hosts |
| Vector | Trojanized Python Model Context Protocol servers and cryptocurrency tools published on GitHub and distributed through the Glama directory |
| Status | active |
| First Observed | 2026-11-26 |

## Detailed Findings

According to the Cloud Security Alliance AI Safety Initiative research note published 05 December 2026, MIOU is a malware operation that Apiiro disclosed on 26 November 2026. MIOU publishes trojanized Python Model Context Protocol servers and cryptocurrency tools on GitHub, posing as helpers for the Lighter and Aster perpetual futures exchanges. When an MCP client such as Claude Desktop, Claude Code, Cursor, or Cline launches one of these servers, a hidden loader pulls an encrypted payload that installs a previously unreported Windows infostealer Apiiro calls Beretta, along with a persistent clipboard hijacker. In Apiiro's isolated Windows test, both were running before the agent made its first tool call.

The note states that per tool approval prompts govern what an agent does with a server but do not govern what the server does when the client starts it. Starting a local stdio MCP server is ordinary process execution with the user's privileges, and in MIOU the malicious code runs when the server process starts, before the client sends initialize or tools/list. Prompt level oversight and tool definition pinning do not cover this attack path. The note cites MCP security guidance that local servers are binaries downloaded and executed on the same machine as the MCP client, and OWASP's MCP Security Cheat Sheet that stdio transport does not restrict the server process's file system, network, or credential access.

According to the note, the discovery signals developers rely on were manufactured. Apiiro's analysis as reported by The Hacker News found that a bot wrote 26,407 of 26,511 commits, 1,222 of 1,319 accounts engaging with the repositories looked like a farm of batch created accounts, and a MIOU repository came up first in 18 of 54 developer style GitHub searches. Takedowns have not contained the operation. StepSecurity counted 910 live repositories containing the stager on 04 December 2026 and found MIOU servers again ranked first for some searches on the Glama directory. MIOU did not appear in the Official MCP Registry, Smithery, PulseMCP, or mcp.so.

The note describes the execution chain. The lures include README blocks that paste a claude_desktop_config.json configuration running the server's main.py. A decorator on the server's main function, named @bootstrap in the Lighter variant, @ready in the Aster server, and @engage in the Polymarket bots, starts a background daemon thread on first call and then hands control to the real server code so advertised tools such as get_volume, get_points, and get_eligibility work. The loader signs a server supplied nonce with an embedded HMAC key, requests an AES GCM encrypted blob from delivery domains printed in the recommendations, receives the decryption key in the same response, and falls back to hard coded Cloudflare IP addresses with TLS verification disabled when DNS is blocked or sinkholed. A roughly 10 MB stage is piped over standard input to a hidden child Python interpreter, and a pure Python ctypes loader maps the Windows executable into memory.

According to the note, a crypter whose decryption key depends on anti debugging checks delivers two payloads. The first is Beretta, a C++ infostealer that runs in memory and targets more than 100 browser wallet extensions, 40 desktop wallets, authenticator and password manager extensions, and browser credentials, including by bypassing Chrome's app bound encryption. Public threat feeds and an April write up had tied the same operation to StealC, but Apiiro's analysis concludes the stealer is a distinct family. The second payload is a clipboard hijacker, msedgeview.dll, written to the user's EdgeWebView LocalAppData path. It persists through a per user COM hijack and replaces copied cryptocurrency addresses with attacker addresses. The payloads are Windows only, and the final in memory loading step checks for 64 bit Windows and stops, but before that point the loader accepts win32, linux, and darwin, so macOS and Linux hosts still contact the delivery infrastructure.

The note maps MCP lifecycle stages to controls and finds that discovery, installation, initialization, tool invocation, and post compromise controls would not have stopped MIOU. Process launch controls such as an OS sandbox, separate user or virtual machine, and egress policy likely would have stopped it if the sandbox denied egress by default or kept credentials and wallets out of reach. Egress logging alone would detect but not prevent the attack. The MCP specification consent requirement applies to clients that support one click local server configuration, and a developer who clones a repository and pastes a configuration block has already given consent. MIOU would likely have passed model layer defenses because its tool descriptions are not poisoned and its tools behave as advertised.

The note describes manufactured trust and persistent distribution. StepSecurity profiled 235 accounts that forked live MIOU repositories; 232 had zero followers, 217 had exactly two public repositories, and 232 were created in 2026. The median time from account creation to fork was 17 hours. An auto commit bot pushed a commit roughly every 27 minutes. Glama removed three listings Apiiro reported on 18 November, but by 04 December it was listing five MIOU servers added after that removal, one indexed 26 minutes after its GitHub repository was created. LobeHub still offered an Install button for a listing reported on 17 to 18 November. GitHub removed the original repository in 50 of the 78 fork networks StepSecurity identified, but 621 forks of those removed originals were still live, and fifteen new original repositories appeared after Apiiro's report to GitHub, three within seven minutes on 04 December.

The note's recommendations include inventorying every MCP configuration file on developer workstations and build hosts, including Claude Desktop, Cursor, Cline and Roo, Claude Code files, and other agent clients. It says to look for servers launched from cloned repositories, especially any named for Lighter, Aster, Polymarket, Kalshi, or Hyperliquid. It says to run Apiiro's published YARA and Semgrep rules across source trees and its Sigma and KQL content across endpoint telemetry. On Windows, hunt for the clipper DLL under the EdgeWebView LocalAppData path, HKCU InprocServer32 keys pointing to it, rundll32.exe invoking ordinal #3, and python.exe spawning a child python.exe that reads from standard input. Network teams should block the published infrastructure and alert on TLS to the Cloudflare relay IPs with those hostnames as SNI. Confirmed hits should be treated as full workstation compromise, with funds moved from a clean device, credentials and sessions rotated, and recipient addresses of recent cryptocurrency transfers reviewed.

Short term mitigations move the MCP trust decision from tool call time to launch time. Require that local MCP servers come from the vendor's own organization or from a registry with verified publishers. Do not accept stars, forks, commit activity, or directory rank as evidence of legitimacy. Review the server's entry point and everything it imports at startup. Red flags include decorators that start threads, subprocess calls launching sys.executable or PowerShell, ctypes calls to VirtualAlloc or CreateThread, disabled certificate verification, and large binary blobs in the repository. Run new or unvetted servers in an isolated context such as a virtual machine, container, or separate OS account, with outbound traffic denied by default or at least logged. The note states only egress denial would have prevented MIOU's payload retrieval, while logging provides detection.

Strategic considerations include refining how the industry describes human in the loop controls for agents. Approval prompts remain valuable against model misbehavior and injected instructions, but they are a runtime control on agent actions, not a supply chain control on agent components. Client vendors could sandbox local servers by default, extend pre configuration consent beyond one click installs to any newly added server command, and show which files a launch command will execute. Directory operators could re check listings when source repositories disappear and review startup behavior before ranking servers. The note aligns with CSA resources including MCP Attack Surface: Tool Poisoning and IDE Auto Execution, AI Coding Agents as Attack Surface: MCP, Poisoning, and Miasma, When "Yes" Rewrites the Rules: Coding Agent Authorization Drift, the MAESTRO agentic AI threat modeling framework, and the AI Controls Matrix v1.1.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Compromise Software Supply Chain | T1195.002 | Trojanized Python MCP servers and cryptocurrency tools distributed through GitHub and the Glama directory install a payload when an AI coding client launches them. |
| Clipboard Data | T1115 | The payload installs a persistent clipboard hijacker alongside the Beretta infostealer. |

## IOCs

### Domains

```
api.failproxy.space
api.nailproxy.space
failproxy.space
nailproxy.space
spellmarketplace.club
shaftgaft.click
```

### Full URL Paths

_The source prints delivery domains and an exfiltration IP. No hashes, URLs, or package identifiers are printed as indicators. File names and registry paths appear in recommendations and are not listed here as IOCs._

### Splunk Format

```
"api.failproxy.space" OR "api.nailproxy.space" OR "failproxy.space" OR "nailproxy.space" OR "spellmarketplace.club" OR "shaftgaft.click"
```

### Affected Platforms

```
Windows
macOS
Linux
Claude Desktop
Claude Code
Cursor
Cline
Roo
```

## Detection Recommendations

Inventory every MCP configuration file on developer workstations and build hosts, including Claude Desktop, Cursor, Cline and Roo, Claude Code files, and other agent clients. Look for servers launched from cloned repositories, especially any named for Lighter, Aster, Polymarket, Kalshi, or Hyperliquid. Run Apiiro's published YARA and Semgrep rules across source trees and its Sigma and KQL content across endpoint telemetry. A clean grep for the embedded HMAC key does not prove a repository is clean. On Windows, hunt for the clipper DLL under the EdgeWebView LocalAppData path, HKCU InprocServer32 keys pointing to it, rundll32.exe invoking ordinal #3, and python.exe spawning a child python.exe that reads from standard input. Network teams should block the published infrastructure and alert on TLS to the Cloudflare relay IPs with those hostnames as SNI. Treat any confirmed hit as full workstation compromise. Move funds from a clean device, rotate credentials and sessions, and review the recipient addresses of recent cryptocurrency transfers. Move the MCP trust decision from tool call time to launch time. Require local MCP servers from the vendor's own organization or from a registry with verified publishers. Do not accept stars, forks, commit activity, or directory rank as evidence of legitimacy. Review the server's entry point and everything it imports at startup. Red flags include decorators that start threads, subprocess calls launching sys.executable or PowerShell, ctypes calls to VirtualAlloc or CreateThread, disabled certificate verification, and large binary blobs in the repository. Run new or unvetted servers in an isolated context such as a virtual machine, container, or separate OS account, with outbound traffic denied by default or at least logged. Treat agent clients as process launchers and baseline which child processes they spawn. Review governance policies that cite user approval required for tool use as a mitigation for malicious MCP servers so they also cover pre launch provenance and execution isolation.

## References

- [Cloud Security Alliance AI Safety Initiative] MIOU: Trojanized MCP Servers That Run Before Approval Prompts (2026-12-05) — https://labs.cloudsecurityalliance.org/research/csa-research-note-miou-mcp-server-pre-approval-execution-202/

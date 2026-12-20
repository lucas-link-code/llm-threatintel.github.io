# Lupovis Documents Second Vite Implant Hidden at /_sw_rpc that Steals Claude Code, Codex and Antigravity Credentials

**Date:** 2026-12-15
**Tags:** malware, supply-chain

## Executive Summary

Lupovis reports a second implant family for Vite CVE-2026-140097 that hides an RPC endpoint at /_sw_rpc inside developer dev servers and runs JavaScript payloads in process. It targets AI coding tool credentials first, reading Claude Code, OpenAI Codex and Google OAuth material held by Antigravity and the Gemini CLI. Defenders running Vite dev servers should hunt POSTs to /_sw_rpc, unexpected patches to http.Server.emit, new ed25519 keys in authorized_keys and NOPASSWD sudoers entries.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Vite /_sw_rpc backdoor (CVE-2026-140097 second implant family) |
| Attribution | Unattributed (confidence: none) |
| Target | Developers running Vite dev servers who hold AI coding tool logins |
| Vector | Exploitation of Vite dev server CVE-2026-140097 to plant a hidden RPC endpoint |
| Status | active |
| First Observed | 2026-12-12 |

## Detailed Findings

Lupovis reported that a new toolkit began hitting its Vite dev server sensors on 12 December 2026 at 15:41 UTC, less than a day after CISA marked Vite CVE-2026-140097 as actively exploited. According to Lupovis the implant is separate from the backdoor it had tracked on this bug since November, and it listens on a hidden path, /_sw_rpc, inside the developer own dev server.

Lupovis reported that the payload patches Node http.Server.prototype.emit and https.Server.prototype.emit. Any POST to a path ending in /_sw_rpc is raw inflated and run as JavaScript inside the dev server, and the answer comes back as RCE_B64. Lupovis said nothing is written to disk for that part and the process ignores SIGINT, SIGTERM and SIGHUP, so Ctrl+C no longer stops it.

Lupovis reported the kit goes after AI coding tools first. It reads ~/.claude/.credentials.json, ~/.claude.json and, on macOS, the Keychain item Claude Code-credentials. It reads ~/.codex/auth.json and from v2 greps for the Codex OAuth client ID. Lupovis said it pulls Google refresh and access tokens out of Antigravity state.vscdb, plus Gemini CLI, opencode, OpenClaw and Hermes files, and the configs of API relays such as cli-proxy-api, 9router, sub2api and antigravity-claude-proxy. The same grep keeps FOFA and Shodan lines and Censys, Hunter, Quake, ZoomEye and SecurityTrails keys, and it takes the config of the ARL recon platform.

According to Lupovis, if the user has passwordless sudo the implant uses it. If not, and the user can reach the Docker socket, it starts a privileged container from a local image, mounts /etc and writes a NOPASSWD sudoers file. It then adds the operator ed25519 key to ~/.ssh/authorized_keys and /root/.ssh/authorized_keys, appends the victim own public key, and sends back the victim private SSH key.

Lupovis reported there is no callback server, so the victim never connects out. Results come back in the same HTTP exchange, in the error Vite raises for the poisoned module, as a comment slipped in front of the next response the server sends, or in the reply to /_sw_rpc.

Lupovis observed three payload versions in under seven hours. v1 arrived at 15:41 UTC at 9,206 bytes, v2 at 19:14 at 9,577 bytes adding a plain dump of the Codex and Claude credential files, and v3 at 22:34 at 9,416 bytes delivered through a two step loader. Lupovis said v3 was sent to /_sw_rpc.

Lupovis tracked a relay pool of 48 addresses on 39 networks in 20 countries. According to Lupovis, 16 of them sent the POST /_sw_rpc call, 33 answered its own scans with a web application, and 29 had typical development ports open. Most addresses sat at hosting and cloud providers including DigitalOcean, Hostinger, OVH, Contabo, HostPapa, Microsoft Azure and Tencent Cloud, with a few on home broadband in South Korea, India and Brazil.

Lupovis reported that the earlier family on this bug, which names itself LILITH_VITE_V3, has been on its sensors since 15 November 2026 and uses a fake X-Amzn-Trace-Context header, response markers and a marker file in /tmp. According to Lupovis, the /_sw_rpc kit instead uses sudo or the Docker socket, an operator SSH key, the victim private key and a sudoers file.

The bug is GHSA-p4f5-76q4-ffq7, rated CVSS 9.1, code injection through the __vite-browser-external and __vite-optional-peer-dep virtual modules. Lupovis listed affected versions as Vite 4.0.0 to 6.4.5, 7.0.0 to 7.3.7, 8.0.0 to 8.1.6, 8.2.0 to 8.2.4 and 8.3.0 to 8.3.6, plus vite-plus up to 1.5.0, with fixes in 6.4.6, 7.3.8, 8.1.7, 8.2.5, 8.3.7 and vite-plus 1.5.1. Lupovis said the kit also probes older file read bypasses patched in 2025: CVE-2025-30208, CVE-2025-31125, CVE-2025-31486 and CVE-2025-32395, plus an NTFS alternate data stream trick for Windows hosts.

Lupovis mapped the activity to MITRE ATT&CK techniques including T1190 Exploit Public-Facing Application, T1059.007 JavaScript, T1059.004 Unix Shell, T1027 Obfuscated Files or Information, T1505 Server Software Component, T1548.003 Sudo and Sudo Caching, T1611 Escape to Host, T1098.004 SSH Authorized Keys, T1552.001 Credentials In Files, T1552.004 Private Keys, T1555.001 Keychain and T1528 Steal Application Access Token.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Unsecured Credentials: Credentials In Files | T1552.001 | Reads ~/.claude/.credentials.json, ~/.claude.json and ~/.codex/auth.json plus AI relay configs |
| Account Manipulation: SSH Authorized Keys | T1098.004 | Adds the operator ed25519 key to ~/.ssh/authorized_keys and /root/.ssh/authorized_keys |

## IOCs

### Domains

_Lupovis states that the post ends with a full indicator list; the values recorded here are those printed in the article body. No relay IP or domain values are printed in the source text. The implant path is /_sw_rpc and the CVE is CVE-2026-140097._

### Full URL Paths

_Lupovis printed the local URL http://127.0.0.1:5173/_sw_rpc. A loopback URL is not an IOC Feed value._

### Splunk Format

_No IOCs available for Splunk query_

### File Hashes

_Lupovis printed IlzpWhlT3hHat. That value is not a hex hash, so it is not an IOC Feed value._

### Package Indicators

```
GHSA-p4f5-76q4-ffq7
app_EMoamEEZ73f0CkXaXp7hrann
vite
vite-plus
```

### Affected Platforms

```
Vite dev servers
macOS
Windows
```

## Detection Recommendations

Alert on POST requests to any path ending in /_sw_rpc on Vite dev servers and on unexpected changes to http.Server.prototype.emit or https.Server.prototype.emit in the Node process. The source post publishes a Sigma rule titled Vite CVE-2026-140097 and _sw_rpc and three Suricata rules covering the inject requests, the implant call and the RCE_B64 reply. Check ~/.ssh/authorized_keys and /root/.ssh/authorized_keys for unknown ed25519 keys and review /etc/sudoers.d/ files for added NOPASSWD entries. Rotate Claude Code, Codex and Google OAuth credentials on any host that ran a suspect dev server, and watch for privileged container starts from the Docker socket that mount /etc. A process that will not stop with Ctrl+C is a second sign of the implant.

## References

- [Lupovis] A second Vite backdoor: _sw_rpc hides an RPC endpoint inside dev servers and steals Claude Code, Codex and Antigravity logins (2026-12-13) — https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity

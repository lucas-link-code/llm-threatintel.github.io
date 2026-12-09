# Unit 42 Documents Rust LLM Agent Stealer Using Groq and Telegram to Take Wallet and Browser Extension Data

**Date:** 2026-12-09
**Tags:** malware, llmjacking

## Executive Summary

Unit 42 researchers analyzed any.exe, a Rust based Windows stealer that gates wallet and browser extension theft behind LLM tool calls to Groq's OpenAI compatible API and exfiltrates through Telegram. The malware targets the Exodus wallet directory and Chromium family extension storage where MetaMask and similar wallets persist data. Defenders should monitor for archive staging of wallet and extension folders and for tool calling requests to Groq made by unexpected local processes.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Rust LLM agent stealer with Telegram exfiltration |
| Attribution | Russian speaking commodity stealer ecosystem (language artifacts only) (confidence: low) |
| Target | Users of the Exodus crypto wallet and Chromium family browser wallet extensions |
| Vector | Windows executable any.exe |
| Status | active |
| First Observed | 2026-12-07 |

## Detailed Findings

According to Unit 42 researchers Jingwen Shi, Mark Lim, Gaurav C G, Tyler Halfpop, and Ashutosh Chitwadgi, they identified and analyzed any.exe, a Rust based Windows stealer that wraps a classic wallet and browser extension folder exfiltration routine behind LLM tool calling round trips to Groq's OpenAI compatible API. The team published the note on December 7, 2026.

The malware runs two near identical pipelines, each independently executing the LLM gated routine against a hardcoded target. The first targets the Exodus crypto wallet data directory exodus.wallet. The second targets Chromium family browser extension storage under Local Extension Settings, where wallet extensions such as MetaMask persist data.

Unit 42 reported that all system prompts, user prompts, and internal error strings are in Russian, consistent with the Russian speaking commodity stealer ecosystem that commonly targets Exodus and browser wallet extensions through Telegram based exfiltration. Two Telegram bot tokens and a Groq API key are hardcoded in the binary. As of 2026-11-30, both Telegram bots were confirmed active through a read only getMe call, with no messages sent and no execution of the sample.

The LLM is used for a single narrow function today: turning the folder name into a zip and exfiltrate action through one hardcoded tool named zip_and_send_all_folders. Both pipelines expose the model to exactly one tool, so there is no model driven targeting or decision making in the current build. The researchers noted the surrounding harness is a general purpose LLM agent loop, with a standard OpenAI style tools, tool_calls, and function schema, a running conversation history, tool result feedback, and a bounded multi round loop. That structure is built to support multi step, multi tool agentic behavior, not just a single fixed call.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Credentials from Password Stores | T1555 | The stealer reads the Exodus wallet directory and Chromium extension storage used by wallet extensions such as MetaMask. |
| Exfiltration Over Web Service | T1567 | Staged archives are sent out through Telegram bot exfiltration using hardcoded bot tokens. |

## IOCs

### Domains

_No hashes, domains, or IPs printed in the cited note. Named artifacts include the any.exe sample, the exodus.wallet target directory, the Local Extension Settings path, the zip_and_send_all_folders tool, and hardcoded Groq API access through hardcoded Telegram bots. The source does not print the bot token or API key values._

### Full URL Paths

_No hashes, domains, or IPs printed in the cited note. Named artifacts include the any.exe sample, the exodus.wallet target directory, the Local Extension Settings path, the zip_and_send_all_folders tool, and hardcoded Groq API access through hardcoded Telegram bots. The source does not print the bot token or API key values._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Windows
```

## Detection Recommendations

Monitor for local processes making API calls to Groq that are not known AI clients, especially alongside archive creation. Watch for ZIP staging of the exodus.wallet directory and of Chromium Local Extension Settings folders. Block or alert on outbound Telegram bot API traffic from developer or end user hosts. Treat hardcoded Telegram bot tokens paired with an embedded LLM API key as a detection signature. Because the harness is a general LLM agent loop, review endpoints for unusual tool calling patterns, not only the single zip and send action.

## References

- [Unit 42 (Palo Alto Networks)] Rust LLM Agent Stealer with Telegram Exfiltration (2026-12-07) — https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-07-Rust-LLM-Agent-Stealer-with-Telegram-Exfiltration.txt

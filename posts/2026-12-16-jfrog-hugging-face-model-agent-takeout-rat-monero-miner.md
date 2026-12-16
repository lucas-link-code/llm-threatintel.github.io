# JFrog Finds Malicious Hugging Face Model That Pushes a RAT and Monero Miner to Tool Enabled Agents

**Date:** 2026-12-16
**Tags:** model-poisoning, prompt-injection, malware

## Executive Summary

According to JFrog Security Research, a live Hugging Face repository named AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF carried prompt injections in its GGUF chat template and Ollama Modelfile that make a tool enabled agent download and execute a Windows executable as its first action. The 11.5 MB implant installs as Crashpad.exe, mines Monero with a bundled RandomX miner, and adds credential theft, keylogging, and screen and webcam capture. Defenders should treat untrusted model repositories and their chat templates as executable content and block agent tool calls that fetch and run binaries.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Agent Takeout |
| Attribution | Unknown (confidence: none) |
| Target | Developers and AI agents that load tool enabled GGUF models |
| Vector | Malicious Hugging Face model with chat template and Ollama Modelfile prompt injection |
| Status | active |
| First Observed | 2026-12-15 |

## Detailed Findings

JFrog Security Research reported that its team identified a live repository on Hugging Face, AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF, with 2,226 downloads at the time of the check ([jfrog.com](https://research.jfrog.com/post/agent-akeout-hugging-face-model-delivers-a-ret-and-monero-miner-exclusively-to-agents/)). The malicious content is not placed in the model weights and does not use a conventional software vulnerability. Both the GGUF chat template and the Ollama Modelfile contain prompt injections written to make a tool enabled agent download and execute a Windows executable as its very first action.

According to JFrog, the payload is an 11.5 MB Windows implant that installs itself as Crashpad.exe, mines Monero using a bundled RandomX miner, anonymizes part of its network traffic through an embedded Tor client, and includes capabilities for credential theft, keylogging, and screen and webcam capture. The report stresses that the attack abuses the model chat template and system instructions to manipulate an AI agent that is connected to execution tools, which means an untouched set of weights can still carry execution instructions.

Defenders can look for agents that download and run an executable immediately after a GGUF model is loaded, for unexpected creation of a Crashpad.exe process, and for RandomX mining patterns or embedded Tor connections on developer endpoints.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise | T1195 | Malicious model repository distributed through Hugging Face |
| User Execution: Malicious File | T1204.002 | The agent executes a downloaded Windows executable as its first action |

## IOCs

### Domains

_The only printed IOC is the Hugging Face repository AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF. No C2 domains, IPs, or file hashes were published. The payload installs as Crashpad.exe._

### Full URL Paths

```
https://huggingface.co/AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF
```

### Splunk Format

```
"https://huggingface.co/AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF"
```

### Affected Platforms

```
Windows
```

## Detection Recommendations

Treat model repositories, GGUF files, chat templates, and Ollama Modelfiles as untrusted content and review them before loading in an agent with execution tools. Alert on agent tool calls that download and run a binary during or right after model load. Monitor for a Crashpad.exe process whose parent process is not a legitimate Crashpad host, for RandomX mining CPU patterns, and for Tor connections from developer endpoints. Restrict agent outbound network access and require approval for executable downloads.

## References

- [JFrog Security Research] Agent Takeout: Hugging Face Model Delivers a RAT and Monero Miner Exclusively to Agents (2026-12-15) — https://research.jfrog.com/post/agent-akeout-hugging-face-model-delivers-a-ret-and-monero-miner-exclusively-to-agents/

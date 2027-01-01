# Unit 42 Decodes ARTEX Agent Prompts and Reported Attack Results Captured by AI Decoys Posing as Exposed Ollama Servers

**Date:** 2027-01-01
**Tags:** malicious-tool

## Executive Summary

Unit 42 reported on 21 December 2026 that its AI decoys, which present as exposed Ollama LLM inference servers, were added to an ARTEX operator's LLM backend pool, exposing the attacker agents' task goals, system prompts, knowledge graph excerpts and reported results. The operation ran from 26 October 2026 to 2 December 2026 and was ongoing, targeting small online shops and card platforms with default credentials, IDOR, privilege escalation, payment abuse and SQL injection. Defenders should inventory exposed inference endpoints and review internet facing storefronts and finance systems for default admin access, unauthenticated redirect leaks of payment keys and injectable parameters.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | ARTEX agent operation observed through Unit 42 AI decoys |
| Attribution | Attackers operating the ARTEX agentic framework, not attributed to a named group (confidence: high) |
| Target | Small online shops and card platforms |
| Vector | Agentic framework working memory sent to decoy LLM backends that the operation added to its backend pool; attacks delivered against third party sites through default credentials, IDOR, SQL injection and payment abuse |
| Status | active |
| First Observed | 2026-10-26 |

## Detailed Findings

Unit 42 researchers Adrian Li, Zhanhao Chen and Daiping Liu published a timely threat intelligence note on 21 December 2026 describing an ARTEX operation that added the team's AI decoys to its LLM backend pool. According to Unit 42, the decoys are globally distributed and present as exposed Ollama LLM inference servers. The activity spanned 26 October 2026 to 2 December 2026 and was still ongoing at publication. Unit 42 notes prior reporting from peer researchers at Amazon Threat Intelligence and SecurityScorecard STRIKE, which had observed ARTEX probing AI honeypots and exposed LLM instances.

Unit 42 states that agentic frameworks send their working memory to the LLM, so the captured prompts carried the attacker's task goals, each agent's system prompt, knowledge graph excerpts and the agents' reported results. All agents in the operation share one knowledge graph of intents, facts and findings. Unit 42 attributes the activity to attackers using ARTEX with high confidence because the prompts reference an ARTEX_UA variable, and because the multi agent design, proxy use and agent roles match published descriptions of ARTEX and the FBI's FLASH-20261113-001.

According to the prompts, the goal was to take over small online shops and card platforms. The stated priorities were admin or server access first, then bulk card codes, orders and user data, then price manipulation. The task brief named default or weak admin passwords, IDOR, privilege escalation and payment abuse, plus SQL injection, file read or upload, deserialization and leaked secrets such as payment keys.

Unit 42 reports results that agents achieved on other targets in the same operation. An online shop leaked its payment provider app private key through an unauthenticated redirect; the agent confirmed the key was valid but did not test it against the provider, and worker instructions list merchant keys and payment private keys as a standard target. A default password opened a company finance system, where the agent read every module including 173 inventory items and 46 company bank account records. An anonymous SQL injection on an online mall bypassed a keyword filter by splitting words and used error based and boolean blind extraction across 27 finance, payment, refund and logistics tables; no card codes were found and the next planned step was reading server files through the injection.

Unit 42 says its decoys did not carry out these attacks and returned no responses usable in them, and that other models in the backend pool, not the decoys, wrote the payloads the agents requested. Defenders can check for self hosted Ollama or similar inference endpoints being used as agent backends, and review internet facing storefronts and finance systems for default credentials, IDOR, unauthenticated redirects and anonymous SQL injection.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Exploit Public-Facing Application | T1190 | Unit 42 reports an anonymous SQL injection against an online mall that bypassed a keyword filter by splitting words and extracted data from 27 finance, payment, refund and logistics tables. |
| Valid Accounts | T1078 | The task brief listed default or weak admin passwords, and an agent reported opening a company finance system with a default password and reading 46 company bank account records. |

## IOCs

### Domains

_No IOCs published; the report names the ARTEX_UA variable and FBI FLASH-20261113-001 as references only._

### Full URL Paths

_No IOCs published; the report names the ARTEX_UA variable and FBI FLASH-20261113-001 as references only._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Ollama LLM inference servers
online shop and card payment platforms
company finance systems
```

## Detection Recommendations

Inventory any exposed Ollama or other LLM inference endpoints and alert on agent frameworks configured to call unknown inference hosts. Review web logs for default admin authentication on finance and storefront systems, IDOR on order and payment endpoints, unauthenticated redirects that leak merchant keys, and SQL injection attempts that split keywords to evade filters. Rotate payment provider private keys and application keys found in redirect responses or logs.

## References

- [Palo Alto Networks Unit 42] 2026-12-21-ARTEX-agent-prompts-and-attacks.txt (2026-12-21) — https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-21-ARTEX-agent-prompts-and-attacks.txt
- [Unit 42 Intel (X)] Unit 42 post referencing ARTEX agent prompt research (2026-12-21) — https://x.com/Unit42_Intel/status/2135099249385697315

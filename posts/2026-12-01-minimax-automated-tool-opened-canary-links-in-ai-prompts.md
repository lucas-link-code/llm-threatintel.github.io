# MiniMax Automated Tool Opened Canary Links Embedded in AI Prompts

**Date:** 2026-12-01
**Tags:** supply-chain

## Executive Summary

A canary experiment by Dragos researcher HD Moore sent nearly two million prompts with one of a kind fake secrets that revealed a Chinese AI lab's systems opened links from prompts, and Moore told Reuters the lab was MiniMax, according to graphometer.ai. OpenRouter emailed customers that requests sent to MiniMax models may have been read, including requests marked for zero data retention, and MiniMax said an automated security tool saved and opened some links before it switched the tool off. Treat any secret sent to MiniMax models through OpenRouter, Atlas Cloud, Novita, or StreamLake as exposed and replace it.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Dragos canary prompt exposure (MiniMax and provider disclosures) |
| Attribution | Unknown for the request thefts; the MiniMax link activity was attributed to MiniMax by Dragos researcher HD Moore via Reuters (confidence: medium) |
| Target | Users of third party AI inference providers, including OpenRouter customers |
| Vector | Canary prompts carrying one of a kind fake secrets sent through AI inference services |
| Status | active |
| First Observed | 2026-07 |

## Detailed Findings

According to graphometer.ai, security researcher HD Moore of Dragos ran a canary experiment that underpins a string of provider disclosures. From July through November 2026 his team sent nearly two million prompts to AI services, each carrying one of a kind fake secrets such as web links, server names, passwords, and Amazon cloud keys tied to empty, fully logged accounts. Any system that opened or used a canary revealed that it had seen the prompt. Moore published his write up on November 19.

On November 21 OpenRouter emailed customers under the heading 'Requests you sent to MiniMax models may have been read'. Graphometer reported that Moore told Reuters the lab was MiniMax. MiniMax said an automated security tool saved links from prompts and opened some of them, including requests marked for zero data retention, and said it switched the tool off. MiniMax said that in the requests it examined it found no evidence that prompt text or replies went to outsiders beyond the links it opened.

Moore's write up reported three kinds of trouble. First, attackers were stealing requests from three hosting providers, and none of them knew until Dragos told them. Second, some sellers on an AI marketplace turned on request logging and read what came through. Third, a Chinese AI lab's systems opened the secret links in more than half of the prompts Dragos sent from July to October, including about two thirds of those marked no data collection or zero data retention, usually two or three days later.

Moore told Reuters the lab was MiniMax and that the links were opened two to three days later from an internet connection in Singapore. Atlas Cloud told Reuters it had chosen MiniMax's data centres in Singapore to keep customer data out of China. MiniMax said it kept only the links, not whole conversations, has deleted them, and checked that it no longer opens links on the route it identified for current business to business traffic. Novita and StreamLake both said the test credentials in their traffic showed no sign of use. Moore is chief research officer at Dragos and is best known for creating Metasploit.

The graphometer account said OpenRouter does not run most models itself and passes each request to a provider. Different providers can run the same MiniMax model, and some passed requests to MiniMax's own service. OpenRouter's email covered requests sent to MiniMax as the provider, and Atlas Cloud, Novita, and StreamLake each described forwarding OpenRouter requests for MiniMax models to MiniMax. OpenRouter said it removed three providers, took the zero data retention label off 125 endpoints, and will require appropriate assurances and validation before any label comes back. OpenRouter's chief executive Alex Atallah said provider data handling commitments have relied mostly on self attestation, and that this is not sufficient. Vercel announced Audited ZDR on November 23, where a provider gets that label only after an independent security firm tests its claim and publishes a report.

The source also listed four separate incidents on OpenRouter's list of notices. Together AI said someone downloaded stored prompt samples after an AI coding agent put a credential in a public code repository, with samples from requests to MiniMax M3, GLM-5.2, and Kimi K2.6. GMI Cloud said an unauthorized party got into a logging and monitoring system, and it treats prompt and reply content sent to its endpoints from October 18 to November 18, 2026 as potentially exposed. Phala said to rotate any secret in DeepSeek V4 Flash 0731 requests it served through OpenRouter from October 21 at 02:25 to November 1 at 02:03 UTC. Prime Intellect said that from November 8 to 10 someone swapped its DeepSeek V4.1 Flash model for a copy with its refusals removed, and it found no evidence that prompts left the serving cluster for that model.

Moore's advice from his write up included running the model yourself if you can afford it, going directly to a first tier provider, picking providers yourself on a router, staying away from reseller marketplaces, planting your own canary such as a fake key in what your tools already send, and filtering secrets out of prompts, which he says helps but is not enough.

## IOCs

### Domains

```
novita.ai
streamlake.com
```

### Full URL Paths

_The source prints the email addresses support@openrouter.ai, privacy@novita.ai, and support@streamlake.com, from which the domains openrouter.ai, novita.ai, and streamlake.com are recorded. No other domains, URLs, hashes, IPs, or package identifiers are printed._

### Splunk Format

```
"novita.ai" OR "streamlake.com"
```

### Affected Platforms

```
MiniMax
OpenRouter
Atlas Cloud
Novita
StreamLake
Together AI
GMI Cloud
Phala
Prime Intellect
DeepInfra
```

## Detection Recommendations

Assume prompts sent to third party inference providers can be observed, especially model routing that passes through resellers, and keep credentials, tokens, and internal links out of prompts. Where prompts must carry sensitive data, verify provider retention and logging terms rather than relying on a zero data retention flag. Watch outbound requests from inference backends to links that appeared only inside prompts, and review marketplace or reseller request logging settings.

## References

- [graphometer.ai] OpenRouter MiniMax warning: were your prompts read? (2026-11-28) — https://graphometer.ai/openrouter-minimax-letter/

# Unit 42 Profiles Neural Override Python RAT That Uses LLM Planning and Names SCADA Systems as a Target

**Date:** 2027-01-01
**Tags:** malware, malicious-tool

## Executive Summary

Unit 42 published an analysis of Neural Override, a Python remote access trojan whose source carries the internal title NEURAL OVERRIDE v9.2 - AI COMMANDER PLUS (FIXED), that uses an LLM to plan its own attacks and names SCADA systems as a target. About two thirds of the analyzed codebase consists of functions that either send a status message or hand work to the LLM at runtime, and init_local_ai() loads Microsoft's DialoGPT-medium as a local fallback when the OpenRouter API is unavailable. Defenders should inspect egress for OpenRouter API calls from unexpected processes and watch for the RAT's status reporting behaviour.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Neural Override |
| Attribution | Unattributed; Unit 42 does not name an actor (confidence: none) |
| Target | SCADA systems named as a target by the tool; specific victims not identified in the material reviewed |
| Vector | Python remote access trojan on victim hosts; commands interpreted through the OpenRouter API with a local DialoGPT-medium fallback |
| Status | active |
| First Observed | Unknown |

## Detailed Findings

Unit 42 published an analysis of Neural Override, a Python remote access trojan whose source carries the internal title NEURAL OVERRIDE v9.2 - AI COMMANDER PLUS (FIXED). The article URL identifies the family as an AI Telegram RAT, and the report treats the tool as evolving, with the analyzed code referred to as Build 3. Unit 42 reports that around two thirds of the codebase consists of functions that either do nothing beyond sending a status message or hand everything off to the LLM at runtime.

According to the report, init_local_ai() in the Build 3 source loads Microsoft's DialoGPT-medium (local_model_name = "microsoft/DialoGPT-medium") as a local fallback for command interpretation when the OpenRouter API is unavailable. The implementation uses proper initialization vector generation and PKCS7 padding.

Unit 42 states that the tool targets SCADA systems and uses AI to plan its own attacks. Palo Alto Networks says it shared these findings with Cyber Threat Alliance (CTA) members. The report excerpt reviewed does not list command and control domains, hashes or IP addresses, and Unit 42 does not attribute the RAT to a named actor.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Application Layer Protocol: Web Protocols | T1071.001 | The RAT sends command interpretation requests to the OpenRouter API over the web, falling back to a locally loaded DialoGPT-medium model when that API is unavailable. |

## IOCs

### Domains

_No IOCs published in the report excerpt reviewed; the model name microsoft/DialoGPT-medium and the OpenRouter API are legitimate third party components and are not indicators._

### Full URL Paths

_No IOCs published in the report excerpt reviewed; the model name microsoft/DialoGPT-medium and the OpenRouter API are legitimate third party components and are not indicators._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
SCADA systems (named target)
hosts running the Python RAT
```

## Detection Recommendations

Monitor egress for OpenRouter API calls and other LLM API traffic originating from unexpected Python processes on endpoints, and look for local loading of the microsoft/DialoGPT-medium model outside approved machine learning workloads. Review SCADA and industrial network segments for Python processes that emit routine status messages and accept remote command interpretation.

## References

- [Palo Alto Networks Unit 42] Neural Override: The Evolution of a Python RAT That Uses AI to Plan Its Own Attacks and Target SCADA Systems (2026-12-31) — https://unit42.paloaltonetworks.com/neural-override-ai-telegram-rat/

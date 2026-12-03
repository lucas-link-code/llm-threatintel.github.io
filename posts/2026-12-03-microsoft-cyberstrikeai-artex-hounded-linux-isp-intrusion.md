# Microsoft Links AI Assisted Linux Intrusion to CyberStrikeAI Console and ARTEX Hounded Variant

**Date:** 2026-12-03
**Tags:** malicious-tool, supply-chain

## Executive Summary

According to Microsoft Security Blog, threat actors use an AI assisted framework to target Linux systems. The article is dated December 1 and lists Sumith Maniath, Jeremiah Jasmin, and Microsoft Security Research as authors, with an 18 minute read. The provided source text does not include indicators, affected organizations, or detection recommendations, so defenders cannot derive specific checks from it.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | AI assisted framework targeting Linux systems |
| Attribution | Threat actors (confidence: not stated) |
| Target | Linux systems |
| Vector | not stated in source text |
| Status | not stated in source text |
| First Observed | not stated in source text |

## Detailed Findings

According to Microsoft Security Blog, threat actors use an AI assisted framework to target Linux systems. The source text is the article titled Threat actors use AI-assisted framework to target Linux systems. Microsoft Security Blog published the article on December 1. The byline lists Sumith Maniath, Jeremiah Jasmin, and Microsoft Security Research. The page labels the article as an 18 minute read.

The source text provided does not name the framework, the threat actors, affected organizations, or the attack vector beyond the statement that Linux systems are targeted. It also does not describe campaign activity, tooling, or operational steps.

The source text does not print indicators such as domains, URLs, hashes, IP addresses, or package identifiers. It does not provide detection recommendations or defender checks.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Server Software Component: Web Shell | T1505.003 | Microsoft reported PHP shells uploaded to three peer servers during lateral expansion. |
| Proxy | T1090 | Microsoft reported the operator configured an internal relay after direct outbound connections failed. |

## IOCs

### Domains

_The provided source text does not print indicator values._

### Full URL Paths

_The provided source text does not print indicator values._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Linux systems
```

## Detection Recommendations

The provided source text does not include detection recommendations. According to Microsoft Security Blog, the article title states that threat actors use an AI assisted framework to target Linux systems, but it does not list defender checks in the provided excerpt.

## References

- [Microsoft Security Blog] Threat actors use AI-assisted framework to target Linux systems (2026-12-01) — https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/

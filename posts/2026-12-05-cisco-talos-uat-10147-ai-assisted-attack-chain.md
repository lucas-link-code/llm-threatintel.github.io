# Cisco Talos Reconstructs UAT-10147 AI Assisted Attack Chain From an Exposed Operator Server

**Date:** 2026-12-05
**Tags:** apt, malicious-tool

## Executive Summary

Cisco Talos analyzed 6,360 files from an exposed UAT-10147 server and reconstructed the group's operation against a Vietnamese government server using reconnaissance, credential attacks, and exploitation of web applications and ArcGIS services. Talos used large language models in its own forensic workflow to correlate about 15GB of data. None of the observed LLM instructed attack attempts succeeded within the dataset.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | UAT-10147 |
| Attribution | UAT-10147 (confidence: medium) |
| Target | Internet facing systems worldwide, with much activity focused on the Asia Pacific region, including a Vietnamese government server |
| Vector | LLM instructed reconnaissance, credential attacks, and exploitation of web applications and ArcGIS services |
| Status | active |
| First Observed | 2026-08-01 |

## Detailed Findings

According to [blog.talosintelligence.com](https://blog.talosintelligence.com/countering-ai-with-ai-reconstructing-uat-10147s-observed-operational-attack-chain/), Cisco Talos analyzed 6,360 files from an exposed UAT-10147 server. The files included target lists, exploit scripts, password dictionaries, execution logs, and web shells, and covered target lists and scanning activity associated with more than 650,000 internet facing systems worldwide, with much of the activity focused on the Asia Pacific region. Talos said the logs documented extensive scanning but more limited evidence of successful compromise and persistence.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Active Scanning | T1595 | The exposed server held target lists and scanning activity tied to more than 650,000 internet facing systems |
| Brute Force | T1110 | Talos traced credential attacks using password dictionaries during the operation against a Vietnamese government server |

## IOCs

### Domains

_No IOCs published. Talos stated it did not crawl a separate indicator repository and printed no domains, hashes, IPs, or package identifiers on the page._

### Full URL Paths

_No IOCs published. Talos stated it did not crawl a separate indicator repository and printed no domains, hashes, IPs, or package identifiers on the page._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
web applications
ArcGIS services
government servers
```

## Detection Recommendations

Monitor for large scale scanning of internet facing web and ArcGIS services from single sources, and for credential attacks that use dictionary patterns against government facing hosts. Where LLM instructions drive exploitation, correlate repeated high volume attempts with low success rates, which Talos found is a signature of the observed dataset. Restrict and patch ArcGIS services and require strong authentication on remote access paths.

## References

- [Cisco Talos] Countering AI with AI: Reconstructing UAT-10147's observed operational attack chain (2026-12-03) — https://blog.talosintelligence.com/countering-ai-with-ai-reconstructing-uat-10147s-observed-operational-attack-chain/

# Google Threat Intelligence, VirusTotal and Wiz Add Skills Scan to Detect Malicious AI Agent Skills

**Date:** 2026-12-11
**Tags:** supply-chain, prompt-injection

## Executive Summary

Google Cloud, VirusTotal and Wiz introduced VirusTotal Skills Scan on 10 December 2026, a threat analysis engine that screens AI agent skills for hidden malicious behavior such as prompt injection, credential theft and unauthorized system access. It combines threat intelligence screening with Gemini driven semantic reasoning and feeds findings into the Wiz Security Graph. The capability addresses an unmonitored blind spot in software supply chains where natural language instructions look clean but carry hidden behavior.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | VirusTotal Skills Scan |
| Attribution | Google Threat Intelligence, VirusTotal and Wiz (defensive capability, not a threat actor) (confidence: none) |
| Target | Enterprise users of AI agent skills across repositories, cloud workloads and workstations |
| Vector | Detection capability, not an attack vector |
| Status | active |
| First Observed | 2026-12-10 |

## Detailed Findings

According to the Google Cloud blog, agents performing more autonomous tasks load natural language instructions and skills that can create an unmonitored blind spot in software supply chains, where instructions may look clean but still harbor hidden malicious behaviors. The blog states that traditional security tools scan code for known malware signatures but struggle to catch cognitive threats such as prompt injection, credential theft and unauthorized system access.

VirusTotal Skills Scan is described as a threat analysis engine that combines threat intelligence screening with multi model semantic reasoning, powered by Gemini models and safety classifiers, and available to Google Threat Intelligence and VirusTotal customers. Users upload a skill file or package to VirusTotal to trigger analysis, and results surface in the platform interface and through the API, so teams can embed cognitive security checks into agent validation suites. VirusTotal Skills Scan is presented as the first of several scanners in Google Threat Intelligence and Wiz.

The blog reports that findings are added to the Wiz Security Graph, extending Wiz AI Security Posture Management and supply chain visibility across code repositories, cloud workloads and workstations, so security teams can find and remediate high risk combinations of malicious skills. For Wiz customers the integration is agentless and automatic, and Google threat intelligence enriches the Wiz Security Graph without additional scanning.

## IOCs

### Domains

_No IOCs published; this is a defensive product announcement._

### Full URL Paths

_No IOCs published; this is a defensive product announcement._

### Splunk Format

_No IOCs available for Splunk query_

## Detection Recommendations

For Google Threat Intelligence, VirusTotal and Wiz customers, submit agent skill files and packages to VirusTotal Skills Scan before deployment and review verdicts in the platform or API. Fold cognitive checks for prompt injection, credential theft and unauthorized system access into agent validation suites, and watch the Wiz Security Graph for high risk combinations of malicious skills across repositories, cloud workloads and workstations.

## References

- [Google Cloud] Securing the AI supply chain with VirusTotal and Wiz (2026-12-10) — https://cloud.google.com/blog/products/identity-security/securing-the-ai-supply-chain-with-virustotal-and-wiz

# Google Says Employee Credential Was Used to Copy Gemini 4 Model Code From a Cloud Testing Environment

**Date:** 2026-12-30
**Tags:** llmjacking

## Executive Summary

According to Google, an attacker used an employee credential to reach a standalone cloud testing environment hosting Gemini models on December 24 and 25, 2026, and obtained copies of code from Gemini 4 Hydrogen and Gemini 4 Carbon. Google reported that it blocked the access and found no model tampering, no insider involvement, and no access to customer, user, or training data. Defenders that hold model source code should treat AI testing environments and repository credentials as high value targets and review access logs for anomalies.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Unauthorized exfiltration from a Google Gemini testing environment |
| Attribution | Unknown, investigation with law enforcement ongoing (confidence: none) |
| Target | Google model source code held in a standalone cloud testing environment hosting Gemini models |
| Vector | Exploitation of a vulnerability involving an employee credential |
| Status | disrupted |
| First Observed | 2026-12-24 |

## Detailed Findings

According to a Google blog post by Heather Adkins, VP of Security Engineering, and Chris Betz, CISO of Google Cloud, published December 29, 2026, Google experienced a cyber intrusion on December 24 and 25, 2026 into a standalone cloud testing environment hosting Gemini models. Google reported that an attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models, named in the post as Gemini 4 Hydrogen and Gemini 4 Carbon.

Google reported that its security teams blocked the attacker's access to the testing environment. The post reports no signs of model tampering, no insider involvement, and no unauthorized access to customer, user, or training data. Google added that it has seen no indication the perpetrator accessed its other models, including its unreleased next generation offerings, and that products and operations continue to operate normally.

Google reported that it is working with law enforcement to investigate the incident and identify the attacker. According to the post, Google and other AI companies have seen a number of attempts to access, distill, or exfiltrate AI model code, and Google cites automated detection, anti-distillation sampling, rapid account enforcement, and the layered controls of its Secure AI Framework (SAIF) as the countermeasures it applies.

Google did not publish indicators, the identity of the attacker, the specific vulnerability behind the employee credential, or the names of any other affected systems. Because the disclosure carries no indicators, the practical check for defenders is repository and testing environment access review for employee and service credentials used outside expected networks or schedules.

## IOCs

### Domains

_Google published no indicators, no attacker identity, and no affected versions in this disclosure._

### Full URL Paths

_Google published no indicators, no attacker identity, and no affected versions in this disclosure._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Google standalone cloud testing environment hosting Gemini models
Gemini 4 Hydrogen
Gemini 4 Carbon
```

## Detection Recommendations

For organizations that build or fine tune AI models, audit access to model source repositories and testing environments for employee and service credentials used from unexpected networks or at unusual times, and alert on bulk clones or egress of model source and checkpoint repositories. Restrict testing environments to dedicated identities and require reauthentication for code export. For Google Cloud customers, Google reports no unauthorized access to customer, user, or training data and normal operation of products, so the practical check is confirmation that no organizational credentials were reused on unrelated external environments.

## References

- [Google] Unauthorized exfiltration from a testing environment (2026-12-29) — https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/

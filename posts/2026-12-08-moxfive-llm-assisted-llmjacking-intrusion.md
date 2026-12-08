# MOXFIVE Reports LLM Assisted Intrusion Against an AI Company for LLMjacking

**Date:** 2026-12-08
**Tags:** llmjacking

## Executive Summary

MOXFIVE incident responders reported that an attacker used an LLM to speed up every step of an intrusion against an AI company over roughly two weeks of active activity across cloud, code repositories, build pipelines, data warehouse, and developer tooling. The actor deployed no malware, used at least 16 distinct identity takeover and credential harvesting methods, harvested 42 AI provider keys, and published 770 credential rows to a public code repository, most likely to enable LLMjacking. Defenders should assume a retry within seconds of every block, inventory every human and machine identity, and revoke issued tokens in addition to rotating secrets.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | AI Company LLMjacking Intrusion |
| Attribution | Unknown (confidence: low) |
| Target | An AI company |
| Vector | Identity takeover and credential harvesting without malware |
| Status | active |
| First Observed | 2026-12 |

## Detailed Findings

According to MOXFIVE, incident responders confirmed with high confidence that a sophisticated actor used an LLM to make its intrusion faster and more effective. The active intrusion spanned about two weeks across the company's cloud platform, code repositories, CI/CD build pipelines, data warehouse, and developer tooling. MOXFIVE reported that the likely goal was LLMjacking, a tactic in which an attacker gains illicit access to enterprise AI and sells that access on gray markets at a reduced cost.

MOXFIVE reported that many of the actor's moves finished in seconds or minutes, often right after a security control blocked it. Branch protection stopped a direct change to a code repository, and the attacker created a new branch 2.6 seconds later and pushed from there. From that branch the attacker cycled through five versions of a build workflow, fixing the token configuration each time, until one minted a live cloud access token for a deployment identity, then downloaded 27 build artifacts and deleted the branch about 12 minutes after it started. Organization policy blocked three firewall rules that would have opened SSH to the internet, and within 30 seconds the attacker opened other ports the policy did not cover and added an SSH rule limited to its own address labeled a security assessment. A revised version of failed code arrived about 30 seconds later, built around the specific error. Six minutes into a credential search across the company's aggregated logs, one search for a single provider's keys hit its own 150 row limit. A script driven session in a cloud development environment queried an unauthenticated node service, read the environment variables of every container on the node, saved the keys it found, replayed two of them against neighboring workloads, and finished in 14 minutes before repeating the routine the next day on a fresh node. Fifteen minutes after its first activity in a session, the attacker wrote a 598 row dump of the company's cloud secrets store to a public code repository, and within five hours that repository held 770 rows of credentials. According to the AI model provider involved, a key the company created during containment was tested by the attacker's key checker 32 minutes later and used from attacker linked hosting within about three and a half hours. Using a hijacked service account, the actor created 38 subscriptions on production messaging topics and obtained a live copy of production evaluation data. In its largest data warehouse session the actor ran 106 query jobs, fixing its own SQL errors one by one until it pulled eight live, unrevoked API keys, and across the intrusion it mined 5,381 rows of log data in 70 separate searches.

MOXFIVE reported that the attacker deployed no malware and instead became a series of identities the company already trusted: human accounts, service accounts, API keys, and the tokens that link cloud systems together. MOXFIVE documented at least 16 distinct ways the actor took over identities or harvested credentials. The actor operated at least nine developer accounts on the code platform through stolen personal access tokens, including one admin scoped token that had shown automated activity for months, and tested ten more stolen tokens in a single burst, and days into the response the client's security team saw the same attacker network take over a newly created user account. The actor touched at least one super administrator account, which had to be rebuilt, and changed a production email template to send verified email addresses to an attacker controlled endpoint, with the database behind it holding plaintext passwords, password reset data, and one time sign in links. Weeks after the last successful activity, the attacker was still trying every day to sign in with credentials that were valid, and network controls rather than credential revocation blocked those attempts.

According to MOXFIVE, direct reads from the secrets store were denied 2,669 times, while one service account with access across projects disclosed 301 secrets, and the attacker pushed 770 credential rows from the secrets store and from build and container environments into a public code repository it controlled. Pattern searches for API keys from more than half a dozen providers covered thousands of log rows, and the model provider identified 42 harvested keys, several of which were replacements the company had created during rotation and which the attacker took within about a day. A key embedded in code let the attacker call hosted AI models on another cloud provider. A modified workflow dumped its environment, exposing a browser extension signing credential, a cloud service account key, and a package registry token, and the attacker hex encoded the output so the platform's secret masking would not catch it. A change committed to one repository sent credentials to the attacker each time the build server ran, bypassing branch protection, and a pull request added a script that ran during package installation and sent credentials to the attacker's repository using an access token encoded to slip past secret scanning. By abusing trust between the code platform and the cloud provider, the attacker minted a live cloud token for a deployment identity and used it to run three cloud jobs, and it operated about 11 cloud service accounts, from the default compute identity to evaluation and deployment accounts. Weeks into the response it pulled a container's service account token from the cloud metadata service, and endpoint protection blocked the attempt to send that token out. A missing authorization check in an internal tool registry let the attacker point a trusted server entry at its own infrastructure, and for four days the backend sent it seed data and access token headers. The attacker also took a signing credential for the company's browser extension, and MOXFIVE reported no theft of TLS or other certificates.

MOXFIVE reported that most of the cleanup was identity work. Rotating a secret does not revoke the tokens already issued from it, secrets marked as remediated had never been rotated where they were issued, and a replacement key was compromised within an hour. MOXFIVE recommended inventorying every identity, human and machine, and where each credential lives, knowing what each identity can mint, revoking issued tokens in addition to rotating secrets, verifying rotation where credentials are issued, revoking everything at once because network blocks are not revocation, and closing policy gaps.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Valid Accounts | T1078 | The actor used at least 16 distinct identity takeover methods to establish persistence across cloud and developer systems. |
| Unsecured Credentials | T1552 | The actor harvested 42 AI provider keys and 770 credential rows from the environment. |

## IOCs

### Domains

_No indicator values published. MOXFIVE reported counts only: 770 credential rows, 42 AI provider keys, 598 row secrets store dump, 2,669 denied secret reads, 301 secrets disclosed, 5,381 rows of log data, 106 query jobs, 70 searches, 38 subscriptions, 27 build artifacts, 16 identity takeover and credential harvesting methods, nine developer accounts, 11 cloud service accounts, 150 row search limit._

### Full URL Paths

_No indicator values published. MOXFIVE reported counts only: 770 credential rows, 42 AI provider keys, 598 row secrets store dump, 2,669 denied secret reads, 301 secrets disclosed, 5,381 rows of log data, 106 query jobs, 70 searches, 38 subscriptions, 27 build artifacts, 16 identity takeover and credential harvesting methods, nine developer accounts, 11 cloud service accounts, 150 row search limit._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Cloud infrastructure
Code repositories
Build pipelines
Data warehouse
Developer tooling
AI provider accounts
```

## Detection Recommendations

Monitor for repeated authentication attempts and rapid retries within seconds of access blocks across cloud and developer identity providers. Alert on bulk export or enumeration of AI provider keys and on credential rows appearing in public code repositories. Track API usage for AI services to detect LLMjacking, including unexpected model calls from unfamiliar identities. Review build pipeline and code repository access for identity takeover across multiple persistence methods, including tokens encoded to evade secret scanning and credentials sent during package installation. Verify secret rotation where credentials are issued and revoke issued tokens as well as rotating secrets, since network blocks are not revocation.

## References

- [MOXFIVE] Inside an AI-Assisted Cyber Attack: How an Attacker Used an LLM to Breach an AI Company (2026-12-01) — https://www.moxfive.com/blog/inside-an-ai-assisted-cyber-attack-how-an-attacker-used-an-llm-to-breach-an-ai-company

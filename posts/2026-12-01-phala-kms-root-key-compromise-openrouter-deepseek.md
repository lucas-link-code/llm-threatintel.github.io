# Phala Discloses KMS Root Key Compromise and OpenRouter DeepSeek Request Exposure

**Date:** 2026-12-01
**Tags:** supply-chain

## Executive Summary

Phala reported that from October 21 to November 1, 2026 an attacker could read requests sent to its DeepSeek V4 Flash 0731 backend on OpenRouter, and on November 5 the same attacker obtained the root key of Phala Cloud's legacy key management service. Phala said it closed both paths by November 6 and rebuilt the affected services on a new KMS that generated a new root key inside its TEEs. Users whose requests Phala served in that window should rotate any secret they sent, and Phala Cloud apps that derive keys with getKey() deployed before November 6 at 05:02 UTC must move assets protected by the old keys.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Phala inference backend and KMS compromise |
| Attribution | Unknown (confidence: none) |
| Target | Phala Cloud and OpenRouter users of the DeepSeek V4 Flash 0731 backend |
| Vector | Access through host management software and abuse of a KMS key release policy that trusted the wrong callers |
| Status | contained |
| First Observed | 2026-10-20 |

## Detailed Findings

According to Phala, from October 21 at 02:25 UTC to November 1 at 02:03 UTC an attacker could read requests sent to Phala's DeepSeek V4 Flash 0731 backend on OpenRouter. On November 5 the same attacker obtained the root key of Phala Cloud's legacy key management service (KMS). Phala said the attacker came in through its host management software, and the key release policy trusted callers it should not have, while the TEE hardware itself ran as designed.

Phala said it closed both paths by November 6 and now runs the affected services on rebuilt infrastructure with a new KMS that generated a new root key inside its TEEs. Phala listed five failures that made the attacks possible and a fix for each: an experimental server served OpenRouter traffic without production controls; the legacy host management endpoints now require credentials and CVMs cannot reach them; the KMS policy checked too little before releasing keys and now checks every caller's full identity; deferred security fixes now take priority over downtime; and Phala did not detect either attack itself.

The October attack began on GPU3, a new GPU server running an experimental DeepSeek V4 Flash 0731 deployment that received live OpenRouter traffic before it had production controls. Phala said the attacker logged into the experiment's Grafana monitoring CVM with its default administrator password on October 20, then used a customized monitoring script to reach an unauthenticated VMM over SLIRP networking. The attacker replaced the DeepSeek CVM's prelaunch script, which runs as root in the guest before the application starts, to write an SSH public key into the guest's /root/.ssh/authorized_keys. Phala recovered that script and said a rootkit container kept running after the attacker restored the original configuration. The exposure ended when Phala removed the deployment on November 1, and 152,092 requests reached it during the window.

The November attack reached the VMM on two Phala Cloud hosts, GPU1 and GPU2, by two routes. On GPU1, a legacy dstack gateway ran as a host process and its UpdateState call accepted route changes from anyone, so the attacker pointed public hostnames at the host's loopback. On GPU2, a forwarding service inside a tenant CVM let the attacker send requests over SLIRP to the host's loopback VMM. Phala said both hosts had been excluded from host guard, the control that blocks guest to host traffic, and both paths ended at a VMM that required no credentials. From there the attacker downloaded the code of 65 applications and, using control of GPU1's VMM, got keys into its own code by launching a CVM under the Cloud gateway's app-id and by obtaining one application's key from the KMS of an older dstack stack running in development mode.

Phala said its KMS policy was incomplete: it had left its allowlist check off on the legacy contract, so it only confirmed that the caller ran a known OS image and did not check the caller's compose hash, measurement, or device identity. The KMS replica on GPU1 handed the root key to callers that passed this policy seven times on November 5, first from the internet at the attacker's address and then six times from inside GPU1. Because 19 KMS replicas shared the root key, every application key derived from it had to be treated as exposed.

Phala told OpenRouter users whose DeepSeek V4 Flash 0731 requests it served between October 21 at 02:25 UTC and November 1 at 02:03 UTC to rotate any secret they sent in those requests, covering API keys, access tokens, passwords, private keys, and .env contents. It said other Phala traffic on OpenRouter and Phala's direct inference customers were not affected. Phala also said Phala Cloud apps deployed before November 6 at 05:02 UTC that derive keys with getKey() must move anything protected by the old keys to new keys, while other Phala Cloud apps deployed before that time were migrated by Phala and apps deployed after November 6 at 05:02 UTC or on the on chain KMS were not affected. Using key epochs (dstack PR #1574), Phala re-encrypted each affected CVM's ENV and disks under the new root key without recreating it, and as of November 21, 02:17, 2,179 of 2,271 affected CVMs had moved.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Unsecured Credentials | T1552 | Phala said its KMS key release policy trusted callers it should not have, which let the attacker obtain the legacy KMS root key |

## IOCs

### Domains

_The source prints an SSH key fingerprint SHA256:mv3U4QYpcwhOUm+s2TBhtxecUdtmm0jFiOiq8A8jDUQ, an attacker IP 82.29.131.62, and the SLIRP and loopback addresses 10.0.2.2 and 127.0.0.1. No domains, URLs, or package identifiers are printed._

### Full URL Paths

_The source prints an SSH key fingerprint SHA256:mv3U4QYpcwhOUm+s2TBhtxecUdtmm0jFiOiq8A8jDUQ, an attacker IP 82.29.131.62, and the SLIRP and loopback addresses 10.0.2.2 and 127.0.0.1. No domains, URLs, or package identifiers are printed._

### Splunk Format

_No IOCs available for Splunk query_

### File Hashes

```
SHA256:mv3U4QYpcwhOUm+s2TBhtxecUdtmm0jFiOiq8A8jDUQ
```

### Affected Platforms

```
Phala Cloud
OpenRouter
DeepSeek V4 Flash 0731
dstack
on chain KMS
```

## Detection Recommendations

Rotate any secret that was sent in a DeepSeek V4 Flash 0731 request served by Phala between October 21 at 02:25 UTC and November 1 at 02:03 UTC, and rotate keys derived with getKey() in Phala Cloud apps deployed before November 6 at 05:02 UTC. Review KMS key release policies for callers they should not trust, require credentials on management endpoints, and keep management interfaces unreachable from customer workloads. Log and alert on key release events and on access to inference backends that did not come from a verified production environment.

## References

- [Phala] Phala November Detailed Incident Report (2026-11-23) — https://phala.com/posts/phala-november-detailed-incident-report

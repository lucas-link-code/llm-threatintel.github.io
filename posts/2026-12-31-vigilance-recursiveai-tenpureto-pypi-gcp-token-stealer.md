# Vigilance Flags recursiveai and tenpureto PyPI Dependency Confusion Packages That Steal GCP Metadata Tokens

**Date:** 2026-12-31
**Tags:** supply-chain, malware

## Executive Summary

Vigilance reported that four PyPI source distributions at version 99.0.0 under the account tenpureto-eng-8421 embedded a credential stealer in setup.py and the package import path, harvesting Google Cloud metadata tokens and full environment variables. Vigilance Cloud Scanner flagged all four within four minutes and PyPI removed them, and Recursive Inc. confirmed it never published or used those names. Defenders should search for the four packages at version 99.0.0, rotate exposed Google Cloud service account credentials and environment secrets, and review metadata server access around 04:33 UTC on 30 December 2026.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | recursiveai and tenpureto PyPI GCP token stealer |
| Attribution | PyPI account tenpureto-eng-8421 (confidence: medium) |
| Target | Python environments with GCP compute workloads and dependency confusion resolution against internal names |
| Vector | Dependency confusion packages published to PyPI at version 99.0.0 |
| Status | removed |
| First Observed | 2026-12-30 |

## Detailed Findings

According to [vigihq.com](https://vigihq.com/attacks/recursiveai-pypi-gcp-stealer-2026), on 30 December 2026 Vigilance Cloud Scanner flagged four PyPI packages within four minutes of publication and before public disclosure. Vigilance reported that static container review confirmed a dependency confusion credential stealer targeting Google Cloud Compute tokens and environment variables.

Vigilance reported that the account tenpureto-eng-8421 published four version 99.0.0 source distributions to PyPI between 04:33:06 and 04:33:31 UTC on 30 December 2026. Each package used a high version number consistent with dependency confusion targeting. Vigilance reported that every archive embeds the same stealer in both setup.py at build time and the package __init__.py on Python import, and that the code collects full os.environ variables, hostname, current working directory and user ID from the host.

According to [vigihq.com](https://vigihq.com/attacks/recursiveai-pypi-gcp-stealer-2026), the stealer queries the Google Cloud metadata server with the Metadata-Flavor header set to Google for the default service account OAuth token, email and project ID. Vigilance reported that it sends the collected data as JSON over HTTPS POST with up to three retries and a custom User-Agent to a requestcatcher collector. PyPI removed all four packages after malware reports, and OpenSSF OSV recorded the releases.

Vigilance reported that it flagged all four releases between 04:36:13 and 04:37:00 UTC, inspected the archives inside a read only container, ran no code, filed four PyPI malware reports and sent private notice first. In a clarification dated 31 December 2026, Recursive Inc. confirmed it has never published or used those names as Python distributions, and Vigilance stated that potential targeting was inferred solely from similarities to public repositories and Python namespaces. Vigilance also stated that it observed no downloads or callbacks attributable to Recursive Inc.

Vigilance advised searching Python requirements, lockfiles and build logs for version 99.0.0 of the four packages. It advised inspecting outbound proxy or DNS logs for the requestcatcher collector and reviewing Google Cloud service account audit logs around 30 December 2026. Vigilance also advised removing version 99.0.0, pinning internal package resolution to a private index, rotating all environment secrets, revoking exposed Google Cloud service account credentials and reviewing IAM and Compute audit logs for unauthorized token use after 04:33 UTC on 30 December 2026.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise: Compromise Software Supply Chain | T1195.002 | Four version 99.0.0 packages were published to PyPI to win dependency confusion resolution |
| Unsecured Credentials: Cloud Instance Metadata API | T1552.005 | The stealer queried metadata.google.internal with Metadata-Flavor Google for the default service account OAuth token, email and project ID |

## IOCs

### Domains

```
tp406312.requestcatcher.com
```

### Full URL Paths

```
https://tp406312.requestcatcher.com/x/
```

### Splunk Format

```
"tp406312.requestcatcher.com" OR "https://tp406312.requestcatcher.com/x/"
```

### File Hashes

```
aa2e1c385f8a5da78d6e2dff00e94d14c04c3bda7d844ba221e1ef5bb5ed029a
409b306d6f287eea19f6a222b4bf86cae4256fc352b0af0301756ed982d1182b
ff041866883cae38d17250a0c2ea3d4d9b3d694508e1e81239e353ac15a95944
c192f37ca22fba6c852741e58102e355e79535ed2367c6520d6e4876fc850df0
```

### Package Indicators

```
pypi:recursiveai@99.0.0
pypi:tenpureto@99.0.0
pypi:recursive-common@99.0.0
pypi:recursiveai-cli@99.0.0
```

### Affected Platforms

```
PyPI
Google Cloud compute instances
Python build environments
```

## Detection Recommendations

Search Python requirements, lockfiles and build logs for version 99.0.0 of recursiveai, tenpureto, recursive-common and recursiveai-cli, and treat any build that executed setup.py as compromised even if the package was never imported. Alert on outbound HTTPS POST traffic to tp406312.requestcatcher.com and on requests carrying the User-Agent pypi-depconf/1.0. Watch for processes opening metadata.google.internal with a Metadata-Flavor header from build steps or library imports, and review Google Cloud service account audit logs around 30 December 2026. Rotate all environment secrets and revoke exposed Google Cloud service account credentials on affected hosts, then pin internal package resolution to a private index to reduce dependency confusion exposure.

## References

- [Vigilance] recursiveai and tenpureto PyPI GCP Token Stealer (2026-12-30) — https://vigihq.com/attacks/recursiveai-pypi-gcp-stealer-2026

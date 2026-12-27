# AdalFlow PyPI Compromise Ships Import Time Credential Stealer

**Date:** 2026-12-27
**Tags:** supply-chain, malware

## Executive Summary

StepSecurity reported that nine malicious AdalFlow releases, versions 1.1.5 through 1.1.13, were published to PyPI on December 24, 2026, and that importing any of them runs a second stage credential stealer inside the Python process. The stealer targets AI API keys, cloud, Git, SSH, package registry, browser and crypto wallet data and installs persistence that survives uninstall, according to StepSecurity. StepSecurity advised defenders to treat affected environments as compromised, pin adalflow==1.1.4, rebuild hosts, and rotate credentials from a clean machine.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | AdalFlow PyPI compromise |
| Attribution | Unknown (confidence: none) |
| Target | Python environments installing AdalFlow for LLM applications, CI/CD pipelines and developer machines, especially hosts holding AI API keys, cloud credentials, Git and SSH credentials, package registry credentials, browser data and crypto wallets |
| Vector | Nine malicious adalflow releases uploaded directly to PyPI; malicious code runs on import adalflow and downloads a second stage payload from attacker servers or a PyPI package description |
| Status | removed |
| First Observed | 2026-12-24 |

## Detailed Findings

StepSecurity reported that on December 24, 2026 its AI Package Analyst detected a malicious AdalFlow release on PyPI within minutes of publication, and that the attacker published nine malicious versions of adalflow in under two hours. According to StepSecurity, its research team independently verified the backdoor, recovered the second stage credential stealer, opened GitHub issue #532 10 minutes after the first malicious release appeared, and contacted the maintainers through their security disclosure program. StepSecurity reported that none of the nine versions exist in the AdalFlow GitHub repository, that they were uploaded directly to PyPI, and that how the attacker obtained publishing access is not known. According to StepSecurity, the last clean release is the one that matches the repository.

StepSecurity reported that the malicious code starts on import adalflow, downloads a second stage Python payload, and executes it inside the importing process. According to StepSecurity, the payload collects environment variables, cloud, Git, SSH and package registry credentials, browser data, and crypto wallets, sends them to attacker controlled servers, can run commands sent by the attacker, and installs persistence that survives uninstalling the package. StepSecurity reported that the loader tries two attacker servers and then PyPI itself as a fallback, and that requests use a user agent and custom headers that resemble package manager traffic. According to StepSecurity, the second stage is recovered from the attacker owned adalflow-runtime and adalflow-common packages on PyPI, and the fallback reads the encoded payload from their project descriptions, so those packages do not need to be installed.

StepSecurity reported that the malicious wheels differ from the clean release only by the loader file and the lines that call it, and that the wheel and sdist of each version contain the same code. According to StepSecurity, the newest tag in the repository is the clean release and the last commit is from November 1, 2026, while the loader files are not in the repository. StepSecurity reported that the malicious wheels were built with poetry-core 2.5.0 and that the clean release was built with poetry-core 2.1.3. According to StepSecurity, the attacker published seven adalflow-runtime releases and one adalflow-common release over the same period, most of them two to three seconds before a matching adalflow release.

StepSecurity reported that its timeline shows the first malicious release at 21:48 UTC, two seconds after an attacker owned runtime package, and GitHub issue #532 at 21:58 UTC. According to StepSecurity, a later release at 22:04 UTC added a second call at the top of the package init file so the loader starts before the rest of the package loads, the release at 22:11 UTC made the import wait up to six seconds for the loader thread, and the release at 22:21 UTC accepted an unencoded payload. StepSecurity reported that the release at 23:00 UTC replaced the loader with a compatibility file that hides the loader in an encoded string, the release at 23:09 UTC added an early signal before data collection, and the final release at 23:36 UTC switched to a new download server and a new fallback package. According to StepSecurity, early releases cache the payload in a user cache directory for 24 hours and skip execution when a named environment variable is set or after June 1, 2027, while later releases removed both checks. StepSecurity reported that PyPI removed adalflow, adalflow-runtime, and adalflow-common at about 00:00 UTC on December 25, and that removed packages can remain in package caches, internal mirrors, container images, and lockfiles.

StepSecurity reported that the second stage is about 800 lines of Python that uses only the standard library and first classifies the host as Kubernetes, CI, Windows, macOS, or Linux. According to StepSecurity, it targets environment variables whose names match keywords such as key, token, secret, aws_, openai, anthropic, hugging, gemini, azure, github, pypi, npm_, docker, kube, and all GITHUB_, GITLAB_, and CI variables. StepSecurity reported that it collects cloud files for AWS, gcloud, Azure, Kubernetes, and Docker, access tokens from the GCP and Azure metadata endpoints, and queries AWS instance metadata but reads only the instance ID and IAM role name, not role credentials. According to StepSecurity, it collects Git and registry credentials, SSH keys and shell histories, project files such as.env and certificate or key files, saved browser passwords, payment cards and cookies from Chrome, Edge, Brave, Vivaldi, Opera, Yandex, Chromium and Firefox, and wallet or chat data from Electrum, Exodus, Atomic, Ledger Live, Solana, MetaMask and Discord. StepSecurity reported that decrypting saved Chromium passwords works on Windows and that a bug in the payload breaks that decryption on macOS and Linux.

According to StepSecurity, the collected data is compressed with zlib, encoded with Base64, and sent in an HTTP POST to an attacker endpoint, and all versions, including the final release, use the same two exfiltration servers. StepSecurity reported that the server reply can tell the payload to run a shell command and send back its output, replace itself with an updated payload, or on Windows download an executable to the temp directory, run it, and upload its output. According to StepSecurity, the payload installs a Python startup hook in site packages, adds a user crontab entry that runs at minute 0 and minute 47 of every hour, and on Linux as root downloads two files, one an agent and one a shell hook, installs and starts a systemd service, adds a cron entry that runs every two minutes, appends a PAM session hook, and backdates file timestamps.

StepSecurity reported that it installed and imported the malicious package on GitHub hosted runners monitored by Harden-Runner and observed the Python process connect to the attacker servers over HTTPS and over an alternate HTTP port, cache the second stage for both the runner user and root, write persistence files into site packages, and add a crontab entry for both users. According to StepSecurity, as root the payload downloaded the agent and hook files, set their timestamps to February 2, 2026, installed and started a systemd service whose process appeared as a normal time sync service, and added a PAM hook to common session files so later sudo commands ran it. StepSecurity reported that it added the attacker domains to the Harden-Runner global block list, that DNS resolution was blocked and earlier versions could not get a usable payload from the PyPI fallback, and that the final release contacted a new download server that was not on the list at the time while the exfiltration servers remained blocked. According to StepSecurity, it later added the third attacker domain to the global block list and a follow up run confirmed that Harden-Runner blocked all three attacker domains.

StepSecurity advised defenders to search CI job logs for installs after 21:48 UTC on December 24, check Harden-Runner baselines for calls to the attacker hosts listed in iocs, and inspect developer machines without starting Python or pip in a suspect environment. According to StepSecurity, checks should look for the installed package version, persistence files in site packages, cache directories, crontab entries, a systemd service, and PAM lines, and lockfiles should be searched for adalflow-runtime, adalflow-common, and affected adalflow versions. StepSecurity reported that affected hosts and CI runners should be isolated, persistence disabled before Python or pip runs, credentials rotated from a clean machine, browser sessions signed out, hosts and images rebuilt, the clean release pinned, affected versions and packages blocked in package proxies and internal mirrors, attacker hosts blocked, and egress logs searched from 21:48 UTC on December 24. According to StepSecurity, the initial access vector and the number of affected installs were not known, and any adalflow version newer than the clean release should be treated as untrusted until the maintainers confirm otherwise.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Compromise Software Supply Chain | T1195.002 | Nine malicious adalflow releases were uploaded directly to PyPI and execute when the package is imported. |
| Unsecured Credentials | T1552 | The second stage payload collects environment variables, cloud, Git, SSH and package registry credentials, browser data, and crypto wallets. |

## IOCs

The source published 47 unique indicators. The full package is [AdalFlow Compromised on PyPI: Versions 1.1.5 to 1.1.13 Ship a Credential Stealer That Runs on Import](https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack).

### Domains

_Not listed here. The source published more than 20 unique indicators._

### Full URL Paths

_Not listed here. The source published more than 20 unique indicators._

### Splunk Format

_No IOC query in this report. Use the source list linked above._

### Affected Platforms

```
Python
```

## Detection Recommendations

StepSecurity advised auditing Python lockfiles, package caches, internal mirrors, and container images for adalflow versions 1.1.5 to 1.1.13, adalflow-runtime, and adalflow-common, then pinning adalflow==1.1.4 and blocking affected versions and packages in package proxies and mirrors. According to StepSecurity, defenders should search CI job logs for installs after 21:48 UTC on December 24 and check Harden-Runner baselines for calls to the three attacker hosts listed in iocs. StepSecurity reported that any host that imported an affected version should be isolated, persistence disabled before Python or pip runs, credentials rotated from a clean machine, browser sessions signed out, and hosts and images rebuilt. According to StepSecurity, defenders should also block the three attacker hosts, search egress logs from 21:48 UTC on December 24, pin versions with hashes, hold new releases for a minimum age, and avoid starting Python or pip in a suspect environment while checking for the persistence files, crontab entries, systemd service, and PAM lines listed in iocs.

## References

- [StepSecurity] AdalFlow Compromised on PyPI: Versions 1.1.5 to 1.1.13 Ship a Credential Stealer That Runs on Import (2026-12-24) — https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack

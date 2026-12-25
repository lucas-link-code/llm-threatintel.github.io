# Official Milvus Python SDK pymilvus Hijacked on PyPI to Deliver Import Time Credential Stealer

**Date:** 2026-12-25
**Tags:** supply-chain, malware

## Executive Summary

JFrog Security Research reported that the official Milvus Python SDK pymilvus was hijacked and version 3.0.6 was published to PyPI with a credential stealer that runs at import, and that any application, notebook, test run or CI job that ran import pymilvus started a background thread collecting environment variables, shell history and credential files for AWS, Azure, Kubernetes, Vault, Git and AI coding tools including Claude Code, Codex, Gemini and OpenCode. The package has about 3.3 million monthly downloads, and a coding bug stopped the network call, but JFrog Security Research advised treating hosts that imported the version as exposed. Defenders should check whether pymilvus 3.0.6 or 3.1.0rc122 is installed, uninstall it, pin pymilvus==3.0.5 and rotate cloud, Git, Vault, Kubernetes and AI tool credentials on affected hosts and pipelines.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | pymilvus PyPI compromise |
| Attribution | Unknown attacker who abused the project CI bot account sre-ci-robot, according to JFrog Security Research (confidence: none) |
| Target | Applications, notebooks, test runs and CI jobs that ran import pymilvus, including credentials for cloud, Kubernetes, Vault, source control and AI coding tools |
| Vector | Compromise of a legitimate release workflow: a push straight to master by the project CI bot account without a pull request and a published release that the project's own Trusted Publishing pipeline built and uploaded to PyPI |
| Status | removed |
| First Observed | 2026-12-22 |

## Detailed Findings

According to JFrog Security Research, the official Milvus Python SDK, pymilvus, was hijacked and version 3.0.6 was published to PyPI with an import time credential stealer, in a package with about 3.3 million monthly downloads. JFrog Security Research reported that the attacker did not upload a lookalike package: the code was committed to the legitimate milvus-io/pymilvus GitHub repository and built and published by the project's own release workflow. The researcher credited on the report is Guy Korolevski of JFrog Security Research.

The report states that the project's CI bot account, sre-ci-robot, pushed the payload straight to master without a pull request and then published release v3.0.6, which the project's own Trusted Publishing pipeline built and signed off on the upload to PyPI. The code was reverted on GitHub a minute later, but the malicious package stayed on PyPI as the latest version until it was removed, so a plain pip install pymilvus in that window pulled it. SafeDep also noted a second malicious build, pymilvus 3.1.0rc122, uploaded to TestPyPI.

JFrog Security Research reported that the only modified file is pymilvus/__init__.py, where 162 lines were placed above the original Zilliz copyright header, and that the rest of the SDK is unchanged and works as expected. The injected block opens with a docstring written in Chinese that reads like the attacker's planning notes, titled as a supply chain injection for the pymilvus package, naming the top of pymilvus/__init__.py as the injection point, and stating that every process importing pymilvus would trigger collection once the package reached PyPI. The report says the docstring lists design goals of standard library only code, a background thread so the import does not block, every call wrapped in try/except so the host never breaks, no output, gzip compression, and a 3 second timeout.

According to JFrog Security Research, any application, notebook, test run or CI job that ran import pymilvus on the malicious version started a background thread that collected environment variables, shell history, and credential files for AWS, Azure, Kubernetes, Vault, Git, and AI coding tools such as Claude Code, Codex, Gemini and OpenCode. The report describes _collect_files() as building two lists, one of single files each read up to 512 KB and one of directories walked two levels deep that skip any file over 512 KB, plus a separate function _collect_proc1() that parses /proc/1/environ into a dictionary, because in a container PID 1 is usually the main application and its environment often carries deployment secrets.

JFrog Security Research listed the process secret targets as os.environ and /proc/1/environ; the shell targets as .bashrc, .profile, .zshrc, .bash_profile, .zshenv, .bash_history and .zsh_history; the cloud and infrastructure targets as ~/.aws, ~/.aws/config.toml, ~/.aws-saml, ~/.aws-vault, ~/.config/aws-vault, ~/.azure, ~/.kube, ~/.vault-token and /etc/config; the source control targets as ~/.git-credentials, ~/.gitconfig, ~/.gitlab-token, ~/.gitlab-cli/config.yml and ~/.config/git-credential-manager; and the AI tool targets as ~/.claude, ~/.claude.json, ~/.config/Claude, ~/.codex, ~/.config/codex, ~/.openai, ~/.config/openai, ~/.gemini/oauth_creds.json, the OpenCode auth.json and opencode.json files, and ~/.openclaw/openclaw.json. The report noted that the AI tool targets stand out because a developer working with a vector database SDK is likely to also run AI coding assistants, and their config folders hold API keys and OAuth tokens.

According to JFrog Security Research, _send() packs everything into one JSON object tagged with a source value of pymilvus and a UTC timestamp, compresses it with gzip and POSTs it over plain HTTP to the collector on port 8080, with all exceptions swallowed. The report states that the function runs in a daemon thread started at import time and that afterwards the code deletes its helper functions and aliased imports from the module namespace, with a comment that translates to clean the namespace, leave no trace, so inspecting pymilvus at runtime shows nothing unusual.

JFrog analysis confirmed that the published version never reaches the network call. According to the report, the _dirs list mixes (path, label) tuples with plain strings, starting with a home directory value appended with /.kube, and the loop unpacks every entry as a pair with the unpacking happening outside the inner try. When the loop reaches the .kube string it raises ValueError: too many values to unpack, the error leaves _collect_files(), the outer try in _send() catches it, and urlopen is never called, so files from the first seven directories, including ~/.claude and ~/.aws, were read and then thrown away. The report states that the crash does not depend on which files exist on the machine and that JFrog reproduced it with a stub list of the same structure, and it concludes that control of one CI bot account was enough to push code to master without review, cut a release, and have Trusted Publishing sign off on the upload while the quick revert on GitHub left the source looking clean.

JFrog Security Research reported that the payload is simple, unobfuscated Python and that its target list places AI coding assistants next to cloud and Git credentials as a standard part of a developer stealer's collection. The report says the package is already detected by JFrog Xray and JFrog Curation under the Xray ID listed in its IoC section, which also records the GitHub commit, the pull request on branch probe-inject, the account sre-ci-robot, and the docstring string. Defenders can check the installed version without importing the package by running pip show pymilvus, uninstall it if 3.0.6 or 3.1.0rc122 is present, pin pymilvus==3.0.5 as the last known clean release, and search lockfiles, container images, CI caches and internal mirrors for the affected versions.

JFrog Security Research recommended blocking the collector IP and searching network logs for connections to it on port 8080, assuming compromise and rotating every credential reachable from a host if any connection is found, and rotating cloud, Git, Vault, Kubernetes and AI tool credentials on hosts and CI jobs that imported the malicious version even when no connection is found.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise: Compromise Software Supply Chain | T1195.002 | The attacker used the project CI bot account and the project's own release workflow to publish the malicious pymilvus release to PyPI. |
| Unsecured Credentials: Credentials In Files | T1552.001 | The payload read cloud, source control, and AI coding tool credential files under the user home directory at import time. |

## IOCs

### Domains

_Indicators as printed in the JFrog Security Research report. The hashes array holds the GitHub commit SHA from that report; no file hashes were published. Both package versions are detected under XRAY-1214168. The report also lists GitHub PR #4035 on branch probe-inject under account sre-ci-robot, and the docstring string Supply chain injection: pymilvus package._

### Full URL Paths

_Indicators as printed in the JFrog Security Research report. The hashes array holds the GitHub commit SHA from that report; no file hashes were published. Both package versions are detected under XRAY-1214168. The report also lists GitHub PR #4035 on branch probe-inject under account sre-ci-robot, and the docstring string Supply chain injection: pymilvus package._

### Splunk Format

_No IOCs available for Splunk query_

### File Hashes

```
89eb3cd11a3fa2ce9c0319c8b5fe64204f0e86be
```

### Package Indicators

```
pypi:pymilvus@3.0.6
pypi:pymilvus@3.1.0rc122
```

### Affected Platforms

```
PyPI
TestPyPI
Python
```

## Detection Recommendations

Run pip show pymilvus without importing the package to check the installed version, and if 3.0.6 or 3.1.0rc122 is present, uninstall it with pip uninstall pymilvus and pin pymilvus==3.0.5, the last known clean release. Search lockfiles, container images, CI caches and internal mirrors for pymilvus 3.0.6 and 3.1.0rc122, purge them, and rebuild affected images and environments. Block 131.162.125.176 and search network logs for connections to it on port 8080. If any connection is found, assume compromise and rotate every credential reachable from that host, working from a clean machine. Even with no connection found, rotate cloud, Git, Vault, Kubernetes and AI tool credentials on hosts and CI jobs that imported the malicious version and hold sensitive secrets. JFrog Security Research reports that JFrog Xray and JFrog Curation detect the package under XRAY-1214168.

## References

- [JFrog Security Research] That's Awkward - Official Milvus SDK on PyPI Hijacked, delivers a Credential Stealer that doesn't actually work (2026-12-22) — https://research.jfrog.com/post/pymilvus-pypi-compromise/

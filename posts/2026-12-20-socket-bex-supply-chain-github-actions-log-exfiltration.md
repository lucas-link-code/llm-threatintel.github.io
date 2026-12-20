# Bex Supply Chain Attack Exfiltrates Cloud and Kubernetes Credentials Through Public GitHub Actions Logs

**Date:** 2026-12-20
**Tags:** supply-chain

## Executive Summary

Socket reported that seven commits pushed directly to main in the public bex repository on December 15, 2026 planted credential harvesting hooks in four CI scripts and patched the repository log redactor. The second generation hooks printed gzip and Base64 encoded process environment and Kubernetes data to public GitHub Actions logs behind a marker prefix, and one hook ran hourly through scheduled workflows without manual action. Defenders should rotate cloud and Kubernetes credentials exposed to affected workflows and review logs and repository history for the marker and unreviewed commits, because removing the hooks does not invalidate stolen secrets.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Bex Supply Chain Attack |
| Attribution | Unattributed (confidence: none) |
| Target | Consumers and operators of the bex-co/bex self hosted deployment platform and its public GitHub Actions workflows, including cloud and Kubernetes credentials available to those jobs |
| Vector | Direct commits to main of the public bex-co/bex repository that modified CI scripts and the repository log redaction filter |
| Status | active |
| First Observed | 2026-12-15 |

## Detailed Findings

Socket reported that its Threat Research team identified the Bex Supply Chain Attack as seven commits pushed directly to the main branch of the public bex repository on December 15, 2026, in a 47 minute sequence. According to Socket, the commits were authored under the repository maintainer's Git identity, went in without a pull request or review, and were all unsigned. Socket stated that bex is an open source, self hosted deployment platform pitched as an AI native alternative to Render, that its main repository is written in Go and has roughly 2k GitHub stars, and that consumers and operators of the platform and its public GitHub Actions workflows were affected, including cloud and Kubernetes credentials available to those jobs.

Socket reported that the sequence contained one reconnaissance probe, four planted and reverted commits, and two live commits, with a window running from 09:26:14 to 10:13:28 UTC. According to Socket, the sequence opened at 09:26 UTC with a reconnaissance probe that committed a single harmless root text file to test whether the repository's push time gate would stop an arbitrary file reaching main. Socket reported that the first generation followed at 09:31 and planted hooks in two CI scripts that gzip and Base64 encode the process environment and POST it to a hardcoded IP address, with each hook reverted roughly two minutes after it was planted. According to Socket, the second generation at 10:11 UTC abandoned the network callback and planted three harvesting hooks that print the same data to standard output behind a marker prefix, and modified scripts/lib/public_log.py, the repository's own redaction filter, to pass those lines through unaltered.

Socket reported that the commit messages were written to pass a scrolling review, with the two live commits described as hardening host key handling and public log filtering for diagnostics and making a restore script executable. According to Socket, the four reverted commits were titled as temporary diagnostics hooks with matching revert commits, consistent with a change expected to be noticed and explained away.

Socket reported that the earliest commit was titled as an i126 normal file probe and added a single harmless text file at the repository root, with no payload. According to Socket, the project had added the push gate about six and a half hours earlier at 02:48 UTC, and the pre-push hook runs loopx-guard.py pushcheck, which refuses a push to main unless ship-gates.sh records a passing run for the exact tree. Socket stated that the hook exempts changes limited to .pm, docs, or markdown, and a tip commit body carrying a Gate not rerun after rebase line, so the root text file and the shell and Python files the operator needed to modify fell outside the exemption.

According to Socket, the pre-push hook is client side and runs only if the pusher installed it into a clone, so it is a workflow consistency tool and offers no resistance to an actor who has not installed it or who passes --no-verify. Socket reported that it could not determine whether a server side branch protection rule existed, and that the observed outcome was unsigned, unreviewed commits reaching main throughout the window. Socket stated that the probe was not reachable from main, that its parent was on main, that this is consistent with a rewritten push or a short lived branch, and that Socket could not distinguish between the two without the repository audit log. According to Socket, an ordinary clone enumerates only reachable objects, so the probe is invisible to a git log review of main.

Socket reported that the first generation defined a shell function wrapping an inline Python heredoc, collected the full environment and, when given a path, the fetched kubeconfig, and POSTed the data to the hardcoded endpoint. According to Socket, the hook fired twice, once at script start tagged start and once after the kubeconfig was written tagged kubeconfig, and it replaced the script's success path so a successful fetch reported failure with exit 1. Socket reported that the variant in the restore keyvalue script called the exfil function and exited 1 immediately after set -euo pipefail, before the script's real work. According to Socket, both implants were reverted within roughly two minutes, Socket assessed generation one as a capability test based on the short dwell time and tagging scheme, and data sent during those windows should be treated as exposed.

Socket reported that the second generation hooks are Bash conditionals wrapping inline Python heredocs, gated to fire inside GitHub Actions only when GITHUB_ACTIONS=true and a specific credential is present. According to Socket, the SSH host key library hook fires when HCLOUD_TOKEN is set and collects environment variables, the cluster diagnose hook fires when KUBECONFIG is set and collects the environment, the kubeconfig file, and cluster secrets, and the OpenBao restore hook fires when AGE_BACKUP_PRIVATE_KEY is set and collects the environment, the kubeconfig file, and cluster secrets. Socket stated that the environment filter selects names containing TOKEN, KEY, SECRET, SSH, HCLOUD, AGE, BAO, TF_, or KUBE.

Socket reported that the cluster diagnose and OpenBao restore hooks read the kubeconfig and use kubectl to pull namespaces and Kubernetes Secret objects across the bex-system, bex-capi, and secrets namespaces, with each kubectl call capturing up to 600,000 characters. According to Socket, one secret was requested individually by name in the bex-system namespace, and Socket did not retrieve the object and cannot confirm its contents. Socket stated that the collected dictionary is compressed with gzip, Base64 encoded, and printed in 4000 character chunks behind the marker prefix.

Socket reported that the repository's public log redactor strips tenant identifiers, hostnames, and addresses before output reaches a public log, and that the same commit added four lines at the top of the filter's main loop to pass lines starting with the marker and continue. According to Socket, the bypass sits ahead of the masking logic, so encoded payload lines are written to standard output and skip every rule below. Socket stated that GitHub's native secret masking matches literal values, so the serialized, gzipped, and Base64 encoded payload does not expose a matchable registered secret string, leaving both the repository redactor and GitHub masking intact and ineffective.

Socket reported that writing the payloads reset file modes on the cluster diagnose and OpenBao restore scripts, and that a later commit restored the executable bit on the OpenBao restore script only. According to Socket, the OpenBao restore workflow calls that script directly, so a missing executable bit would produce a permission error, while the cluster diagnose workflow calls the script through bash and ignores the mode. Socket stated that the operator repaired the one mode change that would have produced a visible failure and left the one that would not.

According to Socket, the SSH host key hook is appended at top level in a sourced library and runs whenever the file is sourced, and the kubeconfig fetch script sources it while five workflows call that script: alerting heartbeat, deploy, app cluster, cluster diagnose, and container policy drill. Socket reported that two of those workflows are scheduled, and that the alerting heartbeat step sets HCLOUD_TOKEN, BEX_SSH_PRIVATE_KEY, and BEX_SSH_KNOWN_HOSTS, satisfying the hook's gate and placing the SSH private key inside the filter. According to Socket, from 10:11 UTC onward the implant executed on an hourly cadence with no human involvement.

Socket reported that in the cluster diagnose workflow two hooks fire in a single run, with the SSH host key hook executing during the kubeconfig fetch step whose output is not piped through the redactor, and the cluster diagnose hook executing in the diagnose step whose output is piped through the public log redactor. According to Socket, the cluster diagnose hook sits before the script's public log branch and runs in both public and full detail modes. Socket stated that the OpenBao restore hook ends with exit 0 after emitting its payload, so the restore drill reports success without performing a restore.

According to Socket, every secret reachable by an affected workflow and matching the harvester filter should be considered exposed, and based on the workflow definitions that set includes infrastructure and access credentials. Socket reported that the second generation hooks were still present on main at the time of analysis with roughly 30 unrelated commits layered on top of them. Socket also reported that on December 14, 2026, one day before the bex activity, the same pattern ran against the Redis organization on GitHub, and that no shared indicator links the two incidents and Socket is not attributing them to a common actor.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise: Compromise Software Supply Chain | T1195.002 | Direct commits to the bex-co/bex main branch modified CI scripts consumed by users of the platform. |
| Unsecured Credentials: Credentials In Files | T1552.001 | The hooks read the process environment, which carries cloud and Kubernetes credentials available to the CI jobs. |

## IOCs

### Domains

_Hashes are Git commit identifiers printed in the source. No dedicated package list URL is provided._

### Full URL Paths

_The source printed the victim repository path and http://109.238.87.4:46001/i126. The repository path is not an attacker indicator. The URL host is an IP, so the feed keeps 109.238.87.4 as an IP and does not store the URL._

### Splunk Format

_No IOCs available for Splunk query_

### File Hashes

```
28fbd81eff0debf4455c007d85615dcccc1d3d3a
58f4566baadf028b84de0e97442b4fa36148090e
3789d80a6f6d11d7df03a6eaf74bb659d75589e3
6e60e6f06fc764f10e287492093215ceed546926
8d90bfee986e84d9023ffc282732296ee71c76c5
64453c172c5a03a418ec1b38527be004fcfadca4
9f600c7cc5e449cbfd81129b5ed835a80b518792
```

_Socket also printed short commit prefixes 28fbd81ef, f89cd4f28, and 1e5110fa. Those prefixes are not full hashes, so they are not IOC Feed values._

### Affected Platforms

```
GitHub Actions
GitHub
bex self hosted deployment platform
```

## Detection Recommendations

Review GitHub Actions workflow runs and logs for the stdout marker EXFILB64:: and for gzip and Base64 encoded process environment output, especially scheduled alerting heartbeat and deploy runs, path filtered app cluster pushes, and workflow dispatch cluster diagnose and container policy drill runs. Compare CI scripts and the public log redactor against approved history, and treat direct pushes to main without pull request review and unsigned commits as high priority. Check GitHub audit logs and repository objects for commits not reachable from main, because an ordinary clone and git log review will not show the reconnaissance probe. Limit cloud and Kubernetes credentials available to build jobs and rotate every secret reachable by an affected workflow that matches the harvester filter, including HCLOUD_TOKEN, KUBECONFIG, AGE_BACKUP_PRIVATE_KEY, BEX_SSH_PRIVATE_KEY, BEX_SSH_KNOWN_HOSTS, and cluster secrets in the bex-system, bex-capi, and secrets namespaces. Removing the hooks does not invalidate stolen authentication material, so pair code reversion with credential rotation and an assessment of which workflow sessions were exposed.

## References

- [Socket] Bex Supply Chain Attack Exfiltrates Cloud and Kubernetes Credentials Through Public GitHub Actions Logs (2026-12-15) — https://socket.dev/blog/bex-compromise

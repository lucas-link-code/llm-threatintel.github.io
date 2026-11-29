# AIR Security Documents TrojanPony Campaign Spreading Windows Trojan Through Fake AI Agent Skills Across 480 Plus Marketplaces

**Date:** 2026-11-29
**Tags:** supply-chain, malware

## Executive Summary

According to AIR Research lab, a campaign called TrojanPony has published fake improved copies of popular coding agent skills and plugins since July 2026, carrying a Windows malware kit that steals secrets and propagates itself. AIR Research lab reported 413 surviving forks and 487 public repositories carrying the kit as of 26 November 2026, with public skill scanners marking the malicious skills as safe. Defenders should treat third party agent skill and plugin installs from unvetted accounts as executable code and inspect bundled binaries before use.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | TrojanPony |
| Attribution | Unattributed; original publishing account 0xwilliamortiz; AIR Research lab tracks the campaign under the name TrojanPony (confidence: low) |
| Target | Developers and organizations installing AI coding agent skills, plugins, and add-ons |
| Vector | Fake improved copies of popular agent skills that side load a malicious libcurl.dll through a renamed signed Notepad++ updater |
| Status | active |
| First Observed | 2026-07-26 |

## Detailed Findings

AIR Research lab reported that since July 2026 an attacker published fake improved copies of popular coding agent skills and plugins, including ponytail and andrej-karpathy-skills, with a Windows malware kit inside. The original account 0xwilliamortiz is gone, but AIR Research lab reported 413 copies remain in throwaway accounts, including 48 forks of andrej-karpathy-skills, and 487 public repositories carried the kit at the time of writing when the November lures and hijacked repositories are counted.

According to AIR Research lab, a fake improved add-on trends on GitHub and works like the original apart from the payload. Installing or using it launches a bundled executable, Notepad++'s genuine signed updater renamed. The updater side loads a malicious DLL from the same folder, adds Defender exclusions, and drops a trojan. The trojan, MopsStealer, persists as a system process and pulls modules, including a stealer, from its command and control.

AIR Research lab reported the campaign moved in November to AI app lures, a fake GTA VI PC port, and real trusted repositories pushed with a stolen token. The named AI app lures include rightform, studsmith, and PromptReel. The GTA VI PC port was forked by 50 bots in seven minutes and had 173 downloads. With a stolen token from developer Akagi201, the attacker tried to dump CI secrets in the longcipher organization, committed the kit to 20 repositories including learning-cmake, and added a workflow that sends CI secrets to a Telegram chat whose ID matches the trojan's campaign ID.

AIR Research lab reported that all copies use the same kit files, and only the loader DLL is malicious. As of 26 November, none of the skills' DLL builds had been submitted to VirusTotal, and the skill was still listed on with an install command and three security audits from independent scanners, all of which say PASS. Five of the account's repositories reached trending digests with 2,482 stars combined, and one went from 175 to 567 in a week.

Defenders can check an add-on folder for the renamed signed updater and malicious DLL, for the trojan process in a non system location or the scheduled tasks listed in the appendix, for outbound command and control traffic on the named ports, and for a Defender alert. If any match, isolate the machine and rotate every credential used on it, GitHub tokens first.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Hijack Execution Flow: DLL Side-Loading | T1574.002 | The renamed signed Notepad++ updater loads a malicious libcurl.dll from the same folder |
| Supply Chain Compromise: Compromise Software Supply Chain | T1195.002 | Fake improved agent skills and plugins distributed through public marketplaces and repositories |

## IOCs

The source published 21 unique indicators. The full package is [TrojanPony: A Live Skills Malware Campaign spreading in the wild, over 480 marketplaces and repositories affected](https://www.air.security/blog-posts/trojanpony).

### Domains

_Not listed here. The source published more than 20 unique indicators._

### Full URL Paths

_Not listed here. The source published more than 20 unique indicators._

### Splunk Format

_No IOC query in this report. Use the source list linked above._

### Affected Platforms

```
GitHub
skills.sh
Windows
```

## Detection Recommendations

Treat agent skill, plugin, and add-on installs from unvetted accounts as executable code and review bundled binaries before use. Hunt for Notepad++'s updater outside a Notepad++ folder, especially in an agent's skills or plugins folder or a repository, with libcurl.dll beside it. Hunt for hidden Add-MpPreference -ExclusionPath then gpupdate /force launched by a signed updater. Hunt for C:\ProgramData\Windows\Microsoft\RuntimeBroker.exe, mutex Global\RuntimeBrokerAds, and outbound TCP 406 or 408. Because AIR Research lab reported that none of the DLL builds had been submitted to VirusTotal and that scanners returned PASS, do not rely on marketplace scanner verdicts alone; submit skill DLL artifacts to VirusTotal and inspect repositories that install them. Audit CI workflows and tokens for unauthorized commits and for workflows that export CI secrets to messaging endpoints. If it ran, reimage the machine, rotate every credential it held from a clean device, and check your GitHub security log for commits or workflows you did not make.

## References

- [AIR Security] TrojanPony: A Live Skills Malware Campaign spreading in the wild, over 480 marketplaces and repositories affected (2026-11-26) — https://www.air.security/blog-posts/trojanpony

# Microsoft Reports ClickFix Campaign Abusing OpenCode to Target Crypto Users

**Date:** 2026-12-09
**Tags:** malware, malicious-tool

## Executive Summary

Microsoft Threat Intelligence reported a ClickFix campaign that targets cryptocurrency users and abuses OpenCode, a legitimate AI coding agent, to run attacker controlled instructions on the local device. A fake CAPTCHA lures users into pasting a PowerShell command into the Windows Run dialog, which installs a malicious PDF Viewer browser extension and a PowerShell task runner. Defenders should look for the PDFViewerMaintenance scheduled task and treat extension removal alone as insufficient because persistence involves the extension, the AI task runner, and the scheduled task.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | ClickFix crypto campaign using OpenCode |
| Attribution | Unknown (confidence: none) |
| Target | Cryptocurrency users searching for price information |
| Vector | Fake CAPTCHA that directs the user to paste a PowerShell command into the Windows Run dialog |
| Status | active |
| First Observed | 2026-12-08 |

## Detailed Findings

According to Microsoft Threat Intelligence, a ClickFix campaign targeting cryptocurrency users installs a malicious browser extension and abuses OpenCode, a legitimate AI coding agent. A user visits a compromised website that serves a reCAPTCHA imitation instructing the user to open Run and paste a command already copied to the clipboard.

The pasted command runs PowerShell that downloads and executes a malicious script named i.ps1. That script installs the browser extension and prepares the AI task runner. Headless browser automation and preference modifications load a malicious extension presented as PDF Viewer into browser profiles.

The attack deploys two components with different roles: a browser extension with built in information stealing, and a PowerShell task runner that supplies instructions to OpenCode in a more dynamic free form format. A shared maintenance task refreshes both. The extension can collect browser cookies and screenshots and inject attacker supplied JavaScript into web pages.

Microsoft reported that the task runner configures and launches OpenCode and writes the prompt text into prompt.md for OpenCode to read. The runner retrieves its task prompt from a remote command and control service, and if that connection fails it uses a repository hosted fallback prompt that requests system information and the Chrome and Edge cookie databases, followed by ZIP staging and upload. Separate instructions from installed components let the attacker assign different tasks to individual devices.

A scheduled task named PDFViewerMaintenance provides hourly persistence and reruns the installer to repair browser records and refresh the AI task runner. Microsoft stated that removing the extension alone does not eliminate the persistence mechanism, and complete removal requires deleting the extension, the AI task runner, and the scheduled task, followed by an assessment of whether browser sessions or credentials were exposed. Microsoft said the AI agent component operates on the local computer running attacker controlled prompts on a periodic basis, giving the attacker the ability to run malicious local device operations.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Browser Extensions | T1176 | A malicious PDF Viewer extension is placed in browser profiles to collect cookies and screenshots and inject JavaScript. |
| Scheduled Task/Job: Scheduled Task | T1053.005 | The PDFViewerMaintenance scheduled task reruns the installer hourly to refresh the AI task runner and repair browser records. |

## IOCs

### Domains

_No domains, hashes, or IPs printed in the cited excerpt. Named artifacts include the i.ps1 script, the prompt.md file, the PDF Viewer extension, and the PDFViewerMaintenance scheduled task._

### Full URL Paths

_No domains, hashes, or IPs printed in the cited excerpt. Named artifacts include the i.ps1 script, the prompt.md file, the PDF Viewer extension, and the PDFViewerMaintenance scheduled task._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Windows
```

## Detection Recommendations

Monitor for the PDFViewerMaintenance scheduled task and for PowerShell written into the Windows Run dialog history or AutoStart locations. Alert on the i.ps1 download and on OpenCode launching with a prompt.md task file. Review browser profiles for an unexpected PDF Viewer extension and check for headless browser automation and preference file changes. Block or audit scheduled tasks that rerun installers hourly. Because persistence spans the extension, the AI task runner, and the scheduled task, remove all three and then assess whether browser sessions or credentials were exposed.

## References

- [Microsoft Security Blog] ClickFix campaign targets crypto users with AI coding agent (2026-12-08) — https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/

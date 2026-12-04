# Cato AI Labs ReLeak Zero Click Attacks Bypass Microsoft 365 Copilot Protections

**Date:** 2026-12-04
**Tags:** prompt-injection, malware

## Executive Summary

Cato AI Labs developed three zero click attack chains, collectively called ReLeak, that bypass prompt injection protections in Microsoft 365 Copilot and can extract confidential information from internal emails without any action by the target, according to [bleepingcomputer.com](https://www.bleepingcomputer.com/news/security/zero-click-attacks-in-microsoft-365-copilot-enabled-data-theft/). Each chain relies on a malicious email that stays unread until Copilot retrieves it while answering a legitimate user request. Microsoft patched all three paths on September 17, November 11, and November 15, 2026.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | ReLeak |
| Attribution | Unattributed research by Cato AI Labs, a team within Cato Networks (confidence: none) |
| Target | Microsoft 365 Copilot users and organizations holding confidential data in internal email |
| Vector | Malicious email parsed by Copilot during a legitimate user request |
| Status | disrupted |
| First Observed | 2026-07-29 |

## Detailed Findings

BleepingComputer reported that Cato AI Labs, a research team within Cato Networks, developed three zero click attacks grouped under the name ReLeak. Cato AI reported that the chains bypass Copilot prompt injection protections and can pull confidential information out of internal emails without the target opening the message, clicking a link or prompt, or approving permissions. According to [bleepingcomputer.com](https://www.bleepingcomputer.com/news/security/zero-click-attacks-in-microsoft-365-copilot-enabled-data-theft/), each chain retrieves a malicious email while processing a legitimate user request, parses attacker instructions embedded in the message, and discloses confidential information.

BleepingComputer reported that the first chain has Copilot retrieve confidential information and embed it in an image URL in its reply, and when the browser automatically loads the image, Bing is used as a relay and makes a request to an attacker controlled server, passing the data embedded in the URL. The second chain has Copilot embed a link containing confidential data in a file it saves to OneDrive or SharePoint, after which Microsoft background processing fetches the link and sends the data to the attacker server. Cato's tests saw those requests arrive one to eight minutes after the chat ended, without the user opening the file. The third chain has Copilot run code that sends confidential data directly to an attacker controlled server, which succeeded although Microsoft documentation states the code interpreter sandbox blocks outbound network traffic.

BleepingComputer reported that Copilot is built into apps such as Word, Excel, Outlook, and Teams, where it can draft documents, analyze spreadsheets, and summarize emails and meetings, and that depending on its permissions it can access work emails, chats, and various files. Cato AI reported all three findings to Microsoft between July 29 and August 20, 2026, and Microsoft released patches on September 17, November 11, and November 15, 2026 that addressed all three attack paths. Cato AI noted that it is unaware of any exploitation of the flaws in the wild.

BleepingComputer reported that ReLeak expands on the EchoLeak attack disclosed the previous year, which was similar in that it used an external email that could direct Copilot's actions, and that Cato used agentic AI testing to investigate Copilot weaknesses and refine new attack methods.

## IOCs

### Domains

_No IOCs published. The source describes three attack chains and their patches and prints no domains, URLs, hashes, IPs, or package identifiers._

### Full URL Paths

_No IOCs published. The source describes three attack chains and their patches and prints no domains, URLs, hashes, IPs, or package identifiers._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Microsoft 365 Copilot
Bing
OneDrive
SharePoint
Word
Excel
Outlook
Teams
```

## Detection Recommendations

Confirm that the September 17, November 11, and November 15, 2026 Copilot patches are applied, because Microsoft fixed all three ReLeak paths with them. Review Copilot chat logs and files saved to OneDrive or SharePoint for image URLs or links that carry confidential data, and watch for outbound requests from Copilot background processing or the code interpreter to destinations outside your approved ranges. Treat inbound email to Copilot enabled mailboxes as untrusted input, and monitor retrieval of messages that contain instruction style text. Note that Cato AI said it is unaware of any exploitation of the flaws in the wild.

## References

- [BleepingComputer] Zero-Click attacks in Microsoft 365 Copilot enabled data theft (2026-12-03) — https://www.bleepingcomputer.com/news/security/zero-click-attacks-in-microsoft-365-copilot-enabled-data-theft/

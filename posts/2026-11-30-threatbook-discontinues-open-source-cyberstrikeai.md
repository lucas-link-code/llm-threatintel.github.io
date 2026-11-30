# ThreatBook Discontinues Open Source CyberStrikeAI After Threat Actor Abuse

**Date:** 2026-11-30
**Tags:** malicious-tool, apt

## Executive Summary

ThreatBook, which acquired the open source AI penetration testing platform CyberStrikeAI toward the end of September 2026, said it is immediately discontinuing the tool following its abuse by threat actors, according to The Hacker News. ThreatBook said the platform and related projects were permanently removed from open source communities such as GitHub and warned users to be vigilant of forks that appear elsewhere. Defenders should treat CyberStrikeAI derived activity and naming conventions as hostile and keep behavioral monitoring in place, since independent forks remain accessible.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | CyberStrikeAI open source abuse |
| Attribution | Multiple threat actors abusing a legitimate security tool; specific actors not named for the tool abuse itself, with Storm-3358, Storm-0940, Onyx Sleet, Pearl Sleet, Crystal Typhoon and Salt Typhoon named for ARTEX activity (confidence: low) |
| Target | Victims of automated agentic attack activity, including education, government, logistics, hospitality, manufacturing, agriculture and education sectors, plus two AWS accounts and seven Amazon EKS clusters at one Wiz documented victim |
| Vector | Adversary use of the CyberStrikeAI AI penetration testing platform and related agentic offensive frameworks, including post exploitation, cloud intrusion and command and control |
| Status | removed |
| First Observed | 2026-11-30 |

## Detailed Findings

The Hacker News reported that China based cybersecurity company ThreatBook acquired the open source artificial intelligence penetration testing platform CyberStrikeAI toward the end of September 2026 and said it is immediately discontinuing the tool following its abuse by threat actors. ThreatBook said the platform and related projects have been permanently removed from open source communities such as GitHub, and warned that users should be vigilant of forks that appear elsewhere and question their safety and reliability.

Before its removal, the open source project had over 1,300 forks and 7,400 stars on GitHub, and other independent forks continue to remain accessible. The report described CyberStrikeAI as an AI native cybersecurity tool, a Go based platform that connects planning, execution, human oversight, evidence and replay in one auditable workspace. The repository README warned users to use it only on systems they own or are explicitly authorized to test, which the report said did little to stop bad actors from weaponizing it to automate intrusions at scale and within a short span of time.

The Hacker News reported that cybersecurity agencies from Italy and Switzerland warned about automated cyber attacks targeting organizations with agentic tools including ARTEX, CyberStrikeAI, CAIRN, PentAGI and DeepSeek Harness. CSIRT Italia said autonomous agents demonstrated the ability to conduct complex and persistent tasks, detect misconfigurations, correlate low impact vulnerabilities in complex attack chains, dynamically adapt their operational modules and write malicious code in real time to evade endpoint defenses. The Swiss National Cyber Security Centre said the number of AI agents accessible via the internet has almost doubled since October 2026, and the report framed the core concern as the dual use nature of agentic offensive frameworks.

Kaspersky researchers Kirill Antonov, Vladislav Vlasov and Dmitry Chizhmak described a campaign targeting education sector organizations in several countries across Africa and Latin America that used CyberStrikeAI for post exploitation, letting attackers escalate from reconnaissance to full domain compromise. The researchers said the implant ceases to be a simple tool for executing the operator's commands: the operator defines the task in general terms while the model determines which commands to send to the host and in what sequence, with strategic planning left to the human and technical steps delegated to the model.

According to Google owned Wiz, CyberStrikeAI was used as the command and control layer for a cloud intrusion that affected two Amazon Web Services accounts and seven Amazon EKS clusters after access through a stolen Terraform runner session. The attackers read the kubelet kubeconfig, created a privileged pod, gained remote code execution on a Jenkins controller to spawn a reverse shell to the attacker's server, escaped the pod to place a userland rootkit on the nodes, extracted credentials and API keys, and mined AI coding assistant session histories for production single sign on credentials.

The report described ARTEX as another framework folded into existing intrusion workflows. In October 2026, Microsoft said it observed a Cambodia based financially motivated threat cluster tracked as Storm-3358 using ARTEX to scan systems connected to the public internet, exploit flaws such as anonymous file upload and server side request forgery, and install open source remote access trojans. By November 2026, state sponsored actors from China and North Korea, and financially motivated groups including Storm-0940, Onyx Sleet, Pearl Sleet, Crystal Typhoon and Salt Typhoon, had integrated ARTEX into their tradecraft. Cisco Talos described ARTEX as an orchestration layer for rapid parallel reconnaissance and intrusion activity that turns exposed credentials or application weaknesses into broader access, persistence and data theft, and said resulting behaviors vary by campaign and should not be treated as a single fixed playbook.

The Hacker News reported that CyberStrikeAI is one of the key tools observed on ARTEX associated infrastructure, alongside PentAGI, ScopeSentry, VShell, Nessus, Interactsh, Acunetix, Fscan, Net Proxy Server (NPS), AdaptixC2, Mimikatz, Cobalt Strike, Gophish and Chisel.

Infrawatch reported more than 130 variants of ARTEX in the wild based on evidence from 128 AI assisted intrusions across 8,105 hosts running agentic offensive frameworks, with DeepSeek and Anthropic Claude the most popular models used by the frameworks. ARTEX accounted for 51.4% of framework detections, CyberStrikeAI 19.7%, AntiFox 11.9%, PentAGI 8.7% and ScopeWeaver 3.1%, and both ScopeWeaver and AntiFox are derivatives of ARTEX.

Shadowserver Foundation statistics cited in the report show the number of exposed AI attack framework instances globally touched a high of 4,262 on 23 November 2026 before dropping to 3,805 on 29 November 2026, with 775 instances in the U.S., 712 in China, 658 in Hong Kong, 236 in Singapore and 210 in Germany. ARTEX accounts for nearly 61% of observed publicly exposed instances, followed by PentestCode with 714 instances and CyberStrikeAI with 389, though not all identified servers may be used maliciously. Nearly nine in ten attacking IP addresses were fingerprinted as ARTEX Gateway, with CyberStrikeAI, Cairn, PentAGI and RedAmon making up the rest at five IP addresses or fewer each. About one in ten IP addresses sent exploit or injection payloads, primarily for CVE-2023-38646 in Metabase, CVE-2017-9841 in PHPUnit, CVE-2023-20198 in Cisco IOS XE and CVE-2024-36401 in GeoServer.

ThreatBook founder Feng Xue said the company is seeing a growing number of offensive attack frameworks and real world attacks that misuse these tools, and encouraged organizations to proactively use the best AI agents available to assess their exposures and weaknesses before attackers do. ThreatBook said commercial versions of ARTEX Pro and CyberStrikeAI Pro will be made available to verified enterprises through RedAgents.ai, its multi AI agent penetration testing platform, and that it reserves the right to immediately revoke access in the event of misuse. The report noted the continued misuse also prompted the original author of ARTEX to make that repository closed source and cease public development, and that ThreatBook became the copyright holder of ARTEX last month.

According to Palo Alto Networks Unit 42, more than 10 global campaigns carried out by different attackers deployed autonomous AI agents between July and September 2026 after gaining initial access via web shells deployed through vulnerable web applications, targeting government, logistics, hospitality, manufacturing, agriculture and education. The Cloud Security Alliance said these campaigns rely mostly on known techniques but vulnerability discovery and exploitation has been observed, and that reconnaissance is noisy and easy to detect; research cited by the CSA showed routing ARTEX to an isolated shadow copy cut successful compromises from 50% to 0%, with the exploit still working on the shadow copy in about half the runs, so the attack was redirected rather than stopped.

The U.K. National Cyber Security Centre described current frameworks as noisy and easier to detect because they trade stealth for speed, generate a lot of traffic and interact with almost anything they find, and warned this may not always be the case if future frameworks prioritise stealth. Its guidance urged organizations to map exposed assets, consider making services available only to authenticated users where possible, identify agentic attacks through comprehensive logging, fix vulnerabilities and misconfigurations, deploy bot challenges to prevent abuse, secure APIs through rate limits, throttle account creation and sign ups, and install honeytokens or tripwires as early warning signals.

## IOCs

### Domains

_No attacker controlled domains, URLs, hashes, IPs or package identifiers were published in the source. Counts of exposed instances and IP addresses are reported as statistics without address values._

### Full URL Paths

_No attacker controlled domains, URLs, hashes, IPs or package identifiers were published in the source. Counts of exposed instances and IP addresses are reported as statistics without address values._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
CyberStrikeAI
ARTEX
PentAGI
CAIRN
DeepSeek Harness
AntiFox
ScopeWeaver
PentestCode
Amazon EKS
Jenkins
Terraform
```

## Detection Recommendations

ThreatBook said users should be vigilant of forks that appear elsewhere and question their safety and reliability, and said commercial versions remain available to verified enterprises through RedAgents.ai with the right to revoke access on misuse. Search hosts and container images for CyberStrikeAI and ARTEX artifacts and treat copies outside sanctioned testing as hostile. Follow the U.K. National Cyber Security Centre guidance cited in the report: map exposed assets, make services available only to authenticated users where possible, identify agentic attacks through comprehensive logging, fix vulnerabilities and misconfigurations, deploy bot challenges, secure APIs with rate limits, throttle account creation and sign ups, and install honeytokens or tripwires as early warning signals. The Cloud Security Alliance said reconnaissance by these frameworks is noisy and easy to detect, and the NCSC said they trade stealth for speed, generate a lot of traffic and interact with almost anything they find. Because independent forks remain accessible, keep behavioral monitoring in place after the upstream project is removed.

## References

- [The Hacker News] ThreatBook Kills Open-Source Version of CyberStrikeAI After Hackers Use It to Automate Attacks (2026-11-30) — https://thehackernews.com/2026/11/threatbook-kills-open-source-version-of.html

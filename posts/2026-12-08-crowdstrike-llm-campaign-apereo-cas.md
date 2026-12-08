# CrowdStrike Reports Human Guided LLM Campaign Against Apereo CAS Across Three Intrusions

**Date:** 2026-12-08
**Tags:** malicious-tool

## Executive Summary

CrowdStrike Counter Adversary Operations reported that an unknown threat actor used human guided LLM assistance across three successive compromises of Apereo Central Authentication Service between October 4 and October 9, 2026, hitting a U.S. logistics company, a multinational insurance company, and a U.S. insurance company. The likely initial vector was an unauthenticated Spring Expression Language injection in Apereo CAS with no assigned CVE, and follow on activity included credential harvesting and attempted lateral movement. Defenders running Apereo CAS should audit for SpEL injection in the theme resolution mechanism, review child processes spawned by the Java CAS process, and watch for a CVE assignment tied to the September 8, 2026 CAS disclosure.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | LLM Assisted Campaign Against Apereo CAS |
| Attribution | Unknown (confidence: low) |
| Target | Organizations running Apereo Central Authentication Service, including a U.S. logistics company, a multinational insurance company, and a U.S. insurance company |
| Vector | Unauthenticated Spring Expression Language injection in Apereo CAS |
| Status | active |
| First Observed | 2026-10-04 |

## Detailed Findings

According to CrowdStrike Counter Adversary Operations, an unknown threat actor used LLM assistance across three successive compromises of Apereo Central Authentication Service, an open source single sign on solution, between October 4 and October 9, 2026. The three victims were a U.S. logistics company, a multinational insurance company, and a U.S. insurance company. CrowdStrike reported that the threat actor adapted to each environment in real time and executed at machine speed.

CrowdStrike reported that the likely initial vector was an unauthenticated Spring Expression Language injection vulnerability in Apereo CAS with no assigned CVE, which made it harder for vulnerability scanners and patch management programs to detect or prioritize. All threat actor issued commands spawned as children of the Java Apereo CAS process. In one case the threat actor re exploited the same CAS instance using a SpEL injection in the CAS theme resolution mechanism, an unauthenticated remote code execution vulnerability whose characteristics closely match the CAS vulnerability disclosure on September 8, 2026. CrowdStrike reached out to Apereo and recommended that a CVE be requested for this vulnerability if one has not already been assigned.

According to CrowdStrike, the campaign appeared to be conducted through a human guided automated agent or LLM assisted framework. The actor responded within seconds, paused between bursts for 8 to 21 minutes, and CrowdStrike detected no refusal or safety leakage in issued commands. Operational tooling was almost entirely distinct across the three cases, with differing status tokens, command and control ports, shell tooling, and exfiltration methods. CrowdStrike reported that language artifacts suggest a Turkish speaking operator, but analysis of the activity time frame indicates a time zone between UTC+7 and UTC+10 or UTC-8 to UTC-6, with work on Monday, Friday, and Sunday outside standard Turkish business hours. CrowdStrike Counter Adversary Operations does not currently attribute this activity to a named adversary. Follow on activity in these cases included credential harvesting and attempted lateral movement, consistent with initial access broker operations that pre position access for later ransomware attacks.

CrowdStrike reported that Case 1 began on October 4, 2026 at 02:26 UTC against a containerized CAS deployment at a U.S. logistics company running a minimal Alpine container with BusyBox and Java. The actor established a reverse shell through a BusyBox command line tool to 84.75.40[.]95 on port 8443, dumped the Lightweight Directory Access Protocol directory with stolen admin credentials, overwrote four account passwords, and generated SSO tickets for six downstream applications. The actor downloaded a custom Java toolkit from the C2, scraped an internal management portal, attempted lateral movement via SSH to the Docker host, and probed for container escape vectors including a custom ELF binary that contained a known Linux kernel local privilege escalation, kernel capability and eBPF checks, Kubernetes secret checks, and cloud IMDS queries. CrowdStrike reported that the only recovered privilege escalation instance is an unstripped 64 bit ELF binary written to /tmp/poc that attempted a Linux kernel local privilege escalation against Ubuntu 24.04 tracked as CVE-2026-52910, tried three times between 04:02 and 04:13 UTC, with no evidence that exploitation succeeded, and that the actor checked /tmp/poc.log to diagnose the root cause and likely updated the binary between attempts. CrowdStrike reported that the payload added an SSH key to the compromised server's /root/.ssh/authorized_keys and then attempted to connect to the C2 on port 8444 in an infinite loop through a TLS reverse shell. The operation ran for approximately three hours within a single Docker container.

CrowdStrike reported that Case 2 occurred on October 5, 2026 between 03:48 and 04:57 UTC at a multinational insurance company, where the attacker gained remote code execution at two neighboring hosts, targeted the CAS Java web application deployed on Apache Tomcat, and ran commands as the tomcat service account. The actor exfiltrated around 9,000 TOTP seeds from the Oracle multifactor authentication database, Kerberos keytabs, JMX credentials, SAML IdP private keys, SAML service definitions, Groovy scripts, and OAuth/JWT signing material, with the MFA secrets taken through Groovy SQL scripts. CrowdStrike reported that the actor reached the bulk TOTP dump in ten minutes, added an SSH public key to /home/tomcat/.ssh/authorized_keys under the name root@blackfyre, then used an SSH reverse tunnel and a Python TLS proxy in an attempt to tunnel to 84.75.40[.]95 through the organization's corporate HTTP proxy after testing outbound connectivity to ports 22 and 443 and generating an Ed25519 key pair stored at /home/tomcat/.ssh/tun. CrowdStrike reported that the tunnel likely failed and that the actor left a private key granting root access to actor infrastructure on the target disk, an operations security failure. A cleanup phase of almost 80 commands removed the tunnel related tooling, the private SSH key, and the SSH public key from authorized_keys, and the last observed command deleted the complete /home/tomcat/.ssh path.

CrowdStrike reported that Case 3 took place on October 9, 2026 between 01:22 and 02:36 UTC against three load balanced Apereo CAS servers at a U.S. insurance company. A command contained the token KANAL-TEST-blackfyre, reusing the identifier of the SSH key comment from Case 2, and Turkish language strings appeared again in threat actor issued commands. The operator worked within a single 74 minute session without a C2 channel or persistence mechanism, mapping the cluster by bulk submitting 27 id commands, reading four CAS properties files, and reverse engineering the proprietary S2Enc encryption class in under six minutes using only jar, unzip, python3, and jshell already present on the server. CrowdStrike reported that the actor located the class inside commons-boot-utils-v22x-2.2.x.RELEASE.jar after filtering framework libraries and two failed paths, then delivered a Base64 encoded JShell payload that opened the CAS WAR as a ZIP, extracted class files from commons-boot-utils, spring-boot-2, spring-core, and spring-jcl, created a custom ClassLoader that resolved classes from an in memory byte map, reflectively loaded the S2EncPropertyDecrytingPostProcessor class, and invoked its main method to decrypt the casadmin LDAP bind password without writing files to disk. Follow on activity included pivoting into Active Directory, Kerberoasting against six service accounts, extraction of a Local Administrator Password Solution password from a .vault file on an NFS share, theft of a wildcard TLS certificate private key, and an attempted login to VMware vCenter via REST API.

CrowdStrike recommended auditing Apereo CAS access logs for SpEL expressions in requests to the CAS theme resolution mechanism and other request parameters, and monitoring for child processes spawned by the Java Apereo CAS process, which indicates exploitation. CrowdStrike also noted that by living off the land and relying on tools already present on compromised hosts, the threat actor rendered signature and IOC centric detection largely ineffective, and that short dwell times and machine speed execution narrow the defender response window. CrowdStrike recommended keeping Apereo CAS patched and watching for a CVE assignment tied to the September 8, 2026 CAS disclosure.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Exploit Public-Facing Application | T1190 | The actor exploited an unauthenticated SpEL injection in Apereo CAS as the initial access vector. |
| Command and Scripting Interpreter | T1059 | Threat actor issued commands spawned as children of the Java Apereo CAS process and executed at machine speed. |

## IOCs

### Domains

_No domains or URLs published._

### Full URL Paths

_No domains or URLs published._

### Splunk Format

_No IOCs available for Splunk query_

### File Hashes

```
a69d65015a03d12c92875baf311ff000f7937089aeda55165d17fc1208dacc6b
```

### Package Indicators

```
commons-boot-utils-v22x-2.2.x.RELEASE.jar
commons-boot-utils
spring-boot-2
spring-core
spring-jcl
```

### Affected Platforms

```
Apereo CAS
Apache Tomcat
Ubuntu 24.04
VMware vCenter
```

## Detection Recommendations

Audit Apereo CAS access logs for SpEL expressions in requests to the CAS theme resolution mechanism and other request parameters. Monitor for child processes spawned by the Java Apereo CAS process, which indicates exploitation. Track the speed and pattern of command execution on CAS hosts, since sub second response times are a signal of LLM driven automation. Watch for commands that map load balanced clusters, read CAS properties files, or reflectively load application classes, especially through jshell, jar, unzip, and python3 already present on the host. Review SSH authorized_keys files for unexpected entries and check for reverse tunnels carried through corporate HTTP proxies. Keep Apereo CAS patched and watch for a CVE assignment tied to the September 8, 2026 CAS disclosure.

## References

- [CrowdStrike] LLM-Assisted Campaign Against Apereo CAS Demonstrates Iterative AI Capabilities (2026-12-07) — https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/

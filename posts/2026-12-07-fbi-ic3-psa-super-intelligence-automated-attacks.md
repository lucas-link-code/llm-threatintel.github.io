# FBI IC3 Issues Public Service Announcement on Super Intelligence Enabled Attacks Against US Government and Private Sector

**Date:** 2026-12-07
**Tags:** malicious-tool, nation-state

## Executive Summary

The FBI IC3 published PSA I-120526-PSA on 05 December 2026, updating TTPs and IOCs for SI enabled cyber attacks against public and private sector entities, including government and law enforcement. According to the PSA, threat actors weaponized Super Intelligence to conduct agentic attacks using ARTEX and other SI frameworks across reconnaissance through data exfiltration. Defenders should vet the printed IP indicators before blocking and implement the PSA recommendations for internet exposed applications, self service portals, cloud infrastructure, and partner or supplier systems.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | SI enabled cyber attacks |
| Attribution | Unknown (confidence: none) |
| Target | Public and private sector entities, organizations globally across multiple critical infrastructure sectors, including government and law enforcement |
| Vector | Weaponized Super Intelligence to conduct agentic attacks using ARTEX and other SI frameworks, from reconnaissance through data exfiltration |
| Status | active |
| First Observed | 2026-10 |

## Detailed Findings

According to the FBI IC3 PSA I-120526-PSA, published 05 December 2026, the FBI released the advisory to update tactics, techniques, and procedures and indicators of compromise for recent Super Intelligence enabled cyber attacks against public and private sector entities. The PSA says threat actors weaponized SI to conduct agentic attacks using ARTEX and other SI frameworks to carry out multiple phases of cyber intrusions, from reconnaissance through data exfiltration. It should be read with the 13 November product titled "Threat Overview of ARTEX Autonomous Penetration Testing Framework," which included details for identifying and mitigating ARTEX activity.

The PSA states that since at least October 2026, malicious cyber actors have conducted SI enabled campaigns targeting organizations globally across multiple critical infrastructure sectors, including government and law enforcement. It encourages organizations, especially those operating internet exposed applications, self service portals, cloud infrastructure, and partner or supplier systems, to implement the actions in the Recommendations section to reduce the likelihood and impact of SI enabled intrusions.

According to the PSA, common characteristics identifying agentic SI behavior include higher speed decisions, rapid modifications of failed requests, and use of newly discovered credentials. ARTEX enabled attacks may include rapid bursts of network traffic, automated reconnaissance, querying multiple APIs in rapid succession, and ARTEX fingerprints such as the word "artex" in user agents, file names, related naming patterns with sequential numerical markers, and quick creation of account names. Threat actors using SI enhanced attack tools may modify or spoof user agents after initial domain enumeration or reconnaissance, and network telemetry may contain anomalous user agent strings with copied domain names and friendly keywords.

The PSA lists network and behavioral indicators: ADFS probing scripts and outputs, ADFS and authentication endpoint discovery, API endpoint discovery and testing tools, API endpoint discovery and probing, Certificate Transparency data and extensive subdomain enumeration, Oracle HCM API metadata and schema collection, Playwright scripts for inspecting login workflows, captured responses showing authentication barriers such as HTTP 401, Azure AD and Azure AD B2C authentication flow testing, DNS and service enumeration, and credential validation and password spraying operations. Authentication and credential activity includes scripts to obtain CSRF tokens and submit authentication requests, automate browser based authentication testing through Playwright, conduct password spraying and credential validation using proxy infrastructure, and test Exchange and EWS and related authentication mechanisms.

The FBI recommends organizations investigate or vet IOCs prior to taking action, such as blocking IP addresses. The PSA notes that infrastructure used for malicious activity may be hosted on cloud or virtualized platforms where IP addresses can be dynamically or temporarily assigned, so an address associated with malicious activity at one point in time may later be reassigned to benign services. The PSA prints IP addresses in its Indicators section.

The PSA also describes immediate actions to reduce external attack surface, harden identity and access, strengthen application protections, preserve evidence, and respond. It asks reporters of suspected agentic SI frameworks to provide infrastructure artifacts, authentication and access logs, application and API activity, LLM and SI infrastructure indicators, cloud and container activity, exploitation and persistence artifacts, attack characteristics, and loss and impact information. Named items include CLIProxyAPI, New API, BLOODALCHEMY components, and open source RAT indicators WISP, vshell, and AdaptixC2.

## IOCs

The source published 102 unique indicators. The full package is [Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector](https://www.ic3.gov/PSA/2026/PSA261205).

### Domains

_Not listed here. The source published more than 20 unique indicators._

### Full URL Paths

_Not listed here. The source published more than 20 unique indicators._

### Splunk Format

_No IOC query in this report. Use the source list linked above._

## Detection Recommendations

Retrieve PSA I-120526-PSA and implement its recommendations. Reduce external attack surface by minimizing internet accessible systems and inventorying internet facing applications, including partner and supplier portals, mobile application backends, employee facing applications, sales support systems, legacy services, third party integrations, and applications from different business units. Restrict administrative interfaces and publishing and deployment credentials, disable basic authentication where not required, and establish governance for public IP address allocation. Move enterprise applications behind Zero Trust access solutions where feasible. Apply least privilege to multi tenant application permissions and consent grants, monitor credential additions and privileged assignments, review service principal sign ins separately, and audit identity platform records for credential additions, new applications, role assignments, consent grants, privileged role assignments, and authentication method changes. Implement certificate based authentication controls and monitor unusual certificate enrollment. For response, revoke unnecessary permissions and rotate credentials. Add guardrails to high impact business APIs, monitor partner and employee portals for sequential lookups and high record access, enforce server side authorization, limit response fields, and avoid detailed error messages. Review configurations and CI/CD pipelines for embedded secrets, scan repositories and artifacts, and rotate exposed credentials. Preserve identity platform sign in records, audit records, SIEM data, and API telemetry; do not delay containment for evidence exports. Review from the incident start date, extend service principal sign in review, remove unauthorized credentials after preserving evidence, keep affected third party application connections disabled until authorization for restoration, and do not delete enterprise application registrations as a first response. Report suspicious activity to the local FBI field office or IC3, and for suspected agentic SI frameworks provide the listed artifacts and logs.

## References

- [FBI Internet Crime Complaint Center] Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector (2026-12-05) — https://www.ic3.gov/PSA/2026/PSA261205

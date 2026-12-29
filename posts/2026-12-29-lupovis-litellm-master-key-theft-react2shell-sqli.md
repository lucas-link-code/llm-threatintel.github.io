# Lupovis Details React2Shell and SQL Injection Campaigns That Stole a LiteLLM Master Key and Minted a Million Dollar Virtual Key

**Date:** 2026-12-29
**Tags:** llmjacking, mcp-security

## Executive Summary

Lupovis reported two campaigns that reached the same LiteLLM credentials table through different routes, and Broadcom reported a separate campaign that targeted LiteLLM proxies and Model Context Protocol tool calling interfaces. The Lupovis activity affected a Turkish company's Next.js front end and an internet accessible LiteLLM gateway, while Broadcom observed failed attempts against an AI gateway honeypot. Defenders should patch LiteLLM, Next.js, and React, rotate exposed LiteLLM and AI provider credentials, restrict gateway access, and monitor for MCP and SQL injection probes.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Mooncrack |
| Attribution | Lupovis described two different operators. Broadcom described an unknown threat actor whose requests came from an MCP session that identified its client as Mooncrack. (confidence: low) |
| Target | LiteLLM gateways, LiteLLM proxies, Model Context Protocol tool calling interfaces, AI provider credentials, and cloud accounts |
| Vector | React2Shell exploitation of Next.js, SQL injection in LiteLLM, MCP command execution, SSRF against AWS instance metadata, Python code injection through MCP tool endpoints, and SQL injection through the HTTP Authorization header |
| Status | active |
| First Observed | 2026-10 |

## Detailed Findings

According to The Hacker News, Lupovis disclosed two campaigns that compromised LiteLLM deployments through different routes to target AI provider credentials stored in the gateways. The Hacker News reported that Lupovis said the activity involved two different operators and two different entry points but reached the same database table at the end of both routes. According to Lupovis, one operator reached a Turkish company's LiteLLM from inside through a compromised Next.js application in the same Kubernetes cluster, while the other operator targeted internet facing gateways from outside using the fix commit for an eight month old SQL injection flaw. The Hacker News reported that the first route used React2Shell, tracked as CVE-2025-55182, and the second used CVE-2026-42208.

According to The Hacker News, the first campaign moved from the gateway to the Infisical secrets manager and then to the finance database. The Hacker News reported that the attacker extracted the LiteLLM master key from the application environment and minted a fraudulent virtual key with a $1,000,000 budget to extract data from LiteLLM_CredentialsTable using the database password. The Hacker News reported that the activity spanned 53 numbered payload stages. According to Lupovis CEO Xavier Bellekens, who spoke to The Hacker News, the attacker validated nine live AI provider keys covering Anthropic, OpenAI, Gemini, Replicate, and ElevenLabs before continuing to Gmail, Drive, App Store Connect, and the finance database. The Hacker News reported that a later payload tested a second organization's gateway with a simple confirmation prompt.

According to The Hacker News, the second campaign used the now patched SQL injection flaw to extract encrypted AI provider credentials from LiteLLM_CredentialsTable one character at a time. The Hacker News reported that Lupovis called this a blind attack and that the activity originated from a separate host. Lupovis said that LiteLLM's at rest encryption held in both cases. The Hacker News reported that Lupovis said this did not matter in the first case because the same keys sat in a secrets manager the application could read and in environment variables the application carried, and it will not matter in the second if the master key doubles as the salt key and leaks once.

According to The Hacker News, Lupovis also observed an MCP command execution attempt against its sensors on December 21, 2026, using an unauthenticated POST request to an MCP connection test endpoint with stdio transport and a Python one liner calling an out of band callback URL. The Hacker News reported that Lupovis found the request consistent with CVE-2026-42271, a LiteLLM command injection vulnerability rated CVSS 8.7 that could allow any authenticated user to run arbitrary commands on the host. According to The Hacker News, the flaw has come under active exploitation in the wild. The Hacker News reported that Shodan data pulled on December 21, 2026 showed 7,795 internet facing hosts with LiteLLM in the page title, with the most in the U.S. at 1,891, China at 1,118, Germany at 597, Singapore at 386, Japan at 326, and India at 301.

According to The Hacker News, Broadcom's cybersecurity division reported a separate campaign between October 10 and 16, 2026, in which an unknown threat actor sent 267 requests from a single IP address to an internet facing AI gateway honeypot to target LiteLLM proxy deployments and Model Context Protocol tool calling interfaces. The Hacker News reported that Broadcom researcher Priti More said the attacker attempted MCP code injection, SQL injection, and cloud metadata theft against LiteLLM proxies but was ultimately unsuccessful. According to Broadcom, the attacker used a server side request forgery attack against the AWS instance metadata service to obtain cloud credentials, Python code injection through MCP tool endpoints to access environment variables and collect API keys and host information, and SQL injection through the HTTP Authorization header to extract data from LiteLLM_CredentialsTable, LiteLLM_ProxyModelTable, and LiteLLM_ConfigTable.

According to The Hacker News, the Broadcom campaign began with reconnaissance of exposed AI gateways and supported AI models. Broadcom reported that the attacker sprayed key management endpoints with default and guessed bearer tokens within a seven second window and queried the honeypot with model aliases for frontier models. According to The Hacker News, the attacker repeatedly requested a git configuration file to gather repository information, internal source code locations, credentials, and remote repository URLs. The Hacker News reported that these requests came from an MCP session that identified its client as Mooncrack, giving the campaign its name, and that 399 requests were issued at a median interval of 44 minutes.

According to The Hacker News, Broadcom said the target selection, payload design, and persistent enumeration indicated the attacker's goal was likely full cloud account takeover and enterprise AI credential theft. Broadcom said that while there were automated elements in the attack chains, evidence suggested at least a human in the loop element rather than a fully AI driven attack. The Hacker News reported that AI gateways are high value targets because they sit between AI applications, model providers, databases, and cloud infrastructure, and that access could be abused for LLMjacking or to sell workflows on underground marketplaces.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Exploit Public-Facing Application | T1190 | The outside campaign exploited SQL injection CVE-2026-42208 in internet accessible LiteLLM gateways, and the inside campaign used React2Shell CVE-2025-55182 against a Next.js application. |
| Credentials In Files | T1552.001 | The attacker pulled the LiteLLM master key from the application environment and later reached stored AI provider credentials and the Infisical secrets manager. |

## IOCs

### Domains

```
oast.online
```

### Full URL Paths

```
.git/config
```

### Splunk Format

```
"oast.online" OR ".git/config"
```

### Affected Platforms

```
LiteLLM
Next.js
Kubernetes
Model Context Protocol
AWS
```

## Detection Recommendations

Patch LiteLLM for CVE-2026-42208 and CVE-2026-42271 and patch Next.js and React for CVE-2025-55182. Rotate the LiteLLM master key and every stored AI provider credential on any gateway that was exposed. Alert on unexpected virtual key creation with high budgets and on reads of the LiteLLM credentials table by unusual database accounts. Monitor for unauthenticated POST requests to MCP connection test endpoints with stdio transport and for out of band callback traffic. Restrict internet access to LiteLLM gateways and MCP tool calling interfaces where it is not required.

## References

- [The Hacker News, citing Lupovis] React2Shell Attacker Steals LiteLLM Master Key, Creates Virtual Key With $1 Million Budget (2026-12-28) — https://thehackernews.com/2026/12/react2shell-attacker-steals-litellm.html

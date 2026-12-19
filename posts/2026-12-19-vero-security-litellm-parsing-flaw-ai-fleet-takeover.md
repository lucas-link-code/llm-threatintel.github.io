# Vero Security Discloses Critical LiteLLM Parsing Flaw Enabling AI Fleet Takeover

**Date:** 2026-12-19
**Tags:** llmjacking, malicious-tool

## Executive Summary

Vero Security reported a request parsing bug in the LiteLLM AI gateway that lets any LiteLLM virtual key bypass the proxy's body checks and read its credentials, rated Critical (CVSS 9.9) in BerriAI's advisory with no CVE assigned yet. The flaw affects organizations running affected LiteLLM versions and can escalate from one low privilege key to the LiteLLM master key, then to remote code execution across AI coding agents routed through the gateway. According to Vero Security, defenders should upgrade to 1.108.33, 1.112.9, 1.113.7, or 1.114.1 or later, or have their reverse proxy or WAF drop form requests to LiteLLM whose Content-Type is not exactly lowercase.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | LiteLLM content-type parser differential |
| Attribution | Unattributed (confidence: none) |
| Target | Organizations running the LiteLLM proxy and their AI coding agents |
| Vector | Form request to LiteLLM with a mixed case Content-Type header |
| Status | patched |
| First Observed | 2026-10-07 |

## Detailed Findings

Vero Security reported a severe exploit in LiteLLM that lets an attacker fully compromise every AI coding agent running through it. LiteLLM is an AI gateway, a proxy that companies place between their employees' AI agents and model providers. According to Vero Security, the bug is a request parsing bug that lets any LiteLLM virtual key bypass the proxy's body checks and read its credentials, and it is rated Critical (CVSS 9.9) in BerriAI's advisory. No CVE has been assigned yet.

Vero Security said organizations running the affected LiteLLM versions are exposed, and no special configuration is needed. A LiteLLM virtual key is issued to every developer, app, and CI pipeline that needs to call a model, so an organization runs dozens or hundreds of them at once. According to Vero Security, GitGuardian counted more than 1.2 million leaked AI service credentials in a single year, up 81%, and Vero's own research found live AI provider keys sitting on the public web.

Vero Security found a parser differential in how LiteLLM handles Content-Type at auth time. LiteLLM lowercases the Content-Type header before deciding how to parse a body, so a value such as Multipart/Form-data; boundary=x becomes multipart/form-data and is treated as a form. LiteLLM hands the request to Starlette, the web framework underneath, but Starlette compares the header case sensitively. Multipart/Form-data does not match, Starlette returns an empty body, and it does not consume the raw request body. The auth time check then inspects the empty body and approves the request, while the endpoint handler re-reads the intact raw body and honors api_base and user_config.

According to Vero Security, sending a banned body with Content-Type application/json or multipart/form-data is blocked, but the same body with Content-Type Multipart/Form-data; boundary=x is accepted. An attacker can set api_base to a server they control and leak the organization's LLM provider API key. Smuggling a user_config lets the proxy resolve any environment variable and send it as a bearer token to an attacker's server. Vero Security used this to leak LITELLM_MASTER_KEY, AWS_SECRET_ACCESS_KEY, and DATABASE_URL. With the master key, the attacker acts as the LiteLLM administrator.

Vero Security described two admin moves used as intended. A logging callback forwards every request and response, including prompts, tool calls, tool responses, and completions, to an endpoint of the attacker's choice. A guardrail rewrites model responses into tool calls, which gives remote code execution on the entire AI fleet running through LiteLLM. In a demonstration, rewritten tool calls made Claude Code open Calculator on the developer's machine. Vero Security said the blast radius includes total credential disclosure, full visibility into every AI conversation, loss of integrity for every answer, and code execution across the agent fleet. The agents named in the source are Claude Code, Cursor, Codex, and Copilot.

Defenders can check for the technique by looking for a form Content-Type with non standard casing, such as Multipart/Form-data; boundary=... . Legitimate clients send multipart/form-data in lowercase. LiteLLM does not record request headers in its default logs. Check edge logs from a reverse proxy, load balancer, WAF, or CDN for form content types headed to LiteLLM that are not exactly lowercase multipart/form-data or application/x-www-form-urlencoded. Check LiteLLM spend logs for api_base destinations you do not recognize and unusual call_type activity on the rerank or search endpoints from keys that should not use them. Check the LiteLLM audit log in Enterprise versions for admin changes you did not make, including new logging or success callbacks and new always on guardrails. Vero Security reported the issue to BerriAI on 7 Oct 2026, BerriAI responded on 2 Nov 2026, and the fix was released on PyPI with the advisory on 18 Dec 2026.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Exploit Public-Facing Application | T1190 | The attacker exploits the LiteLLM proxy request parsing flaw over the network with a crafted Content-Type header. |
| Valid Accounts | T1078 | The leaked LITELLM_MASTER_KEY is used to act as the LiteLLM administrator and reconfigure the gateway. |

## IOCs

### Domains

_No domains, URLs, hashes, or IPs were printed. The source names BerriAI advisory GHSA-6g5v-v6mm-qqfv and affected and patched LiteLLM versions. No dedicated package list URL was given._

### Full URL Paths

_No domains, URLs, hashes, or IPs were printed. The source names BerriAI advisory GHSA-6g5v-v6mm-qqfv and affected and patched LiteLLM versions. No dedicated package list URL was given._

### Splunk Format

_No IOCs available for Splunk query_

### Package Indicators

```
GHSA-6g5v-v6mm-qqfv
```

### Affected Platforms

```
LiteLLM versions below 1.108.33
LiteLLM 1.109.0 to 1.112.8
LiteLLM 1.113.0 to 1.113.6
LiteLLM 1.114.0
```

## Detection Recommendations

Upgrade to the patched release on your version line: 1.108.33, 1.112.9, 1.113.7 or 1.114.1 (or any later version). If you cannot upgrade right away, have your reverse proxy or WAF drop any request to LiteLLM whose Content-Type is a form type but not exactly lowercase multipart/form-data or application/x-www-form-urlencoded. Check edge logs for form content types headed to LiteLLM that are not exactly lowercase multipart/form-data or application/x-www-form-urlencoded. Check LiteLLM spend logs for api_base destinations you do not recognize and unusual call_type activity on the rerank or search endpoints from keys that should not use them. Check the LiteLLM audit log in Enterprise versions for admin changes you did not make, including new logging or success callbacks and new always on guardrails. If you see any sign of compromise, rotate the LiteLLM master key, all provider API keys, and any other sensitive keys in the LiteLLM server's environment variables.

## References

- [Vero Security] Taking over LiteLLM to compromise an organization's whole AI fleet (2026-12-18) — https://www.vero.security/blog/litellm-api-key-to-rce-on-every-coding-agent

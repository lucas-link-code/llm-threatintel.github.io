# Salt Labs Shows MCP OAuth Flaws Could Enable One Click Account Takeovers at Three Major Online Services

**Date:** 2026-12-01
**Tags:** mcp-security

## Executive Summary

Salt Security's Salt Labs team reported on 2026-12-01 that MCP servers at three major online services could have let an attacker take over user accounts through one malicious link. Open OAuth Dynamic Client Registration let an attacker insert their own application into each service's real sign in flow, and a different second weakness at each service turned that registration into account access. Defenders running MCP servers should turn off open registration, validate redirect URIs by exact match, and tie consent to the specific application that requested it.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Salt Labs MCP OAuth account takeover research |
| Attribution | Unattributed (confidence: none) |
| Target | Users of three unnamed major online services: a major social media platform, a large online payments provider, and a cloud collaboration platform |
| Vector | Open OAuth Dynamic Client Registration on MCP servers combined with a second per service flaw, delivered through a single malicious link |
| Status | disrupted |
| First Observed | 2026-12-01 |

## Detailed Findings

According to Salt Security, its Salt Labs team published research on 2026-12-01 showing how MCP servers that connect AI agents to online services could have been used to take over user accounts through a single malicious link. Salt Labs identified the issues at three major online services that together serve hundreds of millions of users: a major social media platform, a large online payments provider, and a cloud collaboration platform. The issues were reported through coordinated disclosure, and Salt Security said it is not identifying the companies at their request.

Salt Security said the Model Context Protocol lets people connect AI assistants and agents to a service in one step. To support AI clients a server has never seen before, many MCP servers let any application register itself through OAuth Dynamic Client Registration. Salt Labs found that this open registration allowed an attacker to insert their own application into each service's real sign in flow.

Salt Security reported that at each service a different second weakness turned that registration into account access. One was a redirect check that could be tricked into sending sign in codes to a server the attacker controlled. Another was a consent step that could be submitted from an attacker's website without the user's approval. The third was a user's earlier approval of the service's official AI integration being applied to the attacker's application. For a user who was already signed in, clicking one link could have been enough for an attacker to act through that service's MCP integration with the user's permissions, which depending on the service could have included reading business files, managing advertising accounts, or carrying out supported payment account operations.

Yaniv Balmas, VP Research at Salt Security, said MCP did not create a new OAuth vulnerability but changed who gets to take part in the OAuth flow, and that when any application can register itself a successful registration tells you nothing about whether it can be trusted. Balmas said the weak point was different at each of these services and an attacker only needs to find one, and that Salt Security expects the same pattern exists in many other MCP servers.

Salt Labs noted that the latest MCP authorization specification now recommends Client ID Metadata Documents and treats Dynamic Client Registration as a fallback for backward compatibility. According to Salt Labs, that change gives servers a better basis for trust decisions but does not make those decisions for them, and strict redirect validation, consent tied to each specific application, and protection of the consent step against cross site request forgery remain the server's responsibility. Salt Security said the research follows earlier Salt Labs disclosures on OAuth implementation flaws involving Booking.com, Expo, and ChatGPT extensions.

Salt Labs recommends that organizations running MCP servers with OAuth turn off open registration where they support a known set of clients and treat every self registered client as untrusted, validate redirect URIs by exact match using a real URL parser rather than string matching, and tie each consent to the specific application that requested it while protecting the consent step like any other state changing request. People who connect AI agents to their accounts should review their connected applications regularly and revoke any they do not recognize. Salt Security said the full technical findings, including the attack flow and a six step checklist for securing MCP OAuth, are on the Salt Labs blog.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Steal Application Access Token | T1528 | Attacker registers an OAuth client on an MCP server to obtain tokens granting access to a signed in user's account |
| User Execution: Malicious Link | T1204.001 | A signed in user only needed to click a single link for the attacker to act through the service with the user's permissions |

## IOCs

### Domains

_Salt Security published the technical findings and a six step checklist at the Salt Labs blog URL listed here. No domains, hashes, or IPs were published, and Salt Labs withheld the names of the three affected services at their request._

### Full URL Paths

```
https://salt.security/blog/registered-is-not-trusted-one-click-account-takeovers-through-mcp-oauth
```

### Splunk Format

```
"https://salt.security/blog/registered-is-not-trusted-one-click-account-takeovers-through-mcp-oauth"
```

### Affected Platforms

```
MCP servers using OAuth Dynamic Client Registration
```

## Detection Recommendations

Turn off open client registration on MCP servers where a known set of clients is supported and treat every self registered client as untrusted. Validate redirect URIs by exact match using a real URL parser rather than string matching. Tie each consent to the specific application that requested it and protect the consent step against cross site request forgery like any other state changing request. Review the six step checklist Salt Labs published for securing MCP OAuth, and advise people who connect AI agents to their accounts to review connected applications regularly and revoke any they do not recognize.

## References

- [Salt Security] Salt Labs Research Shows How AI Integrations at Three Major Online Services Could Have Allowed One-Click Account Takeovers (2026-12-01) — https://salt.security/press-releases/salt-labs-research-shows-how-ai-integrations-at-three-major-online-services-could-have-allowed-one-click-account-takeovers

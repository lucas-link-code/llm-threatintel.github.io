# AI Hulud Worm Reaches More Than 400 Repositories and Plants Delivery Actions in Victim Pipelines

**Date:** 2026-12-23
**Tags:** supply-chain, malware

## Executive Summary

CSO Online reported on 22 Dec 2026 that AIR Security found more than 400 repositories across about 50 hijacked GitHub accounts carrying the AI Hulud kit, up from 385 first reported, and that all but three still carried the loader. The report said stolen GitHub tokens are used to plant agent configuration files for Claude Code, Gemini and Cursor and a delivery Action across reachable pipelines, and that a stolen token keeps working after file deletion, so defenders should rotate GitHub tokens and cloud secrets and review agent configuration files before opening repositories in an agent.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | AI Hulud |
| Attribution | Unattributed; AIR Security suspects a nation state or an organized hacking group but has not identified a suspect (confidence: low) |
| Target | Developers, AI agents and organizations whose GitHub tokens were stolen |
| Vector | Stolen GitHub tokens used to plant AI agent configuration files and a delivery Action in victim repositories |
| Status | active |
| First Observed | Not stated in source |

## Detailed Findings

CSO Online reported on 22 Dec 2026 that security researchers discovered a worm similar to Shai-Hulud targeting AI agents, and that AIR Security now counts more than 400 repositories across about 50 hijacked GitHub accounts carrying the AI Hulud kit, up from 385 first reported. CSO Online reported that all but three of the planted repositories still carried the loader, which the researchers said showed the campaign is live and still spreading. CSO Online reported that AI Hulud is a supply chain attack that targets AI agent configurations rather than developers directly, and that its name is a nod to Shai-Hulud, a self replicating npm supply chain worm family capable of infecting developer machines, systems in CI/CD pipelines and AI coding agents.

CSO Online reported that the attack relies on stolen GitHub tokens, which are abused to plant agent configuration files for Claude Code, Gemini and Cursor in repositories victims already own, so the stealer runs when a developer opens the folder in an agent. CSO Online reported that the worm is designed to create a delivery Action inside the victim's own account and adds it to every pipeline the stolen token can push to.

CSO Online reported that if successful the worm harvests GitHub tokens, cloud secrets, registry logins, SSH keys, browser logins and wallets. According to CSO Online, AIR Security warned that a stolen token keeps working after the files are deleted, so cleanup without rotation of secrets does nothing to neutralize the threat.

CSO Online reported that Niv Hoffman, AIR Security cofounder and CTO, described AI Hulud as a new variant of the Shai-Hulud worm that targets the AI agent instead of the developer because no exploit is needed and the agent runs what the planted config file tells it to run. CSO Online reported that Hoffman said agent configuration files are now an attack surface and security teams need to see which ones exist across their fleet and what each tells the agent to run before a developer opens the repository. CSO Online reported that independent AI software engineer Rohan Paul said that until agent tools verify workspace settings or developers review them like code, opening a cloned repository can expose every stored credential. CSO Online reported that based on the scope of the attack AIR Security suspects a nation state or an organized hacking group but has not identified a definite suspect.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise: Compromise Software Supply Chain | T1195.002 | Stolen GitHub tokens used to plant agent configuration files and a delivery Action in repositories and pipelines the victims own |
| Steal Application Access Token | T1528 | The worm harvests GitHub tokens that continue to work after the planted files are deleted |

## IOCs

### Domains

_CSO Online published no domains, URLs, hashes, IPs or package identifiers. The affected accounts and repositories are named only in aggregate counts supplied by AIR Security._

### Full URL Paths

_CSO Online published no domains, URLs, hashes, IPs or package identifiers. The affected accounts and repositories are named only in aggregate counts supplied by AIR Security._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
GitHub
Claude Code
Gemini
Cursor
```

## Detection Recommendations

Rotate every GitHub token, cloud secret, registry login, SSH key, browser login and wallet credential reachable from an affected account, because CSO Online reported that AIR Security says a stolen token keeps working after the planted files are deleted. Review commits made with token access for new agent configuration files for Claude Code, Gemini and Cursor, and look for delivery Action workflows created in accounts that did not request them across every pipeline the token could push to. Check credential issuance and API activity for those accounts before cleanup, and review npm dependencies for self replicating packages given the Shai-Hulud lineage. Treat opening an untrusted repository in an agent as code execution until agent configuration files and workspace settings are reviewed.

## References

- [CSO Online] Shai-Hulud-like worm targeting AI agents via GitHub (2026-12-22) — https://www.csoonline.com/article/4264509/shai-hulud-like-worm-targeting-ai-agents-via-github.html

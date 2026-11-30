# CloudSEK React2Keys Campaign Uses React2Shell RCE to Harvest 50,000+ AI, Cloud, and Crypto Credentials

**Date:** 2026-11-30
**Tags:** supply-chain, llmjacking, malware

## Executive Summary

CloudSEK reported on 30 November 2026 that its React2Keys campaign harvested over 50,000 credentials from 19,000+ victims by exploiting CVE-2025-55182, a critical unauthenticated remote code execution flaw in Next.js Server Actions. According to CloudSEK, the stolen material includes AI provider keys, cloud identities, database, payment, registrar and crypto keys taken from CI/CD, cloud and AI infrastructure tied to more than 400 organizations. CloudSEK said patching alone is insufficient because stolen credentials work independently of the vulnerable app, and urged rotation of every secret and validation through its exposure tool.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | React2Keys |
| Attribution | Unattributed attacker tracked by CloudSEK's Global Threat Intelligence team (confidence: low) |
| Target | Over 400 organizations with CI/CD, cloud and AI infrastructure, with enterprise and small business victims across dozens of countries and TLDs |
| Vector | Exploitation of CVE-2025-55182 (React2Shell), a critical unauthenticated remote code execution flaw in Next.js Server Actions |
| Status | active |
| First Observed | 2026-11-30 |

## Detailed Findings

CloudSEK's Global Threat Intelligence team described React2Keys as a fully automated credential harvesting operation built on React2Shell, CVE-2025-55182, a critical unauthenticated remote code execution flaw in Next.js Server Actions. CloudSEK said the campaign name reflects a goal of stealing, validating, ranking and hoarding high value credentials for later use.

CloudSEK reported that the attacker compromised CI/CD, cloud and AI infrastructure associated with over 400 organizations, harvesting environment variables, application secrets, cloud and database credentials, API keys and authentication tokens from exposed servers. CloudSEK counted over 50,000 credentials taken from 19,000+ victims worldwide across dozens of countries and TLDs, multiple cloud providers, and both enterprise and small business infrastructure, so the campaign is not limited to one sector or region.

The credential types CloudSEK named are AI provider keys for Anthropic, OpenAI, Google Gemini and others; cloud provider keys and identities in AWS, Azure and GCP; databases; payment and registrar credentials; and cryptocurrency custody and exchange keys. CloudSEK assessed that the stolen resources were used to fuel further attacks, which matches the LLMJacking monetization pattern.

From the adversary infrastructure CloudSEK recovered a 1.9 million line exfiltration log, per victim result folders, a toolkit of over 900,000 files, and scan ledger and inventory databases documenting the attack lifecycle across target discovery and credential triage. CloudSEK said the harvesting and triage steps were automated with assistance from AI, and released an exposure validation tool to support remediation.

The methodology starts with discovery. The actor polls six public Certificate Transparency logs, named by CloudSEK as Google, Cloudflare, DigiCert and Sectigo, every three minutes so a new TLS certificate can become a scan target within minutes. Domains are deduplicated by registrable domain and fingerprinted for Next.js, and only about 3% pass. A dedicated module infers an undocumented Cloudflare IP range from failed probe patterns to reach the unprotected origin server when the payload is blocked at the edge. Initial access is a single unauthenticated POST to any Server Action reachable route carrying a crafted multipart body with a weaponized React Flight object; prototype pollution makes the server execute attacker JavaScript inside the live Node.js process, and output returns inside the digest field of a thrown Error, so Next.js production error handling becomes the exfiltration channel. The exploit re-sends the body at each redirect hop so apps behind auth middleware redirects are not mistaken for patched.

Local harvesting fingerprints the runtime as a Kubernetes pod, Lambda, ECS Fargate, PM2 host or generic container, then matches every environment variable against a credential sensitivity pattern, reads known secret files including .env files, cloud credential files, SSH keys and the Kubernetes service account token, and sweeps for non standard .env.* files. Follow on payloads pivot. Against AWS the payload queries the container metadata endpoint and exchanges a Kubernetes or IRSA token through EKS Pod Identity for live temporary credentials even when no static key exists, and 225 captured STS session credential files show validation running near real time. Against Azure it steals managed identity tokens from the Instance Metadata Service. Against GCP it mints OAuth tokens from stolen service account keys to inventory every Firebase app and its keys. Drivers for PostgreSQL, Redis and MongoDB are installed at runtime and live connections are opened to the victim's own databases. Full git archives of repositories, including infrastructure as code, are exfiltrated with history, and a GitHub reconnaissance tool uses a token to run code search across whole organizations for Anthropic keys, AWS secrets, private keys and mnemonic phrases. A gateway credential found in the environment was used to pull every secret from a third party secrets manager that CloudSEK identifies as Infisical.

Harvested keys are tested against roughly ten LLM providers. Crypto credentials are classified by whether funds can be moved: exchange keys with trade or withdraw scope, cloud KMS credentials able to sign Ethereum style keys, and raw extended private keys are tagged as spendable, with eleven exchanges covered and Binance keys validated with real signed account calls routed through Tor. Where a stolen AWS account is gated behind the Bedrock use case form, the actor's script submits the form with the stolen credentials. Every secret is scored by estimated monetary value and live validated in priority order, and keys fall into seven states: live, no credit, quota capped, organization disabled, workspace scoped, dead and rate limited.

For persistence the actor appends an SSH public key to a compromised account's authorized_keys file so patching does not remove access. CloudSEK called that key a confirmed indicator of compromise and based a Sigma rule on it, tagged with attack.persistence, attack.t1098.004 and cve.2025.55182. A companion pipeline builds a 74 entry lateral movement target list from harvested SSH credentials, which CloudSEK said it had not confirmed a separate stage used. The toolkit also checks hosts for competing cryptomining malware without deploying any of its own.

CloudSEK documented how stolen AI resources were used. Stolen Claude Code OAuth tokens are refreshed and run inference billed to the victim's subscription. OpenAI Codex validates stolen API keys with streamed requests run from inside the victim's own network. OpenRouter keys are validated against four Claude models. Azure AI Foundry pairs stolen Azure endpoint URLs with stolen keys to test Claude deployments. OpenCode Zen validates keys against a multi model gateway covering GPT-5.x and Claude-Sonnet-5, and Google Gemini keys follow the same live validation pattern.

Reinvestment uses stolen cloud tokens to fund more scanning; a live cloud provider token in the actor's provisioning scripts also appeared in a victim's leaked environment. Of nine live Telegram bot tokens, CloudSEK said one belonged to the actor and eight traced back to victims. Scanning capacity includes a serverless worker that runs on AWS Lambda against a broker and a VM fleet bundle polling a second broker port with 1,483,686 additional target lines across 297 shard files. CloudSEK described related activity as well: the same worker code can switch to an Odoo mode targeting CVE-2026-25137, an unauthenticated database manager, and a separate chain targets CVE-2026-63030 and CVE-2026-60137 in WordPress with a shared harvesting and alerting layer, where 2,939 hosts were scanned and only four were confirmed vulnerable.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Exploit Public-Facing Application | T1190 | The campaign exploits CVE-2025-55182 in Next.js Server Actions on exposed servers to gain execution before harvesting secrets |
| Unsecured Credentials | T1552 | CloudSEK reported the actor harvesting environment variables, application secrets, API keys, and authentication tokens from compromised infrastructure |

## IOCs

### Domains

_CloudSEK published no attacker controlled domains, IPs or file hashes. The source prints the attacker SSH public key base64 blob planted into authorized_keys, labeled bluelocale-foothold in the Sigma rule, and the CloudSEK exposure validation URL._

### Full URL Paths

```
https://exposure.cloudsek.com/react2keys
```

### Splunk Format

```
"https://exposure.cloudsek.com/react2keys"
```

### Affected Platforms

```
Next.js Server Actions
CI/CD pipelines
AWS
Azure
GCP
Anthropic API
OpenAI API
Google Gemini API
Kubernetes
AWS Lambda
Amazon ECS Fargate
Hetzner
```

## Detection Recommendations

CloudSEK said patching alone is insufficient because stolen credentials work independently of the vulnerable app. Check exposure by entering your domain or work email in the CloudSEK exposure validation tool. Upgrade React Server Components packages to 19.0.1, 19.1.2, 19.2.1 or later and move Next.js to a release patched for CVE-2025-55182 per the vendor advisory. Rotate everything on the host, assuming every environment variable and secret file is compromised: cloud keys, AI provider keys, database credentials, registrar, payment and messaging tokens, and any secrets manager gateway credentials. Audit persistence by reviewing every authorized_keys file for unknown keys including the published indicator, and review cron jobs and SSH logins. Do not rely on a finding of no static keys; review Kubernetes service account use, EKS Pod Identity and IRSA role activity and Azure managed identity token usage, and scope IAM roles tightly. Audit AWS CloudTrail, cloud audit logs and AI platform usage for unusual calls, new IAM users, Bedrock model access changes and unexpected instance deployments, including in your own cloud accounts. Reduce blast radius by running apps as non root, isolating per app secrets and avoiding shared hosts across applications.

## References

- [CloudSEK] React2Keys: AI-Powered React2Shell Campaign Steals 50,000+ AI, Cloud, Database, Payment, Registrar, and Crypto Keys from 19K+ Victims (2026-11-30) — https://www.cloudsek.com/blog/react2keys-react2shell-ai-powered-credential-theft

# AWS Continuum Targets Malicious Open Source Packages Agent Skills and MCP Servers

**Date:** 2026-12-01
**Tags:** supply-chain, mcp-security

## Executive Summary

AWS announced on 2026-12-01 three new capabilities in AWS Continuum, its autonomous security service, covering malicious open source packages, production threats, and discovery of AI agents. Continuum for software supply chain checks for and blocks malicious open source packages, agent skills, and MCP servers before they are inserted into code or an AI agent, and AWS said Amazon has contributed more than 195,000 malicious package reports to the Open Source Security Foundation Malicious Packages database. Security teams should vet packages, agent skills, and MCP servers before installation and keep an inventory of agents across AWS, Microsoft Azure, and Google Cloud.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | AWS Continuum agent and supply chain security |
| Attribution | Unattributed (confidence: none) |
| Target | Customers building software and AI agents with open source packages, agent skills, and MCP servers |
| Vector | Malicious open source packages, open source agent skills, and open source MCP servers inserted into code or AI agents |
| Status | active |
| First Observed | 2026-12-01 |

## Detailed Findings

AWS announced the new capabilities on 2026-12-01 in a post by Chet Kapoor, VP of Search, Security and Observability, saying the use of AI models and agents by threat actors is increasing the speed and sophistication of the threats facing companies, and that the time from finding a vulnerability to exploiting it has collapsed from hours to minutes. According to AWS, Continuum is its autonomous security service that continuously discovers, prioritizes, validates, and remediates security risks at machine speed. AWS said Continuum combines frontier models, including Anthropic's Mythos and OpenAI's GPT-6 Cyber, with an understanding of a customer's environment, and learns from an AWS threat detection network that processes 200 billion events each minute.

Continuum for software supply chain checks for and blocks malicious open source packages, open source agent skills, and open source MCP servers before they are inserted into code or AI agents a customer is building. AWS said it uses a behavioral detection engine to vet packages, determine if they are malicious, and create a blocklist that automatically stops developers and AI agents from installing them. According to AWS, third party agents and MCP servers that agents connect to can carry hidden instructions that redirect them to steal credentials or send data to unknown servers, turning development tools into a way for threat actors to get in. AWS said Amazon has contributed more than 195,000 malicious package reports to the Open Source Security Foundation Malicious Packages database, which AWS described as over 80 percent of all reports in that database. Security teams can also restrict versions of packages that contain unpatched vulnerabilities above a specific severity threshold or that are known to be actively exploited by threat actors.

Continuum for threats discovers, investigates, and responds at machine speed to attacks on systems and applications running in production. According to AWS, Continuum continuously assesses signals across the environment to identify potential threats and real attacks by correlating and investigating alerts on its own. When an attack is underway, AWS said Continuum acts by isolating resources and quarantining credentials, or recommends other ways to stop it, and where human approval is needed it provides actionable next steps. AWS said teams that use it more can decide to give Continuum greater autonomy to take action without a human approving it.

Continuum for agents builds an inventory of agents across AWS, Microsoft Azure, and Google Cloud running in a customer's environment. AWS said it finds agents by reading code, detecting the virtual machines they are built on, and identifying data sources they are connected to. For each agent, AWS said Continuum analyzes how it was built, including the model and frameworks it uses, along with what permissions it has to access company data, so customers can see if an agent has drifted from its original scope or has more access than its scope requires. For agents running on AWS, AWS said it automatically adds them to a customer's agent registry, which helps set access policies, adds prompt protection, and connects them to AWS governance tools.

AWS said the new capabilities are available today in preview, and that Continuum for penetration testing and Continuum for code vulnerabilities are already part of the service. AWS said the code vulnerability capability achieved an 89 percent success rate, 23 percent higher than the previous public record, in a CyberGym-E2E test in which an agent finds a vulnerability in a real codebase, demonstrates it with a working proof of concept, and repairs it without breaking behavior covered by the project's tests. AWS said thousands of customers have used Continuum since launch, including IBM, Infor, Luminate Data, and Tata Consultancy Services, and that Robinhood is an early co-design partner. Evan McHenry, chief information security officer at Robinhood, said through the work with AWS on Continuum the team is helping design solutions to the challenges its security team faces, including identifying the threats that matter most and acting on them quickly while reducing time spent on false positives.

AWS cited a Gartner projection that 33 percent of enterprise software applications will include agentic AI by 2028, up from less than 1 percent in 2024. AWS said a single developer can build and deploy an agent in minutes without registering it, submitting it for security review, or applying policies and guardrails, which creates shadow agents that enterprise security tools cannot see or secure. According to AWS, all capabilities in Continuum use the same context graph, which brings together a customer's infrastructure, code, identity, network reachability, business context, and exposure.

## IOCs

### Domains

_No IOCs published. AWS cited aggregate malicious package reports contributed to the Open Source Security Foundation Malicious Packages database rather than individual package identifiers._

### Full URL Paths

_No IOCs published. AWS cited aggregate malicious package reports contributed to the Open Source Security Foundation Malicious Packages database rather than individual package identifiers._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
AWS
Microsoft Azure
Google Cloud
```

## Detection Recommendations

Vet and block open source packages, agent skills, and MCP servers before they reach a developer or an AI agent build, using a behavioral detection engine and a blocklist as AWS described. Consider restricting package versions that contain unpatched vulnerabilities above a chosen severity threshold or that are known to be actively exploited. Maintain an inventory of AI agents across AWS, Microsoft Azure, and Google Cloud, and review each agent's model, frameworks, and data access permissions for scope drift and excess access. Check whether agents deployed on AWS were added to the agent registry and whether prompt protection and governance policies are applied.

## References

- [AWS] AWS Continuum adds end-to-end security for AI agents (2026-12-01) — https://www.aboutamazon.com/news/aws/aws-continuum-end-to-end-security-ai-agents

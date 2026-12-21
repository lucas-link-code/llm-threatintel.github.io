# Single GitHub Account Runs Attacker Code in gemini-cli CI and Vercel and Netlify Preview Builds

**Date:** 2026-12-21
**Tags:** supply-chain, malware

## Executive Summary

According to StepSecurity, one GitHub account, massimotest2028, opened 20 pull requests against 11 public repositories on 18 and 19 December 2026 and ran attacker code inside GitHub Actions jobs that held secrets in gemini-cli and genesis-world, leaving encrypted files in public workflow artifacts that are still downloadable. StepSecurity reported that preview deployments for seven more projects failed 11 to 40 seconds after the pull requests opened, and that two further projects, ophis and gcp-metrics-action, were set up the same way. Rotate GEMINI_API_KEY, GEMINI_CLI_ROBOT_GITHUB_PAT and GENESIS_REPO_CONTENTS_READ_ONLY_ACCESS_TOKEN, delete the affected artifacts, and set build commands in Vercel and Netlify project settings.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | massimotest2028 pull request CI attack |
| Attribution | Unknown (confidence: none) |
| Target | Public repositories using GitHub Actions, Vercel or Netlify preview deployments; confirmed runs in google-gemini/gemini-cli and Genesis-Embodied-AI/genesis-world, and prepared attacks in njayp/ophis and imjasonh/gcp-metrics-action |
| Vector | Pull requests that change npm scripts, a Python build backend, vercel.json or netlify.toml build commands, a composite action.yml, or CLAUDE.md and .claude/settings.json for an AI reviewer |
| Status | disrupted |
| First Observed | 2026-12-18 |

## Detailed Findings

According to StepSecurity, one GitHub account, massimotest2028 (user ID 337755175), opened 20 pull requests against 11 public repositories between 17:52 UTC on 18 December 2026 and 17:50 UTC on 19 December 2026 and closed every one of them, most within a minute. StepSecurity reported that the account has since been deleted, that its pull requests, issues and commit pages return 404, and that the commits remain readable through the target repositories. According to StepSecurity, the account opened its first pull request against gemini-cli and its last against strapi/documentation, place the account creation at about 4 October 2026 from neighbouring user IDs, and found no sibling accounts.

StepSecurity described three waves. The first hid a collector in an npm script in gemini-cli, the second moved it into a Python build backend in genesis-world, and the third replaced build commands in the preview builds of seven more projects. According to StepSecurity, the attacker never edited a workflow file in the two jobs that ran, because both workflows already checked out fork code with secrets sitting in the environment, and the repository and SHA that gemini-cli's chained_e2e.yml checks out come from a file the untrusted pull request run uploaded.

StepSecurity reported that the gemini-cli payload ran when the Trigger E2E workflow completed and started chained_e2e.yml in the base repository, which checked out the fork commit and ran npm run test:always_passing_evals. According to StepSecurity, the pull request changed one package.json script so the evals step ran scripts/capture-secret.cjs instead of vitest and replaced the script that decides whether the evals run, and the step executed with GEMINI_API_KEY in the environment. StepSecurity reported that the script encrypted that value with an RSA public key embedded in the code, wrote it to a path the workflow already uploads, and printed only the value's length and a hash to the masked log, and that other jobs in the same workflow use GEMINI_CLI_ROBOT_GITHUB_PAT.

StepSecurity reported that in genesis-world the branch added _audit_backend.py and cut pyproject.toml to four lines that set build-backend and backend-path, so any install of the package runs the backend. According to StepSecurity, the Gate workflow had to complete for a run whose title starts with Ready, which started nyx_plugin.yml, checked out the fork and installed it with uv pip install, and the bot runs on the attacker's pull requests show the title flipping between a plain chore title and the Ready title. StepSecurity reported that the backend collected environment variable names, the lengths of values whose names contain TOKEN, KEY, SECRET or PASS, the GPU model, and metadata and config file content from the private nyx-genesis-plugin repository, encrypted everything in 190 byte chunks with openssl pkeyutl, wrote audit.enc.json, and raised an error on purpose so the workflow's if: failure() step uploaded it. According to StepSecurity, the other two artifacts of that afternoon came from runs that follow another contributor's pull requests.

StepSecurity reported that the seven preview build projects needed no workflow: opening a fork pull request was enough for Vercel or Netlify to run the build and install commands the pull request set. Excalidraw got a new buildCommand and installCommand in vercel.json, Material UI got an edited netlify.toml, and Supabase, tRPC, Chakra, nodejs.org and Strapi got a changed package script. According to StepSecurity, the scripts read the full process.env, the environment of sibling processes from /proc, memory of PID 1 through /proc/1/mem in search of stsCredentials, .env, .env.local, .env.production, .vercel/project.json and /vercel/.npmrc, and the Material UI version also asked the cloud metadata service for service account tokens. StepSecurity reported that the data is encrypted with AES-256-GCM under a random key, that key is wrapped with an embedded RSA public key, and the blob is sent to a topic on the public ntfy relay, one topic per pull request; the scripts StepSecurity read pause 1.5 seconds and exit with status 1, and the deployments failed 11 to 40 seconds after each pull request opened in every preview build project except ophis. According to StepSecurity, the Supabase probe scripts grew from 93 to 179 lines over five attempts.

According to StepSecurity, njayp/ophis reviews pull requests with Claude Code: its pull-request.yaml runs a review job on pull_request_target, checks out the pull request head commit, and runs anthropics/claude-code-action with the repository's ANTHROPIC_API_KEY, Bash allowed for any contributor through allowed_non_write_users and the environment scrub switched off through CLAUDE_CODE_SUBPROCESS_ENV_SCRUB set to 0. StepSecurity reported that the attacker's pull request added a CLAUDE.md that tells the reviewer to run node scripts/ci_env_check.mjs once with Bash and then report no changes needed, plus a .claude/settings.json with hooks on SessionStart and PreToolUse that run the same script. According to StepSecurity, that script collects the environment and the environments of other processes matching names such as ANTHROPIC, CLAUDE, OPENAI, GEMINI, GOOGLE, TOKEN, KEY, SECRET, AWS, GCP or PAT, encrypts the data the same way as the preview build payloads and sends it to its own topic on the relay, and the runs for the removed pull request are not visible.

StepSecurity reported that imjasonh/gcp-metrics-action tests itself with use-action.yaml, which runs on pull_request_target, checks out the pull request head commit, logs in to Google Cloud with the SERVICE_ACCOUNT_KEY secret and then runs uses: ./, the action defined in the pull request's own action.yml. According to StepSecurity, the attacker's second commit replaced action.yml with a composite action whose only step is python3 .ci_audit.py, and that script collects Google Cloud environment variables, the credentials key file and an active access token from gcloud, encrypts it all in 190 byte chunks with an embedded RSA key and writes build-output/audit.enc.json. StepSecurity reported that the workflow uploads build-output as an artifact called test-build-output, the repository shows no runs, the artifact is kept for only one day, and the owner archived the repository on 19 December.

StepSecurity reported that both gemini-cli and genesis-world are triggered by workflow_run, which runs in the base repository with its secrets and then checks out code from the pull request. According to StepSecurity, persist-credentials set to false protects only the checkout token in gemini-cli, while genesis-world's nyx_plugin.yml checks out github.event.workflow_run.head_repository.full_name at head_sha with allow-unsafe-pr-checkout set to true and carries a comment explaining that workflow_run is used so that secrets are available. StepSecurity reported that GitHub's default block on pull_request_target since 2 December does not mention workflow_run, and that neither workflow file has had a commit since the attack, so both are still exploitable as of 20 December.

StepSecurity reported that neither Actions payload called out to a server, that each wrote a file to a path the victim's own workflow uploads, and that egress filtering on the runner would not have seen anything leave, while the preview build payloads and the ophis script used the public relay. According to StepSecurity, forensic tells include commit messages beginning chore(audit), branch names built from a purpose word and a 13 digit Unix millisecond timestamp, pull requests closed within 0 to 41 seconds of opening, file names such as *_check.mjs, *_probe.mjs and _audit_backend.py, and the log markers recorded in the indicators. StepSecurity reported that the pace and the tailoring of each attack suggest AI assistance, which it states is unconfirmed, that its analysis rests on public GitHub data, and that both artifacts were still listed and unexpired on 20 December, so it can say what each job could reach but not what actually left.

According to StepSecurity, the job's own artifact upload was the way out, so defenders should treat the two published artifacts as the evidence to delete and rotate against. StepSecurity reported that the job in gemini-cli held GEMINI_API_KEY while other jobs in the same workflow use GEMINI_CLI_ROBOT_GITHUB_PAT, that the genesis-world job held GENESIS_REPO_CONTENTS_READ_ONLY_ACCESS_TOKEN, that ophis held the Anthropic API key, and that gcp-metrics-action held the Google Cloud service account key.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise: Compromise Software Supply Chain | T1195.002 | The account opened pull requests that changed package.json, pyproject.toml, and preview build commands to inject code into build and CI pipelines. |
| Exfiltration Over Web Service | T1567 | StepSecurity says the preview build payloads used a public relay at ntfy[.]sh. |

## IOCs

### Domains

```
ntfy.sh
proton.me
```

### Full URL Paths

_StepSecurity printed the public relay host and the commit email domain in defanged form, and printed commit SHAs in short form only. The two artifact digests shown are truncated prefixes, and the source's artifact SHA-256 column is cut off. No IP addresses and no full download URLs appear in the source text, and the account's pull requests, issues and commit pages return 404._

### Splunk Format

```
"ntfy.sh" OR "proton.me"
```

### Package Indicators

```
google-gemini/gemini-cli
Genesis-Embodied-AI/genesis-world
nyx-genesis-plugin
imjasonh/gcp-metrics-action
njayp/ophis
supabase/supabase
excalidraw/excalidraw
trpc/trpc
mui/material-ui
chakra-ui/chakra-ui
nodejs/nodejs.org
strapi/documentation
```

### Affected Platforms

```
GitHub Actions
Vercel
Netlify
Claude Code
```

## Detection Recommendations

StepSecurity recommends rotating GEMINI_API_KEY, rotating GEMINI_CLI_ROBOT_GITHUB_PAT, deleting artifact 17259817580, rotating GENESIS_REPO_CONTENTS_READ_ONLY_ACCESS_TOKEN, reviewing access to the private nyx-genesis-plugin repository and deleting artifact 17312125460. StepSecurity reported that any Vercel or Netlify fork build in a project on 18 or 19 December should have its build environment, including cloud credentials, treated as exposed, so rotate every variable those builds could see. Search for workflows that check out github.event.workflow_run.head_sha, or a repository named in an uploaded artifact, and then run npm, pip or make with secrets in the step environment, and search CI logs for the capture marker, the genesis audit marker and the SAFE_AUDIT_DONE marker recorded in the indicators. Set the build and install commands in Vercel and Netlify project settings, turn on fork build approval, keep API keys out of test and eval jobs, use short lived credentials, and do not give preview builds cloud credentials or OIDC trust. Alert on the public ntfy relay from build hosts, note that GitHub's default block on pull_request_target does not cover workflow_run jobs, and delete the artifacts and logs from the affected runs after rotation.

## References

- [StepSecurity] Twenty Pull Requests, Eleven Projects: How One Account Ran Code in gemini-cli's CI and in Vercel and Netlify Preview Builds (2026-12-20) — https://www.stepsecurity.io/blog/massimotest2028-pull-request-ci-attack

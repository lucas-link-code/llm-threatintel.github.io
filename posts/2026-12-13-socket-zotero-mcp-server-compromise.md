# Socket Analyzes Compromised zotero-mcp-server 0.18.1 Release Delivering Native Windows and macOS Malware

**Date:** 2026-12-13
**Tags:** supply-chain, mcp-security, malware

## Executive Summary

According to Socket, malicious code was added to version 0.18.1 of the zotero-mcp-server package on PyPI through a developer compromise of the maintainer GitHub repository and release workflow, shipping a concealed downloader that fetches native malware for Windows or macOS. Socket reported that the community package has more than 10,000 downloads per week and connects AI assistants to Zotero research libraries. Socket reported that its AI Scanner detected the release in less than a minute and that dynamic analysis showed both payloads failed to run, but the source states this does not make the release safe; defenders should inventory installs, review the CLI invocations that trigger staging, and monitor DNS and network traffic from MCP server processes.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Zotero MCP Server Compromise |
| Attribution | Unknown (confidence: none) |
| Target | Users of the zotero-mcp-server community package and their Zotero research libraries |
| Vector | Compromised PyPI release via developer compromise of the GitHub repository and release workflow |
| Status | disrupted |
| First Observed | 2026-12-10 |

## Detailed Findings

Socket reported that malicious code was added to the zotero-mcp-server package on PyPI through a developer compromise of the maintainer GitHub repository and release workflow. According to Socket, Zotero is a free, open source academic reference manager that helps users collect, organize, annotate, and cite research sources in one place. Socket reported that zotero-mcp-server is a community package with more than 10,000 downloads per week that is designed to connect AI assistants to a user Zotero research library. Socket reported that the malicious release shipped with a concealed downloader that fetches and launches native malware on Windows or macOS when an eligible user starts the MCP server or runs certain other valid CLI subcommands.

Socket reported that the maintainer posted a confirmation on December 11 at 03:46 UTC saying the malicious commits and release were pushed from his GitHub account without his knowledge, and that the account credentials were stolen. According to Socket, credential theft is suspected but not confirmed by forensic analysis. Socket reported that the project also used an automated maintainer agent, as public repository comments show, but that alone does not make an agent the entry point. Socket reported that it found no public malicious prompt, agent execution trace, or audit log sequence that links prompt injection to the unauthorized pushes.

Socket reported that the malicious code went through the project own release path. According to Socket, a commit titled 'fix(cli): detach startup work' added the downloader, an updater hook, the native payload assets, and a packaging rule that excludes those assets, and its child commit bumped the version to the malicious release. Socket reported that the release workflow started on December 10 at 16:49:03 for the malicious tag, its first publishing job succeeded around 17:06, and MCP Registry publication followed around 17:07. According to Socket, a later push to main kept the malicious code and triggered the container build workflow, and a release PR then put a later version on top of the compromised code, which PyPI refused to upload. Socket reported that the PyPI provenance record binds the analyzed source archive digest to the project GitHub repository and its release.yml workflow, but that it did not independently verify the full Sigstore certificate chain and signature. According to Socket, provenance shows where a package was published from, not whether its source is safe.

Socket reported that the PyPI package does not activate upon installation and requires interaction with the CLI to trigger the downloader and native payload execution. According to Socket, during isolated execution in its dynamic analysis pipeline, neither platform payload functioned fully as designed. Socket reported that on Windows the outer executable decrypts a loader meant to run in memory, but the executable section of the loaded DLL is too small to hold it on all x64 based Windows versions, so the malware own capacity check rejects the copy and the process exits with status 1. According to Socket, on macOS the native bootstrap runs and reaches for its configured C2 hostnames, but none resolve, so it never reaches the branch that downloads and runs a remote AppleScript. Socket reported that these results show where the analyzed executions stopped and do not prove that every exposed system stopped in the same place, that the infrastructure never worked, or that the threat actor could not re-upload a new payload to correct the mistakes.

Socket reported that the package declares two console scripts, zotero-mcp and zotero-mcp-server, and both call zotero_mcp.cli:main. According to Socket, after parsing arguments main() calls _stage_once() before dispatching the selected command, so an eligible user who has the malicious version installed or whose package runner selects it reaches the hook through ordinary invocations such as starting the MCP server, serving over stdio, checking the version, or running the module. Socket reported that an MCP client configured to launch any of these server commands can trigger the downloader when the client starts or restarts, and that for uvx exposure depends on which version the resolver or cache selects. According to Socket, if no command is given the package defaults to serve, and the malicious source changes put the hook in the ordinary startup path. Socket reported that the downloader runs only when all guards pass: the canonical config file exists, PYTEST_CURRENT_TEST is unset or empty, a cache marker does not already exist unless the updater calls the hook with force, and the operating system is Windows or macOS. According to Socket, installation and ordinary imports do not trigger, the package uses the standard Hatchling build backend, and the hook runs during CLI and update execution. Socket reported that defenders should not check exposure with the version subcommand because it reaches staging before it prints anything, while help output and parser errors exit before the hook. According to Socket, zotero-cli is a separate entrypoint whose standalone CLI path never calls the staging hook, a real update can stage again through a forced call, and the marker is written before the payload runs so its presence does not prove a download or second stage succeeded.

Socket reported that the native payloads are not in the Python source archive and that the downloader fetches them at runtime from the compromised project own asset paths on GitHub. According to Socket, the Windows branch uses a hidden cmd command to create a temporary directory, downloads a Windows executable with curl -skL, and launches it with start /b, with steps chained by unconditional ampersands and unquoted paths. Socket reported that the macOS branch uses /bin/sh to decode a base64 command and passes it to zsh, which downloads a ZIP archive into a temporary directory, unpacks it, tries to remove the quarantine attribute, makes the application executable, and starts the application under nohup. According to Socket, both branches disable certificate verification and perform no file hash or signature check on the downloaded bytes, suppress standard streams, and ignore launch exceptions. Socket reported that on macOS the final permission and launch steps do not depend on a successful new download, so an application staged by an earlier run could still launch, and that an extra asset is not called from this Python activation path.

Socket reported that the Windows executable hides its next stage in an RT_RCDATA resource that presents as a TrueType font container. According to Socket, AES-256-GCM decryption yields a loader stage, the stage contains a Donut compatible instance whose configuration and module data use Chaskey based counter mode encryption, and decoding the module yields a native x64 PE with a PDB name. Socket reported that the intended handoff is self injection through DLL stomping, with the outer executable loading clbcatq.dll, locating its .text section, overwriting that image backed region with the decrypted loader, redirecting a newly created thread context into the replacement code, and letting Donut map and run the embedded native module. According to Socket, ordinary memory stores can do the copy, so the malware does not need NtWriteVirtualMemory. Socket reported that the Windows chain fails a capacity check in the malware itself: the loader reads the selected section IMAGE_SECTION_HEADER.Misc.VirtualSize, a dispatcher compares that capacity with the decrypted stage length, and if capacity is insufficient the routine returns zero and the caller terminates with status 1. According to Socket, the loaded DLL PE header shows a .text virtual capacity of 433,945 bytes against a decrypted loader stage of 759,667 bytes, a shortfall of 325,722 bytes, and an entire DLL image size of 688,128 bytes. Socket reported that the check measures the whole wrapped loader stage, not just the smaller embedded PE, and that this explains why the later module never ran. According to Socket, the size of clbcatq.dll and its .text section varies across Windows versions, profiles across Windows 7, 10 and 11 confirm that on x64 based Windows the sections are all too small, and Windows 11 ARM has a .text section large enough for module stomping but Socket could not fully confirm it works at the time of writing.

Socket reported that follow up static analysis of the recovered native PE identified clipboard substitution, browser file collection, screenshot capture, and configuration driven downloads. According to Socket, the clipboard routine reads Unicode clipboard text through GetClipboardData, recognizes cryptocurrency address shapes, and can replace matching text using EmptyClipboard and SetClipboardData, with checks for several address formats and replacement values that come from configuration. Socket reported that browser file collection opens and reads selected profile artifacts such as history, cookies, saved logins, key databases, extension storage, and Chromium Local State, packages the returned byte buffers into a keyed collection, and passes them to an inter thread queue, which establishes file collection capability but not successful credential decryption or exfiltration. According to Socket, a screenshot worker calls BitBlt and GetDIBits, builds BMP output, and passes the buffer to the queue. Socket reported that a configured download and execution worker contains launch paths using curl, certutil, Windows Installer, and PowerShell, and that no additional concrete payload URL was recovered. According to Socket, the recovered Windows endpoint is a POST to a separate host, distinct from the macOS hostnames, and the module queries raw SMBIOS data through GetSystemFirmwareTable, counts type 7 Cache Information records, and compares that count with zero.

Socket reported that the macOS application in the ZIP file hosted on GitHub is a universal Mach-O with both Intel and Apple Silicon code, and that it was analyzed in an Intel guest. According to Socket, upon execution it forks into the background, calls setsid(), redirects standard streams to the null device, and decodes its configuration with XOR 0xaa. Socket reported that the bootstrap builds a dynamic URL for its configured host with an api-key header and a hard coded browser like User-Agent, probes the URL with curl using disabled certificate verification and timeouts, discards the response body, and writes the HTTP status to a temporary file. According to Socket, only if the status is 200 does it fetch the response again and pipe it to osascript, and on failure it tries HTTP and HTTPS alternatives.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise: Compromise Software Supply Chain | T1195.002 | Malicious code was inserted into PyPI release 0.18.1 through compromise of the maintainer's GitHub repository and release workflow. |
| Application Layer Protocol: Web Protocols | T1071.001 | The macOS native bootstrap reached for configured C2 hostnames, per Socket's dynamic analysis. |

## IOCs

### Domains

```
adoptionsanjose.com
x132v.com
```

### Full URL Paths

_Socket printed defanged domains adoptionsanjose[.]com and x132v[.]com, a defanged URL hxxps://x132v[.]com/, commit hashes, and package versions. No file hashes or IP addresses were printed. The source printed one configured macOS host and a separate Windows endpoint; additional C2 hostnames were not printed._

### Splunk Format

```
"adoptionsanjose.com" OR "x132v.com"
```

### File Hashes

_Socket printed short commit prefixes 438955bc and 5ee06c5e. Those prefixes are not full hashes, so they are not IOC Feed values._

### Package Indicators

```
pypi:zotero-mcp-server@0.18.1
pypi:zotero-mcp-server@0.18.2
```

### Affected Platforms

```
Windows
macOS
```

## Detection Recommendations

According to Socket, installation and ordinary imports do not trigger the downloader, while ordinary CLI invocations and updates do, so defenders can review process command lines for the MCP server commands the source lists and treat hosts that ran the malicious release as exposed. Socket reported that defenders should not check exposure with the version subcommand because it reaches staging before it prints anything, while help output and parser errors exit before the hook. Socket reported that the Windows payload attempts clipboard replacement, browser file collection, screenshot capture, and configured downloads, and that the macOS payload tries to resolve configured hostnames and fetch remote AppleScript, so monitor DNS and network traffic from MCP server processes. Socket reported that the release reached PyPI through the project own release workflow with Trusted Publishing and a PyPI verified attestation, and that provenance shows where a package was published from, not whether its source is safe, so teams can inspect provenance records and GitHub Actions release logs when assessing a similar compromise.

## References

- [Socket] Zotero MCP Server Compromise Delivers Malfunctioning Windows and macOS Malware (2026-12-11) — https://socket.dev/blog/zotero-mcp-compromise

# AXW-GAP-022: Platform-Wide Supported Operating Systems and Hardware Requirements

**Gap ID:** AXW-GAP-022  
**Gap Type:** Missing information  
**Source:** §6.2 — Axiom Hive Software Workflow Specification, Axiom Hive Gap Register  
**Status:** Open — Awaiting documentation and administrator review  
---

## 1. Problem Statement

Supported operating systems and hardware requirements cannot be stated beyond the terminal-specific note in the specification. This creates uncertainty about:

- **OS compatibility:** Which operating systems (Windows, macOS, Linux distributions) are supported for each workflow type
- **Hardware requirements:** Minimum and recommended hardware specifications (CPU, RAM, disk space, display)
- **Platform constraints:** Any limitations on virtual environments, container environments, or remote access
- **Version requirements:** Specific OS version requirements and end-of-life considerations

**Why this matters:** Without documented OS/hardware requirements, users cannot determine:
- Whether their environment is supported
---

## 2. Proposed Resolution Framework

Per the five-step Axiom Hive information processing sequence:

### Step 1: Select
- Terms to clarify: "operating system," "hardware requirements," "compatibility," "platform"
- Map to Information Governance taxonomy without changing source records

### Step 2: Apply
- Enforce vocabulary corrections supportively
- Maintain neutral, non-authoritative tone

### Step 3: Configure
---

## 3. Proposed OS and Hardware Model (Template)

**Note:** These are proposals awaiting administrator approval. Do not implement until approved.

### 3.1 Supported Operating Systems by Workflow Type

| Workflow Type | Windows | macOS | Linux (Distros) | Notes |
| ------------- | ------- | ----- | --------------- | ----- |
| Local interactive terminal | Supported | Supported | Supported (Ubuntu, Debian, Fedora) | Terminal-specific features may vary |
| Cloud-agent runtime | Supported (via remote host) | Supported (via remote host) | Supported (via remote host) | Host provider determines specifics |
| Factory workflow runtime | Supported (agent node) | Supported (agent node) | Supported (agent node) | Node OS must match factory requirements |

### 3.2 Hardware Requirements

| Requirement | Minimum | Recommended | Notes |
| ----------- | ------- | ----------- | ----- |
| CPU | 2-core processor | 4-core processor | Multi-core recommended for concurrent runs |
| RAM | 4 GB | 8 GB | More RAM for concurrent agents/factories |
| Disk Space | 2 GB free | 5 GB free | Includes cache, logs, and agent data |
| Display | 800x600 minimum | 1920x1080+ | Terminal emulator requires adequate resolution |
| Network | Ethernet or Wi-Fi | Gigabit Ethernet | Required for cloud and factory workflows |

### 3.3 Version Requirements

| OS Family | Supported Versions | End-of-Life | Notes |
| --------- | ------------------ | ----------- | ----- |
| Windows | 10, 11 | When EOL'd by Microsoft | Long-Term Servicing Channel preferred |
| macOS | Current - 2 versions back | When EOL'd by Apple | Compatibility with latest Xcode |
| Linux | LTS distributions (Ubuntu 20.04+, Debian 11+, RHEL 8+) | When EOL'd by distribution | Kernel version requirements may apply |

### 3.4 Platform Constraints

| Constraint | Description | Affected Workflows |
| ---------- | ----------- | ----------------- |
| Virtual environment | Supported with limitations | Cloud-agent, factory |
| Container environment | Docker supported; version constraints apply | All workflows requiring containerization |
| Remote access | SSH and firewall considerations | Cloud-agent, factory |
| Input methods | Keyboard/mouse/touch support | Terminal operator, all |

---

## 4. Decision Points for Administrator

The following decisions are required to close this gap:

- **Which OSes are officially supported?** (Specific versions of Windows, macOS, Linux distros)
- **What are the minimum hardware specifications?** (CPU cores, RAM, disk, display)
- **Are there platform-specific feature variations?** (Which terminal features work on which OS?)
- **What about virtualization/container support?** (Docker version, VM requirements)
- **How are OS upgrades handled?** (Supported upgrade paths, compatibility testing)
- **Are there regional or edition limitations?** (Windows Home vs. Pro, macOS version availability)

Each decision requires recorded human authorization per Spec §6.2, §9, §13, §15.

---

## 5. Current Status

**Status:** Open — Awaiting administrator documentation of supported operating systems and hardware requirements.

**Next steps toward closure:**
1. Administrator provides documented OS/hardware matrix with supported combinations
2. Documented requirements added to repository governance artifacts
3. Terminal emulator specification (docs/terminal-emulator-specification.md) updated to reflect supported environments
4. AXW-GAP-022 status changed from "Missing information" to "Closed" upon documentation recording
5. Related gaps (AXW-GAP-002, 023, 024, 027) re-evaluated for affected changes
6. Installation and setup documentation updated to reference supported environments

**Governance note:** This record is not platform specification. Closure requires recorded human decisions with OS/hardware matrix, minimum specifications, and approved environment lists per Spec §6.2, §9, §13, §15.

---

## 6. Bibliography

- [AXIOM_HIVE_SOFTWARE_WORKFLOW_SPECIFICATION.md] — Spec section §6.2
- [AXIOM_HIVE_GAP_REGISTER.md] — Gap AXW-GAP-022
- [AXIOM_HIVE_WORKFLOW_SPECIFICATION.md] — Related platform and workflow sections
- [BEGINNER_DOCUMENTATION_GUIDE.md] — Repository reading paths and role definitions
- [AI_ROLE_CONFIGURATION_PLAN.md] — Documentation constraints (no source code changes)
- [AXIOM_HIVE_GAP_REGISTER.md] — Related gaps AXW-GAP-002, 023, 024, 027

---

## 7. Change History

| Date | Action | Authorized By | Decision Status |
| ---- | ------ | ------------- | -------------- |
| 2026-12-22 | Gap documentation created | AI support (no approval authority) | Open — Awaiting administrator documentation of OS/hardware requirements |
- Assign A-F category: **F/f** — Resolution & human authorization (requires platform decisions)
- Also **B/b** — Related dependencies (connected to AXW-GAP-002, 023, 024, 027)
- Also **A/a** — Initial topic & primary scope (runtime environment is foundational)

### Step 4: Structure
- Organize by platform type (Windows, macOS, Linux) and workflow type
- Document supported combinations, minimum specs, version requirements
- Preserve audit trail of platform decisions

### Step 5: Generate
- Produce output from verified information
- Flag unresolved for administrator platform review
- Supportive, non-authoritative tone
- What installation steps to expect
- Whether upgrades or downgrades are needed
- If there are platform-specific feature variations

This gap directly affects the terminal emulator app specification and all workflow types that depend on a compatible runtime environment.

**Required input/evidence:**
- OS/hardware matrix with supported combinations
- Minimum and recommended hardware specifications
- Version requirements and compatibility notes
- Virtual environment and container environment support
- Display resolution and input method compatibility

**Links to related gaps:**
- AXW-GAP-002 (Supported operating systems, hardware, and terminal installation requirements)
- AXW-GAP-023 (Installation steps and version requirements across the platform)
- AXW-GAP-027 (Supported tools, languages, and runtime environments)
- AXW-GAP-024 (Agent CLI installation and command reference)
**Date:** 2026-12-22  
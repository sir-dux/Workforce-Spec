# CLI Terminal Emulator App Specification — Warp-like Terminal

**Version:** 1.0  
**Status:** Draft — administrator review required  
**Date:** 2026-12-22  
**Scope:** Interactive local terminal workflow surface for Axiom Hive agent workflow  
**Evidence boundary:** Documentation only; no runtime implementation or executable component

---

#### 4.1.3 Installation Requirements

**Not yet supplied.** Setup instructions need:

- Step-by-step installation commands
- Version requirements and compatibility notes
- Configuration values and defaults
- URL references to official documentation

**Required input/evidence:** Page contents and URLs, install commands, configuration values, and version notes. (Addresses AXW-GAP-039)

## 1. Overview

### 4.2 Axiom Hive Agent

The Axiom Hive Agent supports interactive, multi-step work within the terminal:

- Investigates issues and edits code
- Runs commands in the real terminal
- Uses command output to determine subsequent steps
- Available through the Axiom Hive app and Axiom Hive Agent CLI

Human involvement is maintained by approving actions and reviewing diffs before changes land.


### 4.3 Automation Platform

Runs cloud agents for background work initiated by:

- Schedules
- Messages in connected tools
- App requests
- CLI requests
- API requests

A trigger provides context for the task (issue description, pull request diff, or failed-build logs). The configured host supplies repositories, tools, and credentials available to a run.

### 4.4 Axiom Hive Factories

Infrastructure for building, running, measuring, and improving a software factory:

- Defining workflows as code with the Open Factory Spec
- Connecting repositories and existing tools
- Routing and tracking work
- Using evaluation and benchmarks to compare configuration changes
- Handling one task or several stages of development
- Routing work through specialized agents and review stages


## 5. System Architecture and Workflows

### 5.1 Interactive Local Workflow

1. A person opens a local checkout in the desktop terminal or starts work through the Axiom Hive app or CLI
2. The person provides a task and relevant context
3. The Axiom Hive Agent investigates the task, edits code, and runs commands as permitted
4. The person approves actions where required and reviews the resulting changes
5. The work is accepted, revised, or left for further review

The exact sequence of action approvals and the conditions for accepting changes require documented requirements and administrator approval.

### 5.2 Cloud-Agent Workflow

1. A trigger starts work through a schedule, connected-tool message, app request, CLI request, or API request
2. The trigger supplies context, such as an issue description, pull request diff, or failed-build logs
3. The cloud agent runs on its configured host with the available repositories, tools, and credentials
4. The run records progress
5. The run produces an output, such as a pull request, report, or transcript
6. A person reviews the output and determines the next step

The specific host configuration and required human approval points for each trigger type require documented requirements.
The Open Factory Spec schema, workflow validation rules, available evaluation methods, and benchmark definitions require external documentation.

### 5.3 Factory Workflow

1. Define a workflow as code using the Open Factory Spec
2. Connect the required repositories and tools
3. Configure how incoming work is routed and tracked
4. Assign workflow stages, which may include specialized agents and review stages
5. Run evaluation or benchmarks to compare configuration changes
6. Review workflow results before adopting changes

Workflow syntax, evaluation criteria, benchmark thresholds, and approval rules require external documentation.
The Axiom Hive desktop terminal supports interactive local development work. It serves as the primary command-line interface for:

## 6. Requirements and Dependencies

### 6.1 Requirements Stated in the Supplied Description

- A local checkout is used for local development work
- The Axiom Hive Agent uses the available terminal, repositories, tools, and permissions to perform assigned work
- The Automation Platform requires a configured host and can receive work from supported triggers
- Factory workflows use the Open Factory Spec
- Human review is part of the described process, including action approval and review of diffs before changes land

### 6.2 Dependencies Not Supplied

The following details are needed for a complete implementation specification (per AXIOM_HIVE_GAP_REGISTER.md):

## 7. Setup Instructions *(Required — AXW-GAP-039)*

The following setup information is needed but not yet supplied:

- Install Axiom Hive — Set up Warp-like terminal and start coding
- Start an agent conversation — Work with the Axiom Hive Agent in a local checkout
- Run cloud agents — Set up background automation
- Set up a factory — Route engineering work through Warp Factories
- Axiom Hive Factories overview — Learn how a factory receives, routes, and tracks work
- Factory quickstart — Create a factory and send it its first work item
- Privacy and security — Review Warp's data handling, privacy, and security practices

**Page contents and URLs were not supplied, so step-by-step installation commands and configuration values cannot be specified here.** This gap requires official documentation acquisition and review. (Addresses AXW-GAP-039)

## 8. Practical Workflow Example

**Failed-build investigation example:**

1. Provide failed-build logs and a request to investigate and propose a fix
2. The agent reviews the available context and performs permitted investigation on its configured host
3. The run records its progress
4. The agent may produce a proposed fix or report
5. A person reviews the result and decides whether to approve further action

*This example does not specify build-system commands, repository permissions, test requirements, or merge rules. GAP AXW-GAP-030 through AXW-GAP-033 address these missing details.*

## 9. Review, Approval, and Release Controls

- People approve actions where required
- People review agent changes and diffs before changes land
- Cloud runs produce reviewable results, such as pull requests, reports, or transcripts
- Factories may include review stages

**Project-specific approval roles, required reviewers, release criteria, rollback procedures, and the code-generation gate require documented requirements and approval by the authorized human decision-maker before code generation or release.** (Addresses AXW-GAP-034 through AXW-GAP-038)

- **AXW-GAP-001**: Detailed terminal configuration — addressed in this specification
- **AXW-GAP-002**: Supported operating systems, hardware, and terminal installation requirements

## A-F Tag Map (Primary Categories)

| Information Item | Primary A-F Tag |
| ---------------- | --------------- |
| Initial topic & scope: CLI terminal emulator app | A/a |
| Dependencies: gap register references, specification sections | B/b |
| Continuation & detailed content: configuration, OS, installation | C/c |
| Referenced baseline: AXIOM_HIVE_SOFTWARE_WORKFLOW_SPECIFICATION.md | D/d |
| Consolidation & comparison: Warp AI terminal features vs Axiom Hive | E/e |
| Resolution & human authorization: GAP closure, administrator approval | F/f |

*Each information item receives exactly one primary A-F category. E and F require human verification; F requires human authorization.*

---

## Bibliography

- [AXIOM_HIVE_SOFTWARE_WORKFLOW_SPECIFICATION.md](AXIOM_HIVE_SOFTWARE_WORKFLOW_SPECIFICATION.md) — Supplied draft specification (verbatim body, unresolved items preserved)
- [AXIOM_HIVE_GAP_REGISTER.md](AXIOM_HIVE_GAP_REGISTER.md) — Gap register with 44 gaps, source links, closure criteria
- [AXIOM_HIVE_WORKFLOW_SPECIFICATION.md](AXIOM_HIVE_WORKFLOW_SPECIFICATION.md) — Draft formal specification
- [BEGINNER_DOCUMENTATION_GUIDE.md](BEGINNER_DOCUMENTATION_GUIDE.md) — Map of repository docs and reading paths
- [FIVE-STEP-IMPLEMENTATION-SEQUENCE.md](docs/five-step-implementation-sequence.md) — Select, Apply, Configure, Structure, Generate pipeline
- [AI_ROLE_CONFIGURATION_PLAN.md](AI_ROLE_CONFIGURATION_PLAN.md) — Documentation-only constraints, no source code changes

---

## Change History

| Date | Component | Change | Authorized By | Audit Result |
| ---- | --------- | ------ | ------------- | ------------ |
| 2026-12-22 | Terminal specification | Initial documentation with gap identification | AI support (no approval authority) | Pending administrator review |

**Governance note:** This record is not approval, not implementation authorization, and not a code-generation/release decision. Final design, approval, and release authority remain with the designated human decision-maker.

- **AXW-GAP-003**: Exact action-approval controls and permission model
- **AXW-GAP-004**: Meaning of "land" and what counts as changes landing
- **AXW-GAP-039**: Setup page contents, URLs, installation commands, and configuration values
- Additional gaps: AXW-GAP-005 through AXW-GAP-043 (credential handling, data retention, network controls, etc.)

- Running commands in a local checkout
- Editing code alongside terminal sessions
- Working with agents during interactive workflows
- Managing command blocks and tabs
- Customizing terminal appearance and behavior

The terminal is designed to resemble modern terminal emulators like Warp AI while maintaining the Axiom Hive governance and evidence-first principles.

---

## 2. Problem Statement

Development work can begin in multiple entry points:

- Local checkout opened in the desktop terminal
- Axiom Hive app requests
- CLI commands
- Automation Platform triggers

The terminal needs to support these entry points while making clear how work is supplied, executed, tracked, reviewed, and handed off. Final design, approval, and release authority remain with the designated human decision-maker.

The supplied description identifies the main capabilities but does not provide complete technical specifications for configuration, permissions, security controls, setup, or release approval.

---

## 3. Proposed Solution

Use the desktop terminal for interactive local work combined with the Axiom Hive Agent for multi-step tasks. The person approves actions and reviews diffs before changes land, maintaining human involvement throughout the workflow.

---

## 4. Product Components

### 4.1 Desktop Terminal

The desktop terminal supports:

- Running commands — Execute shell commands with output display
- Editing code — Inline code editing alongside terminal output
- Working with agents — Agent commands and interactive agent workflows
- Command-block editing — Edit and organize command blocks
- Tab management — Multiple terminal tabs with independent state
- Customization — Appearance and behavior settings

**Not yet supplied.** Users need documented configuration options including color schemes, font families/sizes, command history, keyboard shortcuts, mouse interaction settings, command-block editing rules, tab behavior, and session persistence.

**Required input/evidence:** Documented configuration options, defaults, customization rules, and limits. (Addresses AXW-GAP-001)

---

#### Supported Operating Systems and Hardware

**Not yet supplied.** The terminal needs:

- Supported operating systems (Windows, macOS, Linux distributions)
- Hardware requirements (minimum and recommended)
- Display resolution support
- Input method compatibility

**Required input/evidence:** OS/hardware matrix, installation steps, version requirements, and constraints. (Addresses AXW-GAP-002)

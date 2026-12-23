# CLI Terminal Emulator App Specification — Warp-like Terminal

**Version:** 1.0-draft3
**Status:** Draft — administrator review required. Supersedes v1.0 only after
administrator approval.
**Date:** 2026-12-22
**Supersedes:** `docs/terminal-emulator-specification.md` v1.0 (retained unchanged
as a historical record)
**Scope:** Interactive local terminal workflow surface for Axiom Hive agent
workflow
**Evidence boundary:** Documentation only; no runtime implementation or executable
component
**Governance note:** This record is not approval, not implementation authorization,
and not a code-generation or release decision. Final design, approval, and release
authority remain with the designated human decision-maker.

---

## 1. Purpose

This specification describes the intended shape of a local desktop terminal used
for interactive development work with the Axiom Hive Agent. It records what the
supplied description states, what remains unknown, and which gaps must be resolved
before any implementation or release work begins. It is a documentation artifact,
not a product commitment.

## 2. Scope and Boundaries

In scope:

- A local desktop terminal for running commands, editing code alongside terminal
  output, and working with agents in a local checkout.
- The interactive local workflow between a person and the Axiom Hive Agent.
- Identification of missing information and required approvals.

Out of scope for this document:

- Any runtime implementation, user interface design, code, or build.
- Cloud hosting, credential storage, network policy, and release procedures,
  which are recorded as open gaps rather than specified here.
- Definitions of terms the supplied description leaves ambiguous; those remain
  open (see §13).

## 3. Problem Statement

Development work can begin in multiple entry points:

- A local checkout opened in the desktop terminal
- Requests from the Axiom Hive app
- CLI commands
- Automation Platform triggers (schedules, connected-tool messages, app, CLI, or
  API requests)

The terminal needs to support these entry points while making clear how work is
supplied, executed, tracked, reviewed, and handed off. The supplied description
identifies the main components and workflow, but does not provide complete
technical specifications for configuration, permissions, security controls, setup,
or release approval.

## 4. Proposed Solution

Use the desktop terminal for interactive local work combined with the Axiom Hive
Agent for multi-step tasks. The person approves actions and reviews diffs before
changes land, maintaining human involvement throughout the workflow.

This is a described approach, not an approved design. The exact approval sequence,
permission model, and acceptance conditions are not supplied and require documented
requirements and administrator approval.

## 5. Product Components

### 5.1 Desktop Terminal

The desktop terminal supports:

- Running commands — execute shell commands with output display
- Editing code — inline code editing alongside terminal output
- Working with agents — agent commands and interactive agent workflows
- Command-block editing — edit and organize command blocks
- Tab management — multiple terminal tabs with independent state
- Customization — appearance and behavior settings

**Not yet supplied.** Users need documented configuration options including color
schemes, font families and sizes, command history, keyboard shortcuts, mouse
interaction settings, command-block editing rules, tab behavior, and session
persistence.

**Required input/evidence:** Documented configuration options, defaults,
customization rules, and limits. (Addresses AXW-GAP-001, which remains Open; this
section only notes the gap.)

### 5.2 Axiom Hive Agent

The Axiom Hive Agent supports interactive, multi-step work within the terminal:

- Investigates issues and edits code
- Runs commands in the real terminal
- Uses command output to determine subsequent steps
- Available through the Axiom Hive app and the Axiom Hive Agent CLI

Human involvement is maintained by approving actions and reviewing diffs before
changes land.

**Not yet supplied.** The exact action-approval controls, permission model, and
the meaning of "land" are not defined. (AXW-GAP-003, AXW-GAP-004 — Open.)

### 5.3 Automation Platform

Runs cloud agents for background work initiated by:

- Schedules
- Messages in connected tools
- App requests
- CLI requests
- API requests

A trigger provides context for the task (issue description, pull request diff, or
failed-build logs). The configured host supplies repositories, tools, and
credentials available to a run.

**Not yet supplied.** Cloud hosting details, credential handling, data retention,
network controls, and run isolation are not defined. (AXW-GAP-005 through
AXW-GAP-009 — Open.)

### 5.4 Axiom Hive Factories

Infrastructure for building, running, measuring, and improving a software factory:

- Defining workflows as code with the Open Factory Spec
- Connecting repositories and existing tools
- Routing and tracking work
- Using evaluation and benchmarks to compare configuration changes
- Handling one task or several stages of development
- Routing work through specialized agents and review stages

**Not yet supplied.** The Open Factory Spec schema and version, workflow validation
rules, evaluation methods, and benchmark definitions are not available.
(AXW-GAP-010 through AXW-GAP-013 — Open.)

### 5.5 Supported Operating Systems and Hardware

**Not yet supplied.** The terminal needs:

- Supported operating systems (Windows, macOS, Linux distributions)
- Hardware requirements (minimum and recommended)
- Display resolution support
- Input method compatibility

**Required input/evidence:** OS/hardware matrix, installation steps, version
requirements, and constraints. (Addresses AXW-GAP-002, which remains Open; this
section only notes the gap.)

### 5.6 Setup Requirements

**Not yet supplied.** Setup information needs:

- Step-by-step installation commands
- Version requirements and compatibility notes
- Configuration values and defaults
- URL references to official documentation
- Supported account types, licenses, and access permissions
- Agent CLI installation and command reference

**Required input/evidence:** Official page contents and URLs, install commands,
configuration values, and version notes. (AXW-GAP-024 and AXW-GAP-039 — Open.)

The supplied material names the following setup and reference pages; their contents
and URLs were not supplied:

- Install Axiom Hive — set up the Warp-like terminal and start coding
- Start an agent conversation — work with the Axiom Hive Agent in a local checkout
- Run cloud agents — set up background automation
- Set up a factory — route engineering work through Warp Factories
- Axiom Hive Factories overview — learn how a factory receives, routes, and tracks
  work
- Factory quickstart — create a factory and send it its first work item
- Privacy and security — review data handling, privacy, and security practices

Page titles are known from the supplied description. Page contents and URLs are
not, so installation steps and configuration values cannot be stated here.
(AXW-GAP-039 — Open.)

## 6. System Architecture and Workflows

### 6.1 Interactive Local Workflow

1. A person opens a local checkout in the desktop terminal or starts work through
   the Axiom Hive app or CLI.
2. The person provides a task and relevant context.
3. The Axiom Hive Agent investigates the task, edits code, and runs commands as
   permitted.
4. The person approves actions where required and reviews the resulting changes.
5. The work is accepted, revised, or left for further review.

The exact sequence of action approvals and the conditions for accepting changes
require documented requirements and administrator approval. (AXW-GAP-014 and
AXW-GAP-015 — Open.)

### 6.2 Cloud-Agent Workflow

1. A trigger starts work through a schedule, connected-tool message, app request,
   CLI request, or API request.
2. The trigger supplies context, such as an issue description, pull request diff,
   or failed-build logs.
3. The cloud agent runs on its configured host with the available repositories,
   tools, and credentials.
4. The run records progress.
5. The run produces an output, such as a pull request, report, or transcript.
6. A person reviews the output and determines the next step.

The specific host configuration and required human approval points for each trigger
type require documented requirements. (AXW-GAP-016 and AXW-GAP-017 — Open.)

### 6.3 Factory Workflow

1. Define a workflow as code using the Open Factory Spec.
2. Connect the required repositories and tools.
3. Configure how incoming work is routed and tracked.
4. Assign workflow stages, which may include specialized agents and review stages.
5. Run evaluation or benchmarks to compare configuration changes.
6. Review workflow results before adopting changes.

Workflow syntax, evaluation criteria, benchmark thresholds, and approval rules
require external documentation. (AXW-GAP-018 through AXW-GAP-021 — Open.)

## 7. Requirements and Dependencies

### 7.1 Requirements Stated in the Supplied Description

- A local checkout is used for local development work.
- The Axiom Hive Agent uses the available terminal, repositories, tools, and
  permissions to perform assigned work.
- The Automation Platform requires a configured host and can receive work from
  supported triggers.
- Factory workflows use the Open Factory Spec.
- Human review is part of the described process, including action approval and
  review of diffs before changes land.

### 7.2 Dependencies Not Supplied

The following details are needed for a complete implementation specification, per
`AXIOM_HIVE_GAP_REGISTER.md`:

- Supported operating systems and hardware requirements (AXW-GAP-002, AXW-GAP-022)
- Installation steps and version requirements (AXW-GAP-023)
- Axiom Hive Agent CLI installation and command reference (AXW-GAP-024)
- Required account types, licenses, and access permissions (AXW-GAP-025)
- Supported repository providers and integration services (AXW-GAP-026)
- Supported tools, languages, and runtime environments (AXW-GAP-027)
- Network requirements and cloud-host configuration (AXW-GAP-028)
- Credential storage and access policies (AXW-GAP-006)
- Data retention, privacy, and security documentation (AXW-GAP-007, AXW-GAP-040)
- Open Factory Spec schema and version (AXW-GAP-010)
- Evaluation and benchmark definitions (AXW-GAP-012, AXW-GAP-013, AXW-GAP-019,
  AXW-GAP-020)
- Error handling, retry behavior, and service limits (AXW-GAP-029)
- Cloud hosting details (AXW-GAP-005)
- Run-isolation requirements (AXW-GAP-009)
- Workflow validation rules (AXW-GAP-011)
- Evaluation criteria (AXW-GAP-019)
- Approval rules for factory workflows (AXW-GAP-021)
- Repository layout and project files (AXW-GAP-041)
- Terminology and undefined terms (AXW-GAP-042)
- Product documentation coverage areas (AXW-GAP-044)

All listed gaps remain Open. This document does not close any gap.

## 8. Practical Workflow Example

**Failed-build investigation example:**

1. Provide failed-build logs and a request to investigate and propose a fix.
2. The agent reviews the available context and performs permitted investigation
   on its configured host.
3. The run records its progress.
4. The agent may produce a proposed fix or report.
5. A person reviews the result and decides whether to approve further action.

This example does not specify build-system commands, repository permissions, test
requirements, or merge rules. (AXW-GAP-030 through AXW-GAP-033 — Open.)

## 9. Review, Approval, and Release Controls

- People approve actions where required.
- People review agent changes and diffs before changes land.
- Cloud runs produce reviewable results, such as pull requests, reports, or
  transcripts.
- Factories may include review stages.

**Not yet supplied.** Project-specific approval roles, required reviewers, release
criteria, rollback procedures, and the code-generation gate require documented
requirements and approval by the authorized human decision-maker before code
generation or release. (AXW-GAP-034 through AXW-GAP-038, and AXW-GAP-043 — Open.)

## 10. Proposed Acceptance Criteria

These are proposed criteria for review, not confirmed product guarantees.

- Each work run identifies its trigger, task context, configured host, and output.
- A person can review the recorded progress and resulting artifacts.
- Changes that require approval do not proceed past the applicable approval point
  without that approval.
- Factory workflows can be checked against a documented Open Factory Spec version.
- Evaluation results identify the configuration being assessed and the benchmark
  criteria used.
- Documentation identifies supported setup requirements, permissions, integrations,
  and limitations.
- A release package identifies unresolved issues and the human approval required.

## 11. Security and Privacy

A Privacy and security page is referenced, but its contents are not included in
the supplied material. No specific security or compliance claims can be established
from the description alone. (AXW-GAP-040 — Open.)

Before operational use, applicable documentation should specify:

- How credentials are stored, accessed, and revoked.
- Which repositories and tools each run can access.
- How local and cloud environments are isolated.
- What run data is recorded and how long it is retained.
- How integrations, network access, and external services are controlled.
- How security incidents and access changes are handled.
- How secrets in terminal output are redacted or prevented from display.

## 12. Documentation and Repository Structure

No repository layout or project files were supplied for this product. A
project-specific directory structure should be documented after the repository is
reviewed. (AXW-GAP-041 — Open.)

The project documentation should cover:

- Repository layout and directory purposes.
- System architecture and module responsibilities.
- Configuration settings and environment requirements.
- Requirements, dependencies, and setup instructions.
- Practical examples and implementation patterns.
- User, customer, engineer, and administrator guidance.
- Workflow publication, modification, and continuity procedures.
- A glossary and the applicable Open Factory Spec schema.

## 13. Unresolved Items and Next Steps

- Obtain the referenced setup, factory, and privacy-and-security documentation
  (AXW-GAP-039, AXW-GAP-040, AXW-GAP-010 through AXW-GAP-013).
- Define supported environments, integrations, permissions, and credential controls
  (AXW-GAP-002, AXW-GAP-006, AXW-GAP-022 through AXW-GAP-029).
- Define approval controls, the meaning of "land," approval sequences, and
  acceptance conditions (AXW-GAP-003, AXW-GAP-004, AXW-GAP-014, AXW-GAP-015).
- Document approval roles, reviewers, release criteria, rollback, and the
  code-generation gate (AXW-GAP-034 through AXW-GAP-038).
- Obtain human approval of requirements before code generation or deployment
  (AXW-GAP-043).
- Review the project repository before specifying its layout or implementation
  details (AXW-GAP-041).
- Resolve terminology and undefined terms (AXW-GAP-042).
- Complete product documentation coverage areas (AXW-GAP-044).

## 14. Prohibitions and Constraints

- No security, privacy, or compliance claim may be made without the referenced
  documentation or other traceable evidence.
- No claim that any change has "landed," been accepted, or been released may be
  made without a defined meaning and a recorded decision.
- No code generation or deployment may proceed before the code-generation gate is
  satisfied and human approval is recorded.
- No gap is considered closed by being listed in this document or in the gap
  register.
- Supplied wording must be preserved; summaries and interpretations must be
  labeled as such.
- This document must not be used as an authoritative directive or as a substitute
  for human review.

## 15. Audit (Four Pillars)

<!-- markdownlint-disable MD013 -->
<!-- Table rows are single lines by design; line length does not apply to tables. -->

| Pillar | Result | Basis |
| --- | --- | --- |
| Safety | Pass with open items | The document makes no safety or security claims and flags credential, network, isolation, and approval gaps as Open. |
| Privacy | Pass with open items | The document states that privacy and security page contents are not supplied and makes no privacy claims; secret redaction is listed as a required item. |
| Fairness | Pass | The document is neutral about users and roles and does not assign or imply authority; approval roles are recorded as unresolved. |
| Accuracy | Fail as of v1.0; corrected in this draft | v1.0 contained misplaced sections, duplicated content, dangling fragments, overstated gap-closure claims, and cross-references to missing sections. This draft reorders content and separates known from unknown. |

This audit applies to documentation only. It is not a security assessment of any
implementation, and it does not approve the design.

## A-F Tag Map (Primary Categories)

Each information item receives exactly one primary A–F category. This table is a
summary, not a complete tag of every line. E and F require human verification; F
requires human authorization.

<!-- markdownlint-disable MD013 -->
<!-- Table rows are single lines by design; line length does not apply to tables. -->

| Information Item | Primary A-F Tag |
| --- | --- |
| Initial topic and scope: CLI terminal emulator app | A |
| Dependencies: gap register references and specification sections | B |
| Continuation and detailed content: configuration, OS, installation, setup | C |
| Referenced baseline: AXIOM_HIVE_SOFTWARE_WORKFLOW_SPECIFICATION.md | D |
| Consolidation and comparison: Warp-like terminal features versus Axiom Hive | E |
| Resolution and human authorization: gap closure, administrator approval | F |

Note: the separate a–d information framework is not used or merged here.

## Bibliography

- `AXIOM_HIVE_SOFTWARE_WORKFLOW_SPECIFICATION.md` — supplied draft specification
  (verbatim body, unresolved items preserved).
- `AXIOM_HIVE_GAP_REGISTER.md` — gap register with 44 gaps, source links, and
  closure criteria.
- `AXIOM_HIVE_WORKFLOW_SPECIFICATION.md` — draft formal specification.
- `BEGINNER_DOCUMENTATION_GUIDE.md` — map of repository docs and reading paths.
- `docs/five-step-implementation-sequence.md` — Select, Apply, Configure,
  Structure, Generate pipeline.
- `AI_ROLE_CONFIGURATION_PLAN.md` — documentation-only constraints, no source code
  changes.
- `DOCUMENTATION_STANDARD.md` — documentation output standard.

## Change History

<!-- markdownlint-disable MD013 -->
<!-- Table rows are single lines by design; line length does not apply to tables. -->

| Date | Component | Change | Authorized By | Audit Result |
| --- | --- | --- | --- | --- |
| 2026-12-22 | Terminal specification v1.0 | Initial documentation with gap identification | AI support (no approval authority) | Pending administrator review |
| 2026-12-22 | Terminal specification v1.0-draft2 | Reordered into a single structure; removed duplicated content and dangling fragments; corrected gap-closure wording; added purpose, prohibitions, four-pillar audit, and a complete gap cross-reference; kept the v1.0 file unchanged as a historical record | AI support (no approval authority) | Pending administrator review |
| 2026-12-22 | Terminal specification v1.0-draft3 | Formatting pass: wrapped long lines to the project line limit and added blank lines around all lists; no content changes | AI support (no approval authority) | Pending administrator review |

**Governance note:** This record is not approval, not implementation authorization,
and not a code-generation or release decision. Final design, approval, and release
authority remain with the designated human decision-maker.

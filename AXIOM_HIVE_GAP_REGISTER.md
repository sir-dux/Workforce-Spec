# Axiom Hive Workflow Gap Register

| Field | Value |
| --- | --- |
| Version | 0.1 |
| Status | Draft |
| Date | December 22, 2026 |
| Prepared by | AI support (no approval authority) |
| Approver | [Human decision-maker — pending] |
| Approval status | Pending. No approval is recorded. |
| Source archive | `AXIOM_HIVE_WORKFLOW_SOURCE.md` |
| Related specification | `AXIOM_HIVE_WORKFLOW_SPECIFICATION.md` |
| Related guide | `BEGINNER_DOCUMENTATION_GUIDE.md` |

## 1. Purpose and Use

This register tracks information, decisions, and documentation that are missing, ambiguous, or required before implementation or release. Each row is one gap. A gap is not closed by being listed here. Closure requires the required input or evidence and, where the source requires it, a recorded human decision.

The AI assistant has no approval authority. Decision-owner and approval-method fields remain placeholders until the administrator assigns them.

## 2. Status and Type Definitions

### Gap status

| Status | Meaning |
| --- | --- |
| Open | Identified; no closure evidence or decision recorded. |
| Awaiting evidence | Required input or evidence has been requested or identified but is not received. |
| Awaiting decision | Requires a human decision before the gap can be closed. |
| Closed | Closure criteria are met and the evidence or decision is recorded. |
| Risk accepted | A human records acceptance of a residual risk; requires an approval record. |

### Gap type

| Type | Meaning |
| --- | --- |
| Missing information | The source does not provide the detail needed. |
| Needs decision | A human must choose or approve an approach, rule, or condition. |
| Needs external documentation | The answer depends on a vendor page, official schema, or other external source. |
| Ambiguity | A term or condition has more than one possible meaning. |
| Proposed criterion needing confirmation | A proposed criterion is not a confirmed product guarantee. |

## 3. Owner and Approval Placeholders

Until the administrator assigns them:

- **Decision owner:** [Administrator — pending assignment]
- **Approval method:** [Pending]
- **Approval date:** [Pending]
- **Approval record:** [None]

No row is approved. No row is closed without evidence or a recorded decision.

## 4. Gap Register

| ID | Gap | Source | Type | Why it matters | Required input or evidence | Owner / approval method (placeholders) | Status | Closure or acceptance criteria | Links |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `AXW-GAP-001` | Detailed terminal configuration, including settings, command-block editing, tabs, and customization. | §4.1 | Missing information | Users cannot configure or predict terminal behavior, and setup guidance is incomplete. | Documented configuration options, defaults, customization rules, and limits. | [Administrator — pending] / [Pending] | Open | Configuration documentation reviewed and approved; examples checked against a supported environment once that environment is defined. | Spec §4.1, §12; `AXW-DEP-002`; `AXW-AC-006` |
| `AXW-GAP-002` | Supported operating systems, hardware, and terminal installation requirements. | §4.1, §6.2 | Missing information | Supported environments and installation steps cannot be stated. | OS/hardware matrix, installation steps, version requirements, and constraints. | [Administrator — pending] / [Pending] | Open | Documented and reviewed; installation evidence supplied if installation is claimed. | Spec §4.1, §6.2, §12; `AXW-DEP-001`, `AXW-DEP-002`; `AXW-AC-006` |
| `AXW-GAP-003` | Exact action-approval controls and permission model. | §4.2, §5.1, §9 | Needs decision | It is unclear when approval is required, who may approve, and what permissions apply. | Approval flows, permission roles and scopes, denial and retry rules, and audit records. | [Administrator — pending] / [Pending] | Open | Approved approval and permission model with examples and acceptance criteria. | Spec §3, §4.2, §5.1, §9; `AXW-RQ-006`; `AXW-AC-002`, `AXW-AC-003` |
| `AXW-GAP-004` | Meaning of “land” and what counts as changes landing. | §4.2, §9 | Ambiguity | “Land” determines when review or approval is complete and whether changes are effective. | Definition plus examples of merge, publish, deploy, or another state; acceptance condition. | [Administrator — pending] / [Pending] | Open | Approved definition and criteria; specification and gap register updated. | Spec §3, §4.2, §9, §15; `AXW-AC-003` |
| `AXW-GAP-005` | Cloud hosting details. | §4.3, §6.2 | Missing information | Compute, storage, environment, and capacity for cloud runs cannot be described. | Host architecture, environment details, limits, and configuration. | [Administrator — pending] / [Pending] | Open | Documented hosting model reviewed; no unsupported claims. | Spec §4.3, §6.2, §11; `AXW-DEP-008`; `AXW-AC-001`, `AXW-AC-006` |
| `AXW-GAP-006` | Credential handling, storage, access, and revocation. | §4.3, §6.2, §11 | Missing information | Credential handling is a security-critical gap; safe storage and access cannot be asserted. | Storage and access model, least-privilege rules, rotation and revocation expectations, and approved controls. | [Administrator — pending] / [Pending] | Open | Security documentation reviewed and approved by the appropriate authority; no claims without evidence. | Spec §4.3, §6.2, §11; `AXW-DEP-009`; `AXW-AC-006`, `AXW-AC-012` |
| `AXW-GAP-007` | Data retention, privacy, and security documentation. | §4.3, §6.2, §11, §13 | Missing information | What run data is kept, how long, and how privacy and security are handled is not stated. | Data inventory, retention periods, privacy and security documentation, and incident or access-change procedures. | [Administrator — pending] / [Pending] | Open | Documented and reviewed; privacy or security claims removed until evidence is supplied. | Spec §4.3, §6.2, §11, §13; `AXW-DEP-010`; `AXW-AC-006`, `AXW-AC-012` |
| `AXW-GAP-008` | Network controls and external service access. | §4.3, §6.2, §11 | Missing information | Allowed network destinations, integrations, and external services cannot be described. | Network policy, allowed services, egress controls, integration credentials, and review process. | [Administrator — pending] / [Pending] | Open | Documented and reviewed; integration and network claims supported by evidence. | Spec §4.3, §6.2, §11; `AXW-DEP-008`; `AXW-AC-006`, `AXW-AC-012` |
| `AXW-GAP-009` | Run-isolation requirements. | §4.3, §11 | Missing information | How local and cloud runs are isolated and what each run can access is not stated. | Isolation model, access boundaries, resource limits, and failure or escape controls. | [Administrator — pending] / [Pending] | Open | Documented and reviewed; isolation claims supported by evidence. | Spec §4.3, §11; `AXW-AC-006`, `AXW-AC-012` |
| `AXW-GAP-010` | Open Factory Spec schema and version. | §4.4, §6.2, §13 | Needs external documentation | Workflows cannot be validated, and no documented spec version is available. | Spec version, schema, validation rules, and examples. | [Administrator — pending] / [Pending] | Open | Official schema and version obtained; validation approach documented and reviewed. | Spec §4.4, §6.2, §10, §12, §13; `AXW-DEP-006`; `AXW-AC-004` |
| `AXW-GAP-011` | Workflow validation rules. | §4.4 | Missing information | Whether a factory workflow is valid, and what errors occur, is not defined. | Validation rules, required fields, error handling, and acceptance tests. | [Administrator — pending] / [Pending] | Open | Rules documented and tested; results recorded. | Spec §4.4, §5.3; `AXW-AC-004` |
| `AXW-GAP-012` | Evaluation methods. | §4.4, §6.2, §13 | Missing information | Configuration changes cannot be compared or evaluation results interpreted. | Evaluation methods, metrics, test conditions, and reporting requirements. | [Administrator — pending] / [Pending] | Open | Methods documented and reviewed; results identify configuration and criteria. | Spec §4.4, §5.3, §6.2, §10, §13; `AXW-DEP-011`; `AXW-AC-005` |
| `AXW-GAP-013` | Benchmark definitions. | §4.4, §6.2, §13 | Missing information | What is measured and what threshold counts as improvement is not defined. | Benchmark definitions, measures, thresholds, and evidence sources. | [Administrator — pending] / [Pending] | Open | Definitions documented and reviewed; results identify configuration and criteria. | Spec §4.4, §5.3, §6.2, §10, §13; `AXW-DEP-011`; `AXW-AC-005` |
| `AXW-GAP-014` | Exact sequence of action approvals. | §5.1, §9 | Needs decision | The order or timing of approvals in local work is undefined. | Approval sequence, triggers, roles, and handling of multiple approvals. | [Administrator — pending] / [Pending] | Open | Approved sequence documented with examples and acceptance criteria. | Spec §3, §5.1, §9; `AXW-RQ-006`; `AXW-AC-002`, `AXW-AC-003` |
| `AXW-GAP-015` | Conditions for accepting changes. | §5.1 | Needs decision | When work is accepted, revised, or left for review is undefined. | Acceptance criteria, review outcomes, and decision authority. | [Administrator — pending] / [Pending] | Open | Criteria and decision authority documented and approved. | Spec §5.1, §9; `AXW-AC-002`, `AXW-AC-003` |
| `AXW-GAP-016` | Specific host configuration per trigger. | §5.2, §6.2 | Missing information | What each trigger type runs on and what resources are available is undefined. | Per-trigger host configuration, repositories, tools, credentials, and limits. | [Administrator — pending] / [Pending] | Open | Configuration documented per trigger and reviewed. | Spec §5.2, §6.2; `AXW-DEP-008`; `AXW-AC-001`, `AXW-AC-006` |
| `AXW-GAP-017` | Required human approval points per trigger. | §5.2, §9 | Needs decision | Where approval is required for each trigger type is undefined. | Approval points per trigger, approvers, conditions, and exceptions. | [Administrator — pending] / [Pending] | Open | Approval matrix documented and approved. | Spec §5.2, §9; `AXW-AC-002`, `AXW-AC-003` |
| `AXW-GAP-018` | Workflow syntax. | §4.4, §5.3 | Needs external documentation | How workflows are written as code is not defined. | Syntax reference, examples, and grammar or schema. | [Administrator — pending] / [Pending] | Open | Syntax documented and validated against the official spec once obtained. | Spec §4.4, §5.3; `AXW-AC-004` |
| `AXW-GAP-019` | Evaluation criteria. | §4.4, §5.3, §6.2 | Missing information | What evaluation measures and how results are interpreted is undefined. | Criteria, metrics, comparison method, and reporting. | [Administrator — pending] / [Pending] | Open | Criteria documented and reviewed; results identify configuration and criteria. | Spec §4.4, §5.3, §6.2, §10; `AXW-DEP-011`; `AXW-AC-005` |
| `AXW-GAP-020` | Benchmark thresholds. | §4.4, §5.3, §6.2 | Missing information | Improvement or pass/fail thresholds are undefined. | Thresholds, measurement conditions, and acceptance rules. | [Administrator — pending] / [Pending] | Open | Thresholds documented and approved; results identify criteria. | Spec §4.4, §5.3, §6.2, §10; `AXW-DEP-011`; `AXW-AC-005` |
| `AXW-GAP-021` | Approval rules for factory workflows. | §4.4, §5.3, §9 | Needs decision | Who approves workflow changes or stage transitions is undefined. | Approval rules, roles, review stages, and exceptions. | [Administrator — pending] / [Pending] | Open | Rules documented and approved. | Spec §4.4, §5.3, §9; `AXW-AC-002`, `AXW-AC-003`, `AXW-AC-007` |
| `AXW-GAP-022` | Platform-wide supported operating systems and hardware requirements. | §6.2 | Missing information | Supported platforms cannot be stated beyond the terminal-specific note. | OS/hardware matrix, constraints, and verification method. | [Administrator — pending] / [Pending] | Open | Documented and reviewed; no unsupported platform claims. | Spec §6.2, §12; `AXW-DEP-001`; `AXW-AC-006` |
| `AXW-GAP-023` | Installation steps and version requirements across the platform. | §6.2 | Missing information | Installation and version support cannot be specified across components. | Install steps, version matrix, compatibility rules, and upgrade notes. | [Administrator — pending] / [Pending] | Open | Documented and reviewed; installation evidence supplied if installation is claimed. | Spec §6.2, §7, §12; `AXW-DEP-002`; `AXW-AC-006` |
| `AXW-GAP-024` | Agent CLI installation and command reference. | §6.2 | Missing information | CLI installation and command usage cannot be provided. | Install steps, command reference, options, examples, and error or exit behavior. | [Administrator — pending] / [Pending] | Open | Reference documented and checked against a supported CLI if evidence is supplied. | Spec §6.2, §7; `AXW-DEP-003`; `AXW-AC-006` |
| `AXW-GAP-025` | Required account types, licenses, and access permissions. | §6.2 | Missing information | Account, license, and permission requirements are not stated. | Account types, license terms, role and permission matrix, and provisioning steps. | [Administrator — pending] / [Pending] | Open | Documented and reviewed; no unsupported access claims. | Spec §6.2; `AXW-DEP-004`; `AXW-AC-006` |
| `AXW-GAP-026` | Supported repository providers and integration services. | §6.2 | Missing information | Which repositories and integrations are supported is not stated. | Provider and integration list, authentication requirements, limitations, and supported operations. | [Administrator — pending] / [Pending] | Open | List documented and reviewed; integration claims supported by evidence. | Spec §6.2; `AXW-DEP-005`; `AXW-AC-006` |
| `AXW-GAP-027` | Supported tools, languages, and runtime environments. | §6.2 | Missing information | What the agent or factory can run or develop in is not stated. | Tool, language, and runtime list; versions; compatibility rules; and constraints. | [Administrator — pending] / [Pending] | Open | Documented and reviewed; no unsupported capability claims. | Spec §6.2, §12; `AXW-DEP-007`; `AXW-AC-006` |
| `AXW-GAP-028` | Network requirements and cloud-host configuration across the platform. | §6.2 | Missing information | Network and host configuration requirements are not stated beyond specific notes. | Network requirements, host configuration, egress and ingress rules, and limits. | [Administrator — pending] / [Pending] | Open | Documented and reviewed; supported by evidence. | Spec §4.3, §5.2, §6.2, §11; `AXW-DEP-008`; `AXW-AC-006`, `AXW-AC-012` |
| `AXW-GAP-029` | Error handling, retry behavior, and service limits. | §6.2 | Missing information | Failure handling, retries, quotas, and limits are not described. | Error model, retry policy, idempotency, service limits, and user-facing behavior. | [Administrator — pending] / [Pending] | Open | Documented and reviewed; behavior claims supported by evidence. | Spec §6.2; `AXW-AC-006` |
| `AXW-GAP-030` | Build-system commands for the failed-build example. | §8 | Missing information | The example cannot be reproduced without build commands. | Build commands, inputs, outputs, and expected failure context. | [Administrator — pending] / [Pending] | Open | Commands documented and tested in the stated environment if supplied. | Spec §8; `AXW-AC-002`, `AXW-AC-006` |
| `AXW-GAP-031` | Repository permissions for the failed-build example. | §8 | Missing information | What access the investigation requires is not stated. | Required permissions, repositories, and access boundaries. | [Administrator — pending] / [Pending] | Open | Permissions documented and reviewed; least-privilege expectations stated. | Spec §8; `AXW-AC-006` |
| `AXW-GAP-032` | Test requirements for the failed-build example. | §8 | Missing information | What tests or verification are required for a proposed fix is not defined. | Test scope, commands, pass criteria, and required evidence. | [Administrator — pending] / [Pending] | Open | Requirements documented and reviewed; test results recorded if available. | Spec §8; `AXW-AC-002`, `AXW-AC-006` |
| `AXW-GAP-033` | Merge rules for the failed-build example. | §8 | Needs decision | How or whether a proposed fix is merged is undefined. | Merge policy, reviewers, checks, and exceptions. | [Administrator — pending] / [Pending] | Open | Rules documented and approved. | Spec §8, §9; `AXW-AC-003`, `AXW-AC-007` |
| `AXW-GAP-034` | Project-specific approval roles. | §9, §13 | Needs decision | Who holds approval authority for project actions is undefined. | Role definitions, authority limits, delegation, and escalation. | [Administrator — pending] / [Pending] | Open | Roles and authority documented and approved by the human decision-maker. | Spec §9, §13, §15; `AXW-AC-007`, `AXW-AC-011` |
| `AXW-GAP-035` | Required reviewers. | §9 | Needs decision | Who must review changes or results is undefined. | Reviewer roles, required reviews, quorum, and conflict rules. | [Administrator — pending] / [Pending] | Open | Reviewer requirements documented and approved. | Spec §9, §15; `AXW-AC-007`, `AXW-AC-011` |
| `AXW-GAP-036` | Release criteria. | §9, §13 | Needs decision | What must be true before release is undefined. | Release criteria, evidence, sign-offs, and exceptions. | [Administrator — pending] / [Pending] | Open | Criteria documented and approved; release package checks recorded. | Spec §9, §13, §15; `AXW-AC-007`, `AXW-AC-011` |
| `AXW-GAP-037` | Rollback procedures. | §9 | Needs decision | How to reverse a change or release is undefined. | Rollback triggers, steps, data handling, validation, and responsibility. | [Administrator — pending] / [Pending] | Open | Procedure documented and reviewed; test evidence if available. | Spec §9, §15; `AXW-AC-007` |
| `AXW-GAP-038` | Code-generation gate. | §9, §13, §15 | Needs decision | No gate defines when code generation may begin or who must approve it. | Gate definition, approver, evidence, conditions, and recorded decision. | [Administrator — pending] / [Pending] | Open | Gate documented and approved; no code generation before satisfaction. | Spec §9, §13, §15; `AXW-AC-007`, `AXW-AC-011` |
| `AXW-GAP-039` | Setup page contents, URLs, installation commands, and configuration values. | §7, §13 | Needs external documentation | Setup instructions cannot be provided or verified. | Page contents and URLs, install commands, configuration values, and version notes. | [Administrator — pending] / [Pending] | Open | Official documentation obtained and checked; setup steps reviewed. | Spec §7, §13; `AXW-AC-006` |
| `AXW-GAP-040` | Privacy and security page contents; no security or compliance claims. | §11, §13 | Needs external documentation | Security or privacy claims cannot be made without the referenced page or other evidence. | Privacy and security documentation, control descriptions, and compliance scope if any. | [Administrator — pending] / [Pending] | Open | Documentation obtained and reviewed; claims limited to verified content. | Spec §11, §13; `AXW-AC-006`, `AXW-AC-012` |
| `AXW-GAP-041` | Repository layout and project files; product directory structure pending repository review. | §12, §13 | Missing information | A product directory structure cannot be specified without reviewing the repository. | Repository review, directory purposes, layout, and project file inventory. | [Administrator — pending] / [Pending] | Open | Layout documented after repository review and approved. | Spec §12, §13; `AXW-AC-014` |
| `AXW-GAP-042` | Terminology and undefined terms. | §3, §4.2, §4.3, §4.4, §5.1–§5.3, §9 | Ambiguity | Requirements depend on precise meanings of terms such as action approval, review, release, host, specialized agent, review stage, evaluation, benchmark, configuration change, and adopt. | Approved definitions, examples, and acceptance criteria for each term. | [Administrator — pending] / [Pending] | Open | Glossary definitions documented and approved; ambiguous terms resolved or marked out of scope. | Spec §3, §9, §15; `AXW-AC-011` |
| `AXW-GAP-043` | Human approval of requirements before code generation or deployment. | §9, §13, §15 | Needs decision | The source requires human approval before code generation or deployment; no approval record exists. | Approved requirements, approval method, approver, date, and scope. | [Administrator — pending] / [Pending] | Open | Human decision recorded; code-generation gate satisfied before any generation or deployment. | Spec §9, §13, §15; `AXW-AC-007`, `AXW-AC-011` |
| `AXW-GAP-044` | Product documentation coverage: architecture, configuration, implementation patterns, role-based guidance, and workflow publication, modification, and continuity. | §12 | Missing information | The source requires these documentation areas, but no content is supplied. | Architecture and module responsibilities; configuration and environment requirements; implementation patterns; role-based guidance; and publication, modification, and continuity procedures. | [Administrator — pending] / [Pending] | Open | Documentation areas written, reviewed, and indexed; Open Factory Spec schema linked where applicable. | Spec §12, §13; `AXW-AC-006`, `AXW-AC-014` |

## 5. Coverage Checks

### 5.1 Source “Not supplied” clusters

| Source location | Gap links |
| --- | --- |
| §4.1 terminal configuration, supported operating systems, installation requirements | `AXW-GAP-001`, `AXW-GAP-002` |
| §4.2 approval controls, permission model, meaning of “land” | `AXW-GAP-003`, `AXW-GAP-004` |
| §4.3 cloud hosting, credential handling, data retention, network controls, run isolation | `AXW-GAP-005`, `AXW-GAP-006`, `AXW-GAP-007`, `AXW-GAP-008`, `AXW-GAP-009` |
| §4.4 Open Factory Spec schema, validation rules, evaluation methods, benchmark definitions | `AXW-GAP-010`, `AXW-GAP-011`, `AXW-GAP-012`, `AXW-GAP-013` |
| §5.1 action-approval sequence, conditions for accepting changes | `AXW-GAP-014`, `AXW-GAP-015` |
| §5.2 host configuration per trigger, approval points per trigger | `AXW-GAP-016`, `AXW-GAP-017` |
| §5.3 workflow syntax, evaluation criteria, benchmark thresholds, approval rules | `AXW-GAP-018`, `AXW-GAP-019`, `AXW-GAP-020`, `AXW-GAP-021` |
| §6.2 dependencies list | `AXW-GAP-002`, `AXW-GAP-005` through `AXW-GAP-013`, `AXW-GAP-022` through `AXW-GAP-029` |
| §7 setup page contents and URLs | `AXW-GAP-039` |
| §8 example build commands, permissions, test requirements, merge rules | `AXW-GAP-030`, `AXW-GAP-031`, `AXW-GAP-032`, `AXW-GAP-033` |
| §9 approval roles, reviewers, release criteria, rollback, code-generation gate | `AXW-GAP-034`, `AXW-GAP-035`, `AXW-GAP-036`, `AXW-GAP-037`, `AXW-GAP-038` |
| §11 privacy and security page contents | `AXW-GAP-040` |
| §12 repository layout and project files | `AXW-GAP-041` |
| §13 unresolved items | `AXW-GAP-010` through `AXW-GAP-013`, `AXW-GAP-019`, `AXW-GAP-020`, `AXW-GAP-034` through `AXW-GAP-044` |

### 5.2 Source unresolved items

| Source unresolved item | Gap links |
| --- | --- |
| Obtain the referenced setup, factory, and privacy-and-security documentation. | `AXW-GAP-039`, `AXW-GAP-040`, `AXW-GAP-010`, `AXW-GAP-011`, `AXW-GAP-012`, `AXW-GAP-013` |
| Define the supported environments, integrations, permissions, and credential controls. | `AXW-GAP-002`, `AXW-GAP-006`, `AXW-GAP-022`, `AXW-GAP-023`, `AXW-GAP-025`, `AXW-GAP-026`, `AXW-GAP-027`, `AXW-GAP-028` |
| Obtain the Open Factory Spec schema and version information. | `AXW-GAP-010`, `AXW-GAP-011` |
| Define evaluation methods, benchmarks, and acceptance thresholds. | `AXW-GAP-012`, `AXW-GAP-013`, `AXW-GAP-019`, `AXW-GAP-020` |
| Document the approval process, code-generation gate, and release criteria. | `AXW-GAP-003`, `AXW-GAP-014`, `AXW-GAP-017`, `AXW-GAP-021`, `AXW-GAP-034`, `AXW-GAP-035`, `AXW-GAP-036`, `AXW-GAP-038` |
| Review the project repository before specifying its layout or implementation details. | `AXW-GAP-041` |
| Obtain human approval of the requirements before generating code or deploying workflows. | `AXW-GAP-038`, `AXW-GAP-043` |

## 6. Approval and Review

| Field | Value |
| --- | --- |
| Prepared by | AI support (no approval authority) |
| Approver | [Human decision-maker — pending] |
| Approval method | [Pending] |
| Approval date | [Pending] |
| Decision | [Pending — approve, revise, or defer] |
| Closure record | [None] |

No gap is closed, and no gap is approved. The administrator reviews this register and records a decision, revision, or deferral.

## 7. Change Control

- Corrections create a new version and preserve the prior version in the version history.
- A gap is closed only when its closure criteria are met and the required evidence or decision is recorded.
- A gap may be marked **Risk accepted** only with a human approval record.
- The source archive remains unchanged unless the administrator explicitly requests a new source version.
- The gap register must remain consistent with the specification and the source archive.

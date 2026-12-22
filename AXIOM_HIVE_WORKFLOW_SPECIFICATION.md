# Axiom Hive Software Workflow Specification

| Field | Value |
| --- | --- |
| Version | 0.1 |
| Status | Draft |
| Date | December 22, 2026 |
| Framework | Axiom Hive Technology |
| Prepared by | AI support (no approval authority) |
| Approver | [Human decision-maker — pending] |
| Approval status | Pending. No approval is recorded. |
| Source | `AXIOM_HIVE_WORKFLOW_SOURCE.md` |
| Related record | `AXIOM_HIVE_GAP_REGISTER.md` |
| Related guide | `BEGINNER_DOCUMENTATION_GUIDE.md` |

## 1. Purpose and Evidence Boundary

### 1.1 Purpose

This specification formalizes the product description supplied by the administrator. It separates supplied content from proposed content and unresolved items. It is intended to support human review before implementation, code generation, or release.

### 1.2 Evidence boundary

The capabilities in this specification are limited to the supplied draft. The draft does not include vendor documentation, page contents, URLs, schemas, configuration values, security details, or approval rules. This specification does not establish any capability, behavior, or control that is not stated in the source.

No item in this document is marked **Verified** unless a specific evidence source is identified. No item is marked **Approved** without a recorded human decision.

### 1.3 What this document is not

This document is not:

- An approved product specification.
- A technology architecture, API design, data model, or user-interface design.
- A build plan or implementation authorization.
- A security, privacy, or compliance certification.
- A guarantee that any described behavior exists or will work.

The designated human decision-maker retains final design, approval, and release authority. The AI assistant provides support only and has no approval authority.

## 2. Scope and Boundaries

### 2.1 In scope

- Documenting the components, workflows, requirements, dependencies, and review points described in the source draft.
- Identifying missing information, ambiguities, and decisions needed before implementation or release.
- Providing a gap register with closure conditions and approval placeholders.
- Providing a traceability summary and a human review package.

### 2.2 Out of scope

- Building the desktop terminal, Axiom Hive Agent, Automation Platform, or Factories.
- Selecting technologies, APIs, data models, or a user interface.
- Writing code, generating workflows, deploying, or configuring cloud hosts.
- Supplying missing vendor documentation or inventing its contents.
- Security or compliance certification, privacy policy drafting, or legal review.
- Changing existing CERBERUS code, schemas, tests, or product documentation unless separately requested.

### 2.3 Authority and change control

This document is a Draft. It becomes useful for review only when the administrator records approval, revision, or deferral. No code-generation or release action is authorized by this document. The gap register is the remediation tracking surface; this specification is the controlled description.

## 3. Definitions and Terms

The supplied draft uses several terms without formal definitions. The table records how each term is used in the source and whether a definition is available. Interpretations are labeled; they are not approved definitions.

| Term | Use in the supplied draft | Definition status |
| --- | --- | --- |
| Axiom Hive | Name for the product, app, CLI, automation platform, and factory capabilities described in the draft | Formal scope not supplied |
| Desktop terminal | Local terminal for commands, code editing, agents, command blocks, tabs, customization, and file review | Formal configuration, supported systems, and installation requirements not supplied |
| Axiom Hive Agent | Interactive, multi-step agent that investigates, edits code, runs commands, and uses output for next steps | Exact approval controls, permission model, and meaning of “land” not supplied |
| Automation Platform | Runs cloud agents for background work from triggers, schedules, integrations, and APIs | Cloud hosting, credential handling, retention, network controls, and isolation requirements not supplied |
| Axiom Hive Factories | Infrastructure for building, running, measuring, and improving software-factory workflows | Open Factory Spec schema, validation rules, evaluation methods, and benchmark definitions not supplied |
| Open Factory Spec | Format or language used to define factory workflows as code | Version and schema not supplied |
| Trigger | Event or request that starts work; described types include schedules, connected-tool messages, app requests, CLI requests, and API requests | Per-trigger host configuration and approval points not supplied |
| Run | An execution of work on a configured host; records progress and may produce a pull request, report, or transcript | Isolation, retention, and access details not supplied |
| Host | Configured environment that supplies repositories, tools, and credentials available to a run | Specific configuration and per-trigger host details not supplied |
| Local checkout | Local repository or workspace used for local development work | Exact requirements not supplied |
| Action approval | Human approval of actions where required | Exact controls, permission model, and sequence not supplied |
| Diff | Agent changes reviewed before changes land | Meaning of “land” and what counts as a complete review not supplied |
| Review stage | Workflow stage that may include review | Review criteria, roles, and required reviewers not supplied |
| Specialized agent | Agent assigned to a specialized workflow stage | Definition and routing details not supplied |
| Evaluation | Method used to compare configuration changes | Methods and criteria not supplied |
| Benchmark | Measure or threshold used in evaluation | Definitions and thresholds not supplied |
| Configuration change | Change to factory or workflow configuration that may be compared by evaluation | Comparison details and adoption meaning not supplied |
| Adopt | Accept or apply a reviewed result or workflow change | Meaning and process not supplied |
| Release | Deployment or publication of a result | Criteria, approval, and rollback details not supplied |
| Land | For changes, the point at which changes become effective | The draft does not define whether this means merge, publish, deploy, or another state |

## 4. Product Components

### 4.1 Desktop terminal

**Supplied capabilities.** The draft states that the desktop terminal supports running commands, editing code, working with agents in a local checkout, editing commands and navigating command blocks, managing tabs and customizing the terminal, and reviewing agent changes while editing files alongside the terminal.

**Unresolved.** Detailed terminal configuration, supported operating systems, and installation requirements are not supplied. These items are tracked as `AXW-GAP-001` and `AXW-GAP-002`.

### 4.2 Axiom Hive Agent

**Supplied capabilities.** The draft states that the Axiom Hive Agent supports interactive, multi-step work. It says the agent can investigate issues, edit code, run commands in a real terminal, and use command output to determine subsequent steps. The described interaction paths are the Axiom Hive app, the Axiom Hive Agent CLI, and the Warp terminal.

**Human involvement.** The draft states that people stay involved by approving actions and reviewing diffs before changes land. The exact approval controls, permission model, and meaning of “land” are not supplied. These items are tracked as `AXW-GAP-003` and `AXW-GAP-004`.

### 4.3 Automation Platform

**Supplied capabilities.** The draft states that the Automation Platform runs cloud agents for background work. Described trigger types are schedules, messages in connected tools, requests from the app, requests from the CLI, and API requests. A trigger provides context such as an issue description, a pull request diff, or failed-build logs. The configured host supplies the repositories, tools, and credentials available to a run. A run records progress and may produce a pull request, report, or transcript.

**Unresolved.** Cloud hosting details, credential handling, data retention, network controls, and run-isolation requirements are not supplied. These items are tracked as `AXW-GAP-005` through `AXW-GAP-009`.

### 4.4 Axiom Hive Factories

**Supplied capabilities.** The draft describes Axiom Hive Factories as infrastructure for building, running, measuring, and improving a software factory. Described capabilities include defining workflows as code with the Open Factory Spec, connecting repositories and existing tools, routing and tracking work, using evaluation and benchmarks to compare configuration changes, handling one task such as pull request review or several stages of development, and routing work through specialized agents and review stages.

**Unresolved.** The Open Factory Spec schema, workflow validation rules, available evaluation methods, and benchmark definitions are not supplied. These items are tracked as `AXW-GAP-010` through `AXW-GAP-013`.

## 5. System Architecture and Workflows

### 5.1 Interactive local workflow

The supplied workflow is:

1. A person opens a local checkout in the desktop terminal or starts work through the Axiom Hive app or CLI.
2. The person provides a task and relevant context.
3. The Axiom Hive Agent investigates the task, edits code, and runs commands as permitted.
4. The person approves actions where required and reviews the resulting changes.
5. The work is accepted, revised, or left for further review.

**Unresolved.** The exact sequence of action approvals and the conditions for accepting changes are not supplied. These items are tracked as `AXW-GAP-014` and `AXW-GAP-015`.

### 5.2 Cloud-agent workflow

The supplied workflow is:

1. A trigger starts work through a schedule, connected-tool message, app request, CLI request, or API request.
2. The trigger supplies context, such as an issue description, pull request diff, or failed-build logs.
3. The cloud agent runs on its configured host with the available repositories, tools, and credentials.
4. The run records progress.
5. The run produces an output, such as a pull request, report, or transcript.
6. A person reviews the output and determines the next step.

**Unresolved.** The specific host configuration and required human approval points for each trigger type are not supplied. These items are tracked as `AXW-GAP-016` and `AXW-GAP-017`.

### 5.3 Factory workflow

The supplied workflow is:

1. Define a workflow as code using the Open Factory Spec.
2. Connect the required repositories and tools.
3. Configure how incoming work is routed and tracked.
4. Assign workflow stages, which may include specialized agents and review stages.
5. Run evaluation or benchmarks to compare configuration changes.
6. Review workflow results before adopting changes.

**Unresolved.** Workflow syntax, evaluation criteria, benchmark thresholds, and approval rules are not supplied. These items are tracked as `AXW-GAP-018` through `AXW-GAP-021`.

## 6. Requirements and Dependencies

### 6.1 Requirements stated in the supplied description

| ID | Requirement as stated in the source | Status | Source |
| --- | --- | --- | --- |
| `AXW-RQ-001` | A local checkout is used for local development work. | Supplied | Source §6.1 |
| `AXW-RQ-002` | The Axiom Hive Agent uses the available terminal, repositories, tools, and permissions to perform assigned work. | Supplied | Source §6.1 |
| `AXW-RQ-003` | The Automation Platform requires a configured host and can receive work from supported triggers. | Supplied | Source §6.1 |
| `AXW-RQ-004` | Factory workflows use the Open Factory Spec. | Supplied | Source §6.1 |
| `AXW-RQ-005` | Repositories and existing tools can be connected to a factory. | Supplied | Source §6.1 |
| `AXW-RQ-006` | Human review is part of the described process, including action approval and review of diffs before changes land. | Supplied | Source §6.1 |

**Stated needs from the problem statement.** These are stated needs, not formal requirements in §6.1:

| ID | Stated need | Status | Source |
| --- | --- | --- | --- |
| `AXW-SN-001` | Development work can begin in different places: a local checkout, an app or CLI request, a schedule, an integration, or an API. | Supplied need | Source §2 |
| `AXW-SN-002` | The system should support these entry points while making clear how work is supplied, executed, tracked, reviewed, and handed off. | Supplied need | Source §2 |

### 6.2 Dependencies not supplied

The following details are needed for a complete implementation specification. Each row maps to one or more gap-register entries.

| ID | Dependency or missing detail | Status | Gap links |
| --- | --- | --- | --- |
| `AXW-DEP-001` | Supported operating systems and hardware requirements. | Unresolved | `AXW-GAP-002`, `AXW-GAP-022` |
| `AXW-DEP-002` | Installation steps and version requirements. | Unresolved | `AXW-GAP-002`, `AXW-GAP-023` |
| `AXW-DEP-003` | Axiom Hive Agent CLI installation and command reference. | Unresolved | `AXW-GAP-024` |
| `AXW-DEP-004` | Required account types, licenses, and access permissions. | Unresolved | `AXW-GAP-025` |
| `AXW-DEP-005` | Supported repository providers and integration services. | Unresolved | `AXW-GAP-026` |
| `AXW-DEP-006` | Open Factory Spec version and schema. | Unresolved | `AXW-GAP-010` |
| `AXW-DEP-007` | Supported tools, languages, and runtime environments. | Unresolved | `AXW-GAP-027` |
| `AXW-DEP-008` | Network requirements and cloud-host configuration. | Unresolved | `AXW-GAP-005`, `AXW-GAP-008`, `AXW-GAP-016`, `AXW-GAP-028` |
| `AXW-DEP-009` | Credential storage and access policies. | Unresolved | `AXW-GAP-006` |
| `AXW-DEP-010` | Data retention, privacy, and security documentation. | Unresolved | `AXW-GAP-007`, `AXW-GAP-040` |
| `AXW-DEP-011` | Evaluation and benchmark definitions. | Unresolved | `AXW-GAP-012`, `AXW-GAP-013` |
| `AXW-DEP-012` | Error handling, retry behavior, and service limits. | Unresolved | `AXW-GAP-029` |

## 7. Setup Instructions

The source names the following setup and reference pages:

- Install Axiom Hive — Set up Warp and start coding.
- Start an agent conversation — Work with the Axiom Hive Agent in a local checkout.
- Run cloud agents — Set up background automation.
- Set up a factory — Route engineering work through Warp Factories.
- Axiom Hive Factories overview — Learn how a factory receives, routes, and tracks work.
- Factory quickstart — Create a factory and send it its first work item.
- Privacy and security — Review Warp’s data handling, privacy, and security practices.

**Unresolved.** The page contents and URLs were not supplied, so step-by-step installation commands and configuration values cannot be specified here. This item is tracked as `AXW-GAP-039`.

No installation steps, configuration values, or page URLs are provided in this specification.

## 8. Practical Workflow Example

The supplied example is failed-build investigation:

1. Provide failed-build logs and a request to investigate and propose a fix.
2. The agent reviews the available context and performs permitted investigation on its configured host.
3. The run records its progress.
4. The agent may produce a proposed fix or report.
5. A person reviews the result and decides whether to approve further action.

**Unresolved.** The example does not specify build-system commands, repository permissions, test requirements, or merge rules. These items are tracked as `AXW-GAP-030` through `AXW-GAP-033`.

The example is illustrative. It is not a verified procedure, and no build commands, permissions, test requirements, or merge rules are asserted here.

## 9. Review, Approval, and Release Controls

### 9.1 Supplied review points

The draft states that:

- People approve actions where required.
- People review agent changes and diffs before changes land.
- Cloud runs produce reviewable results, such as pull requests, reports, or transcripts.
- Factories may include review stages.

### 9.2 Unresolved controls

Project-specific approval roles, required reviewers, release criteria, rollback procedures, and the code-generation gate are not supplied. These items are tracked as `AXW-GAP-034` through `AXW-GAP-038`.

These items require documented requirements and approval by the authorized human decision-maker before code generation or release.

### 9.3 Authority statement

This specification does not authorize code generation, deployment, or release. The designated human decision-maker retains final design, approval, and release authority. The AI assistant has no approval authority. The meaning of “land,” “review,” and “release” is unresolved for the purposes of enforceable requirements; see `AXW-GAP-004` and `AXW-GAP-042`.

## 10. Proposed Acceptance Criteria

### 10.1 Product-level criteria proposed by the source

These criteria are proposed for review. They are not confirmed product guarantees.

| ID | Proposed criterion | Status | Source |
| --- | --- | --- | --- |
| `AXW-AC-001` | Each work run identifies its trigger, task context, configured host, and output. | Proposed — not confirmed | Source §10 |
| `AXW-AC-002` | A person can review the recorded progress and resulting artifacts. | Proposed — not confirmed | Source §10 |
| `AXW-AC-003` | Changes that require approval do not proceed past the applicable approval point without that approval. | Proposed — not confirmed | Source §10 |
| `AXW-AC-004` | Factory workflows can be checked against a documented Open Factory Spec version. | Proposed — not confirmed | Source §10 |
| `AXW-AC-005` | Evaluation results identify the configuration being assessed and the benchmark criteria used. | Proposed — not confirmed | Source §10 |
| `AXW-AC-006` | Documentation identifies supported setup requirements, permissions, integrations, and limitations. | Proposed — not confirmed | Source §10 |
| `AXW-AC-007` | A release package identifies unresolved issues and the human approval required. | Proposed — not confirmed | Source §10 |

### 10.2 Documentation acceptance criteria

These criteria apply to the review of this specification and the gap register. They are proposed documentation review criteria, not product guarantees.

| ID | Documentation review criterion | Status |
| --- | --- | --- |
| `AXW-AC-008` | Every section of the source draft is represented or explicitly marked out of scope. | Proposed |
| `AXW-AC-009` | Every “Not supplied” marker and unresolved item has at least one gap row with a source location and closure criteria. | Proposed |
| `AXW-AC-010` | Every gap has an owner placeholder and an approval-method placeholder until the administrator assigns them. | Proposed |
| `AXW-AC-011` | No **Approved** status appears without a named approver, approval method, and date. | Proposed |
| `AXW-AC-012` | No unsupported claims appear about operating systems, installation, credentials, retention, isolation, security, compliance, cloud hosting, evaluation, benchmarks, or product behavior. | Proposed |
| `AXW-AC-013` | All product-level criteria are labeled proposed and not confirmed. | Proposed |
| `AXW-AC-014` | IDs are unique and cross-linked, repository indexes list the new artifacts accurately, and the source archive matches the supplied text verbatim. | Proposed |
| `AXW-AC-015` | The change contains only intended additions and index updates. | Proposed |

## 11. Security and Privacy

A Privacy and security page is referenced, but its contents are not included in the supplied material. No specific security or compliance claims can be established from the description alone.

Before operational use, the applicable documentation should specify the topics below. These are required documentation topics, not current facts.

| Topic | Why it is needed | Status | Gap links |
| --- | --- | --- | --- |
| How credentials are stored, accessed, and revoked. | Credential handling is not described. | Unresolved | `AXW-GAP-006`, `AXW-GAP-040` |
| Which repositories and tools each run can access. | Run access and isolation are not described. | Unresolved | `AXW-GAP-009` |
| How local and cloud environments are isolated. | Run-isolation requirements are not supplied. | Unresolved | `AXW-GAP-009` |
| What run data is recorded and how long it is retained. | Data retention is not described. | Unresolved | `AXW-GAP-007` |
| How integrations, network access, and external services are controlled. | Network controls and external-service access are not described. | Unresolved | `AXW-GAP-008` |
| How security incidents and access changes are handled. | Security and incident procedures are not supplied. | Unresolved | `AXW-GAP-007`, `AXW-GAP-040` |

This specification makes no security, privacy, or compliance claims and does not certify any control.

## 12. Documentation and Repository Structure

No repository layout or project files were supplied. A project-specific directory structure should therefore be documented after the repository is reviewed. This item is tracked as `AXW-GAP-041`.

The project documentation should cover the areas below. These are documentation requirements from the source; their content is not supplied.

| Documentation area | Status | Gap links |
| --- | --- | --- |
| Repository layout and directory purposes. | Unresolved | `AXW-GAP-041` |
| System architecture and module responsibilities. | Unresolved | `AXW-GAP-044` |
| Configuration settings and environment requirements. | Unresolved | `AXW-GAP-022`, `AXW-GAP-023`, `AXW-GAP-027`, `AXW-GAP-028`, `AXW-GAP-044` |
| Requirements, dependencies, and setup instructions. | Partially supplied; many details unresolved | `AXW-GAP-001` through `AXW-GAP-039` as applicable |
| Practical examples and implementation patterns. | Example supplied; implementation patterns not supplied | `AXW-GAP-030` through `AXW-GAP-033`, `AXW-GAP-044` |
| User, customer, engineer, and administrator guidance. | Unresolved | `AXW-GAP-044` |
| Workflow publication, modification, and continuity procedures. | Unresolved | `AXW-GAP-044` |
| A glossary and the applicable Open Factory Spec schema. | Glossary entries partially defined; schema not supplied | `AXW-GAP-010`, `AXW-GAP-042` |

This section describes the workspace documentation index changes made for these artifacts. It is not a claim about the product’s repository layout. The product repository layout remains unresolved.

## 13. Unresolved Items and Next Steps

The source’s unresolved items are mapped to gap-register entries:

| Source unresolved item | Gap links |
| --- | --- |
| Obtain the referenced setup, factory, and privacy-and-security documentation. | `AXW-GAP-039`, `AXW-GAP-040`, `AXW-GAP-010`, `AXW-GAP-011`, `AXW-GAP-012`, `AXW-GAP-013` |
| Define the supported environments, integrations, permissions, and credential controls. | `AXW-GAP-002`, `AXW-GAP-006`, `AXW-GAP-022`, `AXW-GAP-023`, `AXW-GAP-025`, `AXW-GAP-026`, `AXW-GAP-027`, `AXW-GAP-028` |
| Obtain the Open Factory Spec schema and version information. | `AXW-GAP-010`, `AXW-GAP-011` |
| Define evaluation methods, benchmarks, and acceptance thresholds. | `AXW-GAP-012`, `AXW-GAP-013`, `AXW-GAP-019`, `AXW-GAP-020` |
| Document the approval process, code-generation gate, and release criteria. | `AXW-GAP-003`, `AXW-GAP-014`, `AXW-GAP-017`, `AXW-GAP-021`, `AXW-GAP-034`, `AXW-GAP-035`, `AXW-GAP-036`, `AXW-GAP-038` |
| Review the project repository before specifying its layout or implementation details. | `AXW-GAP-041` |
| Obtain human approval of the requirements before generating code or deploying workflows. | `AXW-GAP-038`, `AXW-GAP-043` |

Recommended next steps:

1. Obtain the missing vendor or reference documentation identified by the gap register.
2. Resolve terminology and approval questions with the human decision-maker.
3. Define or obtain the Open Factory Spec schema, version, evaluation methods, and benchmark definitions.
4. Document approval roles, reviewers, release criteria, rollback procedures, and the code-generation gate.
5. Review the project repository before specifying its layout or implementation details.
6. Record a human decision to approve, revise, or defer this specification.
7. Do not generate code or deploy workflows until the applicable approval gate is defined and satisfied.

No approval is recorded. This document remains Draft.

## 14. Traceability Summary

This matrix summarizes the source sections, the specification sections, the linked requirement or gap entries, the proposed acceptance criteria, and the approval status. The gap register is the detailed crosswalk; every gap row includes its source location and links.

| Source section | Specification section | Requirement or gap entries | Proposed acceptance criteria | Approval status |
| --- | --- | --- | --- | --- |
| §1 Overview | §1, §4, §13 | `AXW-GAP-010` through `AXW-GAP-013`, `AXW-GAP-039` through `AXW-GAP-044` | `AXW-AC-001` through `AXW-AC-007` | Pending — no approval recorded |
| §2 Problem Statement | §2, §6.1 | `AXW-SN-001`, `AXW-SN-002` | `AXW-AC-001` through `AXW-AC-007` | Pending |
| §3 Proposed Solution | §3, §4, §5 | `AXW-GAP-003` through `AXW-GAP-021` | `AXW-AC-001` through `AXW-AC-007` | Pending |
| §4.1 Desktop terminal | §4.1, §12 | `AXW-GAP-001`, `AXW-GAP-002`, `AXW-GAP-041`, `AXW-GAP-044` | `AXW-AC-006` | Pending |
| §4.2 Axiom Hive Agent | §3, §4.2, §9 | `AXW-GAP-003`, `AXW-GAP-004`, `AXW-GAP-042` | `AXW-AC-002`, `AXW-AC-003` | Pending |
| §4.3 Automation Platform | §4.3, §11 | `AXW-GAP-005` through `AXW-GAP-009`, `AXW-GAP-028` | `AXW-AC-001`, `AXW-AC-004`, `AXW-AC-006` | Pending |
| §4.4 Axiom Hive Factories | §4.4, §10, §12 | `AXW-GAP-010` through `AXW-GAP-013`, `AXW-GAP-044` | `AXW-AC-004`, `AXW-AC-005`, `AXW-AC-006` | Pending |
| §5.1 Interactive local workflow | §5.1, §9 | `AXW-GAP-014`, `AXW-GAP-015` | `AXW-AC-002`, `AXW-AC-003` | Pending |
| §5.2 Cloud-agent workflow | §5.2, §9 | `AXW-GAP-016`, `AXW-GAP-017` | `AXW-AC-001`, `AXW-AC-002` | Pending |
| §5.3 Factory workflow | §5.3, §10 | `AXW-GAP-018` through `AXW-GAP-021` | `AXW-AC-004`, `AXW-AC-005` | Pending |
| §6.1 Requirements | §6.1 | `AXW-RQ-001` through `AXW-RQ-006`, `AXW-SN-001`, `AXW-SN-002` | `AXW-AC-001` through `AXW-AC-007` | Pending |
| §6.2 Dependencies | §6.2 | `AXW-GAP-002`, `AXW-GAP-005` through `AXW-GAP-013`, `AXW-GAP-022` through `AXW-GAP-029` | `AXW-AC-006` | Pending |
| §7 Setup Instructions | §7 | `AXW-GAP-039` | `AXW-AC-006` | Pending |
| §8 Practical Workflow Example | §8 | `AXW-GAP-030` through `AXW-GAP-033` | `AXW-AC-002`, `AXW-AC-006` | Pending |
| §9 Review, Approval, and Release Controls | §3, §9 | `AXW-GAP-003`, `AXW-GAP-004`, `AXW-GAP-014`, `AXW-GAP-017`, `AXW-GAP-021`, `AXW-GAP-034` through `AXW-GAP-038`, `AXW-GAP-042` | `AXW-AC-002`, `AXW-AC-003`, `AXW-AC-007` | Pending |
| §10 Proposed Acceptance Criteria | §10 | `AXW-AC-001` through `AXW-AC-015` | Documentation criteria `AXW-AC-008` through `AXW-AC-015` | Pending |
| §11 Security and Privacy | §11 | `AXW-GAP-006` through `AXW-GAP-009`, `AXW-GAP-040` | `AXW-AC-006`, `AXW-AC-007` | Pending |
| §12 Documentation and Repository Structure | §12 | `AXW-GAP-010`, `AXW-GAP-041`, `AXW-GAP-042`, `AXW-GAP-044` | `AXW-AC-006` | Pending |
| §13 Unresolved Items and Next Steps | §13 | `AXW-GAP-010` through `AXW-GAP-013`, `AXW-GAP-019`, `AXW-GAP-020`, `AXW-GAP-034` through `AXW-GAP-044` | `AXW-AC-007` | Pending |

No row is approved. “Pending” means that no human approval has been recorded.

## 15. Change Control and Approval

### 15.1 Version history

| Version | Date | Status | Change | Approver |
| --- | --- | --- | --- | --- |
| 0.1 | December 22, 2026 | Draft | Initial formalization of the supplied source, gap register, traceability summary, and review package. | Pending |

### 15.2 Approval record

| Field | Value |
| --- | --- |
| Approved by | [Pending — human decision-maker] |
| Approval method | [Pending] |
| Date | [Pending] |
| Decision | [Pending — approve, revise, or defer] |
| Scope of approval | [Pending] |

No approval is recorded. This document remains Draft.

### 15.3 Change rules

- Corrections and updates create a new version and preserve the prior version in the version history.
- The source archive remains unchanged unless the administrator explicitly requests a new source version.
- A change must preserve source meaning and must not turn an unresolved item into a supplied fact or approved requirement.
- Any item labeled **Approved** must include a named approver, approval method, and date.
- A reviewer checks the change against the source, the gap register, and the documentation acceptance criteria.
- Code generation, workflow deployment, and release require a separate, recorded human decision and a defined approval gate.

## 16. Human Review Package

### 16.1 Purpose

This section summarizes the deliverables for administrator review. It is not an approval record.

### 16.2 Summary

- The source archive preserves the exact supplied draft.
- The specification is a Draft with document control, definitions, components, workflows, requirements, dependencies, setup, example, review controls, proposed criteria, security and privacy topics, documentation coverage, unresolved items, traceability, change control, and this review package.
- The gap register contains 44 gaps with source links, gap types, closure criteria, owner and approval-method placeholders, and coverage checks.
- `REPOSITORY_LAYOUT.md` and `docs/README.md` include one-line entries for the three new artifacts.

### 16.3 What is supplied and what is missing

- Supplied: the product description in the source archive, including components, workflows, stated requirements, proposed acceptance criteria, and the failed-build example.
- Missing or unresolved: every item marked “Not supplied” in the source, plus undefined terms and decisions recorded in the gap register.

### 16.4 Assumptions and open decisions

Assumptions:

- A separate source archive is preferred.
- Separate specification and gap register files are preferred.
- Updates to `REPOSITORY_LAYOUT.md` and `docs/README.md` are in scope.
- The specification remains descriptive and does not include a product architecture or implementation plan.

Open decisions:

- Who is the authorized human decision-maker, and what approval method and record format should be used?
- Whether the separate source archive remains preferred or should become an appendix.
- Whether additional repository indexes or inventory updates are needed.

### 16.5 Recommended next steps

1. The administrator reviews the source archive, specification, and gap register.
2. Decision owners and approval methods are assigned.
3. Terminology and approval questions are resolved.
4. Missing external documentation is obtained.
5. The administrator records an approve, revise, or defer decision.
6. The code-generation gate is defined before any code generation.
7. Workflows are not deployed and results are not released until the applicable gate is satisfied.

### 16.6 Approval statement

No approval is recorded. This document remains Draft. The administrator must approve, revise, or defer this specification before code generation or release. The AI assistant has no approval authority.

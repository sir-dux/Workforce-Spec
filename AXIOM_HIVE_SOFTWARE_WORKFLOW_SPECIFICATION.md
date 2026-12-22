# AXIOM HIVE SOFTWARE WORKFLOW SPECIFICATION

## Repository Metadata (Proposed — not part of supplied spec body)
- Repository file: `AXIOM_HIVE_SOFTWARE_WORKFLOW_SPECIFICATION.md`
- Status: Draft — administrator review required
- Version (supplied): Draft based on supplied product description
- Date recorded in repository: 2026-12-22
- Source: Administrator-supplied text (chat). Original wording preserved below.
- Evidence boundary: Product capabilities are limited to the supplied description. “Not supplied” items remain unresolved and require documentation/human review before implementation or release.
- Governance note: This record is not approval, not implementation authorization, and not a code-generation/release decision.

## Supplied Spec Body (preserved verbatim)

AXIOM HIVE SOFTWARE WORKFLOW SPECIFICATION

Status: Draft based on the supplied product description
Evidence boundary: Product capabilities below are limited to the supplied description. Items marked “Not supplied” require documentation or human review before implementation or release.

1. Overview

Axiom Hive provides tools for interactive development work, background automation, and configurable software-factory workflows.

The described components are:

- A desktop terminal for running commands, editing code, and working with agents in a local checkout.
- Axiom Hive Agent, available in the Axiom Hive app and through the Axiom Hive Agent CLI.
- The Automation Platform, which runs cloud agents from triggers, schedules, integrations, and APIs.
- Axiom Hive Factories, which uses the Automation Platform to route work through repeatable workflows defined with the Open Factory Spec.

The described workflow keeps people involved through action approval and review of agent changes. Final design, approval, and release authority remain with the designated human decision-maker.

2. Problem Statement

Development work can begin in different places: a local checkout, an app or CLI request, a schedule, an integration, or an API. The system needs to support these entry points while making clear how work is supplied, executed, tracked, reviewed, and handed off.

The supplied description identifies the main components and workflow, but does not provide complete technical specifications for configuration, permissions, security controls, setup, or release approval.

3. Proposed Solution

Use the desktop terminal and Axiom Hive Agent for interactive local work. Use the Automation Platform for background work initiated by triggers, schedules, integrations, or APIs. Use Axiom Hive Factories when incoming work needs to follow repeatable, code-defined workflows with routing, specialized agents, and review stages.

Before implementation or code generation, define the applicable requirements and approval gate. Keep action approval and review of resulting changes within the documented human review process.

4. Product Components

4.1 Desktop terminal

The desktop terminal supports:

- Running commands.
- Editing code.
- Working with agents in a local checkout.
- Editing commands and navigating command blocks.
- Managing tabs and customizing the terminal.
- Reviewing agent changes and editing files alongside the terminal.

Detailed terminal configuration, supported operating systems, and installation requirements: Not supplied.

4.2 Axiom Hive Agent

The Axiom Hive Agent supports interactive, multi-step work. The supplied description says it can investigate issues, edit code, run commands in a real terminal, and use command output to determine subsequent steps.

Available interaction paths described:

- The Axiom Hive app.
- The Axiom Hive Agent CLI.
- The Warp terminal.

The supplied description says people stay involved by approving actions and reviewing diffs before changes land. The exact approval controls, permission model, and meaning of “land” are not supplied.

4.3 Automation Platform

The Automation Platform runs cloud agents for background work. Described trigger types include:

- Schedules.
- Messages in connected tools.
- Requests from the app.
- Requests from the CLI.
- API requests.

A trigger provides context for the task. Examples include an issue description, a pull request diff, or failed-build logs.

The configured host supplies the repositories, tools, and credentials available to a run. A run records progress and may produce a pull request, report, or transcript.

Cloud hosting details, credential handling, data retention, network controls, and run-isolation requirements: Not supplied.

4.4 Axiom Hive Factories

Axiom Hive Factories is described as infrastructure for building, running, measuring, and improving a software factory.

Described capabilities include:

- Defining workflows as code with the Open Factory Spec.
- Connecting repositories and existing tools.
- Routing and tracking work.
- Using evaluation and benchmarks to compare configuration changes.
- Handling one task, such as pull request review, or several stages of development.
- Routing work through specialized agents and review stages.

The Open Factory Spec schema, workflow validation rules, available evaluation methods, and benchmark definitions: Not supplied.

5. System Architecture and Workflows

5.1 Interactive local workflow

1. A person opens a local checkout in the desktop terminal or starts work through the Axiom Hive app or CLI.
2. The person provides a task and relevant context.
3. The Axiom Hive Agent investigates the task, edits code, and runs commands as permitted.
4. The person approves actions where required and reviews the resulting changes.
5. The work is accepted, revised, or left for further review.

The exact sequence of action approvals and the conditions for accepting changes: Not supplied.

5.2 Cloud-agent workflow

1. A trigger starts work through a schedule, connected-tool message, app request, CLI request, or API request.
2. The trigger supplies context, such as an issue description, pull request diff, or failed-build logs.
3. The cloud agent runs on its configured host with the available repositories, tools, and credentials.
4. The run records progress.
5. The run produces an output, such as a pull request, report, or transcript.
6. A person reviews the output and determines the next step.

The specific host configuration and required human approval points for each trigger type: Not supplied.

5.3 Factory workflow

1. Define a workflow as code using the Open Factory Spec.
2. Connect the required repositories and tools.
3. Configure how incoming work is routed and tracked.
4. Assign workflow stages, which may include specialized agents and review stages.
5. Run evaluation or benchmarks to compare configuration changes.
6. Review workflow results before adopting changes.

Workflow syntax, evaluation criteria, benchmark thresholds, and approval rules: Not supplied.

6. Requirements and Dependencies

6.1 Requirements stated in the supplied description

- A local checkout is used for local development work.
- The Axiom Hive Agent uses the available terminal, repositories, tools, and permissions to perform assigned work.
- The Automation Platform requires a configured host and can receive work from supported triggers.
- Factory workflows use the Open Factory Spec.
- Repositories and existing tools can be connected to a factory.
- Human review is part of the described process, including action approval and review of diffs before changes land.

6.2 Dependencies not supplied

The following details are needed for a complete implementation specification:

- Supported operating systems and hardware requirements.
- Installation steps and version requirements.
- Axiom Hive Agent CLI installation and command reference.
- Required account types, licenses, and access permissions.
- Supported repository providers and integration services.
- Open Factory Spec version and schema.
- Supported tools, languages, and runtime environments.
- Network requirements and cloud-host configuration.
- Credential storage and access policies.
- Data retention, privacy, and security documentation.
- Evaluation and benchmark definitions.
- Error handling, retry behavior, and service limits.

7. Setup Instructions

The supplied material names the following setup and reference pages:

- Install Axiom Hive — Set up Warp and start coding.
- Start an agent conversation — Work with the Axiom Hive Agent in a local checkout.
- Run cloud agents — Set up background automation.
- Set up a factory — Route engineering work through Warp Factories.
- Axiom Hive Factories overview — Learn how a factory receives, routes, and tracks work.
- Factory quickstart — Create a factory and send it its first work item.
- Privacy and security — Review Warp’s data handling, privacy, and security practices.

The page contents and URLs were not supplied, so step-by-step installation commands and configuration values cannot be specified here.

8. Practical Workflow Example

The supplied description gives failed-build investigation as an example:

1. Provide failed-build logs and a request to investigate and propose a fix.
2. The agent reviews the available context and performs permitted investigation on its configured host.
3. The run records its progress.
4. The agent may produce a proposed fix or report.
5. A person reviews the result and decides whether to approve further action.

This example does not specify build-system commands, repository permissions, test requirements, or merge rules.

9. Review, Approval, and Release Controls

The supplied description supports these review points:

- People approve actions where required.
- People review agent changes and diffs before changes land.
- Cloud runs produce reviewable results, such as pull requests, reports, or transcripts.
- Factories may include review stages.

Project-specific approval roles, required reviewers, release criteria, rollback procedures, and the code-generation gate: Not supplied. These items require documented requirements and approval by the authorized human decision-maker before code generation or release.

10. Proposed Acceptance Criteria

These are proposed criteria for review, not confirmed product guarantees:

- Each work run identifies its trigger, task context, configured host, and output.
- A person can review the recorded progress and resulting artifacts.
- Changes that require approval do not proceed past the applicable approval point without that approval.
- Factory workflows can be checked against a documented Open Factory Spec version.
- Evaluation results identify the configuration being assessed and the benchmark criteria used.
- Documentation identifies supported setup requirements, permissions, integrations, and limitations.
- A release package identifies unresolved issues and the human approval required.

11. Security and Privacy

A Privacy and security page is referenced, but its contents are not included in the supplied material. No specific security or compliance claims can be established from the description alone.

Before operational use, the applicable documentation should specify:

- How credentials are stored, accessed, and revoked.
- Which repositories and tools each run can access.
- How local and cloud environments are isolated.
- What run data is recorded and how long it is retained.
- How integrations, network access, and external services are controlled.
- How security incidents and access changes are handled.

12. Documentation and Repository Structure

No repository layout or project files were supplied. A project-specific directory structure should therefore be documented after the repository is reviewed.

The project documentation should cover:

- Repository layout and directory purposes.
- System architecture and module responsibilities.
- Configuration settings and environment requirements.
- Requirements, dependencies, and setup instructions.
- Practical examples and implementation patterns.
- User, customer, engineer, and administrator guidance.
- Workflow publication, modification, and continuity procedures.
- A glossary and the applicable Open Factory Spec schema.

13. Unresolved Items and Next Steps

- Obtain the referenced setup, factory, and privacy-and-security documentation.
- Define the supported environments, integrations, permissions, and credential controls.
- Obtain the Open Factory Spec schema and version information.
- Define evaluation methods, benchmarks, and acceptance thresholds.
- Document the approval process, code-generation gate, and release criteria.
- Review the project repository before specifying its layout or implementation details.
- Obtain human approval of the requirements before generating code or deploying workflows.

## Repository Record (Proposed — not part of supplied spec body)
- Source record: Administrator-supplied specification text received 2026-12-22; stored as a governed draft.
- Preservation note: Supplied spec body above is preserved verbatim as provided. Repository metadata/end-matter are separate.
- Proposed A-F primary tag for this repository record: `A/a` (Initial Topic & Primary Scope).
- Unresolved: authority/approval method, code-generation gate, Open Factory Spec details, security/privacy/hosting controls, and all “Not supplied” items listed in the body.
- Status statement: No human approval recorded for implementation or release; code-generation gate not satisfied.
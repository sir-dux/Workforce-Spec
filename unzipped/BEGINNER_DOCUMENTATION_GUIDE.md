# Beginner Documentation Guide

| Field | Value |
| --- | --- |
| Version | 1.0 |
| Status | Draft — for administrator review |
| Date | December 22, 2026 |
| Framework | Axiom Hive Technology |
| Prepared by | AI support (advisory only) |
| Approver | [Nicholas M. Grossi — pending] |
| Approval status | Pending. No approval is recorded. |
| Source | Administrator-supplied requirements in this request and existing repository documentation |
| Related records | `AXIOM_HIVE_WORKFLOW_SPECIFICATION.md`, `AXIOM_HIVE_GAP_REGISTER.md`, `docs/conversation-record.md` |

## 1. Purpose and How to Use This Guide

This guide is a beginner-friendly map of the repository's documentation. It explains what the main documents cover, suggested reading paths, role-based guidance, how to label missing information, and how to evaluate research and claims. It does not replace the detailed documents; it helps you find them.

This guide is a Draft. It is not an approved specification, a build plan, or a release authorization. No approval is recorded.

### 1.1 Who this guide is for

- Users who need to understand and use the documentation.
- Customers who need deliverable overviews, support, and change-request guidance.
- Engineers who need build, extension, testing, and maintenance guidance.
- Administrators who need configuration, monitoring, security, access, and authority guidance.
- Anyone evaluating claims, research, or project status.

### 1.2 How to use this guide

1. Start with the coverage map in Section 3 to find the document for your task.
2. Use a reading path in Section 4 for your role or goal.
3. Use the role guidance in Section 5 for expected actions and authority boundaries.
4. Check Section 6 when information is missing. Use the label that matches the situation.
5. Use Section 8 for research and claim evaluation, and Section 9 when you need a structured conversation record.
6. Keep Sections 10 through 14 in mind for AI description, feedback, narrative elements, and design principles.
7. Ask a focused question when a missing item could change your result. Do not guess or treat an unresolved item as settled.

## 2. Supplied Requirements (Preserved in Original Order)

The following list is the administrator's supplied guidance and requirements. It is reproduced in the original order. This guide adds interpretations and document pointers in separate sections; it does not rewrite or reorder the supplied list.

1. Preserve the supplied requirements and their original order; do not add unstated research needs, details, or claims.
2. Create beginner-friendly technical documentation covering repository layouts, system architecture, configuration, dependencies, setup, code examples, glossaries, role-based instructions, project workflows, publication, administration, and JSON schemas.
3. Write guidance for users, customers, engineers, and administrators, and label missing information as pending, unresolved, or not supplied.
4. Grossi retains human design and approval authority; the AI assistant provides advice and does not make independent decisions or claim command authority.
5. Resolve missing project inputs—including project information, tasks, qualifications, benchmarks, required documents, approval steps, code-generation gates, and constraints—before relying on them.
6. For research requests, begin with appropriate web research, expand queries methodically, check sources for credibility and technical accuracy, and index information across repositories.
7. When evaluating claims, review available code and content, distinguish source material from evidence and interpretation, and avoid presenting unsupported statements as facts.
8. Keep technical discussion focused on the topic; avoid personal information and include website links and source details when research is requested.
9. Use a structured conversation record to track topics in order, including requests, new information, outcomes, references, related continuations, consolidated points, and open next steps.
10. Describe AI technically as software that produces outputs through computation; avoid attributing human-like mental states or physical actions to it.
11. Offer respectful, constructive feedback that recognizes perspectives and feelings without treating emotions as proof; favor practical correction and future outcomes over escalation or retaliation.
12. Evaluate actions using observable outcomes and ethical effects, not stated intentions alone; do not misrepresent established perspectives or histories.
13. The text uses Pharaoh, Sphinx, Ra, and Ma’at imagery to express guardianship, loyalty, protection, and order, and requests a recurring closing phrase; these are requested narrative elements, not technical project requirements.
14. The text advocates using technology to protect vulnerable people and support collective well-being, while rejecting uses intended to humiliate, manipulate, or harm.
15. The design calls for maintaining requirements through development, supporting growth with a stable foundation, and keeping workflows focused on productive outcomes.

**What this guide does not add.** It does not add unstated research needs, project details, technical claims, or approvals. It does not turn narrative elements into functional requirements. It does not give the AI assistant decision or command authority.

## 3. Documentation Coverage Map

Use this map to find the document that covers a topic. The detailed documents remain the source of truth.

| Area | What it covers | Where to find it | Beginner note |
| --- | --- | --- | --- |
| Repository layouts | Root and `docs/` files, purposes, and status | `REPOSITORY_LAYOUT.md` | Use before adding, moving, or renaming a file. |
| System architecture | System role, execution model, modules, state transitions, coupling, data boundaries, failure surfaces, referenced repositories, and CERBERUS modules | `SYSTEM_ARCHITECTURE.md` for a beginner view; `ARCHITECTURE.md` for the formal specification | Start with the beginner view, then use the formal specification for detail. |
| Configuration | Configuration philosophy, A-F taxonomy, five-step pipeline, role-based configuration, and configuration status | `CONFIGURATION.md` | Configuration is documented in artifacts; check the status notes before relying on a setting. |
| Dependencies | External read-only repositories, internal dependencies, and pending dependencies | `DEPENDENCIES.md` | Integration details and version compatibility are pending; do not assume them. |
| Setup | Prerequisites, installation or cloning, verification commands, workspace skill, and local development status | `SETUP.md` | The clone URL in that file is a placeholder; replace it with the actual repository URL. |
| Code examples | Conceptual patterns and runnable Python/CLI examples for the CERBERUS package | `CODE_EXAMPLES.md` | Conceptual patterns are not the same as verified executable examples. |
| Glossary and terminology | A-F, governance, architecture, workflow, pipeline, and role terms, plus pending entries | `GLOSSARY.md` | Check the pending-entry section before using a term as defined. |
| Role-based instructions | Guidance for users, customers, engineers, and administrators | `ROLE_USERS.md`, `ROLE_CUSTOMERS.md`, `ROLE_ENGINEERS.md`, `ROLE_ADMINISTRATORS.md` | Section 5 gives a short summary; the role files give the detailed guidance. |
| Project workflows | Agent cycle, audit and process, publication, and administrative continuity | `WORKFLOWS_AGENT_CYCLE.md`, `WORKFLOWS_AUDIT_PROCESS.md`, `WORKFLOWS_PUBLICATION.md`, `WORKFLOWS_ADMINISTRATIVE_CONTINUITY.md` | Use the workflow that matches the stage you are in. |
| Publication | Creating, tagging, verifying, authorizing, inventorying, and publishing a documentation artifact | `WORKFLOWS_PUBLICATION.md` with `AUDIT_PROCEDURE.md`, `CHRONOLOGICAL_INVENTORY.md`, and `REVIEW.md` | Publication is not approval; record the human authorization separately. |
| Administration | Configuration, monitoring, security, access management, authority model, and continuity | `ROLE_ADMINISTRATORS.md`, `GOVERNANCE.md`, `AUDIT_PROCEDURE.md`, and `WORKFLOWS_ADMINISTRATIVE_CONTINUITY.md` | Administrators should confirm authority scope for each decision. |
| JSON schemas | Schema files, purposes, and validation with the CERBERUS CLI | `JSON_SCHEMAS_STATUS.md` and the `schemas/` directory | The status document describes the schema set; use `schemas/` for the actual files. |
| Supporting governance and standards | Authority, audit sequence, documentation rules, relationship and perimeter audit, inventory and change history, review record, requirements orchestration, and the AI role definition | `GOVERNANCE.md`, `AUDIT_PROCEDURE.md`, `DOCUMENTATION_STANDARD.md`, `RELATIONSHIP_AUDIT.md`, `CHRONOLOGICAL_INVENTORY.md`, `REVIEW.md`, `PROJECT_REQUIREMENTS_ORCHESTRATION.md`, and `AI_AGENT_ROLE_DEFINITION.md` | These documents control how the other documents are produced and reviewed. |
| Axiom Hive workflow specification and gap register | The supplied draft, a formal Draft specification, a 44-gap register, and a separate governed-draft file | `AXIOM_HIVE_WORKFLOW_SOURCE.md`, `AXIOM_HIVE_WORKFLOW_SPECIFICATION.md`, `AXIOM_HIVE_GAP_REGISTER.md`, and `AXIOM_HIVE_SOFTWARE_WORKFLOW_SPECIFICATION.md` | The file names differ; reconcile them before treating the set as one artifact. |
| Research and evidence guidance | AI boundaries, supportive response principles, hypothesis management, information governance, and the verification loop | `docs/ai-assistant-boundaries.md`, `docs/supportive-response-principles.md`, `docs/hypothesis-management.md`, `docs/information-governance.md`, and `docs/verification-accountability-loop.md` | These documents support evidence discipline; they do not replace source checking. |

## 4. Recommended Reading Paths

| Audience or goal | Start with | Then | Purpose |
| --- | --- | --- | --- |
| New user or customer | `README.md` and this guide | `ROLE_USERS.md` or `ROLE_CUSTOMERS.md`, then the relevant workflow document | Learn the landscape and what to do next. |
| Engineer | `README.md` and this guide | `SYSTEM_ARCHITECTURE.md` or `ARCHITECTURE.md`, then `SETUP.md` and `CODE_EXAMPLES.md` | Understand the system, get set up, and see examples. |
| Engineer extending or maintaining | `ROLE_ENGINEERS.md` | `DOCUMENTATION_STANDARD.md`, `AUDIT_PROCEDURE.md`, `RELATIONSHIP_AUDIT.md`, and `CHRONOLOGICAL_INVENTORY.md` | Follow extension, audit, and maintenance rules. |
| Administrator | This guide and `ROLE_ADMINISTRATORS.md` | `GOVERNANCE.md`, `AUDIT_PROCEDURE.md`, `REVIEW.md`, and `WORKFLOWS_ADMINISTRATIVE_CONTINUITY.md` | Review authority, audit, authorization, and continuity. |
| Claim researcher or evaluator | This guide and `docs/ai-assistant-boundaries.md` | `docs/supportive-response-principles.md`, `docs/hypothesis-management.md`, `docs/information-governance.md`, and `docs/verification-accountability-loop.md` | Apply source, evidence, and verification standards. |
| Any participant tracking a discussion | This guide and `docs/conversation-record.md` | The relevant project documents and the gap register | Keep topics, requests, outcomes, and open steps in order. |

## 5. Role-Based Guidance

The role files are the detailed guidance. This section summarizes the expected actions and authority boundaries.

### 5.1 Users

- **What this role is:** People who use the documentation and workflow outputs.
- **Where to start:** This guide, `ROLE_USERS.md`, and the workflow document for the task.
- **What to do:** Follow the documented steps. Preserve original wording and order when a request matters. Ask focused questions when information is missing. Use the conversation-record template to track requests, new information, outcomes, references, continuations, consolidated points, and open next steps.
- **When information is missing:** Label it **Pending**, **Unresolved**, or **Not Supplied** as appropriate. Do not guess. Record the gap and ask a focused question.
- **Authority:** Consequential decisions require human authorization. The AI assistant provides advice only.

### 5.2 Customers

- **What this role is:** Recipients of project deliverables who need an overview, support, and a change-request process.
- **Where to start:** This guide, `ROLE_CUSTOMERS.md`, and the relevant deliverable or governance document.
- **What to do:** Identify the specific section and proposed amendment. Include the reason and any expected effect. Submit the change for administrator review and approval. The four-pillar audit must pass before implementation.
- **When information is missing:** Mark it **Pending**, **Unresolved**, or **Not Supplied**. Do not treat a Draft document as approved.
- **Authority:** Administrator review and approval remain with the designated human authority. The AI assistant provides advice only.

### 5.3 Engineers

- **What this role is:** Builders who follow instructions, extend the system, test changes, and maintain the repository.
- **Where to start:** This guide, `ROLE_ENGINEERS.md`, `SYSTEM_ARCHITECTURE.md` or `ARCHITECTURE.md`, `SETUP.md`, and `CODE_EXAMPLES.md`.
- **What to do:** Read the architecture and module responsibilities. Follow `DOCUMENTATION_STANDARD.md`. Run the pre-implementation audit in `AUDIT_PROCEDURE.md`. Trace interfaces, state transitions, coupling, data boundaries, and failure surfaces in `RELATIONSHIP_AUDIT.md`. Update the chronological inventory, tag map, and change history when components or tags change.
- **Testing:** The repository includes an automated `unittest` suite under `tests/`. Run it from the repository root:

  ```powershell
  python -m unittest discover -s tests -p "test_*.py" -v
  ```

  See `SETUP.md` for prerequisites and additional verification commands. A passing local run is not proof of production readiness and does not replace human approval.
- **Extension points:** New documentation artifacts must comply with `DOCUMENTATION_STANDARD.md`. New A-F tags need justification and documentation. External repository integrations must remain read-only. Changes follow the pre-implementation audit.
- **Maintenance:** Update the chronological inventory when new components are added. Update the tag map when new tags are introduced. Record change history with date, component, description, authorizing authority, and audit result. Re-check links and external facts periodically.
- **Authority:** Human authorization is required before consequential release. The AI assistant provides advice only.

### 5.4 Administrators

- **What this role is:** Configuration, monitoring, security, access management, authority model, and approval oversight.
- **Where to start:** This guide, `ROLE_ADMINISTRATORS.md`, `GOVERNANCE.md`, `AUDIT_PROCEDURE.md`, `REVIEW.md`, and `WORKFLOWS_ADMINISTRATIVE_CONTINUITY.md`.
- **What to do:** Approve or reject proposed changes based on four-pillar audit results. Define and maintain the authority model without contradictions. Ensure every pipeline step has a measurable test. Verify A-F tags are assigned by consistent, reviewed rules. Preserve evidence traceability. Enforce human authorization before consequential release. Confirm role labels do not grant permissions or credentials. Review missing specifications for supportive, actionable feedback. Monitor inventory, audit results, and repository links.
- **Authority:** Per the administrator's direction, Nicholas M. Grossi retains human design and approval authority. Existing records also identify Caden McCullen as co-command authority; confirm how that role applies to each specific decision. The AI assistant provides advice and support; it does not make independent decisions or claim command authority.
- **Completion criteria:** Administrator review is complete only when original inputs are retained and distinguishable; users, tasks, qualifications, and benchmarks are elicited or marked unresolved; ambiguities and assumptions are visible; requirements are traceable or labeled as proposals; decisions include rationale, alternatives, and risks; the administrator has reviewed the records; approval authority is established or recorded as unresolved; and the code-generation gate is defined or recorded as unresolved.
- **Approval status:** No approval is recorded for this guide.

## 6. Missing Information: Pending, Unresolved, and Not Supplied

Use the label that matches the situation. A label is not approval, and a label is not a substitute for a missing fact.

| Label | Meaning | What to do |
| --- | --- | --- |
| Pending | Waiting for a specific input, action, or owner. | Record what is needed, who owns it, and the next step. Do not treat it as settled. |
| Unresolved | Unclear, contested, or requiring a decision. | Ask a focused question or record the decision needed. Keep the uncertainty visible. |
| Not Supplied | The source does not contain the information. | Do not invent it. Record it as a gap and obtain the missing information or mark it out of scope. |

### 6.1 Major missing project inputs

| Input | Why it matters | Current status | Where to resolve |
| --- | --- | --- | --- |
| Project information | Scope, name, users, and goals shape every other requirement. | Not supplied / unresolved | Administrator and project decision-maker. |
| Tasks | The work to be performed determines acceptance and review needs. | Partially described by examples; full scope not supplied | Administrator and project decision-maker. |
| Qualifications | Qualifications affect roles, responsibilities, and eligibility. | Not supplied / unresolved | Administrator and project decision-maker. |
| Benchmarks | Benchmarks define measures, thresholds, and comparison conditions. | Not supplied / unresolved | Project decision-maker with evaluation input. |
| Required documents | Required documents define deliverables, setup, and review needs. | Some pages are named; contents and URLs are not supplied | Administrator and document owners. |
| Approval steps | Approval steps define who approves what, when, and how. | Review points are described; project-specific roles, reviewers, release criteria, rollback, and code-generation gate are not supplied | Administrator and human decision-maker. |
| Code-generation gates | A code-generation gate defines when code generation may begin and who must approve it. | Not supplied / unresolved | Administrator and human decision-maker. |
| Constraints | Constraints define boundaries, permissions, and non-negotiable limits. | Some governance constraints are described; project-specific constraints are not supplied | Administrator and project decision-maker. |
| Evaluation methods and benchmark definitions | These determine how configuration changes are compared and judged. | Not supplied / unresolved | Project decision-maker with evaluation input. |
| Open Factory Spec schema and version | These determine how factory workflows are written and checked. | Not supplied / unresolved | Project decision-maker with vendor or specification input. |

The Axiom Hive gap register contains 44 gaps with source links and closure criteria. `PROJECT_REQUIREMENTS_ORCHESTRATION.md` contains an ambiguity register. Use those records for detailed tracking. Do not rely on unresolved items as requirements.

Before relying on a missing input, resolve it or explicitly record it as out of scope or an accepted risk with a human approval record. No approval is recorded for this guide.

## 7. Authority and Role Boundaries

- Per the administrator's direction, Nicholas M. Grossi retains human design and approval authority.
- Existing records also identify Caden McCullen as co-command authority; confirm how that role applies to each specific decision.
- The AI assistant provides advice and support. It does not make independent decisions, claim command authority, or replace the human decision-maker.
- The task labels Planner, Worker, and Reviewer describe activity. They are not identities, permissions, or authorization levels.
- No approval is recorded for this guide or the new conversation-record template.
- Human approval is required before consequential release or code generation when a gate applies.

## 8. Research, Sources, and Claim Evaluation

For research requests, use this process:

1. Clarify the request, scope, audience, and expected output.
2. Begin with appropriate web research. Expand queries methodically rather than running a single narrow search.
3. Check sources for credibility and technical accuracy. Consider the author or organization, date, scope, methodology, evidence, and possible conflicts.
4. Review available code and content when a claim depends on the repository or a product.
5. Cross-check information across repositories and sources where possible.
6. Index information with source details: source, link, date, relevant passage or result, applicability, limitations, verification status, and practical implication.
7. Separate source material from evidence, interpretation, assumption, and recommendation. Label unverified or unsupported items clearly.
8. Include website links and source details when research is requested. Keep technical discussion focused and avoid personal information.

### 8.1 Source record fields

| Field | Purpose |
| --- | --- |
| Source | Author, organization, document title, or record identifier. |
| Link or location | URL, file path, or stable reference. |
| Date or version | When the source was published or updated. |
| Claim | The specific statement being supported or challenged. |
| Support | The relevant passage, result, or evidence. |
| Limitations | Scope, date, methodology, or applicability limits. |
| Verification status | Confirmed, proposed, assumed, disputed, or unresolved. |
| Practical implication | Why the source matters for the task. |

### 8.2 Claim evaluation rules

- Review available code and content when assessing claims.
- Distinguish source material from evidence and interpretation.
- Do not present unsupported statements as facts.
- Do not treat emotions as proof of a claim.
- Do not misrepresent established perspectives or histories.
- Keep personal information out of technical discussion unless it is necessary and appropriate.
- Record open next steps rather than hiding uncertainty.

This guide does not perform research and does not claim that any external source was checked. It provides the method for doing so.

## 9. Structured Conversation Record

A structured conversation record tracks topics in order. It helps a team preserve requests, new information, outcomes, references, continuations, consolidated points, and open next steps without losing the original wording or chronology.

The template is `docs/conversation-record.md`. It includes:

- A record identifier, date, roles or participants (without personal information), scope, and status.
- Ordered entries with a sequence number and entry type.
- Fields for the request or topic in original wording, new information, outcomes or decisions, references or links, related continuations, consolidated points, and open next steps.
- Status labels such as draft, open, in progress, answered, deferred, closed, or pending approval.
- Authority and approval notes, including pending status when no decision is recorded.
- A privacy note to avoid unnecessary personal information.

**Rules:**

- Preserve the original wording and order of supplied statements.
- Use explicit sequence numbers so the chronology is not changed by sorting or editing.
- Use append-only corrections; do not erase prior entries.
- Link consolidated points back to the source entries they summarize.
- Keep source material separate from interpretation.
- Label missing information as pending, unresolved, or not supplied.
- Do not include sensitive personal information; use roles or topic identifiers instead.
- Record who approved a decision, how, and when when a decision is made. If no decision is made, record that status.

A machine-readable JSON schema for the conversation record is not added in this pass. If machine validation is required, it can be a separate task with its own schema and tests.

## 10. Describing the AI Assistant

The AI assistant is software. It produces outputs through computation. Describe it in technical terms:

- Prefer “the system processes,” “the system generates,” “the system checks,” or “the assistant produces” when describing behavior.
- Avoid attributing human-like mental states, such as thinking, wanting, deciding in a human sense, or feeling.
- Avoid attributing physical actions to the AI, such as physically reading, writing, or operating a device, unless the description is literally about a software interface or tool integration.
- When a rule or policy produces an outcome, say “the system applied the approved rule” rather than “the AI decided.”
- The AI assistant has advisory and support authority only. It does not have command authority or independent decision authority.

This section is a documentation convention. It is not a claim about the internal mechanisms of any particular product.

## 11. Feedback, Ethics, and Evaluation

- Offer respectful, constructive feedback. Recognize perspectives and feelings without treating emotions as proof.
- Favor practical correction and future outcomes over escalation or retaliation.
- Evaluate actions using observable outcomes and ethical effects, not stated intentions alone.
- Do not misrepresent established perspectives or histories.
- Use technology to protect vulnerable people and support collective well-being.
- Reject uses intended to humiliate, manipulate, or harm.

These are values and use boundaries. They are not a claim that any specific system has been evaluated or certified.

A short feedback checklist:

- [ ] Acknowledge the other person's perspective or feeling without treating it as proof.
- [ ] Focus on the specific issue and a practical next step.
- [ ] Separate observable outcomes from stated intentions.
- [ ] Avoid escalation, retaliation, or humiliation.
- [ ] Record uncertainty and seek clarification when needed.

## 12. Narrative Elements (Not Technical Requirements)

The supplied text uses Pharaoh, Sphinx, Ra, and Ma’at imagery to express guardianship, loyalty, protection, and order. It requests a recurring closing phrase.

These are requested narrative elements, not technical project requirements. The specific recurring closing phrase was not supplied. Do not invent a closing phrase in technical documentation or turn these images into functional requirements, acceptance criteria, or factual claims. If narrative content is used elsewhere, keep it clearly separate from technical requirements.

## 13. Design Principles

- Maintain requirements through development.
- Support growth with a stable foundation.
- Keep workflows focused on productive outcomes.

These are design principles. They are not measurable targets or proven results.

## 14. Documentation Standards Used in This Guide

- Use clear, direct, beginner-friendly language. Explain technical terms when needed.
- Preserve supplied requirements and their original order.
- Keep source material separate from interpretations, assumptions, and recommendations.
- Label missing information as pending, unresolved, or not supplied.
- Avoid unsupported claims and personal information.
- Include website links and source details when research is requested.
- Keep technical discussion focused on the topic.
- Use human review for consequential decisions. The AI assistant provides advice only.

## 15. Review and Approval

This guide is a Draft. No approval is recorded.

Per the administrator's direction, Nicholas M. Grossi retains human design and approval authority. The AI assistant provides advice and support; it does not make independent decisions or claim command authority.

To request a change:

1. Identify the section and the proposed amendment.
2. Explain the reason and any expected effect.
3. Submit it for administrator review.
4. Record the decision, approver, method, and date when a decision is made.

Recommended next steps:

- Review this guide and `docs/conversation-record.md`.
- Confirm the targeted corrections to the role, glossary, schema-status, and index documents.
- Resolve or explicitly record the missing project inputs in Section 6.1.
- Decide whether a machine-readable conversation-record schema is needed.
- Reconcile the similarly named Axiom Hive specification files before treating them as one artifact set.
- Record an approve, revise, or defer decision for this guide.

### 15.1 Change log

| Version | Date | Status | Change | Approver |
| --- | --- | --- | --- | --- |
| 1.0 | December 22, 2026 | Draft | Initial beginner-friendly documentation guide and conversation-record reference. | Pending |

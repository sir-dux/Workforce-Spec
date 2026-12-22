# Beginner Documentation – Repository Layout

## Workforce Spec – Axiom Hive Governance and Agent Workflow

**Version:** 1.0  
**Status:** Draft – Under Construction  

### 1. Root Directory Files

| File | Description | Status |
|------|-------------|--------|
| `AGENTS.md` | Agent guidelines, role hierarchy, safety, and process requirements | Supplied |
| `README.md` | Repository overview, version, status, and core document references | Supplied |
| `AXIOM_HIVE_WORKFLOW_SOURCE.md` | Source archive preserving the supplied Axiom Hive workflow draft; not an approved specification | Source archive |
| `AXIOM_HIVE_WORKFLOW_SPECIFICATION.md` | Draft formal specification, definitions, components, workflows, requirements, traceability, and change control | Draft |
| `AXIOM_HIVE_GAP_REGISTER.md` | Draft gap register with source links, closure criteria, owner placeholders, and approval status | Draft |
| `BEGINNER_DOCUMENTATION_GUIDE.md` | Beginner-friendly map of repository documentation, reading paths, roles, missing-information labels, research/evidence guidance, and design principles | Draft |
| `SPEC_REPORT.md` | Complete consolidated design specification report | Supplied |
| `GOVERNANCE.md` | Governance model, authority structure, and four-pillar audit | Supplied |
| `ARCHITECTURE.md` | System role, execution model, module responsibilities, and state transitions | Supplied |
| `AI_ROLE_CONFIGURATION_PLAN.md` | AI role configuration plan and constraints | Supplied |
| `AI_AGENT_ROLE_DEFINITION.md` | Agent role definition, authority, pre-execution, and rollback requirements | Supplied |
| `ARCHITECTURE_GOVERNANCE.md` | Architecture governance, commander leadership, and alignment review | Supplied |
| `.kilo/` | Kilo-specific agent configuration directory | Supplied |
| `.agents/skills/cerberus/` | Antigravity workspace skill (`SKILL.md`, helper script, checklist reference, sample session) | Supplied |
| `cerberus/` | Python 3.11+ standard-library CERBERUS package (models, provenance, hypotheses, verifier, pipeline, gate, schema validator, CLI) | Supplied |
| `schemas/` | Draft 2020-12 JSON Schemas for provenance, hypotheses, requirements, decisions, statement/question/review-package records, pipeline inputs, and release gates | Supplied |
| `tests/` | Automated `unittest` suite verifying CERBERUS modules, JSON Schemas, and CLI | Supplied |
| `PROJECT_REQUIREMENTS_ORCHESTRATION.md` | Draft requirements-collection and pre-code-generation review process | Supplied |
| `AXIOM_HIVE_SOFTWARE_WORKFLOW_SPECIFICATION.md` | Draft Axiom Hive software workflow/product spec (desktop terminal, Agent, Automation Platform, Factories/Open Factory Spec); supplied body preserved verbatim | Supplied (draft) |
| `AUDIT_PROCEDURE.md` | Pre-implementation and post-execution audit procedure | Supplied |
| `DOCUMENTATION_STANDARD.md` | Documentation output standard, terminology, and prohibited content rules | Supplied |
| `RELATIONSHIP_AUDIT.md` | Module interfaces, perimeter verification, and failure surfaces | Supplied |
| `CHRONOLOGICAL_INVENTORY.md` | Component inventory, tag-mapped components, and change history | Supplied |
| `REVIEW.md` | Review record and findings | Supplied |
| `CODE_EXAMPLES.md` | Conceptual and runnable Python/CLI code examples | Supplied |
| `CONFIGURATION.md` | Configuration philosophy, A-F taxonomy, and five-step pipeline | Supplied |
| `DEPENDENCIES.md` | Repository dependencies and pending items | Supplied |
| `GLOSSARY.md` | Terminology glossary and pending entries | Supplied |
| `ROLE_ADMINISTRATORS.md` | Administrator role instructions and authority model | Supplied |
| `ROLE_CUSTOMERS.md` | Customer role instructions | Supplied |
| `ROLE_ENGINEERS.md` | Engineer role instructions | Supplied |
| `ROLE_USERS.md` | User role instructions | Supplied |
| `SETUP.md` | Setup instructions, test commands, and environment notes | Supplied |
| `WORKFLOWS_ADMINISTRATIVE_CONTINUITY.md` | Administrative continuity workflow | Supplied |
| `WORKFLOWS_AGENT_CYCLE.md` | Agent cycle workflow | Supplied |
| `WORKFLOWS_AUDIT_PROCESS.md` | Audit process workflow | Supplied |
| `WORKFLOWS_PUBLICATION.md` | Publication workflow | Supplied |
| `JSON_SCHEMAS_BASE.md` | Base JSON schema definition | Supplied |
| `JSON_SCHEMAS_STATUS.md` | JSON schema status, schema index, and language guidelines | Supplied |
| `JSON_SCHEMAS_DECISIONS.md` | JSON schema decision records | Supplied |
| `JSON_SCHEMAS_RECORDS.md` | JSON schema records | Supplied |

### 2. docs/ Subdirectory Files

| File | Description | Status |
|------|-------------|--------|
| `README.md` | Axiom Hive governance documentation index and A-F summary | Supplied |
| `agent-cycle.md` | Planner/Worker/Reviewer task cycle and governance integration | Supplied |
| `five-step-implementation-sequence.md` | Five-step governance pipeline: Select, Apply, Configure, Structure, Generate | Supplied |
| `verification-accountability-loop.md` | Iterative verification loop across all five steps | Supplied |
| `role-authority-safeguards.md` | Non-authoritative role maintenance and human authority preservation | Supplied |
| `output-formatting-guidelines.md` | Output formatting, prohibited content, and preferred phrasing | Supplied |
| `quick-reference-for-agents.md` | At-all-steps self-check questions and preferred phrasing | Supplied |
| `hypothesis-management.md` | Structured hypothesis research and evidence differentiation | Supplied |
| `information-governance.md` | A-F taxonomy and governance controls | Supplied |
| `roles-permissions.md` | Role labels vs. system permissions | Supplied |
| `supportive-feedback.md` | Feedback pattern for missing specifications | Supplied |
| `spec-updates.md` | Specification update procedure | Supplied |
| `ai-assistant-boundaries.md` | AI assistant identity, evidence, child-safety, and human-authority boundaries | Supplied |
| `integration-points.md` | MM Model and A-F Governance interaction | Supplied |
| `supportive-response-principles.md` | Supportive, educational, and non-escalatory principles | Supplied |
| `cerberus-design.md` | CERBERUS design overview: advanced reasoning controls, information architecture, and human-governance design | Supplied |
| `conversation-record.md` | Structured conversation record template for topics, requests, outcomes, references, continuations, consolidated points, and open next steps | Draft |

### 3. Key Observations

- The repository pairs Axiom Hive governance documentation with an executable Python 3.11+ standard-library implementation under `cerberus/`, Draft 2020-12 JSON Schemas in `schemas/`, unit tests in `tests/`, and an Antigravity workspace skill in `.agents/skills/cerberus/`.
- Provenance, verification, pipeline, and release-gate checks run locally without third-party packages.
- The design references external repositories as read-only sources (`CadenMcCullenSoftware` and sub-repositories).

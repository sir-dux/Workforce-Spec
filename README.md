# Workforce Spec

**Version:** 1.0
**Status:** Draft
**Scope:** Axiom Hive governance, supportive agent workflow documentation, and CERBERUS reasoning implementation

Workforce Spec defines a supportive, evidence-grounded agent workflow combining a planner/worker/reviewer task cycle with the five-step Axiom Hive governance pipeline and the CERBERUS Python engine (`cerberus/`), JSON Schemas (`schemas/`), and workspace skill (`.agents/skills/cerberus/`).

The design is intended to:

- Preserve evidence and historical lineage.
- Separate source material from assumptions and interpretations.
- Keep task roles as labels rather than permissions.
- Apply supportive, non-authoritative output rules.
- Preserve human authorization for consequential decisions.
- Provide actionable feedback when specifications are missing.

## Start Here

- [Complete specification report](SPEC_REPORT.md) - consolidated system design, architecture, controls, audit process, and current status.
- [Current completeness review](REVIEW_COMPLETENESS.md) - repository-wide status, confirmed control gaps, validation results, and required administrator decisions.
- [Structured project documentation](PROJECT_DOCUMENTATION.json) - implementation-ready JSON covering layout, architecture, setup, examples, role guidance, and continuity.
- [Project implementation JSON Schema](PROJECT_IMPLEMENTATION_SCHEMA.json) - Draft-07 schema for project status, authority, requirements, and code-generation approval.
- [Governance workflow record JSON Schema](schemas/governance-workflow-record.schema.json) - validates the supplied workflow gates, statuses, tags, states, decisions, and structured errors without defining gate progression or unresolved approval fields.
- [Agent task cycle](docs/agent-cycle.md) - planner, worker, and reviewer workflow.
- [Five-step implementation sequence](docs/five-step-implementation-sequence.md) - Select, Apply, Configure, Structure, Generate.
- [Axiom Hive governance documentation index](docs/README.md) - detailed governance documents.
- [Governance specification](GOVERNANCE.md) - authority model, operational boundaries, and four-pillar audit.
- [Architecture specification](ARCHITECTURE.md) - system role, modules, state transitions, and failure surfaces.
- [AI agent role definition](AI_AGENT_ROLE_DEFINITION.md) - administrator authority, task handoffs, verification, and rollback requirements.
- [AI-assisted project requirements orchestration](PROJECT_REQUIREMENTS_ORCHESTRATION.md) - draft requirements-collection and pre-code-generation review process.
- [Axiom Hive software workflow specification](AXIOM_HIVE_SOFTWARE_WORKFLOW_SPECIFICATION.md) - supplied workflow and product description; unresolved details remain draft.
- [Axiom Hive workflow gap register](AXIOM_HIVE_GAP_REGISTER.md) - open questions, source links, and closure criteria.
- [Commercialization readiness](COMMERCIALIZATION_READINESS.md) - proposed pilot-first evaluation path and unresolved rights and business decisions.

## Design at a Glance

| Area | Definition |
| ------ | ------------ |
| Task roles | Planner, Worker, and Reviewer describe workflow activity only. |
| Processing pipeline | Select, Apply, Configure, Structure, Generate. |
| Information taxonomies | The a-d structuring tags and A-F governance categories are separate systems. Any relationship between them is unresolved until approved. |
| Evidence rule | Claims require verified input; assumptions and gaps remain explicit. |
| Authorization rule | Human sign-off is required for consequential release packages. |
| Data boundary | Documentation artifacts and local JSON records; no external service or credential store is defined. |
| Repository status | Governance specification with Python 3.11+ CERBERUS package, Draft 2020-12 JSON Schemas, workspace skill, and `unittest` suite. |

## Core Documents

| Document | Purpose |
| ---------- | --------- |
| [SPEC_REPORT.md](SPEC_REPORT.md) | Complete consolidated design report |
| [GOVERNANCE.md](GOVERNANCE.md) | Governance model and operational boundaries |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Architecture and execution model |
| [AUDIT_PROCEDURE.md](AUDIT_PROCEDURE.md) | Pre-implementation audit and authorization gates |
| [DOCUMENTATION_STANDARD.md](DOCUMENTATION_STANDARD.md) | Evidence, terminology, and output rules |
| [RELATIONSHIP_AUDIT.md](RELATIONSHIP_AUDIT.md) | Interface, perimeter, and failure-surface audit |
| [CHRONOLOGICAL_INVENTORY.md](CHRONOLOGICAL_INVENTORY.md) | Component inventory and change history |
| [AI_AGENT_ROLE_DEFINITION.md](AI_AGENT_ROLE_DEFINITION.md) | Administrator authority, task handoffs, verification, and rollback requirements |
| [PROJECT_REQUIREMENTS_ORCHESTRATION.md](PROJECT_REQUIREMENTS_ORCHESTRATION.md) | Draft requirements-collection and pre-code-generation review process |
| [COMMERCIALIZATION_READINESS.md](COMMERCIALIZATION_READINESS.md) | Proposed pilot-first commercialization planning; not an approved license or legal agreement |
| [REVIEW.md](REVIEW.md) | Existing review record |

## Governance Details

The detailed governance set is indexed in [docs/README.md](docs/README.md). Key documents include:

- [Verification and accountability loop](docs/verification-accountability-loop.md)
- [Role and authority safeguards](docs/role-authority-safeguards.md)
- [Output formatting guidelines](docs/output-formatting-guidelines.md)
- [Hypothesis management](docs/hypothesis-management.md)
- [Information governance](docs/information-governance.md)
- [Quick reference for agents](docs/quick-reference-for-agents.md)
- [Integration points](docs/integration-points.md)
- [Supportive response principles](docs/supportive-response-principles.md)
- [AI assistant boundaries](docs/ai-assistant-boundaries.md)
- [CERBERUS design overview](docs/cerberus-design.md)

## Current Status

This repository includes the Axiom Hive governance specification alongside the Python 3.11+ standard-library **CERBERUS** package (`cerberus/`), Draft 2020-12 JSON Schemas (`schemas/`), Antigravity workspace skill (`.agents/skills/cerberus/`), and automated `unittest` suite (`tests/`).

The complete report identifies authority-model alignment questions and acceptance criteria. Review [SPEC_REPORT.md](SPEC_REPORT.md) and [docs/cerberus-design.md](docs/cerberus-design.md) before using the design or engine for consequential release decisions.

## Run CERBERUS Locally

```powershell
python -m unittest discover -s tests -p "test_*.py" -v
python -m cerberus pipeline --input .agents/skills/cerberus/examples/sample-session.json
python -m cerberus validate-record --schema schemas/af-pipeline-record.schema.json --input .agents/skills/cerberus/examples/sample-session.json
python -m cerberus validate-record --schema schemas/governance-workflow-record.schema.json --input path/to/governance-record.json
```

The package uses the Python 3.11+ standard library. A passing local test run verifies the implementation behavior in this repository; it does not replace the required human review for a consequential release.

The governance workflow schema checks one gate record's supplied fields and allowed values. It does not define gate order or transitions. The expanded lifecycle label and approval-record fields remain unresolved.

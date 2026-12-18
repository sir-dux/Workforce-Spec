# Workforce Spec

**Version:** 1.0
**Status:** Draft
**Scope:** Axiom Hive governance and supportive agent workflow documentation

Workforce Spec defines a documentation-only design for a supportive, evidence-grounded agent workflow. It combines a planner/worker/reviewer task cycle with a five-step Axiom Hive governance pipeline.

The design is intended to:

- Preserve evidence and historical lineage.
- Separate source material from assumptions and interpretations.
- Keep task roles as labels rather than permissions.
- Apply supportive, non-authoritative output rules.
- Preserve human authorization for consequential decisions.
- Provide actionable feedback when specifications are missing.

## Start Here

- [Complete specification report](SPEC_REPORT.md) - consolidated system design, architecture, controls, audit process, and current status.
- [Structured project documentation](PROJECT_DOCUMENTATION.json) - implementation-ready JSON covering layout, architecture, setup, examples, role guidance, and continuity.
- [Project implementation JSON Schema](PROJECT_IMPLEMENTATION_SCHEMA.json) - Draft-07 schema for project status, authority, requirements, and code-generation approval.
- [Agent task cycle](docs/agent-cycle.md) - planner, worker, and reviewer workflow.
- [Five-step implementation sequence](docs/five-step-implementation-sequence.md) - Select, Apply, Configure, Structure, Generate.
- [Axiom Hive governance documentation index](docs/README.md) - detailed governance documents.
- [Governance specification](GOVERNANCE.md) - authority model, operational boundaries, and four-pillar audit.
- [Architecture specification](ARCHITECTURE.md) - system role, modules, state transitions, and failure surfaces.
- [AI agent role definition](AI_AGENT_ROLE_DEFINITION.md) - administrator authority, task handoffs, verification, and rollback requirements.
- [AI-assisted project requirements orchestration](PROJECT_REQUIREMENTS_ORCHESTRATION.md) - draft requirements-collection and pre-code-generation review process.
- [Commercialization readiness](COMMERCIALIZATION_READINESS.md) - proposed pilot-first evaluation path and unresolved rights and business decisions.

## Design at a Glance

| Area | Definition |
| ------ | ------------ |
| Task roles | Planner, Worker, and Reviewer describe workflow activity only. |
| Processing pipeline | Select, Apply, Configure, Structure, Generate. |
| Information taxonomies | The a-d structuring tags and A-F governance categories are separate systems. Any relationship between them is unresolved until approved. |
| Evidence rule | Claims require verified input; assumptions and gaps remain explicit. |
| Authorization rule | Human sign-off is required for consequential release packages. |
| Data boundary | Documentation artifacts only; no runtime state is defined. |
| Repository status | Documentation specification; no executable implementation or test suite. |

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

## Current Status

This repository is a draft specification. It contains no application code, runtime service, executable test suite, or machine-readable implementation of the governance pipeline.

The complete report identifies unresolved authority-model tensions and future acceptance criteria. Review [SPEC_REPORT.md](SPEC_REPORT.md) before using the design as an implementation baseline.

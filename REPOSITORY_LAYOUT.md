# Beginner Documentation – Repository Layout

## Workforce Spec – Axiom Hive Governance and Agent Workflow

**Version:** 1.0  
**Status:** Draft – Under Construction  

### 1. Root Directory Files

| File | Description | Status |
|------|-------------|--------|
| `AGENTS.md` | Agent guidelines, role hierarchy, safety, and process requirements | Supplied |
| `README.md` | Repository overview, version, status, and core document references | Supplied |
| `SPEC_REPORT.md` | Complete consolidated design specification report | Supplied |
| `GOVERNANCE.md` | Governance model, authority structure, and four-pillar audit | Supplied |
| `ARCHITECTURE.md` | System role, execution model, module responsibilities, and state transitions | Supplied |
| `AI_ROLE_CONFIGURATION_PLAN.md` | AI role configuration plan and constraints | Supplied |
| `AI_AGENT_ROLE_DEFINITION.md` | *Not found in root* | **Pending** |
| `PROJECT_REQUIREMENTS_ORCHESTRATION.md` | Draft requirements-collection and pre-code-generation review process | Supplied |
| `AUDIT_PROCEDURE.md` | Pre-implementation and post-execution audit procedure | Supplied |
| `DOCUMENTATION_STANDARD.md` | Documentation output standard, terminology, and prohibited content rules | Supplied |
| `RELATIONSHIP_AUDIT.md` | Module interfaces, perimeter verification, and failure surfaces | Supplied |
| `CHRONOLOGICAL_INVENTORY.md` | Component inventory, tag-mapped components, and change history | Supplied |
| `ARCHITECTURE_GOVERNANCE.md` | *Not found in root* | **Pending** |
| `REVIEW.md` | Review record and findings | Supplied |
| `.kilo/` | *Kilo-specific agent configuration* | **Not Supplied** – location and contents not confirmed in root |

### 2. docs/ Subdirectory Files

| File | Description | Status |
|------|-------------|--------|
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

### 3. Key Observations

- The repository is **documentation-only**: No executable code, runtime service, or automated test suite exists.
- All state is maintained in Markdown artifacts; no runtime persistence is defined.
- The design references external repositories as read-only sources (CadenMcCullenSoftware and sub-repositories).
- The `.kilo/` directory existence and contents are **not supplied** in the current repository structure.

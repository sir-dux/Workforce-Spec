# Beginner Documentation – Dependencies

## Workforce Spec – Axiom Hive Governance and Agent Workflow

**Version:** 1.0  
**Status:** Draft – Under Construction  

### 1. External Repository Dependencies

The specification references the following external repositories as read-only sources:

| Repository | URL | Tag(s) | Access Status | Integration Notes |
| ----- | --- | ----- | ----------- | ----------------- |
| **CadenMcCullenSoftware** | [CadenMcCullenSoftware](https://github.com/CadenMcCullenSoftware) | org-scope | Accessible | Organizational scope; 10 repositories visible |
| **Agent-Logic-AxiomHive** | [Agent-Logic-AxiomHive](https://github.com/CadenMcCullenSoftware/Agent-Logic-AxiomHive) | agent-coordination, workspace, pre-output-audit | Accessible | Provides workspace organization, project state, agent coordination records, operations log, pre-output audit mechanism; Python/HTML/CSS; MIT license |
| **project-cerberus** | [project-cerberus](https://github.com/CadenMcCullenSoftware/project-cerberus) | research-framework, methodology, templates | Accessible | Provides actionable research framework, source-backed findings, canonical methodology, research templates, minimal_service, local research service; Python; no license selected |
| **Delta-Swarm** | [Delta-Swarm](https://github.com/CadenMcCullenSoftware/Delta-Swarm) | distributed-swarm, multi-agent, pre-action-gate | Accessible | Provides distributed swarm behavior, coordinated agent systems, pre-action approval gate, evidence record, governance docs; Python, MIT license |
| **TM-HUNTER** | [TM-HUNTER](https://github.com/CadenMcCullenSoftware/TM-HUNTER) | rat-analysis, incident-containment | Accessible (verified 2026-12-14) | Provides RAT analysis, incident containment, and removal documentation; contents not integrated |
| **ethical-ai-research-framework** | [ethical-ai-research-framework](https://github.com/CadenMcCullenSoftware/ethical-ai-research-framework) | ethical-framework, evidence-grounded | Accessible (verified 2026-12-14) | Provides auditable, evidence-grounded AI-assisted research framework with examples and reusable templates; contents not integrated |

**Dependency Status**: All referenced repositories are treated as **read-only sources**. Inaccessible repositories are excluded from technical claims; no assumptions are made about their contents.

### 2. Internal Dependencies

| Dependency | Description | Status |
| ----- | -------- | ------ |
| `GOVERNANCE.md` and `ARCHITECTURE.md` | Interdependent: Governance defines authority structure; Architecture defines system role and module boundaries | Supplied |
| `AUDIT_PROCEDURE.md` | Depends on `GOVERNANCE.md` for the four-pillar audit criteria | Supplied |
| `DOCUMENTATION_STANDARD.md` | Applies to all documentation artifacts across the repository | Supplied |
| `CHRONOLOGICAL_INVENTORY.md` | References change history across all components | Supplied |

### 3. Pending Dependencies

- **.kilo/agent/kilocode.md**: Kilo-specific role and process requirements. **Supplied** – confirmed in root repository.
- External repository integration details: Specific integration points, version compatibility, and connection protocols are **Pending** – not documented in the current repository.
- Machine-readable A-F taxonomy implementation: **Not Supplied** – no machine-readable schema implements the A-F taxonomy (noted in SPEC_REPORT.md s.363)
- Runtime implementation dependencies: **Not Supplied** – this is a documentation specification only

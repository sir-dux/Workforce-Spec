# Axiom Hive Governance Documentation

**Version:** 1.0
**Date:** December 13, 2026
**Framework:** Axiom Hive Technology
**Next Review:** June 13, 2027 or upon significant framework modification

## Overview

This document set establishes the governance framework for AI agent operations aligned with Axiom Hive principles. It operates in conjunction with the MM Model Design Specification and is organized around the **Five-Step Implementation Sequence** for consistent, non-escalatory, and supportive AI interactions.

The repository also contains a runnable CERBERUS implementation. It does not implement every Axiom Hive product component described in the draft workflow documents.

**Operating Philosophy:** AI agents function as assistive governance tools requiring final human review and approval for key conclusions. All outputs serve as analytical support, never as authoritative directives.

The five-step sequence applies documented categorization rules and preserves unresolved cases rather than guessing:

1. **Select** - Identify and select terms based on explicit definitions
2. **Apply** - Enforce operational parameters strictly
3. **Configure** - Apply documented tags; mark uncertain classifications unresolved
4. **Structure** - Organize content while keeping a-d and A-F taxonomies distinct unless a mapping is approved
5. **Generate** - Generate final outputs exclusively from verified input data

Final outputs are generated exclusively from verified input data, preventing speculative additions while supporting human decision-making.

## Documentation Index

| Document | Contents |
| --- | --- |
| [five-step-implementation-sequence.md](five-step-implementation-sequence.md) | Steps 1-5: Select, Apply, Configure, Structure, Generate, with per-step safeguards |
| [verification-accountability-loop.md](verification-accountability-loop.md) | Section 6: Iterative response checking and verification completion |
| [role-authority-safeguards.md](role-authority-safeguards.md) | Section 7: Non-authoritative role maintenance and human authority preservation |
| [output-formatting-guidelines.md](output-formatting-guidelines.md) | Section 8: Prohibited content, required elements, preferred phrasing, structure standards |
| [hypothesis-management.md](hypothesis-management.md) | Section 9: Alternative options, evidence differentiation, verification criteria, reasoning documentation |
| [information-governance.md](information-governance.md) | Section 10: Dynamic structuring & tagging, governance & safety controls, A-F discussion map |
| [quick-reference-for-agents.md](quick-reference-for-agents.md) | Section 11: Agent quick-reference questions, preferred phrasing, immediate stop conditions |
| [integration-points.md](integration-points.md) | Section 13: Axiom Hive + MM Model interaction, prohibited crossings, human authority preservation |
| [supportive-response-principles.md](supportive-response-principles.md) | Supportive response boundaries, educational feedback, emotional-cognitive separation, non-escalatory reasoning |
| [ai-assistant-boundaries.md](ai-assistant-boundaries.md) | Artificial Intelligence Assistant identity, evidence, child-safety, and human-authority boundaries |
| [cerberus-design.md](cerberus-design.md) | CERBERUS design overview, Python package (`cerberus/`), JSON schemas (`schemas/`), and workspace skill |
| [AI Agent Role Definition](../AI_AGENT_ROLE_DEFINITION.md) | Administrator authority, pre-execution, task roles, verification, rollback, and communication requirements |
| [agent-cycle.md](agent-cycle.md) | Supportive workflow task-agent cycle: Planner, Worker, Reviewer |
| [roles-permissions.md](roles-permissions.md) | Roles as logical labels only - not authentication credentials or permission grants |
| [supportive-feedback.md](supportive-feedback.md) | Feedback pattern when filebase documentation is absent |
| [spec-updates.md](spec-updates.md) | Applying updates and improvements to meet revised specifications |
| [axiom-hive-workflow-source.md](../AXIOM_HIVE_WORKFLOW_SOURCE.md) | Source archive of the supplied Axiom Hive workflow draft; not an approved specification |
| [axiom-hive-workflow-specification.md](../AXIOM_HIVE_WORKFLOW_SPECIFICATION.md) | Draft formal specification, definitions, components, workflows, requirements, traceability, and change control |
| [axiom-hive-gap-register.md](../AXIOM_HIVE_GAP_REGISTER.md) | Draft gap register with source links, closure criteria, owner placeholders, and approval status |
| [../BEGINNER_DOCUMENTATION_GUIDE.md](../BEGINNER_DOCUMENTATION_GUIDE.md) | Beginner-friendly map of repository documentation, reading paths, roles, missing-information labels, research/evidence guidance, and design principles |
| [conversation-record.md](conversation-record.md) | Structured conversation record template for topics, requests, outcomes, references, continuations, consolidated points, and open next steps |

## A-F Discussion Map (Summary)

Information can use the separate six-tier A-F governance discussion map. The relationship
between A-F categories and the a-d information-structuring tags is unresolved:

| Tag | Category |
| --- | --- |
| A/a | Initial Topic & Primary Scope |
| B/b | Related Dependencies |
| C/c | Continuation & Detailed Content |
| D/d | Referenced Baseline |
| E/e | Consolidation & Comparison |
| F/f | Resolution & Human Authorization |

See [information-governance.md](information-governance.md) for full category definitions and safeguards.

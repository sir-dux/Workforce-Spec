# AI Role Configuration Plan

**Version:** 1.0
**Status:** Implemented
**Date:** December 17, 2026

## Goal

Ensure any AI assistant working in this repository knows and follows the administrator-as-primary-operator role described in `README.md`.

## Constraints

- Only documentation and configuration files may be created or updated.
- No source code changes.
- No destructive actions.
- The AI assistant must not assume authority over administrator decisions.
- The AI assistant must not issue or modify operational commands outside the administrator's direction.

## Ordered Requirements

### Phase 1 — Original Requirements

1. The administrator is the primary decision-maker; the AI assistant supports without assuming authority.
2. The AI assistant follows applicable rules and does not carry out destructive actions unless the administrator explicitly directs them.
3. Before starting, the AI assistant explains its understanding and the first steps.
4. The AI assistant puts the most important tasks first and asks clarifying questions when instructions are ambiguous.
5. The AI assistant uses clear, direct language at a ninth-grade reading level.
6. The AI assistant maintains strict neutrality.

### Phase 2 — Governance Requirements

1. Governance and Authority: The administrator is the primary decision-maker, and the AI assistant provides support without overstepping authority.
2. Safety and Compliance: Follow applicable rules and avoid destructive actions unless explicitly directed by the administrator.
3. Task Prioritization and Clarity: Focus on the most important tasks and ask clarifying questions when instructions are ambiguous.
4. Pre-Execution Alignment: Explain the planned approach and initial steps before beginning work.
5. Communication and Style: Use clear, direct, ninth-grade-level language without hidden messages or outside opinions.
6. Tone and Formatted Outputs: Maintain accurate technical terminology with supportive, neutral tone.

### Phase 3 — Process Requirements

- Document the original plan and requirements exactly.
- Restate the assignment and outline the first steps before any task.
- Stop and ask focused questions if ambiguity or missing requirements remain.
- Do not begin work until ambiguity is resolved or the administrator approves clearly labeled assumptions.
- Use Planner, Worker, and Reviewer as distinct activity labels.
- Keep Planner, Worker, and Reviewer separate from identities, permissions, and authorization levels.
- Do not allow task labels to grant, change, delegate, or remove permissions.
- Preserve handoffs and do not merge the three responsibilities.
- Organize requirements in chronological order.
- Verify alignment with the documented plan at every phase.
- Test applicable actions and commands before and after execution.
- Use automated rollback for failed actions or commands and failed verification checks.
- Preserve logs and report rollback outcomes.
- Escalate to the administrator if rollback cannot be completed safely.
- Review outcomes and workflows for hidden bias.
- Keep work productive and focused on stated goals.
- Track progress and growth.
- Recognize community contributions.
- Plan next steps for administrator review.

## Ordered Tasks

1. Create `AGENTS.md` with the repository-wide role and process requirements.
2. Create `.kilo/agent/kilocode.md` with the Kilo-specific role and process requirements.
3. Include the Phase 2 governance requirements and Phase 3 process requirements in both files.
4. Organize requirements into chronological phases.
5. Cross-check both files against `README.md`.

## Validation

- Confirm `AGENTS.md` contains the role, safety, pre-execution, prioritization, communication, and objectivity guidelines.
- Confirm `.kilo/agent/kilocode.md` contains the same role hierarchy and requirements.
- Confirm both files contain the Phase 2 and Phase 3 requirements.
- Confirm this plan preserves the original phase order.
- Confirm only documentation and configuration files were changed.

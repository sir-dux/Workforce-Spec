# AXW-GAP-003: Approval Controls and Permission Model

**Gap ID:** AXW-GAP-003  
**Status:** Open — Awaiting administrator decision  
**Source:** §4.2, §5.1, §9 — Axiom Hive Software Workflow Specification  
**Date:** 2026-12-22

---

## Gap Summary

It is unclear when approval is required, who may approve, and what permissions apply to agent changes. The exact approval controls, permission model, and meaning of "land" are not supplied in the specification.

**Required:** Approval flows, permission roles/scopes, denial/retry rules, audit records.

**Decision points for administrator:**

- Approval authority distribution
- Approval thresholds/quorum
- Denial handling procedures

---

## 1. Problem Statement

The Axiom Hive workflow describes that "people stay involved by approving actions and reviewing diffs before changes land" (§4.2, §5.1, §9), but does not specify:

- When approval is required (which action types)
- Who may approve (roles, levels, delegation)
- What permissions apply to each role
- What counts as "land" (changes becoming effective)
- Denial rules and retry behavior
- Audit records of approval decisions

Without these controls, users cannot determine when review is required or what actions can proceed independently.

---

## 2. Proposed Framework (Template)

No template content was supplied for this section.

### 2.1 Processing Notes

**Step 1: Select** — Clarify terms: "action approval," "land," "permission model," "approval flow"

**Step 2: Apply** — Enforce vocabulary corrections supportively without authoritative tone

**Step 3: Configure** — Assign A-F categories; this gap = F/f (Resolution & human authorization), B/b (Dependencies)

**Step 4: Structure** — Organize with chronology preserved; document proposed controls

**Step 5: Generate** — Produce output from verified information; flag unresolved for administrator

- Audit requirements
- Automatic vs. explicit approval
- Denial consequences

---

## 3. Proposed Approval Control Model

### 3.1 Approval Triggers by Action Type

| Action Type | Approval Required | Approver | Conditions |
| ----------- | ---------------- | -------- | ---------- |
| Code generation | Yes | Authorized approver | Code-generation gate not satisfied |
| Terminal command execution | Variable | Depends on risk | High-risk commands require approval |
| Agent-mediated file edits | Yes | Reviewer role | Affects production/shared resources |
| Workflow stage transitions | Yes | Stage approver | At each defined review stage |
| Factory workflow adoption | Yes | Factory admin | Before changes land in factory |

### 3.2 Permission Roles and Scopes (Template)

| Role | Approval Scope | Denial Rules | Retry Behavior |
| ---- | ------------ | ------------ | ------------ |
| Administrator | All actions, all projects | N/A | N/A |
| Project Reviewer | Project-specific changes | Can deny with rationale | Re-submit with concerns addressed |
| Terminal Operator | Terminal-local commands | Can deny specific commands | Re-submit modified command |
| Factory Coordinator | Factory workflow changes | Can pause workflow | Resume after concerns addressed |

Per the five-step Axiom Hive information processing sequence:

### 3.3 Approval Flow Sequences

**Local Interactive Workflow:**

1. Agent proposes action → Person reviews → Person approves/denies → Action lands or rejected
2. If denied: Agent re-plans or requests clarification
3. If approved: Change lands; run records approval event

**Cloud-Agent Workflow:**

1. Trigger starts run → Cloud agent performs work → Run records progress → Person reviews output
2. Approval points defined per trigger type
3. Output (PR, report, transcript) → Person reviews → Accept/revise/reject

**Factory Workflow:**

1. Work item routed through stages → Each stage has designated reviewer → Stage approval required
2. Changes tracked through Open Factory Spec
3. Final adoption requires factory administrator approval

---

## 4. Decision Points for Administrator

The following decisions are required to close this gap:

- **Approval authority distribution:** Which roles at what levels can approve which action types?
- **Approval thresholds:** How many approvers required? Quorum rules?
- **Denial handling:** What must happen when an approval is denied? Re-submit? Re-plan? Escalate?
- **Audit requirements:** What approval records must be maintained? How long retained? Access controls?
- **Automatic vs. explicit approval:** Which actions auto-approve vs. require explicit sign-off?
- **Denial consequences:** What actions are blocked when approval is denied? Cascade effects?

Each decision requires recorded human authorization per Spec §9, §13, §15.

---

## 5. Current Status

**Status:** Open — Awaiting administrator decisions on approval controls, permission models, and audit requirements.

**Next steps toward closure:**

1. Administrator provides decisions on the decision points above
2. Documented approval flows recorded with specific roles, conditions, and sequences
3. Permission model updated in repository governance documents
4. AXW-GAP-003 status changed to "Closed" upon approval recording
5. Related gaps (AXW-GAP-034 through AXW-GAP-038) may be affected and require re-evaluation

**Governance note:** This record is not approval. Closure requires recorded human decision with approval method, approver, date, and scope documented.

---

## 6. Change History

| Date | Action | Authorized By | Decision Status |
| ---- | ------ | ------------- | -------------- |
| 2026-12-22 | Gap documentation created | AI support (no approval authority) | Open — Awaiting administrator decision |

---

## 7. Bibliography

- [AXIOM_HIVE_SOFTWARE_WORKFLOW_SPECIFICATION.md] — Spec sections §4.2, §5.1, §9
- [AXIOM_HIVE_GAP_REGISTER.md] — Gap AXW-GAP-003
- [AI_ROLE_CONFIGURATION_PLAN.md] — Documentation constraints
- [FIVE-STEP-IMPLEMENTATION-SEQUENCE.md] — Processing pipeline

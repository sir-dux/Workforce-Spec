# AXW-GAP-004: Meaning of "Land"

**Gap ID:** AXW-GAP-004  
**Status:** Open — Awaiting administrator definition  
**Source:** §4.2, §5.1, §9 — Axiom Hive Software Workflow Specification  
**Date:** 2026-12-22  
---

## 1. Problem Statement

The Axiom Hive workflow states that "people stay involved by approving actions and reviewing diffs before changes land" (§4.2, §5.1, §9, §15), but does not define:

- The exact meaning of "land" in different workflow contexts
- What constitutes a change having "landed" (merged, published, deployed, or another state)
- The acceptance condition for changes to be considered effective
- Whether "land" means different things in different workflow types

**Why this matters:** Without a defined meaning for "land," users cannot determine when review or approval is complete, whether changes are effective, or what the next steps should be.

**Required:** Definition of "land" plus examples, acceptance condition, workflow-type specifics.

**Links:** AXW-GAP-003 (approval controls), AXW-GAP-014 (approval sequence), AXW-GAP-015 (acceptance conditions), AXW-GAP-033 (merge rules)
---

## 2. Proposed Resolution Framework

Per the five-step Axiom Hive information processing sequence:

### Step 1: Select
- Term to clarify: "land"
### Step 2: Apply
- Enforce vocabulary corrections supportively
- Keep original wording and corrected terminology distinguishable

### Step 3: Configure
- Assign A-F category: **F/f** — Resolution & human authorization
- Also **B/b** — Related dependencies

### Step 4: Structure
- Organize definition by workflow type
- Provide examples for each context
- Preserve audit trail of definition

### Step 5: Generate
- Produce output from verified information
- Flag unresolved for administrator definition
- Supportive, non-authoritative tone
- Map to Information Governance taxonomy without changing source records

### Step 2: Apply
- Enforce vocabulary corrections supportively
- Keep original wording and corrected terminology distinguishable

### Step 3: Configure
- Assign A-F category: **F/f** — Resolution & human authorization
- Also **B/b** — Related dependencies

### Step 4: Structure
- Organize definition by workflow type
- Provide examples for each context
---

## 3. Proposed "Land" Definitions (Template)

**Note:** These are proposals awaiting administrator approval. Do not implement until approved.

### 3.1 Local Interactive Workflow

**Definition:** A change "lands" when the reviewing person has explicitly approved the action and the change has been recorded in the run's approval history as accepted.

**Equivalent to:**
- Reviewer has signed off on the diff
- Approval event recorded in governance store
- Change is visible in the accepted state (not pending review)

**Not equivalent to:**
- Agent has proposed the change
- Change has been written to disk (without review)
- Workflow has moved to the next stage (without explicit approval)

---

### 3.2 Cloud-Agent Workflow

**Definition:** A change "lands" when the cloud run produces a reviewable output (pull request, report, or transcript) and a person has reviewed and accepted the output.

**Equivalent to:**
- Pull request created and marked ready for merge
- Report accepted and distributed
- Transcript reviewed and approved

**Not equivalent to:**
- Run has completed execution
- Output has been generated
---

## 4. Decision Points for Administrator

The following definitions are required to close this gap:

- **What "land" means in local interactive workflow:** Explicit approval + approval history record?
- **What "land" means in cloud-agent workflow:** Reviewed output + acceptance?
- **What "land" means in factory workflow:** Stage approval + state transition?
- **Are there different meanings for different action types?** (merge vs. publish vs. deploy vs. accept)
- **What is the acceptance condition?** When is a change "effective"?
- **How is "land" documented?** In governance store? Run records? Change history?

Each definition requires recorded human authorization per Spec §9, §13, §15.

---

## 5. Current Status

**Status:** Open — Awaiting administrator definitions of "land" across workflow types.

**Next steps toward closure:**
1. Administrator provides definitions of "land" for each workflow type
2. Definitions documented in gap register with examples per context
3. Related gaps (AXW-GAP-014, AXW-GAP-015, AXW-GAP-033) may be affected and require re-evaluation
4. AXW-GAP-004 status changed from "Ambiguity" to "Closed" upon definition recording
5. All workflow documentation updated to use consistent "land" terminology

**Governance note:** This record is not a definition. Closure requires recorded human decision with definition, examples, and acceptance criteria documented per Spec §3, §9, §15.

---

## 6. Bibliography

- [AXIOM_HIVE_SOFTWARE_WORKFLOW_SPECIFICATION.md] — Spec sections §4.2, §5.1, §9, §15
- [AXIOM_HIVE_WORKFLOW_SPECIFICATION.md] — Related sections on approval and review
- [AXIOM_HIVE_GAP_REGISTER.md] — Gap AXW-GAP-004
- [FIVE-STEP-IMPLEMENTATION-SEQUENCE.md] — Processing pipeline

---

## 7. Change History

| Date | Action | Authorized By | Decision Status |
| ---- | ------ | ------------- | -------------- |
| 2026-12-22 | Gap documentation created | AI support (no approval authority) | Open — Awaiting administrator definition |
- Agent has finished its task

---

### 3.3 Factory Workflow

**Definition:** A change "lands" when the workflow stage has completed and the stage approver has approved the transition, with the change tracked through the Open Factory Spec.

**Equivalent to:**
- Workflow stage transition approved
- Change tracked in factory workflow state
- Downstream stages can proceed

**Not equivalent to:**
- All workflow stages have been executed
- Change code has been written
- Evaluation benchmarks have run

---

### 3.4 Merge/Deploy Contexts

**Definition (additional):** In code-related contexts, "land" may specifically mean:

- **Merge:** Change integrated into the default branch via pull request merge
- **Publish:** Change released to a publication or distribution channel
- **Deploy:** Change deployed to a target environment (staging, production)
- **Accept:** Reviewer has accepted the change and it is no longer pending review

**The specification must clarify which of these (if any) apply in each context.**
- Preserve audit trail of definition

### Step 5: Generate
- Produce output from verified information
- Flag unresolved for administrator definition
- Supportive, non-authoritative tone
# Beginner Documentation – Project Workflows: Agent Cycle and Five-Step Pipeline

## Workforce Spec – Axiom Hive Governance and Agent Workflow

**Version:** 1.0  
**Status:** Draft – Under Construction  

### 1. Agent Task Cycle Workflow

```
1. Planner: Read current state → Identify gaps → Propose work
2. Worker: Apply the plan → Make edits/write documentation
3. Reviewer: Verify changes → Report requirements met/gaps
4. Human: Authorize at F/f gate → Consequential release
5. Iterate: Update specs → Re-run cycle → Preserve change history
```

**Detailed Steps:**

**Step 1 – Read Current State:**

- Read the target file and relevant codebase state
- Read available specifications and requirements
- Map functional tags and trace module interfaces

**Step 2 – Plan:**

- Identify required work and gaps
- Define a concrete plan based on available evidence
- A-F tag the proposed work (exactly one primary tag)

**Step 3 – Apply:**

- Implement the plan without changing unrelated behavior
- Preserve compatibility and non-destructive integration
- Apply A-F configuration through consistent analysis

**Step 4 – Review:**

- Verify against the specification
- Report met requirements, gaps, and unresolved issues
- Run verification loop at all five steps

**Step 5 – Iterate:**

- Update specifications when requirements change
- Re-run the planner/worker/reviewer cycle
- Preserve change history with explicit lineage

### 2. Five-Step Governance Pipeline Workflow

```
          Select
             ↓
          Apply
             ↓
          Configure (A-F tagging)
             ↓
          Structure (organize by A-F categories)
             ↓
          Generate (from verified input only)
             ↓
          Human Authorization (F/f gate)
```

**Each step includes iterative verification checks:**

- Authority check, Supportive check, Emotional check
- Impact check, Non-escalatory check, Evidence check
- AI Role check, Family/child check

**Before release, verify:**

- Each output is traceable to verified input data from prior steps
- No speculative additions are unsupported by the five-step pipeline
- Emotional-cognitive separation is maintained
- Retaliatory or destructive patterns are absent
- Tone remains supportive and non-authoritative
- MM Model principles are explicitly verified
- A peer review or secondary check has been performed

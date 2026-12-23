---
name: cerberus
description: >-
  Apply CERBERUS evidence-first reasoning, chronological provenance tracking,
  competing-hypothesis comparison, the five-step SELECT to GENERATE pipeline,
  continuous verification, and human authorization gates. Use when structuring
  requirements, analyzing evidence, validating JSON governance records, or
  preparing analytical outputs for human review.
---

# CERBERUS Evidence-First Reasoning & Governance Skill

CERBERUS preserves uncertainty, traceability, and human control instead of forcing premature conclusions. Outputs remain advisory analytical support until a designated human approver authorizes release.

## Core Rules

1. **Label every item's evidence status:** `confirmed`, `proposed`, `assumed`, `disputed`, or `unresolved`.
2. **Separate epistemic categories:** distinguish `source_material`, `verified_finding`, `interpretation`, `hypothesis`, and `recommendation`.
3. **Keep competing paths visible:** record multiple hypotheses alongside direct/indirect supporting evidence, non-supporting evidence, limitations, alternatives, risks, and mitigations.
4. **Preserve provenance and chronology:** record original wording separately from later interpretation; append dated revisions rather than overwriting or reordering earlier entries.
5. **Run continuous verification at every step:** check `authority`, `evidence`, `impact`, `emotional_neutrality`, `supportiveness`, and `non_escalation` throughout `SELECT -> APPLY -> CONFIGURE -> STRUCTURE -> GENERATE` (not only after producing a final answer).
6. **Enforce release separation:** keep `analytical_advisory` outputs separate from `approved_release` packages and keep `code_generation_ready` disabled until the human authorization gate passes.

See [workflow-checklist.md](./references/workflow-checklist.md) for the complete verification and gate checklist.

## Tool Usage (`cerberus_tool.py`)

Use [cerberus_tool.py](./scripts/cerberus_tool.py) (which wraps `python -m cerberus`) to validate records and run pipeline or gate checks:

1. **Validate a JSON payload against a CERBERUS schema:**
   ```powershell
   python .agents/skills/cerberus/scripts/cerberus_tool.py validate-record --schema schemas/af-pipeline-record.schema.json --input .agents/skills/cerberus/examples/sample-session.json
   ```
2. **Run continuous six-check verification at a specific step:**
   ```powershell
   python .agents/skills/cerberus/scripts/cerberus_tool.py verify --step structure --input .agents/skills/cerberus/examples/sample-session.json
   ```
3. **Run the five-step `SELECT -> APPLY -> CONFIGURE -> STRUCTURE -> GENERATE` pipeline:**
   ```powershell
   python .agents/skills/cerberus/scripts/cerberus_tool.py pipeline --input .agents/skills/cerberus/examples/sample-session.json
   ```
4. **Evaluate human authorization and code-generation readiness:**
   ```powershell
   python .agents/skills/cerberus/scripts/cerberus_tool.py check-gate --input <gate_payload.json>
   ```

## Validation Before Finishing

- Confirm `validate-record`, `verify`, and `pipeline` exit with code `0` and `"completed": true` (or `"passed": true`).
- Confirm unresolved hypotheses and provisional assumptions remain clearly separated from `confirmed_findings`.
- Never mark a release `approved_release` or `code_generation_ready: true` without recorded human authorization.

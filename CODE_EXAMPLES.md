# Beginner Documentation – Code Examples

## Workforce Spec – Axiom Hive Governance and Agent Workflow

**Version:** 1.0  
**Status:** Draft – Under Construction  

### 1. Available Code Examples

This repository provides both conceptual design patterns (Sections 2.1–2.5) and a runnable Python 3.11+ standard-library implementation under `cerberus/` alongside Draft 2020-12 JSON Schemas in `schemas/` (Section 2.6).

### 2. Conceptual and Executable Patterns

The following patterns illustrate and implement the CERBERUS governance workflow:

#### 2.1 A-F Tagging Schema (JSON)

```json
{
  "information": "Example technical statement",
  "primary_tag": "A/a",
  "categories": {
    "scope": "A/a",
    "dependencies": "B/b",
    "content": "C/c",
    "baseline": "D/d",
    "consolidation": "E/e",
    "resolution": "F/f"
  }
}
```

#### 2.2 Audit Record Format (JSON)

```json
{
  "audit_id": "CHR-001",
  "timestamp": "2026-12-17T10:30:00Z",
  "component": "GOVERNANCE.md",
  "four_pillar_results": {
    "Safety": "Pass",
    "Privacy": "Pass",
    "Fairness": "Pass",
    "Accuracy": "Pass"
  },
  "feasibility": "FEASIBLE",
  "compatibility": "COMPATIBLE",
  "authorization_status": "RECORDED",
  "evidence_references": ["GOV-001", "ARC-001"]
}
```

#### 2.3 State Transition Diagram (Textual)

```text
Proposed change
      ↓
Audit initiated
      ↓
Four-pillar evaluated (all pass?)
     /       \
    /         \
Feasible    Infeasible
    ↓           ↓
Authorized   Rejected
    ↓
Evidence log updated
```

#### 2.4 Role Label Definition (Text)

```text
Planner: Reads current state, reads specs and requirements, identifies gaps, proposes work.
Worker: Applies the plan through edits, code changes, or documentation updates.
Reviewer: Checks applied changes against specifications and reports requirements met or remaining.
```

#### 2.5 Five-Step Pipeline Conceptual Example

```text
Input: "Elicit project requirements for build"
    ↓ Step 1 (Select): Identify terms "project requirements," "elicit," verify definitions in A-F taxonomy
    ↓ Step 2 (Apply): Enforce operational parameters; vocabulary corrections if terms undefined
    ↓ Step 3 (Configure): Assign primary tag B/b (Related Dependencies) or A/a (Initial Topic)
    ↓ Step 4 (Structure): Organize into A-F categories; preserve lineage
    ↓ Step 5 (Generate): Produce output from verified input; F/f gate requires human sign-off
```

#### 2.6 Executable Python & CLI Examples (`cerberus`)

```python
from cerberus import ContinuousVerifier, FiveStepPipeline, ReleaseGate

verifier = ContinuousVerifier()
report = verifier.verify_text(
    step="select",
    text="Based on the available evidence, this requirement remains proposed.",
    source="Administrator brief",
)
assert report.passed
```

```powershell
# Run the five-step pipeline on the sample session
python -m cerberus pipeline --input .agents/skills/cerberus/examples/sample-session.json

# Validate a JSON record against the Draft 2020-12 schema
python -m cerberus validate-record --schema schemas/af-pipeline-record.schema.json --input .agents/skills/cerberus/examples/sample-session.json

# Run continuous verification via the workspace skill helper
python .agents/skills/cerberus/scripts/cerberus_tool.py verify --step structure --input .agents/skills/cerberus/examples/sample-session.json
```

### 3. Code Example Status

- **Status**: Sections 2.1–2.5 are conceptual patterns; Section 2.6 and the `cerberus/` package are executable Python 3.11+ implementations verified by `tests/`.
- **Purpose**: To demonstrate and enforce A-F tagging, continuous verification, competing-hypothesis comparison, provenance tracking, and human authorization gates.
- **Adaptation**: Any code adapted from these patterns must comply with the four-pillar audit (Safety, Privacy, Fairness, Accuracy) and human authorization gate requirements.

### 6. Running the Implementation

Run the test suite and CLI checks from the repository root:

- `python -m unittest discover -s tests -p "test_*.py" -v`
- `python -m cerberus check-gate --input <gate_payload.json>`
- F/f gate enforcement ensures analytical outputs remain advisory until human sign-off is recorded.

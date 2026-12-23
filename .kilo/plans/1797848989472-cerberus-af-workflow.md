# Plan: CERBERUS Framework Implementation

## Goal

Implement the CERBERUS research framework as executable Python modules and CLI in a separate repository:
1. `minimal_service/af_workflow.py` — A–F correction workflow (Select → Apply → Configure → Structure → Generate pipeline, CERBERUS-AF-1.1)
2. `minimal_service/intake.py` — Request intake recording (exact question, purpose, scope, boundaries, assumptions per Ethics-Based Research Operating Standard §4)
3. `minimal_service/conversation.py` — A–F conversation tracking (§5)
4. `minimal_service/research_record.py` — 5-stage research record (§6 Canonical Research Methodology)
5. `minimal_service/output_validator.py` — Consistency check + final output checklist (§11–12)
6. CLI entry points for each module, tests, and project documentation

## Decisions

- **Repository:** New CERBERUS repo at `C:\Users\College Worksplace\Desktop\CERBERUS` (empty directory, outside the Workforce Spec git working tree, per setup-cerberus.sh constraints). If a different path is preferred, this single value changes throughout. **Unresolved — needs confirmation.**
- **Language:** Python 3.11+ standard library only; no external dependencies.
- **Package:** `minimal_service/` with `__init__.py`.
- **Tests:** `tests/test_*.py` run via `python -m unittest discover -s tests -p 'test_*.py' -v` from repository root.
- **Python API:** Each module exports public functions; `render(result)` returns output for response types.
- **CLI:** `python -m minimal_service.<module> < input.json` reads JSON from stdin, writes result to stdout.

## Correction categories (A–F; repeated letters retain meanings; IDs distinguish changes)

| Letter | Meaning | Required field |
|--------|---------|----------------|
| A | Terminology adjustment | — |
| B | Tagging / assignment | `category` |
| C | Content correction | — |
| D | Definitional correction | `definition` |
| E | Historical information inclusion | — |
| F | Responsible, supportive formatting | — |

## Input contract (A–F workflow)

**Required top-level:** `source` (string), `corrections` (list).
**Optional top-level:** `structured_text`, `structure_note`, `structure_definition`.
**Each correction requires:** `id`, `letter`, `start`, `end`, `original`, `replacement`.
**Optional correction fields:** `selected_term`, `category`, `definition`.
**Offsets:** Python string indices into the unchanged source; `end` is exclusive.

## Validation rules (reject with clear error)

- Duplicate correction IDs.
- Overlapping spans.
- Mismatched `original` (does not equal `source[start:end]`).
- Invalid `letter` (not A–F).
- B without supplied `category`.
- D without supplied `definition`.

## Pipeline: Select → Apply → Configure → Structure → Generate

1. **Select:** Validate all corrections and top-level fields.
2. **Apply:** Apply non-overlapping corrections to `source` using `[start, end)` indices; produce applied text.
3. **Configure:** Classify each correction by letter; attach optional `selected_term`, `category`, `definition`.
4. **Structure:** Compare applied text vs `structured_text`:
   - If final equals applied text: Structure entries empty; emit unlettered note that no structural correction occurred.
   - If final differs: `structured_text` requires `structure_note`.
     - Without `structure_definition`: retain before/after/note in step-level restructuring object; entries empty; no D label rendered.
     - With nonblank `structure_definition`: D entry records supplied explanation; `definition_status=supplied_not_verified` (declaration, not semantic verification).
5. **Generate:** Render output via `render(result)`.

## Ethics-Based Research Operating Standard (§1–13) as code

**`intake.py` (§4):** Record exact question (preserve wording), intended purpose, scope (audience, topic, geography, timeframe, required sources, output, depth), boundaries (exclusions, sensitive data, stakes, authorization, constraints), assumptions (missing details + provisional interpretation; 'none material' when appropriate). Concise and proportionate; reuse confirmed context in continuations.

**`conversation.py` (§5):** A–F register entries: entry ID, category, topic ID, parent/reference IDs, concise summary, evidence/decision, open issue, status. Track decisions and necessary context, not a verbatim personal dossier.

**`research_record.py` (§6):** 5 stages with status values (Not started, In progress, Blocked, Complete); supporting record locations; remaining gaps; record limitations even when complete.

**`output_validator.py` (§11–12):** Quick consistency check (11 items) and final output checklist (12 items) before render.

## Canonical Research Methodology (§6)

5 stages in order: Scope Definition & Parameter Alignment → Multi-Source Information Gathering → AI-Assisted Synthesis & Cross-Verification → Goal-Aligned Technical Structuring → Quality Assurance & Formatting. Return to earlier stages when a material gap appears and record why.

## Language constraints (from all source notes)

Avoid flagged terms: "ingest", "probabilistic", "deterministic", "descriptive characteristics". Avoid phrasing that attributes physical action to a system. Use clear, simple English; preserve original vocabulary unless revision requested. Mark missing details as pending/unresolved/not supplied.

## Authority

Assistant is advisory only; Grossi retains final human design and approval authority. No independent decision-making authority. Operator must review and approve each defined step before execution.

## Tasks

1. Confirm repository path (`C:\Users\College Worksplace\Desktop\CERBERUS` recommended).
2. Create repository directory; initialize empty git repo.
3. Create `minimal_service/__init__.py`.
4. Create `minimal_service/af_workflow.py` (process, render, CLI, validation, pipeline, structure classification).
5. Create `minimal_service/intake.py`.
6. Create `minimal_service/conversation.py`.
7. Create `minimal_service/research_record.py`.
8. Create `minimal_service/output_validator.py`.
9. Create `tests/__init__.py` and `tests/test_*.py` for all modules.
10. Create project documentation: README.md, REPOSITORY_LAYOUT.md, SYSTEM_ARCHITECTURE.md, CONFIGURATION.md, DEPENDENCIES.md, SETUP.md, CODE_EXAMPLES.md, GLOSSARY.md, role-based docs (users/customers/engineers/administrators), workflow docs (agent cycle, audit process, publication, administrative continuity), JSON_SCHEMAS_BASE.md, JSON_SCHEMAS_STATUS.md, JSON_SCHEMAS_DECISIONS.md, JSON_SCHEMAS_RECORDS.md, CHRONOLOGICAL_INVENTORY.md.
11. Run validation from repository root:
    - `python -m minimal_service.af_workflow < correction-request.json`
    - `python -m unittest discover -s tests -p 'test_*.py' -v`

## Out of scope

Automatic research/source discovery, model inference, automatic terminology selection, frontend/API integration, persistent correction storage, browser backup import, concurrent-edit handling, authenticated reviewer approval, complete application packaging, CI configuration.

## Validation plan

From repository root:
```
python -m minimal_service.af_workflow < correction-request.json
python -m unittest discover -s tests -p 'test_*.py' -v
```
No claim of CI success, browser behavior, external retrieval, semantic correctness, or deployment readiness is made.

## Unresolved project details (per source notes)

Project information, README content, all project tasks, qualifications, benchmarks, required documents, approval process, code-generation gate, applicable constraints — marked pending/unresolved/not supplied, not guessed.

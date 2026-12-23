# Build Plan — Information Structuring and Requirements Governance Engine

**Status:** Implementation-ready (Planner phase complete; all 4 Open Decisions resolved)  
**Target:** Extend existing `cerberus/` Python 3.11+ stdlib package  
**Approver:** Nicholas M. Grossi  
**Plan file:** `.kilo/plans/1797885079958-governance-engine-plan.md`

---

## Context (verified against actual codebase)

The build plan's "Verified Gap Audit" is largely stale. Inspection confirmed most models, schemas, and the language policy already exist:

**Already present (do NOT rebuild):**
- `StructuringTag` (`a`–`d`, `unresolved`), `QuestionStatus` (`open`/`answered`/`deferred`), `ApprovalRecord`, `StatementRecord` (`sequence_number`, `tag_rationale`, `change_history`), `QuestionRecord` — `cerberus/models.py:41-252`
- `RequirementRecord.conflicts`/`evidence_references`/`approval_record`, `DecisionRecord.authorized_approver`/`approval_method` — `cerberus/models.py:272-301`
- `validate_decision_record(decision, requirements_by_id=...)` — `cerberus/records.py:42-44`
- `schemas/{statement-record,question-record,review-package}.schema.json`
- `policies/language-policy.v1.json`, `verification.load_language_policy` / `check_records_with_policy`

**Genuine gaps to close in Phase 1:**
1. `cerberus/store.py` — no append-only JSONL persistence store
2. `cerberus/review_package.py` — no Stage 5 review-package builder
3. CLI subcommands `init`/`add-statement`/`add-question`/`answer-question`/`add-requirement`/`correct`/`retag`/`add-decision`/`review-package`/`check-language` (only `verify`/`pipeline`/`validate-record`/`check-gate` exist)
4. `ReleaseGate.evaluate()` does not forward linked requirements to `validate_decision_record`
5. New tests + `__init__.py` exports for new models

---

## Resolved Decisions

| Decision | Resolution |
|---|---|
| Q1 Target stack | Extend `cerberus/` with Python 3.11+ standard library only (no third-party deps) |
| Q2 Storage format | JSONL append-only event log by default |
| Q3 Interface | CLI subcommands only; local web UI out of Phase 1 scope |
| Q4 Phase 1 scope | `store.py`, `review_package.py`, CLI subcommands, `gate.py` fix, `__init__.py` exports, new tests |

---

## Risks

- `StatementRecord`/`QuestionRecord`/`RequirementRecord`/`DecisionRecord` schemas use `additionalProperties: false` and long `required` lists — store serialization must emit exactly the schema fields or validation will reject round-tripped records.
- `ProvenanceLedger.record()` rejects non-monotonic timestamps and duplicate IDs; the store must assign `sequence_number` independently of timestamp so tied timestamps never reorder statements.
- `ReleaseGate.evaluate()` currently requires `decision_records` to be non-empty for `code_generation_ready`; empty decisions list yields `code_generation_ready=False` (correct default).
- Rollback: use `git restore -- <file>` for modified files and delete newly created failing files; re-run baseline `unittest` suite.

---

## Implementation Tasks (ordered)

1. **Create `cerberus/store.py`** — JSONL append-only `GovernanceStore`:
   - Append events (statement, question, requirement, decision, correction, tag change, approval) as one JSON line per event.
   - Assign monotonic `sequence_number` (`1, 2, 3, ...`) independent of timestamp.
   - Preserve `original_wording` untouched; corrections/tag updates append new linked entries referencing `target_id` + `supersedes`/`reason`.
   - Load/save with safe write-and-flush (atomic temp-file replace for snapshots; line append + flush for JSONL).
   - `load()` reconstructs current view without erasing history; exposes `statements()`, `questions()`, `requirements()`, `decisions()`, `events()`.
   - `to_dict()`/`from_dict()` round-trip fidelity for every field.
   - Empty categories represented explicitly (`[]` with `"empty": true` metadata in reports).

2. **Create `cerberus/review_package.py`** — `build_review_package(store)`:
   - Statements in `sequence_number` order.
   - Structuring buckets (`a`–`d`, `unresolved`) and governance buckets (`A/a`–`F/f`) kept separate.
   - Requirements, open/deferred questions, assumptions, conflicts, dependencies, decisions, risks, evidence gaps, language findings.
   - Source-ID cross-links on every summary item; empty-category markers; unresolved blockers listed.
   - Gate status: `code_generation_ready: false` whenever any gate condition is missing/undefined; `gate_definition_status: "unresolved"` until approver+method recorded.
   - Emit JSON and Markdown; validate against `schemas/review-package.schema.json`.

3. **Modify `cerberus/gate.py`** — `ReleaseGate.evaluate()`:
   - Accept optional `requirements_by_id: dict[str, RequirementRecord]` and forward to `validate_decision_record(decision, requirements_by_id)` so `code_generation_ready` stays `false` when any linked requirement is missing, unapproved, `unresolved`, or `disputed`.

4. **Modify `cerberus/__init__.py`** — export `StructuringTag`, `QuestionStatus`, `QuestionRecord`, `StatementRecord` (and `GovernanceStore` from store).

5. **Modify `cerberus/cli.py`** — add subcommands (keep existing 4 untouched): `init`, `add-statement`, `add-question`, `answer-question`, `add-requirement`, `correct`, `retag`, `add-decision`, `review-package`, `check-language`.

6. **Create `tests/test_governance_store_and_workflow.py`** — cover: creation/retrieval/append-only updates, exact `original_wording` preservation, tied-timestamp `sequence_number` ordering, save/load round-trip fidelity, separate `a`–`d` vs `A/a`–`F/f` tags & `unresolved` fallback, `QuestionRecord` lifecycle, empty-category reporting, source-ID back-links in review packages, non-destructive language checks, invalid/incomplete approval rejection, `ReleaseGate` blocking when a linked requirement is unapproved/disputed.

---

## Validation Steps

1. Baseline before edits: `python -m unittest discover -s tests -v` (must pass).
2. After edits: full suite `python -m unittest discover -s tests -v` (must pass).
3. Schema validation: `cerberus_tool.py validate-record` against new schemas; `pipeline` against `.agents/skills/cerberus/examples/sample-session.json`.
4. End-to-end CLI smoke test in a temp scratch folder: `init → add-statement → add-question → add-requirement → correct → add-decision → check-language → review-package`, then clean up.
5. Rollback on failure: `git restore -- <modified>`, delete new failing files, re-run baseline suite; escalate to Nicholas M. Grossi if rollback cannot complete cleanly.

---

## Open Questions

None — all four Open Decisions resolved. Plan is implementation-ready.

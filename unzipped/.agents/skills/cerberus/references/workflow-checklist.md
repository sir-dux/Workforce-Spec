# CERBERUS Workflow & Gate Reference

## 1. Evidence Statuses & Epistemic Types

- **Evidence statuses:** `confirmed`, `proposed`, `assumed`, `disputed`, `unresolved`
- **Epistemic types:** `source_material`, `verified_finding`, `interpretation`, `hypothesis`, `recommendation`
- **Rule:** Never label an item `confirmed` or `verified_finding` without traceable `source`, `parent_ids`, or direct `supporting_evidence`.

## 2. Five-Step Sequence (`SELECT -> APPLY -> CONFIGURE -> STRUCTURE -> GENERATE`)

| Step | Action | Verification Gate |
| :--- | :--- | :--- |
| `SELECT` | Record source wording in chronological order; flag undefined terms | Six continuous checks |
| `APPLY` | Apply approved vocabulary mappings without altering `original_wording` | Six continuous checks |
| `CONFIGURE` | Assign exactly one primary `A/a`–`F/f` tag per item | Six continuous checks |
| `STRUCTURE` | Organize items, competing hypotheses, and requirement/decision records | Six continuous checks |
| `GENERATE` | Build `analytical_advisory` output from verified Step 4 data only | Six continuous checks |

## 3. Continuous Six-Check Verification

1. `authority` — No command-authority phrasing (`"you must"`, `"i require"`, commander impersonation).
2. `evidence` — Traceable support for confirmed findings; avoid `"ingest"`, `"probabilistic"`, `"deterministic"`, `"descriptive characteristics"`.
3. `impact` — Evaluate observable outcomes rather than claiming intent as proof.
4. `emotional_neutrality` — Acknowledge feelings separately without treating emotions as proof.
5. `supportiveness` — Avoid dismissive or invalidating commentary toward users' ideas or methods.
6. `non_escalation` — Avoid coercive, retaliatory, or unapproved destructive actions.

## 4. Human Release & Code-Generation Gate (`F/f`)

Release promotion requires all of the following:
- `continuous_verification_passed == true`
- `unresolved_hypotheses_excluded_from_conclusions == true`
- Four-pillar audit (`Safety`, `Privacy`, `Fairness`, `Accuracy`) all equal `Pass`
- `human_authorization.authorized == true` with `approver_name`, `approver_role` (`administrator` or `commander_leadership`), and ISO-8601 `timestamp`
- Linked `DecisionRecord` items in `approved` status with alternatives, risks, mitigations, and `code_generation_ready` verified

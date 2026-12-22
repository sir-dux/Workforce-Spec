# Workforce Spec — Codebase Review and Supply Report

**Review date:** December 22, 2026  
**Repository:** `C:\Users\College Worksplace\OneDrive\Desktop\Workforce Spec`  
**Reviewed HEAD:** `b48dff69efd05117bcb819afa4444c8a08d5162b`  
**Archive:** `Workforce-Spec-codebase-2026-12-22.zip`  
**Archive SHA-256:** `65fdfe2464f417e47c6e2d85d26d3570a4614da9fc737db129cdfc6ecdd61847`  
**Manifest:** `MANIFEST.sha256`  
**Build information:** `BUILDINFO.txt`  
**Status:** Analytical review and source snapshot. This is not human approval, a release, or a legal or compliance certification.

## 1. Purpose and Limits

The request was to review the repository and supply the code base. This report covers:

- a tracked-file inventory and a review of the supplied source, tests, schemas, policies, templates, workflows, skills, and documentation;
- a non-destructive ZIP archive of tracked files, excluding generated caches, planning folders, and the delivery folder itself;
- manifest and extraction checks;
- test and behavioral checks;
- findings, limitations, and recommended human decisions.

The review is limited to the files present at the snapshot time. It does not perform a production deployment, penetration test, external source re-verification, legal review, or compliance certification. The archive is a technical snapshot; it does not prove that any system, transfer, or asset is legally valid or protected.

No source-code edits, commits, branches, or deletions were made. The delivery folder is new and untracked. Some files created during the review after the archive build are untracked and are not in the archive.

## 2. Inventory and Coverage

### 2.1 Counts

- Tracked files at review start: 162.
- Included in the archive: 139 files, 738,272 bytes.
- Excluded tracked files: 23.
  - 17 generated `__pycache__`/`*.pyc` files.
  - 5 files under `.kilo/plans/`.
  - 1 file under `.kilo2/plans/`.
- Untracked non-ignored files excluded by the tracked-only rule at build time:
  - `docs/terminal-emulator-specification.md`
  - `docs/terminal-emulator-specification-v1.0-draft2.md`
- Additional untracked files appeared after the archive build:
  - `docs/axw-gap-003-approval-controls.md`
  - `docs/axw-gap-004-land-definition.md`

Included files by top-level area:

| Area | Files |
| --- | ---: |
| Root documentation and governance | 44 |
| `docs/` | 22 |
| `cerberus/` | 13 |
| `tests/` | 10 |
| `schemas/` | 9 |
| `minimal_service/` | 5 |
| `web/` | 5 |
| `templates/` | 5 |
| `.agents/` | 4 |
| `.github/` | 5 |
| `.kilo/` | 12 |
| `.vscode/` | 1 |
| `policies/` | 1 |
| `reports/` | 1 |
| `research/` | 1 |
| `scripts/` | 1 |
| **Total** | **139** |

Included file types: 82 Markdown, 30 Python, 13 JSON, 2 Jupyter notebooks, 1 shell script, 1 CSS, 1 HTML, 1 JavaScript, 1 CSV, 3 YAML, and 4 extensionless files.

### 2.2 Review Coverage

All 139 included non-binary files were read or inspected. The two notebook templates were inspected structurally: the experiment template has 6 cells (4 Markdown, 2 code) and the tutorial template has 8 cells (5 Markdown, 3 code). Generated `.pyc` files and planning-folder documents were excluded from the archive and were not treated as source evidence. The two untracked terminal specifications and the two later gap documents were read and are noted below; they are outside the archive.

No credential values were found. A keyword scan matched policy and documentation language such as "credential," "secret," and "token," but no hardcoded production secrets or token values were identified. The minimal service reads its token from `CERBERUS_TOKEN`; it does not embed one.

## 3. Test and Verification Results

### 3.1 Source Tree

| Check | Result |
| --- | --- |
| Full `unittest` suite (`tests/`) | 49 tests run: 48 passed, 1 skipped |
| Minimal service and HTTP timeout tests | 13 tests run: 5 passed, 8 errors during cleanup |
| `python scripts/validate.py` | Exit 0 |
| Sample schema validation (`af-pipeline-record.schema.json`) | Exit 0 |
| Sample five-step pipeline | Exit 0; completed without halt |

The full-suite skip is platform-specific: the empty-directory setup-failure test is skipped on Windows. The 8 service-test errors are cleanup errors: the test server or SQLite connection remains open while Windows removes the temporary directory. The output includes a `ResourceWarning` for an unclosed SQLite database. The four core service tests and one timeout configuration test pass; the eight timeout tests exercise behavior but fail during fixture teardown, not necessarily during the request being tested. This is a test-harness lifecycle and resource-cleanup issue that prevents a clean full-suite result.

### 3.2 Archive Verification

| Check | Result |
| --- | --- |
| ZIP CRC check | Passed |
| ZIP membership vs. expected tracked-minus-exclusions | 139 members, no missing or extra paths |
| Per-file SHA-256 against manifest | Passed |
| ZIP SHA-256 against manifest | Passed |
| Extracted copy: full `unittest` suite | Exit 0 |
| Extracted copy: sample schema validation | Exit 0 |
| Extracted copy: sample pipeline | Exit 0 |
| Extracted copy: `scripts/validate.py` | Not run; the script requires a Git repository, and the archive is intentionally not a Git repository |
| Extracted copy: service tests | 8 cleanup errors, matching the source-tree result |

The archive is a source snapshot, not a Git repository. The source-tree `scripts/validate.py` passed; the extracted-copy check is documented as an environmental limitation.

### 3.3 Behavioral Probes

These probes were run outside the source tree where possible. They are evidence of current behavior, not changes.

1. **Decision-level authorization gap.** The sample decision `DR-1` has `code_generation_ready: true`, status `approved`, owner `Administrator`, and approval date `2026-12-21`, but `authorized_approver` is empty, `approval_method` is empty, and `approval_record` is null. A `check-gate` input using that decision plus a separate `human_authorization` returned exit 0 with `approved: true`, `release_state: approved_release`, and `code_generation_ready: true`.
2. **Snapshot load failure.** `GovernanceStore.save_snapshot(path)` wrote a JSON object containing `store_version` and `events`. Loading that same path with `GovernanceStore.load()` failed with `GovernanceStoreError: Invalid JSON on line 1 ... Expecting property name enclosed in double quotes`.
3. **Correction of a non-correctable field.** `correct_statement(target_id="ST-1", field="identifier", new_value="HACKED", reason="probe")` changed the statement identifier to `HACKED` and recorded one history entry. The identifier is not immutable by the API.
4. **Pipeline field loss.** A requirement input containing `conflicts`, `evidence_references`, `source_statement_ids`, and `approval_record` produced pipeline output with empty or null versions of those fields. Decision authorization fields are likewise not carried through by the pipeline record constructor.

## 4. Findings

Severity is a review assessment, not a human approval. "High" means the finding affects a stated control or record integrity. "Medium" means a documented control is incomplete or inconsistent. "Low" means a hygiene, clarity, or process issue.

### 4.1 High-Severity Findings

**R-01 — `check-gate` can approve without decision-level authorization.**  
Area: release gate, authorization.  
Evidence: `.agents/skills/cerberus/examples/sample-session.json` decision `DR-1` has empty `authorized_approver` and `approval_method`, null `approval_record`, and `code_generation_ready: true`. `cerberus/cli.py:99-115` builds `DecisionRecord` without those fields. `cerberus/gate.py:77-85` calls `validate_decision_record`. `cerberus/records.py:57-75` requires only owner and approval date for an approved decision, and alternatives/risks for code-ready status; it does not require a decision-level approver, method, or approval record. The probe returned exit 0 with `approved: true` and `code_generation_ready: true`. The test `test_release_gate_requires_human_auth_and_four_pillars` uses a decision without those fields and a separate `human_authorization`, then expects approval, which encodes the gap.  
Impact: the CLI release gate can pass without a recorded decision-level authorization. The separate `human_authorization` is self-asserted and is not bound to the decision, so any caller can supply it. This weakens the F/f human-authorization control.  
Recommendation: require `authorized_approver`, `approval_method`, and a valid `approval_record` (or an equivalent linked authorization) for any decision with `code_generation_ready: true`; bind the human authorization to the decision or package; reject empty fields; add negative tests. Do not implement without administrator approval.

**R-02 — `save_snapshot` and `load` use incompatible formats.**  
Area: persistence, integrity.  
Evidence: `cerberus/store.py:198-221` writes a JSON object with `store_version` and `events`; `cerberus/store.py:168-196` reads JSONL. The probe failed when loading the saved snapshot. The test `test_save_load_round_trip_fidelity` calls `save_snapshot(snapshot)` but loads the original `path`, so it does not catch the mismatch.  
Impact: the documented snapshot save/load path is broken. Using it could lose or corrupt the event log.  
Recommendation: choose one format (JSONL or JSON snapshot) and implement both save and load consistently; add a test that loads the exact snapshot path. Do not change storage behavior without approval.

**R-03 — Corrections can change immutable identity fields.**  
Area: record integrity, audit.  
Evidence: `cerberus/store.py:400-423` blocks only `original_wording`. The probe changed `identifier` to `HACKED`.  
Impact: a correction can corrupt a record's identity and break lookups and chronology. This undermines audit traceability.  
Recommendation: allowlist mutable fields and reject `identifier`, `sequence_number`, `source`, `original_wording`, and `timestamp` (and any other identity or chronology field) in corrections; add negative tests.

**R-04 — The pipeline drops requirement and decision linkage/approval fields.**  
Area: pipeline, traceability.  
Evidence: `cerberus/pipeline.py:386-430` constructs `RequirementRecord` and `DecisionRecord` with a limited field set. The probe showed `conflicts`, `evidence_references`, `source_statement_ids`, and `approval_record` lost for a requirement; decision authorization fields are also omitted. `PROJECT_REQUIREMENTS_ORCHESTRATION.md` requires preservation of identifiers, timestamps, sources, references, tags, and history.  
Impact: pipeline outputs can lose approval and provenance metadata, making review and audit incomplete.  
Recommendation: pass all supported fields through to the record constructors, validate them, and add tests that compare input and output fields. Preserve original wording and event history.

### 4.2 Medium-Severity Findings

**R-05 — `review_package` evidence-gap reporting has a list-construction bug.**  
Area: review package, reporting.  
Evidence: `cerberus/review_package.py:237-249` uses a conditional expression whose `else` branch includes an addition. When a statement's source is missing, the `missing` list can omit `evidence_references` even when it is also missing.  
Impact: evidence-gap reports can be incomplete.  
Recommendation: build the `missing` list explicitly and append each missing item; add a test with both source and evidence references missing.

**R-06 — CLI gate skips linked-requirement validation.**  
Area: release gate, validation.  
Evidence: `cerberus/cli.py:118-123` calls `ReleaseGate.evaluate` without `requirements_by_id`, even though `cerberus/gate.py:42-49` supports that parameter. The probe's decision linked `FR-1`, but the CLI did not receive the requirement records.  
Impact: linked requirement approval and evidence-status rules can be bypassed through the CLI.  
Recommendation: load or accept requirement records and pass them to `ReleaseGate.evaluate`; add a test with a linked requirement that is not admin-approved or has unresolved evidence.

**R-07 — Documented verification checks exceed implemented checks.**  
Area: verification, documentation alignment.  
Evidence: `docs/verification-accountability-loop.md` and `WORKFLOWS_AGENT_CYCLE.md` list eight checks, including Authority and Family/child. `cerberus/verification.py` implements six: authority, evidence, impact, emotional neutrality, supportiveness, and non-escalation.  
Impact: two documented checks are not enforced by the pipeline. A user may assume they were checked.  
Recommendation: align the documents with the implemented checks, or implement the missing checks and their tests. Do not claim the missing checks were run.

**R-08 — Several status documents are stale relative to the code.**  
Area: documentation accuracy.  
Evidence: `SPEC_REPORT.md` states the repository is documentation only, with no runtime implementation, executable service, automated test suite, machine-readable A-F schema, or authorization mechanism. The repository contains `cerberus/`, tests, schemas, a release gate, and a minimal service. `DEPENDENCIES.md` and `GLOSSARY.md` similarly state that implementation-specific terms or schemas were not supplied, while `cerberus/models.py` and `schemas/` define A-F tags and records. Current documents such as `docs/cerberus-design.md` and `SYSTEM_ARCHITECTURE.md` describe the code.  
Impact: a reader could conclude that no implementation or gate exists, which is false. This is an accuracy and decision-quality risk.  
Recommendation: update the stale documents to the current state, or clearly label them historical/superseded. Add a "current implementation" note and a change log entry. Do not silently overwrite historical records; record the change and its source.

**R-09 — Chronological inventory is incomplete.**  
Area: inventory, traceability.  
Evidence: `CHRONOLOGICAL_INVENTORY.md` lists several components but omits `minimal_service/`, `web/`, `scripts/validate.py`, `setup-cerberus.sh`, `.github/workflows`, `policies/`, `templates/`, `AGENTS.md`, `.kilo/agent/kilocode.md`, `.kilo/skills/jupyter-notebook`, and `.kilo2/plans`. It also marks changes pending four-pillar audit without current test results.  
Impact: the inventory does not support a complete repository map or release trace.  
Recommendation: regenerate the inventory from `git ls-files`, classify every path, include test/archive results, and record the review scope. Use the 139-file archive inventory as a starting point.

**R-10 — Test suite has cleanup and platform gaps.**  
Area: testing, reliability.  
Evidence: the full suite passes with one skip; the minimal-service suite has 8 cleanup errors on Windows from open SQLite connections/temp removal, with a `ResourceWarning`; the empty-directory setup-failure test is skipped on Windows.  
Impact: the suite is not clean on this Windows/Python 3.15 environment, and some failure paths are not exercised.  
Recommendation: ensure server/database shutdown before temp cleanup, wait for worker threads, and add Windows-compatible teardown and setup-failure coverage. Rerun the full suite and record results.

**R-11 — Release and cleanup workflows are narrowly manual but not fully tested.**  
Area: release process, security.  
Evidence: `.github/workflows/release.yml` runs `scripts/validate.py` and a Bash syntax check, but not the unit test suite. `.github/workflows/finish-cerberus.yml` hardcodes a repository, branch, and pull request number and deletes a branch after CI; it is manual and has scoped permissions, but it is a destructive workflow.  
Impact: a release can proceed without the full test suite; the cleanup workflow depends on hardcoded values and human action.  
Recommendation: add the unit/schema checks to the release workflow, keep manual dispatch and scoped permissions, document the hardcoded values and rollback, and require human review before any branch deletion.

### 4.3 Low-Severity and Process Findings

**R-12 — Untracked terminal specifications and gap documents are incomplete or inconsistent.**  
Area: process, documentation.  
Evidence: `git status` shows `docs/terminal-emulator-specification.md`, `docs/terminal-emulator-specification-v1.0-draft2.md`, `docs/axw-gap-003-approval-controls.md`, and `docs/axw-gap-004-land-definition.md` as untracked. The v1.0 terminal spec has misplaced sections (4.1.3 and 4.2–4.4 before section 1), dangling fragments, inconsistent bibliography links, and a "documentation only" claim for an app with no implementation. The draft2 is more coherent but labels itself `1.0-draft2` while its change history includes a `1.0-draft3` formatting pass. `axw-gap-003` has empty sections 2 and 5 and appends step text after the bibliography; `axw-gap-004` is a six-line stub. These files are outside the tracked-only archive.  
Impact: the workspace contains drafts that are not part of the supplied snapshot and should not be treated as approved or complete.  
Recommendation: track one correct version, complete the stubs, remove or clearly mark superseded drafts, fix cross-references, and decide whether to include them in a rebuilt archive. Record the decision and source.

**R-13 — Names, affiliations, and domain context are not independently verified.**  
Area: authority, attribution, accuracy.  
Evidence: repository documents name Nicholas M. Grossi and Caden McCullen / Caden H. McCullen / CadenMcCullenSoftware in different forms. The governance notes state that the supplied excerpts do not independently support those names as command authority. `web/README.md` and `minimal_service/README.md` say the AI supports "the temple's operations."  
Impact: command authority, identity, affiliations, and domain context are asserted in documents but not verified by this review. A role name is not an authentication credential.  
Recommendation: have the authorized people verify names, roles, affiliations, and scope; use roles or identifiers where names are unnecessary; do not treat the names or "temple" statements as verified facts or command authority.

**R-14 — A referenced file is missing.**  
Area: missing documentation.  
Evidence: `docs/ETHICS_RESEARCH_STANDARD.md:170` references `cerberus-research-record.md`; that file is not in the tracked or untracked inventory.  
Impact: one supporting reference is unresolved. The ethics standard itself describes a process and says it is not proof of implementation.  
Recommendation: add the referenced record under `docs/` with its source, date, status, and limitations, or update the reference. Use `docs/specs/` for new specifications if that is the agreed location, and update `docs/agent-cycle.md` or `README.md` only when the workflow or project-wide requirements change.

**R-15 — Smaller validation and configuration gaps.**  
Area: tooling, configuration.  
Evidence:
- `scripts/validate.py` requires a Git repository; the archive is not one, so that check cannot run from the extracted copy. The source-tree check passed.
- `.vscode/settings.json` uses the test pattern `*test.py`, which does not match `test_*.py`.
- `templates/request.md` and `templates/approach.md` include sections such as Working Interpretation, Scope Changes, Relevant Tradeoffs, and Limitations that `scripts/validate.py` does not require.
- `AXIOM_HIVE_V01.md` and `AXIOM_HIVE_SOURCE_ARCHIVE.md` end after headings or a separator; the full source is in `AXIOM_HIVE_WORKFLOW_SOURCE.md`.
- `minimal_service/README.md` says no passing execution result is claimed, while 5 of 13 service tests pass; it also contains the unverified "temple's operations" context.
- External source URLs in `docs/ETHICS_RESEARCH_STANDARD.md` were not fetched or re-verified in this review.  
Impact: small gaps in tooling, discovery, validation coverage, or documentation consistency. They do not by themselves invalidate the archive, but they reduce completeness.  
Recommendation: fix the VS Code pattern, decide whether extra template sections are required, mark stubs or redirects, align the README test claim, and document which external sources were or were not re-verified.

## 5. Positive Observations

- The archive is complete for its stated rule: 139 tracked files, CRC-valid, manifest hashes valid, and it extracts cleanly.
- The extracted copy passes the full `unittest` suite, sample schema validation, and the sample pipeline.
- The code has a real append-only event store, schema validation, a five-step pipeline, a release gate, and a minimal authenticated service; the documentation describes these features in current files.
- The minimal service uses HTTPS-only public-address retrieval, bearer-token authentication, bounded bodies, and database triggers that deny delete/update on research records. It explicitly limits its claims and does not claim multi-tenant or production readiness.
- GitHub workflows use scoped permissions and `persist-credentials: false`; the release workflow does not embed a long-lived token.
- The delivery is non-destructive: no tracked source file was edited, deleted, or moved. The archive is a new folder and does not alter the repository history.

## 6. Missing or Incomplete References

The current files support the following, but do not supply the missing items:

- **Terminal application implementation:** The repository contains a specification draft, not a terminal application. Current files support documenting the requested terminal workflow and gaps; they do not support claims that a terminal app exists or works. Add code and tests, or keep the item documentation-only.
- **Open Factory Spec, cloud hosting, credential handling, retention, and network controls:** These are recorded as gaps in the Axiom Hive workflow and gap register. Current files support the gap register and the specification's unresolved-items structure; they do not supply the missing external documentation. Add the referenced official documents or record a human decision to defer them.
- **`cerberus-research-record.md`:** Referenced by the ethics standard but absent. Add the record with source, date, status, and limitations, or update the reference.
- **`docs/specs/`:** No such directory is present. If new specifications are required, use that path per the working instructions, update `docs/agent-cycle.md` if the workflow changes, and update `README.md` for project-wide requirement changes.

## 7. Recommended Human Decisions

1. Decide whether to fix R-01 through R-04 in code and add regression tests. These affect authorization, persistence, record integrity, and traceability.
2. Decide whether to update the stale documents in R-08 and the inventory in R-09, or label them historical. Preserve original wording and record the change source.
3. Decide how to handle the untracked terminal and gap documents: track one correct version, complete the stubs, and rebuild the archive if they are in scope.
4. Decide whether to include the two untracked terminal specifications in any future delivery. The current archive is tracked-only by agreement.
5. Rerun the full suite after any test-harness or code changes. The current full suite is not clean on Windows because of the 8 service-test cleanup errors.
6. Treat the archive as an analytical snapshot. Do not use it as a release approval, legal determination, or proof of security or compliance.

## 8. Archive Contents and Verification

- Archive: `supplied-codebase/Workforce-Spec-codebase-2026-12-22.zip`
- Archive SHA-256: `65fdfe2464f417e47c6e2d85d26d3570a4614da9fc737db129cdfc6ecdd61847`
- Manifest: `supplied-codebase/MANIFEST.sha256` (140 lines: 139 file hashes plus the archive hash)
- Build information: `supplied-codebase/BUILDINFO.txt`
- Included: 139 tracked files, 738,272 bytes.
- Excluded: 23 tracked files (17 generated caches, 5 `.kilo/plans`, 1 `.kilo2/plans`), plus untracked non-ignored files at build time.
- Extraction was tested in a temporary directory outside the repository; the temporary directory was removed afterward.
- The archive contains no `.git` directory and is not a Git repository.

## 9. Limitations and Assumptions

- The review uses Python 3.15.3 on Windows 11. Other Python or operating-system versions may produce different test results.
- The 8 service-test cleanup errors may be environment-specific. They are reproducible in this environment but do not by themselves prove a production failure.
- External URLs and claims in the documents were not fetched or independently re-verified. The review relies on the supplied repository content.
- Names, roles, affiliations, and the "temple's operations" context were not independently verified.
- The archive is a point-in-time snapshot. Files created after the build, including later untracked drafts, are not included.
- The review does not assess legal validity, ownership, asset protection, financial rights, or regulatory compliance.
- The review does not approve any design, release, or code generation. Those decisions remain with authorized humans.

## 10. Conclusion

The requested code base has been supplied as a verified tracked-file archive, and the repository has been reviewed for structure, behavior, tests, documentation, and process. The archive and manifest are internally consistent, and the extracted copy passes the main test suite and sample schema/pipeline checks.

The review also identified high-severity control gaps in the release gate, snapshot round trip, correction rules, and pipeline field preservation. These should be addressed and regression-tested by a human-approved change before the system is relied on for release or code-generation decisions. The current report is analytical support, not approval.

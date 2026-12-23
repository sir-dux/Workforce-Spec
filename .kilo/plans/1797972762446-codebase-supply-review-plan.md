# Codebase Supply and Full Review — Workforce Spec

**Goal:** Review every tracked file in the Workforce Spec repository, then deliver a non-destructive ZIP archive of the tracked source plus a written review report. The administrator remains the decision-maker. No source edits, commits, branches, or destructive actions.

**Repository:** `C:\Users\College Worksplace\OneDrive\Desktop\Workforce Spec`
**HEAD:** `16b9ef40b6f23df60df13a676cb763462fd2db27`
**Working tree:** clean. Ignored `__pycache__` files exist. No untracked non-ignored files were found.

## Context

The repository contains a standard-library Python `cerberus` package, a `unittest` suite, Draft 2020-12 JSON Schemas, a minimal HTTP service, a small web app, GitHub Actions workflows, workspace skills, templates, policies, and extensive governance documentation. Generated `__pycache__` files are tracked in some places, and `.kilo/plans` plus `.kilo2/plans` contain planning artifacts.

## Decisions

- Build the archive from `git ls-files` so the contents match tracked files, not every file on disk.
- Include documentation, schemas, tests, web assets, the minimal service, skills, CI configs, templates, and policies.
- Exclude `.git`, `__pycache__/**`, `*.pyc`, `.kilo/plans/**`, `.kilo2/**`, and the delivery folder itself.
- Delivery folder: `supplied-codebase/` at the repository root.
- Delivery files: `Workforce-Spec-codebase-2026-12-22.zip`, `MANIFEST.sha256`, `BUILDINFO.txt`, and `REVIEW.md`.
- The ZIP contains repository files at its root. The manifest and report sit outside the ZIP.
- Do not clean, delete, move, or modify any tracked file as part of this task.

## Steps

1. **Preflight**
   - Record HEAD, full status including ignored files, Python version, available archive/extract tools, tracked file count, and total tracked size.
   - Check for untracked non-ignored files and any ignored files that might be needed; report them but do not include them without new direction.
   - Create `supplied-codebase/` as a new folder.

2. **Inventory**
   - Produce the complete tracked-file list and classify every path as source, test, schema, policy, template, documentation, configuration/CI, skill, generated artifact, or planning artifact.
   - Record counts by category and total size.
   - Read every non-binary tracked file. Inspect JSON, notebook, and schema files structurally. Record any unreadable or binary file and why it was not read.
   - Keep a coverage appendix mapping each reviewed path to its status: reviewed, not applicable, binary, or excluded with reason.

3. **Review passes**
   - **CERBERUS code:** review `models`, `store`, `pipeline`, `cli`, `gate`, `records`, `provenance`, `verification`, `schema_validator`, `review_package`, and `hypotheses` for correctness, error handling, file I/O, security, and test coverage.
   - **Service and web:** review `minimal_service`, `web`, and `scripts/validate.py` for request handling, timeouts, input validation, static assets, and deployment configuration.
   - **Checks:** run `scripts/validate.py`, the full `unittest` suite, the minimal-service tests, the sample schema validation, and the sample pipeline. Run `bash -n setup-cerberus.sh` if bash is available. Record exact commands, Python version, results, skips, and failures.
   - **Documentation:** check internal links, cross-references, version/date consistency, status labels such as draft versus audited, and unsupported claims. Do not treat documentation as proof that code or claims are correct.
   - **Security, privacy, fairness, and accuracy:** scan for secrets or credentials, hardcoded secrets, external network calls, path traversal, command injection, and overly permissive workflow permissions. Apply the repository's stated four-pillar audit and record evidence for each finding.
   - **Hygiene:** list tracked `__pycache__`, duplicated planning folders, placeholder clone URLs, and stale status claims as recommendations. Do not fix them.

4. **Build the archive**
   - Stage all tracked files except the documented exclusions into a staging folder, preserving paths.
   - Create the ZIP from the staged folder.
   - Generate `MANIFEST.sha256` with SHA-256 hashes for every ZIP member and for the ZIP itself.
   - Generate `BUILDINFO.txt` with HEAD, commit date, build date, tool versions, file count, total bytes, exclusion list, and a note that ignored or untracked files are not included.

5. **Verify**
   - Compare the ZIP listing to the expected tracked-minus-exclusions list. Confirm no missing or extra paths.
   - Verify every member hash and the ZIP hash against the manifest.
   - Extract the ZIP to a temporary directory outside the repository and run the same checks from the extracted copy.
   - Confirm `git status` shows no modified or deleted tracked files; only new untracked delivery files should appear.
   - If any check fails, stop and report the failure. Do not claim success or work around it silently.

6. **Write `REVIEW.md`**
   - Include scope, method, environment, inventory summary, test and validation results, findings by severity with evidence and file references, assumptions and limitations, cleanup recommendations, and archive verification results.
   - Include the coverage appendix or a clear summary of unreviewed or excluded files.
   - State explicitly that no source files were changed and that the report is for administrator review, not a release, legal, or compliance certification.
   - If a secret is found, stop before including it, report the location and risk, and recommend human review. Do not redact or commit around it silently.

7. **Final response**
   - Cite the ZIP, manifest, build info, and report paths.
   - Summarize pass/fail results, key findings, and any unresolved decisions or recommendations.
   - Do not claim human approval or that the code base is legally valid, protected, or fully secure.

## Acceptance Criteria

- The archive contains every expected tracked file except documented exclusions, with no unexpected files.
- Manifest and archive hashes match; the archive extracts cleanly.
- The extracted copy passes the same checks, or any environmental differences are documented.
- No tracked source file is modified, deleted, or moved; only new delivery files are added.
- `REVIEW.md` covers every file category and every reviewed non-binary file, with unreadable or excluded files explicitly listed.
- No secrets or credentials are included. If any are found, the task stops and escalates before delivery.

## Risks and Mitigations

- **Windows/OneDrive path length or file locks:** stage in a short temp path, use an available ZIP tool, and verify extraction. If blocked, stop and report.
- **Python version differences:** record the actual version and note the documented 3.11+ requirement.
- **Tests writing cache files:** run tests from the extracted temporary copy, not the source tree, to avoid modifying it.
- **Large documentation review:** use the coverage appendix so completeness is evidenced rather than assumed.
- **Archive tool limitations:** verify ZIP integrity and contents; fall back only with a working tool and re-verify.

## Out of Scope

- No cleanup of tracked `__pycache__` or duplicate planning folders.
- No git history archive.
- No source changes, commits, branches, tags, or releases.
- No external deployment, factual, legal, or compliance certification, or broad penetration testing.
- No claim of human approval.

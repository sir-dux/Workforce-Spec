# Implementation Plan

## Overview

## Implementation Order

### Phase 1: Foundation (Weeks 1-2)

1. Verify all existing CERBERUS modules are importable and functional
2. Run existing test suite to establish baseline
3. Confirm JSON schema files are valid and accessible
4. Test validate-record, verify, and pipeline commands exit with code 0

### Phase 2: Pipeline Integration (Weeks 3-4)

1. Ensure FiveStepPipeline.run() properly integrates all five stages
2. Verify each stage (SELECT, APPLY, CONFIGURE, STRUCTURE, GENERATE) runs
      continuous verification
3. Test pipeline halts when any stage fails verification
4. Confirm pipeline completes with `continuous_verification_passed: true` when all
      stages pass

### Phase 3: Gate Mechanisms (Weeks 5-6)

1. Test ReleaseGate.evaluate() with analytical outputs
2. Verify four-pillar audit (Safety, Privacy, Fairness, Accuracy) checks
3. Validate authorization against a store-recorded, decision-bound approval with
      decision-level approver/approval record, role, separation-of-duties, and
      timestamp checks; reject self-reported or unbound approvals
4. Confirm code_generation_ready only sets True when all gates pass

### Phase 4: Documentation & Role-Based Guides (Weeks 7-8)

1. Update BEGINNER_DOCUMENTATION_GUIDE.md with evidence-first learning path
2. Ensure role-based guidance for users, customers, engineers, administrators
3. Document A-F classification and structuring tag usage
4. Create code examples demonstrating pipeline usage and gate evaluation

### Phase 5: Integration & Review (Weeks 9-10)

1. Run full pipeline end-to-end with sample data
2. Verify release separation is maintained throughout
3. Confirm all documented continuous verification checks pass at each step; the
      current implementation enforces six, and the two additional checks require
      implementation and tests
4. Review with administrator for approval before release
5. Document any unresolved items or next steps

## Testing

### Test File Requirements

- Existing `tests/` unittest suite should continue to pass
- Validate pipeline exit codes: `0` when `completed: true` (or `passed: true`)
- Validate gate check exit codes: `0` when governance rules satisfied
- Confirm unresolved hypotheses and provisional assumptions remain clearly
      separated from `confirmed_findings`
- Never mark release `approved_release` or `code_generation_ready: true` without a
      store-recorded approval bound to the decision/release and verified against
      role and separation-of-duties rules

### Existing Test Modifications

- Review `tests/` directory for CERBERUS pipeline tests
- Ensure test payloads follow the structured format: topic_id, definitions,
      vocabulary_map, items, hypotheses, requirements, decisions
- Validate that test cases cover all five pipeline stages with proper verification
- Check that test cases exercise the human authorization gate mechanism

### Validation Strategies

1. Run `python -m cerberus validate-record --schema schemas/af-pipeline-record.schema.json
      --input .agents/skills/cerberus/examples/sample-session.json`
2. Run `python -m cerberus verify --step structure --input
      .agents/skills/cerberus/examples/sample-session.json`
3. Run `python -m cerberus pipeline --input
      .agents/skills/cerberus/examples/sample-session.json`
4. Run `python -m cerberus check-gate --input <gate_payload.json>`
5. Verify all exit codes are 0 and appropriate success flags are true
6. Confirm all documented continuous verification checks pass at each pipeline
      stage; flag the two additional checks if they remain unimplemented
7. Ensure release separation is maintained: analytical_advisory outputs separate
      from approved_release packages

## Dependencies

### Existing Dependencies (no changes needed)

- Python 3.11+ standard library
- `dataclasses` for model definitions
- `enum` for type-safe enumerations
- `json` for JSONL event log serialization
- `tempfile` for atomic snapshot writes
- `pathlib` for path operations
- `re` for vocabulary mapping patterns

### No New Packages Required

All dependencies are already available in the environment. The CERBERUS package
uses only Python standard library modules.

### Integration Requirements

- Ensure `.agents/skills/cerberus/SKILL.md` references align with implemented functionality
- Maintain compatibility with existing JSON schemas in `schemas/` directory
- Keep governance store JSONL format consistent for event append operations
- Enforce store-recorded, decision-bound authorization with decision-level
      approver/approval records and separation-of-duties checks in all release
      paths; reject self-reported or unbound approvals

## Classes

### Already Existing Classes (no modification needed)

1. **`FiveStepPipeline`** (pipeline.py) - Executes SELECT → APPLY → CONFIGURE →
      STRUCTURE → GENERATE with per-step continuous verification checks

2. **`PipelineResult`** (pipeline.py) - Complete execution result across the
      five-step pipeline with completed, halted_at_step,
      continuous_verification_passed, stages, provenance, and analytical_output

3. **`PipelineStageResult`** (pipeline.py) - Captured state and continuous
      verification report for one pipeline step with step, verification, and data

4. **`ReleaseGate`** (gate.py) - Enforces separation between advisory analytical
      outputs and authorized human releases

5. **`GateEvaluation`** (gate.py) - Result of evaluating release separation, audit
      pillars, and human authorization

6. **`ContinuousVerifier`** (verification.py) - Runs the currently implemented six
      checks at every step; the documented workflow includes eight, with two
      additional checks requiring implementation

7. **`VerificationReport`** (verification.py) - Summary of the currently implemented
      six continuous verification checks for a workflow step; the documented
      workflow includes eight

8. **`VerificationFinding`** (verification.py) - Single check failure or
      observation identified during verification

9. **`EvidenceStatus`** (models.py) - Epistemic status labels for statements and
      evidence

10. **`EpistemicType`** (models.py) - Distinctions between source material, findings,
      interpretations, hypotheses, and advice

11. **`AFTag`** (models.py) - Six-tier A-F governance taxonomy tags assigning one
      primary category per item

12. **`StructuringTag`** (models.py) - Four-tier a-d information-structuring tags
      plus an UNRESOLVED state

13. **`ApprovalStatus`** (models.py) - Human approval states for requirement records

14. **`DecisionStatus`** (models.py) - Lifecycle states for decision records

15. **`ReleaseState`** (models.py) - Separation between advisory analytical outputs
      and authorized releases

16. **`ApproverRole`** (models.py) - Recognized human authorization roles

17. **`ProvenanceEntry`** (models.py) - Immutable chronological provenance record
      keeping original wording separate

18. **`HypothesisEntry`** (models.py) - Competing hypothesis entry retaining
      supporting and non-supporting evidence

19. **`ApprovalRecord`** (models.py) - Recorded human approval metadata for a
      requirement or decision

20. **`StatementRecord`** (models.py) - Append-oriented statement record preserving
      exact wording and sequence order

21. **`QuestionRecord`** (models.py) - Ambiguity-register question record tracking
      open, answered, and deferred questions

22. **`RequirementRecord`** (models.py) - Operational requirement record preserving
      original wording and traceability

23. **`DecisionRecord`** (models.py) - Operational decision record tracking
      alternatives, risks, and code readiness

### No New Classes Required

All required classes already exist in the codebase. The implementation focuses on
proper integration and usage of existing classes through the pipeline.

## Functions

### New Functions

1. **`normalize_af_tag(raw: str | AFTag) -> AFTag`** (already exists in models.py)
   - Normalize a single-letter or paired A-F tag string into an AFTag enum
   - Used during CONFIGURE step to assign primary governance tags

2. **`normalize_structuring_tag(raw: str | StructuringTag) -> StructuringTag`** (already exists in models.py)
   - Normalize an a-d structuring tag string without mixing with A/a-F/f governance tags
   - Available for structuring-tag normalization; the current pipeline does not
      call it in CONFIGURE. Add explicit assignment/normalization and a test if
      structuring tags are required

3. **`validate_requirement_record(record: RequirementRecord) -> list[str]`** (already exists in records.py)
   - Validate required fields and separation rules on a RequirementRecord
   - Checks that confirmed, pending requirements have verification_method; broadening
      to approved confirmed requirements is a separate enhancement

4. **`validate_decision_record(record: DecisionRecord, requirements_by_id: dict) -> list[str]`** (already exists in records.py)
   - Validate a DecisionRecord including alternatives, risks, and code-generation readiness
   - Ensures code_generation_ready requires approved status and documented alternatives

5. **`ContinuousVerifier.verify_items(step: str, items: Sequence[dict]) -> VerificationReport`** (already exists in verification.py)
   - Verify every item at the given workflow step across the documented checks:
      authority, evidence, impact, emotional_neutrality, supportiveness,
      non_escalation, AI_Role, and family/child. The current implementation
      enforces six; the two additional checks require implementation and tests
      before full compliance

6. **`ContinuousVerifier.verify_text(step: str, text: str, item_id: str, source: str, evidence_status: str) -> VerificationReport`** (already exists in verification.py)
   - Convenience wrapper to verify a single text block

7. **`GateEvaluation`** (see Classes item 5) - frozen dataclass result of evaluating
      release separation, audit pillars, and human authorization; use `to_dict()`
      for serialization

8. **`ReleaseGate.evaluate(...) -> GateEvaluation`** (already exists in gate.py;
      see Classes item 4)
   - Evaluates release separation, audit pillars, and authorization; returns a
      `GateEvaluation`

### Modified Functions

1. **`FiveStepPipeline.run(payload: dict) -> PipelineResult`** (in pipeline.py)
   - Enhanced to ensure proper integration of all five stages with continuous
      verification
   - Each stage runs verification checks, and pipeline halts if any stage fails
   - Final output includes analytical_output with release_state,
      confirmed_findings, open_and_provisional_items

2. **`FiveStepPipeline._step_select(raw_items, definitions, ledger) -> tuple`** (in pipeline.py)
   - SELECT step: validates items have required fields (id, timestamp, source,
      original_wording)
   - Records provenance entries and identifies unresolved terms
   - Returns selected items and unresolved terms list

3. **`FiveStepPipeline._step_apply(selected_items, vocabulary_map) -> list`** (in pipeline.py)
   - APPLY step: applies vocabulary mapping to original wording
   - Tracks vocabulary changes for audit trail

4. **`FiveStepPipeline._step_configure(applied_items) -> list`** (in pipeline.py)
   - CONFIGURE step: assigns exactly one primary A-F tag per item
   - Normalizes tags using normalize_af_tag function
   - Ensures each item has required af_tag

5. **`FiveStepPipeline._step_structure(topic_id, configured_items, raw_hypotheses, raw_requirements, raw_decisions) -> tuple`** (in pipeline.py)
   - STRUCTURE step: buckets items by primary A-F tag
   - Adds HypothesisEntry objects to registry from raw hypotheses
   - Creates RequirementRecord objects from raw requirements with validation,
      passing through conflicts, evidence_references, source_statement_ids, and
      approval_record
   - Creates DecisionRecord objects from raw decisions with validation, passing
      through authorized_approver, approval_method, and approval_record
   - Add round-trip/golden tests to confirm no supported traceability or approval
      fields are dropped
   - Returns structured buckets, hypothesis comparison, record errors, req_dicts,
      dec_dicts

6. **`FiveStepPipeline._step_generate(topic_id, configured_items, structured_buckets, unresolved_terms, hypothesis_summary, req_dicts, dec_dicts) -> dict`** (in pipeline.py)
   - GENERATE step: separates confirmed_findings from open_and_provisional items
   - Returns analytical_output with release_state set to analytical_advisory
   - Sets requires_human_authorization=True and
      unresolved_hypotheses_excluded_from_conclusions=True

### Removed Functions

- None identified (all existing functions preserved for backward compatibility)

## Files

### New Files

- `implementation_plan.md` - This implementation plan document

### Existing Files to Modify

- `cerberus/models.py` - Add any missing enum values or normalization helpers
- `cerberus/gate.py` - Enhance ReleaseGate evaluation with additional checks
- `cerberus/pipeline.py` - Ensure FiveStepPipeline integrates all verification and
      governance features
- `cerberus/verification.py` - Continuousverifier currently implemented six-check
      framework; the documented workflow includes eight checks, with two additional
      checks requiring implementation
- `cerberus/store.py` - Governancestore append-only event log operations
- `cerberus/records.py` - Record validators for requirement and decision records
- `README.md` - Update status and add implementation notes
- `AGENTS.md` - Update governance role references
- `docs/README.md` - Add CERBERUS pipeline documentation reference
- `BEGINNER_DOCUMENTATION_GUIDE.md` - Document beginner-friendly learning path
- `JSON_SCHEMAS_BASE.md` - Update schema definitions
- `SPEC_REPORT.md` - Add implementation tracking

### Files to Delete/Move

- None identified

### Configuration Updates

- Update any schema references to ensure A-F tag normalization works correctly
- Ensure governance store path configurations are consistent

## Types

### EvidenceStatus Enum

- `CONFIRMED = "confirmed"` - Verified with traceable source
- `PROPOSED = "proposed"` - Initial suggestion requiring validation
- `ASSUMED = "assumed"` - Assumed for reasoning, marked as such
- `DISPUTED = "disputed"` - Challenged with counter-evidence
- `UNRESOLVED = "unresolved"` - Not yet determined

### EpistemicType Enum

- `SOURCE_MATERIAL = "source_material"` - Original published claims
- `VERIFIED_FINDING = "verified_finding"` - Directly verified observations
- `INTERPRETATION = "interpretation"` - Analysis of findings
- `HYPOTHESIS = "hypothesis"` - Competing explanations with evidence
- `RECOMMENDATION = "recommendation"` - Actionable advice

### AFTag Enum (A-F Governance Taxonomy)

- `A = "A/a"` - Initial topic and primary scope
- `B = "B/b"` - Dependencies
- `C = "C/c"` - Continuation and detail
- `D = "D/d"` - Referenced baseline
- `E = "E/e"` - Consolidation and comparison
- `F = "F/f"` - Resolution and human authorization

### StructuringTag Enum (a-d Information Structuring)

- `A = "a"` - Initial topic introduction
- `B = "b"` - Related topic continuation
- `C = "c"` - Referenced information
- `D = "d"` - Past-turn topics without output
- `UNRESOLVED = "unresolved"` - Unprocessed items

### ApprovalStatus Enum

- `PENDING = "pending"` - Awaiting review
- `ADMIN_APPROVED = "admin_approved"` - Administrator authorized
- `REJECTED = "rejected"` - Declined
- `DEFERRED = "deferred"` - Postponed

### DecisionStatus Enum

- `PROPOSED = "proposed"` - Under consideration
- `APPROVED = "approved"` - Authorized for implementation
- `REJECTED = "rejected"` - Not approved
- `DEFERRED = "deferred"` - Postponed

### ReleaseState Enum

- `ANALYTICAL_ADVISORY = "analytical_advisory"` - Advisory output, requires human authorization
- `APPROVED_RELEASE = "approved_release"` - Authorized release package
- `REJECTED = "rejected"` - Rejected release

### ApproverRole Enum

- `ADMINISTRATOR = "administrator"` - Final design and approval authority
- `COMMANDER_LEADERSHIP = "commander_leadership"` - Military/leadership role (not for AI)

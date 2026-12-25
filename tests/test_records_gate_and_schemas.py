"""Tests for operational records, human release gate, JSON schemas, and CLI."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

from cerberus import (
    ApprovalStatus,
    DecisionRecord,
    DecisionStatus,
    EpistemicType,
    EvidenceStatus,
    ReleaseGate,
    ReleaseState,
    RequirementRecord,
    load_schema,
    validate_decision_record,
    validate_instance,
)

_REPO_ROOT = Path(__file__).resolve().parents[1]
_SCHEMAS_DIR = _REPO_ROOT / "schemas"
_SAMPLE_SESSION = _REPO_ROOT / ".agents" / "skills" / "cerberus" / "examples" / "sample-session.json"
_SKILL_TOOL = _REPO_ROOT / ".agents" / "skills" / "cerberus" / "scripts" / "cerberus_tool.py"


class OperationalRecordsAndGateTests(unittest.TestCase):
    """Verify requirement/decision checks and release separation gate."""

    def test_blocks_code_generation_ready_when_requirements_unresolved(self) -> None:
        req = RequirementRecord(
            identifier="FR-1",
            original_wording="Define benchmarks.",
            source="Brief",
            date="2026-12-21",
            organized_statement="Benchmarks must be measurable.",
            separate_interpretation="Pending threshold.",
            evidence_status=EvidenceStatus.UNRESOLVED,
            epistemic_type=EpistemicType.HYPOTHESIS,
            rationale="Needed before build.",
            approval_status=ApprovalStatus.PENDING,
        )
        decision = DecisionRecord(
            identifier="DR-1",
            statement="Proceed to code generation.",
            status=DecisionStatus.APPROVED,
            linked_requirements=["FR-1"],
            rationale="Build readiness check.",
            alternatives_considered=["Defer code generation"],
            reasons_not_selected="Testing blocker detection.",
            risks_identified=["Missing benchmark"],
            mitigations="Keep pending until approved.",
            owner="Administrator",
            approval_date="2026-12-21",
            code_generation_ready=True,
        )

        errors = validate_decision_record(decision, {"FR-1": req})
        self.assertTrue(errors)

    def test_release_gate_requires_human_auth_and_four_pillars(self) -> None:
        analytical_output = {
            "continuous_verification_passed": True,
            "unresolved_hypotheses_excluded_from_conclusions": True,
            "confirmed_findings": [
                {"id": "src-001", "evidence_status": "confirmed"}
            ],
        }
        pillars = {
            "Safety": "Pass",
            "Privacy": "Pass",
            "Fairness": "Pass",
            "Accuracy": "Pass",
        }
        decision = DecisionRecord(
            identifier="DR-1",
            statement="Approve Python stdlib implementation.",
            status=DecisionStatus.APPROVED,
            linked_requirements=["FR-1"],
            rationale="Zero third-party dependencies.",
            alternatives_considered=["Docs only"],
            reasons_not_selected="Executable validation needed.",
            risks_identified=["Subset validator scope"],
            mitigations="Cover all schema rules with unit tests.",
            owner="Administrator",
            approval_date="2026-12-21",
            code_generation_ready=True,
        )

        gate = ReleaseGate()
        denied = gate.evaluate(analytical_output, pillars, None, [decision])
        self.assertFalse(denied.approved)
        self.assertEqual(denied.release_state, ReleaseState.ANALYTICAL_ADVISORY)
        self.assertFalse(denied.code_generation_ready)

        approved = gate.evaluate(
            analytical_output,
            pillars,
            {
                "authorized": True,
                "approver_name": "Administrator",
                "approver_role": "administrator",
                "timestamp": "2026-12-21T15:10:00Z",
            },
            [decision],
        )
        self.assertTrue(approved.approved)
        self.assertEqual(approved.release_state, ReleaseState.APPROVED_RELEASE)
        self.assertTrue(approved.code_generation_ready)


class SchemaAndCliTests(unittest.TestCase):
    """Verify Draft 2020-12 JSON schemas and CLI/skill execution."""

    def test_governance_workflow_schema_validates_supplied_fields(self) -> None:
        schema = load_schema(_SCHEMAS_DIR / "governance-workflow-record.schema.json")
        record = {
            "authority": "Administrator",
            "workflow_gate": "research_authorization",
            "gate_status": "checked",
            "content_tag": "A",
            "workflow_state": "Awaiting Approval",
            "gate_decision": "ask",
            "structured_error": {
                "error_type": "missing_input",
                "location": "requirements",
                "cause": "A required detail was not supplied.",
                "impact": "The next gate cannot be evaluated.",
                "recovery_action": "human review",
            },
        }
        self.assertEqual(validate_instance(record, schema), [])

        record["workflow_gate"] = "lifecycle"
        self.assertEqual(validate_instance(record, schema), [])

    def test_governance_workflow_schema_rejects_unsupported_values(self) -> None:
        schema = load_schema(_SCHEMAS_DIR / "governance-workflow-record.schema.json")
        base_record = {
            "authority": "Administrator",
            "workflow_gate": "research_authorization",
            "gate_status": "checked",
            "content_tag": "A",
            "workflow_state": "Ready",
            "gate_decision": "allow",
        }
        invalid_values = {
            "workflow_gate": "planning",
            "gate_status": "started",
            "content_tag": "G",
            "workflow_state": "In Review",
            "gate_decision": "approve",
        }
        for field, value in invalid_values.items():
            with self.subTest(field=field):
                record = dict(base_record)
                record[field] = value
                errors = validate_instance(record, schema)
                self.assertTrue(any(f"$.{field}:" in error for error in errors))

        record = dict(base_record)
        record["structured_error"] = {
            "error_type": "missing_input",
            "location": "requirements",
            "impact": "The next gate cannot be evaluated.",
            "recovery_action": "human review",
        }
        errors = validate_instance(record, schema)
        self.assertTrue(any("$.structured_error" in error and "cause" in error for error in errors))

        record["structured_error"]["cause"] = "A required detail was not supplied."
        record["structured_error"]["recovery_action"] = "continue"
        errors = validate_instance(record, schema)
        self.assertTrue(any("recovery_action" in error for error in errors))

    def test_all_schemas_validate_valid_and_reject_invalid_instances(self) -> None:
        with _SAMPLE_SESSION.open("r", encoding="utf-8") as handle:
            sample = json.load(handle)

        pipeline_schema = load_schema(_SCHEMAS_DIR / "af-pipeline-record.schema.json")
        self.assertEqual(validate_instance(sample, pipeline_schema), [])

        hypothesis_schema = load_schema(_SCHEMAS_DIR / "hypothesis-record.schema.json")
        self.assertEqual(validate_instance(sample["hypotheses"][0], hypothesis_schema), [])

        req_schema = load_schema(_SCHEMAS_DIR / "requirement-record.schema.json")
        self.assertEqual(validate_instance(sample["requirements"][0], req_schema), [])

        dec_schema = load_schema(_SCHEMAS_DIR / "decision-record.schema.json")
        self.assertEqual(validate_instance(sample["decisions"][0], dec_schema), [])

        prov_schema = load_schema(_SCHEMAS_DIR / "provenance-entry.schema.json")
        prov_instance = {
            "entry_id": "src-001",
            "timestamp": "2026-12-21T15:00:00Z",
            "source": "Administrator brief",
            "original_wording": "Preserve source material.",
            "separate_interpretation": "Keep raw text untouched.",
            "evidence_status": "confirmed",
            "epistemic_type": "verified_finding",
            "parent_ids": [],
            "af_tag": "A/a",
        }
        self.assertEqual(validate_instance(prov_instance, prov_schema), [])

        gate_schema = load_schema(_SCHEMAS_DIR / "release-gate.schema.json")
        gate_instance = {
            "package_id": "pkg-001",
            "release_state": "approved_release",
            "four_pillar_audit": {
                "Safety": "Pass",
                "Privacy": "Pass",
                "Fairness": "Pass",
                "Accuracy": "Pass",
            },
            "continuous_verification_passed": True,
            "unresolved_hypotheses_excluded_from_conclusions": True,
            "code_generation_ready": True,
            "human_authorization": {
                "authorized": True,
                "approver_name": "Administrator",
                "approver_role": "administrator",
                "timestamp": "2026-12-21T15:10:00Z",
            },
        }
        self.assertEqual(validate_instance(gate_instance, gate_schema), [])

        # Invalid instance check
        bad_gate = dict(gate_instance)
        bad_gate["release_state"] = "unknown_state"
        self.assertTrue(validate_instance(bad_gate, gate_schema))

    def test_cli_and_skill_tool_execute_successfully(self) -> None:
        cmd_pipeline = subprocess.run(
            [sys.executable, "-m", "cerberus", "pipeline", "--input", str(_SAMPLE_SESSION)],
            cwd=_REPO_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(cmd_pipeline.returncode, 0, msg=cmd_pipeline.stderr)
        parsed = json.loads(cmd_pipeline.stdout)
        self.assertTrue(parsed["completed"])

        cmd_skill = subprocess.run(
            [sys.executable, str(_SKILL_TOOL), "verify", "--step", "structure", "--input", str(_SAMPLE_SESSION)],
            cwd=_REPO_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(cmd_skill.returncode, 0, msg=cmd_skill.stderr)
        verified = json.loads(cmd_skill.stdout)
        self.assertTrue(verified["passed"])


if __name__ == "__main__":
    unittest.main()

"""Tests for the governance store, review package, and Stage 1-5 workflow."""

from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path

from cerberus import (
    AFTag,
    ApprovalRecord,
    ApprovalStatus,
    DecisionRecord,
    DecisionStatus,
    EvidenceStatus,
    EpistemicType,
    GovernanceStore,
    QuestionStatus,
    ReleaseGate,
    ReleaseState,
    RequirementRecord,
    StructuringTag,
    validate_decision_record,
)
from cerberus.review_package import build_review_package

_REPO_ROOT = Path(__file__).resolve().parents[1]


class GovernanceStoreTests(unittest.TestCase):
    """Creation, retrieval, append-only updates, and round-trip fidelity."""

    def _temp_store(self, suffix: str = ".jsonl") -> str:
        fd, path = tempfile.mkstemp(suffix=suffix, prefix="cerberus-test-")
        os.close(fd)
        return path

    def test_add_and_retrieve_statement_preserves_original_wording(self) -> None:
        path = self._temp_store()
        try:
            store = GovernanceStore(path)
            stmt = store.add_statement(
                identifier="ST-1",
                original_wording="The system shall record statements verbatim.",
                source="Administrator brief",
                timestamp="2026-12-21T10:00:00Z",
                structuring_tag="a",
                af_tag="A/a",
                tag_rationale="Capture requirement.",
                related_ids=("Q-1",),
                evidence_references=("EV-1",),
                status="proposed",
            )
            self.assertEqual(stmt.identifier, "ST-1")
            self.assertEqual(stmt.sequence_number, 1)
            self.assertEqual(
                stmt.original_wording, "The system shall record statements verbatim."
            )
            self.assertEqual(stmt.structuring_tag, StructuringTag.A)
            self.assertEqual(stmt.af_tag, AFTag.A)
            self.assertEqual(stmt.tag_rationale, "Capture requirement.")
            self.assertEqual(stmt.related_ids, ("Q-1",))
            self.assertEqual(stmt.evidence_references, ("EV-1",))

            fetched = store.get_statement("ST-1")
            self.assertEqual(fetched.original_wording, stmt.original_wording)
        finally:
            os.unlink(path)

    def test_timestamps_tie_preserve_sequence_number_order(self) -> None:
        path = self._temp_store()
        try:
            store = GovernanceStore(path)
            ts = "2026-12-21T10:00:00Z"
            s1 = store.add_statement(
                identifier="ST-1", original_wording="first", source="s", timestamp=ts
            )
            s2 = store.add_statement(
                identifier="ST-2", original_wording="second", source="s", timestamp=ts
            )
            s3 = store.add_statement(
                identifier="ST-3", original_wording="third", source="s", timestamp=ts
            )
            statements = store.statements()
            self.assertEqual([s.identifier for s in statements], ["ST-1", "ST-2", "ST-3"])
            self.assertEqual([s.sequence_number for s in statements], [1, 2, 3])
            self.assertEqual(s1.sequence_number, 1)
            self.assertEqual(s2.sequence_number, 2)
            self.assertEqual(s3.sequence_number, 3)
        finally:
            os.unlink(path)

    def test_duplicate_statement_identifier_rejected(self) -> None:
        path = self._temp_store()
        try:
            store = GovernanceStore(path)
            store.add_statement(
                identifier="ST-1", original_wording="one", source="s", timestamp="2026-12-21T10:00:00Z"
            )
            with self.assertRaises(ValueError):
                store.add_statement(
                    identifier="ST-1", original_wording="two", source="s", timestamp="2026-12-21T11:00:00Z"
                )
        finally:
            os.unlink(path)

    def test_correction_appends_without_erasing_original_wording(self) -> None:
        path = self._temp_store()
        try:
            store = GovernanceStore(path)
            store.add_statement(
                identifier="ST-1",
                original_wording="original wording stays",
                source="s",
                timestamp="2026-12-21T10:00:00Z",
            )
            store.correct_statement(
                target_id="ST-1",
                field="organized_statement",
                new_value="organized version",
                reason="typo fix",
                actor="admin",
            )
            stmt = store.get_statement("ST-1")
            self.assertEqual(stmt.original_wording, "original wording stays")
            self.assertEqual(len(stmt.change_history), 1)
            self.assertEqual(stmt.change_history[0]["change_type"], "correction")
            self.assertEqual(stmt.change_history[0]["reason"], "typo fix")
            # The raw event log still has both lines; nothing overwritten.
            with open(path, "r", encoding="utf-8") as handle:
                lines = [line for line in handle if line.strip()]
            self.assertEqual(len(lines), 2)
        finally:
            os.unlink(path)

    def test_correction_of_original_wording_rejected(self) -> None:
        path = self._temp_store()
        try:
            store = GovernanceStore(path)
            store.add_statement(
                identifier="ST-1", original_wording="keep me", source="s", timestamp="2026-12-21T10:00:00Z"
            )
            with self.assertRaises(ValueError):
                store.correct_statement(
                    target_id="ST-1",
                    field="original_wording",
                    new_value="changed",
                    reason="nope",
                )
        finally:
            os.unlink(path)

    def test_retag_keeps_structuring_separate_from_governance(self) -> None:
        path = self._temp_store()
        try:
            store = GovernanceStore(path)
            store.add_statement(
                identifier="ST-1",
                original_wording="tag me",
                source="s",
                timestamp="2026-12-21T10:00:00Z",
                structuring_tag="a",
                af_tag="A/a",
            )
            store.retag_statement(
                target_id="ST-1",
                structuring_tag="b",
                af_tag="B/b",
                tag_rationale="refined structuring",
                reason="admin review",
            )
            stmt = store.get_statement("ST-1")
            self.assertEqual(stmt.structuring_tag, StructuringTag.B)
            self.assertEqual(stmt.af_tag, AFTag.B)
            self.assertEqual(stmt.tag_rationale, "refined structuring")
            self.assertEqual(len(stmt.change_history), 1)
            self.assertEqual(stmt.change_history[0]["change_type"], "tag_change")
        finally:
            os.unlink(path)

    def test_unresolved_structuring_tag_fallback(self) -> None:
        path = self._temp_store()
        try:
            store = GovernanceStore(path)
            stmt = store.add_statement(
                identifier="ST-1",
                original_wording="untagged",
                source="s",
                timestamp="2026-12-21T10:00:00Z",
            )
            self.assertEqual(stmt.structuring_tag, StructuringTag.UNRESOLVED)
            self.assertIsNone(stmt.af_tag)
        finally:
            os.unlink(path)

    def test_save_load_round_trip_fidelity(self) -> None:
        path = self._temp_store()
        try:
            store = GovernanceStore(path, project_name="proj-x", project_description="d")
            store._append(
                "init",
                "store",
                {"project_name": "proj-x", "project_description": "d"},
            )
            store.add_statement(
                identifier="ST-1",
                original_wording="round trip wording",
                source="src",
                timestamp="2026-12-21T10:00:00Z",
                structuring_tag="c",
                af_tag="C/c",
                tag_rationale="rt",
                related_ids=("Q-1",),
                evidence_references=("EV-1",),
            )
            store.add_question(
                identifier="Q-1",
                question_text="what does x mean?",
                related_ids=("ST-1",),
                reason="unclear term",
            )
            snapshot = tempfile.mktemp(suffix=".json")
            store.save_snapshot(snapshot)
            try:
                loaded = GovernanceStore(path)
                loaded.load()
                self.assertEqual(loaded.project_name, "proj-x")
                stmts = loaded.statements()
                self.assertEqual(len(stmts), 1)
                self.assertEqual(stmts[0].identifier, "ST-1")
                self.assertEqual(stmts[0].original_wording, "round trip wording")
                self.assertEqual(stmts[0].structuring_tag, StructuringTag.C)
                self.assertEqual(stmts[0].af_tag, AFTag.C)
                questions = loaded.questions()
                self.assertEqual(len(questions), 1)
                self.assertEqual(questions[0].identifier, "Q-1")
                self.assertEqual(questions[0].status, QuestionStatus.OPEN)
            finally:
                os.unlink(snapshot)
        finally:
            os.unlink(path)

    def test_question_lifecycle_open_answered_deferred(self) -> None:
        path = self._temp_store()
        try:
            store = GovernanceStore(path)
            q = store.add_question(
                identifier="Q-1",
                question_text="is the measure clear?",
                related_ids=("ST-1",),
                reason="missing measure",
            )
            self.assertEqual(q.status, QuestionStatus.OPEN)
            self.assertEqual(q.answer, "")

            store.answer_question(
                identifier="Q-1",
                answer="It is measured in units.",
                answer_source="admin",
                answer_date="2026-12-21",
                reason="clarified",
            )
            q2 = store.get_question("Q-1")
            self.assertEqual(q2.status, QuestionStatus.ANSWERED)
            self.assertEqual(q2.answer, "It is measured in units.")
            self.assertEqual(q2.answer_source, "admin")

            q3 = store.add_question(
                identifier="Q-2",
                question_text="deferred item",
                related_ids=("ST-2",),
                reason="needs more data",
            )
            store.defer_question(identifier="Q-2", reason="pending data")
            q4 = store.get_question("Q-2")
            self.assertEqual(q4.status, QuestionStatus.DEFERRED)
        finally:
            os.unlink(path)


class ReviewPackageTests(unittest.TestCase):
    """Stage 5 review package: buckets, empty categories, source links, gate."""

    def _make_store(self) -> GovernanceStore:
        path = self._temp_path()
        store = GovernanceStore(path)
        store._append(
            "init",
            "store",
            {"project_name": "test-proj", "project_description": "desc"},
        )
        store.add_statement(
            identifier="ST-1",
            original_wording="Statement one.",
            source="Brief A",
            timestamp="2026-12-21T10:00:00Z",
            structuring_tag="a",
            af_tag="A/a",
            tag_rationale="capture",
        )
        store.add_statement(
            identifier="ST-2",
            original_wording="Statement two unresolved.",
            source="Brief B",
            timestamp="2026-12-21T11:00:00Z",
            structuring_tag="unresolved",
            af_tag=None,
            tag_rationale="",
        )
        store.add_question(
            identifier="Q-1",
            question_text="unclear term?",
            related_ids=("ST-1",),
            reason="unclear",
        )
        store.add_requirement(
            identifier="FR-1",
            original_wording="Req one.",
            source="Brief A",
            date="2026-12-21",
            organized_statement="Organized req one.",
            separate_interpretation="Interpretation one.",
            rationale="needed",
            evidence_status="proposed",
            epistemic_type="source_material",
            source_statement_ids=["ST-1"],
        )
        store.add_decision(
            identifier="DR-1",
            statement="Proceed.",
            status="proposed",
            linked_requirements=["FR-1"],
            rationale="ready",
            alternatives_considered=["wait"],
            reasons_not_selected="no",
            risks_identified=["risk"],
            mitigations="mitigate",
            owner="Administrator",
            approval_date="2026-12-21T12:00:00Z",
            code_generation_ready=True,
        )
        return store

    def _temp_path(self) -> str:
        fd, path = tempfile.mkstemp(suffix=".jsonl", prefix="cerberus-pkg-")
        os.close(fd)
        return path

    def test_review_package_structure_and_buckets(self) -> None:
        store = self._make_store()
        try:
            package = build_review_package(store, project_name="test-proj")
            self.assertEqual(package["project_name"], "test-proj")
            self.assertFalse(package["code_generation_ready"])
            self.assertEqual(package["gate_definition_status"], "unresolved")
            self.assertEqual(package["release_state"], ReleaseState.ANALYTICAL_ADVISORY.value)

            # Statements in sequence order.
            stmt_ids = [s["identifier"] for s in package["statements"]]
            self.assertEqual(stmt_ids, ["ST-1", "ST-2"])
            self.assertEqual(package["statements"][0]["sequence_number"], 1)
            self.assertEqual(package["statements"][1]["sequence_number"], 2)

            # Separate buckets.
            self.assertIn("ST-1", package["structuring_buckets"]["a"])
            self.assertIn("ST-2", package["structuring_buckets"]["unresolved"])
            self.assertIn("ST-1", package["governance_buckets"]["A/a"])
            self.assertNotIn("ST-2", package["governance_buckets"]["A/a"])

            # Empty categories marked explicitly.
            self.assertTrue(any("structuring:b" == c or c.startswith("structuring:b") for c in package["empty_categories"]))
            self.assertTrue(any("governance:B/b" == c for c in package["empty_categories"]))

            # Source index back-links.
            self.assertIn("ST-1", package["source_index"])
            self.assertIn("ST-2", package["source_index"])

            # Unresolved items include ST-2 and Q-1.
            unresolved_ids = {item["identifier"] for item in package["unresolved_items"]}
            self.assertIn("ST-2", unresolved_ids)
            self.assertIn("Q-1", unresolved_ids)

            # Blockers present because decision not approved + requirement not approved.
            self.assertTrue(package["blockers"])
        finally:
            os.unlink(store.path)

    def test_code_generation_ready_requires_approver_and_method(self) -> None:
        store = self._make_store()
        try:
            # Before any approval: decision has the flag but no approver -> blocked.
            package = build_review_package(store, project_name="test-proj")
            self.assertFalse(package["code_generation_ready"])
            self.assertEqual(package["gate_definition_status"], "unresolved")
            self.assertTrue(package["blockers"])

            # Approve the requirement.
            store.approve_requirement(
                identifier="FR-1",
                approver="Nicholas M. Grossi",
                approval_method="written",
                approved_at="2026-12-21T12:00:00Z",
            )
            # Approve the decision with authorized approver + method.
            store.approve_decision(
                identifier="DR-1",
                authorized_approver="Nicholas M. Grossi",
                approval_method="written",
                approved_at="2026-12-21T12:00:00Z",
            )
            package = build_review_package(store, project_name="test-proj")
            self.assertEqual(package["gate_definition_status"], "defined")
            self.assertTrue(package["code_generation_ready"])
            self.assertEqual(package["release_state"], ReleaseState.APPROVED_RELEASE.value)
            self.assertEqual(package["blockers"], [])
        finally:
            os.unlink(store.path)


class ReleaseGateLinkedRequirementTests(unittest.TestCase):
    """ReleaseGate must block code_generation_ready when linked requirements are unapproved/disputed."""

    def test_gate_blocks_when_linked_requirement_unapproved(self) -> None:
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
            authorized_approver="Nicholas M. Grossi",
            approval_method="written",
            code_generation_ready=True,
        )
        errors = validate_decision_record(decision, {"FR-1": req})
        self.assertTrue(errors)

        gate = ReleaseGate()
        analytical_output = {
            "continuous_verification_passed": True,
            "unresolved_hypotheses_excluded_from_conclusions": True,
            "confirmed_findings": [],
        }
        pillars = {
            "Safety": "Pass",
            "Privacy": "Pass",
            "Fairness": "Pass",
            "Accuracy": "Pass",
        }
        evaluation = gate.evaluate(
            analytical_output,
            pillars,
            {
                "authorized": True,
                "approver_name": "Nicholas M. Grossi",
                "approver_role": "administrator",
                "timestamp": "2026-12-21T12:00:00Z",
            },
            [decision],
            {"FR-1": req},
        )
        self.assertFalse(evaluation.approved)
        self.assertFalse(evaluation.code_generation_ready)
        self.assertEqual(evaluation.release_state, ReleaseState.ANALYTICAL_ADVISORY)

    def test_gate_allows_when_requirement_approved_and_confirmed(self) -> None:
        approval = ApprovalRecord(
            approver="Nicholas M. Grossi",
            approval_method="written",
            approved_at="2026-12-21T12:00:00Z",
        )
        req = RequirementRecord(
            identifier="FR-1",
            original_wording="Define benchmarks.",
            source="Brief",
            date="2026-12-21",
            organized_statement="Benchmarks must be measurable.",
            separate_interpretation="Pending threshold.",
            evidence_status=EvidenceStatus.CONFIRMED,
            epistemic_type=EpistemicType.VERIFIED_FINDING,
            rationale="Needed before build.",
            approval_status=ApprovalStatus.ADMIN_APPROVED,
            approval_record=approval,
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
            authorized_approver="Nicholas M. Grossi",
            approval_method="written",
            code_generation_ready=True,
        )
        errors = validate_decision_record(decision, {"FR-1": req})
        self.assertEqual(errors, [])

        gate = ReleaseGate()
        analytical_output = {
            "continuous_verification_passed": True,
            "unresolved_hypotheses_excluded_from_conclusions": True,
            "confirmed_findings": [],
        }
        pillars = {
            "Safety": "Pass",
            "Privacy": "Pass",
            "Fairness": "Pass",
            "Accuracy": "Pass",
        }
        evaluation = gate.evaluate(
            analytical_output,
            pillars,
            {
                "authorized": True,
                "approver_name": "Nicholas M. Grossi",
                "approver_role": "administrator",
                "timestamp": "2026-12-21T12:00:00Z",
            },
            [decision],
            {"FR-1": req},
        )
        self.assertTrue(evaluation.approved)
        self.assertTrue(evaluation.code_generation_ready)
        self.assertEqual(evaluation.release_state, ReleaseState.APPROVED_RELEASE)

    def test_gate_blocks_when_linked_requirement_disputed(self) -> None:
        req = RequirementRecord(
            identifier="FR-1",
            original_wording="Define benchmarks.",
            source="Brief",
            date="2026-12-21",
            organized_statement="Benchmarks must be measurable.",
            separate_interpretation="Pending threshold.",
            evidence_status=EvidenceStatus.DISPUTED,
            epistemic_type=EpistemicType.HYPOTHESIS,
            rationale="Needed.",
            approval_status=ApprovalStatus.ADMIN_APPROVED,
        )
        decision = DecisionRecord(
            identifier="DR-1",
            statement="Proceed.",
            status=DecisionStatus.APPROVED,
            linked_requirements=["FR-1"],
            rationale="r",
            alternatives_considered=["a"],
            reasons_not_selected="b",
            risks_identified=["r"],
            mitigations="m",
            owner="Administrator",
            approval_date="2026-12-21",
            authorized_approver="Nicholas M. Grossi",
            approval_method="written",
            code_generation_ready=True,
        )
        errors = validate_decision_record(decision, {"FR-1": req})
        self.assertTrue(any("disputed" in e.lower() for e in errors))


class LanguageCheckTests(unittest.TestCase):
    """Non-destructive language policy checks leave original wording unchanged."""

    def test_check_reports_without_altering_source(self) -> None:
        path = tempfile.mktemp(suffix=".jsonl", prefix="cerberus-lang-")
        try:
            store = GovernanceStore(path)
            store.add_statement(
                identifier="ST-1",
                original_wording="The system will ingest data deterministically.",
                source="Brief",
                timestamp="2026-12-21T10:00:00Z",
            )
            policy_path = _REPO_ROOT / "policies" / "language-policy.v1.json"
            from cerberus.verification import load_language_policy, check_records_with_policy

            policy = load_language_policy(policy_path)
            records = [s.to_dict() for s in store.statements()]
            findings = check_records_with_policy(records, policy, include_source_wording=False)
            # original_wording is read-only, so no findings on it; but other fields may match.
            # Verify original wording unchanged after the check.
            stmt = store.get_statement("ST-1")
            self.assertEqual(
                stmt.original_wording, "The system will ingest data deterministically."
            )
            self.assertIsInstance(findings, list)
        finally:
            if os.path.exists(path):
                os.unlink(path)


if __name__ == "__main__":
    unittest.main()

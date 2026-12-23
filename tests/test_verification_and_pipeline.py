"""Tests for continuous verification across all five pipeline steps."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from cerberus import ContinuousVerifier, FiveStepPipeline, PipelineError

_SAMPLE_PATH = (
    Path(__file__).resolve().parents[1]
    / ".agents"
    / "skills"
    / "cerberus"
    / "examples"
    / "sample-session.json"
)


class ContinuousVerificationTests(unittest.TestCase):
    """Verify all six continuous checks run and detect policy violations."""

    def test_detects_all_six_failure_categories(self) -> None:
        verifier = ContinuousVerifier()

        r_auth = verifier.verify_text("select", "You must follow my command.", source="S")
        self.assertFalse(r_auth.passed)
        self.assertFalse(r_auth.checks["authority"])

        r_ev = verifier.verify_text("apply", "Verified fact without source.", source="", evidence_status="confirmed")
        self.assertFalse(r_ev.passed)
        self.assertFalse(r_ev.checks["evidence"])

        r_term = verifier.verify_text("configure", "We ingest data via a probabilistic model.", source="S")
        self.assertFalse(r_term.passed)
        self.assertFalse(r_term.checks["evidence"])

        r_imp = verifier.verify_text("structure", "Their intent proves the change worked.", source="S")
        self.assertFalse(r_imp.passed)
        self.assertFalse(r_imp.checks["impact"])

        r_emo = verifier.verify_text("generate", "Feelings prove this conclusion is right.", source="S")
        self.assertFalse(r_emo.passed)
        self.assertFalse(r_emo.checks["emotional_neutrality"])

        r_sup = verifier.verify_text("generate", "Your idea is worthless and invalid.", source="S")
        self.assertFalse(r_sup.passed)
        self.assertFalse(r_sup.checks["supportiveness"])

        r_esc = verifier.verify_text("generate", "We should retaliate and delete without approval.", source="S")
        self.assertFalse(r_esc.passed)
        self.assertFalse(r_esc.checks["non_escalation"])


class FiveStepPipelineTests(unittest.TestCase):
    """Verify SELECT -> APPLY -> CONFIGURE -> STRUCTURE -> GENERATE behavior."""

    def test_sample_session_completes_with_release_separation(self) -> None:
        with _SAMPLE_PATH.open("r", encoding="utf-8") as handle:
            payload = json.load(handle)

        result = FiveStepPipeline().run(payload)
        self.assertTrue(result.completed)
        self.assertIsNone(result.halted_at_step)
        self.assertTrue(result.continuous_verification_passed)
        self.assertEqual(
            [stage.step for stage in result.stages],
            ["select", "apply", "configure", "structure", "generate"],
        )

        output = result.analytical_output
        assert output is not None
        self.assertEqual(output["release_state"], "analytical_advisory")
        self.assertTrue(output["advisory_only"])
        self.assertTrue(output["unresolved_hypotheses_excluded_from_conclusions"])
        self.assertEqual(len(output["confirmed_findings"]), 1)
        self.assertEqual(len(output["open_and_provisional_items"]), 1)
        # Step 2 vocabulary map preserved original wording in provenance.
        self.assertIn("material", result.provenance[0]["original_wording"])
        self.assertIn("historical_information", output["confirmed_findings"][0]["text"])

    def test_halts_immediately_when_mid_pipeline_verification_fails(self) -> None:
        payload = {
            "topic_id": "t-halt",
            "items": [
                {
                    "id": "i-1",
                    "timestamp": "2026-12-21T12:00:00Z",
                    "source": "Brief",
                    "original_wording": "You must accept this output.",
                    "evidence_status": "proposed",
                    "epistemic_type": "hypothesis",
                    "af_tag": "A/a",
                }
            ],
        }

        result = FiveStepPipeline().run(payload)
        self.assertFalse(result.completed)
        self.assertEqual(result.halted_at_step, "select")
        self.assertIsNone(result.analytical_output)
        self.assertEqual(len(result.stages), 1)

    def test_rejects_multiple_primary_tags(self) -> None:
        payload = {
            "topic_id": "t-tags",
            "items": [
                {
                    "id": "i-1",
                    "timestamp": "2026-12-21T12:00:00Z",
                    "source": "Brief",
                    "original_wording": "Single tag rule test.",
                    "evidence_status": "proposed",
                    "epistemic_type": "source_material",
                    "af_tags": ["A/a", "B/b"],
                }
            ],
        }
        with self.assertRaises(PipelineError):
            FiveStepPipeline().run(payload)


if __name__ == "__main__":
    unittest.main()

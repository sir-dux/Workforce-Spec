"""Tests for chronological provenance preservation and competing hypothesis tracking."""

from __future__ import annotations

import unittest

from cerberus import (
    EpistemicType,
    EvidenceStatus,
    HypothesisEntry,
    HypothesisError,
    HypothesisRegistry,
    ProvenanceEntry,
    ProvenanceError,
    ProvenanceLedger,
)


class ProvenanceLedgerTests(unittest.TestCase):
    """Verify append-only chronology, parent lineage, and non-overwrite behavior."""

    def test_records_chronologically_and_separates_interpretation(self) -> None:
        ledger = ProvenanceLedger()
        first = ledger.record(
            ProvenanceEntry(
                entry_id="e-1",
                timestamp="2026-12-21T10:00:00Z",
                source="Administrator brief",
                original_wording="Preserve source wording.",
                separate_interpretation="Do not merge source and analysis.",
                evidence_status=EvidenceStatus.CONFIRMED,
                epistemic_type=EpistemicType.SOURCE_MATERIAL,
            )
        )
        second = ledger.record(
            ProvenanceEntry(
                entry_id="e-2",
                timestamp="2026-12-21T10:05:00Z",
                source="Reviewer note",
                original_wording="Clarify release separation.",
                separate_interpretation="Separate analytical output from authorized release.",
                evidence_status=EvidenceStatus.PROPOSED,
                epistemic_type=EpistemicType.INTERPRETATION,
                parent_ids=("e-1",),
            )
        )

        self.assertEqual([e.entry_id for e in ledger.entries()], ["e-1", "e-2"])
        self.assertEqual([e.entry_id for e in ledger.lineage("e-2")], ["e-1", "e-2"])
        self.assertEqual(first.original_wording, "Preserve source wording.")
        self.assertNotEqual(second.original_wording, second.separate_interpretation)

    def test_rejects_overwrite_or_out_of_order_timestamp_or_dangling_parent(self) -> None:
        ledger = ProvenanceLedger()
        ledger.record(
            ProvenanceEntry(
                entry_id="e-1",
                timestamp="2026-12-21T10:00:00Z",
                source="Brief",
                original_wording="Initial wording.",
            )
        )

        with self.assertRaises(ProvenanceError):
            ledger.record(
                ProvenanceEntry(
                    entry_id="e-1",
                    timestamp="2026-12-21T10:05:00Z",
                    source="Brief",
                    original_wording="Attempted overwrite.",
                )
            )

        with self.assertRaises(ProvenanceError):
            ledger.record(
                ProvenanceEntry(
                    entry_id="e-2",
                    timestamp="2026-12-21T09:59:00Z",
                    source="Brief",
                    original_wording="Backdated entry.",
                )
            )

        with self.assertRaises(ProvenanceError):
            ledger.record(
                ProvenanceEntry(
                    entry_id="e-3",
                    timestamp="2026-12-21T10:05:00Z",
                    source="Brief",
                    original_wording="Missing parent.",
                    parent_ids=("missing-id",),
                )
            )


class HypothesisRegistryTests(unittest.TestCase):
    """Verify competing hypothesis tracking and premature-confirmation guards."""

    def test_keeps_multiple_competing_hypotheses_visible(self) -> None:
        registry = HypothesisRegistry()
        registry.add(
            HypothesisEntry(
                hypothesis_id="H-1",
                topic_id="t-1",
                statement="Per-step verification catches issues earlier.",
                supporting_evidence={"direct": ["src-1"], "indirect": ["doc-1"]},
                non_supporting_evidence=[],
                limitations=["Static rules only"],
                alternatives=["Post-output check"],
                risks=["False positives"],
                mitigations=["Tune patterns"],
                missing_data=["Field metrics"],
                evidence_status=EvidenceStatus.PROPOSED,
            )
        )
        registry.add(
            HypothesisEntry(
                hypothesis_id="H-2",
                topic_id="t-1",
                statement="Post-output check alone suffices.",
                supporting_evidence={"direct": [], "indirect": ["legacy-flow"]},
                non_supporting_evidence=["Mid-step errors propagate"],
                limitations=["No intermediate stop"],
                alternatives=["Continuous verification"],
                risks=["Speculative drafts leak downstream"],
                mitigations=["Add mid-step gate"],
                evidence_status=EvidenceStatus.DISPUTED,
            )
        )

        comparison = registry.compare_topic("t-1")
        self.assertEqual(comparison["hypothesis_count"], 2)
        self.assertTrue(comparison["has_competing_paths"])
        self.assertEqual(comparison["unresolved_or_non_confirmed_ids"], ["H-1", "H-2"])

    def test_blocks_confirmed_status_when_missing_direct_support_or_open_gaps(self) -> None:
        registry = HypothesisRegistry()
        with self.assertRaises(HypothesisError):
            registry.add(
                HypothesisEntry(
                    hypothesis_id="H-bad-1",
                    topic_id="t-1",
                    statement="Unsupported claim.",
                    supporting_evidence={"direct": [], "indirect": ["note"]},
                    evidence_status=EvidenceStatus.CONFIRMED,
                )
            )

        with self.assertRaises(HypothesisError):
            registry.add(
                HypothesisEntry(
                    hypothesis_id="H-bad-2",
                    topic_id="t-1",
                    statement="Claim with missing data.",
                    supporting_evidence={"direct": ["src-1"], "indirect": []},
                    missing_data=["Benchmark missing"],
                    evidence_status=EvidenceStatus.CONFIRMED,
                )
            )


if __name__ == "__main__":
    unittest.main()

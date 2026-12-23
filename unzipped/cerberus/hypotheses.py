"""Competing hypothesis management keeping alternative paths and evidence visible."""

from __future__ import annotations

from typing import Any

from cerberus.models import EvidenceStatus, HypothesisEntry


class HypothesisError(ValueError):
    """Raised when a hypothesis entry violates evidence or uniqueness constraints."""


class HypothesisRegistry:
    """Stores competing hypotheses with supporting/non-supporting evidence and limitations."""

    def __init__(self) -> None:
        self._items: dict[str, HypothesisEntry] = {}

    def add(self, entry: HypothesisEntry) -> HypothesisEntry:
        """Register a hypothesis while preventing unsupported confirmation claims."""
        if not entry.hypothesis_id.strip():
            raise HypothesisError("hypothesis_id must not be empty.")
        if not entry.topic_id.strip():
            raise HypothesisError("topic_id must not be empty.")
        if not entry.statement.strip():
            raise HypothesisError("statement must not be empty.")
        if entry.hypothesis_id in self._items:
            raise HypothesisError(f"Duplicate hypothesis_id: {entry.hypothesis_id!r}")

        direct = entry.supporting_evidence.get("direct", [])
        if entry.evidence_status == EvidenceStatus.CONFIRMED:
            if not direct:
                raise HypothesisError(
                    f"Hypothesis {entry.hypothesis_id!r} cannot be marked confirmed without direct supporting evidence."
                )
            if entry.non_supporting_evidence or entry.missing_data:
                raise HypothesisError(
                    f"Hypothesis {entry.hypothesis_id!r} cannot be marked confirmed while non-supporting evidence or missing data remain."
                )

        self._items[entry.hypothesis_id] = entry
        return entry

    def by_topic(self, topic_id: str) -> list[HypothesisEntry]:
        """Return all hypotheses registered for a given topic in registration order."""
        return [item for item in self._items.values() if item.topic_id == topic_id]

    def all_entries(self) -> list[HypothesisEntry]:
        """Return all registered hypotheses."""
        return list(self._items.values())

    def compare_topic(self, topic_id: str) -> dict[str, Any]:
        """Produce a neutral comparison across competing hypotheses without forcing a winner."""
        entries = self.by_topic(topic_id)
        status_counts: dict[str, int] = {status.value: 0 for status in EvidenceStatus}
        unresolved_ids: list[str] = []
        for entry in entries:
            status_counts[entry.evidence_status.value] += 1
            if entry.evidence_status != EvidenceStatus.CONFIRMED:
                unresolved_ids.append(entry.hypothesis_id)

        return {
            "topic_id": topic_id,
            "hypothesis_count": len(entries),
            "has_competing_paths": len(entries) > 1,
            "status_counts": status_counts,
            "unresolved_or_non_confirmed_ids": unresolved_ids,
            "hypotheses": [entry.to_dict() for entry in entries],
        }

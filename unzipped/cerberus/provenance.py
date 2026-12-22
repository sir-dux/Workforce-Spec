"""Append-only chronological provenance ledger for CERBERUS."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from cerberus.models import ProvenanceEntry


class ProvenanceError(ValueError):
    """Raised when an operation violates provenance or chronological rules."""


def _parse_iso_timestamp(value: str) -> datetime:
    normalized = value.strip()
    if normalized.endswith("Z"):
        normalized = normalized[:-1] + "+00:00"
    try:
        return datetime.fromisoformat(normalized)
    except ValueError as exc:
        raise ProvenanceError(f"Invalid ISO-8601 timestamp: {value!r}") from exc


class ProvenanceLedger:
    """Maintains original statements and chronological history without overwriting records."""

    def __init__(self) -> None:
        self._entries: list[ProvenanceEntry] = []
        self._by_id: dict[str, ProvenanceEntry] = {}
        self._last_timestamp: datetime | None = None

    def record(self, entry: ProvenanceEntry) -> ProvenanceEntry:
        """Append a new provenance entry while preserving timeline order and lineage."""
        if not entry.entry_id.strip():
            raise ProvenanceError("Provenance entry_id must not be empty.")
        if entry.entry_id in self._by_id:
            raise ProvenanceError(
                f"Entry {entry.entry_id!r} already exists; earlier records cannot be overwritten."
            )
        if not entry.original_wording.strip():
            raise ProvenanceError("original_wording must not be empty.")
        if not entry.source.strip():
            raise ProvenanceError("source must not be empty.")

        parsed_ts = _parse_iso_timestamp(entry.timestamp)
        if self._last_timestamp is not None:
            # Normalize naive vs aware comparison only when both share awareness; reject mismatches.
            if (parsed_ts.tzinfo is None) != (self._last_timestamp.tzinfo is None):
                raise ProvenanceError(
                    "All timestamps in a provenance ledger must consistently include or omit timezone info."
                )
            if parsed_ts < self._last_timestamp:
                raise ProvenanceError(
                    f"Timestamp {entry.timestamp!r} precedes the latest entry and would reorder history."
                )

        for parent_id in entry.parent_ids:
            if parent_id not in self._by_id:
                raise ProvenanceError(f"Referenced parent_id {parent_id!r} was not found in ledger.")

        self._entries.append(entry)
        self._by_id[entry.entry_id] = entry
        self._last_timestamp = parsed_ts
        return entry

    def get(self, entry_id: str) -> ProvenanceEntry:
        """Retrieve a recorded entry by identifier."""
        if entry_id not in self._by_id:
            raise ProvenanceError(f"Unknown provenance entry_id: {entry_id!r}")
        return self._by_id[entry_id]

    def lineage(self, entry_id: str) -> list[ProvenanceEntry]:
        """Return ancestor chain and the target entry in chronological order."""
        seen: set[str] = set()
        order: list[ProvenanceEntry] = []

        def _visit(current_id: str) -> None:
            if current_id in seen:
                return
            seen.add(current_id)
            item = self.get(current_id)
            for pid in item.parent_ids:
                _visit(pid)
            order.append(item)

        _visit(entry_id)
        return order

    def entries(self) -> list[ProvenanceEntry]:
        """Return a shallow copy of all recorded entries in chronological order."""
        return list(self._entries)

    def to_list(self) -> list[dict[str, Any]]:
        """Serialize all entries in chronological order."""
        return [entry.to_dict() for entry in self._entries]

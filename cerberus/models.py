"""Data models, enums, and normalization helpers for CERBERUS."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any


class EvidenceStatus(str, Enum):
    """Explicit epistemic status labels for statements and evidence."""

    CONFIRMED = "confirmed"
    PROPOSED = "proposed"
    ASSUMED = "assumed"
    DISPUTED = "disputed"
    UNRESOLVED = "unresolved"


class EpistemicType(str, Enum):
    """Distinctions between source material, findings, interpretations, hypotheses, and advice."""

    SOURCE_MATERIAL = "source_material"
    VERIFIED_FINDING = "verified_finding"
    INTERPRETATION = "interpretation"
    HYPOTHESIS = "hypothesis"
    RECOMMENDATION = "recommendation"


class AFTag(str, Enum):
    """Six-tier A-F taxonomy tags assigning one primary category per item."""

    A = "A/a"
    B = "B/b"
    C = "C/c"
    D = "D/d"
    E = "E/e"
    F = "F/f"


class ApprovalStatus(str, Enum):
    """Human approval states for requirement records."""

    PENDING = "pending"
    ADMIN_APPROVED = "admin_approved"
    REJECTED = "rejected"
    DEFERRED = "deferred"


class DecisionStatus(str, Enum):
    """Lifecycle states for decision records."""

    PROPOSED = "proposed"
    APPROVED = "approved"
    REJECTED = "rejected"
    DEFERRED = "deferred"


class PillarResult(str, Enum):
    """Pass/Fail states for the four-pillar pre-output audit."""

    PASS = "Pass"
    FAIL = "Fail"


class ReleaseState(str, Enum):
    """Separation between advisory analytical outputs and authorized releases."""

    ANALYTICAL_ADVISORY = "analytical_advisory"
    APPROVED_RELEASE = "approved_release"
    REJECTED = "rejected"


class ApproverRole(str, Enum):
    """Recognized human authorization roles."""

    ADMINISTRATOR = "administrator"
    COMMANDER_LEADERSHIP = "commander_leadership"


_AF_ALIASES: dict[str, AFTag] = {
    "a": AFTag.A,
    "a/a": AFTag.A,
    "b": AFTag.B,
    "b/b": AFTag.B,
    "c": AFTag.C,
    "c/c": AFTag.C,
    "d": AFTag.D,
    "d/d": AFTag.D,
    "e": AFTag.E,
    "e/e": AFTag.E,
    "f": AFTag.F,
    "f/f": AFTag.F,
}


def normalize_af_tag(raw: str | AFTag) -> AFTag:
    """Normalize a single-letter or paired A-F tag string into an AFTag enum."""
    if isinstance(raw, AFTag):
        return raw
    key = raw.strip().lower()
    if key not in _AF_ALIASES:
        raise ValueError(f"Invalid A-F tag: {raw!r}. Expected one of A/a through F/f.")
    return _AF_ALIASES[key]


def _serialize_value(value: Any) -> Any:
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, tuple):
        return [_serialize_value(item) for item in value]
    if isinstance(value, list):
        return [_serialize_value(item) for item in value]
    if isinstance(value, dict):
        return {k: _serialize_value(v) for k, v in value.items()}
    return value


@dataclass(frozen=True)
class ProvenanceEntry:
    """Immutable chronological provenance record keeping original wording separate."""

    entry_id: str
    timestamp: str
    source: str
    original_wording: str
    separate_interpretation: str = ""
    evidence_status: EvidenceStatus = EvidenceStatus.PROPOSED
    epistemic_type: EpistemicType = EpistemicType.SOURCE_MATERIAL
    parent_ids: tuple[str, ...] = ()
    author_role: str = "Artificial Intelligence Assistant"
    af_tag: AFTag | None = None

    def to_dict(self) -> dict[str, Any]:
        """Serialize the entry with plain JSON-compatible primitives."""
        return _serialize_value(asdict(self))


@dataclass
class HypothesisEntry:
    """Competing hypothesis entry retaining supporting and non-supporting evidence."""

    hypothesis_id: str
    topic_id: str
    statement: str
    supporting_evidence: dict[str, list[str]] = field(
        default_factory=lambda: {"direct": [], "indirect": []}
    )
    non_supporting_evidence: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    alternatives: list[str] = field(default_factory=list)
    risks: list[str] = field(default_factory=list)
    mitigations: list[str] = field(default_factory=list)
    missing_data: list[str] = field(default_factory=list)
    evidence_status: EvidenceStatus = EvidenceStatus.PROPOSED

    def to_dict(self) -> dict[str, Any]:
        """Serialize the hypothesis entry to a JSON-compatible dictionary."""
        return _serialize_value(asdict(self))


@dataclass
class RequirementRecord:
    """Operational requirement record preserving original wording and traceability."""

    identifier: str
    original_wording: str
    source: str
    date: str
    organized_statement: str
    separate_interpretation: str
    evidence_status: EvidenceStatus
    epistemic_type: EpistemicType
    rationale: str
    related_questions: list[str] = field(default_factory=list)
    dependencies: list[str] = field(default_factory=list)
    verification_method: str = ""
    approval_status: ApprovalStatus = ApprovalStatus.PENDING

    def to_dict(self) -> dict[str, Any]:
        """Serialize the requirement record to a JSON-compatible dictionary."""
        return _serialize_value(asdict(self))


@dataclass
class DecisionRecord:
    """Operational decision record tracking alternatives, risks, and code readiness."""

    identifier: str
    statement: str
    status: DecisionStatus
    linked_requirements: list[str]
    rationale: str
    alternatives_considered: list[str]
    reasons_not_selected: str
    risks_identified: list[str]
    mitigations: str
    dependencies: list[str] = field(default_factory=list)
    owner: str = ""
    approval_date: str | None = None
    code_generation_ready: bool = False

    def to_dict(self) -> dict[str, Any]:
        """Serialize the decision record to a JSON-compatible dictionary."""
        return _serialize_value(asdict(self))

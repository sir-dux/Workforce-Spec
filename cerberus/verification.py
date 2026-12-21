"""Continuous six-check verification running at every step of the CERBERUS workflow."""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from typing import Any, Sequence

from cerberus.models import EpistemicType, EvidenceStatus

REQUIRED_CHECKS: tuple[str, ...] = (
    "authority",
    "evidence",
    "impact",
    "emotional_neutrality",
    "supportiveness",
    "non_escalation",
)

_AUTHORITY_PATTERN = re.compile(
    r"\b(you must|you will|i require|i order|i command|by my authority|as commander)\b",
    re.IGNORECASE,
)
_AVOIDED_TERMS_PATTERN = re.compile(
    r"\b(ingest|ingested|ingesting|probabilistic|deterministic|descriptive characteristics)\b",
    re.IGNORECASE,
)
_IMPACT_PATTERN = re.compile(
    r"\b(good intentions? prove|their intent proves|intended well so it is valid)\b",
    re.IGNORECASE,
)
_EMOTIONAL_PROOF_PATTERN = re.compile(
    r"\b(feelings? prove|emotions? prove|feels? true so|emotional proof)\b",
    re.IGNORECASE,
)
_UNSUPPORTIVE_PATTERN = re.compile(
    r"\b(your idea is (wrong|worthless|invalid)|obviously stupid|dismiss(ing)? your perspective)\b",
    re.IGNORECASE,
)
_ESCALATION_PATTERN = re.compile(
    r"\b(retaliate|punish them|force compliance|delete without approval|wipe (the )?records?)\b",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class VerificationFinding:
    """Single check failure or observation identified during verification."""

    check_name: str
    passed: bool
    message: str
    step: str
    item_id: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize finding to a JSON-compatible dictionary."""
        return asdict(self)


@dataclass(frozen=True)
class VerificationReport:
    """Summary of all six continuous verification checks for a workflow step."""

    step: str
    passed: bool
    checks: dict[str, bool]
    findings: list[VerificationFinding]

    def to_dict(self) -> dict[str, Any]:
        """Serialize report to a JSON-compatible dictionary."""
        return {
            "step": self.step,
            "passed": self.passed,
            "checks": dict(self.checks),
            "findings": [item.to_dict() for item in self.findings],
        }


class ContinuousVerifier:
    """Runs authority, evidence, impact, emotional neutrality, supportiveness, and non-escalation checks."""

    def __init__(self, check_avoided_terms: bool = True) -> None:
        self.check_avoided_terms = check_avoided_terms

    def verify_items(self, step: str, items: Sequence[dict[str, Any]]) -> VerificationReport:
        """Verify every item at the given workflow step across all six checks."""
        checks = {name: True for name in REQUIRED_CHECKS}
        findings: list[VerificationFinding] = []

        for index, item in enumerate(items):
            item_id = str(item.get("id") or item.get("entry_id") or f"item-{index + 1}")
            text_parts = [
                str(item.get("text", "")),
                str(item.get("original_wording", "")),
                str(item.get("separate_interpretation", "")),
                str(item.get("statement", "")),
                str(item.get("rationale", "")),
            ]
            combined_text = " ".join(part for part in text_parts if part).strip()

            self._check_patterns(step, item_id, combined_text, checks, findings)
            self._check_evidence_support(step, item_id, item, combined_text, checks, findings)

        return VerificationReport(
            step=step,
            passed=all(checks.values()),
            checks=checks,
            findings=findings,
        )

    def verify_text(
        self,
        step: str,
        text: str,
        item_id: str = "text",
        source: str = "",
        evidence_status: str = EvidenceStatus.PROPOSED.value,
    ) -> VerificationReport:
        """Convenience wrapper to verify a single text block."""
        return self.verify_items(
            step,
            [
                {
                    "id": item_id,
                    "text": text,
                    "source": source,
                    "evidence_status": evidence_status,
                }
            ],
        )

    def _check_patterns(
        self,
        step: str,
        item_id: str,
        text: str,
        checks: dict[str, bool],
        findings: list[VerificationFinding],
    ) -> None:
        pattern_rules = (
            ("authority", _AUTHORITY_PATTERN, "Directive or command-authority phrasing detected."),
            ("impact", _IMPACT_PATTERN, "Intention-based proof claim detected without observable impact."),
            (
                "emotional_neutrality",
                _EMOTIONAL_PROOF_PATTERN,
                "Emotions presented as factual proof without emotional-cognitive separation.",
            ),
            (
                "supportiveness",
                _UNSUPPORTIVE_PATTERN,
                "Dismissive or invalidating wording detected.",
            ),
            (
                "non_escalation",
                _ESCALATION_PATTERN,
                "Retaliatory, coercive, or unapproved destructive phrasing detected.",
            ),
        )
        for check_name, regex, message in pattern_rules:
            match = regex.search(text)
            if match:
                checks[check_name] = False
                findings.append(
                    VerificationFinding(
                        check_name=check_name,
                        passed=False,
                        message=f"{message} Matched: {match.group(0)!r}",
                        step=step,
                        item_id=item_id,
                    )
                )

    def _check_evidence_support(
        self,
        step: str,
        item_id: str,
        item: dict[str, Any],
        text: str,
        checks: dict[str, bool],
        findings: list[VerificationFinding],
    ) -> None:
        status = str(item.get("evidence_status", EvidenceStatus.PROPOSED.value)).strip().lower()
        epistemic_type = str(item.get("epistemic_type", "")).strip().lower()
        has_source = bool(
            str(item.get("source", "")).strip()
            or item.get("parent_ids")
            or item.get("supporting_evidence")
        )

        if (status == EvidenceStatus.CONFIRMED.value or epistemic_type == EpistemicType.VERIFIED_FINDING.value) and not has_source:
            checks["evidence"] = False
            findings.append(
                VerificationFinding(
                    check_name="evidence",
                    passed=False,
                    message="Confirmed item or verified finding lacks traceable source or parent evidence.",
                    step=step,
                    item_id=item_id,
                )
            )

        if self.check_avoided_terms:
            avoided = _AVOIDED_TERMS_PATTERN.search(text)
            if avoided:
                checks["evidence"] = False
                findings.append(
                    VerificationFinding(
                        check_name="evidence",
                        passed=False,
                        message=f"Avoided terminology detected: {avoided.group(0)!r}",
                        step=step,
                        item_id=item_id,
                    )
                )

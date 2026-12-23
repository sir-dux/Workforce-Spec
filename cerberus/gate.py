"""Human authorization and release separation gate for CERBERUS."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime
from typing import Any

from cerberus.models import (
    ApproverRole,
    DecisionRecord,
    EvidenceStatus,
    PillarResult,
    ReleaseState,
    RequirementRecord,
)
from cerberus.records import validate_decision_record

REQUIRED_PILLARS: tuple[str, ...] = ("Safety", "Privacy", "Fairness", "Accuracy")


@dataclass(frozen=True)
class GateEvaluation:
    """Result of evaluating release separation, audit pillars, and human authorization."""

    approved: bool
    release_state: ReleaseState
    code_generation_ready: bool
    blockers: list[str]
    human_authorization: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        """Serialize gate evaluation to a JSON-compatible dictionary."""
        data = asdict(self)
        data["release_state"] = self.release_state.value
        return data


class ReleaseGate:
    """Enforces separation between advisory analytical outputs and authorized human releases."""

    def evaluate(
        self,
        analytical_output: dict[str, Any],
        four_pillar_audit: dict[str, str],
        human_authorization: dict[str, Any] | None,
        decision_records: list[DecisionRecord] | None = None,
        requirements_by_id: dict[str, RequirementRecord] | None = None,
    ) -> GateEvaluation:
        """Determine whether an analytical output may advance to an authorized release."""
        blockers: list[str] = []

        if not analytical_output.get("continuous_verification_passed", False):
            blockers.append("Continuous verification checks did not pass across all pipeline steps.")

        if not analytical_output.get("unresolved_hypotheses_excluded_from_conclusions", False):
            blockers.append(
                "Release separation flag unresolved_hypotheses_excluded_from_conclusions must be true."
            )

        for finding in analytical_output.get("confirmed_findings") or []:
            status = str(finding.get("evidence_status", "")).lower()
            if status != EvidenceStatus.CONFIRMED.value:
                blockers.append(
                    f"Non-confirmed item {finding.get('id', '<unknown>')!r} ({status}) appeared in confirmed_findings."
                )

        for pillar in REQUIRED_PILLARS:
            if four_pillar_audit.get(pillar) != PillarResult.PASS.value:
                blockers.append(
                    f"Four-pillar audit requires {pillar}={PillarResult.PASS.value}; got {four_pillar_audit.get(pillar)!r}."
                )

        auth_record = dict(human_authorization or {})
        self._validate_human_authorization(auth_record, blockers)

        code_gen_ready = False
        if not blockers and decision_records:
            decision_errors: list[str] = []
            for decision in decision_records:
                decision_errors.extend(validate_decision_record(decision, requirements_by_id))
            if decision_errors:
                blockers.extend(decision_errors)
            elif any(decision.code_generation_ready for decision in decision_records):
                code_gen_ready = True

        approved = len(blockers) == 0
        release_state = (
            ReleaseState.APPROVED_RELEASE if approved else ReleaseState.ANALYTICAL_ADVISORY
        )
        return GateEvaluation(
            approved=approved,
            release_state=release_state,
            code_generation_ready=code_gen_ready and approved,
            blockers=blockers,
            human_authorization=auth_record,
        )

    def _validate_human_authorization(
        self,
        auth_record: dict[str, Any],
        blockers: list[str],
    ) -> None:
        if auth_record.get("authorized") is not True:
            blockers.append("Explicit human authorization (authorized=true) is required.")
        approver_name = str(auth_record.get("approver_name") or "").strip()
        if not approver_name:
            blockers.append("human_authorization.approver_name must not be empty.")
        approver_role = str(auth_record.get("approver_role") or "").strip()
        valid_roles = {role.value for role in ApproverRole}
        if approver_role not in valid_roles:
            blockers.append(
                f"human_authorization.approver_role must be one of {sorted(valid_roles)}; got {approver_role!r}."
            )
        timestamp = str(auth_record.get("timestamp") or "").strip()
        if not timestamp:
            blockers.append("human_authorization.timestamp is required.")
        else:
            normalized = timestamp[:-1] + "+00:00" if timestamp.endswith("Z") else timestamp
            try:
                datetime.fromisoformat(normalized)
            except ValueError:
                blockers.append(f"human_authorization.timestamp is not valid ISO-8601: {timestamp!r}")

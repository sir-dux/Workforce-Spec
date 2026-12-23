"""Operational requirement and decision record validators for CERBERUS."""

from __future__ import annotations

from cerberus.models import (
    ApprovalStatus,
    DecisionRecord,
    DecisionStatus,
    EvidenceStatus,
    RequirementRecord,
)


class RecordError(ValueError):
    """Raised when a requirement or decision record fails validation."""


def validate_requirement_record(record: RequirementRecord) -> list[str]:
    """Validate required fields and separation rules on a RequirementRecord."""
    errors: list[str] = []
    if not record.identifier.strip():
        errors.append("Requirement identifier must not be empty.")
    if not record.original_wording.strip():
        errors.append("Requirement original_wording must not be empty.")
    if not record.source.strip():
        errors.append("Requirement source must not be empty.")
    if not record.date.strip():
        errors.append("Requirement date must not be empty.")
    if not record.organized_statement.strip():
        errors.append("Requirement organized_statement must not be empty.")
    if (
        record.evidence_status == EvidenceStatus.CONFIRMED
        and record.approval_status == ApprovalStatus.PENDING
        and not record.verification_method.strip()
    ):
        errors.append(
            f"Requirement {record.identifier!r} marked confirmed while pending requires a verification_method."
        )
    return errors


def validate_decision_record(
    record: DecisionRecord,
    requirements_by_id: dict[str, RequirementRecord] | None = None,
) -> list[str]:
    """Validate a DecisionRecord including alternatives, risks, and code-generation readiness."""
    errors: list[str] = []
    if not record.identifier.strip():
        errors.append("Decision identifier must not be empty.")
    if not record.statement.strip():
        errors.append("Decision statement must not be empty.")
    if not record.rationale.strip():
        errors.append("Decision rationale must not be empty.")
    if not record.linked_requirements:
        errors.append(f"Decision {record.identifier!r} must link at least one requirement.")

    if record.status == DecisionStatus.APPROVED:
        if not record.owner.strip():
            errors.append(f"Approved decision {record.identifier!r} must specify an owner/approver.")
        if not (record.approval_date and record.approval_date.strip()):
            errors.append(f"Approved decision {record.identifier!r} must record approval_date.")

    if record.code_generation_ready:
        if record.status != DecisionStatus.APPROVED:
            errors.append(
                f"Decision {record.identifier!r} cannot set code_generation_ready=True while status is {record.status.value!r}."
            )
        if not record.alternatives_considered or not record.reasons_not_selected.strip():
            errors.append(
                f"Decision {record.identifier!r} cannot be code_generation_ready without documented alternatives and reasons_not_selected."
            )
        if not record.risks_identified or not record.mitigations.strip():
            errors.append(
                f"Decision {record.identifier!r} cannot be code_generation_ready without risks and mitigations."
            )
        if requirements_by_id is not None:
            for req_id in record.linked_requirements:
                req = requirements_by_id.get(req_id)
                if req is None:
                    errors.append(
                        f"Decision {record.identifier!r} references missing requirement {req_id!r}."
                    )
                    continue
                if req.approval_status != ApprovalStatus.ADMIN_APPROVED:
                    errors.append(
                        f"Decision {record.identifier!r} cannot be code_generation_ready while linked requirement {req_id!r} has approval_status={req.approval_status.value!r}."
                    )
                if req.evidence_status in (EvidenceStatus.UNRESOLVED, EvidenceStatus.DISPUTED):
                    errors.append(
                        f"Decision {record.identifier!r} cannot be code_generation_ready while linked requirement {req_id!r} has evidence_status={req.evidence_status.value!r}."
                    )
    return errors

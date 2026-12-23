"""Stage 5 review-package builder for CERBERUS.

Assembles a pre-code-generation review package linking every summary item back to
source statement IDs, displaying empty categories explicitly, and keeping
code_generation_ready false until an authorized approver and approval method are
recorded.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from cerberus.gate import ReleaseGate
from cerberus.models import (
    ApprovalStatus,
    DecisionStatus,
    EvidenceStatus,
    ReleaseState,
)
from cerberus.records import validate_decision_record
from cerberus.store import GovernanceStore
from cerberus.verification import check_records_with_policy, load_language_policy

_PACKAGE_VERSION = "1.0"
_DEFAULT_POLICY_PATH = Path("policies/language-policy.v1.json")


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _requirement_dict(req) -> dict[str, Any]:
    return {
        "identifier": req.identifier,
        "original_wording": req.original_wording,
        "source": req.source,
        "date": req.date,
        "organized_statement": req.organized_statement,
        "separate_interpretation": req.separate_interpretation,
        "evidence_status": req.evidence_status.value,
        "epistemic_type": req.epistemic_type.value,
        "rationale": req.rationale,
        "related_questions": list(req.related_questions),
        "dependencies": list(req.dependencies),
        "verification_method": req.verification_method,
        "approval_status": req.approval_status.value,
        "conflicts": list(req.conflicts),
        "evidence_references": list(req.evidence_references),
        "source_statement_ids": list(req.source_statement_ids),
        "approval_record": req.approval_record.to_dict() if req.approval_record else None,
        "source_index": list(req.source_statement_ids),
    }


def _question_dict(q) -> dict[str, Any]:
    return {
        "identifier": q.identifier,
        "question_text": q.question_text,
        "related_ids": list(q.related_ids),
        "reason": q.reason,
        "answer": q.answer,
        "answer_source": q.answer_source,
        "answer_date": q.answer_date,
        "status": q.status.value,
        "resulting_changes": list(q.resulting_changes),
        "source_index": list(q.related_ids),
    }


def _decision_dict(dec) -> dict[str, Any]:
    return {
        "identifier": dec.identifier,
        "statement": dec.statement,
        "status": dec.status.value,
        "linked_requirements": list(dec.linked_requirements),
        "rationale": dec.rationale,
        "alternatives_considered": list(dec.alternatives_considered),
        "reasons_not_selected": dec.reasons_not_selected,
        "risks_identified": list(dec.risks_identified),
        "mitigations": dec.mitigations,
        "dependencies": list(dec.dependencies),
        "owner": dec.owner,
        "approval_date": dec.approval_date,
        "code_generation_ready": dec.code_generation_ready,
        "authorized_approver": dec.authorized_approver,
        "approval_method": dec.approval_method,
        "approval_record": dec.approval_record.to_dict() if dec.approval_record else None,
        "source_index": list(dec.linked_requirements),
    }


def _statement_dict(stmt) -> dict[str, Any]:
    return {
        "identifier": stmt.identifier,
        "sequence_number": stmt.sequence_number,
        "original_wording": stmt.original_wording,
        "source": stmt.source,
        "timestamp": stmt.timestamp,
        "structuring_tag": stmt.structuring_tag.value,
        "af_tag": stmt.af_tag.value if stmt.af_tag is not None else None,
        "tag_rationale": stmt.tag_rationale,
        "related_ids": list(stmt.related_ids),
        "evidence_references": list(stmt.evidence_references),
        "status": stmt.status.value,
        "change_history": [dict(item) for item in stmt.change_history],
        "source_index": [stmt.identifier],
    }


def _load_policy(policy_path: str | Path | None) -> Any | None:
    if policy_path is None:
        if _DEFAULT_POLICY_PATH.exists():
            policy_path = _DEFAULT_POLICY_PATH
        else:
            return None
    return load_language_policy(policy_path)


def build_review_package(
    store: GovernanceStore,
    *,
    project_name: str = "",
    project_status: str = "analytical_advisory",
    policy_path: str | Path | None = None,
) -> dict[str, Any]:
    """Build a Stage 5 review package from the current store view."""
    statements = store.statements()
    questions = store.questions()
    requirements = store.requirements()
    decisions = store.decisions()
    req_by_id = store.requirements_by_id()

    # Buckets (kept separate: a-d structuring vs A/a-F/f governance).
    structuring_buckets: dict[str, list[str]] = {
        "a": [],
        "b": [],
        "c": [],
        "d": [],
        "unresolved": [],
    }
    governance_buckets: dict[str, list[str]] = {
        "A/a": [],
        "B/b": [],
        "C/c": [],
        "D/d": [],
        "E/e": [],
        "F/f": [],
    }
    for stmt in statements:
        structuring_buckets.setdefault(stmt.structuring_tag.value, []).append(stmt.identifier)
        if stmt.af_tag is not None:
            governance_buckets.setdefault(stmt.af_tag.value, []).append(stmt.identifier)

    empty_categories: list[str] = []
    for tag, ids in structuring_buckets.items():
        if not ids:
            empty_categories.append(f"structuring:{tag}")
    for tag, ids in governance_buckets.items():
        if not ids:
            empty_categories.append(f"governance:{tag}")

    # Source index: every statement ID links back to its source record.
    source_index: dict[str, dict[str, Any]] = {}
    for stmt in statements:
        source_index[stmt.identifier] = {
            "sequence_number": stmt.sequence_number,
            "source": stmt.source,
            "timestamp": stmt.timestamp,
            "structuring_tag": stmt.structuring_tag.value,
            "af_tag": stmt.af_tag.value if stmt.af_tag is not None else None,
        }

    # Assumptions: statements/requirements in assumed or proposed-but-unverified state.
    assumptions: list[dict[str, Any]] = []
    for stmt in statements:
        if stmt.status == EvidenceStatus.ASSUMED:
            assumptions.append({"identifier": stmt.identifier, "type": "statement", "source_index": [stmt.identifier]})
    for req in requirements:
        if req.evidence_status == EvidenceStatus.ASSUMED or req.approval_status == ApprovalStatus.PENDING:
            assumptions.append(
                {
                    "identifier": req.identifier,
                    "type": "requirement",
                    "source_index": list(req.source_statement_ids),
                }
            )

    # Conflicts from requirements.
    conflicts: list[dict[str, Any]] = []
    for req in requirements:
        for conflict_id in req.conflicts:
            conflicts.append(
                {
                    "requirement": req.identifier,
                    "conflicts_with": conflict_id,
                    "source_index": list(req.source_statement_ids),
                }
            )

    # Dependencies from requirements and decisions.
    dependencies: list[dict[str, Any]] = []
    for req in requirements:
        for dep in req.dependencies:
            dependencies.append(
                {
                    "requirement": req.identifier,
                    "depends_on": dep,
                    "source_index": list(req.source_statement_ids),
                }
            )
    for dec in decisions:
        for dep in dec.dependencies:
            dependencies.append(
                {
                    "decision": dec.identifier,
                    "depends_on": dep,
                    "source_index": list(dec.linked_requirements),
                }
            )

    # Risks from decisions.
    risks: list[dict[str, Any]] = []
    for dec in decisions:
        for risk in dec.risks_identified:
            risks.append(
                {
                    "decision": dec.identifier,
                    "risk": risk,
                    "mitigation": dec.mitigations,
                    "source_index": list(dec.linked_requirements),
                }
            )

    # Evidence gaps: items missing source or evidence references.
    evidence_gaps: list[dict[str, Any]] = []
    for stmt in statements:
        if not stmt.source.strip() or not stmt.evidence_references:
            evidence_gaps.append(
                {
                    "identifier": stmt.identifier,
                    "type": "statement",
                    "missing": ["source"] if not stmt.source.strip() else []
                    + (["evidence_references"] if not stmt.evidence_references else []),
                    "source_index": [stmt.identifier],
                }
            )
    for req in requirements:
        missing = []
        if not req.source.strip():
            missing.append("source")
        if not req.evidence_references:
            missing.append("evidence_references")
        if missing:
            evidence_gaps.append(
                {
                    "identifier": req.identifier,
                    "type": "requirement",
                    "missing": missing,
                    "source_index": list(req.source_statement_ids),
                }
            )

    # Unresolved items: unresolved statements, open/deferred questions, pending/unresolved/disputed requirements.
    unresolved_items: list[dict[str, Any]] = []
    for stmt in statements:
        if stmt.structuring_tag.value == "unresolved" or stmt.status == EvidenceStatus.UNRESOLVED:
            unresolved_items.append(
                {
                    "identifier": stmt.identifier,
                    "type": "statement",
                    "reason": "unresolved structuring tag or evidence status",
                    "source_index": [stmt.identifier],
                }
            )
    for q in questions:
        if q.status.value in ("open", "deferred"):
            unresolved_items.append(
                {
                    "identifier": q.identifier,
                    "type": "question",
                    "reason": f"question {q.status.value}",
                    "source_index": list(q.related_ids),
                }
            )
    for req in requirements:
        if req.approval_status != ApprovalStatus.ADMIN_APPROVED or req.evidence_status in (
            EvidenceStatus.UNRESOLVED,
            EvidenceStatus.DISPUTED,
        ):
            unresolved_items.append(
                {
                    "identifier": req.identifier,
                    "type": "requirement",
                    "reason": f"approval_status={req.approval_status.value}, evidence_status={req.evidence_status.value}",
                    "source_index": list(req.source_statement_ids),
                }
            )

    # Language findings (non-destructive).
    policy = _load_policy(policy_path)
    language_findings: list[dict[str, Any]] = []
    if policy is not None:
        checkable: list[dict[str, Any]] = []
        for req in requirements:
            checkable.append(_requirement_dict(req))
        for q in questions:
            checkable.append(_question_dict(q))
        for dec in decisions:
            checkable.append(_decision_dict(dec))
        findings = check_records_with_policy(checkable, policy, include_source_wording=False)
        language_findings = [f.to_dict() for f in findings]

    # Gate evaluation.
    blockers: list[str] = []
    decision_objs = list(decisions)
    for dec in decision_objs:
        errors = validate_decision_record(dec, req_by_id)
        blockers.extend(errors)

    has_approval = any(
        dec.status == DecisionStatus.APPROVED
        and bool(dec.authorized_approver.strip())
        and bool(dec.approval_method.strip())
        for dec in decision_objs
    )
    gate_definition_status = "defined" if has_approval else "unresolved"

    code_generation_ready_decisions = [
        dec for dec in decision_objs if dec.code_generation_ready
    ]
    code_generation_ready = False
    if gate_definition_status == "defined" and code_generation_ready_decisions and not blockers:
        code_generation_ready = True

    release_state = (
        ReleaseState.APPROVED_RELEASE.value
        if (code_generation_ready and not blockers)
        else ReleaseState.ANALYTICAL_ADVISORY.value
    )

    package: dict[str, Any] = {
        "package_version": _PACKAGE_VERSION,
        "generated_at": _utc_now(),
        "project_name": project_name,
        "project_status": project_status,
        "release_state": release_state,
        "code_generation_ready": bool(code_generation_ready),
        "gate_definition_status": gate_definition_status,
        "statements": [_statement_dict(s) for s in statements],
        "structuring_buckets": structuring_buckets,
        "governance_buckets": governance_buckets,
        "requirements": [_requirement_dict(r) for r in requirements],
        "questions": [_question_dict(q) for q in questions],
        "assumptions": assumptions,
        "conflicts": conflicts,
        "dependencies": dependencies,
        "decisions": [_decision_dict(d) for d in decisions],
        "risks": risks,
        "evidence_gaps": evidence_gaps,
        "unresolved_items": unresolved_items,
        "language_findings": language_findings,
        "empty_categories": empty_categories,
        "source_index": source_index,
        "blockers": blockers,
    }
    return package


def validate_package(package: dict[str, Any], schema: dict[str, Any]) -> list[str]:
    """Validate the review package against a Draft 2020-12 schema."""
    from cerberus.schema_validator import validate_instance

    return validate_instance(package, schema)


def to_markdown(package: dict[str, Any]) -> str:
    """Render the review package as a Markdown report."""
    lines: list[str] = []
    lines.append(f"# Stage 5 Review Package — {package.get('project_name', '(unnamed)')}")
    lines.append(f"Generated: {package.get('generated_at')}")
    lines.append(f"Package version: {package.get('package_version')}")
    lines.append("")
    lines.append("## Gate Status")
    lines.append(f"- Release state: {package.get('release_state')}")
    lines.append(f"- Code generation ready: {package.get('code_generation_ready')}")
    lines.append(f"- Gate definition status: {package.get('gate_definition_status')}")
    if package.get("blockers"):
        lines.append("- Blockers:")
        for blocker in package["blockers"]:
            lines.append(f"  - {blocker}")
    else:
        lines.append("- Blockers: none")
    lines.append("")

    lines.append("## Statements (sequence order)")
    for stmt in package.get("statements", []):
        lines.append(
            f"- [{stmt['sequence_number']}] {stmt['identifier']} — {stmt['source']} "
            f"({stmt['structuring_tag']} / {stmt['af_tag']})"
        )
    lines.append("")

    lines.append("## Structuring Buckets (a-d)")
    for tag in ("a", "b", "c", "d", "unresolved"):
        ids = package.get("structuring_buckets", {}).get(tag, [])
        marker = " (empty)" if not ids else ""
        lines.append(f"- **{tag}**: {', '.join(ids) or '—'}{marker}")
    lines.append("")

    lines.append("## Governance Buckets (A/a-F/f)")
    for tag in ("A/a", "B/b", "C/c", "D/d", "E/e", "F/f"):
        ids = package.get("governance_buckets", {}).get(tag, [])
        marker = " (empty)" if not ids else ""
        lines.append(f"- **{tag}**: {', '.join(ids) or '—'}{marker}")
    lines.append("")

    lines.append("## Requirements")
    for req in package.get("requirements", []):
        lines.append(
            f"- {req['identifier']} — approval={req['approval_status']}, evidence={req['evidence_status']} "
            f"(sources: {', '.join(req['source_statement_ids']) or '—'})"
        )
    lines.append("")

    lines.append("## Questions")
    for q in package.get("questions", []):
        lines.append(f"- {q['identifier']} [{q['status']}] — {q['question_text']}")
    lines.append("")

    lines.append("## Decisions")
    for dec in package.get("decisions", []):
        lines.append(f"- {dec['identifier']} [{dec['status']}] — code_gen_ready={dec['code_generation_ready']}")
    lines.append("")

    lines.append("## Empty Categories")
    for cat in package.get("empty_categories", []):
        lines.append(f"- {cat}")
    if not package.get("empty_categories"):
        lines.append("- none")
    lines.append("")

    lines.append("## Unresolved Items")
    for item in package.get("unresolved_items", []):
        lines.append(f"- {item['identifier']} ({item['type']}): {item['reason']}")
    if not package.get("unresolved_items"):
        lines.append("- none")
    lines.append("")

    lines.append("## Blockers")
    for blocker in package.get("blockers", []):
        lines.append(f"- {blocker}")
    if not package.get("blockers"):
        lines.append("- none")
    lines.append("")

    return "\n".join(lines)


def write_json(package: dict[str, Any], path: str | Path) -> None:
    """Write the review package as JSON to disk."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as handle:
        json.dump(package, handle, indent=2)
        handle.write("\n")


def write_markdown(package: dict[str, Any], path: str | Path) -> None:
    """Write the review package as Markdown to disk."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as handle:
        handle.write(to_markdown(package))

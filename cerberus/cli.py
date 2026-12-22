"""Command-line interface for CERBERUS validation, pipeline execution, and release gates."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Sequence

MAX_JSON_INPUT_BYTES = 2 * 1024 * 1024  # 2 MiB safety limit for local CLI input

from cerberus.gate import ReleaseGate
from cerberus.models import (
    AFTag,
    ApprovalStatus,
    DecisionRecord,
    DecisionStatus,
    EvidenceStatus,
    EpistemicType,
    QuestionStatus,
    StructuringTag,
)
from cerberus.pipeline import FiveStepPipeline, PipelineError
from cerberus.review_package import build_review_package, validate_package, write_json, write_markdown
from cerberus.schema_validator import load_schema, validate_instance
from cerberus.store import GovernanceStore
from cerberus.verification import (
    ContinuousVerifier,
    check_records_with_policy,
    load_language_policy,
)


def _read_json_input(input_arg: str) -> Any:
    if input_arg == "-":
        raw = sys.stdin.buffer.read(MAX_JSON_INPUT_BYTES + 1)
        if len(raw) > MAX_JSON_INPUT_BYTES:
            raise ValueError(f"JSON input exceeds {MAX_JSON_INPUT_BYTES} byte limit.")
        return json.loads(raw.decode("utf-8"))
    path = Path(input_arg)
    if not path.exists() or not path.is_file():
        raise ValueError(f"Input file not found: {path}")
    size = path.stat().st_size
    if size > MAX_JSON_INPUT_BYTES:
        raise ValueError(f"JSON input exceeds {MAX_JSON_INPUT_BYTES} byte limit.")
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _cmd_verify(args: argparse.Namespace) -> int:
    payload = _read_json_input(args.input)
    verifier = ContinuousVerifier()
    if isinstance(payload, dict) and "items" in payload:
        items = list(payload["items"])
    elif isinstance(payload, list):
        items = payload
    elif isinstance(payload, dict):
        items = [payload]
    else:
        raise ValueError("verify input must be a JSON object or array of objects.")
    report = verifier.verify_items(args.step, items)
    print(json.dumps(report.to_dict(), indent=2))
    return 0 if report.passed else 1


def _cmd_pipeline(args: argparse.Namespace) -> int:
    payload = _read_json_input(args.input)
    if not isinstance(payload, dict):
        raise ValueError("pipeline input must be a JSON object.")
    pipeline = FiveStepPipeline()
    try:
        result = pipeline.run(payload)
    except PipelineError as exc:
        print(json.dumps({"completed": False, "error": str(exc)}, indent=2))
        return 1
    print(json.dumps(result.to_dict(), indent=2))
    return 0 if result.completed else 1


def _cmd_validate_record(args: argparse.Namespace) -> int:
    schema = load_schema(args.schema)
    instance = _read_json_input(args.input)
    errors = validate_instance(instance, schema)
    output = {"valid": len(errors) == 0, "schema": str(args.schema), "errors": errors}
    print(json.dumps(output, indent=2))
    return 0 if not errors else 1


def _cmd_check_gate(args: argparse.Namespace) -> int:
    payload = _read_json_input(args.input)
    if not isinstance(payload, dict):
        raise ValueError("check-gate input must be a JSON object.")

    analytical_output = dict(payload.get("analytical_output") or {})
    four_pillar = dict(payload.get("four_pillar_audit") or {})
    human_auth = payload.get("human_authorization")
    raw_decisions = list(payload.get("decisions") or [])
    decisions = [
        DecisionRecord(
            identifier=str(item.get("identifier") or ""),
            statement=str(item.get("statement") or ""),
            status=DecisionStatus(str(item.get("status") or DecisionStatus.PROPOSED.value)),
            linked_requirements=list(item.get("linked_requirements") or []),
            rationale=str(item.get("rationale") or ""),
            alternatives_considered=list(item.get("alternatives_considered") or []),
            reasons_not_selected=str(item.get("reasons_not_selected") or ""),
            risks_identified=list(item.get("risks_identified") or []),
            mitigations=str(item.get("mitigations") or ""),
            dependencies=list(item.get("dependencies") or []),
            owner=str(item.get("owner") or ""),
            approval_date=item.get("approval_date"),
            code_generation_ready=bool(item.get("code_generation_ready", False)),
        )
        for item in raw_decisions
    ]

    evaluation = ReleaseGate().evaluate(
        analytical_output=analytical_output,
        four_pillar_audit=four_pillar,
        human_authorization=human_auth,
        decision_records=decisions or None,
    )
    print(json.dumps(evaluation.to_dict(), indent=2))
    return 0 if evaluation.approved else 1


def _parse_list(value: str | None) -> list[str]:
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def _load_store(path: str) -> GovernanceStore:
    store = GovernanceStore(path)
    store.load()
    return store


def _record_to_dict(record: Any) -> dict[str, Any]:
    return record.to_dict() if hasattr(record, "to_dict") else dict(record)


def _cmd_init(args: argparse.Namespace) -> int:
    store = GovernanceStore(args.path, project_name=args.project_name, project_description=args.project_description)
    store._append(
        "init",
        "store",
        {
            "project_name": args.project_name or "",
            "project_description": args.project_description or "",
        },
    )
    print(json.dumps({"path": str(store.path), "events": 1, "project_name": store.project_name}, indent=2))
    return 0


def _cmd_add_statement(args: argparse.Namespace) -> int:
    store = _load_store(args.store)
    record = store.add_statement(
        identifier=args.id,
        original_wording=args.wording,
        source=args.source,
        timestamp=args.timestamp,
        structuring_tag=args.structuring_tag,
        af_tag=args.af_tag,
        tag_rationale=args.rationale,
        related_ids=tuple(_parse_list(args.related_ids)),
        evidence_references=tuple(_parse_list(args.evidence_references)),
        status=args.status,
    )
    print(json.dumps(_record_to_dict(record), indent=2))
    return 0


def _cmd_add_question(args: argparse.Namespace) -> int:
    store = _load_store(args.store)
    record = store.add_question(
        identifier=args.id,
        question_text=args.question_text,
        related_ids=tuple(_parse_list(args.related_ids)),
        reason=args.reason,
        status=args.status,
    )
    print(json.dumps(_record_to_dict(record), indent=2))
    return 0


def _cmd_answer_question(args: argparse.Namespace) -> int:
    store = _load_store(args.store)
    event = store.answer_question(
        identifier=args.id,
        answer=args.answer,
        answer_source=args.answer_source,
        answer_date=args.answer_date,
        reason=args.reason,
        resulting_changes=tuple(_parse_list(args.resulting_changes)),
    )
    print(json.dumps(event, indent=2))
    return 0


def _cmd_add_requirement(args: argparse.Namespace) -> int:
    store = _load_store(args.store)
    record = store.add_requirement(
        identifier=args.id,
        original_wording=args.original_wording,
        source=args.source,
        date=args.date,
        organized_statement=args.organized_statement,
        separate_interpretation=args.separate_interpretation,
        evidence_status=args.evidence_status,
        epistemic_type=args.epistemic_type,
        rationale=args.rationale,
        related_questions=_parse_list(args.related_questions),
        dependencies=_parse_list(args.dependencies),
        verification_method=args.verification_method,
        approval_status=args.approval_status,
        conflicts=_parse_list(args.conflicts),
        evidence_references=_parse_list(args.evidence_references),
        source_statement_ids=_parse_list(args.source_statement_ids),
    )
    print(json.dumps(_record_to_dict(record), indent=2))
    return 0


def _cmd_correct(args: argparse.Namespace) -> int:
    store = _load_store(args.store)
    event = store.correct_statement(
        target_id=args.target_id,
        field=args.field,
        new_value=args.new_value,
        reason=args.reason,
        actor=args.actor,
    )
    print(json.dumps(event, indent=2))
    return 0


def _cmd_retag(args: argparse.Namespace) -> int:
    store = _load_store(args.store)
    event = store.retag_statement(
        target_id=args.target_id,
        structuring_tag=args.structuring_tag,
        af_tag=args.af_tag,
        tag_rationale=args.rationale,
        reason=args.reason,
    )
    print(json.dumps(event, indent=2))
    return 0


def _cmd_add_decision(args: argparse.Namespace) -> int:
    store = _load_store(args.store)
    record = store.add_decision(
        identifier=args.id,
        statement=args.statement,
        status=args.status,
        linked_requirements=_parse_list(args.linked_requirements),
        rationale=args.rationale,
        alternatives_considered=_parse_list(args.alternatives),
        reasons_not_selected=args.reasons_not_selected,
        risks_identified=_parse_list(args.risks),
        mitigations=args.mitigations,
        dependencies=_parse_list(args.dependencies),
        owner=args.owner,
        approval_date=args.approval_date,
        code_generation_ready=args.code_generation_ready,
        authorized_approver=args.authorized_approver,
        approval_method=args.approval_method,
    )
    print(json.dumps(_record_to_dict(record), indent=2))
    return 0


def _cmd_review_package(args: argparse.Namespace) -> int:
    store = _load_store(args.store)
    package = build_review_package(
        store,
        project_name=args.project_name,
        project_status=args.project_status,
        policy_path=args.policy_path,
    )
    schema_errors: list[str] = []
    if args.validate_schema:
        schema = load_schema(args.schema)
        schema_errors = validate_package(package, schema)
    output = {"package": package, "schema_valid": not schema_errors, "schema_errors": schema_errors}
    if args.output:
        write_json(package, args.output)
    if args.markdown:
        write_markdown(package, args.markdown)
    print(json.dumps(output, indent=2))
    return 0 if not schema_errors else 1


def _cmd_check_language(args: argparse.Namespace) -> int:
    store = _load_store(args.store)
    policy = load_language_policy(args.policy_path) if args.policy_path else None
    if policy is None:
        print(json.dumps({"error": "no language policy found"}, indent=2))
        return 1
    checkable: list[dict[str, Any]] = []
    for req in store.requirements():
        checkable.append(req.to_dict())
    for q in store.questions():
        checkable.append(q.to_dict())
    for dec in store.decisions():
        checkable.append(dec.to_dict())
    findings = check_records_with_policy(checkable, policy, include_source_wording=False)
    print(json.dumps({"findings": [f.to_dict() for f in findings]}, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="cerberus",
        description="CERBERUS evidence-first verification, pipeline, schema, and gate CLI.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    verify_p = subparsers.add_parser("verify", help="Run continuous six-check verification.")
    verify_p.add_argument("--step", default="generate", help="Workflow step name.")
    verify_p.add_argument("--input", default="-", help="JSON file path or '-' for stdin.")
    verify_p.set_defaults(func=_cmd_verify)

    pipe_p = subparsers.add_parser("pipeline", help="Run the 5-step SELECT->GENERATE pipeline.")
    pipe_p.add_argument("--input", default="-", help="JSON file path or '-' for stdin.")
    pipe_p.set_defaults(func=_cmd_pipeline)

    val_p = subparsers.add_parser("validate-record", help="Validate JSON against a CERBERUS schema.")
    val_p.add_argument("--schema", required=True, help="Path to JSON Schema file.")
    val_p.add_argument("--input", default="-", help="JSON file path or '-' for stdin.")
    val_p.set_defaults(func=_cmd_validate_record)

    gate_p = subparsers.add_parser("check-gate", help="Evaluate release separation and human gate.")
    gate_p.add_argument("--input", default="-", help="JSON file path or '-' for stdin.")
    gate_p.set_defaults(func=_cmd_check_gate)

    init_p = subparsers.add_parser("init", help="Create a new governance store file.")
    init_p.add_argument("--path", required=True, help="Path to the JSONL store file.")
    init_p.add_argument("--project-name", default="", help="Optional project name.")
    init_p.add_argument("--project-description", default="", help="Optional project description.")
    init_p.set_defaults(func=_cmd_init)

    stmt_p = subparsers.add_parser("add-statement", help="Stage 1: append a verbatim statement.")
    stmt_p.add_argument("--store", required=True, help="Path to the governance store file.")
    stmt_p.add_argument("--id", required=True, help="Statement identifier (e.g. ST-1).")
    stmt_p.add_argument("--wording", required=True, help="Original wording (verbatim).")
    stmt_p.add_argument("--source", required=True, help="Source of the statement.")
    stmt_p.add_argument("--timestamp", required=True, help="ISO-8601 timestamp.")
    stmt_p.add_argument("--structuring-tag", choices=["a", "b", "c", "d", "unresolved"], default="unresolved", help="a-d structuring tag.")
    stmt_p.add_argument("--af-tag", choices=["A/a", "B/b", "C/c", "D/d", "E/e", "F/f"], default=None, help="A/a-F/f governance tag.")
    stmt_p.add_argument("--rationale", default="", help="Tag rationale.")
    stmt_p.add_argument("--related-ids", default="", help="Comma-separated related statement IDs.")
    stmt_p.add_argument("--evidence-references", default="", help="Comma-separated evidence references.")
    stmt_p.add_argument("--status", choices=["confirmed", "proposed", "assumed", "disputed", "unresolved"], default="proposed", help="Evidence status.")
    stmt_p.set_defaults(func=_cmd_add_statement)

    q_p = subparsers.add_parser("add-question", help="Stage 2: register a clarification question.")
    q_p.add_argument("--store", required=True, help="Path to the governance store file.")
    q_p.add_argument("--id", required=True, help="Question identifier (e.g. Q-1).")
    q_p.add_argument("--question-text", required=True, help="The question text.")
    q_p.add_argument("--reason", default="", help="Why the question is open.")
    q_p.add_argument("--related-ids", default="", help="Comma-separated related IDs.")
    q_p.add_argument("--status", choices=["open", "answered", "deferred"], default="open", help="Question status.")
    q_p.set_defaults(func=_cmd_add_question)

    ans_p = subparsers.add_parser("answer-question", help="Stage 2: answer a question.")
    ans_p.add_argument("--store", required=True, help="Path to the governance store file.")
    ans_p.add_argument("--id", required=True, help="Question identifier.")
    ans_p.add_argument("--answer", required=True, help="The answer text.")
    ans_p.add_argument("--answer-source", default="", help="Source of the answer.")
    ans_p.add_argument("--answer-date", default="", help="Date the answer was given.")
    ans_p.add_argument("--reason", default="", help="Reason for the answer.")
    ans_p.add_argument("--resulting-changes", default="", help="Comma-separated resulting change IDs.")
    ans_p.set_defaults(func=_cmd_answer_question)

    req_p = subparsers.add_parser("add-requirement", help="Stage 3: add a requirement linked to statements.")
    req_p.add_argument("--store", required=True, help="Path to the governance store file.")
    req_p.add_argument("--id", required=True, help="Requirement identifier.")
    req_p.add_argument("--original-wording", required=True, help="Original requirement wording.")
    req_p.add_argument("--source", required=True, help="Source of the requirement.")
    req_p.add_argument("--date", required=True, help="Requirement date.")
    req_p.add_argument("--organized-statement", required=True, help="Organized statement.")
    req_p.add_argument("--separate-interpretation", required=True, help="Separate interpretation.")
    req_p.add_argument("--rationale", default="", help="Rationale.")
    req_p.add_argument("--evidence-status", choices=["confirmed", "proposed", "assumed", "disputed", "unresolved"], default="proposed")
    req_p.add_argument("--epistemic-type", choices=["source_material", "verified_finding", "interpretation", "hypothesis", "recommendation"], default="source_material")
    req_p.add_argument("--related-questions", default="", help="Comma-separated question IDs.")
    req_p.add_argument("--dependencies", default="", help="Comma-separated dependency IDs.")
    req_p.add_argument("--verification-method", default="", help="Verification method.")
    req_p.add_argument("--approval-status", choices=["pending", "admin_approved", "rejected", "deferred"], default="pending")
    req_p.add_argument("--conflicts", default="", help="Comma-separated conflicting requirement IDs.")
    req_p.add_argument("--evidence-references", default="", help="Comma-separated evidence references.")
    req_p.add_argument("--source-statement-ids", default="", help="Comma-separated source statement IDs.")
    req_p.set_defaults(func=_cmd_add_requirement)

    corr_p = subparsers.add_parser("correct", help="Stage 4: append a traceable correction.")
    corr_p.add_argument("--store", required=True, help="Path to the governance store file.")
    corr_p.add_argument("--target-id", required=True, help="Statement identifier to correct.")
    corr_p.add_argument("--field", required=True, help="Field being corrected (not original_wording).")
    corr_p.add_argument("--new-value", required=True, help="New value for the field.")
    corr_p.add_argument("--reason", required=True, help="Reason for the correction.")
    corr_p.add_argument("--actor", default="", help="Actor making the correction.")
    corr_p.set_defaults(func=_cmd_correct)

    retag_p = subparsers.add_parser("retag", help="Stage 4: append a traceable tag change.")
    retag_p.add_argument("--store", required=True, help="Path to the governance store file.")
    retag_p.add_argument("--target-id", required=True, help="Statement identifier to retag.")
    retag_p.add_argument("--structuring-tag", choices=["a", "b", "c", "d", "unresolved"], default=None, help="a-d structuring tag.")
    retag_p.add_argument("--af-tag", choices=["A/a", "B/b", "C/c", "D/d", "E/e", "F/f"], default=None, help="A/a-F/f governance tag.")
    retag_p.add_argument("--rationale", default="", help="Tag rationale.")
    retag_p.add_argument("--reason", required=True, help="Reason for the tag change.")
    retag_p.set_defaults(func=_cmd_retag)

    dec_p = subparsers.add_parser("add-decision", help="Stage 4/5: record a decision.")
    dec_p.add_argument("--store", required=True, help="Path to the governance store file.")
    dec_p.add_argument("--id", required=True, help="Decision identifier.")
    dec_p.add_argument("--statement", required=True, help="Decision statement.")
    dec_p.add_argument("--status", choices=["proposed", "approved", "rejected", "deferred"], default="proposed")
    dec_p.add_argument("--linked-requirements", default="", help="Comma-separated linked requirement IDs.")
    dec_p.add_argument("--rationale", default="", help="Decision rationale.")
    dec_p.add_argument("--alternatives", default="", help="Comma-separated alternatives considered.")
    dec_p.add_argument("--reasons-not-selected", default="", help="Reasons alternatives not selected.")
    dec_p.add_argument("--risks", default="", help="Comma-separated risks identified.")
    dec_p.add_argument("--mitigations", default="", help="Mitigations.")
    dec_p.add_argument("--dependencies", default="", help="Comma-separated dependency IDs.")
    dec_p.add_argument("--owner", default="", help="Decision owner.")
    dec_p.add_argument("--approval-date", default=None, help="Approval date.")
    dec_p.add_argument("--code-generation-ready", action="store_true", help="Mark code generation ready.")
    dec_p.add_argument("--authorized-approver", default="", help="Authorized approver.")
    dec_p.add_argument("--approval-method", default="", help="Approval method.")
    dec_p.set_defaults(func=_cmd_add_decision)

    rp_p = subparsers.add_parser("review-package", help="Stage 5: emit review package + gate check.")
    rp_p.add_argument("--store", required=True, help="Path to the governance store file.")
    rp_p.add_argument("--output", help="Write package JSON to this path.")
    rp_p.add_argument("--markdown", help="Write package Markdown to this path.")
    rp_p.add_argument("--project-name", default="", help="Project name.")
    rp_p.add_argument("--project-status", default="analytical_advisory", help="Project status.")
    rp_p.add_argument("--policy-path", default=None, help="Path to language policy JSON.")
    rp_p.add_argument("--validate-schema", action="store_true", help="Validate package against review-package schema.")
    rp_p.add_argument("--schema", default="schemas/review-package.schema.json", help="Schema path for validation.")
    rp_p.set_defaults(func=_cmd_review_package)

    lang_p = subparsers.add_parser("check-language", help="Run non-destructive language policy check.")
    lang_p.add_argument("--store", required=True, help="Path to the governance store file.")
    lang_p.add_argument("--policy-path", default="policies/language-policy.v1.json", help="Path to language policy JSON.")
    lang_p.set_defaults(func=_cmd_check_language)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CERBERUS CLI and return an exit status code."""
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))

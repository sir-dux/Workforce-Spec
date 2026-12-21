"""Command-line interface for CERBERUS validation, pipeline execution, and release gates."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Sequence

from cerberus.gate import ReleaseGate
from cerberus.models import DecisionRecord, DecisionStatus
from cerberus.pipeline import FiveStepPipeline, PipelineError
from cerberus.schema_validator import load_schema, validate_instance
from cerberus.verification import ContinuousVerifier


def _read_json_input(input_arg: str) -> Any:
    if input_arg == "-":
        return json.load(sys.stdin)
    path = Path(input_arg)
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

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CERBERUS CLI and return an exit status code."""
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))

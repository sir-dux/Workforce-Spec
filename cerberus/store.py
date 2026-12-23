"""Append-only JSONL governance store for CERBERUS.

Preserves original wording untouched, assigns monotonic sequence numbers
independent of timestamps, and records corrections/tag changes/answers/approvals
as append-only linked entries referencing target_id and supersedes/reason.
"""

from __future__ import annotations

import json
import os
import tempfile
from dataclasses import asdict, is_dataclass
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any

from cerberus.models import (
    AFTag,
    ApprovalRecord,
    ApprovalStatus,
    DecisionRecord,
    DecisionStatus,
    EvidenceStatus,
    EpistemicType,
    QuestionRecord,
    QuestionStatus,
    RequirementRecord,
    StatementRecord,
    StructuringTag,
)


class GovernanceStoreError(ValueError):
    """Raised when a governance store operation violates append-only rules."""


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _serialize(value: Any) -> Any:
    """Convert a value to a JSON-compatible primitive."""
    if isinstance(value, Enum):
        return value.value
    if is_dataclass(value):
        return _serialize(asdict(value))
    if isinstance(value, dict):
        return {str(k): _serialize(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_serialize(v) for v in value]
    return value


def _dict_to_statement(data: dict[str, Any]) -> StatementRecord:
    return StatementRecord(
        identifier=str(data["identifier"]),
        sequence_number=int(data["sequence_number"]),
        original_wording=str(data["original_wording"]),
        source=str(data["source"]),
        timestamp=str(data["timestamp"]),
        structuring_tag=StructuringTag(data.get("structuring_tag") or StructuringTag.UNRESOLVED.value),
        af_tag=AFTag(data["af_tag"]) if data.get("af_tag") is not None else None,
        tag_rationale=str(data.get("tag_rationale") or ""),
        related_ids=tuple(str(x) for x in (data.get("related_ids") or [])),
        evidence_references=tuple(str(x) for x in (data.get("evidence_references") or [])),
        status=EvidenceStatus(data.get("status") or EvidenceStatus.PROPOSED.value),
        change_history=tuple(
            {str(k): v for k, v in item.items()} for item in (data.get("change_history") or [])
        ),
    )


def _dict_to_question(data: dict[str, Any]) -> QuestionRecord:
    return QuestionRecord(
        identifier=str(data["identifier"]),
        question_text=str(data["question_text"]),
        related_ids=tuple(str(x) for x in (data.get("related_ids") or [])),
        reason=str(data.get("reason") or ""),
        answer=str(data.get("answer") or ""),
        answer_source=str(data.get("answer_source") or ""),
        answer_date=str(data.get("answer_date") or ""),
        status=QuestionStatus(data.get("status") or QuestionStatus.OPEN.value),
        resulting_changes=tuple(str(x) for x in (data.get("resulting_changes") or [])),
    )


def _dict_to_approval_record(data: dict[str, Any] | None) -> ApprovalRecord | None:
    if data is None:
        return None
    return ApprovalRecord(
        approver=str(data["approver"]),
        approval_method=str(data["approval_method"]),
        approved_at=str(data["approved_at"]),
    )


def _dict_to_requirement(data: dict[str, Any]) -> RequirementRecord:
    return RequirementRecord(
        identifier=str(data["identifier"]),
        original_wording=str(data["original_wording"]),
        source=str(data["source"]),
        date=str(data["date"]),
        organized_statement=str(data["organized_statement"]),
        separate_interpretation=str(data["separate_interpretation"]),
        evidence_status=EvidenceStatus(data.get("evidence_status") or EvidenceStatus.PROPOSED.value),
        epistemic_type=EpistemicType(data.get("epistemic_type") or EpistemicType.SOURCE_MATERIAL.value),
        rationale=str(data.get("rationale") or ""),
        related_questions=list(data.get("related_questions") or []),
        dependencies=list(data.get("dependencies") or []),
        verification_method=str(data.get("verification_method") or ""),
        approval_status=ApprovalStatus(data.get("approval_status") or ApprovalStatus.PENDING.value),
        conflicts=list(data.get("conflicts") or []),
        evidence_references=list(data.get("evidence_references") or []),
        source_statement_ids=list(data.get("source_statement_ids") or []),
        approval_record=_dict_to_approval_record(data.get("approval_record")),
    )


def _dict_to_decision(data: dict[str, Any]) -> DecisionRecord:
    return DecisionRecord(
        identifier=str(data["identifier"]),
        statement=str(data["statement"]),
        status=DecisionStatus(data.get("status") or DecisionStatus.PROPOSED.value),
        linked_requirements=list(data.get("linked_requirements") or []),
        rationale=str(data.get("rationale") or ""),
        alternatives_considered=list(data.get("alternatives_considered") or []),
        reasons_not_selected=str(data.get("reasons_not_selected") or ""),
        risks_identified=list(data.get("risks_identified") or []),
        mitigations=str(data.get("mitigations") or ""),
        dependencies=list(data.get("dependencies") or []),
        owner=str(data.get("owner") or ""),
        approval_date=data.get("approval_date"),
        code_generation_ready=bool(data.get("code_generation_ready", False)),
        authorized_approver=str(data.get("authorized_approver") or ""),
        approval_method=str(data.get("approval_method") or ""),
        approval_record=_dict_to_approval_record(data.get("approval_record")),
    )


def _event_path(path: Path) -> Path:
    return path


class GovernanceStore:
    """Append-only JSONL event log with a reconstructable current view."""

    def __init__(
        self,
        path: str | Path,
        project_name: str | None = None,
        project_description: str | None = None,
    ) -> None:
        self.path = Path(path)
        self.project_name = project_name or ""
        self.project_description = project_description or ""
        self._events: list[dict[str, Any]] = []
        self._next_sequence: int = 1
        self._statements: dict[str, dict[str, Any]] = {}
        self._questions: dict[str, dict[str, Any]] = {}
        self._requirements: dict[str, dict[str, Any]] = {}
        self._decisions: dict[str, dict[str, Any]] = {}
        self._loaded = False

    # ------------------------------------------------------------------ load/save

    def load(self) -> "GovernanceStore":
        """Replay the JSONL event log into the current view without erasing history."""
        self._events = []
        self._statements = {}
        self._questions = {}
        self._requirements = {}
        self._decisions = {}
        self._next_sequence = 1

        if not self.path.exists():
            self._loaded = True
            return self

        with self.path.open("r", encoding="utf-8") as handle:
            for line_number, line in enumerate(handle, start=1):
                line = line.strip()
                if not line:
                    continue
                try:
                    event = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise GovernanceStoreError(
                        f"Invalid JSON on line {line_number} of {self.path}: {exc}"
                    ) from exc
                self._apply_event(event)

        self._next_sequence = len(self._events) + 1
        self._loaded = True
        return self

    def save_snapshot(self, path: str | Path | None = None) -> None:
        """Atomically write a snapshot of all events to disk (temp-file replace)."""
        target = Path(path) if path is not None else self.path
        target.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "store_version": "1.0",
            "project_name": self.project_name,
            "project_description": self.project_description,
            "events": list(self._events),
        }
        fd, tmp_name = tempfile.mkstemp(prefix=".cerberus-", suffix=".tmp", dir=str(target.parent))
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as handle:
                json.dump(payload, handle, indent=2)
                handle.write("\n")
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(tmp_name, target)
        except BaseException:
            try:
                os.unlink(tmp_name)
            except OSError:
                pass
            raise

    # ------------------------------------------------------------------ event application

    def _apply_event(self, event: dict[str, Any]) -> None:
        """Replay a single event into the current view."""
        self._events.append(event)
        event_type = event.get("event_type")
        target_id = event.get("target_id")
        payload = event.get("payload") or {}

        if event_type == "statement":
            seq = int(event.get("sequence_number") or 0)
            if seq >= self._next_sequence:
                self._next_sequence = seq + 1
            self._statements[target_id] = payload
        elif event_type == "question":
            self._questions[target_id] = payload
        elif event_type == "requirement":
            self._requirements[target_id] = payload
        elif event_type == "decision":
            self._decisions[target_id] = payload
        elif event_type == "correction":
            stmt = self._statements.get(target_id)
            if stmt is None:
                raise GovernanceStoreError(f"Correction targets unknown statement {target_id!r}")
            field = payload.get("field")
            new_value = payload.get("new_value")
            if field == "original_wording":
                raise GovernanceStoreError("original_wording is immutable; corrections cannot overwrite it.")
            stmt[field] = new_value
            history = list(stmt.get("change_history") or [])
            history.append(
                {
                    "change_sequence": len(history) + 1,
                    "change_type": "correction",
                    "timestamp": event.get("timestamp"),
                    "actor": payload.get("actor", ""),
                    "reason": event.get("reason") or "",
                }
            )
            stmt["change_history"] = history
        elif event_type == "tag_change":
            stmt = self._statements.get(target_id)
            if stmt is None:
                raise GovernanceStoreError(f"Tag change targets unknown statement {target_id!r}")
            if "structuring_tag" in payload:
                stmt["structuring_tag"] = payload["structuring_tag"]
            if "af_tag" in payload:
                stmt["af_tag"] = payload["af_tag"]
            if "tag_rationale" in payload:
                stmt["tag_rationale"] = payload["tag_rationale"]
            history = list(stmt.get("change_history") or [])
            history.append(
                {
                    "change_sequence": len(history) + 1,
                    "change_type": "tag_change",
                    "timestamp": event.get("timestamp"),
                    "actor": payload.get("actor", ""),
                    "reason": event.get("reason") or "",
                }
            )
            stmt["change_history"] = history
        elif event_type == "answer":
            question = self._questions.get(target_id)
            if question is None:
                raise GovernanceStoreError(f"Answer targets unknown question {target_id!r}")
            question["answer"] = payload.get("answer", "")
            question["answer_source"] = payload.get("answer_source", "")
            question["answer_date"] = payload.get("answer_date", "")
            question["status"] = QuestionStatus.ANSWERED.value
            question["resulting_changes"] = list(payload.get("resulting_changes") or [])
        elif event_type == "defer":
            question = self._questions.get(target_id)
            if question is None:
                raise GovernanceStoreError(f"Defer targets unknown question {target_id!r}")
            question["status"] = QuestionStatus.DEFERRED.value
        elif event_type == "approval_requirement":
            req = self._requirements.get(target_id)
            if req is None:
                raise GovernanceStoreError(f"Approval targets unknown requirement {target_id!r}")
            req["approval_status"] = ApprovalStatus.ADMIN_APPROVED.value
            req["approval_record"] = payload.get("approval_record")
        elif event_type == "approval_decision":
            dec = self._decisions.get(target_id)
            if dec is None:
                raise GovernanceStoreError(f"Approval targets unknown decision {target_id!r}")
            dec["status"] = DecisionStatus.APPROVED.value
            dec["authorized_approver"] = payload.get("authorized_approver", "")
            dec["approval_method"] = payload.get("approval_method", "")
            dec["approval_record"] = payload.get("approval_record")
        elif event_type == "init":
            self.project_name = payload.get("project_name", "") or ""
            self.project_description = payload.get("project_description", "") or ""

    # ------------------------------------------------------------------ append

    def _append(
        self,
        event_type: str,
        target_id: str,
        payload: dict[str, Any],
        *,
        sequence_number: int | None = None,
        supersedes: str | None = None,
        reason: str | None = None,
    ) -> dict[str, Any]:
        seq = sequence_number if sequence_number is not None else self._next_sequence
        if seq < 1:
            raise GovernanceStoreError("sequence_number must be a positive integer.")
        event: dict[str, Any] = {
            "event_type": event_type,
            "event_id": f"evt-{len(self._events) + 1}",
            "target_id": target_id,
            "sequence_number": seq,
            "timestamp": _utc_now(),
            "supersedes": supersedes,
            "reason": reason,
            "payload": _serialize(payload),
        }
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(event, ensure_ascii=False))
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        self._apply_event(event)
        if event_type == "statement" and seq >= self._next_sequence:
            self._next_sequence = seq + 1
        return event

    # ------------------------------------------------------------------ statements

    def add_statement(
        self,
        *,
        identifier: str,
        original_wording: str,
        source: str,
        timestamp: str,
        structuring_tag: str | StructuringTag | None = None,
        af_tag: str | AFTag | None = None,
        tag_rationale: str = "",
        related_ids: tuple[str, ...] | list[str] | None = None,
        evidence_references: tuple[str, ...] | list[str] | None = None,
        status: str | EvidenceStatus | None = None,
        sequence_number: int | None = None,
        change_history: tuple[dict[str, Any], ...] | list[dict[str, Any]] | None = None,
    ) -> StatementRecord:
        """Stage 1: append a verbatim statement with an assigned sequence number."""
        if not identifier.strip():
            raise GovernanceStoreError("statement identifier must not be empty.")
        if not original_wording.strip():
            raise GovernanceStoreError("original_wording must not be empty.")
        if not source.strip():
            raise GovernanceStoreError("source must not be empty.")
        if identifier in self._statements:
            raise GovernanceStoreError(f"Statement {identifier!r} already exists; appends cannot overwrite.")

        record = StatementRecord(
            identifier=identifier,
            sequence_number=sequence_number if sequence_number is not None else self._next_sequence,
            original_wording=original_wording,
            source=source,
            timestamp=timestamp,
            structuring_tag=(
                StructuringTag(structuring_tag) if isinstance(structuring_tag, str) else (structuring_tag or StructuringTag.UNRESOLVED)
            ),
            af_tag=(
                AFTag(af_tag) if isinstance(af_tag, str) else (af_tag if af_tag is not None else None)
            ),
            tag_rationale=tag_rationale,
            related_ids=tuple(related_ids or []),
            evidence_references=tuple(evidence_references or []),
            status=EvidenceStatus(status) if isinstance(status, str) else (status or EvidenceStatus.PROPOSED),
            change_history=tuple(change_history or []),
        )
        self._append("statement", identifier, record.to_dict(), sequence_number=record.sequence_number)
        return record

    def correct_statement(
        self,
        *,
        target_id: str,
        field: str,
        new_value: Any,
        reason: str,
        actor: str = "",
        supersedes: str | None = None,
    ) -> dict[str, Any]:
        """Stage 4: append a traceable correction without erasing prior history."""
        if not reason.strip():
            raise GovernanceStoreError("correction reason must not be empty.")
        if field == "original_wording":
            raise GovernanceStoreError("original_wording is immutable; corrections cannot overwrite it.")
        if target_id not in self._statements:
            raise GovernanceStoreError(f"Unknown statement {target_id!r}.")
        return self._append(
            "correction",
            target_id,
            {"field": field, "new_value": new_value, "actor": actor},
            reason=reason,
            supersedes=supersedes,
        )

    def retag_statement(
        self,
        *,
        target_id: str,
        structuring_tag: str | StructuringTag | None = None,
        af_tag: str | AFTag | None = None,
        tag_rationale: str = "",
        reason: str = "",
        supersedes: str | None = None,
    ) -> dict[str, Any]:
        """Stage 4: append a traceable tag change keeping a-d separate from A/a-F/f."""
        if not reason.strip():
            raise GovernanceStoreError("retag reason must not be empty.")
        if target_id not in self._statements:
            raise GovernanceStoreError(f"Unknown statement {target_id!r}.")
        payload: dict[str, Any] = {"tag_rationale": tag_rationale}
        if structuring_tag is not None:
            payload["structuring_tag"] = (
                structuring_tag.value if isinstance(structuring_tag, StructuringTag) else structuring_tag
            )
        if af_tag is not None:
            payload["af_tag"] = af_tag.value if isinstance(af_tag, AFTag) else af_tag
        return self._append(
            "tag_change",
            target_id,
            payload,
            reason=reason,
            supersedes=supersedes,
        )

    def statements(self) -> list[StatementRecord]:
        """Return current view of all statements in sequence_number order."""
        return sorted(
            (_dict_to_statement(data) for data in self._statements.values()),
            key=lambda r: r.sequence_number,
        )

    def get_statement(self, identifier: str) -> StatementRecord:
        if identifier not in self._statements:
            raise GovernanceStoreError(f"Unknown statement {identifier!r}.")
        return _dict_to_statement(self._statements[identifier])

    # ------------------------------------------------------------------ questions

    def add_question(
        self,
        *,
        identifier: str,
        question_text: str,
        related_ids: tuple[str, ...] | list[str] | None = None,
        reason: str = "",
        status: str | QuestionStatus | None = None,
    ) -> QuestionRecord:
        """Stage 2: register an open/answered/deferred clarification question."""
        if not identifier.strip():
            raise GovernanceStoreError("question identifier must not be empty.")
        if not question_text.strip():
            raise GovernanceStoreError("question_text must not be empty.")
        if identifier in self._questions:
            raise GovernanceStoreError(f"Question {identifier!r} already exists.")
        record = QuestionRecord(
            identifier=identifier,
            question_text=question_text,
            related_ids=tuple(related_ids or []),
            reason=reason,
            status=QuestionStatus(status) if isinstance(status, str) else (status or QuestionStatus.OPEN),
        )
        self._append("question", identifier, record.to_dict())
        return record

    def answer_question(
        self,
        *,
        identifier: str,
        answer: str,
        answer_source: str = "",
        answer_date: str = "",
        reason: str = "",
        resulting_changes: tuple[str, ...] | list[str] | None = None,
    ) -> dict[str, Any]:
        """Stage 2: record an answer to an open question."""
        if identifier not in self._questions:
            raise GovernanceStoreError(f"Unknown question {identifier!r}.")
        return self._append(
            "answer",
            identifier,
            {
                "answer": answer,
                "answer_source": answer_source,
                "answer_date": answer_date,
                "resulting_changes": list(resulting_changes or []),
            },
            reason=reason,
        )

    def defer_question(self, *, identifier: str, reason: str = "") -> dict[str, Any]:
        """Stage 2: defer a question."""
        if identifier not in self._questions:
            raise GovernanceStoreError(f"Unknown question {identifier!r}.")
        return self._append("defer", identifier, {}, reason=reason)

    def questions(self) -> list[QuestionRecord]:
        return [_dict_to_question(data) for data in self._questions.values()]

    def get_question(self, identifier: str) -> QuestionRecord:
        if identifier not in self._questions:
            raise GovernanceStoreError(f"Unknown question {identifier!r}.")
        return _dict_to_question(self._questions[identifier])

    # ------------------------------------------------------------------ requirements

    def add_requirement(
        self,
        *,
        identifier: str,
        original_wording: str,
        source: str,
        date: str,
        organized_statement: str,
        separate_interpretation: str,
        evidence_status: str | EvidenceStatus | None = None,
        epistemic_type: str | EpistemicType | None = None,
        rationale: str = "",
        related_questions: list[str] | None = None,
        dependencies: list[str] | None = None,
        verification_method: str = "",
        approval_status: str | ApprovalStatus | None = None,
        conflicts: list[str] | None = None,
        evidence_references: list[str] | None = None,
        source_statement_ids: list[str] | None = None,
        approval_record: ApprovalRecord | dict[str, Any] | None = None,
    ) -> RequirementRecord:
        """Stage 3: link a requirement to source statement IDs."""
        if not identifier.strip():
            raise GovernanceStoreError("requirement identifier must not be empty.")
        if identifier in self._requirements:
            raise GovernanceStoreError(f"Requirement {identifier!r} already exists.")
        record = RequirementRecord(
            identifier=identifier,
            original_wording=original_wording,
            source=source,
            date=date,
            organized_statement=organized_statement,
            separate_interpretation=separate_interpretation,
            evidence_status=(
                EvidenceStatus(evidence_status) if isinstance(evidence_status, str) else (evidence_status or EvidenceStatus.PROPOSED)
            ),
            epistemic_type=(
                EpistemicType(epistemic_type) if isinstance(epistemic_type, str) else (epistemic_type or EpistemicType.SOURCE_MATERIAL)
            ),
            rationale=rationale,
            related_questions=list(related_questions or []),
            dependencies=list(dependencies or []),
            verification_method=verification_method,
            approval_status=(
                ApprovalStatus(approval_status) if isinstance(approval_status, str) else (approval_status or ApprovalStatus.PENDING)
            ),
            conflicts=list(conflicts or []),
            evidence_references=list(evidence_references or []),
            source_statement_ids=list(source_statement_ids or []),
            approval_record=(
                _dict_to_approval_record(approval_record) if isinstance(approval_record, dict) else approval_record
            ),
        )
        self._append("requirement", identifier, record.to_dict())
        return record

    def approve_requirement(
        self,
        *,
        identifier: str,
        approver: str,
        approval_method: str,
        approved_at: str,
        reason: str = "",
    ) -> dict[str, Any]:
        """Stage 4: record administrator approval of a requirement."""
        if identifier not in self._requirements:
            raise GovernanceStoreError(f"Unknown requirement {identifier!r}.")
        if not approver.strip() or not approval_method.strip():
            raise GovernanceStoreError("approver and approval_method must not be empty.")
        approval = ApprovalRecord(approver=approver, approval_method=approval_method, approved_at=approved_at)
        return self._append(
            "approval_requirement",
            identifier,
            {"approval_record": approval.to_dict(), "approver": approver, "method": approval_method},
            reason=reason,
        )

    def requirements(self) -> list[RequirementRecord]:
        return [_dict_to_requirement(data) for data in self._requirements.values()]

    def get_requirement(self, identifier: str) -> RequirementRecord:
        if identifier not in self._requirements:
            raise GovernanceStoreError(f"Unknown requirement {identifier!r}.")
        return _dict_to_requirement(self._requirements[identifier])

    # ------------------------------------------------------------------ decisions

    def add_decision(
        self,
        *,
        identifier: str,
        statement: str,
        status: str | DecisionStatus | None = None,
        linked_requirements: list[str] | None = None,
        rationale: str = "",
        alternatives_considered: list[str] | None = None,
        reasons_not_selected: str = "",
        risks_identified: list[str] | None = None,
        mitigations: str = "",
        dependencies: list[str] | None = None,
        owner: str = "",
        approval_date: str | None = None,
        code_generation_ready: bool = False,
        authorized_approver: str = "",
        approval_method: str = "",
        approval_record: ApprovalRecord | dict[str, Any] | None = None,
    ) -> DecisionRecord:
        """Stage 4/5: record a decision with alternatives, risks, and approval details."""
        if not identifier.strip():
            raise GovernanceStoreError("decision identifier must not be empty.")
        if identifier in self._decisions:
            raise GovernanceStoreError(f"Decision {identifier!r} already exists.")
        record = DecisionRecord(
            identifier=identifier,
            statement=statement,
            status=DecisionStatus(status) if isinstance(status, str) else (status or DecisionStatus.PROPOSED),
            linked_requirements=list(linked_requirements or []),
            rationale=rationale,
            alternatives_considered=list(alternatives_considered or []),
            reasons_not_selected=reasons_not_selected,
            risks_identified=list(risks_identified or []),
            mitigations=mitigations,
            dependencies=list(dependencies or []),
            owner=owner,
            approval_date=approval_date,
            code_generation_ready=code_generation_ready,
            authorized_approver=authorized_approver,
            approval_method=approval_method,
            approval_record=(
                _dict_to_approval_record(approval_record) if isinstance(approval_record, dict) else approval_record
            ),
        )
        self._append("decision", identifier, record.to_dict())
        return record

    def approve_decision(
        self,
        *,
        identifier: str,
        authorized_approver: str,
        approval_method: str,
        approved_at: str,
        reason: str = "",
    ) -> dict[str, Any]:
        """Stage 4/5: record authorization and approval method for a decision."""
        if identifier not in self._decisions:
            raise GovernanceStoreError(f"Unknown decision {identifier!r}.")
        if not authorized_approver.strip() or not approval_method.strip():
            raise GovernanceStoreError("authorized_approver and approval_method must not be empty.")
        approval = ApprovalRecord(approver=authorized_approver, approval_method=approval_method, approved_at=approved_at)
        return self._append(
            "approval_decision",
            identifier,
            {
                "authorized_approver": authorized_approver,
                "approval_method": approval_method,
                "approval_record": approval.to_dict(),
            },
            reason=reason,
        )

    def decisions(self) -> list[DecisionRecord]:
        return [_dict_to_decision(data) for data in self._decisions.values()]

    def get_decision(self, identifier: str) -> DecisionRecord:
        if identifier not in self._decisions:
            raise GovernanceStoreError(f"Unknown decision {identifier!r}.")
        return _dict_to_decision(self._decisions[identifier])

    # ------------------------------------------------------------------ queries

    def events(self) -> list[dict[str, Any]]:
        return list(self._events)

    def requirements_by_id(self) -> dict[str, RequirementRecord]:
        return {r.identifier: r for r in self.requirements()}

    def to_dict(self) -> dict[str, Any]:
        return {
            "store_version": "1.0",
            "project_name": self.project_name,
            "project_description": self.project_description,
            "events": list(self._events),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any], path: str | Path) -> "GovernanceStore":
        store = cls(path=path, project_name=data.get("project_name"), project_description=data.get("project_description"))
        for event in data.get("events") or []:
            store._apply_event(event)
        store._next_sequence = len(store._events) + 1
        store._loaded = True
        return store

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return f"GovernanceStore(path={self.path!r}, events={len(self._events)})"

"""Five-step CERBERUS pipeline: SELECT -> APPLY -> CONFIGURE -> STRUCTURE -> GENERATE."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

from cerberus.hypotheses import HypothesisError, HypothesisRegistry
from cerberus.models import (
    AFTag,
    ApprovalStatus,
    DecisionRecord,
    DecisionStatus,
    EpistemicType,
    EvidenceStatus,
    HypothesisEntry,
    ProvenanceEntry,
    ReleaseState,
    RequirementRecord,
    normalize_af_tag,
)
from cerberus.provenance import ProvenanceError, ProvenanceLedger
from cerberus.records import validate_decision_record, validate_requirement_record
from cerberus.verification import ContinuousVerifier, VerificationReport


class PipelineError(ValueError):
    """Raised when structural pipeline input requirements are violated."""


@dataclass(frozen=True)
class PipelineStageResult:
    """Captured state and continuous verification report for one pipeline step."""

    step: str
    verification: VerificationReport
    data: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        """Serialize stage result to a JSON-compatible dictionary."""
        return {
            "step": self.step,
            "verification": self.verification.to_dict(),
            "data": self.data,
        }


@dataclass(frozen=True)
class PipelineResult:
    """Complete execution result across the five-step pipeline."""

    completed: bool
    halted_at_step: str | None
    continuous_verification_passed: bool
    stages: list[PipelineStageResult]
    provenance: list[dict[str, Any]]
    analytical_output: dict[str, Any] | None

    def to_dict(self) -> dict[str, Any]:
        """Serialize full pipeline result to a JSON-compatible dictionary."""
        return {
            "completed": self.completed,
            "halted_at_step": self.halted_at_step,
            "continuous_verification_passed": self.continuous_verification_passed,
            "stages": [stage.to_dict() for stage in self.stages],
            "provenance": self.provenance,
            "analytical_output": self.analytical_output,
        }


def _apply_vocabulary_map(text: str, vocabulary_map: dict[str, str]) -> tuple[str, list[dict[str, str]]]:
    updated = text
    applied_changes: list[dict[str, str]] = []
    for original_term, corrected_term in vocabulary_map.items():
        pattern = re.compile(rf"\b{re.escape(original_term)}\b")
        if pattern.search(updated):
            updated = pattern.sub(corrected_term, updated)
            applied_changes.append({"original": original_term, "corrected": corrected_term})
    return updated, applied_changes


class FiveStepPipeline:
    """Executes SELECT, APPLY, CONFIGURE, STRUCTURE, and GENERATE with per-step checks."""

    def __init__(self, verifier: ContinuousVerifier | None = None) -> None:
        self.verifier = verifier or ContinuousVerifier()

    def run(self, payload: dict[str, Any]) -> PipelineResult:
        """Process a structured payload through all five stages with continuous verification."""
        topic_id = str(payload.get("topic_id") or "topic-1")
        definitions: dict[str, str] = dict(payload.get("definitions") or {})
        vocabulary_map: dict[str, str] = dict(payload.get("vocabulary_map") or {})
        raw_items: list[dict[str, Any]] = list(payload.get("items") or [])
        raw_hypotheses: list[dict[str, Any]] = list(payload.get("hypotheses") or [])
        raw_requirements: list[dict[str, Any]] = list(payload.get("requirements") or [])
        raw_decisions: list[dict[str, Any]] = list(payload.get("decisions") or [])

        if not raw_items:
            raise PipelineError("Pipeline input must include at least one item in 'items'.")

        ledger = ProvenanceLedger()
        stages: list[PipelineStageResult] = []

        # Step 1: SELECT
        selected_items, unresolved_terms = self._step_select(raw_items, definitions, ledger)
        v_select = self.verifier.verify_items("select", selected_items)
        stages.append(
            PipelineStageResult(
                step="select",
                verification=v_select,
                data={"selected_count": len(selected_items), "unresolved_terms": unresolved_terms},
            )
        )
        if not v_select.passed:
            return self._halted("select", stages, ledger)

        # Step 2: APPLY
        applied_items = self._step_apply(selected_items, vocabulary_map)
        v_apply = self.verifier.verify_items("apply", applied_items)
        stages.append(
            PipelineStageResult(
                step="apply",
                verification=v_apply,
                data={
                    "applied_count": len(applied_items),
                    "vocabulary_mappings": [
                        {"id": item["id"], "changes": item["vocabulary_changes"]}
                        for item in applied_items
                        if item["vocabulary_changes"]
                    ],
                },
            )
        )
        if not v_apply.passed:
            return self._halted("apply", stages, ledger)

        # Step 3: CONFIGURE
        configured_items = self._step_configure(applied_items)
        v_configure = self.verifier.verify_items("configure", configured_items)
        stages.append(
            PipelineStageResult(
                step="configure",
                verification=v_configure,
                data={
                    "tag_assignments": [
                        {"id": item["id"], "primary_tag": item["primary_tag"]}
                        for item in configured_items
                    ]
                },
            )
        )
        if not v_configure.passed:
            return self._halted("configure", stages, ledger)

        # Step 4: STRUCTURE
        structured_buckets, hypothesis_summary, record_errors, req_dicts, dec_dicts = (
            self._step_structure(
                topic_id,
                configured_items,
                raw_hypotheses,
                raw_requirements,
                raw_decisions,
            )
        )
        if record_errors:
            raise PipelineError("Record validation failed: " + "; ".join(record_errors))

        v_structure = self.verifier.verify_items("structure", configured_items + raw_hypotheses)
        stages.append(
            PipelineStageResult(
                step="structure",
                verification=v_structure,
                data={
                    "categories": {
                        tag: [item["id"] for item in items]
                        for tag, items in structured_buckets.items()
                    },
                    "hypothesis_comparison": hypothesis_summary,
                },
            )
        )
        if not v_structure.passed:
            return self._halted("structure", stages, ledger)

        # Step 5: GENERATE
        analytical_output = self._step_generate(
            topic_id,
            configured_items,
            structured_buckets,
            unresolved_terms,
            hypothesis_summary,
            req_dicts,
            dec_dicts,
        )
        verify_payload = analytical_output["confirmed_findings"] + analytical_output["open_and_provisional_items"]
        v_generate = self.verifier.verify_items("generate", verify_payload)
        analytical_output["continuous_verification_passed"] = v_generate.passed and all(
            stage.verification.passed for stage in stages
        )
        stages.append(
            PipelineStageResult(
                step="generate",
                verification=v_generate,
                data={
                    "release_state": analytical_output["release_state"],
                    "confirmed_count": len(analytical_output["confirmed_findings"]),
                    "open_or_provisional_count": len(analytical_output["open_and_provisional_items"]),
                },
            )
        )
        if not v_generate.passed:
            return self._halted("generate", stages, ledger)

        return PipelineResult(
            completed=True,
            halted_at_step=None,
            continuous_verification_passed=True,
            stages=stages,
            provenance=ledger.to_list(),
            analytical_output=analytical_output,
        )

    def _halted(
        self,
        step: str,
        stages: list[PipelineStageResult],
        ledger: ProvenanceLedger,
    ) -> PipelineResult:
        return PipelineResult(
            completed=False,
            halted_at_step=step,
            continuous_verification_passed=False,
            stages=stages,
            provenance=ledger.to_list(),
            analytical_output=None,
        )

    def _step_select(
        self,
        raw_items: list[dict[str, Any]],
        definitions: dict[str, str],
        ledger: ProvenanceLedger,
    ) -> tuple[list[dict[str, Any]], list[str]]:
        selected: list[dict[str, Any]] = []
        unresolved_terms: list[str] = []
        seen_unresolved: set[str] = set()

        for item in raw_items:
            item_id = str(item.get("id") or "").strip()
            timestamp = str(item.get("timestamp") or "").strip()
            source = str(item.get("source") or "").strip()
            original_wording = str(item.get("original_wording") or "").strip()
            separate_interpretation = str(item.get("separate_interpretation") or "")
            if not item_id or not timestamp or not source or not original_wording:
                raise PipelineError(
                    "Each item requires non-empty 'id', 'timestamp', 'source', and 'original_wording'."
                )

            status = EvidenceStatus(str(item.get("evidence_status") or EvidenceStatus.PROPOSED.value))
            epistemic = EpistemicType(
                str(item.get("epistemic_type") or EpistemicType.SOURCE_MATERIAL.value)
            )
            parent_ids = tuple(str(pid) for pid in (item.get("parent_ids") or ()))

            try:
                ledger.record(
                    ProvenanceEntry(
                        entry_id=item_id,
                        timestamp=timestamp,
                        source=source,
                        original_wording=original_wording,
                        separate_interpretation=separate_interpretation,
                        evidence_status=status,
                        epistemic_type=epistemic,
                        parent_ids=parent_ids,
                    )
                )
            except ProvenanceError as exc:
                raise PipelineError(str(exc)) from exc

            for term in item.get("terms") or []:
                term_str = str(term).strip()
                if term_str and term_str not in definitions and term_str not in seen_unresolved:
                    seen_unresolved.add(term_str)
                    unresolved_terms.append(term_str)

            selected.append(
                {
                    "id": item_id,
                    "timestamp": timestamp,
                    "source": source,
                    "original_wording": original_wording,
                    "separate_interpretation": separate_interpretation,
                    "evidence_status": status.value,
                    "epistemic_type": epistemic.value,
                    "parent_ids": list(parent_ids),
                    "af_tag": item.get("af_tag"),
                    "af_tags": item.get("af_tags"),
                }
            )

        return selected, unresolved_terms

    def _step_apply(
        self,
        selected_items: list[dict[str, Any]],
        vocabulary_map: dict[str, str],
    ) -> list[dict[str, Any]]:
        applied: list[dict[str, Any]] = []
        for item in selected_items:
            updated_text, changes = _apply_vocabulary_map(item["original_wording"], vocabulary_map)
            copy_item = dict(item)
            copy_item["text"] = updated_text
            copy_item["vocabulary_changes"] = changes
            applied.append(copy_item)
        return applied

    def _step_configure(self, applied_items: list[dict[str, Any]]) -> list[dict[str, Any]]:
        configured: list[dict[str, Any]] = []
        for item in applied_items:
            raw_tags = item.get("af_tags")
            if raw_tags is not None:
                if not isinstance(raw_tags, list) or len(raw_tags) != 1:
                    raise PipelineError(
                        f"Item {item['id']!r} must receive exactly one primary A-F tag; got {raw_tags!r}."
                    )
                raw_tag = raw_tags[0]
            else:
                raw_tag = item.get("af_tag")
                if not raw_tag:
                    raise PipelineError(f"Item {item['id']!r} is missing a required 'af_tag'.")

            normalized = normalize_af_tag(str(raw_tag))
            copy_item = dict(item)
            copy_item["primary_tag"] = normalized.value
            configured.append(copy_item)
        return configured

    def _step_structure(
        self,
        topic_id: str,
        configured_items: list[dict[str, Any]],
        raw_hypotheses: list[dict[str, Any]],
        raw_requirements: list[dict[str, Any]],
        raw_decisions: list[dict[str, Any]],
    ) -> tuple[
        dict[str, list[dict[str, Any]]],
        dict[str, Any],
        list[str],
        list[dict[str, Any]],
        list[dict[str, Any]],
    ]:
        buckets: dict[str, list[dict[str, Any]]] = {tag.value: [] for tag in AFTag}
        for item in configured_items:
            buckets[item["primary_tag"]].append(item)

        registry = HypothesisRegistry()
        for raw_h in raw_hypotheses:
            try:
                registry.add(
                    HypothesisEntry(
                        hypothesis_id=str(raw_h.get("hypothesis_id") or ""),
                        topic_id=str(raw_h.get("topic_id") or topic_id),
                        statement=str(raw_h.get("statement") or ""),
                        supporting_evidence=dict(
                            raw_h.get("supporting_evidence") or {"direct": [], "indirect": []}
                        ),
                        non_supporting_evidence=list(raw_h.get("non_supporting_evidence") or []),
                        limitations=list(raw_h.get("limitations") or []),
                        alternatives=list(raw_h.get("alternatives") or []),
                        risks=list(raw_h.get("risks") or []),
                        mitigations=list(raw_h.get("mitigations") or []),
                        missing_data=list(raw_h.get("missing_data") or []),
                        evidence_status=EvidenceStatus(
                            str(raw_h.get("evidence_status") or EvidenceStatus.PROPOSED.value)
                        ),
                    )
                )
            except HypothesisError as exc:
                raise PipelineError(str(exc)) from exc

        record_errors: list[str] = []
        req_objects: dict[str, RequirementRecord] = {}
        req_dicts: list[dict[str, Any]] = []
        for raw_r in raw_requirements:
            req = RequirementRecord(
                identifier=str(raw_r.get("identifier") or ""),
                original_wording=str(raw_r.get("original_wording") or ""),
                source=str(raw_r.get("source") or ""),
                date=str(raw_r.get("date") or ""),
                organized_statement=str(raw_r.get("organized_statement") or ""),
                separate_interpretation=str(raw_r.get("separate_interpretation") or ""),
                evidence_status=EvidenceStatus(
                    str(raw_r.get("evidence_status") or EvidenceStatus.PROPOSED.value)
                ),
                epistemic_type=EpistemicType(
                    str(raw_r.get("epistemic_type") or EpistemicType.SOURCE_MATERIAL.value)
                ),
                rationale=str(raw_r.get("rationale") or ""),
                related_questions=list(raw_r.get("related_questions") or []),
                dependencies=list(raw_r.get("dependencies") or []),
                verification_method=str(raw_r.get("verification_method") or ""),
                approval_status=ApprovalStatus(
                    str(raw_r.get("approval_status") or ApprovalStatus.PENDING.value)
                ),
            )
            record_errors.extend(validate_requirement_record(req))
            req_objects[req.identifier] = req
            req_dicts.append(req.to_dict())

        dec_dicts: list[dict[str, Any]] = []
        for raw_d in raw_decisions:
            dec = DecisionRecord(
                identifier=str(raw_d.get("identifier") or ""),
                statement=str(raw_d.get("statement") or ""),
                status=DecisionStatus(str(raw_d.get("status") or DecisionStatus.PROPOSED.value)),
                linked_requirements=list(raw_d.get("linked_requirements") or []),
                rationale=str(raw_d.get("rationale") or ""),
                alternatives_considered=list(raw_d.get("alternatives_considered") or []),
                reasons_not_selected=str(raw_d.get("reasons_not_selected") or ""),
                risks_identified=list(raw_d.get("risks_identified") or []),
                mitigations=str(raw_d.get("mitigations") or ""),
                dependencies=list(raw_d.get("dependencies") or []),
                owner=str(raw_d.get("owner") or ""),
                approval_date=raw_d.get("approval_date"),
                code_generation_ready=bool(raw_d.get("code_generation_ready", False)),
            )
            record_errors.extend(validate_decision_record(dec, req_objects if req_objects else None))
            dec_dicts.append(dec.to_dict())

        return buckets, registry.compare_topic(topic_id), record_errors, req_dicts, dec_dicts

    def _step_generate(
        self,
        topic_id: str,
        configured_items: list[dict[str, Any]],
        structured_buckets: dict[str, list[dict[str, Any]]],
        unresolved_terms: list[str],
        hypothesis_summary: dict[str, Any],
        req_dicts: list[dict[str, Any]],
        dec_dicts: list[dict[str, Any]],
    ) -> dict[str, Any]:
        confirmed_findings: list[dict[str, Any]] = []
        open_and_provisional: list[dict[str, Any]] = []

        for item in configured_items:
            if (
                item["evidence_status"] == EvidenceStatus.CONFIRMED.value
                and item["epistemic_type"] == EpistemicType.VERIFIED_FINDING.value
            ):
                confirmed_findings.append(item)
            else:
                open_and_provisional.append(item)

        return {
            "topic_id": topic_id,
            "release_state": ReleaseState.ANALYTICAL_ADVISORY.value,
            "advisory_only": True,
            "requires_human_authorization": True,
            "unresolved_hypotheses_excluded_from_conclusions": True,
            "confirmed_findings": confirmed_findings,
            "open_and_provisional_items": open_and_provisional,
            "structured_categories": structured_buckets,
            "unresolved_terms": unresolved_terms,
            "hypotheses_comparison": hypothesis_summary,
            "requirements": req_dicts,
            "decisions": dec_dicts,
        }

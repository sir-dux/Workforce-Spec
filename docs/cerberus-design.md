# CERBERUS Design Overview

**Version:** 1.0 | **Date:** December 21, 2026 | **Framework:** Axiom Hive Technology

## Purpose

This document describes the design of CERBERUS, a structured, evidence-first reasoning system. It explains how the system preserves uncertainty, traceability, and human control instead of producing confident answers without support.

This specification is implemented by standard-library Python modules in `cerberus/`, Draft 2020-12 JSON Schemas in `schemas/`, an Antigravity workspace skill in `.agents/skills/cerberus/`, and unit tests in `tests/`. The implementation provides local validation and analysis; it does not certify production readiness. Verification of individual deployments and acceptance of any release package remain subject to recorded checks and human approval. Where a project detail has not been supplied, it is marked as pending, unresolved, or not supplied.

Human design and approval authority remains with the designated human approver. The assistant provides advisory support only and has no independent decision-making authority.

## Advanced Reasoning Controls

CERBERUS separates evidence by status. Information is explicitly labeled as confirmed, proposed, assumed, disputed, or unresolved. It also distinguishes source material, verified findings, interpretations, hypotheses, and recommendations. This separation keeps what is known separate from what is inferred.

Competing paths remain visible. The system can record multiple hypotheses together with their supporting and non-supporting evidence, limitations, alternatives, risks, and mitigations. It does not force one premature conclusion.

Continuous verification is intended to run throughout the workflow, not only after an answer is produced. Checks cover authority, evidence, impact, emotional neutrality, supportiveness, and non-escalation.

## Advanced Information Architecture

Provenance and memory: the system keeps original statements separate from later interpretation. It tracks dates and source history and preserves chronological development without overwriting earlier records.

Structured workflow: the SELECT → APPLY → CONFIGURE → STRUCTURE → GENERATE sequence controls how inputs are defined, categorized, organized, verified, and turned into output.

Operational records: requirement and decision records preserve original wording, rationale, alternatives considered, risks, approval status, and code-generation readiness. Machine-readable JSON Schemas under `schemas/` make those controls verifiable and auditable.

## Safety and Human-Governance Design

Human authority is built in. AI output is advisory. Consequential decisions and code generation require a defined gate and authorized human approval.

Release separation prevents overclaiming. Analytical outputs stay separate from approved releases, so unresolved hypotheses are not presented as established conclusions.

Non-destructive constraints: the design aims to avoid coercive automation, unsupported claims, biased conclusions, and invalidation of users' ideas or methods.

## Why This Is More Than Ordinary Documentation

CERBERUS combines research support, versioned knowledge management, hypothesis tracking, safety checks, role-based documentation, and approval controls into one governed process. The document's central innovation is not autonomous decision-making; it is making complex reasoning traceable, reviewable, and safer for human decision-makers.

## Implementation & Related Documents

- [CERBERUS Python Package](../cerberus/__init__.py) — models, provenance ledger, hypothesis registry, continuous verifier, 5-step pipeline, and release gate
- [CERBERUS Workspace Skill](../.agents/skills/cerberus/SKILL.md) — Antigravity skill instructions, helper script, checklist, and sample JSON session
- [System Architecture](../SYSTEM_ARCHITECTURE.md) — overall system layout and operating model
- [Information Governance](information-governance.md) — A-F tagging and dynamic structuring
- [Hypothesis Management](hypothesis-management.md) — alternative paths and evidence differentiation
- [Five-Step Implementation Sequence](five-step-implementation-sequence.md) — the SELECT to GENERATE pipeline
- [JSON Schemas Status](../JSON_SCHEMAS_STATUS.md) — machine-readable schema status and `schemas/*.schema.json` index
- [AI Assistant Boundaries](ai-assistant-boundaries.md) — assistant identity and human-authority boundaries

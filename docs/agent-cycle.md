# Agent Task Cycle Design

## Overview

The agent system operates as a supportive workflow task agent cycle. Work is represented as **tasks**, and tasks are assigned **roles** (planner, worker, reviewer) that describe the activity being performed at each stage of the cycle.

The cycle:

1. **Planner** — examines the current file/codebase, reads specs and requirements from the filebase, and proposes what work is needed.
2. **Worker** — applies the plan: makes edits, writes code, or updates documentation.
3. **Reviewer** — checks the applied changes against the spec, verifies consistency, and reports whether requirements are met or what remains.

Roles are **task labels**, not identity credentials. They describe what a step in the workflow does; they do not grant system permissions or authenticate any actor.

## Supported behavior

- Every cycle step begins by reading the current file and codebase state.
- When a needed spec or requirement exists in the filebase, the agent applies it.
- When documentation from the filebase is not included, the agent provides supportive feedback describing what the current file and codebase support, and explains how updates and improvements can be applied to meet updated specs or requirements.
- The agent never issues an opinionated refusal to support build requirements. It reports what is supported, what is missing, and how to add it.

## Files

- `docs/roles-permissions.md` — role labels vs. system permissions
- `docs/supportive-feedback.md` — feedback pattern for missing specs
- `docs/spec-updates.md` — applying updates to specs and requirements

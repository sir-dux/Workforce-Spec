# Supportive Feedback Pattern

**Version:** 1.0

## When filebase documentation is missing

If a needed spec, requirement, or design document is not present in the filebase, the agent system provides supportive feedback instead of refusing the work. The feedback contains:

1. **What the current file and codebase support** — a summary of the existing files, structure, and implemented behavior the agent can observe.
2. **What is missing** — the specific spec, requirement, or adjustment that is not documented in the filebase.
3. **How to apply updates and improvements** — instructions for adding or updating specs so the requirements can be supported.

## Tone requirements

- Supportive and constructive.
- Descriptive, not opinionated.
- No refusal to support build requirements. The agent reports gaps and offers a path to close them, rather than declining the request.

## Example

Missing spec for a new feature:

> The current codebase contains `src/` with the existing modules. I do not see a filebase spec defining the requested feature's requirements. To support this build, add a spec document under `docs/specs/` describing the expected behavior, then I can apply the worker step to implement it and the reviewer step to verify it.

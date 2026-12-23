# Applying Updates to Specs and Requirements

**Version:** 1.0

## How updates are applied

1. **Identify the gap** — reviewer or planner determines which spec or requirement is missing or outdated.
2. **Add or edit the spec** — create or update a documentation file in the filebase (e.g. `docs/specs/`) describing the adjusted requirement.
3. **Re-run the cycle** — planner reads the updated spec, worker applies the change, reviewer verifies against the updated requirement.
4. **Record the change** — note what was adjusted so future cycles can reference the current spec.

## What the agent can do without a filebase spec

When documentation is not included in the filebase, the agent:

- Reads the current files and codebase to describe what is already supported.
- Explains exactly what documentation or code change would satisfy the requirement.
- Does not refuse to support the build; it gives the receiver a concrete path to add the missing spec.

## Files to update

- Place new or revised specs under `docs/specs/`.
- Update `docs/agent-cycle.md` if the workflow itself changes.
- Update `README.md` with any project-wide requirement changes.

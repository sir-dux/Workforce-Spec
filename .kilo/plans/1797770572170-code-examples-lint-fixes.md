# Plan: Fix CODE_EXAMPLES.md markdownlint Issues

## Goal

Fix all 5 markdownlint violations in CODE_EXAMPLES.md so the file passes linting without errors.

## Current State (from lint report)

CODE_EXAMPLES.md has 5 violations:

| Rule | ID | Line(s) | Issue |
| ----- | --- | ------- | ----- |
| MD022 | blanks-around-headings | 1-2 | Heading at line 2 not surrounded by blank lines (line 1 above, line 3 below) |
| MD040 | fenced-code-language | 54, 71, 79 | Fenced code blocks missing language specifier |
| MD009 | no-trailing-spaces | 96 | Trailing space at column 132 |
| MD032 | blanks-around-lists | 99 | List not surrounded by blank lines |
| MD047 | single-trailing-newline | 102 | File does not end with exactly one newline |

## Context

- CODE_EXAMPLES.md is at repo root: `C:\Users\College Worksplace\Desktop\Workforce Spec\CODE_EXAMPLES.md`
- File is 102 lines, Draft status, Version 1.0
- Contains conceptual (non-executable) examples: A-F tagging JSON, audit record JSON, state transition diagram (text), role labels (text), five-step pipeline (text)
- No implementation-capable agent can run here — Plan Mode only creates/edits plan files

## Required Fixes

1. **MD022 (line 2)**: Add blank line before the level-2 heading at line 2 (`## Workforce Spec – ...`) so line 1 heading and line 2 heading are separated by a blank line. Also verify all other headings have blank lines above and below.

2. **MD040 (lines 54, 71, 79)**: Add language specifiers to the three fenced code blocks that lack them:
   - Line 54: state transition diagram — add `text` or `mermaid` or `textual`
   - Line 71: role label definition — add `text`
   - Line 79: five-step pipeline — add `text`

3. **MD009 (line 96)**: Remove the trailing space at column 132 on line 96.

4. **MD032 (line 99)**: Add blank lines before and after the list starting at line 99.

5. **MD047 (line 102)**: Ensure the file ends with exactly one newline character (no extra trailing blank lines, no missing newline).

## Constraints

- Do not change technical content or meaning of examples.
- Preserve all existing code example content exactly; only add language specifiers and fix formatting.
- Do not add comments to the file (per DOCUMENTATION_STANDARD.md and system rules).
- Do not change version, status, or any document metadata.

## Validation

After fixes, re-run markdownlint on CODE_EXAMPLES.md and confirm zero violations. If markdownlint cannot be executed directly, manually verify each fix against the rule definitions:
- MD022: every heading has blank line above and below
- MD040: every fenced code block has a language tag
- MD009: no trailing spaces on any line
- MD032: every list has blank line above and below
- MD047: file ends with exactly one newline

## Open Questions

None — all 5 violations have clear fixes. Ready for implementation.
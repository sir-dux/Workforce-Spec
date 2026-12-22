# Structured Conversation Record

| Field | Value |
| --- | --- |
| Version | 1.0 |
| Status | Draft — template for use |
| Date | December 22, 2026 |
| Framework | Axiom Hive Technology |
| Prepared by | AI support (advisory only) |
| Approver | [Nicholas M. Grossi — pending] |
| Approval status | Pending. No approval is recorded. |
| Related guide | `../BEGINNER_DOCUMENTATION_GUIDE.md` |

## 1. Purpose

This template provides a structured conversation record for tracking topics in order. It records requests, new information, outcomes, references, related continuations, consolidated points, and open next steps while preserving original wording and chronology.

Use one record per conversation or per coherent topic sequence. If a discussion spans multiple topics, use one record with ordered entries, or create related records and link them.

## 2. When to Use It

Use this record when:

- A request or discussion has multiple turns or topics.
- It is important to preserve what was requested and in what order.
- New information changes the scope, outcomes, or next steps.
- A team needs a reference for continuations, consolidated points, and open actions.
- Decisions or approvals must be traced to the record.

Do not use it as a place for unnecessary personal or sensitive information. Use roles or topic identifiers instead.

## 3. Entry Types

| Type | Meaning |
| --- | --- |
| Request | The original ask, question, or topic. Preserve the supplied wording when possible. |
| New information | Information added during the conversation. Record the source and whether it is confirmed, proposed, assumed, disputed, or unresolved. |
| Outcome or decision | The result or decision reached. If no decision is reached, record that status. |
| Reference | A source, link, file, or record that supports the entry. |
| Related continuation | A later topic or entry that follows from this one. Use an identifier or link. |
| Consolidated point | A summary that links back to the source entries it summarizes. Do not replace the original entries. |
| Open next step | An action or decision still needed. Record the owner, due date, or status when known; otherwise mark it pending. |

## 4. Template

### 4.1 Record header

- Record ID: `CR-0001`
- Date:
- Roles or participants: [roles only; no personal information]
- Scope or topics:
- Source or authority:
- Status: draft | in progress | open | answered | deferred | closed | pending approval

### 4.2 Ordered entries

| Sequence | Type | Request or topic (original wording) | New information | Outcome or decision | References or links | Related continuation | Consolidated point | Open next steps | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Request |  |  |  |  |  |  |  |  |
| 2 | New information |  |  |  |  |  |  |  |  |
| 3 | Outcome or decision |  |  |  |  |  |  |  |  |
| 4 | Reference |  |  |  |  |  |  |  |  |
| 5 | Related continuation |  |  |  |  |  |  |  |  |
| 6 | Consolidated point |  |  |  |  |  |  |  |  |
| 7 | Open next step |  |  |  |  |  |  |  |  |

Use only the rows that apply. Add rows as needed. Keep the sequence order stable; do not reorder existing entries to make the record look more complete.

### 4.3 Authority and approval record

| Field | Value |
| --- | --- |
| Decision or action |  |
| Authorized by | [Pending — human decision-maker] |
| Approval method | [Pending] |
| Approval date | [Pending] |
| Decision status | Pending, approve, revise, or defer |
| Notes |  |

No approval is recorded until the authorized human decision-maker and approval method are known and the decision is recorded.

## 5. Field Definitions

| Field | What to record |
| --- | --- |
| Sequence | An explicit number that preserves order. Use the original order of supplied statements. |
| Type | One of the entry types in Section 3. |
| Request or topic | The request, question, or topic in original wording where possible. |
| New information | What was added, and its source or status. |
| Outcome or decision | The result, decision, or explicit statement that no decision was reached. |
| References or links | URLs, file paths, source names, or record identifiers. Include source details when research is requested. |
| Related continuation | The later topic or entry that follows, linked by sequence, identifier, or link. |
| Consolidated point | A summary linked to the source entries it summarizes. Keep the originals. |
| Open next steps | Actions or decisions still needed, with owner, due date, or status when known. |
| Status | The current status of the entry or record. |
| Authority and approval | Who approved, the method, the date, or a clear pending status. |

## 6. Rules

- Preserve original wording and order. Do not silently rewrite or reorder supplied statements.
- Use explicit sequence numbers so sorting or editing cannot hide the chronology.
- Use append-only corrections. Add a new entry or change note rather than erasing the prior record.
- Separate source material from evidence, interpretation, assumption, and recommendation.
- Link consolidated points back to the entries they summarize.
- Label missing information as pending, unresolved, or not supplied.
- Do not present a Draft or unresolved item as approved.
- Record approval status honestly. Use pending when no decision is recorded.
- Avoid personal information. Use roles, topic identifiers, or record IDs instead.
- Keep the record focused on the topic and the next useful step.

## 7. Status Labels

| Status | Meaning |
| --- | --- |
| Draft | The record is being created or edited. |
| In progress | Work or discussion is active. |
| Open | An item remains unresolved or awaiting input. |
| Answered | A question or item has a response, but the record may remain open for follow-up. |
| Deferred | An item is intentionally postponed; record the reason and next review point. |
| Closed | The record or item is complete and no further action is required. |
| Pending approval | A decision or action awaits human authorization. |

Use the label that matches the situation. A status is not approval.

## 8. Privacy and Data Handling

- Do not include unnecessary personal information.
- Do not include credentials, secrets, or sensitive internal system details.
- Use roles or topic identifiers when names are not necessary.
- Follow the repository's data boundary and any applicable retention or access rules.
- If sensitive information is necessary, record only the minimum needed and follow the approved handling procedure.

## 9. Related Documents

- `../BEGINNER_DOCUMENTATION_GUIDE.md` — beginner-friendly documentation map and guidance.
- `AXIOM_HIVE_WORKFLOW_SPECIFICATION.md` — formal Draft specification and traceability summary.
- `AXIOM_HIVE_GAP_REGISTER.md` — gap register with closure criteria and approval placeholders.
- `docs/ai-assistant-boundaries.md` — AI authority and evidence boundaries.
- `docs/supportive-response-principles.md` — feedback, emotional-cognitive separation, and non-escalatory reasoning.

## 10. Change Log

| Version | Date | Status | Change | Approver |
| --- | --- | --- | --- | --- |
| 1.0 | December 22, 2026 | Draft | Initial structured conversation-record template. | Pending |

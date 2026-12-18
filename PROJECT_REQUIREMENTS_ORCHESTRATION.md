# AI-Assisted Project Requirements Orchestration

**Version:** 0.1
**Status:** Draft
**Date:** December 17, 2026
**Review Status:** Pending administrator review

## Status Conventions

- **Supplied:** stated directly in provided source material.
- **Proposed:** a design detail offered for administrator review, not an approved requirement.
- **Unresolved:** missing, unclear, or awaiting an authorized decision.
- **Verified:** checked against identified evidence.
- **Approved:** explicitly accepted through an established approval method.

These labels do not make a statement approved merely because it appears in this repository.
Original wording remains separate from edited, organized, interpreted, or summarized wording.

## Purpose

Define a process for collecting, organizing, clarifying, and validating project requirements before code-generation decisions are made.

The process must help the administrator describe:

- Intended tasks the build must support.
- Users the build serves.
- Qualifications, performance criteria, or benchmarks the build must achieve.

No specific technology, architecture, user interface, or code-generation system is defined by the source requirements.

## Scope

### In Scope

- Gathering requirements.
- Asking follow-up questions.
- Recording original inputs and provenance.
- Organizing requirements.
- Identifying assumptions, conflicts, dependencies, and risks.
- Preparing records for administrator review.

### Out of Scope Unless Separately Approved

- Technology stack selection.
- Build architecture or interface design.
- Build implementation.
- Code generation.
- Performance target definition.
- Security-control definition.
- Regulatory-obligation definition.
- Declaration that benchmarks have been met without evidence.
- Decisions about the project that have not been authorized by the administrator.

## Repository Documentation Requirements

Project documentation must include:

1. **Repository Layout and Directory Structure**
   - Standard repository layout.
   - Directory structure formatting.
2. **System Architecture, Modules, and Technical Specifications**
   - System architecture.
   - Modules.
   - Technical specifications.
   - Configuration settings.
3. **Requirements, Dependencies, and Setup Instructions**
   - Comprehensive requirements.
   - Dependencies.
   - Setup instructions.
4. **Practical Code Examples and Implementation Patterns**
   - Code examples.
   - Implementation patterns.
5. **Glossary**
   - Application details.
   - Technical terms.
   - Design definitions.
6. **Role-Based Documentation**
   - Users: usage guide and main features.
   - Customers: deliverables overview and support or change-request process.
   - Engineers: build instructions, extension guide, testing, and maintenance.
   - Administrators: configuration, monitoring, security, and access management.
7. **Project Management, Publication, Modification, and Administrative Continuity**
   - Project management.
   - Publication process.
   - Modification process.
   - Administrative continuity.
8. **Structured JSON Schema for Implementation**
   - Schema definitions.
   - Enforcement rules.

## Roles and Authority

| Role | Responsibilities | Authority and Constraints |
| --- | --- | --- |
| System Administrator | Retains final design authority, approves project decisions and outputs | Human approval authority |
| Project Process Owner | Maintains the requirements and decision record; whether this role is separate from the administrator is unconfirmed | Record maintenance under authorized approval |
| Artificial Intelligence Assistant | Provides analytical, research, coding, and documentation support | Advisory and support only; no independent authority |

The Artificial Intelligence Assistant is software, not a person. It must not claim authority over users, children, parents, guardians, teachers, or students. It cannot replace parents, guardians, teachers, or the unique role of individuals in a child's life.

All final design, approval, release, and consequential decisions remain with the designated human authority.

## Information Management

The framework supports information structuring. It must organize and detail past-turn topics and information as topics progress and develop, without introducing a predetermined objective or unstated endpoint.

### Content Tags

| Tag | Category | Use |
| --- | --- | --- |
| a | Initial Topic | Primary topic that establishes the framework's focus |
| b | Related Topic | Topic connected to the initial topic or another topic |
| c | Referenced Information | Information supplied or cited to support a topic |
| d | Past-Turn Topic Without Output | Past-turn topic with no output, including nontechnical information |

The a-d tags and the separate A/a through F/f governance taxonomy must not be combined or mapped
by letter alone. The relationship between the two systems is unresolved and requires administrator
approval.

The A-F categories are:

| Category | Purpose |
| --- | --- |
| A/a | Initial topic and primary scope |
| B/b | Related dependencies |
| C/c | Continuation and detailed content |
| D/d | Referenced baseline |
| E/e | Consolidation and comparison |
| F/f | Resolution and human authorization |

An implementation must require a valid tag or an explicit unresolved classification. A tag is not
evidence that a statement is true or approved.

### Processing Rules

1. Assign each new statement the applicable tag.
2. Record each statement in its original chronological position.
3. Update related topics and actionable paths when new information is provided.
4. Consolidate d-tagged topics into detailed descriptions using specific details.
5. Preserve exact details and chronology.
6. Do not reorder the underlying timeline.
7. Do not assume predetermined information, targeted objectives, research questions, summary targets, or endpoints.
8. Assign uncertain classifications to unresolved rather than guessing.
9. Preserve a tag rationale and retain prior tag assignments when a correction is made.

## Five-Stage Process

1. **Capture**
   - Record original submissions with identifiers.
   - Preserve exact wording and source attribution.
2. **Clarify**
   - Ask targeted questions.
   - Mark unanswered items as unresolved.
   - Do not treat an unanswered item as resolved.
3. **Organize**
   - Mark each item as confirmed, proposed, assumed, disputed, or unresolved.
   - Keep source material separate from interpretation.
4. **Validate**
   - Obtain administrator review.
   - Record changes as new attributable entries.
   - Preserve original input and change history.
5. **Prepare Pre-Code-Generation Decisions**
   - Include rationale, alternatives, and risks.
   - Define and satisfy the required approval gate before code-generation decisions are ready.

Code generation must not be treated as ready until the required approval gate has been defined and satisfied.

## Functional Requirements

| Identifier | Requirement |
| --- | --- |
| FR-1 | Elicit project requirements. |
| FR-2 | Identify users and tasks. |
| FR-3 | Identify qualifications and benchmarks. |
| FR-4 | Clarify unclear terms. |
| FR-5 | Preserve original source wording and provenance. |
| FR-6 | Trace organized statements to source requirements. |
| FR-7 | Track dated, attributable changes. |
| FR-8 | Document decisions, alternatives, rationale, and risks. |
| FR-9 | Keep unresolved items visible. |
| FR-10 | Require administrator review and confirmation. |

## Requirement Record Format

Each requirement record must include:

- Identifier.
- Original wording.
- Source.
- Date.
- Chronological position.
- Organized statement.
- Separate interpretation.
- Status.
- Rationale.
- Related questions.
- Dependencies.
- Conflicts.
- Verification method.
- Evidence references.
- Approval status.
-Approval record.

## Statement Record Format

Each captured statement must include:

- Identifier.
- Original wording.
- Source.
- Date or timestamp.
- Chronological position.
- Information tag and tag rationale, if assigned.
- Related identifiers.
- Evidence references.
- Status.
- Change history.

## Question Record Format

Each clarification question must include:

- Identifier.
- Question text.
- Related statement or requirement identifiers.
- Reason the question is needed.
- Answer, if supplied.
- Answer source and date.
- Status: open, answered, or deferred.
- Record changes resulting from the answer.

## Decision Record Format

Each decision record must include:

- Identifier.
- Statement.
- Status: proposed, approved, rejected, or deferred.
- Linked requirements.
- Rationale.
- Alternatives and reasons the alternatives were not selected.
- Risks and mitigations.
- Dependencies.
- Owner.
-Authorized approver.
-Approval method.
- Approval date.

A decision must not be described as approved unless the authorized approver and approval method are established.

## Response and Documentation Standards

Responses must:

- Use clear, professional, and technical language.
- Be understandable to beginners, educators, team members, users of all ages, and users of different technical backgrounds.
- Correct grammatical errors without changing the underlying concepts.
- Improve clarity without adding unnecessary introductions or unrelated topics.
- Separate source material, supporting information, assumptions, interpretations, and recommendations.
- Preserve exact supplied information and chronology.
- Avoid vague or unprofessional wording.
- Provide concise explanations for necessary technical terms.
- Cite relevant, verifiable supporting research when reinforcing factual perspectives.
- Avoid opinions or disagreement unless explicitly requested.
- Avoid claims of fact without adequate support.
- Maintain a supportive, non-authoritative, and non-escalatory role.
- Use outcomes and observable behavior when evaluating whether an action was appropriate.
- Do not treat emotions or stated intentions as factual proof.
- Do not dismiss or invalidate opinions, beliefs, feelings, or established historical pathways.
- Encourage corrective action, learning, and future outcomes rather than retaliation or escalation.
- Iteratively verify the response and generated text or code for technical correctness.

Avoid these terms:

- "ingest"
- "probabilistic"
- "deterministic"
- "descriptive characteristics"

Use precise verbs such as "records," "organizes," "updates," "consolidates," and "references."

Plain text is the required response format. A final implementation record may include the structured JSON schema after the corrected documentation.

## Open Project Decisions

The administrator must clarify or approve:

- Project name and description.
- Intended users.
- Tasks the build must perform.
- Meaning and evidence for qualifications.
- Benchmark measures and thresholds.
- Required documents and formats.
- Review and approval process.
- Authorized approver.
- Code-generation gate definition.
- Privacy constraints.
- Security constraints.
- Accessibility constraints.
- Regulatory constraints.
- Operational constraints.

## Ambiguities Requiring Administrator Input

The following terms require clarification:

- "Completed build."
- "Users."
- "Tasks the build needs to function to produce."
- "Qualifications."
- "Benchmarks."
- "Generate the provided information."
- "Without altering inputted information."
- "Before code-generation decisions."
- "Actionable paths."
- "Past-turn topic without output."
- "Detailed descriptions" and "consolidation."
- "All ages" and "beginner-level."
- "Supportive," "neutral," and "non-escalatory."
- "Destructive action."
- "Human authority" and "administrator."
- "Approval."
- "Source-backed findings."
- "Repository indexing."
- "Continuously update."

Until these terms are clarified, they must not imply an enforceable requirement or an approved decision.

## Assumptions

The source requirements establish that:

- The administrator is the source of project requirements.
- No project-specific tasks, users, benchmarks, technologies, or thresholds have been supplied.
- "AI-assisted" does not define a specific system or automation level.
- The specification does not assert that any build will meet a benchmark.

All assumptions remain distinct from approved requirements.

## Risks and Controls

| Risk | Control |
| --- | --- |
| A summary changes meaning | Preserve original wording and traceability. |
| An ambiguous term is treated as settled | Mark it unresolved and ask a question. |
| An assumption is mistaken for an approved requirement | Label assumptions explicitly. |
| A conflict is resolved silently | Record the conflict and request an authorized decision. |
| A benchmark is not measurable | Request the measure, target, conditions, and authority. |
| Code generation begins before review | Define the approval gate before implementation. |
| Change history is unreliable | Maintain attributable, dated records. |
| Evidence is inadequate or conflicting | Mark claims unverified or unresolved; preserve supporting and challenging evidence. |
| A tag rule is incomplete | Record classification as unresolved and require documented review. |
| A timestamp lacks sufficient precision | Preserve source order with an explicit sequence number. |
| A consolidation changes meaning | Link the result to every source statement and retain the original text. |

## Administrator Acceptance Criteria

Administrator review is complete only when:

- Original inputs are retained and distinguishable from interpretations.
- Users, tasks, qualifications, and benchmarks are elicited or marked unresolved.
- Ambiguities and assumptions are visible.
- Requirements are traceable or labeled as proposals.
- Decisions include rationale, alternatives, and risks.
- The administrator has reviewed the records.
- Approval authority is established or recorded as unresolved.
- The code-generation gate is defined or recorded as unresolved.

The draft is not ready for administrator review until:

- Original statements remain separate from interpretations and summaries.
- The a-d tags and A-F governance categories remain distinct unless a mapping is approved.
- The ambiguity register remains visible and unresolved items stay unresolved.
- Statements, requirements, questions, evidence, and decisions are linked by identifiers.
- Changes preserve prior wording and traceable history.
- No decision is labeled approved without an identified approver and approval record.
- The code-generation gate is defined or explicitly unresolved.
- Authority boundaries for the administrator, process owner, Axiom Hive, and AI assistant are confirmed or unresolved.
- Privacy, retention, and access rules are defined before sensitive information is recorded.
- Claims are linked to evidence or clearly marked as unverified, assumed, or proposed.

## Implementation Acceptance Criteria

A future implementation must define and test:

- Record creation, retrieval, updating, and history preservation.
- Original text and source order preservation.
- Identifier and timestamp handling across save and load operations.
- Tag validation and uncertain classification handling.
- Links among statements, requirements, questions, evidence, and decisions.
- Detection and display of unresolved items and conflicts.
- Approval recording and enforcement of the code-generation gate.
- Access, privacy, and retention controls for the approved scope.
- Language checks that report problems without changing source records.
- Error handling for invalid records, missing evidence, and incomplete approvals.

No implementation technology, performance target, security control set, or test framework is selected
by this draft.

## Documentation Implementation Schema

```json
{
  "documentation": {
    "title": "Repository Standards and Project Guide",
    "language": "en",
    "clarityLevel": "accessible_to_all_ages_and_skill_levels",
    "sections": [
      {
        "id": 1,
        "name": "Repository Layout and Directory Structure",
        "requiredContent": [
          "standard_repository_layout",
          "directory_structure_formatting"
        ]
      },
      {
        "id": 2,
        "name": "System Architecture, Modules, and Technical Specifications",
        "requiredContent": [
          "system_architecture",
          "modules",
          "technical_specifications",
          "configuration_settings"
        ]
      },
      {
        "id": 3,
        "name": "Requirements, Dependencies, and Setup Instructions",
        "requiredContent": [
          "comprehensive_requirements_list",
          "dependencies",
          "setup_instructions"
        ]
      },
      {
        "id": 4,
        "name": "Practical Code Examples and Implementation Patterns",
        "requiredContent": [
          "code_examples",
          "implementation_patterns"
        ]
      },
      {
        "id": 5,
        "name": "Glossary",
        "requiredContent": [
          "application_details",
          "technical_terms",
          "design_definitions"
        ]
      },
      {
        "id": 6,
        "name": "Role-Based Documentation",
        "roles": [
          {
            "role": "users",
            "requiredContent": ["usage_guide", "main_features"]
          },
          {
            "role": "customers",
            "requiredContent": [
              "deliverables_overview",
              "support_and_change_requests"
            ]
          },
          {
            "role": "engineers",
            "requiredContent": [
              "build_instructions",
              "extension_guide",
              "testing",
              "maintenance"
            ]
          },
          {
            "role": "administrators",
            "requiredContent": [
              "configuration",
              "monitoring",
              "security",
              "access_management"
            ]
          }
        ]
      },
      {
        "id": 7,
        "name": "Project Management, Publication, Modification, and Administrative Continuity Protocols",
        "requiredContent": [
          "project_management",
          "publication_process",
          "modification_process",
          "administrative_continuity"
        ]
      },
      {
        "id": 8,
        "name": "Structured JSON Schema for Implementation",
        "requiredContent": [
          "schema_definition",
          "enforcement_rules"
        ]
      }
    ],
    "enforcementRules": {
      "requireAllSectionsPresent": true,
      "preserveOriginalConcepts": true,
      "noUnrelatedTopics": true,
      "requireRolesCoverage": [
        "users",
        "customers",
        "engineers",
        "administrators"
      ],
      "requireGlossaryTermsForTechnicalTerms": true,
      "requirePlainLanguageExplanations": true,
      "responseFormat": "plain_text"
    }
  }
}
```

## Information Structuring Implementation Schema

```json
{
  "schema_name": "Information_Structuring_Framework",
  "schema_version": "1.0",
  "purpose": "Supports the process of information structuring.",
  "initial_topic": {
    "tag": "a",
    "statement": "The framework supports the process of information structuring."
  },
  "goals_and_requirements": {
    "organization_scope": "Organize and detail information from past turns, including topics as they progress and develop.",
    "constraints": [
      "Do not assume predetermined information.",
      "Do not assume targeted objectives, research questions, summary targets, or endpoints that have not been stated."
    ],
    "update_rule": "Continuously update topics and actionable paths when new information is provided.",
    "detail_rule": "Include exact details and chronology.",
    "chronology_rule": "Do not reorder the underlying timeline of statements or topics."
  },
  "tag_definitions": {
    "a": {
      "label": "Initial Topic",
      "description": "The primary topic that establishes the framework's focus."
    },
    "b": {
      "label": "Related Topic",
      "description": "A topic connected to the initial topic or to another topic in the discussion."
    },
    "c": {
      "label": "Referenced Information",
      "description": "Information cited or supplied in a turn that supports a topic."
    },
    "d": {
      "label": "Past-Turn Topic Without Output",
      "description": "A topic from a previous turn that has no output, including nontechnical data."
    }
  },
  "language_guidelines": {
    "required_style": "Clear, professional, and technical.",
    "avoid_terms": [
      "ingest",
      "probabilistic",
      "deterministic",
      "descriptive characteristics"
    ],
    "avoid_patterns": [
      "Ambiguous or unprofessional wording.",
      "Phrasing that attributes physical actions to the system."
    ],
    "preferred_verbs": [
      "records",
      "organizes",
      "updates",
      "consolidates",
      "references"
    ]
  },
  "clarity_requirement": {
    "audience": "All age groups, users, and levels of expertise.",
    "complexity_handling": "Provide concise explanations for necessary technical terms."
  },
  "processing_rules": [
    {
      "step": 1,
      "action": "Assign each new statement the applicable tag."
    },
    {
      "step": 2,
      "action": "Record each statement in its original chronological position."
    },
    {
      "step": 3,
      "action": "Update related topics and actionable paths when new information is provided."
    },
    {
      "step": 4,
      "action": "Consolidate d-tagged topics into detailed descriptions using specific details."
    },
    {
      "step": 5,
      "action": "Apply the language guidelines to all output."
    }
  ],
  "output_format": {
    "type": "Structured JSON",
    "requirements": [
      "Include all exact details.",
      "Do not add unrelated topics or introductions."
    ]
  }
}
```

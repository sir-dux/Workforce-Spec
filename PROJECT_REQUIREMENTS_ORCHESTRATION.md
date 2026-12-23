# AI-Assisted Project Requirements Orchestration

**Version:** 0.1  
**Status:** Draft for administrator review  
**Date:** December 17, 2026  
**Language:** English  
**Document type:** Technical specification  
**Implementation status:** Proposed design; implementation and acceptance testing are not established by this specification

## 1. Purpose

This specification defines a proposed process for capturing, organizing, clarifying, and reviewing information and project requirements before code-generation decisions are made.

It brings together the supplied requirements for:

- Preserving original statements and their chronology.
- Organizing topics as new information is provided.
- Keeping source material separate from summaries, interpretations, assumptions, and decisions.
- Identifying unclear terms, unsupported claims, conflicts, dependencies, and risks.
- Keeping human approval authority separate from AI-assisted support.
- Preparing requirements and decision records for administrator review.

This specification does not select a technology stack, define a user interface, authorize code generation, or claim that a future implementation will meet any benchmark.

## 2. Source and Status Conventions

The specification uses these status labels:

- **Supplied**: stated directly in the provided material.
- **Proposed**: a design detail offered here for review; not yet approved.
- **Unresolved**: information is missing, unclear, or requires an authorized decision.
- **Verified**: checked against identified evidence. No new external facts are marked verified in this specification.
- **Approved**: explicitly accepted by the authorized approver using an established approval method.

A statement must not be presented as approved merely because it appears in this specification.

Original source wording must remain distinguishable from any edited or organized wording. Corrections to grammar or formatting must not silently change meaning.

## 3. Goals

The proposed process should:

1. Capture project information as supplied, with a source and date where available.
2. Organize information without adding unstated goals, research questions, endpoints, or requirements.
3. Ask focused questions about unclear or unmeasurable requirements.
4. Separate original wording from interpretations and summaries.
5. Track assumptions, disputes, dependencies, conflicts, and unresolved questions.
6. Preserve the chronological order of statements and changes.
7. Record decisions with their status, rationale, alternatives, risks, and approval details.
8. Provide a review point before code-generation decisions.
9. Support clear, beginner-accessible documentation.
10. Keep the AI assistant in a support role without independent decision authority.

## 4. Scope

### 4.1 In scope

- Capturing original submissions and their provenance.
- Assigning identifiers to statements, requirements, questions, and decisions.
- Organizing content under the supplied information tags.
- Asking questions about unclear terms, qualifications, benchmarks, and evidence.
- Recording separate interpretations without replacing original wording.
- Identifying assumptions, conflicts, dependencies, risks, and missing evidence.
- Preparing records for administrator review.
- Maintaining a dated history of changes and decisions.
- Providing language and evidence checks for generated documentation.

### 4.2 Out of scope unless separately approved

- Selecting a technology stack or system architecture for a product build.
- Designing or implementing a user interface.
- Generating application code.
- Setting performance targets or deciding what counts as a passing benchmark.
- Defining security controls, legal duties, or regulatory requirements for a particular project.
- Declaring that a benchmark has been met without evidence.
- Treating an unanswered question as resolved.
- Treating an AI-generated summary or recommendation as an approved requirement.

## 5. Roles and Authority

### 5.1 Administrator

The supplied ownership material identifies System Administrator Grossi as holding human design and approval authority. This is recorded here as a supplied ownership statement. The applicable project scope, approval method, and authority for each decision still require confirmation where they are not established.

The administrator's described responsibilities are to provide information, answer questions, review interpretations, and approve decisions or changes within the administrator's authority.

### 5.2 Axiom Hive governance architecture

The supplied ownership material states that Axiom Hive provides governance architecture and technical controls. The exact boundary between governance policy, technical controls, and project-specific decisions is not fully defined and requires clarification.

### 5.3 AI assistant

The AI assistant is a software support role. Its proposed activities are to organize supplied information, identify gaps, suggest questions, and prepare records for review. It does not hold independent approval authority and must not present an inference as an approved requirement.

### 5.4 Process owner

The source material says that a process owner maintains the record, but it is unresolved whether this is a separate person or the administrator. The owner, responsibilities, and access to records must be established before operational use.

### 5.5 Task labels

Planner, Worker, and Reviewer describe workflow activities only. They do not grant credentials, permissions, or authority over production systems.

## 6. Workflow

### Stage 1: Capture

- Record each submission without silently changing its wording.
- Assign a unique identifier.
- Record the source and date or timestamp when available.
- Preserve the original chronological position.
- Mark missing provenance as unknown rather than filling it in.

### Stage 2: Clarify

- Identify ambiguous terms, missing measures, unclear scope, and conflicting statements.
- Ask focused questions that do not assume an answer.
- Keep unanswered questions marked unresolved.
- Do not treat silence as confirmation.

### Stage 3: Organize

- Group related statements and requirements.
- Keep the original text separate from the organized statement and any interpretation.
- Assign a status such as confirmed, proposed, assumed, disputed, or unresolved.
- Record links to related statements, questions, decisions, and evidence.

### Stage 4: Validate

- Present organized requirements and interpretations for administrator review.
- Record corrections as new, attributable entries rather than overwriting history.
- Record who approved a change, how approval was given, and when, once those details are available.
- Keep disputed or unapproved items visible.

### Stage 5: Prepare for a code-generation decision

- Prepare a review package containing requirements, unresolved items, assumptions, dependencies, decisions, risks, and evidence.
- Do not mark code generation ready until the required approval gate and its authorized approver have been defined and the gate has been satisfied.
- If the gate is not defined, record that it remains unresolved.

## 7. Information Categories

The supplied notes define two tag systems. They serve different stated purposes and must not be combined without an approved mapping.

### 7.1 Information-structuring tags

- **a — Initial Topic**: the main topic that establishes the discussion's focus.
- **b — Related Topic**: a topic connected to the initial topic or another topic.
- **c — Referenced Information**: information supplied or cited in support of a topic.
- **d — Past-Turn Topic Without Output**: a prior topic with no recorded output, including nontechnical information.

The d category needs further clarification. The notes describe both prior topics without output and detailed consolidation of those topics. The system must preserve individual statements even if it also creates a consolidated view.

### 7.2 A-F governance categories

The separate Workforce Spec defines:

- **A/a — Initial Topic and Primary Scope**.
- **B/b — Related Dependencies**.
- **C/c — Continuation and Detailed Content**.
- **D/d — Referenced Baseline**.
- **E/e — Consolidation and Comparison**.
- **F/f — Resolution and Human Authorization**.

This is a separate governance taxonomy. Its relationship to the a-d information-structuring tags is unresolved. A project must not assume that matching letters mean matching categories.

### 7.3 Tag assignment

The source material calls for consistent tag assignment, but it does not establish complete assignment rules for all possible statements. The keyword-based examples in the supplied code are not sufficient evidence of a complete or approved classification method.

A proposed implementation should:

- Require a valid tag or record that classification is unresolved.
- Preserve the reason for an assigned tag.
- Allow authorized correction without deleting the previous assignment.
- Avoid treating a tag as evidence that a statement is true or approved.

## 8. Record Structures

The following fields are proposed minimum records. They are not an approved machine-readable schema.

### 8.1 Statement record

- Identifier
- Original wording
- Source
- Date or timestamp
- Chronological position
- Information tag, if assigned
- Tag rationale, if available
- Related identifiers
- References or evidence
- Status
- Change history

### 8.2 Requirement record

- Identifier
- Original wording
- Source
- Date or timestamp
- Organized requirement statement
- Separate interpretation
- Status: confirmed, proposed, assumed, disputed, or unresolved
- Rationale
- Related questions
- Dependencies and conflicts
- Verification method, if defined
- Evidence references
- Approval status and approval record, if established

### 8.3 Question record

- Identifier
- Question text
- Related requirement or statement identifiers
- Reason the question is needed
- Answer, if supplied
- Answer source and date
- Status: open, answered, or deferred
- Any resulting record changes

### 8.4 Decision record

- Identifier
- Decision statement
- Status: proposed, approved, rejected, or deferred
- Linked requirements
- Rationale
- Alternatives considered and reasons not selected
- Risks and mitigations
- Dependencies
- Decision owner
- Authorized approver
- Approval method and date, when established

A decision must not be labeled approved until the authorized approver and approval method are known and the approval has been recorded.

## 9. Evidence, Claims, and Interpretations

Records must distinguish:

- **Source material**: the supplied statement, file, or other identified source.
- **Evidence**: material that supports or challenges a claim.
- **Verified finding**: a claim checked against identified evidence.
- **Interpretation**: an explanation or organization of source material.
- **Assumption**: an unconfirmed premise.
- **Recommendation**: a proposed action for human review.

For each factual claim, record its source or mark its support as missing. Seek evidence that could challenge a claim as well as evidence that supports it. When evidence is inadequate, label the claim as unverified, qualify it, or leave it out.

Stated intent alone does not establish the effects or appropriateness of an action. Where outcomes are relevant, record observable evidence separately from explanations of intent.

## 10. Language and Presentation

Documentation should:

- Use clear, direct English that is accessible to beginners and educators.
- Explain necessary technical terms in plain language.
- Preserve stated perspectives without adding hidden meanings or unrelated opinions.
- Separate emotional experiences from evidence for factual conclusions.
- Use supportive, non-escalatory wording without dismissing a person's perspective.
- Avoid implying that the AI assistant has human identity, command authority, or approval power.
- Keep explanations focused on the task and include only examples needed to explain the requirements.

The supplied notes also establish a restricted vocabulary and preferred wording policy. The exact policy list and the method for applying it must be maintained in an approved, versioned project record. A language check must report issues without silently rewriting or deleting source statements.

### Avoid these terms

- "ingest"
- "probabilistic"
- "deterministic"
- "descriptive characteristics"

Use precise verbs such as "records," "organizes," "updates," "consolidates," and "references."

Plain text is the required response format. A final implementation record may include the structured JSON schema after the corrected documentation.

## 11. Data, Privacy, and History

The proposed process should record only information needed for the approved project purpose. The notes require that sensitive personal data, credentials, and unauthorized internal system exposure not cross the documented boundary.

Before implementation, the project must define:

- What information may be recorded.
- Who may view or change records.
- How long records are retained.
- How private or sensitive information is handled.
- Whether external repositories are read-only sources.
- How sources and external facts are checked and dated.

History must be append-oriented: corrections and updates should create traceable entries rather than erase prior records. The exact storage method is not specified.

## 12. Technical Design Limits and Risks

The supplied material includes Python and TypeScript examples, but it does not establish that they are a complete, tested implementation. The design should address these risks before relying on such code:

- A text-cleaning step could alter the original statement, conflicting with the requirement to preserve exact input. Original wording should remain unchanged; any edited text should be stored separately.
- Simple keyword matching may assign an incorrect tag. Tag rules require documented coverage, review, and a way to mark uncertain cases.
- Reconstructing records without preserving their original identifiers or timestamps could weaken traceability.
- Sorting by timestamp could change the recorded sequence when timestamps match or have limited precision. Store and preserve an explicit sequence number or source order.
- A save or load operation must preserve identifiers, timestamps, sources, references, tags, and history.
- A fixed set of empty topic records may imply that each category has content when it does not. Empty categories should be represented clearly.
- Language validation should identify a problem without changing the original record.
- A generated consolidation must link back to every source statement it summarizes.

These are design risks inferred from the supplied examples, not claims that a deployed system currently has these properties.

## 13. Ambiguity Register

The following terms and phrases need clarification before they are used as enforceable requirements:

- "Completed build": Does this mean a working prototype, a release candidate, a production release, or another state?
- "Users": Which people or groups are included, and are there distinct user roles?
- "Tasks the build needs to function to produce": Which inputs, actions, and observable outputs are intended?
- "Qualifications": Does this refer to user qualifications, staff skills, system capabilities, or another measure?
- "Benchmarks": Which measures, thresholds, test conditions, and evidence sources apply?
- "Generate the provided information": Does this mean organize text, produce documents, create code, or another output?
- "Without altering inputted information": Are formatting and grammar changes permitted in a separate copy, while the original is retained?
- "Before code-generation decisions": Which review steps must happen, and who confirms completion?
- "Actionable paths": What counts as an action, who may propose it, and does it require approval?
- "Past-turn topic without output": What qualifies as an output, and how is the relevant conversation history identified?
- "Detailed descriptions" and "consolidation": How much editing is allowed, and how must source links be shown?
- "All ages" and "beginner-level": What reading, accessibility, or usability checks will show that this has been achieved?
- "Supportive," "neutral," and "non-escalatory": What review criteria distinguish acceptable wording from unacceptable wording?
- "Destructive action": Which actions fall into this category, and who can authorize them?
- "Human authority" and "administrator": Which person or role has authority for each decision and project?
- "Approval": What form of approval counts, and how is it recorded?
- "Source-backed findings": What source types and evidence quality are acceptable?
- "Repository indexing": Which repositories are in scope, and what does indexing include?
- "Continuously update": Does this mean update during each interaction, after a review, or on another schedule?

Until clarified, these terms must not be used to imply requirements or approvals that have not been stated.

## 14. Claims Requiring Confirmation or Evidence

The following statements appear in the supplied material but should be treated according to their evidence status and scope:

- System Administrator Grossi retains human design and approval authority. Supplied ownership statement; confirm that it applies to this project and identify the approval method.
- Axiom Hive provides governance architecture and technical controls. Supplied ownership statement; define the boundary and evidence for this role.
- The listed repository URLs are accessible and contain the stated material. External status can change; recheck links before relying on them.
- The workspace has governance documentation and a local CERBERUS Python implementation with an automated `unittest` suite. This status applies to this repository, not to every external project or the complete Axiom Hive product.
- The process supports clear outcomes for users of all ages and backgrounds. This is a goal, not a demonstrated result until evaluated.
- Historical engineering methods or defensive solutions are successful or suitable. Identify supporting sources and the relevant context before presenting such claims as findings.
- A requirement or benchmark has been met. Record the test method, result, conditions, and evidence before making this claim.

## 15. Acceptance Criteria for this Specification

This draft is ready for administrator review when:

1. Original statements remain separate from interpretations and summaries.
2. The a-d tags and A-F governance categories remain distinct unless an approved mapping is added.
3. The ambiguity register is visible and unanswered items remain unresolved.
4. Requirements, questions, evidence, and decisions can be linked by identifiers.
5. Changes preserve prior wording and maintain traceable history.
6. No decision is labeled approved without an identified approver and approval record.
7. The code-generation review gate is defined or explicitly recorded as unresolved.
8. Authority boundaries for the administrator, process owner, Axiom Hive, and AI assistant are confirmed or marked unresolved.
9. Privacy, retention, and access rules are defined before sensitive information is recorded.
10. Claims are linked to evidence or clearly marked as unverified, assumed, or proposed.

## 16. Implementation Acceptance Criteria

A future implementation should not be accepted until the project defines and tests:

- Record creation, retrieval, updating, and history preservation.
- Preservation of original text and source order.
- Identifier and timestamp handling across save and load operations.
- Tag validation and handling of uncertain classifications.
- Links between statements, requirements, questions, evidence, and decisions.
- Detection and display of unresolved items and conflicts.
- Approval recording and enforcement of the code-generation gate.
- Access, privacy, and retention controls appropriate to the approved scope.
- Language checks that report issues without silently changing source records.
- Tests for error handling, invalid records, missing evidence, and incomplete approvals.

No implementation technology, performance target, security control set, or test framework is selected by this specification.

## 17. Open Decisions

Administrator input is needed to establish:

- Project name and description.
- Intended users and user groups.
- Tasks and expected outputs.
- Meaning and evidence for qualifications.
- Benchmark measures, thresholds, and test conditions.
- Required record and output formats.
- The relationship, if any, between the a-d and A-F tag systems.
- The process owner and their responsibilities.
- The authorized approver and approval method.
- The code-generation review gate.
- Privacy, security, accessibility, retention, and operational constraints.
- The approved language policy and its restricted vocabulary.
- Whether external research, repository indexing, or source classification is part of the initial implementation.

## 18. Current Status

This document is a draft technical specification based on the supplied notes. Its unresolved terms, approval process, tag relationship, and implementation acceptance checks require administrator review. It does not authorize code generation or establish that any implementation is ready or compliant.

## 19. Repository Documentation Requirements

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

## 20. Functional Requirements

| Identifier | Requirement |
| ---------- | ----------- |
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

## 21. Administrator Acceptance Criteria

Administrator review is complete only when:

- Original inputs are retained and distinguishable from interpretations.
- Users, tasks, qualifications, and benchmarks are elicited or marked unresolved.
- Ambiguities and assumptions are visible.
- Requirements are traceable or labeled as proposals.
- Decisions include rationale, alternatives, and risks.
- The administrator has reviewed the records.
- Approval authority is established or recorded as unresolved.
- The code-generation gate is defined or recorded as unresolved.

## 22. Risks and Controls

| Risk | Control |
| ---- | ------- |
| A summary changes meaning | Preserve original wording and traceability. |
| An ambiguous term is treated as settled | Mark it unresolved and ask a question. |
| An assumption is mistaken for an approved requirement | Label assumptions explicitly. |
| A conflict is resolved silently | Record the conflict and request an authorized decision. |
| A benchmark is not measurable | Request the measure, target, conditions, and authority. |
| Code generation begins before review | Define the approval gate before implementation. |
| Change history is unreliable | Maintain attributable, dated records. |

## 23. Documentation Implementation Schema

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

## 24. Information Structuring Implementation Schema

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

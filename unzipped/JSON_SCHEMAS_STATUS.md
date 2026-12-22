# Beginner Documentation – JSON Schemas Status and Enforcement

## Workforce Spec – Axiom Hive Governance and Agent Workflow

**Version:** 1.0  
**Status:** Draft – Under Construction  

### 1. Machine-Readable JSON Schema Files (`schemas/`)

Executable Draft 2020-12 JSON Schema files live in `schemas/` and can be validated offline with `python -m cerberus validate-record`:

- `schemas/provenance-entry.schema.json` — chronological source/interpretation separation and evidence status (`confirmed`, `proposed`, `assumed`, `disputed`, `unresolved`)
- `schemas/hypothesis-record.schema.json` — competing hypotheses with supporting/non-supporting evidence, limitations, alternatives, risks, and mitigations
- `schemas/requirement-record.schema.json` — requirement traceability, evidence status, epistemic type, and approval status
- `schemas/decision-record.schema.json` — decision rationale, alternatives, risks, mitigations, and code-generation readiness
- `schemas/af-pipeline-record.schema.json` — five-step `SELECT -> APPLY -> CONFIGURE -> STRUCTURE -> GENERATE` input contract using the full `A/a`–`F/f` taxonomy
- `schemas/release-gate.schema.json` — separation between `analytical_advisory` outputs and human-authorized `approved_release` packages
- `schemas/statement-record.schema.json` — append-oriented statement records preserving exact wording, sequence, tags, and change history
- `schemas/question-record.schema.json` — open, answered, and deferred clarification questions
- `schemas/review-package.schema.json` — pre-code-generation review package assembly and release-gate status

### 2. Information Structuring Framework Schema

> **Reconciliation Note:** The embedded framework below uses lowercase `a`–`f` keys for turn-level structuring (`a`–`d` for past-turn structuring plus `e`–`f` aligned with the Axiom Hive `A/a`–`F/f` taxonomy in [CONFIGURATION.md](CONFIGURATION.md) and [docs/information-governance.md](docs/information-governance.md)).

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
    },
    "e": {
      "label": "Consolidation & Comparison",
      "description": "Cross-references option metrics and evaluation findings."
    },
    "f": {
      "label": "Resolution & Human Authorization",
      "description": "Bounded recommendations awaiting human sign-off."
    }
  },
  "language_guidelines": {
    "required_style": "Clear, professional, and technical.",
    "avoid_terms": ["ingest", "probabilistic", "deterministic", "descriptive characteristics"],
    "avoid_patterns": ["Ambiguous or unprofessional wording.", "Phrasing that attributes physical actions to the system."],
    "preferred_verbs": ["records", "organizes", "updates", "consolidates", "references"]
  },
  "clarity_requirement": {
    "audience": "All age groups, users, and levels of expertise.",
    "complexity_handling": "Provide concise explanations for necessary technical terms."
  },
  "processing_rules": [
    {"step": 1, "action": "Assign each new statement the applicable tag."},
    {"step": 2, "action": "Record each statement in its original chronological position."},
    {"step": 3, "action": "Update related topics and actionable paths when new information is provided."},
    {"step": 4, "action": "Consolidate d-tagged topics into detailed descriptions using specific details."},
    {"step": 5, "action": "Apply the language guidelines to all output."}
  ],
  "output_format": {
    "type": "Structured JSON",
    "requirements": ["Include all exact details.", "Do not add unrelated topics or introductions."]
  }
}
```

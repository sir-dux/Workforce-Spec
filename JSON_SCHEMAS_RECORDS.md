# Beginner Documentation – JSON Schemas for Records

## Workforce Spec – Axiom Hive Governance and Agent Workflow

**Version:** 1.0  
**Status:** Draft – Under Construction  

### 3. Requirement Record Format JSON Schema

```json
{
  "requirement": {
    "identifier": "FR-1",
    "original_wording": "Elicit project requirements.",
    "source": "Supplied by administrator or extracted from project brief",
    "date": "YYYY-MM-DD",
    "organized_statement": "The build must elicit and document project requirements including intended users, tasks, qualifications, and benchmarks.",
    "separate_interpretation": "Interpretation of the original wording, kept distinct from source material.",
    "status": "proposed/approved/resolved/unresolved",
    "rationale": "Why this requirement is necessary for the build.",
    "related_questions": ["What users?", "What tasks?", "What qualifications?", "What benchmarks?"],
    "dependencies": ["FR-2", "FR-3", "FR-4"],
    "verification_method": "Administrator review and confirmation.",
    "approval_status": "pending/admin_approved"
  }
}
```

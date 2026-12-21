# Beginner Documentation – Setup

## Workforce Spec – Axiom Hive Governance and Agent Workflow

**Version:** 1.0  
**Status:** Draft – Under Construction  

### 1. Prerequisites

The CERBERUS Python package (`cerberus/`), schema validator, CLI, and automated test suite use the **Python 3.11+ standard library only** (zero third-party `pip` packages are required).

**Prerequisites:**

- Python 3.11 or newer (verified on Python 3.15.3)
- Git (for version control and change history) – optional
- Text editor or IDE (for reading Markdown, JSON schemas, and Python source files)

### 2. Installation/Cloning

```powershell
# Clone the repository and enter the workspace
git clone https://github.com/your-organization/Workforce-Spec.git
cd Workforce-Spec

# Verify Python is available
python --version
```

### 3. Verification

Run the automated test suite and sample CLI commands from the repository root:

```powershell
# Run all unit and integration tests
python -m unittest discover -s tests -p "test_*.py" -v

# Validate the sample session against the pipeline JSON Schema
python -m cerberus validate-record --schema schemas/af-pipeline-record.schema.json --input .agents/skills/cerberus/examples/sample-session.json

# Run the five-step SELECT -> APPLY -> CONFIGURE -> STRUCTURE -> GENERATE pipeline
python -m cerberus pipeline --input .agents/skills/cerberus/examples/sample-session.json
```

### 4. Workspace Skill Tool

An Antigravity workspace skill is provided in `.agents/skills/cerberus/`:

```powershell
python .agents/skills/cerberus/scripts/cerberus_tool.py verify --step structure --input .agents/skills/cerberus/examples/sample-session.json
```

### 5. Local Development Status

- **Status**: Supplied — standard-library Python package (`cerberus/`), Draft 2020-12 JSON Schemas (`schemas/`), `unittest` suite (`tests/`), and workspace skill (`.agents/skills/cerberus/`) are runnable locally.
- **Next steps**: Evaluate analytical outputs with `python -m cerberus check-gate` and record explicit human authorization before promoting any release package.

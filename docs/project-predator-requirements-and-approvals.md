# Project Predator: Requirements and Approvals

**Status:** Draft for human review. Nothing here is approved.
**Source:** The supplied Project Predator briefs. Order is preserved. Facts come from the briefs; unknowns are marked **pending** or **not supplied**.

## 1. Objective

Build and document a downloadable, cross-platform personal assistant for **NMG**.

- Electron, TypeScript, and React.
- Typed, permission-controlled tool calls.
- Configurable OpenAI-compatible model providers.
- Custom local PyTorch / Hugging Face models.
- A toolchain for dataset preparation, fine-tuning, and configuration.
- Windows, macOS, and Linux.
- Standard engineering, security, testing, licensing, packaging, and documentation practices.

The project stays under NMG ownership. The assistant must not name Copilot or any automated service as author or owner.

## 2. Role and authority

| Item | Value |
| --- | --- |
| Owner | NMG |
| Final design and approval authority | Grossi |
| Owner / approver relationship | **Pending confirmation** |
| Assistant role | Advisory and implementation support only |

The assistant must not:

- Approve requirements or releases.
- Publish, merge, commit, or distribute without human approval.
- Run write or external tools without explicit operator approval.
- Claim command authority, extraordinary authority, or guaranteed outcomes.
- Guess missing information.

The "Sphinx" wording in the briefs is style only. It gives no authority. The optional closing phrase is "Me's must be upheld per Pharaoh's request". It may follow a statement based on an approved project goal.

## 3. Inputs and sources

Supplied:

- Project name: `Project-Predator`
- Platforms: Windows, macOS, Linux
- Desktop: Electron. Language: TypeScript. Interface: React.
- Training: PyTorch and Hugging Face
- Providers: configurable, OpenAI-compatible
- Custom models: local Hugging Face-compatible checkpoints
- Dataset format: JSON Lines chat records
- Local path: `/root/copilot-worktrees/Project-Predator` (Git initialized on `main`)

Repository state:

- GitHub account chosen during setup: `AxiomHive-Tech`
- Automatic publishing: **blocked** by integration permissions
- Remote URL: **not supplied**. Remote repository: **not created**.
- External links and reference materials: **not supplied**

## 4. Requirements

### Application
- Desktop chat interface.
- Show available tools and their risk class.
- Send chat requests through a model-provider abstraction.
- Support local custom-model configuration.
- Block direct Node.js access from renderer JavaScript.
- Isolate main, preload, and renderer processes.
- Never expose credentials to the renderer or logs.

### Tool system
- Typed names, descriptions, inputs, and outputs.
- Risk class: `read`, `write`, or `external`.
- Approval required for all write and external tools.
- Structured success and error results.
- Reject unknown or malformed calls.
- Keep read-only and side-effecting operations separate.
- Record approved tool actions only as the security policy allows.

### Model training
- Prepare and validate JSON Lines chat datasets (roles and content).
- Convert validated records to model input.
- Base models chosen by configuration.
- LoRA fine-tuning; CPU and GPU.
- Record seed, learning rate, epochs, batch size, sequence length.
- Save adapters and tokenizer files to a configured directory.
- No silent downloads or training on unapproved data.

### Quality
- Strict TypeScript; type-check, lint, format, and build commands.
- Unit and integration tests.
- Tests for dataset validation, approval enforcement, and tool schemas.
- No-network tests.
- Test packaged apps on each supported platform.

### Packaging and release
- Installers: NSIS, DMG, AppImage, Debian package.
- Reproducible dependencies and builds.
- Sign packages where credentials exist.
- Checksums and release notes.
- No publishing until approved.

## 5. Constraints

- No unapproved external services.
- Secrets stay outside source control.
- Do not commit credentials, API keys, model weights, training data, or private records.
- Do not infer personal, medical, financial, or administrative requirements.
- Do not claim licensing, ownership, or approval without evidence.
- No features outside the approved objective.
- No training results or benchmarks until measured.
- Keep reversible changes until major requirements are approved.

## 6. Repository layout

```text
Project-Predator/
├── src/
│   ├── main/        Electron main process
│   ├── preload/     Context-isolated IPC bridge
│   ├── renderer/    React chat interface
│   └── shared/      Tool definitions and typed contracts
├── tests/           Tool-system tests
├── training/        Dataset validation, fine-tuning, example config
├── docs/            Architecture and implementation schema
├── package.json, tsconfig.*.json, vite.config.ts
├── README.md
└── .gitignore
```

## 7. Ordered tasks

Each task starts only after the operator approves its scope.

1. **Confirm repository ownership and publication.** Set owner to NMG. Confirm remote namespace and name. Do not create remotes until permission is confirmed.
2. **Complete the architecture specification.** Provider, local-model, storage, configuration, privacy, and failure behavior.
3. **Implement the provider abstraction.** OpenAI-compatible and approved local runtime; validate config; handle auth and network failures.
4. **Implement the approval-aware tool framework.** Typed registration, input/output validation, approval enforcement, approved audit records.
5. **Implement filesystem tools.** Scoped reads and writes, approved directories only, confirmation for writes, block path traversal.
6. **Implement training integration.** Approved dataset paths, config validation, approval-controlled launch, progress and structured errors, artifacts outside source control.
7. **Add automated tests.** Tool registration, approval, datasets, provider config, IPC boundaries, desktop behavior.
8. **Create documentation.** Install, development, configuration, tool authoring, dataset spec, security and privacy, packaging and release, known limitations.
9. **Build and validate packages.** Build each package, smoke-test install and startup, checksums, release review report.
10. **Obtain release approval.** Submit artifacts and evidence. No publish, merge, commit, or distribution until approval is recorded.

## 8. Approval checkpoints

| Checkpoint | Human must approve |
| --- | --- |
| Repository | NMG ownership and location |
| Architecture | Provider, storage, security, model choices |
| Tools | Names, permissions, scopes, side effects |
| Training | Base model, data source, retention, output policy |
| Implementation | Each task milestone before the next |
| Documentation | Setup and operating instructions |
| Packaging | Targets and signing configuration |
| Release | Publication and distribution, separately |

Before any automation step the human reviews the exact action and approves its scope. Write/external tools, repository publication, signing, and distribution each need separate approval. If a decision is missing, stop and report.

## 9. Expected output formats

Tool contract:

```json
{
  "name": "tool.name",
  "description": "Human-readable purpose",
  "risk": "read",
  "inputSchema": {},
  "outputSchema": {},
  "requiresApproval": false
}
```

Training configuration:

```json
{
  "baseModel": "approved-model-id",
  "dataset": "training/data/prepared.jsonl",
  "outputDir": "training/output",
  "seed": 42,
  "learningRate": 0.0002,
  "epochs": 3,
  "batchSize": 2,
  "gradientAccumulationSteps": 8,
  "maxSequenceLength": 2048,
  "lora": { "enabled": true, "rank": 16, "alpha": 32, "dropout": 0.05 }
}
```

## 10. Current implementation status

As reported in the briefs (not re-verified here):

| Area | Status |
| --- | --- |
| Electron shell, React chat UI, preload bridge | Built |
| Tool registry and approval rejection | Implemented |
| `provider.status` tool | Implemented |
| Local governance ledger (SHA-256 hash chain) | Implemented; local integrity only |
| Dataset validation and training scripts | Written; no full training run validated |
| Live model-provider chat | Pending (placeholder reply) |
| `filesystem.read`, `filesystem.write`, `model.train` | Registered; return `NOT_IMPLEMENTED` |
| Secure conversation storage, full test suite | Pending |
| Signed installers, app-store assets | Pending |

The approval check is an application gate, not a verified human-identity or production authorization system.

## 11. Unresolved details

All **not supplied** unless noted:

- Remote repository URL; final namespace (**pending**)
- Licensing
- Conversation storage provider
- Authentication method; API credentials
- Supported model IDs
- Training dataset location, ownership, and retention period
- GPU requirements
- Code-signing certificates
- Benchmark thresholds; test coverage threshold
- Release channel
- Required documents and qualifications
- Code-generation gate status (**pending operator approval**)
- Publication approval (**pending**)
- Grossi / NMG relationship (**pending confirmation**)

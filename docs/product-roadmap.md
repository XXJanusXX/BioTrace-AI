# Product roadmap — AI4Life Theme 3

## Product mission

Deliver a usable digital workspace that lowers technical barriers for life-science researchers to access AI-assisted discovery workflows, while making executions reproducible and scientific outputs transparent.

The application is the primary deliverable. Molecular prediction is the demonstrator workflow used to evaluate the product; it is not the whole product proposition.

## Product principles

- Guided by default: common tasks should not require users to write Python.
- Transparent by design: show inputs, transformations, model configuration, warnings, and output limitations.
- Reproducible by construction: every execution should have a machine-readable configuration and provenance record.
- Modular: scientific workflows should be replaceable without coupling them to the UI.
- Honest status reporting: distinguish implemented, tested, and planned functionality.
- Local-first MVP: avoid infrastructure complexity until real usage requires it.

## MVP scope

### P0 — Required for a credible poster demonstration

1. Clear landing page and guided workspace.
2. Dataset upload and schema/column inspection.
3. Input validation with actionable error messages.
4. One demonstrator workflow for molecular bioactivity prediction.
5. Reproducible execution configuration and run identifier.
6. Provenance manifest recording input file hash, source metadata, configuration, software version, timestamp, and output hashes.
7. Results view with explicit scientific caveats.
8. Exportable results and Evidence Passport/report.
9. Automated tests for the core workflow and provenance record.

### P1 — Include only if P0 is stable

- Public ChEMBL adapter with request limits, source attribution, and caching.
- Assay-context inspection and explicit conflict flags.
- Ensemble-based uncertainty and calibration evaluation.
- Applicability-domain warnings.
- Saved workspaces and local run history.

### P2 — Post-conference extensions

- Additional model families such as graph neural networks.
- Second biological target for portability assessment.
- Multi-user accounts and hosted collaboration.
- Remote job orchestration and scalable database.
- Natural-language/agentic workflow configuration.
- Prospective laboratory validation integrations.

## Proposed milestones

| Milestone | Exit criteria |
|---|---|
| M0 — Product contract | User personas, user journey, requirements, scope and status policy documented |
| M1 — Data workflow | Upload, schema inspection, validation, reproducible input record |
| M2 — Scientific demonstrator | End-to-end baseline prediction workflow with documented dataset and evaluation split |
| M3 — Provenance/reporting | Run manifest, hashes, run configuration and exportable Evidence Passport |
| M4 — Evaluation | Technical tests, rerun test, usability/accessibility protocol and available results |
| M5 — Conference package | Reproducible demo, poster figures, abstract and limitations statement |

## Acceptance criteria

A milestone is complete only when:
- its functionality is implemented;
- automated tests cover critical paths;
- failure cases are handled and documented;
- the user-facing workflow is usable without manual source edits;
- outputs carry appropriate provenance and scientific caveats;
- evidence of execution is retained.

## Out of scope for the initial MVP

- Claims of clinical decision support.
- Claims of wet-lab or prospective validation without experiments.
- Autonomous drug discovery or unsupervised laboratory control.
- Blockchain-based provenance.
- A production multi-tenant cloud platform.
- Claims of statistically significant usability improvement without a suitable study.

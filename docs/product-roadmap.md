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

## P0 — Functional local demonstrator

| Capability | Status |
|---|---|
| Streamlit landing/workspace entry | Implemented |
| CSV upload and column selection | Implemented |
| Dataset inspection and binary-label validation | Implemented |
| Missing values and exact duplicate-SMILES checks | Implemented |
| RDKit descriptor generation | Implemented; requires optional science dependencies |
| Scaffold-grouped Random Forest baseline | Implemented; requires optional science dependencies |
| Evaluation report export | Implemented |
| Input/output hashes and sealed JSON Evidence Passport | Implemented |
| Automated ingestion and provenance tests | Implemented; CI verification pending |

P0 limitations: no curated EGFR dataset is bundled; assay endpoint comparability remains a human curation requirement; a single scaffold split is exploratory; uncertainty and applicability assessment are not implemented.

## P1 — Research differentiation and stronger evaluation

- Public ChEMBL adapter with request limits, source attribution, caching and licence review.
- Assay-context inspection and explicit conflict flags.
- Evidence-provenance reconciliation method, benchmarked against simple aggregation baselines.
- Repeated scaffold splits and/or temporal validation after dataset curation.
- Calibration and applicability-domain evaluation.
- Saved workspaces and local run history.
- Improved Evidence Passport with source-level metadata and reproducibility verification.

## P2 — Post-conference extensions

- Additional model families and a second biological target.
- Multi-user workspaces and hosted collaboration.
- Remote job orchestration and scalable persistence.
- Natural-language workflow configuration.
- Prospective laboratory validation integrations.

## Acceptance criteria

A milestone is complete only when functionality is implemented, automated tests cover critical paths, failure cases are handled, the user-facing workflow works without manual source edits, outputs carry provenance and scientific caveats, and execution evidence is retained.

## Out of scope

- Claims of clinical decision support.
- Claims of wet-lab or prospective validation without experiments.
- Autonomous drug discovery or unsupervised laboratory control.
- Blockchain-based provenance.
- A production multi-tenant cloud platform.
- Claims of statistically significant usability improvement without a suitable study.

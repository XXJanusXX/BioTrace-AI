# BioTrace-AI

**An Accessible Digital Workspace for Reproducible AI-Driven Life-Science Discovery**

BioTrace-AI is a digital-tool project aligned with **AI4Life Conference Theme 3: Democratizing Access to AI Discovery**. It aims to help life-science researchers, including researchers without advanced programming experience, configure, execute, inspect, document, and reproduce AI-assisted scientific workflows through a guided interface.

> **Development status:** Work in progress. This repository currently contains an initial software and documentation scaffold. Features described as planned are not represented as completed functionality. No biological findings, benchmark results, usability improvements, or prospective experimental validation are claimed.

## Conference positioning

- **Conference theme:** Theme 3 — Democratizing Access to AI Discovery.
- **Primary deliverable:** A functional, demonstrable digital tool.
- **Core proposition:** Reduce operational and technical barriers to the use of AI in everyday life-science research while supporting reproducible workflows and transparent scientific outputs.
- **Demonstrator:** EGFR kinase-inhibitor bioactivity workflow, subject to dataset feasibility and source-data review.
- **Intended users:** Life-science researchers and laboratory researchers with limited programming experience.

The conference paper/poster will report the tool's design, implementation status, workflow demonstration, evaluation protocol, and findings actually obtained. It will not present an unvalidated algorithm or planned functionality as an established scientific result.

## Research and design question

**How can an accessible, modular digital tool reduce technical barriers to AI-assisted life-science discovery while improving workflow reproducibility, evidence traceability, and scientific transparency?**

## Product objectives

1. Enable a researcher to create and configure a scientific AI workflow through a guided interface.
2. Make biological data import, inspection, and preparation understandable and auditable.
3. Provide an executable molecular bioactivity prediction demonstrator with explicit uncertainty and applicability limitations.
4. Preserve data-source, transformation, model, configuration, code, and execution provenance.
5. Enable repeatable workflow execution and export of a structured research record.
6. Evaluate accessibility, task completion, operational error, reproducibility, and scientific transparency using a pre-specified protocol.

## Planned user journey

1. **Create a research workspace:** select a supported biological use case and configure a project.
2. **Import and inspect data:** upload supported tabular data or use a documented public-data adapter.
3. **Configure a workflow:** choose validated preprocessing, model, and evaluation options through guided controls.
4. **Execute and inspect:** review outputs, uncertainty, evidence context, quality checks, and limitations.
5. **Export a research record:** download results, workflow configuration, provenance manifest, and an Evidence Passport.

## Planned product capabilities

| Capability | Intended function | Status |
|---|---|---|
| Research workspace | Guided project setup and configuration | Planned |
| Data and evidence explorer | Import, inspect, validate, and organise molecular evidence | Planned |
| AI discovery workflow | Run baseline molecular bioactivity models | Scaffold only |
| Uncertainty and applicability assessment | Present calibrated uncertainty and out-of-domain warnings where validated | Planned |
| Evidence and provenance manager | Track sources, transformations, model versions, parameters, and execution | Prototype scaffold |
| Evidence Passport | Export an auditable record connecting data, workflow, outputs, and limitations | Planned |
| Research report generator | Produce reproducible result and provenance summaries | Planned |

See [Product roadmap](docs/product-roadmap.md) for milestones and acceptance criteria.

## Evaluation strategy

The tool will be evaluated as a digital research product, not solely as a predictive model.

- **Accessibility and usability:** task completion rate, completion time, user errors, assistance required, and a suitable usability instrument.
- **Workflow reproducibility:** successful reruns from saved configurations, manifest completeness, and integrity verification.
- **Scientific transparency:** source traceability, visible limitations, distinction between predictions and measurements, and evidence-context coverage.
- **Scientific demonstrator:** prediction performance, calibration, applicability-domain behaviour, and leakage-resistant evaluation on a curated dataset.

Evaluation protocols, participant recruitment, consent, and data handling must be approved as appropriate before any user study. Results will only be reported after execution.

## Technology direction

| Layer | Current direction |
|---|---|
| User interface | Streamlit |
| Scientific services | Python package under `biotrace/` |
| API boundary | FastAPI is a candidate; not yet selected or implemented |
| Molecular processing | RDKit |
| Baseline modelling | scikit-learn; other models only when justified |
| Biological activity data | ChEMBL and/or BindingDB, subject to source and licence review |
| Persistence | SQLite for local prototype; PostgreSQL only if deployment needs justify it |
| Provenance | Versioned JSON manifests and SHA-256 integrity checks |
| Quality and automation | Pytest, Ruff, Mypy, GitHub Actions |
| Deployment | To be selected after a minimal hosting and dependency proof-of-concept |

Technology choices are deliberately modular. Avoid adding infrastructure, model families, or cloud services without a concrete user need and validation plan.

## Repository map

- `biotrace/`: reusable scientific and computational modules.
- `frontend/`: researcher-facing Streamlit application.
- `backend/`: API/service boundary; implementation status documented locally.
- `research/`: research question, hypotheses, evaluation protocol, literature verification.
- `datasets/`: dataset schemas, source notes, and manifests; raw third-party data is excluded by default.
- `experiments/`: reproducible protocols and generated experiment records.
- `docs/`: product specification, architecture, roadmap, integrity, poster, and deployment documentation.
- `tests/`: unit, integration, and scientific validation tests.

## Research integrity and safeguards

1. Computational predictions are not experimental measurements.
2. Docking scores are not proof of binding or biological activity.
3. Predicted ADMET properties are not measured pharmacokinetic outcomes.
4. Model confidence is not automatically calibrated uncertainty.
5. Public availability does not automatically establish data quality or FAIR compliance.
6. Negative, discordant, failed, and excluded results must be recorded with reasons.
7. Data, assay, model, configuration, code, and environment versions must be traceable.
8. Do not claim clinical utility, wet-lab validation, or generalisation beyond evaluated conditions.
9. Do not claim that the tool improves accessibility or reproducibility before comparative evaluation.
10. Distinguish implementation/integration from methodological or scientific novelty.

## Getting started

See [Development](docs/development.md), [Product roadmap](docs/product-roadmap.md), [Architecture](docs/architecture.md), and [Research evaluation](research/README.md).

Run the current local interface:

```bash
streamlit run frontend/Home.py
```

## Current status

The repository contains an initial application/research scaffold. The Streamlit entry point is a project-status landing page, not yet an end-to-end scientific workflow. No EGFR dataset has been curated, no predictive model has been trained, and no user study or scientific validation has been completed.

## Conference deliverables

The conference paper and poster will describe:
- the Theme 3 problem and intended users;
- product requirements and architecture;
- the implemented workflow demonstrated in the release candidate;
- evaluation methods and only the results actually obtained;
- limitations, reproducibility artefacts, and next steps.

## Licence and third-party materials

The project licence is not yet selected. Third-party datasets, models, structures, publications, and software remain subject to their own licences and terms. Do not commit copyrighted full-text literature or redistribute datasets without confirming permissions.

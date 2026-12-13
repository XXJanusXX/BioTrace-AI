# BioTrace-AI

**Reproducible and Accessible AI-Driven Scientific Discovery**

A research software project investigating a modular computational framework for connecting AI-assisted molecular prediction with uncertainty estimation, experimentally reported biological evidence, provenance, and reproducible scientific workflows.

> **Research status:** Work in progress. The repository is being initialized. No benchmark results, biological findings, accessibility improvements, or novelty claims are asserted at this stage.

## Research positioning

- **Primary research theme:** Democratizing access to AI discovery.
- **Secondary research theme:** Bridging computational prediction and biological evidence.
- **Initial demonstrator:** EGFR kinase inhibitor bioactivity modelling, subject to literature review and dataset feasibility assessment.
- **Intended users:** Life-science researchers, including researchers with limited programming experience.

## Research question

How can a modular and accessible AI-driven computational framework improve reproducibility, transparency, evidence traceability, and accessibility in computational life-sciences discovery while connecting predictive modelling with experimentally reported biological evidence?

## Provisional research objectives

1. Design a modular architecture for accessible computational life-sciences workflows.
2. Integrate molecular prediction with explicit uncertainty assessment.
3. associate predictions with versioned data, models, execution configurations, and source evidence.
4. Reconcile computational outputs with experimentally reported biological measurements while preserving assay context and contradictory evidence.
5. Evaluate predictive reliability, reproducibility, traceability, and workflow accessibility using pre-specified experiments.

These objectives and the corresponding hypotheses remain provisional pending the literature discovery, critical synthesis, and novelty assessment.

## Planned capabilities

- Molecular data ingestion and standardisation.
- Baseline molecular bioactivity modelling.
- Scaffold-aware and leakage-resistant evaluation.
- Prediction uncertainty and calibration assessment.
- Experimental evidence reconciliation with assay context.
- Dataset, model, and execution provenance.
- Reproducible experiment manifests and reports.
- An accessible Streamlit research interface.

## Intended technology ecosystem

| Area | Candidate technology |
|---|---|
| Source control and collaboration | GitHub |
| Language | Python |
| Scientific interface | Streamlit |
| Backend/API | To be selected after hosting compatibility review |
| Molecular processing | RDKit |
| Machine learning | scikit-learn; additional libraries only when justified |
| Biological activity data | ChEMBL |
| Structural data | RCSB Protein Data Bank |
| Model and dataset distribution | Hugging Face Hub |
| Backend hosting | PythonAnywhere, subject to runtime and plan compatibility |
| Automated quality checks | GitHub Actions |

The exact deployment topology is intentionally not frozen. Streamlit, PythonAnywhere, and Hugging Face have different runtime and hosting constraints; these will be verified before deployment decisions are made.

## Repository map

- `biotrace/`: reusable scientific and computational modules.
- `frontend/`: Streamlit application.
- `backend/`: API and service adapters.
- `research/`: literature review, methodology, hypotheses, and experimental design.
- `datasets/`: schemas and dataset manifests; not raw third-party datasets by default.
- `experiments/`: benchmark protocols and generated experiment records.
- `tests/`: unit, integration, and scientific validation tests.
- `docs/`: architecture, governance, and deployment decisions.

## Research integrity

1. Predictions are not experimental measurements.
2. Docking scores are not proof of binding or biological activity.
3. Predicted ADMET properties are not measured pharmacokinetic outcomes.
4. Model confidence is not automatically calibrated uncertainty.
5. Public availability does not automatically establish data quality or FAIR compliance.
6. Negative, discordant, and failed results must not be silently discarded.
7. Dataset versions, assay metadata, model versions, code revisions, and execution settings must be traceable.
8. Novelty claims must be supported by the completed prior-art assessment.

## Getting started

The project is initially local-first. See [Development](docs/development.md), [Architecture](docs/architecture.md), and [Research governance](research/README.md).

## Current status

The repository contains an initial engineering and research scaffold only. No EGFR dataset has yet been curated, no predictive model has been trained, and no scientific validation has been completed.

## License

The project license is not yet selected. Third-party datasets, models, structures, and software remain subject to their respective terms. Do not assume that this repository's eventual license will override third-party rights.

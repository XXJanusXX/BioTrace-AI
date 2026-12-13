# BioTrace-AI

**An Accessible Digital Workspace for Reproducible AI-Driven Life-Science Discovery**

BioTrace-AI is a digital-tool project aligned with **AI4Life Conference Theme 3: Democratizing Access to AI Discovery**. It aims to help life-science researchers, including researchers without advanced programming experience, configure, execute, inspect, document, and reproduce AI-assisted scientific workflows through a guided interface.

> **Development status:** The repository now contains an initial executable local workflow: CSV inspection, binary-label validation, RDKit molecular descriptors, a scaffold-grouped scikit-learn baseline, and an integrity-sealed JSON Evidence Passport. Dataset curation, assay-context reconciliation, calibrated uncertainty, usability evaluation, and independent scientific validation remain outstanding. No biological findings or accessibility improvements are claimed.

## Current demonstrator

The local Streamlit application supports this workflow:

1. Upload a UTF-8 CSV containing molecular SMILES and a binary activity-label column.
2. Inspect column names, row counts, missing values, duplicate SMILES and label distribution.
3. Validate minimum structural requirements before modelling.
4. Calculate a fixed set of RDKit molecular descriptors.
5. Evaluate a Random Forest baseline using a Bemis-Murcko scaffold-group holdout.
6. Export a JSON evaluation report and an integrity-sealed Evidence Passport.

The initial workflow requires at least 20 rows, exactly two non-empty target classes, no missing SMILES/labels, and no repeated SMILES strings. It rejects invalid molecular structures. These are engineering guardrails, not proof of dataset quality or assay comparability.

## Run locally

    python -m pip install -e ".[dev,app,science]"
    streamlit run frontend/Home.py

See docs/development.md for environment setup and quality checks.

## Scientific and research limitations

- The workflow is a retrospective baseline; it is not prospective or wet-lab validation.
- One scaffold split is an initial leakage-control measure, not a definitive benchmark.
- Assay endpoint, units, target, source quality, duplicate measurements and assay context require domain review before interpreting results.
- No calibrated uncertainty or applicability-domain assessment is currently implemented.
- The application does not claim clinical utility or validated drug-discovery performance.
- A developer-run workflow is not a human-participant usability study or independent reproducibility assessment.

## Architecture and roadmap

- docs/architecture.md
- docs/product-roadmap.md
- research/methodology/README.md
- docs/research-integrity.md
- research/datasets/egfr-chembl37-assay944276.md

The digital workspace remains the primary product contribution. Molecular bioactivity prediction is its demonstrator, not the whole product proposition.

## Licence and third-party materials

The project licence is not yet selected. Third-party datasets, models, structures, publications, and software remain subject to their own licences and terms. Do not commit copyrighted full-text literature or redistribute datasets without confirming permissions.

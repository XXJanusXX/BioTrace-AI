# Architecture

## Architecture objective

Separate the researcher-facing digital experience from scientific computation, evidence handling, and execution provenance. The MVP remains local-first while retaining clean boundaries for later extension.

## Implemented P0 components

1. **Streamlit researcher interface**
   - CSV upload and column selection.
   - Dataset inspection and validation feedback.
   - Guided baseline execution and results presentation.
   - JSON report and Evidence Passport downloads.

2. **Dataset ingestion (biotrace/data/)**
   - UTF-8 CSV parsing.
   - Header validation, missing-value checks, exact duplicate-SMILES checks and binary-label distribution.
   - Original uploaded bytes are hashed; source rows are not silently rewritten.

3. **Molecular processing (biotrace/molecular/)**
   - RDKit molecular parsing.
   - Fixed physicochemical descriptor set.
   - Bemis-Murcko scaffold grouping.

4. **Baseline prediction (biotrace/prediction/)**
   - Random Forest binary classifier.
   - Scaffold-grouped holdout split.
   - Accuracy, macro precision, macro recall and macro F1.
   - Explicit limitations included in exported results.

5. **Provenance (biotrace/provenance/)**
   - Canonical JSON SHA-256 digest.
   - Input and report-output hashes.
   - Run identifier, code revision field, parameters, Python/platform environment, metrics and split metadata.
   - Manifest integrity verification.

## Not yet implemented

- Assay-context-aware evidence reconciliation.
- Public ChEMBL/BindingDB data adapters.
- Calibrated uncertainty and applicability-domain assessment.
- Persistent workspace/run history.
- Independent usability evaluation.
- Prospective or wet-lab validation.
- API service, remote execution or production deployment.

## Execution flow

Researcher → CSV upload → Data inspection → RDKit descriptors → Scaffold-grouped baseline → Results → Evidence Passport

## Architectural constraints

- Scientific functions are independently testable.
- UI code orchestrates but does not implement molecular modelling.
- Raw input bytes are hashed and not silently modified.
- Missing assay context is represented as missing, not inferred.
- Prediction outputs and observed experimental data remain distinct.
- A manifest digest detects content changes; it is not a digital signature or proof of trusted origin.
- One scaffold split is not a substitute for repeated, temporal, external or prospective validation.
- Credentials must be stored outside source control.

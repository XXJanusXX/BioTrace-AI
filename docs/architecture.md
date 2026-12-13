# Architecture

## Architecture objective

Separate the researcher-facing digital experience from scientific computation, evidence handling, and execution provenance. The MVP should remain simple enough to demonstrate locally while retaining clean boundaries for later extension.

## Logical architecture

1. **Streamlit researcher interface**
   - Workspace creation and configuration.
   - Data upload and inspection.
   - Guided workflow controls.
   - Results, warnings, provenance, and exports.

2. **Application/use-case layer**
   - Validates user selections.
   - Coordinates workflow execution.
   - Produces structured run results and errors.
   - Keeps UI concerns out of scientific modules.

3. **Scientific package (`biotrace/`)**
   - Molecular input validation and standardisation.
   - Baseline prediction.
   - Uncertainty/calibration utilities when implemented and validated.
   - Evidence representation and context inspection.
   - Provenance manifest creation and verification.

4. **Data/evidence adapters**
   - Local tabular upload first.
   - Public data adapters such as ChEMBL only after source-specific schema, rate-limit, and licence review.
   - Preserve source identifiers, retrieval date, assay metadata, endpoint, units, qualifiers, and original values where available.

5. **Provenance and export**
   - Machine-readable execution manifest.
   - Input and output hashes.
   - Code revision and software environment.
   - Configuration and timestamps.
   - Human-readable Evidence Passport.

6. **Optional service and persistence layer**
   - FastAPI and PostgreSQL are candidates, not MVP prerequisites.
   - Add only when local workflow and deployment requirements justify them.

## Execution flow

`Researcher → Workspace → Data validation → Workflow configuration → Scientific execution → Results/uncertainty/evidence → Provenance manifest → Export`

## Architectural constraints

- Scientific functions must be independently testable.
- UI code must not contain modelling logic.
- Raw input data should not be silently modified.
- Every transformation should be explicit and versioned.
- Missing assay context must be represented as missing, not inferred.
- Prediction outputs and observed experimental data must remain distinct.
- Long-running work should not block web request handlers if/when an API is introduced.
- Credentials must be stored outside source control.

## Current implementation status

The repository currently contains a minimal Streamlit entry point, Python package scaffold, and a provenance-manifest prototype. The complete workflow above is the target architecture, not a claim that every component has been implemented.

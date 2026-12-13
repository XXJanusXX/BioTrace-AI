# Methodology and evaluation protocol

## Study approach

A design-and-evaluation approach is proposed: specify the digital tool, implement a bounded scientific workflow, and evaluate the product's accessibility, workflow performance, reproducibility, traceability, and scientific demonstrator.

## Work packages

### WP1 — Requirements and user journey
- Define intended researcher personas and their technical experience.
- Specify tasks, expected outputs, errors, and help available.
- Map tasks to product requirements and acceptance tests.

### WP2 — Data workflow
- Define supported input schema and data dictionary.
- Preserve source identifiers, original measurements, units, assay context, and qualifiers.
- Record input file hashes and source metadata.
- Document exclusions, duplicates, and transformations.

### WP3 — Scientific demonstrator
- EGFR inhibitor bioactivity is the initial candidate use case.
- Establish data feasibility and endpoint comparability before model selection.
- Implement a transparent baseline before adding complex models.
- Use scaffold-aware evaluation and check for duplicates/leakage.
- Report predictive performance separately from product usability.

### WP4 — Provenance and reproducibility
- Record input identifiers/hashes, transformations, model/version, parameters, software environment, code revision, timestamp, and output hashes.
- Provide a human-readable Evidence Passport linked to the machine-readable manifest.
- Define whether expected reproducibility is bitwise or tolerance-based.

### WP5 — Product evaluation
- Predefine tasks and comparison workflow.
- Measure completion, time, assistance, operational errors, and user feedback.
- Evaluate whether participants can trace inputs, configuration, outputs, and limitations.
- Obtain appropriate ethics approval/consent before recruiting participants.

## Primary evaluation measures

| Domain | Candidate measure | Evaluation unit |
|---|---|---|
| Accessibility | Successful task completion | Participant-task |
| Efficiency | Task time and manual steps | Participant-task |
| Operational quality | Error count and severity | Participant-task |
| Usability | Selected usability scale and qualitative feedback | Participant |
| Reproducibility | Successful re-execution rate | Workflow run |
| Provenance | Required manifest fields present and verifiable | Workflow run |
| Scientific validity | Predictive and calibration metrics | Held-out dataset |

## Analysis plan

The exact sample size, comparator, statistical tests, acceptance thresholds, and missing-data policy are not yet frozen. They must be justified and documented before confirmatory evaluation. Exploratory results must be labelled as such.

## Validation boundaries

- Retrospective bioactivity prediction is not prospective validation.
- A deterministic rerun by the developer is not an independent reproducibility study.
- A developer walkthrough is not a usability study.
- Technical integration is not evidence of scientific novelty.

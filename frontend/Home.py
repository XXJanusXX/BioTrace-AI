"""BioTrace-AI guided molecular bioactivity demonstrator."""

from __future__ import annotations

import csv
import io
import json
import os
import platform
import sys
import uuid
from importlib.metadata import PackageNotFoundError, version

import streamlit as st

from biotrace.data.ingestion import inspect_csv, read_records
from biotrace.molecular.descriptors import describe_smiles, descriptor_metadata
from biotrace.prediction.baseline import evaluate_binary_baseline
from biotrace.provenance.manifest import bytes_sha256, new_manifest, seal_manifest


def installed_version(distribution: str) -> str:
    """Return an installed package version without inventing missing values."""
    try:
        return version(distribution)
    except PackageNotFoundError:
        return "not-installed"


st.set_page_config(
    page_title="BioTrace-AI | Research Workspace",
    page_icon="🧬",
    layout="wide",
)

st.title("BioTrace-AI")
st.subheader("An Accessible Workspace for AI-Assisted Life-Science Discovery")
st.caption("AI4Life Conference · Theme 3 — Democratizing Access to AI Discovery")
st.info(
    "Functional prototype: upload a labelled molecular CSV, inspect its structure, "
    "and run a baseline bioactivity workflow. Outputs are retrospective research "
    "computations, not experimental or clinical findings."
)

st.markdown(
    """
    **Workflow:** upload data → inspect and validate → select molecular/label columns
    → run RDKit descriptors → evaluate a scaffold-grouped baseline → export results
    and an integrity-sealed Evidence Passport.
    """
)

uploaded = st.file_uploader("Upload a UTF-8 CSV dataset", type=["csv"])
if uploaded is None:
    st.markdown(
        """
        ### Expected input
        - One column containing SMILES molecular structures.
        - One column containing exactly two non-empty activity labels
          (for example, active/inactive).
        - At least 20 observations, with no missing or repeated SMILES for this
          initial baseline.
        - Preserve source identifiers, assay endpoint, units and assay context
          in separate columns where available.
        """
    )
    st.warning(
        "RDKit and scikit-learn are required for the scientific workflow. Install "
        "them with: python -m pip install -e '.[app,science]'"
    )
    st.stop()

content = uploaded.getvalue()
try:
    reader = csv.DictReader(io.StringIO(content.decode("utf-8-sig")))
    columns = [name.strip() if name else "" for name in (reader.fieldnames or [])]
    if not columns or any(not name for name in columns):
        raise ValueError("CSV must contain a header row with non-empty column names.")
    if len(set(columns)) != len(columns):
        raise ValueError("CSV contains duplicate column names after whitespace trimming.")
except (UnicodeDecodeError, csv.Error, ValueError) as exc:
    st.error(f"Unable to read the uploaded CSV: {exc}")
    st.stop()

left, right = st.columns(2)
with left:
    smiles_column = st.selectbox(
        "Molecular structure column (SMILES)",
        options=columns,
        index=0,
    )
with right:
    target_options = [column for column in columns if column != smiles_column]
    if not target_options:
        st.error("The CSV needs a separate target-label column.")
        st.stop()
    target_column = st.selectbox("Binary activity label column", options=target_options)

try:
    inspection = inspect_csv(
        content,
        smiles_column=smiles_column,
        target_column=target_column,
    )
except ValueError as exc:
    st.error(str(exc))
    st.stop()

st.subheader("Dataset inspection")
m1, m2, m3, m4 = st.columns(4)
m1.metric("Rows", inspection.row_count)
m2.metric("Missing SMILES", inspection.missing_smiles)
m3.metric("Repeated SMILES", inspection.duplicate_smiles)
m4.metric("Target classes", len(inspection.target_classes))
st.write("Target label distribution", inspection.target_classes)
st.write("Columns", list(inspection.columns))

if inspection.warnings:
    for warning in inspection.warnings:
        st.warning(warning)

records = read_records(content)
st.dataframe(records[:100], use_container_width=True)
st.caption("Preview limited to the first 100 rows. Original uploaded values are retained.")

if not inspection.valid_for_binary_classification:
    st.error(
        "The dataset does not meet the initial binary-workflow checks. Review the "
        "warnings and source data before attempting model evaluation."
    )
    st.stop()

st.success("Structural checks passed. This does not establish assay comparability or data quality.")
run_clicked = st.button("Run scaffold-grouped baseline", type="primary")

if run_clicked:
    try:
        smiles_values = [(row.get(smiles_column) or "").strip() for row in records]
        labels = [(row.get(target_column) or "").strip() for row in records]
        descriptors, scaffolds = describe_smiles(smiles_values)
        result = evaluate_binary_baseline(descriptors, scaffolds, labels)

        input_hash = bytes_sha256(content)
        run_id = str(uuid.uuid4())
        source_context_columns = [
            column
            for column in inspection.columns
            if column.lower()
            in {
                "source_id",
                "assay_id",
                "assay_type",
                "endpoint",
                "units",
                "target_id",
                "organism",
                "publication_id",
                "document_id",
            }
        ]
        package_versions = {
            "rdkit": installed_version("rdkit"),
            "scikit-learn": installed_version("scikit-learn"),
            "streamlit": installed_version("streamlit"),
        }
        report = {
            "project": "BioTrace-AI",
            "experiment_id": run_id,
            "dataset": {
                "filename": uploaded.name,
                "sha256": input_hash,
                "row_count": inspection.row_count,
                "smiles_column": smiles_column,
                "target_column": target_column,
                "target_distribution": inspection.target_classes,
                "source_context_columns_present": source_context_columns,
            },
            "descriptor_specification": descriptor_metadata(),
            "evaluation": result,
            "interpretation": (
                "Exploratory retrospective baseline only. Not a validated biological "
                "finding, prospective experiment, clinical result, or proof of model "
                "generalisation."
            ),
        }
        report_bytes = json.dumps(report, indent=2, sort_keys=True).encode("utf-8")
        manifest = new_manifest(
            experiment_id=run_id,
            code_revision=os.getenv("GITHUB_SHA", "not-captured-in-local-run"),
            dataset_id=uploaded.name,
            dataset_version=input_hash,
            model_id=result["model"],
            model_version=package_versions["scikit-learn"],
            parameters={
                "smiles_column": smiles_column,
                "target_column": target_column,
                "descriptor_names": descriptor_metadata()["descriptor_names"],
                "split_strategy": result["split_strategy"],
                "test_fraction": 0.25,
            },
            random_seed=result["random_seed"],
        )
        manifest.update(
            {
                "status": "completed",
                "input_sha256": input_hash,
                "output_sha256": bytes_sha256(report_bytes),
                "environment": {
                    "python": sys.version,
                    "platform": platform.platform(),
                    "packages": package_versions,
                },
                "metrics": result["metrics"],
                "evaluation": {
                    "train_rows": result["train_rows"],
                    "test_rows": result["test_rows"],
                    "train_scaffolds": result["train_scaffolds"],
                    "test_scaffolds": result["test_scaffolds"],
                },
                "source_context_columns_present": source_context_columns,
                "limitations": result["limitations"],
            }
        )
        manifest = seal_manifest(manifest)
        passport = {"report": report, "provenance_manifest": manifest}
        passport_bytes = json.dumps(passport, indent=2, sort_keys=True).encode("utf-8")

        st.subheader("Baseline evaluation")
        st.json(result)
        st.subheader("Evidence Passport")
        st.write(
            "The export links the uploaded dataset hash, workflow configuration, "
            "execution environment, evaluation metrics and scientific limitations."
        )
        st.code(manifest["manifest_sha256"], language="text")
        st.download_button(
            "Download Evidence Passport (JSON)",
            data=passport_bytes,
            file_name=f"biotrace-evidence-passport-{run_id}.json",
            mime="application/json",
        )
        st.download_button(
            "Download evaluation report (JSON)",
            data=report_bytes,
            file_name=f"biotrace-report-{run_id}.json",
            mime="application/json",
        )
        st.warning(
            "A scaffold-grouped split is a stronger initial leakage control than a "
            "random row split, but one split is not a definitive benchmark. Review "
            "assay endpoint, units, source provenance, class balance and scaffold "
            "coverage before interpreting the metrics."
        )
    except (RuntimeError, ValueError, ImportError) as exc:
        st.error(f"Workflow could not be completed: {exc}")

st.divider()
st.caption(
    "BioTrace-AI prototype · Predictions are not experimental measurements. "
    "No calibrated uncertainty, applicability-domain assessment or wet-lab "
    "validation is currently provided."
)

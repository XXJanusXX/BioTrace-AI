"""Researcher-facing Evidence Passport integrity verification page."""

from __future__ import annotations

import streamlit as st

from biotrace.provenance.verification import verify_passport

st.set_page_config(
    page_title="Evidence Passport Verifier | BioTrace-AI",
    page_icon="🔎",
    layout="wide",
)

st.title("Evidence Passport Verifier")
st.caption("Verify exported report and manifest integrity before reviewing results.")
st.info(
    "Digest verification checks internal consistency. It does not authenticate the "
    "author or prove scientific validity, experimental truth, or model generalisation."
)

passport_file = st.file_uploader(
    "Upload a BioTrace-AI Evidence Passport (JSON)",
    type=["json"],
    key="passport_json",
)
source_file = st.file_uploader(
    "Optionally upload the original source CSV to verify its input digest",
    type=["csv"],
    key="source_csv",
)

if passport_file is not None:
    result = verify_passport(
        passport_file.getvalue(),
        source_bytes=source_file.getvalue() if source_file is not None else None,
    )
    st.subheader("Verification results")
    checks = [
        ("Valid JSON", result["valid_json"]),
        ("Expected passport structure", result["valid_structure"]),
        ("Manifest SHA-256", result["manifest_integrity"]),
        ("Report SHA-256", result["report_integrity"]),
    ]
    if result["input_integrity"] is not None:
        checks.append(("Original input SHA-256", result["input_integrity"]))
    for label, passed in checks:
        if passed:
            st.success(f"{label}: verified")
        else:
            st.error(f"{label}: failed")
    if result.get("overall_integrity"):
        st.success("Passport integrity checks passed.")
    else:
        st.warning("Passport integrity could not be fully established. Review the checks below.")
    for item in result["checks"]:
        st.write(f"- {item}")
    st.subheader("Interpretation limits")
    for item in result["limitations"]:
        st.caption(f"• {item}")

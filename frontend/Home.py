"""BioTrace-AI Streamlit entry point."""

import streamlit as st

st.set_page_config(
    page_title="BioTrace-AI",
    page_icon="🧬",
    layout="wide",
)

st.title("BioTrace-AI")
st.subheader("Reproducible and Accessible AI-Driven Scientific Discovery")

st.info(
    "Research prototype under development. No validated biological predictions "
    "or benchmark results are available yet."
)

st.markdown(
    """
    BioTrace-AI is being developed to connect:

    - Molecular bioactivity prediction
    - Predictive uncertainty and reliability assessment
    - Experimentally reported biological evidence
    - Dataset, model, and execution provenance
    - Reproducible scientific workflows

    **Initial demonstrator:** EGFR kinase inhibitor bioactivity modelling,
    pending literature review and dataset feasibility assessment.
    """
)

st.caption("Work in progress · Research outputs will be reported only after validation.")

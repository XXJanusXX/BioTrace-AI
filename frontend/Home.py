"""BioTrace-AI Streamlit landing page for the Theme 3 digital-tool prototype."""

import streamlit as st

st.set_page_config(
    page_title="BioTrace-AI | Research Workspace",
    page_icon="🧬",
    layout="wide",
)

st.title("BioTrace-AI")
st.subheader("An Accessible Workspace for AI-Assisted Life-Science Discovery")
st.caption("AI4Life Conference · Theme 3 — Democratizing Access to AI Discovery")

st.info(
    "Prototype scaffold. This landing page is not yet an executable end-to-end "
    "scientific workflow. No validated biological predictions or user-evaluation "
    "results are currently available."
)

st.markdown(
    """
    BioTrace-AI is being developed to help life-science researchers configure,
    execute, inspect, and reproduce AI-assisted workflows through a guided
    digital interface.

    ### Intended workflow

    1. Create a research workspace.
    2. Import and inspect molecular bioactivity data.
    3. Configure a supported AI workflow.
    4. Review predictions, uncertainty, evidence context, and limitations.
    5. Export results with a reproducible provenance record.

    ### Planned capabilities

    - Guided research workspace and workflow configuration
    - Molecular data import and validation
    - AI-assisted molecular bioactivity prediction
    - Uncertainty and applicability assessment
    - Evidence traceability and execution provenance
    - Reproducible reports and Evidence Passport
    """
)

left, right = st.columns(2)
with left:
    st.metric("Application status", "Prototype scaffold")
with right:
    st.metric("Validated workflows", "0")

st.warning(
    "EGFR inhibitor bioactivity modelling is the planned demonstrator. "
    "Dataset curation, model training, and evaluation have not yet been completed."
)

st.caption(
    "Work in progress · Planned capabilities are not presented as implemented "
    "or scientifically validated."
)

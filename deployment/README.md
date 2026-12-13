# Deployment decision record

## Current status

Deployment is intentionally not configured. The project is local-first until the scientific dependencies and hosting constraints are tested.

## Candidate allocation

- GitHub: source control, issue tracking, CI, code review, and research artefacts.
- Streamlit: primary researcher-facing interface.
- PythonAnywhere: candidate backend host; verify supported process model, web framework, package compatibility, outbound access, storage, and scheduled/background execution on the selected plan.
- Hugging Face: candidate model and dataset registry, and supported hosted inference or demonstration services.

## Required proof-of-concept gates

1. Run the Streamlit application in the selected frontend host.
2. Deploy a minimal API/service on the selected PythonAnywhere plan.
3. Confirm secure frontend-to-backend communication.
4. Verify RDKit installation and representative molecular operations in the intended compute environment.
5. Verify Hugging Face model/dataset access, licensing, authentication, and inference availability.
6. Document resource limits, secrets handling, and failure behaviour.

Do not publish credentials, private dataset access tokens, or unlicensed model/data artefacts.

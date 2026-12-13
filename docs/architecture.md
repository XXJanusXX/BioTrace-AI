# Architecture (initial)

## Design principles

1. Scientific logic is independent of the user interface and hosting provider.
2. Data, models, and experiment executions are versioned and traceable.
3. Prediction, uncertainty, and experimental evidence are represented separately.
4. Long-running or resource-intensive computations are not executed in web request handlers.
5. Deployment choices are verified against actual provider constraints before being frozen.

## Logical components

- **Streamlit frontend:** researcher-facing workflow and reporting interface.
- **Scientific package (`biotrace/`):** molecular processing, prediction, uncertainty, evidence, provenance, and validation.
- **Backend/API adapter:** orchestration and persistence boundary; framework selection pending.
- **Hugging Face:** candidate location for model/dataset distribution and supported inference services.
- **GitHub:** source control, issues, code review, CI, and research artefacts.
- **PythonAnywhere:** candidate backend host, subject to plan-specific runtime and network validation.

## Deployment questions to resolve

- Can the selected PythonAnywhere plan host the chosen API framework and required process model?
- Can the selected hosting environment install and execute the required scientific dependencies, particularly RDKit?
- Where will Streamlit be hosted, and how will it securely communicate with the API?
- Which Hugging Face model and dataset artefacts can be used under their licences and terms?
- What are the limits for background jobs, storage, outbound network access, and execution time?

No provider-specific deployment is assumed to work until a minimal deployment proof-of-concept passes.

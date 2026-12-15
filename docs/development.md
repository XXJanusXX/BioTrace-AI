# Development

## Requirements

- Python 3.11 or later.
- Git.
- A virtual environment.

## Setup

    git clone https://github.com/XXJanusXX/BioTrace-AI.git
    cd BioTrace-AI
    python -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    python -m pip install -e ".[dev,app,science]"

For a runtime-only installation, use:

    python -m pip install -e ".[app,science]"

The `app` extra installs Streamlit and the application dependencies. The `science`
extra installs RDKit and scikit-learn for molecular processing and model evaluation.
The `dev` extra installs pytest, coverage, Ruff and mypy. CI installs all three extras
so it validates both the scientific modules and the actual application runtime.

## Run the application

    streamlit run frontend/Home.py

The Evidence Passport verifier is available from the Streamlit page navigation after
starting the application. It verifies the manifest digest and report digest; if the
original source CSV is supplied, it also verifies the input-file digest.

## Quality checks

    ruff check .
    ruff format --check .
    pytest --cov=biotrace --cov-report=term-missing

Do not add credentials to source control. Use environment variables or the hosting
provider's secret-management facility.

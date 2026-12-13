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

RDKit and scikit-learn are required for the molecular demonstrator. The optional
science extra installs both. The application can be inspected without running
the scientific workflow if those dependencies are unavailable.

## Run the application

    streamlit run frontend/Home.py

## Quality checks

    ruff check .
    ruff format --check .
    pytest --cov=biotrace --cov-report=term-missing

Do not add credentials to source control. Use environment variables or the hosting
provider's secret-management facility.

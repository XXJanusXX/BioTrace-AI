# Development

## Requirements

- Python 3.11 or later.
- Git.
- A virtual environment.

## Setup

```bash
git clone https://github.com/XXJanusXX/BioTrace-AI.git
cd BioTrace-AI
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev,app]"
```

Install the optional scientific dependencies when beginning molecular modelling:

```bash
python -m pip install -e ".[science]"
```

## Quality checks

```bash
ruff check .
ruff format --check .
pytest --cov=biotrace --cov-report=term-missing
```

## Streamlit local run

```bash
streamlit run frontend/Home.py
```

Do not add credentials to source control. Use environment variables or the hosting provider's secret-management facility.

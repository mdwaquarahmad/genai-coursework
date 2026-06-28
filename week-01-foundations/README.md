# Week 1: Foundations, a Typed LLM Client and Model Comparison

Phase 1, Week 1 of the Production GenAI Engineering Program. The concepts behind this
assignment (tokens, context windows, decoding, the model landscape, cost and latency) are
in the Phase 1 Guide, Week 1. This folder is where you build the thing.

## What you build

1. A small, typed Python client that wraps both OpenAI and Anthropic behind one interface,
   streams responses, and logs tokens, latency, and cost for every call.
2. A model comparison that sends one prompt to three models and tabulates the results.

Start from `Week_1_Assignment.ipynb` in this folder. It has the scaffold and the TODOs.

## Setup

```bash
# from the repo root
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install ruff pytest                              # dev tools

cp .env.example .env                                 # then put your keys in .env
```

Open the notebook with Jupyter or VS Code and work top to bottom.

## What to submit

Refactor the working client out of the notebook into modules so CI can test it:

- `week-01-foundations/client.py`: the typed client (`ChatResult`, `cost_usd`, `complete`, `stream`, `compare`).
- `week-01-foundations/test_client.py`: your tests (the offline ones must pass).
- Keep the comparison in the notebook, and write a short section on what you found.
- A short `README` note here on what you built and what the comparison showed.

## Definition of done

- The client returns a typed `ChatResult` with text, tokens, latency, and cost.
- The comparison runs over three models and prints a clean table.
- `ruff check .` is clean and `pytest` passes locally.
- No secrets committed (`.env` is gitignored).

## How to submit

```bash
git checkout main && git pull
git checkout -b week-01-foundations
# build, commit as you go...
git push -u origin week-01-foundations
```

Then open a pull request using the template. CI runs `ruff` and `pytest`; the instructor
reviews against the rubric before it merges. Full step-by-step is in the GitHub Workflow Guide.

## How it is graded

| Dimension | Weight |
| --- | --- |
| Code quality and typing | 30% |
| Correctness and tests | 30% |
| Cost and latency analysis | 25% |
| README and reproducibility | 15% |

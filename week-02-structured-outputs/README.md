# Week 2: Prompt Engineering and Structured Outputs

Phase 1, Week 2 of the Production GenAI Engineering Program. The concepts (prompting, the three
levels of structured output, schema-first design, evaluation) are in the Phase 1 Guide, Week 2.
This folder is where you build the extractor.

## What you build

1. A structured-output extractor that turns messy text into a validated pydantic model using native
   structured outputs, with a validate-then-retry safety net.
2. A small evaluation over a labelled set that reports field-level accuracy.

Start from `Week_2_Assignment.ipynb` in this folder. It has the scaffold and the TODOs.

## Setup

```bash
# from the repo root
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install ruff pytest                              # dev tools

cp .env.example .env                                 # then put your keys in .env
```

## What to submit

Refactor the working code out of the notebook into modules so CI can test it:

- `week-02-structured-outputs/extractor.py`: the pydantic model and `extract_event`.
- `week-02-structured-outputs/prompts/`: your prompts, in versioned files (not inline).
- `week-02-structured-outputs/test_extractor.py`: your tests (the offline ones must pass).
- Keep the eval here, and note in the README what accuracy you measured.

## Definition of done

- `extract_event(text)` returns a validated `Event`, retrying once on a validation error.
- Prompts live in files and are referenced by version.
- The eval runs over the labelled set and prints a field-level accuracy.
- `ruff check .` is clean and `pytest` passes locally. No secrets committed (`.env` is gitignored).

## How to submit

```bash
git checkout main && git pull
git checkout -b week-02-structured-outputs
# build, commit as you go...
git push -u origin week-02-structured-outputs
```

Then open a pull request using the template. CI runs `ruff` and `pytest`; the instructor reviews
against the rubric before it merges. Full step-by-step is in the GitHub Workflow Guide.

## How it is graded

| Dimension | Weight |
| --- | --- |
| Correct and validated extraction | 30% |
| Schema and prompt design | 25% |
| Honest evaluation | 20% |
| Code quality and tests | 15% |
| README | 10% |

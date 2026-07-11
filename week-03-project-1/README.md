# Project 1: Tool-Calling Assistant (Starter)

Production GenAI Engineering Program - Phase 1 - Project 1

A starter for your first deployed LLM app: an assistant that calls tools (a calculator and a word
counter) to answer questions. The full brief, requirements, and rubric are in the **Phase 1 Guide,
Project 1 Specification**.

## What you build (the TODOs)

1. `agent.py` - implement `run_agent()`, the tool-calling loop (the comments sketch it out).
2. `tools.py` - add at least one more useful tool and its schema.
3. Deploy the app publicly and add the live URL below.
4. Add basic logging (tokens, latency, cost) and a couple more tests.

## Run locally

    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env        # then add your keys
    streamlit run app.py        # the app runs even before the loop is done
    pytest                      # runs the tool tests

## Deploy

- **Streamlit Community Cloud:** connect the `genai-coursework` repo, set the main file path to
  `week-03-project-1/app.py`, and add `OPENAI_API_KEY` (and `ANTHROPIC_API_KEY`) as Secrets in the app
  settings. Never commit your `.env`.
- **Live URL:** TODO - add your deployed link here.

## How to submit

    git checkout main && git pull
    git checkout -b week-03-project-1
    # complete the loop, add a tool, deploy...
    git push -u origin week-03-project-1

Open a pull request using the template. CI runs `ruff` and `pytest`. Done means a working live URL in
this README and a five-minute demo, not just a green PR.

## Definition of done

See the Phase 1 Guide, Project 1 Specification. In short: the loop works, the app is deployed and runs
from a clean clone, tests pass in CI, no secrets are committed, the README is complete, and you can
demo it in five minutes.

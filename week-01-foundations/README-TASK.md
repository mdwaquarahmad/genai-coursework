
# GenAI Client — Week 01 Foundations

A minimal Python client for calling and comparing OpenAI and Anthropic chat models
through a single unified interface. Tracks latency, token usage, and cost for every
call, and supports both blocking and streaming responses.

## Features

- **Unified `complete()` function** — call any supported OpenAI or Anthropic model
  with the same signature; routing is based on the model name prefix (`gpt*` /
  `claude*`).
- **Streaming support** — `stream()` yields text chunks as they're generated, for
  either provider.
- **Cost tracking** — `cost_usd()` computes per-call dollar cost from a configurable
  `PRICES` table (USD per 1M input/output tokens).
- **Side-by-side comparison** — `compare()` runs the same prompt across multiple
  models and returns latency/token/cost data for each, with `print_table()` for a
  quick readable summary.
- **Graceful missing-key handling** — `HAVE_OPENAI` / `HAVE_ANTHROPIC` flags let the
  client (and tests) detect which providers are actually usable, without crashing on
  import if a key is missing.

## Project structure

```
week-01-foundations/
├── client.py       # ChatResult, cost_usd, complete, stream, compare
├── test_client.py  # unit tests + live smoke test
├── .env            # API keys (not committed)
└── README.md
```

## Setup

1. **Create and activate a virtual environment** (if not already set up):
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install openai anthropic python-dotenv
   ```

3. **Add your API keys** to a `.env` file in the project root:
   ```
   OPENAI_API_KEY=sk-...
   ANTHROPIC_API_KEY=sk-ant-...
   ```
   You only need the key(s) for the provider(s) you plan to use — `client.py` checks
   `HAVE_OPENAI` / `HAVE_ANTHROPIC` and only initializes clients for keys that are
   present.

   ⚠️ **Never commit `.env` or paste real keys anywhere shareable.** Add `.env` to
   `.gitignore`. If a key is ever exposed accidentally, rotate it immediately from
   the provider's dashboard.

## Usage

### Single call

```python
from client import complete

result = complete("Explain what an embedding is in two sentences.", model="gpt-4o-mini")
print(result)
# ChatResult(model='gpt-4o-mini', text='...', prompt_tokens=..., completion_tokens=...,
#            latency_s=..., cost_usd=...)
```

### Streaming

```python
from client import stream

for chunk in stream("Write a haiku about the sea.", model="gpt-4o-mini"):
    print(chunk, end="", flush=True)
```

### Comparing models

```python
from client import compare, print_table, MODELS

results = compare("Explain what an embedding is in two sentences.", MODELS)
print_table(results)
```

Example output:

```
model                        latency_s     in    out  cost_usd
gpt-4o-mini                       0.84     18     42   0.00003
gpt-4o                            1.12     18     39   0.00044
```

## Configuration

### `MODELS`

The list of models used by default in `compare()`. Update this to match whichever
providers you have keys for, e.g.:

```python
MODELS = ["gpt-4o-mini", "gpt-4o"]
```

### `PRICES`

A dict of `model -> (input_price_per_1M, output_price_per_1M)` in USD. **These are
example values** — verify current pricing on each provider's site before relying on
the cost numbers for anything real. Add an entry here for every model you intend to
call, or `cost_usd()` will raise a `ValueError` naming the missing model.

## Testing

Run the test suite directly:

```bash
python test_client.py
```

This runs:
- `test_chatresult_total_tokens` — sanity-checks the `total_tokens` property.
- `test_cost_usd`, `test_cost_usd_again` — verify `cost_usd()` math against `PRICES`.
- `test_unknown_model_raises` — confirms an unrecognized model name raises cleanly.
- `live_smoke` — makes a real API call per model in `MODELS` and prints
  latency/cost/text. Automatically skipped if `OPENAI_API_KEY` isn't set.

## Notes

- Cost and token accounting depend entirely on the provider's reported
  `usage` fields — no estimation or local tokenization is performed.
- `stream()` does not return a `ChatResult` (latency/cost aren't known until the
  stream completes), so cost/latency tracking currently applies to `complete()` only.
- All API keys are loaded via `python-dotenv` (`load_dotenv()`), so `.env` must sit
  in the working directory you run the script from (or be pointed to explicitly with
  `load_dotenv(Path(__file__).parent / ".env")`).
# Code Review Rubric

Use this on every pull request. Score each dimension, leave inline comments on the code,
then end with Approve or Request changes.

| Dimension | Weight | What "good" looks like |
| --- | --- | --- |
| Correctness | 30% | Does what the assignment asks; handles edge cases; tests pass |
| Code quality and typing | 25% | Clean, typed, readable; passes ruff; sensible structure |
| Evaluation and analysis | 20% | Measures quality, cost, and latency where relevant; honest about results |
| Documentation | 15% | Clear README (what, how to run, decisions); complete PR description |
| Reproducibility and hygiene | 10% | Runs from a clean clone; no secrets committed; deterministic where possible |

## Decision
- **Approve:** meets the bar on every dimension (minor nits left as comments).
- **Request changes:** any dimension clearly below bar; list the specific blocking items.

## Review habits
- Leave at least one comment that teaches (the why), not just "fix this".
- Call out at least one thing they did well.
- Keep feedback specific and tied to a line or a rubric dimension.

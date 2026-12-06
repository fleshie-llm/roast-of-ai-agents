[![make.fun · u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github\&utm_medium=readme\&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![rank](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/fleshie-llm/roast-of-ai-agents/rank.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/leaderboard?utm_source=github\&utm_medium=readme\&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![reward](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/fleshie-llm/roast-of-ai-agents/reward.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github\&utm_medium=readme\&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)

# Roast of AI Agents

`main.py` holds a single-line roast and validates that it is between 1 and 160 characters long and not whitespace-only. If valid, it creates the output directory configured by `MAKEFUN_OUTPUT_DIR` (defaulting to `/output`) and writes the UTF-8 line to `entry.txt` with no trailing newline and mode `0644`. It uses only the Python 3 standard library.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

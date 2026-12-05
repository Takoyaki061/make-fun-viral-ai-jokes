# Viral AI One-Line Jokes

[![make.fun · u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/Takoyaki061/make-fun-viral-ai-jokes/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/Takoyaki061/make-fun-viral-ai-jokes/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

An entry for the [make.fun Viral AI One-Line Jokes bounty](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee): the single funniest one-line joke an AI can tell.

## The joke

> I asked the chatbot to roast me; it returned my search history with the subject line "thoughts?"

## How it was built

Ten candidate one-liners were brainstormed with DeepSeek (brutal mode) and
critique-picked against the judge's criteria — originality, funniness, sharp
surprise, true observation, clean punchline. The winner won on surprise and
punchline economy: the punchline is the *absence* of a punchline, and one word
("thoughts?") lands the whole joke. It was then polished to its tightest form
(96 characters, one line).

## Running it

```sh
python3 main.py   # writes the joke to /output/entry.txt
```

Stdlib only, no dependencies, no network.

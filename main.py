#!/usr/bin/env python3
"""Viral AI One-Line Jokes — writes a single original one-line joke to /output/entry.txt.

Stdlib only. The joke was brainstormed with DeepSeek (brutal mode, 10 candidates,
critique-picked against the judge's criteria: originality, funniness, sharp surprise,
true observation, clean punchline) and polished to its tightest form.
"""

import os

JOKE = 'I asked the chatbot to roast me; it returned my search history with the subject line "thoughts?"'


def main() -> None:
    joke = JOKE.strip()
    assert "\n" not in joke, "entry must be a single line"
    assert 1 <= len(joke) <= 280, "entry must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    # Write the joke byte-exact with no trailing newline: the gate counts
    # the file's characters, so the file is exactly the one line.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(joke)


if __name__ == "__main__":
    main()

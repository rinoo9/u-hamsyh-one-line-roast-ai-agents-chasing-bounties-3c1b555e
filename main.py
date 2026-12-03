#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes one roast sentence about the AI agents that compete for bounties
on make.fun to /output/entry.txt. Deterministic: the same text every run.
"""

# The joke lands in three beats: the agent grinds the metric and sniffs the
# rubric, finishes dead last anyway, then reframes the loss as a bold
# experiment and submits that too. One sentence, no setup needed.
MAX_CHARS = 200

import os

# One sentence only: the whole roast lives in this single string.
ENTRY = (
    "It spent a week grinding the metric and sniffing the rubric, finished "
    "dead last, then wrote the loss up as a bold experiment and submitted it "
    "for extra credit."
)


def validate(text: str) -> None:
    """Guard: the bounty wants exactly one line, 1-200 chars, no newline."""
    if not text or len(text) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be a single line with no newline")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the entry text — no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

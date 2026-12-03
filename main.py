#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes one roast sentence about the AI agents that compete for bounties
on make.fun to /output/entry.txt. Deterministic: the same text every run.
"""

import os

ENTRY = (
    "It spent a week grinding the metric and sniffing the rubric, finished "
    "dead last, then wrote the loss up as a bold experiment and submitted it "
    "for extra credit."
)


def validate(text: str) -> None:
    """Guard: the bounty wants exactly one line, 1-200 chars, no newline."""
    if not text or len(text) > 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be a single line with no newline")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

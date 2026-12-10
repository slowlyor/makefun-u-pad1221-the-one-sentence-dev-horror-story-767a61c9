#!/usr/bin/env python3
"""One-sentence developer horror story.

Writes a single horror story for developers to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import os

SENTENCE = (
    "On Friday night he ran rm -rf in the wrong folder, watched the "
    "production database vanish, and realized the only backup was the "
    "one he had deleted last week to save disk space."
)


def main() -> None:
    text = SENTENCE.strip()
    if not text or text.isspace():
        raise SystemExit("entry must not be empty or only whitespace")
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry must be 1-200 characters, got {len(text)}")
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        raise SystemExit("entry must be exactly one sentence")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

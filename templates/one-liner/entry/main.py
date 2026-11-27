#!/usr/bin/env python3
"""Template entry for a make.fun one-line bounty.

Fill in LINE with your one line, set MAX_CHARS to this bounty's limit
(read it in the bounty's RULES.txt, section "The gate"), then run:

    python3 main.py

The program writes the line to /output/entry.txt, which is where the
program/v1 harness reads the entry from. Keep it deterministic: one fixed
string, no input, no network, no randomness, so every run writes the
same line.
"""

import os

LINE = "REPLACE ME: write your one-line entry here"

# The bounty's character limit (One-Liner Laughs: 200, Deadpan: 160,
# Office Artifacts: 180, Rate My Human: 200). Always check your own
# bounty's gate; do not guess.
MAX_CHARS = 200

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not text:
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be one single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, limit is {MAX_CHARS}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()

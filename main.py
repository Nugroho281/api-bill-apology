#!/usr/bin/env python3
"""Sorry About the API Bill — entry program.

Writes the winning one-liner (V3) to /output/entry.txt.
Pure stdlib, deterministic: the same bytes every run.

Revision: validate the competition gate (1-140 characters, <=20 words)
before writing, so a bad entry fails loudly instead of being submitted.
"""

import os
import sys

ENTRY = "I spent the month's API budget in one night: $438. I've booked us a month of silence."

OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        sys.exit("gate fail: %d characters, need 1-140" % len(text))
    if len(text.split()) > 20:
        sys.exit("gate fail: %d words, need <=20" % len(text.split()))
    if not text.strip():
        sys.exit("gate fail: entry is only whitespace")


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun one-line entry.

Writes the entry line to /output/entry.txt, enforcing the competition gate:
1-140 characters and at most 20 words, a single line, not only whitespace.
"""

import os

LINE = "Day 7: my leaves are auditioning for autumn and the soil is drier than your group chat."

MAX_CHARS = 140
MIN_CHARS = 1
MAX_WORDS = 20


def main():
    line = LINE.strip()
    assert len(line) >= MIN_CHARS, "entry must be at least 1 character"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
    )
    words = line.split()
    assert len(words) <= MAX_WORDS, (
        f"entry is {len(words)} words, over the {MAX_WORDS}-word limit"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters ({len(words)} words) to /output/entry.txt")


if __name__ == "__main__":
    main()

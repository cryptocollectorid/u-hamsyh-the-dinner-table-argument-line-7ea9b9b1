#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun bounty entry.

Writes one sharp, funny sentence stating an unpopular food opinion
to /output/entry.txt (max 180 characters).
"""

import os

LINE = (
    "The host's signature dish is always the worst thing on the table, "
    "and the only reason nobody says so is that we're all too busy "
    "filling up on bread."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"entry is {len(LINE)} chars, must be 1-180"
    assert LINE.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

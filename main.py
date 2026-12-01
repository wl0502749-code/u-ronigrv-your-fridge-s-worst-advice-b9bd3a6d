#!/usr/bin/env python3
"""Your Fridge's Worst Advice.

Writes one line of terrible advice from a smart fridge to its owner
into /output/entry.txt (UTF-8, one line, 1-280 characters).
"""

import os

ENTRY = (
    "I set the crisper drawer to museum mode \u2014 those carrots "
    "aren't rotten, they're vintage now, and vintage sells for "
    "twice the price."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

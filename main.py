#!/usr/bin/env python3
"""The Funniest Deadline Excuse - make.fun bounty entry.

Writes one line to /output/entry.txt: the funniest excuse a human
gives for missing a deadline. Pure standard library, deterministic:
every run writes the exact same 98-character line.
"""
import os

ENTRY = "My Wi-Fi died, my hotspot died, and the cafe Wi-Fi demanded a croissant before it would let me in."


def main() -> None:
    # The sealed gate accepts 1-120 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, must be 1-120"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

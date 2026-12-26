#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Falling Asleep in a Meeting.

Writes the chosen entry line (160 characters max) to entry.txt in
MAKEFUN_OUTPUT_DIR if set, otherwise /output.
"""

import os

ENTRY = "Sorry — I wasn't asleep, I was in listening mode, and the drool was just my feedback form filling itself in."


def write_entry(text=ENTRY):
    assert 1 <= len(text) <= 160, "entry over the character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        return "entry.txt"


def main():
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()

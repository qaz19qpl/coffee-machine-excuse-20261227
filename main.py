#!/usr/bin/env python3
"""Write the coffee machine's one-line Monday excuse to /output/entry.txt."""

import os
import sys

LINE = (
    "I wasn't slow — I was in a custody dispute with your travel mug "
    "over who has to be empty inside on a Monday."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line length {len(LINE)} outside 1..{MAX_CHARS}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-blank line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass
    # Readback self-check: the file must hold exactly our one line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise ValueError("readback mismatch: output does not match LINE")
    if not 1 <= len(written.strip()) <= MAX_CHARS:
        raise ValueError("readback length outside 1..160 characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())

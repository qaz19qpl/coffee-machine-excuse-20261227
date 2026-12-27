"""Write a one-line excuse from a slow Monday coffee machine.

The grader runs this file with no network and a writable output
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output).
The entry is a single funny line, kept well under 180 characters,
written to entry.txt inside that directory.
"""

import os
import sys

EXCUSE = (
    "I'm not slow; it's Monday, I'm buffering at 2%, and the beans "
    "won't start work until someone brings them coffee."
)

MAX_CHARS = 180


def output_dir() -> str:
    """Return the directory the entry file belongs in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    line = EXCUSE.strip()
    if "\n" in line or "\r" in line:
        print("excuse must be one line", file=sys.stderr)
        return 1
    if not line or len(line) > MAX_CHARS:
        print("excuse length out of range", file=sys.stderr)
        return 1
    lowered = line.lower()
    for needed in ("monday", "slow", "beans"):
        if needed not in lowered:
            print(f"excuse is missing {needed!r}", file=sys.stderr)
            return 1

    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")

    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # The grader reads /output as another user, so keep the file
    # world-readable. The output directory itself is never chmodded.
    os.chmod(target, 0o644)

    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()

    if written != line + "\n":
        print("entry.txt did not round-trip", file=sys.stderr)
        return 1

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

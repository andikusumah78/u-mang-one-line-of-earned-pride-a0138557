#!/usr/bin/env python3
"""One Line of Earned Pride — make.fun entry.

A small program that writes one quiet, earned moment of pride to
/output/entry.txt: a boy, three summers of work, and a fish heavier
than he is.

The gate wants UTF-8 text of 1 to 240 characters, not only
whitespace. The line is fixed, so every run writes byte-identical
output: no randomness, no clock, no network, pure stdlib.

How it works: ENTRY_LINE holds the line. validate() checks it
against the gate — one single line, 1 to 240 characters, not
blank. destination() picks the output directory from
MAKEFUN_OUTPUT_DIR (default "/output"). write_line() writes the
line and reads it back to prove the file on disk is exactly the
line that was validated.
"""

from pathlib import Path

import os
import sys

ENTRY_LINE = (
    "After three summers mending nets beside his father, "
    "twelve-year-old Bayu hauled in a tuna heavier than himself "
    "and carried it home on his own shoulders."
)

LIMIT = 240


def validate(line):
    """Check the line against the gate: 1-240 chars, not blank."""
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no line breaks")
    if len(line) > LIMIT:
        raise ValueError("line is %d chars, over the %d limit" % (len(line), LIMIT))
    line.encode("utf-8")
    return line


def destination():
    """Return the output directory: MAKEFUN_OUTPUT_DIR, or "/output"."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_line(line, out_dir):
    """Write line to entry.txt in out_dir, then read it back."""
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(line, encoding="utf-8", newline="\n")
    if path.read_text(encoding="utf-8") != line:
        raise ValueError("read-back mismatch: entry.txt differs from the line")
    return path


def main():
    line = validate(ENTRY_LINE)
    path = write_line(line, destination())
    print("wrote %d chars to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

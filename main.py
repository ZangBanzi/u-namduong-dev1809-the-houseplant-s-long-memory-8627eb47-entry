#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes the plant's one-line note to entry.txt in the output
directory. The gate accepts 1 to 200 characters; outside
the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Polite on the surface, cutting underneath: the plant has
# kept a ledger of dry Tuesdays, grew a leaf anyway, and
# still will not put its owner first in line for it.
LINE = (
    "No rush on the water - I've kept every dry Tuesday since "
    "March, and the new leaf I grew anyway has your name on "
    "the waiting list."
)

# Gate limit from the kit rules: one line, 200 characters.
LIMIT = 200


def main() -> None:
    """Validate the note, then write it with a trailing newline."""
    if not LINE.strip() or "\n" in LINE:
        raise ValueError("entry must be one non-empty line")
    if len(LINE) > LIMIT:
        raise ValueError(f"entry is {len(LINE)} chars, limit is {LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()

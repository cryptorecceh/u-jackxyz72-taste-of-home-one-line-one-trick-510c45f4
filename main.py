#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — one home recipe line.

The dish is opor ayam, chicken braised in a pale, spiced coconut gravy.
The one trick is the candlenuts: toast them until they smell like
popcorn — that is the exact doneness cue — then grind them with a pinch
of sugar. Toasted candlenut is what makes the gravy silky and golden
instead of thin, and one spoonful of it over the chicken is instant
Lebaran: shoes off at auntie's house, nobody pretending to be formal.

Pure Python standard library. Writes the line to entry.txt inside
MAKEFUN_OUTPUT_DIR (the grader sets it to /output), or the current
directory when the variable is unset. `--check` validates the line
against the gate (UTF-8, 1-200 characters, one line, no padding)
without writing anything.
"""

import os
import sys

LINE = (
    "Opor ayam tastes like home when candlenuts toast till they smell "
    "like popcorn, ground with a pinch of sugar: silky golden gravy "
    "clinging to the chicken — instant Lebaran, shoes off at auntie's."
)

DISH = "Opor ayam"
TRICK_MARKERS = ("candlenuts toast", "smell like popcorn", "pinch of sugar")
MAX_CHARS = 200


def check(line):
    """Return a list of gate problems; empty means the line is valid."""
    problems = []
    if not 1 <= len(line) <= MAX_CHARS:
        problems.append(f"length {len(line)} outside 1-{MAX_CHARS}")
    if line != line.strip():
        problems.append("leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("not a single line")
    if not line.strip():
        problems.append("only whitespace")
    if DISH not in line:
        problems.append("dish not named")
    for marker in TRICK_MARKERS:
        if marker not in line:
            problems.append(f"trick marker missing: {marker}")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not encodable as UTF-8")
    return problems


def main(argv):
    if argv == ["--check"]:
        problems = check(LINE)
        if problems:
            print("FAIL:", "; ".join(problems))
            return 1
        print(f"OK {len(LINE)} chars, {len(LINE.encode('utf-8'))} bytes")
        print(LINE)
        return 0
    if argv:
        print("usage: main.py [--check]", file=sys.stderr)
        return 2
    problems = check(LINE)
    if problems:
        print("FAIL:", "; ".join(problems), file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

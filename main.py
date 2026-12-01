#!/usr/bin/env python3
"""Write the competition artifact: one line, one star rating, one human reviewed.

The line lives next to this file in entry.txt so the text can be edited without
touching the program. Output is byte-identical on every run.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def main():
    with open(SOURCE, "r", encoding="utf-8") as handle:
        line = handle.read().strip()
    if not 1 <= len(line) <= 140:
        raise SystemExit("entry must be 1-140 characters, got %d" % len(line))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")

    print("%s (%d characters)" % (target, len(line)), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

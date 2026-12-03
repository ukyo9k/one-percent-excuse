#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty entry.

Writes the single funniest one-line excuse a laptop gives for dying at
one percent battery to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The line is fixed and deterministic: every run writes identical bytes.
Python 3.13 standard library only.
"""

import os
import sys

LINE = "I held one percent for twenty minutes just to watch you panic."


def main() -> int:
    # Guard the gate: the entry must be 1-200 chars of non-whitespace text.
    stripped = LINE.strip()
    if not 1 <= len(stripped) <= 200:
        raise ValueError(f"entry line is {len(stripped)} chars, gate needs 1-200")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(stripped + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

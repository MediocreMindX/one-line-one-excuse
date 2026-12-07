#!/usr/bin/env python3
"""One Line, One Excuse: one funny sentence excusing another delay at a game studio.

Writes the line to /output/entry.txt, exactly as the judge reads it.
Python 3 standard library only, deterministic: the same bytes on every run.
Usage: python3 main.py [output_path]   (default: /output/entry.txt)
"""

import os
import sys

LINE = "We delayed the game again because the NPCs unionized, went on strike, and honestly, after reading their demands, management agrees with them."


def main(argv):
    # Gate check, from the kit rules: /output/entry.txt must be UTF-8
    # text of 1 to 200 characters, not only whitespace, one sentence.
    if not 1 <= len(LINE) <= 200:
        raise ValueError("line must be 1-200 characters, got %d" % len(LINE))
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if LINE.count(".") != 1:
        raise ValueError("line must be a single sentence")
    if not LINE.endswith("."):
        raise ValueError("line must end with a single period")
    if "  " in LINE:
        raise ValueError("line must not contain double spaces")
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

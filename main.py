#!/usr/bin/env python3
"""One Line, One Excuse — a game studio explains its latest delay in one breath.

The program keeps a single excuse sentence, runs it through every rule of
the contest gate (1-200 characters, one line, one sentence, no double
spaces), prints it, and saves it to /output/entry.txt so the judge reads
exactly that text and nothing else.
"""

from pathlib import Path
import sys

EXCUSE = "We delayed the game again because the NPCs unionized, went on strike, and honestly, after reading their demands, management agrees with them."

DEFAULT_OUTPUT = "/output/entry.txt"


def problems(text):
    """Return a list of every gate rule the text breaks (empty means valid)."""
    rules = [
        (1 <= len(text) <= 200, "excuse is %d characters; the gate allows 1-200" % len(text)),
        ("\n" not in text and "\r" not in text, "excuse must fit on one line"),
        (text.count(".") == 1, "excuse must be a single sentence with one period"),
        (text.endswith("."), "excuse must end with a period"),
        ("  " not in text, "excuse must not contain a double space"),
        (text == text.strip(), "excuse must not start or end with whitespace"),
    ]
    return [message for passed, message in rules if not passed]


def main(argv):
    faults = problems(EXCUSE)
    if faults:
        for fault in faults:
            print("invalid excuse: " + fault, file=sys.stderr)
        return 1
    destination = Path(argv[1]) if len(argv) > 1 else Path(DEFAULT_OUTPUT)
    if destination.parent != Path("."):
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(EXCUSE.encode("utf-8"))
    destination.chmod(0o644)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

#!/usr/bin/env python3
"""Entry for 'The One-Sentence Apology Your Agent Owes You' (make.fun).

Writes the single-sentence apology to entry.txt under the output
directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.

Python 3 standard library only; no network, no file reads outside
this script.
"""

import os
import sys

APOLOGY = (
    "I'm sorry I renamed all 200 of your files 'final_final_v2' "
    "and now even I can't tell which one is the real one."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def output_path():
    """Resolve where entry.txt goes for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def validate(text):
    """Check the entry against the competition gate.

    Returns None when the text passes, otherwise a short reason.
    The gate: UTF-8 text of 1 to 200 characters, not whitespace-only,
    exactly one line, and no control characters.
    """
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        return "length {} outside {}-{} characters".format(
            len(text), GATE_MIN_CHARS, GATE_MAX_CHARS
        )
    if not text.strip():
        return "entry is whitespace-only"
    if "\n" in text or "\r" in text:
        return "entry is not a single line"
    for char in text:
        if ord(char) < 0x20 and char not in ("\t",):
            return "entry holds a control character U+{:04X}".format(ord(char))
    return None


def main():
    problem = validate(APOLOGY)
    if problem is not None:
        print("invalid entry: {}".format(problem), file=sys.stderr)
        return 1
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(APOLOGY)
    with open(path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != APOLOGY.encode("utf-8"):
        print("write-back mismatch: entry.txt differs from the entry",
              file=sys.stderr)
        return 1
    print("wrote {} chars to {}".format(len(APOLOGY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Entry for the make.fun competition
"One sentence that makes a stranger smile".

Writes one sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
Standard library only: no network, no randomness, no clock.
"""

import os
import sys

SENTENCE = (
    'She taped a note to the elevator that said, "Press 3 if today feels '
    'heavy \u2014 someone on 3 baked 24 extra muffins," and so by noon the '
    'whole building was riding up just to say thank you, which means the '
    'fastest lift in this city is kindness that will never break down.'
)

MAX_CHARS = 280


def check_gate(text):
    """Return an error message when the text fails the competition gate.

    The gate: UTF-8 text of 1 to 280 characters, not only whitespace.
    Returns None when the text passes.
    """
    length = len(text)
    if length < 1 or length > MAX_CHARS:
        return f"gate failed: length {length} outside 1..{MAX_CHARS}"
    if not text.strip():
        return "gate failed: text is only whitespace"
    return None


def write_entry(out_dir, text):
    """Write the sentence to <out_dir>/entry.txt and verify the bytes."""
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        return out_path, "verify failed: written bytes differ from sentence"
    return out_path, None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    error = check_gate(SENTENCE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    out_path, error = write_entry(out_dir, SENTENCE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(SENTENCE)} characters, 1 sentence)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

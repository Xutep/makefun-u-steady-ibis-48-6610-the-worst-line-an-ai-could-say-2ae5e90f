#!/usr/bin/env python3
"""The Worst Line an AI Could Say.

Writes one pickup line -- the worst one an AI could plausibly deliver --
to /output/entry.txt. Deterministic: no randomness, no clock, no network,
no input. The same bytes come out on every run.

The line is flat, over-helpful and faintly ominous, the way a machine
trying to charm a person would sound: it has run the numbers, it knows
the odds, and it asks anyway.
"""

import os
import sys

# The line. 100 characters, one sentence each for the setup, the failure,
# and the ask. Nothing here is random: the joke is that the machine did
# the maths and still went ahead.
LINE = (
    "I have run 4,000 simulations of us dating. "
    "In 3,999 of them you block me. "
    "Shall we try the last one?"
)

MAX_CHARS = 140


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(
            "entry must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)),
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry must not be only white space", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Read back and verify: the entry must be byte-identical to what we
    # intended, so a silent write failure can never ship a wrong line.
    with open(path, "r", encoding="utf-8", newline="\n") as fh:
        written = fh.read()
    if written != text + "\n":
        print("verification failed: written bytes differ", file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

A tiny program that writes exactly one joke to /output/entry.txt: a
single line of dialogue in the voice of a GPS unit speaking to a
driver who is completely lost. The unit stays calm, helpful and
cheerful — even though it has no idea where anyone is.
"""

import os
import sys

# The joke. One spoken line, in the GPS unit's own calm and helpful
# register: it knows there is no road ahead — and no road behind
# either — so it cheerfully proposes committing to the turn anyway.
# No "recalculating" here; the confidence is the punchline.
LINE = (
    "In 500 feet, turn left. There is no road there, but there is "
    "also no road where you are now, so let us commit to this "
    "together, bravely, at forty miles an hour."
)


def output_path():
    """Return the path of entry.txt, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    """Print the line, then write it to /output/entry.txt."""
    path = output_path()

    print(LINE)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

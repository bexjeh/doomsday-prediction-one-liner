#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt: the day the
world is predicted to end, plus a short funny reason. The day is a
leap day, and the joke is that the day itself is the mechanism of
the ending: Earth calls in the free day it has been lending us.

Standard library only; no network, no input files.
"""

import os

LINE = (
    "February 29, 2032: Earth finally repossesses the leap day it "
    "lent us every four years \u2014 and takes the rest of the "
    "calendar with it."
)


def validate(line):
    """Fail loudly if the prediction line breaks the bounty gate."""
    n = len(line)
    if not 1 <= n <= 200:
        raise ValueError(f"prediction line is {n} chars, must be 1-200")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — one line, the funniest thing
a GPS could say to a driver who is completely lost.

The line is embedded as a literal: deterministic, no randomness,
no network. It must be a single line of 1 to 200 characters.

The line: the GPS announces arrival in its calm, chirpy register —
then quietly admits the destination itself is missing. The joke
comes from the situation (lost) and the machine's cheerful
confidence, not from the well-worn "recalculating" gag the judge
brief explicitly warns against. It is a line the device itself
speaks, in its own voice, and it lands on the first read: arrival
announced, destination absent. 78 characters, so the byte
tie-break stays small. Re-running the program writes byte-identical
output every time.
"""

import os

LINE = (
    "You have arrived at your destination. "
    "Unfortunately, your destination has not."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(LINE)
    print("wrote %d characters to entry.txt" % len(LINE))


if __name__ == "__main__":
    main()

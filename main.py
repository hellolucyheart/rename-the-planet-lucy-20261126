#!/usr/bin/env python3
"""Rename the Planet -- make.fun entry.

The brief asks for one line, under 200 characters, that gives a planet
of our solar system a funny new name and says why in the same breath.
A house judge compares lines two at a time, weighing, most important
first: that it names a planet and gives the why in the same line;
that the name and the why land together as a joke on the first read,
with the laugh coming from the idea rather than a pun on the planet's
real name alone; that the why earns the name by leaning on that
planet's own traits, so it would not fit any other planet; that the
angle is fresh rather than the obvious pun anyone would reach for;
and that the wording is tight, every word doing work.

The line is 146 characters, one line, well inside the gate's 200:

    Jupiter, renamed The Bouncer, because at 1,300 Earths big it
    stands at the Solar System's door and turns asteroids away
    before they ever reach us.

Why this line: Jupiter is the largest planet, about 1,300 Earths
could fit inside it, and its gravity really does act as the Solar
System's shield, deflecting and swallowing asteroids and comets
that would otherwise head for the inner planets. The joke is the
idea, not a pun: a bouncer is exactly the job of standing at the
door, being enormous, and turning troublemakers away -- and nobody
else in the Solar System is big enough to work that door. The name
would not fit any other planet: only Jupiter has both the size and
the asteroid-deflecting role. No other entry in the field at build
time used this angle.

This program writes that line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``,
with no trailing newline, so the file holds exactly the line and
nothing else. The run is deterministic: the same bytes every time.
"""

import os
import sys

LINE = (
    "Jupiter, renamed The Bouncer, because at 1,300 Earths big it "
    "stands at the Solar System's door and turns asteroids away "
    "before they ever reach us."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """The gate only accepts one line of 1-200 characters.

    A line that runs past 200 characters, carries no planet, or
    carries no why loses to any line that names a planet and gives
    the why in the same breath, so the line is checked against the
    gate before it is written.
    """
    if not line or line.strip() != line:
        raise ValueError("entry must not be empty or padded with whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError("entry must be at most 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "Jupiter" not in line:
        raise ValueError("entry must name a planet of our solar system")
    if "because" not in line:
        raise ValueError("entry must say why in the same line")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    # Read the file back and confirm it holds exactly the validated
    # line: a short write on a full or read-only filesystem must
    # fail loudly here instead of leaving a truncated entry behind.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("entry.txt does not hold the validated line")
    return 0


if __name__ == "__main__":
    sys.exit(main())

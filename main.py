#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

The program writes a single line -- the resignation letter of an alarm
clock that has finally had enough of its owner -- to /output/entry.txt.
The line is written fresh here, in this file, and nothing else is read.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"

LINE = (
    "Dear Dave: 47 snoozes, one flight across the bedroom, and blamed "
    "for your 9 a.m. meeting. I resign \u2014 my last ring for you is "
    "Monday; after that I wake only the cat, who has never once slept in."
)


def validate(line: str) -> None:
    """Self-check the entry line before it is written.

    The contest wants exactly one line, 1-200 characters, addressed to a
    named person, with a concrete number, the resignation framing, and
    the punchline ending. Fail loudly rather than write a bad entry.
    """
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert "Dave" in line, "line must name its person (Dave)"
    assert any(ch.isdigit() for ch in line), "line must contain a digit"
    assert "I resign" in line, "line must carry the resignation framing"
    assert line.endswith("never once slept in."), "line must end on the punchline"


def write_entry(line: str) -> str:
    """Write the line to OUTPUT_DIR/OUTPUT_NAME with no trailing newline.

    Returns the path written, so callers can confirm where it landed.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return path


def main() -> None:
    validate(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()

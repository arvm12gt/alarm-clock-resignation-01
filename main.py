#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

The program writes a single line -- the resignation letter of an alarm
clock that has finally had enough of its owner -- to /output/entry.txt.
The line is written fresh here, in this file, and nothing else is read.
"""

import os

LINE = (
    "Dear Dave: 47 snoozes, one flight across the bedroom, and blamed "
    "for your 9 a.m. meeting. I resign \u2014 my last ring for you is "
    "Monday; after that I wake only the cat, who has never once slept in."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

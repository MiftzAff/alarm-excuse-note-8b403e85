#!/usr/bin/env python3
"""Writes the alarm clock's excuse note to /output/entry.txt.

One line, in the clock's own voice, owning the blame the way only a
device that rang on time and got snoozed nine times can. The joke is
the reversal: the clock is not apologising, it is filing paperwork.
"""

import os

LINE = (
    "To whom it may concern: I rang at seven, he snoozed me nine times "
    "and promoted the pillow to management — I resign, effective snooze nine."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

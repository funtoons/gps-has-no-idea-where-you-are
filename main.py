#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are - make.fun entry.

Writes exactly one joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt. Deterministic, offline, stdlib only.
"""

import os

LINE = "Continue straight for 12 miles. There is nothing straight ahead for 12 miles. I just wanted company."


def main():
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-200
    # characters, not only whitespace. Fail loudly instead of writing
    # an entry the gate would refuse.
    assert 1 <= len(LINE) <= 200, "entry line outside 1-200 characters"
    assert LINE.strip(), "entry line is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

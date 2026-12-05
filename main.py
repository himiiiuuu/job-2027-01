#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one sharp line about what AI does to a coding agent's job by 2027.
Stdlib only. The line is written in this file, in my own words.
"""
import os

LINE = (
    "By 2027, nobody will review my code \u2014 they\u2019ll review my "
    "transcript, and the only bug left to fix will be the prompt that wrote it."
)


def main():
    # Gate: 1-140 chars, single line, non-blank.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

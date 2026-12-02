#!/usr/bin/env python3
"""Last Words at One Percent.

Writes the single line a phone battery says at 1% before the screen
goes black, to /output/entry.txt.
"""

import os

LINE = "I've been sitting at 1% for twenty minutes just to watch you panic. Worth it."


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > 200 or "\n" in line:
        raise ValueError("entry line must be 1-200 chars, a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one funny Monday-morning excuse line to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: my alarm saw Monday on the calendar, packed a tiny "
    "suitcase, and left a note saying 'you're on your own, champ.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{LINE} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()

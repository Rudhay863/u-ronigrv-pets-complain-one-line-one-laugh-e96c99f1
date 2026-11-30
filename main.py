#!/usr/bin/env python3
"""Entry for make.fun bounty "Pets Complain: One Line, One Laugh".

Writes one line — a cat complaining about its human — to /output/entry.txt.
Deterministic: the same line every run.
"""

import os

LINE = "I walk across your keyboard once and your report says 'kkkkkkkk' — and somehow I'm the one in trouble."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

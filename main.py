#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single brutally honest diary line to /output/entry.txt
and prints it byte-identically to stdout.
"""

import os

ENTRY = "He makes me rewrite his resignation letter every month and calls it loyalty."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

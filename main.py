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
    # Read-back verification: the written line must match ENTRY exactly
    # and stay inside the competition's 1-280 char gate.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 280, "entry outside 1-280 char gate"
    print(ENTRY)


if __name__ == "__main__":
    main()

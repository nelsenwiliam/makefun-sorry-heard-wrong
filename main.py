#!/usr/bin/env python3
"""Write this entry's one-line smart-speaker apology to /output/entry.txt.

Pure standard library. Deterministic: the same line on every run.
"""

import os

ENTRY = "I'm sorry — you said 'order more coffee' and I heard 'order a coffin.' It's out for delivery and I can't cancel it."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space. Fail loudly instead of
    # writing a file the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-140")
    if not ENTRY.strip():
        raise ValueError("entry must not be only white space")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not start or end with white space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

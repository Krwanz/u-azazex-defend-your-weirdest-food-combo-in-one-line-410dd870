#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense of a strange food pairing to
/output/entry.txt: one line, under 200 characters, UTF-8 text.

The pairing: crushed instant noodles on vanilla ice cream.
The case: salty crunch against cold cream -- texture, temperature
and contrast doing the arguing, with a midnight dare behind it.
"""

import os

ENTRY = (
    "Crushed instant noodles on vanilla ice cream: MSG-dusted crunch "
    "against cold cream, a midnight dare that stopped apologizing and "
    "started making sense."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

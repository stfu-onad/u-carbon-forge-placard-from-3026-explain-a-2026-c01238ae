#!/usr/bin/env python3
"""Placard from 3026 — make.fun entry.

Writes one sentence of museum copy, under 280 characters
(this bounty gates at 1-280), from the year 3026 explaining
an ordinary 2026 household object, to /output/entry.txt.

The object: a rice cooker. Deadpan curatorial voice, concrete
particulars (steel and plastic, a tune when done, twenty
minutes once stood over), never winking at the reader.
"""

LINE = (
    "Rice cooker, steel and plastic, c. 2026: a countertop pot "
    "that boiled rice by itself and sang a small tune when the "
    "rice was done, a task its owners once stood over for twenty "
    "minutes and then never thought about again."
)


import os


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars"
    assert text.count(". ") == 1, "one sentence plus the c. abbreviation"
    assert "\n" not in text, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

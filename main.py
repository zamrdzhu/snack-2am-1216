#!/usr/bin/env python3
"""Write the 2 AM three-ingredient snack recipe to /output/entry.txt.

The recipe is a fixed string: exactly three pantry ingredients, three plain
steps, one dry pan, and no shopping trip. Deterministic by construction.
"""

import os

ENTRY = """Midnight Peanut-Chocolate Melt

Ingredients (exactly 3):
1. 2 slices soft white bread
2. 2 tablespoons peanut butter
3. 1 tablespoon chocolate chips

Steps:
1. Spread peanut butter thickly on both slices; scatter chocolate chips over one and close the sandwich.
2. Toast in a dry hot pan, pressing gently, about 90 seconds per side, until crisp and golden.
3. Rest 30 seconds, cut diagonally, and eat warm: crunchy toast, salty peanut butter, and a molten chocolate center.
"""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry must be 1-600 characters, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} characters, {len(text.split())} words)")


if __name__ == "__main__":
    main()

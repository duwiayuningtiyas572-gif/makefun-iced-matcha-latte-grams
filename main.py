#!/usr/bin/env python3
"""Write the iced matcha latte entry to entry.txt."""

import os

ENTRY = """4-60-180-12, Green on White
1 glass, 256 g pre-ice: 4 g ceremonial matcha, 60 g water at 75°C, 180 g cold whole milk, 12 g honey/sugar, 120 g ice.
Sift matcha in a bowl. Add 20 g water; whisk to smooth paste, no dry pockets. Add remaining 40 g; whisk in W strokes, 20 seconds, until glossy with fine foam.
Stir sweetener into milk in a tall glass; add ice. Pour matcha slowly over a spoon's back: green layers on white. Stir once.
Tip: keep water at 75°C — boiling makes matcha bitter, dull.
"""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

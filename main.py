#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Pancakes.

Writes one line (<=200 characters) — a complete, cookable pancake
recipe with ratio, leavening and acid, resting time, pan heat, the
bubble flip cue, and one memorable trick — to entry.txt in
MAKEFUN_OUTPUT_DIR if set, otherwise /output.
"""

import os

ENTRY = (
    "250g flour, 25g sugar, 10g baking powder, 3g soda, 3g salt, "
    "300ml buttermilk, 2 yolks, 30g melted butter: mix lumpy, rest "
    "10 min, fold in soft-peak whites, fry at 180°C till bubbles "
    "pop, flip 1 min."
)


def write_entry(text: str = ENTRY) -> str:
    """Write the one-line recipe to entry.txt and return its path.

    Uses $MAKEFUN_OUTPUT_DIR when set, else /output; if that directory
    is not writable (e.g. running outside the grader), falls back to
    ./entry.txt so the line is never lost.
    """
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)
        return output_path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        return "entry.txt"


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()

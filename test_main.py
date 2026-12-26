#!/usr/bin/env python3
"""Tests for the pancakes entry."""

import os
import subprocess
import sys
import tempfile

EXPECTED = (
    "250g flour, 25g sugar, 10g baking powder, 3g soda, 3g salt, "
    "300ml buttermilk, 2 yolks, 30g melted butter: mix lumpy, rest "
    "10 min, fold in soft-peak whites, fry at 180°C till bubbles "
    "pop, flip 1 min."
)

HERE = os.path.dirname(os.path.abspath(__file__))


def run_entry():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        result = subprocess.run(
            [sys.executable, os.path.join(HERE, "main.py")],
            capture_output=True,
            text=True,
            env=env,
            check=True,
        )
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as f:
            return f.read(), result.stdout.strip()


def test_entry_length():
    text, _ = run_entry()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars"


def test_entry_single_line_one_sentence():
    text, _ = run_entry()
    assert "\n" not in text.strip()
    assert text == text.strip()
    assert text.endswith(".")
    assert text.count(".") == 1


def test_entry_matches_chosen_line():
    text, printed = run_entry()
    assert text == EXPECTED
    assert printed == EXPECTED


if __name__ == "__main__":
    test_entry_length()
    test_entry_single_line_one_sentence()
    test_entry_matches_chosen_line()
    print("All tests passed.")

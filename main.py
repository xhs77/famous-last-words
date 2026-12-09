#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — entry program for make.fun.

Reads the one line from entry.txt beside this file and writes it to
/output/entry.txt, where the grader reads it. Deterministic: no input,
no network, no randomness, no clock.
"""
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    line = (here / "entry.txt").read_text(encoding="utf-8").strip()
    # The gate: UTF-8 text, 1-140 characters, a single line.
    if not 1 <= len(line) <= 140:
        raise ValueError("line must be 1-140 characters")
    if "\n" in line:
        raise ValueError("exactly one line")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

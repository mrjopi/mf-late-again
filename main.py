#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — entry writer.

Writes the single-line excuse to /output/entry.txt.
"""
import os

ENTRY = "My smartwatch thought I fell, called my emergency contact, and my mother drove over. She's still downstairs."

def self_check(path="/output/entry.txt"):
    """Gate: entry must be UTF-8, non-empty, 1-159 chars, and round-trip identical."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    assert text, "entry is empty"
    assert text.strip(), "entry is only whitespace"
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars, must be 1-159"
    assert text == ENTRY, "entry on disk differs from ENTRY"
    return len(text)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    n = self_check()
    print(f"entry ok: {n} chars")

if __name__ == "__main__":
    main()

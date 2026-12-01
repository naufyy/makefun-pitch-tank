#!/usr/bin/env python3
"""Useless Invention Pitch Tank entry.

Writes the winning one-line pitch to /output/entry.txt.
"""
import os

ENTRY = "Investors, meet the Crumb Butler: a tiny robot that patrols your kitchen eating every crumb, then, full and happy, naps under the fridge for six hours."


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

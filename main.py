#!/usr/bin/env python3
"""Write one lie to /output/entry.txt.

The Friday Ship Lie-Off ($2, ends 2026-12-08 00:00 CST): one line, at most
140 characters, the most convincing lie a developer tells themselves right
before shipping on a Friday.
"""
import os

LINE = "The diff is only two lines, the tests passed once, and if it breaks in prod, Monday-me is a responsible adult with coffee."

def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()

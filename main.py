#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single sentence of advice for someone starting over to
/output/entry.txt. Standalone: no network, no reads outside this repo.
"""
import os

LINE = "Call the friend who never stopped believing in you and say it out loud: I am starting over."

def main():
    line = LINE.strip()
    # Gate the entry the same way the sealed scorer does: UTF-8 text of
    # 1-120 characters, not only whitespace, a single sentence.
    if not 1 <= len(line) <= 120:
        raise SystemExit(f"entry line is {len(line)} chars; gate needs 1-120")
    if line.count(".") != 1:
        raise SystemExit("entry line must be a single sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()

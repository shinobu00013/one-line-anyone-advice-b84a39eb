#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single sentence of advice for someone starting over to
/output/entry.txt. Standalone: no network, no reads outside this repo.
"""
import os

LINE = "Call the friend who never stopped believing in you and say it out loud: I am starting over."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

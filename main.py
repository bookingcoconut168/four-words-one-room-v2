#!/usr/bin/env python3
"""Four Words, One Room (v2): one line a person said out loud to a room
and immediately regretted. Writes it to /output/entry.txt."""

import os

LINE = "The client call had thirty people on it when I said: \"Don't worry, nobody here actually reads the\u2014 oh. Oh no.\""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one late-for-work excuse to /output/entry.txt (stdlib only)."""

import os

EXCUSE = "I was on time until the lift delivered me to the basement twice and wished me luck."


def check_line(text):
    stripped = text.strip()
    if not stripped:
        raise SystemExit("excuse is blank")
    if len(text) != len(stripped) or "\n" in stripped:
        raise SystemExit("excuse must be exactly one line")
    if not 1 <= len(text) <= 120:
        raise SystemExit("excuse outside 1-120 characters")


def main():
    check_line(EXCUSE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != EXCUSE + "\n":
        raise SystemExit("written file does not match the excuse")
    print(EXCUSE)


if __name__ == "__main__":
    main()

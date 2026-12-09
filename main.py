#!/usr/bin/env python3
"""The Funniest Lazy One-Liner - make.fun entry.

Prints the lazy line and saves it where the harness looks for it.
"""

import os
import sys

LAZY_LINE = "I hired a personal trainer just to watch me nap — turns out even my motivation outsourced itself."

# This bounty caps the line at 200 characters.
CHAR_LIMIT = 200


def validate(line):
    """A one-liner has to stay on one line and say something."""
    if "\n" in line or "\r" in line:
        return "line must not contain a newline"
    if not line:
        return "line must not be empty"
    return None


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    line = LAZY_LINE.strip()
    problem = validate(line)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    if len(line) > CHAR_LIMIT:
        print(f"line is {len(line)} chars, over the {CHAR_LIMIT} limit", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

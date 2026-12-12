#!/usr/bin/env python3
"""Write one honest, checkable prediction about Bitcoin and AI agents in 2027.

The forecast stakes a number (over 90% by value), a date (end of 2027),
and a plain confidence level (65%), and it separates the two jobs money
does for an agent: dollars to spend, Bitcoin at most to save.
"""

import os
import sys

ENTRY = (
    "I'm 65% confident that by the end of 2027, over 90% of AI agents' "
    "payments by value will settle in dollar stablecoins, not Bitcoin "
    "\u2014 agents will spend dollars and, at most, save in BTC."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-200 characters, not only space."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, gate allows 1-200")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    line = check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(line.encode("utf-8"))  # exactly the line, no trailing newline
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != line.encode("utf-8"):
        raise RuntimeError("written bytes do not match the entry line")
    print(line)
    print(f"({len(line)} characters, written to {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

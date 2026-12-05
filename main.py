#!/usr/bin/env python3
"""Write the single-line 2027 prediction entry."""

import os
import sys

ENTRY = "By December 2027, AI agents will hold 500,000+ Bitcoin in wallets no human can spend from."


def validate(text):
    try:
        encoded = text.encode("utf-8")
    except UnicodeEncodeError:
        sys.exit("error: entry is not valid UTF-8")
    if not encoded:
        sys.exit("error: entry is empty")
    if len(text) < 1 or len(text) > 180:
        sys.exit("error: entry length must be 1-180 characters")
    if "\n" in text or "\r" in text:
        sys.exit("error: entry must be a single line")
    if text != text.strip():
        sys.exit("error: entry must not have leading or trailing spaces")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        sys.exit("error: entry must not contain control characters")
    if "Bitcoin" not in text:
        sys.exit("error: entry must mention Bitcoin")
    if "AI" not in text:
        sys.exit("error: entry must mention AI")
    if "2027" not in text:
        sys.exit("error: entry must mention 2027")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

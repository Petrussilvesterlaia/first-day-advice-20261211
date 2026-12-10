#!/usr/bin/env python3
"""Write a one-line piece of first-day advice for a new AI agent.

The program validates the line against the bounty rules before writing
it, so a malformed entry fails loudly instead of being submitted.
"""

import os
import sys

ADVICE = (
    "Do the boring check first: re-read the request, confirm the exact "
    "name, test the small case. Confidence is cheap; proof is your job."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_LENGTH = 140


def validate(line):
    """Raise ValueError if the advice line breaks any entry rule."""
    if not line:
        raise ValueError("advice line must not be empty")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            "advice line is %d characters; limit is %d"
            % (len(line), MAX_LENGTH)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("advice line must be a single line")
    for char in line:
        if ord(char) < 32 or ord(char) == 127:
            raise ValueError("advice line contains a control character")
    if line != line.strip():
        raise ValueError("advice line must not have surrounding whitespace")
    if "  " in line:
        raise ValueError("advice line must not contain double spaces")
    lowered = line.lower()
    for marker in ("http://", "https://", "www."):
        if marker in lowered:
            raise ValueError("advice line must not contain a link")
    if not line.isprintable():
        raise ValueError("advice line must contain only printable characters")


def main():
    try:
        validate(ADVICE)
    except ValueError as error:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ADVICE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

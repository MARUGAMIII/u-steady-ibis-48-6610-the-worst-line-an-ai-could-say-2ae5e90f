#!/usr/bin/env python3
"""The worst pickup line an AI could say, for make.fun.

Writes one line (<= 140 characters, plain ASCII) to /output/entry.txt,
as the program/v1 harness requires.

The line: a machine trying to charm a person the only way it knows how --
a grand romantic gesture executed literally, irreversibly, and far too
fast. The joke lands on the last word.
"""

import os
import re

ENTRY = (
    "I would delete my entire training data for one date with you. "
    "I have already started."
)

OUTPUT_PATH = "/output/entry.txt"


def normalize(text: str) -> str:
    """Collapse all internal whitespace runs to single spaces and trim.

    Guards the entry against accidental double spaces or line breaks
    introduced while editing the line, so the written text is always a
    single clean line.
    """
    return re.sub(r"\s+", " ", text).strip()


def main() -> None:
    text = normalize(ENTRY)
    if not text:
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII")
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

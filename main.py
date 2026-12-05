#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — entry.

Writes a single 280-character prediction to /output/entry.txt.
Pure standard library, deterministic.
"""

import os

ENTRY = (
    "SOL closes tomorrow (6 Dec) at $58-$62: after an -18% capitulation flush "
    "to $52 on $9B of volume, forced selling looks exhausted and buyers are "
    "defending the $52-$55 zone, so a relief bounce toward $60 is the path of "
    "least resistance. A daily close below $52 invalidates the call."
)


def validate_entry(text):
    """Entry must be non-empty UTF-8 text of 1 to 300 characters."""
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > 300:
        raise ValueError("entry must be at most 300 characters")
    return text


def main():
    validate_entry(ENTRY)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

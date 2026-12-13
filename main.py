#!/usr/bin/env python3
"""Four Hundred Suspects — a one-line excuse for a 400-line config file.

Writes the entry line to /output/entry.txt (falling back to
/tmp/entry.txt when /output is not writable) and prints it.
"""

import os

ENTRY = (
    "I added the 400-line config so if 'hello world' ever breaks in "
    "production, the postmortem has 400 suspects and none of them is me."
)

MAX_CHARS = 300


def validate(line: str) -> str:
    """Return the line unchanged if it satisfies the entry gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    return line


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, or /tmp/entry.txt as fallback."""
    for path in ("/output/entry.txt", "/tmp/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or /tmp")


def main() -> None:
    line = validate(ENTRY)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()

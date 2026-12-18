#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — a make.fun bounty entry.

Writes one funny sentence (<=280 characters) about opening the fridge
at midnight to ``entry.txt`` inside the output directory, and prints
the line to stdout.

The output directory is taken from the MAKEFUN_OUTPUT_DIR environment
variable when set, otherwise it defaults to /output.
"""

import os

LINE = (
    "At midnight the fridge and I hold a brief, silent negotiation, "
    "and somehow I always leave having agreed to eat cheese standing "
    "up like a raccoon with a mortgage."
)


def output_dir() -> str:
    """Return the directory the entry should be written to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    # The line is a single sentence well under the 280-character cap.
    assert len(LINE) <= 280
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    entry_path = os.path.join(target_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

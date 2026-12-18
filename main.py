#!/usr/bin/env python3
"""Write the one-line late-to-work excuse entry to entry.txt."""

import os
import sys
from pathlib import Path

LINE = (
    "AlibiTap writes a boss-ready late excuse in one tap: 'Sorry, the "
    "elevator stopped on every floor to network and now has a better "
    "job than me.'"
)


def check(line):
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "\u2014" in line:
        raise ValueError("entry must not contain an em dash")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def output_path():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env_file = os.environ.get("OUTPUT_PATH")
    if env_file:
        return Path(env_file)
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output/entry.txt")


def write_entry():
    check(LINE)
    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        if len(sys.argv) > 1 or os.environ.get("OUTPUT_PATH") or os.environ.get(
            "MAKEFUN_OUTPUT_DIR"
        ):
            raise
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()

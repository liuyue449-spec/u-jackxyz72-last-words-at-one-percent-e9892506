#!/usr/bin/env python3
"""Last Words at One Percent.

Writes the single line a phone battery says at 1% before the screen goes
black, to entry.txt inside $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import pathlib

# The battery's last words: it lingered at 1% on purpose, and it knows it.
LAST_WORDS = (
    "I held 1% for an hour just to watch you panic. "
    "Worth it. Goodbye."
)


def entry_path() -> pathlib.Path:
    base = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return base / "entry.txt"


def main() -> None:
    target = entry_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LAST_WORDS + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

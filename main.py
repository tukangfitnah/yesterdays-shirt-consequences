#!/usr/bin/env python3
"""Write the entry text for the Two Hours Late, One Perfect Excuse bounty."""

import os
from pathlib import Path

ENTRY = (
    "I'm sorry, I slept through two hours and your three calls; "
    "I'm leaving now, wearing yesterday's shirt and today's consequences."
)


def main() -> None:
    # Intent: one panicked-but-professional text -- apology, three missed
    # calls as the stakes, yesterday's shirt as the visual, consequences last.
    if not ENTRY.strip() or ENTRY != ENTRY.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if len(ENTRY.split()) > 24:
        raise ValueError("entry must be at most 24 words")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

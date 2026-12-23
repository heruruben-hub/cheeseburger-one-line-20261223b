#!/usr/bin/env python3
"""Write a one-line McDonald's-style cheeseburger recipe (max 160 chars)."""
import os
from pathlib import Path

ENTRY = (
    "Toast soft plain bun; sear 45g thin beef patty hard 90s, salt, flip, "
    "melt 1 American cheese slice; stack 2 pickles, diced onion, ketchup, "
    "mustard; wrap 1 min."
)
MAX_CHARS = 160


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        raise SystemExit(f"entry violates {MAX_CHARS}-character cap: {len(ENTRY)}")
    # Reject CR as well as LF: a stray "\r" would still break the
    # one-line rule when the entry is read on other platforms.
    if any(char in ENTRY for char in "\r\n"):
        raise SystemExit("entry must be one line")
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

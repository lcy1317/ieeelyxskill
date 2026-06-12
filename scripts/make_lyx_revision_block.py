#!/usr/bin/env python3
"""Generate a colored LyX text block followed by a collapsed revision note."""

from __future__ import annotations

import argparse


VALID_COLORS = {"red", "orange", "blue", "green"}


def block(text: str, reason: str, color: str) -> str:
    if color not in VALID_COLORS:
        raise ValueError(f"Unsupported color {color!r}; use one of {sorted(VALID_COLORS)}")
    return f"""\\change_color {color}
{text}
\\change_color inherit
\\begin_inset Note Note
status collapsed

\\begin_layout Plain Layout
Revision note: {reason}
\\end_layout

\\end_inset
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a LyX colored revision block with a note.")
    parser.add_argument("--text", required=True)
    parser.add_argument("--reason", required=True)
    parser.add_argument("--color", choices=sorted(VALID_COLORS), default="blue")
    args = parser.parse_args()
    print(block(args.text, args.reason, args.color), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

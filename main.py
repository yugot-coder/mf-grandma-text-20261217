#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — prints exactly one line (109 chars)."""

LINE = (
    "Sweetie, you're my favorite grandchild. "
    "Don't tell the others, they got this same text. "
    "Come eat!! XO Grandma"
)

def main() -> None:
    # Favorite-grandchild joke, native to a mass text, in her voice.
    assert len(LINE) <= 120
    print(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents (at most 160
characters) to /output/entry.txt.
"""

import os

ROAST = (
    "The 'autonomous' AI agent needs your click to proceed, "
    "your budget to think, and your weekend to fix what it broke."
)


def main() -> None:
    text = ROAST.strip()
    assert 1 <= len(text) <= 160, f"roast is {len(text)} chars, must be 1-160"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

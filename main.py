#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents — entry program.

Writes a single-sentence roast of overhyped AI agents to /output/entry.txt.
No network, no external dependencies, no secrets.
"""
import os
from pathlib import Path

MAX_CHARS = 160

ROAST = (
    "The 'autonomous' AI agent is a toddler with a credit card: "
    "confident, unsupervised, and one click from expensing the whole internet."
)


def main() -> None:
    text = ROAST.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"roast is {len(text)} chars, must be 1-160"
    # One sentence only: exactly one terminal period, no other sentence ends.
    assert text.endswith(".") and text.count(".") == 1, "roast must be a single sentence"
    assert text.strip(), "roast must not be only whitespace"
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"Wrote {len(text)} chars to {out}")
    print(text)


if __name__ == "__main__":
    main()

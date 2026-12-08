#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. Standard library only, deterministic output.
"""

import os

ENTRY = "Throw away one thing from the old life today, so the new one has somewhere to sit."


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert text and not text.isspace(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

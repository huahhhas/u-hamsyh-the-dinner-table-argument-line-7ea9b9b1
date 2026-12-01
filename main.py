#!/usr/bin/env python3
"""The Dinner Table Argument Line — one sharp, funny unpopular food opinion.

Writes a single sentence to /output/entry.txt. Gate: UTF-8 text of
1 to 180 characters, not only white space.
"""

import os
from pathlib import Path

LINE = "Ketchup on a steak isn't a crime, it's a confession that the steak was dry and nobody wants to say it."

OUTPUT = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    # One sentence, one argument: ketchup on steak as a confession.
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    assert text and not text.isspace()
    assert "\n" not in text, "entry must be a single line"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()

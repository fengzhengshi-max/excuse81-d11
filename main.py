#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line — a dry, specific, human excuse — to
/output/entry.txt. The text is a fixed string: no randomness, no
network, no input, so every run produces byte-identical output.
"""

import os

EXCUSE = "Sorry I'm late \u2014 I got stuck behind a hearse on a single-lane road and overtaking felt rude."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE.strip()
    assert text, "excuse must not be empty"
    assert "\n" not in text, "excuse must be exactly one line"
    assert len(text) <= 120, f"excuse is {len(text)} characters, over the 120 limit"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the one line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

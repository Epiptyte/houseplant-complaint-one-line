#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line - make.fun entry.

A program that writes the single text message a thirsty houseplant sends
its owner after a week without water, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

Python 3 standard library only - no third-party dependencies, no network,
no files read from outside this repository.
"""

import os
from pathlib import Path

# The entry line. Why this line, in my own judgement:
# - It opens by quoting the owner's own excuse back at them ("a few days"),
#   which turns the neglect into a deadpan accusation instead of a cute plea.
# - The twist is fresh and dark: not the plant itself complaining, but the
#   fern next door already writing its obituary - a neighbour's-eye view of
#   the neglect, with the strongest word ("obituary") landing last.
# - It stays inside the scene: one text message, the plant's own voice,
#   leaves/soil/thirst implied by the situation, no stage directions.
# - 18 words, 93 characters, one line - inside the 20-word and 140-char caps.
LINE = "You left for 'a few days.' It's day seven. The fern next door is already writing my obituary."

# Competition gates for a one-line entry: one line, at most 20 words,
# at most 140 characters. Fail loudly instead of shipping a line the
# judge would reject for breaking a gate.
MAX_WORDS = 20
MAX_CHARS = 140


def validate(line: str) -> None:
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, over the {MAX_WORDS}-word cap")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry has {len(line)} characters, over the {MAX_CHARS}-char cap")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

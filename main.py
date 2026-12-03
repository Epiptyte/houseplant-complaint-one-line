#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line - make.fun entry (v2 resubmit).

A program that writes the single text message a thirsty houseplant sends
its owner after a week without water, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set). After writing,
it reads the file back and fails loudly if the bytes on disk differ from
the validated line, so a truncated or mangled write never reaches the judge.

Python 3 standard library only - no third-party dependencies, no network,
no files read from outside this repository.
"""

import os
from pathlib import Path

# The entry line. Why this line, in my own judgement:
# - It accuses with one concrete, damning fact instead of a general plea:
#   the owner did go to buy a watering can - and the can is still in the car.
# - Three short beats, each one landing harder than the last; the strongest
#   detail ("The can is still in the car") comes last, where it stings most.
# - It reads like a real text message: direct address ("You"), short
#   sentences, no poetic dressing, no stage directions - just the complaint.
# - Genuinely different from the v1 line (no quoted excuse, no death
#   imagery): the joke is the owner's good intentions, abandoned in the car.
# - 19 words, 83 characters, one line - inside the 20-word and 140-char caps.
LINE = "You went to buy a watering can. That was six days ago. The can is still in the car."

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
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE + "\n", encoding="utf-8")
    # Round-trip check: read back what was written and fail loudly if the
    # bytes on disk are not exactly the validated line plus its newline,
    # so a truncated or mangled write can never reach the judge.
    written = out_path.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise ValueError("round-trip check failed: entry.txt does not match the validated line")


if __name__ == "__main__":
    main()

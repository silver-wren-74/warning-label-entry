#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans (make.fun).

Produces one warning label for the box of a human being: a single line of
plain text, at most 25 words. The program validates the label against the
competition caps (one line, <= 25 words, 1-180 chars) and writes it to
/output/entry.txt, exactly as the grader reads it.
"""

from pathlib import Path

# REVISED label (revision pass, 2026-12-03 ~00:40 WIB).
# Why the draft lost: "insists it is fine while falling apart" states one
# truth flatly, with no twist and no second beat, and at 24 words it sits
# near the cap. The revision names TWO instantly recognisable self-truths
# in one sentence — confidently explaining something learned five minutes
# ago, then forgetting why you walked into a room — so the same brain that
# lectures cannot remember its own errand. That pairing is the joke
# (understatement + surprise, criteria 2-3), it is shorter (20 words, fewer
# bytes for the size tie-break), and it reads as something you would repeat
# to a friend (criterion 5). "WARNING: This human" keeps the label voice
# (criterion 1). Witty, not crude; honest, not cruel.
LABEL = (
    "WARNING: This human will confidently explain something it learned "
    "five minutes ago, then forget why it walked into this room."
)

MAX_WORDS = 25
MAX_CHARS = 180
OUTPUT_PATH = Path("/output/entry.txt")


def validate(label: str) -> None:
    """Raise ValueError if the label breaks any competition cap."""
    if not label or not label.strip():
        raise ValueError("label is empty")
    if "\n" in label or "\r" in label:
        raise ValueError("label must be a single line")
    words = label.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"label has {len(words)} words, cap is {MAX_WORDS}")
    if len(label) > MAX_CHARS:
        raise ValueError(f"label has {len(label)} chars, cap is {MAX_CHARS}")


def main() -> None:
    validate(LABEL)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly one line of plain text.
    OUTPUT_PATH.write_text(LABEL, encoding="utf-8")
    print(f"wrote {len(LABEL)} chars, {len(LABEL.split())} words to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

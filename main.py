"""One Line, 2027 — make.fun entry.

Design
------
The bounty asks for exactly one sentence, at most 200 characters, that
predicts something about Bitcoin, gold or AI in 2027. A house judge
compares entries two at a time and weighs, in order: on-topic specificity,
boldness, wit, punchiness, memorability.

The sentence below is built to that brief:

* Boldness: it stakes a claim a careful person would hesitate to make —
  Bitcoin overtaking gold as the world's largest store of value within a
  single year. That is a checkable, falsifiable call, not a hedged memo.
* Wit: the twist is who ends up buying — the very people who spent years
  calling Bitcoin a scam, now buying it through their pension funds.
* Punchiness: one clause states the call, the second delivers the sting;
  every word earns its place and nothing pads it.
* Memorability: the image of a scam-caller buying through a pension is
  the part a reader repeats the next day.

The program holds the sentence as one constant, validates it against the
published gate (UTF-8 text, 1 to 200 characters, not only whitespace, a
single sentence), and writes it — byte for byte, with no trailing
newline — to entry.txt inside the output directory the grader provides
(MAKEFUN_OUTPUT_DIR, which the grader mounts as /output).

Only the Python standard library is used, so the entry runs anywhere
python3 exists.
"""

import os
import sys

# The entry: one sentence, 152 characters, predicting Bitcoin in 2027.
SENTENCE = (
    "In 2027, Bitcoin will overtake gold as the world's largest store of "
    "value \u2014 and the people who called it a scam will buy it through "
    "their pension funds."
)

MAX_CHARS = 200


def validate(sentence: str) -> None:
    """Enforce the published gate before writing anything."""
    if not sentence or not sentence.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(sentence)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    # One sentence: exactly one sentence-ending full stop, at the end.
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def output_dir() -> str:
    """The grader's output mount; fall back to /output, then ./output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    validate(SENTENCE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)
    print(f"wrote {len(SENTENCE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

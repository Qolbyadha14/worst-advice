#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes one confessional line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, stdlib only: no network, no random,
no clock, no model call.

Built to the published judge criteria, in order:
1. On subject: a quoted piece of advice the writer
   actually followed, in one line.
2. Funny/wince: the advice succeeds the wrong way --
   he notices her, as his wedding planner.
3. Specific: a named Greg, his spreadsheets, a
   measured 2 years of complimenting them.
4. Original: the callback mechanism (the advice's
   own verb "notice" returns with the wrong role)
   instead of a generic be-yourself sentiment.
5. Punch and rhythm: tight clauses, punchline in
   the final two words, 134 of 140 characters --
   near the budget with no padding, since length
   for its own sake does not count.
"""

import os
import sys

ENTRY = (
    "Mom said 'just be nice and he'll notice you'; "
    "after 2 years complimenting Greg's spreadsheets, "
    "he noticed me — as his wedding planner."
)

MAX_CHARS = 140


def validate(text):
    """Check the gate locally: 1-140 chars, not blank, one line."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Judge criteria 1-3: keep the quoted advice, the
    # named Greg, the measured 2 years and the
    # spreadsheets intact; an edit that drops any of
    # them fails here instead of quietly weakening
    # the entry.
    for marker in ("just be nice and he'll notice you",
                   "2 years", "Greg's spreadsheets"):
        if marker not in text:
            raise ValueError(f"entry is missing detail: {marker}")
    if not text.endswith("as his wedding planner."):
        raise ValueError("entry must keep its final-word punchline")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

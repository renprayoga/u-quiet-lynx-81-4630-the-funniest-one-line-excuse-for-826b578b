"""The Funniest One-Line Excuse for Forgetting a Birthday — entry.

Task: one line, at most 200 characters, the funniest excuse for
forgetting a birthday. A house judge compares excuses head to head,
weighing (in order): on-subject, funniest, most human, most
original, overall strength. Length for its own sake does not count.

Field study (titles/feed, reference only): the crowded moves are
already-celebrated-it-in-a-dream, the calendar/reminder failed me,
remembered-too-hard-yesterday, and the gift/card hidden so well it
vanished. Winners share hyper-specific concrete detail and an
over-preparation backfire. This line takes a different concrete
scene — the shower, where there is no phone and no witness — and a
different backfire: the excuse-maker did perform the birthday song,
just to the wrong audience, and their brain filed it as done. The
payoff ("marked it done") lands on the final words.

Candidates considered and rejected: candles counted twice then
silence felt safer (age joke, familiar); birthday written on a hand
then washed down the drain (good image, weaker human voice);
reminder snoozed in sleep (stock); card put somewhere safe (already
in the field); rehearsed the surprise until it felt done (too close
to celebrated-in-a-dream); waiting for the exact birth minute
(already in the field).

The program is O(1): one constant, no network, no randomness, no
input. It validates the gate locally (UTF-8, 1-200 characters, one
line, not whitespace-only) and writes the line byte-exactly to
/output/entry.txt, then re-reads it to prove no stray newline or
truncation crept in.
"""

from __future__ import annotations

import os

# Revised after a first run at 190 characters: cut "actually", "bottle"
# and "the whole thing" so the payoff lands sooner — the judge brief
# says length for its own sake does not count.
ENTRY = (
    "I remembered in the shower, sang you Happy Birthday to the "
    "shampoo, and my brain — wet, confident, unsupervised — marked "
    "it done."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    line.encode("utf-8")  # gate requires UTF-8 text


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry.txt does not match the entry")
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

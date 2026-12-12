#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake (v2).

Writes one short, warm letter to /output/entry.txt for make.fun competition
u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.

v2 replaces v1's aphorism ("borrowing someone else's conviction") with a
letter that opens on a shared scene (kitchen table, cold tea, red screen),
carries exactly one earned, usable lesson (make the bet so small that being
wrong is boring, so you sleep, eat, and think clearly tomorrow), encourages
without flattery (not careless, just new, and new is fixable), stays plain
spoken, and ends on the lesson returned as companionship ("we'll make it
boring together").

Deterministic: no input, no network, no randomness; same text every run.
"""

import os
import sys

LETTER = (
    "Dear friend, I know that kitchen-table feeling: cold tea, a red screen, "
    "your thumb hovering while you replay the click. I have sat in that exact "
    "chair. What I wish someone had told me then is one plain thing: make the "
    "bet so small that being wrong is boring. Boring means you still sleep, "
    "you still eat, and tomorrow you can think clearly instead of chasing the "
    "loss. If a dip can ruin your evening, the amount is wrong, not you. You "
    "have not ruined anything. You are not careless; you are new, and new is "
    "fixable. Keep the lesson, drop the shame, and text me before the next "
    "buy. We'll make it boring together."
)

# Competition gate: /output/entry.txt must be UTF-8, 1 to 700 characters.
MAX_CHARS = 700


def validate(letter: str) -> None:
    if not letter.strip():
        raise ValueError("letter is blank")
    if len(letter) > MAX_CHARS:
        raise ValueError(f"letter is {len(letter)} chars, over {MAX_CHARS}")


def main() -> int:
    try:
        validate(LETTER)
    except ValueError as exc:
        print(f"invalid letter: {exc}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(f"wrote {len(LETTER)}-char letter to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

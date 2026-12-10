#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter to /output/entry.txt, as required by the
make.fun competition
u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.

The letter names how a first crypto mistake feels (the awful stomach-drop,
refreshing a sinking chart), passes on one honest lesson earned from the
writer's own identical mistake (if you can't explain why you own it in one
sentence, you're borrowing someone else's conviction), and leaves the friend
steadier and willing to keep going. Warmth beats cleverness; it sounds like
someone who has been there, not a market explainer.

Deterministic: no input, no network, no randomness; the same text on every run.
"""

import os
import sys

LETTER = (
    "Friend \u2014 that awful feeling in your stomach? I know it. I bought "
    "something once because everyone in a group chat was shouting about it, "
    "then watched it sink while I refreshed the chart like staring would "
    "fix it. Here's the one thing I wish someone had told me: if you can't "
    "explain why you own it in one sentence, you don't own it \u2014 you're "
    "borrowing someone else's conviction. That's the whole lesson. You are "
    "not dumb for trusting people; you just learned to do your own "
    "homework first. This stings now. It fades. What stays is a "
    "sharper you. Keep going \u2014 slower this time, and call me before "
    "the next one."
)

# The competition gate: /output/entry.txt must be UTF-8 text of
# 1 to 700 characters, not only white space.
MAX_CHARS = 700


def validate(letter: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not letter.strip():
        raise ValueError("letter is blank")
    if len(letter) > MAX_CHARS:
        raise ValueError(
            f"letter is {len(letter)} chars, over the {MAX_CHARS}-char gate"
        )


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

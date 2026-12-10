#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A single short, warm letter to a friend who has just made their first
crypto mistake: it names how the mistake feels, passes on one honest
lesson worth keeping, and leaves the friend steadier and more willing
to keep going. Stdlib only, deterministic, no network, no input.

Writes the letter to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: UTF-8 text, 1 to 700 characters, not only whitespace.
"""

import os
import sys

LETTER = (
    "Hey. I heard what happened, and I know that feeling \u2014 the knot in your "
    "stomach, replaying the click, wishing you could take it back. I've been "
    "there. I lost money the same way once, and the shame stung worse than "
    "the loss.\n"
    "\n"
    "Here's the one thing I wish someone had told me: never put in money "
    "you need to live on. Rent, food, the money that keeps your life "
    "steady \u2014 that never goes in a bet, however sure it feels.\n"
    "\n"
    "You haven't lost your judgment. You bought a lesson, and a cheap one. "
    "The people who last aren't the ones who never get burned. They're the "
    "ones who get burned once, learn the rule, and keep going slower and "
    "smarter.\n"
    "\n"
    "Breathe. You're still here. Next time, you'll know."
)


def main() -> int:
    text = LETTER
    # Gate self-checks: 1-700 characters, not only whitespace, valid UTF-8.
    if not 1 <= len(text) <= 700:
        print(f"letter is {len(text)} chars, outside the 1-700 gate", file=sys.stderr)
        return 1
    if not text.strip():
        print("letter is only whitespace", file=sys.stderr)
        return 1
    text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Round-trip check: what landed on disk must be exactly the letter.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("written entry.txt does not match the letter", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

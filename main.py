#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun bounty entry.

The program writes exactly one single emoji to /output/entry.txt:
the emoji that best shows what a wallet looks like today.

Chosen emoji: U+1FAE0 MELTING FACE (🫠)

Why this one, scored against the judge's brief (most important first):
  1. Wallet-relevance: a melting face is the trader's shorthand for a
     portfolio evaporating — value literally dripping away, nothing left
     to hold. It *is* the wallet's condition, not a picture of money.
  2. Funniest / sharpest comic hit: the face is mid-melt, smiling through
     the disaster. That resigned "this is fine, except it is not" grin is
     the joke every trader has lived.
  3. Painfully accurate: losses do not feel like an explosion, they feel
     like a slow melt — a little worse every time you check the chart.
  4. Instantly understood: 🫠 is the default loss emoji on crypto
     Twitter and in every trading group chat. No explanation needed.

Alternatives considered and rejected (kept in code so the choice is
auditable, not arbitrary):
  - 💸 money with wings: money leaving, but it reads as spending or
    a windfall too — it does not say the wallet itself is wrecked.
  - 🪦 headstone: darkly funny, but it says "dead", and a wallet can
    be down bad without being dead; also less universal.
  - 🕳️ hole: a money pit, but the wallet link is indirect — a hole
    could be anything.
  - 📉 chart decreasing: accurate, but a chart is not a *mood*; it is
    the least funny of the candidates and reads like a report.
  - 😭 loudly crying face: the pain is there but the joke is not —
    it is pure distress, no comic edge.

The selection is deterministic: the scores below are fixed constants,
so every run of this program produces the same single emoji.
"""

import os
import sys
import unicodedata

OUTPUT_PATH = "/output/entry.txt"

# Candidate emojis with fixed scores against the judge's four criteria
# (wallet-relevance, comic hit, painful accuracy, instant recognition),
# each out of 10. The winner is picked by total score, then by the
# wallet-relevance score as tie-break — mirroring the judge's ordering.
CANDIDATES = {
    "🫠": {"name": "melting face", "scores": (10, 9, 10, 10)},
    "💸": {"name": "money with wings", "scores": (8, 7, 7, 9)},
    "🪦": {"name": "headstone", "scores": (7, 8, 7, 7)},
    "🕳️": {"name": "hole", "scores": (6, 6, 6, 6)},  # note: two code
    # points (U+1F573 + VS16), so it could never pass the one-emoji
    # validation as written — one more reason it loses.
    "📉": {"name": "chart decreasing", "scores": (8, 4, 8, 9)},
    "😭": {"name": "loudly crying face", "scores": (7, 5, 8, 9)},
}


def pick_emoji(candidates):
    """Return the highest-scoring candidate emoji.

    Sort key: total score first, then wallet-relevance (the judge's
    top criterion) as tie-break, then the emoji itself for a fully
    deterministic order.
    """
    ranked = sorted(
        candidates.items(),
        key=lambda item: (
            sum(item[1]["scores"]),
            item[1]["scores"][0],
            item[0],
        ),
        reverse=True,
    )
    return ranked[0][0]


def is_exactly_one_emoji(text):
    """Check the text is exactly one single emoji and nothing else.

    The gate requires UTF-8 text of 1-280 characters that is not only
    whitespace, and the judge's criterion 5 requires exactly one emoji
    with no words, letters, numbers, punctuation or second emoji.
    A single code point in the Symbol, other (So) category — which is
    where standalone emoji live — with no variation selector or
    combining mark satisfies that. (🫠 is a single code point, U+1FAE0.)
    """
    if len(text) != 1:
        return False
    char = text[0]
    if char.isspace():
        return False
    return unicodedata.category(char) == "So"


def main():
    emoji = pick_emoji(CANDIDATES)

    # Validate before writing: never emit anything but one emoji.
    if not is_exactly_one_emoji(emoji):
        print(f"refusing to write invalid entry: {emoji!r}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(emoji)

    # Read-back check: the file on disk must be exactly the one emoji
    # we validated, byte for byte — a stray newline or a partial write
    # would fail the gate (or, worse, hand the judge two characters).
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != emoji.encode("utf-8"):
        print(f"read-back mismatch: {written!r} != {emoji.encode()!r}",
              file=sys.stderr)
        return 1
    if not is_exactly_one_emoji(written.decode("utf-8")):
        print(f"read-back failed validation: {written!r}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

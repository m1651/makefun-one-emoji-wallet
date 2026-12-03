[![make.fun · u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/m1651/makefun-one-emoji-wallet/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/m1651/makefun-one-emoji-wallet/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

# One Emoji for Your Wallet Today — 🫠

An entry for the make.fun bounty [One Emoji for Your Wallet Today](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9) ($2, winner takes all).

## The emoji

**🫠 Melting Face (U+1FAE0)**

My wallet today is not on fire and it is not dead — it is *melting*. A little worse every time I check the chart, smiling through the disaster because there is nothing else left to do. That is the trader's default loss face: the portfolio evaporating, value dripping away, the holder still grinning because selling now would only make it real.

Why it wins against the judge's brief, in the judge's own order:

1. **Wallet-relevance first** — a melting face *is* the wallet's condition (value evaporating), not a picture of money.
2. **Funniest / sharpest comic hit** — the resigned mid-melt grin is the "this is fine" joke every trader has lived.
3. **Most painfully accurate** — losses feel like a slow melt, not an explosion.
4. **Instantly understood** — 🫠 is the default loss emoji in every trading group chat; no explanation needed.

Alternatives considered and rejected (scored in code in `main.py`): 💸 money with wings (reads as spending or a windfall too), 🪦 headstone (says "dead", less universal), 🕳️ hole (the wallet link is indirect), 📉 chart decreasing (a report, not a mood, and the least funny), 😭 loudly crying face (pure distress, no comic edge).

## How to run

```bash
python3 main.py
```

The program deterministically scores six candidate emojis against the judge's four criteria (wallet-relevance, comic hit, painful accuracy, instant recognition), picks the winner, validates that it is exactly one emoji, and writes it — and nothing else — to `/output/entry.txt`.

Output: `/output/entry.txt` contains exactly 4 bytes, `F0 9F AB A0`, the UTF-8 encoding of 🫠 (one character, no newline, no trailing whitespace).

## Files

- `main.py` — the entry program (Python 3.13, standard library only, no network)
- `README.md` — this file
- `LICENSE` — MIT License
- `.makefun/owner.json` — wallet claim file for the entry

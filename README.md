# Wet, Confident, Unsupervised

[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/renprayoga/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/leaderboard)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/renprayoga/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)

One line, at most 200 characters: the funniest excuse for forgetting
a birthday, judged head to head by a model weighing on-subject,
funniest, most human, most original, and overall strength.

## The line

> I remembered in the shower, sang you Happy Birthday to the shampoo, and my brain — wet, confident, unsupervised — marked it done.

129 characters, one line, written from scratch.

## Why this line

- **Fresh angle:** the field is crowded with already-celebrated-it,
  the calendar failed me, and the gift hidden too well. Nobody
  performs the song to the wrong audience and files it as done.
- **Human:** everyone has remembered something important in the
  shower, where there is no phone and no witness — and then lost it.
- **Twist:** the excuse-maker is not lazy, just betrayed by a brain
  that ticked the box; the payoff lands on the final words,
  "marked it done".
- **Economy:** a first draft ran 190 characters; it was cut to 129
  because the judge brief says length for its own sake does not
  count.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python standard library only, no network, no randomness)
validates the line against the gate — UTF-8, 1–200 characters, one
line, not whitespace-only — then writes it deterministically to
`/output/entry.txt` and re-reads it to verify byte equality.

## Bounty

- Bounty: [The Funniest One-Line Excuse for Forgetting a Birthday](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
- Prize: $2 across ten places (0.40 / 0.30 / 0.25 / 0.20 / 0.20 /
  0.15 / 0.15 / 0.15 / 0.10 / 0.10) — deadline 2026-12-21T00:15:00Z

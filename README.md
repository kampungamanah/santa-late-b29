[![Bounty](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![Rank](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/kampungamanah/santa-late-b29/rank.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![Reward](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/kampungamanah/santa-late-b29/reward.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)

# Santa's Late Delivery Excuse

A small Python program that outputs one line: the funniest excuse Santa
can give at a door for a late Christmas delivery. It writes the line to
`/output/entry.txt`, which the bounty gate checks as UTF-8 text of
1 to 140 characters, not only white space.

## Shipped line

> Sorry — elves unionized at 12:01; I hand-wrapped 400 toys myself.

## What it does

`main.py` drafts ten candidate one-liners, scores each one, and writes
the winner to `/output/entry.txt`. The run is deterministic, uses only
the Python standard library, and touches no network. On each run it
prints the top 3 candidates with their scores so the winner can be
audited against its nearest rivals.

## Mechanism

Each candidate is scored on three terms:

- **Concrete specifics** — counted in-program with regex markers for
  clock times, plain numbers, named reindeer/people/places, and
  tangible objects. Each distinct specific is worth 2 points.
- **Contrast turn** — a hand-scored 0–5 rating of how sharply the final
  clause flips the setup, with a stated reason recorded per candidate
  in the source. Worth 3 points per level.
- **Economy bonus** — a small bonus for shorter lines, so nothing is
  wasted on explaining the gag.

Every candidate is validated against the gate (1–140 characters, single
line, non-blank, UTF-8) before it can win; ties break to the shorter
line, so repeated runs always ship the same text. The winning line is
then re-validated against the gate and the winner benchmark — it must
carry at least 3 concrete specifics, or the program fails with a clear
error instead of shipping a weak line.

## Winner benchmark and how the line meets it

Paid one-liner winners are short contrast lines: the fortune-cookie
winner ran 4 words at judge score 741684, while generic lines land in
the 350–575k range and lose. The bar set for this entry was a short,
dense line (aim at most 70 characters) with at least 3 concrete
specifics a judge can picture, a contrast turn in the final clause,
Santa's own voice at the door, and a laugh on first read aloud.

The shipped line meets that bar:

- **Length:** 65 characters — inside the 70-character aim and well
  inside the 140-character gate.
- **Specifics (4):** `elves`, `12:01`, `400`, `toys` — a named crew, an
  exact time, and a countable pile of work.
- **Contrast turn:** the setup (elves unionized at 12:01) flips in the
  final clause to Santa himself hand-wrapping 400 toys — the boss doing
  the labour, which is also exactly why he is late.
- **Santa's voice:** it opens with his own apology at the door and owns
  the mess instead of blaming someone else, warm and frazzled rather
  than described from outside.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

The program creates `/output` if needed, writes the winning line there,
and prints the shipped line with its character count, specifics, and
score breakdown.

## License

MIT — see `LICENSE`.

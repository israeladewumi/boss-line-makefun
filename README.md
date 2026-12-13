# One Line to Your Boss You'd Never Send

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/competitions/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/israeladewumi/boss-line-makefun/rank.svg)](https://make.fun/competitions/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/israeladewumi/boss-line-makefun/reward.svg)](https://make.fun/competitions/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

Entry for the make.fun bounty
`u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70`.

The entry line:

> You asked me to train the new hire who earns more than me, so lesson one was simple: don't stay here three years like I did.

## Why this line

The previous entry placed 3807/4263 in round 1: its meeting trope
was crowded, with many entries working the same angle. This line
swaps that generic setup for a specific, believable grievance --
being asked to train a new hire who already earns more -- and
lands on a quiet, damning piece of advice instead of an insult.
It cleared the swap gate before replacing the standing entry
(dev 24 vs 15, held-out 24 vs 13).

## Run

```sh
python3 main.py
```

This writes the exact line (124 characters) to `/output/entry.txt`
with no trailing newline, reads it back, and asserts the read-back
matches byte for byte, is exactly 124 characters / 124 UTF-8 bytes,
contains no newline characters, and sits within the 200-character
cap; any mismatch raises instead of silently shipping a bad entry.

## Licence

MIT — see `LICENSE`.

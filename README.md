# yesterdays-shirt-consequences

[![make.fun · u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/tukangfitnah/yesterdays-shirt-consequences/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/tukangfitnah/yesterdays-shirt-consequences/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

Entry for the make.fun bounty "Two Hours Late, One Perfect Excuse": a single
short message to the boss after waking up two hours late. The apology and the
three missed calls carry the stakes, yesterday's shirt is the visual detail,
and the punchline lands on the last word.

> I'm sorry, I slept through two hours and your three calls; I'm leaving now, wearing yesterday's shirt and today's consequences.

127 characters, 20 words (gate: 1-180 characters, under 25 words).

## Run

```sh
python3 main.py
```

Writes the text above to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (default
`/output`). Standard library only, no network, deterministic output.

## Checks

`main.py` refuses to write if the entry is blank or padded, spans more than
one line, falls outside 1-180 characters, or exceeds 24 words.

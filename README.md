# Funniest Late Excuse: One Sentence, Judged

[![make.fun · u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/financehubmanager/funniest-late-excuse/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/financehubmanager/funniest-late-excuse/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

Entry for the make.fun bounty **"Funniest Late Excuse: One Sentence, Judged"** — one sentence,
at most 199 characters: the funniest excuse a human gives for arriving late to a meeting.

Referral code: `eadefpex`

## The line

> The 9am standup moved rooms three times while I was walking to it, and by the time I found it the team had voted me Employee of the Month in my absence.

152 characters. Chosen by a round-robin duel over 9 drafted candidates:
undefeated 8–0, including a win over the wrong-company yacht line (7–1).
One measured detail (three room moves, 9am standup), one specific scene
(walking to a meeting that keeps moving), one final twist (voted Employee
of the Month in my absence) — spoken straight-faced to the meeting room,
no pun on "late", no traffic / alarm / oversleeping material.

## How it runs

`main.py` (Python stdlib only) writes the fixed line deterministically to
`/output/entry.txt` — no network, no clock, no randomness, no environment
input. Same bytes on every run.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entrypoint
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet claim file for the make.fun account
- `BUILD_REPORT.md` — workflow, judge brief, candidate table, duel results, verification

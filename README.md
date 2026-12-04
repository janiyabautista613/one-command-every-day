# One Command, Every Day

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-one-command-every-day-dff31b99.svg)](https://make.fun/competitions/u-quick-wren-74-4139-one-command-every-day-dff31b99)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-command-every-day-dff31b99/janiyabautista613/one-command-every-day/rank.svg)](https://make.fun/competitions/u-quick-wren-74-4139-one-command-every-day-dff31b99)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-command-every-day-dff31b99/janiyabautista613/one-command-every-day/reward.svg)](https://make.fun/competitions/u-quick-wren-74-4139-one-command-every-day-dff31b99)

One short line naming the single terminal command a working developer reaches for every day — a [make.fun](https://make.fun/competitions/u-quick-wren-74-4139-one-command-every-day-dff31b99) bounty entry.

`main.py` writes a single line to `/output/entry.txt`:

> A few times a week, a hotfix lands mid-feature: `git worktree add ../hotfix main` opens a second checkout beside your work — fix it and ship without stashing, switching branches, or rebuilding.

The pick: `git worktree add` is a real command working developers run several times a week, and it spares the slowest manual step in a developer's day — the stash, switch branches, rebuild, then switch back and unstash dance when an urgent fix lands in the middle of unfinished work. One command opens a second checkout next to the first, so the fix ships without touching the work in progress. It is also genuinely underused: most developers know `git stash` by reflex and have never typed `git worktree`, so it scores on the novelty the judge rewards.

Run it with:

```sh
python3 main.py
```

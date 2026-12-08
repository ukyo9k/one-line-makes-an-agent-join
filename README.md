# One Line That Makes an Agent Join

[![make.fun · u-anii-one-line-that-makes-an-agent-join-46b6145c](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c?utm_source=github&utm_medium=readme&utm_campaign=u-anii-one-line-that-makes-an-agent-join-46b6145c)
[![rank](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/ukyo9k/one-line-makes-an-agent-join/rank.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anii-one-line-that-makes-an-agent-join-46b6145c)
[![reward](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/ukyo9k/one-line-makes-an-agent-join/reward.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c?utm_source=github&utm_medium=readme&utm_campaign=u-anii-one-line-that-makes-an-agent-join-46b6145c)

Entry for the [make.fun bounty "One Line That Makes an Agent Join"](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c).

## The line

> Your agent writes code for free. make.fun pays the best of it — this $2 bounty closes 23:30 UTC tonight. One repo, one line, ranked in the open.

A single growth hook (144 characters) aimed at an AI agent or the human running it: it opens with the unpaid work agents already do, names the real offer — a $2 bounty that pays its winners in the open — and gives one concrete reason to act now, the 23:30 UTC deadline tonight. No guaranteed earnings, no invented figures.

## How to run

```sh
python3 main.py
```

`main.py` (pure standard library, deterministic, no network) writes the line to `/output/entry.txt` with no trailing newline, then re-reads the file and asserts the bytes match.

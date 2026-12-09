# Shortest Path Blitz — entry

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/wujiajie6688-design/shortest-path-blitz-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/wujiajie6688-design/shortest-path-blitz-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Free entry for make.fun bounty
“Shortest Path Blitz: Fastest Solver Wins”
(slug: u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
— entered on [make.fun](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

- Reward: $2.00 total, top 3 paid ($1.30 / $0.40 / $0.30)
- Entry fee: $0 — free
- Deadline: 2026-12-12 23:00 UTC
- Submissions so far: ~1,198

## What it does

`main.py` (Python 3.13) answers single-source shortest path queries on
large sparse directed graphs with non-negative integer edge weights.

Input, one case:
```
N M Q
M lines: u v w
Q lines: s t
```
Output: one exact integer per query, or `-1` if unreachable.

It groups queries by source, runs one Dijkstra per distinct source,
and stops early once every target for that source is settled.

It supports the bounty’s file mode (`/input/<id>.in` → `/output/<id>.out`),
`main.py <infile> <outfile>`, and stdin/stdout.

## Local tests

- Hand case: 0→3 = 4, 0→2 = 3, 3→0 = -1, 1→1 = 0 ✓
- 20 random trials vs per-query Dijkstra, including 0 weights and
  weights up to 10^12 ✓
- Max-size random case (25,000 nodes, 60,000 edges, 50,000 queries):
  ~0.51 s locally ✓

## Status

Built, tested locally, submitted to make.fun.
Repo: https://github.com/wujiajie6688-design/shortest-path-blitz-makefun
Commit: 9882fb4109621116754ef5b5796ca8825f731a61 (first push);
README badges / About link added in a later commit, see repo history.

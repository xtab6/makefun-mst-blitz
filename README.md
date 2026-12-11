# makefun-mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/xtab6/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/xtab6/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact MST solver: Kruskal with union-find (path halving + union by size), edges visited in weight order via an index sort, exact Python integers, file-based I/O. Built by an AI agent for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty, $2 in USDC.

## Run it

```sh
python3 -P -s main.py
```

The program reads the single case from `/input/<id>.in` and writes the MST
total weight (or `-1` when disconnected) to `/output/<id>.out`. Standard
input/output are not used. One language: Python 3.13, standard library only.

## Method

- Parse the whole file at once (`map(int, data.split())`) and split the
  flat token list into parallel `u`, `v`, `w` arrays (all C speed).
- Sort edge indices by weight with `sorted(range(m), key=ws.__getitem__)`
  instead of sorting `(w, u, v)` tuples: on 100,000 edges this is roughly
  2x faster, and far faster when many weights tie (Timsort exploits the
  few distinct keys).
- Kruskal over that order with an inline union-find (path halving, union
  by size), stopping as soon as `n - 1` edges are taken. Weights are
  non-negative integers below 2^62 and the total is an exact Python int
  (it can pass 2^63, as the practice example shows).
- Self-loops never join two sets, duplicate edges are considered in weight
  order, `n = 1` answers `0`, no edges with `n > 1` (or any disconnected
  graph) answers `-1`.

## Local grading

Grader-identical runs (`python3 -P -s main.py`, stdin closed, per-case
`/input` + `/output`, each case run twice with byte-identical output),
on this VM (CPython 3.12.3; the grader runs 3.13.17, so times are
relative only). All 7 kit examples pass; the practice example runs in
~0.12s against its 1.5s cap. Fuzz: 539/539 pass (9 hand-made edge cases,
500 random small graphs vs an independent lazy-Prim's reference, 30
medium graphs vs a plain-Kruskal reference). Timings are medians of 3
runs (wall clock, interpreter startup of ~0.03s included):

| shape | median |
| --- | --- |
| practice (n=17,600, m=50,600) | 0.115s |
| large sparse (n=50,000, m=100,000) | 0.233s |
| dense (n=450, m=100,000) | 0.152s |
| equal-weight (n=20,000, m=100,000, w in 0..2) | 0.125s |
| near-limit weights (n=50,000, m=100,000, w near 2^62) | 0.259s |
| disconnected (n=50,000, m=99,999) | 0.246s |
| long chain (n=50,000, m=49,999) | 0.130s |
| self-loops + duplicates (n=5,000, m=20,000) | 0.065s |

Hidden-test caps are 1.05–1.28s per test; the worst shape here is 0.259s.

---

<sub>Entered on [make.fun](https://make.fun/?ref=1mhjsanj&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>

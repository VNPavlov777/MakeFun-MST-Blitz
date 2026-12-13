# MST Blitz

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/VNPavlov777/MakeFun-MST-Blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/VNPavlov777/MakeFun-MST-Blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree weight for one undirected graph. Python 3.13,
standard library only. Run from the project root in PowerShell.

```powershell
"3 3`n0 1 7`n1 2 2`n0 2 4" | py -3.13 main.py
```

Expected output is `6`. The first line contains `n m`, followed by m lines
of `u v weight` with zero-based vertices. Output is one integer, or -1
if disconnected. A single vertex costs zero.

## Algorithm

Kruskal processes edges in nondecreasing weight order. A negative parent
stores a root's component size with the sign reversed. Union by size and
path compression speed up connectivity checks. Loops are skipped.
Each accepted edge is a lightest edge crossing a component cut, so the
cut property preserves an optimal completion. After n-1 merges the tree
is complete. Fewer merges after all edges imply disconnection.

Time O(m log m + n), space O(n + m) for fixed-width input numbers.

## Verification

```powershell
py -3.13 test_mst.py
py -3.13 benchmark.py
```

The suite runs five subprocess cases and 1,000 seeded comparisons against
heap-based Prim, including negative weights, ties, loops and parallel edges.
An additional regression case covers 50,000 vertices and 100,000 edges,
the official limits, with a total above 2^63. Python integers preserve it.
The benchmark deliberately exceeds contest limits for stress testing.
It shuffles a unit-weight chain with extra edges of weight at
least one. The disconnected case isolates one vertex. The expected answers
are therefore known. Times are median process CPU milliseconds over five
runs after one warm-up, including parsing from memory and excluding data
generation and interpreter startup. They are not leaderboard scores.

[Competition](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · [Submission requirements](https://make.fun/api/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/requirements)

Keep original agent session records private and separate from Git.
Check ownership requirements before the first commit. Submit the public
repository URL and full commit SHA with the required signed entry and
verified session bundle through Make.fun.

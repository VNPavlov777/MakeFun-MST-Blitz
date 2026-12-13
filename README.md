# Minimum Spanning Tree Blitz

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/VNPavlov777/MakeFun-MST-Blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/VNPavlov777/MakeFun-MST-Blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Python 3.13, standard library only. The official kit supplies /input/<id>.in
and expects /output/<id>.out. Without /input, run python main.py with one undirected
graph on stdin. The header n m is followed by m triples u v weight with
zero-based vertices. Assumes n >= 1. Prints the MST weight or -1 if disconnected.

https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

Kruskal processes edges by weight. Each successful union selects a cheapest
edge across a component cut, so the cut property preserves an optimal tree.
After n-1 unions the forest spans all vertices. Fewer unions after exhausting
the edges prove disconnection. The sampled cutoff partitions the edges into
two ordered weight ranges. Even a poor sample preserves the full ordering
between ranges. Union by size and path halving limit traversal costs.
Worst case O(m log(m+1) + n) time and O(n+m) storage for bounded integers.
Parsing uses 128 KiB blocks extended to a line boundary. For m = n-1 a
connected graph is already a tree. In that case unions run in input order
without sorting or retaining the edge list, using O(n) space plus one block.

Run python -B verify.py to compare baseline.py and main.py against heap Prim.
results.txt records the original pre-optimization trial at bf4cf27.
It contains five alternating CPU timings per version in milliseconds
and their medians, including parsing from BytesIO and excluding process startup,
graph generation and output. Windows process timer resolution is coarse.
These synthetic measurements do not predict official scores.

# MST Blitz — fastest Python solver

![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)
![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/azmulta0129/mst-blitz/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/azmulta0129/mst-blitz/reward.svg)

An original entry in make.fun's
["Minimum Spanning Tree Blitz: Fastest Solver Wins"](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty on [make.fun](https://make.fun).

`main.py` (Python 3, standard library only) reads the only file in
`/input/` (`/input/<id>.in`): `n m`, then `m` lines `u v w`. It writes
the minimum spanning tree's total weight — or `-1` when the graph is
disconnected — to `/output/<id>.out`.

It parses all integers in one pass, sorts the edges by weight with the
built-in sort, and runs Kruskal's algorithm with a union-find using
path halving and union by size, stopping as soon as the tree is
complete. Weights are Python integers, so totals beyond 64 bits are
exact.

## License

MIT — see [LICENSE](LICENSE).

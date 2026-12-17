# 32 Road Networks — Fastest Python Shortest Paths

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Wwwxxxyy166/road-networks-shortest-paths/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Wwwxxxyy166/road-networks-shortest-paths/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Reads `T` (1–32) weighted directed road networks from `/input/<id>.in`. Each map gives `N M S` (N ≤ 5000, M ≤ 25000, S ≤ 10 hubs), the hub indices, then `M` roads `u v w` with non-negative weights. For each map it writes one line to `/output/<id>.out`: the number of nodes reachable from the nearest hub and the sum of their shortest distances.

## Approach

- All integers parsed in one C-level pass with `map(int, data.split())`, then stored into adjacency lists.
- Multi-source Dijkstra with `heapq` (valid with zero-weight edges since weights are non-negative), heap entries packed into single ints `(distance << 13) | node`, stale entries skipped, early exit once every node is settled.

## Run

Python 3.13, standard library only:

```sh
python3 -P -s main.py
```

(with `/input/<id>.in` present; falls back to stdin/stdout when `/input` is absent, for the public sample check.)

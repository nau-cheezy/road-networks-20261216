# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/nau-cheezy/road-networks-20261216/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/nau-cheezy/road-networks-20261216/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

`main.py` (Python 3.13, standard library only) reads `T` weighted directed
road networks from `/input/<id>.in` and writes one line per map to
`/output/<id>.out`: the count of nodes reachable from the nearest start hub
and the sum of their shortest distances. Each map is `N M S`, a line of `S`
hub indices, then `M` roads `u v w` (one-way, `0 <= w <= 10^6`).

## Method

- Integers are streamed with `map(int, data.split())` and consumed through
  `zip`/`islice`, so no list of every number in the file is built.
- Roads are packed into one small int each, `(v << 20) | w`, in adjacency
  lists; self-roads are dropped (they can never shorten a distance).
- One multi-source Dijkstra per map from all hubs at once, with heap entries
  packed as `(distance << 13) | node` and the C `_heapq` push/pop, avoiding
  the compile cost of the Python `heapq` module.
- Shortcuts: a map whose every node is a hub answers `N 0` without reading
  its roads into adjacency; a map with no roads answers `S 0`.
- Reachable count and distance sum come from C-level `list.count`/`sum`
  over the distance array (unreached sentinel `10^12`, safely above the
  largest possible distance of about `5 * 10^9`).

## Local checks

- Public sample: `5 11`.
- 300 random small cases (parallel roads, self-roads, zero lengths,
  unreachable nodes, weights up to `10^6`) match a Bellman-Ford brute force.
- Edge pack: one node, no roads, every node a hub, self-roads only,
  all-zero roads, parallel roads, unreachable part, long roads.
- Whole-process runs (Python 3.12, this machine) on generated tests of
  roughly 60,000-80,000 roads: about 0.08-0.14 s per test including
  interpreter start, well inside the 0.75 s cap; two runs byte-identical.

## Run it

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

Cross-checked before submission (16 Dec 2026): sample and edge cases re-run locally.

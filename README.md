# Shortest Path Blitz solver

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Hoshine-yosa/shortest-path-blitz-20261212/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Hoshine-yosa/shortest-path-blitz-20261212/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Python 3.13 entry (`main.py`, standard library only). Reads the single case
from `/input/<id>.in` and writes one answer per query to `/output/<id>.out`.

Approach: packed-edge Dijkstra run once per distinct query source, stopping
as soon as every target asked from that source is settled. Edges are packed
as `(to << 40) | weight` and heap entries as `(distance << 15) | node`, so
the heap compares plain integers. Repeated query pairs are answered through
a single dict lookup each. Distances are exact Python integers.

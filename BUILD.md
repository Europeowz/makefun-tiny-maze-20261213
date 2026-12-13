# Build notes

Competition: u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d
"Tiny Maze Shortest Path: Fewest Python Bytes Wins" ($2, top 3 share $1.00/$0.60/$0.40).
Harness: program/v1, Python 3.13. Smallest compressed repo size wins; every hidden
test must pass.

## Approach

Breadth-first search from S over the maze rows joined into one string, with the
grid padded by `#` on all sides (prefix/suffix of C+1 `#`, `#` between rows), so
a step off any edge lands on a wall and no bounds check is needed. Queue is a
list with a head index (no deque import). Written golfed in two messages:
first a version with explicit bounds checks, then the padded version (495 -> 468 bytes).

## Validation

- All 3 public examples pass byte-identical to the kit references:
  ex1-brief (5, -1), ex2-edges (12 mazes), p1-practice (13 large mazes, 96,473 cells).
- Practice test wall time ~0.10s (cap 4s) on this machine.
- 300 random mazes (1-20 rows/cols, 35% walls, incl. 1xN/Nx1, unreachable, E before S)
  fuzzed against an independent reference BFS: 0 mismatches.

Built in a single Muse session (harness: Muse, model: Muse Spark 1.3) in the
2026-12-13 12:43 CST round. Stage 2 (usage export from muse.db, bundle, repo,
submit) next round, before the deadline 2026-12-17T01:00:00Z.

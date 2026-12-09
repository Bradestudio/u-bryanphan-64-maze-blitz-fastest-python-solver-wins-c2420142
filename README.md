# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Bradestudio/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Bradestudio/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for make.fun bounty
`u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`
($2.00 USDC, top 3 fastest; deadline 15 Dec 2026 08:00 WIB).

## What it does

`main.py` (Python 3.13, stdlib only) reads a batch of mazes from
`/input/<id>.in` and writes one answer per maze to `/output/<id>.out`:
the fewest 4-directional steps from `S` to `E`, or `-1` if unreachable.
File I/O only — stdin/stdout are not used. When the harness stages a case
elsewhere it says so with `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`, which
the program honors (falling back to `/input` and `/output`).

## Method

- **Bit-parallel BFS**: the whole grid is packed into one Python `int`
  (one bit per cell, padded with a wall border so shifts never wrap
  between rows). One BFS layer is a handful of C-speed big-int
  shifts/ands instead of per-cell Python work.
- **Bidirectional, lockstep**: the search expands one layer at a time
  from `S` and from `E`, so an exit shut inside a small pocket is proven
  unreachable in a few layers instead of flooding the whole open area.
- **Layer budget + flat fallback**: mazes needing more than 300
  bidirectional expansions (very long winding corridors) fall back to a
  tight flat-array BFS that visits each open cell once.

## Local timings (Python 3.12; graders run ~4x slower)

| test | time |
|---|---|
| practice test p1 (40 mazes, 212k cells) | ~13 ms |
| 39 serpentine 120x120 (answers 7258) | ~185 ms |
| 26 pocket-unreachable 120x120 | ~1.4 ms |
| 40 open 120x120 | ~21 ms |

Reference program on the graders: 0.19–0.22 s on the practice test.

## Files

- `main.py` — the entry (single file, no imports beyond `os`).

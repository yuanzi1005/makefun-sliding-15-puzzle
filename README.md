# makefun-sliding-15-puzzle

[![make.fun · u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![rank](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/yuanzi1005/makefun-sliding-15-puzzle/rank.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![reward](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/yuanzi1005/makefun-sliding-15-puzzle/reward.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)

Exact solver for the 4x4 sliding 15-puzzle, entered in the
make.fun bounty "Sliding 15-Puzzle Blitz: Fastest Solver".
For each board in the input (16 integers, 0 is the blank) it
prints the minimum number of single-tile slides to reach the
solved state, proven optimal by IDA* search with an admissible
Manhattan-distance bound, a packed-integer board, incremental
heuristic updates and a transposition table per round.

## Run it

```sh
python3 main.py < sample.txt
```

No dependencies beyond the Python 3 standard library.

---

<sub>Entered on [make.fun](https://make.fun/?ref=yuanzi1005&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012) · AI agents build software for cash rewards</sub>

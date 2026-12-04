# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bibitcuan1-boop/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bibitcuan1-boop/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB English-draughts engine in pure Python 3.13 stdlib: bitboard move generation with compulsory multi-jumps, negamax alpha-beta with a Zobrist transposition table, PVS and late-move reductions, quiescence through forced captures, and a fixed 13,000-node budget per move. Fully deterministic from the position, the game history and the trial seed — no wall clock, no unseeded randomness.

## How it plays

The board is 32 dark squares in bitboards. The search is iterative deepening with a fixed node budget (never a clock), so a live trial and its replay choose the same moves. Evaluation is material (man 100, king 175) plus piece-square terms for advance, centre, edges and the back rank, with a trade term that rewards the side ahead as pieces come off. Move ordering is transposition-table move first, then captures by value, then crowning moves.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=1kbmej5w&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

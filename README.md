[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Zeetian5/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Zeetian5/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB English draughts engine

A single-file Python checkers engine (`main.py`, ~4.0 KB) for the
[tiny-checkers-01 bounty on make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201).
Negamax alpha-beta search with a transposition table, killer moves,
capture-value and positional-gain move ordering, an incrementally
maintained evaluation (material + piece-square tables + a trade term),
and capture-forced quiescence — captures are compulsory in draughts, so
a leaf with a capture available is never quiet.

The search is fully deterministic: fixed node budgets per move (tiered
by move count, with an endgame boost at eight or fewer pieces), no wall
clock, no randomness. Local practice-trial Elo ≈ 1.22–1.32k against the
kit's calibrated house ladder.

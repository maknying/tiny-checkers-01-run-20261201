# Tiny Checkers — 4 KB Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/maknying/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/maknying/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A strong 8x8 English draughts (OpenSpiel dialect) engine in under 4 KB of
Python 3.13 standard library, written for the make.fun bounty
tiny-checkers-01-run-20261201.

It plays through the contest env (`POST /game`, `POST /move`): iterative
deepening alpha-beta with a fixed node budget, quiescence through forced
captures, a transposition table, and an evaluation built on material,
piece-square tables, advancement, back-rank guards and an endgame trade
bonus. Fully deterministic — no clock, no unseeded randomness, no model calls.

Run it against the kit env:

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

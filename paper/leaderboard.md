# Leaderboard – 2026-12-24 14:25 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| long + trend + blackout + ML + brake 10% | -8.84% | -10.03% | 46 | 20% | -0.45 | 0 | 46 |
| L/S + news + trend | -9.94% | -14.22% | 233 | 25% | -0.17 | 14 | 311 |
| long + trend + blackout + ML + global | -10.23% | -14.86% | 72 | 21% | -0.49 | 5 | 87 |
| L/S + news + ML | -12.32% | -15.31% | 123 | 24% | -0.31 | 11 | 645 |
| long/short + learner + news | -12.41% | -14.29% | 204 | 25% | -0.24 | 10 | 568 |
| L/S + trend + blackout + intraday + ML | -12.83% | -14.10% | 151 | 32% | -0.28 | 8 | 931 |
| long + trend + blackout + intraday + ML + global | -13.14% | -16.96% | 96 | 28% | -0.36 | 3 | 170 |
| long + trend + blackout + ML | -13.99% | -16.39% | 71 | 18% | -0.53 | 2 | 87 |
| long/short | -14.32% | -26.19% | 524 | 28% | -0.15 | 24 | 0 |
| long + trend + blackout + ML + insider | -14.53% | -16.61% | 74 | 18% | -0.52 | 2 | 84 |
| long + trend + blackout + intraday + ML + insider | -14.83% | -17.11% | 96 | 24% | -0.45 | 2 | 173 |
| long + trend + blackout + intraday + ML | -16.22% | -18.14% | 90 | 20% | -0.60 | 2 | 180 |
| L/S + news + trend + blackout + ML | -16.34% | -17.02% | 132 | 25% | -0.37 | 6 | 488 |
| long/short + learner | -16.48% | -18.45% | 314 | 23% | -0.27 | 19 | 417 |
| L/S + news + blackout | -21.34% | -21.78% | 208 | 26% | -0.37 | 8 | 636 |
| L/S + news + trend + blackout | -21.40% | -21.42% | 201 | 26% | -0.36 | 8 | 409 |
| L/S + news + trend + blackout + ML sizing | -22.10% | -22.66% | 125 | 24% | -0.42 | 6 | 488 |
| long only + learner | -34.63% | -35.75% | 152 | 10% | -0.77 | 12 | 136 |
| long only | -35.00% | -39.61% | 241 | 12% | -0.72 | 21 | 0 |
| random entries, long/short (avg of 5) | -37.35% | -38.35% | 1,052 | 36% | -0.18 | 0 | 0 |
| random entries, long only (avg of 5) | -40.34% | -50.34% | 595 | 24% | -0.45 | 0 | 0 |

## Strategy leaderboard (long + trend + blackout + ML)

Sum of R (1R = the planned loss) per strategy and asset. *Skipped* = trades the learner refused, followed without money: a negative average means skipping them was right.

| strategy | asset | R 7d | R 30d | R all | trades | win % | avg R | skipped | skipped avg R |
|---|---|---|---|---|---|---|---|---|---|
| donchian_trend | TSLA | +0.00 | +1.19 | -0.20 | 2 | 50% | -0.10 | 2 | -0.19 |
| rsi2_reversion | AVGO | +0.00 | +0.29 | -0.72 | 2 | 50% | -0.36 | 2 | +0.99 |
| donchian_trend | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.00 |
| donchian_trend | AMD | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 2 | -1.10 |
| donchian_trend | MSFT | +0.00 | +0.00 | +0.97 | 2 | 50% | +0.49 | 1 | -1.02 |
| donchian_trend | META | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.01 |
| donchian_trend | NVDA | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 0 | – |
| donchian_trend | BTC | +0.00 | +0.00 | -1.72 | 1 | 0% | -1.72 | 3 | -1.17 |
| donchian_trend | USO | +0.00 | +0.00 | +2.20 | 2 | 100% | +1.10 | 2 | -1.82 |
| donchian_trend | QQQ | +0.00 | +0.00 | -1.33 | 1 | 0% | -1.33 | 0 | – |
| donchian_trend | SOL | +0.00 | +0.00 | -0.91 | 1 | 0% | -0.91 | 0 | – |
| donchian_trend | TLT | +0.00 | +0.00 | -2.67 | 2 | 0% | -1.34 | 3 | -0.76 |
| rsi2_reversion | AMD | +0.00 | +0.00 | -2.02 | 2 | 0% | -1.01 | 2 | -1.37 |
| donchian_trend | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 3 | +2.02 |
| rsi2_reversion | AMZN | +0.00 | +0.00 | -0.04 | 3 | 33% | -0.01 | 4 | -0.65 |
| donchian_trend | GOOGL | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 0 | – |
| squeeze_breakout | TLT | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 3 | -0.14 |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.09 |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| rsi2_reversion | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.43 |
| rsi2_reversion | GOOGL | +0.00 | +0.00 | +0.42 | 3 | 33% | +0.14 | 0 | – |
| rsi2_reversion | IWM | +0.00 | +0.00 | -2.03 | 2 | 0% | -1.01 | 0 | – |
| rsi2_reversion | JPM | +0.00 | +0.00 | -3.90 | 3 | 0% | -1.30 | 2 | +1.82 |
| rsi2_reversion | MSFT | +0.00 | +0.00 | -1.43 | 2 | 0% | -0.72 | 3 | +0.20 |
| rsi2_reversion | TLT | +0.00 | +0.00 | -0.03 | 2 | 50% | -0.02 | 7 | -0.99 |
| rsi2_reversion | NVDA | +0.00 | +0.00 | -1.61 | 3 | 33% | -0.54 | 1 | -1.02 |
| rsi2_reversion | QQQ | +0.00 | +0.00 | -0.92 | 2 | 50% | -0.46 | 2 | -1.02 |
| rsi2_reversion | SOL | +0.00 | +0.00 | -1.45 | 1 | 0% | -1.45 | 2 | -1.41 |
| rsi2_reversion | USO | +0.00 | +0.00 | -1.12 | 1 | 0% | -1.12 | 3 | +0.86 |
| rsi2_reversion | TSLA | +0.00 | +0.00 | -2.50 | 5 | 20% | -0.50 | 5 | -1.25 |
| rsi2_reversion | XOM | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 4 | +1.31 |
| squeeze_breakout | AMD | +0.00 | +0.00 | -0.44 | 1 | 0% | -0.44 | 0 | – |
| squeeze_breakout | USO | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 2 | +0.07 |
| squeeze_breakout | NVDA | +0.00 | +0.00 | -0.15 | 1 | 0% | -0.15 | 0 | – |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.10 | 1 | 100% | +0.10 | 3 | -1.21 |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | JPM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 1 | -0.36 |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| squeeze_breakout | TSLA | +0.00 | +0.00 | -1.16 | 1 | 0% | -1.16 | 1 | -1.95 |
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 0 | – |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| rsi2_reversion | AAPL | +0.00 | -0.11 | -1.22 | 3 | 0% | -0.41 | 2 | +1.14 |
| rsi2_reversion | META | +0.00 | -0.35 | -1.59 | 6 | 17% | -0.26 | 0 | – |
| squeeze_breakout | AAPL | +0.00 | -0.38 | -0.88 | 2 | 0% | -0.44 | 2 | -0.56 |
| donchian_trend | AAPL | +0.00 | -1.01 | -4.18 | 4 | 0% | -1.04 | 1 | -1.93 |

## ML learner, out of sample

Refitted 46 times. 5302 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2317 trades, avg +0.03R. Skipped: 2985, avg -0.03R.


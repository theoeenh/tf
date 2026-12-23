# Leaderboard – 2026-12-23 14:26 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| long + trend + blackout + ML + brake 10% | -8.86% | -10.05% | 43 | 19% | -0.49 | 0 | 39 |
| L/S + news + trend | -9.90% | -13.44% | 231 | 25% | -0.16 | 16 | 309 |
| long + trend + blackout + intraday + ML + global | -10.30% | -15.31% | 86 | 28% | -0.39 | 5 | 175 |
| long + trend + blackout + ML + global | -11.30% | -15.98% | 69 | 19% | -0.54 | 6 | 89 |
| L/S + news + ML | -11.99% | -14.32% | 122 | 25% | -0.29 | 10 | 639 |
| long/short + learner + news | -12.41% | -14.29% | 202 | 26% | -0.23 | 12 | 562 |
| L/S + trend + blackout + intraday + ML | -13.60% | -15.03% | 155 | 31% | -0.29 | 5 | 916 |
| long + trend + blackout + intraday + ML + insider | -14.54% | -17.40% | 85 | 25% | -0.41 | 1 | 177 |
| long + trend + blackout + ML | -14.59% | -16.98% | 72 | 18% | -0.55 | 2 | 85 |
| long + trend + blackout + ML + insider | -14.64% | -16.72% | 74 | 16% | -0.55 | 2 | 83 |
| long + trend + blackout + intraday + ML | -14.82% | -16.40% | 82 | 20% | -0.56 | 2 | 177 |
| L/S + news + trend + blackout + ML | -15.33% | -16.15% | 129 | 26% | -0.34 | 6 | 489 |
| long/short | -15.59% | -26.19% | 518 | 28% | -0.15 | 24 | 0 |
| long/short + learner | -16.32% | -18.45% | 313 | 23% | -0.26 | 18 | 411 |
| L/S + news + trend + blackout | -21.35% | -21.35% | 201 | 26% | -0.36 | 9 | 407 |
| L/S + news + trend + blackout + ML sizing | -21.92% | -22.60% | 123 | 25% | -0.41 | 6 | 488 |
| L/S + news + blackout | -22.05% | -22.22% | 213 | 26% | -0.38 | 10 | 626 |
| long only + learner | -35.38% | -35.75% | 151 | 10% | -0.76 | 12 | 132 |
| long only | -35.71% | -39.61% | 238 | 13% | -0.72 | 20 | 0 |
| random entries, long only (avg of 5) | -37.60% | -48.06% | 566 | 23% | -0.45 | 0 | 0 |
| random entries, long/short (avg of 5) | -39.22% | -39.92% | 1,061 | 35% | -0.20 | 0 | 0 |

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
| rsi2_reversion | AMD | +0.00 | +0.00 | -3.75 | 3 | 0% | -1.25 | 1 | -1.01 |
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
| rsi2_reversion | TLT | +0.00 | +0.00 | -0.03 | 2 | 50% | -0.02 | 6 | -0.98 |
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

Refitted 46 times. 5301 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2320 trades, avg +0.03R. Skipped: 2981, avg -0.03R.


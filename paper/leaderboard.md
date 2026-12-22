# Leaderboard – 2026-12-22 14:25 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| L/S + news + trend | -8.51% | -13.27% | 225 | 26% | -0.13 | 17 | 301 |
| long + trend + blackout + ML + brake 10% | -8.84% | -10.03% | 46 | 20% | -0.45 | 0 | 46 |
| L/S + news + ML | -10.71% | -14.78% | 116 | 25% | -0.27 | 13 | 628 |
| long/short + learner + news | -10.79% | -14.29% | 197 | 26% | -0.21 | 13 | 550 |
| long + trend + blackout + ML + global | -11.31% | -15.53% | 74 | 22% | -0.49 | 6 | 82 |
| long + trend + blackout + intraday + ML + global | -12.00% | -16.20% | 95 | 28% | -0.36 | 5 | 164 |
| L/S + news + trend + blackout + ML | -12.65% | -13.47% | 122 | 27% | -0.30 | 8 | 482 |
| L/S + trend + blackout + intraday + ML | -13.58% | -14.79% | 148 | 30% | -0.29 | 11 | 902 |
| long/short | -14.55% | -25.29% | 506 | 29% | -0.13 | 26 | 0 |
| long + trend + blackout + ML + insider | -14.87% | -17.06% | 73 | 18% | -0.53 | 2 | 82 |
| long + trend + blackout + intraday + ML + insider | -15.06% | -17.07% | 94 | 24% | -0.47 | 2 | 165 |
| long/short + learner | -15.51% | -18.45% | 305 | 24% | -0.25 | 19 | 403 |
| long + trend + blackout + ML | -16.46% | -18.22% | 75 | 16% | -0.59 | 2 | 80 |
| long + trend + blackout + intraday + ML | -16.59% | -18.14% | 89 | 20% | -0.59 | 1 | 170 |
| L/S + news + trend + blackout + ML sizing | -19.30% | -20.04% | 116 | 26% | -0.36 | 8 | 481 |
| L/S + news + trend + blackout | -20.50% | -20.68% | 197 | 26% | -0.34 | 11 | 396 |
| L/S + news + blackout | -20.91% | -21.18% | 209 | 27% | -0.36 | 11 | 614 |
| long only + learner | -34.15% | -35.75% | 147 | 10% | -0.77 | 9 | 130 |
| long only | -35.06% | -39.61% | 234 | 12% | -0.72 | 16 | 0 |
| random entries, long/short (avg of 5) | -39.15% | -39.82% | 1,032 | 35% | -0.21 | 0 | 0 |
| random entries, long only (avg of 5) | -43.33% | -51.94% | 585 | 22% | -0.48 | 0 | 0 |

## Strategy leaderboard (long + trend + blackout + ML)

Sum of R (1R = the planned loss) per strategy and asset. *Skipped* = trades the learner refused, followed without money: a negative average means skipping them was right.

| strategy | asset | R 7d | R 30d | R all | trades | win % | avg R | skipped | skipped avg R |
|---|---|---|---|---|---|---|---|---|---|
| donchian_trend | TSLA | +0.00 | +1.19 | -0.20 | 2 | 50% | -0.10 | 2 | -0.19 |
| rsi2_reversion | AVGO | +0.00 | +0.29 | -0.72 | 2 | 50% | -0.36 | 2 | +0.99 |
| donchian_trend | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.00 |
| donchian_trend | AMD | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.00 |
| donchian_trend | MSFT | +0.00 | +0.00 | +0.97 | 2 | 50% | +0.49 | 1 | -1.02 |
| donchian_trend | META | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.01 |
| donchian_trend | NVDA | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 0 | – |
| donchian_trend | BTC | +0.00 | +0.00 | -1.72 | 1 | 0% | -1.72 | 3 | -1.17 |
| rsi2_reversion | AMD | +0.00 | +0.00 | -2.02 | 2 | 0% | -1.01 | 1 | -1.72 |
| donchian_trend | QQQ | +0.00 | +0.00 | -1.33 | 1 | 0% | -1.33 | 0 | – |
| donchian_trend | SOL | +0.00 | +0.00 | -0.91 | 1 | 0% | -0.91 | 0 | – |
| donchian_trend | USO | +0.00 | +0.00 | -0.42 | 3 | 67% | -0.14 | 1 | -1.01 |
| donchian_trend | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 3 | +2.02 |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| rsi2_reversion | AMZN | +0.00 | +0.00 | -1.05 | 4 | 25% | -0.26 | 3 | -0.52 |
| donchian_trend | GOOGL | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 0 | – |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| squeeze_breakout | AMD | +0.00 | +0.00 | -0.44 | 1 | 0% | -0.44 | 0 | – |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.09 |
| rsi2_reversion | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.43 |
| rsi2_reversion | GOOGL | +0.00 | +0.00 | +0.42 | 3 | 33% | +0.14 | 0 | – |
| rsi2_reversion | IWM | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.01 |
| rsi2_reversion | JPM | +0.00 | +0.00 | -3.90 | 3 | 0% | -1.30 | 2 | +1.82 |
| rsi2_reversion | MSFT | +0.00 | +0.00 | -1.43 | 2 | 0% | -0.72 | 3 | +0.20 |
| rsi2_reversion | TLT | +0.00 | +0.00 | -0.03 | 2 | 50% | -0.02 | 6 | -0.98 |
| rsi2_reversion | NVDA | +0.00 | +0.00 | -1.61 | 3 | 33% | -0.54 | 1 | -1.02 |
| rsi2_reversion | QQQ | +0.00 | +0.00 | -0.92 | 2 | 50% | -0.46 | 2 | -1.02 |
| rsi2_reversion | SOL | +0.00 | +0.00 | -1.45 | 1 | 0% | -1.45 | 2 | -1.41 |
| rsi2_reversion | USO | +0.00 | +0.00 | -2.67 | 2 | 0% | -1.34 | 2 | +2.07 |
| rsi2_reversion | TSLA | +0.00 | +0.00 | -2.50 | 5 | 20% | -0.50 | 5 | -1.25 |
| rsi2_reversion | XOM | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 4 | +1.31 |
| squeeze_breakout | AAPL | +0.00 | +0.00 | -0.49 | 1 | 0% | -0.49 | 3 | -0.50 |
| squeeze_breakout | TLT | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 3 | -0.14 |
| squeeze_breakout | NVDA | +0.00 | +0.00 | -0.15 | 1 | 0% | -0.15 | 0 | – |
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 0 | – |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.88 |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | JPM | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 0 | – |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 1 | -0.36 |
| squeeze_breakout | USO | +0.00 | +0.00 | -0.20 | 2 | 0% | -0.10 | 1 | +0.28 |
| squeeze_breakout | TSLA | +0.00 | +0.00 | -1.16 | 1 | 0% | -1.16 | 1 | -1.95 |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| rsi2_reversion | AAPL | +0.00 | -0.11 | -1.22 | 3 | 0% | -0.41 | 2 | +1.14 |
| rsi2_reversion | META | +0.00 | -0.35 | -1.59 | 6 | 17% | -0.26 | 0 | – |
| donchian_trend | AAPL | +0.00 | -1.01 | -4.18 | 4 | 0% | -1.04 | 1 | -1.93 |
| donchian_trend | TLT | -1.03 | -1.03 | -3.93 | 4 | 0% | -0.98 | 1 | -1.03 |

## ML learner, out of sample

Refitted 46 times. 5300 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2316 trades, avg +0.03R. Skipped: 2984, avg -0.02R.


# Leaderboard – 2026-12-21 14:26 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| L/S + news + trend | -8.04% | -13.27% | 218 | 27% | -0.09 | 19 | 298 |
| long + trend + blackout + ML + brake 10% | -8.86% | -10.05% | 43 | 19% | -0.49 | 0 | 39 |
| long/short + learner + news | -10.54% | -14.29% | 191 | 26% | -0.23 | 17 | 542 |
| L/S + news + ML | -10.95% | -14.78% | 115 | 25% | -0.27 | 9 | 615 |
| long + trend + blackout + intraday + ML + global | -12.09% | -15.74% | 91 | 29% | -0.37 | 6 | 163 |
| long + trend + blackout + ML + global | -12.67% | -16.19% | 69 | 17% | -0.59 | 7 | 86 |
| long/short | -14.04% | -24.73% | 497 | 29% | -0.12 | 26 | 0 |
| L/S + trend + blackout + intraday + ML | -14.14% | -15.33% | 148 | 30% | -0.30 | 7 | 892 |
| L/S + news + trend + blackout + ML | -14.26% | -14.96% | 124 | 27% | -0.31 | 7 | 472 |
| long + trend + blackout + intraday + ML + insider | -14.72% | -16.93% | 92 | 24% | -0.44 | 1 | 163 |
| long + trend + blackout + ML + insider | -15.21% | -16.60% | 73 | 16% | -0.56 | 2 | 82 |
| long/short + learner | -15.38% | -18.45% | 299 | 24% | -0.25 | 19 | 398 |
| long + trend + blackout + ML | -15.62% | -17.04% | 73 | 18% | -0.56 | 2 | 81 |
| long + trend + blackout + intraday + ML | -16.74% | -17.96% | 86 | 19% | -0.60 | 2 | 169 |
| L/S + news + trend + blackout | -19.62% | -20.07% | 192 | 27% | -0.33 | 14 | 394 |
| L/S + news + blackout | -19.97% | -20.16% | 205 | 27% | -0.35 | 13 | 607 |
| L/S + news + trend + blackout + ML sizing | -20.25% | -20.82% | 118 | 25% | -0.38 | 7 | 471 |
| long only + learner | -34.40% | -35.75% | 144 | 8% | -0.82 | 9 | 129 |
| random entries, long/short (avg of 5) | -34.93% | -36.19% | 1,029 | 36% | -0.18 | 0 | 0 |
| long only | -35.52% | -39.61% | 230 | 12% | -0.75 | 16 | 0 |
| random entries, long only (avg of 5) | -44.22% | -52.45% | 570 | 21% | -0.52 | 0 | 0 |

## Strategy leaderboard (long + trend + blackout + ML)

Sum of R (1R = the planned loss) per strategy and asset. *Skipped* = trades the learner refused, followed without money: a negative average means skipping them was right.

| strategy | asset | R 7d | R 30d | R all | trades | win % | avg R | skipped | skipped avg R |
|---|---|---|---|---|---|---|---|---|---|
| donchian_trend | TSLA | +0.00 | +1.19 | -0.20 | 2 | 50% | -0.10 | 2 | -0.19 |
| rsi2_reversion | AVGO | +0.00 | +0.29 | -0.72 | 2 | 50% | -0.36 | 1 | -1.01 |
| donchian_trend | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.00 |
| donchian_trend | AMD | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.00 |
| donchian_trend | MSFT | +0.00 | +0.00 | +0.97 | 2 | 50% | +0.49 | 1 | -1.02 |
| donchian_trend | META | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.01 |
| donchian_trend | NVDA | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 0 | – |
| donchian_trend | BTC | +0.00 | +0.00 | -1.72 | 1 | 0% | -1.72 | 3 | -1.17 |
| rsi2_reversion | AMD | +0.00 | +0.00 | -3.75 | 3 | 0% | -1.25 | 0 | – |
| donchian_trend | QQQ | +0.00 | +0.00 | -1.33 | 1 | 0% | -1.33 | 0 | – |
| donchian_trend | SOL | +0.00 | +0.00 | -0.91 | 1 | 0% | -0.91 | 0 | – |
| donchian_trend | USO | +0.00 | +0.00 | +2.20 | 2 | 100% | +1.10 | 2 | -1.82 |
| donchian_trend | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 3 | +2.02 |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| rsi2_reversion | AMZN | +0.00 | +0.00 | -0.04 | 3 | 33% | -0.01 | 4 | -0.65 |
| donchian_trend | GOOGL | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 0 | – |
| squeeze_breakout | TLT | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 3 | -0.14 |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.09 |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.10 | 1 | 100% | +0.10 | 3 | -1.21 |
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
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 0 | – |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | JPM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 1 | -0.36 |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| squeeze_breakout | TSLA | +0.00 | +0.00 | -1.16 | 1 | 0% | -1.16 | 1 | -1.95 |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| rsi2_reversion | AAPL | +0.00 | -0.11 | -1.22 | 3 | 0% | -0.41 | 2 | +1.14 |
| rsi2_reversion | META | +0.00 | -0.35 | -1.59 | 6 | 17% | -0.26 | 0 | – |
| squeeze_breakout | AAPL | +0.00 | -0.38 | -0.88 | 2 | 0% | -0.44 | 2 | -0.56 |
| donchian_trend | AAPL | +0.00 | -1.01 | -4.18 | 4 | 0% | -1.04 | 1 | -1.93 |
| donchian_trend | TLT | -1.03 | -1.03 | -3.70 | 3 | 0% | -1.23 | 2 | -0.63 |

## ML learner, out of sample

Refitted 46 times. 5299 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2310 trades, avg +0.03R. Skipped: 2989, avg -0.02R.


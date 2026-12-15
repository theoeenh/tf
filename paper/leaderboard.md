# Leaderboard – 2026-12-15 14:25 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| L/S + news + trend | +6.51% | -14.05% | 181 | 28% | -0.02 | 17 | 282 |
| L/S + trend + blackout + intraday + ML | -6.55% | -11.93% | 132 | 33% | -0.21 | 10 | 822 |
| L/S + news + ML | -8.17% | -13.88% | 102 | 27% | -0.23 | 6 | 562 |
| long/short | -9.29% | -23.60% | 450 | 28% | -0.13 | 30 | 0 |
| long + trend + blackout + ML + brake 10% | -9.38% | -10.29% | 50 | 18% | -0.56 | 0 | 60 |
| long/short + learner | -9.67% | -16.83% | 261 | 27% | -0.16 | 22 | 391 |
| L/S + news + trend + blackout | -11.70% | -16.06% | 182 | 29% | -0.23 | 11 | 362 |
| L/S + news + trend + blackout + ML | -11.95% | -14.10% | 118 | 27% | -0.33 | 7 | 430 |
| long/short + learner + news | -12.24% | -19.12% | 184 | 24% | -0.32 | 16 | 477 |
| long + trend + blackout + ML + insider | -12.60% | -13.90% | 69 | 19% | -0.50 | 0 | 82 |
| long + trend + blackout + intraday + ML + insider | -13.23% | -15.15% | 91 | 24% | -0.41 | 0 | 159 |
| long + trend + blackout + ML + global | -14.58% | -15.36% | 69 | 19% | -0.57 | 2 | 81 |
| L/S + news + trend + blackout + ML sizing | -15.99% | -19.39% | 110 | 27% | -0.32 | 7 | 432 |
| long + trend + blackout + intraday + ML | -16.22% | -18.33% | 99 | 25% | -0.43 | 0 | 146 |
| long + trend + blackout + ML | -16.37% | -18.17% | 76 | 16% | -0.62 | 1 | 74 |
| long + trend + blackout + intraday + ML + global | -16.63% | -17.74% | 98 | 26% | -0.46 | 2 | 148 |
| L/S + news + blackout | -18.49% | -22.34% | 175 | 27% | -0.35 | 14 | 579 |
| long only + learner | -27.05% | -27.05% | 97 | 7% | -0.83 | 3 | 162 |
| random entries, long/short (avg of 5) | -29.80% | -31.31% | 954 | 36% | -0.17 | 0 | 0 |
| long only | -38.40% | -39.31% | 220 | 11% | -0.76 | 6 | 0 |
| random entries, long only (avg of 5) | -45.01% | -47.49% | 527 | 19% | -0.60 | 0 | 0 |

## Strategy leaderboard (long + trend + blackout + ML)

Sum of R (1R = the planned loss) per strategy and asset. *Skipped* = trades the learner refused, followed without money: a negative average means skipping them was right.

| strategy | asset | R 7d | R 30d | R all | trades | win % | avg R | skipped | skipped avg R |
|---|---|---|---|---|---|---|---|---|---|
| rsi2_reversion | AMZN | +0.00 | +1.99 | -0.04 | 3 | 33% | -0.01 | 4 | -0.65 |
| donchian_trend | TSLA | +0.00 | +1.19 | -1.21 | 3 | 33% | -0.40 | 1 | +0.62 |
| rsi2_reversion | AVGO | +0.00 | +0.29 | -0.72 | 2 | 50% | -0.36 | 1 | -1.01 |
| donchian_trend | AMD | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.00 |
| donchian_trend | MSFT | +0.00 | +0.00 | +0.97 | 2 | 50% | +0.49 | 1 | -1.02 |
| donchian_trend | META | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.01 |
| donchian_trend | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.00 |
| donchian_trend | BTC | +0.00 | +0.00 | -1.72 | 1 | 0% | -1.72 | 3 | -1.17 |
| donchian_trend | USO | +0.00 | +0.00 | -0.42 | 3 | 67% | -0.14 | 1 | -1.01 |
| donchian_trend | QQQ | +0.00 | +0.00 | -1.33 | 1 | 0% | -1.33 | 0 | – |
| donchian_trend | SOL | +0.00 | +0.00 | -0.91 | 1 | 0% | -0.91 | 0 | – |
| donchian_trend | TLT | +0.00 | +0.00 | -2.91 | 3 | 0% | -0.97 | 1 | -1.03 |
| rsi2_reversion | AMD | +0.00 | +0.00 | -3.75 | 3 | 0% | -1.25 | 0 | – |
| donchian_trend | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 3 | +2.02 |
| donchian_trend | NVDA | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 0 | – |
| donchian_trend | GOOGL | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| squeeze_breakout | TLT | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 2 | -0.20 |
| squeeze_breakout | NVDA | +0.00 | +0.00 | -0.15 | 1 | 0% | -0.15 | 0 | – |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| rsi2_reversion | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.43 |
| rsi2_reversion | GOOGL | +0.00 | +0.00 | -1.56 | 2 | 0% | -0.78 | 0 | – |
| rsi2_reversion | SOL | +0.00 | +0.00 | -1.45 | 1 | 0% | -1.45 | 2 | -1.41 |
| rsi2_reversion | QQQ | +0.00 | +0.00 | -0.92 | 2 | 50% | -0.46 | 2 | -1.02 |
| rsi2_reversion | NVDA | +0.00 | +0.00 | -1.61 | 3 | 33% | -0.54 | 1 | -1.02 |
| rsi2_reversion | USO | +0.00 | +0.00 | -1.12 | 1 | 0% | -1.12 | 3 | +0.86 |
| rsi2_reversion | TSLA | +0.00 | +0.00 | -3.52 | 6 | 17% | -0.59 | 4 | -1.31 |
| rsi2_reversion | XOM | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 4 | +1.31 |
| rsi2_reversion | TLT | +0.00 | +0.00 | -1.14 | 3 | 33% | -0.38 | 4 | -0.88 |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.88 |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.09 |
| squeeze_breakout | AMD | +0.00 | +0.00 | -0.44 | 1 | 0% | -0.44 | 0 | – |
| squeeze_breakout | USO | +0.00 | +0.00 | +0.23 | 2 | 50% | +0.11 | 1 | -0.15 |
| squeeze_breakout | TSLA | +0.00 | +0.00 | -1.16 | 1 | 0% | -1.16 | 1 | -1.95 |
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 0 | – |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| squeeze_breakout | JPM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 1 | -0.36 |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| rsi2_reversion | AAPL | +0.00 | -0.11 | -1.22 | 3 | 0% | -0.41 | 2 | +1.14 |
| rsi2_reversion | META | -0.35 | -0.35 | -1.59 | 6 | 17% | -0.26 | 0 | – |
| squeeze_breakout | AAPL | +0.00 | -0.38 | -1.89 | 3 | 0% | -0.63 | 1 | -0.10 |
| rsi2_reversion | MSFT | +0.00 | -1.01 | -1.43 | 2 | 0% | -0.72 | 3 | +0.20 |
| rsi2_reversion | IWM | +0.00 | -1.01 | -2.03 | 2 | 0% | -1.01 | 0 | – |
| donchian_trend | AAPL | +0.00 | -2.04 | -4.18 | 4 | 0% | -1.04 | 1 | -1.93 |
| rsi2_reversion | JPM | +0.00 | -3.90 | -3.90 | 3 | 0% | -1.30 | 2 | +1.82 |

## ML learner, out of sample

Refitted 46 times. 5297 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2310 trades, avg +0.03R. Skipped: 2987, avg -0.04R.


# Leaderboard – 2026-12-29 14:25 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| long + trend + blackout + ML + brake 10% | -8.86% | -10.05% | 43 | 19% | -0.49 | 0 | 39 |
| L/S + news + trend | -10.34% | -14.32% | 234 | 25% | -0.17 | 15 | 319 |
| long + trend + blackout + ML | -11.04% | -13.44% | 69 | 20% | -0.45 | 1 | 89 |
| long + trend + blackout + ML + global | -12.25% | -15.93% | 72 | 19% | -0.52 | 3 | 91 |
| L/S + news + ML | -12.56% | -14.78% | 126 | 25% | -0.27 | 9 | 666 |
| long/short + learner + news | -12.98% | -14.29% | 205 | 25% | -0.25 | 14 | 591 |
| long + trend + blackout + ML + insider | -14.77% | -16.46% | 74 | 18% | -0.52 | 1 | 88 |
| L/S + trend + blackout + intraday + ML | -14.82% | -16.26% | 155 | 31% | -0.30 | 5 | 946 |
| long/short | -15.58% | -26.19% | 542 | 28% | -0.16 | 23 | 0 |
| long + trend + blackout + intraday + ML + global | -15.73% | -16.95% | 90 | 26% | -0.47 | 1 | 183 |
| long + trend + blackout + intraday + ML + insider | -16.63% | -19.20% | 96 | 24% | -0.43 | 2 | 182 |
| long + trend + blackout + intraday + ML | -17.21% | -18.76% | 92 | 22% | -0.52 | 4 | 181 |
| long/short + learner | -17.39% | -18.45% | 315 | 23% | -0.27 | 19 | 431 |
| L/S + news + trend + blackout + ML | -17.80% | -18.80% | 135 | 25% | -0.39 | 5 | 497 |
| L/S + news + blackout | -22.07% | -22.30% | 208 | 26% | -0.37 | 11 | 662 |
| L/S + news + trend + blackout | -22.51% | -22.51% | 205 | 26% | -0.36 | 9 | 416 |
| L/S + news + trend + blackout + ML sizing | -25.17% | -26.08% | 127 | 23% | -0.48 | 5 | 498 |
| long only + learner | -35.13% | -36.20% | 155 | 10% | -0.76 | 14 | 148 |
| long only | -35.58% | -39.61% | 257 | 14% | -0.68 | 20 | 0 |
| random entries, long/short (avg of 5) | -38.19% | -38.97% | 1,111 | 36% | -0.18 | 0 | 0 |
| random entries, long only (avg of 5) | -39.38% | -49.86% | 588 | 24% | -0.42 | 0 | 0 |

## Strategy leaderboard (long + trend + blackout + ML)

Sum of R (1R = the planned loss) per strategy and asset. *Skipped* = trades the learner refused, followed without money: a negative average means skipping them was right.

| strategy | asset | R 7d | R 30d | R all | trades | win % | avg R | skipped | skipped avg R |
|---|---|---|---|---|---|---|---|---|---|
| donchian_trend | AMZN | +2.10 | +2.10 | +2.10 | 1 | 100% | +2.10 | 0 | – |
| donchian_trend | TSLA | +0.00 | +1.19 | -0.20 | 2 | 50% | -0.10 | 3 | -0.46 |
| rsi2_reversion | AVGO | +0.00 | +0.29 | +0.29 | 1 | 100% | +0.29 | 2 | +0.99 |
| donchian_trend | BTC | +0.00 | +0.00 | -1.72 | 1 | 0% | -1.72 | 3 | -1.17 |
| donchian_trend | NVDA | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 0 | – |
| donchian_trend | GOOGL | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 0 | – |
| donchian_trend | META | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.01 |
| donchian_trend | MSFT | +0.00 | +0.00 | +0.97 | 2 | 50% | +0.49 | 1 | -1.02 |
| donchian_trend | AMD | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 2 | -1.10 |
| rsi2_reversion | AMD | +0.00 | +0.00 | -2.02 | 2 | 0% | -1.01 | 3 | -1.25 |
| donchian_trend | QQQ | +0.00 | +0.00 | -1.33 | 1 | 0% | -1.33 | 1 | -1.02 |
| donchian_trend | SOL | +0.00 | +0.00 | -0.91 | 1 | 0% | -0.91 | 0 | – |
| donchian_trend | USO | +0.00 | +0.00 | -0.42 | 3 | 67% | -0.14 | 1 | -1.01 |
| donchian_trend | XOM | +0.00 | +0.00 | +2.98 | 1 | 100% | +2.98 | 2 | +1.53 |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| rsi2_reversion | AMZN | +0.00 | +0.00 | -0.22 | 3 | 33% | -0.07 | 4 | -0.65 |
| donchian_trend | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.00 |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| squeeze_breakout | AMD | +0.00 | +0.00 | -0.44 | 1 | 0% | -0.44 | 0 | – |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.09 |
| rsi2_reversion | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.43 |
| rsi2_reversion | GOOGL | +0.00 | +0.00 | -1.56 | 2 | 0% | -0.78 | 0 | – |
| rsi2_reversion | IWM | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.01 |
| rsi2_reversion | JPM | +0.00 | +0.00 | -3.90 | 3 | 0% | -1.30 | 2 | +1.82 |
| rsi2_reversion | MSFT | +0.00 | +0.00 | -2.51 | 3 | 0% | -0.84 | 2 | +0.84 |
| rsi2_reversion | TLT | +0.00 | +0.00 | -0.03 | 2 | 50% | -0.02 | 7 | -0.99 |
| rsi2_reversion | NVDA | +0.00 | +0.00 | -1.61 | 3 | 33% | -0.54 | 1 | -1.02 |
| rsi2_reversion | QQQ | +0.00 | +0.00 | -0.92 | 2 | 50% | -0.46 | 2 | -1.02 |
| rsi2_reversion | SOL | +0.00 | +0.00 | -1.45 | 1 | 0% | -1.45 | 2 | -1.41 |
| rsi2_reversion | USO | +0.00 | +0.00 | -2.67 | 2 | 0% | -1.34 | 2 | +2.07 |
| rsi2_reversion | TSLA | +0.00 | +0.00 | -3.04 | 3 | 0% | -1.01 | 5 | -1.34 |
| rsi2_reversion | XOM | +0.00 | +0.00 | +1.97 | 2 | 50% | +0.98 | 3 | +0.75 |
| squeeze_breakout | AAPL | +0.00 | +0.00 | -0.49 | 1 | 0% | -0.49 | 3 | -0.50 |
| squeeze_breakout | TLT | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.36 |
| squeeze_breakout | NVDA | +0.00 | +0.00 | -0.15 | 1 | 0% | -0.15 | 0 | – |
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 0 | – |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.88 |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | JPM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 1 | -0.36 |
| squeeze_breakout | USO | +0.00 | +0.00 | +1.26 | 2 | 50% | +0.63 | 1 | -0.15 |
| squeeze_breakout | TSLA | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.95 |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| rsi2_reversion | AAPL | +0.00 | -0.11 | -1.22 | 3 | 0% | -0.41 | 2 | +1.14 |
| rsi2_reversion | META | +0.00 | -0.35 | -1.59 | 6 | 17% | -0.26 | 1 | +2.99 |
| donchian_trend | AAPL | +0.00 | -1.01 | -4.18 | 4 | 0% | -1.04 | 1 | -1.93 |
| donchian_trend | TLT | +0.00 | -1.03 | -2.05 | 2 | 0% | -1.03 | 3 | -0.97 |

## ML learner, out of sample

Refitted 46 times. 5305 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2312 trades, avg +0.04R. Skipped: 2993, avg -0.03R.


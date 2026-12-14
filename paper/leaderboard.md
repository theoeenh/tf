# Leaderboard – 2026-12-14 14:25 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| L/S + news + trend | +0.30% | -15.26% | 195 | 26% | -0.11 | 18 | 270 |
| long/short + learner | -6.25% | -16.32% | 243 | 26% | -0.20 | 20 | 394 |
| L/S + trend + blackout + intraday + ML | -9.16% | -13.57% | 132 | 34% | -0.21 | 12 | 810 |
| long/short + learner + news | -9.83% | -15.42% | 173 | 24% | -0.32 | 18 | 478 |
| long + trend + blackout + ML + brake 10% | -9.85% | -10.58% | 52 | 17% | -0.56 | 0 | 59 |
| long/short | -11.39% | -23.59% | 443 | 28% | -0.15 | 29 | 0 |
| L/S + news + ML | -12.26% | -16.85% | 109 | 24% | -0.37 | 8 | 547 |
| L/S + news + trend + blackout + ML | -13.18% | -14.24% | 114 | 27% | -0.32 | 7 | 425 |
| L/S + news + trend + blackout | -13.42% | -16.06% | 180 | 29% | -0.23 | 10 | 356 |
| long + trend + blackout + intraday + ML + global | -13.92% | -15.81% | 94 | 27% | -0.40 | 0 | 153 |
| long + trend + blackout + ML | -14.43% | -15.46% | 67 | 16% | -0.60 | 1 | 85 |
| long + trend + blackout + ML + global | -14.48% | -15.83% | 73 | 21% | -0.51 | 0 | 77 |
| L/S + news + blackout | -15.60% | -18.48% | 178 | 30% | -0.28 | 11 | 565 |
| long + trend + blackout + intraday + ML + insider | -16.44% | -17.55% | 87 | 20% | -0.49 | 0 | 160 |
| L/S + news + trend + blackout + ML sizing | -16.81% | -19.06% | 109 | 27% | -0.36 | 7 | 426 |
| long + trend + blackout + ML + insider | -17.19% | -18.27% | 71 | 11% | -0.71 | 0 | 77 |
| long + trend + blackout + intraday + ML | -17.60% | -18.89% | 84 | 18% | -0.61 | 0 | 162 |
| random entries, long/short (avg of 5) | -29.48% | -29.75% | 907 | 35% | -0.19 | 0 | 0 |
| long only + learner | -30.04% | -30.24% | 116 | 9% | -0.83 | 6 | 136 |
| long only | -37.61% | -39.24% | 215 | 11% | -0.77 | 9 | 0 |
| random entries, long only (avg of 5) | -48.89% | -52.47% | 525 | 19% | -0.59 | 0 | 0 |

## Strategy leaderboard (long + trend + blackout + ML)

Sum of R (1R = the planned loss) per strategy and asset. *Skipped* = trades the learner refused, followed without money: a negative average means skipping them was right.

| strategy | asset | R 7d | R 30d | R all | trades | win % | avg R | skipped | skipped avg R |
|---|---|---|---|---|---|---|---|---|---|
| donchian_trend | TSLA | +0.00 | +1.19 | -0.20 | 2 | 50% | -0.10 | 2 | -0.19 |
| donchian_trend | AMD | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.00 |
| donchian_trend | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.00 |
| donchian_trend | BTC | +0.00 | +0.00 | -1.72 | 1 | 0% | -1.72 | 3 | -1.17 |
| donchian_trend | MSFT | +0.00 | +0.00 | +0.97 | 2 | 50% | +0.49 | 1 | -1.02 |
| donchian_trend | META | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.01 |
| donchian_trend | NVDA | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 0 | – |
| donchian_trend | GOOGL | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| donchian_trend | USO | +0.00 | +0.00 | -0.42 | 3 | 67% | -0.14 | 1 | -1.01 |
| donchian_trend | QQQ | +0.00 | +0.00 | -1.33 | 1 | 0% | -1.33 | 0 | – |
| donchian_trend | SOL | +0.00 | +0.00 | -0.91 | 1 | 0% | -0.91 | 0 | – |
| donchian_trend | TLT | +0.00 | +0.00 | -1.03 | 1 | 0% | -1.03 | 3 | -0.97 |
| rsi2_reversion | AMD | +0.00 | +0.00 | -2.02 | 2 | 0% | -1.01 | 1 | -1.72 |
| donchian_trend | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 3 | +2.02 |
| rsi2_reversion | AVGO | +0.00 | +0.00 | -2.03 | 2 | 0% | -1.01 | 2 | -0.36 |
| rsi2_reversion | AMZN | +0.00 | +0.00 | -2.03 | 2 | 0% | -1.02 | 5 | -0.12 |
| squeeze_breakout | TLT | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 2 | -0.20 |
| squeeze_breakout | NVDA | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -0.15 |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| rsi2_reversion | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.43 |
| rsi2_reversion | GOOGL | +0.00 | +0.00 | +0.42 | 3 | 33% | +0.14 | 0 | – |
| rsi2_reversion | IWM | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.01 |
| rsi2_reversion | QQQ | +0.00 | +0.00 | -0.92 | 2 | 50% | -0.46 | 2 | -1.02 |
| rsi2_reversion | NVDA | +0.00 | +0.00 | -1.61 | 3 | 33% | -0.54 | 1 | -1.02 |
| rsi2_reversion | USO | +0.00 | +0.00 | -1.12 | 1 | 0% | -1.12 | 3 | +0.86 |
| rsi2_reversion | TSLA | +0.00 | +0.00 | -3.52 | 6 | 17% | -0.59 | 4 | -1.31 |
| rsi2_reversion | SOL | +0.00 | +0.00 | -1.45 | 1 | 0% | -1.45 | 2 | -1.41 |
| rsi2_reversion | TLT | +0.00 | +0.00 | -0.04 | 2 | 50% | -0.02 | 5 | -0.93 |
| rsi2_reversion | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 5 | +0.84 |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.09 |
| squeeze_breakout | AMD | +0.00 | +0.00 | -0.44 | 1 | 0% | -0.44 | 0 | – |
| squeeze_breakout | AAPL | +0.00 | +0.00 | -0.49 | 1 | 0% | -0.49 | 3 | -0.50 |
| squeeze_breakout | USO | +0.00 | +0.00 | +0.23 | 2 | 50% | +0.11 | 1 | -0.15 |
| squeeze_breakout | TSLA | +0.00 | +0.00 | -1.16 | 1 | 0% | -1.16 | 1 | -1.95 |
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 0 | – |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.88 |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 1 | -0.36 |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| rsi2_reversion | AAPL | +0.00 | -0.11 | -1.22 | 3 | 0% | -0.41 | 2 | +1.14 |
| rsi2_reversion | META | -0.35 | -0.35 | -1.59 | 6 | 17% | -0.26 | 0 | – |
| rsi2_reversion | MSFT | +0.00 | -1.01 | -1.43 | 2 | 0% | -0.72 | 3 | +0.20 |
| squeeze_breakout | JPM | +0.00 | -1.02 | -1.02 | 1 | 0% | -1.02 | 0 | – |
| donchian_trend | AAPL | +0.00 | -2.04 | -4.18 | 4 | 0% | -1.04 | 1 | -1.93 |
| rsi2_reversion | JPM | +0.00 | -3.90 | -3.90 | 3 | 0% | -1.30 | 2 | +1.82 |

## ML learner, out of sample

Refitted 46 times. 5290 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2313 trades, avg +0.04R. Skipped: 2977, avg -0.04R.


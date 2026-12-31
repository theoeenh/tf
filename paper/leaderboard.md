# Leaderboard – 2026-12-31 14:32 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| L/S + news + trend | -6.53% | -14.92% | 241 | 26% | -0.16 | 16 | 319 |
| long + trend + blackout + ML + brake 10% | -9.93% | -10.83% | 46 | 15% | -0.64 | 0 | 58 |
| long + trend + blackout + intraday + ML + global | -10.59% | -14.40% | 98 | 31% | -0.30 | 3 | 183 |
| long + trend + blackout + ML + global | -12.26% | -14.52% | 72 | 21% | -0.48 | 4 | 97 |
| long + trend + blackout + ML | -13.77% | -16.18% | 74 | 19% | -0.50 | 3 | 94 |
| L/S + trend + blackout + intraday + ML | -14.55% | -16.16% | 158 | 29% | -0.29 | 5 | 971 |
| long/short | -15.26% | -26.24% | 556 | 29% | -0.14 | 26 | 0 |
| L/S + news + ML | -15.42% | -18.14% | 137 | 26% | -0.30 | 9 | 687 |
| long + trend + blackout + intraday + ML + insider | -15.43% | -16.51% | 93 | 26% | -0.43 | 2 | 192 |
| long + trend + blackout + ML + insider | -15.49% | -17.63% | 75 | 16% | -0.58 | 1 | 90 |
| long + trend + blackout + intraday + ML | -16.15% | -17.34% | 96 | 25% | -0.43 | 2 | 185 |
| long/short + learner | -18.26% | -21.34% | 314 | 25% | -0.23 | 18 | 479 |
| L/S + news + trend + blackout + ML | -18.28% | -19.02% | 127 | 26% | -0.38 | 4 | 518 |
| L/S + news + trend + blackout | -18.30% | -18.40% | 196 | 26% | -0.36 | 17 | 435 |
| long/short + learner + news | -22.59% | -23.21% | 219 | 23% | -0.35 | 13 | 599 |
| L/S + news + blackout | -23.82% | -24.36% | 217 | 27% | -0.40 | 16 | 682 |
| L/S + news + trend + blackout + ML sizing | -23.92% | -24.74% | 120 | 23% | -0.48 | 4 | 519 |
| long only + learner | -32.43% | -32.58% | 129 | 11% | -0.74 | 11 | 194 |
| random entries, long/short (avg of 5) | -35.80% | -37.34% | 1,126 | 36% | -0.17 | 0 | 0 |
| long only | -36.79% | -40.48% | 272 | 15% | -0.64 | 21 | 0 |
| random entries, long only (avg of 5) | -41.17% | -49.48% | 616 | 22% | -0.46 | 0 | 0 |

## Strategy leaderboard (long + trend + blackout + ML)

Sum of R (1R = the planned loss) per strategy and asset. *Skipped* = trades the learner refused, followed without money: a negative average means skipping them was right.

| strategy | asset | R 7d | R 30d | R all | trades | win % | avg R | skipped | skipped avg R |
|---|---|---|---|---|---|---|---|---|---|
| donchian_trend | AMZN | +0.00 | +2.10 | +2.10 | 1 | 100% | +2.10 | 0 | – |
| rsi2_reversion | META | -1.02 | +1.61 | +0.38 | 8 | 25% | +0.05 | 1 | -1.02 |
| donchian_trend | TSLA | +0.00 | +1.19 | -1.21 | 3 | 33% | -0.40 | 2 | -0.19 |
| rsi2_reversion | AVGO | +0.00 | +0.29 | -0.72 | 2 | 50% | -0.36 | 2 | +0.99 |
| donchian_trend | AMD | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 2 | -1.10 |
| donchian_trend | BTC | +0.00 | +0.00 | -1.72 | 1 | 0% | -1.72 | 3 | -1.17 |
| donchian_trend | AAPL | +0.00 | +0.00 | -4.18 | 4 | 0% | -1.04 | 1 | -1.93 |
| donchian_trend | MSFT | +0.00 | +0.00 | +0.97 | 2 | 50% | +0.49 | 1 | -1.02 |
| donchian_trend | NVDA | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 0 | – |
| donchian_trend | GOOGL | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| donchian_trend | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.00 |
| donchian_trend | SOL | +0.00 | +0.00 | -0.91 | 1 | 0% | -0.91 | 0 | – |
| donchian_trend | QQQ | +0.00 | +0.00 | -1.33 | 1 | 0% | -1.33 | 1 | -1.02 |
| donchian_trend | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 3 | +2.02 |
| donchian_trend | USO | +0.00 | +0.00 | +2.20 | 2 | 100% | +1.10 | 2 | -1.82 |
| rsi2_reversion | AMZN | +0.00 | +0.00 | -0.04 | 3 | 33% | -0.01 | 4 | -0.65 |
| rsi2_reversion | AMD | +0.00 | +0.00 | -3.04 | 3 | 0% | -1.01 | 2 | -1.37 |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| donchian_trend | META | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.01 |
| squeeze_breakout | AMD | +0.00 | +0.00 | -0.44 | 1 | 0% | -0.44 | 0 | – |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.09 |
| rsi2_reversion | GOOGL | +0.00 | +0.00 | -1.57 | 2 | 0% | -0.78 | 0 | – |
| rsi2_reversion | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.43 |
| rsi2_reversion | IWM | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.01 |
| rsi2_reversion | JPM | +0.00 | +0.00 | -3.90 | 3 | 0% | -1.30 | 2 | +1.82 |
| rsi2_reversion | MSFT | +0.00 | +0.00 | -1.43 | 2 | 0% | -0.72 | 3 | +0.20 |
| rsi2_reversion | NFLX | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| rsi2_reversion | NVDA | +0.00 | +0.00 | -1.61 | 3 | 33% | -0.54 | 1 | -1.02 |
| rsi2_reversion | QQQ | +0.00 | +0.00 | -1.95 | 3 | 33% | -0.65 | 1 | -1.02 |
| rsi2_reversion | SOL | +0.00 | +0.00 | -1.45 | 1 | 0% | -1.45 | 2 | -1.41 |
| rsi2_reversion | TLT | +0.00 | +0.00 | -0.03 | 2 | 50% | -0.02 | 7 | -0.99 |
| rsi2_reversion | TSLA | +0.00 | +0.00 | -3.51 | 6 | 17% | -0.59 | 4 | -1.31 |
| rsi2_reversion | USO | +0.00 | +0.00 | -2.67 | 2 | 0% | -1.34 | 2 | +2.07 |
| rsi2_reversion | XOM | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 4 | +1.31 |
| squeeze_breakout | AAPL | +0.00 | +0.00 | -0.49 | 1 | 0% | -0.49 | 3 | -0.50 |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| squeeze_breakout | NVDA | +0.00 | +0.00 | -0.15 | 1 | 0% | -0.15 | 0 | – |
| squeeze_breakout | AVGO | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +0.42 |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.88 |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | JPM | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 0 | – |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 2 | +0.01 |
| squeeze_breakout | TLT | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.36 |
| squeeze_breakout | TSLA | +0.00 | +0.00 | -1.16 | 1 | 0% | -1.16 | 1 | -1.95 |
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 1 | -0.90 |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| squeeze_breakout | USO | +0.00 | +0.00 | +0.23 | 2 | 50% | +0.11 | 1 | -0.15 |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| rsi2_reversion | AAPL | +0.00 | -0.11 | -1.22 | 3 | 0% | -0.41 | 2 | +1.14 |
| donchian_trend | TLT | +0.00 | -1.03 | -1.03 | 1 | 0% | -1.03 | 4 | -0.98 |

## ML learner, out of sample

Refitted 47 times. 5315 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2320 trades, avg +0.05R. Skipped: 2995, avg -0.05R.


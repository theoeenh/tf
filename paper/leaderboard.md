# Leaderboard – 2026-12-30 14:37 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| L/S + news + trend | -5.47% | -13.99% | 235 | 26% | -0.15 | 16 | 317 |
| long + trend + blackout + ML + brake 10% | -9.34% | -10.25% | 49 | 16% | -0.59 | 0 | 55 |
| long + trend + blackout + intraday + ML + global | -10.22% | -14.80% | 96 | 31% | -0.28 | 1 | 181 |
| long + trend + blackout + ML + global | -12.14% | -15.21% | 73 | 21% | -0.48 | 3 | 93 |
| long + trend + blackout + ML | -13.48% | -16.19% | 72 | 18% | -0.54 | 2 | 92 |
| L/S + news + ML | -14.08% | -16.87% | 133 | 25% | -0.30 | 6 | 674 |
| long + trend + blackout + ML + insider | -14.87% | -17.86% | 80 | 18% | -0.51 | 1 | 83 |
| long/short | -15.45% | -26.19% | 547 | 28% | -0.17 | 27 | 0 |
| long + trend + blackout + intraday + ML + insider | -15.79% | -16.91% | 93 | 25% | -0.44 | 1 | 190 |
| long + trend + blackout + intraday + ML | -16.64% | -18.36% | 93 | 23% | -0.50 | 1 | 186 |
| L/S + trend + blackout + intraday + ML | -16.90% | -19.04% | 153 | 29% | -0.36 | 5 | 955 |
| L/S + news + trend + blackout + ML | -17.84% | -18.63% | 130 | 28% | -0.36 | 3 | 507 |
| L/S + news + trend + blackout | -18.17% | -18.38% | 193 | 26% | -0.35 | 15 | 430 |
| long/short + learner | -18.66% | -21.34% | 311 | 25% | -0.24 | 16 | 467 |
| long/short + learner + news | -22.69% | -22.86% | 215 | 23% | -0.34 | 11 | 586 |
| L/S + news + trend + blackout + ML sizing | -23.60% | -24.54% | 123 | 25% | -0.46 | 3 | 508 |
| L/S + news + blackout | -24.01% | -24.36% | 214 | 27% | -0.40 | 12 | 667 |
| long only + learner | -31.34% | -31.42% | 124 | 10% | -0.75 | 13 | 188 |
| long only | -37.09% | -40.48% | 262 | 14% | -0.68 | 22 | 0 |
| random entries, long/short (avg of 5) | -40.90% | -41.34% | 1,112 | 34% | -0.22 | 0 | 0 |
| random entries, long only (avg of 5) | -42.67% | -52.32% | 605 | 23% | -0.46 | 0 | 0 |

## Strategy leaderboard (long + trend + blackout + ML)

Sum of R (1R = the planned loss) per strategy and asset. *Skipped* = trades the learner refused, followed without money: a negative average means skipping them was right.

| strategy | asset | R 7d | R 30d | R all | trades | win % | avg R | skipped | skipped avg R |
|---|---|---|---|---|---|---|---|---|---|
| rsi2_reversion | META | +2.99 | +2.64 | +1.40 | 7 | 29% | +0.20 | 0 | – |
| donchian_trend | AMZN | +2.10 | +2.10 | +2.10 | 1 | 100% | +2.10 | 0 | – |
| donchian_trend | TSLA | +0.00 | +1.19 | -0.20 | 2 | 50% | -0.10 | 3 | -0.46 |
| rsi2_reversion | AVGO | +0.00 | +0.29 | +0.29 | 1 | 100% | +0.29 | 3 | +0.32 |
| donchian_trend | QQQ | +0.00 | +0.00 | -1.33 | 1 | 0% | -1.33 | 1 | -1.02 |
| donchian_trend | AMD | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 2 | -1.10 |
| donchian_trend | META | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.01 |
| donchian_trend | MSFT | +0.00 | +0.00 | +0.97 | 2 | 50% | +0.49 | 1 | -1.02 |
| donchian_trend | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.00 |
| donchian_trend | BTC | +0.00 | +0.00 | -1.72 | 1 | 0% | -1.72 | 3 | -1.17 |
| rsi2_reversion | AMZN | +0.00 | +0.00 | -2.03 | 2 | 0% | -1.02 | 5 | -0.12 |
| donchian_trend | SOL | +0.00 | +0.00 | -0.91 | 1 | 0% | -0.91 | 0 | – |
| donchian_trend | USO | +0.00 | +0.00 | -0.42 | 3 | 67% | -0.14 | 1 | -1.01 |
| donchian_trend | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 3 | +2.02 |
| rsi2_reversion | AMD | +0.00 | +0.00 | -2.02 | 2 | 0% | -1.01 | 3 | -1.25 |
| rsi2_reversion | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.43 |
| donchian_trend | NVDA | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 0 | – |
| donchian_trend | GOOGL | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| squeeze_breakout | AAPL | +0.00 | +0.00 | -1.51 | 2 | 0% | -0.76 | 2 | -0.24 |
| squeeze_breakout | AMD | +0.00 | +0.00 | -0.44 | 1 | 0% | -0.44 | 0 | – |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.09 |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| rsi2_reversion | GOOGL | +0.00 | +0.00 | -1.57 | 2 | 0% | -0.78 | 0 | – |
| rsi2_reversion | IWM | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.01 |
| rsi2_reversion | JPM | +0.00 | +0.00 | -3.90 | 3 | 0% | -1.30 | 2 | +1.82 |
| rsi2_reversion | MSFT | +0.00 | +0.00 | -1.43 | 2 | 0% | -0.72 | 3 | +0.20 |
| rsi2_reversion | NFLX | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| rsi2_reversion | NVDA | +0.00 | +0.00 | -1.61 | 3 | 33% | -0.54 | 1 | -1.02 |
| rsi2_reversion | QQQ | +0.00 | +0.00 | -1.95 | 3 | 33% | -0.65 | 1 | -1.02 |
| rsi2_reversion | SOL | +0.00 | +0.00 | -1.45 | 1 | 0% | -1.45 | 2 | -1.41 |
| rsi2_reversion | TLT | +0.00 | +0.00 | -0.03 | 2 | 50% | -0.02 | 7 | -0.99 |
| rsi2_reversion | TSLA | +0.00 | +0.00 | -2.07 | 5 | 20% | -0.41 | 5 | -1.34 |
| rsi2_reversion | USO | +0.00 | +0.00 | -2.67 | 2 | 0% | -1.34 | 2 | +2.07 |
| rsi2_reversion | XOM | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 4 | +1.31 |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| squeeze_breakout | NVDA | +0.00 | +0.00 | -0.15 | 1 | 0% | -0.15 | 0 | – |
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 0 | – |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.88 |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | JPM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 2 | +0.01 |
| squeeze_breakout | TLT | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.36 |
| squeeze_breakout | TSLA | +0.00 | +0.00 | -1.16 | 1 | 0% | -1.16 | 1 | -1.95 |
| squeeze_breakout | USO | +0.00 | +0.00 | +0.08 | 3 | 33% | +0.03 | 0 | – |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| rsi2_reversion | AAPL | +0.00 | -0.11 | -1.22 | 3 | 0% | -0.41 | 2 | +1.14 |
| donchian_trend | AAPL | +0.00 | -1.01 | -4.18 | 4 | 0% | -1.04 | 1 | -1.93 |
| donchian_trend | TLT | +0.00 | -1.03 | -3.70 | 3 | 0% | -1.23 | 2 | -0.63 |

## ML learner, out of sample

Refitted 46 times. 5314 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2316 trades, avg +0.05R. Skipped: 2998, avg -0.04R.


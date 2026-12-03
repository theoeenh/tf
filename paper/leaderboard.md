# Leaderboard – 2026-12-03 14:26 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| L/S + news + trend | -4.10% | -15.26% | 177 | 26% | -0.12 | 13 | 234 |
| long + trend + blackout + ML + brake 10% | -9.34% | -10.07% | 46 | 17% | -0.55 | 0 | 51 |
| long/short | -9.54% | -23.09% | 374 | 28% | -0.14 | 26 | 0 |
| L/S + trend + blackout + intraday + ML | -11.19% | -12.41% | 125 | 30% | -0.28 | 8 | 673 |
| long + trend + blackout + intraday + ML + global | -12.26% | -14.68% | 85 | 26% | -0.43 | 1 | 148 |
| L/S + news + ML | -13.27% | -14.66% | 97 | 24% | -0.38 | 6 | 461 |
| L/S + news + trend + blackout | -13.65% | -15.16% | 144 | 24% | -0.30 | 18 | 303 |
| long/short + learner + news | -13.71% | -15.37% | 157 | 24% | -0.32 | 14 | 403 |
| long + trend + blackout + intraday + ML + insider | -13.84% | -15.13% | 84 | 24% | -0.40 | 1 | 150 |
| long/short + learner | -14.12% | -16.21% | 209 | 25% | -0.26 | 18 | 340 |
| L/S + news + trend + blackout + ML | -14.67% | -15.20% | 103 | 23% | -0.40 | 6 | 348 |
| long + trend + blackout + ML + insider | -14.92% | -16.66% | 68 | 12% | -0.67 | 2 | 72 |
| long + trend + blackout + ML | -14.97% | -16.49% | 69 | 16% | -0.60 | 2 | 76 |
| long + trend + blackout + ML + global | -15.23% | -16.28% | 71 | 18% | -0.55 | 1 | 71 |
| long + trend + blackout + intraday + ML | -16.73% | -17.86% | 78 | 19% | -0.54 | 2 | 154 |
| L/S + news + blackout | -17.05% | -18.47% | 146 | 27% | -0.33 | 17 | 469 |
| L/S + news + trend + blackout + ML sizing | -19.31% | -20.35% | 98 | 22% | -0.45 | 6 | 349 |
| long only + learner | -27.59% | -27.66% | 102 | 9% | -0.82 | 6 | 115 |
| random entries, long/short (avg of 5) | -29.48% | -31.23% | 784 | 35% | -0.21 | 0 | 0 |
| long only | -32.70% | -33.69% | 187 | 12% | -0.75 | 13 | 0 |
| random entries, long only (avg of 5) | -42.90% | -49.12% | 480 | 21% | -0.59 | 0 | 0 |

## Strategy leaderboard (long + trend + blackout + ML)

Sum of R (1R = the planned loss) per strategy and asset. *Skipped* = trades the learner refused, followed without money: a negative average means skipping them was right.

| strategy | asset | R 7d | R 30d | R all | trades | win % | avg R | skipped | skipped avg R |
|---|---|---|---|---|---|---|---|---|---|
| rsi2_reversion | AMZN | +0.00 | +1.99 | -0.04 | 3 | 33% | -0.01 | 4 | -0.65 |
| donchian_trend | AMD | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.00 |
| donchian_trend | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.00 |
| donchian_trend | BTC | +0.00 | +0.00 | -1.72 | 1 | 0% | -1.72 | 3 | -1.17 |
| donchian_trend | NVDA | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 0 | – |
| donchian_trend | META | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.01 |
| donchian_trend | SOL | +0.00 | +0.00 | -0.91 | 1 | 0% | -0.91 | 0 | – |
| donchian_trend | GOOGL | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| rsi2_reversion | AAPL | +0.00 | +0.00 | -1.11 | 2 | 0% | -0.56 | 2 | +1.14 |
| donchian_trend | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 3 | +2.02 |
| donchian_trend | TSLA | +0.00 | +0.00 | -1.39 | 1 | 0% | -1.39 | 2 | -0.19 |
| donchian_trend | USO | +0.00 | +0.00 | +2.20 | 2 | 100% | +1.10 | 2 | -1.82 |
| rsi2_reversion | AMD | +0.00 | +0.00 | -3.04 | 3 | 0% | -1.01 | 1 | -1.72 |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| rsi2_reversion | AVGO | +0.00 | +0.00 | -2.03 | 2 | 0% | -1.01 | 1 | -1.01 |
| donchian_trend | QQQ | +0.00 | +0.00 | -1.33 | 1 | 0% | -1.33 | 0 | – |
| squeeze_breakout | TSLA | +0.00 | +0.00 | -1.16 | 1 | 0% | -1.16 | 1 | -1.95 |
| squeeze_breakout | USO | +0.00 | +0.00 | +0.23 | 2 | 50% | +0.11 | 1 | -0.15 |
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 0 | – |
| rsi2_reversion | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.43 |
| rsi2_reversion | GOOGL | +0.00 | +0.00 | +0.42 | 3 | 33% | +0.14 | 0 | – |
| rsi2_reversion | META | +0.00 | +0.00 | -1.23 | 5 | 20% | -0.25 | 0 | – |
| rsi2_reversion | QQQ | +0.00 | +0.00 | -0.92 | 2 | 50% | -0.46 | 2 | -1.02 |
| rsi2_reversion | NVDA | +0.00 | +0.00 | -1.61 | 3 | 33% | -0.54 | 1 | -1.02 |
| rsi2_reversion | SOL | +0.00 | +0.00 | -1.45 | 1 | 0% | -1.45 | 2 | -1.41 |
| rsi2_reversion | USO | +0.00 | +0.00 | -1.12 | 1 | 0% | -1.12 | 3 | +0.86 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 1 | -0.36 |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.88 |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.16 |
| squeeze_breakout | AMD | +0.00 | +0.00 | -0.44 | 1 | 0% | -0.44 | 0 | – |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| squeeze_breakout | NVDA | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -0.15 |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| rsi2_reversion | TLT | +0.00 | -0.04 | -0.04 | 2 | 50% | -0.02 | 5 | -0.93 |
| squeeze_breakout | AAPL | -0.38 | -0.38 | -0.88 | 2 | 0% | -0.44 | 1 | -1.02 |
| rsi2_reversion | MSFT | +0.00 | -1.01 | -1.43 | 2 | 0% | -0.72 | 3 | +0.20 |
| donchian_trend | MSFT | +0.00 | -1.01 | +0.97 | 2 | 50% | +0.49 | 1 | -1.02 |
| rsi2_reversion | XOM | +0.00 | -1.01 | -1.01 | 1 | 0% | -1.01 | 4 | +1.31 |
| squeeze_breakout | JPM | +0.00 | -1.02 | -1.02 | 1 | 0% | -1.02 | 0 | – |
| squeeze_breakout | TLT | +0.00 | -1.02 | -1.02 | 1 | 0% | -1.02 | 1 | -0.95 |
| donchian_trend | TLT | +0.00 | -1.65 | -2.68 | 2 | 0% | -1.34 | 2 | -0.63 |
| rsi2_reversion | IWM | +0.00 | -2.03 | -2.03 | 2 | 0% | -1.01 | 0 | – |
| donchian_trend | AAPL | -1.01 | -2.04 | -4.18 | 4 | 0% | -1.04 | 1 | -1.93 |
| rsi2_reversion | TSLA | +0.00 | -2.46 | -3.52 | 6 | 17% | -0.59 | 3 | -0.64 |
| rsi2_reversion | JPM | +0.00 | -3.90 | -3.90 | 3 | 0% | -1.30 | 2 | +1.82 |

## ML learner, out of sample

Refitted 46 times. 5283 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2314 trades, avg +0.04R. Skipped: 2969, avg -0.04R.


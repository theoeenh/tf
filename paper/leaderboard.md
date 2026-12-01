# Leaderboard – 2026-12-01 14:25 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| L/S + news + trend | -1.31% | -12.77% | 165 | 27% | -0.10 | 14 | 228 |
| long/short + learner | -7.41% | -12.23% | 203 | 27% | -0.16 | 17 | 325 |
| long/short + learner + news | -7.53% | -10.38% | 151 | 26% | -0.19 | 15 | 383 |
| long/short | -8.45% | -19.83% | 359 | 29% | -0.12 | 22 | 0 |
| long + trend + blackout + ML + brake 10% | -9.41% | -10.10% | 52 | 17% | -0.50 | 0 | 58 |
| L/S + trend + blackout + intraday + ML | -10.56% | -13.36% | 113 | 29% | -0.27 | 7 | 653 |
| L/S + news + trend + blackout | -12.43% | -12.74% | 135 | 24% | -0.30 | 16 | 295 |
| long + trend + blackout + ML + insider | -13.34% | -15.26% | 69 | 16% | -0.55 | 4 | 68 |
| L/S + news + ML | -14.03% | -15.19% | 89 | 25% | -0.36 | 9 | 446 |
| long + trend + blackout + intraday + ML + insider | -14.33% | -16.31% | 88 | 24% | -0.42 | 3 | 137 |
| L/S + news + trend + blackout + ML | -14.48% | -15.26% | 96 | 23% | -0.42 | 8 | 339 |
| long + trend + blackout + ML | -14.60% | -15.90% | 67 | 15% | -0.61 | 4 | 73 |
| long + trend + blackout + ML + global | -15.94% | -16.90% | 67 | 15% | -0.63 | 0 | 69 |
| long + trend + blackout + intraday + ML + global | -16.69% | -18.26% | 92 | 25% | -0.46 | 0 | 129 |
| L/S + news + trend + blackout + ML sizing | -17.00% | -18.20% | 89 | 22% | -0.44 | 8 | 341 |
| long + trend + blackout + intraday + ML | -17.44% | -19.53% | 84 | 17% | -0.60 | 3 | 139 |
| L/S + news + blackout | -19.06% | -19.36% | 154 | 26% | -0.37 | 17 | 440 |
| long only + learner | -25.91% | -26.09% | 109 | 12% | -0.73 | 3 | 98 |
| long only | -30.58% | -32.05% | 178 | 12% | -0.73 | 11 | 0 |
| random entries, long/short (avg of 5) | -33.61% | -33.84% | 766 | 33% | -0.23 | 0 | 0 |
| random entries, long only (avg of 5) | -40.26% | -47.05% | 431 | 19% | -0.61 | 0 | 0 |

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
| rsi2_reversion | AMD | +0.00 | +0.00 | -4.76 | 4 | 0% | -1.19 | 0 | – |
| donchian_trend | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 3 | +2.02 |
| donchian_trend | USO | +0.00 | +0.00 | +2.20 | 2 | 100% | +1.10 | 2 | -1.82 |
| rsi2_reversion | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.43 |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| rsi2_reversion | AVGO | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.01 |
| donchian_trend | QQQ | +0.00 | +0.00 | -1.33 | 1 | 0% | -1.33 | 0 | – |
| squeeze_breakout | TSLA | +0.00 | +0.00 | -1.16 | 1 | 0% | -1.16 | 1 | -1.95 |
| squeeze_breakout | NVDA | +0.00 | +0.00 | -0.15 | 1 | 0% | -0.15 | 0 | – |
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 0 | – |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| rsi2_reversion | GOOGL | +0.00 | +0.00 | +0.42 | 3 | 33% | +0.14 | 0 | – |
| rsi2_reversion | META | +0.00 | +0.00 | -1.23 | 5 | 20% | -0.25 | 0 | – |
| rsi2_reversion | QQQ | +0.00 | +0.00 | -0.92 | 2 | 50% | -0.46 | 2 | -1.02 |
| rsi2_reversion | NVDA | +0.00 | +0.00 | -1.60 | 3 | 33% | -0.53 | 1 | -1.02 |
| rsi2_reversion | SOL | +0.00 | +0.00 | -3.04 | 2 | 0% | -1.52 | 1 | -1.25 |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 1 | -0.36 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.88 |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.16 |
| squeeze_breakout | AMD | +0.00 | +0.00 | -0.44 | 1 | 0% | -0.44 | 0 | – |
| squeeze_breakout | AAPL | +0.00 | +0.00 | -0.49 | 1 | 0% | -0.49 | 1 | -1.02 |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| squeeze_breakout | USO | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 2 | +0.07 |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| rsi2_reversion | TLT | +0.00 | -0.04 | -0.04 | 2 | 50% | -0.02 | 4 | -0.90 |
| rsi2_reversion | TSLA | +0.00 | -1.01 | -1.06 | 4 | 25% | -0.26 | 5 | -0.87 |
| donchian_trend | TSLA | +0.00 | -1.01 | -2.40 | 2 | 0% | -1.20 | 1 | +0.62 |
| rsi2_reversion | MSFT | +0.00 | -1.01 | -1.43 | 2 | 0% | -0.72 | 3 | +0.20 |
| donchian_trend | MSFT | +0.00 | -1.01 | +0.97 | 2 | 50% | +0.49 | 1 | -1.02 |
| rsi2_reversion | XOM | +0.00 | -1.01 | -1.01 | 1 | 0% | -1.01 | 4 | +1.31 |
| rsi2_reversion | IWM | +0.00 | -1.01 | -1.01 | 1 | 0% | -1.01 | 1 | -1.01 |
| squeeze_breakout | JPM | +0.00 | -1.02 | -1.02 | 1 | 0% | -1.02 | 0 | – |
| donchian_trend | AAPL | +0.00 | -1.02 | -3.16 | 3 | 0% | -1.05 | 1 | -1.93 |
| squeeze_breakout | TLT | +0.00 | -1.02 | -1.02 | 1 | 0% | -1.02 | 1 | -0.95 |
| rsi2_reversion | USO | +0.00 | -1.12 | -1.12 | 1 | 0% | -1.12 | 3 | +0.86 |
| donchian_trend | TLT | +0.00 | -2.91 | -2.91 | 3 | 0% | -0.97 | 0 | – |
| rsi2_reversion | JPM | +0.00 | -3.90 | -3.90 | 3 | 0% | -1.30 | 2 | +1.82 |

## ML learner, out of sample

Refitted 46 times. 5284 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2297 trades, avg +0.02R. Skipped: 2987, avg -0.02R.


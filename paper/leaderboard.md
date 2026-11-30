# Leaderboard – 2026-11-30 14:36 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| L/S + news + trend | -1.15% | -12.23% | 142 | 27% | -0.11 | 19 | 238 |
| long/short | -6.69% | -18.30% | 351 | 30% | -0.10 | 25 | 0 |
| L/S + news + trend + blackout + ML | -8.57% | -11.04% | 82 | 27% | -0.27 | 6 | 339 |
| long + trend + blackout + ML + brake 10% | -8.94% | -10.09% | 44 | 18% | -0.48 | 0 | 51 |
| L/S + trend + blackout + intraday + ML | -10.53% | -14.74% | 114 | 29% | -0.30 | 4 | 645 |
| long + trend + blackout + intraday + ML + insider | -12.56% | -15.20% | 80 | 21% | -0.49 | 3 | 147 |
| long + trend + blackout + intraday + ML + global | -12.67% | -14.59% | 86 | 29% | -0.36 | 0 | 132 |
| L/S + news + trend + blackout + ML sizing | -13.14% | -15.80% | 77 | 25% | -0.36 | 6 | 343 |
| long + trend + blackout + ML | -14.14% | -16.29% | 63 | 13% | -0.70 | 3 | 71 |
| L/S + news + trend + blackout | -14.34% | -14.34% | 117 | 23% | -0.37 | 16 | 304 |
| L/S + news + blackout | -14.36% | -14.71% | 139 | 29% | -0.27 | 18 | 441 |
| long + trend + blackout + ML + insider | -14.49% | -16.39% | 67 | 15% | -0.61 | 4 | 71 |
| long/short + learner + news | -15.31% | -15.31% | 160 | 24% | -0.27 | 10 | 372 |
| L/S + news + ML | -15.64% | -16.52% | 84 | 20% | -0.50 | 7 | 445 |
| long + trend + blackout + ML + global | -16.08% | -16.84% | 69 | 16% | -0.64 | 0 | 70 |
| long/short + learner | -18.06% | -19.41% | 202 | 24% | -0.29 | 17 | 324 |
| long + trend + blackout + intraday + ML | -18.80% | -21.46% | 86 | 19% | -0.62 | 3 | 137 |
| long only + learner | -26.59% | -26.75% | 100 | 10% | -0.79 | 2 | 109 |
| long only | -30.47% | -31.50% | 176 | 12% | -0.73 | 9 | 0 |
| random entries, long/short (avg of 5) | -30.90% | -32.09% | 741 | 35% | -0.21 | 0 | 0 |
| random entries, long only (avg of 5) | -37.57% | -43.73% | 439 | 21% | -0.57 | 0 | 0 |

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
| rsi2_reversion | AMD | +0.00 | +0.00 | -3.03 | 3 | 0% | -1.01 | 0 | – |
| donchian_trend | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 3 | +2.02 |
| rsi2_reversion | AAPL | +0.00 | +0.00 | -1.11 | 2 | 0% | -0.56 | 2 | +1.14 |
| rsi2_reversion | GOOGL | +0.00 | +0.00 | -1.56 | 2 | 0% | -0.78 | 0 | – |
| rsi2_reversion | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.43 |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| rsi2_reversion | AVGO | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.01 |
| donchian_trend | QQQ | +0.00 | +0.00 | -1.33 | 1 | 0% | -1.33 | 0 | – |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| squeeze_breakout | NVDA | +0.00 | +0.00 | -0.15 | 1 | 0% | -0.15 | 0 | – |
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 0 | – |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| squeeze_breakout | TSLA | +0.00 | +0.00 | -1.16 | 1 | 0% | -1.16 | 1 | -1.95 |
| rsi2_reversion | META | +0.00 | +0.00 | -1.23 | 5 | 20% | -0.25 | 0 | – |
| rsi2_reversion | QQQ | +0.00 | +0.00 | -0.92 | 2 | 50% | -0.46 | 2 | -1.02 |
| rsi2_reversion | NVDA | +0.00 | +0.00 | -1.60 | 3 | 33% | -0.53 | 1 | -1.02 |
| rsi2_reversion | SOL | +0.00 | +0.00 | -1.45 | 1 | 0% | -1.45 | 2 | -1.41 |
| squeeze_breakout | JPM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.88 |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.16 |
| squeeze_breakout | AMD | +0.00 | +0.00 | -0.44 | 1 | 0% | -0.44 | 0 | – |
| squeeze_breakout | AAPL | +0.00 | +0.00 | -0.49 | 1 | 0% | -0.49 | 1 | -1.02 |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| squeeze_breakout | USO | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 2 | +0.07 |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 1 | -0.36 |
| rsi2_reversion | TLT | +0.00 | -0.03 | -0.03 | 2 | 50% | -0.02 | 3 | -0.86 |
| rsi2_reversion | TSLA | +0.00 | -1.01 | -1.01 | 1 | 0% | -1.01 | 5 | -0.87 |
| donchian_trend | TSLA | +0.00 | -1.01 | -2.40 | 2 | 0% | -1.20 | 1 | +0.62 |
| rsi2_reversion | MSFT | +0.00 | -1.01 | -2.51 | 3 | 0% | -0.84 | 2 | +0.84 |
| donchian_trend | MSFT | +0.00 | -1.01 | +0.97 | 2 | 50% | +0.49 | 1 | -1.02 |
| rsi2_reversion | XOM | +0.00 | -1.01 | -1.01 | 1 | 0% | -1.01 | 4 | +1.31 |
| donchian_trend | AAPL | +0.00 | -1.02 | -3.16 | 3 | 0% | -1.05 | 1 | -1.93 |
| squeeze_breakout | TLT | +0.00 | -1.02 | -1.02 | 1 | 0% | -1.02 | 1 | -0.95 |
| rsi2_reversion | IWM | +0.00 | -2.03 | -2.03 | 2 | 0% | -1.01 | 0 | – |
| donchian_trend | USO | +0.00 | -2.62 | -0.42 | 3 | 67% | -0.14 | 1 | -1.01 |
| donchian_trend | TLT | +0.00 | -2.67 | -2.67 | 2 | 0% | -1.34 | 1 | -0.23 |
| rsi2_reversion | USO | +0.00 | -2.67 | -2.67 | 2 | 0% | -1.34 | 2 | +2.07 |
| rsi2_reversion | JPM | +0.00 | -3.90 | -3.90 | 3 | 0% | -1.30 | 2 | +1.82 |

## ML learner, out of sample

Refitted 45 times. 5269 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2312 trades, avg +0.02R. Skipped: 2957, avg -0.02R.


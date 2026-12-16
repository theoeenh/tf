# Leaderboard – 2026-12-16 17:27 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| L/S + news + trend | +10.13% | -14.05% | 183 | 28% | +0.01 | 20 | 289 |
| long/short | -5.64% | -23.60% | 461 | 29% | -0.10 | 29 | 0 |
| long/short + learner | -5.94% | -16.83% | 266 | 27% | -0.15 | 24 | 397 |
| L/S + trend + blackout + intraday + ML | -6.16% | -12.13% | 135 | 33% | -0.18 | 12 | 851 |
| L/S + news + ML | -7.70% | -13.13% | 103 | 28% | -0.20 | 6 | 572 |
| long/short + learner + news | -7.79% | -19.12% | 185 | 24% | -0.30 | 21 | 487 |
| long + trend + blackout + ML + brake 10% | -9.36% | -10.27% | 50 | 18% | -0.56 | 0 | 60 |
| L/S + news + trend + blackout | -10.45% | -16.06% | 182 | 29% | -0.23 | 17 | 365 |
| L/S + news + trend + blackout + ML | -12.41% | -14.10% | 119 | 27% | -0.33 | 8 | 433 |
| long + trend + blackout + ML + insider | -13.01% | -14.49% | 70 | 19% | -0.51 | 0 | 80 |
| long + trend + blackout + intraday + ML + insider | -13.12% | -14.80% | 90 | 24% | -0.41 | 0 | 164 |
| long + trend + blackout + ML + global | -13.79% | -15.02% | 73 | 19% | -0.56 | 3 | 77 |
| long + trend + blackout + ML | -15.03% | -16.18% | 72 | 15% | -0.61 | 1 | 80 |
| long + trend + blackout + intraday + ML | -16.19% | -18.33% | 99 | 26% | -0.42 | 0 | 149 |
| L/S + news + trend + blackout + ML sizing | -16.43% | -19.39% | 111 | 27% | -0.33 | 8 | 435 |
| long + trend + blackout + intraday + ML + global | -16.70% | -18.08% | 100 | 25% | -0.47 | 3 | 149 |
| L/S + news + blackout | -16.91% | -22.34% | 175 | 27% | -0.35 | 19 | 585 |
| long only + learner | -27.08% | -27.08% | 97 | 7% | -0.83 | 4 | 162 |
| random entries, long/short (avg of 5) | -35.21% | -36.50% | 968 | 35% | -0.18 | 0 | 0 |
| long only | -38.64% | -39.54% | 220 | 11% | -0.76 | 9 | 0 |
| random entries, long only (avg of 5) | -50.80% | -52.53% | 545 | 18% | -0.62 | 0 | 0 |

## Strategy leaderboard (long + trend + blackout + ML)

Sum of R (1R = the planned loss) per strategy and asset. *Skipped* = trades the learner refused, followed without money: a negative average means skipping them was right.

| strategy | asset | R 7d | R 30d | R all | trades | win % | avg R | skipped | skipped avg R |
|---|---|---|---|---|---|---|---|---|---|
| rsi2_reversion | AMZN | +0.00 | +1.99 | -0.04 | 3 | 33% | -0.01 | 4 | -0.65 |
| donchian_trend | TSLA | +0.00 | +1.19 | -0.20 | 2 | 50% | -0.10 | 2 | -0.19 |
| rsi2_reversion | AVGO | +0.00 | +0.29 | -1.74 | 3 | 33% | -0.58 | 1 | -1.01 |
| donchian_trend | AMD | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.00 |
| donchian_trend | MSFT | +0.00 | +0.00 | +0.97 | 2 | 50% | +0.49 | 1 | -1.02 |
| donchian_trend | META | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.01 |
| donchian_trend | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.00 |
| donchian_trend | BTC | +0.00 | +0.00 | -2.32 | 2 | 0% | -1.16 | 2 | -1.45 |
| donchian_trend | USO | +0.00 | +0.00 | +2.20 | 2 | 100% | +1.10 | 2 | -1.82 |
| donchian_trend | QQQ | +0.00 | +0.00 | -1.33 | 1 | 0% | -1.33 | 0 | – |
| donchian_trend | SOL | +0.00 | +0.00 | -0.91 | 1 | 0% | -0.91 | 0 | – |
| donchian_trend | TLT | +0.00 | +0.00 | -2.91 | 3 | 0% | -0.97 | 1 | -1.03 |
| rsi2_reversion | AMD | +0.00 | +0.00 | -4.76 | 4 | 0% | -1.19 | 0 | – |
| donchian_trend | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 3 | +2.02 |
| donchian_trend | NVDA | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 0 | – |
| donchian_trend | GOOGL | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| squeeze_breakout | TLT | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 2 | -0.20 |
| squeeze_breakout | NVDA | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -0.15 |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| rsi2_reversion | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.43 |
| rsi2_reversion | GOOGL | +0.00 | +0.00 | +0.42 | 3 | 33% | +0.14 | 0 | – |
| rsi2_reversion | SOL | +0.00 | +0.00 | -1.45 | 1 | 0% | -1.45 | 2 | -1.41 |
| rsi2_reversion | QQQ | +0.00 | +0.00 | -0.92 | 2 | 50% | -0.46 | 2 | -1.02 |
| rsi2_reversion | NVDA | +0.00 | +0.00 | -1.61 | 3 | 33% | -0.54 | 1 | -1.02 |
| rsi2_reversion | USO | +0.00 | +0.00 | -1.12 | 1 | 0% | -1.12 | 3 | +0.86 |
| rsi2_reversion | TSLA | +0.00 | +0.00 | -4.49 | 4 | 0% | -1.12 | 5 | -1.25 |
| rsi2_reversion | XOM | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 4 | +1.31 |
| rsi2_reversion | TLT | +0.00 | +0.00 | -0.04 | 2 | 50% | -0.02 | 5 | -0.93 |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.88 |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.09 |
| squeeze_breakout | AMD | +0.00 | +0.00 | -0.44 | 1 | 0% | -0.44 | 0 | – |
| squeeze_breakout | AAPL | +0.00 | +0.00 | -0.49 | 1 | 0% | -0.49 | 3 | -0.50 |
| squeeze_breakout | USO | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 2 | +0.07 |
| squeeze_breakout | TSLA | +0.00 | +0.00 | -1.16 | 1 | 0% | -1.16 | 1 | -1.95 |
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 0 | – |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 1 | -0.36 |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| rsi2_reversion | AAPL | +0.00 | -0.11 | -1.22 | 3 | 0% | -0.41 | 2 | +1.14 |
| rsi2_reversion | META | -0.35 | -0.35 | -1.59 | 6 | 17% | -0.26 | 0 | – |
| rsi2_reversion | MSFT | +0.00 | -1.01 | -1.43 | 2 | 0% | -0.72 | 3 | +0.20 |
| rsi2_reversion | IWM | +0.00 | -1.01 | -2.03 | 2 | 0% | -1.01 | 0 | – |
| squeeze_breakout | JPM | +0.00 | -1.02 | -1.02 | 1 | 0% | -1.02 | 0 | – |
| donchian_trend | AAPL | +0.00 | -2.04 | -4.18 | 4 | 0% | -1.04 | 1 | -1.93 |
| rsi2_reversion | JPM | +0.00 | -2.88 | -3.90 | 3 | 0% | -1.30 | 2 | +1.82 |

## ML learner, out of sample

Refitted 46 times. 5298 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2306 trades, avg +0.04R. Skipped: 2992, avg -0.04R.


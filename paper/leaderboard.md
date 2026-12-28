# Leaderboard – 2026-12-28 14:25 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| long + trend + blackout + ML + brake 10% | -8.88% | -10.04% | 49 | 18% | -0.51 | 0 | 55 |
| L/S + news + trend | -9.83% | -14.14% | 232 | 25% | -0.16 | 15 | 316 |
| long + trend + blackout + ML + global | -11.74% | -15.64% | 71 | 20% | -0.50 | 3 | 90 |
| L/S + news + ML | -11.98% | -14.78% | 126 | 26% | -0.25 | 10 | 661 |
| long/short + learner + news | -12.70% | -14.29% | 205 | 25% | -0.25 | 12 | 586 |
| long + trend + blackout + ML | -13.63% | -16.31% | 71 | 17% | -0.55 | 1 | 89 |
| long + trend + blackout + ML + insider | -14.72% | -16.54% | 72 | 17% | -0.55 | 1 | 89 |
| long/short | -15.22% | -26.19% | 541 | 28% | -0.16 | 22 | 0 |
| L/S + trend + blackout + intraday + ML | -15.42% | -16.54% | 153 | 31% | -0.30 | 6 | 938 |
| long + trend + blackout + intraday + ML + global | -15.82% | -16.95% | 91 | 25% | -0.47 | 1 | 179 |
| long + trend + blackout + intraday + ML + insider | -16.78% | -19.20% | 96 | 24% | -0.43 | 1 | 179 |
| long/short + learner | -17.41% | -18.45% | 314 | 23% | -0.27 | 19 | 428 |
| long + trend + blackout + intraday + ML | -17.77% | -19.29% | 93 | 22% | -0.53 | 1 | 177 |
| L/S + news + trend + blackout + ML | -18.00% | -18.73% | 136 | 26% | -0.37 | 7 | 490 |
| L/S + news + blackout | -21.71% | -21.92% | 208 | 26% | -0.37 | 9 | 656 |
| L/S + news + trend + blackout | -22.23% | -22.23% | 203 | 26% | -0.35 | 11 | 412 |
| L/S + news + trend + blackout + ML sizing | -24.90% | -25.56% | 128 | 23% | -0.46 | 7 | 491 |
| long only | -34.74% | -39.61% | 255 | 14% | -0.68 | 18 | 0 |
| long only + learner | -34.86% | -35.75% | 155 | 10% | -0.76 | 13 | 146 |
| random entries, long/short (avg of 5) | -36.75% | -37.41% | 1,102 | 36% | -0.16 | 0 | 0 |
| random entries, long only (avg of 5) | -37.50% | -47.71% | 584 | 24% | -0.44 | 0 | 0 |

## Strategy leaderboard (long + trend + blackout + ML)

Sum of R (1R = the planned loss) per strategy and asset. *Skipped* = trades the learner refused, followed without money: a negative average means skipping them was right.

| strategy | asset | R 7d | R 30d | R all | trades | win % | avg R | skipped | skipped avg R |
|---|---|---|---|---|---|---|---|---|---|
| donchian_trend | AMZN | +2.10 | +2.10 | +2.10 | 1 | 100% | +2.10 | 0 | – |
| donchian_trend | TSLA | +0.00 | +1.19 | -0.20 | 2 | 50% | -0.10 | 2 | -0.19 |
| rsi2_reversion | AVGO | +0.00 | +0.29 | -1.74 | 3 | 33% | -0.58 | 2 | +0.99 |
| donchian_trend | BTC | +0.00 | +0.00 | -1.72 | 1 | 0% | -1.72 | 3 | -1.17 |
| donchian_trend | NVDA | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 0 | – |
| donchian_trend | GOOGL | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| donchian_trend | META | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.01 |
| donchian_trend | MSFT | +0.00 | +0.00 | +0.97 | 2 | 50% | +0.49 | 1 | -1.02 |
| donchian_trend | AMD | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 2 | -1.10 |
| donchian_trend | USO | +0.00 | +0.00 | +2.20 | 2 | 100% | +1.10 | 2 | -1.82 |
| donchian_trend | QQQ | +0.00 | +0.00 | -1.33 | 1 | 0% | -1.33 | 0 | – |
| donchian_trend | SOL | +0.00 | +0.00 | -0.91 | 1 | 0% | -0.91 | 0 | – |
| donchian_trend | TLT | +0.00 | +0.00 | -2.91 | 3 | 0% | -0.97 | 2 | -1.03 |
| rsi2_reversion | AMD | +0.00 | +0.00 | -2.02 | 2 | 0% | -1.01 | 2 | -1.01 |
| donchian_trend | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 3 | +2.02 |
| rsi2_reversion | AMZN | +0.00 | +0.00 | -0.04 | 3 | 33% | -0.01 | 4 | -0.65 |
| donchian_trend | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.00 |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| squeeze_breakout | AMD | +0.00 | +0.00 | -0.44 | 1 | 0% | -0.44 | 0 | – |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| rsi2_reversion | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.43 |
| rsi2_reversion | GOOGL | +0.00 | +0.00 | +0.42 | 3 | 33% | +0.14 | 0 | – |
| rsi2_reversion | IWM | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.01 |
| rsi2_reversion | JPM | +0.00 | +0.00 | -3.90 | 3 | 0% | -1.30 | 2 | +1.82 |
| rsi2_reversion | MSFT | +0.00 | +0.00 | -1.43 | 2 | 0% | -0.72 | 3 | +0.20 |
| rsi2_reversion | TLT | +0.00 | +0.00 | -0.03 | 2 | 50% | -0.02 | 7 | -0.99 |
| rsi2_reversion | NVDA | +0.00 | +0.00 | -1.61 | 3 | 33% | -0.54 | 1 | -1.02 |
| rsi2_reversion | QQQ | +0.00 | +0.00 | -0.92 | 2 | 50% | -0.46 | 2 | -1.02 |
| rsi2_reversion | SOL | +0.00 | +0.00 | -1.45 | 1 | 0% | -1.45 | 2 | -1.41 |
| rsi2_reversion | USO | +0.00 | +0.00 | -2.67 | 2 | 0% | -1.34 | 2 | +2.07 |
| rsi2_reversion | TSLA | +0.00 | +0.00 | -4.49 | 4 | 0% | -1.12 | 5 | -1.25 |
| rsi2_reversion | XOM | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 4 | +1.31 |
| squeeze_breakout | AAPL | +0.00 | +0.00 | -0.49 | 1 | 0% | -0.49 | 3 | -0.50 |
| squeeze_breakout | TLT | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 3 | -0.14 |
| squeeze_breakout | NVDA | +0.00 | +0.00 | -0.15 | 1 | 0% | -0.15 | 0 | – |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.09 |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.88 |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | JPM | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 0 | – |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 1 | -0.36 |
| squeeze_breakout | USO | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 2 | +0.07 |
| squeeze_breakout | TSLA | +0.00 | +0.00 | -1.16 | 1 | 0% | -1.16 | 1 | -1.95 |
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 0 | – |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| rsi2_reversion | AAPL | +0.00 | -0.11 | -1.22 | 3 | 0% | -0.41 | 2 | +1.14 |
| rsi2_reversion | META | +0.00 | -0.35 | -1.59 | 6 | 17% | -0.26 | 1 | +2.99 |
| donchian_trend | AAPL | +0.00 | -1.01 | -4.18 | 4 | 0% | -1.04 | 1 | -1.93 |

## ML learner, out of sample

Refitted 46 times. 5304 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2309 trades, avg +0.03R. Skipped: 2995, avg -0.03R.


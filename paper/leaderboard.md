# Leaderboard – 2026-12-09 14:25 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| L/S + news + trend | -3.44% | -15.26% | 194 | 26% | -0.08 | 12 | 253 |
| L/S + trend + blackout + intraday + ML | -9.23% | -12.21% | 122 | 33% | -0.24 | 5 | 756 |
| long + trend + blackout + ML + brake 10% | -9.34% | -10.07% | 46 | 17% | -0.55 | 0 | 51 |
| long/short + learner | -10.26% | -16.32% | 234 | 26% | -0.19 | 18 | 362 |
| long/short | -10.62% | -23.09% | 412 | 28% | -0.14 | 28 | 0 |
| L/S + news + ML | -11.33% | -14.18% | 101 | 27% | -0.29 | 7 | 507 |
| L/S + news + trend + blackout + ML | -12.41% | -14.55% | 101 | 25% | -0.36 | 3 | 400 |
| long + trend + blackout + ML + global | -13.43% | -14.49% | 67 | 21% | -0.51 | 0 | 82 |
| long + trend + blackout + intraday + ML + global | -13.65% | -15.37% | 87 | 26% | -0.43 | 0 | 154 |
| long + trend + blackout + ML | -14.39% | -15.68% | 65 | 15% | -0.61 | 0 | 84 |
| long/short + learner + news | -14.44% | -15.32% | 170 | 24% | -0.32 | 13 | 437 |
| long + trend + blackout + intraday + ML | -15.47% | -17.09% | 89 | 21% | -0.53 | 0 | 151 |
| L/S + news + trend + blackout | -15.90% | -15.90% | 168 | 27% | -0.25 | 11 | 329 |
| long + trend + blackout + intraday + ML + insider | -15.95% | -17.01% | 87 | 21% | -0.45 | 0 | 155 |
| L/S + news + trend + blackout + ML sizing | -17.40% | -19.88% | 95 | 24% | -0.38 | 3 | 403 |
| L/S + news + blackout | -17.50% | -18.48% | 166 | 28% | -0.31 | 11 | 514 |
| long + trend + blackout + ML + insider | -18.17% | -18.94% | 73 | 14% | -0.66 | 0 | 77 |
| long only + learner | -28.44% | -28.98% | 107 | 8% | -0.84 | 9 | 123 |
| random entries, long/short (avg of 5) | -28.70% | -31.06% | 840 | 36% | -0.19 | 0 | 0 |
| long only | -35.81% | -37.37% | 198 | 11% | -0.77 | 13 | 0 |
| random entries, long only (avg of 5) | -40.24% | -45.18% | 503 | 21% | -0.56 | 0 | 0 |

## Strategy leaderboard (long + trend + blackout + ML)

Sum of R (1R = the planned loss) per strategy and asset. *Skipped* = trades the learner refused, followed without money: a negative average means skipping them was right.

| strategy | asset | R 7d | R 30d | R all | trades | win % | avg R | skipped | skipped avg R |
|---|---|---|---|---|---|---|---|---|---|
| donchian_trend | TSLA | +1.19 | +1.19 | -0.20 | 2 | 50% | -0.10 | 2 | -0.19 |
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
| rsi2_reversion | AMD | +0.00 | +0.00 | -3.04 | 3 | 0% | -1.01 | 1 | -1.72 |
| donchian_trend | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 3 | +2.02 |
| rsi2_reversion | AVGO | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 2 | -0.36 |
| rsi2_reversion | AMZN | +0.00 | +0.00 | -2.03 | 2 | 0% | -1.02 | 5 | -0.12 |
| squeeze_breakout | TLT | +0.00 | +0.00 | -1.02 | 1 | 0% | -1.02 | 1 | -0.95 |
| squeeze_breakout | NVDA | +0.00 | +0.00 | -0.15 | 1 | 0% | -0.15 | 0 | – |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| rsi2_reversion | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.43 |
| rsi2_reversion | GOOGL | +0.00 | +0.00 | +0.42 | 3 | 33% | +0.14 | 0 | – |
| rsi2_reversion | IWM | +0.00 | +0.00 | -1.01 | 1 | 0% | -1.01 | 1 | -1.01 |
| rsi2_reversion | META | +0.00 | +0.00 | -1.23 | 5 | 20% | -0.25 | 0 | – |
| rsi2_reversion | NVDA | +0.00 | +0.00 | -1.61 | 3 | 33% | -0.54 | 1 | -1.02 |
| rsi2_reversion | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 5 | +0.84 |
| rsi2_reversion | QQQ | +0.00 | +0.00 | -0.92 | 2 | 50% | -0.46 | 2 | -1.02 |
| rsi2_reversion | SOL | +0.00 | +0.00 | -1.45 | 1 | 0% | -1.45 | 2 | -1.41 |
| rsi2_reversion | TSLA | +0.00 | +0.00 | -2.50 | 5 | 20% | -0.50 | 5 | -1.25 |
| rsi2_reversion | USO | +0.00 | +0.00 | -1.12 | 1 | 0% | -1.12 | 3 | +0.86 |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.09 |
| squeeze_breakout | AMD | +0.00 | +0.00 | -0.44 | 1 | 0% | -0.44 | 0 | – |
| squeeze_breakout | AAPL | +0.00 | +0.00 | -0.49 | 1 | 0% | -0.49 | 2 | -0.70 |
| squeeze_breakout | USO | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 2 | +0.07 |
| squeeze_breakout | TSLA | +0.00 | +0.00 | -1.16 | 1 | 0% | -1.16 | 1 | -1.95 |
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 0 | – |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.88 |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 1 | -0.36 |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| rsi2_reversion | AAPL | -0.11 | -0.11 | -1.22 | 3 | 0% | -0.41 | 2 | +1.14 |
| rsi2_reversion | MSFT | +0.00 | -1.01 | -1.43 | 2 | 0% | -0.72 | 3 | +0.20 |
| squeeze_breakout | JPM | +0.00 | -1.02 | -1.02 | 1 | 0% | -1.02 | 0 | – |
| rsi2_reversion | TLT | +0.00 | -1.03 | -0.04 | 2 | 50% | -0.02 | 5 | -0.93 |
| donchian_trend | AAPL | +0.00 | -2.04 | -4.18 | 4 | 0% | -1.04 | 1 | -1.93 |
| rsi2_reversion | JPM | +0.00 | -3.90 | -3.90 | 3 | 0% | -1.30 | 2 | +1.82 |

## ML learner, out of sample

Refitted 46 times. 5287 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2309 trades, avg +0.04R. Skipped: 2978, avg -0.04R.


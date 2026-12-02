# Leaderboard – 2026-12-02 14:28 UTC

All versions paper-traded side by side since 2026-09-30 19:00:00 UTC (1h bars), same bars, same $100,000 and 0.40% risk per trade. The live account trades **long + trend + blackout + ML**. Early days are noise: look for a version that stays ahead for weeks, and that beats the random-entry twins.

## The race

| version | return | max_dd | trades | win_rate | avg_r | open | skipped |
|---|---|---|---|---|---|---|---|
| L/S + news + trend | -4.99% | -14.63% | 172 | 26% | -0.10 | 11 | 233 |
| long + trend + blackout + ML + brake 10% | -9.34% | -10.07% | 46 | 17% | -0.55 | 0 | 51 |
| L/S + trend + blackout + intraday + ML | -10.26% | -12.25% | 122 | 30% | -0.29 | 5 | 661 |
| long/short | -11.12% | -22.24% | 368 | 29% | -0.13 | 22 | 0 |
| long/short + learner | -13.83% | -15.29% | 203 | 26% | -0.24 | 18 | 337 |
| long + trend + blackout + intraday + ML + global | -13.83% | -15.44% | 89 | 26% | -0.42 | 0 | 138 |
| L/S + news + trend + blackout | -14.23% | -14.27% | 142 | 24% | -0.31 | 14 | 299 |
| long + trend + blackout + ML | -14.24% | -15.75% | 66 | 15% | -0.62 | 2 | 79 |
| long/short + learner + news | -14.45% | -14.50% | 152 | 24% | -0.32 | 14 | 398 |
| long + trend + blackout + ML + global | -15.30% | -16.26% | 70 | 17% | -0.56 | 0 | 74 |
| L/S + news + trend + blackout + ML | -15.32% | -16.07% | 98 | 21% | -0.44 | 4 | 347 |
| L/S + news + ML | -15.53% | -16.90% | 93 | 22% | -0.45 | 5 | 460 |
| long + trend + blackout + intraday + ML + insider | -15.80% | -17.07% | 84 | 20% | -0.49 | 1 | 145 |
| long + trend + blackout + ML + insider | -17.08% | -18.53% | 70 | 11% | -0.71 | 2 | 73 |
| L/S + news + blackout | -17.31% | -17.48% | 143 | 27% | -0.34 | 13 | 463 |
| long + trend + blackout + intraday + ML | -17.55% | -19.00% | 78 | 15% | -0.69 | 2 | 150 |
| L/S + news + trend + blackout + ML sizing | -19.54% | -20.87% | 91 | 19% | -0.53 | 4 | 350 |
| random entries, long/short (avg of 5) | -26.27% | -27.87% | 761 | 36% | -0.19 | 0 | 0 |
| long only + learner | -26.84% | -26.91% | 100 | 9% | -0.82 | 5 | 113 |
| long only | -31.68% | -32.83% | 184 | 12% | -0.74 | 11 | 0 |
| random entries, long only (avg of 5) | -36.81% | -45.22% | 453 | 21% | -0.55 | 0 | 0 |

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
| rsi2_reversion | AMD | +0.00 | +0.00 | -4.76 | 4 | 0% | -1.19 | 0 | – |
| rsi2_reversion | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -1.38 |
| rsi2_reversion | AVGO | +0.00 | +0.00 | -2.03 | 2 | 0% | -1.01 | 1 | -1.01 |
| donchian_trend | QQQ | +0.00 | +0.00 | -1.33 | 1 | 0% | -1.33 | 0 | – |
| squeeze_breakout | MSFT | +0.00 | +0.00 | -0.50 | 1 | 0% | -0.50 | 0 | – |
| squeeze_breakout | NVDA | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -0.15 |
| squeeze_breakout | QQQ | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 0 | – |
| rsi2_reversion | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -1.43 |
| rsi2_reversion | GOOGL | +0.00 | +0.00 | +0.42 | 3 | 33% | +0.14 | 0 | – |
| rsi2_reversion | META | +0.00 | +0.00 | -1.23 | 5 | 20% | -0.25 | 0 | – |
| rsi2_reversion | QQQ | +0.00 | +0.00 | -0.92 | 2 | 50% | -0.46 | 2 | -1.02 |
| rsi2_reversion | NVDA | +0.00 | +0.00 | -1.61 | 3 | 33% | -0.54 | 1 | -1.02 |
| rsi2_reversion | SOL | +0.00 | +0.00 | -1.45 | 1 | 0% | -1.45 | 2 | -1.41 |
| rsi2_reversion | USO | +0.00 | +0.00 | -1.12 | 1 | 0% | -1.12 | 3 | +0.86 |
| squeeze_breakout | GOOGL | +0.00 | +0.00 | -0.96 | 1 | 0% | -0.96 | 0 | – |
| squeeze_breakout | ETH | +0.00 | +0.00 | +0.00 | 0 | – | – | 2 | -0.19 |
| squeeze_breakout | BTC | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.88 |
| squeeze_breakout | AMZN | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.16 |
| squeeze_breakout | AMD | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -0.44 |
| squeeze_breakout | AAPL | +0.00 | +0.00 | -0.49 | 1 | 0% | -0.49 | 2 | -0.70 |
| squeeze_breakout | XOM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | +2.91 |
| squeeze_breakout | USO | +0.00 | +0.00 | -0.05 | 1 | 0% | -0.05 | 2 | +0.07 |
| squeeze_breakout | JPM | +0.00 | +0.00 | +0.00 | 0 | – | – | 1 | -1.02 |
| squeeze_breakout | SOL | +0.00 | +0.00 | +0.00 | 0 | – | – | 4 | -0.75 |
| squeeze_breakout | TSLA | +0.00 | +0.00 | -1.16 | 1 | 0% | -1.16 | 1 | -1.95 |
| squeeze_breakout | META | +0.00 | +0.00 | -0.70 | 1 | 0% | -0.70 | 1 | -0.36 |
| rsi2_reversion | TLT | +0.00 | -0.04 | -0.04 | 2 | 50% | -0.02 | 5 | -0.93 |
| rsi2_reversion | MSFT | +0.00 | -1.01 | -1.43 | 2 | 0% | -0.72 | 3 | +0.20 |
| donchian_trend | MSFT | +0.00 | -1.01 | +0.97 | 2 | 50% | +0.49 | 1 | -1.02 |
| rsi2_reversion | XOM | +0.00 | -1.01 | -1.01 | 1 | 0% | -1.01 | 4 | +1.31 |
| rsi2_reversion | IWM | +0.00 | -1.01 | -1.01 | 1 | 0% | -1.01 | 1 | -1.01 |
| squeeze_breakout | TLT | +0.00 | -1.02 | -1.02 | 1 | 0% | -1.02 | 1 | -0.95 |
| donchian_trend | AAPL | -1.01 | -2.04 | -4.18 | 4 | 0% | -1.04 | 1 | -1.93 |
| rsi2_reversion | TSLA | +0.00 | -2.46 | -3.52 | 6 | 17% | -0.59 | 3 | -0.64 |
| donchian_trend | TLT | +0.00 | -2.91 | -2.91 | 3 | 0% | -0.97 | 1 | -1.03 |
| rsi2_reversion | JPM | +0.00 | -3.90 | -3.90 | 3 | 0% | -1.30 | 2 | +1.82 |

## ML learner, out of sample

Refitted 45 times. 5281 trades judged before their outcome was known.
AUC 0.53 (0.50 = no better than chance). Taken: 2304 trades, avg +0.04R. Skipped: 2977, avg -0.04R.


# Strategy finder – 2027-01-02

**11779 strategies tried so far** (every attempt counts in the luck check, below). Hourly (live universe): search 2023-01-11 → 2024-12-31, validation 2025-01-01 → 2025-06-30. S&P 500 daily: search 2017-01-01 → 2022-12-31, validation 2023-01-01 → 2025-06-30. Both: vault from 2025-07-01 (sealed). 14 gates; only a candidate passing all of them may take the vault test, and each idea gets one (all the versions of a family, and any strategy whose weekly returns correlate 0.5 or more with a tested one).

| gates | strategy | IC search | ICIR | IC valid. | avg R s / random | avg R v / random | return v | DSR | months + | regimes + | breadth | first failed gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 13/14 | `f527266fab` washout_wave_fund(drop=0.14, bounce=6, window=20, top=0.3, feature=f_ey, min_rank=0.5) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +2.308 | +1.40 | +0.383 | +0.44 / +0.08 | +0.91 / +0.07 | +19.3% | 0.02 | 94% | 3/3 | 82% | search: deflated Sharpe >= 0.90 |
| 13/14 | `a4c4972126` washout_wave_fund(drop=0.14, bounce=6, window=20, top=0.3, feature=f_roa, min_rank=0.5) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +2.176 | +1.38 | +0.313 | +0.45 / +0.13 | +0.51 / +0.09 | +10.3% | 0.02 | 94% | 3/3 | 82% | search: deflated Sharpe >= 0.90 |
| 13/14 | `919e04c5e7` sector_washout_market_wave(drop=0.14, bounce=6, window=28, top=0.24) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +1.959 | +1.33 | +0.171 | +0.17 / +0.06 | +0.93 / +0.09 | +32.3% | 0.00 | 79% | 3/3 | 82% | search: deflated Sharpe >= 0.90 |
| 13/14 | `839643f4de` sector_washout_market_wave(drop=0.14, bounce=6, window=14, top=0.24) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +2.027 | +1.25 | +0.303 | +0.34 / +0.04 | +1.24 / +0.06 | +26.1% | 0.01 | 86% | 3/3 | 91% | search: deflated Sharpe >= 0.90 |
| 13/14 | `32a8f4fa2c` sector_washout_market_wave(drop=0.14, bounce=6, window=20, top=0.3) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +1.728 | +1.21 | +0.324 | +0.36 / +0.13 | +0.71 / +0.12 | +15.4% | 0.01 | 81% | 3/3 | 82% | search: deflated Sharpe >= 0.90 |
| 13/14 | `ca9c63f854` sector_washout_market_wave(drop=0.14, bounce=6, window=20, top=0.34) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +1.678 | +1.19 | +0.303 | +0.33 / +0.08 | +1.24 / +0.06 | +26.1% | 0.01 | 82% | 3/3 | 82% | search: deflated Sharpe >= 0.90 |
| 13/14 | `e6586dc2d2` sector_washout_market_wave(drop=0.14, bounce=6, window=20, top=0.21) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +1.411 | +1.15 | +0.401 | +0.34 / +0.07 | +0.61 / +0.11 | +12.4% | 0.01 | 85% | 3/3 | 82% | search: deflated Sharpe >= 0.90 |
| 13/14 | `bf09876870` sector_washout_market_wave(drop=0.14, bounce=6, window=20, top=0.24) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +1.759 | +1.15 | +0.401 | +0.38 / +0.06 | +0.61 / +0.11 | +12.4% | 0.01 | 87% | 3/3 | 82% | search: deflated Sharpe >= 0.90 |
| 13/14 | `bc63e73ca4` sector_washout_market_wave(drop=0.14, bounce=6, window=14, top=0.3) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +1.671 | +1.15 | +0.303 | +0.35 / +0.12 | +1.24 / +0.06 | +26.1% | 0.01 | 80% | 3/3 | 82% | search: deflated Sharpe >= 0.90 |
| 13/14 | `53a03e9149` washout_wave_fund(drop=0.14, bounce=6, window=20, top=0.3, feature=f_ey, min_rank=0.7) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily | +1.888 | +1.11 | +0.091 | +0.43 / +0.08 | +1.05 / +0.08 | +16.5% | 0.01 | 88% | 3/3 | 91% | search: deflated Sharpe >= 0.90 |
| 13/14 | `77ee111207` washout_wave_fund(drop=0.14, bounce=6, window=20, top=0.3, feature=f_ey, min_rank=0.49) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily | +2.033 | +1.08 | +0.080 | +0.43 / +0.16 | +1.06 / +0.08 | +16.2% | 0.01 | 81% | 3/3 | 91% | search: deflated Sharpe >= 0.90 |
| 13/14 | `8a234026e8` washout_wave_fund(drop=0.14, bounce=6, window=20, top=0.3, feature=f_ey, min_rank=0.5) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily | +2.031 | +1.07 | +0.078 | +0.43 / +0.12 | +1.06 / +0.04 | +16.2% | 0.01 | 81% | 3/3 | 91% | search: deflated Sharpe >= 0.90 |
| 13/14 | `72066fda9f` washout_wave_fund(drop=0.14, bounce=6, window=14, top=0.3, feature=f_ey, min_rank=0.7) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily | +1.735 | +1.05 | +0.087 | +0.43 / +0.08 | +1.08 / +0.15 | +16.8% | 0.01 | 80% | 3/3 | 91% | search: deflated Sharpe >= 0.90 |
| 13/14 | `d7a175ffa5` washout_wave_fund(drop=0.14, bounce=6, window=14, top=0.3, feature=f_ey, min_rank=0.5) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily | +1.843 | +1.03 | +0.074 | +0.43 / +0.12 | +0.94 / +0.09 | +14.4% | 0.01 | 80% | 3/3 | 91% | search: deflated Sharpe >= 0.90 |
| 13/14 | `2fd9e9df22` washout_wave_fund(drop=0.14, bounce=6, window=20, top=0.3, feature=f_roa, min_rank=0.5) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily | +1.955 | +1.01 | +0.037 | +0.43 / +0.16 | +0.54 / +0.15 | +8.5% | 0.02 | 81% | 3/3 | 91% | search: deflated Sharpe >= 0.90 |
| 13/14 | `61b0b4b866` sector_washout_wave_rising(drop=0.14, bounce=6, window=28, top=0.3, rise=14) · stop_atr=4.0, rr=None, max_bars=40 · S&P 1500, daily | +0.894 | +1.00 | +0.152 | +0.11 / +0.05 | +0.69 / +0.22 | +11.6% | 0.00 | 92% | 3/3 | 64% | search: deflated Sharpe >= 0.90 |
| 13/14 | `3eb16485ea` sector_washout_market_wave(drop=0.14, bounce=8, window=20, top=0.3) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +1.639 | +0.98 | +0.429 | +0.39 / +0.06 | +0.90 / +0.06 | +16.6% | 0.01 | 69% | 3/3 | 73% | search: deflated Sharpe >= 0.90 |
| 13/14 | `4dca222e61` washout_wave_fund(drop=0.14, bounce=6, window=20, top=0.3, feature=f_ey, min_rank=0.35) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily | +1.926 | +0.97 | +0.074 | +0.42 / +0.17 | +0.97 / +0.11 | +14.9% | 0.01 | 81% | 3/3 | 91% | search: deflated Sharpe >= 0.90 |
| 13/14 | `1b156d18c4` insider_wave_underwater(discount=0.17, window=28, top=0.21) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +1.293 | +0.95 | +0.044 | +0.10 / -0.00 | +0.13 / -0.06 | +8.8% | 0.00 | 77% | 3/3 | 100% | search: deflated Sharpe >= 0.90 |
| 13/14 | `d2ab3985de` washout_wave_fund(drop=0.14, bounce=6, window=20, top=0.21, feature=f_ey, min_rank=0.7) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily | +1.499 | +0.94 | +0.053 | +0.43 / +0.31 | +0.81 / +0.09 | +12.1% | 0.01 | 85% | 3/3 | 91% | search: deflated Sharpe >= 0.90 |
| 13/14 | `4b520e4656` sector_washout_wave_rising(drop=0.14, bounce=6, window=20, top=0.3, rise=14) · stop_atr=4.0, rr=None, max_bars=40 · S&P 1500, daily | +1.142 | +0.94 | +0.106 | +0.26 / +0.06 | +0.51 / +0.19 | +8.9% | 0.00 | 92% | 3/3 | 64% | search: deflated Sharpe >= 0.90 |
| 13/14 | `58d9fb0464` sector_washout_wave_rising(drop=0.14, bounce=6, window=20, top=0.3, rise=14) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +1.119 | +0.89 | +0.324 | +0.26 / +0.13 | +0.71 / +0.08 | +15.4% | 0.00 | 77% | 3/3 | 73% | search: deflated Sharpe >= 0.90 |
| 13/14 | `58c1777a75` insider_wave_underwater(discount=0.17, window=20, top=0.21) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +1.161 | +0.85 | +0.738 | +0.08 / +0.04 | +0.04 / -0.03 | +1.5% | 0.00 | 81% | 3/3 | 100% | search: deflated Sharpe >= 0.90 |
| 13/14 | `bc50040b21` sector_washout_wave_rising(drop=0.14, bounce=6, window=20, top=0.3, rise=20) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +0.921 | +0.81 | +0.324 | +0.27 / +0.11 | +0.71 / +0.08 | +15.4% | 0.00 | 77% | 3/3 | 64% | search: deflated Sharpe >= 0.90 |
| 13/14 | `62e4e8b781` insider_wave_underwater(discount=0.25, window=20, top=0.21) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | +1.188 | +0.79 | +0.237 | +0.05 / +0.02 | +0.29 / -0.02 | +13.3% | 0.00 | 78% | 3/3 | 100% | search: deflated Sharpe >= 0.90 |

## The luck check (deflated Sharpe)

- **11779 tries so far; 8877 of them could pass at all** (the 100 signals of the first check). Replaying history with no skill in any of those, the luckiest one reaches a t-statistic of **3.41** on average: that is the bar.
- In round numbers, the bar that **1750 independent tries** would set.
- A strategy is judged on the part of its weekly returns that the stocks it may trade do not explain (being invested in a rising market is not skill).
- **0 strategies clear the bar** (deflated Sharpe >= 0.90).
- Highest t-statistic: 3.26, `2d092f2a6d` event_union(parts=3, gap=60) · stop_atr=4.0, rr=None, max_bars=40 · S&P 1500, daily (deflated Sharpe 0.43).
- Stocks each try was tested on: members of the day: 11166, fixed list: 601, not scored again: 12.

## Campaigns: each idea refined round by round (max 5 rounds)

1661 ideas tried; **515 still improving** (search ICIR >= 0.2), 1035 dropped below the bar, 111 finished their 5 rounds.

| idea → best version so far | rounds | tried | gates by round | ICIR | status |
|---|---|---|---|---|---|
| `f527266fab` washout_wave_fund(drop=0.14, bounce=6, window=20, top=0.3, feature=f_ey, min_rank=0.5) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | 1 | 11 | 13 → 13 | +1.40 | improving |
| `a4c4972126` washout_wave_fund(drop=0.14, bounce=6, window=20, top=0.3, feature=f_roa, min_rank=0.5) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | 1 | 11 | 13 → 13 | +1.38 | improving |
| `919e04c5e7` sector_washout_market_wave(drop=0.14, bounce=6, window=28, top=0.24) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | 5 | 38 | 12 → 13 → 13 → 13 → 13 → 13 | +1.33 | finished: 5 rounds |
| `32a8f4fa2c` sector_washout_market_wave(drop=0.14, bounce=6, window=20, top=0.3) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | 2 | 16 | 12 → 13 → 13 | +1.21 | improving |
| `96fcbd15df` sector_washout_market_wave(drop=0.14, bounce=4, window=20, top=0.42) · stop_atr=2.5, rr=None, max_bars=5 · no trend filter · S&P 1500, daily | 3 | 38 | 11 → 12 → 12 → 12 | +1.20 | improving |
| `f421e46829` sector_washout_market_wave(drop=0.14, bounce=4, window=20, top=0.5) · stop_atr=2.5, rr=None, max_bars=5 · no trend filter · S&P 1500, daily | 2 | 26 | 10 → 12 → 12 | +1.17 | improving |
| `517d8d5c8d` insider_after_washout(drop=0.2, bounce=1, after=20) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · sector Energy, daily | 5 | 43 | 13 → 13 → 13 → 13 → 13 → 13 | +1.14 | finished: 5 rounds |
| `ed381493f7` loser_market_wave(lookback=28, bottom=0.1, window=20, top=0.3) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Health Care, daily | 3 | 41 | 10 → 12 → 12 → 12 | +1.14 | improving |
| `53a03e9149` washout_wave_fund(drop=0.14, bounce=6, window=20, top=0.3, feature=f_ey, min_rank=0.7) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily | 2 | 21 | 13 → 13 → 13 | +1.11 | improving |
| `a91b3dc7f1` sector_washout_calmest(drop=0.14, bounce=10, k=10) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=20 · no trend filter · sector Energy, daily | 5 | 26 | 13 → 13 → 13 → 13 → 13 → 13 | +1.06 | finished: 5 rounds |
| `8d8d364333` insider_laggard_wave(lag=0.1, window=14, top=0.21) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | 5 | 45 | 12 → 13 → 13 → 13 → 13 → 13 | +1.06 | finished: 5 rounds |
| `937924acf6` sector_washout_wave_rising(drop=0.14, bounce=6, window=28, top=0.3, rise=10) · stop_atr=4.0, rr=None, max_bars=40 · S&P 1500, daily | 5 | 63 | 11 → 11 → 11 → 13 → 13 → 13 | +1.02 | finished: 5 rounds |
| `2fd9e9df22` washout_wave_fund(drop=0.14, bounce=6, window=20, top=0.3, feature=f_roa, min_rank=0.5) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily | 1 | 11 | 13 → 13 | +1.01 | improving |
| `76b4bc6968` washout_value_leaders(drop=0.14, bounce=2, within=0.5, feature=f_ey, min_rank=0.98) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily | 5 | 40 | 13 → 13 → 13 → 13 → 13 → 13 | +1.00 | finished: 5 rounds |
| `2cd3886f92` insider_market_wave(window=20, top=0.2) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · sector Energy, daily | 2 | 16 | 10 → 12 → 12 | +0.99 | improving |

## Best of each family

| family | tried | best gates | its ICIR (search) | strategy |
|---|---|---|---|---|
| washout_wave_fund | 54 | 13/14 | +1.40 | `f527266fab` washout_wave_fund(drop=0.14, bounce=6, window=20, top=0.3, feature=f_ey, min_rank=0.5) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| sector_washout_market_wave | 118 | 13/14 | +1.33 | `919e04c5e7` sector_washout_market_wave(drop=0.14, bounce=6, window=28, top=0.24) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| sector_washout_wave_rising | 84 | 13/14 | +1.00 | `61b0b4b866` sector_washout_wave_rising(drop=0.14, bounce=6, window=28, top=0.3, rise=14) · stop_atr=4.0, rr=None, max_bars=40 · S&P 1500, daily |
| insider_wave_underwater | 68 | 13/14 | +0.95 | `1b156d18c4` insider_wave_underwater(discount=0.17, window=28, top=0.21) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_market_wave | 63 | 13/14 | +0.79 | `025e36d596` insider_market_wave(window=28, top=0.2) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Energy, daily |
| sector_washout_calmest | 264 | 13/14 | +0.77 | `8020c98215` sector_washout_calmest(drop=0.14, bounce=4, k=3) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| wave_washout_or_underwater | 147 | 13/14 | +0.75 | `15777bbcd0` wave_washout_or_underwater(drop=0.14, bounce=6, discount=0.17, window=14, top=0.24) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| sector_washout_insider | 60 | 13/14 | +0.73 | `e49ed137a3` sector_washout_insider(drop=0.14, bounce=4, window=29) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_laggard_wave | 95 | 13/14 | +0.72 | `bfb8a84efd` insider_laggard_wave(lag=0.2, window=14, top=0.29) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| sector_washout_calm | 231 | 13/14 | +0.71 | `c95c7fa3a6` sector_washout_calm(drop=0.15, bounce=4, max_vol=0.3) · stop_atr=3.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily |
| insider_sector_laggard | 161 | 13/14 | +0.70 | `fd8a0ed44d` insider_sector_laggard(buyers=1, lag=0.2) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_deep_value | 172 | 13/14 | +0.70 | `dfc1118356` insider_deep_value(buyers=1, below=0.35) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Industrials, daily |
| insider_sector_wave | 221 | 13/14 | +0.67 | `67eb95bdc3` insider_sector_wave(buyers=2, companies=4) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Industrials, daily |
| insider_market_stress | 215 | 13/14 | +0.63 | `f043db3139` insider_market_stress(buyers=1, drop=0.08) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Energy, daily |
| washout_value_leaders | 180 | 13/14 | +0.63 | `4e224b951d` washout_value_leaders(drop=0.14, bounce=6, within=0.98, feature=f_ey, min_rank=0.7) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily |
| sector_washout_fund | 67 | 13/14 | +0.63 | `d7919bd59e` sector_washout_fund(drop=0.14, bounce=4, feature=f_ey, min_rank=0.49) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily |
| insider_fresh_wave | 211 | 13/14 | +0.61 | `99d3a04982` insider_fresh_wave(buyers=2, companies=4) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Industrials, daily |
| insider_after_washout | 103 | 13/14 | +0.60 | `1b8e5540b5` insider_after_washout(drop=0.14, bounce=4, after=20) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily |
| insider_stress_low_short | 200 | 13/14 | +0.60 | `52e69f2b97` insider_stress_low_short(drop=0.1, max_rank=0.7) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| event_union | 57 | 13/14 | +0.59 | `338ecfe29b` event_union(parts=3, gap=60) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · sector Financials, daily |
| insider_opportunistic | 176 | 13/14 | +0.59 | `a58ea6d307` insider_opportunistic(buyers=4, years=2) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily |
| insider_underwater | 208 | 13/14 | +0.56 | `cdd7bc6c72` insider_underwater(buyers=1, discount=0.21) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Utilities, daily |
| insider_union | 117 | 13/14 | +0.55 | `b3fa303807` insider_union(parts=3, gap=60) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Industrials, daily |
| insider_stress_leader | 60 | 13/14 | +0.54 | `6e33ef8692` insider_stress_leader(drop=0.15, lead=0.0) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_fresh | 272 | 13/14 | +0.52 | `f917e075fd` insider_fresh(buyers=2, gap=125) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Industrials, daily |
| insider_sector_stress | 146 | 13/14 | +0.51 | `7a1f0745d5` insider_sector_stress(buyers=1, drop=0.08) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_low_short | 211 | 13/14 | +0.51 | `ec6d519657` insider_low_short(buyers=4, max_rank=0.7) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily |
| sector_washout_wave | 63 | 13/14 | +0.51 | `1e6233c2ad` sector_washout_wave(drop=0.14, bounce=4, companies=3, window=60) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| sector_washout_leaders | 221 | 13/14 | +0.50 | `24878bd328` sector_washout_leaders(drop=0.15, bounce=6, within=0.98) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| sector_washout | 145 | 13/14 | +0.50 | `853d3e7180` sector_washout(drop=0.15, bounce=6) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| sector_size_washout | 86 | 13/14 | +0.50 | `bba4dfeb0a` sector_size_washout(drop=0.15, bounce=7, groups=1) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_calm_stress | 72 | 13/14 | +0.48 | `b92239de9e` insider_calm_stress(buyers=1, drop=0.11, max_vol=0.5) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_low_short_wave | 52 | 13/14 | +0.48 | `7e154c6fda` insider_low_short_wave(max_rank=0.3, window=28, top=0.5) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_underwater_z | 135 | 13/14 | +0.47 | `6f20713f31` insider_underwater_z(buyers=1, z=3.92) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Utilities, daily |
| insider_calm_underwater | 123 | 13/14 | +0.46 | `06b0e5e622` insider_calm_underwater(buyers=1, discount=0.28, max_vol=0.98) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| washout_pullback | 68 | 13/14 | +0.46 | `e959742121` washout_pullback(drop=0.14, bounce=8, wait=4) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily |
| insider_underwater_turn | 136 | 13/14 | +0.45 | `6ec2490782` insider_underwater_turn(discount=0.29, confirm=stock, bounce=1) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_turn | 155 | 13/14 | +0.45 | `9f06c0dd75` insider_turn(buyers=2, window=14) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Industrials, daily |
| insider_wave_stress | 270 | 13/14 | +0.45 | `d4bee04c32` insider_wave_stress(companies=2, drop=0.1) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_repeat | 178 | 13/14 | +0.44 | `adedd7e379` insider_repeat(buys=2, window=57) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Industrials, daily |
| insider_clean | 133 | 13/14 | +0.43 | `55d9be158e` insider_clean(buyers=3, quiet=255) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily |
| insider_cluster | 183 | 13/14 | +0.41 | `30b5b6fa77` insider_cluster(buyers=3, days=21) · stop_atr=3.0, rr=None, max_bars=60 · no trend filter · S&P 600 (small), daily |
| insider_accumulation | 136 | 13/14 | +0.40 | `345b2d69d4` insider_accumulation(buyers=3, volume=1.75) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily |
| insider_track_record | 55 | 13/14 | +0.38 | `a786004966` insider_track_record(past=3, hit=0.94) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_defensive | 136 | 13/14 | +0.38 | `8596775757` insider_defensive(gap=730, which=three) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily |
| news_quiet_drop | 92 | 13/14 | +0.37 | `c061607506` news_quiet_drop(drop=2.0, quiet=10) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · sector Utilities, daily |
| insider_consensus | 187 | 13/14 | +0.37 | `ecdf5a2dfd` insider_consensus(votes=1, window=10) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Industrials, daily |
| insider_opportunistic_low_short | 256 | 13/14 | +0.36 | `5e232a3823` insider_opportunistic_low_short(buyers=3, max_rank=0.7) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_calm_low_short | 113 | 13/14 | +0.36 | `82a33db827` insider_calm_low_short(max_vol=0.5, max_rank=0.5) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Industrials, daily |
| insider_track_low_short | 22 | 13/14 | +0.36 | `395013a4ed` insider_track_low_short(past=1, max_rank=0.42) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_calm_fresh | 416 | 13/14 | +0.35 | `3cfdb091d7` insider_calm_fresh(gap=511, max_vol=0.3) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_big_buy | 139 | 13/14 | +0.32 | `6dc6b21bff` insider_big_buy(min_value=500000, officer=True) · stop_atr=2.5, rr=None, max_bars=60 · no trend filter · S&P 600 (small), daily |
| underwater_fund | 52 | 13/14 | +0.29 | `5cf35e9fe5` underwater_fund(discount=0.14, feature=f_ey, min_rank=0.5) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| smooth_event_union | 42 | 13/14 | +0.29 | `a3a48a7f49` smooth_event_union(parts=3, gap=59) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily |
| insider_after_earnings | 187 | 13/14 | +0.27 | `e6600973ed` insider_after_earnings(buyers=3, window=78) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| calm_union | 81 | 13/14 | +0.26 | `23650b32b9` calm_union(parts=1, gap=42) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| sector_reversal | 73 | 13/14 | +0.25 | `1e3c1e11c7` sector_reversal(lookback=5, bottom=0.02) · stop_atr=2.5, rr=None, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_low_vol | 137 | 13/14 | +0.22 | `75999eef2e` insider_low_vol(buyers=1, max_rank=0.7) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Consumer Staples, daily |
| insider_conviction | 241 | 13/14 | +0.22 | `bb35082f6c` insider_conviction(buyers=3, min_bp=3.92) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| loser_market_wave | 80 | 12/14 | +1.14 | `ed381493f7` loser_market_wave(lookback=28, bottom=0.1, window=20, top=0.3) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Health Care, daily |
| insider_wave_low_short | 351 | 12/14 | +0.67 | `90a3363a3e` insider_wave_low_short(companies=4, max_rank=0.98) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Industrials, daily |
| accumulation_pullback | 48 | 12/14 | +0.52 | `0e8b3aa626` accumulation_pullback(buyers=3, volume=1.72, wait=10) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily |
| insider_top_union | 64 | 12/14 | +0.46 | `4557e9e8f6` insider_top_union(parts=4, gap=20) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · sector Health Care, daily |
| insider_top_exec | 161 | 12/14 | +0.42 | `076c384abb` insider_top_exec(min_value=34300, who=ceo) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_buyback | 50 | 12/14 | +0.41 | `0104a9ef21` insider_buyback(buyers=1, shrink=0.02) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · sector Consumer Discretionary, daily |
| insider_opportunistic_wave | 386 | 12/14 | +0.39 | `fd3f082e18` insider_opportunistic_wave(companies=14, window=60) · stop_atr=2.5, rr=None, max_bars=5 · no trend filter · sector Industrials, daily |
| insider_fresh_officer | 248 | 12/14 | +0.36 | `4bc09e288b` insider_fresh_officer(buyers=1, gap=353) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| news_bad_day | 88 | 12/14 | +0.36 | `f6979fe9d3` news_bad_day(drop=3.0, articles=1) · stop_atr=2.5, rr=None, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_ml | 33 | 12/14 | +0.33 | `fe604eaed7` insider_ml(model=gbm, keep=0.49) · stop_atr=4.0, rr=None, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_calm_fresh_turn | 118 | 12/14 | +0.30 | `027fa73a32` insider_calm_fresh_turn(max_vol=0.3, confirm=stock, wait=20) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_opportunistic_exec | 108 | 12/14 | +0.28 | `72695c5770` insider_opportunistic_exec(who=ceo_cfo, years=2) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · sector Information Technology, daily |
| insider_high_short | 99 | 12/14 | +0.23 | `88f1b74271` insider_high_short(buyers=1, min_rank=0.7) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · sector Consumer Discretionary, daily |
| insider_cash_earnings | 35 | 12/14 | +0.23 | `6f37c1541c` insider_cash_earnings(buyers=3, max_accr=-0.02) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| insider_tax_loss | 44 | 11/14 | +0.68 | `2c01c24c8a` insider_tax_loss(buyers=1, drop=0.2) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily |
| insider_filing_lag | 104 | 11/14 | +0.45 | `b1a2116e9d` insider_filing_lag(mode=prompt, buyers=2) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · sector Health Care, daily |
| insider_fund | 105 | 11/14 | +0.28 | `8118c2e637` insider_fund(buyers=3, feature=f_ey) · stop_atr=2.5, rr=None, max_bars=5 · no trend filter · S&P 1500, daily |
| insider_confirm | 115 | 10/14 | +0.50 | `1fd8a0d01f` insider_confirm(buyers=4, wait=10) · stop_atr=2.5, rr=None, max_bars=5 · no trend filter · sector Industrials, daily |
| insider_momentum | 47 | 10/14 | +0.42 | `72b5fa1c70` insider_momentum(buyers=2, min_rank=0.49) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · sector Industrials, daily |
| vwap | 214 | 10/14 | +0.30 | `59e9efbbe7` vwap(k=2.0, trend_ma=140) · stop_atr=1.5, rr=2.0, max_bars=12 |
| stock_washout | 8 | 10/14 | +0.13 | `2eb2e5708d` stock_washout(drop=0.15, bounce=3) · stop_atr=3.0, rr=None, max_bars=20 · no trend filter · S&P 1500, daily |
| insider_reclaim | 8 | 10/14 | +0.01 | `0cd1e753e2` insider_reclaim(dip=0.2, within=20) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| same_month_seasonality | 102 | 9/14 | +0.25 | `f8ebbb22c9` same_month_seasonality(top=0.05, years=5) · stop_atr=3.0, rr=None, max_bars=60 · no trend filter · sector Industrials, daily |
| ml_rank_short | 4 | 9/14 | +0.16 | `1d6baf4151` ml_rank_short(model=ridge, top=0.02) · stop_atr=3.0, rr=None, max_bars=20 · no trend filter · S&P 1500, daily |
| ml_rank | 4 | 9/14 | +0.14 | `9757090abb` ml_rank(model=ridge, top=0.05) · stop_atr=3.0, rr=None, max_bars=20 · no trend filter · S&P 1500, daily |
| ml_rank_fund | 4 | 9/14 | +0.12 | `2bf8b0521a` ml_rank_fund(model=ridge, top=0.02) · stop_atr=3.0, rr=None, max_bars=20 · no trend filter · S&P 1500, daily |
| stress_calm_leaders | 8 | 9/14 | -0.02 | `3c6edd688c` stress_calm_leaders(drop=0.05, max_vol=0.4) · stop_atr=3.0, rr=None, max_bars=20 · no trend filter · S&P 1500, daily |
| earnings_run_up | 4 | 9/14 | -0.03 | `d5a4ea7511` earnings_run_up(lead=3) · stop_atr=3.0, rr=None, max_bars=10 · no trend filter · S&P 1500, daily |
| volume_breakout | 72 | 8/14 | +0.26 | `2f7b678096` volume_breakout(n=20, m=3.5) · stop_atr=1.5, rr=None, max_bars=3 |
| donchian | 94 | 7/14 | +0.34 | `e4dbf9e4e1` donchian(n=118, trend_ma=140) · stop_atr=1.5, rr=None, max_bars=2 · no trend filter |
| insider_strong_sector | 4 | 7/14 | +0.20 | `7dafa34ee5` insider_strong_sector(top=0.5) · stop_atr=4.0, rr=None, max_bars=40 · no trend filter · S&P 1500, daily |
| lead_lag_sector | 8 | 7/14 | +0.06 | `b64cceebc6` lead_lag_sector(lead=0.05, days=5) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| opening_range | 24 | 6/14 | +0.53 | `a406807eaa` opening_range(n_open=1) · stop_atr=1.5, rr=None, max_bars=1 · no trend filter |
| xs_reversal | 30 | 6/14 | +0.15 | `d2867573f6` xs_reversal(lookback=6, bottom=4) · stop_atr=1.5, rr=None, max_bars=1 |
| momentum_pullback | 8 | 6/14 | +0.10 | `bc0058b8bb` momentum_pullback(top=0.1, bottom=0.05) · stop_atr=3.0, rr=None, max_bars=20 · no trend filter · S&P 1500, daily |
| reversal_5d | 36 | 6/14 | +0.08 | `71c1696dd3` reversal_5d(bottom=0.02) · stop_atr=2.5, rr=None, max_bars=5 · S&P 400 (mid), daily |
| xs_momentum | 30 | 6/14 | +0.05 | `7ffb46fdcc` xs_momentum(lookback=120, top=4) · stop_atr=1.0, rr=1.5, max_bars=6 |
| short_retreat | 4 | 6/14 | +0.02 | `681bf2ff42` short_retreat(ratio=0.6) · stop_atr=3.0, rr=None, max_bars=20 · no trend filter · S&P 1500, daily |
| rsi2 | 41 | 6/14 | -0.00 | `9dcb4f23b3` rsi2(rsi_n=3, threshold=5.0, trend_ma=200) · stop_atr=1.5, rr=None, max_bars=1 |
| momentum_12_1 | 36 | 6/14 | -0.19 | `a78793293b` momentum_12_1(top=0.05) · stop_atr=2.5, rr=None, max_bars=5 · S&P 400 (mid), daily |
| intraday_momentum | 15 | 6/14 | -0.21 | `67dfe34cd4` intraday_momentum(k=1.0) · stop_atr=2.5, rr=None, trail_atr=3.0 |
| squeeze | 21 | 6/14 | -0.36 | `5f107ac95d` squeeze() · stop_atr=3.0, rr=None, trail_atr=4.0, adx_threshold=25.0 · stocks+etfs |
| earnings_overreaction | 27 | 5/14 | +0.19 | `9895a359e5` earnings_overreaction(z=2.5, volume=1.5) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · S&P 500, daily |
| net_buyback | 8 | 5/14 | +0.10 | `2c4b59147d` net_buyback(shrink=0.02, trend=0) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| gap_fade | 15 | 5/14 | -0.17 | `63e0bb1295` gap_fade(g=1.0) · stop_atr=1.5, rr=None, max_bars=1 |
| liquidity_sweep | 20 | 5/14 | -0.25 | `ad23174e9f` liquidity_sweep(n=35, k=0.25) · stop_atr=1.5, rr=None, max_bars=1 |
| turn_of_month | 4 | 4/14 | +0.16 | `7fe97d96af` turn_of_month(days_before=1, max_vol=0.4) · stop_atr=2.5, rr=None, max_bars=5 · no trend filter · S&P 1500, daily |
| low_vol_monthly | 8 | 4/14 | -0.05 | `e547e7de94` low_vol_monthly(bottom=0.1, trend=200) · stop_atr=3.0, rr=None, max_bars=20 · no trend filter · S&P 1500, daily |
| insider_near_high | 4 | 4/14 | -0.22 | `ec357e6fce` insider_near_high(buyers=2, within=0.05) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| earnings_drift | 15 | 4/14 | -0.24 | `820a1f2904` earnings_drift(x=0.5) · stop_atr=2.0, rr=2.0 |
| btc_lead | 10 | 4/14 | -0.52 | `498531f181` btc_lead(k=0.75) · stop_atr=1.5, rr=None, max_bars=1 |
| sector_momentum | 8 | 3/14 | -0.06 | `bf459ffb74` sector_momentum(top=2, ma=200) · stop_atr=3.0, rr=None, max_bars=20 · no trend filter · S&P 1500, daily |
| momentum_low_vol | 8 | 3/14 | -0.07 | `cbfb01bd5f` momentum_low_vol(top=0.05, max_vol=0.3) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| earnings_reaction | 27 | 3/14 | -0.10 | `b1a0e34302` earnings_reaction(z=2.5, volume=1.5) · stop_atr=3.0, rr=None, max_bars=20 · S&P 500, daily |
| news_good_day | 8 | 3/14 | -0.28 | `e563564b0d` news_good_day(rise=3.0, articles=3) · stop_atr=3.0, rr=None, max_bars=20 · no trend filter · S&P 1500, daily |
| high_52w | 36 | 3/14 | -0.32 | `59732b89d7` high_52w(within=0.03) · stop_atr=2.5, rr=None, max_bars=5 · S&P 500, daily |
| momentum_low_short | 8 | 2/14 | -0.09 | `742a275317` momentum_low_short(top=0.1, max_rank=0.3) · stop_atr=3.0, rr=None, max_bars=20 · no trend filter · S&P 1500, daily |
| overnight_momentum | 8 | 2/14 | -0.09 | `26b90594bc` overnight_momentum(lookback=60, top=0.1) · stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 · no trend filter · S&P 1500, daily |
| smooth_momentum | 8 | 2/14 | -0.13 | `66f87d0fbe` smooth_momentum(top=0.1, within=0.3) · stop_atr=3.0, rr=None, max_bars=20 · no trend filter · S&P 1500, daily |
| residual_momentum | 4 | 2/14 | -0.15 | `1ca63533a6` residual_momentum(top=0.05, lookback=252) · stop_atr=3.0, rr=None, max_bars=20 · no trend filter · S&P 1500, daily |
| insider_dip | 144 | 1/14 | +nan | `4ee8edec35` insider_dip(buyers=2, days=30, drop=0.1) · stop_atr=3.0, rr=None, max_bars=10 · S&P 600 (small), daily |

## The loop: 10118 children tried (improved versions aimed at a parent's failures)

- breadth failed: 93 tried, best 9/14 gates
- edge peaks at 2 bars, exit at 1: 1 tried, best 6/14 gates
- edge peaks at 2 bars, exit at 12: 1 tried, best 6/14 gates
- edge peaks at 2 bars, exit at 5: 1 tried, best 7/14 gates
- edge peaks at 2 bars, exit at 60: 1 tried, best 8/14 gates
- edge peaks at 20 bars, exit at 10: 1 tried, best 10/14 gates
- edge peaks at 20 bars, exit at 40: 3 tried, best 12/14 gates
- edge peaks at 20 bars, exit at 5: 2 tried, best 6/14 gates
- edge peaks at 20 bars, exit at 60: 3 tried, best 12/14 gates
- edge peaks at 3 bars, exit at 1: 1 tried, best 8/14 gates
- edge peaks at 40 bars, exit at 10: 5 tried, best 11/14 gates
- edge peaks at 40 bars, exit at 20: 40 tried, best 13/14 gates
- edge peaks at 40 bars, exit at 5: 6 tried, best 12/14 gates
- edge peaks at 6 bars, exit at 1: 2 tried, best 6/14 gates
- edge peaks at 6 bars, exit at 2: 1 tried, best 4/14 gates
- edge peaks at 60 bars, exit at 10: 25 tried, best 13/14 gates
- edge peaks at 60 bars, exit at 2: 1 tried, best 9/14 gates
- edge peaks at 60 bars, exit at 20: 62 tried, best 13/14 gates
- edge peaks at 60 bars, exit at 5: 98 tried, best 13/14 gates
- fails in some regime: 561 tried, best 13/14 gates
- no better than random: 2042 tried, best 13/14 gates
- parameter neighbour: 5577 tried, best 13/14 gates
- unstable / decaying: 36 tried, best 10/14 gates
- works only in some sectors: 1555 tried, best 13/14 gates

## Why strategies fail (all attempts)

- search: deflated Sharpe >= 0.90: 11779 of 11779
- shelf life: positive in every market regime seen: 7161 of 11779
- shelf life: no decay (2nd half >= half of 1st): 5761 of 11779
- robust: parameter neighbours keep >= half the edge (2+ tested): 5440 of 11779
- shelf life: positive in >= 55% of months: 5101 of 11779
- search: ICIR >= 0.2 (stable month to month): 4732 of 11779
- decay: edge still >= half its peak at the exit, peak after the first bar: 4537 of 11779
- shelf life: works on >= 55% of assets (S&P 500: of sectors): 4337 of 11779
- validation: positive edge: 4292 of 11779
- validation: makes money after costs: 3845 of 11779
- validation: beats random entries: 3703 of 11779
- search: beats random entries (avg R): 3507 of 11779
- search: at least 100 signals: 2902 of 11779
- search: positive edge (IC): 1562 of 11779

## Vault tests (one per idea, final)

- `1591c2bcb6` insider_low_short(buyers=1, max_rank=0.3) | stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 | no trend filter | S&P 1500, daily: **PASS** (return +5.4%, avg R +0.05, IC +0.715, ICIR +0.93 vs +0.29 in the search) on 2026-12-06
- `3ce4f83a88` insider_underwater(buyers=1, discount=0.29) | stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 | no trend filter | S&P 1500, daily: **FAIL** (return -1.0%, avg R -0.03, IC +0.748, ICIR +0.61 vs +0.49 in the search) on 2026-12-06
- `5aca4825d9` insider_cluster(buyers=3, days=90) | stop_atr=2.5, rr=None, max_bars=60 | no trend filter | sector Industrials, daily: **PASS** (return +9.4%, avg R +0.67, IC +2.644, ICIR +0.65 vs +0.41 in the search) on 2026-12-06

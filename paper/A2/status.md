# A – Insiders + SPY

Strategy: `1591c2bcb6` insider_low_short(buyers=1, max_rank=0.3) | stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 | no trend filter | S&P 1500, daily
Started 2026-10-23 with $94,600. Data through 2026-12-21. **Equity $89,861** (-5.01%).

From 26 Oct 2026 (user's go 2026-10-24; until then A traded the hourly ML system, now paper/ as a research book): account D's insider rule (`1591c2bcb6`, insider_low_short: an insider buys an S&P 1500 stock in the open market, short sellers are not betting against it; 3 ATR trailing stop, 60 sessions, 0.4% of equity at risk a trade), and the money the trades leave idle held in SPY. Backtest: 15.3% a year vs SPY 11.2% in 2017-2022 (Sharpe 0.72 vs 0.63), 27.1% vs 23.3% in 2023 to mid-2025 (Sharpe 1.32 vs 1.38): reports/2026-10-20-insider-spy/. Starts with A's paper equity at the switch.

## Open positions

- **ALG** 22.13 shares, entry 133.19, stop 135.03, now 144.15 (+0.68R)
- **CIEN** 5.38 shares, entry 295.55, stop 231.26, now 293.56 (-0.03R)
- **CMI** 7.58 shares, entry 438.64, stop 401.63, now 440.11 (+0.03R)
- **CNH** 219.31 shares, entry 11.47, stop 11.04, now 11.77 (+0.18R)
- **COHR** 5.34 shares, entry 229.86, stop 227.35, now 284.54 (+0.77R)
- **DOCN** 14.27 shares, entry 78.98, stop 67.52, now 83.59 (+0.18R)
- **ESE** 13.33 shares, entry 220.76, stop 204.12, now 227.65 (+0.26R)
- **GLPI** 151.02 shares, entry 36.93, stop 35.10, now 37.22 (+0.12R)
- **HOOD** 24.35 shares, entry 73.46, stop 62.57, now 75.05 (+0.11R)
- **HSIC** 49.44 shares, entry 86.04, stop 80.12, now 86.10 (+0.01R)
- **IESC** 8.02 shares, entry 186.99, stop 172.19, now 182.88 (-0.09R)
- **KDP** 114.74 shares, entry 31.88, stop 30.27, now 32.62 (+0.24R)
- **KTOS** 52.55 shares, entry 31.74, stop 29.54, now 34.78 (+0.43R)
- **NVT** 13.74 shares, entry 120.20, stop 102.50, now 121.46 (+0.05R)
- **PLD** 49.27 shares, entry 122.67, stop 121.65, now 128.76 (+0.84R)
- **SANM** 9.42 shares, entry 157.19, stop 152.92, now 183.08 (+0.67R)
- **SF** 63.70 shares, entry 63.43, stop 59.52, now 64.39 (+0.17R)
- **TFIN** 55.41 shares, entry 48.24, stop 45.16, now 50.01 (+0.28R)
- **WAL** 57.57 shares, entry 59.79, stop 57.24, now 62.88 (+0.51R)
- **WDC** 4.79 shares, entry 304.35, stop 306.04, now 366.45 (+0.85R)
- **WMB** 50.90 shares, entry 65.37, stop 67.54, now 73.68 (+1.22R)
- **SPY** (idle cash) 36.48 shares, now 731.48

## New signals (bought at the next open)

- **MCHP** 34.83 shares around 64.93, stop 54.66

## Closed trades

- 2026-11-05 CLF: -0.79R, $-299 (trail)
- 2026-11-12 STC: -0.24R, $-90 (trail)
- 2026-11-16 ENPH: -0.53R, $-200 (trail)
- 2026-11-16 THRM: -0.24R, $-91 (trail)
- 2026-11-17 BANC: -1.02R, $-389 (stop)
- 2026-11-18 HBAN: -0.98R, $-373 (trail)
- 2026-11-19 BA: -0.90R, $-343 (trail)
- 2026-11-19 CVS: -0.39R, $-148 (trail)
- 2026-11-19 FFIN: -0.42R, $-159 (trail)
- 2026-11-19 TBBK: -0.67R, $-256 (trail)
- 2026-11-20 SMCI: -0.87R, $-332 (trail)
- 2026-11-20 CAT: -0.99R, $-376 (trail)
- 2026-11-20 CRH: -0.43R, $-163 (trail)
- 2026-11-20 ECHO: -0.69R, $-263 (trail)
- 2026-11-20 IBKR: -0.53R, $-200 (trail)
- 2026-11-20 LSCC: -0.10R, $-40 (trail)
- 2026-11-20 NTRS: -0.46R, $-174 (trail)
- 2026-11-23 SHEN: -0.44R, $-165 (trail)
- 2026-11-25 WCC: -0.74R, $-282 (trail)
- 2026-12-03 LKFN: -1.00R, $-383 (trail)
- 2026-12-03 BBT: -0.79R, $-298 (trail)
- 2026-12-07 CTVA: -0.67R, $-248 (trail)
- 2026-12-08 STWD: -0.97R, $-366 (trail)
- 2026-12-10 FICO: -0.55R, $-206 (trail)
- 2026-12-10 LKQ: -0.47R, $-178 (trail)
- 2026-12-10 TJX: -0.49R, $-172 (trail)
- 2026-12-11 BX: -0.62R, $-234 (trail)
- 2026-12-11 SYY: +0.44R, $+164 (trail)
- 2026-12-14 BKR: -0.25R, $-95 (trail)
- 2026-12-14 FUN: -0.81R, $-305 (trail)
- 2026-12-15 ETN: -0.49R, $-179 (trail)
- 2026-12-16 ELV: -0.72R, $-248 (trail)
- 2026-12-16 HL: -0.50R, $-185 (trail)
- 2026-12-16 WY: -0.93R, $-349 (trail)
- 2026-12-18 IOSP: -0.53R, $-199 (trail)

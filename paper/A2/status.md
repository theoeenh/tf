# A – Insiders + SPY

Strategy: `1591c2bcb6` insider_low_short(buyers=1, max_rank=0.3) | stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 | no trend filter | S&P 1500, daily
Started 2026-10-23 with $94,600. Data through 2026-12-18. **Equity $89,382** (-5.52%).

From 26 Oct 2026 (user's go 2026-10-24; until then A traded the hourly ML system, now paper/ as a research book): account D's insider rule (`1591c2bcb6`, insider_low_short: an insider buys an S&P 1500 stock in the open market, short sellers are not betting against it; 3 ATR trailing stop, 60 sessions, 0.4% of equity at risk a trade), and the money the trades leave idle held in SPY. Backtest: 15.3% a year vs SPY 11.2% in 2017-2022 (Sharpe 0.72 vs 0.63), 27.1% vs 23.3% in 2023 to mid-2025 (Sharpe 1.32 vs 1.38): reports/2026-10-20-insider-spy/. Starts with A's paper equity at the switch.

## Open positions

- **ALG** 22.13 shares, entry 133.19, stop 135.03, now 140.83 (+0.48R)
- **CMI** 7.58 shares, entry 438.64, stop 400.27, now 433.24 (-0.11R)
- **CNH** 219.31 shares, entry 11.47, stop 11.01, now 11.52 (+0.03R)
- **COHR** 5.34 shares, entry 229.86, stop 225.36, now 293.34 (+0.90R)
- **DOCN** 14.27 shares, entry 78.98, stop 67.19, now 86.90 (+0.31R)
- **ESE** 13.33 shares, entry 220.76, stop 201.46, now 225.86 (+0.19R)
- **GLPI** 151.02 shares, entry 36.93, stop 35.10, now 37.17 (+0.10R)
- **HOOD** 24.35 shares, entry 73.46, stop 62.57, now 73.14 (-0.02R)
- **HSIC** 49.44 shares, entry 86.04, stop 80.06, now 85.19 (-0.12R)
- **IESC** 8.02 shares, entry 186.99, stop 171.65, now 184.00 (-0.07R)
- **KDP** 114.74 shares, entry 31.88, stop 30.27, now 33.32 (+0.47R)
- **KTOS** 52.55 shares, entry 31.74, stop 28.28, now 33.49 (+0.25R)
- **NVT** 13.74 shares, entry 120.20, stop 101.01, now 120.67 (+0.02R)
- **PLD** 49.27 shares, entry 122.67, stop 121.52, now 128.86 (+0.86R)
- **SANM** 9.42 shares, entry 157.19, stop 151.85, now 183.92 (+0.69R)
- **SF** 63.70 shares, entry 63.43, stop 58.97, now 63.59 (+0.03R)
- **TFIN** 55.41 shares, entry 48.24, stop 44.96, now 50.45 (+0.35R)
- **WAL** 57.57 shares, entry 59.79, stop 56.65, now 62.37 (+0.43R)
- **WDC** 4.79 shares, entry 304.35, stop 303.16, now 365.10 (+0.83R)
- **WMB** 50.90 shares, entry 65.37, stop 67.17, now 72.11 (+0.99R)
- **SPY** (idle cash) 39.59 shares, now 727.39

## New signals (bought at the next open)

- **CIEN** 5.38 shares around 293.31, stop 227.06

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

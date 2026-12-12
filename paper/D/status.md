# D – Insider + low short, bought at the open (timing test)

Strategy: `1591c2bcb6` insider_low_short(buyers=1, max_rank=0.3) | stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 | no trend filter | S&P 1500, daily
Started 2026-10-12 with $100,000. Data through 2026-12-11. **Equity $91,762** (-8.24%).

Since 12 Oct 2026 the finder's most active 13/14 candidate (`1591c2bcb6`, NOT graduated: it fails the luck check): buy an S&P 1500 stock the day an insider buys it in the open market (first purchase in 90 days) while short sellers are not betting against it (20-day short share of off-exchange volume, FINRA, in the lowest 30% of the S&P 1500). Stop 3 ATR trailing, out after 60 sessions, 0.4% of equity at risk per trade. From 7 Dec 2026 (user's go 2026-12-06): the same rule as account A, so D tests the other buy timing: its buys go at the open, A's 15 minutes after it (from 16 Nov). Same stocks, same days: the fill against the paper's opening price is compared trade by trade (paper/research/2026-12-06-review.md). A finder graduate would take this account over.

## Open positions

- **ALG** 23.17 shares, entry 133.19, stop 135.03, now 144.93 (+0.73R)
- **BKR** 60.68 shares, entry 46.28, stop 44.66, now 46.39 (+0.02R)
- **CMI** 7.92 shares, entry 438.64, stop 395.86, now 425.55 (-0.28R)
- **CNH** 230.10 shares, entry 11.47, stop 10.87, now 11.69 (+0.13R)
- **COHR** 5.59 shares, entry 229.86, stop 200.59, now 255.83 (+0.37R)
- **DOCN** 14.94 shares, entry 78.98, stop 62.98, now 74.01 (-0.20R)
- **ELV** 8.03 shares, entry 384.51, stop 352.27, now 369.68 (-0.33R)
- **ESE** 13.93 shares, entry 220.76, stop 199.19, now 222.49 (+0.06R)
- **ETN** 7.04 shares, entry 337.80, stop 310.58, now 320.37 (-0.32R)
- **FUN** 167.11 shares, entry 11.64, stop 9.74, now 10.23 (-0.59R)
- **GLPI** 157.70 shares, entry 36.93, stop 34.60, now 36.93 (+0.00R)
- **HL** 155.83 shares, entry 12.49, stop 11.16, now 12.14 (-0.14R)
- **HOOD** 25.49 shares, entry 73.46, stop 61.35, now 67.13 (-0.43R)
- **HSIC** 51.68 shares, entry 86.04, stop 79.78, now 86.68 (+0.09R)
- **IESC** 8.41 shares, entry 186.99, stop 167.84, now 175.86 (-0.25R)
- **IOSP** 44.82 shares, entry 79.10, stop 74.26, now 76.87 (-0.25R)
- **KTOS** 55.14 shares, entry 31.74, stop 27.49, now 32.41 (+0.10R)
- **NVT** 14.39 shares, entry 120.20, stop 99.91, now 110.49 (-0.35R)
- **PLD** 51.06 shares, entry 123.71, stop 121.57, now 125.28 (+0.21R)
- **SANM** 9.86 shares, entry 157.19, stop 133.94, now 159.02 (+0.05R)
- **WMB** 53.23 shares, entry 65.37, stop 67.15, now 68.64 (+0.48R)
- **WY** 222.66 shares, entry 20.82, stop 19.19, now 20.29 (-0.30R)

## New signals (bought at the next open)

- **SF** 66.52 shares around 62.51, stop 56.99
- **WDC** 5.00 shares around 303.89, stop 230.54

## Closed trades

- 2026-10-23 PRIM: -0.95R, $-382 (trail)
- 2026-11-04 FIS: -1.64R, $-654 (trail)
- 2026-11-05 EME: -1.16R, $-464 (trail)
- 2026-11-05 CLF: -0.79R, $-316 (trail)
- 2026-11-12 STC: -0.24R, $-95 (trail)
- 2026-11-16 ENPH: -0.53R, $-213 (trail)
- 2026-11-16 THRM: -0.24R, $-96 (trail)
- 2026-11-17 BANC: -1.02R, $-413 (stop)
- 2026-11-18 HBAN: -0.98R, $-392 (trail)
- 2026-11-19 BA: -0.90R, $-360 (trail)
- 2026-11-19 CVS: -0.39R, $-155 (trail)
- 2026-11-19 FFIN: -0.42R, $-168 (trail)
- 2026-11-19 TBBK: -0.67R, $-268 (trail)
- 2026-11-20 SMCI: -0.87R, $-348 (trail)
- 2026-11-20 CAT: -0.99R, $-395 (trail)
- 2026-11-20 CRH: -0.43R, $-170 (trail)
- 2026-11-20 ECHO: -0.69R, $-275 (trail)
- 2026-11-20 IBKR: -0.53R, $-210 (trail)
- 2026-11-20 LSCC: -0.10R, $-42 (trail)
- 2026-11-20 NTRS: -0.46R, $-185 (trail)
- 2026-11-23 SHEN: -0.44R, $-173 (trail)
- 2026-11-25 WCC: -0.74R, $-295 (trail)
- 2026-12-03 LKFN: -1.00R, $-401 (trail)
- 2026-12-03 BBT: -0.79R, $-315 (trail)
- 2026-12-07 CTVA: -0.67R, $-261 (trail)
- 2026-12-08 STWD: -0.97R, $-384 (trail)
- 2026-12-09 PEP: +0.84R, $+335 (trail)
- 2026-12-10 FICO: -0.55R, $-215 (trail)
- 2026-12-10 LKQ: -0.47R, $-187 (trail)
- 2026-12-10 TJX: -0.49R, $-179 (trail)
- 2026-12-11 BX: -0.62R, $-245 (trail)
- 2026-12-11 SYY: +0.44R, $+171 (trail)

# D – Insider + low short, bought at the open (timing test)

Strategy: `1591c2bcb6` insider_low_short(buyers=1, max_rank=0.3) | stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 | no trend filter | S&P 1500, daily
Started 2026-10-12 with $100,000. Data through 2026-12-09. **Equity $94,164** (-5.84%).

Since 12 Oct 2026 the finder's most active 13/14 candidate (`1591c2bcb6`, NOT graduated: it fails the luck check): buy an S&P 1500 stock the day an insider buys it in the open market (first purchase in 90 days) while short sellers are not betting against it (20-day short share of off-exchange volume, FINRA, in the lowest 30% of the S&P 1500). Stop 3 ATR trailing, out after 60 sessions, 0.4% of equity at risk per trade. From 7 Dec 2026 (user's go 2026-12-06): the same rule as account A, so D tests the other buy timing: its buys go at the open, A's 15 minutes after it (from 16 Nov). Same stocks, same days: the fill against the paper's opening price is compared trade by trade (paper/research/2026-12-06-review.md). A finder graduate would take this account over.

## Open positions

- **ALG** 23.17 shares, entry 133.19, stop 135.03, now 148.28 (+0.94R)
- **BKR** 60.68 shares, entry 46.28, stop 44.66, now 48.72 (+0.38R)
- **BX** 31.23 shares, entry 120.02, stop 112.23, now 118.93 (-0.09R)
- **CMI** 7.92 shares, entry 438.64, stop 395.57, now 441.97 (+0.07R)
- **CNH** 230.10 shares, entry 11.47, stop 10.87, now 12.06 (+0.35R)
- **COHR** 5.59 shares, entry 229.86, stop 199.15, now 240.76 (+0.15R)
- **DOCN** 14.94 shares, entry 78.98, stop 61.95, now 80.69 (+0.07R)
- **ELV** 8.03 shares, entry 384.51, stop 351.23, now 387.73 (+0.07R)
- **ESE** 13.93 shares, entry 220.76, stop 199.19, now 225.58 (+0.18R)
- **ETN** 7.04 shares, entry 337.80, stop 308.65, now 336.56 (-0.02R)
- **FICO** 2.79 shares, entry 705.05, stop 635.64, now 643.17 (-0.44R)
- **FUN** 167.11 shares, entry 11.64, stop 9.72, now 11.01 (-0.26R)
- **HL** 155.83 shares, entry 12.49, stop 11.16, now 13.28 (+0.32R)
- **HOOD** 25.49 shares, entry 73.46, stop 61.29, now 74.35 (+0.06R)
- **HSIC** 51.68 shares, entry 86.04, stop 79.19, now 86.18 (+0.02R)
- **IESC** 8.41 shares, entry 186.99, stop 167.02, now 188.18 (+0.03R)
- **IOSP** 44.82 shares, entry 79.10, stop 74.22, now 78.42 (-0.08R)
- **KTOS** 55.14 shares, entry 31.74, stop 26.98, now 32.76 (+0.15R)
- **LKQ** 138.25 shares, entry 19.93, stop 18.61, now 19.10 (-0.29R)
- **NVT** 14.39 shares, entry 120.20, stop 98.68, now 113.90 (-0.23R)
- **PLD** 51.06 shares, entry 123.71, stop 121.57, now 127.30 (+0.49R)
- **SANM** 9.86 shares, entry 157.19, stop 132.07, now 159.39 (+0.06R)
- **SYY** 58.59 shares, entry 75.11, stop 78.08, now 80.14 (+0.75R)
- **TJX** 28.65 shares, entry 140.85, stop 134.66, now 137.61 (-0.26R)
- **WMB** 52.87 shares, entry 65.86, stop 67.65, now 73.34 (+1.09R)
- **WY** 222.66 shares, entry 20.82, stop 19.19, now 20.64 (-0.10R)

## New signals (bought at the next open)

None.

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

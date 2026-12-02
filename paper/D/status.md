# D – Insider + low short (early test)

Strategy: `1591c2bcb6` insider_low_short(buyers=1, max_rank=0.3) | stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 | no trend filter | S&P 1500, daily
Started 2026-10-12 with $100,000. Data through 2026-12-02. **Equity $95,214** (-4.79%).

Early test of the finder's most active 13/14 candidate (`1591c2bcb6`, NOT graduated: it fails only the luck check): buy an S&P 1500 stock the day an insider buys it in the open market (first purchase in 90 days) while short sellers are not betting against it (20-day short share of off-exchange volume, FINRA, in the lowest 30% of the S&P 1500). Stop 3 ATR trailing, out after 60 sessions, 0.4% of equity at risk per trade. About 230 trades a year in the backtest (search avg +0.14R, validation +0.20R). User's go 2026-10-10; a finder graduate would take this account over.

## Open positions

- **ALG** 23.17 shares, entry 133.19, stop 129.51, now 139.73 (+0.41R)
- **BBT** 179.42 shares, entry 30.77, stop 29.06, now 29.92 (-0.38R)
- **BKR** 60.68 shares, entry 46.28, stop 44.36, now 49.20 (+0.45R)
- **BX** 31.23 shares, entry 120.02, stop 110.35, now 122.49 (+0.19R)
- **CNH** 230.10 shares, entry 11.47, stop 10.73, now 12.07 (+0.35R)
- **COHR** 5.59 shares, entry 229.86, stop 191.07, now 260.64 (+0.43R)
- **CTVA** 194.73 shares, entry 9.20, stop 7.75, now 8.16 (-0.52R)
- **DOCN** 14.94 shares, entry 78.98, stop 58.98, now 82.93 (+0.16R)
- **ELV** 8.00 shares, entry 386.22, stop 349.64, now 384.12 (-0.05R)
- **ETN** 7.04 shares, entry 337.80, stop 300.90, now 352.11 (+0.26R)
- **FICO** 2.79 shares, entry 705.05, stop 632.75, now 684.55 (-0.15R)
- **FUN** 167.11 shares, entry 11.64, stop 9.57, now 11.71 (+0.03R)
- **HL** 155.83 shares, entry 12.49, stop 10.23, now 12.57 (+0.03R)
- **HOOD** 25.49 shares, entry 73.46, stop 60.56, now 75.42 (+0.13R)
- **IESC** 8.41 shares, entry 186.99, stop 161.37, now 204.90 (+0.40R)
- **IOSP** 44.82 shares, entry 79.10, stop 73.22, now 79.25 (+0.02R)
- **KTOS** 55.14 shares, entry 31.74, stop 25.71, now 31.33 (-0.06R)
- **LKFN** 81.64 shares, entry 62.29, stop 58.17, now 59.44 (-0.58R)
- **LKQ** 138.25 shares, entry 19.93, stop 18.37, now 19.04 (-0.31R)
- **NVT** 14.39 shares, entry 120.20, stop 96.86, now 116.56 (-0.13R)
- **PEP** 48.93 shares, entry 130.94, stop 137.23, now 141.37 (+1.28R)
- **PLD** 51.06 shares, entry 123.71, stop 120.80, now 127.99 (+0.59R)
- **SANM** 9.86 shares, entry 157.19, stop 128.68, now 163.34 (+0.16R)
- **STWD** 332.64 shares, entry 11.76, stop 10.60, now 10.97 (-0.66R)
- **SYY** 58.59 shares, entry 75.11, stop 77.76, now 81.74 (+0.99R)
- **TJX** 28.65 shares, entry 140.85, stop 134.01, now 136.62 (-0.33R)
- **WMB** 52.88 shares, entry 65.86, stop 65.60, now 72.29 (+0.94R)
- **WY** 220.16 shares, entry 21.03, stop 19.31, now 20.61 (-0.23R)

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
- 2026-11-20 NTRS: -0.46R, $-186 (trail)
- 2026-11-23 SHEN: -0.44R, $-173 (trail)
- 2026-11-25 WCC: -0.74R, $-295 (trail)

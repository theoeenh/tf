# D – Insider + low short (early test)

Strategy: `1591c2bcb6` insider_low_short(buyers=1, max_rank=0.3) | stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 | no trend filter | S&P 1500, daily
Started 2026-10-12 with $100,000. Data through 2026-12-01. **Equity $95,335** (-4.66%).

Early test of the finder's most active 13/14 candidate (`1591c2bcb6`, NOT graduated: it fails only the luck check): buy an S&P 1500 stock the day an insider buys it in the open market (first purchase in 90 days) while short sellers are not betting against it (20-day short share of off-exchange volume, FINRA, in the lowest 30% of the S&P 1500). Stop 3 ATR trailing, out after 60 sessions, 0.4% of equity at risk per trade. About 230 trades a year in the backtest (search avg +0.14R, validation +0.20R). User's go 2026-10-10; a finder graduate would take this account over.

## Open positions

- **ALG** 23.17 shares, entry 133.19, stop 129.32, now 141.69 (+0.53R)
- **BBT** 179.42 shares, entry 30.77, stop 29.00, now 30.12 (-0.29R)
- **BKR** 60.68 shares, entry 46.28, stop 44.17, now 49.52 (+0.50R)
- **BX** 31.23 shares, entry 120.02, stop 109.88, now 120.80 (+0.06R)
- **CNH** 230.10 shares, entry 11.47, stop 10.72, now 12.28 (+0.48R)
- **COHR** 5.59 shares, entry 229.86, stop 188.73, now 265.86 (+0.51R)
- **CTVA** 194.73 shares, entry 9.20, stop 7.74, now 8.26 (-0.47R)
- **DOCN** 14.94 shares, entry 78.98, stop 58.02, now 83.71 (+0.19R)
- **ELV** 8.00 shares, entry 386.22, stop 349.64, now 376.65 (-0.21R)
- **ETN** 7.04 shares, entry 337.80, stop 298.13, now 351.36 (+0.25R)
- **FICO** 2.79 shares, entry 705.05, stop 630.08, now 695.31 (-0.07R)
- **FUN** 167.11 shares, entry 11.64, stop 9.56, now 12.01 (+0.16R)
- **HL** 155.83 shares, entry 12.49, stop 10.09, now 12.50 (+0.00R)
- **HOOD** 25.49 shares, entry 73.46, stop 58.61, now 73.83 (+0.03R)
- **IESC** 8.41 shares, entry 186.99, stop 158.87, now 204.33 (+0.38R)
- **IOSP** 44.82 shares, entry 79.10, stop 73.00, now 79.51 (+0.05R)
- **KTOS** 55.14 shares, entry 31.74, stop 25.48, now 31.09 (-0.09R)
- **LKFN** 81.64 shares, entry 62.29, stop 58.17, now 59.77 (-0.52R)
- **LKQ** 138.25 shares, entry 19.93, stop 18.32, now 19.41 (-0.18R)
- **NVT** 14.39 shares, entry 120.20, stop 95.86, now 118.61 (-0.06R)
- **PEP** 48.93 shares, entry 130.94, stop 137.02, now 141.28 (+1.26R)
- **PLD** 51.06 shares, entry 123.71, stop 120.77, now 128.10 (+0.60R)
- **SANM** 9.86 shares, entry 157.19, stop 127.10, now 165.77 (+0.22R)
- **STWD** 332.64 shares, entry 11.76, stop 10.57, now 11.03 (-0.61R)
- **SYY** 58.59 shares, entry 75.11, stop 77.68, now 80.69 (+0.83R)
- **TJX** 28.65 shares, entry 140.85, stop 133.61, now 136.33 (-0.36R)
- **WMB** 52.88 shares, entry 65.86, stop 63.84, now 70.44 (+0.67R)
- **WY** 220.16 shares, entry 21.03, stop 19.31, now 20.71 (-0.18R)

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

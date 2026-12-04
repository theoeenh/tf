# D – Insider + low short (early test)

Strategy: `1591c2bcb6` insider_low_short(buyers=1, max_rank=0.3) | stop_atr=3.0, rr=None, trail_atr=3.0, max_bars=60 | no trend filter | S&P 1500, daily
Started 2026-10-12 with $100,000. Data through 2026-12-03. **Equity $95,462** (-4.54%).

Early test of the finder's most active 13/14 candidate (`1591c2bcb6`, NOT graduated: it fails only the luck check): buy an S&P 1500 stock the day an insider buys it in the open market (first purchase in 90 days) while short sellers are not betting against it (20-day short share of off-exchange volume, FINRA, in the lowest 30% of the S&P 1500). Stop 3 ATR trailing, out after 60 sessions, 0.4% of equity at risk per trade. About 230 trades a year in the backtest (search avg +0.14R, validation +0.20R). User's go 2026-10-10; a finder graduate would take this account over.

## Open positions

- **ALG** 23.17 shares, entry 133.19, stop 129.51, now 143.91 (+0.67R)
- **BKR** 60.68 shares, entry 46.28, stop 44.43, now 49.41 (+0.48R)
- **BX** 31.23 shares, entry 120.02, stop 111.81, now 124.05 (+0.32R)
- **CNH** 230.10 shares, entry 11.47, stop 10.78, now 12.36 (+0.53R)
- **COHR** 5.59 shares, entry 229.86, stop 197.05, now 270.04 (+0.57R)
- **CTVA** 194.72 shares, entry 9.20, stop 7.80, now 8.29 (-0.45R)
- **DOCN** 14.94 shares, entry 78.98, stop 59.66, now 83.34 (+0.17R)
- **ELV** 8.03 shares, entry 384.51, stop 349.15, now 385.75 (+0.03R)
- **ETN** 7.04 shares, entry 337.80, stop 306.13, now 356.01 (+0.34R)
- **FICO** 2.79 shares, entry 705.05, stop 632.78, now 663.20 (-0.30R)
- **FUN** 167.11 shares, entry 11.64, stop 9.61, now 11.81 (+0.07R)
- **HL** 155.83 shares, entry 12.49, stop 10.58, now 12.89 (+0.16R)
- **HOOD** 25.49 shares, entry 73.46, stop 60.56, now 73.20 (-0.02R)
- **IESC** 8.41 shares, entry 186.99, stop 162.83, now 203.25 (+0.36R)
- **IOSP** 44.82 shares, entry 79.10, stop 74.07, now 80.28 (+0.13R)
- **KTOS** 55.14 shares, entry 31.74, stop 26.20, now 32.15 (+0.06R)
- **LKQ** 138.25 shares, entry 19.93, stop 18.38, now 19.22 (-0.25R)
- **NVT** 14.39 shares, entry 120.20, stop 97.64, now 118.15 (-0.07R)
- **PEP** 49.47 shares, entry 129.55, stop 135.88, now 138.03 (+1.05R)
- **PLD** 51.06 shares, entry 123.71, stop 121.02, now 127.94 (+0.58R)
- **SANM** 9.86 shares, entry 157.19, stop 129.48, now 165.65 (+0.22R)
- **STWD** 332.64 shares, entry 11.76, stop 10.61, now 11.10 (-0.55R)
- **SYY** 58.59 shares, entry 75.11, stop 77.89, now 82.16 (+1.05R)
- **TJX** 28.65 shares, entry 140.85, stop 134.14, now 137.53 (-0.26R)
- **WMB** 52.87 shares, entry 65.86, stop 67.07, now 73.83 (+1.16R)
- **WY** 222.66 shares, entry 20.82, stop 19.11, now 20.56 (-0.15R)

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

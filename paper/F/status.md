# F – Options

Updated 2026-12-04 20:26 UTC. **Equity $90,174** (-9.83% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 9 | $-3,048 | $-580 | 3 / 9 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 3 | 14 | $-7,369 | $-572 | 4 / 14 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 3 | 4 | $-1,016 | $-94 | 1 / 4 |

## Open positions

- **long_call** AAPL: AAPL Dec 18 2026 335 Call, delta +0.61 (opened 2026-10-20 16:56, cost $+1,805, most it can lose $1,807)
- **long_call** BKR: BKR Dec 18 2026 45 Call, delta +0.71 (opened 2026-11-10 16:24, cost $+2,520, most it can lose $2,556)
- **spy_put_spread** SPY: sell 707 / buy 676 puts, 2026-12-31, credit 3.91 on width 31 (opened 2026-11-17 14:54, cost $-391, most it can lose $2,709)
- **long_call** FUN: FUN Jan 15 2027 10 Call, delta +0.69 (opened 2026-11-23 16:53, cost $+2,590, most it can lose $2,618)
- **spy_put_spread** SPY: sell 679 / buy 649 puts, 2026-12-31, credit 3.96 on width 30 (opened 2026-11-24 15:23, cost $-424, most it can lose $2,604)
- **bull_put_spread** COHR: sell 175 / buy 165 puts, 2027-01-15, credit 2.06 on width 10 (opened 2026-11-24 17:23, cost $-690, most it can lose $2,382)
- **bull_put_spread** BX: sell 115 / buy 110 puts, 2027-01-15, credit 0.90 on width 5 (opened 2026-12-01 15:25, cost $-570, most it can lose $2,460)
- **spy_put_spread** SPY: sell 711 / buy 680 puts, 2027-01-08, credit 3.68 on width 31 (opened 2026-12-01 16:23, cost $-373, most it can lose $2,732)
- **bull_put_spread** ETN: sell 330 / buy 310 puts, 2027-01-15, credit 4.00 on width 20 (opened 2026-12-02 15:25, cost $-420, most it can lose $1,600)

## Alpaca vs book

Alpaca values the positions at $2,812; at the quotes' mid they are worth $3,790 (difference $-978).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| AAPL261218C00335000 | 1 | $1,305 | $1,332 | ok |
| BKR261218C00045000 | 6 | $2,160 | $2,493 | ok |
| BX270115P00110000 | 6 | $1,038 | $1,158 | ok |
| BX270115P00115000 | -6 | $-1,950 | $-1,896 | ok |
| COHR270115P00165000 | 3 | $750 | $888 | ok |
| COHR270115P00175000 | -3 | $-1,410 | $-1,240 | ok |
| ETN270115P00310000 | 1 | $740 | $756 | ok |
| ETN270115P00330000 | -1 | $-1,430 | $-1,411 | ok |
| FUN270115C00010000 | 14 | $2,870 | $2,911 | ok |
| SPY261231P00649000 | 1 | $211 | $213 | ok |
| SPY261231P00676000 | 1 | $371 | $383 | ok |
| SPY261231P00679000 | -1 | $-425 | $-412 | ok |
| SPY261231P00707000 | -1 | $-854 | $-835 | ok |
| SPY270108P00680000 | 1 | $513 | $530 | ok |
| SPY270108P00711000 | -1 | $-1,077 | $-1,081 | ok |

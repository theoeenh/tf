# F – Options

Updated 2026-12-03 15:54 UTC. **Equity $91,140** (-8.86% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 9 | $-3,048 | $-643 | 3 / 9 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 3 | 14 | $-7,369 | $-9 | 4 / 14 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 4 | 3 | $-1,031 | $+352 | 0 / 3 |

## Open positions

- **long_call** AAPL: AAPL Dec 18 2026 335 Call, delta +0.61 (opened 2026-10-20 16:56, cost $+1,805, most it can lose $1,807)
- **spy_put_spread** SPY: sell 720 / buy 690 puts, 2026-12-24, credit 3.62 on width 30 (opened 2026-11-10 15:24, cost $-369, most it can lose $2,638)
- **long_call** BKR: BKR Dec 18 2026 45 Call, delta +0.71 (opened 2026-11-10 16:24, cost $+2,520, most it can lose $2,556)
- **spy_put_spread** SPY: sell 707 / buy 676 puts, 2026-12-31, credit 3.91 on width 31 (opened 2026-11-17 14:54, cost $-391, most it can lose $2,709)
- **long_call** FUN: FUN Jan 15 2027 10 Call, delta +0.69 (opened 2026-11-23 16:53, cost $+2,590, most it can lose $2,618)
- **spy_put_spread** SPY: sell 679 / buy 649 puts, 2026-12-31, credit 3.96 on width 30 (opened 2026-11-24 15:23, cost $-424, most it can lose $2,604)
- **bull_put_spread** COHR: sell 175 / buy 165 puts, 2027-01-15, credit 2.06 on width 10 (opened 2026-11-24 17:23, cost $-690, most it can lose $2,382)
- **bull_put_spread** BX: sell 115 / buy 110 puts, 2027-01-15, credit 0.90 on width 5 (opened 2026-12-01 15:25, cost $-570, most it can lose $2,460)
- **spy_put_spread** SPY: sell 711 / buy 680 puts, 2027-01-08, credit 3.68 on width 31 (opened 2026-12-01 16:23, cost $-373, most it can lose $2,732)
- **bull_put_spread** ETN: sell 330 / buy 310 puts, 2027-01-15, credit 4.00 on width 20 (opened 2026-12-02 15:25, cost $-420, most it can lose $1,600)

## Alpaca vs book

Alpaca values the positions at $3,431; at the quotes' mid they are worth $4,415 (difference $-984).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| AAPL261218C00335000 | 1 | $1,320 | $1,354 | ok |
| BKR261218C00045000 | 6 | $2,280 | $2,598 | ok |
| BX270115P00110000 | 6 | $1,032 | $1,089 | ok |
| BX270115P00115000 | -6 | $-1,890 | $-1,770 | ok |
| COHR270115P00165000 | 3 | $435 | $558 | Alpaca's price far from the quotes |
| COHR270115P00175000 | -3 | $-840 | $-744 | ok |
| ETN270115P00310000 | 1 | $400 | $448 | ok |
| ETN270115P00330000 | -1 | $-840 | $-809 | ok |
| FUN270115C00010000 | 14 | $2,730 | $2,863 | ok |
| SPY261224P00690000 | 1 | $232 | $239 | ok |
| SPY261224P00720000 | -1 | $-637 | $-641 | ok |
| SPY261231P00649000 | 1 | $123 | $125 | ok |
| SPY261231P00676000 | 1 | $222 | $226 | ok |
| SPY261231P00679000 | -1 | $-243 | $-242 | ok |
| SPY261231P00707000 | -1 | $-517 | $-506 | ok |
| SPY270108P00680000 | 1 | $330 | $336 | ok |
| SPY270108P00711000 | -1 | $-706 | $-708 | ok |

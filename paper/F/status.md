# F – Options

Updated 2026-12-08 14:58 UTC. **Equity $88,420** (-11.58% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 10 | $-3,058 | $-1,358 | 3 / 10 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 3 | 14 | $-7,369 | $-1,844 | 4 / 14 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 3 | 4 | $-1,016 | $-102 | 1 / 4 |

## Open positions

- **long_call** BKR: BKR Dec 18 2026 45 Call, delta +0.71 (opened 2026-11-10 16:24, cost $+2,520, most it can lose $2,556)
- **spy_put_spread** SPY: sell 707 / buy 676 puts, 2026-12-31, credit 3.91 on width 31 (opened 2026-11-17 14:54, cost $-391, most it can lose $2,709)
- **long_call** FUN: FUN Jan 15 2027 10 Call, delta +0.69 (opened 2026-11-23 16:53, cost $+2,590, most it can lose $2,618)
- **spy_put_spread** SPY: sell 679 / buy 649 puts, 2026-12-31, credit 3.96 on width 30 (opened 2026-11-24 15:23, cost $-424, most it can lose $2,604)
- **bull_put_spread** COHR: sell 175 / buy 165 puts, 2027-01-15, credit 2.06 on width 10 (opened 2026-11-24 17:23, cost $-690, most it can lose $2,382)
- **bull_put_spread** BX: sell 115 / buy 110 puts, 2027-01-15, credit 0.90 on width 5 (opened 2026-12-01 15:25, cost $-570, most it can lose $2,460)
- **spy_put_spread** SPY: sell 711 / buy 680 puts, 2027-01-08, credit 3.68 on width 31 (opened 2026-12-01 16:23, cost $-373, most it can lose $2,732)
- **bull_put_spread** ETN: sell 330 / buy 310 puts, 2027-01-15, credit 4.00 on width 20 (opened 2026-12-02 15:25, cost $-420, most it can lose $1,600)
- **long_call** BX: BX Jan 15 2027 115 Call, delta +0.66 (opened 2026-12-08 14:58, cost $+1,850, most it can lose $1,860)

## Alpaca vs book

Alpaca values the positions at $914; at the quotes' mid they are worth $2,573 (difference $-1,659).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| BKR261218C00045000 | 6 | $1,680 | $1,983 | ok |
| BX270115C00115000 | 2 | $1,660 | $1,739 | ok |
| BX270115P00110000 | 6 | $1,188 | $1,314 | ok |
| BX270115P00115000 | -6 | $-2,340 | $-2,181 | ok |
| COHR270115P00165000 | 3 | $930 | $1,219 | Alpaca's price far from the quotes |
| COHR270115P00175000 | -3 | $-2,070 | $-1,768 | ok |
| ETN270115P00310000 | 1 | $1,030 | $1,150 | ok |
| ETN270115P00330000 | -1 | $-2,190 | $-2,116 | ok |
| FUN270115C00010000 | 14 | $2,310 | $2,492 | ok |
| SPY261231P00649000 | 1 | $178 | $176 | ok |
| SPY261231P00676000 | 1 | $342 | $351 | ok |
| SPY261231P00679000 | -1 | $-379 | $-380 | ok |
| SPY261231P00707000 | -1 | $-835 | $-841 | ok |
| SPY270108P00680000 | 1 | $503 | $511 | ok |
| SPY270108P00711000 | -1 | $-1,093 | $-1,076 | ok |

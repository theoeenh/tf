# F – Options

Updated 2026-12-08 15:28 UTC. **Equity $88,428** (-11.57% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 2 | 11 | $-3,898 | $-596 | 3 / 11 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 3 | 14 | $-7,369 | $-1,448 | 4 / 14 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 3 | 4 | $-1,016 | $-127 | 1 / 4 |

## Open positions

- **spy_put_spread** SPY: sell 707 / buy 676 puts, 2026-12-31, credit 3.91 on width 31 (opened 2026-11-17 14:54, cost $-391, most it can lose $2,709)
- **long_call** FUN: FUN Jan 15 2027 10 Call, delta +0.69 (opened 2026-11-23 16:53, cost $+2,590, most it can lose $2,618)
- **spy_put_spread** SPY: sell 679 / buy 649 puts, 2026-12-31, credit 3.96 on width 30 (opened 2026-11-24 15:23, cost $-424, most it can lose $2,604)
- **bull_put_spread** COHR: sell 175 / buy 165 puts, 2027-01-15, credit 2.06 on width 10 (opened 2026-11-24 17:23, cost $-690, most it can lose $2,382)
- **bull_put_spread** BX: sell 115 / buy 110 puts, 2027-01-15, credit 0.90 on width 5 (opened 2026-12-01 15:25, cost $-570, most it can lose $2,460)
- **spy_put_spread** SPY: sell 711 / buy 680 puts, 2027-01-08, credit 3.68 on width 31 (opened 2026-12-01 16:23, cost $-373, most it can lose $2,732)
- **bull_put_spread** ETN: sell 330 / buy 310 puts, 2027-01-15, credit 4.00 on width 20 (opened 2026-12-02 15:25, cost $-420, most it can lose $1,600)
- **long_call** BX: BX Jan 15 2027 115 Call, delta +0.66 (opened 2026-12-08 14:58, cost $+1,850, most it can lose $1,860)

## Alpaca vs book

Alpaca values the positions at $-549; at the quotes' mid they are worth $509 (difference $-1,058).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| BX270115C00115000 | 2 | $1,660 | $1,767 | ok |
| BX270115P00110000 | 6 | $1,188 | $1,281 | ok |
| BX270115P00115000 | -6 | $-2,220 | $-2,118 | ok |
| COHR270115P00165000 | 3 | $1,200 | $1,384 | ok |
| COHR270115P00175000 | -3 | $-2,100 | $-1,958 | ok |
| ETN270115P00310000 | 1 | $1,120 | $1,242 | ok |
| ETN270115P00330000 | -1 | $-2,320 | $-2,228 | ok |
| FUN270115C00010000 | 14 | $2,240 | $2,422 | ok |
| SPY261231P00649000 | 1 | $182 | $183 | ok |
| SPY261231P00676000 | 1 | $352 | $352 | ok |
| SPY261231P00679000 | -1 | $-389 | $-382 | ok |
| SPY261231P00707000 | -1 | $-858 | $-856 | ok |
| SPY270108P00680000 | 1 | $514 | $524 | ok |
| SPY270108P00711000 | -1 | $-1,118 | $-1,104 | ok |

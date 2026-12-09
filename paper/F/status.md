# F – Options

Updated 2026-12-09 20:53 UTC. **Equity $87,929** (-12.07% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 11 | $-3,898 | $-1,262 | 3 / 11 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 3 | 14 | $-7,369 | $-1,273 | 4 / 14 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 4 | 4 | $-1,016 | $-46 | 1 / 4 |

## Open positions

- **spy_put_spread** SPY: sell 707 / buy 676 puts, 2026-12-31, credit 3.91 on width 31 (opened 2026-11-17 14:54, cost $-391, most it can lose $2,709)
- **long_call** FUN: FUN Jan 15 2027 10 Call, delta +0.69 (opened 2026-11-23 16:53, cost $+2,590, most it can lose $2,618)
- **spy_put_spread** SPY: sell 679 / buy 649 puts, 2026-12-31, credit 3.96 on width 30 (opened 2026-11-24 15:23, cost $-424, most it can lose $2,604)
- **bull_put_spread** COHR: sell 175 / buy 165 puts, 2027-01-15, credit 2.06 on width 10 (opened 2026-11-24 17:23, cost $-690, most it can lose $2,382)
- **bull_put_spread** BX: sell 115 / buy 110 puts, 2027-01-15, credit 0.90 on width 5 (opened 2026-12-01 15:25, cost $-570, most it can lose $2,460)
- **spy_put_spread** SPY: sell 711 / buy 680 puts, 2027-01-08, credit 3.68 on width 31 (opened 2026-12-01 16:23, cost $-373, most it can lose $2,732)
- **bull_put_spread** ETN: sell 330 / buy 310 puts, 2027-01-15, credit 4.00 on width 20 (opened 2026-12-02 15:25, cost $-420, most it can lose $1,600)
- **long_call** BX: BX Jan 15 2027 115 Call, delta +0.66 (opened 2026-12-08 14:58, cost $+1,850, most it can lose $1,860)
- **long_call** BKR: BKR Jan 15 2027 45 Call, delta +0.71 (opened 2026-12-08 15:53, cost $+2,520, most it can lose $2,550)
- **spy_put_spread** SPY: sell 692 / buy 665 puts, 2027-01-08, credit 3.34 on width 27 (opened 2026-12-08 16:24, cost $-348, most it can lose $2,366)

## Alpaca vs book

Alpaca values the positions at $1,119; at the quotes' mid they are worth $2,893 (difference $-1,774).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| BKR270115C00045000 | 6 | $2,340 | $2,685 | ok |
| BX270115C00115000 | 2 | $1,540 | $1,569 | ok |
| BX270115P00110000 | 6 | $1,320 | $1,374 | ok |
| BX270115P00115000 | -6 | $-2,280 | $-2,205 | ok |
| COHR270115P00165000 | 3 | $600 | $1,125 | Alpaca's price far from the quotes |
| COHR270115P00175000 | -3 | $-1,860 | $-1,467 | Alpaca's price far from the quotes |
| ETN270115P00310000 | 1 | $840 | $880 | ok |
| ETN270115P00330000 | -1 | $-1,640 | $-1,578 | ok |
| FUN270115C00010000 | 14 | $1,820 | $2,023 | ok |
| SPY261231P00649000 | 1 | $140 | $142 | ok |
| SPY261231P00676000 | 1 | $282 | $288 | ok |
| SPY261231P00679000 | -1 | $-323 | $-317 | ok |
| SPY261231P00707000 | -1 | $-761 | $-762 | ok |
| SPY270108P00665000 | 1 | $302 | $304 | ok |
| SPY270108P00680000 | 1 | $437 | $446 | ok |
| SPY270108P00692000 | -1 | $-613 | $-594 | ok |
| SPY270108P00711000 | -1 | $-1,025 | $-1,018 | ok |

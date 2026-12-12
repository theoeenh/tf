# F – Options

Updated 2026-12-12 11:34 UTC. **Equity $84,330** (-15.67% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 11 | $-3,898 | $-3,172 | 3 / 11 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 3 | 14 | $-7,369 | $-2,403 | 4 / 14 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 2 | 6 | $-827 | $-818 | 2 / 6 |

## Open positions

- **long_call** FUN: FUN Jan 15 2027 10 Call, delta +0.69 (opened 2026-11-23 16:53, cost $+2,590, most it can lose $2,618)
- **bull_put_spread** COHR: sell 175 / buy 165 puts, 2027-01-15, credit 2.06 on width 10 (opened 2026-11-24 17:23, cost $-690, most it can lose $2,382)
- **bull_put_spread** BX: sell 115 / buy 110 puts, 2027-01-15, credit 0.90 on width 5 (opened 2026-12-01 15:25, cost $-570, most it can lose $2,460)
- **spy_put_spread** SPY: sell 711 / buy 680 puts, 2027-01-08, credit 3.68 on width 31 (opened 2026-12-01 16:23, cost $-373, most it can lose $2,732)
- **bull_put_spread** ETN: sell 330 / buy 310 puts, 2027-01-15, credit 4.00 on width 20 (opened 2026-12-02 15:25, cost $-420, most it can lose $1,600)
- **long_call** BX: BX Jan 15 2027 115 Call, delta +0.66 (opened 2026-12-08 14:58, cost $+1,850, most it can lose $1,860)
- **long_call** BKR: BKR Jan 15 2027 45 Call, delta +0.71 (opened 2026-12-08 15:53, cost $+2,520, most it can lose $2,550)
- **spy_put_spread** SPY: sell 692 / buy 665 puts, 2027-01-08, credit 3.34 on width 27 (opened 2026-12-08 16:24, cost $-348, most it can lose $2,366)

## Alpaca vs book

Alpaca values the positions at $-1,853; at the quotes' mid they are worth $-0 (difference $-1,853).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| BKR270115C00045000 | 6 | $1,620 | $1,827 | ok |
| BX270115C00115000 | 2 | $880 | $992 | ok |
| BX270115P00110000 | 6 | $1,782 | $2,199 | ok |
| BX270115P00115000 | -6 | $-3,840 | $-3,681 | ok |
| COHR270115P00165000 | 3 | $465 | $724 | Alpaca's price far from the quotes |
| COHR270115P00175000 | -3 | $-1,350 | $-1,113 | Alpaca's price far from the quotes |
| ETN270115P00310000 | 1 | $1,230 | $1,276 | ok |
| ETN270115P00330000 | -1 | $-2,370 | $-2,207 | ok |
| FUN270115C00010000 | 14 | $1,260 | $1,498 | ok |
| SPY270108P00665000 | 1 | $483 | $488 | ok |
| SPY270108P00680000 | 1 | $724 | $724 | ok |
| SPY270108P00692000 | -1 | $-1,021 | $-1,028 | ok |
| SPY270108P00711000 | -1 | $-1,716 | $-1,699 | ok |

# F – Options

Updated 2026-12-14 16:54 UTC. **Equity $83,908** (-16.09% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 12 | $-4,828 | $-3,484 | 3 / 12 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 3 | 15 | $-8,329 | $-522 | 4 / 15 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 2 | 6 | $-827 | $-982 | 2 / 6 |

## Open positions

- **long_call** FUN: FUN Jan 15 2027 10 Call, delta +0.69 (opened 2026-11-23 16:53, cost $+2,590, most it can lose $2,618)
- **bull_put_spread** COHR: sell 175 / buy 165 puts, 2027-01-15, credit 2.06 on width 10 (opened 2026-11-24 17:23, cost $-690, most it can lose $2,382)
- **spy_put_spread** SPY: sell 711 / buy 680 puts, 2027-01-08, credit 3.68 on width 31 (opened 2026-12-01 16:23, cost $-373, most it can lose $2,732)
- **bull_put_spread** ETN: sell 330 / buy 310 puts, 2027-01-15, credit 4.00 on width 20 (opened 2026-12-02 15:25, cost $-420, most it can lose $1,600)
- **long_call** BKR: BKR Jan 15 2027 45 Call, delta +0.71 (opened 2026-12-08 15:53, cost $+2,520, most it can lose $2,550)
- **spy_put_spread** SPY: sell 692 / buy 665 puts, 2027-01-08, credit 3.34 on width 27 (opened 2026-12-08 16:24, cost $-348, most it can lose $2,366)
- **long_call** DOCN: DOCN Jan 22 2027 71 Call, delta +0.73 (opened 2026-12-14 15:50, cost $+1,520, most it can lose $1,537)
- **bull_put_spread** BKR: sell 42 / buy 40 puts, 2027-01-15, credit 0.35 on width 2 (opened 2026-12-14 16:54, cost $-600, most it can lose $2,475)

## Alpaca vs book

Alpaca values the positions at $-881; at the quotes' mid they are worth $48 (difference $-929).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| BKR270115C00045000 | 6 | $1,050 | $1,107 | ok |
| BKR270115P00040000 | 15 | $600 | $667 | ok |
| BKR270115P00042000 | -15 | $-1,350 | $-1,312 | ok |
| COHR270115P00165000 | 3 | $360 | $478 | Alpaca's price far from the quotes |
| COHR270115P00175000 | -3 | $-930 | $-690 | Alpaca's price far from the quotes |
| DOCN270122C00071000 | 1 | $1,200 | $1,356 | ok |
| ETN270115P00310000 | 1 | $1,100 | $1,164 | ok |
| ETN270115P00330000 | -1 | $-2,120 | $-2,032 | ok |
| FUN270115C00010000 | 14 | $910 | $980 | ok |
| SPY270108P00665000 | 1 | $522 | $534 | ok |
| SPY270108P00680000 | 1 | $785 | $792 | ok |
| SPY270108P00692000 | -1 | $-1,116 | $-1,100 | ok |
| SPY270108P00711000 | -1 | $-1,892 | $-1,895 | ok |

# F – Options

Updated 2026-12-15 16:25 UTC. **Equity $82,533** (-17.47% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 2 | 13 | $-6,358 | $-2,545 | 3 / 13 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 3 | 15 | $-8,329 | $-720 | 4 / 15 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 2 | 6 | $-827 | $-1,464 | 2 / 6 |

## Open positions

- **long_call** FUN: FUN Jan 15 2027 10 Call, delta +0.69 (opened 2026-11-23 16:53, cost $+2,590, most it can lose $2,618)
- **bull_put_spread** COHR: sell 175 / buy 165 puts, 2027-01-15, credit 2.06 on width 10 (opened 2026-11-24 17:23, cost $-690, most it can lose $2,382)
- **spy_put_spread** SPY: sell 711 / buy 680 puts, 2027-01-08, credit 3.68 on width 31 (opened 2026-12-01 16:23, cost $-373, most it can lose $2,732)
- **bull_put_spread** ETN: sell 330 / buy 310 puts, 2027-01-15, credit 4.00 on width 20 (opened 2026-12-02 15:25, cost $-420, most it can lose $1,600)
- **spy_put_spread** SPY: sell 692 / buy 665 puts, 2027-01-08, credit 3.34 on width 27 (opened 2026-12-08 16:24, cost $-348, most it can lose $2,366)
- **long_call** DOCN: DOCN Jan 22 2027 71 Call, delta +0.73 (opened 2026-12-14 15:50, cost $+1,520, most it can lose $1,537)
- **bull_put_spread** BKR: sell 42 / buy 40 puts, 2027-01-15, credit 0.35 on width 2 (opened 2026-12-14 16:54, cost $-600, most it can lose $2,475)

## Alpaca vs book

Alpaca values the positions at $-1,722; at the quotes' mid they are worth $-848 (difference $-874).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| BKR270115P00040000 | 15 | $600 | $788 | Alpaca's price far from the quotes |
| COHR270115P00165000 | 3 | $465 | $562 | ok |
| COHR270115P00175000 | -3 | $-960 | $-825 | ok |
| DOCN270122C00071000 | 1 | $1,060 | $1,218 | ok |
| ETN270115P00310000 | 1 | $1,470 | $1,500 | ok |
| ETN270115P00330000 | -1 | $-2,720 | $-2,620 | ok |
| FUN270115C00010000 | 14 | $560 | $595 | ok |
| SPY270108P00665000 | 1 | $578 | $575 | ok |
| SPY270108P00680000 | 1 | $894 | $888 | ok |
| SPY270108P00692000 | -1 | $-1,292 | $-1,265 | ok |
| SPY270108P00711000 | -1 | $-2,377 | $-2,262 | ok |

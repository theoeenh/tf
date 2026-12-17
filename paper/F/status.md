# F – Options

Updated 2026-12-17 14:53 UTC. **Equity $82,096** (-17.90% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 14 | $-8,668 | $+155 | 3 / 14 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 3 | 17 | $-9,439 | $-472 | 4 / 17 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 3 | 6 | $-827 | $-410 | 2 / 6 |

## Open positions

- **bull_put_spread** COHR: sell 175 / buy 165 puts, 2027-01-15, credit 2.06 on width 10 (opened 2026-11-24 17:23, cost $-690, most it can lose $2,382)
- **spy_put_spread** SPY: sell 711 / buy 680 puts, 2027-01-08, credit 3.68 on width 31 (opened 2026-12-01 16:23, cost $-373, most it can lose $2,732)
- **spy_put_spread** SPY: sell 692 / buy 665 puts, 2027-01-08, credit 3.34 on width 27 (opened 2026-12-08 16:24, cost $-348, most it can lose $2,366)
- **long_call** DOCN: DOCN Jan 22 2027 71 Call, delta +0.73 (opened 2026-12-14 15:50, cost $+1,520, most it can lose $1,537)
- **long_call** IESC: IESC Jan 15 2027 180 Call, delta +0.50 (opened 2026-12-15 16:53, cost $+1,250, most it can lose $1,270)
- **bull_put_spread** PLD: sell 125 / buy 120 puts, 2027-01-15, credit 1.13 on width 5 (opened 2026-12-15 17:23, cost $-720, most it can lose $2,322)
- **spy_put_spread** SPY: sell 662 / buy 635 puts, 2027-01-15, credit 3.55 on width 27 (opened 2026-12-15 17:54, cost $-376, most it can lose $2,345)
- **long_call** PLD: PLD Jan 15 2027 125 Call, delta +0.55 (opened 2026-12-16 17:24, cost $+2,050, most it can lose $2,100)
- **bull_put_spread** DOCN: sell 70 / buy 65 puts, 2027-01-15, credit 0.95 on width 5 (opened 2026-12-16 19:53, cost $-550, most it can lose $2,025)

## Alpaca vs book

Alpaca values the positions at $1,068; at the quotes' mid they are worth $2,794 (difference $-1,726).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| COHR270115P00165000 | 3 | $180 | $303 | Alpaca's price far from the quotes |
| COHR270115P00175000 | -3 | $-540 | $-416 | Alpaca's price far from the quotes |
| DOCN270115P00065000 | 5 | $425 | $737 | Alpaca's price far from the quotes |
| DOCN270115P00070000 | -5 | $-1,350 | $-1,220 | ok |
| DOCN270122C00071000 | 1 | $1,610 | $1,708 | ok |
| IESC270115C00180000 | 1 | $1,170 | $1,650 | Alpaca's price far from the quotes |
| PLD270115C00125000 | 5 | $2,250 | $2,325 | ok |
| PLD270115P00120000 | 6 | $510 | $657 | Alpaca's price far from the quotes |
| PLD270115P00125000 | -6 | $-1,680 | $-1,464 | ok |
| SPY270108P00665000 | 1 | $273 | $270 | ok |
| SPY270108P00680000 | 1 | $455 | $453 | ok |
| SPY270108P00692000 | -1 | $-701 | $-690 | ok |
| SPY270108P00711000 | -1 | $-1,348 | $-1,348 | ok |
| SPY270115P00635000 | 1 | $183 | $187 | ok |
| SPY270115P00662000 | -1 | $-369 | $-358 | ok |

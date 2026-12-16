# F – Options

Updated 2026-12-16 20:53 UTC. **Equity $79,818** (-20.18% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 14 | $-8,668 | $-955 | 3 / 14 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 3 | 17 | $-9,439 | $-654 | 4 / 17 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 3 | 6 | $-827 | $-1,353 | 2 / 6 |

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

Alpaca values the positions at $-1,212; at the quotes' mid they are worth $348 (difference $-1,560).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| COHR270115P00165000 | 3 | $315 | $465 | Alpaca's price far from the quotes |
| COHR270115P00175000 | -3 | $-825 | $-712 | ok |
| DOCN270115P00065000 | 5 | $1,225 | $1,322 | ok |
| DOCN270115P00070000 | -5 | $-2,200 | $-2,100 | ok |
| DOCN270122C00071000 | 1 | $1,030 | $1,160 | ok |
| IESC270115C00180000 | 1 | $840 | $1,275 | Alpaca's price far from the quotes |
| PLD270115C00125000 | 5 | $1,950 | $2,125 | ok |
| PLD270115P00120000 | 6 | $720 | $801 | ok |
| PLD270115P00125000 | -6 | $-1,800 | $-1,653 | ok |
| SPY270108P00665000 | 1 | $482 | $480 | ok |
| SPY270108P00680000 | 1 | $783 | $802 | ok |
| SPY270108P00692000 | -1 | $-1,174 | $-1,148 | ok |
| SPY270108P00711000 | -1 | $-2,252 | $-2,182 | ok |
| SPY270115P00635000 | 1 | $292 | $298 | ok |
| SPY270115P00662000 | -1 | $-598 | $-585 | ok |

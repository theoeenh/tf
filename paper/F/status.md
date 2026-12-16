# F – Options

Updated 2026-12-16 18:24 UTC. **Equity $80,327** (-19.67% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 14 | $-8,668 | $-1,085 | 3 / 14 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 2 | 17 | $-9,439 | $-222 | 4 / 17 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 3 | 6 | $-827 | $-1,578 | 2 / 6 |

## Open positions

- **bull_put_spread** COHR: sell 175 / buy 165 puts, 2027-01-15, credit 2.06 on width 10 (opened 2026-11-24 17:23, cost $-690, most it can lose $2,382)
- **spy_put_spread** SPY: sell 711 / buy 680 puts, 2027-01-08, credit 3.68 on width 31 (opened 2026-12-01 16:23, cost $-373, most it can lose $2,732)
- **spy_put_spread** SPY: sell 692 / buy 665 puts, 2027-01-08, credit 3.34 on width 27 (opened 2026-12-08 16:24, cost $-348, most it can lose $2,366)
- **long_call** DOCN: DOCN Jan 22 2027 71 Call, delta +0.73 (opened 2026-12-14 15:50, cost $+1,520, most it can lose $1,537)
- **long_call** IESC: IESC Jan 15 2027 180 Call, delta +0.50 (opened 2026-12-15 16:53, cost $+1,250, most it can lose $1,270)
- **bull_put_spread** PLD: sell 125 / buy 120 puts, 2027-01-15, credit 1.13 on width 5 (opened 2026-12-15 17:23, cost $-720, most it can lose $2,322)
- **spy_put_spread** SPY: sell 662 / buy 635 puts, 2027-01-15, credit 3.55 on width 27 (opened 2026-12-15 17:54, cost $-376, most it can lose $2,345)
- **long_call** PLD: PLD Jan 15 2027 125 Call, delta +0.55 (opened 2026-12-16 17:24, cost $+2,050, most it can lose $2,100)

## Alpaca vs book

Alpaca values the positions at $-503; at the quotes' mid they are worth $314 (difference $-818).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| COHR270115P00165000 | 3 | $450 | $510 | ok |
| COHR270115P00175000 | -3 | $-930 | $-800 | ok |
| DOCN270122C00071000 | 1 | $990 | $1,070 | ok |
| IESC270115C00180000 | 1 | $920 | $1,152 | Alpaca's price far from the quotes |
| PLD270115C00125000 | 5 | $1,850 | $1,925 | ok |
| PLD270115P00120000 | 6 | $750 | $903 | ok |
| PLD270115P00125000 | -6 | $-1,860 | $-1,824 | ok |
| SPY270108P00665000 | 1 | $586 | $600 | ok |
| SPY270108P00680000 | 1 | $950 | $962 | ok |
| SPY270108P00692000 | -1 | $-1,397 | $-1,398 | ok |
| SPY270108P00711000 | -1 | $-2,450 | $-2,430 | ok |
| SPY270115P00635000 | 1 | $344 | $352 | ok |
| SPY270115P00662000 | -1 | $-706 | $-710 | ok |

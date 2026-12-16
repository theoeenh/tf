# F – Options

Updated 2026-12-16 16:25 UTC. **Equity $80,342** (-19.66% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 13 | $-6,358 | $-3,200 | 3 / 13 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 2 | 17 | $-9,439 | $-726 | 4 / 17 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 3 | 6 | $-827 | $-1,828 | 2 / 6 |

## Open positions

- **long_call** FUN: FUN Jan 15 2027 10 Call, delta +0.69 (opened 2026-11-23 16:53, cost $+2,590, most it can lose $2,618)
- **bull_put_spread** COHR: sell 175 / buy 165 puts, 2027-01-15, credit 2.06 on width 10 (opened 2026-11-24 17:23, cost $-690, most it can lose $2,382)
- **spy_put_spread** SPY: sell 711 / buy 680 puts, 2027-01-08, credit 3.68 on width 31 (opened 2026-12-01 16:23, cost $-373, most it can lose $2,732)
- **spy_put_spread** SPY: sell 692 / buy 665 puts, 2027-01-08, credit 3.34 on width 27 (opened 2026-12-08 16:24, cost $-348, most it can lose $2,366)
- **long_call** DOCN: DOCN Jan 22 2027 71 Call, delta +0.73 (opened 2026-12-14 15:50, cost $+1,520, most it can lose $1,537)
- **long_call** IESC: IESC Jan 15 2027 180 Call, delta +0.50 (opened 2026-12-15 16:53, cost $+1,250, most it can lose $1,270)
- **bull_put_spread** PLD: sell 125 / buy 120 puts, 2027-01-15, credit 1.13 on width 5 (opened 2026-12-15 17:23, cost $-720, most it can lose $2,322)
- **spy_put_spread** SPY: sell 662 / buy 635 puts, 2027-01-15, credit 3.55 on width 27 (opened 2026-12-15 17:54, cost $-376, most it can lose $2,345)

## Alpaca vs book

Alpaca values the positions at $-2,886; at the quotes' mid they are worth $-1,739 (difference $-1,147).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| COHR270115P00165000 | 3 | $345 | $501 | Alpaca's price far from the quotes |
| COHR270115P00175000 | -3 | $-1,020 | $-831 | Alpaca's price far from the quotes |
| DOCN270122C00071000 | 1 | $980 | $1,098 | ok |
| FUN270115C00010000 | 14 | $210 | $385 | Alpaca's price far from the quotes |
| IESC270115C00180000 | 1 | $920 | $1,125 | ok |
| PLD270115P00120000 | 6 | $900 | $993 | ok |
| PLD270115P00125000 | -6 | $-2,280 | $-2,190 | ok |
| SPY270108P00665000 | 1 | $714 | $710 | ok |
| SPY270108P00680000 | 1 | $1,126 | $1,125 | ok |
| SPY270108P00692000 | -1 | $-1,622 | $-1,605 | ok |
| SPY270108P00711000 | -1 | $-2,743 | $-2,642 | ok |
| SPY270115P00635000 | 1 | $420 | $418 | ok |
| SPY270115P00662000 | -1 | $-836 | $-825 | ok |

# F – Options

Updated 2026-12-15 17:54 UTC. **Equity $81,923** (-18.08% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 13 | $-6,358 | $-2,929 | 3 / 13 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 3 | 16 | $-8,479 | $-783 | 4 / 16 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 3 | 6 | $-827 | $-1,598 | 2 / 6 |

## Open positions

- **long_call** FUN: FUN Jan 15 2027 10 Call, delta +0.69 (opened 2026-11-23 16:53, cost $+2,590, most it can lose $2,618)
- **bull_put_spread** COHR: sell 175 / buy 165 puts, 2027-01-15, credit 2.06 on width 10 (opened 2026-11-24 17:23, cost $-690, most it can lose $2,382)
- **spy_put_spread** SPY: sell 711 / buy 680 puts, 2027-01-08, credit 3.68 on width 31 (opened 2026-12-01 16:23, cost $-373, most it can lose $2,732)
- **bull_put_spread** ETN: sell 330 / buy 310 puts, 2027-01-15, credit 4.00 on width 20 (opened 2026-12-02 15:25, cost $-420, most it can lose $1,600)
- **spy_put_spread** SPY: sell 692 / buy 665 puts, 2027-01-08, credit 3.34 on width 27 (opened 2026-12-08 16:24, cost $-348, most it can lose $2,366)
- **long_call** DOCN: DOCN Jan 22 2027 71 Call, delta +0.73 (opened 2026-12-14 15:50, cost $+1,520, most it can lose $1,537)
- **long_call** IESC: IESC Jan 15 2027 180 Call, delta +0.50 (opened 2026-12-15 16:53, cost $+1,250, most it can lose $1,270)
- **bull_put_spread** PLD: sell 125 / buy 120 puts, 2027-01-15, credit 1.13 on width 5 (opened 2026-12-15 17:23, cost $-720, most it can lose $2,322)
- **spy_put_spread** SPY: sell 662 / buy 635 puts, 2027-01-15, credit 3.55 on width 27 (opened 2026-12-15 17:54, cost $-376, most it can lose $2,345)

## Alpaca vs book

Alpaca values the positions at $-2,821; at the quotes' mid they are worth $-2,084 (difference $-737).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| COHR270115P00165000 | 3 | $525 | $615 | ok |
| COHR270115P00175000 | -3 | $-1,050 | $-909 | ok |
| DOCN270122C00071000 | 1 | $1,010 | $1,070 | ok |
| ETN270115P00310000 | 1 | $1,590 | $1,620 | ok |
| ETN270115P00330000 | -1 | $-2,850 | $-2,652 | ok |
| FUN270115C00010000 | 14 | $420 | $406 | ok |
| IESC270115C00180000 | 1 | $1,110 | $1,152 | ok |
| PLD270115P00120000 | 6 | $630 | $687 | ok |
| PLD270115P00125000 | -6 | $-1,500 | $-1,428 | ok |
| SPY270108P00665000 | 1 | $704 | $712 | ok |
| SPY270108P00680000 | 1 | $1,075 | $1,070 | ok |
| SPY270108P00692000 | -1 | $-1,529 | $-1,505 | ok |
| SPY270108P00711000 | -1 | $-2,567 | $-2,560 | ok |
| SPY270115P00635000 | 1 | $430 | $438 | ok |
| SPY270115P00662000 | -1 | $-819 | $-800 | ok |

# F – Options

Updated 2026-12-23 15:24 UTC. **Equity $82,329** (-17.67% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 14 | $-8,668 | $+205 | 3 / 14 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 3 | 18 | $-8,989 | $-1,330 | 5 / 18 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 2 | 8 | $-896 | $+350 | 3 / 8 |

## Open positions

- **long_call** DOCN: DOCN Jan 22 2027 71 Call, delta +0.73 (opened 2026-12-14 15:50, cost $+1,520, most it can lose $1,537)
- **long_call** IESC: IESC Jan 15 2027 180 Call, delta +0.50 (opened 2026-12-15 16:53, cost $+1,250, most it can lose $1,270)
- **bull_put_spread** PLD: sell 125 / buy 120 puts, 2027-01-15, credit 1.13 on width 5 (opened 2026-12-15 17:23, cost $-720, most it can lose $2,322)
- **spy_put_spread** SPY: sell 662 / buy 635 puts, 2027-01-15, credit 3.55 on width 27 (opened 2026-12-15 17:54, cost $-376, most it can lose $2,345)
- **long_call** PLD: PLD Jan 15 2027 125 Call, delta +0.55 (opened 2026-12-16 17:24, cost $+2,050, most it can lose $2,100)
- **bull_put_spread** DOCN: sell 70 / buy 65 puts, 2027-01-15, credit 0.95 on width 5 (opened 2026-12-16 19:53, cost $-550, most it can lose $2,025)
- **bull_put_spread** COHR: sell 255 / buy 240 puts, 2027-01-22, credit 3.05 on width 15 (opened 2026-12-17 16:54, cost $-680, most it can lose $2,390)
- **spy_put_spread** SPY: sell 706 / buy 679 puts, 2027-01-22, credit 2.91 on width 27 (opened 2026-12-22 16:17, cost $-296, most it can lose $2,409)

## Alpaca vs book

Alpaca values the positions at $1,356; at the quotes' mid they are worth $3,381 (difference $-2,025).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| COHR270122P00240000 | 2 | $2,660 | $3,130 | ok |
| COHR270122P00255000 | -2 | $-4,740 | $-4,295 | ok |
| DOCN270115P00065000 | 5 | $200 | $422 | Alpaca's price far from the quotes |
| DOCN270115P00070000 | -5 | $-1,075 | $-825 | Alpaca's price far from the quotes |
| DOCN270122C00071000 | 1 | $1,200 | $1,348 | ok |
| IESC270115C00180000 | 1 | $670 | $888 | Alpaca's price far from the quotes |
| PLD270115C00125000 | 5 | $3,200 | $3,375 | ok |
| PLD270115P00120000 | 6 | $120 | $180 | ok |
| PLD270115P00125000 | -6 | $-570 | $-525 | ok |
| SPY270115P00635000 | 1 | $60 | $55 | ok |
| SPY270115P00662000 | -1 | $-103 | $-106 | ok |
| SPY270122P00679000 | 1 | $220 | $228 | ok |
| SPY270122P00706000 | -1 | $-486 | $-493 | ok |

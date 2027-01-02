# F – Options

Updated 2027-01-02 15:29 UTC. **Equity $79,373** (-20.63% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 15 | $-9,508 | $-1,555 | 3 / 15 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 2 | 19 | $-8,539 | $-1,845 | 6 / 19 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 2 | 9 | $-547 | $-281 | 4 / 9 |

## Open positions

- **long_call** DOCN: DOCN Jan 22 2027 71 Call, delta +0.73 (opened 2026-12-14 15:50, cost $+1,520, most it can lose $1,537)
- **long_call** PLD: PLD Jan 15 2027 125 Call, delta +0.55 (opened 2026-12-16 17:24, cost $+2,050, most it can lose $2,100)
- **bull_put_spread** DOCN: sell 70 / buy 65 puts, 2027-01-15, credit 0.95 on width 5 (opened 2026-12-16 19:53, cost $-550, most it can lose $2,025)
- **bull_put_spread** COHR: sell 255 / buy 240 puts, 2027-01-22, credit 3.05 on width 15 (opened 2026-12-17 16:54, cost $-680, most it can lose $2,390)
- **spy_put_spread** SPY: sell 706 / buy 679 puts, 2027-01-22, credit 2.91 on width 27 (opened 2026-12-22 16:17, cost $-296, most it can lose $2,409)
- **long_call** HOOD: HOOD Feb 05 2027 71 Call, delta +0.61 (opened 2026-12-29 15:24, cost $+2,145, most it can lose $2,160)
- **spy_put_spread** SPY: sell 716 / buy 689 puts, 2027-02-05, credit 2.86 on width 27 (opened 2026-12-29 15:24, cost $-296, most it can lose $2,414)

## Alpaca vs book

Alpaca values the positions at $137; at the quotes' mid they are worth $1,458 (difference $-1,321).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| COHR270122P00240000 | 2 | $3,220 | $3,555 | ok |
| COHR270122P00255000 | -2 | $-5,540 | $-5,265 | ok |
| DOCN270115P00065000 | 5 | $275 | $440 | Alpaca's price far from the quotes |
| DOCN270115P00070000 | -5 | $-1,125 | $-883 | Alpaca's price far from the quotes |
| DOCN270122C00071000 | 1 | $830 | $915 | ok |
| HOOD270205C00071000 | 3 | $1,380 | $1,477 | ok |
| PLD270115C00125000 | 5 | $1,950 | $2,075 | ok |
| SPY270122P00679000 | 1 | $160 | $158 | ok |
| SPY270122P00706000 | -1 | $-464 | $-470 | ok |
| SPY270205P00689000 | 1 | $459 | $468 | ok |
| SPY270205P00716000 | -1 | $-1,008 | $-1,012 | ok |

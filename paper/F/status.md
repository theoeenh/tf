# F – Options

Updated 2026-12-31 14:28 UTC. **Equity $80,483** (-19.52% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 15 | $-9,508 | $-870 | 3 / 15 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 3 | 18 | $-8,989 | $-1,074 | 5 / 18 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 2 | 9 | $-547 | $-124 | 4 / 9 |

## Open positions

- **long_call** DOCN: DOCN Jan 22 2027 71 Call, delta +0.73 (opened 2026-12-14 15:50, cost $+1,520, most it can lose $1,537)
- **bull_put_spread** PLD: sell 125 / buy 120 puts, 2027-01-15, credit 1.13 on width 5 (opened 2026-12-15 17:23, cost $-720, most it can lose $2,322)
- **long_call** PLD: PLD Jan 15 2027 125 Call, delta +0.55 (opened 2026-12-16 17:24, cost $+2,050, most it can lose $2,100)
- **bull_put_spread** DOCN: sell 70 / buy 65 puts, 2027-01-15, credit 0.95 on width 5 (opened 2026-12-16 19:53, cost $-550, most it can lose $2,025)
- **bull_put_spread** COHR: sell 255 / buy 240 puts, 2027-01-22, credit 3.05 on width 15 (opened 2026-12-17 16:54, cost $-680, most it can lose $2,390)
- **spy_put_spread** SPY: sell 706 / buy 679 puts, 2027-01-22, credit 2.91 on width 27 (opened 2026-12-22 16:17, cost $-296, most it can lose $2,409)
- **long_call** HOOD: HOOD Feb 05 2027 71 Call, delta +0.61 (opened 2026-12-29 15:24, cost $+2,145, most it can lose $2,160)
- **spy_put_spread** SPY: sell 716 / buy 689 puts, 2027-02-05, credit 2.86 on width 27 (opened 2026-12-29 15:24, cost $-296, most it can lose $2,414)

## Alpaca vs book

Alpaca values the positions at $1,426; at the quotes' mid they are worth $3,440 (difference $-2,014).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| COHR270122P00240000 | 2 | $2,920 | $3,115 | ok |
| COHR270122P00255000 | -2 | $-5,040 | $-4,705 | ok |
| DOCN270115P00065000 | 5 | $175 | $277 | Alpaca's price far from the quotes |
| DOCN270115P00070000 | -5 | $-775 | $-665 | ok |
| DOCN270122C00071000 | 1 | $1,000 | $1,118 | ok |
| HOOD270205C00071000 | 3 | $1,155 | $1,755 | Alpaca's price far from the quotes |
| PLD270115C00125000 | 5 | $2,650 | $3,088 | ok |
| PLD270115P00120000 | 6 | $60 | $141 | ok |
| SPY270122P00679000 | 1 | $143 | $154 | ok |
| SPY270122P00706000 | -1 | $-396 | $-380 | ok |
| SPY270205P00689000 | 1 | $405 | $418 | ok |
| SPY270205P00716000 | -1 | $-871 | $-875 | ok |

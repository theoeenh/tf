# F – Options

Updated 2026-11-30 20:53 UTC. **Equity $91,443** (-8.56% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 9 | $-3,048 | $-127 | 3 / 9 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 2 | 13 | $-7,699 | $+195 | 3 / 13 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 3 | 3 | $-1,031 | $+93 | 0 / 3 |

## Open positions

- **long_call** AAPL: AAPL Dec 18 2026 335 Call, delta +0.61 (opened 2026-10-20 16:56, cost $+1,805, most it can lose $1,807)
- **spy_put_spread** SPY: sell 720 / buy 690 puts, 2026-12-24, credit 3.62 on width 30 (opened 2026-11-10 15:24, cost $-369, most it can lose $2,638)
- **long_call** BKR: BKR Dec 18 2026 45 Call, delta +0.71 (opened 2026-11-10 16:24, cost $+2,520, most it can lose $2,556)
- **spy_put_spread** SPY: sell 707 / buy 676 puts, 2026-12-31, credit 3.91 on width 31 (opened 2026-11-17 14:54, cost $-391, most it can lose $2,709)
- **bull_put_spread** ETN: sell 290 / buy 260 puts, 2027-01-15, credit 5.92 on width 30 (opened 2026-11-20 16:24, cost $-610, most it can lose $2,408)
- **long_call** FUN: FUN Jan 15 2027 10 Call, delta +0.69 (opened 2026-11-23 16:53, cost $+2,590, most it can lose $2,618)
- **spy_put_spread** SPY: sell 679 / buy 649 puts, 2026-12-31, credit 3.96 on width 30 (opened 2026-11-24 15:23, cost $-424, most it can lose $2,604)
- **bull_put_spread** COHR: sell 175 / buy 165 puts, 2027-01-15, credit 2.06 on width 10 (opened 2026-11-24 17:23, cost $-690, most it can lose $2,382)

## Alpaca vs book

Alpaca values the positions at $4,529; at the quotes' mid they are worth $5,407 (difference $-878).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| AAPL261218C00335000 | 1 | $2,260 | $2,314 | ok |
| BKR261218C00045000 | 6 | $1,770 | $1,986 | ok |
| COHR270115P00165000 | 3 | $1,140 | $1,246 | ok |
| COHR270115P00175000 | -3 | $-1,800 | $-1,695 | ok |
| ETN270115P00260000 | 1 | $185 | $250 | ok |
| ETN270115P00290000 | -1 | $-670 | $-597 | ok |
| FUN270115C00010000 | 14 | $2,730 | $2,933 | ok |
| SPY261224P00690000 | 1 | $344 | $354 | ok |
| SPY261224P00720000 | -1 | $-857 | $-838 | ok |
| SPY261231P00649000 | 1 | $175 | $178 | ok |
| SPY261231P00676000 | 1 | $317 | $321 | ok |
| SPY261231P00679000 | -1 | $-355 | $-350 | ok |
| SPY261231P00707000 | -1 | $-710 | $-696 | ok |

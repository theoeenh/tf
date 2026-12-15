# F – Options

Updated 2026-12-15 15:27 UTC. **Equity $82,228** (-17.77% since start). From 20 Oct: one SPY put spread a week (selling insurance on the S&P 500), plus calls and put spreads on account D's insider signals. Bearish playbooks paused (no tested bearish signal); positions opened before keep their own exit rules.

Active playbooks: spy_put_spread, long_call, bull_put_spread; stock signals from account D.

| playbook | open | closed | realised P&L | open P&L | wins / closed |
|---|---|---|---|---|---|
| long_call | 3 | 12 | $-4,828 | $-4,037 | 3 / 12 |
| long_put | 0 | 6 | $-1,046 | $+0 | 2 / 6 |
| bull_put_spread | 3 | 15 | $-8,329 | $-926 | 4 / 15 |
| bear_call_spread | 0 | 6 | $-317 | $+0 | 4 / 6 |
| spy_put_spread | 2 | 6 | $-827 | $-1,349 | 2 / 6 |

## Open positions

- **long_call** FUN: FUN Jan 15 2027 10 Call, delta +0.69 (opened 2026-11-23 16:53, cost $+2,590, most it can lose $2,618)
- **bull_put_spread** COHR: sell 175 / buy 165 puts, 2027-01-15, credit 2.06 on width 10 (opened 2026-11-24 17:23, cost $-690, most it can lose $2,382)
- **spy_put_spread** SPY: sell 711 / buy 680 puts, 2027-01-08, credit 3.68 on width 31 (opened 2026-12-01 16:23, cost $-373, most it can lose $2,732)
- **bull_put_spread** ETN: sell 330 / buy 310 puts, 2027-01-15, credit 4.00 on width 20 (opened 2026-12-02 15:25, cost $-420, most it can lose $1,600)
- **long_call** BKR: BKR Jan 15 2027 45 Call, delta +0.71 (opened 2026-12-08 15:53, cost $+2,520, most it can lose $2,550)
- **spy_put_spread** SPY: sell 692 / buy 665 puts, 2027-01-08, credit 3.34 on width 27 (opened 2026-12-08 16:24, cost $-348, most it can lose $2,366)
- **long_call** DOCN: DOCN Jan 22 2027 71 Call, delta +0.73 (opened 2026-12-14 15:50, cost $+1,520, most it can lose $1,537)
- **bull_put_spread** BKR: sell 42 / buy 40 puts, 2027-01-15, credit 0.35 on width 2 (opened 2026-12-14 16:54, cost $-600, most it can lose $2,475)

## Alpaca vs book

Alpaca values the positions at $-2,277; at the quotes' mid they are worth $-1,053 (difference $-1,224).

| leg | Alpaca qty | Alpaca value | value at mid | check |
|---|---|---|---|---|
| BKR270115C00045000 | 6 | $990 | $1,080 | ok |
| BKR270115P00040000 | 15 | $600 | $788 | Alpaca's price far from the quotes |
| BKR270115P00042000 | -15 | $-1,425 | $-1,305 | ok |
| COHR270115P00165000 | 3 | $345 | $556 | Alpaca's price far from the quotes |
| COHR270115P00175000 | -3 | $-930 | $-802 | ok |
| DOCN270122C00071000 | 1 | $1,060 | $1,185 | ok |
| ETN270115P00310000 | 1 | $1,540 | $1,540 | ok |
| ETN270115P00330000 | -1 | $-2,860 | $-2,740 | ok |
| FUN270115C00010000 | 14 | $490 | $588 | ok |
| SPY270108P00665000 | 1 | $640 | $658 | ok |
| SPY270108P00680000 | 1 | $976 | $998 | ok |
| SPY270108P00692000 | -1 | $-1,381 | $-1,360 | ok |
| SPY270108P00711000 | -1 | $-2,322 | $-2,238 | ok |

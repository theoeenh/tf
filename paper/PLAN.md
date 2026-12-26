# The test plan: 12 October to 6 December 2026 (8 weeks)

Agreed with the user on 2026-10-11, after the first live week.

**The freeze ended on 6 December 2026** (review: paper/research/2026-12-06-review.md). A, C and E keep their
rules until the verdict in early January 2027; what changed on 7 December is in the first entry of "Changes
agreed during the freeze" below.

## Freeze

The live accounts A, B, C, D, E and F keep their rules for 8 weeks (changes the user agreed since: below). Allowed: bug fixes (a test first, and a
check that the accounts' decisions do not change unless the bug was in them). Not allowed: new features, new
filters, new data in the live accounts. The learner keeps learning from every closed trade, as designed (that is
part of the rules, not a change).

The finder keeps searching every night (new idea families each evening). It only changes an account through
the path below.

## A strategy that passes all 14 checks

1. Phone alert at once ("a strategy passed all 14 checks").
2. Its idea's one vault test runs in the same nightly job (data from July 2025 never used for any choice); a
   second alert gives the result. **One test per idea, not per version (from 14 November 2026):** every
   version of a family is one idea, and so is a strategy of another family whose weekly returns move with a
   tested one's (correlation 0.5 or more). The best version on the search data takes the test; pass or
   fail, no other version of that idea gets another look at the vault.
3. If it passes: 6 weeks of forward paper trading on new data only (paper/forward/).
4. Then the user decides whether it takes over account D (today: an early test of a 13/14 candidate).

## Success criteria, set before the results

After 3 months (early January 2027), an account counts as a success only if all of these hold:

- it beats **SPY buy & hold** over the same period on risk-adjusted return (Sharpe), and it beats its random-entry
  twin;
- at least ~100 closed trades (fewer is not enough to tell skill from luck);
- its worst drawdown stays within its backtest's range.

If A, B and C do not meet them: the hourly system is retired and the work goes to the insider strategies (D, E)
and the finder. F is a test of option mechanics, not of an edge: judged on execution (fills, spreads, assignment
handling), not on profit.

F also records the option market once a day from 12 October (data/options/), read-only, as future learner data.
After the freeze (from 7 December), F gets a fifth playbook that aims for profit: systematic SPY put spreads
(paper/research/2026-10-11-account-F-put-selling.md), judged against SPY from then on.

## Real money

Only after a strategy has passed all 14 checks, its vault test and 6 weeks of forward trading, and its live
account meets the criteria above. Then small, with the repository made private first.

## Changes agreed during the freeze

- **2026-12-26, bug fix (finder only, no account):** the nightly finder was stopped by its 340-minute job limit
  in round 3 (cancelled at 16:11 UTC). The two new families of 25 Dec took about 2.7 minutes a try and both
  kept improving, so each round had the full 48 tries. The 138 tries it made were saved, but the vault step
  was skipped (no strategy needed it: none passed all 14 checks) and a cancelled job sends no phone alert.
  The loop now starts no new try or round after 280 minutes; what is left goes on the next night, and the
  vault step and the report keep their time. The workflow file is unchanged; no account uses the finder (test).
- **2026-12-22, account F (user's go 2026-12-22, "Yes remove this for f"):** F no longer retries a spread the
  same day after it had to undo the opening. To open a spread F buys the long leg first, then sells the short
  leg with a 20-second limit order; when that does not fill it sells the long leg back (at the bid, then at
  market) and, until now, tried the same spread again at every run. On 16 Dec it undid DOCN's opening four
  times (-$1,020 for a spread whose most it could earn was $475) and WDC's once (-$75); 28 undone openings
  had cost $1,885 since October. Now an undone opening is remembered in paper/F/book.json ("undone") and that
  playbook and stock wait for the next day. A try whose first leg does not fill costs nothing and is tried
  again as before. Nothing else in F changes (test).
- **2026-12-16, bug fix (finder only, no account):** 31 versions were in the finder's registry twice. Two
  campaigns had reached the same version in one round, and the run checked the registry only before the
  round, so it scored that version twice. They counted twice in the luck check (10,361 tries instead of
  10,330) and showed twice in the report. A version is now scored once per run, and the registry reads each
  version once (the first row). The luck bar stays at 3.38; no account uses the registry (test).
- **2026-12-11, bug fix (sync bought back a stopped-out part):** BX's plan stop was 112.2268, sent to Alpaca
  as 112.23 (cents). Its fractional-share stop filled at the open; the 14:50 run bought those 0.82 shares
  back, because the check "has the stop been reached since the last bar?" compared the fill at 112.23 with
  the unrounded 112.2268. It now compares with the stop and target as the orders carry them (rounded the same
  way). Cost today: about $0.51. The paper accounts' decisions do not use this check (tests; dry sync of A
  unchanged).
- **2026-12-10, bug fix (A, C, D, E blocked from new entries):** since 7 Dec SEC has posted only the
  company-sorted daily index (company.<day>.idx), not the form-sorted one the download read (form.<day>.idx):
  the same filings in another order. With no filing read after 4 Dec, the 9:05 run of 10 Dec blocked new
  entries in A, C, D and E (gap over 5 days). The download now reads company.<day>.idx when form.<day>.idx is
  missing (the form type sits in a column there; Form 4 lines only), and a company file it cannot parse leaves
  the day unread instead of counting it as read with no filings. Days with a form file read exactly as before
  (test). When 7-9 Dec arrive, the paper replay adds the buys those filings signal (entered at the 8-10 Dec
  opens) and the sync buys them at the next run's prices: the designed catch-up after late data, measured in
  the fill gap.
- **2026-12-09, logging only (insider download):** SEC's lists of Monday 7 and Tuesday 8 Dec filings had not
  arrived after 30 hours (normally by 05:00 UTC the next day), and the download skipped a missing day without a
  word. It now logs what SEC's quarter listing holds (its last daily form lists) and why each recent day was
  skipped, so the next run shows whether SEC is late or something changed. Nothing it reads or saves changes.
  10 Dec: the listing grew (224 to 226 files) with still no form list after 4 Dec, so the log line also
  names the other files dated after the last form list (master / company indexes). Logging only.
- **2026-12-07, for the timing test (user's go of 6 Dec):** D's fill prices were not in its job log and only
  D's own job can read D's account, so each trading run now lists its account's fills of the last days
  (`python -m algo.alpaca fills`, a read-only step after the check). No order or plan changes.
- **2026-12-06, bug fix (accounts A, C, D could not run):** the nightly update of today's index lists read a
  footnote marker as part of a new S&P 400 ticker ("TXCP[35]"). From 12:50 UTC Alpaca refused every daily-bars
  request that held it, so the runs of A, C and D stopped before trading (4 runs each, 12 phone alerts; their
  stops stayed at Alpaca; no session, nothing missed). Fixed, tests first: the list keeps only real tickers
  (wide._members_table), the two member files corrected, and a symbol Alpaca does not know is now left out of
  the bars with a warning instead of stopping the whole download (wide._bars). Regression check: the replays
  of A, C and D give the same plans as their last runs before the fault.
- **2026-12-06, the end of the freeze (user's go: "Write the review. I agree on all changes. Make also a full
  check up of the code ... For the vault test ... it's the good time to run it on the three strategy even if
  they didn't pass the 14 test"):** the review is paper/research/2026-12-06-review.md.
  - **A, C and E keep their rules until the verdict in early January 2027** (the success criteria below; 8
    weeks gave A 21 closed trades, C and E none, far from the ~100 needed).
  - **D becomes a timing test from Monday 7 December:** the same rule as A, its buys at the open (config
    "buy_after_open_min": 0), A's 15 minutes after it. Same stocks and days, so the two timings are compared
    trade by trade. No other finder strategy was worth D's slot (the review, section 3). Every other account
    keeps buying 15 minutes after the open.
  - **The finder adds new strategy families again** (the evening routine), as its search had run dry; versions
    that can never run are recorded (paper/finder/unrunnable.csv) and no longer offered.
  - **F is judged on profit against SPY from 7 December** (its SPY put-spread playbook runs since 20 October).
  - **Vault test of the three rules the accounts trade** (paper/finder/vault_go.json: `1591c2bcb6` A/D,
    `3ce4f83a88` C, `5aca4825d9` E), although none passed all 14 checks: their one test each, in the nightly
    finder job (started by hand on 6 December); no forward paper trading (they already trade). Their families
    are then closed to the vault. **Results (6 Dec): A/D's rule PASS (+5.4% in 17 months, +0.05R a trade), E's
    PASS (+9.4%, +0.67R), C's FAIL (-1.0%, -0.03R)**; SPY +17.8% over the same months. C's rule is up for
    replacement at the January verdict (or earlier with the user's go).
  - From now on: bug fixes still need a test first and a check that the accounts' decisions do not change unless
    that is the fix; any other change to a live account needs the user's go.

- **2026-11-14 (user's go on five open points: "1. Yes / 2. Agree / 3. Change the rule per idea / 4. Fix it /
  5. fix it and make it useful for some account. Review the whole code and trading strategy, if things can
  be improved or modified do so, no need of my permission"):**
  - **The accounts run to 6 December as planned** (point 1). No account's rule changes.
  - **New strategy families stay paused** (point 2): no more variants of the same insider ideas.
  - **Bug fix in the trading accounts' runner (point 4): the members of each day.** The runner loaded
    today's index members only. A held stock that left the index (often because it was bought out) would
    have vanished from the replay, with no exit booked and the account's past rewritten, and a stock that
    joined was replayed from the account's start, with trades the account never made. It had not happened
    yet: KVUE, MSGS and ROKU left in November and no account held them.
    - From 13 November's list on, a stock that leaves keeps its bars, gets no new entry, and its open
      trade runs to its own exit. A stock that joins is traded from that day.
    - A stock that stops trading (no bar for 5 sessions) is closed at its last price.
    - A position of the last plan that the new replay neither holds nor has closed is reported on the
      phone and in the account's status, never dropped silently.
    - Before 13 November every account keeps the list it traded, so nothing in its past changes.
      **Regression check on real data (14 November): A, C, D and E give the same plan, trades, equity and
      status under the old and the new code.** Tests first; they fail on the old code.
    - Also fixed in the membership table: a stock's sector is that of its open spell (JKHY, LDOS and LYV
      carried the sector they had before a reclassification), and a reclassified member gets its new
      sector at the nightly update.
  - **One vault test per idea (point 3).** The rule was one test per strategy, and the registry holds dozens
    of versions of each idea: an idea with twenty passing versions would have looked at the sealed data
    twenty times. Now one test per idea (section "A strategy that passes all 14 checks"). On the 432
    strategies at 13 checks or more, versions of one family correlate 0.70 at the median and strategies
    of different families 0.20; at 0.5 they are about 25 ideas. No vault test has ever run, so nothing in
    the past changes. **The hold on vault tests is lifted** (paper/finder/hold.json removed): the automatic
    path runs again, under the new rule. Today no strategy clears the luck check, so no test is due.
  - **News (point 5).** Evidence, the fix and the test: paper/research/2026-11-14-news.md.
    - The daily news tone (GDELT) had been frozen since 30 September by a bug: fixed. No live account read
      it after 9 November.
    - On the data in hand (18,000 to 20,000 asset-days) news did not predict the next day, so **no account
      gets a news rule today**.
    - **Three news families enter the finder**, written down before any result, 24 tries: the one exception
      to the pause on new families, because they are a new source of information, not another version of
      the insider ideas. They are scored once the news of every S&P 1500 stock since 2015 is downloaded
      (workflow news-backfill). A family that reaches 13 of 14 is a candidate for an account at the
      6 December review; a clearly negative result on bad-news days is the bearish signal F waits for.
    - **Result (15 November): none of the three works.** Best 9 of 14; all 24 versions have a negative
      t-statistic once the market is taken out. Big drops are followed by a small bounce that stops and
      costs more than eat; good-news jumps are followed by a lag, not a drift; no bearish signal for F.
      News stays out of every account.
  - **Alerts.** The Alpaca check alerts a new problem at once, a lasting one every 6 hours, and once when it
    is over (12-13 November: 17 alerts in a night for one harmless leftover). What it found is kept in
    paper/<X>/check.json and shown in each run's summary; the workflow step itself is always green.
  - **What buying at the open costs** (paper/research/2026-11-14-fills-at-the-open.md): 0.054R a buy at
    Alpaca against the opening price, because the first quotes after 9:30 are wide; about 0.017R twenty
    minutes later.
- **2026-11-16, privacy fix:** the SEC asks for a contact in each request, and the code's contact is the
  user's email. It is now sent only from the GitHub Actions workflows the user set up (or wherever SEC_CONTACT
  is set). The morning routine's research update, run in the assistant's container, had been sending it to
  the SEC when it refreshed the research book's insider filings; there it now uses the cached filings. Nothing
  changes on GitHub, so the accounts' insider downloads are unaffected.
- **2026-11-16 (user's go: "Yes move the buy for Monday"):** from Monday 16 November, **stock buys wait until
  15 minutes after the open** (the 9:50 New York run) in every stock account. Sales, stops and short
  covers go out as before; crypto is unchanged. Only when Alpaca's orders go out changes: the paper
  accounts, their rules and their records do not. The fill-vs-paper gap in the reports keeps measuring
  against the opening price, so the effect shows there. A buy whose stop the price reaches before 9:45
  is not bought (the existing rule for trades already over).
- **2026-11-23, bug fix in account A's record (idle cash in SPY):** on a day A buys stocks at the open, its
  equity line kept the cash for those buys in SPY for the whole day (SPY's weight came from the previous
  close's exposure only), while the plan and Alpaca keep that cash out of SPY and in the new stocks: the
  cash counted twice. Found on 23 Nov (SPY +4.7%): A's paper equity was $803 above Alpaca's, about $460 of it
  from this. Now the day's SPY weight also leaves out what was bought at that day's open
  (`runner.bought_at_open`, tests in tests/test_runner.py). **Effect:** A's recorded equity since 23 Oct is
  recomputed, $326 lower on 23 Nov ($88,581 instead of $88,907); the stock orders are unchanged (checked
  by re-running A both ways); the SPY holding is sized from the corrected equity (26.72 shares instead of
  27.17). The rest of the gap to Alpaca is real: cash freed by stops reaches SPY the next morning at 9:50,
  and fills differ from the paper's prices (about -2R so far). The research behind A
  (reports/2026-10-20-insider-spy) used the same formula: re-checked in paper/research/2026-11-23-idle-spy.md.
- **2026-11-27, bug fix in F's option record:** the daily record of the option market (algo/optiondata.py) is
  taken in the last hour of the session, which it took to mean "from 15:00 New York". On the half day after
  Thanksgiving the market closed at 13:00, so the record never came due and 27 Nov is missing. The last hour is
  now counted from the session's own close (Alpaca's clock), so half days (24 Dec) are recorded from 12:00.
  Normal days are unchanged. F's trading is not affected; only the record the learner and the reports use.
- **2026-11-12 (user's go: "Fix both please", after a review of where the project stands):** two faults in
  the strategy finder are fixed. Research only: no account's rule changes. Method, limits and results:
  paper/research/2026-11-12-finder-review.md.
  - **The members of each day.** S&P 1500 backtests no longer run on today's index members applied to the
    past. They use who was a member on each day, companies that later left included
    (data/wide/members_history.csv). Small caps enter in September 2018, where the record starts.
  - **A measured luck check.** Check 5 of the 14 (deflated Sharpe, pass mark 0.90) keeps its formula and its
    pass mark. Its bar is now measured on the tries' own weekly returns instead of counting every try as
    independent, and a strategy is judged on the part of its returns its own stocks do not explain.
  - **Every old try is scored again** on the new data. Nothing new is tried. **Result (12 November): no
    strategy clears the luck check and none is close** (best t-statistic 3.05, bar 3.28, about 4.6 needed).
    The rules in A, C, D and E keep their per-trade lead over random entries, but their validation
    returns roughly halve and they show no return of their own once market exposure is taken out.
  - **Vault tests wait** (paper/finder/hold.json) until the user has seen the re-scored registry: the vault
    can be used once per strategy. Remove the file to resume the automatic path below. *(Lifted on
    14 November, with the rule changed to one test per idea: entry above.)*
  - **No new strategy families** until the review is done (the evening routine's "add 1-2 families" step
    is skipped; the finder section of the daily report stays).
- **2026-11-09 (user's go: "strategy C doesn't work; add another best strategy from the finder even if it
  doesn't pass the luck test; make it trade more than E; make sure it's different from A"):** from Monday
  9 November **C trades "insiders under water"** in paper/C2/ (daily runner): the finder's `3ce4f83a88`,
  insider_underwater(buyers=1, discount=0.29), 13/14, fails only the luck check. It buys an S&P 1500 stock the
  day it closes 29%+ below the average price an insider paid in the last 90 days; 3 ATR trailing stop, 60
  sessions, 0.4% risk a trade (A's exits).
  - **Why this one:** chosen on the search and validation periods only (the vault from July 2025 was not
    looked at).
  - **Stronger ideas left out:** the sector washouts (ICIR up to +1.03) were checked first. They trade only in
    sell-offs: they signalled in 3 of 14 months from May 2024 to June 2025, and not once since September 2026.
  - **Its numbers:** about 270 trades a year in 2017-2022 and 100 in 2023 to mid-2025; E's rule makes about 20.
    Validation: +0.38R a trade, +43%, Sharpe 1.31.
  - **Different from A:** A buys at the insider's filing. On recent filings 1 of this rule's 15 signals was A's
    stock on the same day.
  - **The switch:** C starts from its paper equity at the switch ($88,267), and its MSFT is sold at Monday's
    open. The hourly ML book paper/C/ stays as a record. With no hourly account left, the 5-minute shadow engine
    stops at once when started.
  - **The success criteria below apply to the new C from 9 November.**
- **2026-10-24 (user's go):** from Monday 26 October, **A trades "insiders + SPY"** (D's insider rule
  `1591c2bcb6`, the money the trades leave idle held in SPY; reports/2026-10-20-insider-spy/) in paper/A2/, and
  **B trades asset-class trend + momentum** (each month the top 3 of 8 asset-class ETFs by 12-month return, only
  those above their 10-month average, else SHY; reports/2026-10-20-trend-momentum/) in paper/B2/. Both start from
  their paper equity at the switch (A $94,600, B $95,110); the hourly positions are sold at Monday's open. The
  hourly books stay as records: paper/ (updated each morning as the learner's research book) and paper/B/ (no
  longer updated). **C is unchanged** until 6 December, as the control for the hourly approach. The 5-minute
  shadow engine follows C only. Same day: **F sells the 9 option legs** Alpaca holds beyond its book (left by
  the order bugs fixed on 22 October), once, from the first run with the market open on 26 October
  (paper/F/config.json "close_leftovers").
- **2026-10-20 (user's go):** F starts the SPY put-spread playbook now instead of 7 December, and its call /
  put-spread playbooks follow account D's insider signals instead of A's (A's signals have no edge); F's long
  puts and bear call spreads pause until a bearish signal passes the finder. E renamed "E – Insider clusters
  (Industrials)"; its rule stays at 3+ insiders (the 2+ version is weaker: 12/14, its edge fades). Accounts A,
  B, C and D are unchanged.
- **2026-10-20 (user's go):** A, B and C send their orders one hour earlier. The paper booked an entry (or a
  signal exit) only once the bar after the signal had closed, so the Alpaca order went out about 80 minutes
  after the paper's price, and overnight signals at 10:20 New York instead of the 9:30 opening auction. Now
  each run also trades the open of the bar forming now (at the last close), so the order goes out at the first
  run after the signal bar (about 20 minutes after it), overnight signals queue for the opening auction. The
  strategies, the learner and the books are unchanged: replays of A on 13 and 20 October give the same
  equity, trades and decisions on every closed bar (reports/2026-10-20-entry-timing/README.md).

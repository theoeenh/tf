import json
from dataclasses import asdict

import numpy as np
import pytest
import pandas as pd

from algo import finder as F


def test_deflated_sharpe_bar_rises_with_the_number_of_tries():
    one = F.deflated_sharpe(0.05, 500, 0.0, 3.0, [0.05])
    many = F.deflated_sharpe(0.05, 500, 0.0, 3.0, list(np.random.default_rng(0).normal(0, 0.04, 300)))
    assert one > 0.8 and many < one


def test_edge_removes_the_drift():
    idx = pd.date_range("2024-01-01", periods=400, freq="h")
    c = np.linspace(100, 140, 400)  # steady rise: every long looks good before the drift is removed
    df = pd.DataFrame({"Open": c, "High": c + 1, "Low": c - 1, "Close": c, "Volume": 1.0}, idx)
    sig = pd.Series(0, idx)
    sig.iloc[100:300:10] = 1
    ev = F.edge_events({"X": sig}, {"X": df}, 12)
    assert abs(ev["edge"].mean()) < 1e-6


def test_vault_is_sealed_by_default(monkeypatch):
    idx = pd.date_range("2025-06-25", "2025-07-05", freq="h")
    df = pd.DataFrame({"Open": 1.0, "High": 1.0, "Low": 1.0, "Close": 1.0, "Volume": 1.0}, idx)
    monkeypatch.setattr(F, "load_prices", lambda *a, **k: {"X": df})
    assert F.load()["X"].index.max() < pd.Timestamp(F.VAULT_START)
    assert F.load(include_vault=True)["X"].index.max() > pd.Timestamp(F.VAULT_START)


def _bars(close, start="2024-03-04 14:00", freq="h"):
    idx = pd.date_range(start, periods=len(close), freq=freq)
    c = np.asarray(close, float)
    return pd.DataFrame({"Open": c, "High": c + 0.5, "Low": c - 0.5, "Close": c, "Volume": 100.0}, idx)


def test_cross_asset_momentum_enters_once_when_an_asset_becomes_the_strongest():
    from algo.finder_families import xs_momentum

    n = 60
    up = _bars(np.r_[np.full(30, 100.0), np.linspace(100, 130, 30)])
    flat = {f"F{i}": _bars(100 + 0.1 * np.arange(n) + 0.01 * i) for i in range(3)}  # slow steady rise
    sig = xs_momentum({"UP": up} | flat, lookback=5, top=1)
    assert sig["UP"].sum() == 1  # one entry, not one per bar it stays on top
    assert sig["UP"].idxmax() > up.index[30]


def test_panel_signals_use_no_future_bar():
    from algo.finder_families import PANEL_FAMILIES

    rng = np.random.default_rng(1)
    prices = {a: _bars(100 * np.exp(np.cumsum(rng.normal(0, 0.01, 300)))) for a in ("BTC", "ETH", "SOL", "SPY", "QQQ")}
    cut = 200
    for fam, (fn, space) in PANEL_FAMILIES.items():
        if fam == "earnings_drift":
            continue
        params = {k: v[0] for k, v in space.items()}
        full = fn(prices, **params)
        part = fn({a: df.iloc[:cut] for a, df in prices.items()}, **params)
        for a in part:
            assert (full[a].iloc[:cut] == part[a]).all(), fam


def test_children_follow_the_failures():
    c = F.Candidate("donchian", {"n": 20, "trend_ma": 100}, dict(F.RULES["target 2R"]))
    kids = F.mutate(c, "shelf life: works on >= 55% of assets; search: beats random entries (avg R)")
    whys = [w for _, w in kids]
    assert any("only stocks" in w for w in whys)
    assert any("exit" in w for w in whys)
    assert all(k.id != c.id for k, _ in kids)
    slower = F.mutate(c, "search: ICIR >= 0.2 (stable month to month)")
    assert any(k.params["n"] > 20 for k, w in slower if "slower" in w)


def test_parameter_neighbours_keep_shares_below_one():
    """2026-10-28: insider_stress_low_short(max_rank=0.98) had a neighbour max_rank=1.37: a share of the
    universe above 100% switches the short filter off, so the 'new' idea scored as insider_sector_stress."""
    c = F.Candidate("insider_stress_low_short", {"drop": 0.15, "max_rank": 0.98}, dict(F.RULES["target 2R"]))
    ps = F._neighbours(c)
    assert {p["max_rank"] for p in ps} == {0.98, 0.69} and all(0 < p["drop"] < 1 for p in ps)
    k = F.Candidate("intraday_momentum", {"k": 0.75}, dict(F.RULES["target 2R"]))
    assert {p["k"] for p in F._neighbours(k)} == {0.52, 1.05}  # not a share: may pass 1


def test_icir_needs_a_year_of_months_with_signals():
    """2026-10-29: sector_washout(Energy) had an ICIR of +10.3 from signals on 4 days in 3 months; the top
    campaign (insider_wave_stress, +0.88) had signals in only 8 months of 2017-2025."""
    ic = pd.Series([0.5, 0.6, 0.55], index=pd.period_range("2020-03", periods=3, freq="M"))
    assert np.isnan(F.icir(ic))
    ic12 = pd.Series(np.r_[[0.5, 0.6, 0.55] * 4], index=pd.period_range("2019-01", periods=12, freq="M"))
    assert F.icir(ic12) == pytest.approx(ic12.mean() / ic12.std())
    rows = pd.DataFrame({"s_icir": [10.3, 0.88, 0.3, 0.5], "s_months": [np.nan, np.nan, np.nan, 40],
                         "months": [3, 8, 100, 5]})  # older rows: months over search + validation only
    assert F.with_enough_months(rows)["s_icir"].tolist()[2:] == [0.3, 0.5]
    assert F.with_enough_months(rows)["s_icir"].isna().tolist()[:2] == [True, True]


def test_ranking_never_looks_at_validation():
    base = {"s_events": 500, "s_ic": 0.1, "s_icir": 0.3, "s_avg_r": 0.2, "s_rand_avg_r": 0.1, "s_dsr": 0.5}
    good_v = base | {"v_ic": 0.5, "v_return": 0.3}
    bad_v = base | {"v_ic": -0.5, "v_return": -0.3}
    assert F.fitness(good_v) == F.fitness(bad_v)


def test_old_ids_do_not_change_with_the_asset_filter():
    c = F.Candidate("rsi2", {"rsi_n": 3}, {"stop_atr": 2.0, "rr": 2.0})
    assert c.id == F.Candidate("rsi2", {"rsi_n": 3}, {"stop_atr": 2.0, "rr": 2.0}, assets="all").id
    assert c.id != F.Candidate("rsi2", {"rsi_n": 3}, {"stop_atr": 2.0, "rr": 2.0}, assets="stocks").id


def _daily(n=400, seed=0):
    rng = np.random.default_rng(seed)
    c = 100 * np.exp(np.cumsum(rng.normal(0, 0.01, n)))
    return _bars(c, start="2020-01-01", freq="B")


def test_insider_cluster_fires_once_on_the_filing_day(monkeypatch):
    from algo import finder_families as FF

    df = _daily()
    filings = pd.DataFrame({"ticker": "X", "code": "P", "owner": ["a", "b", "c"], "accession": ["1", "2", "3"],
                            "filed": pd.to_datetime(["2020-03-02", "2020-03-10", "2020-03-12"]),
                            "value": 1e6, "role": "Officer"})
    monkeypatch.setattr(FF, "_insider", lambda code="P": filings)
    s = FF.insider_cluster({"X": df}, buyers=2, days=30)["X"]
    assert s.sum() == 1 and s.idxmax() == pd.Timestamp("2020-03-10")  # the second buyer's filing day
    weekend = filings.assign(filed=pd.to_datetime(["2020-03-02", "2020-03-14", "2020-03-20"]))  # a Saturday
    monkeypatch.setattr(FF, "_insider", lambda code="P": weekend)
    s = FF.insider_cluster({"X": df}, buyers=2, days=30)["X"]
    assert s.idxmax() == pd.Timestamp("2020-03-16")  # the next trading day, never before the filing


def test_daily_factor_families_use_no_future_bar():
    from algo.finder_families import WIDE_FAMILIES

    prices = {f"S{i}": _daily(seed=i) for i in range(20)}
    cut = 300
    for fam in ("momentum_12_1", "reversal_5d", "high_52w"):
        fn, space = WIDE_FAMILIES[fam]
        params = {k: v[0] for k, v in space.items()}
        full = fn(prices, **params)
        part = fn({a: df.iloc[:cut] for a, df in prices.items()}, **params)
        for a in part:
            # the last bar of the cut may differ only for momentum's month-end test (needs the next day)
            n = cut - 1 if fam == "momentum_12_1" else cut
            assert (full[a].iloc[:n] == part[a].iloc[:n]).all(), fam


def test_daily_candidates_keep_their_own_id_and_rules():
    c = F.Candidate("insider_cluster", {"buyers": 2, "days": 30}, dict(F.DAILY_RULES["hold 20 days"]), data="daily500")
    assert c.id != F.Candidate("insider_cluster", {"buyers": 2, "days": 30}, dict(F.DAILY_RULES["hold 20 days"])).id
    kids = F.mutate(c, "search: beats random entries (avg R)")
    assert all(k.data == "daily500" and k.rule in F.DAILY_RULES.values() for k, _ in kids)


def test_untraded_days_are_dropped_from_the_research_data(tmp_path, monkeypatch):
    from algo import wide

    days = pd.bdate_range("2020-01-01", periods=600)
    rows = pd.DataFrame({"symbol": "X", "date": days, "Open": 10.0, "High": 10.5, "Low": 9.5, "Close": 10.0,
                         "Volume": [0 if 100 <= i < 200 else 1000 for i in range(600)]})
    monkeypatch.setattr(wide, "WIDE_DIR", tmp_path)
    rows.to_csv(tmp_path / "daily.csv.gz", index=False)
    df = wide.load_daily(min_days=100)["X"]
    assert len(df) == 500 and (df["Volume"] > 0).all()


def test_a_strategy_that_works_in_some_sectors_gets_specialised_children():
    c = F.Candidate("insider_cluster", {"buyers": 2, "days": 30}, dict(F.DAILY_RULES["hold 20 days"]), data="daily500")
    row = {"by_group": '{"Energy": [0.4, 60], "Utilities": [-0.2, 50], "Financials": [0.3, 12]}'}
    kids = [k for k, _ in F.mutate(c, "shelf life: works on >= 55% of assets (S&P 500: of sectors)", row)]
    assets = {k.assets for k in kids}
    assert "sector:Energy" in assets  # worked there, with enough signals to judge
    assert "sector:Utilities" not in assets and "sector:Financials" not in assets  # lost there / too few signals
    assert {"sp400", "sp600"} <= assets


def _row(c, icir, ic=0.1, **kw):
    return {"id": c.id, "label": c.label(), "family": c.family, "candidate": json.dumps(asdict(c)), "s_icir": icir,
            "s_ic": ic, "s_events": 500, "s_sr_daily": 0.0, "s_n_days": 100, "s_skew": 0.0, "s_kurt": 3.0} | kw


def _child(parent, **change):
    return F.Candidate(**(asdict(parent) | change | {"notes": f"from {parent.id}: test"}))


def test_campaign_refines_its_best_version_and_drops_weak_ideas(monkeypatch, tmp_path):
    rule = dict(F.RULES["target 2R"])
    idea = F.Candidate("rsi2", {"rsi_n": 3, "threshold": 5.0, "trend_ma": 100}, rule)
    better = _child(idea, rule=dict(F.RULES["trailing 3 ATR"]))  # round 1 beat its parent
    weak = F.Candidate("donchian", {"n": 20, "trend_ma": 100}, rule)  # ICIR under the bar
    rows = [_row(idea, 0.25), _row(better, 0.40), _row(weak, -0.3)]
    monkeypatch.setattr(F, "OUT", tmp_path)
    pd.DataFrame(rows).to_csv(tmp_path / "registry.csv", index=False)
    camp = F.campaigns(F.score(F.registry())).set_index("root")
    assert camp.at[idea.id, "best"] == better.id and camp.at[idea.id, "status"] == "improving"
    assert camp.at[weak.id, "status"].startswith("stopped")
    tried = []
    monkeypatch.setattr(F, "run", lambda cands, deadline=None: tried.extend(cands) or F.registry())
    monkeypatch.setattr(F, "grid", lambda: [])
    monkeypatch.setattr(F, "backfill", lambda: None)
    F.loop(rounds=1)
    assert tried and all(k.notes.startswith(f"from {better.id}") for k in tried)  # only the survivor's best


def test_a_version_that_cannot_run_is_recorded_and_not_offered_again(monkeypatch, tmp_path):
    """Dec 2026: two single-sector insider_ml versions failed every night ('backtest window has fewer than 2
    bars': too little data in one sector) and were offered again each round and each night, so the loop never
    said it had run dry. Such a version is now recorded once (unrunnable.csv) and not offered again; a skip
    for missing data (the research data not there tonight) is still retried."""
    rule = dict(F.RULES["target 2R"])
    idea = F.Candidate("rsi2", {"rsi_n": 3, "threshold": 5.0, "trend_ma": 100}, rule)
    monkeypatch.setattr(F, "OUT", tmp_path)
    pd.DataFrame([_row(idea, 0.4)]).to_csv(tmp_path / "registry.csv", index=False)
    monkeypatch.setattr(F, "load", lambda data="hourly", include_vault=False: {})
    monkeypatch.setattr(F, "report", lambda reg: None)
    kids = [k for k, _ in F.mutate(idea, "", {})][:2]

    def evaluate(c, prices, weekly):
        raise ValueError("backtest window has fewer than 2 bars") if c.id == kids[0].id else OSError("no data tonight")

    monkeypatch.setattr(F, "evaluate", evaluate)
    F.run(kids)
    gone = pd.read_csv(tmp_path / "unrunnable.csv")
    assert list(gone["id"]) == [kids[0].id]                       # the data-missing one is not recorded
    tried = []
    monkeypatch.setattr(F, "run", lambda cands, deadline=None: tried.extend(cands) or F.registry())
    monkeypatch.setattr(F, "grid", lambda: [])
    monkeypatch.setattr(F, "backfill", lambda: None)
    F.loop(rounds=1)
    assert kids[0].id not in {k.id for k in tried} and kids[1].id in {k.id for k in tried}


def test_a_version_two_campaigns_reach_in_one_round_is_scored_once(monkeypatch, tmp_path):
    """Dec 2026: 31 versions were in the registry twice. Two campaigns had reached the same version (same
    strategy, another parent) in one round, and run() looked at the registry only before the round, so it
    scored it twice: it counted twice in the luck check and showed twice in the report. A version is now
    scored once per run, and a registry that already holds one twice reads as one row (the first)."""
    rule = dict(F.RULES["target 2R"])
    a = F.Candidate("rsi2", {"rsi_n": 3, "threshold": 5.0, "trend_ma": 100}, rule)
    b = F.Candidate("rsi2", {"rsi_n": 5, "threshold": 5.0, "trend_ma": 100}, rule)
    via_a = _child(a, params=a.params | {"rsi_n": 4})
    via_b = _child(b, params=b.params | {"rsi_n": 4})
    assert via_a.id == via_b.id and via_a.notes != via_b.notes
    monkeypatch.setattr(F, "OUT", tmp_path)
    monkeypatch.setattr(F, "load", lambda data="hourly", include_vault=False: {})
    monkeypatch.setattr(F, "report", lambda reg: None)
    monkeypatch.setattr(F.luck, "save", lambda *a, **k: None)
    scored = []
    monkeypatch.setattr(F, "evaluate", lambda c, prices, weekly: scored.append(c.id) or _row(c, 0.3))
    F.run([via_a, via_b])
    assert scored == [via_a.id]
    assert list(F.registry()["id"]) == [via_a.id]
    pd.DataFrame([_row(via_a, 0.3), _row(via_b, 0.3)]).to_csv(tmp_path / "registry.csv", index=False)
    reg = F.registry()
    assert len(reg) == 1 and json.loads(reg["candidate"].iloc[0])["notes"] == via_a.notes


def test_the_loop_starts_no_new_try_once_its_time_budget_is_spent(monkeypatch, tmp_path):
    """26 Dec 2026: the nightly finder was stopped by its 340-minute job limit in round 3 (the two new
    families took about 2.7 minutes a try, 48 tries a round), so the vault step was skipped and no failure
    alert went out. run() now starts no new try after the deadline, and loop() starts no new round: what is
    left goes on the next night, and the vault step and the report keep their time."""
    rule = dict(F.RULES["target 2R"])
    a, b, c = (F.Candidate("rsi2", {"rsi_n": n, "threshold": 5.0, "trend_ma": 100}, rule) for n in (3, 4, 5))
    monkeypatch.setattr(F, "OUT", tmp_path)
    monkeypatch.setattr(F, "load", lambda data="hourly", include_vault=False: {})
    monkeypatch.setattr(F, "report", lambda reg: None)
    monkeypatch.setattr(F.luck, "save", lambda *a, **k: None)
    now = [0.0]
    monkeypatch.setattr(F, "_now", lambda: now[0])
    scored = []

    def evaluate(cand, prices, weekly):
        now[0] += 30.0                                   # each try takes 30 seconds
        scored.append(cand.id)
        return _row(cand, 0.3)

    monkeypatch.setattr(F, "evaluate", evaluate)
    F.run([a, b, c], deadline=50.0)
    assert scored == [a.id, b.id]                        # c would start after the deadline: left for later
    assert list(F.registry()["id"]) == [a.id, b.id]
    F.run([a, b, c])                                     # no deadline: everything runs, as before
    assert scored == [a.id, b.id, c.id]

    tried = []
    monkeypatch.setattr(F, "run", lambda cands, deadline=None: tried.append((list(cands), deadline)) or F.registry())
    monkeypatch.setattr(F, "grid", lambda: [])
    monkeypatch.setattr(F, "backfill", lambda: None)
    pd.DataFrame([_row(a, 0.4)]).to_csv(tmp_path / "registry.csv", index=False)   # an improving campaign
    now[0] = 0.0
    F.loop(rounds=1, minutes=10)
    assert len(tried) == 2 and tried[1][0] and tried[1][1] == 600.0              # the grid, then round 1
    tried.clear()
    ticks = iter([0.0, 601.0])                           # the budget is spent by the time round 1 would start
    monkeypatch.setattr(F, "_now", lambda: next(ticks, 601.0))
    F.loop(rounds=1, minutes=10)
    assert tried == [([], 600.0)]                        # the grid only, no round
    assert F.LOOP_MINUTES + 30 <= 340                    # the job's limit (finder.yml): time left after it


def test_campaign_stops_after_the_round_cap(monkeypatch, tmp_path):
    c = F.Candidate("rsi2", {"rsi_n": 3, "threshold": 5.0, "trend_ma": 100}, dict(F.RULES["target 2R"]))
    chain = [c]
    for k in range(F.MAX_ROUNDS):
        chain.append(_child(chain[-1], params=chain[-1].params | {"rsi_n": 3 + k + 1}))
    rows = [_row(x, 0.3 + 0.01 * k) for k, x in enumerate(chain)]
    monkeypatch.setattr(F, "OUT", tmp_path)
    pd.DataFrame(rows).to_csv(tmp_path / "registry.csv", index=False)
    camp = F.campaigns(F.score(F.registry()))
    assert camp.iloc[0]["rounds"] == F.MAX_ROUNDS and camp.iloc[0]["status"].startswith("finished")
    tried = []
    monkeypatch.setattr(F, "run", lambda cands, deadline=None: tried.extend(cands) or F.registry())
    monkeypatch.setattr(F, "grid", lambda: [])
    monkeypatch.setattr(F, "backfill", lambda: None)
    F.loop(rounds=1)
    assert not tried


def test_hold_follows_where_the_edge_peaks():
    c = F.Candidate("insider_cluster", {"buyers": 2, "days": 30}, dict(F.DAILY_RULES["hold 5 days"]), data="daily500")
    kids = F.mutate(c, "", {"s_peak_h": 40})
    assert any(k.rule["max_bars"] == 40 for k, w in kids if "edge peaks" in w)
    assert not any("edge peaks" in w for _, w in F.mutate(c, "", {"s_peak_h": 6}))  # close enough to 5


def test_plateau_compares_with_parameter_neighbours():
    rule = dict(F.RULES["target 2R"])
    mk = lambda n, ic: _row(F.Candidate("donchian", {"n": n, "trend_ma": 100}, rule), 0.3, ic)  # noqa: E731
    rows = pd.DataFrame([mk(20, 0.10), mk(14, 0.08), mk(28, 0.06), mk(55, -0.5)])  # 55 is too far to count
    p = F.plateau(rows)
    assert abs(p[0] - 0.7) < 1e-9 and np.isnan(p[3])


def test_graduate_trades_only_after_it_graduates(monkeypatch, tmp_path):
    from algo import forward

    idx = pd.date_range("2025-01-01", periods=400, freq="B")
    c = 100 * np.exp(np.cumsum(np.random.default_rng(3).normal(0.0005, 0.01, len(idx))))
    df = pd.DataFrame({"Open": c, "High": c * 1.01, "Low": c * 0.99, "Close": c, "Volume": 1e6}, idx)
    cand = F.Candidate("momentum_12_1", {"top": 0.5}, dict(F.DAILY_RULES["hold 5 days"]), data="daily500")
    monkeypatch.setattr(F, "load", lambda include_vault=False, data="hourly": {"X": df, "Y": df * 1.1})
    monkeypatch.setattr(F, "signals", lambda c, p, pit=False: {a: pd.Series(1, d.index) for a, d in p.items()})
    monkeypatch.setattr("algo.wide.costs", lambda syms: {s: F.COSTS["NVDA"] for s in syms})
    monkeypatch.setattr(forward, "FWD", tmp_path)
    info = {"since": "2026-01-05", "label": cand.label(), "candidate": json.dumps(asdict(cand))}
    r = forward.update_one("abc", info, {})
    t = pd.read_csv(tmp_path / "abc" / "trades.csv", parse_dates=["entry_date"])
    assert r["trades"] > 0 and (t["entry_date"] >= pd.Timestamp("2026-01-05")).all()
    assert "holding up" in forward.write([r]).read_text() or "behind" in (tmp_path / "report.md").read_text()


def test_insider_dip_needs_the_fall(monkeypatch):
    from algo import finder_families as FF

    idx = pd.bdate_range("2020-01-01", periods=120)
    falling = pd.DataFrame({"Close": np.linspace(100, 70, 120)}, idx)
    rising = pd.DataFrame({"Close": np.linspace(70, 100, 120)}, idx)
    filings = pd.DataFrame({"ticker": ["F", "F", "R", "R"], "code": "P", "owner": ["a", "b", "a", "b"],
                            "accession": ["1", "2", "3", "4"], "filed": pd.to_datetime(["2020-04-01", "2020-04-02"] * 2),
                            "value": 1e6, "role": "Officer"})
    monkeypatch.setattr(FF, "_insider", lambda code="P": filings)
    out = FF.insider_dip({"F": falling, "R": rising}, buyers=2, days=30, drop=0.05)
    assert out["F"].sum() == 1 and out["R"].sum() == 0


def test_merge_keeps_every_attempt_once(monkeypatch, tmp_path):
    monkeypatch.setattr(F, "OUT", tmp_path)
    pd.DataFrame({"id": ["a", "b"], "x": [1, 2]}).to_csv(tmp_path / "registry.csv", index=False)
    pd.DataFrame({"id": ["b", "c"], "x": [9, 3]}).to_csv(tmp_path / "other.csv", index=False)
    assert F.merge(str(tmp_path / "other.csv")) == 1
    r = pd.read_csv(tmp_path / "registry.csv")
    assert list(r["id"]) == ["a", "b", "c"] and r.loc[r.id == "b", "x"].item() == 2


def test_deflated_sharpe_counts_every_try_but_compares_like_with_like():
    calm = list(np.random.default_rng(1).normal(0.0, 0.02, 200))
    wild = list(np.random.default_rng(2).normal(0.0, 0.13, 600))
    own = F.deflated_sharpe(0.08, 1500, 0.0, 3.0, calm, n_trials=800)
    mixed = F.deflated_sharpe(0.08, 1500, 0.0, 3.0, calm + wild, n_trials=800)
    fewer = F.deflated_sharpe(0.08, 1500, 0.0, 3.0, calm, n_trials=200)
    assert mixed < 0.01 < own and fewer >= own  # more tries never make it easier


def test_earnings_reaction_buys_the_strong_reaction_at_its_close(monkeypatch):
    from algo import finder_families as FF

    idx = pd.bdate_range("2021-01-04", periods=120)
    rng = np.random.default_rng(5)
    c = 100 * np.exp(np.cumsum(rng.normal(0, 0.01, 120)))
    c[100:] *= 1.08  # +8% on day 100, about 8 normal days' moves
    v = np.full(120, 1e6)
    v[100] = 4e6
    df = pd.DataFrame({"Open": c, "High": c, "Low": c, "Close": c, "Volume": v}, idx)
    after_close = pd.Timestamp(idx[99]) + pd.Timedelta(hours=21)  # 16:00 NY: reacts the next session
    monkeypatch.setattr("algo.wide.load_earnings", lambda: pd.DataFrame(
        {"ticker": ["X"], "accepted": [str(after_close)], "day": [idx[100]]}))
    s = FF.earnings_reaction({"X": df}, z=3.0, volume=2.0)["X"]
    assert s.sum() == 1 and s.idxmax() == idx[100]
    cut = FF.earnings_reaction({"X": df.iloc[:101]}, z=3.0, volume=2.0)["X"]
    assert cut.iloc[100] == 1  # known at that close, without any later bar


def test_earnings_day_is_the_first_session_that_can_react(tmp_path, monkeypatch):
    from algo import wide

    monkeypatch.setattr(wide, "WIDE_DIR", tmp_path)
    pd.DataFrame({"ticker": ["A", "B"], "accepted": ["2026-07-30T20:30:28.000Z", "2026-07-14T10:30:38.000Z"]}).to_csv(
        tmp_path / "earnings.csv.gz", index=False)
    e = wide.load_earnings().set_index("ticker")["day"]
    assert e["A"] == pd.Timestamp("2026-07-31")  # after the close: next session
    assert e["B"] == pd.Timestamp("2026-07-14")  # 6:30 New York, before the open: same day


def test_recent_insider_file_with_mixed_date_formats(tmp_path, monkeypatch):
    """A recent-filings file written in two runs mixes '2026-05-22' and '2026-06-29 00:00:00'."""
    from algo import wide

    monkeypatch.setattr(wide, "WIDE_DIR", tmp_path)
    pd.DataFrame({"accession": ["a", "b"], "filed": ["2026-05-22", "2026-06-29 00:00:00"], "traded": [None, None],
                  "ticker": ["X", "X"], "owner": ["o1", "o2"], "code": ["P", "P"], "shares": [1, 2],
                  "price": [1.0, 2.0]}).to_csv(tmp_path / "insider_recent.csv.gz", index=False)
    t = wide.load_insider()
    assert str(t["filed"].dtype).startswith("datetime64") and t["filed"].max() == pd.Timestamp("2026-06-29")


def test_insider_low_short_uses_only_published_short_data(monkeypatch):
    """The short-volume filter on day t reads ratios up to t-1 (FINRA publishes after the close)."""
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2021-01-01", periods=60)
    prices = {a: pd.DataFrame({"Close": 10.0}, index=days) for a in ("AAA", "BBB", "CCC", "DDD")}
    sig_day = days[40]
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series((p[a].index == sig_day).astype(int), p[a].index) for a in p})
    base = pd.DataFrame({"AAA": 0.1, "BBB": 0.2, "CCC": 0.3, "DDD": 0.4}, index=days)
    monkeypatch.setattr(wide, "load_short_volume", lambda: base)
    a = ff.insider_low_short(prices, max_rank=0.5)
    moved = base.copy()
    moved.loc[sig_day:, "AAA"] = 9.0  # the signal day's own ratio and later: unknown that day
    monkeypatch.setattr(wide, "load_short_volume", lambda: moved)
    b = ff.insider_low_short(prices, max_rank=0.5)
    assert a["AAA"].loc[sig_day] == 1 and a["DDD"].loc[sig_day] == 0
    assert all(a[k].equals(b[k]) for k in a)


def test_insider_fund_uses_only_filed_fundamentals(monkeypatch):
    """The fundamentals filter on day t reads only filings made before t."""
    from algo import finder_families as ff, fundamentals

    days = pd.bdate_range("2021-01-01", periods=60)
    prices = {a: pd.DataFrame({"Close": 10.0}, index=days) for a in ("AAA", "BBB", "CCC", "DDD")}
    sig_day = days[40]
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series((p[a].index == sig_day).astype(int), p[a].index) for a in p})
    rows = [(t, "eps_q", end, end + pd.Timedelta(days=30), v) for t, base in
            (("AAA", 1.0), ("BBB", 0.5), ("CCC", 0.2), ("DDD", 0.1))
            for k, (end, v) in enumerate((pd.Timestamp("2018-03-31") + pd.DateOffset(months=3 * i), base * i + (i % 3))
                                         for i in range(10))]
    fd = pd.DataFrame(rows, columns=["ticker", "item", "end", "filed", "val"])
    monkeypatch.setattr(fundamentals, "load", lambda: fd)
    a = ff.insider_fund(prices, feature="f_sue", min_rank=0.5)
    # a filing made on the signal day (its numbers known from the next session) changes nothing
    late = pd.DataFrame([("AAA", "eps_q", pd.Timestamp("2020-12-31"), sig_day, -100.0)], columns=fd.columns)
    monkeypatch.setattr(fundamentals, "load", lambda: pd.concat([fd, late], ignore_index=True))
    b = ff.insider_fund(prices, feature="f_sue", min_rank=0.5)
    assert sum(int(a[k].loc[sig_day]) for k in a) >= 1
    assert all(a[k].equals(b[k]) for k in a)


def test_insider_after_earnings_uses_only_past_releases(monkeypatch):
    """A cluster counts only after a release already out at the signal session (none from the future),
    and only when that release's reaction was negative."""
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2021-01-04", periods=80)
    close = pd.Series(100.0, days)
    close.iloc[30] = 95.0  # reaction to the release of day 30: -5%
    prices = {"AAA": pd.DataFrame({"Close": close}), "BBB": pd.DataFrame({"Close": pd.Series(100.0, days)})}
    sig_day = days[45]
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series((p[a].index == sig_day).astype(int), p[a].index) for a in p})
    e = pd.DataFrame({"ticker": ["AAA", "AAA"], "day": [days[30], days[50]]})  # day 50: after the signal
    monkeypatch.setattr(wide, "load_earnings", lambda: e)
    a = ff.insider_after_earnings(prices, window=20)
    assert a["AAA"].loc[sig_day] == 1 and a["BBB"].sum() == 0
    monkeypatch.setattr(wide, "load_earnings", lambda: e.iloc[1:])  # only the future release
    b = ff.insider_after_earnings(prices, window=20)
    assert b["AAA"].sum() == 0
    assert ff.insider_after_earnings(prices, window=10)["AAA"].sum() == 0  # 15 sessions after: too late


def test_insider_conviction_uses_only_known_shares_and_purchases(monkeypatch):
    """Size uses shares outstanding filed before the signal day, and purchases filed up to it."""
    from algo import finder_families as ff, fundamentals

    days = pd.bdate_range("2021-01-04", periods=60)
    prices = {"AAA": pd.DataFrame({"Close": 10.0}, index=days)}
    sig_day = days[40]
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series((p[a].index == sig_day).astype(int), p[a].index) for a in p})
    buys = pd.DataFrame({"ticker": "AAA", "filed": [days[30], days[45]], "owner": ["o1", "o2"],
                         "value": [60_000.0, 1e9], "code": "P"})  # the second is filed after the signal
    monkeypatch.setattr(ff, "_insider", lambda code="P": buys)
    sh = pd.DataFrame({"ticker": "AAA", "item": "shares", "end": pd.to_datetime(["2020-09-30", "2020-12-31"]),
                       "filed": [days[0], sig_day], "val": [1e6, 1e9]})  # the 2nd known only from the next day
    monkeypatch.setattr(fundamentals, "load", lambda: sh)
    # $60k on 1M shares x $10 = 60 bp: kept at 10 bp; the later purchase and share count change nothing
    assert ff.insider_conviction(prices, min_bp=10.0)["AAA"].loc[sig_day] == 1
    assert ff.insider_conviction(prices, min_bp=100.0)["AAA"].sum() == 0


def test_insider_confirm_waits_for_the_cross_and_uses_no_future_close(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=120)
    close = pd.Series(100.0, days)
    close.iloc[60:70] = 90.0          # below its average after the cluster on day 60
    close.iloc[70:] = 105.0           # crosses back above on day 70
    prices = {"AAA": pd.DataFrame({"Close": close})}
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series((p[a].index == p[a].index[60]).astype(int), p[a].index) for a in p})
    a = ff.insider_confirm(prices, wait=20, ma=50)["AAA"]
    assert a.sum() == 1 and a.iloc[70] == 1
    assert ff.insider_confirm(prices, wait=5, ma=50)["AAA"].sum() == 0  # no cross within 5 sessions
    # the signal on day 70 does not change when later closes change
    cut = {"AAA": pd.DataFrame({"Close": close.iloc[:71]})}
    assert ff.insider_confirm(cut, wait=20, ma=50)["AAA"].iloc[70] == 1


def test_insider_sector_wave_counts_only_past_clusters(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2021-01-04", periods=80)
    names = ["A1", "A2", "A3", "B1"]
    prices = {a: pd.DataFrame({"Close": 10.0}, index=days) for a in names}
    when = {"A1": days[10], "A2": days[20], "A3": days[30], "B1": days[25]}  # A3's comes after A1's signal
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series((p[a].index == when[a]).astype(int), p[a].index) for a in p})
    monkeypatch.setattr(wide, "sectors", lambda: {"A1": "Ind", "A2": "Ind", "A3": "Ind", "B1": "Tech"})
    out = ff.insider_sector_wave(prices, companies=3, window=60)
    assert out["A1"].sum() == 0 and out["A2"].sum() == 0  # not yet 3 companies on their day
    assert out["A3"].loc[days[30]] == 1                     # the third of the wave
    assert out["B1"].sum() == 0                             # another sector does not count


def test_merge_insider_recent_unions_rows_and_days(tmp_path, monkeypatch):
    from algo import wide

    monkeypatch.setattr(wide, "WIDE_DIR", tmp_path)
    cols = dict(traded=None, ticker="X", code="P", shares=1, price=1.0)
    pd.DataFrame([dict(accession="a", owner="o1", filed="2026-07-01", **cols)]).to_csv(
        tmp_path / "insider_recent.csv.gz", index=False)
    (tmp_path / "insider_recent_days.txt").write_text("20260701\n")
    other = tmp_path / "other"; other.mkdir()
    pd.DataFrame([dict(accession="a", owner="o1", filed="2026-07-01 00:00:00", **cols),
                  dict(accession="b", owner="o2", filed="2026-07-02", **cols)]).to_csv(
        other / "r.csv.gz", index=False)
    (other / "d.txt").write_text("20260702\n")
    assert wide.merge_insider_recent(other / "r.csv.gz", other / "d.txt") == 2
    assert (tmp_path / "insider_recent_days.txt").read_text().split() == ["20260701", "20260702"]


def test_insider_recent_skips_days_missing_from_the_sec_listing(tmp_path, monkeypatch):
    """A holiday has no daily index and the SEC answers 403 for it: the quarter listing tells."""
    import json as _json
    from algo import insider, wide

    monkeypatch.setattr(wide, "WIDE_DIR", tmp_path)
    monkeypatch.setattr(wide, "_bulk_end", lambda: pd.Timestamp("2026-06-30"))
    monkeypatch.setattr(insider, "cik", lambda t: 1)
    # its own company list, not the SEC download in data/insider/ (absent on a fresh checkout)
    monkeypatch.setattr(insider, "INSIDER_DIR", tmp_path / "insider")
    (insider.INSIDER_DIR).mkdir(parents=True, exist_ok=True)
    (insider.INSIDER_DIR / "company_tickers.json").write_text(_json.dumps({"0": {"cik_str": 1, "ticker": "AAA"}}))
    asked = []

    def sec(url):
        asked.append(url)
        if url.endswith("index.json"):
            return _json.dumps({"directory": {"item": [{"name": "form.20260702.idx"}, {"name": "form.20260706.idx"}]}}).encode()
        if "form.2026070" in url:
            return b"header\n"
        raise OSError("SEC refused " + url)

    monkeypatch.setattr(wide, "_sec", sec)
    monkeypatch.setattr(pd.Timestamp, "now", classmethod(lambda cls, tz=None: pd.Timestamp("2026-07-20", tz=tz)))
    wide.update_insider_recent(tickers=[])
    assert not any("form.20260703" in u for u in asked)
    done = (tmp_path / "insider_recent_days.txt").read_text().split()
    assert "20260703" in done and "20260702" in done and "20260706" in done


def test_insider_recent_reads_the_company_sorted_index_when_the_form_sorted_one_is_missing(tmp_path, monkeypatch):
    """2026-12-10: SEC posted only company.<day>.idx for 7-9 Dec (the same filings, sorted by company name,
    the form type in a column after the name). A day without form.<day>.idx is read from it; only Form 4
    lines count (not 4/A, not S-4), and a day with neither list is still skipped."""
    import json as _json
    from algo import insider, wide

    monkeypatch.setattr(wide, "WIDE_DIR", tmp_path)
    monkeypatch.setattr(wide, "_bulk_end", lambda: pd.Timestamp("2026-06-30"))
    monkeypatch.setattr(insider, "cik", lambda t: 1)
    monkeypatch.setattr(insider, "INSIDER_DIR", tmp_path / "insider")
    insider.INSIDER_DIR.mkdir(parents=True, exist_ok=True)
    (insider.INSIDER_DIR / "company_tickers.json").write_text(_json.dumps(
        {"0": {"cik_str": 1, "ticker": "AAA"}, "1": {"cik_str": 2, "ticker": "BBB"}}))
    head = ("Description:           Daily Index of EDGAR Dissemination Feed by Company Name\n\n"
            f"{'Company Name':<62}{'Form Type':<12}{'CIK':<12}{'Date Filed':<12}File Name\n" + "-" * 140 + "\n")
    row = lambda name, form, cik, f: f"{name:<62}{form:<12}{cik:<12}{'20260706':<12}edgar/data/{cik}/{f}.txt\n"  # noqa: E731
    company = head + row("AAA CORP", "4", 1, "0001-26-000001") + row("AAA CORP", "4/A", 1, "0001-26-000002") \
        + row("BBB HOLDINGS INC", "S-4", 2, "0002-26-000003") + row("BBB HOLDINGS INC", "8-K", 2, "0002-26-000004")
    asked = []

    def sec(url):
        asked.append(url)
        if url.endswith("index.json"):
            names = ["form.20260702.idx", "company.20260702.idx", "company.20260706.idx", "company.20260707.idx"]
            return _json.dumps({"directory": {"item": [{"name": n} for n in names]}}).encode()
        if "form.20260702" in url:
            return b"header\n"
        if "company.20260706" in url:
            return company.encode("latin-1")
        if "company.20260707" in url:
            return b"a layout we cannot read\n"  # must not count as a day read with no filings
        if url.endswith(".txt"):
            return b"<issuerTradingSymbol>AAA</issuerTradingSymbol><isOfficer>1</isOfficer>"
        raise OSError("SEC refused " + url)

    monkeypatch.setattr(wide, "_sec", sec)
    monkeypatch.setattr(insider, "parse", lambda xml: [
        {"owner": "9", "code": "P", "shares": 100.0, "price": 10.0, "value": 1000.0, "plan": False}])
    monkeypatch.setattr(pd.Timestamp, "now", classmethod(lambda cls, tz=None: pd.Timestamp("2026-07-08", tz=tz)))
    df = wide.update_insider_recent(tickers=["AAA", "BBB"])
    filings = [u for u in asked if u.endswith(".txt")]
    assert filings == ["https://www.sec.gov/Archives/edgar/data/1/0001-26-000001.txt"]  # the Form 4 only
    assert not any("form.20260706" in u or "form.20260707" in u for u in asked)
    assert list(df["ticker"]) == ["AAA"] and pd.Timestamp(df["filed"].iloc[0]) == pd.Timestamp("2026-07-06")
    done = (tmp_path / "insider_recent_days.txt").read_text().split()
    assert "20260702" in done and "20260706" in done and "20260707" not in done
    assert wide._form4_entries("4  AAA CORP  1  20260706  edgar/data/1/x.txt\n4/A  AAA CORP  1  20260706  y\n") \
        == [(1, "edgar/data/1/x.txt")]  # the form-sorted layout reads as before


def test_a_strategy_passing_every_gate_alerts_the_phone_before_its_vault_test(monkeypatch, tmp_path):
    from algo import finder as F, forward, notify

    reg = pd.DataFrame({"id": ["g1", "g2"], "label": ["graduate", "almost"],
                        "gates_passed": [len(F.GATES), len(F.GATES) - 1]})
    monkeypatch.setattr(F, "OUT", tmp_path)
    monkeypatch.setattr(F, "registry", lambda: reg)
    monkeypatch.setattr(F, "score", lambda r: r)
    sent, order = [], []
    monkeypatch.setattr(notify, "send", lambda title, *a, **k: sent.append(title) or order.append("alert") or True)
    monkeypatch.setattr(F, "vault", lambda i: order.append("vault") or {
        "result": "FAIL", "return": 0.0, "avg_r": 0.0, "icir": 0.0, "search_icir": 0.0})
    monkeypatch.setattr(forward, "start", lambda i: None)
    F.promote()
    assert sent[0] == f"finder: a strategy passed all {len(F.GATES)} checks" and order[:2] == ["alert", "vault"]
    assert len(sent) == 2  # only the 14/14 one: its alert, then its vault result


def test_the_users_go_sends_a_named_strategy_below_14_checks_to_its_one_vault_test(monkeypatch, tmp_path):
    from algo import finder as F, forward, notify

    reg = pd.DataFrame({"id": ["a1", "c1", "x1"], "label": ["A's rule", "C's rule", "other"],
                        "family": ["fam_a", "fam_c", "fam_x"], "gates_passed": [len(F.GATES) - 1] * 3})
    (tmp_path / "vault_go.json").write_text(json.dumps(
        {"a1": {"go": "2026-12-06", "why": "the rule account A trades"},
         "c1": {"go": "2026-12-06", "why": "the rule account C trades"}}))
    monkeypatch.setattr(F, "OUT", tmp_path)
    monkeypatch.setattr(F, "registry", lambda: reg)
    monkeypatch.setattr(F, "score", lambda r: r)
    monkeypatch.setattr(F, "same_idea", lambda *a: "a1")  # even if they move together: each was named
    sent, tested, started = [], [], []
    monkeypatch.setattr(notify, "send", lambda title, *a, **k: sent.append(title) or True)
    monkeypatch.setattr(F, "vault", lambda i, approved=False: tested.append((i, approved)) or {
        "result": "PASS", "return": 0.1, "avg_r": 0.2, "icir": 0.5, "search_icir": 0.6})
    monkeypatch.setattr(forward, "start", lambda i: started.append(i))
    out = F.promote()
    assert sorted(tested) == [("a1", True), ("c1", True)]  # x1 (not named, 13/14) stays out
    assert not any("passed all" in s for s in sent)        # they did not pass the 14 checks: no such alert
    assert len(sent) == 2 and not started                  # one result alert each; they already trade live
    assert {o["id"] for o in out} == {"a1", "c1"}


def test_a_named_strategy_already_tested_is_not_tested_again(monkeypatch, tmp_path):
    from algo import finder as F, notify

    reg = pd.DataFrame({"id": ["a1"], "label": ["A's rule"], "family": ["fam_a"], "gates_passed": [len(F.GATES) - 1]})
    (tmp_path / "vault_go.json").write_text(json.dumps({"a1": {"go": "2026-12-06"}}))
    (tmp_path / "vault_log.json").write_text(json.dumps({"a1": {"date": "2026-12-06", "result": "FAIL"}}))
    monkeypatch.setattr(F, "OUT", tmp_path)
    monkeypatch.setattr(F, "registry", lambda: reg)
    monkeypatch.setattr(F, "score", lambda r: r)
    monkeypatch.setattr(notify, "send", lambda *a, **k: True)
    monkeypatch.setattr(F, "vault", lambda *a, **k: (_ for _ in ()).throw(AssertionError("tested twice")))
    assert F.promote() == []


def test_the_vault_refuses_a_strategy_below_14_checks_without_the_users_go(monkeypatch, tmp_path):
    from algo import finder as F

    reg = pd.DataFrame({"id": ["a1"], "label": ["A's rule"], "family": ["fam_a"],
                        "gates_passed": [len(F.GATES) - 1], "failed": ["luck"]})
    monkeypatch.setattr(F, "OUT", tmp_path)
    monkeypatch.setattr(F, "registry", lambda: reg)
    monkeypatch.setattr(F, "score", lambda r: r)
    with pytest.raises(SystemExit, match="does not go to the vault"):
        F.vault("a1")
    with pytest.raises(SystemExit, match="does not go to the vault"):
        F.vault("a1", approved=True)  # approved only counts when the id is in vault_go.json


def test_insider_fresh_counts_only_first_buys_in_the_gap_and_known_filings(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=300)
    prices = {"AAA": pd.DataFrame({"Close": 10.0}, index=days)}
    rows = [("r", "2021-01-05"), ("r", "2021-06-01"),  # routine: bought 5 months before
            ("f", "2021-06-03"),                         # fresh
            ("g", "2021-12-01")]                         # fresh, but the next cluster window
    t = pd.DataFrame([dict(ticker="AAA", owner=o, filed=pd.Timestamp(d), code="P") for o, d in rows])
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    out = ff.insider_fresh(prices, buyers=2, gap=365)["AAA"]
    # 2021-01-05 (r, first ever) + 2021-06-03 (f) are > 90 days apart; r's June buy is not fresh
    assert out.sum() == 0
    t.loc[len(t)] = dict(ticker="AAA", owner="h", filed=pd.Timestamp("2021-06-10"), code="P")
    out = ff.insider_fresh(prices, buyers=2, gap=365)["AAA"]
    assert out.loc["2021-06-10"] == 1 and out.sum() == 1   # f + h, on the day the second is filed
    early = ff.insider_fresh({"AAA": prices["AAA"].loc[:"2021-06-09"]}, buyers=2, gap=365)["AAA"]
    assert early.sum() == 0                                # later filings never count


def test_insider_fresh_officer_counts_only_officers(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=120)
    prices = {"AAA": pd.DataFrame({"Close": 10.0}, index=days)}
    t = pd.DataFrame([dict(ticker="AAA", owner="d", filed=pd.Timestamp("2021-02-01"), code="P", role="Director"),
                      dict(ticker="AAA", owner="c", filed=pd.Timestamp("2021-03-01"), code="P", role="Officer")])
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    out = ff.insider_fresh_officer(prices, buyers=1, gap=365)["AAA"]
    assert out.sum() == 1 and out.loc["2021-03-01"] == 1  # the director's buy does not count
    assert ff.insider_fresh_officer(prices, buyers=2, gap=365)["AAA"].sum() == 0


def test_insider_fresh_wave_needs_a_past_sector_wave(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2021-01-04", periods=80)
    names = ["A1", "A2", "A3", "B1"]
    prices = {a: pd.DataFrame({"Close": 10.0}, index=days) for a in names}
    on = lambda when: (lambda p, **k: {a: pd.Series((p[a].index == when.get(a)).astype(int), p[a].index)  # noqa: E731
                                       for a in p})
    monkeypatch.setattr(ff, "insider_fresh", on({"A3": days[30], "B1": days[30]}))
    monkeypatch.setattr(ff, "insider_cluster", on({"A1": days[10], "A2": days[20], "A3": days[40]}))
    monkeypatch.setattr(wide, "sectors", lambda: {"A1": "Ind", "A2": "Ind", "A3": "Ind", "B1": "Tech"})
    out = ff.insider_fresh_wave(prices, buyers=1, companies=3, window=60)
    assert out["A3"].loc[days[30]] == 1   # A1 + A2 clusters before, A3 itself: 3 companies
    assert out["B1"].sum() == 0           # no wave in its sector
    out = ff.insider_fresh_wave(prices, buyers=1, companies=4, window=60)
    assert out["A3"].sum() == 0           # A3's own later cluster (day 40) never counts


def test_insider_underwater_uses_only_filed_purchases_and_past_closes(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=60)
    close = pd.Series(100.0, index=days)
    close.iloc[30:] = 88.0                                   # 12% under the insiders' price from day 30
    prices = {"AAA": pd.DataFrame({"Close": close})}
    t = pd.DataFrame([dict(ticker="AAA", owner="o1", filed=days[10], code="P", price=100.0, shares=1000),
                      dict(ticker="AAA", owner="o2", filed=days[20], code="P", price=100.0, shares=500),
                      dict(ticker="AAA", owner="o3", filed=days[40], code="P", price=50.0, shares=99999)])
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    out = ff.insider_underwater(prices, buyers=2, discount=0.10)["AAA"]
    assert out.loc[days[30]] == 1 and out.sum() == 1         # o3's later cheap purchase changes nothing before
    assert ff.insider_underwater(prices, buyers=3, discount=0.10)["AAA"].iloc[:40].sum() == 0
    assert ff.insider_underwater(prices, buyers=2, discount=0.15)["AAA"].sum() == 0


def test_insider_clean_skips_stocks_with_recent_insider_sales(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=300)
    prices = {"AAA": pd.DataFrame({"Close": pd.Series(100.0, index=days)})}
    buys = pd.DataFrame([dict(ticker="AAA", owner="o1", filed=days[10], code="P", price=100.0, shares=10),
                         dict(ticker="AAA", owner="o2", filed=days[200], code="P", price=100.0, shares=10)])
    sells = pd.DataFrame([dict(ticker="AAA", owner="o9", filed=days[150], code="S", price=100.0, shares=10),
                          dict(ticker="AAA", owner="o9", filed=days[250], code="S", price=100.0, shares=10)])
    monkeypatch.setattr(ff, "_insider", lambda code="P": buys if code == "P" else sells)
    out = ff.insider_clean(prices, buyers=1, quiet=180)["AAA"]
    assert out.loc[days[10]] == 1 and out.sum() == 1        # day 200: a sale 50 sessions before; day 250's is later
    assert ff.insider_clean(prices, buyers=1, quiet=30)["AAA"].loc[days[200]] == 1
    assert ff.insider_clean(prices, buyers=2, quiet=30)["AAA"].sum() == 0


def test_insider_repeat_fires_on_the_same_owners_second_buy(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=200)
    prices = {"AAA": pd.DataFrame({"Close": pd.Series(100.0, index=days)})}
    t = pd.DataFrame([dict(ticker="AAA", owner="o1", filed=days[10], code="P", price=100.0, shares=10),
                      dict(ticker="AAA", owner="o2", filed=days[15], code="P", price=100.0, shares=10),
                      dict(ticker="AAA", owner="o1", filed=days[30], code="P", price=100.0, shares=10),
                      dict(ticker="AAA", owner="o2", filed=days[150], code="P", price=100.0, shares=10)])
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    out = ff.insider_repeat(prices, buys=2, window=60)["AAA"]
    assert out.loc[days[30]] == 1 and out.sum() == 1         # o1 again 20 sessions later; o2's second is too late
    assert ff.insider_repeat(prices, buys=2, window=20)["AAA"].sum() == 0
    assert ff.insider_repeat(prices, buys=3, window=60)["AAA"].sum() == 0


def test_insider_track_record_counts_only_past_buys_whose_outcome_is_already_known(monkeypatch):
    """2026-12-10: an insider whose earlier purchases worked (the stock higher 60 sessions later) buys
    again. An earlier buy counts only once its 60 sessions have passed by the signal day."""
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=400)
    i = np.arange(len(days))
    prices = {"UP": pd.DataFrame({"Close": pd.Series(100.0 + i, index=days)}),
              "DOWN": pd.DataFrame({"Close": pd.Series(100.0 - 0.1 * i, index=days)}),
              "NEW": pd.DataFrame({"Close": pd.Series(50.0, index=days)})}
    buy = lambda o, a, k: dict(ticker=a, owner=o, filed=days[k], code="P", price=1.0, shares=1)  # noqa: E731
    t = pd.DataFrame([buy("good", "UP", 10), buy("good", "UP", 20), buy("good", "NEW", 100),     # 2 known wins
                      buy("bad", "DOWN", 10), buy("bad", "DOWN", 20), buy("bad", "NEW", 230),    # 2 known losses
                      buy("early", "UP", 10), buy("early", "UP", 20), buy("early", "NEW", 75)])  # 1 known by day 75
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    out = ff.insider_track_record(prices, past=2, hit=0.67)
    assert list(out["NEW"].index[out["NEW"] == 1]) == [days[100]]
    assert out["UP"].sum() == 0 and out["DOWN"].sum() == 0
    part = ff.insider_track_record({a: df.iloc[:101] for a, df in prices.items()}, past=2, hit=0.67)
    assert part["NEW"].iloc[100] == 1 and part["NEW"].sum() == 1  # known on the day itself
    assert ff.insider_track_record(prices, past=3, hit=0.67)["NEW"].sum() == 0
    assert "insider_track_record" in ff.WIDE_FAMILIES


def test_insider_tax_loss_keeps_december_buys_in_the_years_big_losers_from_past_closes(monkeypatch):
    """2026-12-11: insider buys from 15 Nov to 31 Dec in a stock down at least `drop` since the last close
    of the previous year (closes up to the signal day). A July buy, or a December buy in a stock that is
    not down, is left out; later closes change nothing."""
    from algo import finder_families as ff

    days = pd.bdate_range("2021-12-01", "2023-01-31")
    loser = pd.Series(100.0, index=days)
    loser[days >= "2022-01-03"] = np.linspace(100.0, 55.0, int((days >= "2022-01-03").sum()))
    prices = {"LOSER": pd.DataFrame({"Close": loser}), "FLAT": pd.DataFrame({"Close": pd.Series(100.0, index=days)})}
    on = {pd.Timestamp("2022-07-15"), pd.Timestamp("2022-12-12")}
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series(p[a].index.isin(on).astype(int), p[a].index) for a in p})
    out = ff.insider_tax_loss(prices, buyers=1, drop=0.25)
    assert list(out["LOSER"].index[out["LOSER"] == 1]) == [pd.Timestamp("2022-12-12")]
    assert out["FLAT"].sum() == 0
    part = ff.insider_tax_loss({a: df.loc[:"2022-12-12"] for a, df in prices.items()}, buyers=1, drop=0.25)
    assert part["LOSER"].loc["2022-12-12"] == 1 and part["LOSER"].sum() == 1
    assert ff.insider_tax_loss(prices, buyers=1, drop=0.6)["LOSER"].sum() == 0
    assert "insider_tax_loss" in ff.WIDE_FAMILIES


def test_short_retreat_fires_the_session_after_the_drop_is_published_and_once_per_month(monkeypatch):
    """2026-12-12: short sellers pulling back: the 5-day short share of volume falls to `ratio` of its
    60-day average. FINRA publishes a day's file that evening, so the signal comes one session later;
    one signal per 30 days; later data change nothing before."""
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2022-01-03", periods=200)
    prices = {a: pd.DataFrame({"Close": pd.Series(50.0, index=days)}) for a in ["DROP", "FLAT"]}
    share = pd.DataFrame({"DROP": 0.5, "FLAT": 0.5}, index=days)
    share.loc[days[120]:, "DROP"] = 0.2                                      # shorts leave from day 120
    monkeypatch.setattr(wide, "load_short_volume", lambda: share)
    out = ff.short_retreat(prices, ratio=0.6)
    hits = list(out["DROP"].index[out["DROP"] == 1])
    # 5-day mean of the published shares <= 0.6 x their 60-day mean first on day 123 (published 120-122 + 2 old)
    first = hits[0]
    assert first > days[120] and out["FLAT"].sum() == 0
    s5 = share["DROP"].shift(1).rolling(5).mean(); s60 = share["DROP"].shift(1).rolling(60).mean()
    assert first == (s5 <= 0.6 * s60).idxmax()
    assert all((b - a).days > 30 for a, b in zip(hits, hits[1:]))
    part = ff.short_retreat({a: df.loc[:first] for a, df in prices.items()}, ratio=0.6)
    assert part["DROP"].loc[first] == 1 and part["DROP"].sum() == 1
    assert "short_retreat" in ff.WIDE_FAMILIES


def test_insider_near_high_keeps_buys_within_reach_of_the_52_week_high_from_past_closes(monkeypatch):
    """2026-12-13: insider buys while the stock trades within `within` of its 52-week high (closes up to
    the signal day). A buy far below the high is left out; later closes change nothing."""
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=400)
    up = pd.Series(np.linspace(50.0, 100.0, 400), index=days)
    up.iloc[300:] = np.linspace(100.0, 70.0, 100)                            # falls 30% after day 300
    prices = {"AAA": pd.DataFrame({"Close": up})}
    on = {days[290], days[380]}                                              # near the high / 25% below
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series(p[a].index.isin(on).astype(int), p[a].index) for a in p})
    out = ff.insider_near_high(prices, buyers=1, within=0.05)
    assert list(out["AAA"].index[out["AAA"] == 1]) == [days[290]]
    part = ff.insider_near_high({"AAA": prices["AAA"].iloc[:291]}, buyers=1, within=0.05)
    assert part["AAA"].iloc[290] == 1 and part["AAA"].sum() == 1
    assert ff.insider_near_high(prices, buyers=1, within=0.3)["AAA"].sum() == 2
    assert "insider_near_high" in ff.WIDE_FAMILIES


def test_insider_track_low_short_keeps_record_buys_where_short_sellers_stay_away(monkeypatch):
    """2026-12-14: insider_track_record's signals, kept when the 20-day short share of volume (FINRA,
    published that evening, used from the next session) ranks in the lowest `max_rank` of the universe.
    Later data change nothing before."""
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2022-01-03", periods=120)
    names = ["LOW", "HIGH", "MID"]
    prices = {a: pd.DataFrame({"Close": pd.Series(50.0, index=days)}) for a in names}
    on = days[80]
    monkeypatch.setattr(ff, "insider_track_record", lambda p, past, hit: {
        a: pd.Series((p[a].index == on).astype(int), p[a].index) for a in p})
    share = pd.DataFrame({"LOW": 0.2, "HIGH": 0.6, "MID": 0.4}, index=days)
    share.loc[on, "LOW"] = 0.9                          # the signal day's own file: published after the close
    monkeypatch.setattr(wide, "load_short_volume", lambda: share)
    out = ff.insider_track_low_short(prices, past=1, max_rank=0.34)
    assert out["LOW"].loc[on] == 1 and out["LOW"].sum() == 1
    assert out["HIGH"].sum() == 0 and out["MID"].sum() == 0
    part = ff.insider_track_low_short({a: df.loc[:on] for a, df in prices.items()}, past=1, max_rank=0.34)
    assert part["LOW"].loc[on] == 1
    assert "insider_track_low_short" in ff.WIDE_FAMILIES


def test_insider_market_stress_needs_a_falling_market_up_to_that_day(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=80)
    fall = pd.Series(100.0, index=days)
    fall.iloc[30:] = 90.0                                    # every stock -10% from day 30
    prices = {a: pd.DataFrame({"Close": fall.copy()}) for a in ("AAA", "BBB", "CCC")}
    t = pd.DataFrame([dict(ticker="AAA", owner="o1", filed=days[25], code="P", price=100.0, shares=10),
                      dict(ticker="BBB", owner="o2", filed=days[35], code="P", price=90.0, shares=10)])
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    out = ff.insider_market_stress(prices, buyers=1, drop=0.05)
    assert out["AAA"].sum() == 0                             # the fall came after AAA's buy
    assert out["BBB"].loc[days[35]] == 1 and out["BBB"].sum() == 1
    assert ff.insider_market_stress(prices, buyers=1, drop=0.15)["BBB"].sum() == 0


def test_insider_top_exec_filters_on_title_and_value(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=200)
    prices = {"AAA": pd.DataFrame({"Close": pd.Series(100.0, index=days)})}
    row = dict(ticker="AAA", code="P", price=100.0, shares=1000)
    t = pd.DataFrame([row | dict(owner="o1", filed=days[10], title="Director", value=900_000),
                      row | dict(owner="o2", filed=days[20], title="EVP, Chief Financial Officer", value=150_000),
                      row | dict(owner="o3", filed=days[150], title="President and CEO", value=60_000),
                      row | dict(owner="o3", filed=days[150], title="President and CEO", value=60_000)])
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    ceo = ff.insider_top_exec(prices, min_value=100_000, who="ceo")["AAA"]
    assert ceo.loc[days[150]] == 1 and ceo.sum() == 1        # two filings that day add up to 120k
    both = ff.insider_top_exec(prices, min_value=100_000, who="ceo_cfo")["AAA"]
    assert both.loc[days[20]] == 1 and both.loc[days[150]] == 1 and both.sum() == 2
    assert ff.insider_top_exec(prices, min_value=500_000, who="ceo_cfo")["AAA"].sum() == 0


def test_insider_consensus_counts_only_votes_already_fired(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=60)
    prices = {"AAA": pd.DataFrame({"Close": pd.Series(100.0, index=days)})}

    def one(i):
        return {"AAA": pd.Series((np.arange(60) == i).astype(int), days)}

    comp = {"fresh": one(10), "underwater": one(15), "top_exec": one(40),
            "clean": one(59), "after_earnings": {"AAA": pd.Series(0, days)}}
    monkeypatch.setattr(ff, "_insider_votes", lambda p: comp)
    out = ff.insider_consensus(prices, votes=2, window=10)["AAA"]
    assert out.loc[days[15]] == 1 and out.sum() == 1           # 10 and 15 agree; 40 is alone
    assert ff.insider_consensus(prices, votes=2, window=5)["AAA"].sum() == 0
    assert ff.insider_consensus(prices, votes=3, window=60)["AAA"].iloc[:40].sum() == 0


def test_insider_deep_value_needs_the_fall_before_the_buy(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=400)
    close = pd.Series(100.0, index=days)
    close.iloc[300:] = 60.0                                   # -40% from day 300
    prices = {"AAA": pd.DataFrame({"Close": close})}
    t = pd.DataFrame([dict(ticker="AAA", owner="o1", filed=days[250], code="P", price=100.0, shares=10),
                      dict(ticker="AAA", owner="o2", filed=days[350], code="P", price=60.0, shares=10)])
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    out = ff.insider_deep_value(prices, buyers=1, below=0.3)["AAA"]
    assert out.loc[days[350]] == 1 and out.sum() == 1
    assert ff.insider_deep_value(prices, buyers=1, below=0.5)["AAA"].sum() == 0


def test_insider_sector_laggard_compares_with_its_sector_up_to_that_day(monkeypatch):
    from algo import finder_families as ff
    from algo import wide

    days = pd.bdate_range("2021-01-04", periods=150)
    up = pd.Series(np.linspace(100, 130, 150), index=days)
    lag = up.copy()
    lag.iloc[100:] = up.iloc[100:] * 0.8                      # AAA falls 20% behind its peers from day 100
    prices = {"AAA": pd.DataFrame({"Close": lag}), "BBB": pd.DataFrame({"Close": up}),
              "CCC": pd.DataFrame({"Close": up.copy()})}
    t = pd.DataFrame([dict(ticker="AAA", owner="o1", filed=days[80], code="P", price=100.0, shares=10),
                      dict(ticker="AAA", owner="o2", filed=days[120], code="P", price=100.0, shares=10)])
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    monkeypatch.setattr(wide, "sectors", lambda: {"AAA": "Tech", "BBB": "Tech", "CCC": "Tech"})
    out = ff.insider_sector_laggard(prices, buyers=1, lag=0.10)["AAA"]
    assert out.loc[days[120]] == 1 and out.sum() == 1        # day 80: not behind yet
    assert ff.insider_sector_laggard(prices, buyers=1, lag=0.30)["AAA"].sum() == 0


def test_insider_low_vol_ranks_volatility_known_that_day(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=150)
    rng = np.random.default_rng(0)
    calm = pd.Series(100 * np.cumprod(1 + rng.normal(0, 0.002, 150)), index=days)
    wild = pd.Series(100 * np.cumprod(1 + rng.normal(0, 0.03, 150)), index=days)
    prices = {"CALM": pd.DataFrame({"Close": calm}), "WILD": pd.DataFrame({"Close": wild}),
              "MID": pd.DataFrame({"Close": pd.Series(100 * np.cumprod(1 + rng.normal(0, 0.01, 150)), days)})}
    t = pd.DataFrame([dict(ticker=a, owner="o" + a, filed=days[100], code="P", price=100.0, shares=10)
                      for a in prices])
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    out = ff.insider_low_vol(prices, buyers=1, max_rank=0.4)
    assert out["CALM"].loc[days[100]] == 1 and out["WILD"].sum() == 0 and out["MID"].sum() == 0


def test_insider_high_short_uses_only_published_short_data(monkeypatch):
    """Same rule as insider_low_short, the other end of the ranking: day t reads ratios up to t-1."""
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2021-01-01", periods=60)
    prices = {a: pd.DataFrame({"Close": 10.0}, index=days) for a in ("AAA", "BBB", "CCC", "DDD")}
    sig_day = days[40]
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series((p[a].index == sig_day).astype(int), p[a].index) for a in p})
    base = pd.DataFrame({"AAA": 0.1, "BBB": 0.2, "CCC": 0.3, "DDD": 0.4}, index=days)
    monkeypatch.setattr(wide, "load_short_volume", lambda: base)
    a = ff.insider_high_short(prices, min_rank=0.75)
    moved = base.copy()
    moved.loc[sig_day:, "AAA"] = 9.0  # AAA heavily shorted from the signal day on: not known yet
    monkeypatch.setattr(wide, "load_short_volume", lambda: moved)
    b = ff.insider_high_short(prices, min_rank=0.75)
    assert a["DDD"].loc[sig_day] == 1 and a["AAA"].loc[sig_day] == 0
    assert all(a[k].equals(b[k]) for k in a)


def test_insider_momentum_ranks_past_returns_only(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=200)
    up = pd.Series(np.linspace(100, 200, 200), index=days)
    flat = pd.Series(100.0, index=days)
    late = flat.copy()
    late.iloc[151:] = 300.0                                   # jumps after the signal day
    prices = {"UP": pd.DataFrame({"Close": up}), "FLAT": pd.DataFrame({"Close": flat}),
              "LATE": pd.DataFrame({"Close": late})}
    t = pd.DataFrame([dict(ticker=a, owner="o" + a, filed=days[150], code="P", price=100.0, shares=10)
                      for a in prices])
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    out = ff.insider_momentum(prices, buyers=1, min_rank=0.9)
    assert out["UP"].loc[days[150]] == 1 and out["LATE"].sum() == 0 and out["FLAT"].sum() == 0


def test_insider_turn_waits_for_the_close_back_above_its_average(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=200)
    close = pd.Series(100.0, index=days)
    close.iloc[60:110] = np.linspace(99, 80, 50)              # falling: the insider buys on day 100
    close.iloc[110:] = 90.0                                   # day 110: back above the 20-day average
    prices = {"AAA": pd.DataFrame({"Close": close})}
    t = pd.DataFrame([dict(ticker="AAA", owner="o1", filed=days[100], code="P", price=81.0, shares=10)])
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    out = ff.insider_turn(prices, buyers=1, window=20)["AAA"]
    assert out.loc[days[110]] == 1 and out.sum() == 1
    assert ff.insider_turn(prices, buyers=1, window=5)["AAA"].sum() == 0    # the turn came too late
    later = close.copy()
    later.iloc[111:] = 50.0                                   # what happens after the signal changes nothing
    out2 = ff.insider_turn({"AAA": pd.DataFrame({"Close": later})}, buyers=1, window=20)["AAA"]
    assert out2.loc[days[110]] == 1 and out2.sum() == 1
    up = pd.Series(np.linspace(100, 150, 200), index=days)    # a cluster in a rising stock: not weakness
    assert ff.insider_turn({"AAA": pd.DataFrame({"Close": up})}, buyers=1, window=20)["AAA"].sum() == 0


def test_insider_accumulation_needs_a_heavy_up_day_after_the_buy(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2021-01-04", periods=120)
    close = pd.Series(100.0, index=days)
    vol = pd.Series(1000.0, index=days)
    close.iloc[85:] = 103.0                                   # day 85: up on 3x the usual volume
    vol.iloc[85] = 3000.0
    vol.iloc[70] = 5000.0                                     # heavy day before the buy: does not count
    prices = {"AAA": pd.DataFrame({"Close": close, "Volume": vol})}
    t = pd.DataFrame([dict(ticker="AAA", owner="o1", filed=days[80], code="P", price=100.0, shares=10)])
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    out = ff.insider_accumulation(prices, buyers=1, volume=2.0)["AAA"]
    assert out.loc[days[85]] == 1 and out.sum() == 1
    assert ff.insider_accumulation(prices, buyers=1, volume=3.5)["AAA"].sum() == 0
    later = vol.copy()
    later.iloc[86:] = 100_000.0                               # future volume does not move the signal
    out2 = ff.insider_accumulation({"AAA": pd.DataFrame({"Close": close, "Volume": later})}, buyers=1,
                                   volume=2.0)["AAA"]
    assert out2.loc[days[85]] == 1 and out2.sum() == 1


def test_liquidity_sweep_needs_the_close_back_inside():
    from algo.finder_families import liquidity_sweep

    idx = pd.date_range("2025-01-02 14:00", periods=40, freq="h")
    df = pd.DataFrame({"Open": 100.0, "High": 101.0, "Low": 99.0, "Close": 100.0, "Volume": 1.0}, index=idx)
    df.iloc[20, df.columns.get_loc("Low")] = 97.0             # sweeps the 7-bar low (99), closes at 100
    df.iloc[30, df.columns.get_loc("Low")] = 97.0             # breaks the low and stays below: no signal
    df.iloc[30, df.columns.get_loc("Close")] = 98.0
    df.iloc[25, df.columns.get_loc("High")] = 103.0           # sweeps the highs, closes back at 100: sell
    s = liquidity_sweep({"X": df}, n=7)["X"]
    assert s.iloc[20] == 1 and s.iloc[25] == -1 and s.iloc[30] == 0
    assert set(s.iloc[:20]) == {0}


def test_insider_opportunistic_skips_the_yearly_routine_buyer(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2019-01-01", "2023-12-29")
    prices = {"AAA": pd.DataFrame({"Close": pd.Series(100.0, index=days)})}
    rows = [dict(ticker="AAA", owner="routine", filed=pd.Timestamp(f"{y}-03-10"), code="P", price=1.0, shares=1)
            for y in (2019, 2020, 2021, 2022)]              # every March: a plan, not news
    rows.append(dict(ticker="AAA", owner="fresh", filed=pd.Timestamp("2022-08-15"), code="P", price=1.0, shares=1))
    monkeypatch.setattr(ff, "_insider", lambda code="P": pd.DataFrame(rows))
    out = ff.insider_opportunistic(prices, buyers=1, years=2)["AAA"]
    hits = set(out.index[out == 1].strftime("%Y-%m-%d"))
    # 2019 and 2020 March buys have no 2-year history yet (opportunistic); 2021 and 2022 are routine
    assert hits == {"2019-03-11", "2020-03-10", "2022-08-15"}


def test_overnight_momentum_uses_past_opens_and_closes_only():
    from algo.finder_families import overnight_momentum

    days = pd.bdate_range("2024-01-01", periods=80)
    flat = pd.Series(100.0, index=days)
    gaps = pd.DataFrame({"Open": flat * 1.0, "Close": flat})
    up = gaps.copy()
    up["Open"] = np.r_[100.0, [101.0] * 79]               # opens 1% above the previous close every day
    up["Close"] = 100.0
    prices = {"UP": up, "FLAT": gaps, "F2": gaps.copy(), "F3": gaps.copy()}
    full = overnight_momentum(prices, lookback=20, top=0.25)
    assert full["UP"].sum() > 0 and full["FLAT"].sum() == 0
    part = overnight_momentum({a: df.iloc[:60] for a, df in prices.items()}, lookback=20, top=0.25)
    assert (full["UP"].iloc[:60] == part["UP"]).all()


def test_insider_opportunistic_low_short_reads_published_short_data_only(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2021-01-01", periods=60)
    prices = {a: pd.DataFrame({"Close": 10.0}, index=days) for a in ("AAA", "BBB", "CCC", "DDD")}
    sig_day = days[40]
    monkeypatch.setattr(ff, "insider_opportunistic", lambda p, buyers, years: {
        a: pd.Series((p[a].index == sig_day).astype(int), p[a].index) for a in p})
    base = pd.DataFrame({"AAA": 0.1, "BBB": 0.2, "CCC": 0.3, "DDD": 0.4}, index=days)
    monkeypatch.setattr(wide, "load_short_volume", lambda: base)
    a = ff.insider_opportunistic_low_short(prices, max_rank=0.25)
    moved = base.copy()
    moved.loc[sig_day:, "AAA"] = 9.0  # AAA heavily shorted from the signal day on: not known yet
    monkeypatch.setattr(wide, "load_short_volume", lambda: moved)
    b = ff.insider_opportunistic_low_short(prices, max_rank=0.25)
    assert a["AAA"].loc[sig_day] == 1 and a["DDD"].loc[sig_day] == 0
    assert all(a[k].equals(b[k]) for k in a)


def test_insider_opportunistic_exec_keeps_the_boss_breaking_the_habit(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2019-01-01", "2023-12-29")
    prices = {"AAA": pd.DataFrame({"Close": pd.Series(100.0, index=days)})}
    row = lambda owner, title, d: dict(ticker="AAA", owner=owner, title=title, filed=pd.Timestamp(d),  # noqa: E731
                                       code="P", price=1.0, shares=1)
    rows = [row("ceo", "Chief Executive Officer", f"{y}-03-10") for y in (2019, 2020, 2021)]  # yearly plan
    rows += [row("ceo", "Chief Executive Officer", "2022-08-15"),                              # breaks it
             row("dir", "Director", "2022-09-15")]                                             # not the boss
    monkeypatch.setattr(ff, "_insider", lambda code="P": pd.DataFrame(rows))
    out = ff.insider_opportunistic_exec(prices, who="ceo", years=1)["AAA"]
    assert set(out.index[out == 1].strftime("%Y-%m-%d")) == {"2019-03-11", "2022-08-15"}


def test_insider_opportunistic_wave_counts_earlier_buys_of_the_same_sector_only(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2022-01-03", periods=60)
    prices = {a: pd.DataFrame({"Close": 10.0}, index=days) for a in ("A1", "A2", "A3", "B1")}
    on = {"A1": days[10], "A2": days[15], "A3": days[20], "B1": days[12]}
    monkeypatch.setattr(ff, "insider_opportunistic", lambda p, buyers, years: {
        a: pd.Series((p[a].index == on[a]).astype(int), p[a].index) for a in p})
    monkeypatch.setattr(wide, "sectors", lambda: {"A1": "Ind", "A2": "Ind", "A3": "Ind", "B1": "Tech"})
    out = ff.insider_opportunistic_wave(prices, companies=3, window=30)
    assert out["A3"].loc[days[20]] == 1                       # the third company of the wave
    assert out["A1"].sum() == 0 and out["A2"].sum() == 0      # A3's later buy is not known then
    assert out["B1"].sum() == 0                               # another sector does not count


def test_momentum_low_short_reads_published_short_data_only(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2021-01-01", periods=60)
    prices = {a: pd.DataFrame({"Close": 10.0}, index=days) for a in ("AAA", "BBB", "CCC", "DDD")}
    sig_day = days[40]
    monkeypatch.setattr(ff, "momentum_12_1", lambda p, top: {
        a: pd.Series((p[a].index == sig_day).astype(int), p[a].index) for a in p})
    base = pd.DataFrame({"AAA": 0.1, "BBB": 0.2, "CCC": 0.3, "DDD": 0.4}, index=days)
    monkeypatch.setattr(wide, "load_short_volume", lambda: base)
    a = ff.momentum_low_short(prices, top=0.1, max_rank=0.25)
    moved = base.copy()
    moved.loc[sig_day:, "AAA"] = 9.0  # AAA heavily shorted from the signal day on: not known yet
    monkeypatch.setattr(wide, "load_short_volume", lambda: moved)
    b = ff.momentum_low_short(prices, top=0.1, max_rank=0.25)
    assert a["AAA"].loc[sig_day] == 1 and a["DDD"].loc[sig_day] == 0
    assert all(a[k].equals(b[k]) for k in a)


def test_insider_wave_low_short_reads_published_short_data_only(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2021-01-01", periods=60)
    prices = {a: pd.DataFrame({"Close": 10.0}, index=days) for a in ("AAA", "BBB", "CCC", "DDD")}
    sig_day = days[40]
    monkeypatch.setattr(ff, "insider_sector_wave", lambda p, buyers, companies: {
        a: pd.Series((p[a].index == sig_day).astype(int), p[a].index) for a in p})
    base = pd.DataFrame({"AAA": 0.1, "BBB": 0.2, "CCC": 0.3, "DDD": 0.4}, index=days)
    monkeypatch.setattr(wide, "load_short_volume", lambda: base)
    a = ff.insider_wave_low_short(prices, companies=3, max_rank=0.25)
    moved = base.copy()
    moved.loc[sig_day:, "AAA"] = 9.0  # AAA heavily shorted from the signal day on: not known yet
    monkeypatch.setattr(wide, "load_short_volume", lambda: moved)
    b = ff.insider_wave_low_short(prices, companies=3, max_rank=0.25)
    assert a["AAA"].loc[sig_day] == 1 and a["DDD"].loc[sig_day] == 0
    assert all(a[k].equals(b[k]) for k in a)


def test_insider_stress_low_short_reads_published_short_data_only(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2021-01-01", periods=60)
    prices = {a: pd.DataFrame({"Close": 10.0}, index=days) for a in ("AAA", "BBB", "CCC", "DDD")}
    sig_day = days[40]
    monkeypatch.setattr(ff, "insider_sector_stress", lambda p, buyers, drop: {
        a: pd.Series((p[a].index == sig_day).astype(int), p[a].index) for a in p})
    base = pd.DataFrame({"AAA": 0.1, "BBB": 0.2, "CCC": 0.3, "DDD": 0.4}, index=days)
    monkeypatch.setattr(wide, "load_short_volume", lambda: base)
    a = ff.insider_stress_low_short(prices, drop=0.1, max_rank=0.25)
    moved = base.copy()
    moved.loc[sig_day:, "AAA"] = 9.0  # AAA heavily shorted from the signal day on: not known yet
    monkeypatch.setattr(wide, "load_short_volume", lambda: moved)
    b = ff.insider_stress_low_short(prices, drop=0.1, max_rank=0.25)
    assert a["AAA"].loc[sig_day] == 1 and a["DDD"].loc[sig_day] == 0
    assert all(a[k].equals(b[k]) for k in a)


def test_sector_reversal_buys_the_drop_against_its_sector_on_fridays_with_past_closes_only(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=60)
    f = max(i for i, d in enumerate(days) if d.dayofweek == 4 and i < 55)
    drop = pd.Series(100.0, index=days)
    drop.iloc[f - 4:] = np.linspace(98, 90, 5).tolist() + [90.0] * (len(days) - f - 1)
    flat = pd.Series(100.0, index=days)
    prices = {"I1": pd.DataFrame({"Close": drop}), "I2": pd.DataFrame({"Close": flat}),
              "T1": pd.DataFrame({"Close": drop}), "T2": pd.DataFrame({"Close": drop * 1.0})}
    monkeypatch.setattr(wide, "sectors", lambda: {"I1": "Ind", "I2": "Ind", "T1": "Tech", "T2": "Tech"})
    full = ff.sector_reversal(prices, lookback=5, bottom=0.25)
    # I1 fell 10% while its sector's median fell 5%; T1 fell as much as its whole sector: no signal
    assert full["I1"].loc[days[f]] == 1 and full["I1"].sum() == 1
    assert full["T1"].sum() == 0 and full["I2"].sum() == 0
    part = ff.sector_reversal({a: df.iloc[:f + 1] for a, df in prices.items()}, lookback=5, bottom=0.25)
    assert all((full[a].iloc[:f + 1] == part[a]).all() for a in prices)


def test_sector_washout_buys_the_fallen_sector_on_its_first_bounce_with_past_closes_only(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=120)
    fall = np.r_[np.full(30, 100.0), np.linspace(100, 75, 60), np.linspace(75, 75, 10), np.linspace(75.5, 80, 20)]
    prices = {"I1": pd.DataFrame({"Close": pd.Series(fall, index=days)}),
              "I2": pd.DataFrame({"Close": pd.Series(fall * 1.02, index=days)}),
              "T1": pd.DataFrame({"Close": pd.Series(100.0 + np.sin(np.arange(120)), index=days)})}
    monkeypatch.setattr(wide, "sectors", lambda: {"I1": "Ind", "I2": "Ind", "T1": "Tech"})
    full = ff.sector_washout(prices, drop=0.15, bounce=5)
    hit = full["I1"].index[full["I1"] == 1]
    assert len(hit) == 1 and hit[0] == days[100] and full["I2"].loc[hit[0]] == 1 and full["T1"].sum() == 0
    cut = days.get_loc(hit[0]) + 1
    part = ff.sector_washout({a: df.iloc[:cut] for a, df in prices.items()}, drop=0.15, bounce=5)
    assert all((full[a].iloc[:cut] == part[a]).all() for a in prices)


def test_insider_stress_leader_keeps_the_stocks_ahead_of_their_sector(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=100)
    t = np.arange(100)
    prices = {"LEAD": pd.DataFrame({"Close": pd.Series(100 - 0.05 * t, index=days)}),
              "LAG": pd.DataFrame({"Close": pd.Series(100 - 0.3 * t, index=days)}),
              "MID": pd.DataFrame({"Close": pd.Series(100 - 0.2 * t, index=days)})}
    on = days[90]
    monkeypatch.setattr(ff, "insider_sector_stress", lambda p, buyers, drop: {
        a: pd.Series((p[a].index == on).astype(int), p[a].index) for a in p})
    monkeypatch.setattr(wide, "sectors", lambda: {"LEAD": "Ind", "LAG": "Ind", "MID": "Ind"})
    out = ff.insider_stress_leader(prices, drop=0.1, lead=0.0)
    assert out["LEAD"].loc[on] == 1 and out["LAG"].sum() == 0 and out["MID"].sum() == 0
    part = ff.insider_stress_leader({a: df.iloc[:91] for a, df in prices.items()}, drop=0.1, lead=0.0)
    assert all((out[a].iloc[:91] == part[a]).all() for a in prices)


def test_insider_calm_low_short_reads_published_short_data_only(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2021-01-01", periods=60)
    prices = {a: pd.DataFrame({"Close": 10.0}, index=days) for a in ("AAA", "BBB", "CCC", "DDD")}
    sig_day = days[40]
    monkeypatch.setattr(ff, "insider_low_vol", lambda p, buyers, max_rank: {
        a: pd.Series((p[a].index == sig_day).astype(int), p[a].index) for a in p})
    base = pd.DataFrame({"AAA": 0.1, "BBB": 0.2, "CCC": 0.3, "DDD": 0.4}, index=days)
    monkeypatch.setattr(wide, "load_short_volume", lambda: base)
    a = ff.insider_calm_low_short(prices, max_vol=0.3, max_rank=0.25)
    moved = base.copy()
    moved.loc[sig_day:, "AAA"] = 9.0  # AAA heavily shorted from the signal day on: not known yet
    monkeypatch.setattr(wide, "load_short_volume", lambda: moved)
    b = ff.insider_calm_low_short(prices, max_vol=0.3, max_rank=0.25)
    assert a["AAA"].loc[sig_day] == 1 and a["DDD"].loc[sig_day] == 0
    assert all(a[k].equals(b[k]) for k in a)


def test_low_vol_monthly_buys_calm_uptrending_stocks_at_month_ends_with_past_closes_only():
    from algo.finder_families import low_vol_monthly

    days = pd.bdate_range("2023-01-02", periods=320)
    t = np.arange(320)
    rng = np.random.default_rng(0)
    prices = {"CALM": pd.DataFrame({"Close": pd.Series(100 * 1.001 ** t * (1 + 0.001 * np.sin(t)), index=days)}),
              "JUMPY": pd.DataFrame({"Close": pd.Series(100 * np.exp(np.cumsum(rng.normal(0.001, 0.03, 320))),
                                                        index=days)}),
              "CALM_DOWN": pd.DataFrame({"Close": pd.Series(100 * 0.999 ** t * (1 + 0.002 * np.sin(t)), index=days)})}
    full = low_vol_monthly(prices, bottom=0.5, trend=200)
    hits = full["CALM"].index[full["CALM"] == 1]
    assert len(hits) >= 3 and all(d.to_period("M") != (d + pd.offsets.BDay(1)).to_period("M")
                                  for d in hits if d != days[-1])  # the last day counts as a month end
    assert full["JUMPY"].sum() == 0 and full["CALM_DOWN"].sum() == 0
    part = low_vol_monthly({a: df.iloc[:300] for a, df in prices.items()}, bottom=0.5, trend=200)
    assert all((full[a].iloc[:299] == part[a].iloc[:299]).all() for a in prices)


def test_insider_calm_fresh_keeps_calm_stocks_with_past_closes_only(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=120)
    t = np.arange(120)
    rng = np.random.default_rng(1)
    prices = {"CALM": pd.DataFrame({"Close": pd.Series(100 + 0.1 * np.sin(t), index=days)}),
              "WILD": pd.DataFrame({"Close": pd.Series(100 * np.exp(np.cumsum(rng.normal(0, 0.04, 120))), index=days)})}
    on = days[100]
    monkeypatch.setattr(ff, "insider_fresh", lambda p, buyers, gap: {
        a: pd.Series((p[a].index == on).astype(int), p[a].index) for a in p})
    out = ff.insider_calm_fresh(prices, gap=365, max_vol=0.5)
    assert out["CALM"].loc[on] == 1 and out["WILD"].sum() == 0
    part = ff.insider_calm_fresh({a: df.iloc[:101] for a, df in prices.items()}, gap=365, max_vol=0.5)
    assert all((out[a].iloc[:101] == part[a]).all() for a in prices)


def test_turn_of_month_fires_before_each_month_end_with_past_closes_only():
    from algo.finder_families import turn_of_month

    days = pd.bdate_range("2023-01-02", periods=320)
    t = np.arange(320)
    rng = np.random.default_rng(2)
    prices = {"CALM": pd.DataFrame({"Close": pd.Series(100 * 1.001 ** t * (1 + 0.001 * np.sin(t)), index=days)}),
              "JUMPY": pd.DataFrame({"Close": pd.Series(100 * np.exp(np.cumsum(rng.normal(0.001, 0.03, 320))),
                                                        index=days)})}
    full = turn_of_month(prices, days_before=1, max_vol=0.5)
    hits = full["CALM"].index[full["CALM"] == 1]
    last = days.to_series().groupby(days.to_period("M")).max()
    assert len(hits) >= 3 and all(days[days.get_loc(d) + 1] == last[d.to_period("M")] for d in hits[:-1])
    assert full["JUMPY"].sum() == 0
    cut = days.get_loc(last[days[299].to_period("M")]) + 1     # up to a completed month: the same signals
    part = turn_of_month({a: df.iloc[:cut] for a, df in prices.items()}, days_before=1, max_vol=0.5)
    assert all((full[a].iloc[:cut] == part[a]).all() for a in prices)


def test_insider_filing_lag_splits_prompt_and_late_filings_known_on_the_filing_day(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=60)
    prices = {a: pd.DataFrame({"Close": 10.0}, index=days) for a in ("FAST", "SLOW")}
    t = pd.DataFrame({"ticker": ["FAST", "SLOW"], "owner": [1, 2],
                      "traded": [days[20], days[20]], "filed": [days[21], days[26]]})  # 1 and 6 days late
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    prompt = ff.insider_filing_lag(prices, mode="prompt", buyers=1)
    late = ff.insider_filing_lag(prices, mode="late", buyers=1)
    assert prompt["FAST"].loc[days[21]] == 1 and prompt["SLOW"].sum() == 0
    assert late["SLOW"].loc[days[26]] == 1 and late["FAST"].sum() == 0  # signalled when filed, not traded
    assert late["SLOW"].loc[:days[25]].sum() == 0


def test_stress_calm_leaders_buys_calm_uptrending_stocks_on_the_first_sell_off_day():
    from algo.finder_families import stress_calm_leaders

    days = pd.bdate_range("2023-01-02", periods=300)
    t = np.arange(300)
    calm = 100 * 1.001 ** t * (1 + 0.001 * np.sin(t))
    shock = np.ones(300)
    shock[280:] = 0.92                                         # an 8% market drop on day 280, then flat
    rng = np.random.default_rng(3)
    prices = {"CALM": pd.DataFrame({"Close": pd.Series(calm * np.where(t >= 280, 0.99, 1.0), index=days)}),
              "MKT1": pd.DataFrame({"Close": pd.Series(100 * np.exp(np.cumsum(rng.normal(0, 0.003, 300))) * shock,
                                                       index=days)}),
              "MKT2": pd.DataFrame({"Close": pd.Series(100 * np.exp(np.cumsum(rng.normal(0, 0.003, 300))) * shock,
                                                       index=days)})}
    full = stress_calm_leaders(prices, drop=0.05, max_vol=0.4)
    hits = full["CALM"].index[full["CALM"] == 1]
    assert days[280] in hits and full["CALM"].loc[days[281]:days[284]].sum() == 0   # once per sell-off
    part = stress_calm_leaders({a: df.iloc[:281] for a, df in prices.items()}, drop=0.05, max_vol=0.4)
    assert all((full[a].iloc[:281] == part[a]).all() for a in prices)


def test_insider_union_joins_its_parts_once_per_gap(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=200)
    prices = {"AAA": pd.DataFrame({"Close": 10.0}, index=days)}
    on = {"insider_low_short": [10], "insider_calm_fresh": [30, 150], "insider_low_vol": [40], "insider_sector_stress": [180]}

    def fake(name):
        return lambda p, **k: {a: pd.Series(np.isin(np.arange(len(df)), on[name]).astype(int), df.index)
                               for a, df in p.items()}

    for name in on:
        monkeypatch.setattr(ff, name, fake(name))
    two = ff.insider_union(prices, parts=2, gap=60)["AAA"]
    assert list(np.flatnonzero(two.to_numpy())) == [10, 150]          # 30 is within 60 sessions of 10
    four = ff.insider_union(prices, parts=4, gap=60)["AAA"]
    assert list(np.flatnonzero(four.to_numpy())) == [10, 150]          # 40 too close to 10, 180 to 150


def test_residual_momentum_uses_past_returns_only():
    from algo.finder_families import residual_momentum

    days = pd.bdate_range("2022-01-03", periods=420)
    rng = np.random.default_rng(4)
    mkt = rng.normal(0.0003, 0.01, 420)
    prices = {f"S{i}": pd.DataFrame({"Close": pd.Series(100 * np.exp(np.cumsum((0.5 + 0.3 * i) * mkt
                                                                               + rng.normal(0.0002 * (i - 3), 0.01, 420))),
                                                        index=days)}) for i in range(8)}
    full = residual_momentum(prices, top=0.25, lookback=252)
    assert sum(int(v.sum()) for v in full.values()) > 0
    part = residual_momentum({a: df.iloc[:400] for a, df in prices.items()}, top=0.25, lookback=252)
    assert all((full[a].iloc[:399] == part[a].iloc[:399]).all() for a in prices)  # day 400 counts as a month end


def test_sector_momentum_buys_the_strong_sector_and_uses_past_closes_only(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=320)
    up = pd.Series(100 * 1.002 ** np.arange(320), index=days)
    down = pd.Series(100 * 0.999 ** np.arange(320), index=days)
    prices = {"U1": pd.DataFrame({"Close": up}), "U2": pd.DataFrame({"Close": up * 1.1}),
              "D1": pd.DataFrame({"Close": down}), "D2": pd.DataFrame({"Close": down * 0.9})}
    monkeypatch.setattr(wide, "sectors", lambda: {"U1": "Tech", "U2": "Tech", "D1": "Energy", "D2": "Energy"})
    full = ff.sector_momentum(prices, top=1, ma=100)
    assert full["U1"].sum() > 0 and full["D1"].sum() == 0
    month_ends = full["U1"].index[full["U1"] == 1]
    assert all(d.month != (d + pd.offsets.BDay(1)).month for d in month_ends[:-1])  # month ends (+ the data's end)
    part = ff.sector_momentum({a: df.iloc[:280] for a, df in prices.items()}, top=1, ma=100)
    assert (full["U1"].iloc[:279] == part["U1"].iloc[:279]).all()


def test_insider_sector_stress_needs_the_sector_down_before_the_signal(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=120)
    fall = pd.Series(np.r_[[100.0] * 40, np.linspace(100, 80, 80)], index=days)   # the sector falls from day 40
    flat = pd.Series(100.0, index=days)
    prices = {"S1": pd.DataFrame({"Close": fall}), "S2": pd.DataFrame({"Close": fall * 1.01}),
              "T1": pd.DataFrame({"Close": flat}), "T2": pd.DataFrame({"Close": flat})}
    on = {"S1": days[50], "S2": days[110], "T1": days[110], "T2": days[60]}
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series((p[a].index == on[a]).astype(int), p[a].index) for a in p})
    monkeypatch.setattr(wide, "sectors", lambda: {"S1": "Ind", "S2": "Ind", "T1": "Tech", "T2": "Tech"})
    out = ff.insider_sector_stress(prices, buyers=1, drop=0.10)
    assert out["S2"].loc[days[110]] == 1          # sector down about 20% over 60 sessions
    assert out["S1"].sum() == 0                   # day 50: down only ~2.5% so far
    assert out["T1"].sum() == 0 and out["T2"].sum() == 0
    part = ff.insider_sector_stress({a: df.iloc[:111] for a, df in prices.items()}, buyers=1, drop=0.10)
    assert part["S2"].loc[days[110]] == 1         # the same with no later prices


def test_momentum_low_vol_keeps_the_steady_winner_and_past_closes_only():
    from algo.finder_families import momentum_low_vol

    days = pd.bdate_range("2024-01-01", periods=320)
    t = np.arange(320)
    steady = pd.Series(100 * 1.002 ** t, index=days)
    jumpy = pd.Series(100 * 1.002 ** t * (1 + 0.05 * np.sin(t)), index=days)
    prices = {"STEADY": pd.DataFrame({"Close": steady}), "JUMPY": pd.DataFrame({"Close": jumpy * 1.3}),
              "FLAT1": pd.DataFrame({"Close": pd.Series(100.0, index=days)}),
              "FLAT2": pd.DataFrame({"Close": pd.Series(100.0, index=days) * (1 + 0.04 * np.sin(t))})}
    full = momentum_low_vol(prices, top=0.5, max_vol=0.5)
    assert full["STEADY"].sum() > 0 and full["JUMPY"].sum() == 0
    part = momentum_low_vol({a: df.iloc[:280] for a, df in prices.items()}, top=0.5, max_vol=0.5)
    assert (full["STEADY"].iloc[:279] == part["STEADY"].iloc[:279]).all()


def test_insider_wave_stress_needs_the_sector_down_before_the_wave(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=120)
    fall = pd.Series(np.r_[[100.0] * 40, np.linspace(100, 80, 80)], index=days)
    prices = {"S1": pd.DataFrame({"Close": fall}), "S2": pd.DataFrame({"Close": fall * 1.01}),
              "T1": pd.DataFrame({"Close": pd.Series(100.0, index=days)})}
    on = {"S1": days[50], "S2": days[110], "T1": days[110]}
    monkeypatch.setattr(ff, "insider_sector_wave", lambda p, buyers, companies: {
        a: pd.Series((p[a].index == on[a]).astype(int), p[a].index) for a in p})
    monkeypatch.setattr(wide, "sectors", lambda: {"S1": "Ind", "S2": "Ind", "T1": "Tech"})
    out = ff.insider_wave_stress(prices, companies=3, drop=0.10)
    assert out["S2"].loc[days[110]] == 1 and out["S1"].sum() == 0 and out["T1"].sum() == 0
    part = ff.insider_wave_stress({a: df.iloc[:111] for a, df in prices.items()}, companies=3, drop=0.10)
    assert part["S2"].loc[days[110]] == 1


def test_momentum_pullback_buys_a_winner_s_dip_on_fridays_with_past_closes_only():
    from algo.finder_families import momentum_pullback

    days = pd.bdate_range("2024-01-01", periods=320)
    t = np.arange(320)
    win = 100 * 1.003 ** t
    win[-8:-3] *= 0.93                                          # a dip in the last weeks
    prices = {"WIN": pd.DataFrame({"Close": pd.Series(win, index=days)}),
              "LOSE": pd.DataFrame({"Close": pd.Series(100 * 0.998 ** t, index=days)}),
              "FLAT": pd.DataFrame({"Close": pd.Series(100.0 + np.sin(t), index=days)}),
              "UP": pd.DataFrame({"Close": pd.Series(100 * 1.001 ** t, index=days)})}
    full = momentum_pullback(prices, top=0.5, bottom=0.25)
    hits = full["WIN"].index[full["WIN"] == 1]
    assert len(hits) and all(d.dayofweek == 4 for d in hits)
    part = momentum_pullback({a: df.iloc[:300] for a, df in prices.items()}, top=0.5, bottom=0.25)
    assert (full["WIN"].iloc[:300] == part["WIN"]).all()


def test_same_month_seasonality_picks_last_years_strong_month_from_past_closes_only():
    from algo.finder_families import same_month_seasonality

    days = pd.bdate_range("2018-01-01", "2024-12-31")
    rng = np.random.default_rng(7)
    prices = {}
    for i in range(10):
        r = rng.normal(0, 0.005, len(days))
        if i == 0:
            r[days.month == 3] += 0.01  # S0 rises every March
        prices[f"S{i}"] = pd.DataFrame({"Close": pd.Series(100 * np.exp(np.cumsum(r)), index=days)})
    full = same_month_seasonality(prices, top=0.1, years=5)
    on = full["S0"].index[full["S0"] == 1]
    # bought at the end of February from 2023 on (five past Marches needed); not a month early or late
    assert [d.year for d in on if d.month == 2] == [2023, 2024]
    assert not any(d.month in (1, 3) for d in on) and on[0] >= pd.Timestamp("2023-01-01")
    part = same_month_seasonality({a: df.loc[:"2024-06-14"] for a, df in prices.items()}, top=0.1, years=5)
    cut = part["S0"].index[-1]
    assert all((full[a].loc[:cut].iloc[:-1] == part[a].iloc[:-1]).all() for a in prices)  # the cut day is a "month end"


def test_smooth_momentum_prefers_the_steady_winner_and_uses_past_closes_only():
    from algo.finder_families import smooth_momentum

    days = pd.bdate_range("2021-01-01", periods=600)
    n = len(days)
    steady = np.full(n, 0.0015)                                  # up a little every day
    jumpy = np.where(np.arange(n) % 25 == 0, 0.06, -0.001)       # a jump every 25 days, small losses between
    rng = np.random.default_rng(3)
    prices = {"STEADY": pd.DataFrame({"Close": pd.Series(100 * np.exp(np.cumsum(steady)), index=days)}),
              "JUMPY": pd.DataFrame({"Close": pd.Series(100 * np.exp(np.cumsum(jumpy)), index=days)})}
    for i in range(8):
        prices[f"N{i}"] = pd.DataFrame({"Close": pd.Series(100 * np.exp(np.cumsum(rng.normal(-0.0005, 0.01, n))),
                                                           index=days)})
    full = smooth_momentum(prices, top=0.2, within=0.5)
    assert full["STEADY"].sum() > 0 and full["JUMPY"].sum() == 0
    assert full["STEADY"].iloc[:252].sum() == 0  # a year of closes needed
    part = smooth_momentum({a: df.iloc[:500] for a, df in prices.items()}, top=0.2, within=0.5)
    assert all((full[a].iloc[:499] == part[a].iloc[:499]).all() for a in prices)


def test_stock_washout_needs_the_stock_and_its_sector_to_turn_and_uses_past_closes_only(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=140)
    fall_then_up = pd.Series(np.r_[np.linspace(100, 70, 80), np.linspace(70, 80, 60)], index=days)
    fall_flat = pd.Series(np.r_[np.linspace(100, 70, 80), np.full(60, 70.0)], index=days)
    up = pd.Series(np.linspace(100, 120, 140), index=days)
    prices = {"W1": pd.DataFrame({"Close": fall_then_up}), "W2": pd.DataFrame({"Close": fall_then_up * 1.01}),
              "W3": pd.DataFrame({"Close": fall_flat}),          # washed out, but no bounce of its own
              "U1": pd.DataFrame({"Close": up}), "U2": pd.DataFrame({"Close": up * 1.02})}
    monkeypatch.setattr(wide, "sectors", lambda: {"W1": "Mat", "W2": "Mat", "W3": "Mat", "U1": "Tech", "U2": "Tech"})
    full = ff.stock_washout(prices, drop=0.2, bounce=5)
    first = full["W1"].index[full["W1"] == 1]
    assert len(first) == 1 and first[0] > days[80]                    # once, after the turn
    assert full["W3"].sum() == 0 and full["U1"].sum() == 0            # no bounce; no washout
    part = ff.stock_washout({a: df.iloc[:100] for a, df in prices.items()}, drop=0.2, bounce=5)
    assert all((full[a].iloc[:100] == part[a]).all() for a in prices)


def test_lead_lag_sector_buys_the_laggard_after_the_leaders_rise_from_past_data_only(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=120)
    flat = np.full(120, 100.0)
    jump = flat.copy(); jump[100:] = np.linspace(102, 130, 20)              # the leaders rise from day 100
    big = lambda c: pd.DataFrame({"Close": pd.Series(c, index=days), "Volume": 1e7})  # noqa: E731
    small = lambda c: pd.DataFrame({"Close": pd.Series(c, index=days), "Volume": 1e4})  # noqa: E731
    prices = {"L1": big(jump), "L2": big(jump * 1.01), "S1": small(flat), "S2": small(flat * 0.99),
              "S3": small(flat * 1.02), "S4": small(jump * 0.5)}            # S4 is small but rises with them
    monkeypatch.setattr(wide, "sectors", lambda: {a: "Tech" for a in prices})
    full = ff.lead_lag_sector(prices, lead=0.03, days=5)
    on = full["S1"].index[full["S1"] == 1]
    assert len(on) == 1 and on[0] > days[100]
    assert full["L1"].sum() == 0 and full["S4"].sum() == 0                   # leaders and risers are not bought
    part = ff.lead_lag_sector({a: df.iloc[:110] for a, df in prices.items()}, lead=0.03, days=5)
    assert all((full[a].iloc[:110] == part[a]).all() for a in prices)


def test_calm_variants_keep_only_calm_stocks_with_past_closes_only(monkeypatch):
    """sector_washout_calm and insider_calm_stress: the base signal, kept only where the stock's 60-session
    volatility (closes up to that day) is among the calmest."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=120)
    t = np.arange(120)
    rng = np.random.default_rng(2)
    prices = {"CALM": pd.DataFrame({"Close": pd.Series(100 + 0.1 * np.sin(t), index=days)}),
              "WILD": pd.DataFrame({"Close": pd.Series(100 * np.exp(np.cumsum(rng.normal(0, 0.04, 120))), index=days)})}
    on = days[100]
    fake = lambda p, **k: {a: pd.Series((p[a].index == on).astype(int), p[a].index) for a in p}  # noqa: E731
    monkeypatch.setattr(ff, "sector_washout", fake)
    monkeypatch.setattr(ff, "insider_sector_stress", fake)
    for fn in (ff.sector_washout_calm, ff.insider_calm_stress):
        out = fn(prices, max_vol=0.5)
        assert out["CALM"].loc[on] == 1 and out["WILD"].sum() == 0
        part = fn({a: df.iloc[:101] for a, df in prices.items()}, max_vol=0.5)
        assert all((out[a].iloc[:101] == part[a]).all() for a in prices)


def test_calm_union_takes_each_part_once_per_gap(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=200)
    prices = {"S1": pd.DataFrame({"Close": pd.Series(100.0, index=days)}),
              "S2": pd.DataFrame({"Close": pd.Series(50.0, index=days)})}
    on = {"sector_washout_calm": [10, 150], "insider_calm_fresh": [30], "insider_calm_stress": [40, 120]}

    def fake(name):
        return lambda p, **k: {a: pd.Series(np.isin(np.arange(len(p[a])), on[name]).astype(int), p[a].index)
                               for a in p}
    for name in on:
        monkeypatch.setattr(ff, name, fake(name))
    out = ff.calm_union(prices, parts=3, gap=60)
    assert list(np.flatnonzero(out["S1"].to_numpy())) == [10, 120]      # 30, 40 within 60 of 10; 150 of 120
    two = ff.calm_union(prices, parts=2, gap=60)                        # without insider_calm_stress
    assert list(np.flatnonzero(two["S1"].to_numpy())) == [10, 150]


def test_event_union_takes_each_part_once_per_gap_with_its_fixed_version(monkeypatch):
    """2026-12-29: the union of the highest-t versions whose triggers differ (a washed-out sector's turn and
    an insider purchase the market confirms or that comes from an opportunistic buyer), each fixed, the
    first `parts` of them; one buy per stock per `gap` sessions. Each part keeps its own past-data test."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=200)
    prices = {"S1": pd.DataFrame({"Close": pd.Series(100.0, index=days)})}
    on = {"washout_wave_fund": [10, 150], "insider_accumulation": [30, 100],
          "sector_washout_leaders": [40], "insider_opportunistic_low_short": [175]}
    seen = {}

    def fake(name):
        def f(p, **k):
            seen[name] = k
            return {a: pd.Series(np.isin(np.arange(len(p[a])), on[name]).astype(int), p[a].index) for a in p}
        return f

    for name in on:
        monkeypatch.setattr(ff, name, fake(name))
    two = ff.event_union(prices, parts=2, gap=60)                     # the washout and the accumulation only
    assert list(np.flatnonzero(two["S1"].to_numpy())) == [10, 100]   # 30 within 60 of 10; 150 of 100
    assert set(seen) == {"washout_wave_fund", "insider_accumulation"}
    four = ff.event_union(prices, parts=4, gap=60)
    assert list(np.flatnonzero(four["S1"].to_numpy())) == [10, 100, 175]      # 40 within 60 of 10
    assert seen["washout_wave_fund"]["feature"] == "f_ey" and seen["insider_accumulation"]["volume"] == 3.5
    assert "event_union" in ff.WIDE_FAMILIES


def test_smooth_event_union_takes_each_part_once_per_gap(monkeypatch):
    """2026-12-31: event_union with the deep washout entered on each stock's own pullback (washout_pullback)
    in place of the one-day sector buys, plus the two insider parts; the first `parts` of them, one buy per
    stock per `gap` sessions, each part fixed as scored."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=200)
    prices = {"S1": pd.DataFrame({"Close": pd.Series(100.0, index=days)})}
    on = {"washout_pullback": [10, 150], "insider_accumulation": [30, 100], "insider_opportunistic_low_short": [175]}
    seen = {}

    def fake(name):
        def f(p, **k):
            seen[name] = k
            return {a: pd.Series(np.isin(np.arange(len(p[a])), on[name]).astype(int), p[a].index) for a in p}
        return f

    for name in on:
        monkeypatch.setattr(ff, name, fake(name))
    two = ff.smooth_event_union(prices, parts=2, gap=60)
    assert list(np.flatnonzero(two["S1"].to_numpy())) == [10, 100]   # 30 within 60 of 10; 150 of 100
    assert set(seen) == {"washout_pullback", "insider_accumulation"}
    three = ff.smooth_event_union(prices, parts=3, gap=60)
    assert list(np.flatnonzero(three["S1"].to_numpy())) == [10, 100, 175]
    assert seen["washout_pullback"] == {"drop": 0.2, "bounce": 6, "wait": 10}
    assert "smooth_event_union" in ff.WIDE_FAMILIES


def test_accumulation_pullback_buys_the_first_close_under_the_signal_day_close(monkeypatch):
    """2027-01-01: insider_accumulation's buy (insiders bought, then an up day on heavy volume) moved to the
    stock's first close under the signal day's close within `wait` sessions; no pullback in time, no trade.
    Closes up to the entry day only."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=200)
    dip = np.r_[np.full(101, 50.0), [52, 51, 49.0], np.full(96, 48.0)]              # under 50 on day 103
    never = np.r_[np.full(101, 50.0), np.full(99, 55.0)]
    prices = {"X": pd.DataFrame({"Close": pd.Series(dip, index=days)}),
              "Y": pd.DataFrame({"Close": pd.Series(never, index=days)})}
    seen = {}

    def accumulation(p, buyers, volume):
        seen["args"] = (buyers, volume)
        return {a: pd.Series((p[a].index == days[100]).astype(int), p[a].index) for a in p}

    monkeypatch.setattr(ff, "insider_accumulation", accumulation)
    out = ff.accumulation_pullback(prices, buyers=2, volume=3.5, wait=10)
    assert seen["args"] == (2, 3.5)
    assert list(np.flatnonzero(out["X"].to_numpy())) == [103] and out["Y"].sum() == 0
    part = ff.accumulation_pullback({a: df.iloc[:104] for a, df in prices.items()}, buyers=2, volume=3.5, wait=10)
    assert (out["X"].iloc[:104] == part["X"]).all()
    assert "accumulation_pullback" in ff.WIDE_FAMILIES


def test_washout_pullback_buys_each_stock_on_its_first_close_under_the_turn_day_close(monkeypatch):
    """2026-12-30: after a sector washout's turn day, each stock is bought on the first day within `wait`
    sessions that it closes below its close of the turn day (its own pullback), not on the turn day itself,
    so the sector's entries spread over several days. No pullback in time, no trade; closes up to the entry
    day only, so later prices change nothing before."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=200)
    up = np.r_[np.full(101, 50.0), [51, 52, 53, 49.5], np.full(95, 49.0)]            # dips below 50 on day 104
    late = np.r_[np.full(101, 50.0), np.full(20, 51.0), [48.0], np.full(78, 47.0)]    # only on day 121: too late
    prices = {"X": pd.DataFrame({"Close": pd.Series(up, index=days)}),
              "Y": pd.DataFrame({"Close": pd.Series(late, index=days)})}
    seen = {}

    def washout(p, drop, bounce):
        seen["args"] = (drop, bounce)
        return {a: pd.Series((p[a].index == days[100]).astype(int), p[a].index) for a in p}

    monkeypatch.setattr(ff, "sector_washout", washout)
    out = ff.washout_pullback(prices, drop=0.14, bounce=6, wait=15)
    assert seen["args"] == (0.14, 6)
    assert list(np.flatnonzero(out["X"].to_numpy())) == [104]
    assert out["Y"].sum() == 0                                                         # day 121 is past 100 + 15
    part = ff.washout_pullback({a: df.iloc[:105] for a, df in prices.items()}, drop=0.14, bounce=6, wait=15)
    assert (out["X"].iloc[:105] == part["X"]).all()
    assert "washout_pullback" in ff.WIDE_FAMILIES


def test_sector_washout_insider_keeps_the_sector_names_an_insider_bought_before_the_turn(monkeypatch):
    """2026-12-15: on sector_washout's day, only the stocks with an open-market insider purchase in the last
    `window` sessions up to that day. A purchase older than the window, or one filed after the turn, buys
    nothing on the turn's day; later data change nothing before."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=200)
    prices = {a: pd.DataFrame({"Close": pd.Series(50.0, index=days)}) for a in ("RECENT", "OLD", "LATE")}
    on = days[150]
    bought = {"RECENT": days[120], "OLD": days[40], "LATE": days[155]}
    monkeypatch.setattr(ff, "sector_washout", lambda p, drop, bounce: {
        a: pd.Series((p[a].index == on).astype(int), p[a].index) for a in p})
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series((p[a].index == bought[a]).astype(int), p[a].index) for a in p})
    out = ff.sector_washout_insider(prices, drop=0.15, bounce=4, window=60)
    assert out["RECENT"].loc[on] == 1 and out["RECENT"].sum() == 1
    assert out["OLD"].sum() == 0 and out["LATE"].sum() == 0
    part = ff.sector_washout_insider({a: df.loc[:on] for a, df in prices.items()}, drop=0.15, bounce=4, window=60)
    assert all((out[a].loc[:on] == part[a]).all() for a in prices)
    assert ff.sector_washout_insider(prices, drop=0.15, bounce=4, window=150)["OLD"].loc[on] == 1
    assert "sector_washout_insider" in ff.WIDE_FAMILIES


def test_sector_washout_wave_buys_a_sector_only_when_insiders_of_several_companies_bought(monkeypatch):
    """2026-12-16: on sector_washout's day, the whole sector is bought only if at least `companies`
    different companies of that sector had an open-market insider purchase in the last `window` sessions
    up to that day. A purchase after the turn, or one older than the window, does not count; later data
    change nothing before."""
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=200)
    names = {"W1": "Wave", "W2": "Wave", "W3": "Wave", "Q1": "Quiet", "Q2": "Quiet", "Q3": "Quiet"}
    prices = {a: pd.DataFrame({"Close": pd.Series(50.0, index=days)}) for a in names}
    on = days[150]
    bought = {"W1": days[120], "W2": days[140], "Q1": days[130], "Q2": days[40], "Q3": days[155]}
    monkeypatch.setattr(wide, "sectors", lambda: names)
    monkeypatch.setattr(ff, "sector_washout", lambda p, drop, bounce: {
        a: pd.Series((p[a].index == on).astype(int), p[a].index) for a in p})
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series((p[a].index == bought.get(a)).astype(int), p[a].index) for a in p})
    out = ff.sector_washout_wave(prices, drop=0.15, bounce=4, companies=2, window=60)
    assert all(out[a].loc[on] == 1 and out[a].sum() == 1 for a in ("W1", "W2", "W3"))  # W3 too: the sector
    assert all(out[a].sum() == 0 for a in ("Q1", "Q2", "Q3"))                         # one buyer in time
    part = ff.sector_washout_wave({a: df.loc[:on] for a, df in prices.items()}, drop=0.15, bounce=4,
                                  companies=2, window=60)
    assert all((out[a].loc[:on] == part[a]).all() for a in prices)
    wider = ff.sector_washout_wave(prices, drop=0.15, bounce=4, companies=2, window=150)
    assert wider["Q1"].loc[on] == 1                                                  # Q2's old buy counts
    assert "sector_washout_wave" in ff.WIDE_FAMILIES


def test_insider_after_washout_buys_an_insider_purchase_filed_soon_after_its_sector_turned(monkeypatch):
    """2026-12-17: the day an insider's open-market purchase is filed (first in 90 days), buy the stock if its
    sector had a sector_washout turn within the last `after` sessions, that day included. A purchase before
    the turn, or long after it, buys nothing; later data change nothing before."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=250)
    prices = {a: pd.DataFrame({"Close": pd.Series(50.0, index=days)}) for a in ("SOON", "BEFORE", "LATE", "SAME")}
    turn = days[100]
    bought = {"SOON": days[110], "BEFORE": days[95], "LATE": days[190], "SAME": days[100]}
    seen = {}
    monkeypatch.setattr(ff, "sector_washout", lambda p, drop, bounce: {
        a: pd.Series((p[a].index == turn).astype(int), p[a].index) for a in p})

    def cluster(p, buyers, days):
        seen["args"] = (buyers, days)
        return {a: pd.Series((p[a].index == bought[a]).astype(int), p[a].index) for a in p}

    monkeypatch.setattr(ff, "insider_cluster", cluster)
    out = ff.insider_after_washout(prices, drop=0.14, bounce=4, after=40)
    assert seen["args"] == (1, 90)
    assert out["SOON"].loc[days[110]] == 1 and out["SOON"].sum() == 1
    assert out["SAME"].loc[turn] == 1 and out["SAME"].sum() == 1
    assert out["BEFORE"].sum() == 0 and out["LATE"].sum() == 0
    part = ff.insider_after_washout({a: df.loc[:days[110]] for a, df in prices.items()}, drop=0.14, bounce=4, after=40)
    assert all((out[a].loc[:days[110]] == part[a]).all() for a in prices)
    assert ff.insider_after_washout(prices, drop=0.14, bounce=4, after=100)["LATE"].loc[days[190]] == 1
    assert "insider_after_washout" in ff.WIDE_FAMILIES


def test_insider_strong_sector_buys_an_insider_purchase_only_in_the_leading_sectors(monkeypatch):
    """2026-12-18: the day an insider's open-market purchase is filed (first in 90 days), buy the stock only if
    its sector's median 60-session return ranks in the top `top` share of sectors that day. Prices after the
    filing day change nothing on it."""
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=160)
    trend = {"Up": np.linspace(50, 80, 160), "Flat": np.full(160, 50.0), "Down": np.linspace(80, 50, 160)}
    names = {"U1": "Up", "U2": "Up", "F1": "Flat", "F2": "Flat", "D1": "Down", "D2": "Down"}
    prices = {a: pd.DataFrame({"Close": pd.Series(trend[s], index=days)}) for a, s in names.items()}
    on = days[100]
    monkeypatch.setattr(wide, "sectors", lambda: names)
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series((p[a].index == on).astype(int), p[a].index) for a in p if a.endswith("1")})
    out = ff.insider_strong_sector(prices, top=0.3)
    assert out["U1"].loc[on] == 1 and out["U1"].sum() == 1
    assert out["F1"].sum() == 0 and out["D1"].sum() == 0
    two = ff.insider_strong_sector(prices, top=0.5)                                 # two of three sectors
    assert two["F1"].loc[on] == 1 and two["D1"].sum() == 0
    later = {a: df.copy() for a, df in prices.items()}
    later["U1"].loc[days[101]:, "Close"] = 10.0                                         # a crash after the filing
    assert ff.insider_strong_sector(later, top=0.3)["U1"].loc[on] == 1
    part = ff.insider_strong_sector({a: df.loc[:on] for a, df in prices.items()}, top=0.3)
    assert all((out[a].loc[:on] == part[a]).all() for a in part)
    assert "insider_strong_sector" in ff.WIDE_FAMILIES


def test_insider_market_wave_buys_only_when_insiders_market_wide_buy_more_than_usual(monkeypatch):
    """2026-12-19: the day an insider's open-market purchase is filed (first in 90 days), buy the stock only if
    the number of companies with such a purchase in the last `window` sessions, across the whole universe,
    ranks in the top `top` share of its own last 500 sessions (the past only). Later filings change nothing
    before."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=300)
    names = [f"S{i}" for i in range(10)] + ["T"]
    prices = {a: pd.DataFrame({"Close": pd.Series(50.0, index=days)}) for a in names}
    bought = {a: set() for a in names}
    for k in range(0, 300, 10):
        bought[f"S{(k // 10) % 10}"].add(days[k])                 # a quiet background: one buyer every 10 days
    for i in range(8):
        bought[f"S{i}"].add(days[240 + i])                        # a wave of buying just before day 250
    bought["T"] |= {days[150], days[250]}
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series(p[a].index.isin(sorted(bought[a])).astype(int), p[a].index) for a in p})
    out = ff.insider_market_wave(prices, window=20, top=0.2)
    assert out["T"].loc[days[250]] == 1 and out["T"].loc[days[150]] == 0
    part = ff.insider_market_wave({a: df.loc[:days[250]] for a, df in prices.items()}, window=20, top=0.2)
    assert all((out[a].loc[:days[250]] == part[a]).all() for a in prices)
    assert "insider_market_wave" in ff.WIDE_FAMILIES


def test_insider_wave_underwater_keeps_the_underwater_signals_of_a_market_wide_insider_wave(monkeypatch):
    """2026-12-20: insider_underwater's signal (a close well under the insiders' own price) only while insiders
    market-wide buy more than usual (insider_market_wave's count, the past only). Later filings change
    nothing before."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=300)
    names = [f"S{i}" for i in range(10)] + ["T"]
    prices = {a: pd.DataFrame({"Close": pd.Series(50.0, index=days)}) for a in names}
    bought = {a: set() for a in names}
    for k in range(0, 300, 10):
        bought[f"S{(k // 10) % 10}"].add(days[k])
    for i in range(8):
        bought[f"S{i}"].add(days[240 + i])
    under = {"T": {days[150], days[250]}}
    seen = {}
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series(p[a].index.isin(sorted(bought[a])).astype(int), p[a].index) for a in p})

    def underwater(p, buyers, discount):
        seen["args"] = (buyers, discount)
        return {a: pd.Series(p[a].index.isin(sorted(under.get(a, ()))).astype(int), p[a].index) for a in p}

    monkeypatch.setattr(ff, "insider_underwater", underwater)
    out = ff.insider_wave_underwater(prices, discount=0.2, window=20, top=0.2)
    assert seen["args"] == (1, 0.2)
    assert out["T"].loc[days[250]] == 1 and out["T"].loc[days[150]] == 0 and out["T"].sum() == 1
    part = ff.insider_wave_underwater({a: df.loc[:days[250]] for a, df in prices.items()}, discount=0.2,
                                      window=20, top=0.2)
    assert all((out[a].loc[:days[250]] == part[a]).all() for a in prices)
    assert "insider_wave_underwater" in ff.WIDE_FAMILIES


def test_sector_washout_market_wave_trades_a_washout_only_during_a_market_wide_insider_wave(monkeypatch):
    """2026-12-21: sector_washout's turn day buys the sector only while insiders market-wide buy more than
    usual (insider_market_wave's count, the past only). Later filings change nothing before."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=300)
    names = [f"S{i}" for i in range(10)] + ["X"]
    prices = {a: pd.DataFrame({"Close": pd.Series(50.0, index=days)}) for a in names}
    bought = {a: set() for a in names}
    for k in range(0, 300, 10):
        bought[f"S{(k // 10) % 10}"].add(days[k])
    for i in range(8):
        bought[f"S{i}"].add(days[240 + i])
    turns = {days[150], days[250]}
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series(p[a].index.isin(sorted(bought[a])).astype(int), p[a].index) for a in p})
    monkeypatch.setattr(ff, "sector_washout", lambda p, drop, bounce: {
        a: pd.Series(p[a].index.isin(sorted(turns)).astype(int), p[a].index) for a in p if a == "X"})
    out = ff.sector_washout_market_wave(prices, drop=0.14, bounce=4, window=20, top=0.2)
    assert out["X"].loc[days[250]] == 1 and out["X"].loc[days[150]] == 0 and out["X"].sum() == 1
    part = ff.sector_washout_market_wave({a: df.loc[:days[250]] for a, df in prices.items()}, drop=0.14,
                                         bounce=4, window=20, top=0.2)
    assert (out["X"].loc[:days[250]] == part["X"]).all()
    assert "sector_washout_market_wave" in ff.WIDE_FAMILIES


def test_loser_market_wave_buys_the_month_losers_on_the_first_day_of_an_insider_wave(monkeypatch):
    """2026-12-22: on the first day a market-wide insider wave is on (insider_market_wave's count, the past
    only), buy the stocks whose `lookback`-day return is in the bottom `bottom` share of the universe; no
    signal on the following days of the same wave. Later prices and filings change nothing before."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=300)
    names = [f"S{i}" for i in range(10)]
    slope = {f"S{i}": 0.002 * (i - 5) for i in range(10)}                      # S0 falls most, S9 rises most
    prices = {a: pd.DataFrame({"Close": pd.Series(50 * np.exp(slope[a] * np.arange(300)), index=days)})
              for a in names}
    bought = {a: set() for a in names}
    for k in range(0, 300, 10):
        bought[f"S{(k // 10) % 10}"].add(days[k])
    for i in range(8):
        bought[f"S{i}"].add(days[240 + i])
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series(p[a].index.isin(sorted(bought[a])).astype(int), p[a].index) for a in p})
    on = ff._insider_wave_on(ff.insider_cluster(prices, 1, 90), days, 20, 0.2)
    first = on & ~on.shift(1, fill_value=False)
    assert first.any() and on.sum() > first.sum()                               # a wave lasting several days
    out = ff.loser_market_wave(prices, lookback=20, bottom=0.1, window=20, top=0.2)
    assert out["S0"].astype(bool).equals(first.reindex(days, fill_value=False))   # the worst stock, first days
    assert all(out[a].sum() == 0 for a in names if a != "S0")
    d = first[first].index[-1]
    part = ff.loser_market_wave({a: df.loc[:d] for a, df in prices.items()}, lookback=20, bottom=0.1, window=20,
                                top=0.2)
    assert all((out[a].loc[:d] == part[a]).all() for a in prices)
    assert "loser_market_wave" in ff.WIDE_FAMILIES


def test_insider_low_short_wave_keeps_account_a_signals_during_a_market_wide_insider_wave(monkeypatch):
    """2026-12-23: account A's rule (insider_low_short, buyers=1, 90 days) only while insiders market-wide buy
    more than usual (insider_market_wave's count, the past only). Later filings change nothing before."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=300)
    names = [f"S{i}" for i in range(10)] + ["T"]
    prices = {a: pd.DataFrame({"Close": pd.Series(50.0, index=days)}) for a in names}
    bought = {a: set() for a in names}
    for k in range(0, 300, 10):
        bought[f"S{(k // 10) % 10}"].add(days[k])
    for i in range(8):
        bought[f"S{i}"].add(days[240 + i])
    seen = {}
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series(p[a].index.isin(sorted(bought[a])).astype(int), p[a].index) for a in p})

    def low_short(p, buyers, days, max_rank):
        seen["args"] = (buyers, days, max_rank)
        return {a: pd.Series(p[a].index.isin([days_[150], days_[250]]).astype(int), p[a].index)
                for a in p if a == "T"}

    days_ = days
    monkeypatch.setattr(ff, "insider_low_short", low_short)
    out = ff.insider_low_short_wave(prices, max_rank=0.3, window=20, top=0.2)
    assert seen["args"] == (1, 90, 0.3)
    assert out["T"].loc[days[250]] == 1 and out["T"].loc[days[150]] == 0 and out["T"].sum() == 1
    part = ff.insider_low_short_wave({a: df.loc[:days[250]] for a, df in prices.items()}, max_rank=0.3,
                                     window=20, top=0.2)
    assert (out["T"].loc[:days[250]] == part["T"]).all()
    assert "insider_low_short_wave" in ff.WIDE_FAMILIES


def test_insider_laggard_wave_keeps_the_laggard_signals_of_a_market_wide_insider_wave(monkeypatch):
    """2026-12-24: insider_sector_laggard's signal (an insider buys a stock trailing its sector by `lag`) only
    while insiders market-wide buy more than usual (insider_market_wave's count, the past only). Later
    filings change nothing before."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=300)
    names = [f"S{i}" for i in range(10)] + ["T"]
    prices = {a: pd.DataFrame({"Close": pd.Series(50.0, index=days)}) for a in names}
    bought = {a: set() for a in names}
    for k in range(0, 300, 10):
        bought[f"S{(k // 10) % 10}"].add(days[k])
    for i in range(8):
        bought[f"S{i}"].add(days[240 + i])
    seen = {}
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series(p[a].index.isin(sorted(bought[a])).astype(int), p[a].index) for a in p})

    def laggard(p, buyers, lag):
        seen["args"] = (buyers, lag)
        return {a: pd.Series(p[a].index.isin([days[150], days[250]]).astype(int), p[a].index) for a in p if a == "T"}

    monkeypatch.setattr(ff, "insider_sector_laggard", laggard)
    out = ff.insider_laggard_wave(prices, lag=0.2, window=20, top=0.2)
    assert seen["args"] == (1, 0.2)
    assert out["T"].loc[days[250]] == 1 and out["T"].loc[days[150]] == 0 and out["T"].sum() == 1
    part = ff.insider_laggard_wave({a: df.loc[:days[250]] for a, df in prices.items()}, lag=0.2, window=20, top=0.2)
    assert (out["T"].loc[:days[250]] == part["T"]).all()
    assert "insider_laggard_wave" in ff.WIDE_FAMILIES


def _wave_panel(names):
    """A market where 2 of 10 companies have an insider purchase in any 20 sessions, then 8 at once
    (sessions 240-247): the market-wide insider wave is on from about session 241."""
    days = pd.bdate_range("2024-01-01", periods=300)
    prices = {a: pd.DataFrame({"Close": pd.Series(50.0, index=days)}) for a in names}
    bought = {a: set() for a in names}
    for k in range(0, 300, 10):
        bought[f"S{(k // 10) % 10}"].add(days[k])
    for i in range(8):
        bought[f"S{i}"].add(days[240 + i])
    return days, prices, bought


def test_wave_washout_or_underwater_buys_either_signal_only_during_an_insider_wave(monkeypatch):
    """2026-12-25: a sector washout's turn day OR a close under the insiders' price, each kept only while
    insiders market-wide buy more than usual (the past only). Later filings change nothing before."""
    from algo import finder_families as ff

    days, prices, bought = _wave_panel([f"S{i}" for i in range(10)] + ["T", "U"])
    seen = {}
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series(p[a].index.isin(sorted(bought[a])).astype(int), p[a].index) for a in p})

    def washout(p, drop, bounce):
        seen["wash"] = (drop, bounce)
        return {a: pd.Series(p[a].index.isin([days[150], days[250]]).astype(int), p[a].index) for a in p if a == "T"}

    def underwater(p, buyers, discount):
        seen["under"] = (buyers, discount)
        on = {"T": [days[100], days[252]], "U": [days[251]]}
        return {a: pd.Series(p[a].index.isin(on[a]).astype(int), p[a].index) for a in p if a in on}

    monkeypatch.setattr(ff, "sector_washout", washout)
    monkeypatch.setattr(ff, "insider_underwater", underwater)
    out = ff.wave_washout_or_underwater(prices, drop=0.14, bounce=6, discount=0.17, window=20, top=0.2)
    assert seen == {"wash": (0.14, 6), "under": (1, 0.17)}
    assert set(out) == {"T", "U"}
    assert out["T"].loc[days[250]] == 1 and out["T"].loc[days[252]] == 1 and out["T"].sum() == 2
    assert out["U"].loc[days[251]] == 1 and out["U"].sum() == 1
    part = ff.wave_washout_or_underwater({a: df.loc[:days[252]] for a, df in prices.items()}, drop=0.14,
                                         bounce=6, discount=0.17, window=20, top=0.2)
    assert all((out[a].loc[:days[252]] == part[a]).all() for a in part)
    assert "wave_washout_or_underwater" in ff.WIDE_FAMILIES


def test_sector_washout_wave_rising_needs_the_insider_count_to_be_growing(monkeypatch):
    """2026-12-25: sector_washout_market_wave, but only while the market-wide count of companies with an
    insider purchase is above its level `rise` sessions before: a wave that is building, not fading. On
    session 265 the wave is still on but the count has fallen from 8 to 3: no trade there."""
    from algo import finder_families as ff

    days, prices, bought = _wave_panel([f"S{i}" for i in range(10)] + ["X"])
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series(p[a].index.isin(sorted(bought[a])).astype(int), p[a].index) for a in p})
    monkeypatch.setattr(ff, "sector_washout", lambda p, drop, bounce: {
        a: pd.Series(p[a].index.isin([days[150], days[250], days[265]]).astype(int), p[a].index)
        for a in p if a == "X"})
    plain = ff.sector_washout_market_wave(prices, drop=0.14, bounce=6, window=20, top=0.2)
    assert plain["X"].loc[days[250]] == 1 and plain["X"].loc[days[265]] == 1        # the wave is on on both
    out = ff.sector_washout_wave_rising(prices, drop=0.14, bounce=6, window=20, top=0.2, rise=10)
    assert out["X"].loc[days[250]] == 1 and out["X"].loc[days[265]] == 0 and out["X"].sum() == 1
    part = ff.sector_washout_wave_rising({a: df.loc[:days[250]] for a, df in prices.items()}, drop=0.14,
                                         bounce=6, window=20, top=0.2, rise=10)
    assert (out["X"].loc[:days[250]] == part["X"]).all()
    assert "sector_washout_wave_rising" in ff.WIDE_FAMILIES


def test_washout_wave_fund_keeps_the_sectors_best_half_by_its_filed_fundamentals(monkeypatch):
    """2026-12-26: sector_washout_market_wave's buys kept only for the stocks whose filed fundamentals
    (earnings yield here) rank in the best half of their own sector that day. A stock with no figure is
    not bought, and a figure that changes later does not change the day's decision."""
    from algo import finder_families as ff, fundamentals, wide

    days = pd.bdate_range("2024-01-01", periods=300)
    names = ["X1", "X2", "X3", "X4", "Y1", "Y2"]
    prices = {a: pd.DataFrame({"Close": pd.Series(50.0, index=days)}) for a in names}
    monkeypatch.setattr(wide, "sectors", lambda: {"X1": "Mat", "X2": "Mat", "X3": "Mat", "X4": "Mat",
                                                  "Y1": "Tech", "Y2": "Tech"})
    seen = {}

    def wave(p, drop, bounce, window, top):
        seen["args"] = (drop, bounce, window, top)
        return {a: pd.Series(p[a].index.isin([days[250]]).astype(int), p[a].index) for a in p if a.startswith("X")}

    def features(dates, close):
        ey = pd.DataFrame({"X1": 0.10, "X2": 0.08, "X3": 0.02, "X4": np.nan, "Y1": 0.50, "Y2": 0.60},
                          index=dates)
        ey.loc[ey.index > days[250], "X3"] = 0.30                    # a later filing makes X3 the cheapest
        return {"f_ey": ey[close.columns]}

    monkeypatch.setattr(ff, "sector_washout_market_wave", wave)
    monkeypatch.setattr(fundamentals, "features", features)
    out = ff.washout_wave_fund(prices, drop=0.14, bounce=6, window=20, top=0.3, feature="f_ey", min_rank=0.5)
    assert seen["args"] == (0.14, 6, 20, 0.3)
    assert {a: int(s.loc[days[250]]) for a, s in out.items()} == {"X1": 1, "X2": 1, "X3": 0, "X4": 0}
    part = ff.washout_wave_fund({a: df.loc[:days[250]] for a, df in prices.items()}, drop=0.14, bounce=6,
                                window=20, top=0.3, feature="f_ey", min_rank=0.5)
    assert all((out[a].loc[:days[250]] == part[a]).all() for a in part)
    assert "washout_wave_fund" in ff.WIDE_FAMILIES


def _fund_market(monkeypatch):
    """Four Materials stocks with earnings yields 0.10, 0.08, 0.02 and none; X3's turns the highest after
    session 250 (a later filing)."""
    from algo import fundamentals, wide

    days = pd.bdate_range("2024-01-01", periods=300)
    names = ["X1", "X2", "X3", "X4", "Y1"]
    prices = {a: pd.DataFrame({"Close": pd.Series(50.0, index=days)}) for a in names}
    monkeypatch.setattr(wide, "sectors", lambda: {"X1": "Mat", "X2": "Mat", "X3": "Mat", "X4": "Mat", "Y1": "Tech"})

    def features(dates, close):
        ey = pd.DataFrame({"X1": 0.10, "X2": 0.08, "X3": 0.02, "X4": np.nan, "Y1": 0.50}, index=dates)
        ey.loc[ey.index > days[250], "X3"] = 0.30
        return {"f_ey": ey[close.columns]}

    monkeypatch.setattr(fundamentals, "features", features)
    return days, prices


@pytest.mark.parametrize("family, base, args", [
    ("underwater_fund", "insider_underwater", {"discount": 0.2}),
    ("sector_washout_fund", "sector_washout", {"drop": 0.14, "bounce": 6}),
    # 2026-12-28: the same picking on top of sector_washout_leaders (the stocks that fell least)
    ("washout_value_leaders", "sector_washout_leaders", {"drop": 0.2, "bounce": 5, "within": 0.5}),
])
def test_fund_families_keep_the_sectors_best_half_by_filed_fundamentals(monkeypatch, family, base, args):
    """2026-12-27: washout_wave_fund's stock picking (filed fundamentals in the best half of the stock's own
    sector, no figure no trade) on two other bases: account C's rule (insider_underwater) and the washout
    without the insider wave (sector_washout). A later filing does not change the day's decision."""
    from algo import finder_families as ff

    days, prices = _fund_market(monkeypatch)
    seen = {}

    def signal(p, **kw):
        seen["kw"] = kw
        return {a: pd.Series(p[a].index.isin([days[250]]).astype(int), p[a].index) for a in p if a.startswith("X")}

    monkeypatch.setattr(ff, base, signal)
    fn = getattr(ff, family)
    out = fn(prices, feature="f_ey", min_rank=0.5, **args)
    assert seen["kw"] == ({"buyers": 1} | args if base == "insider_underwater" else args)
    assert {a: int(s.loc[days[250]]) for a, s in out.items()} == {"X1": 1, "X2": 1, "X3": 0, "X4": 0}
    part = fn({a: df.loc[:days[250]] for a, df in prices.items()}, feature="f_ey", min_rank=0.5, **args)
    assert all((out[a].loc[:days[250]] == part[a]).all() for a in part)
    assert family in ff.WIDE_FAMILIES


def test_sector_washout_leaders_keeps_the_stocks_that_fell_least(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=120)
    prices = {f"M{i}": pd.DataFrame({"Close": pd.Series(np.r_[np.linspace(100, 100 - 10 * (i + 1), 80),
                                                              np.linspace(100 - 10 * (i + 1), 101 - 10 * (i + 1), 40)],
                                                        index=days)}) for i in range(4)}   # M0 fell least
    monkeypatch.setattr(wide, "sectors", lambda: {a: "Mat" for a in prices})
    on = days[90]
    monkeypatch.setattr(ff, "sector_washout", lambda p, **k: {
        a: pd.Series((p[a].index == on).astype(int), p[a].index) for a in p})
    out = ff.sector_washout_leaders(prices, within=0.5)
    assert out["M0"].loc[on] == 1 and out["M1"].loc[on] == 1 and out["M2"].sum() == 0 and out["M3"].sum() == 0
    part = ff.sector_washout_leaders({a: df.iloc[:91] for a, df in prices.items()}, within=0.5)
    assert all((out[a].iloc[:91] == part[a]).all() for a in prices)


def test_insider_calm_underwater_keeps_the_calm_underwater_buys_with_past_data_only(monkeypatch):
    """insider_underwater's signal, kept only where the stock's 60-session volatility (closes up to that day)
    is among the calmest; the insiders' price comes from filings up to the signal day."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=120)
    t = np.arange(120)
    calm = np.r_[np.full(95, 100.0) + 0.1 * np.sin(t[:95]), np.full(25, 85.0)]   # 15% under the insiders' 100
    wild = np.r_[100 * (1 + 0.04 * (-1.0) ** t[:95]), np.full(25, 85.0)]          # swings 96-104, then 85
    prices = {"CALM": pd.DataFrame({"Close": pd.Series(calm, index=days)}),
              "WILD": pd.DataFrame({"Close": pd.Series(wild, index=days)})}
    buys = pd.DataFrame({"ticker": ["CALM", "WILD"], "owner": ["x", "y"], "price": [100.0, 100.0],
                         "shares": [1000, 1000], "filed": [days[90], days[90]], "traded": [days[89], days[89]]})
    monkeypatch.setattr(ff, "_insider", lambda code="P": buys)
    out = ff.insider_calm_underwater(prices, buyers=1, discount=0.10, max_vol=0.5)
    assert out["CALM"].to_numpy().nonzero()[0].tolist() == [95] and out["WILD"].sum() == 0
    base = ff.insider_underwater(prices, buyers=1, discount=0.10)
    assert base["WILD"].iloc[95] == 1                                  # the calm filter removed it
    part = ff.insider_calm_underwater({a: df.iloc[:96] for a, df in prices.items()}, buyers=1, discount=0.10,
                                      max_vol=0.5)
    assert all((out[a].iloc[:96] == part[a]).all() for a in prices)


def test_insider_top_union_takes_each_part_once_per_gap(monkeypatch):
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=200)
    prices = {"S1": pd.DataFrame({"Close": pd.Series(100.0, index=days)})}
    on = {"insider_calm_fresh": [10], "insider_underwater": [30, 160], "insider_filing_lag": [90],
          "insider_consensus": [100, 190]}

    def fake(name):
        return lambda p, **k: {a: pd.Series(np.isin(np.arange(len(p[a])), on[name]).astype(int), p[a].index)
                               for a in p}
    for name in on:
        monkeypatch.setattr(ff, name, fake(name))
    two = ff.insider_top_union(prices, parts=2, gap=60)["S1"]
    assert list(np.flatnonzero(two.to_numpy())) == [10, 160]           # 30 within 60 sessions of 10
    four = ff.insider_top_union(prices, parts=4, gap=60)["S1"]
    assert list(np.flatnonzero(four.to_numpy())) == [10, 90, 160]      # 100 near 90, 190 near 160


def test_sector_size_washout_buys_the_size_group_that_turned_from_past_data_only(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=120)
    fall = np.r_[np.linspace(100, 70, 90), np.linspace(70, 72, 30)]           # down 20%+, then turns up
    prices = {**{f"BIG{i}": pd.DataFrame({"Close": fall * (1 + i / 100), "Volume": 1e6}, index=days)
                 for i in range(3)},
              **{f"SML{i}": pd.DataFrame({"Close": 50.0 + i, "Volume": 1e4}, index=days) for i in range(3)}}
    monkeypatch.setattr(wide, "sectors", lambda: {a: "Mat" for a in prices})
    out = ff.sector_size_washout(prices, drop=0.15, bounce=5, groups=2)
    on = [np.flatnonzero(out[f"BIG{i}"].to_numpy()).tolist() for i in range(3)]
    assert len(on[0]) == 1 and on[0] == on[1] == on[2] and on[0][0] >= 90    # once, at the turn, together
    assert all(out[f"SML{i}"].sum() == 0 for i in range(3))                   # the flat small group: never
    t = on[0][0]
    part = ff.sector_size_washout({a: df.iloc[:t + 1] for a, df in prices.items()}, drop=0.15, bounce=5, groups=2)
    assert all((out[a].iloc[:t + 1] == part[a]).all() for a in prices)


def test_insider_defensive_keeps_only_the_defensive_sectors(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=50)
    prices = {a: pd.DataFrame({"Close": 10.0}, index=days) for a in ("HC", "UT", "ST", "IND")}
    monkeypatch.setattr(wide, "sectors", lambda: {"HC": "Health Care", "UT": "Utilities", "ST": "Consumer Staples",
                                                  "IND": "Industrials"})
    monkeypatch.setattr(ff, "insider_fresh", lambda p, **k: {a: pd.Series((np.arange(len(df)) == 10).astype(int),
                                                                          df.index) for a, df in p.items()})
    three = ff.insider_defensive(prices, which="three")
    assert [a for a in prices if three[a].sum()] == ["HC", "UT", "ST"]
    two = ff.insider_defensive(prices, which="two")
    assert [a for a in prices if two[a].sum()] == ["HC", "UT"]


def test_sector_washout_calmest_keeps_the_k_calmest_with_past_closes_only(monkeypatch):
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=120)
    t = np.arange(120)
    prices = {f"S{i}": pd.DataFrame({"Close": 100 * (1 + (i + 1) * 0.005 * (-1.0) ** t)}, index=days)
              for i in range(6)}                                       # S0 calmest ... S5 wildest
    monkeypatch.setattr(wide, "sectors", lambda: {a: "Mat" for a in prices})
    on = days[90]
    monkeypatch.setattr(ff, "sector_washout", lambda p, **k: {
        a: pd.Series((p[a].index == on).astype(int), p[a].index) for a in p})
    out = ff.sector_washout_calmest(prices, k=2)
    assert [a for a in prices if out[a].sum()] == ["S0", "S1"] and out["S0"].loc[on] == 1
    assert sum(int(out[a].sum()) for a in prices) == 2                 # one buy each, on the turn day only
    part = ff.sector_washout_calmest({a: df.iloc[:91] for a, df in prices.items()}, k=2)
    assert all((out[a].iloc[:91] == part[a]).all() for a in prices)


def test_insider_underwater_turn_buys_at_the_turn_with_past_data_only(monkeypatch):
    """The under-water signal waits for the stock's (or its sector's) bounce: bought on the first day the
    3-day return is positive within `wait` sessions, never before; no turn in time, no trade."""
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=80)
    fall_then_turn = np.r_[np.linspace(100, 60, 56), np.linspace(60, 70, 24)]      # bottom at day 55
    still_falling = np.linspace(100, 50, 80)
    prices = {"TURN": pd.DataFrame({"Close": fall_then_turn}, index=days),
              "FALL": pd.DataFrame({"Close": still_falling}, index=days)}
    monkeypatch.setattr(wide, "sectors", lambda: {"TURN": "Tech", "FALL": "Energy"})
    monkeypatch.setattr(ff, "insider_underwater", lambda p, **k: {
        a: pd.Series((np.arange(len(df)) == 50).astype(int), df.index) for a, df in p.items()})
    c = fall_then_turn
    turn = next(k for k in range(50, 80) if c[k] / c[k - 3] > 1)          # first day up over 3 sessions
    assert 55 < turn <= 60
    out = ff.insider_underwater_turn(prices, confirm="stock", bounce=3, wait=10)
    assert np.flatnonzero(out["TURN"].to_numpy()).tolist() == [turn] and out["FALL"].sum() == 0
    sec = ff.insider_underwater_turn(prices, confirm="sector", bounce=3, wait=10)
    assert np.flatnonzero(sec["TURN"].to_numpy()).tolist() == [turn] and sec["FALL"].sum() == 0
    part = ff.insider_underwater_turn({a: df.iloc[:turn + 1] for a, df in prices.items()}, confirm="stock")
    assert all((out[a].iloc[:turn + 1] == part[a]).all() for a in prices)
    early = ff.insider_underwater_turn({a: df.iloc[:turn] for a, df in prices.items()}, confirm="stock")
    assert early["TURN"].sum() == 0                                     # not bought before the turn
    late = ff.insider_underwater_turn(prices, confirm="stock", bounce=3, wait=turn - 51)
    assert late["TURN"].sum() == 0                                      # no turn within `wait`: no trade


def test_insider_calm_fresh_turn_moves_the_calm_insider_buy_to_the_turn(monkeypatch):
    """insider_calm_fresh's signal, bought on the first day within `wait` sessions that the 3-day return
    turns positive (closes up to that day only); nothing before the turn, nothing without one."""
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2024-01-01", periods=60)
    dip_then_up = np.r_[np.linspace(50, 45, 33), np.linspace(45, 48, 27)]        # low at day 32
    prices = {"S": pd.DataFrame({"Close": dip_then_up}, index=days)}
    monkeypatch.setattr(wide, "sectors", lambda: {"S": "Health Care"})
    seen = {}

    def fake(p, **k):
        seen.update(k)
        return {a: pd.Series((np.arange(len(df)) == 30).astype(int), df.index) for a, df in p.items()}
    monkeypatch.setattr(ff, "insider_calm_fresh", fake)
    turn = next(k for k in range(30, 60) if dip_then_up[k] / dip_then_up[k - 3] > 1)
    out = ff.insider_calm_fresh_turn(prices, max_vol=0.5, confirm="stock", wait=10)
    assert seen == {"gap": 365, "max_vol": 0.5}
    assert np.flatnonzero(out["S"].to_numpy()).tolist() == [turn] and turn > 30
    early = ff.insider_calm_fresh_turn({"S": prices["S"].iloc[:turn]}, confirm="stock")
    assert early["S"].sum() == 0
    none = ff.insider_calm_fresh_turn(prices, confirm="stock", wait=turn - 31)
    assert none["S"].sum() == 0


def test_insider_underwater_z_measures_the_fall_in_the_stocks_own_volatility(monkeypatch):
    """The same fall under the insiders' price signals in a calm stock, not in a volatile one; the signal
    day uses closes and filings up to that day only (a later, cheaper purchase changes nothing before)."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=120)
    k = np.arange(120)
    calm_r = np.where(k % 2 == 0, 0.005, -0.005)
    calm_r[80:105] = -0.01                                           # a steady 22% slide from day 80
    wild_r = np.where(k % 2 == 0, 0.06, -0.06)
    wild_r[80:105] = -0.01
    calm = pd.Series(100 * np.exp(np.cumsum(np.r_[0, calm_r[1:]])), days)
    wild = pd.Series(100 * np.exp(np.cumsum(np.r_[0, wild_r[1:]])), days)
    prices = {"CALM": pd.DataFrame({"Close": calm}), "WILD": pd.DataFrame({"Close": wild})}
    t = pd.DataFrame([dict(ticker=a, owner="o1", filed=days[50], code="P", price=float(prices[a]["Close"].iloc[50]),
                           shares=1000) for a in prices]
                     + [dict(ticker="CALM", owner="o2", filed=days[115], code="P", price=1.0, shares=10**7)])
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    sigma = np.log(calm).diff().rolling(60, min_periods=40).std() * np.sqrt(21)
    deep = np.log(calm / calm.iloc[50]) <= -3.0 * sigma
    first = int(np.flatnonzero(deep.to_numpy() & (k > 50))[0])
    out = ff.insider_underwater_z(prices, buyers=1, z=3.0)
    assert np.flatnonzero(out["CALM"].to_numpy()).tolist() == [first] and 80 < first < 105
    assert out["WILD"].sum() == 0                                    # the same slide is noise for WILD
    cut = {a: df.iloc[:first + 1] for a, df in prices.items()}
    assert ff.insider_underwater_z(cut, buyers=1, z=3.0)["CALM"].iloc[-1] == 1   # known at that close
    cut = {a: df.iloc[:first] for a, df in prices.items()}
    assert ff.insider_underwater_z(cut, buyers=1, z=3.0)["CALM"].sum() == 0
    assert ff.insider_underwater_z(prices, buyers=2, z=3.0)["CALM"].iloc[:115].sum() == 0


def test_insider_reclaim_buys_back_at_the_insiders_price_after_the_dip(monkeypatch):
    """A stock falls 20% under the price an insider paid, then closes back at it: bought that day, only
    if the dip was within `within` sessions; nothing before the close that reclaims it."""
    from algo import finder_families as ff

    days = pd.bdate_range("2024-01-01", periods=70)
    close = np.r_[np.full(31, 100.0), np.linspace(98, 80, 10), 80 + 1.2 * np.arange(1, 30)]
    prices = {"S": pd.DataFrame({"Close": close}, index=days)}
    t = pd.DataFrame([dict(ticker="S", owner="o1", filed=days[20], code="P", price=100.0, shares=1000),
                      dict(ticker="S", owner="o2", filed=days[62], code="P", price=10.0, shares=10**6)])
    monkeypatch.setattr(ff, "_insider", lambda code="P": t)
    back = int(np.flatnonzero((close >= 100) & (np.arange(70) > 40))[0])
    last_under = int(np.flatnonzero(close <= 85)[-1])
    out = ff.insider_reclaim(prices, dip=0.15, within=20)["S"]
    assert np.flatnonzero(out.to_numpy()).tolist() == [back]
    assert ff.insider_reclaim(prices, dip=0.15, within=back - last_under - 1)["S"].sum() == 0
    assert ff.insider_reclaim(prices, dip=0.25, within=20)["S"].sum() == 0    # never 25% under
    early = ff.insider_reclaim({"S": prices["S"].iloc[:back]}, dip=0.15, within=20)["S"]
    assert early.sum() == 0


def test_net_buyback_buys_shrinking_share_counts_at_month_end_with_filed_counts_only(monkeypatch):
    """2026-12-06: the net buyback effect (Pontiff-Woodgate 2008). A company whose share count fell 2-25% in
    a year is bought at the month end; a count filed after the day is not used, and a fall over 25% (a
    reverse split, not a buyback) is left out."""
    from algo import finder_families as ff, fundamentals

    days = pd.bdate_range("2022-01-03", "2023-03-31")
    t = np.arange(len(days))
    prices = {a: pd.DataFrame({"Close": pd.Series(50 + 0.05 * t, index=days)}) for a in ["BUY", "ISSUE", "REV"]}
    d = lambda s: pd.Timestamp(s)  # noqa: E731
    sh = pd.DataFrame([
        ("BUY", "2021-12-31", "2022-02-10", 1000.0), ("BUY", "2022-12-31", "2023-02-15", 950.0),  # -5%
        ("ISSUE", "2021-12-31", "2022-02-10", 1000.0), ("ISSUE", "2022-12-31", "2023-02-15", 1100.0),
        ("REV", "2021-12-31", "2022-02-10", 1000.0), ("REV", "2022-12-31", "2023-02-15", 100.0),  # 1:10 reverse split
    ], columns=["ticker", "end", "filed", "val"]).assign(item="shares")
    sh["end"], sh["filed"] = pd.to_datetime(sh["end"]), pd.to_datetime(sh["filed"])
    monkeypatch.setattr(fundamentals, "load", lambda: sh)
    out = ff.net_buyback(prices, shrink=0.02, trend=0)
    hits = out["BUY"].index[out["BUY"] == 1]
    assert d("2023-02-28") in hits and all(h > d("2023-02-15") for h in hits)  # only once the count is filed
    assert all(h.to_period("M") != (h + pd.offsets.BDay(1)).to_period("M") for h in hits if h != days[-1])
    assert out["ISSUE"].sum() == 0 and out["REV"].sum() == 0
    assert ff.net_buyback(prices, shrink=0.10, trend=0)["BUY"].sum() == 0
    part = ff.net_buyback({a: df.loc[:"2023-02-28"] for a, df in prices.items()}, shrink=0.02, trend=0)
    assert (part["BUY"] == out["BUY"].loc[:"2023-02-28"]).all()  # later closes change nothing before
    assert "net_buyback" in ff.WIDE_FAMILIES


def test_insider_buyback_keeps_insider_buys_in_shrinking_companies_with_filed_counts_only(monkeypatch):
    """2026-12-07: insiders buying while the company buys back its shares (Babenko-Tserlukevich-Vedrashko
    2012). The share counts are those filed before the signal day; a later filing changes nothing."""
    from algo import finder_families as ff, fundamentals

    days = pd.bdate_range("2022-01-03", "2023-06-30")
    prices = {a: pd.DataFrame({"Close": 50.0}, index=days) for a in ["BUY", "FLAT", "LATE"]}
    on = pd.Timestamp("2023-03-15")
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series((p[a].index == on).astype(int), p[a].index) for a in p})
    sh = pd.DataFrame([
        ("BUY", "2021-12-31", "2022-02-10", 1000.0), ("BUY", "2022-12-31", "2023-02-15", 950.0),     # -5%, known
        ("FLAT", "2021-12-31", "2022-02-10", 1000.0), ("FLAT", "2022-12-31", "2023-02-15", 1000.0),
        ("LATE", "2021-12-31", "2022-02-10", 1000.0), ("LATE", "2022-12-31", "2023-03-20", 950.0),   # filed later
    ], columns=["ticker", "end", "filed", "val"]).assign(item="shares")
    sh["end"], sh["filed"] = pd.to_datetime(sh["end"]), pd.to_datetime(sh["filed"])
    monkeypatch.setattr(fundamentals, "load", lambda: sh)
    out = ff.insider_buyback(prices, buyers=1, shrink=0.02)
    assert out["BUY"].loc[on] == 1 and out["BUY"].sum() == 1
    assert out["FLAT"].sum() == 0 and out["LATE"].sum() == 0
    assert "insider_buyback" in ff.WIDE_FAMILIES


def test_insider_cash_earnings_keeps_insider_buys_with_cash_backed_profits_filed_before_the_day(monkeypatch):
    """2026-12-08: insiders buying in a company whose last 4 quarters of operating cash flow exceed its net
    income (low accruals, Sloan 1996). Only quarters filed before the signal day count; a company with a
    negative cash flow, profits above its cash flow, or a quarter filed after the day is left out."""
    from algo import finder_families as ff, fundamentals

    days = pd.bdate_range("2022-01-03", "2023-06-30")
    names = ["CASH", "ACCR", "BURN", "LATE"]
    prices = {a: pd.DataFrame({"Close": 50.0}, index=days) for a in names}
    on = pd.Timestamp("2023-03-15")
    monkeypatch.setattr(ff, "insider_cluster", lambda p, buyers, days: {
        a: pd.Series((p[a].index == on).astype(int), p[a].index) for a in p})
    ends = ["2022-03-31", "2022-06-30", "2022-09-30", "2022-12-31"]
    filed = ["2022-05-10", "2022-08-10", "2022-11-10", "2023-02-20"]
    late = filed[:3] + ["2023-03-20"]  # the 4th quarter filed after the signal day
    per = {  # ticker: (net income a quarter, operating cash flow a quarter, filing dates)
        "CASH": (10.0, 20.0, filed), "ACCR": (20.0, 5.0, filed), "BURN": (-30.0, -10.0, filed), "LATE": (10.0, 20.0, late)}
    rows = []
    for a, (ni, cfo, fl) in per.items():
        for e, f in zip(ends, fl):
            rows += [(a, "ni_q", e, f, ni), (a, "cfo_q", e, f, cfo)]
        rows.append((a, "assets", "2022-12-31", fl[-1], 1000.0))
    fd = pd.DataFrame(rows, columns=["ticker", "item", "end", "filed", "val"])
    fd["end"], fd["filed"] = pd.to_datetime(fd["end"]), pd.to_datetime(fd["filed"])
    monkeypatch.setattr(fundamentals, "load", lambda: fd)
    out = ff.insider_cash_earnings(prices, buyers=1, max_accr=0.0)
    assert out["CASH"].loc[on] == 1 and out["CASH"].sum() == 1  # (40 - 80) / 1000 = -0.04 <= 0
    assert out["ACCR"].sum() == 0 and out["BURN"].sum() == 0 and out["LATE"].sum() == 0
    assert ff.insider_cash_earnings(prices, buyers=1, max_accr=-0.05)["CASH"].sum() == 0
    assert "insider_cash_earnings" in ff.WIDE_FAMILIES


def test_earnings_run_up_buys_before_the_date_last_year_predicts_from_past_releases_only(monkeypatch):
    """2026-12-09: the earnings announcement premium (Frazzini-Lamont 2007, Barber et al. 2013). The next
    release is expected 52 weeks after last year's (same weekday); buy `lead` business days before. Only
    releases already out are used; a release in the last 45 days (this quarter already reported) cancels it,
    and later closes change nothing before."""
    from algo import finder_families as ff, wide

    days = pd.bdate_range("2022-01-03", "2023-12-29")
    prices = {a: pd.DataFrame({"Close": 50.0, "Volume": 1e6}, index=days) for a in ["ON", "EARLY", "NONE"]}
    rel = pd.DataFrame({"ticker": ["ON", "EARLY", "EARLY"],
                        "day": pd.to_datetime(["2022-04-28", "2022-04-28", "2023-04-14"])})
    monkeypatch.setattr(wide, "load_earnings", lambda: rel)
    out = ff.earnings_run_up(prices, lead=5)
    expected = pd.Timestamp("2023-04-27") - pd.offsets.BDay(5)  # 2022-04-28 + 364 days, 5 sessions before
    hits = out["ON"].index[out["ON"] == 1]
    assert list(hits) == [expected]
    assert out["EARLY"].sum() == 0  # reported on 14 Apr 2023, 6 days before: this quarter is done
    assert out["NONE"].sum() == 0
    part = ff.earnings_run_up({a: df.loc[:expected] for a, df in prices.items()}, lead=5)
    assert part["ON"].loc[expected] == 1 and part["ON"].sum() == 1  # known on the day itself
    assert "earnings_run_up" in ff.WIDE_FAMILIES

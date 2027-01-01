"""Strategy families for the finder, beyond the five textbook ones the live system trades.

Each family takes the whole universe (dict asset -> hourly bars, UTC bar starts) and returns
a signal per asset (+1 long, -1 short, 0 nothing) on the bar whose close triggers the trade
(the engine fills at the next bar's open). Only information known at that close is used.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .data import ASSET_CLASS, CRYPTO
from .indicators import atr

NY = "America/New_York"


def _panel(prices: dict, col: str = "Close") -> pd.DataFrame:
    return pd.DataFrame({a: df[col] for a, df in prices.items()})


def _entries(member: pd.DataFrame) -> pd.DataFrame:
    """1 on the bar an asset enters a set (not every bar it stays in it)."""
    m = member.fillna(False).astype(bool)
    return (m & ~m.shift(1, fill_value=False)).astype(int)


def _own(sig: pd.DataFrame, prices: dict) -> dict[str, pd.Series]:
    return {a: sig[a].reindex(df.index).fillna(0).astype(int) for a, df in prices.items() if a in sig}


def _session(df: pd.DataFrame) -> tuple[pd.Index, pd.Series]:
    ny = df.index.tz_localize("UTC").tz_convert(NY)
    day = pd.Index(ny.date)
    k = pd.Series(np.arange(len(df)), df.index).groupby(day).cumcount()
    return day, k


def xs_momentum(prices: dict, lookback: int = 120, top: int = 3) -> dict:
    """Cross-asset momentum: buy an asset when it enters the `top` strongest of the universe over
    the last `lookback` bars (ranked only among assets trading at that hour)."""
    ret = _panel(prices).pct_change(lookback, fill_method=None)
    rank = ret.rank(axis=1, ascending=False)
    return _own(_entries(rank <= top), prices)


def xs_reversal(prices: dict, lookback: int = 6, bottom: int = 3) -> dict:
    """Short-term reversal: buy an asset when it becomes one of the `bottom` worst over the last
    `lookback` bars (the trend filter keeps only those in a daily uptrend)."""
    ret = _panel(prices).pct_change(lookback, fill_method=None)
    rank = ret.rank(axis=1, ascending=True)
    return _own(_entries(rank <= bottom), prices)


def intraday_momentum(prices: dict, k: float = 0.5) -> dict:
    """Stocks / ETFs: a strong first half hour (move > k ATR) tends to carry into the last hour.
    Signal on the 14:00 New York bar's close, so the trade covers 15:00-16:00 (use a 1-bar exit)."""
    out = {}
    for a, df in prices.items():
        if a in CRYPTO:
            continue
        day, n = _session(df)
        first = df["Close"].where(n == 0) - df["Open"].where(n == 0)
        first = first.groupby(day).transform("first")
        z = first / atr(df)
        at = n == 5  # 9:30, 10, 11, 12, 13, 14 -> the 14:00 bar
        out[a] = (np.sign(z) * ((z.abs() > k) & at)).fillna(0).astype(int)
    return out


def gap_fade(prices: dict, g: float = 1.0) -> dict:
    """Stocks / ETFs: buy a gap down of more than `g` ATR at the open once the first bar closes
    (sell a gap up), for a move back toward the previous close."""
    out = {}
    for a, df in prices.items():
        if a in CRYPTO:
            continue
        day, n = _session(df)
        prev_close = df["Close"].shift(1)
        gap = (df["Open"] - prev_close) / atr(df)
        first = n == 0
        out[a] = ((first & (gap < -g)).astype(int) - (first & (gap > g)).astype(int)).fillna(0).astype(int)
    return out


def earnings_drift(prices: dict, x: float = 1.0) -> dict:
    """Stocks: after an earnings release, follow the first hour's reaction when it is larger than
    `x` ATR (post-earnings drift). Earnings dates are public in advance."""
    from . import news

    out = {}
    for a, df in prices.items():
        if ASSET_CLASS.get(a) != "stock":
            continue
        dates = {d.date() for d in news.earnings_dates(a)}
        if not dates:
            continue
        day, n = _session(df)
        prev_day = pd.Index([d - pd.Timedelta(days=1) for d in day])
        report = pd.Series([d in dates or p in dates for d, p in zip(day, prev_day)], df.index)  # before / after the bell
        move = (df["Close"] - df["Close"].shift(1)) / atr(df)
        s = (n == 0) & report
        out[a] = (np.sign(move) * (s & (move.abs() > x))).fillna(0).astype(int)
    return out


def volume_breakout(prices: dict, n: int = 20, m: float = 2.0) -> dict:
    """A new `n`-bar high on volume above `m` times its usual level (usual = same-hour average)."""
    out = {}
    for a, df in prices.items():
        hour = df.index.hour
        usual = df["Volume"].groupby(hour).transform(lambda v: v.rolling(20, min_periods=10).mean().shift(1))
        loud = df["Volume"] > m * usual
        up = df["Close"] > df["High"].rolling(n).max().shift(1)
        dn = df["Close"] < df["Low"].rolling(n).min().shift(1)
        out[a] = ((up & loud).astype(int) - (dn & loud).astype(int)).fillna(0).astype(int)
    return out


def liquidity_sweep(prices: dict, n: int = 7, k: float = 0.0) -> dict:
    """Liquidity sweep (stop hunt, false breakout): the bar trades below the lowest low of the previous
    `n` bars, where the longs' stops sit, then closes back above it by at least `k` ATR: the selling
    ran out, buy (the mirror above the highs: sell). n=7 is about the previous session on stock bars."""
    out = {}
    for a, df in prices.items():
        lo, hi = df["Low"].rolling(n).min().shift(1), df["High"].rolling(n).max().shift(1)
        room = k * atr(df)
        up = (df["Low"] < lo) & (df["Close"] > lo + room)
        dn = (df["High"] > hi) & (df["Close"] < hi - room)
        out[a] = (up.astype(int) - dn.astype(int)).fillna(0).astype(int)
    return out


def btc_lead(prices: dict, k: float = 1.0) -> dict:
    """Crypto: when bitcoin jumps more than `k` of its hourly ATR, buy the alt coins that have not
    followed yet (moved less than half as much)."""
    if "BTC" not in prices:
        return {}
    btc = prices["BTC"]
    b = (btc["Close"] - btc["Open"]) / atr(btc)
    out = {}
    for a in ("ETH", "SOL"):
        if a not in prices:
            continue
        df = prices[a]
        z = ((df["Close"] - df["Open"]) / atr(df)).reindex(b.index)
        lag = (b > k) & (z < 0.5 * b)
        lead_dn = (b < -k) & (z > 0.5 * b)
        out[a] = (lag.astype(int) - lead_dn.astype(int)).reindex(df.index).fillna(0).astype(int)
    return out


# family -> (function, parameter grid)
PANEL_FAMILIES = {
    "xs_momentum": (xs_momentum, {"lookback": [60, 120, 240], "top": [2, 4]}),
    "xs_reversal": (xs_reversal, {"lookback": [3, 6, 12], "bottom": [2, 4]}),
    "intraday_momentum": (intraday_momentum, {"k": [0.3, 0.6, 1.0]}),
    "gap_fade": (gap_fade, {"g": [0.5, 1.0, 2.0]}),
    "earnings_drift": (earnings_drift, {"x": [0.5, 1.0, 2.0]}),
    "volume_breakout": (volume_breakout, {"n": [10, 20], "m": [1.5, 2.5]}),
    "btc_lead": (btc_lead, {"k": [0.75, 1.5]}),
    # stop hunt below the recent lows / above the highs, then back inside (2026-10-20, user's idea)
    "liquidity_sweep": (liquidity_sweep, {"n": [7, 35], "k": [0.0, 0.25]}),
}


# ------------------------------------------------------------------ S&P 500, daily bars (data="daily500")
# Signals fire on a day's close and fill at the next open. Insider filings count from their filing
# date: a Form 4 accepted after the close is still only traded the next morning.

def _on_days(dates: pd.Series, index: pd.DatetimeIndex) -> np.ndarray:
    """Position of the first trading day on or after each date (len(index) when past the end)."""
    return index.searchsorted(pd.DatetimeIndex(dates).normalize(), side="left")


def _insider(code: str = "P"):
    from . import wide

    t = wide.load_insider()
    if t.empty:
        raise FileNotFoundError("no insider data (python -m algo.wide)")
    return t[t["code"] == code]


def insider_cluster(prices: dict, buyers: int = 2, days: int = 30) -> dict:
    """Several insiders buying their own stock in the open market within `days` days: the day the
    number of distinct buyers reaches `buyers` (one signal per cluster)."""
    t = _insider("P")
    out = {}
    for a, df in prices.items():
        g = t[t["ticker"] == a].sort_values("filed") if len(t) else t
        s = np.zeros(len(df), int)
        last = pd.Timestamp("1900-01-01")
        for f in g["filed"].drop_duplicates():
            win = g[(g["filed"] > f - pd.Timedelta(days=days)) & (g["filed"] <= f)]
            if win["owner"].nunique() >= buyers and f - last > pd.Timedelta(days=days):
                p = _on_days(pd.Series([f]), df.index)[0]
                if p < len(df):
                    s[p] = 1
                last = f
        out[a] = pd.Series(s, df.index)
    return out


def insider_big_buy(prices: dict, min_value: float = 250_000, officer: bool = True) -> dict:
    """One insider buying at least `min_value` dollars in the open market (an officer only, e.g. CEO
    or CFO, if `officer`): the filing day."""
    t = _insider("P")
    if len(t) and officer:
        t = t[t["role"].fillna("").str.contains("Officer", case=False)]
    out = {}
    for a, df in prices.items():
        g = t[t["ticker"] == a] if len(t) else t
        if len(g):
            v = g.groupby(["accession", "filed"])["value"].sum().reset_index()
            v = v[v["value"] >= min_value]
            pos = _on_days(v["filed"], df.index)
        else:
            pos = []
        s = np.zeros(len(df), int)
        s[[p for p in pos if p < len(df)]] = 1
        out[a] = pd.Series(s, df.index)
    return out


def momentum_12_1(prices: dict, top: float = 0.1) -> dict:
    """Classic momentum: at each month end, buy the stocks in the top `top` share of the 12-month
    return skipping the last month (entries only, the exit rule decides the hold)."""
    close = _panel(prices)
    ret = close.shift(21) / close.shift(252) - 1
    month_end = close.index.to_series().dt.to_period("M") != close.index.to_series().shift(-1).dt.to_period("M")
    rank = ret.rank(axis=1, pct=True, ascending=False)
    sig = ((rank <= top) & month_end.to_numpy()[:, None]).astype(int)
    return _own(sig, prices)


def reversal_5d(prices: dict, bottom: float = 0.05) -> dict:
    """Short-term reversal: buy the worst `bottom` share of the last five days (weekly, Fridays)."""
    close = _panel(prices)
    ret = close / close.shift(5) - 1
    friday = close.index.dayofweek == 4
    rank = ret.rank(axis=1, pct=True, ascending=True)
    return _own(((rank <= bottom) & friday[:, None]).astype(int), prices)


def high_52w(prices: dict, within: float = 0.02) -> dict:
    """Close within `within` of its 52-week high for the first time in a month (anchoring: investors
    hesitate to buy near the high, so good news there is priced in slowly)."""
    close = _panel(prices)
    near = close >= (1 - within) * close.rolling(252, min_periods=200).max()
    fresh = near & ~near.shift(1, fill_value=False).rolling(21, min_periods=1).max().astype(bool)
    return _own(fresh.astype(int), prices)


def insider_dip(prices: dict, buyers: int = 2, days: int = 30, drop: float = 0.10) -> dict:
    """Insiders buying after the stock fell: a cluster of open-market purchases (as insider_cluster)
    on a stock that is down more than `drop` from its close 20 trading days earlier. Insiders who
    buy into a fall are the classic contrarian signal (they know the business better than the
    sellers)."""
    cl = insider_cluster(prices, buyers=buyers, days=days)
    out = {}
    for a, s in cl.items():
        close = prices[a]["Close"]
        fell = close / close.shift(20) - 1 < -drop
        out[a] = (s.astype(bool) & fell).astype(int)
    return out


def earnings_reaction(prices: dict, z: float = 2.0, volume: float = 1.5, side: str = "up") -> dict:
    """Post-earnings drift: a stock that reacts strongly to its earnings release (the first session that
    could react: the release day if it came out before the 9:30 open, else the next) keeps drifting the
    same way for weeks. Buy at that session's close when the move is at least `z` times the stock's
    usual daily move (60 sessions before) on at least `volume` times its usual volume (20 sessions).
    side="down": the mirror image, buy the stocks that fell that hard (an overreaction that reverses:
    the 'up' version showed a strongly negative edge in 2017-2022 and 2023-25, so this idea was chosen
    after seeing the validation period; the vault is untouched).
    Release times: the SEC's 8-K item 2.02 filings (wide.load_earnings)."""
    from . import wide

    e = wide.load_earnings()
    out = {}
    for a, df in prices.items():
        s = np.zeros(len(df), int)
        days = e.loc[e["ticker"] == a, "day"]
        if len(days):
            close, vol = df["Close"].to_numpy(), df["Volume"].to_numpy(dtype=float)
            ret = np.r_[np.nan, close[1:] / close[:-1] - 1]
            sd = pd.Series(ret).rolling(60, min_periods=40).std().shift(1).to_numpy()
            usual = pd.Series(vol).rolling(20, min_periods=10).mean().shift(1).to_numpy()
            for p in np.unique(df.index.searchsorted(pd.DatetimeIndex(days), side="left")):
                if 0 < p < len(df) and sd[p] > 0 and usual[p] > 0:
                    move = ret[p] / sd[p] if side == "up" else -ret[p] / sd[p]
                    if move >= z and vol[p] / usual[p] >= volume:
                        s[p] = 1
        out[a] = pd.Series(s, df.index)
    return out


def earnings_run_up(prices: dict, lead: int = 5) -> dict:
    """The earnings announcement premium (Frazzini-Lamont 2007; Barber-De George-Lehavy-Trueman 2013, in 18
    countries): stocks earn more in the days before and at their scheduled earnings release, when attention
    and buying pressure peak. Companies keep their calendar, so the next release is expected 52 weeks after
    last year's (364 days: the same weekday); buy at the close `lead` business days before that date. Only
    releases already out are used (wide.load_earnings, SEC 8-K item 2.02); if the company has reported in
    the last 45 days, this quarter is done and there is no signal. Not an insider idea: a different source
    of edge, written down before scoring (2026-12-09), two versions."""
    from . import wide

    e = wide.load_earnings()
    out = {}
    for a, df in prices.items():
        s = pd.Series(0, df.index)
        rel = pd.DatetimeIndex(e.loc[e["ticker"] == a, "day"]).dropna().unique().sort_values()
        if len(rel) and len(df):
            for r in rel:
                sig = r + pd.Timedelta(days=364) - pd.offsets.BDay(lead)
                if sig < df.index[0] or sig > df.index[-1]:
                    continue
                if ((rel > sig - pd.Timedelta(days=45)) & (rel <= sig)).any():
                    continue  # already reported this quarter (only releases out by the signal day count)
                p = df.index.searchsorted(sig)  # that day, or the next session if it is a holiday
                if p < len(df):
                    s.iloc[p] = 1
        out[a] = s
    return out


def earnings_overreaction(prices: dict, z: float = 2.0, volume: float = 1.5) -> dict:
    """Buy the stocks that fell hard on their earnings (earnings_reaction with side='down')."""
    return earnings_reaction(prices, z=z, volume=volume, side="down")


def ml_rank(prices: dict, model: str = "gbm", top: float = 0.02, short: bool = False, fund: bool = False) -> dict:
    """The ML ranker (algo/ranker.py): every Friday, buy the stocks in the top `top` share of the
    walk-forward score (each score from a model trained only on the past). A signal every week the
    stock is in the top; the exit rule decides the hold."""
    from . import ranker

    s = ranker.scores(prices, model, short, fund)  # short: + FINRA short selling; fund: + SEC fundamentals
    out = {}
    if s.empty:
        return {a: pd.Series(0, df.index) for a, df in prices.items()}
    wide_ = s.unstack("stock")
    pick = wide_.rank(axis=1, pct=True, ascending=False) <= top
    for a, df in prices.items():
        sig = pick[a].astype(int) if a in pick else pd.Series(0, pick.index)
        out[a] = sig.reindex(df.index).fillna(0).astype(int)
    return out


def insider_ml(prices: dict, model: str = "ridge", keep: float = 0.3) -> dict:
    """Insider clusters (2+ buyers in 90 days) that the ML scorer (algo/insider_ml.py) keeps: the
    `keep` share it rates best, each score from a model fitted only on clusters already over."""
    from . import insider_ml as iml

    k = iml.kept(prices, model, keep)
    k = k[k["keep"]] if len(k) else k
    out = {}
    for a, df in prices.items():
        days = pd.DatetimeIndex(k.loc[k["stock"] == a, "date"]) if len(k) else pd.DatetimeIndex([])
        out[a] = pd.Series(df.index.isin(days).astype(int), df.index)
    return out


def insider_low_short(prices: dict, buyers: int = 2, days: int = 90, max_rank: float = 0.5) -> dict:
    """Insider clusters where short sellers are NOT betting against the stock: the day a cluster
    forms (insider_cluster) and the stock's 20-day short share of off-exchange volume (FINRA, known
    from the next session) ranks in the lowest `max_rank` share of the S&P 1500 that day."""
    from . import wide

    sig = insider_cluster(prices, buyers=buyers, days=days)
    sv = wide.load_short_volume()
    if sv.empty:
        return {a: s * 0 for a, s in sig.items()}
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    sv = sv.reindex(index=idx, columns=list(prices)).shift(1)  # published after the close
    rank = sv.rolling(20, min_periods=10).mean().rank(axis=1, pct=True)
    return {a: (s * (rank[a].reindex(s.index) <= max_rank)).astype(int) for a, s in sig.items()}


def insider_after_earnings(prices: dict, buyers: int = 2, window: int = 30, max_reaction: float = 0.0) -> dict:
    """Insiders buying right after their company's earnings: a cluster of open-market purchases
    (insider_cluster, 90 days) that forms within `window` sessions after an earnings release whose
    first-reaction session return was at most `max_reaction` (0.0: the market did not like it).
    Insiders may only trade in the window after results; buying after a bad reaction says they think
    the market got it wrong. Release times: SEC 8-K item 2.02 (wide.load_earnings); everything is
    known at the signal session's close."""
    from . import wide

    sig = insider_cluster(prices, buyers=buyers, days=90)
    e = wide.load_earnings()
    out = {}
    for a, df in prices.items():
        s = sig[a].to_numpy().copy()
        days = e.loc[e["ticker"] == a, "day"] if len(e) else []
        react = np.full(len(df), -1)  # the last earnings reaction session at or before each session
        if len(days):
            close = df["Close"].to_numpy()
            ret = np.r_[np.nan, close[1:] / close[:-1] - 1]
            for p in np.unique(df.index.searchsorted(pd.DatetimeIndex(days), side="left")):
                if 0 < p < len(df) and ret[p] <= max_reaction:
                    react[p] = p
            react = np.maximum.accumulate(react)
        idx = np.arange(len(df))
        ok = (react >= 0) & (idx - react <= window)
        out[a] = pd.Series((s.astype(bool) & ok).astype(int), df.index)
    return out


def insider_conviction(prices: dict, buyers: int = 2, min_bp: float = 5.0) -> dict:
    """Insider clusters where the insiders put real money in relative to the company's size: the day a
    cluster forms (insider_cluster, 90 days) and the dollars bought by insiders in those 90 days
    (filings up to that day) are at least `min_bp` basis points of the market value (shares outstanding
    from the last 10-Q / 10-K filed before that day, algo/fundamentals.py, times that day's close)."""
    from . import fundamentals

    sig = insider_cluster(prices, buyers=buyers, days=90)
    t = _insider("P")
    fd = fundamentals.load()
    shares = fd[fd["item"] == "shares"] if len(fd) else fd
    out = {}
    for a, df in prices.items():
        s = sig[a]
        days = s.index[s.to_numpy() > 0]
        keep = pd.Series(0, s.index)
        if len(days):
            g = t[t["ticker"] == a]
            sh = fundamentals._known(shares[shares["ticker"] == a], pd.DatetimeIndex(days)) if len(shares) else None
            for d in days:
                bought = g.loc[(g["filed"] > d - pd.Timedelta(days=90)) & (g["filed"] <= d), "value"].sum()
                n = sh.loc[d] if sh is not None else np.nan
                if n > 0 and bought / (n * df.at[d, "Close"]) * 1e4 >= min_bp:
                    keep.loc[d] = 1
        out[a] = keep.astype(int)
    return out


def insider_confirm(prices: dict, buyers: int = 2, wait: int = 20, ma: int = 50) -> dict:
    """Insider clusters, bought only once the price confirms them: after a cluster forms
    (insider_cluster, 90 days), the first session within `wait` sessions (the cluster day included)
    whose close crosses above its `ma`-session average. Insiders are often early; waiting for the
    turn should cut the trades that keep falling. One signal per cluster; closes up to that day only."""
    sig = insider_cluster(prices, buyers=buyers, days=90)
    out = {}
    for a, df in prices.items():
        close = df["Close"]
        avg = close.rolling(ma, min_periods=ma).mean()
        cross = ((close > avg) & (close.shift(1) <= avg.shift(1))).to_numpy()
        above = (close > avg).to_numpy()
        s = np.zeros(len(df), int)
        for p in np.flatnonzero(sig[a].to_numpy() > 0):
            hit = [q for q in range(p, min(p + wait, len(df))) if cross[q] or (q == p and above[q])]
            if hit:
                s[hit[0]] = 1
        out[a] = pd.Series(s, df.index)
    return out


def insider_sector_wave(prices: dict, buyers: int = 2, companies: int = 3, window: int = 30) -> dict:
    """Insider clusters that come in a sector-wide wave: the day a cluster forms (insider_cluster,
    90 days) and at least `companies` different companies of the same sector (this one included) had a
    cluster form within the last `window` calendar days. Insiders across a whole sector buying at once
    says more about the sector's next months than one company alone. Signals up to that day only."""
    from . import wide

    sig = insider_cluster(prices, buyers=buyers, days=90)
    sector = wide.sectors()
    days = {a: s.index[s.to_numpy() > 0] for a, s in sig.items()}
    by_sector: dict[str, list] = {}
    for a, ds in days.items():
        for d in ds:
            by_sector.setdefault(sector.get(a, "?"), []).append((d, a))
    out = {}
    for a, s in sig.items():
        keep = pd.Series(0, s.index)
        events = by_sector.get(sector.get(a, "?"), [])
        for d in days[a]:
            names = {b for (e, b) in events if d - pd.Timedelta(days=window) < e <= d}
            if len(names) >= companies and sector.get(a):
                keep.loc[d] = 1
        out[a] = keep.astype(int)
    return out


def insider_fresh(prices: dict, buyers: int = 2, gap: int = 730) -> dict:
    """Clusters of "opportunistic" insiders (Cohen, Malloy and Pomorski 2012): only purchases by an insider
    who had not bought this stock in the `gap` calendar days before count. Routine buyers (every year, same
    month) carry little news; an insider buying for the first time in years does. The day the number of
    distinct fresh buyers within 90 days reaches `buyers` (one signal per cluster). Filings up to that day
    only (the data starts in 2016: in the first `gap` days everyone looks fresh)."""
    return _fresh(prices, _insider("P"), buyers, gap)


def _fresh(prices: dict, t: pd.DataFrame, buyers: int, gap: int) -> dict:
    t = t.sort_values("filed") if len(t) else t
    if len(t):
        t = t.drop_duplicates(["ticker", "owner", "filed"])
        prev = t.groupby(["ticker", "owner"])["filed"].shift(1)
        t = t[prev.isna() | (t["filed"] - prev > pd.Timedelta(days=gap))]
    out = {}
    for a, df in prices.items():
        g = t[t["ticker"] == a] if len(t) else t
        s = np.zeros(len(df), int)
        last = pd.Timestamp("1900-01-01")
        for f in g["filed"].drop_duplicates() if len(g) else []:
            win = g[(g["filed"] > f - pd.Timedelta(days=90)) & (g["filed"] <= f)]
            if win["owner"].nunique() >= buyers and f - last > pd.Timedelta(days=90):
                p_ = _on_days(pd.Series([f]), df.index)[0]
                if p_ < len(df):
                    s[p_] = 1
                last = f
        out[a] = pd.Series(s, df.index)
    return out


def insider_fresh_officer(prices: dict, buyers: int = 1, gap: int = 365) -> dict:
    """insider_fresh, counting only officers (CEO, CFO, ... per the Form 4 role): the people who run the
    company and know its next quarters best. An officer buying for the first time in `gap` days, alone
    (`buyers`=1) or with another fresh officer within 90 days. Filings up to that day only."""
    t = _insider("P")
    if len(t):
        t = t[t["role"].fillna("").str.contains("Officer", case=False)]
    return _fresh(prices, t, buyers, gap)


def insider_fresh_wave(prices: dict, buyers: int = 2, companies: int = 3, window: int = 30) -> dict:
    """The two best 13/14 ideas together: a cluster of fresh insider buyers (insider_fresh, first purchase
    in 180 days) on a day when at least `companies` companies of the same sector (this one included) had
    an insider cluster (insider_cluster, 2 buyers in 90 days) within the last `window` calendar days.
    Each edge alone fails only the luck check; if they are partly independent, together they should
    keep the better trades. Filings and clusters up to that day only."""
    from . import wide

    fresh = insider_fresh(prices, buyers=buyers, gap=180)
    clusters = insider_cluster(prices, buyers=2, days=90)
    sector = wide.sectors()
    events: dict[str, list] = {}
    for a, sig in clusters.items():
        for d in sig.index[sig.to_numpy() > 0]:
            events.setdefault(sector.get(a, "?"), []).append((d, a))
    out = {}
    for a, sig in fresh.items():
        keep = pd.Series(0, sig.index)
        sec = sector.get(a)
        for d in sig.index[sig.to_numpy() > 0]:
            names = {b for (e, b) in events.get(sec, []) if d - pd.Timedelta(days=window) < e <= d}
            if sec and len(names | {a}) >= companies:
                keep.loc[d] = 1
        out[a] = keep.astype(int)
    return out


def insider_underwater(prices: dict, buyers: int = 2, discount: float = 0.10) -> dict:
    """Buy below the insiders' own price: the first close at least `discount` under the average price
    (value-weighted) that `buyers` or more distinct insiders paid in open-market purchases filed in the
    last 90 calendar days. Insiders rarely buy to lose; a stock trading well below where several of them
    just bought is either a mistake by them or a bargain. One signal per 90 days per stock; filings and
    closes up to that day only."""
    t = _insider("P")
    if len(t):
        t = t[(t["price"] > 0) & (t["shares"] > 0)].sort_values("filed")
    by = dict(tuple(t.groupby("ticker"))) if len(t) else {}
    out = {}
    for a, df in prices.items():
        s = np.zeros(len(df), int)
        g = by.get(a)
        if g is not None:
            filed = pd.DatetimeIndex(g["filed"]).normalize().to_numpy()
            val = np.concatenate([[0.0], np.cumsum((g["price"] * g["shares"]).to_numpy(float))])
            sh = np.concatenate([[0.0], np.cumsum(g["shares"].to_numpy(float))])
            owners = g["owner"].to_numpy()
            idx = df.index.to_numpy()
            hi = np.searchsorted(filed, idx, side="right")                            # filed <= d
            lo = np.searchsorted(filed, idx - np.timedelta64(90, "D"), side="right")  # filed > d - 90
            close = df["Close"].to_numpy(float)
            last = None
            for i in np.flatnonzero(hi > lo):
                d = df.index[i]
                if last is not None and d - last <= pd.Timedelta(days=90):
                    continue
                vwap = (val[hi[i]] - val[lo[i]]) / (sh[hi[i]] - sh[lo[i]])
                if close[i] <= vwap * (1 - discount) and len(set(owners[lo[i]:hi[i]])) >= buyers:
                    s[i] = 1
                    last = d
        out[a] = pd.Series(s, df.index)
    return out


def _once_per(days_sig: list, index: pd.DatetimeIndex, gap: int = 90) -> np.ndarray:
    """1 on each signal position (sorted, < len(index)), keeping one per `gap` calendar days."""
    s = np.zeros(len(index), int)
    last = None
    for i in sorted(set(days_sig)):
        if i >= len(index):
            break
        if last is None or index[i] - last > pd.Timedelta(days=gap):
            s[i] = 1
            last = index[i]
    return s


def insider_clean(prices: dict, buyers: int = 1, quiet: int = 180) -> dict:
    """Insider buying with no insider selling: the day `buyers` or more distinct insiders have filed
    open-market purchases within 30 days, while no insider sale (Form 4 code S) was filed in the `quiet`
    calendar days up to that day. Buying while colleagues also sell is often diversification noise; buying
    while nobody sells is a cleaner vote. One signal per 90 days per stock; filings up to that day only."""
    buys, sells = _insider("P"), _insider("S")
    bb = dict(tuple(buys.sort_values("filed").groupby("ticker"))) if len(buys) else {}
    ss = {a: pd.DatetimeIndex(g["filed"]).normalize().sort_values()
          for a, g in sells.groupby("ticker")} if len(sells) else {}
    out = {}
    for a, df in prices.items():
        g, hits = bb.get(a), []
        if g is not None:
            filed = pd.DatetimeIndex(g["filed"]).normalize()
            owners = g["owner"].to_numpy()
            sold = ss.get(a, pd.DatetimeIndex([]))
            for j, d in enumerate(filed):
                if len(set(owners[(filed > d - pd.Timedelta(days=30)) & (filed <= d)])) < buyers:
                    continue
                if ((sold > d - pd.Timedelta(days=quiet)) & (sold <= d)).any():
                    continue
                hits.append(int(_on_days(pd.Series([d]), df.index)[0]))
        out[a] = pd.Series(_once_per(hits, df.index), df.index)
    return out


def insider_repeat(prices: dict, buys: int = 2, window: int = 60) -> dict:
    """One insider coming back for more: the day the same person files their `buys`-th open-market
    purchase of the stock within `window` calendar days (separate filing days). Adding again after a
    first buy shows more conviction than a single purchase. One signal per 90 days per stock; filings up
    to that day only."""
    t = _insider("P")
    by = dict(tuple(t.sort_values("filed").groupby("ticker"))) if len(t) else {}
    out = {}
    for a, df in prices.items():
        g, hits = by.get(a), []
        if g is not None:
            for _, h in g.groupby("owner"):
                days = pd.DatetimeIndex(h["filed"]).normalize().unique().sort_values()
                for k in range(buys - 1, len(days)):
                    if days[k] - days[k - buys + 1] <= pd.Timedelta(days=window):
                        hits.append(int(_on_days(pd.Series([days[k]]), df.index)[0]))
        out[a] = pd.Series(_once_per(hits, df.index), df.index)
    return out


def insider_track_record(prices: dict, past: int = 2, hit: float = 0.67, horizon: int = 60) -> dict:
    """An insider with a record buys again: the filing day of an open-market purchase by someone whose
    earlier purchases (any of our stocks, at least `past` of them) ended higher `horizon` sessions after
    their filing day at least `hit` of the time. Insiders differ (Cohen-Malloy-Pomorski 2012: routine
    buyers carry no information, the others do); a record of buys that worked is a plain way to tell them
    apart. An earlier buy counts only once its `horizon` sessions have closed by the signal day, so the
    record uses closes up to that day only. One signal per stock per 90 days. Written down before scoring
    (2026-12-10), a few versions."""
    t = _insider("P")
    out = {a: pd.Series(0, df.index) for a, df in prices.items()}
    t = t[t["ticker"].isin(list(prices))] if len(t) else t
    if not len(t):
        return out
    buys = t.assign(day=pd.to_datetime(t["filed"]).dt.normalize())[["owner", "ticker", "day"]].drop_duplicates()
    rec = []
    for a, g in buys.groupby("ticker"):
        idx, close = prices[a].index, prices[a]["Close"].to_numpy(dtype=float)
        for (o, _), p in zip(g[["owner", "day"]].itertuples(index=False), _on_days(g["day"], idx)):
            if p < len(idx):
                q = p + horizon
                rec.append((o, a, idx[p], int(p), idx[q] if q < len(idx) else pd.NaT,
                            close[q] / close[p] - 1 if q < len(idx) and close[p] > 0 else np.nan))
    r = pd.DataFrame(rec, columns=["owner", "ticker", "on", "p", "known", "ret"])
    hits = {a: [] for a in prices}
    for _, g in r.groupby("owner"):
        done = g.dropna(subset=["known", "ret"])
        for row in g.itertuples(index=False):
            prev = done[done["known"] <= row.on]  # outcomes closed by this filing day's close
            if len(prev) >= past and (prev["ret"] > 0).mean() >= hit:
                hits[row.ticker].append(row.p)
    for a, df in prices.items():
        out[a] = pd.Series(_once_per(hits[a], df.index), df.index)
    return out


def insider_tax_loss(prices: dict, buyers: int = 1, drop: float = 0.25) -> dict:
    """Insiders buying the year's big losers while tax-loss selling presses on them: an insider purchase
    (insider_cluster, `buyers` within 30 days, the filing day) from 15 November to 31 December, in a stock
    down at least `drop` since the last close of the previous year (closes up to the signal day). Selling
    to book tax losses pushes the year's losers down into December and they tend to recover in January
    (Roll 1983, Reinganum 1983); an insider buying then says the fall is not about the company. Written
    down before scoring (2026-12-11), a few versions."""
    sig = insider_cluster(prices, buyers=buyers, days=30)
    out = {}
    for a, s in sig.items():
        close = prices[a]["Close"]
        year_end = close.groupby(close.index.year).last()  # each year's last close
        prev = pd.Series(close.index.year - 1, close.index).map(year_end)  # the previous year's, by day
        ytd = close / prev - 1
        season = ((close.index.month == 11) & (close.index.day >= 15)) | (close.index.month == 12)
        out[a] = ((s > 0) & season & (ytd <= -drop)).astype(int)
    return out


def insider_track_low_short(prices: dict, past: int = 1, max_rank: float = 0.3) -> dict:
    """Two of the best ideas so far together: an insider whose earlier buys worked buys again
    (insider_track_record, 13/14 on 11 Dec) in a stock short sellers stay away from (20-day short share
    of off-exchange volume, FINRA, known from the next session, in the lowest `max_rank` of the universe
    that day: the filter of account A's rule, which passed its vault test). Two informed sides pointing
    the same way. Written down before scoring (2026-12-14), a few versions."""
    from . import wide

    sig = insider_track_record(prices, past=past, hit=0.67)
    sv = wide.load_short_volume()
    if sv.empty:
        return {a: s * 0 for a, s in sig.items()}
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    sv = sv.reindex(index=idx, columns=list(prices)).shift(1)  # published after the close
    rank = sv.rolling(20, min_periods=10).mean().rank(axis=1, pct=True)
    return {a: (s * (rank[a].reindex(s.index) <= max_rank)).astype(int) for a, s in sig.items()}


def insider_market_stress(prices: dict, buyers: int = 1, drop: float = 0.05) -> dict:
    """Insiders buying while the whole market is falling: an insider cluster (insider_cluster, 30 days)
    kept only when the median stock of the universe lost at least `drop` over the last 20 sessions
    (closes up to the signal day). Insiders who buy into a broad sell-off are betting on their own
    company, not on the market; forced selling by funds can push good stocks too low."""
    sig = insider_cluster(prices, buyers=buyers, days=30)
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    close = pd.DataFrame({a: df["Close"] for a, df in prices.items()}).reindex(idx)
    market = (close / close.shift(20) - 1).median(axis=1)
    stressed = market <= -drop
    return {a: (s.astype(bool) & stressed.reindex(s.index).fillna(False).to_numpy()).astype(int)
            for a, s in sig.items()}


TOP_TITLES = {"ceo": r"\bCEO\b|CHIEF EXECUTIVE",
              "ceo_cfo": r"\bCEO\b|CHIEF EXECUTIVE|\bCFO\b|CHIEF FINANCIAL"}


def insider_top_exec(prices: dict, min_value: float = 100_000, who: str = "ceo") -> dict:
    """The boss buys: an open-market purchase of at least `min_value` dollars (one filing day, summed)
    by the chief executive (who='ceo') or the chief executive or finance officer (who='ceo_cfo'), from
    the Form 4 title. They know the company best and buy with their own money. One signal per 90 days
    per stock; filings up to that day only."""
    t = _insider("P")
    if len(t):
        t = t[t["title"].fillna("").str.upper().str.contains(TOP_TITLES[who], regex=True)]
        t = t.assign(day=pd.DatetimeIndex(t["filed"]).normalize())
        t = t.groupby(["ticker", "owner", "day"], as_index=False)["value"].sum()
        t = t[t["value"] >= min_value]
    by = {a: g["day"] for a, g in t.groupby("ticker")} if len(t) else {}
    out = {}
    for a, df in prices.items():
        d = by.get(a)
        hits = list(_on_days(d, df.index)) if d is not None else []
        out[a] = pd.Series(_once_per(hits, df.index), df.index)
    return out


_VOTES_CACHE: dict = {}


def _insider_votes(prices: dict) -> dict:
    """Signals of five different insider ideas (one version each, chosen before this family existed),
    computed once per price panel."""
    key = (id(prices), len(prices))
    if key not in _VOTES_CACHE:
        _VOTES_CACHE.clear()
        _VOTES_CACHE[key] = {
            "fresh": insider_fresh(prices, buyers=2, gap=365),
            "underwater": insider_underwater(prices, buyers=1, discount=0.10),
            "top_exec": insider_top_exec(prices, min_value=100_000, who="ceo_cfo"),
            "clean": insider_clean(prices, buyers=1, quiet=180),
            "after_earnings": insider_after_earnings(prices, buyers=2, window=30)}
    return _VOTES_CACHE[key]


def insider_consensus(prices: dict, votes: int = 2, window: int = 20) -> dict:
    """Several insider ideas agree: the day at least `votes` of five different insider signals
    (fresh buyers, buying under the insiders' price, the CEO/CFO buying, buying while nobody sells,
    buying after a bad earnings reaction) have fired on the stock within the last `window` sessions.
    Each idea alone is close but fails the luck check; stocks where several agree should carry more
    edge per trade. One signal per 90 days per stock; every vote uses data up to its own day."""
    comp = _insider_votes(prices)
    out = {}
    for a, df in prices.items():
        fired = np.zeros(len(df), int)
        for c in comp.values():
            v = c[a].to_numpy() > 0
            fired += pd.Series(v).rolling(window, min_periods=1).max().to_numpy().astype(int)
        hits = list(np.flatnonzero(fired >= votes))
        out[a] = pd.Series(_once_per(hits, df.index), df.index)
    return out


def insider_deep_value(prices: dict, buyers: int = 1, below: float = 0.3) -> dict:
    """Insiders buying a stock far below its one-year high: an insider cluster (insider_cluster, 30
    days) on a day the close is at least `below` under the highest close of the last 252 sessions.
    Insiders buying after a long, deep fall are the classic contrarian signal (different from a
    short 20-day dip). Closes up to the signal day only."""
    sig = insider_cluster(prices, buyers=buyers, days=30)
    out = {}
    for a, df in prices.items():
        c = df["Close"]
        deep = (c <= c.rolling(252, min_periods=126).max() * (1 - below)).to_numpy()
        out[a] = pd.Series((sig[a].to_numpy().astype(bool) & deep).astype(int), df.index)
    return out


def insider_sector_laggard(prices: dict, buyers: int = 1, lag: float = 0.10) -> dict:
    """Insiders buying the laggard of its sector: an insider cluster (insider_cluster, 30 days) on a day
    the stock's 60-session return trails the median of its sector (wide.sectors) by at least `lag`.
    A stock that fell behind its peers is more likely company-specific bad news; insiders buying it
    say the news is overdone. Closes up to the signal day only."""
    from . import wide

    sig = insider_cluster(prices, buyers=buyers, days=30)
    sector = wide.sectors()
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    close = pd.DataFrame({a: df["Close"] for a, df in prices.items()}).reindex(idx)
    r60 = close / close.shift(60) - 1
    groups: dict[str, list] = {}
    for a in r60.columns:
        groups.setdefault(sector.get(a, "?"), []).append(a)
    by_group = {g: r60[cols].median(axis=1) for g, cols in groups.items()}
    med = pd.DataFrame({a: by_group[sector.get(a, "?")] for a in r60.columns})
    behind = (r60 <= med - lag) & pd.Series({a: bool(sector.get(a)) for a in r60.columns})
    return {a: (s.astype(bool) & behind[a].reindex(s.index).fillna(False).to_numpy()).astype(int)
            for a, s in sig.items()}


def insider_low_vol(prices: dict, buyers: int = 1, max_rank: float = 0.3) -> dict:
    """Insiders buying a quiet stock: an insider cluster (insider_cluster, 30 days) in a stock whose
    60-session volatility of daily returns ranks in the calmest `max_rank` of the universe that day.
    The same insider edge with less day-to-day noise should give a steadier result per trade (the luck
    check rewards a higher Sharpe, not a bigger average). Closes up to the signal day only."""
    sig = insider_cluster(prices, buyers=buyers, days=30)
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    close = pd.DataFrame({a: df["Close"] for a, df in prices.items()}).reindex(idx)
    vol = close.pct_change(fill_method=None).rolling(60, min_periods=40).std()
    calm = vol.rank(axis=1, pct=True) <= max_rank
    return {a: (s.astype(bool) & calm[a].reindex(s.index).fillna(False).to_numpy()).astype(int)
            for a, s in sig.items()}


def insider_high_short(prices: dict, buyers: int = 1, min_rank: float = 0.7) -> dict:
    """The opposite bet of insider_low_short: insiders buying a stock that short sellers ARE betting
    against, i.e. its 20-day short share of off-exchange volume (FINRA, known from the next session)
    ranks in the top `1 - min_rank` of the universe that day. When the insiders are right the shorts
    have to buy back (a squeeze). Insider cluster over 30 days; data up to the signal day only."""
    from . import wide

    sig = insider_cluster(prices, buyers=buyers, days=30)
    sv = wide.load_short_volume()
    if sv.empty:
        return {a: s * 0 for a, s in sig.items()}
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    sv = sv.reindex(index=idx, columns=list(prices)).shift(1)  # published after the close
    rank = sv.rolling(20, min_periods=10).mean().rank(axis=1, pct=True)
    return {a: (s * (rank[a].reindex(s.index) >= min_rank)).astype(int) for a, s in sig.items()}


def insider_momentum(prices: dict, buyers: int = 1, min_rank: float = 0.7) -> dict:
    """Insiders adding to a winner: an insider cluster (30 days) in a stock whose 120-session return
    ranks in the top `1 - min_rank` of the universe that day. Most insider ideas so far buy weakness;
    this one tests whether insiders buying strength (momentum + insider conviction) is steadier.
    Closes up to the signal day only."""
    sig = insider_cluster(prices, buyers=buyers, days=30)
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    close = pd.DataFrame({a: df["Close"] for a, df in prices.items()}).reindex(idx)
    rank = (close / close.shift(120) - 1).rank(axis=1, pct=True)
    strong = rank >= min_rank
    return {a: (s.astype(bool) & strong[a].reindex(s.index).fillna(False).to_numpy()).astype(int)
            for a, s in sig.items()}


def insider_turn(prices: dict, buyers: int = 1, window: int = 20) -> dict:
    """Insiders bought a falling stock; wait for the turn: an insider cluster (30 days) on a day the
    close is under its 50-session average, then the signal is the first close back above the 20-session
    average within `window` sessions after it (none: no trade). The near-misses buy weakness at once and
    fail on decay and shelf life; waiting for the price to agree should skip the falling knives.
    Closes up to the signal day only."""
    sig = insider_cluster(prices, buyers=buyers, days=30)
    out = {}
    for a, df in prices.items():
        c = df["Close"]
        ma20 = c.rolling(20, min_periods=20).mean()
        weak = (c < c.rolling(50, min_periods=50).mean()).to_numpy()
        cross = ((c > ma20) & (c.shift(1) <= ma20.shift(1))).to_numpy()
        s = np.zeros(len(df), int)
        for i in np.flatnonzero(sig[a].to_numpy().astype(bool) & weak):
            after = np.flatnonzero(cross[i + 1:i + 1 + window])
            if len(after):
                s[i + 1 + after[0]] = 1
        out[a] = pd.Series(s, df.index)
    return out


def _opportunistic(t: pd.DataFrame, years: int) -> pd.DataFrame:
    """The purchases that break the insider's habit: not routine, where routine means the same insider
    bought the same stock in the same calendar month in each of the `years` previous years (Cohen-
    Malloy-Pomorski 2012). Only filings of earlier years decide."""
    if not len(t):
        return t
    t = t.assign(year=t["filed"].dt.year, month=t["filed"].dt.month)
    seen = set(zip(t["ticker"], t["owner"], t["year"], t["month"]))
    routine = np.array([all((tk, ow, y - k, m) in seen for k in range(1, years + 1))
                        for tk, ow, y, m in zip(t["ticker"], t["owner"], t["year"], t["month"])], bool)
    return t[~routine]


def _clusters(t: pd.DataFrame, prices: dict, buyers: int, days: int = 30) -> dict:
    """The day `buyers` distinct insiders have bought within `days` days (one signal per cluster)."""
    out = {}
    for a, df in prices.items():
        g = t[t["ticker"] == a].sort_values("filed") if len(t) else t
        s = np.zeros(len(df), int)
        last = pd.Timestamp("1900-01-01")
        for f in g["filed"].drop_duplicates():
            win = g[(g["filed"] > f - pd.Timedelta(days=days)) & (g["filed"] <= f)]
            if win["owner"].nunique() >= buyers and f - last > pd.Timedelta(days=days):
                p = _on_days(pd.Series([f]), df.index)[0]
                if p < len(df):
                    s[p] = 1
                last = f
        out[a] = pd.Series(s, df.index)
    return out


def insider_opportunistic(prices: dict, buyers: int = 1, years: int = 2) -> dict:
    """Insider buys that break the insider's habit (Cohen-Malloy-Pomorski 2012): a purchase is routine
    when the same insider also bought the same stock in the same calendar month in each of the `years`
    previous years (a yearly plan, no news in it), opportunistic otherwise. Signal: the day `buyers`
    distinct insiders have bought opportunistically within 30 days (one signal per cluster). Only
    filings of earlier years decide what is routine."""
    return _clusters(_opportunistic(_insider("P"), years), prices, buyers)


def insider_opportunistic_low_short(prices: dict, buyers: int = 1, max_rank: float = 0.3) -> dict:
    """The two best ideas together: an opportunistic insider cluster (insider_opportunistic, 1 year of
    habit) in a stock short sellers are not betting against (20-day short share of off-exchange volume,
    FINRA, known from the next session, in the lowest `max_rank` of the universe that day; account D's
    filter). Two independent votes should give a steadier edge, the luck check's weak point."""
    from . import wide

    sig = insider_opportunistic(prices, buyers=buyers, years=1)
    sv = wide.load_short_volume()
    if sv.empty:
        return {a: s * 0 for a, s in sig.items()}
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    sv = sv.reindex(index=idx, columns=list(prices)).shift(1)  # published after the close
    rank = sv.rolling(20, min_periods=10).mean().rank(axis=1, pct=True)
    return {a: (s * (rank[a].reindex(s.index) <= max_rank)).astype(int) for a, s in sig.items()}


def insider_opportunistic_exec(prices: dict, who: str = "ceo_cfo", years: int = 1) -> dict:
    """The boss breaks the habit: an opportunistic purchase (insider_opportunistic) by the chief
    executive (who='ceo') or the chief executive or finance officer ('ceo_cfo'), from the Form 4 title.
    One signal per 30 days per stock."""
    t = _opportunistic(_insider("P"), years)
    if len(t):
        t = t[t["title"].fillna("").str.upper().str.contains(TOP_TITLES[who], regex=True)]
    return _clusters(t, prices, buyers=1)


def insider_opportunistic_wave(prices: dict, companies: int = 3, window: int = 30) -> dict:
    """The best campaign (insider_sector_wave) and the newest 13/14 (insider_opportunistic) together: an
    opportunistic insider buy (1 year of habit) on a day when at least `companies` companies of the same
    sector (this one included) had an opportunistic insider buy within the last `window` calendar days.
    Insiders across a sector breaking their habits at once is news about the sector, not one company's
    yearly plan. Filings up to that day only."""
    from . import wide

    sig = insider_opportunistic(prices, buyers=1, years=1)
    sector = wide.sectors()
    events: dict[str, list] = {}
    for a, s in sig.items():
        for d in s.index[s.to_numpy() > 0]:
            events.setdefault(sector.get(a, "?"), []).append((d, a))
    out = {}
    for a, s in sig.items():
        keep = pd.Series(0, s.index)
        sec = sector.get(a)
        for d in s.index[s.to_numpy() > 0]:
            names = {b for (e, b) in events.get(sec, []) if d - pd.Timedelta(days=window) < e <= d}
            if sec and len(names | {a}) >= companies:
                keep.loc[d] = 1
        out[a] = keep.astype(int)
    return out


def momentum_low_short(prices: dict, top: float = 0.1, max_rank: float = 0.3) -> dict:
    """Market data only, no insiders: momentum winners short sellers stay away from. At each month end,
    the stocks in the top `top` share of the 12-month return skipping the last month (momentum_12_1)
    whose 20-day short share of off-exchange volume (FINRA, known from the next session) ranks in the
    lowest `max_rank` of the universe that day. Heavily shorted stocks do worse (Boehmer-Jones-Zhang
    2008); the winners nobody bets against should keep momentum's edge with fewer of its crashes."""
    from . import wide

    sig = momentum_12_1(prices, top=top)
    sv = wide.load_short_volume()
    if sv.empty:
        return {a: s * 0 for a, s in sig.items()}
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    sv = sv.reindex(index=idx, columns=list(prices)).shift(1)  # published after the close
    rank = sv.rolling(20, min_periods=10).mean().rank(axis=1, pct=True)
    return {a: (s * (rank[a].reindex(s.index) <= max_rank)).astype(int) for a, s in sig.items()}


def short_retreat(prices: dict, ratio: float = 0.6, gap: int = 30) -> dict:
    """Short sellers pulling back: the 5-day average short share of off-exchange volume (FINRA, published
    each evening, so used from the next session) falls to at most `ratio` of its 60-day average. Short
    sellers are informed traders (Boehmer-Jones-Zhang 2008, "Which shorts are informed?"): when they leave
    a stock in numbers, the bad news they bet on is out or was wrong. Market data only, no insiders; one
    signal per stock per `gap` calendar days. Written down before scoring (2026-12-12), two versions."""
    from . import wide

    sv = wide.load_short_volume()
    if sv.empty:
        return {a: pd.Series(0, df.index) for a, df in prices.items()}
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    sv = sv.reindex(index=idx, columns=list(prices)).shift(1)  # published after the close
    fast = sv.rolling(5, min_periods=5).mean()
    slow = sv.rolling(60, min_periods=40).mean()
    hit = (fast <= ratio * slow) & (slow > 0)
    out = {}
    for a, df in prices.items():
        h = hit[a].reindex(df.index).fillna(False).to_numpy()
        out[a] = pd.Series(_once_per(list(np.flatnonzero(h)), df.index, gap=gap), df.index)
    return out


def insider_wave_low_short(prices: dict, companies: int = 3, max_rank: float = 0.3) -> dict:
    """The best campaign with account D's filter: an insider cluster during a sector-wide wave of insider
    buying (insider_sector_wave, 2 buyers) in a stock short sellers are not betting against (20-day short
    share of off-exchange volume, FINRA, known from the next session, in the lowest `max_rank` that day)."""
    from . import wide

    sig = insider_sector_wave(prices, buyers=2, companies=companies)
    sv = wide.load_short_volume()
    if sv.empty:
        return {a: s * 0 for a, s in sig.items()}
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    sv = sv.reindex(index=idx, columns=list(prices)).shift(1)  # published after the close
    rank = sv.rolling(20, min_periods=10).mean().rank(axis=1, pct=True)
    return {a: (s * (rank[a].reindex(s.index) <= max_rank)).astype(int) for a, s in sig.items()}


def sector_momentum(prices: dict, top: int = 3, ma: int = 200) -> dict:
    """Market data only: account B's idea (trend + momentum, monthly) inside the stock market. At each
    month end, rank the sectors by the median 12-1 month return of their stocks; buy the stocks of the
    `top` sectors that trade above their own `ma`-day average. Closes up to that day only."""
    from . import wide

    close = _panel(prices)
    ret = close.shift(21) / close.shift(252) - 1
    sector = pd.Series({a: wide.sectors().get(a) for a in close.columns}).dropna()
    med = ret[sector.index].T.groupby(sector).median().T                       # date x sector
    best = med.rank(axis=1, ascending=False, method="first") <= top
    in_best = pd.DataFrame({a: best[sector[a]] for a in sector.index}, index=close.index).reindex(columns=close.columns,
                                                                                                   fill_value=False)
    above = close > close.rolling(ma, min_periods=ma).mean()
    month_end = close.index.to_series().dt.to_period("M") != close.index.to_series().shift(-1).dt.to_period("M")
    return _own((in_best & above & month_end.to_numpy()[:, None]).astype(int), prices)


def insider_sector_stress(prices: dict, buyers: int = 1, drop: float = 0.10) -> dict:
    """Insiders buying while their own sector is falling: an insider cluster (insider_cluster, 30 days)
    kept only when the median stock of the same sector lost at least `drop` over the last 60 sessions
    (closes up to the signal day). insider_market_stress (11/14) on the whole market; here the sell-off
    is the sector's, where forced selling hits a company's peers too."""
    from . import wide

    sig = insider_cluster(prices, buyers=buyers, days=30)
    close = _panel(prices)
    ret = close / close.shift(60) - 1
    sector = pd.Series({a: wide.sectors().get(a) for a in close.columns}).dropna()
    med = ret[sector.index].T.groupby(sector).median().T                       # date x sector
    out = {}
    for a, s in sig.items():
        sec = sector.get(a)
        if sec is None:
            out[a] = s * 0
            continue
        fell = (med[sec] <= -drop).reindex(s.index).fillna(False).to_numpy()
        out[a] = (s.astype(bool) & fell).astype(int)
    return out


def insider_wave_stress(prices: dict, companies: int = 3, drop: float = 0.10) -> dict:
    """The two best sector ideas together: an insider cluster during a sector-wide wave of insider buying
    (insider_sector_wave, 2 buyers) while that sector is falling (its median stock down at least `drop`
    over 60 sessions, as insider_sector_stress). Many insiders across a beaten-down sector buying at once.
    Filings and closes up to the signal day."""
    from . import wide

    sig = insider_sector_wave(prices, buyers=2, companies=companies)
    close = _panel(prices)
    ret = close / close.shift(60) - 1
    sector = pd.Series({a: wide.sectors().get(a) for a in close.columns}).dropna()
    med = ret[sector.index].T.groupby(sector).median().T
    out = {}
    for a, s in sig.items():
        sec = sector.get(a)
        fell = ((med[sec] <= -drop).reindex(s.index).fillna(False).to_numpy() if sec is not None
                else np.zeros(len(s), bool))
        out[a] = (s.astype(bool) & fell).astype(int)
    return out


def momentum_pullback(prices: dict, top: float = 0.2, bottom: float = 0.1) -> dict:
    """Market data only: buy the dip of a long-term winner. Each Friday, among the stocks in the top `top`
    share of the 12-1 month return, those whose last 5 days rank in the worst `bottom` share of the
    universe: a short-term reversal inside a strong trend, where plain 5-day reversal (reversal_5d) and
    plain momentum each failed. Closes up to that day only."""
    close = _panel(prices)
    mom = (close.shift(21) / close.shift(252) - 1).rank(axis=1, pct=True, ascending=False) <= top
    dip = (close / close.shift(5) - 1).rank(axis=1, pct=True) <= bottom
    friday = close.index.dayofweek == 4
    return _own((mom & dip & friday[:, None]).astype(int), prices)


def momentum_low_vol(prices: dict, top: float = 0.1, max_vol: float = 0.5) -> dict:
    """Market data only: momentum without the jumpy stocks. At each month end, the stocks in the top `top`
    share of the 12-1 month return whose 60-day volatility ranks in the lowest `max_vol` of the universe.
    Steady winners keep winning more reliably than winners made by a few big jumps (Da-Gurun-Warachka
    2014, "frog in the pan"); calmer stocks also cut momentum's crashes. Closes up to that day only."""
    close = _panel(prices)
    ret = close.shift(21) / close.shift(252) - 1
    vol = np.log(close / close.shift(1)).rolling(60, min_periods=60).std()
    winners = ret.rank(axis=1, pct=True, ascending=False) <= top
    calm = vol.rank(axis=1, pct=True) <= max_vol
    month_end = close.index.to_series().dt.to_period("M") != close.index.to_series().shift(-1).dt.to_period("M")
    return _own((winners & calm & month_end.to_numpy()[:, None]).astype(int), prices)


def insider_stress_low_short(prices: dict, drop: float = 0.10, max_rank: float = 0.3) -> dict:
    """The top campaign with account D's filter: an insider buys (insider_cluster, 1 buyer, 30 days) while
    the stock's sector is falling (insider_sector_stress: median stock down at least `drop` over 60
    sessions) and short sellers are not betting against the stock (20-day short share of off-exchange
    volume, FINRA, known from the next session, in the lowest `max_rank` that day). The wave version of
    this filter (insider_wave_low_short) reached 13/14 on its first night."""
    from . import wide

    sig = insider_sector_stress(prices, buyers=1, drop=drop)
    sv = wide.load_short_volume()
    if sv.empty:
        return {a: s * 0 for a, s in sig.items()}
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    sv = sv.reindex(index=idx, columns=list(prices)).shift(1)  # published after the close
    rank = sv.rolling(20, min_periods=10).mean().rank(axis=1, pct=True)
    return {a: (s * (rank[a].reindex(s.index) <= max_rank)).astype(int) for a, s in sig.items()}


def sector_reversal(prices: dict, lookback: int = 5, bottom: float = 0.05) -> dict:
    """Market data only: short-term reversal measured against the stock's own sector. Each Friday, buy the
    stocks whose last `lookback`-day return minus their sector's median return ranks in the worst `bottom`
    share of the universe. Taking out the sector's move leaves the stock's own overreaction, which reverses
    more reliably than the raw drop (Da-Liu-Schaumburg 2014); plain 5-day reversal (reversal_5d) failed.
    Closes up to that day only."""
    from . import wide

    close = _panel(prices)
    ret = close / close.shift(lookback) - 1
    sector = pd.Series({a: wide.sectors().get(a) for a in close.columns}).dropna()
    med = ret[sector.index].T.groupby(sector).median().T                       # date x sector
    rel = pd.DataFrame({a: ret[a] - med[sector[a]] for a in sector.index}, index=close.index)
    worst = rel.rank(axis=1, pct=True) <= bottom
    friday = close.index.dayofweek == 4
    return _own((worst & friday[:, None]).reindex(columns=close.columns, fill_value=False).astype(int), prices)


def _sector_median(close: pd.DataFrame, ret: pd.DataFrame) -> tuple[pd.Series, pd.DataFrame]:
    from . import wide

    sector = pd.Series({a: wide.sectors().get(a) for a in close.columns}).dropna()
    return sector, ret[sector.index].T.groupby(sector).median().T                 # date x sector


def sector_washout(prices: dict, drop: float = 0.15, bounce: int = 5) -> dict:
    """Market data only: is insider_sector_stress's edge the sector's rebound rather than the insiders?
    On the first day a sector whose median stock lost at least `drop` over 60 sessions has its median
    `bounce`-day return turn positive, buy every stock of that sector. Closes up to that day only."""
    close = _panel(prices)
    sector, med60 = _sector_median(close, close / close.shift(60) - 1)
    _, med_b = _sector_median(close, close / close.shift(bounce) - 1)
    event = _entries((med60 <= -drop) & (med_b > 0))                               # date x sector
    sig = pd.DataFrame({a: event[sector[a]] for a in sector.index}, index=close.index)
    return _own(sig.reindex(columns=close.columns, fill_value=0), prices)


def stock_washout(prices: dict, drop: float = 0.20, bounce: int = 5) -> dict:
    """Market data only: sector_washout (13/14, ICIR +0.78, fails only the luck check) at the level of the
    stock, so its trades spread out in time instead of buying a whole sector on one day. On the first day a
    stock that lost at least `drop` over 60 sessions has a positive `bounce`-day return while its sector's
    median `bounce`-day return is positive too (the sector confirms the turn), buy it. Closes up to that
    day only."""
    close = _panel(prices)
    sector, med_b = _sector_median(close, close / close.shift(bounce) - 1)
    r60, rb = close / close.shift(60) - 1, close / close.shift(bounce) - 1
    turn = pd.DataFrame({a: med_b[sector[a]] > 0 for a in sector.index}, index=close.index)
    member = (r60[sector.index] <= -drop) & (rb[sector.index] > 0) & turn
    return _own(_entries(member).reindex(columns=close.columns, fill_value=0), prices)


def lead_lag_sector(prices: dict, lead: float = 0.03, days: int = 5) -> dict:
    """Market data only: within a sector the big, heavily traded stocks lead and the smaller ones follow
    (Hou 2007: news reaches the leaders first). The leaders are the sector's top third by 60-session average
    dollar volume. On the first day the leaders' median `days`-day return reaches `lead` while a smaller
    stock of the sector is flat or down over the same days, buy that stock. Closes and volumes up to that
    day only."""
    close, vol = _panel(prices), _panel(prices, "Volume")
    dollar = (close * vol).rolling(60, min_periods=40).mean()
    sector, _ = _sector_median(close, close)
    ret = close / close.shift(days) - 1
    out = pd.DataFrame(0, index=close.index, columns=close.columns)
    for sec, names in sector.groupby(sector).groups.items():
        names = list(names)
        if len(names) < 3:
            continue
        rank = dollar[names].rank(axis=1, pct=True)
        leader = rank > 2 / 3
        lead_ret = ret[names].where(leader).median(axis=1)
        member = (lead_ret >= lead).to_numpy()[:, None] & ~leader & (ret[names] <= 0) & rank.notna()
        out[names] = _entries(member)
    return _own(out, prices)


def _calm(prices: dict, max_vol: float) -> pd.DataFrame:
    """Stocks whose 60-session volatility ranks in the calmest `max_vol` share of the universe that day
    (closes up to that day)."""
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    close = pd.DataFrame({a: df["Close"] for a, df in prices.items()}).reindex(idx)
    vol = close.pct_change(fill_method=None).rolling(60, min_periods=40).std()
    return vol.rank(axis=1, pct=True) <= max_vol


def _only_calm(sig: dict, prices: dict, max_vol: float) -> dict:
    calm = _calm(prices, max_vol)
    return {a: (s.astype(bool) & calm[a].reindex(s.index).fillna(False).to_numpy()).astype(int)
            for a, s in sig.items()}


def sector_washout_calm(prices: dict, drop: float = 0.15, bounce: int = 5, max_vol: float = 0.5) -> dict:
    """Market data only: sector_washout (13/14, fails only the luck check) keeping only the calmer stocks of
    the sector (60-session volatility in the lowest `max_vol` share of the universe): the calm filter gave
    the steadiest insider idea (insider_calm_fresh) the best deflated Sharpe so far. Closes up to the
    signal day only."""
    return _only_calm(sector_washout(prices, drop=drop, bounce=bounce), prices, max_vol)


def insider_calm_stress(prices: dict, buyers: int = 1, drop: float = 0.10, max_vol: float = 0.5) -> dict:
    """insider_sector_stress (13/14: an insider buys while the stock's sector is down `drop`) for calm
    stocks only (60-session volatility in the lowest `max_vol` share of the universe), as insider_calm_fresh
    did for opportunistic insiders. Filings and closes up to the signal day."""
    return _only_calm(insider_sector_stress(prices, buyers=buyers, drop=drop), prices, max_vol)


def _one_per_gap(sigs: list, prices: dict, gap: int) -> dict:
    """The union of several signals; a stock signalled again within `gap` sessions is not bought twice."""
    out = {}
    for a, df in prices.items():
        any_ = np.zeros(len(df), bool)
        for s in sigs:
            if a in s:
                any_ |= s[a].reindex(df.index).fillna(0).to_numpy().astype(bool)
        keep, last = np.zeros(len(df), int), -10**9
        for i in np.flatnonzero(any_):
            if i - last > gap:
                keep[i], last = 1, i
        out[a] = pd.Series(keep, df.index)
    return out


def calm_union(prices: dict, parts: int = 3, gap: int = 60) -> dict:
    """Against the luck check, the union of the calm ideas whose triggers have nothing in common:
    sector_washout_calm (market data: a sector's rebound after a deep fall), insider_calm_fresh (an
    opportunistic insider buys a calm stock) and insider_calm_stress (an insider buys a calm stock of a
    stressed sector), fixed versions, the first `parts` of them; unrelated triggers should smooth the
    daily return more than insider_union's insider-only parts did. One buy per stock per `gap` sessions;
    each part uses data up to its own signal day."""
    comps = [lambda q: sector_washout_calm(q, drop=0.15, bounce=5, max_vol=0.5),
             lambda q: insider_calm_fresh(q, gap=365, max_vol=0.3),
             lambda q: insider_calm_stress(q, buyers=1, drop=0.10, max_vol=0.5)][:parts]
    return _one_per_gap([f(prices) for f in comps], prices, gap)


def sector_washout_leaders(prices: dict, drop: float = 0.15, bounce: int = 5, within: float = 0.5) -> dict:
    """Market data only: sector_washout keeping, at the sector's turn, only the stocks that fell least over
    the 60 sessions (60-session return in the best `within` share of their sector that day): relative
    strength as the alternative to the calm filter of sector_washout_calm. Closes up to the signal day."""
    close = _panel(prices)
    sig = pd.DataFrame(sector_washout(prices, drop=drop, bounce=bounce)).reindex(close.index).fillna(0)
    sector, _ = _sector_median(close, close)
    r60 = close / close.shift(60) - 1
    strong = pd.DataFrame(False, index=close.index, columns=close.columns)
    for sec, names in sector.groupby(sector).groups.items():
        names = list(names)
        strong[names] = r60[names].rank(axis=1, pct=True, ascending=False) <= within
    keep = sig.astype(bool) & strong.reindex(columns=sig.columns, fill_value=False)
    return _own(keep.astype(int), prices)


def sector_washout_insider(prices: dict, drop: float = 0.15, bounce: int = 4, window: int = 60) -> dict:
    """The best market-data idea with insiders picking the stocks: on sector_washout's day (a sector whose
    median stock lost at least `drop` over 60 sessions turns up: its median `bounce`-day return is positive
    for the first time), buy only the sector's stocks in which an insider bought in the open market (a
    filing) within the last `window` sessions up to that day. sector_washout (13/14) buys the whole sector
    at once; the insiders, who bought during the fall, point at the names their own company's facts
    support. Filings and closes up to the signal day. Written down before scoring (2026-12-15), a few
    versions."""
    wash = sector_washout(prices, drop=drop, bounce=bounce)
    buys = insider_cluster(prices, buyers=1, days=1)          # every purchase filing day
    out = {}
    for a, s in wash.items():
        b = buys.get(a)
        if b is None:
            out[a] = s * 0
            continue
        recent = b.reindex(s.index).fillna(0).rolling(window, min_periods=1).max().to_numpy() > 0
        out[a] = pd.Series((s.astype(bool).to_numpy() & recent).astype(int), s.index)
    return out


def sector_washout_wave(prices: dict, drop: float = 0.14, bounce: int = 4, companies: int = 3,
                        window: int = 60) -> dict:
    """sector_washout (13/14) only when insiders across the sector bought during the fall: on the day a sector
    whose median stock lost at least `drop` over 60 sessions turns up (its median `bounce`-day return
    positive for the first time), buy every stock of that sector if at least `companies` different
    companies of the sector had an open-market insider purchase (a filing) within the last `window`
    sessions up to that day. A fall that many insiders buy into is more likely overdone than one they
    stay away from; unlike sector_washout_insider it keeps the whole sector (more trades, the sector's
    rebound), the insiders only choose which washouts to trade. Filings and closes up to the signal day.
    Written down before scoring (2026-12-16), a few versions."""
    from . import wide

    wash = sector_washout(prices, drop=drop, bounce=bounce)
    if not wash:
        return {}
    buys = insider_cluster(prices, buyers=1, days=1)          # every purchase filing day
    idx = _panel(prices).index
    sector = {a: wide.sectors().get(a) for a in wash}
    recent = pd.DataFrame({a: buys[a].reindex(idx).fillna(0).rolling(window, min_periods=1).max() > 0
                           for a in wash if a in buys and sector[a]}, index=idx)
    names = pd.Series({a: sector[a] for a in recent.columns}, dtype=object)
    count = recent.T.groupby(names).sum().T if len(recent.columns) else pd.DataFrame(index=idx)  # date x sector
    out = {}
    for a, s in wash.items():
        g = sector[a]
        ok = (count[g] >= companies).reindex(s.index).fillna(False).to_numpy() if g in count else False
        out[a] = pd.Series((s.astype(bool).to_numpy() & ok).astype(int), s.index)
    return out


def insider_after_washout(prices: dict, drop: float = 0.14, bounce: int = 4, after: int = 40) -> dict:
    """The two best ideas in time order, one stock at a time: the day an insider's open-market purchase is
    filed (the first in 90 days, insider_cluster buyers=1), buy the stock if its sector had a sector_washout
    turn (a sector whose median stock lost at least `drop` over 60 sessions turns up: its median
    `bounce`-day return is positive for the first time) within the last `after` sessions, that day included.
    An insider who buys just after the sector has bottomed confirms the turn with his own company's facts.
    sector_washout buys a whole sector on one day, so its trades move together and the luck check sees few
    independent bets; these entries come one filing at a time, spread over weeks. Filings and closes up to
    the signal day. Written down before scoring (2026-12-17), a few versions."""
    wash = sector_washout(prices, drop=drop, bounce=bounce)
    buys = insider_cluster(prices, buyers=1, days=90)
    out = {}
    for a, s in buys.items():
        w = wash.get(a)
        if w is None:
            out[a] = s * 0
            continue
        recent = w.reindex(s.index).fillna(0).rolling(after, min_periods=1).max().to_numpy() > 0
        out[a] = pd.Series((s.astype(bool).to_numpy() & recent).astype(int), s.index)
    return out


def insider_strong_sector(prices: dict, top: float = 0.3) -> dict:
    """Insiders with the sector behind them: the day an insider's open-market purchase is filed (the first in
    90 days, insider_cluster buyers=1), buy the stock only if its sector's median 60-session return ranks
    in the top `top` share of sectors that day (rank percentile >= 1 - top). The other side of the best
    insider ideas, which buy where the sector or the stock is weak (insider_sector_laggard,
    sector_washout_insider, 13/14): if a sector tailwind helps the insiders' own news as much, these pass
    too; if not, the edge is the rebound. Filings and closes up to the signal day. Written down before
    scoring (2026-12-18), a few versions."""
    close = _panel(prices)
    sector, med = _sector_median(close, close / close.shift(60) - 1)              # date x sector
    strong = med.rank(axis=1, pct=True) >= 1 - top
    buys = insider_cluster(prices, buyers=1, days=90)
    out = {}
    for a, s in buys.items():
        g = sector.get(a)
        if g is None or g not in strong:
            out[a] = s * 0
            continue
        ok = strong[g].reindex(s.index).fillna(False).to_numpy()
        out[a] = pd.Series((s.astype(bool).to_numpy() & ok).astype(int), s.index)
    return out


def insider_market_wave(prices: dict, window: int = 20, top: float = 0.2) -> dict:
    """Insiders as a crowd (Seyhun 1988; Lakonishok and Lee 2001: insider buying summed over all firms
    predicts the market): the day an insider's open-market purchase is filed (the first in 90 days,
    insider_cluster buyers=1), buy the stock only if the number of different companies with such a purchase
    in the `window` sessions before that day, across the whole universe, ranks in the top `top` share of
    its own last 500 sessions. A firm's own insider plus many others at once: the single buy gets the
    market's tailwind that the crowd of insiders foresees. Unlike insider_sector_wave (one sector) it reads
    the whole market, and unlike insider_market_stress it needs no fall. Filings up to the day before the
    signal for the count, the filing itself on the day. Written down before scoring (2026-12-19), a few
    versions."""
    buys = insider_cluster(prices, buyers=1, days=90)
    if not buys:
        return {}
    return _keep_when(buys, _insider_wave_on(buys, _panel(prices).index, window, top))


def _insider_wave_on(buys: dict, idx: pd.Index, window: int, top: float) -> pd.Series:
    """True on the days the number of companies with an insider purchase filed in the `window` sessions
    before (the day itself not counted) ranks in the top `top` share of its own last 500 sessions."""
    count = _insider_count(buys, idx, window)
    return count.rolling(500, min_periods=120).rank(pct=True) >= 1 - top


def _insider_count(buys: dict, idx: pd.Index, window: int) -> pd.Series:
    """The number of companies with an insider purchase filed in the `window` sessions before each day (the
    day itself not counted)."""
    recent = pd.DataFrame({a: b.reindex(idx).fillna(0) for a, b in buys.items()}, index=idx)
    return (recent.rolling(window, min_periods=1).max() > 0).sum(axis=1).shift(1)


def _keep_when(sig: dict, on: pd.Series) -> dict:
    """Each stock's signals on the days `on` is True only."""
    out = {}
    for a, s in sig.items():
        ok = on.reindex(s.index).fillna(False).to_numpy()
        out[a] = pd.Series((s.astype(bool).to_numpy() & ok).astype(int), s.index)
    return out


def insider_wave_underwater(prices: dict, discount: float = 0.20, window: int = 20, top: float = 0.2) -> dict:
    """insider_underwater (account C's rule: a close at least `discount` under the price insiders paid in the
    last 90 days, 13/14) only while insiders market-wide buy more than usual (insider_market_wave's count:
    the companies with an open-market purchase in the `window` sessions before the day rank in the top
    `top` share of the last 500 sessions). The best new idea of the week (insider_market_wave, ICIR up to
    +0.79) as the timing for C's cheap-stock rule: a stock deep under its insiders' price is a bargain more
    often when insiders everywhere are buying. Filings and closes up to the signal day. Written down before
    scoring (2026-12-20), a few versions."""
    sig = insider_underwater(prices, buyers=1, discount=discount)
    buys = insider_cluster(prices, buyers=1, days=90)
    if not sig or not buys:
        return {a: s * 0 for a, s in sig.items()}
    return _keep_when(sig, _insider_wave_on(buys, _panel(prices).index, window, top))


def sector_washout_market_wave(prices: dict, drop: float = 0.14, bounce: int = 4, window: int = 20,
                               top: float = 0.3) -> dict:
    """The best market-data idea timed by the best new insider signal: on sector_washout's turn day (a sector
    whose median stock lost at least `drop` over 60 sessions turns up: its median `bounce`-day return
    positive for the first time), buy the sector only while insiders market-wide buy more than usual (the
    companies with an open-market purchase in the `window` sessions before the day rank in the top `top`
    share of the last 500 sessions, as in insider_market_wave). sector_washout_wave asked the washed-out
    sector's own insiders (+0.51); the whole market's insiders gave the stronger signal this week
    (insider_market_wave +0.79, insider_wave_underwater +0.95). Filings and closes up to the signal day.
    Written down before scoring (2026-12-21), a few versions."""
    wash = sector_washout(prices, drop=drop, bounce=bounce)
    buys = insider_cluster(prices, buyers=1, days=90)
    if not wash or not buys:
        return {a: s * 0 for a, s in wash.items()}
    return _keep_when(wash, _insider_wave_on(buys, _panel(prices).index, window, top))


def loser_market_wave(prices: dict, lookback: int = 20, bottom: float = 0.1, window: int = 20,
                      top: float = 0.3) -> dict:
    """Is the insider wave a market timer? On the first day a market-wide insider wave is on (the companies
    with an open-market purchase in the `window` sessions before the day rank in the top `top` share of the
    last 500 sessions, as in insider_market_wave), buy the stocks whose `lookback`-day return is in the
    bottom `bottom` share of the universe, whatever their own insiders did. The wave made sector_washout
    (+0.50) the best idea so far (sector_washout_market_wave +1.33): if it times the market's rebound, the
    month's biggest losers should bounce hardest on it; if not, the edge is in the washed-out sectors. Closes
    and filings up to the signal day. Written down before scoring (2026-12-22), a few versions."""
    close = _panel(prices)
    buys = insider_cluster(prices, buyers=1, days=90)
    if not buys:
        return {a: pd.Series(0, df.index) for a, df in prices.items()}
    on = _insider_wave_on(buys, close.index, window, top)
    first = on & ~on.shift(1, fill_value=False)
    losers = (close / close.shift(lookback) - 1).rank(axis=1, pct=True) <= bottom
    return _own((losers & first.to_numpy()[:, None]).astype(int), prices)


def insider_low_short_wave(prices: dict, max_rank: float = 0.3, window: int = 20, top: float = 0.3) -> dict:
    """Account A's rule timed by the market-wide insider wave: insider_low_short (an insider's first open-market
    purchase in 90 days while the stock's short share of off-exchange volume ranks in the lowest `max_rank`
    of the S&P 1500; A and D trade it with max_rank 0.3) only while insiders market-wide buy more than usual
    (the companies with such a purchase in the `window` sessions before the day rank in the top `top` share
    of the last 500 sessions). The wave lifted C's rule (insider_underwater -> insider_wave_underwater +0.95)
    and the sector washouts (+0.50 -> +1.33); this asks the same of A's rule, for the January verdict.
    Filings, short volume and closes up to the signal day. Written down before scoring (2026-12-23), a few
    versions."""
    sig = insider_low_short(prices, buyers=1, days=90, max_rank=max_rank)
    buys = insider_cluster(prices, buyers=1, days=90)
    if not sig or not buys:
        return {a: s * 0 for a, s in sig.items()}
    return _keep_when(sig, _insider_wave_on(buys, _panel(prices).index, window, top))


def insider_laggard_wave(prices: dict, lag: float = 0.2, window: int = 20, top: float = 0.3) -> dict:
    """The best stock-picking insider idea timed by the market-wide insider wave: insider_sector_laggard (an
    insider buys a stock whose 60-session return trails its sector's median by at least `lag`; 13/14, ICIR
    +0.70) only while insiders market-wide buy more than usual (the companies with an open-market purchase
    in the `window` sessions before the day rank in the top `top` share of the last 500 sessions). The wave
    lifted C's rule to +0.95, A's from +0.29 to +0.48 and the sector washouts to +1.33; the laggard idea
    already buys weakness, as the best ideas do. Filings and closes up to the signal day. Written down
    before scoring (2026-12-24), a few versions."""
    sig = insider_sector_laggard(prices, buyers=1, lag=lag)
    buys = insider_cluster(prices, buyers=1, days=90)
    if not sig or not buys:
        return {a: s * 0 for a, s in sig.items()}
    return _keep_when(sig, _insider_wave_on(buys, _panel(prices).index, window, top))


def wave_washout_or_underwater(prices: dict, drop: float = 0.14, bounce: int = 6, discount: float = 0.17,
                               window: int = 20, top: float = 0.3) -> dict:
    """The two best wave ideas in one book: buy on sector_washout's turn day (sector_washout_market_wave,
    ICIR +1.33) or the day a stock closes at least `discount` under the price its insiders paid in the last
    90 days (insider_wave_underwater, +0.95), either only while insiders market-wide buy more than usual (the
    companies with an open-market purchase in the `window` sessions before the day rank in the top `top`
    share of the last 500 sessions). Every try so far fails the luck check, which asks for a high
    t-statistic: two edges that pick different trades on the same good days should give more independent
    bets than either alone. Filings and closes up to the signal day. Written down before scoring
    (2026-12-25), a few versions."""
    wash = sector_washout(prices, drop=drop, bounce=bounce)
    under = insider_underwater(prices, buyers=1, discount=discount)
    sig = {}
    for a, df in prices.items():
        parts = [p[a].reindex(df.index).fillna(0).astype(int) for p in (wash, under) if a in p]
        if parts:
            sig[a] = pd.concat(parts, axis=1).max(axis=1)
    buys = insider_cluster(prices, buyers=1, days=90)
    if not sig or not buys:
        return {a: s * 0 for a, s in sig.items()}
    return _keep_when(sig, _insider_wave_on(buys, _panel(prices).index, window, top))


def washout_wave_fund(prices: dict, drop: float = 0.14, bounce: int = 6, window: int = 20, top: float = 0.3,
                      feature: str = "f_ey", min_rank: float = 0.5) -> dict:
    """The best idea with the company's own figures picking the stocks: sector_washout_market_wave (a washed-out
    sector turns up while insiders market-wide buy more than usual; ICIR +1.33) buys every stock of the
    sector; this keeps only those whose last filed fundamentals rank in the best `1 - min_rank` of their own
    sector that day (algo/fundamentals.py: f_ey = earnings yield, cheap; f_roa = return on assets,
    profitable). The luck check scores the part of the returns that the stocks it may trade do not explain:
    the sector's rebound is mostly that part's opposite, so the edge has to come from picking within it.
    The wave refinements of 25 Dec added nothing (union +0.75, rising wave +0.89). Fundamentals count from
    the session after their 10-Q / 10-K was filed; no figure, no trade. Written down before scoring
    (2026-12-26), a few versions."""
    sig = sector_washout_market_wave(prices, drop=drop, bounce=bounce, window=window, top=top)
    return _keep_fund(sig, prices, feature, min_rank)


def _keep_fund(sig: dict, prices: dict, feature: str, min_rank: float) -> dict:
    """Each stock's signals on the days its last filed `feature` (algo/fundamentals.py, known from the
    session after the 10-Q / 10-K was filed) ranks at least `min_rank` within its own sector. No figure,
    no trade."""
    from . import fundamentals

    if not sig:
        return {}
    close = _panel(prices)
    f = fundamentals.features(close.index, close)[feature].reindex(index=close.index, columns=close.columns)
    sector, _ = _sector_median(close, close)
    good = pd.DataFrame(False, index=close.index, columns=close.columns)
    for _, members in sector.groupby(sector).groups.items():
        members = list(members)
        good[members] = f[members].rank(axis=1, pct=True) >= min_rank
    return {a: (s.astype(bool) & good[a].reindex(s.index).fillna(False)).astype(int) if a in good
            else s * 0 for a, s in sig.items()}


def underwater_fund(prices: dict, discount: float = 0.2, feature: str = "f_ey", min_rank: float = 0.5) -> dict:
    """Account C's rule with the company's own figures picking: insider_underwater (a close at least
    `discount` under the price insiders paid in the last 90 days, 13/14) only for stocks whose last filed
    fundamentals rank in the best `1 - min_rank` of their own sector that day (f_ey = earnings yield,
    cheap; f_roa = return on assets, profitable). The same picking lifted the best washout idea from avg
    +0.17R to +0.44R a trade (washout_wave_fund, ICIR +1.40, the best so far): a stock deep under its
    insiders' price is a bargain more often when its earnings say so too. Filings and closes up to the
    signal day. Written down before scoring (2026-12-27), a few versions."""
    return _keep_fund(insider_underwater(prices, buyers=1, discount=discount), prices, feature, min_rank)


def sector_washout_fund(prices: dict, drop: float = 0.14, bounce: int = 6, feature: str = "f_ey",
                        min_rank: float = 0.5) -> dict:
    """washout_wave_fund without the insider wave: on every sector_washout turn day (a sector whose median
    stock lost at least `drop` over 60 sessions turns up), buy the sector's stocks whose last filed
    fundamentals rank in its best `1 - min_rank`. The wave keeps few days (349 trades in six search years)
    and the luck check needs a high t-statistic: if the stock picking carries the edge, more turn days may
    give more independent bets. Closes and filings up to the signal day. Written down before scoring
    (2026-12-27), a few versions."""
    return _keep_fund(sector_washout(prices, drop=drop, bounce=bounce), prices, feature, min_rank)


def washout_value_leaders(prices: dict, drop: float = 0.2, bounce: int = 5, within: float = 0.5,
                          feature: str = "f_ey", min_rank: float = 0.5) -> dict:
    """Two stock pickers inside a turning sector: sector_washout_leaders (at a washed-out sector's turn, the
    stocks whose 60-session return is in the best `within` share of the sector, i.e. those that fell least)
    kept only when the company's last filed fundamentals also rank in the best `1 - min_rank` of its sector
    (f_ey = earnings yield, cheap; f_roa = return on assets, profitable). Picking inside the sector is what
    raises the luck check's t-statistic in this family: the leaders reach 2.57 and the calmest stocks 2.75
    (bar 3.39), and the filed figures doubled the edge per trade of the best idea (washout_wave_fund +0.44R
    a trade against +0.17R). Value with relative strength, inside the same sector. Closes and filings up to
    the signal day. Written down before scoring (2026-12-28), a few versions."""
    sig = sector_washout_leaders(prices, drop=drop, bounce=bounce, within=within)
    return _keep_fund(sig, prices, feature, min_rank)


def washout_pullback(prices: dict, drop: float = 0.14, bounce: int = 6, wait: int = 15) -> dict:
    """sector_washout's trades, each on the stock's own pullback: after a washed-out sector's turn day (its
    median stock lost at least `drop` over 60 sessions and its median `bounce`-day return turns positive),
    buy each of its stocks on the first day within `wait` sessions that it closes below its close of the
    turn day; no pullback in time, no trade. The washouts buy a whole sector on one day, so their returns
    come in lumps (kurtosis 40-55), which the luck check's t-statistic punishes; entries on each stock's own
    day spread the same bets over time, at a lower price. Closes up to the entry day only. Written down
    before scoring (2026-12-30), a few versions."""
    return _on_pullback(sector_washout(prices, drop=drop, bounce=bounce), prices, wait)


def _on_pullback(base: dict, prices: dict, wait: int) -> dict:
    """Each signal of `base` moved to the stock's first close under the signal day's close within `wait`
    sessions after it; none in time, no trade. Closes up to the entry day only."""
    out = {}
    for a, s in base.items():
        close = prices[a]["Close"].to_numpy(float)
        on = s.reindex(prices[a].index).fillna(0).to_numpy()
        sig = np.zeros(len(close), int)
        for i in np.flatnonzero(on):
            j = next((k for k in range(i + 1, min(i + wait + 1, len(close))) if close[k] < close[i]), None)
            if j is not None:
                sig[j] = 1
        out[a] = pd.Series(sig, prices[a].index)
    return out


def accumulation_pullback(prices: dict, buyers: int = 2, volume: float = 3.5, wait: int = 10) -> dict:
    """insider_accumulation (insiders bought, then within 10 sessions an up day on at least `volume` times the
    usual volume: t 2.54, one of event_union's parts) bought on the stock's first close under the signal
    day's close within `wait` sessions, not on the heavy-volume day itself. The same move on the washouts
    (washout_pullback) gave the week's best validation (+0.89R a trade, +51%): buying the pause after the
    burst at a lower price, on each stock's own day. Filings, volumes and closes up to the entry day. Written
    down before scoring (2027-01-01), a few versions."""
    return _on_pullback(insider_accumulation(prices, buyers=buyers, volume=volume), prices, wait)


def smooth_event_union(prices: dict, parts: int = 3, gap: int = 60) -> dict:
    """event_union (the highest t-statistic so far, 3.26 against a bar of 3.40) with its washout bought on
    each stock's own pullback (washout_pullback, deep washouts of 20%: 332 trades at +0.86R a trade, +0.65R in
    validation) in place of the one-day sector buys, whose lumps the luck check punishes, plus its two insider
    parts: insider_accumulation (insiders buy and heavy volume follows) and insider_opportunistic_low_short
    (an opportunistic insider cluster short sellers do not bet against). The first `parts` of them, fixed as
    scored; one buy per stock per `gap` sessions; each part uses data up to its own signal day. Written down
    before scoring (2026-12-31), a few versions."""
    comps = [lambda q: washout_pullback(q, drop=0.2, bounce=6, wait=10),
             lambda q: insider_accumulation(q, buyers=2, volume=3.5),
             lambda q: insider_opportunistic_low_short(q, buyers=3, max_rank=0.3)][:parts]
    return _one_per_gap([f(prices) for f in comps], prices, gap)


def event_union(prices: dict, parts: int = 4, gap: int = 60) -> dict:
    """Against the luck check, one book of the strongest S&P 1500 versions whose triggers have nothing in
    common, fixed as scored: washout_wave_fund (a washed-out sector turns up during the insider wave, its
    cheap half; ICIR +1.40), insider_accumulation (insiders buy and big volume follows; t 2.54),
    sector_washout_leaders (a deep washout's stocks that fell least; t 2.57) and
    insider_opportunistic_low_short (an opportunistic insider cluster short sellers do not bet against;
    t 2.92), the first `parts` of them. Every idea stalls at t 2.6 to 2.9 against a bar of 3.40 for want of
    trades: unrelated events on other days add independent bets, and calm_union reached 3.05 this way in
    one sector. One buy per stock per `gap` sessions; each part uses data up to its own signal day.
    Written down before scoring (2026-12-29), a few versions."""
    comps = [lambda q: washout_wave_fund(q, drop=0.14, bounce=6, window=20, top=0.3, feature="f_ey", min_rank=0.5),
             lambda q: insider_accumulation(q, buyers=2, volume=3.5),
             lambda q: sector_washout_leaders(q, drop=0.21, bounce=5, within=0.5),
             lambda q: insider_opportunistic_low_short(q, buyers=3, max_rank=0.3)][:parts]
    return _one_per_gap([f(prices) for f in comps], prices, gap)


def sector_washout_wave_rising(prices: dict, drop: float = 0.14, bounce: int = 6, window: int = 20,
                               top: float = 0.3, rise: int = 10) -> dict:
    """sector_washout_market_wave (the best idea, ICIR +1.33) on the days the insider wave is building only:
    the count of companies with an open-market purchase in the `window` sessions before the day ranks in
    the top `top` share of the last 500 sessions AND is higher than it was `rise` sessions before. A wave
    that is still growing may say more about the rebound to come than one that is fading. The second most
    common failure is "positive in every market regime": a growing wave should keep the trades nearer the
    start of a recovery. Filings and closes up to the signal day. Written down before scoring (2026-12-25),
    a few versions."""
    wash = sector_washout(prices, drop=drop, bounce=bounce)
    buys = insider_cluster(prices, buyers=1, days=90)
    if not wash or not buys:
        return {a: s * 0 for a, s in wash.items()}
    idx = _panel(prices).index
    count = _insider_count(buys, idx, window)
    return _keep_when(wash, _insider_wave_on(buys, idx, window, top) & (count > count.shift(rise)))


def insider_calm_underwater(prices: dict, buyers: int = 1, discount: float = 0.10, max_vol: float = 0.5) -> dict:
    """insider_underwater (the stock closes `discount` under the price insiders paid in the last 90 days;
    13/14, third-best deflated Sharpe) for calm stocks only (60-session volatility in the lowest `max_vol`
    share of the universe): the calm filter lifted the luck check of insider_fresh (0.62 -> 0.70, now the
    best) and of sector_washout (0.44 -> 0.56). Filings and closes up to the signal day."""
    return _only_calm(insider_underwater(prices, buyers=buyers, discount=discount), prices, max_vol)


def _at_turn(base: dict, prices: dict, confirm: str = "stock", bounce: int = 3, wait: int = 10) -> dict:
    """Move each signal of `base` to the turn: the first day, from the signal day on and within `wait`
    sessions, that the `bounce`-day return of the stock itself (confirm='stock') or of its sector's median
    stock (confirm='sector') is positive. No turn in time, no trade. Closes up to the entry day only."""
    close = _panel(prices)
    rb = close / close.shift(bounce) - 1
    if confirm == "sector":
        sector, med = _sector_median(close, rb)
        turn = pd.DataFrame({a: med[sector[a]] > 0 for a in sector.index}, index=close.index)
        turn = turn.reindex(columns=close.columns, fill_value=False)
    else:
        turn = rb > 0
    out = {}
    for a, s in base.items():
        idx = prices[a].index
        t = turn[a].reindex(idx).fillna(False).to_numpy(bool) if a in turn else np.zeros(len(idx), bool)
        sig = np.zeros(len(idx), int)
        for i in np.flatnonzero(s.reindex(idx).fillna(0).to_numpy()):
            j = next((k for k in range(i, min(i + wait + 1, len(idx))) if t[k]), None)
            if j is not None:
                sig[j] = 1
        out[a] = pd.Series(sig, idx)
    return out


def insider_underwater_turn(prices: dict, discount: float = 0.20, confirm: str = "stock", bounce: int = 3,
                            wait: int = 10) -> dict:
    """insider_underwater (account C's rule from 9 Nov 2026: a stock closes `discount` under the price
    insiders paid in the last 90 days) without catching the falling knife: after the signal, wait up to
    `wait` sessions for the turn, the first day the `bounce`-day return of the stock itself
    (confirm='stock') or of its sector's median stock (confirm='sector', the timing that gives the sector
    washouts the strongest edge) is positive, and buy then; no turn in time, no trade. Filings and closes
    up to the entry day only."""
    return _at_turn(insider_underwater(prices, buyers=1, discount=discount), prices, confirm, bounce, wait)


def insider_calm_fresh_turn(prices: dict, max_vol: float = 0.3, confirm: str = "stock", wait: int = 10) -> dict:
    """The turn that lifted insider_underwater (ICIR +0.37 -> +0.56 for insider_underwater_turn, 13/14),
    applied to insider_calm_fresh, the idea closest to the luck check: an opportunistic insider buys a calm
    stock (insider_fresh, 1 buyer, no purchase by that insider in the year before; 60-session volatility in
    the lowest `max_vol` of the universe), then buy on the first day within `wait` sessions that the 3-day
    return of the stock (confirm='stock') or of its sector's median stock (confirm='sector') is positive.
    Filings and closes up to the entry day only."""
    return _at_turn(insider_calm_fresh(prices, gap=365, max_vol=max_vol), prices, confirm, 3, wait)


def _insider_cost(prices: dict, days: int = 90) -> dict:
    """Per stock, on each day: the average price (value-weighted) insiders paid in open-market purchases
    filed in the last `days` calendar days up to that day, and how many distinct insiders bought (nan / 0
    with none). The same window as insider_underwater, which stays as it is (account C's live rule)."""
    t = _insider("P")
    if len(t):
        t = t[(t["price"] > 0) & (t["shares"] > 0)].sort_values("filed")
    by = dict(tuple(t.groupby("ticker"))) if len(t) else {}
    out = {}
    for a, df in prices.items():
        cost, n = np.full(len(df), np.nan), np.zeros(len(df), int)
        g = by.get(a)
        if g is not None:
            filed = pd.DatetimeIndex(g["filed"]).normalize().to_numpy()
            val = np.concatenate([[0.0], np.cumsum((g["price"] * g["shares"]).to_numpy(float))])
            sh = np.concatenate([[0.0], np.cumsum(g["shares"].to_numpy(float))])
            owners = g["owner"].to_numpy()
            idx = df.index.to_numpy()
            hi = np.searchsorted(filed, idx, side="right")                              # filed <= d
            lo = np.searchsorted(filed, idx - np.timedelta64(days, "D"), side="right")  # filed > d - days
            for i in np.flatnonzero(hi > lo):
                cost[i] = (val[hi[i]] - val[lo[i]]) / (sh[hi[i]] - sh[lo[i]])
                n[i] = len(set(owners[lo[i]:hi[i]]))
        out[a] = (cost, n)
    return out


def insider_underwater_z(prices: dict, buyers: int = 1, z: float = 3.0) -> dict:
    """Account C's idea measured in each stock's own volatility instead of a fixed percentage: a 29% fall
    is ordinary for a volatile biotech and extreme for a utility, so a fixed cut-off fills the book with
    the volatile sectors (the gates that fail most after the luck check: regimes, decay, breadth). Buy
    the first close whose log distance under the insiders' average price (purchases filed in the last 90
    days, `buyers`+ insiders) is at least `z` monthly standard deviations (60-session daily volatility x
    sqrt(21)). One signal per stock per 90 days; filings and closes up to that day only."""
    cost = _insider_cost(prices)
    out = {}
    for a, df in prices.items():
        close = df["Close"].astype(float)
        sigma = (np.log(close).diff().rolling(60, min_periods=40).std() * np.sqrt(21)).to_numpy()
        c, n = cost[a]
        with np.errstate(invalid="ignore", divide="ignore"):
            deep = (np.log(close.to_numpy() / c) <= -z * sigma) & (n >= buyers)
        out[a] = pd.Series(_once_per(list(np.flatnonzero(deep)), df.index, 90), df.index)
    return out


def insider_near_high(prices: dict, buyers: int = 1, within: float = 0.05) -> dict:
    """Insiders buying near the 52-week high: an insider cluster (30 days, the filing day) while the stock
    closes within `within` of its highest close of the last 252 sessions (closes up to that day). The
    52-week-high effect (George-Hwang 2004): investors anchor on the high and are slow to price good news
    near it; an insider paying up there knows something more than a cheap price. Most insider families
    buy weakness, insider_momentum ranks 120-day returns: this one tests the anchor. Written down before
    scoring (2026-12-13), a few versions."""
    sig = insider_cluster(prices, buyers=buyers, days=30)
    out = {}
    for a, s in sig.items():
        close = prices[a]["Close"]
        near = close >= (1 - within) * close.rolling(252, min_periods=200).max()
        out[a] = ((s > 0) & near).astype(int)
    return out


def insider_reclaim(prices: dict, dip: float = 0.15, within: int = 40) -> dict:
    """The insiders' price as a floor that holds: a stock fell at least `dip` under the average price
    insiders paid (purchases filed in the last 90 days) at some close in the last `within` sessions, and
    now closes back at or above that price. Unlike the turn (the first up day, often still deep under
    water), this waits until buyers have taken the price back to where the insiders bought. One signal
    per stock per 90 days; filings and closes up to that day only."""
    cost = _insider_cost(prices)
    out = {}
    for a, df in prices.items():
        close = df["Close"].to_numpy(float)
        c, n = cost[a]
        with np.errstate(invalid="ignore"):
            under = close <= c * (1 - dip)
            back = close >= c
        recent = pd.Series(under).shift(1, fill_value=False).rolling(within, min_periods=1).max().to_numpy() > 0
        out[a] = pd.Series(_once_per(list(np.flatnonzero(back & recent & (n >= 1))), df.index, 90), df.index)
    return out


def insider_top_union(prices: dict, parts: int = 4, gap: int = 60) -> dict:
    """Does breadth beat the luck check when the parts are the best ones? The deflated Sharpe rewards a
    higher daily Sharpe, and a book that holds few trades at a time sits in cash on most days. The union
    of the four insider ideas closest to the bar (best deflated Sharpe 0.68-0.70), fixed S&P 1500 versions
    chosen before this family existed: insider_calm_fresh, insider_underwater, insider_filing_lag (late
    filers) and insider_consensus; the first `parts` of them. insider_union and calm_union mixed in
    weaker parts. One buy per stock per `gap` sessions; each part uses data up to its own signal day."""
    comps = [lambda q: insider_calm_fresh(q, gap=365, max_vol=0.3),
             lambda q: insider_underwater(q, buyers=1, discount=0.15),
             lambda q: insider_filing_lag(q, mode="late", buyers=1),
             lambda q: insider_consensus(q, votes=2, window=10)][:parts]
    return _one_per_gap([f(prices) for f in comps], prices, gap)


def sector_size_washout(prices: dict, drop: float = 0.15, bounce: int = 5, groups: int = 3) -> dict:
    """Market data only, against the luck check: the sector washouts have the strongest edge (ICIR up to
    +1.03) but buy a whole sector on one day, so their daily return comes in lumps (kurtosis 40-55). Here
    each sector is split into `groups` size groups (60-session average dollar volume, ranked within the
    sector that day): about three times as many, smaller groups, whose washouts come more often and less
    together. On the first day a group (3+ stocks) has its median stock down at least `drop` over 60
    sessions and its median `bounce`-day return positive, buy that group's stocks. Closes and volumes up
    to that day only."""
    close, vol = _panel(prices), _panel(prices, "Volume")
    dollar = (close * vol).rolling(60, min_periods=40).mean()
    sector, _ = _sector_median(close, close)
    r60, rb = close / close.shift(60) - 1, close / close.shift(bounce) - 1
    out = pd.DataFrame(False, index=close.index, columns=close.columns)
    for sec, names in sector.groupby(sector).groups.items():
        names = list(names)
        grp = np.ceil(dollar[names].rank(axis=1, pct=True) * groups)          # 1..groups, NaN: no history
        for k in range(1, groups + 1):
            m = grp == k
            ok = m.sum(axis=1) >= 3
            hit = ok & (r60[names].where(m).median(axis=1) <= -drop) & (rb[names].where(m).median(axis=1) > 0)
            turn = _entries(hit.to_frame("g"))["g"].astype(bool)
            out[names] |= m & turn.to_numpy()[:, None]
    return _own(out.astype(int), prices)


def sector_washout_calmest(prices: dict, drop: float = 0.15, bounce: int = 5, k: int = 5) -> dict:
    """Market data only: sector_washout (ICIR up to +1.03, fails only the luck check) with at most `k`
    stocks per washout: at the sector's turn, only its `k` calmest members (lowest 60-session volatility
    that day). The washouts' daily return comes in lumps (kurtosis 40-55) because each one buys a whole
    sector at once; sector_washout_calm kept every calm member and sector_size_washout's best version went
    back to whole sectors. A cap keeps each lump small while keeping the steadiest names. Closes up to the
    signal day only."""
    close = _panel(prices)
    sig = pd.DataFrame(sector_washout(prices, drop=drop, bounce=bounce)).reindex(index=close.index,
                                                                                 columns=close.columns)
    sig = sig.fillna(0).astype(bool)
    vol = close.pct_change(fill_method=None).rolling(60, min_periods=40).std()
    sector, _ = _sector_median(close, close)
    keep = pd.DataFrame(False, index=close.index, columns=close.columns)
    for sec, names in sector.groupby(sector).groups.items():
        names = list(names)
        rank = vol[names].where(sig[names]).rank(axis=1, method="first")         # 1 = calmest signalled
        keep[names] = (rank <= k) & sig[names]
    return _own(keep.astype(int), prices)


DEFENSIVE = {"three": ("Health Care", "Utilities", "Consumer Staples"), "two": ("Health Care", "Utilities")}


def insider_defensive(prices: dict, gap: int = 365, which: str = "three") -> dict:
    """Is the defensive-sector result real? The best luck-check scores so far all come from single-sector
    versions in Health Care or Utilities (insider_calm_fresh, insider_consensus, insider_underwater,
    insider_filing_lag): each the pick of eleven sectors, a selection the luck check pays for. Pooled: an
    opportunistic insider buyer (insider_fresh, 1 buyer, no purchase by that insider in the `gap` days
    before) in any defensive sector (`which`: Health Care, Utilities and Consumer Staples, or the first
    two). A real defensive edge should hold with the extra trades; a lucky pick should fade. Filings up to
    the signal day; sectors are the fixed GICS map used by every sector family."""
    from . import wide

    keep, sec = set(DEFENSIVE[which]), wide.sectors()
    return {a: (s if sec.get(a) in keep else s * 0) for a, s in insider_fresh(prices, buyers=1, gap=gap).items()}


def insider_stress_leader(prices: dict, drop: float = 0.10, lead: float = 0.0) -> dict:
    """insider_sector_stress for the sector's stronger names: an insider buys (insider_cluster, 1 buyer, 30
    days) while the sector's median stock is down at least `drop` over 60 sessions and the stock itself
    did better than that median by more than `lead`. The opposite of insider_sector_laggard: insiders
    buying the names that held up in a sell-off. Filings and closes up to the signal day."""
    sig = insider_sector_stress(prices, buyers=1, drop=drop)
    close = _panel(prices)
    ret = close / close.shift(60) - 1
    sector, med = _sector_median(close, ret)
    out = {}
    for a, s in sig.items():
        sec = sector.get(a)
        ahead = ((ret[a] - med[sec]) > lead).reindex(s.index).fillna(False).to_numpy() if sec is not None \
            else np.zeros(len(s), bool)
        out[a] = (s.astype(bool) & ahead).astype(int)
    return out


def insider_calm_low_short(prices: dict, max_vol: float = 0.3, max_rank: float = 0.3) -> dict:
    """The steadiest campaign with account D's filter: an insider buys (insider_low_vol, 1 buyer, 30 days)
    a calm stock (60-session volatility in the lowest `max_vol` of the universe) that short sellers are
    not betting against (20-day short share of off-exchange volume, FINRA, known from the next session,
    in the lowest `max_rank`). Unlike the sector-stress ideas it fires in most months."""
    from . import wide

    sig = insider_low_vol(prices, buyers=1, max_rank=max_vol)
    sv = wide.load_short_volume()
    if sv.empty:
        return {a: s * 0 for a, s in sig.items()}
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    sv = sv.reindex(index=idx, columns=list(prices)).shift(1)  # published after the close
    rank = sv.rolling(20, min_periods=10).mean().rank(axis=1, pct=True)
    return {a: (s * (rank[a].reindex(s.index) <= max_rank)).astype(int) for a, s in sig.items()}


def low_vol_monthly(prices: dict, bottom: float = 0.1, trend: int = 200) -> dict:
    """Market data only: the low-volatility effect (Baker-Bradley-Wurgler 2011: calm stocks earn as much
    as jumpy ones with far less risk). At each month end, buy the stocks whose 60-session volatility ranks
    in the calmest `bottom` share of the universe and that trade above their `trend`-day average (calm and
    not falling). It fires every month, so its month-to-month steadiness can be judged. Closes up to that
    day only."""
    close = _panel(prices)
    vol = close.pct_change(fill_method=None).rolling(60, min_periods=40).std()
    calm = vol.rank(axis=1, pct=True) <= bottom
    up = close > close.rolling(trend, min_periods=trend).mean()
    month_end = close.index.to_series().dt.to_period("M") != close.index.to_series().shift(-1).dt.to_period("M")
    return _own((calm & up & month_end.to_numpy()[:, None]).astype(int), prices)


def insider_calm_fresh(prices: dict, gap: int = 365, max_vol: float = 0.3) -> dict:
    """Two 13/14 ideas together: an opportunistic insider (insider_fresh, 1 buyer: no purchase of this stock
    by that insider in the `gap` days before) buys a calm stock (60-session volatility in the lowest
    `max_vol` of the universe, as insider_low_vol, the steadiest campaign under the 12-month rule).
    Filings and closes up to the signal day."""
    sig = insider_fresh(prices, buyers=1, gap=gap)
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    close = pd.DataFrame({a: df["Close"] for a, df in prices.items()}).reindex(idx)
    vol = close.pct_change(fill_method=None).rolling(60, min_periods=40).std()
    calm = vol.rank(axis=1, pct=True) <= max_vol
    return {a: (s.astype(bool) & calm[a].reindex(s.index).fillna(False).to_numpy()).astype(int)
            for a, s in sig.items()}


def turn_of_month(prices: dict, days_before: int = 1, max_vol: float = 0.3) -> dict:
    """Market data only: the turn-of-the-month effect (Ariel 1987, Lakonishok-Smidt 1988: stocks earn
    most of their return from the last day of a month to the first days of the next, when pay and fund
    flows arrive). At the close `days_before` sessions before the month's last session, buy the calm
    stocks (60-session volatility in the lowest `max_vol`) that trade above their 200-day average; it fires
    every month. The month's sessions come from the trading calendar (the data's own dates), so no future
    prices are used; only the last, unfinished month of the data counts its sessions as if it were over."""
    close = _panel(prices)
    vol = close.pct_change(fill_method=None).rolling(60, min_periods=40).std()
    calm = vol.rank(axis=1, pct=True) <= max_vol
    up = close > close.rolling(200, min_periods=200).mean()
    month = close.index.to_period("M")
    left = pd.Series(1, index=close.index).groupby(month).cumcount(ascending=False)  # sessions left this month
    day = (left == days_before).to_numpy()
    return _own((calm & up & day[:, None]).astype(int), prices)


def insider_filing_lag(prices: dict, mode: str = "prompt", buyers: int = 1) -> dict:
    """Does it matter how fast an insider reports a purchase? Form 4 is due within two business days of
    the trade. mode='prompt': only purchases filed within 1 day of the trade; mode='late': only those
    filed 3 or more days after it (insiders who were in no hurry, or hid it for a while). Then an
    insider cluster (30 days) of such purchases, signalled on the filing day. Filings up to that day."""
    t = _insider("P")
    if len(t):
        lag = (t["filed"] - t["traded"]).dt.days
        t = t[lag.notna() & ((lag <= 1) if mode == "prompt" else (lag >= 3))]
    return _clusters(t, prices, buyers, days=30)


def stress_calm_leaders(prices: dict, drop: float = 0.05, max_vol: float = 0.3) -> dict:
    """Market data only: what holds up in a sell-off. On the first day the universe's median stock has
    lost at least `drop` over 5 sessions (once per sell-off), buy the calm stocks (60-session volatility in
    the lowest `max_vol`) that still trade above their 200-day average. insider_market_stress (11/14)
    with the insiders replaced by price strength. Closes up to that day only."""
    close = _panel(prices)
    stress = (close / close.shift(5) - 1).median(axis=1) <= -drop
    first = (stress & ~stress.shift(1, fill_value=False)).to_numpy()
    vol = close.pct_change(fill_method=None).rolling(60, min_periods=40).std()
    calm = vol.rank(axis=1, pct=True) <= max_vol
    up = close > close.rolling(200, min_periods=200).mean()
    return _own((calm & up & first[:, None]).astype(int), prices)


def insider_union(prices: dict, parts: int = 4, gap: int = 60) -> dict:
    """Breadth against the luck check: every attempt fails the deflated Sharpe, which rewards a steadier
    daily return, and each insider idea alone holds few trades at a time. The union of the steadiest
    insider ideas, versions fixed before this family existed, in order of their months with signals:
    insider_low_short (account D's rule), insider_calm_fresh, insider_low_vol, insider_sector_stress; the
    first `parts` of them. A stock signalled again within `gap` sessions is not bought twice. Each part
    uses data up to its own signal day."""
    comps = [lambda p: insider_low_short(p, buyers=1, max_rank=0.3),
             lambda p: insider_calm_fresh(p, gap=365, max_vol=0.3),
             lambda p: insider_low_vol(p, buyers=2, max_rank=0.3),
             lambda p: insider_sector_stress(p, buyers=1, drop=0.15)][:parts]
    sigs = [f(prices) for f in comps]
    out = {}
    for a, df in prices.items():
        any_ = np.zeros(len(df), bool)
        for s in sigs:
            any_ |= s[a].reindex(df.index).fillna(0).to_numpy().astype(bool)
        keep, last = np.zeros(len(df), int), -10**9
        for i in np.flatnonzero(any_):
            if i - last > gap:
                keep[i], last = 1, i
        out[a] = pd.Series(keep, df.index)
    return out


def residual_momentum(prices: dict, top: float = 0.1, lookback: int = 252) -> dict:
    """Market data only: momentum of what is left after the market's move (Blitz-Huij-Martens 2011:
    about twice plain momentum's Sharpe, with far smaller crashes; plain momentum_12_1 failed here). Each
    day's residual is the stock's return minus its beta (over the previous `lookback` sessions, against the
    universe's median return) times the market's; at each month end, buy the `top` share with the highest
    residual return over the past year skipping the last month, divided by the residuals' volatility.
    Returns up to that day only."""
    close = _panel(prices)
    r = close.pct_change(fill_method=None)
    m = r.median(axis=1)
    cov = r.mul(m, axis=0).rolling(lookback, min_periods=lookback // 2).mean() \
        - r.rolling(lookback, min_periods=lookback // 2).mean().mul(m.rolling(lookback, min_periods=lookback // 2).mean(), axis=0)
    beta = cov.div(m.rolling(lookback, min_periods=lookback // 2).var(ddof=0), axis=0).shift(1)  # known the day before
    res = r - beta.mul(m, axis=0)
    win = lookback - 21
    score = (res.rolling(win, min_periods=win // 2).sum() / res.rolling(win, min_periods=win // 2).std()).shift(21)
    best = score.rank(axis=1, pct=True, ascending=False) <= top
    month_end = close.index.to_series().dt.to_period("M") != close.index.to_series().shift(-1).dt.to_period("M")
    return _own((best & month_end.to_numpy()[:, None]).astype(int), prices)


def same_month_seasonality(prices: dict, top: float = 0.1, years: int = 5) -> dict:
    """Market data only: the same calendar month again (Heston-Sadka 2008: a stock's return in a calendar
    month predicts its return in that month in later years, for 10+ years, apart from momentum and
    reversal). At each month end, buy the `top` share whose average return in the coming calendar month
    over the past `years` years is the highest (every one of those years needed). Month-end closes up to
    that day only: the newest month used is the coming month 11 months back."""
    close = _panel(prices)
    month = close.index.to_series().dt.to_period("M")
    month_end = (month != month.shift(-1)).to_numpy()
    # each month's return from its last close (the data's last day counts as a month end)
    mret = close[month_end].pct_change(fill_method=None)
    mret.index = month[month_end].to_numpy()
    # at the end of month m, the coming month m+1 was last seen 11 months back, then 23, 35, ...
    score = sum(mret.shift(12 * k - 1) for k in range(1, years + 1)) / years
    best = score.rank(axis=1, pct=True, ascending=False) <= top
    sig = pd.DataFrame(False, index=close.index, columns=close.columns)
    sig.loc[month_end] = best.reindex(month[month_end].to_numpy()).fillna(False).to_numpy()
    return _own(sig.astype(int), prices)


def smooth_momentum(prices: dict, top: float = 0.2, within: float = 0.5) -> dict:
    """Market data only: momentum earned bit by bit (Da-Gurun-Warachka 2014, "frog in the pan": investors
    under-react to a stream of small moves more than to a few big jumps, so continuous winners keep going
    and do not crash as hard; plain momentum_12_1 failed here). At each month end, among the `top` share
    with the highest return over the past year skipping the last month, buy the `within` share with the
    smoothest path: information discreteness = sign(return) x (share of down days - share of up days) over
    the same window, lowest first. Closes up to that day only."""
    close = _panel(prices)
    r = close.pct_change(fill_method=None)
    mom = close.shift(21) / close.shift(252) - 1
    win = 231  # sessions from 252 to 21 back
    up = (r > 0).astype(float).where(r.notna()).shift(21).rolling(win, min_periods=win // 2).mean()
    down = (r < 0).astype(float).where(r.notna()).shift(21).rolling(win, min_periods=win // 2).mean()
    disc = np.sign(mom) * (down - up)
    winners = mom.rank(axis=1, pct=True, ascending=False) <= top
    smooth = disc.where(winners).rank(axis=1, pct=True) <= within
    month_end = close.index.to_series().dt.to_period("M") != close.index.to_series().shift(-1).dt.to_period("M")
    return _own((winners & smooth & month_end.to_numpy()[:, None]).astype(int), prices)


def overnight_momentum(prices: dict, lookback: int = 20, top: float = 0.1) -> dict:
    """Market data only: stocks whose gains come overnight (close to next open) keep outperforming
    (Lou-Polk-Skouras 2019: overnight returns carry the persistent buying, intraday ones the noise).
    Each Friday, buy the stocks in the top `top` share of the sum of the last `lookback` overnight
    returns. Opens and closes up to the signal day only."""
    close, open_ = _panel(prices), _panel(prices, "Open")
    night = np.log(open_ / close.shift(1)).rolling(lookback, min_periods=lookback).sum()
    rank = night.rank(axis=1, pct=True, ascending=False)
    friday = close.index.dayofweek == 4
    return _own(((rank <= top) & friday[:, None]).astype(int), prices)


def insider_accumulation(prices: dict, buyers: int = 1, volume: float = 2.0) -> dict:
    """Insiders bought and the market follows: within 10 sessions after an insider cluster (30 days),
    the first up day (close above the day before) on at least `volume` times the stock's usual volume
    (average of the 50 sessions before that day). Big buyers joining the insiders is a second, independent
    vote. Closes and volumes up to the signal day only."""
    sig = insider_cluster(prices, buyers=buyers, days=30)
    out = {}
    for a, df in prices.items():
        c, v = df["Close"], df["Volume"].astype(float)
        usual = v.rolling(50, min_periods=50).mean().shift(1)
        heavy = ((v >= volume * usual) & (c > c.shift(1))).to_numpy()
        s = np.zeros(len(df), int)
        for i in np.flatnonzero(sig[a].to_numpy().astype(bool)):
            after = np.flatnonzero(heavy[i + 1:i + 11])
            if len(after):
                s[i + 1 + after[0]] = 1
        out[a] = pd.Series(s, df.index)
    return out


def insider_fund(prices: dict, buyers: int = 2, feature: str = "f_sue", min_rank: float = 0.5) -> dict:
    """Insider clusters in companies whose last filed fundamentals look good: the day a cluster forms
    (insider_cluster, 90 days) and the stock's `feature` (algo/fundamentals.py: f_sue = earnings
    surprise vs a year earlier, f_ey = earnings yield) ranks in the top `1 - min_rank` of the S&P 1500
    that day. Fundamentals count from the session after their 10-Q / 10-K was filed."""
    from . import fundamentals

    sig = insider_cluster(prices, buyers=buyers, days=90)
    idx = pd.DatetimeIndex(sorted(set().union(*(df.index for df in prices.values()))))
    close = pd.DataFrame({a: df["Close"] for a, df in prices.items()}).reindex(idx)
    f = fundamentals.features(idx, close)[feature]
    rank = f.rank(axis=1, pct=True)
    return {a: (s * (rank[a].reindex(s.index) >= min_rank)).astype(int) for a, s in sig.items()}


# ------------------------------------------------------------------ news (Alpaca / Benzinga, algo.wide_news)
# Three ideas written down on 2026-11-14, before any of them was scored on the S&P 1500:
# - a big drop nobody wrote about reverses (Chan 2003, "Stock price reaction to news and no-news": moves
#   without news reverse, moves with news do not);
# - a big drop on bad headlines, outside earnings, is overdone and reverses (the sign the 22 assets of
#   the hourly system showed: after a bad-headline day the next days were slightly better than usual);
# - a big rise on good headlines, outside earnings, keeps drifting (the classic drift after news).
# Earnings days are left out of the last two: the reaction to earnings has its own families.

def _news_frame(prices: dict):
    """Per stock: its news per bar, its daily return in units of its usual move (the 60 sessions
    before), and the bars a news rule may fire on: inside the downloaded days, the stock covered by
    the news at all (an article in the 250 sessions before: without that, no news is no data)."""
    from . import wide_news

    by, first, last = wide_news.by_stock(prices)
    for a, df in prices.items():
        w = by[a]
        ret = df["Close"].pct_change()
        move = ret / ret.rolling(60, min_periods=40).std().shift(1)
        covered = w["n"].rolling(250, min_periods=1).sum().shift(1).fillna(0) > 0
        ok = covered.to_numpy() & (df.index >= first) & (df.index <= last)
        yield a, df, w, move, ok


def _not_earnings(a: str, index: pd.DatetimeIndex, e: pd.DataFrame) -> np.ndarray:
    """False on a stock's earnings reaction sessions (the release day and the session after it)."""
    out = np.ones(len(index), bool)
    for p in np.unique(index.searchsorted(pd.DatetimeIndex(e.loc[e["ticker"] == a, "day"]), side="left")):
        out[p:p + 2] = False
    return out


def news_quiet_drop(prices: dict, drop: float = 2.0, quiet: int = 3) -> dict:
    """Buy at the close of a day a stock falls at least `drop` times its usual daily move while no
    article about the company appeared in the last `quiet` sessions, that day included."""
    out = {}
    for a, df, w, move, ok in _news_frame(prices):
        silent = w["n"].rolling(quiet, min_periods=1).sum() == 0
        out[a] = ((move <= -drop) & silent & ok).astype(int)
    return out


def news_bad_day(prices: dict, drop: float = 2.0, articles: int = 2) -> dict:
    """Buy at the close of a day a stock falls at least `drop` times its usual daily move on at least
    `articles` articles about the company, more of them bad than good; not on its earnings."""
    from . import wide

    e = wide.load_earnings()
    out = {}
    for a, df, w, move, ok in _news_frame(prices):
        bad = (w["n"] >= articles) & (w["neg"] > w["pos"])
        out[a] = ((move <= -drop) & bad & ok & _not_earnings(a, df.index, e)).astype(int)
    return out


def news_good_day(prices: dict, rise: float = 2.0, articles: int = 2) -> dict:
    """Buy at the close of a day a stock rises at least `rise` times its usual daily move on at least
    `articles` articles about the company, more of them good than bad; not on its earnings."""
    from . import wide

    e = wide.load_earnings()
    out = {}
    for a, df, w, move, ok in _news_frame(prices):
        good = (w["n"] >= articles) & (w["pos"] > w["neg"])
        out[a] = ((move >= rise) & good & ok & _not_earnings(a, df.index, e)).astype(int)
    return out


def net_buyback(prices: dict, shrink: float = 0.02, trend: int = 200) -> dict:
    """The net buyback effect (Pontiff-Woodgate 2008, Daniel-Titman 2006; among the few anomalies Fama-French
    2008 found in big and small stocks alike): companies that shrink their share count outperform those that
    issue shares, because managers buy back when they know the shares are cheap (the insiders' idea, done by
    the company). At each month end, buy a stock whose share count (10-Q / 10-K, algo/fundamentals.py, filed
    before that day) is at least `shrink` below the count known a year earlier, but not more than 25% below
    (a fall that big is a reverse split or a data error, not a buyback); with `trend`, only above its
    `trend`-day average. One idea written down before scoring (2026-12-06), few versions."""
    from . import fundamentals

    close = _panel(prices)
    days = close.index.to_series()
    ends = close.index[(days.dt.to_period("M") != days.shift(-1).dt.to_period("M")).to_numpy()]
    fd = fundamentals.load()
    shares = fd[fd["item"] == "shares"] if len(fd) else fd
    sig = pd.DataFrame(False, close.index, close.columns)
    year_ago = pd.DatetimeIndex(ends - pd.Timedelta(days=365))
    for a, g in shares.groupby("ticker"):
        if a not in sig.columns:
            continue
        now = fundamentals._known(g, pd.DatetimeIndex(ends)).to_numpy()
        then = fundamentals._known(g, year_ago).to_numpy()
        with np.errstate(divide="ignore", invalid="ignore"):
            chg = np.where(then > 0, now / then - 1, np.nan)
        sig.loc[ends[(chg <= -shrink) & (chg >= -0.25)], a] = True
    if trend:
        sig &= (close > close.rolling(trend, min_periods=trend).mean()).fillna(False)
    return _own(sig.astype(int), prices)


def insider_buyback(prices: dict, buyers: int = 1, shrink: float = 0.02) -> dict:
    """Insiders buy while the company buys back its own shares (Babenko-Tserlukevich-Vedrashko 2012: buybacks
    backed by insider purchases earn more): an insider purchase (insider_cluster, `buyers` within 90 days, the
    filing day) in a company whose share count, from the 10-Q / 10-K filed before that day, is at least
    `shrink` below the count known a year earlier (not more than 25%: a reverse split). Two kinds of
    management money pointing the same way. Filings up to the signal day only (2026-12-07)."""
    from . import fundamentals

    sig = insider_cluster(prices, buyers=buyers, days=90)
    fd = fundamentals.load()
    shares = fd[fd["item"] == "shares"] if len(fd) else fd
    by = dict(tuple(shares.groupby("ticker"))) if len(shares) else {}
    out = {}
    for a, s in sig.items():
        keep = pd.Series(0, s.index)
        on = s.index[s.to_numpy() > 0]
        if len(on) and a in by:
            now = fundamentals._known(by[a], pd.DatetimeIndex(on)).to_numpy()
            then = fundamentals._known(by[a], pd.DatetimeIndex(on - pd.Timedelta(days=365))).to_numpy()
            with np.errstate(divide="ignore", invalid="ignore"):
                chg = np.where(then > 0, now / then - 1, np.nan)
            keep.loc[on[(chg <= -shrink) & (chg >= -0.25)]] = 1
        out[a] = keep.astype(int)
    return out


def insider_cash_earnings(prices: dict, buyers: int = 1, max_accr: float = -0.05) -> dict:
    """Insiders buy a company whose profits are backed by cash: an insider purchase (insider_cluster,
    `buyers` within 90 days, the filing day) in a company whose last 4 quarters of operating cash flow are
    positive and at least its net income, by `max_accr` of its assets ((net income - cash flow) / assets
    <= max_accr). The accrual anomaly (Sloan 1996; Richardson-Sloan-Soliman-Tuna 2005): earnings made of
    accruals rather than cash do not last, and the market prices them as if they would. Beneish-Vargus
    2002 found insider buying makes high accruals more persistent, so this asks a different question: do
    insider buys do better when the earnings are already cash? Quarters filed before the signal day only
    (fundamentals._ttm / _known). -0.05 keeps about the most cash-rich 30% (0.0 kept 72%: depreciation puts
    most companies' cash flow above their profit). Written down before scoring (2026-12-08), few versions."""
    from . import fundamentals

    sig = insider_cluster(prices, buyers=buyers, days=90)
    fd = fundamentals.load()
    by = dict(tuple(fd[fd["item"].isin(["ni_q", "cfo_q", "assets"])].groupby("ticker"))) if len(fd) else {}
    out = {}
    for a, s in sig.items():
        keep = pd.Series(0, s.index)
        on = pd.DatetimeIndex(s.index[s.to_numpy() > 0])
        if len(on) and a in by:
            it = dict(tuple(by[a].groupby("item")))
            if {"ni_q", "cfo_q", "assets"} <= set(it):
                ni = fundamentals._known(fundamentals._ttm(it["ni_q"]), on).to_numpy()
                cfo = fundamentals._known(fundamentals._ttm(it["cfo_q"]), on).to_numpy()
                assets = fundamentals._known(it["assets"], on).to_numpy()
                with np.errstate(divide="ignore", invalid="ignore"):
                    accr = np.where(assets > 0, (ni - cfo) / assets, np.nan)
                keep.loc[on[(accr <= max_accr) & (cfo > 0)]] = 1
        out[a] = keep.astype(int)
    return out


WIDE_FAMILIES = {
    "insider_cluster": (insider_cluster, {"buyers": [2, 3], "days": [30, 90]}),
    "insider_big_buy": (insider_big_buy, {"min_value": [100_000, 500_000], "officer": [True, False]}),
    "momentum_12_1": (momentum_12_1, {"top": [0.05, 0.1]}),
    "reversal_5d": (reversal_5d, {"bottom": [0.02, 0.05]}),
    "high_52w": (high_52w, {"within": [0.01, 0.03]}),
    "insider_dip": (insider_dip, {"buyers": [2, 3], "days": [30, 90], "drop": [0.1, 0.2]}),
    "earnings_reaction": (earnings_reaction, {"z": [1.5, 2.5, 3.5], "volume": [1.5]},
                          {"rules": ["hold 20 days", "hold 40 days", "trailing 3 ATR, out in 60 days"]}),
    "earnings_overreaction": (earnings_overreaction, {"z": [1.5, 2.5, 3.5], "volume": [1.5]},
                              {"rules": ["hold 20 days", "hold 40 days", "trailing 3 ATR, out in 60 days"]}),
    # few versions on purpose (every one counts as a try): 2 models x 2 portfolio sizes, whole S&P 1500,
    # held one month (the horizon it is trained for)
    "ml_rank": (ml_rank, {"model": ["ridge", "gbm"], "top": [0.02, 0.05]},
                {"rules": ["hold 20 days"], "segments": ["sp1500"], "trend": False}),
    # the same ranker with FINRA short-selling features added (2026-10-05): its own 4 tries
    "ml_rank_short": (lambda prices, **p: ml_rank(prices, short=True, **p), {"model": ["ridge", "gbm"], "top": [0.02, 0.05]},
                      {"rules": ["hold 20 days"], "segments": ["sp1500"], "trend": False}),
    # the ranker with SEC fundamentals added too (2026-10-06): its own 4 tries
    "ml_rank_fund": (lambda prices, **p: ml_rank(prices, short=True, fund=True, **p), {"model": ["ridge", "gbm"], "top": [0.02, 0.05]},
                     {"rules": ["hold 20 days"], "segments": ["sp1500"], "trend": False}),
    # insider clusters where short sellers are not against the stock (FINRA short volume, 2026-10-05)
    "insider_low_short": (insider_low_short, {"buyers": [2, 3], "max_rank": [0.5, 0.3]},
                          {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                           "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insider clusters in companies that just beat (SUE) or are cheap on earnings (SEC XBRL, 2026-10-06)
    "insider_fund": (insider_fund, {"buyers": [2, 3], "feature": ["f_sue", "f_ey"]},
                     {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                      "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insider clusters right after an earnings release the market did not like (2026-10-07)
    "insider_after_earnings": (insider_after_earnings, {"buyers": [2, 3], "window": [20, 40]},
                               {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insider clusters with real money relative to the company's size (2026-10-08)
    "insider_conviction": (insider_conviction, {"buyers": [2, 3], "min_bp": [2.0, 10.0]},
                           {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                            "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insider clusters bought once the price turns up through its average (2026-10-09)
    "insider_confirm": (insider_confirm, {"buyers": [2, 3], "wait": [10, 30]},
                        {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                         "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insider clusters in a sector-wide wave of insider buying (2026-10-10)
    "insider_sector_wave": (insider_sector_wave, {"buyers": [2, 3], "companies": [3, 5]},
                            {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                             "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # clusters of insiders buying for the first time in 1-2 years ("opportunistic", 2026-10-11)
    "insider_fresh": (insider_fresh, {"buyers": [1, 2], "gap": [365, 730]},
                      {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                       "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # the same, officers only (CEO, CFO...) (2026-10-12)
    "insider_fresh_officer": (insider_fresh_officer, {"buyers": [1, 2], "gap": [180, 365]},
                              {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                               "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # fresh insider buyers during a sector-wide wave of insider clusters (2026-10-13)
    "insider_fresh_wave": (insider_fresh_wave, {"buyers": [1, 2], "companies": [3, 5]},
                           {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                            "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # buying below the price several insiders just paid (2026-10-14)
    "insider_underwater": (insider_underwater, {"buyers": [1, 2], "discount": [0.05, 0.15]},
                           {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                            "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insider buying while no insider sells (2026-10-15)
    "insider_clean": (insider_clean, {"buyers": [1, 2], "quiet": [180, 365]},
                      {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                       "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # the same insider buying again within weeks (2026-10-15)
    "insider_repeat": (insider_repeat, {"buys": [2, 3], "window": [30, 90]},
                       {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                        "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insiders buying while the whole market sells off (2026-10-16)
    "insider_market_stress": (insider_market_stress, {"buyers": [1, 2], "drop": [0.03, 0.06]},
                              {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                               "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # the CEO (or CFO) buying with their own money (2026-10-16)
    "insider_top_exec": (insider_top_exec, {"min_value": [100_000, 500_000], "who": ["ceo", "ceo_cfo"]},
                         {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                          "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # several insider ideas agreeing on the same stock (2026-10-17)
    "insider_consensus": (insider_consensus, {"votes": [2, 3], "window": [10, 30]},
                          {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                           "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insiders buying 30-50% under the one-year high (2026-10-17)
    "insider_deep_value": (insider_deep_value, {"buyers": [1, 2], "below": [0.3, 0.5]},
                           {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                            "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insiders buying the laggard of its sector (2026-10-18)
    "insider_sector_laggard": (insider_sector_laggard, {"buyers": [1, 2], "lag": [0.10, 0.20]},
                               {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insiders buying calm, low-volatility stocks (2026-10-18)
    "insider_low_vol": (insider_low_vol, {"buyers": [1, 2], "max_rank": [0.3, 0.5]},
                        {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                         "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insiders buying heavily shorted stocks: the squeeze (2026-10-19)
    "insider_high_short": (insider_high_short, {"buyers": [1, 2], "min_rank": [0.7, 0.9]},
                           {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                            "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insiders buying the year's strong performers (2026-10-19)
    "insider_momentum": (insider_momentum, {"buyers": [1, 2], "min_rank": [0.7, 0.9]},
                         {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                          "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insiders bought a falling stock: buy when the price turns back up (2026-10-20)
    "insider_turn": (insider_turn, {"buyers": [1, 2], "window": [10, 20]},
                     {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                      "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insider buys that break the insider's yearly habit (2026-10-21)
    "insider_opportunistic": (insider_opportunistic, {"buyers": [1, 2], "years": [2, 3]},
                              {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                               "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # opportunistic insider buys where short sellers are not against the stock (2026-10-22)
    "insider_opportunistic_low_short": (insider_opportunistic_low_short, {"buyers": [1, 2], "max_rank": [0.3, 0.5]},
                                        {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                         "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # the CEO or CFO breaking the habit (2026-10-22)
    "insider_opportunistic_exec": (insider_opportunistic_exec, {"who": ["ceo", "ceo_cfo"], "years": [1, 2]},
                                   {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                    "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # opportunistic insider buys in a sector-wide wave of them (2026-10-23)
    "insider_opportunistic_wave": (insider_opportunistic_wave, {"companies": [3, 5], "window": [30, 60]},
                                   {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                    "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # market and FINRA data only: momentum winners short sellers avoid, monthly (2026-10-23)
    "momentum_low_short": (momentum_low_short, {"top": [0.05, 0.1], "max_rank": [0.3, 0.5]},
                           {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                            "segments": ["sp1500"], "trend": False}),
    # insider waves where short sellers are not against the stock (2026-10-24)
    "insider_wave_low_short": (insider_wave_low_short, {"companies": [3, 5], "max_rank": [0.3, 0.5]},
                               {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # market data only: the strongest sectors' stocks above their average, monthly (2026-10-24)
    "sector_momentum": (sector_momentum, {"top": [2, 3], "ma": [100, 200]},
                        {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                         "segments": ["sp1500"], "trend": False}),
    # insider clusters while the stock's own sector sells off (2026-10-25)
    "insider_sector_stress": (insider_sector_stress, {"buyers": [1, 2], "drop": [0.08, 0.15]},
                              {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                               "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # market data only: steady momentum winners (low volatility), monthly (2026-10-25)
    "momentum_low_vol": (momentum_low_vol, {"top": [0.05, 0.1], "max_vol": [0.3, 0.5]},
                         {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                          "segments": ["sp1500"], "trend": False}),
    # insider waves in a falling sector (2026-10-26)
    "insider_wave_stress": (insider_wave_stress, {"companies": [3, 5], "drop": [0.08, 0.15]},
                            {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                             "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # market data only: weekly dips of long-term winners (2026-10-26)
    "momentum_pullback": (momentum_pullback, {"top": [0.1, 0.2], "bottom": [0.05, 0.1]},
                          {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                           "segments": ["sp1500"], "trend": False}),
    # insiders in a falling sector where short sellers are not against the stock (2026-10-27)
    "insider_stress_low_short": (insider_stress_low_short, {"drop": [0.08, 0.15], "max_rank": [0.3, 0.5]},
                                 {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                  "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # market data only: weekly reversal of the drop against the stock's own sector (2026-10-27)
    "sector_reversal": (sector_reversal, {"lookback": [5, 10], "bottom": [0.02, 0.05]},
                        {"rules": ["hold 5 days", "hold 10 days"], "segments": ["sp1500"], "trend": False}),
    # market data only: a sold-off sector's first bounce, all its stocks (2026-10-28)
    "sector_washout": (sector_washout, {"drop": [0.1, 0.15], "bounce": [5, 10]},
                       {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                        "segments": ["sp1500"], "trend": False}),
    # insiders buying the names that held up in a falling sector (2026-10-28)
    "insider_stress_leader": (insider_stress_leader, {"drop": [0.08, 0.15], "lead": [0.0, 0.05]},
                              {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                               "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insiders buying calm stocks short sellers are not against (2026-10-29)
    "insider_calm_low_short": (insider_calm_low_short, {"max_vol": [0.3, 0.5], "max_rank": [0.3, 0.5]},
                               {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # market data only: the calmest stocks in an uptrend, monthly (2026-10-29)
    "low_vol_monthly": (low_vol_monthly, {"bottom": [0.05, 0.1], "trend": [100, 200]},
                        {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                         "segments": ["sp1500"], "trend": False}),
    # opportunistic insiders buying calm stocks (2026-10-30)
    "insider_calm_fresh": (insider_calm_fresh, {"gap": [365, 730], "max_vol": [0.3, 0.5]},
                           {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                            "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # market data only: calm uptrending stocks over the turn of the month (2026-10-30)
    "turn_of_month": (turn_of_month, {"days_before": [0, 1], "max_vol": [0.2, 0.4]},
                      {"rules": ["hold 5 days"], "segments": ["sp1500"], "trend": False}),
    # insider purchases filed promptly vs late (2026-10-31)
    "insider_filing_lag": (insider_filing_lag, {"mode": ["prompt", "late"], "buyers": [1, 2]},
                           {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                            "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # market data only: calm uptrending stocks at the start of a market sell-off (2026-10-31)
    "stress_calm_leaders": (stress_calm_leaders, {"drop": [0.03, 0.05], "max_vol": [0.2, 0.4]},
                            {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                             "segments": ["sp1500"], "trend": False}),
    # the steadiest insider ideas together: more trades at a time for a steadier return (2026-11-01)
    "insider_union": (insider_union, {"parts": [2, 4], "gap": [60]},
                      {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                       "segments": ["sp1500"], "trend": False}),
    # market data only: momentum of the market-neutral residual return, monthly (2026-11-01)
    "residual_momentum": (residual_momentum, {"top": [0.05, 0.1], "lookback": [252]},
                          {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                           "segments": ["sp1500"], "trend": False}),
    # market data only: the same calendar month in past years, monthly (2026-11-02)
    "same_month_seasonality": (same_month_seasonality, {"top": [0.05, 0.1], "years": [5, 10]},
                               {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                                "segments": ["sp1500"], "trend": False}),
    # market data only: momentum built from many small moves, monthly (2026-11-02)
    "smooth_momentum": (smooth_momentum, {"top": [0.1, 0.2], "within": [0.3, 0.5]},
                        {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                         "segments": ["sp1500"], "trend": False}),
    # market data only: sector_washout at the stock level, with the sector confirming (2026-11-03)
    "stock_washout": (stock_washout, {"drop": [0.15, 0.25], "bounce": [3, 5]},
                      {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                       "segments": ["sp1500"], "trend": False}),
    # market data only: a sector's heavily traded leaders rise, its laggards follow (2026-11-03)
    "lead_lag_sector": (lead_lag_sector, {"lead": [0.03, 0.05], "days": [5, 10]},
                        {"rules": ["hold 10 days", "trailing 3 ATR, out in 60 days"],
                         "segments": ["sp1500"], "trend": False}),
    # market data only: the sector washout, calm stocks only (2026-11-04)
    "sector_washout_calm": (sector_washout_calm, {"drop": [0.10, 0.15], "bounce": [5], "max_vol": [0.3, 0.5]},
                            {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                             "segments": ["sp1500"], "trend": False}),
    # insiders buying calm stocks of a stressed sector (2026-11-04)
    "insider_calm_stress": (insider_calm_stress, {"buyers": [1], "drop": [0.08, 0.15], "max_vol": [0.3, 0.5]},
                            {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                             "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # the calm ideas with unrelated triggers together, against the luck check (2026-11-05)
    "calm_union": (calm_union, {"parts": [2, 3], "gap": [60]},
                   {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                    "segments": ["sp1500"], "trend": False}),
    # market data only: the sector washout, the stocks that fell least (2026-11-05)
    "sector_washout_leaders": (sector_washout_leaders, {"drop": [0.10, 0.15], "bounce": [5], "within": [0.3, 0.5]},
                               {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                                "segments": ["sp1500"], "trend": False}),
    # insiders under water in a calm stock, against the luck check (2026-11-06)
    "insider_calm_underwater": (insider_calm_underwater, {"buyers": [1], "discount": [0.10, 0.20],
                                                          "max_vol": [0.3, 0.5]},
                                {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                 "segments": ["sp1500"], "trend": False}),
    # account C's rule, buying at the turn instead of into the fall (2026-11-09)
    "insider_underwater_turn": (insider_underwater_turn, {"discount": [0.15, 0.25], "confirm": ["stock", "sector"],
                                                          "bounce": [3]},
                                {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                 "segments": ["sp1500"], "trend": False}),
    # the turn applied to the idea closest to the luck check (2026-11-10)
    "insider_calm_fresh_turn": (insider_calm_fresh_turn, {"max_vol": [0.3, 0.5], "confirm": ["stock", "sector"],
                                                          "wait": [10]},
                                {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                 "segments": ["sp1500"], "trend": False}),
    # account C's idea in each stock's own volatility, not a fixed percentage (2026-11-11)
    "insider_underwater_z": (insider_underwater_z, {"buyers": [1, 2], "z": [2.0, 3.0, 4.0]},
                             {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                              "segments": ["sp1500"], "trend": False}),
    # under water, then back at the insiders' price: the floor held (2026-11-11)
    "insider_reclaim": (insider_reclaim, {"dip": [0.10, 0.20], "within": [20, 60]},
                        {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                         "segments": ["sp1500"], "trend": False}),
    # the four insider ideas closest to the luck check, together (2026-11-06)
    "insider_top_union": (insider_top_union, {"parts": [2, 4], "gap": [60]},
                          {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                           "segments": ["sp1500"], "trend": False}),
    # market data only: the sector washout by size group within each sector, smaller lots (2026-11-07)
    "sector_size_washout": (sector_size_washout, {"drop": [0.10, 0.15], "bounce": [5], "groups": [2, 3]},
                            {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                             "segments": ["sp1500"], "trend": False}),
    # market data only: the sector washout, at most k (the calmest) stocks per washout (2026-11-08)
    "sector_washout_calmest": (sector_washout_calmest, {"drop": [0.10, 0.15], "bounce": [5], "k": [5, 10]},
                               {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                                "segments": ["sp1500"], "trend": False}),
    # opportunistic insiders in the defensive sectors pooled: is the sector result real? (2026-11-07)
    "insider_defensive": (insider_defensive, {"gap": [365, 730], "which": ["three", "two"]},
                          {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                           "segments": ["sp1500"], "trend": False}),
    # market data only: overnight-return momentum, weekly (2026-10-21)
    "overnight_momentum": (overnight_momentum, {"lookback": [20, 60], "top": [0.05, 0.1]},
                           {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"],
                            "segments": ["sp1500"], "trend": False}),
    # insiders bought, then a heavy-volume up day: big buyers follow (2026-10-20)
    "insider_accumulation": (insider_accumulation, {"buyers": [1, 2], "volume": [1.5, 2.5]},
                             {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                              "segments": ["sp1500", "sector:Industrials"], "trend": False}),
    # insider clusters filtered by the ML scorer: 2 models x 2 shares kept, held the 60 sessions it is
    # trained for (wide stop: the model bets on the 3 months, not the first days)
    "insider_ml": (insider_ml, {"model": ["ridge", "gbm"], "keep": [0.5, 0.3]},
                   {"rules": {"hold 60 days": dict(stop_atr=4.0, rr=None, max_bars=60)}, "segments": ["sp1500"],
                    "trend": False}),
    # news (2026-11-14, user's go: "fix it and make it useful for some account"): three ideas written down
    # before scoring, few versions each (every one counts as a try). Skipped until the news is downloaded.
    "news_quiet_drop": (news_quiet_drop, {"drop": [2.0, 3.0], "quiet": [3, 10]},
                        {"rules": ["hold 5 days", "hold 10 days"], "segments": ["sp1500"], "trend": False}),
    "news_bad_day": (news_bad_day, {"drop": [2.0, 3.0], "articles": [1, 3]},
                     {"rules": ["hold 5 days", "hold 10 days"], "segments": ["sp1500"], "trend": False}),
    "news_good_day": (news_good_day, {"rise": [2.0, 3.0], "articles": [1, 3]},
                      {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"], "segments": ["sp1500"],
                       "trend": False}),
    # after the review of 6 Dec 2026: one published idea with an economic reason, few versions (every one
    # counts in the luck check). Companies buying back their own shares, monthly.
    "net_buyback": (net_buyback, {"shrink": [0.02, 0.05], "trend": [0, 200]},
                    {"rules": ["hold 20 days", "trailing 3 ATR, out in 60 days"], "segments": ["sp1500"],
                     "trend": False}),
    # 2026-12-07: net_buyback alone failed (5/14 at best; a slow effect for 20-60 day trades). Here in the
    # format that works, insider purchases, kept when the company is buying back its shares too.
    "insider_buyback": (insider_buyback, {"buyers": [1, 2], "shrink": [0.02]},
                        {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"], "segments": ["sp1500"],
                         "trend": False}),
    # 2026-12-08: another company-accounts fact in the insider format: insider buys where the profits are
    # cash (low accruals), not book entries. The same small grid and rules as insider_buyback.
    "insider_cash_earnings": (insider_cash_earnings, {"buyers": [1, 2], "max_accr": [-0.05]},
                              {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"], "segments": ["sp1500"],
                               "trend": False}),
    # 2026-12-09: not insiders. The earnings announcement premium, bought a few days before the date last
    # year's release predicts and held through it (short holds: the effect is around the release).
    "earnings_run_up": (earnings_run_up, {"lead": [3, 6]},
                        {"rules": ["hold 5 days", "hold 10 days"], "segments": ["sp1500"], "trend": False}),
    # 2026-12-10: back to insiders, the strongest source so far, but asking who buys: someone whose earlier
    # buys worked (their outcome known by the signal day). The rules of the insider families.
    "insider_track_record": (insider_track_record, {"past": [2, 3], "hit": [0.67]},
                             {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"], "segments": ["sp1500"],
                              "trend": False}),
    # 2026-12-11: a seasonal reason for a price to be too low (tax-loss selling in December) met by insiders
    # buying; few signals a year, so a looser and a stricter version of the fall only
    "insider_tax_loss": (insider_tax_loss, {"buyers": [1], "drop": [0.2, 0.35]},
                         {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"], "segments": ["sp1500"],
                          "trend": False}),
    # 2026-12-12: short sellers as the informed side, alone: a sharp retreat of shorting. Short holds:
    # the flow papers find the effect within weeks.
    "short_retreat": (short_retreat, {"ratio": [0.6, 0.75]},
                      {"rules": ["hold 10 days", "hold 20 days"], "segments": ["sp1500"], "trend": False}),
    # 2026-12-13: insiders buying strength at the anchor (the 52-week high), the opposite of most insider
    # families; the insider rules
    "insider_near_high": (insider_near_high, {"buyers": [1, 2], "within": [0.05]},
                          {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"], "segments": ["sp1500"],
                           "trend": False}),
    # 2026-12-14: insiders buying strength failed (2-4/14); back to what came closest: an insider with a
    # record, filtered like account A's rule (low short selling)
    "insider_track_low_short": (insider_track_low_short, {"past": [1, 2], "max_rank": [0.3]},
                                {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                 "segments": ["sp1500"], "trend": False}),
    # 2026-12-15: the best market-data idea (sector washout, 13/14) with insiders as the stock pickers: at
    # the sector's turn, only the names an insider bought during the fall
    "sector_washout_insider": (sector_washout_insider, {"drop": [0.14], "bounce": [4], "window": [60, 120]},
                               {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                "segments": ["sp1500"], "trend": False}),
    "sector_washout_wave": (sector_washout_wave, {"drop": [0.14], "bounce": [4], "companies": [3, 5], "window": [60]},
                            {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                             "segments": ["sp1500"], "trend": False}),
    "insider_after_washout": (insider_after_washout, {"drop": [0.14], "bounce": [4], "after": [20, 60]},
                              {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                               "segments": ["sp1500"], "trend": False}),
    "insider_strong_sector": (insider_strong_sector, {"top": [0.3, 0.5]},
                              {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                               "segments": ["sp1500"], "trend": False}),
    "insider_market_wave": (insider_market_wave, {"window": [20], "top": [0.2, 0.4]},
                            {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                             "segments": ["sp1500"], "trend": False}),
    "insider_wave_underwater": (insider_wave_underwater, {"discount": [0.15, 0.25], "window": [20], "top": [0.3]},
                                {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                 "segments": ["sp1500"], "trend": False}),
    "sector_washout_market_wave": (sector_washout_market_wave,
                                   {"drop": [0.14], "bounce": [4], "window": [20], "top": [0.3, 0.5]},
                                   {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                    "segments": ["sp1500"], "trend": False}),
    "loser_market_wave": (loser_market_wave, {"lookback": [20], "bottom": [0.1], "window": [20], "top": [0.3, 0.5]},
                          {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                           "segments": ["sp1500"], "trend": False}),
    "insider_low_short_wave": (insider_low_short_wave, {"max_rank": [0.3], "window": [20], "top": [0.3, 0.5]},
                               {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                "segments": ["sp1500"], "trend": False}),
    "insider_laggard_wave": (insider_laggard_wave, {"lag": [0.2], "window": [20], "top": [0.3, 0.5]},
                             {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                              "segments": ["sp1500"], "trend": False}),
    "wave_washout_or_underwater": (wave_washout_or_underwater,
                                   {"drop": [0.14], "bounce": [6], "discount": [0.17], "window": [20],
                                    "top": [0.24, 0.3]},
                                   {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                    "segments": ["sp1500"], "trend": False}),
    "sector_washout_wave_rising": (sector_washout_wave_rising,
                                   {"drop": [0.14], "bounce": [6], "window": [20], "top": [0.3],
                                    "rise": [10, 20]},
                                   {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                                    "segments": ["sp1500"], "trend": False}),
    "washout_wave_fund": (washout_wave_fund,
                          {"drop": [0.14], "bounce": [6], "window": [20], "top": [0.3],
                           "feature": ["f_ey", "f_roa"], "min_rank": [0.5]},
                          {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                           "segments": ["sp1500"], "trend": False}),
    "underwater_fund": (underwater_fund, {"discount": [0.2], "feature": ["f_ey", "f_roa"], "min_rank": [0.5]},
                        {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                         "segments": ["sp1500"], "trend": False}),
    "sector_washout_fund": (sector_washout_fund,
                            {"drop": [0.14], "bounce": [6], "feature": ["f_ey", "f_roa"], "min_rank": [0.5]},
                            {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                             "segments": ["sp1500"], "trend": False}),
    "washout_value_leaders": (washout_value_leaders,
                              {"drop": [0.14, 0.2], "bounce": [5], "within": [0.5], "feature": ["f_ey", "f_roa"],
                               "min_rank": [0.5]},
                              {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                               "segments": ["sp1500"], "trend": False}),
    "event_union": (event_union, {"parts": [2, 4], "gap": [60]},
                    {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                     "segments": ["sp1500"], "trend": False}),
    "washout_pullback": (washout_pullback, {"drop": [0.14, 0.2], "bounce": [6], "wait": [10, 20]},
                         {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                          "segments": ["sp1500"], "trend": False}),
    "smooth_event_union": (smooth_event_union, {"parts": [2, 3], "gap": [60]},
                           {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                            "segments": ["sp1500"], "trend": False}),
    "accumulation_pullback": (accumulation_pullback, {"buyers": [1, 2], "volume": [3.5], "wait": [10]},
                              {"rules": ["hold 40 days", "trailing 3 ATR, out in 60 days"],
                               "segments": ["sp1500"], "trend": False}),
}

"""Compare how price and fundamentals grew for Microsoft, Alphabet, LINK and SUI.

Every number comes from a public source fetched at run time:
- SEC XBRL company facts (data.sec.gov): annual revenue, net income, diluted EPS, 2009 onward.
- research/growth_compare/pre_xbrl_financials.csv: older annual figures transcribed from
  the "Selected Financial Data" tables of specific 10-K filings (URL in each row).
  Build it with tools/fetch_old_filings.py.
- Yahoo Finance chart API: monthly split-adjusted closes and split history.
- DefiLlama: daily fees (Chainlink protocol fees, Sui chain fees, Sui app fees) and daily token prices.
- CoinGecko: current circulating market cap.

Run:  python tools/growth_compare.py
Output: research/growth_compare/output/*.csv and summary.md

Method notes (also written into summary.md):
- Stock market cap is approximated as (price / split-adjusted diluted EPS) x net income.
- Token FDV is price x max supply (LINK 1B, SUI 10B), so it is a consistent series over time.
- "Priced in" episode: the all-time-high month that preceded the largest drawdown, and the first
  month the price closed above that high again. Fundamentals are the last fiscal year ended
  before each date.
"""

from __future__ import annotations

import csv
import datetime as dt
import json
import math
import os
import time
from pathlib import Path

import pandas as pd
import requests

try:  # use the Windows certificate store (needed where antivirus inspects HTTPS)
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "research" / "growth_compare" / "output"
CACHE = ROOT / "research" / "growth_compare" / "cache"
OLD_CSV = ROOT / "research" / "growth_compare" / "pre_xbrl_financials.csv"

SEC_UA = "crypto-research-script/1.0"  # generic name; data.sec.gov accepts it
WEB_UA = "Mozilla/5.0 (compatible; crypto-research-script/1.0)"

STOCKS = {
    "MSFT": {"name": "Microsoft", "ciks": ["0000789019"]},
    # Google Inc. filed until 2015, Alphabet after; both are merged by fiscal year end.
    "GOOGL": {"name": "Alphabet (Google)", "ciks": ["0001288776", "0001652044"]},
}
TOKENS = {
    "LINK": {"gecko": "chainlink", "max_supply": 1_000_000_000,
             "fees": "https://api.llama.fi/summary/fees/chainlink?dataType=dailyFees",
             "fees_label": "Chainlink protocol fees (DefiLlama)",
             "price_start": "2017-11-10"},
    "SUI": {"gecko": "sui", "max_supply": 10_000_000_000,
            "fees": "https://api.llama.fi/summary/fees/sui?dataType=dailyFees",
            "fees_label": "Sui chain fees, gas paid to the protocol (DefiLlama)",
            "app_fees": "https://api.llama.fi/overview/fees/sui?excludeTotalDataChartBreakdown=true",
            "price_start": "2023-05-03"},
}
REVENUE_TAGS = ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet"]


# ---------- fetching ----------

def get_json(url: str, cache_name: str, headers: dict | None = None, max_age_h: float = 12) -> dict:
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / cache_name
    if path.exists() and time.time() - path.stat().st_mtime < max_age_h * 3600:
        return json.loads(path.read_text(encoding="utf-8"))
    r = requests.get(url, headers=headers or {"User-Agent": WEB_UA}, timeout=60)
    r.raise_for_status()
    data = r.json()
    path.write_text(json.dumps(data), encoding="utf-8")
    time.sleep(0.3)
    return data


def sec_annual(cik: str) -> pd.DataFrame:
    """Annual 10-K facts: revenue, net income, diluted EPS, keyed by fiscal year end."""
    facts = get_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json",
                     f"sec_{cik}.json", {"User-Agent": SEC_UA})["facts"]["us-gaap"]

    def series(tags: list[str], unit: str) -> dict:
        out: dict[str, tuple] = {}
        for tag in tags:
            for f in facts.get(tag, {}).get("units", {}).get(unit, []):
                if f.get("form") != "10-K" or "start" not in f:
                    continue
                days = (dt.date.fromisoformat(f["end"]) - dt.date.fromisoformat(f["start"])).days
                if not 350 <= days <= 380:
                    continue
                prev = out.get(f["end"])
                # keep the most recent filing of each period (restatements win)
                if prev is None or f["filed"] > prev[1]:
                    out[f["end"]] = (f["val"], f["filed"], f["accn"])
        return out

    rev = series(REVENUE_TAGS, "USD")
    ni = series(["NetIncomeLoss"], "USD")
    eps = series(["EarningsPerShareDiluted"], "USD/shares")
    rows = []
    for end in sorted(set(rev) | set(ni) | set(eps)):
        rows.append({
            "fy_end": end,
            "revenue": rev.get(end, (None,))[0],
            "net_income": ni.get(end, (None,))[0],
            "eps_diluted": eps.get(end, (None,))[0],
            "eps_filed": (eps.get(end) or ni.get(end) or rev.get(end))[1],
            "source": f"SEC XBRL companyfacts CIK{cik}, accn {(eps.get(end) or ni.get(end) or rev.get(end))[2]}",
        })
    return pd.DataFrame(rows)


def old_annual(symbol: str) -> pd.DataFrame:
    if not OLD_CSV.exists():
        return pd.DataFrame()
    df = pd.read_csv(OLD_CSV)
    df = df[df["symbol"] == symbol].copy()
    return df.rename(columns={"filed": "eps_filed"})[
        ["fy_end", "revenue", "net_income", "eps_diluted", "eps_filed", "source"]]


def yahoo_monthly(symbol: str) -> tuple[pd.Series, list[tuple[dt.date, float]]]:
    # range=max silently returns quarterly bars; explicit periods keep monthly granularity
    d = get_json(f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
                 f"?period1=0&period2={int(time.time())}&interval=1mo&events=split",
                 f"yahoo_{symbol}_1mo.json")["chart"]["result"][0]
    if d["meta"].get("dataGranularity") != "1mo":
        raise RuntimeError(f"Yahoo returned {d['meta'].get('dataGranularity')} bars for {symbol}, expected 1mo")
    idx = [dt.datetime.fromtimestamp(t, dt.UTC).date() for t in d["timestamp"]]
    close = pd.Series(d["indicators"]["quote"][0]["close"], index=pd.to_datetime(idx)).dropna()
    close.index = close.index.to_period("M")
    close = close[~close.index.duplicated(keep="last")]
    splits = [(dt.datetime.fromtimestamp(s["date"], dt.UTC).date(), s["numerator"] / s["denominator"])
              for s in d.get("events", {}).get("splits", {}).values()]
    return close, sorted(splits)


def llama_prices(gecko: str, start: str) -> pd.Series:
    t0 = int(dt.datetime.fromisoformat(start).replace(tzinfo=dt.UTC).timestamp())
    now = int(time.time())
    pts = []
    while t0 < now:
        d = get_json(f"https://coins.llama.fi/chart/coingecko:{gecko}?start={t0}&span=500&period=1d",
                     f"price_{gecko}_{t0}.json")
        p = d.get("coins", {}).get(f"coingecko:{gecko}", {}).get("prices", [])
        pts += p
        t0 += 500 * 86400
    s = pd.Series({pd.Timestamp(dt.datetime.fromtimestamp(x["timestamp"], dt.UTC).date()): x["price"] for x in pts})
    return s.sort_index()


def llama_fees(url: str, name: str) -> pd.Series:
    d = get_json(url, name)
    s = pd.Series({pd.Timestamp(dt.datetime.fromtimestamp(t, dt.UTC).date()): v for t, v in d["totalDataChart"]})
    s = s.sort_index()
    today = pd.Timestamp(dt.datetime.now(dt.UTC).date())
    return s[s.index < today]  # drop today's partial day


# ---------- stocks ----------

def stock_table(symbol: str) -> tuple[pd.DataFrame, pd.Series]:
    frames = [sec_annual(c) for c in STOCKS[symbol]["ciks"]]
    old = old_annual(symbol)
    if not old.empty:
        frames.insert(0, old)
    fin = pd.concat(frames, ignore_index=True)
    fin = fin.dropna(subset=["eps_diluted", "net_income"]).sort_values(["fy_end", "eps_filed"])
    fin = fin.drop_duplicates("fy_end", keep="last").reset_index(drop=True)

    close, splits = yahoo_monthly(symbol)
    rows = []
    for _, r in fin.iterrows():
        end = dt.date.fromisoformat(str(r["fy_end"])[:10])
        filed = dt.date.fromisoformat(str(r["eps_filed"])[:10])
        factor = math.prod(ratio for d, ratio in splits if d > filed)
        eps_adj = r["eps_diluted"] / factor
        per = pd.Period(end, "M")
        price = close.get(per)
        if price is None or eps_adj <= 0:
            continue
        pe = price / eps_adj
        mcap = pe * r["net_income"]
        rows.append({"symbol": symbol, "fy_end": end.isoformat(), "revenue_usd": r["revenue"],
                     "net_income_usd": r["net_income"], "eps_split_adj": round(eps_adj, 4),
                     "price_at_fy_end": round(price, 4), "pe": round(pe, 1),
                     "mcap_approx_usd": mcap,
                     "ps": round(mcap / r["revenue"], 2) if r["revenue"] else None,
                     "source": r["source"]})
    return pd.DataFrame(rows), close


def episode(close: pd.Series) -> dict:
    """All-time high before the largest drawdown, the trough, and the recovery month."""
    runmax = close.cummax()
    dd = close / runmax - 1
    trough = dd.idxmin()
    peak = close[:trough].idxmax()
    after = close[trough:]
    rec = after[after >= close[peak]]
    return {"peak": peak, "peak_price": close[peak], "trough": trough,
            "drawdown": dd[trough], "recovery": rec.index[0] if len(rec) else None}


def last_fy_before(tbl: pd.DataFrame, when: pd.Period) -> pd.Series | None:
    t = tbl[pd.to_datetime(tbl["fy_end"]).dt.to_period("M") <= when]
    return t.iloc[-1] if len(t) else None


def cagr(a: float, b: float, years: float) -> float | None:
    if a is None or b is None or a <= 0 or b <= 0 or years <= 0:
        return None
    return (b / a) ** (1 / years) - 1


# ---------- tokens ----------

def token_table(sym: str) -> tuple[pd.DataFrame, dict]:
    cfg = TOKENS[sym]
    price = llama_prices(cfg["gecko"], cfg["price_start"])
    fees = llama_fees(cfg["fees"], f"fees_{sym}.json")
    app = llama_fees(cfg["app_fees"], f"appfees_{sym}.json") if "app_fees" in cfg else None
    fdv = price * cfg["max_supply"]

    def ann(series: pd.Series | None, end: pd.Timestamp, days: int) -> float | None:
        if series is None:
            return None
        w = series[(series.index > end - pd.Timedelta(days=days)) & (series.index <= end)]
        if len(w) < days * 0.9:
            return None
        return w.sum() * 365 / days

    months = pd.date_range(fdv.index.min(), fdv.index.max(), freq="ME")
    rows = []
    for m in months:
        p_idx = fdv.index[fdv.index <= m]
        if not len(p_idx):
            continue
        d = p_idx[-1]
        f90 = ann(fees, d, 90)
        f365 = ann(fees, d, 365)
        a365 = ann(app, d, 365)
        rows.append({"token": sym, "month_end": d.date().isoformat(), "price": round(price[d], 4),
                     "fdv_usd": fdv[d], "fees_90d_annualised_usd": f90, "fees_365d_usd": f365,
                     "fdv_to_fees_365d": round(fdv[d] / f365, 1) if f365 else None,
                     "app_fees_365d_usd": a365})
    tbl = pd.DataFrame(rows)

    last_day = fees.index.max()
    f_now = ann(fees, last_day, 365)
    f_prev = ann(fees, last_day - pd.Timedelta(days=365), 365)

    # Coverage breaks: a month more than 5x the average of the 3 before it usually means the data
    # provider started counting something new. Growth is then only measured inside consistent data.
    monthly = fees.resample("ME").sum()
    breaks = [monthly.index[i] for i in range(3, len(monthly))
              if monthly.iloc[i - 3:i].mean() > 0 and monthly.iloc[i] / monthly.iloc[i - 3:i].mean() > 5]
    last_break = breaks[-1] if breaks else None
    consistent_from = (last_break.to_period("M").start_time if last_break is not None else fees.index.min())
    yr_ago_start = last_day - pd.Timedelta(days=365 + 89)
    if yr_ago_start >= consistent_from:
        lfl_now = ann(fees, last_day, 90)
        lfl_prev = ann(fees, last_day - pd.Timedelta(days=365), 90)
        lfl_growth = lfl_now / lfl_prev - 1 if lfl_now and lfl_prev else None
    else:
        lfl_growth = None
    if last_break is not None and f_prev and consistent_from > last_day - pd.Timedelta(days=730):
        f_growth_reported = None  # the 365-day comparison straddles the break
    else:
        f_growth_reported = (f_now / f_prev - 1) if f_now and f_prev else None
    peak_day = price.idxmax()
    gecko = get_json(f"https://api.coingecko.com/api/v3/simple/price?ids={cfg['gecko']}"
                     f"&vs_currencies=usd&include_market_cap=true", f"gecko_{sym}.json", max_age_h=1)[cfg["gecko"]]
    stats = {
        "token": sym, "fees_label": cfg["fees_label"],
        "fee_data_from": fees.index.min().date().isoformat(), "fee_data_to": last_day.date().isoformat(),
        "price_now": price.iloc[-1], "price_date": price.index[-1].date().isoformat(),
        "fdv_now": fdv.iloc[-1], "mcap_now": gecko["usd_market_cap"],
        "peak_day": peak_day.date().isoformat(), "peak_price": price[peak_day], "peak_fdv": fdv[peak_day],
        "drawdown_from_peak": price.iloc[-1] / price[peak_day] - 1,
        "fees_365d_now": f_now, "fees_365d_year_before": f_prev,
        "fee_growth_yoy": f_growth_reported,
        "coverage_breaks": ", ".join(b.strftime("%Y-%m") for b in breaks) or "none",
        "consistent_data_from": consistent_from.date().isoformat(),
        "fee_growth_like_for_like": lfl_growth,
        "fee_growth_raw_365d": (f_now / f_prev - 1) if f_now and f_prev else None,
        "fees_365d_at_peak": ann(fees, peak_day, 365), "fees_90d_ann_at_peak": ann(fees, peak_day, 90),
        "app_fees_365d_now": ann(app, last_day, 365),
        "app_fees_365d_year_before": ann(app, last_day - pd.Timedelta(days=365), 365),
    }
    stats["fdv_to_fees"] = stats["fdv_now"] / f_now if f_now else None
    stats["mcap_to_fees"] = stats["mcap_now"] / f_now if f_now else None
    return tbl, stats


def years_to_multiple(current: float, target: float, growth: float) -> float | None:
    """Years of fee growth, at a flat price, for the multiple to fall from current to target."""
    if current is None or current <= target:
        return 0.0
    if growth is None or growth <= 0:
        return None
    return math.log(current / target) / math.log(1 + growth)


# ---------- report ----------

def fmt_usd(x: float | None) -> str:
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "not enough data"
    for div, suf in ((1e12, "T"), (1e9, "B"), (1e6, "M"), (1e3, "k")):
        if abs(x) >= div:
            return f"{x / div:,.2f}{suf}"
    return f"{x:,.2f}"


def pct(x: float | None) -> str:
    return "not enough data" if x is None else f"{x * 100:+.1f}%"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    run_date = dt.datetime.now(dt.UTC).date().isoformat()
    lines = [f"# Growth comparison: Microsoft, Alphabet, LINK, SUI", "",
             f"Generated {run_date} by `tools/growth_compare.py`. All figures are fetched from the sources "
             "listed at the top of the script; ratios and growth rates are the script's arithmetic. "
             "Price is context, not evidence.", ""]
    if not OLD_CSV.exists():
        lines += ["**Pre-2009 company data is missing** (no `pre_xbrl_financials.csv`), so stock episodes before "
                  "2009 lack fundamentals. Run `tools/fetch_old_filings.py` first.", ""]

    stock_eps = []
    for sym in STOCKS:
        tbl, close = stock_table(sym)
        tbl.to_csv(OUT_DIR / f"{sym}_annual.csv", index=False)
        ep = episode(close)
        f_peak = last_fy_before(tbl, ep["peak"])
        f_rec = last_fy_before(tbl, ep["recovery"]) if ep["recovery"] else None
        yrs = (ep["recovery"] - ep["peak"]).n / 12 if ep["recovery"] else None
        e = {"symbol": sym, "peak": str(ep["peak"]), "trough": str(ep["trough"]),
             "drawdown": ep["drawdown"], "recovery": str(ep["recovery"]), "years_to_recover": yrs,
             "pe_at_peak": (ep["peak_price"] / f_peak["eps_split_adj"]) if f_peak is not None else None,
             "ps_at_peak": (ep["peak_price"] / f_peak["eps_split_adj"] * f_peak["net_income_usd"] / f_peak["revenue_usd"])
             if f_peak is not None and f_peak["revenue_usd"] else None,
             "fy_before_peak": f_peak["fy_end"] if f_peak is not None else None,
             "fy_before_recovery": f_rec["fy_end"] if f_rec is not None else None}
        if f_peak is not None and f_rec is not None:
            span = (dt.date.fromisoformat(f_rec["fy_end"]) - dt.date.fromisoformat(f_peak["fy_end"])).days / 365.25
            e["eps_cagr"] = cagr(f_peak["eps_split_adj"], f_rec["eps_split_adj"], span)
            e["revenue_cagr"] = cagr(f_peak["revenue_usd"], f_rec["revenue_usd"], span)
            e["revenue_multiple"] = f_rec["revenue_usd"] / f_peak["revenue_usd"] if f_peak["revenue_usd"] else None
            e["pe_at_recovery"] = close[ep["recovery"]] / f_rec["eps_split_adj"]
        stock_eps.append(e)

        lines += [f"## {STOCKS[sym]['name']} ({sym})", "",
                  "| FY end | Revenue | Net income | Price | P/E | Approx. market cap | P/S |",
                  "| --- | --- | --- | --- | --- | --- | --- |"]
        for _, r in tbl.iterrows():
            lines.append(f"| {r['fy_end']} | {fmt_usd(r['revenue_usd'])} | {fmt_usd(r['net_income_usd'])} | "
                         f"{r['price_at_fy_end']:.2f} | {r['pe']:.1f}x | {fmt_usd(r['mcap_approx_usd'])} | "
                         f"{r['ps'] if r['ps'] is not None else 'n/a'}x |")
        lines += ["", f"Largest drawdown: peak {e['peak']}, trough {e['trough']} ({pct(e['drawdown'])}), "
                      f"back above the peak in {e['recovery']}"
                      + (f" ({yrs:.1f} years)." if yrs else " (not yet)."), ""]
        if e.get("pe_at_peak"):
            lines.append(f"- P/E at the peak (last FY before it, {e['fy_before_peak']}): {e['pe_at_peak']:.1f}x; "
                         f"P/S {e['ps_at_peak']:.1f}x.")
        else:
            lines.append("- Fundamentals before the peak: not enough data (pre-2009 file missing).")
        if e.get("eps_cagr") is not None:
            lines.append(f"- From FY {e['fy_before_peak']} to FY {e['fy_before_recovery']}: revenue x{e['revenue_multiple']:.2f} "
                         f"({pct(e['revenue_cagr'])} a year), EPS {pct(e['eps_cagr'])} a year. "
                         f"P/E when the price got back to the peak: {e['pe_at_recovery']:.1f}x.")
        lines.append("")

    pd.DataFrame(stock_eps).to_csv(OUT_DIR / "stock_episodes.csv", index=False)

    tok_stats = []
    for sym in TOKENS:
        tbl, s = token_table(sym)
        tbl.to_csv(OUT_DIR / f"{sym}_monthly.csv", index=False)
        tok_stats.append(s)
        lines += [f"## {sym}", "",
                  f"Fees: {s['fees_label']}, daily data {s['fee_data_from']} to {s['fee_data_to']}. "
                  f"FDV = price x max supply ({fmt_usd(TOKENS[sym]['max_supply'])} tokens).", "",
                  "| Metric | Value |", "| --- | --- |",
                  f"| Price ({s['price_date']}) | {s['price_now']:.4f} |",
                  f"| Market cap (CoinGecko, now) | {fmt_usd(s['mcap_now'])} |",
                  f"| FDV | {fmt_usd(s['fdv_now'])} |",
                  f"| Price peak | {s['peak_price']:.4f} on {s['peak_day']} (FDV {fmt_usd(s['peak_fdv'])}) |",
                  f"| Change from peak | {pct(s['drawdown_from_peak'])} |",
                  f"| Fees, last 365 days | {fmt_usd(s['fees_365d_now'])} |",
                  f"| Fees, the 365 days before that | {fmt_usd(s['fees_365d_year_before'])} |",
                  f"| Coverage breaks in the fee data (month over 5x the prior 3) | {s['coverage_breaks']} |",
                  f"| Raw 365-day growth (misleading if a break falls inside) | {pct(s['fee_growth_raw_365d'])} |",
                  f"| Like-for-like growth: last 90 days vs the same 90 days a year earlier | {pct(s['fee_growth_like_for_like'])} |",
                  f"| Fees in the 365 days to the price peak | {fmt_usd(s['fees_365d_at_peak'])} |",
                  f"| Fees, 90 days to the peak, annualised | {fmt_usd(s['fees_90d_ann_at_peak'])} |",
                  f"| Market cap / fees | {s['mcap_to_fees']:.0f}x |" if s["mcap_to_fees"] else "| Market cap / fees | n/a |",
                  f"| FDV / fees | {s['fdv_to_fees']:.0f}x |" if s["fdv_to_fees"] else "| FDV / fees | n/a |"]
        if s.get("app_fees_365d_now") is not None:
            lines.append(f"| App fees on the chain, last 365 days (not paid to the token) | {fmt_usd(s['app_fees_365d_now'])} |")
            lines.append(f"| App fees, the 365 days before that | {fmt_usd(s['app_fees_365d_year_before'])} |")
        lines.append("")
    pd.DataFrame(tok_stats).to_csv(OUT_DIR / "token_stats.csv", index=False)

    # Years for each token's market cap / fees multiple to fall to the multiples the stocks had
    # when their prices recovered, at a flat price.
    targets = [("20x", 20.0)] + [(f"{e['symbol']} P/E at recovery", e["pe_at_recovery"])
                                 for e in stock_eps if e.get("pe_at_recovery")]
    lines += ["## Years to grow into the price (flat price, script arithmetic)", "",
              "Multiple used: market cap / fees for tokens. Targets: a 20x multiple, and the P/E each stock had "
              "on the month its price got back to its old peak. Fees are not earnings, so this flatters the tokens.", "",
              "| Token | Multiple now | Target | At like-for-like fee growth | At 30% a year | At 15% a year |",
              "| --- | --- | --- | --- | --- | --- |"]
    for s in tok_stats:
        for label, tgt in targets:
            g = s["fee_growth_like_for_like"] if s["fee_growth_like_for_like"] is not None else s["fee_growth_yoy"]
            def y(gr):
                v = years_to_multiple(s["mcap_to_fees"], tgt, gr)
                return "never (fees falling)" if v is None else f"{v:.1f} years"
            lines.append(f"| {s['token']} | {s['mcap_to_fees']:.0f}x | {label} ({tgt:.1f}x) | "
                         f"{y(g)} ({pct(g)}) | {y(0.30)} | {y(0.15)} |")
    lines.append("")

    text = "\n".join(lines).replace("\u2014", "-").replace("\u2013", "-")
    (OUT_DIR / "summary.md").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()

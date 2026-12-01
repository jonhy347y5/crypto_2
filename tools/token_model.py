"""Monte Carlo valuation of a token from adoption, technology cost, capture, dilution and survival.

Each simulated path, year by year for `horizon_years`:
  1. Adoption (logistic S-curve): base volume L(t) grows from 1 (today) toward a ceiling M,
     at speed r, after an optional start delay d.
  2. Technology cost (Wright's law): price per unit of service p(t) = (cumulative volume / today's)^(-b),
     with b = -log2(1 - learning_rate).
  3. Elasticity: cheaper service pulls in extra use, V(t) = min(M, L(t) x p(t)^(-e)).
  4. Fees R(t) = today's fees x p(t) x V(t). Holder cash = holder_share x R(t), per token in supply(t).
  5. Survival (hazard rate): the network dies in year t with probability h0 x decay^(t-1); after that, value is 0.
  6. Terminal value after the horizon (Gordon growth), and an optional monetary premium modelled as an
     option: with probability q the token captures a share of the gold plus bitcoin pool.
  7. Discount everything to today. The result is a distribution of value per token.

Inputs: tools/model_inputs.json (opinion ranges, editable). Live data: DefiLlama fees and prices, CoinGecko market cap.

Run:
  python tools/token_model.py                 # every token in the inputs file, today
  python tools/token_model.py LINK            # one token
  python tools/token_model.py --backtests     # also run the dated backtests in the inputs file
Output: research/token_model/output/<TOKEN>_<date>.md and a CSV of percentiles.

This is research, not advice. A model output is not evidence that a price is right or wrong; it shows which
combination of assumptions today's price needs.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import growth_compare as gc  # noqa: E402  (reuses its fetchers and cache)

ROOT = Path(__file__).resolve().parents[1]
INPUTS = ROOT / "tools" / "model_inputs.json"
OUT = ROOT / "research" / "token_model" / "output"
Z95 = 1.6448536


# ---------- inputs ----------

def draw(spec: dict, n: int, rng: np.random.Generator) -> np.ndarray:
    kind = spec["dist"]
    if kind == "fixed":
        return np.full(n, float(spec["value"]))
    if kind == "uniform":
        return rng.uniform(spec["lo"], spec["hi"], n)
    if kind == "lognormal":
        lo, hi = math.log(spec["p5"]), math.log(spec["p95"])
        return np.exp(rng.normal((lo + hi) / 2, (hi - lo) / (2 * Z95), n))
    raise ValueError(f"unknown distribution {kind}")


def live_state(sym: str, as_of: str | None) -> dict:
    """Today's (or a past date's) fees, price and circulating supply, from real data."""
    cfg = gc.TOKENS[sym]
    fees = gc.llama_fees(cfg["fees"], f"fees_{sym}.json")
    prices = gc.llama_prices(cfg["gecko"], cfg["price_start"])
    gecko = gc.get_json(f"https://api.coingecko.com/api/v3/simple/price?ids={cfg['gecko']}"
                        f"&vs_currencies=usd&include_market_cap=true", f"gecko_{sym}.json", max_age_h=1)[cfg["gecko"]]
    circ_now = gecko["usd_market_cap"] / gecko["usd"]
    end = pd.Timestamp(as_of) if as_of else fees.index.max()
    w365 = fees[(fees.index > end - pd.Timedelta(days=365)) & (fees.index <= end)]
    w90 = fees[(fees.index > end - pd.Timedelta(days=90)) & (fees.index <= end)]
    # skip windows that straddle a coverage break (a month over 5x the 3 before it)
    monthly = fees[fees.index <= end].resample("ME").sum()
    breaks = [monthly.index[i].to_period("M").start_time for i in range(3, len(monthly))
              if monthly.iloc[i - 3:i].mean() > 0 and monthly.iloc[i] / monthly.iloc[i - 3:i].mean() > 5]
    consistent_from = breaks[-1] if breaks else fees.index.min()
    if len(w365) >= 330 and w365.index.min() >= consistent_from:
        f0, basis = w365.sum(), "fees, last 365 days"
    elif len(w90) >= 80:
        f0, basis = w90.sum() * 365 / 90, ("fees, last 90 days annualised (less than a year of consistent data; "
                                           f"coverage break {consistent_from.date()})" if breaks else
                                           "fees, last 90 days annualised (less than a year of data)")
    else:
        raise SystemExit(f"{sym}: not enough fee data before {end.date()}")
    p_idx = prices.index[prices.index <= end]
    # token/BTC ratio drift over the 3 years to the valuation date (log change a year)
    btc = gc.llama_prices("bitcoin", "2019-01-01")
    ratio = (prices / btc).dropna()
    r_end = ratio[ratio.index <= end]
    r_start = ratio[ratio.index <= end - pd.Timedelta(days=3 * 365)]
    if len(r_start):
        drift, drift_basis = math.log(r_end.iloc[-1] / r_start.iloc[-1]) / 3, "3 years"
    else:
        yrs = (r_end.index[-1] - r_end.index[0]).days / 365.25
        drift, drift_basis = math.log(r_end.iloc[-1] / r_end.iloc[0]) / yrs, f"{yrs:.1f} years (full history)"
    glob_now = gc.get_json("https://api.coingecko.com/api/v3/global", "gecko_global.json", max_age_h=1)["data"]
    tvl = gc.get_json("https://api.llama.fi/v2/historicalChainTvl", "defi_tvl.json")
    tvl_s = pd.Series({pd.Timestamp(dt.datetime.fromtimestamp(r["date"], dt.UTC).date()): r["tvl"] for r in tvl})
    return {"fees0": float(f0), "fees_basis": basis, "fees_window_end": end.date().isoformat(),
            "price": float(prices[p_idx[-1]]), "price_date": p_idx[-1].date().isoformat(),
            "circ_now": circ_now, "price_today": float(prices.iloc[-1]),
            "years_back": (fees.index.max() - end).days / 365.25,
            "is_backtest": as_of is not None,
            "years_to_2030": (pd.Timestamp("2030-12-31") - end).days / 365.25,
            "ratio_drift_hist": drift, "ratio_drift_basis": drift_basis,
            "ratio_to_btc": float(r_end.iloc[-1]),
            "total_crypto_usd": glob_now["total_market_cap"]["usd"],
            "defi_tvl_usd": float(tvl_s[tvl_s.index <= end].iloc[-1])}


def supply_path(spec: dict, state: dict, years: int) -> np.ndarray:
    t = np.arange(years + 1)
    if spec["type"] == "max":
        return np.full(years + 1, float(spec["max"]))
    if spec["type"] == "release":
        # circulating at the valuation date, rebuilt from today's figure at the same release rate
        start = state["circ_now"] - spec["per_year"] * state["years_back"]
        return np.minimum(spec["max"], start + spec["per_year"] * t)
    raise ValueError(spec["type"])


# ---------- simulation ----------

def simulate(sym: str, cfg: dict, glob: dict, state: dict) -> pd.DataFrame:
    n, T = glob["simulations"], glob["horizon_years"]
    rng = np.random.default_rng(glob["seed"])
    x = {k: draw(cfg[k], n, rng) for k in ("ceiling_multiple", "adoption_speed", "start_delay_years",
                                           "learning_rate", "elasticity", "holder_share", "hazard_start",
                                           "hazard_decay", "premium_probability", "premium_share")}
    x["discount_rate"] = draw(glob["discount_rate"], n, rng)
    x["terminal_growth"] = draw(glob["terminal_growth"], n, rng)
    pool = draw(glob["monetary_pool_usd"], n, rng)
    M = np.maximum(x["ceiling_multiple"], 1.0)
    b = -np.log2(1 - x["learning_rate"])
    supply = supply_path(cfg["supply"], state, T)

    mods = cfg.get("modules", {})
    m = {f"{mod}.{key}": draw(spec, n, rng) for mod, specs in mods.items()
         for key, spec in specs.items() if isinstance(spec, dict) and "dist" in spec}
    t2030 = state["years_to_2030"]

    def ramp(now: float, at_2030: np.ndarray, growth_after: np.ndarray, t: int) -> np.ndarray:
        """Log-linear path from today's level to the 2030 level, then steady growth."""
        if t <= t2030:
            return now * (at_2030 / now) ** (t / t2030)
        return at_2030 * (1 + growth_after) ** (t - t2030)

    tok = "tokenization" in mods
    col = "collateral" in mods
    agent = "agent_payments" in mods
    if col:
        col_on = rng.random(n) < m["collateral.probability"]
    if agent:
        removal_on = rng.random(n) < m.get("agent_payments.removal_probability", np.ones(n))
    comp = {name: np.zeros(n) for name in ("base", "offchain", "tokenization", "agent_yield", "agent_gas")}

    cumv = np.ones(n)          # cumulative volume, in units of today's yearly volume
    alive = np.ones(n, bool)
    death = rng.random((n, T))
    k = x["discount_rate"]
    for t in range(1, T + 1):
        tt = np.maximum(t - x["start_delay_years"], 0)
        L = M / (1 + (M - 1) * np.exp(-x["adoption_speed"] * tt))
        p = cumv ** (-b)
        V = np.minimum(M, L * p ** (-x["elasticity"]))
        cumv = cumv + V
        R = state["fees0"] * p * V
        hazard = x["hazard_start"] * x["hazard_decay"] ** (t - 1)
        alive &= death[:, t - 1] >= hazard
        disc = alive / (1 + k) ** t / supply[t]
        lines_t = {"base": x["holder_share"] * R}
        if tok:
            rwa = ramp(mods["tokenization"]["rwa_now_usd"], m["tokenization.rwa_2030_usd"],
                       m["tokenization.growth_after_2030"], t)
            R_tok = rwa * m["tokenization.chainlink_share"] * m["tokenization.take_bps"] / 1e4
            lines_t["tokenization"] = x["holder_share"] * R_tok
            lines_t["offchain"] = x["holder_share"] * R * m["tokenization.offchain_multiple"]
        if agent:
            a = mods["agent_payments"]
            vol = ramp(a["volume_now_usd"], m["agent_payments.volume_2030_usd"],
                       m["agent_payments.growth_after_2030"], t) * m["agent_payments.chain_share"]
            float_usd = vol / m["agent_payments.stablecoin_velocity"]
            lines_t["agent_yield"] = (float_usd * m["agent_payments.reserve_yield"] * m["agent_payments.yield_to_token"]
                                      * removal_on)
            paid_tx = vol / m["agent_payments.avg_payment_usd"] * m["agent_payments.paid_tx_per_payment"]
            lines_t["agent_gas"] = x["holder_share"] * paid_tx * a["fee_per_paid_tx_usd"]
        total_t = sum(lines_t.values())
        for name, v in lines_t.items():
            comp[name] += v * disc
        if t == T:
            last_cash = total_t / supply[t]
            last_R = R
            last_disc = disc
            if tok:
                last_rwa = rwa
            if agent:
                last_vol, last_float = vol, float_usd
    g = x["terminal_growth"]
    tv = last_cash * (1 + g) / (k - g) * last_disc * supply[T]
    value_cash = sum(comp.values()) + tv

    floor = np.zeros(n)
    if col:
        c = mods["collateral"]
        secured = (state["defi_tvl_usd"] *(1 + m["collateral.defi_growth"]) ** T * m["collateral.defi_share"]
                   + (last_rwa * m["tokenization.chainlink_share"] if tok else 0))
        locked_usd = secured * m["collateral.ratio"] * col_on * (T >= m["collateral.start_year"])
        floor = locked_usd * last_disc  # market cap must at least equal the value that has to be locked
    gets_premium = rng.random(n) < x["premium_probability"]
    premium = alive * gets_premium * x["premium_share"] * pool / supply[T] / (1 + k) ** T

    df = pd.DataFrame(x)
    for key, v in m.items():
        df[key] = v
    df["gets_premium"] = gets_premium
    df["fees_year10"] = last_R
    df["alive_year10"] = alive
    for name, v in comp.items():
        df[f"pv_{name}"] = v
    df["pv_terminal"] = tv
    df["value_cash"] = value_cash
    df["value_collateral_floor"] = floor
    df["collateral_binds"] = floor > value_cash
    df["value_premium"] = premium
    df["value"] = np.maximum(value_cash, floor) + premium
    if tok:
        df["rwa_year10"] = last_rwa
    if agent:
        df["agent_volume_year10"] = last_vol
        df["agent_float_year10"] = last_float
    if col:
        df["collateral_on"] = col_on

    lens = mods.get("market_lens") if not state.get("is_backtest") else None
    if lens:
        drift = rng.uniform(state["ratio_drift_hist"], lens["drift_hi"], n)
        cagr = draw(lens["crypto_cagr"], n, rng)
        # dilution of circulating supply: for a fixed-max token, assume (opinion) all of it circulates by year T
        s0 = state["circ_now"] if cfg["supply"]["type"] == "max" else supply[0]
        dil = s0 / supply[T]
        price_T = state["price"] * ((1 + cagr) * np.exp(drift)) ** T * dil
        df.attrs["lens_dilution"] = dil
        df["lens_crypto_cagr"] = cagr
        df["lens_share_drift"] = drift
        df["value_market_lens"] = alive * price_T / (1 + k) ** T
    return df


# ---------- report ----------

def report(sym: str, cfg: dict, glob: dict, state: dict, df: pd.DataFrame, label: str) -> str:
    price = state["price"]
    q = df["value"].quantile([0.05, 0.25, 0.5, 0.75, 0.95])
    above = (df["value"] >= price).mean()
    inputs = ["ceiling_multiple", "adoption_speed", "start_delay_years", "learning_rate", "elasticity",
              "holder_share", "hazard_start", "discount_rate", "premium_probability", "premium_share"]
    inputs += [c for c in df.columns if "." in c]
    varying = [c for c in inputs if df[c].nunique() > 1]
    sens = df[varying + ["value"]].corr(method="spearman")["value"].drop("value").sort_values(key=abs, ascending=False)
    rich = df[df["value"] >= price]
    lines = [f"# {sym} token model, {label}", "",
             f"Generated {dt.date.today().isoformat()} by `tools/token_model.py` from `tools/model_inputs.json`. "
             f"{glob['simulations']:,} simulated paths over {glob['horizon_years']} years. Research only: the input "
             "ranges are opinions, so the output shows which assumptions a price needs, not what the token is worth.", "",
             "## Starting point (real data)", "",
             f"- Fees: {gc.fmt_usd(state['fees0'])} USD a year ({state['fees_basis']}, to {state['fees_window_end']}; "
             f"{gc.TOKENS[sym]['fees_label']}).",
             f"- Price: {price:.4f} USD on {state['price_date']} (DefiLlama). Latest price: {state['price_today']:.4f} USD.",
             f"- Supply basis: {cfg['supply']['basis']}.", "",
             "## Value per token today (present value)", "",
             "| 5th pct | 25th | Median | 75th | 95th | Price | Paths at or above price |",
             "| --- | --- | --- | --- | --- | --- | --- |",
             f"| {q[0.05]:.4f} | {q[0.25]:.4f} | {q[0.5]:.4f} | {q[0.75]:.4f} | {q[0.95]:.4f} | {price:.4f} | {above:.1%} |", "",
             f"- Network still alive after {glob['horizon_years']} years: {df['alive_year10'].mean():.1%} of paths.",
             f"- Share of mean value from cash flow: {df['value_cash'].mean() / df['value'].mean():.1%}; "
             f"from the monetary premium: {df['value_premium'].mean() / df['value'].mean():.1%}.",
             f"- Median fees in year {glob['horizon_years']}: {gc.fmt_usd(df['fees_year10'].median())} USD "
             f"({df['fees_year10'].median() / state['fees0']:.1f}x the starting fees).", "",
             "## Which input matters most (rank correlation with value)", "",
             "| Input | Correlation |", "| --- | --- |"]
    lines += [f"| {k} | {v:+.2f} |" for k, v in sens.items()]
    lines += ["", "## What the price requires you to believe", "",
              f"Median input across all paths vs. across the {len(rich):,} paths that reach the price.", "",
              "| Input | All paths | Paths at or above price |", "| --- | --- | --- |"]
    for c in varying:
        lines.append(f"| {c} | {df[c].median():.4g} | {rich[c].median():.4g} |" if len(rich)
                     else f"| {c} | {df[c].median():.4g} | no path reaches the price |")
    if df["premium_probability"].max() > 0:
        lines.append(f"| paths that won the monetary premium | {df['gets_premium'].mean():.1%} | "
                     f"{rich['gets_premium'].mean():.1%} |" if len(rich) else "")
    # where the value comes from (mean present value per token of each line)
    parts = [c for c in df.columns if c.startswith("pv_") and df[c].abs().sum() > 0]
    lines += ["", "## Where the fundamental value comes from (mean present value per token)", "",
              "| Line | Mean PV | Median PV |", "| --- | --- | --- |"]
    labels = {"pv_base": "Existing fees, S-curve (holder share)", "pv_offchain": "Offchain enterprise revenue",
              "pv_tokenization": "Tokenized assets serviced (bps)", "pv_agent_yield": "Yield on agent stablecoin float",
              "pv_agent_gas": "Gas from paid agent transactions", "pv_terminal": "Terminal value after year 10"}
    for c in parts:
        lines.append(f"| {labels.get(c, c)} | {df[c].mean():.4f} | {df[c].median():.4f} |")
    if "value_collateral_floor" in df and df["value_collateral_floor"].max() > 0:
        on = df["collateral_on"]
        lines += [f"| Collateral floor (paths where a LINK-collateral rule exists: {on.mean():.1%}) | "
                  f"{df.loc[on, 'value_collateral_floor'].mean():.4f} | {df.loc[on, 'value_collateral_floor'].median():.4f} |",
                  "", f"The collateral floor is higher than the cash value in {df['collateral_binds'].mean():.1%} of paths."]
    if "rwa_year10" in df:
        lines.append(f"- Median tokenized assets in year {glob['horizon_years']}: {gc.fmt_usd(df['rwa_year10'].median())} USD.")
    if "agent_volume_year10" in df:
        lines.append(f"- Median agent payment volume on the chain in year {glob['horizon_years']}: "
                     f"{gc.fmt_usd(df['agent_volume_year10'].median())} USD a year; median stablecoin float it needs: "
                     f"{gc.fmt_usd(df['agent_float_year10'].median())} USD.")
    if "value_market_lens" in df:
        ql = df["value_market_lens"].quantile([0.05, 0.25, 0.5, 0.75, 0.95])
        lines += ["", "## Market lens: the token as a share of the crypto market", "",
                  f"No cash flows: price in {glob['horizon_years']} years = today's price x (1 + crypto market growth)^T "
                  f"x e^(drift of the token/BTC ratio x T) x today's supply / supply then, discounted at the same rate and "
                  f"survival as above. Total crypto market cap today: {gc.fmt_usd(state['total_crypto_usd'])} USD (CoinGecko). "
                  f"Token/BTC ratio drift over {state['ratio_drift_basis']}: {state['ratio_drift_hist']:+.1%} a year (log, "
                  "DefiLlama prices); drift is drawn between that and the input's upper bound.", "",
                  "| 5th pct | 25th | Median | 75th | 95th | Price | Paths at or above price |",
                  "| --- | --- | --- | --- | --- | --- | --- |",
                  f"| {ql[0.05]:.4f} | {ql[0.25]:.4f} | {ql[0.5]:.4f} | {ql[0.75]:.4f} | {ql[0.95]:.4f} | {price:.4f} | "
                  f"{(df['value_market_lens'] >= price).mean():.1%} |", "",
                  f"Under this lens the price holds only when crypto growth plus share drift beats the discount rate plus "
                  f"dilution. Median paths: crypto growth {df['lens_crypto_cagr'].median():.1%} a year, drift "
                  f"{df['lens_share_drift'].median():+.1%} a year, discount rate {df['discount_rate'].median():.1%}.",
                  "",
                  f"Breakeven: if the token keeps its share of the market (drift 0), circulating supply grows "
                  f"{1 / df.attrs['lens_dilution']:.2f}x over {glob['horizon_years']} years, and the discount rate is "
                  f"{df['discount_rate'].median():.0%}, total crypto market cap has to grow "
                  f"{((1 + df['discount_rate'].median()) * (1 / df.attrs['lens_dilution']) ** (1 / glob['horizon_years']) - 1):.1%} "
                  f"a year, from {gc.fmt_usd(state['total_crypto_usd'])} to about "
                  f"{gc.fmt_usd(state['total_crypto_usd'] * ((1 + df['discount_rate'].median()) * (1 / df.attrs['lens_dilution']) ** (1 / glob['horizon_years'])) ** glob['horizon_years'])} USD, "
                  "just for today's price to be fair. Survival risk is on top of that."]
    lines += ["", "## Inputs used", "", "| Input | Distribution | Basis |", "| --- | --- | --- |"]
    for key in inputs:
        if "." in key:
            mod, sub = key.split(".", 1)
            spec = cfg["modules"][mod][sub]
        else:
            spec = cfg.get(key) or glob.get(key)
        d = {k: v for k, v in spec.items() if k not in ("basis",)}
        lines.append(f"| {key} | {json.dumps(d)} | {spec.get('basis', '')} |")
    lines.append("")
    return "\n".join(lines).replace("\u2014", "-").replace("\u2013", "-")


def run(sym: str, as_of: str | None, note: str = "") -> dict:
    allin = json.loads(INPUTS.read_text(encoding="utf-8"))
    cfg, glob = allin["tokens"][sym], allin["global"]
    state = live_state(sym, as_of)
    df = simulate(sym, cfg, glob, state)
    label = f"as of {state['fees_window_end']}" + (f" (backtest: {note})" if as_of else "")
    text = report(sym, cfg, glob, state, df, label)
    if as_of:
        text += (f"\n## Backtest check\n\nPrice then: {state['price']:.4f} USD. Price now: {state['price_today']:.4f} USD "
                 f"({state['price_today'] / state['price'] - 1:+.1%}). Model median then: {df['value'].median():.4f} USD. "
                 "Caveat: the input ranges were written in 2026, with hindsight; a fair backtest would freeze them "
                 "before the date.\n")
    OUT.mkdir(parents=True, exist_ok=True)
    tag = state["fees_window_end"]
    (OUT / f"{sym}_{tag}.md").write_text(text, encoding="utf-8")
    df["value"].quantile([i / 100 for i in range(1, 100)]).to_csv(OUT / f"{sym}_{tag}_percentiles.csv", header=["value"])
    print(text)
    return {"token": sym, "as_of": tag, "price": state["price"], "median": df["value"].median(),
            "p_above": (df["value"] >= state["price"]).mean()}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("tokens", nargs="*")
    ap.add_argument("--backtests", action="store_true")
    a = ap.parse_args()
    allin = json.loads(INPUTS.read_text(encoding="utf-8"))
    for sym in a.tokens or list(allin["tokens"]):
        run(sym, None)
    if a.backtests:
        for b in allin["backtests"]:
            if not a.tokens or b["token"] in a.tokens:
                run(b["token"], b["as_of"], b.get("note", ""))


if __name__ == "__main__":
    main()

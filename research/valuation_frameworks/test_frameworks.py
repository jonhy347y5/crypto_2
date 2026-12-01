"""Test valuation frameworks against LINK and SUI history (monthly)."""
import json, glob, math, csv, sys
from datetime import datetime, timezone
import numpy as np

ROOT = "C:/Users/konst/Desktop/crypto-research/research/growth_compare"
HERE = sys.argv[1] if len(sys.argv) > 1 else ROOT.replace("growth_compare", "valuation_frameworks/data")

def month(ts):
    d = datetime.fromtimestamp(ts, tz=timezone.utc)
    return f"{d.year}-{d.month:02d}"

def last_per_month(pairs):
    out = {}
    for ts, v in sorted(pairs):
        out[month(ts)] = v
    return out

# BTC
btc = []
for f in glob.glob(ROOT + "/cache/price_bitcoin_*.json"):
    d = json.load(open(f))["coins"]["coingecko:bitcoin"]["prices"]
    btc += [(p["timestamp"], p["price"]) for p in d]
btc = last_per_month(btc)

# DeFi TVL (all chains) as proxy for oracle demand
tvl = last_per_month([(x["date"], x["tvl"]) for x in json.load(open(ROOT + "/cache/defi_tvl.json"))])

sui_tvl = last_per_month([(x["date"], x["tvl"]) for x in json.load(open(HERE + "/sui_tvl.json"))])
dex = json.load(open(HERE + "/sui_dex.json"))["totalDataChart"]
sui_dex = {}
for ts, v in dex:
    sui_dex[month(ts)] = sui_dex.get(month(ts), 0) + v
st = json.load(open(HERE + "/sui_stables.json"))
sui_st = last_per_month([(int(x["date"]), x["totalCirculatingUSD"].get("peggedUSD", 0)) for x in st])

def load(tok):
    rows = list(csv.DictReader(open(f"{ROOT}/output/{tok}_monthly.csv")))
    return {r["month_end"][:7]: r for r in rows}

def f(x):
    try:
        return float(x)
    except Exception:
        return None

def lr(a, b):
    return math.log(b / a)

def corr(x, y):
    return float(np.corrcoef(x, y)[0, 1])

out = []
def p(*a):
    s = " ".join(str(x) for x in a)
    print(s); out.append(s)

for tok, usage, uname in [("LINK", tvl, "DeFi TVL (all chains)"), ("SUI", sui_tvl, "Sui TVL")]:
    d = load(tok)
    months = sorted(m for m in d if m in btc and f(d[m]["price"]))
    months = months[:-1]  # drop partial current month
    p(f"\n## {tok}: {months[0]} to {months[-1]}, {len(months)} months")
    pr = [f(d[m]["price"]) for m in months]
    b = [btc[m] for m in months]
    rt = [lr(pr[i-1], pr[i]) for i in range(1, len(pr))]
    rb = [lr(b[i-1], b[i]) for i in range(1, len(b))]
    beta = np.polyfit(rb, rt, 1)[0]
    p(f"Liquidity lens: monthly return corr with BTC {corr(rb, rt):.2f}, R2 {corr(rb, rt)**2:.2f}, beta {beta:.2f}")
    # usage lens
    um = [m for m in months if usage.get(m)]
    up = [f(d[m]["fdv_usd"]) for m in um]
    uu = [usage[m] for m in um]
    ru = [lr(uu[i-1], uu[i]) for i in range(1, len(uu)) if uu[i-1] > 0]
    rp = [lr(up[i-1], up[i]) for i in range(1, len(uu)) if uu[i-1] > 0]
    p(f"Usage lens ({uname}): monthly change corr {corr(ru, rp):.2f}, R2 {corr(ru, rp)**2:.2f}; log level corr {corr(np.log(uu), np.log(up)):.2f} over {len(um)} months")
    ratio = [up[i] / uu[i] for i in range(len(um))]
    p(f"  FDV / {uname}: first {ratio[0]:.2f} ({um[0]}), min {min(ratio):.2f}, max {max(ratio):.2f}, last {ratio[-1]:.2f} ({um[-1]})")
    # partial: does usage add anything beyond BTC?  regress token return on btc and usage
    common = [i for i in range(1, len(um)) if um[i] in btc and um[i-1] in btc and uu[i-1] > 0]
    X = np.array([[1, lr(btc[um[i-1]], btc[um[i]]), lr(uu[i-1], uu[i])] for i in common])
    y = np.array([lr(up[i-1], up[i]) for i in common])
    coef, res, *_ = np.linalg.lstsq(X, y, rcond=None)
    yhat = X @ coef
    r2 = 1 - ((y - yhat) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    Xb = X[:, :2]; cb = np.linalg.lstsq(Xb, y, rcond=None)[0]
    r2b = 1 - ((y - Xb @ cb) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    p(f"  BTC alone R2 {r2b:.2f}; BTC + usage R2 {r2:.2f} (usage adds {r2 - r2b:+.2f})")
    # cash-flow lens
    fm = [m for m in months if f(d[m]["fees_365d_usd"])]
    if fm:
        pf = [(m, f(d[m]["fdv_usd"]) / f(d[m]["fees_365d_usd"])) for m in fm]
        p(f"Cash-flow lens: FDV / trailing-365d fees, {fm[0]} {pf[0][1]:.0f}x ... min {min(x[1] for x in pf):.0f}x, max {max(x[1] for x in pf):.0f}x, last {pf[-1][1]:.0f}x ({fm[-1]})")
        # forward 6m return vs BTC by P/F half
        rows = []
        for i, m in enumerate(fm):
            j = months.index(m)
            if j + 6 < len(months):
                m6 = months[j + 6]
                rel = lr(pr[j], pr[j + 6]) - lr(b[j], b[j + 6])
                rows.append((pf[i][1], rel, m))
        if len(rows) >= 6:
            rows.sort()
            h = len(rows) // 2
            lo = np.mean([r[1] for r in rows[:h]]); hi = np.mean([r[1] for r in rows[h:]])
            p(f"  6m log return vs BTC: cheaper half {lo:+.2f}, dearer half {hi:+.2f} (n={len(rows)} overlapping months, not independent)")
        # implied value at Solana-like 220x and Visa 14x
        last = fm[-1]; fee = f(d[last]["fees_365d_usd"])
        p(f"  Implied value at 14x fees {fee*14/1e6:.0f}M, at 100x {fee*100/1e9:.2f}B, vs FDV {f(d[last]['fdv_usd'])/1e9:.2f}B")

# SUI extra usage measures
d = load("SUI")
months = sorted(m for m in d if f(d[m]["price"]))[:-1]
for nm, ser in [("DEX volume", sui_dex), ("stablecoin supply", sui_st)]:
    um = [m for m in months if ser.get(m)]
    up = [f(d[m]["fdv_usd"]) for m in um]; uu = [ser[m] for m in um]
    ru = [lr(uu[i-1], uu[i]) for i in range(1, len(uu))]; rp = [lr(up[i-1], up[i]) for i in range(1, len(uu))]
    p(f"SUI usage lens ({nm}): monthly change corr {corr(ru, rp):.2f}; level corr {corr(np.log(uu), np.log(up)):.2f}; {um[0]} {uu[0]/1e6:.0f}M -> {um[-1]} {uu[-1]/1e6:.0f}M; FDV {up[0]/1e9:.1f}B -> {up[-1]/1e9:.1f}B")
for m in ["2023-05", "2024-01", "2025-01", "2025-06", "2026-01", "2026-10"]:
    if m in d:
        p(f"  SUI {m}: FDV {f(d[m]['fdv_usd'])/1e9:.1f}B, TVL {sui_tvl.get(m,0)/1e9:.2f}B, stables {sui_st.get(m,0)/1e9:.2f}B, DEX vol {sui_dex.get(m,0)/1e9:.1f}B")

# LINK snapshots vs DeFi TVL
d = load("LINK")
for m in ["2019-06", "2020-08", "2021-05", "2022-06", "2023-06", "2024-03", "2025-01", "2026-10"]:
    if m in d:
        p(f"  LINK {m}: price {f(d[m]['price']):.2f}, FDV {f(d[m]['fdv_usd'])/1e9:.1f}B, DeFi TVL {tvl.get(m,0)/1e9:.0f}B, FDV/TVL {f(d[m]['fdv_usd'])/tvl[m]:.3f}, BTC {btc.get(m,0):,.0f}")
open(HERE + "/../results.txt", "w").write("\n".join(out))

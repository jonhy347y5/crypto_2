# Research findings — what the evidence says (updated 2026-10-15)

The short version of every test run so far. Details and code are linked per section.
Everything is point-in-time (no future data) and compared with **BTC buy-and-hold** unless stated.
Research for my own decisions — not investment advice.

---

## 1. The big picture

1. **Over 2021–2026, buying altcoins mostly lost to BTC.** No chart setup, ranking or rule tested so far changed that on its own.
2. **Trend matters more than entry patterns.** Strength persists, dips don't revert (majors), and a BTC trend filter is the rule that cut drawdowns most.
3. **Coin picking can't fix drawdowns.** Almost all alts fall together; only the share held in stables and a market-exit rule reduce the size of the falls.
4. **One year of data can point the wrong way.** Several conclusions flipped when the test window went from 1 year to 4–6 years. Never change the rules on one year.
5. **Choosing the portfolio with the best past results failed out-of-sample** (section 6).

---

## 2. Short-term setups — do they work? (Backtest 6)

`backend/backtests/backtest6_setups.py` → `backend/output/backtest6_setups.md`
623 DeFi tokens **including dead ones**, Jan 2021 → Sep 2026, 13,525 setups, 0.4% trading cost.
"Edge" = setup return minus the median return of all tokens on the same day.

| Setup | Typical 30-day result | Beat BTC | Avg. edge vs random token (30d) | Later period (after mid-2024) | Verdict |
|---|---|---|---|---|---|
| Resistance breakout | −7% | 36% | **+4.8%** | +4.0% | helps pick alts |
| Higher low above 50D | −11% | 34% | **+4.4%** | +2.9% | helps pick alts |
| Weekly bull flag | −14% | 29% | **+3.7%** | +3.6% | helps pick alts |
| Support bounce | −11% | 28% | **+3.4%** | +3.8% | helps pick alts |
| Pullback to MA in uptrend | −17% | 26% | **+2.8%** | +1.7% | helps pick alts |
| 200D reclaim + retest | −16% | 30% | +4.0% (not significant) | +3.6% | only when BTC > 200D |
| RS vs BTC leads price | −6% | 32% | +0.5% | +1.1% | no edge |

- **As a reason to buy: no.** The typical setup trade lost money and lost to BTC.
- **As a way to choose which alt: a little.** +3–5% average edge per 30 days, statistically significant, holds in later data.
- **The edge lives in a few big winners** (median edge ≈ 0). It roughly doubles at 90 days → it only pays if winners are allowed to run; tight take-profit ladders cut exactly those trades.
- **Better when BTC is above its 200-day.**
- Untested: range breakout on volume (no volume in this data). 2022 is thin in the data.
- Status in `signal_registry.py`: **PROMISING (relative only)** — setups add points in the scanner, they never trigger trades.

## 3. Earlier signal tests (Backtests 1, 2, 5)

| Idea | Result | Status |
|---|---|---|
| Momentum "BUY" label on majors (2023–2026) | 30d median −5.1%, −5.9% vs BTC, lost in every regime | Rejected |
| Composite screener ranking | top-ranked ≈ bottom-ranked | Rejected |
| Buy the dip (RSI < 40 in uptrend) | −2.1% 30d; strength persists instead | Rejected |
| Strength persists on majors (RSI ≥ 70) | +5.9% 30d median, 60% hit (in-sample) | Promising |
| 200D reclaim → retest (~500 tokens, 2021–2026) | −11.8% 30d median; only works in alt rallies | Rejected (regime trade) |
| Holder revenue + buybacks × uptrend (Backtest 4) | partial run: ranks above trend-only and revenue-only, still behind BTC | **Untested — full run pending** (`run_backtest4.bat`) |
| Revenue inflection before price (`scanner/inflection.py`, added 2026-10-14) | live ranking only; forward log in `output/inflection_log.jsonl` | **Untested** — point-in-time backtest possible from DefiLlama daily series |

## 4. Your rules, simulated (`backend/rules_sim.py`)

Same coins and weights, 4 years of real prices (Oct 2022 → Oct 2026):

| Strategy | Per year | Worst fall | Sharpe |
|---|---|---|---|
| Buy & hold | +34% | −63% | 0.50 |
| Written rules (ladders, stops, 15% defensive, 25% hard stop + re-entry) | +28% | −53% | 0.58 |
| Rules + BTC 50-day trend filter | +26% | −45% | 0.60 |
| Trend filter only | **+36%** | −51% | **0.68** |
| BTC alone | **+45%** | −53% | — |

- The **25% hard stop with re-entry whipsaws** (sells near lows, buys back, gets stopped again) and costs ~6%/yr.
- The **trend filter** is the most useful single rule; still not enough to keep falls under 25%.
- With ~86% in high-volatility alts, a 25% fall within a year happens in ~80–95% of simulated years whatever the rules. **The +30% target and the 25% drawdown limit conflict** — a mandate decision is open.

## 5. Risk model & candidate lab (`backend/risk_model.py`)

- **Capture ratio** = (move on BTC up-days ÷ BTC's) ÷ (move on BTC down-days ÷ BTC's). Above 1 = keeps more pumps than dumps. Current portfolio ≈ 1.04.
- Highest capture ratios last year: ORCA 1.72, RAY 1.60 (very volatile), HYPE 1.43, PUMP 1.27, UNI 1.24, AERO 1.20. Alpha candidates all ≈ 1.0–1.1.
- **No single swap moves the chance of a 25% fall meaningfully** — the stables share and an exit rule do.
- Only ~20–30% in these coins (rest stables) keeps the chance of a 25% fall in a year near 1 in 4 (no-edge simulation).

## 6. Which 4 coins give the best median year? (`backend/backtests/combo_search.py`)

All 3,060 four-coin combinations from holdings + BTC/ETH + scanner candidates, equal weight, 1,500 simulated years each:

- **Replaying last year:** best median came from **PUMP + HYPE + UNI + ORCA (+71%)**; HYPE is in all top 50, UNI in 41. Still a ~99% chance of a 25% fall and −41% in the worst 5% of years.
- **No edge (risk only):** the best combinations are BTC/ETH-heavy (e.g. LINK + BTC + ETH + XLM, −7%): less volatility drag, still ~95% chance of a 25% fall.
- **Walk-forward check:** the 20 best combinations of Oct 2025 → Apr 2026 returned **+59%** in Apr → Oct 2026, while the average combination returned **+107%**; the single best first-half pick landed at the **6th percentile**.
- **Lesson:** "the portfolio with the biggest past median" is mostly last year's winners and did *worse* than random next period. Choose on fundamentals + trend + risk, then size and exit with rules — don't optimise on past returns.

## 7. Data quality lessons

- Free price feeds contain **bad prints** (e.g. LDO 0.53 → 0.29 → 0.53 in one day, four times) → repaired by `scanner/clean.py`.
- CoinGecko and TradingView **date daily closes one day apart** — mixing them without shifting fakes near-zero correlations.
- DefiLlama revenue adapters lag or change (e.g. holder revenue reported for the year but $0 lately) → flagged, not scored.
- Revenue from a protocol's first month must not be annualised (×12) — it creates fake "cheap" valuations.

## 8. Open questions (next tests)

1. Backtest 4 full run — does holder revenue add returns beyond trend?
2. Exits: the current ladder vs letting winners run with a trailing stop, on the 13,525 setups.
3. Mandate: which to give up — the 25% drawdown limit, the +30% target, or exposure (stables share)?
4. Inflection backtest — do coins flagged NOT PRICED IN beat a random revenue token and BTC over 90–180d?
5. Longer history for every coin (TradingView long series failed for TAO).

## 9. Upside research — can rules make +100%/yr? (2026-10-15, full Binance history 2017-2026)

`backtests/fetch_binance_history.py` → 731 coins incl. delisted, real daily volume · `backtests/upside_lab.py` (~730 variants)
· `backtests/upside_followup.py` (majors rotation + walk-forward) · `backtests/history_study.py` · summary in `CRYPTO_HISTORY_STUDY.md`.
Point-in-time liquid universe, next-day fills, 0.1-0.5% costs, tuned 2018-22, judged 2023 → today.

| Finding | Number |
|---|---|
| Short-term alt momentum (540 variants) out of sample | median **−63%/yr** — buys pumps right before they unwind |
| Best alt family (momentum, coins > 6-12 months, skip last 2 weeks) | median −18%/yr |
| Majors rotation (top 3-10, 288 variants) | median +9%/yr; IS→OOS rank correlation **−0.16** (in-sample winner = luck) |
| Best in-sample rule (top-3 rotation, +126%/yr 2018-22) | **−14%/yr** out of sample |
| Walk-forward: each year use the best of ~1,000 strategies over the last 2 years | $1 (2020) → **$2.58** vs BTC hold **$11.30** |
| BTC hold out of sample (2023 → today) | **+52%/yr**, max fall −53% |
| Years when most top-50 alts beat BTC | **1 of 9** (2021: 69%); 2025: 8%, median alt −73% |
| Big runs (+150% in ≤ 60d) one year after the peak | 44% are ≥ 80% below it; 62% for runs ≤ 21 days; 59% for coins < 6 months old |

**Verdict:** no price-only rule reached +100%/yr out of sample. Rules help with *exits* (runs fade), not with *finding
winners*. Upside came from BTC's bull years and a few single coins a year — selection has to come from fundamentals
and catalysts (cash-flow coins were the only alt rule to beat BTC out of sample, section 6/selection lab).
Status: short-term momentum, breakouts, reversal, BTC-base switch → **Rejected** as entry rules.

---

## 10. Revenue to holders as a stock-picking factor (Backtest 4 v2, 2026-10-28)

`lab/backend/backtests/backtest4v2_revenue.py` → `research/studies/BACKTEST4V2_REVENUE.md`.
868 DefiLlama fee-reporting tokens, dead ones included, 2021-07 → 2026-10, 1% costs, 180-day holds. **Not
established.** Tokens with ≥ $1M/yr growing holders revenue (HR_GROW) beat the median token out of sample
(median edge +6.6%), and the pass bar as written says "supported". But two flaws in that bar showed up on
synthetic data before the results: the mean edge vs the median is positive for any skewed group, and
month-clustered intervals reject true nulls 6 times in 10. Corrected, the edge is +4.6% with an interval that
includes zero (−2.2% to +12.0%), and it turns negative (−1.3%) without its 5 biggest coins. Revenue reaching
*holders* added only 1 point over revenue that doesn't reach them. The real split was revenue vs no revenue
(no-revenue tokens −1.8%). Every group lost heavily to BTC: the HR_GROW basket fell 34%/yr out of sample while BTC
gained 14%/yr. **For the CEO:** the 40% revenue/buyback weight in the conviction score is not backed in its current
form. Lead for a new pre-registered test: holders revenue ≥ $1M/yr *without* the growth filter (+11% fair edge,
robust here, but not the primary group). Point-in-time market cap is needed to test revenue vs price.

---

## 11. Why did coins move the way they did? (BT9, 2026-10-28)

`lab/backend/backtests/bt9_drivers.py` → `research/studies/BT9_DRIVERS.md`. 1,249 coins (Binance + DefiLlama,
memecoins excluded), 2019-2026, 180-day moves vs the median coin, 1% costs. **Only low volatility passed every
check.** The calmest fifth beat the wildest by a median 17 points per 180 days out of sample, in every era and
regime. Fees, TVL, revenue, protocol age and stable TVL all picked better coins from 2022 on (+10 to +19 points),
but did nothing or the opposite in the 2021 bull (more fees = worse). They fail the joint test, so usage works by
regime, not always. Funding pedigree, number of rounds and dated launch events predicted nothing (VC-backed coins
did worse in 2021). Hacks hurt. Everything measurable explains only about 20% of the moves (usage 10-14%, technicals
8-13%, sector 5-8%). What moved *with* prices was fee growth, TVL growth (partly mechanical), funding rounds, and
hacks (down). Only 2-6% of coins beat BTC in 2019-20, 2023-24 and 2025-26 (78% in 2021). **For the CEO:**
volatility is the strongest evidence-backed factor and the conviction score doesn't use it; team/backers (10% in
VENTURE) have no support; usage and revenue weights are supported for 2022-26 only.

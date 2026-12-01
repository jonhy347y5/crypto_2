# Backtest 4 v2 — does real revenue to holders pick better tokens?

Run 2026-10-28 · spec: `research/studies/BACKTEST_SPECS.md` (BT4 v2) · code: `lab/backend/backtests/backtest4v2_revenue.py`
· raw output: `lab/backend/output/backtest4v2_report.md` / `.json`, Step 0: `backtest4v2_step0.md` / `.json`
· tests: `lab/backend/backtests/test_bt4v2.py` (7 pass).
Sources: fees, revenue and holders revenue from DefiLlama [Tier 1]; daily prices from the DefiLlama coins API,
which relays CoinGecko prices [Tier 2]. Research for the CEO's own decisions, not investment advice.

## Verdict in plain English

**The pass bar as written says "supported". A corrected bar says "not supported". The honest reading is: not
established.** Two flaws in the pre-registered statistics turned up in the synthetic tests, *before* the real
results were computed, so both verdicts are reported.

1. **As written (spec bar): all 4 checks pass.** Out of sample at 180 days, HR_GROW had 464 token-months
   (146 separate entries, 82 tokens), median EDGE +6.6%, clipped mean EDGE +14.9% (CI +10.4% to +21.8%), beat
   REV_NOT_HOLDERS by 1.0 point, and kept +8.9% mean EDGE without its 5 biggest contributors.
2. **Corrected bar: fails.** Measured fairly, the mean edge is +4.6%. Its 95% range is +0.2% to +11.2% when
   resampling months, and **−2.2% to +12.0% when resampling tokens**, so it is not distinguishable from zero.
   **Without the 5 biggest contributors it is −1.3%.** The edge depends on a handful of coins: Tornado Cash
   (late-2024 rally after the sanctions were lifted), Tron, Geodnet, NEAR (2026 rally) and Convex.
3. **Revenue *reaching holders* adds almost nothing beyond revenue.** HR_GROW's median edge (+6.6%) is barely
   above REV_NOT_HOLDERS (+5.6%: revenue ≥ $1M/yr, almost none to holders). The clearer split is
   **revenue vs no revenue**: NO_REV tokens lag the median token (−1.8%, CI below 0).
4. **Growth adds nothing either.** Tokens with ≥ $1M/yr holders revenue *without* the growth filter (HR) did
   better than HR_GROW: +10.8% median edge, +11.4% fair mean edge, CI above 0 both ways. This group was **not
   the pre-registered primary**, so treat it as a lead for a new test, not as a result.
5. **Everything lost to BTC.** HR_GROW's median 180-day return was −43%, or −33% vs BTC. It beat BTC only 18% of
   the time. The HR_GROW basket fell 34%/yr out of sample while BTC gained 14%/yr. As the spec warned: at best the
   factor picks better alts, while alts as a group lose to BTC.
6. **The edge is recent.** HR_GROW's median edge was +1% to +2% a year in 2021–2024 (in-sample median +1.5%) and
   only clearly positive in 2025 (+6.1%) and 2026 (+20%, n = 56).

**What it changes:** the 40% weight on revenue and buybacks in `policy/conviction_score.md` is **not backed by
this data in its current form** ("growing holders revenue"). There is weak evidence for a narrower claim: tokens
with real revenue beat tokens with none, and that edge is small next to BTC. **Listed for the CEO.** Agents do not
change score weights.

## Why there are two verdicts (deviations, written down as the spec requires)

| # | Deviation | Why | Found |
|---|---|---|---|
| D1 | Costs 1% round trip for every token | No point-in-time market cap for the spec's $500M split. Conservative, and the same for every token, so it cancels out of EDGE | design |
| D2 | YIELD_TERCILE skipped | No point-in-time market cap: the CoinGecko demo key refuses history beyond 365 days (HTTP 401, checked 2026-10-28) | Step 0 |
| D3 | Mean EDGE also measured vs the universe **mean** (checks 2b, 4b) | EDGE vs the universe **median** has a positive mean for any right-skewed group. With **no planted effect**, the synthetic test gave HR_GROW +18% with a CI above 0, and the ALL group itself scores +11% (OOS, 180d) | synthetic test, before results |
| D4 | CI also clustered by **token** | The spec's month-clustered CI rejected a true null in **6 of 10** synthetic runs: one token's overlapping 180d windows are correlated across months. The token-clustered CI rejected 0 of 10. The corrected bar needs both CIs above 0 | synthetic test, before results |

## Universe (Step 0)

| Step | Count | Dropped | Reason |
|---|---|---|---|
| DefiLlama fee-reporting entries | 2,779 | | 2,541 protocols, 238 chains |
| Distinct protocols (parent or standalone) | 2,266 | | children folded into 556 parents |
| With a price id | 1,114 | 1,152 | no token / no price id |
| Distinct tokens | 1,097 | 17 | parent/child duplicate |
| With price data | 975 | 122 | no price data |
| Eligible at least once | 868 | 5 + 102 | pegged price + too little history (< 180d) |

v1 lost about half its universe because DefiLlama's daily prices miss about 1 day in 8 and v1's 200-day average
needed 90% of days. v2 fills gaps of up to 5 days with the previous price. v1 also counted the first months of
revenue tracking as "growth"; that removed 123 out-of-sample HR_GROW token-months. Out-of-sample HR_GROW at 180d
went from 82 entries / 53 tokens (v1 rules) to 146 / 82.

## Main table — out of sample (from 2024-07), 180 days, net of costs, %

| Group | n | entries | tokens | median return | median vs BTC | beat BTC | median EDGE | mean EDGE (spec) | mean EDGE vs mean (D3) | CI by month | CI by token (D4) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HR (≥ $1M holders rev) | 1,222 | 127 | 110 | −32.2 | −26.9 | 25.8 | **+10.8** | +22.2 | **+11.4** | [6.3, 18.0] | [5.5, 17.3] |
| **HR_GROW (primary)** | 464 | 146 | 82 | −42.9 | −33.2 | 18.1 | **+6.6** | +14.9 | **+4.6** | [0.2, 11.2] | [−2.2, 12.0] |
| REV_NOT_HOLDERS | 1,358 | 175 | 144 | −36.7 | −34.9 | 18.8 | +5.6 | +16.2 | +5.4 | [3.5, 7.5] | [0.5, 10.7] |
| NO_REV | 3,203 | 441 | 341 | −46.0 | −38.0 | 16.6 | −1.8 | +6.7 | −3.7 | [−6.0, −1.6] | [−8.0, 0.6] |
| JOINT (HR_GROW + uptrend) | 78 | 57 | 38 | −49.6 | −34.5 | 16.7 | +7.0 | +11.9 | +0.7 | [−3.7, 4.9] | [−11.9, 14.2] |
| ALL | 13,266 | 927 | 798 | −42.8 | −39.7 | 16.9 | 0.0 | **+11.1** | 0.0 | — | [−2.3, 2.4] |

The ALL row shows flaw D3 directly: the median-based mean EDGE is +11.1% for the universe itself.

At 90 and 365 days HR_GROW looks the same: median EDGE +4.7% / +10.5%, fair mean +1.8% / +4.0%, and no CI
above 0 when clustering by token. In-sample (2021-07 to 2024-06), HR_GROW's median EDGE at 180d was +1.5%.

## Sensitivity (OOS, 180d, HR_GROW)

| Test | n | median EDGE | mean vs mean | CI by token |
|---|---|---|---|---|
| holders rev ≥ $0.25M | 680 | +5.9 | +3.1 | [−2.9, 8.9] |
| holders rev ≥ $1M (base) | 464 | +6.6 | +4.6 | [−2.2, 12.0] |
| holders rev ≥ $5M | 245 | +8.2 | +7.4 | [−1.3, 16.7] |
| dead coins = −100% | 464 | +8.3 | +6.5 | [−0.4, 13.9] |
| BTC above its 200-day | 314 | +6.0 | +1.6 | [−6.0, 8.7] |
| BTC below its 200-day | 150 | +8.9 | +10.9 | [−0.2, 24.0] |
| without top 5 contributors | 414 | +3.8 | **−1.3** | [−7.0, 4.4] |

Bigger holders revenue gives a slightly bigger edge, and counting dead coins as −100% helps (revenue tokens die
less often). None of the variants clears the corrected bar.

## Basket: equal weight, bought every month, held 6 months, net of 1% costs

| Window | Basket | CAGR | Max drawdown | BTC CAGR | BTC max drawdown |
|---|---|---|---|---|---|
| 2021-01 → 2026-10 | HR_GROW | −23.9% | −91% | +20.4% | −73% |
| 2021-01 → 2026-10 | ALL tokens | −31.0% | −94% | +20.4% | −73% |
| 2024-07 → 2026-10 | HR_GROW | −34.4% | −84% | +14.0% | −48% |
| 2024-07 → 2026-10 | ALL tokens | −43.0% | −86% | +14.0% | −48% |

HR_GROW lost less than the average token, about 8 points a year, and still lost heavily to BTC.

**Data fix, 2026-10-28 (after this report):**
- **The bug:** the price top-up in `backtest4v2_revenue.py` started from the wrong date. This left a ~4-week hole
  (2026-09-28 → 10-23) in most DefiLlama series, BTC's included, so a few forward windows ending in that hole were
  dropped. They were not misvalued.
- **After the fix and a rerun:** same verdicts.
  - HR_GROW out of sample, 180d: 464 token-months / 146 entries / 82 tokens; median edge +6.63%.
  - Fair mean edge +4.58% (was +4.63%); token CI −2.26 to +11.94.
  - Without the top 5: −1.36% (was −1.33%).
  - Basket: −34.6%/yr vs BTC +13.4%/yr.
- The tables above keep the original run's numbers; the differences are in the second decimal.

## Limits — what this data cannot show

- **No point-in-time market cap.** Cheapness (revenue vs market cap, YIELD_TERCILE) could not be tested, and costs
  could not be split by size. Revenue may only work combined with valuation; this test cannot say.
- **The in-sample period is thin.** Prices in the cache start 2021-01 and eligibility needs 180 days of history, so
  in-sample effectively runs 2021-07 to 2024-06 with 40 HR_GROW tokens. DefiLlama's holders-revenue coverage
  before 2022 is sparse.
- **Revenue data is today's view of the past.** DefiLlama backfills adapters, so a protocol's revenue history
  may not be what was visible at the time. This look-ahead cannot be removed with this source.
- **Survivorship in the source list.** Protocols removed from DefiLlama entirely are missing. Dead tokens that
  remain are included and marked to their last price (sensitivity: −100%).
- **Chains are included.** Their burns count as holders revenue (Ethereum, Solana, BNB Chain, Tron, Avalanche,
  NEAR, Sui, ICP). BNB is also an exchange token. They are part of HR_GROW.
- **Unknown revenue is not zero.** 163 eligible tokens have no revenue series. They are only in ALL, never NO_REV.
- **15 protocols with ≥ $1M/yr holders revenue** have no token id DefiLlama can price (e.g. Berachain incentive
  buys, Farcaster, Qubic) and are left out.
- **Overlapping windows.** n counts token-months whose 180-day windows overlap. The real number of independent
  bets is closer to the 146 entries, or fewer.
- **One window, one market.** The out-of-sample period (2024-07 → 2026-10) is 28 months in which alts lost to
  BTC. A different regime could give a different answer.
- **Unverified moves.** NEAR's 2026 rally (+250–350% over 180d) and Geodnet's 2026 run come from the price feed and
  were not checked against a second source.

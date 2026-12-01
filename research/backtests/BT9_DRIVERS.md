# BT9 — why did coins move the way they did?

Run 2026-10-28 · spec: `research/studies/BT9_DRIVERS_SPEC.md` (approved 2026-10-28) · code: `lab/backend/backtests/bt9_drivers.py`
· tests: `test_bt9.py` (4 pass: planted effect found, null not, no look-ahead, dead coins) · raw output:
`lab/backend/output/bt9_report.md` / `.json`.
Sources: fees, revenue, holders revenue, TVL, DEX volume, hacks, funding rounds and dated events from DefiLlama
[Tier 1]; prices from Binance and the DefiLlama coins API (CoinGecko prices) [Tier 2]. Research for the CEO's own
decisions, not investment advice.

Universe: 1,249 coins, 42,979 coin-months, 2019-01 → 2026-10. That is 730 Binance coins plus 868 DefiLlama tokens,
with 208 of the DefiLlama tokens matched to the same Binance coin. Memecoins excluded (CEO). Delisted coins already
in the data stay in, marked to their last price. Returns are over 180 days, net of 1% costs, and measured against
the median coin on the same date ("edge"). Out of sample (OOS) = from 2024-07.

## Verdict in plain English

1. **Only one driver passed every check: volatility, negatively.** The calmest fifth of coins beat the wildest fifth
   by a median **17 points per 180 days** out of sample (token CI −21 to −13). It held in every era since 2019, in
   BTC up- and down-markets, without its top 5 coins, and in the joint model with everything else (−22.6, t = −3.2).
   Wild coins mostly lose.
2. **Fundamentals worked, but only recently, so they are not proven.** Out of sample, these all picked better
   coins on their own, with intervals well above zero:

   | Driver | Edge, top vs bottom group (180d) |
   |---|---|
   | Protocol age | +19 |
   | Fees | +15 |
   | TVL size | +14 |
   | Revenue | +12 |
   | Holders revenue | +10 |
   | TVL growth | +10 |
   | Revenue growth | +10 |
   | Fee growth | +9 |
   | Stable TVL | +12 |

   All of them fail the joint test, because before mid-2024 they did nothing or the opposite. In the **2021 bull**,
   coins with **more** fees did **worse** (fees IC −0.13). The market paid for young, high-beta narratives (SOL,
   FTM, MATIC). From 2022 on it paid for fees, TVL and age. So "usage predicts returns" depends on the regime: true
   in 2022-2026, false in 2021.
3. **Old and near-the-high beat young and beaten-down, recently.** Age (+16) and distance from the 52-week high
   (+15) were strong out of sample, weak or reversed before. In 2025-26, coins near their highs kept outperforming
   (IC +0.24). In 2022 the opposite held.
4. **Backers and catalysts told you nothing in advance.** A top-10 lead investor, the number of funding rounds,
   total raised, and recent launch or upgrade events all showed no edge. In 2021, VC-backed coins did *worse*
   (IC −0.13).
5. **Hacks hurt, as expected, but the data is thin.** "Hacked in the last 12 months" was strongly negative in the
   joint model (−14 in-sample, −9 OOS, t = −6). Too few coins were hacked for the group comparison to clear zero.
6. **Why did coins move? Mostly for reasons this data cannot see.** Everything measurable here explains **about 20%**
   of the differences in 180-day moves:

   | Family | Share explained |
   |---|---|
   | Usage (fees, TVL, volume) | 10-14% |
   | Technicals | 8-13% |
   | Sector | 5-8% |
   | Protocol quality | 0-3% |
   | Backers / catalysts | about 0% |

   The other ~80% is narrative, news, listings, unlocks, attention and luck. What **moved with** the price during
   the window (hindsight only):
   - **TVL growth:** strongest, but partly mechanical, because TVL is counted in dollars and often holds the
     protocol's own token.
   - **Fee growth:** +34 points top vs bottom, t = 5.3.
   - **Funding rounds:** +24 OOS.
   - **Hacks:** −21.
   - **Revenue growth during the window:** did not move with price.
7. **Beating BTC was rare.** The share of coins that beat BTC over each era:

   | Era | Coins that beat BTC |
   |---|---|
   | 2019-20 | 2% |
   | 2021 | 78% |
   | 2022 | 19% |
   | 2023-24 | 6% |
   | 2025-26 | 6% |

   Every driver above picks better *alts*. None turns alts into a BTC-beater.

## What this means for the conviction score (CEO decides; agents do not edit `/policy/`)

- **Volatility is the only driver with robust evidence, and the score doesn't use it.** A "how wild is it" penalty
  (13-week volatility, beta to BTC) would rest on the strongest result in this study and in the earlier driver lab.
- **Usage and revenue (25% + 40% in CORE):** supported for 2022-2026, contradicted in the 2021 bull. They are
  reasonable for a fund holding through bear and sideways markets, but not proven across regimes.
- **Team and backers (10% in VENTURE):** no evidence that pedigree or funding predicted anything.
- **Charts (10%):** momentum and "near the high" helped in 2025-26 and hurt in 2022. It depends on the regime,
  as the driver lab also found.

## What mattered when (rank correlation with the next 180d edge; + = higher value did better)

| Driver | 2019-20 | 2021 bull | 2022 bear | 2023-24 | 2025-26 |
|---|---|---|---|---|---|
| Volatility, 13 weeks | −0.16 | −0.11 | −0.17 | −0.22 | −0.20 |
| Beta to BTC | −0.08 | −0.10 | −0.10 | −0.03 | −0.11 |
| Age | +0.04 | −0.02 | +0.14 | +0.14 | +0.19 |
| Return, last 365d | +0.05 | +0.06 | −0.12 | +0.01 | +0.20 |
| Distance from 52-week high | +0.08 | +0.01 | −0.11 | +0.06 | +0.24 |
| Fees, yearly | — | −0.13 | +0.16 | +0.08 | +0.12 |
| TVL | — | −0.09 | +0.04 | +0.09 | +0.15 |
| TVL growth, 90d | — | +0.14 | −0.00 | +0.03 | +0.12 |
| Protocol age | — | +0.00 | +0.11 | +0.14 | +0.18 |
| TVL volatility | — | −0.04 | −0.12 | −0.06 | −0.13 |
| Hacked in last 12 months | — | −0.11 | −0.03 | −0.06 | −0.03 |
| Top-10 VC lead investor | — | −0.13 | −0.03 | +0.03 | +0.02 |
| Binance volume (size) | +0.01 | +0.04 | −0.25 | −0.11 | +0.05 |

## Cases: the best and worst coins per era (vs BTC)

| Era | BTC | Best (what stands out) | Worst (what stands out) |
|---|---|---|---|
| 2019-20 | +662% | LINK +399%, THETA +398%. Almost nothing beat BTC (2%) | 2017 ICO coins (QKC, POE, AMB, WTC, PPT): −96 to −98%, no product revenue |
| 2021 bull | +58% | MATIC, FTM, SOL (+5,700-8,900%): young L1s. FTM's and SOL's fees went from about 0 to $29-84M a year *during* the run (no fee data for MATIC) | Old 2017 coins (XEM, OST, GVT, EVX): −40 to −70% |
| 2022 bear | −65% | Mostly illiquid small coins (TWT, SNM, VIB); no pattern a fund could use | LUNA −96%; yield farms and DeFi forks (olympus, reflexer, babyswap): −91 to −97% |
| 2023-24 | +463% | RAY (+524%, fees $12M → $1.66B a year), SOL (+237%, fees $14M → $1.6B), INJ, fluid, moonwell: **fee explosions** | Dead DEX forks and redenominated tokens: −99 to −100% |
| 2025-26 | −14% | ZEC (+2,056%, privacy narrative), JST (fees $5M → $20M), XMR: **privacy + cash flow** | Young chains and DEXs that lost their users (mode, molten, jellyverse; fees → 0): −100% |

Coins flagged in the raw output with "⚠ unverified 20x one-day jump" (47 coins, e.g. COCOS +536,669%, QUICK
−100%) are most likely token redenominations or swaps that Binance prices don't adjust for. They are not real
moves and are left out of the table above. The pass-bar statistics are robust to them (ranks, medians, returns
capped at +300%).

## Deviations and fixes (written down, as the spec requires)

| # | What | Why |
|---|---|---|
| D1 | t-stats use Newey-West (lag 5) on the monthly series | Out of sample has only ~4 non-overlapping 180-day windows |
| D2 | Costs 1% for every coin | No point-in-time market cap (as BT4 v2) |
| F1 | Yes/no drivers enter the joint model as 0/1; a driver constant in a month is left out of that month | The first run gave nonsense coefficients (+768, −10,173) for rare yes/no drivers |
| F2 | Heavily tied drivers (mostly 0, e.g. funding rounds) compare "above the 80th-percentile value" vs the rest | Fifths could not be formed |
| F3 | Negative revenue counts as $0 in growth ratios | DefiLlama revenue can be negative; a log of it crashed the run |
| F4 | DefiLlama tokens also matched to Binance coins by price (57 extra matches, e.g. zcash = ZEC) | Some DefiLlama chains carry no symbol, so the same coin had entered twice |

All fixes were made after the first run and are numerical or data fixes, not design changes. The volatility result
was the same before and after them.

## Limits — what this data cannot show

- **Partnerships, team, social attention, token unlocks, active users:** no dated free source. "Backers" here means
  only DefiLlama's recorded funding rounds and events, which is thin. **Valuation** (price vs fees) is still
  blocked on point-in-time market cap.
- **Fork status could not be tested.** DefiLlama marks no parent-level protocol in this set as a fork. **"New Binance
  listing" could not be tested as a predictor**: a coin needs 180 days of price history to enter, so it is never
  new at that point. It appears only in the hindsight analysis.
- **TVL is partly mechanical.** It is in dollars and often includes the protocol's own token, so "TVL grew with the
  price" is partly the price itself.
- **Fundamentals start in 2021**, and DefiLlama's coverage was thinner then. Holders revenue covers about a third of
  the DefiLlama rows.
- **DefiLlama backfills its data.** Fee and revenue history is today's view of the past, not what was visible then.
- **Stale series, fixed 2026-10-28.** The first run had 405 DefiLlama-only price series ending in late September
  (a bug in the BT4 v2 price top-up). After the fix and a rerun, 11 remain, and the results are unchanged: the
  same single passing driver, with every number within a decimal. The tables above are from the rerun or match it.
- **Redenominations** (47 coins with one-day 20x moves) are flagged, not repaired. A few real collapses (LUNA) are
  among them.
- **One cycle.** The out-of-sample period (2024-07 → 2026-10) is 28 months in which alts mostly lost to BTC. The
  2021 result is a warning that a bull market can reward the opposite.

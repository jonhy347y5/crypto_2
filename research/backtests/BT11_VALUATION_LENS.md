# BT11: does the market-cap lens pick better tokens?

Run 2026-10-31 · spec (written before results): `research/studies/BT11_VALUATION_LENS_SPEC.md`
· code: `lab/backend/backtests/bt11_valuation_lens.py` · tests: `lab/backend/backtests/test_bt11.py` (3 pass)
· raw output: `lab/backend/output/bt11_report.md` / `bt11_results.json`.
Sources: revenue, holder revenue and fees from DefiLlama [Tier 1]; prices and market caps from CoinGecko [Tier 2].
Research for the CEO's own decisions, not investment advice.

## Verdict in plain English

**Not established.** The signs point the right way recently, but the result rests on a few tokens and flips in
the older data. Do not treat the lens as a signal yet. Keep it as a discipline check, which is how it is used today
(shown only, CEO option A).

1. **Last year, with true market cap (S1), cheapness worked.** From Oct 2025 to Jul 2026 the cheapest third on
   today's revenue beat the dearest third by **+12.5%** over 90 days (CI above 0 both ways), and still by +3.0%
   without its 5 best tokens. The rank correlation was positive in 9 of 10 months. But it is one year, one market.
2. **Over the longer run (S2, FDV proxy), the out-of-sample edge is fragile.** From Jul 2024 the cheapest third
   beat the dearest by **+6.6%** over 180 days, but the CI that resamples tokens runs from −6.0% to +20.2%, and
   **without 5 tokens (Railgun, Curve, Nexus Mutual, Tron, Aerodrome) it is −2.7%**.
3. **Before mid-2024 it went the other way.** From Apr 2023 to Jun 2024 the cheap third did **24% worse** than the
   dear third; the rank correlation was negative in 13 of 14 months. In that rally, the market paid for stories,
   not revenue. This matches BT4 v2: the revenue edge is recent.
4. **The "realistic?" verdict adds little beyond plain cheapness.** GOOD (cheap or realistic) minus BAD
   (unrealistic or impossible) was +6.1% (S2) and +4.8% (S1), both with CIs including 0, and about 0 without the
   top 5. At 90 days in S2 it was slightly negative (−0.8%).
5. **Cheap still mostly lost to BTC.** In S2 the cheapest third beat BTC only 27% of the time over 180 days
   (median return −29%). In S1 it was 48%. At best the lens picks better alts; alts as a group lagged BTC.

## Results

| Sample | Period | Token-months / tokens | Rank IC (NW t) | Cheap third − dear third | CI months | CI tokens | Without top 5 | GOOD − BAD |
|---|---|---|---|---|---|---|---|---|
| S1 true MC, 90d | 2025-10 to 2026-07 | 483 / 60 | +0.15 (3.6) | **+12.5%** | +5.1% to +21.0% | +3.1% to +22.8% | +3.0% | +4.8% (CI incl. 0) |
| S2 FDV proxy, 180d, out of sample | 2024-07 to 2026-03 | 1,165 / 88 | +0.03 (0.8) | +6.6% | +2.5% to +10.3% | −6.0% to +20.2% | −2.7% | +6.1% (CI incl. 0) |
| S2 FDV proxy, 180d, in sample | 2023-04 to 2024-06 | 397 / 39 | −0.27 (−3.9) | **−24.4%** | −49.4% to −2.7% | −63.1% to +26.6% | −56.3% | −28.8% |
| S2 FDV proxy, 90d, out of sample | 2024-07 to 2026-06 | 1,381 / 95 | −0.01 (−0.2) | +2.0% | −2.5% to +6.5% | −6.2% to +10.1% | −3.6% | −0.8% |

Spread = average monthly difference in EDGE (return − the month's median token), returns clipped at +300%.
Holder-paying tokens only: +10.0% (S2 out of sample), +17.2% (S1), −63.7% (S2 in sample).

**Pass bar (fixed in the spec): failed** on (a) and (b): the token CI includes 0, and on (c): the S2 spread needs
its top 5 tokens. (d) is met: S1 has the same sign.

## Caveats
- **Survivorship.** Both samples hold only coins that still exist on today's CoinGecko list.
- **S2 is a proxy.** Cap = price × today's total supply. Tokens whose supply grew since then look dearer than they
  were. True historical market cap is still blocked (the CoinGecko demo key stops at 365 days).
- **Small samples.** S2 has only 39 tokens before mid-2024 (most need a year of fee history and a price today); S1
  is one year of overlapping windows.
- **Category shares** use token-bearing DefiLlama protocols only, so shares read higher than on the live scan.
  This affects the verdict test, not the cheapness test.

## What it changes
Nothing is changed. The valuation score stays shown only. Two leads, not results:
- Cheapness on today's revenue may matter more in a market that pays for cash flow (2025-26) than in a story-driven
  rally (2023-24). A regime-split test would need a pre-registered regime definition.
- Re-run S1 every quarter: the scanner keeps adding true market-cap days, so in a year it doubles.

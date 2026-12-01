# Prior evidence: what the earlier fund's backtests proved

The portfolio manager's earlier fund (Sep-Oct 2026) tested its own ideas on historical data. Those results are evidence for this fund, so they are summarised here. Full studies, code and data are in the archive:

`research/backtests/` (the six studies below)

Summarised by Claude on 2026-11-19 from each study's verdict section. Quotes are from the studies; read the study before relying on a number.

| Study (date) | Question | Verdict | What it means here |
| --- | --- | --- | --- |
| BT9_DRIVERS (2026-10-28) | Which coin traits predict the next 180 days? | Only volatility passed every check, negatively: the calmest fifth beat the wildest fifth by a median 17 points per 180 days, in every era since 2019. Fundamentals (protocol age +19, fees +15, TVL +14, revenue +12, holder revenue +10) worked out of sample "but only recently, so they are not proven". Funding pedigree predicted nothing | Volatility is a real risk signal; fundamentals are promising, not proven; ignore backers |
| BACKTEST4V2_REVENUE (2026-10-28) | Do revenue and buybacks beat other tokens? | "Not established." The edge depended on five tokens (Tornado Cash, Tron, Geodnet, NEAR, Convex). Revenue vs no revenue was the clearer split: no-revenue tokens lagged the median token. Revenue reaching holders and revenue growth added little on top | "Has real revenue" is a useful screen; do not over-weight buyback design or growth alone |
| BEAT_BTC_ODDS (2026-10-30) | How often does a screened coin beat BTC? | "Filters stack": from a 9% base rate, 12% with the revenue screen and 16% when also calm; the chance of losing 80%+ fell from 14% to 4%. Filters "cut the losers; they did not find more big winners". "Even the best combination lost to BTC most of the time" | Screens are defence. BTC is the hardest benchmark; compare every position with it |
| BT10_SUPPORT_LEVELS (2026-10-30) | Do weekly and monthly support levels work? | No. Ranges held no better than a random band of the same width. After a weekly support touch, price rose 20% first 38% of the time vs 42% in a random week, and fell 15% below support first 61% vs 57%. "Support doesn't work for good businesses either" | Chart levels are weak evidence. Keep setup positions small and do not read a support touch as a reason to add |
| BT11_VALUATION_LENS (2026-10-31) | Does buying "cheap on revenue" work? | "Not established." Cheapness worked from Oct 2025 to Jul 2026 (+12.5% over 90 days) but went the other way from Apr 2023 to Jun 2024 (cheap third 24% worse); the longer-run edge vanished without five tokens | Valuation is a discipline check, not a timing signal. In rallies the market pays for stories |
| RESEARCH_FINDINGS (2026-10-15) | Price-only trading rules | No price-only rule reached +100% a year out of sample; rules help with exits, not with finding winners. "Cash-flow coins were the only alt rule to beat BTC out of sample." "One year of data can point the wrong way" | Selection has to come from fundamentals; never change rules on one year of data |

## Standing lessons

1. Calm beats wild. Volatility is the one robust predictor, and it predicts losses.
2. Revenue vs no revenue matters more than how elegant the value capture design is.
3. Screens protect against disasters; they do not find the big winners.
4. Support and resistance levels add nothing beyond chance.
5. Every "cheap" or "fundamental" edge so far is recent and fragile. Check it again before trusting it.
6. BTC beats most alts most of the time. Measure every position against it.

## Gaps in this evidence

- The studies cover 2019-2026 crypto only; sample sizes are small for any one sector.
- The earlier fund's own decisions were not scored against these findings. Post-mortems from `crypto-archive/.../portfolio/decisions.md` would do that.

# What raised the odds of an alt beating BTC? (quick check, 2026-10-30)

CEO question: which common points, across sectors or within one, raise the chance of beating BTC? Ad hoc script, run
in session.
- Universe: as BT10 (631 Binance coins, memecoins out, $1M+/day volume) [Tier 2].
- Revenue screen: point in time, from `cache/bt10_screen.pkl` (DefiLlama via BT9 [Tier 1]).
- Method: every coin-month from 2022-01 to 2025-10, then the return over the next 12 months minus BTC's return
  (1% cost). Starts from 2022 only, because the screen has almost no history before then.
Research for the CEO's own decisions, not investment advice.

## Stacking filters

| Group | Coin-months | Beat BTC over 12m | Median vs BTC | Beat BTC by 100+ pts | Lost 80%+ |
|---|---|---|---|---|---|
| All alts | 13,224 | 9% | −71% | 2.4% | 14% |
| Passes revenue screen | 696 | 12% | −53% | 2.4% | 8% |
| Calmest 40% (volatility) | 5,271 | 10% | −66% | 2.4% | 9% |
| Screen + calm | 321 | 16% | −51% | 2.5% | 4% |
| Screen + calm + within 20% of its 52-week high | 50 | 28% | −33% | 0% | 0% |
| Screen + calm + more than 50% below its 52-week high | 151 | 10% | −62% | 3.3% | 6% |

## By sector (all coins in the sector, same window)

| Sector | Coin-months | Beat BTC | Median vs BTC |
|---|---|---|---|
| Payments / XRP-style | 129 | 29% | −24% |
| Exchange / CeFi | 117 | 23% | −47% |
| Privacy | 139 | 20% | −63% |
| AI / compute / DePIN | 693 | 18% | −56% |
| DeFi lending / stables | 398 | 15% | −49% |
| Store of value / PoW | 470 | 13% | −56% |
| RWA / tokenisation | 122 | 11% | −65% |
| Smart-contract L1 | 1,729 | 10% | −66% |
| DeFi DEX / perps | 828 | 9% | −70% |
| Oracle / data / interop | 502 | 9% | −61% |
| Layer 2 / scaling | 428 | 10% | −75% |
| Social / consumer / launchpad | 331 | 7% | −88% |
| Yield / farms | 261 | 6% | −79% |
| Liquid staking / restaking | 171 | 2% | −69% |
| NFT / gaming / metaverse | 850 | 2% | −91% |

## Verdict
1. **Filters stack.** Each one roughly halved the chance of a disaster:
   - From a 9% base rate, the chance of beating BTC rose to 12% with the revenue screen and to 16% when the coin
     was also calm.
   - It reached 28% when the coin was also near its 52-week high, but on only 50 coin-months.
   - The chance of losing 80% or more fell from 14% to 4%, then to 0%.
2. **They cut the losers; they did not find more big winners.** The chance of beating BTC by 100+ points stayed at
   about 2.5% in every group. Selection here is defence. The big wins come from something these numbers don't see.
3. **Strong and calm beat cheap and calm.** Among calm revenue coins, those near their highs beat BTC 28% of the
   time. Those more than 50% below their highs did so only 10% of the time. This matches BT9: in 2025-26, distance
   from the high was positively linked with the next 180 days (IC +0.24).
4. **Sectors.** Since 2022 the sectors with the best odds were payments, exchange tokens, privacy, AI/compute and
   DeFi lending. The worst were NFT/gaming, liquid staking and yield farms. Leadership rotates, though: every sector
   that led a year fell 80-90% the year after (history study). Use sector as a tilt, not a rule.
5. **Even the best combination lost to BTC most of the time.** BTC is the hardest benchmark to beat.

## Limits
- Coin-months overlap: the 12-month windows of consecutive months share 11 months. The effective sample is much
  smaller than the counts, and the 50-row group is a lead only.
- The window (2022-2025 starts) contains one alt-hostile cycle. In 2021, 78% of coins beat BTC (BT9), and the
  filters there would likely have looked different.
- DefiLlama backfill: the "point in time" screen is today's view of past data.

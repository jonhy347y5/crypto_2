# BT10 — do weekly and monthly support and resistance levels hold?

Run 2026-10-30 on CEO request ("most projects trade between support and resistance 70-80% of the time on the weekly
and monthly; the levels usually hold; if they break, we DCA"). Code: `lab/backend/backtests/bt10_support_levels.py`
(rules fixed in its header before the first run) · tests: `test_bt10.py` (2 pass: no look-ahead, planted range found)
· raw output: `lab/backend/output/bt10_report.md` / `.json` / `bt10_events.csv`.
Source: Binance daily closes, 2017-08 → 2026-10-15, delisted coins included [Tier 2]. Research for the CEO's own
decisions, not investment advice.

Universe: 631 coins (memecoins, tokenised stocks, wrapped coins and 7 coins with 20x one-bar jumps out). A coin-week
counts only with $1M+/day volume. In sample = before 2024-07, out of sample (OOS) = from 2024-07, as in BT4 and BT9.

## How a level is defined
- A **pivot** is a weekly close that is the lowest or highest within 4 weeks either side. It only becomes known
  4 weeks later, and is only used from then on.
- A **level** is a group of 2+ pivots within 8% of each other, taken from the last 2 years. Old highs and old lows
  both count, so old resistance can turn into support.
- **Support** is the nearest level below the price. **Resistance** is the nearest level above it.
- The monthly test works the same way: pivots within 3 months either side, levels from the last 4 years.

Every result is compared with a **placebo**: the same test run on a random band of the same width, or on an ordinary
week. If real levels do no better than the placebo, the levels carry no information.

## Verdict in plain English

1. **The 70-80% claim does not hold.** On the weekly chart, price stayed inside its support-resistance range for the
   next 13 weeks only **20%** of the time, and for 26 weeks only **9%**. A random band of the same width did
   **exactly as well** (20% / 9%). On the monthly chart: 35% over 6 months, against 37% for the placebo. Coins do
   spend long stretches "in a range", but only because ranges are wide (median 48% weekly, 127% monthly). The
   actual levels add nothing.
2. **Support touches broke more often than they bounced, and slightly more often than a random week.** After a
   weekly touch of support:

   | | Support touch | Random week (placebo) |
   |---|---|---|
   | Rose 20% first | 38% | 42% |
   | Fell 15% below support first | 61% | 57% |
   | Median return after 52 weeks | −48% | — |
   | Beat BTC over 52 weeks | 10% | — |

   Against the median coin in the same week, a support touch earned +1 point over 26 weeks (90% CI 0 to +2).
   In practice that is zero. A touch comes after a drop of 15% or more, and in crypto falling coins tend to keep
   falling. This matches the history study: "buy the biggest losers" lost 61% a year.
3. **When support breaks, it goes deep.** For broken weekly supports, the median low was **−69%** below the touch
   price. 59% of broken coins got back above the level within a year, but out of sample only 46% did. "If it goes
   below, we DCA" usually means buying all the way down a 60-70% fall.
4. **The 3-part ladder lowers the average cost, but it doesn't rescue a bad entry.** The ladder bought on average
   11% below the touch price and beat buying at once in 67% of cases. The gain was a few points at the median
   (−43% vs −48% after 52 weeks), and the average was the same (−18% vs −18%). Splitting the buy into 3 parts
   on weeks 0, 4 and 8, with no levels, did just as well (−44%). The benefit comes from spreading entries in time,
   not from the levels.
5. **Where levels did look better, the samples are small:**
   - **Majors** (top 20 by volume) bounced 54% of the time vs 50% for the placebo (118 events), and were roughly
     flat after a year (−3% median).
   - **Monthly support with BTC below its 30-week average:** 60% bounced vs 37% for the placebo, but only
     43 events, and the weekly chart in the same regime showed no such effect. Treat it as a lead to retest,
     not a rule.
6. **Out of sample (2024-07 →) was brutal for everyone:** 52-week median −65% after a touch, and 75% of touches
   fell 50% or more at some point. That is the 2025 alt bear (median alt −73%), not a level effect. The
   placebo did just as badly.

## What this means for the system (CEO decides; agents do not edit `/policy/`)
- **Layer 4 ("where do I buy") should not be a support/resistance rule.** It adds nothing over a random price
  level, before or after 2024-07. The current rule ("price never triggers an action; it only spaces out entries")
  is what the evidence supports.
- **Keep the 3 parts over 4-8 weeks, spaced in time.** It lowered the average cost in about two of three cases,
  and tying it to levels did no better.
- **"Less wrong" has to come from the selection and the kill criteria, not from the chart.** The only robust
  price-based driver is still volatility (BT9): calm coins beat wild ones. Here, calm older coins ("quality")
  broke support less often (58% vs 65%) and lost less (−42% vs −55% after a year). That is the BT9 effect again,
  not a support effect.
- **Averaging down should be gated by the business, not the price.** Adding below a broken level only made sense
  for coins whose usage and revenue still held. That is what the kill criteria already check.
- **A useful chart number that survives:** distance to support is still a fair way to show the CEO how far a
  coin could fall to the last area where it paused. Use it for sizing ("how much pain to expect"), not for
  timing.

## Rerun on the revenue screen (CEO request, 2026-10-30)

Question: does support work for good businesses, even if it doesn't for coins in general?

**The screen.** These are the hard filters of `structural_screen.py`, applied **point in time**: each week uses only
the DefiLlama data known that week [Tier 1], via the BT9 universe.
- Revenue of $2M+/yr and fees of $5M+/yr (trailing 90 days, annualised).
- Revenue in at least 10 of the last 12 complete months.
- 2+ years of fee/revenue data.

The hack filter is not applied, because BT9's hack dates carry no amounts. 169 Binance coins have DefiLlama data and
51 passed at some point. The number passing grows with the data: 2 coins at the end of 2021, 11 in 2022, 18 in 2023,
29 in 2024 and 34 in 2025. Today it includes ETH, SOL, AAVE, LINK, PENDLE, SYRUP, JUP, RAY, LDO and PUMP. Almost all
of the screen's history falls in 2022 or later.

| Weekly | Events | Bounce +20% first | Break −15% first | Placebo bounce / break | Broken that recovered | Median 52w | Beat BTC 52w |
|---|---|---|---|---|---|---|---|
| All coins | 1,610 | 38% | 61% | 42% / 57% | 59% | −48% | 10% |
| Passes screen | 106 | 39% | 60% | 42% / 57% | 65% | −50% | 10% |
| Passes screen, OOS | 67 | 35% | 65% | 40% / 60% | 53% | −61% | 8% |
| Passes screen + calm and 2+ years old | 45 | 45% | 52% | 46% / 52% | 94% | −8% | 22% |

**Verdict: support doesn't work for good businesses either.**
- **Bounces:** revenue coins bounced off support 39% of the time. In a random week, the same coins rose 20% first
  42% of the time.
- **Returns:** a touch made exactly **0** over 13, 26 and 52 weeks compared with the same revenue coins in the same
  week. Half of the touches did better and half did worse. The raw table showed +7 points against the median coin,
  but that is the screen's own effect (BT9: revenue coins beat other coins). It is not a support effect.
- **The best-looking group:** revenue coins that are also calm and 2+ years old. They were nearly flat after a year
  (−8% median), and 94% of their broken supports were later recovered. But touches there bounced no more often than
  a random week (45% vs 46%), and there are only 45 events. What this group shows is that the coin choice limits
  the damage, not that the level does.
- **The ladder:** for revenue coins it behaved as before. It bought about 11% below the touch price and gained a few
  points at the median, with the same average as buying at once. For the calm revenue coins it gained nothing
  (50% ladder beats lump).
- **Monthly:** only 6 revenue-coin touches, too few to read.

What it means: the answer to "if it breaks, we DCA" is **"DCA what passes the screen and stays calm, spaced in
time"**, not "DCA at the level". Within the coins that pass, the level adds nothing.

## Snapshot (last weekly close, week ending 2026-10-11; for context only, not a signal)

| Coin | Position in weekly range | Distance to weekly support |
|---|---|---|
| BTC | 92% | −10% |
| ETH | no resistance level in 2 years | −9% |
| SOL | 41% | −15% |
| SUI | 67% | −40% |
| LINK | 10% | −10% |
| AAVE | 20% | −24% |
| TAO | 91% | −36% |
| ONDO | 28% | −39% |

HYPE has no Binance price in the cache. Monthly levels and the rest of the list: `output/bt10_report.md`.

## Limits
- **Closes only.** The Binance cache has daily closes, not highs and lows, so wicks into a level are not seen.
  Most chartists draw weekly levels on closes anyway. A test on wicks needs OHLC data (TradingView cache, BT7).
- **One definition of a level.** Pivots ±4 weeks, an 8% cluster, and 2+ touches. A hand-drawn level is
  different, and could be better or worse. The placebo comparison is the important part: any objective
  definition that does no better than random would need strong evidence to rescue it.
- **Dead coins are marked to their last price**, which flatters returns slightly (as in BT9).
- **The monthly test is small** (159 touches) and should be read as direction only.
- **The revenue screen is short and small.** It only has history from 2021 (2 coins), mostly 2022+, with 106 weekly
  touches. DefiLlama backfills its fee and revenue history, so the "point in time" screen is today's view of past
  data (the same limit as BT9).

## Deviations
| # | What | Why |
|---|---|---|
| D1 | Added a touch placebo (same +20% / −15% thresholds from an ordinary week, every 8 weeks) after the first run | The range test had shown levels equal to a random band; the touch result needed the same comparison to be read |
| D2 | No stablecoin filter fired | The Binance cache holds no stablecoins (checked) |
| D3 | Added the revenue-screen groups (`revenue_screen()`, cached in `cache/bt10_screen.pkl`) and an ad hoc check of touches vs the same screened coins in the same week | CEO rerun request; the built-in baseline compares against the quality/speculative median, which mixes in the screen's own effect |

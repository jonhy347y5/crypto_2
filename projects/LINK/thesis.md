# LINK - Thesis

- **Date:** 2026-11-07 (updated 2026-11-17: 2030 supply-end case added to section 7, supply figures corrected from onchain data, kill criteria 7-9 and long-term milestones added)
- **Position type:** Thesis (the portfolio manager already holds LINK as a thesis position per `inputs.md`; this is the first full thesis behind it)
- **Recommended tier:** Starter, conditional on surviving the red team. Until `/red-team LINK` is done, the mandate status is Watch.
- **Market cap / FDV at writing:** Market cap 8.25B USD, FDV 10.76B USD, price 10.76 USD, circulating supply 766.85M of 1B max (CoinGecko API, read 2026-11-07, data timestamp 2026-11-07 20:47 UTC)

## One-sentence thesis

Chainlink sells price data, cross-chain messaging (CCIP) and workflow software to DeFi protocols and financial institutions, who pay in fees (converted to LINK for the Chainlink Reserve), and it wins because it is already the default integration across DeFi lending and the main infrastructure choice of the institutions tokenising assets (DTCC, Swift, Fidelity International, Amundi), a lead that compounds through integrations - but the token's share of that value is still small relative to its valuation and to ongoing insider unlocks.

## 1. Problem

Smart contracts cannot see the outside world. A lending protocol needs a price to liquidate a loan, a tokenised fund needs its NAV onchain, and assets on one chain need a safe way to move to another. If the price feed or the bridge is wrong, users lose money immediately. The cross-chain problem is not theoretical: the Kelp DAO rsETH exploit on a LayerZero-based setup on 2026-04-18 cost about 292M USD (crypto.news / KuCoin flash, reported April-May 2026).

Who has the problem and what they pay:
- DeFi protocols (Aave, GMX, Lighter, Polymarket and others) pay for data feeds, data streams and CCIP. Chainlink says it secures about 70% of DeFi and powers over 80% of lending markets on Ethereum and Solana (Chainlink Link:NYC recap, 2026-10-30; self-reported).
- Financial institutions moving assets onchain need reference data, NAVs, compliance checks and settlement messaging. DTCC chose Chainlink's Runtime Environment (CRE) for its Collateral AppChain (DTCC press release, 2026-05-12).
- What they pay: DefiLlama monthly data shows Chainlink fees of 5.98M USD (July 2026), 4.83M USD (August 2026) and 4.48M USD (September 2026), about 15.3M USD for Q3 2026 (DefiLlama monthly table as surfaced in search, read 2026-11-07; the quarterly sum is my own arithmetic). A Motley Fool figure cited by Intellectia (2026-10-10) puts Q3 2026 fee revenue at 15.2M USD vs 9.5M USD a year earlier (+60%). Offchain enterprise payments are not disclosed: not enough data.

## 2. Does it need a blockchain or a token?

The blockchain part: yes, clearly. The product only exists because blockchains cannot fetch outside data or talk to each other. A normal data vendor (Bloomberg, LSEG) can sell data, but a single company signing prices is the single point of failure DeFi is trying to remove. Each CCIP message is verified by 16 independent node operators (Chainlink Link:NYC recap, 2026-10-30).

The token part: partly. Facts:
- Users do not need to hold LINK. Payment Abstraction lets them pay in stablecoins or other assets, which are swapped into LINK onchain (The Block, 2025-08-07).
- LINK is used for staking: v0.2 caps the pool at 45M LINK (40.875M community, 4.125M node operators) (chain.link/economics/staking, read 2026-11-07).
- Node operators are paid in LINK, and fees are converted to LINK for the Reserve.

Opinion: the token is a reasonable design for paying and collateralising a decentralised node set, but the business could run with stablecoin payments and a smaller token role. Today the token's necessity is a design choice by Chainlink Labs, not a technical requirement.

## 3. Team and developers

- **Founders and track record:** Sergey Nazarov and Steve Ellis founded SmartContract (2014) and co-authored the Chainlink whitepaper with Ari Juels (Cornell Tech professor), dated 2017-09-04 (Wikipedia / Hackernoon, read 2026-11-07, secondary). Nazarov was appointed to the CFTC Innovation Advisory Committee (Chainlink Q1 2026 review, 2026-04-28). The team has shipped continuously for nine years: data feeds, VRF, Automation, staking (v0.2, 2023), CCIP, CRE (live at SmartCon 2025), and in 2026 CCIP 2.0 across 1,040+ EVM lanes, ACE, Fulcrum, CustodySync and Chainlink 24/7 (Chainlink Q2 review 2026-07-24, Q3 review and Link:NYC recap 2026-10-30).
- **Backers:** 2017 token sale raised about 32M USD (Wikipedia / Hackernoon, secondary, read 2026-11-07). Chainlink Labs is private; current equity investors are not disclosed in sources read: not enough data. Institutional users are a stronger signal than backers here: DTCC, Swift, Fidelity International, State Street, SIX, Amundi, ANZ, Bank of England Synchronisation Lab (Chainlink Q1 and Q2 2026 reviews).
- **Developer activity (commits and active contributors, last 6-12 months, source):** Core repo `smartcontractkit/chainlink`: 2,031 commits in the last 52 weeks and 1,035 in the last 26 weeks, about 40 per week with no week below 7 (GitHub participation API, read 2026-11-07). Last push 2026-11-07 17:16 UTC. 12 distinct authors in the commits from 2026-11-03 to 2026-11-06 alone (GitHub commits API, partial page, read 2026-11-07). The organisation has 386 public repositories, and much CCIP and CRE work lives outside the core repo. Total active contributors over 6-12 months: not enough data (GitHub contributor stats endpoint returned empty).

## 4. Traction

- **Fees:** about 15.3M USD in Q3 2026, about 61M USD annualised (DefiLlama monthly, read 2026-11-07; my arithmetic). Q3 2026 vs Q3 2025: 15.2M vs 9.5M USD (Motley Fool via Intellectia, 2026-10-10). Token Terminal showed 5.7M USD revenue in the 30 days to 2026-01-30 and about 90% of measured interoperability revenue (Bankless Times citing Token Terminal, 2026-01-30).
- **CCIP:** Q2 2026 volume 4.90B USD, +353% YoY (Chainlink Q2 review, 2026-07-24). Q1 2026 fee revenue +213% QoQ (Chainlink Q1 review, 2026-04-28). Over 85B USD total cross-chain token value on CCIP (Chainlink Q3 review, read 2026-11-07). More than 15B USD of token value migrated to CCIP in 2026, including BitGo's WBTC (7.7B+ USD) (Chainlink Q3 review), much of it after the Kelp DAO / LayerZero exploit (crypto.news, May 2026).
- **Value secured:** Chainlink self-reports 110B USD TVS (Q2 review, 2026-07-24). DefiLlama's narrower measure was about 33.1B USD across 505 protocols, about 59% of tracked oracle TVS (May 2026 snapshot, as reported by a secondary tracker). I could not load DefiLlama directly (HTTP 403, 2026-11-07).
- **Institutional:** DTCC Collateral AppChain using CRE, go-live target Q4 2026 (DTCC press release, 2026-05-12). Q3 review lists DTCC "first production tokenized U.S. securities trades", Swift ledger connectivity built on CRE, and Bottomline Global Pay Connect for 600+ banks (Chainlink Q3 review). Hanwha Investment and Securities adopted the Chainlink data standard and CCIP (press release 2026-10-29, via Coinedition 2026-11-04). S&P Global Ratings vault risk data onchain, Archax, LG CNS (Link:NYC recap, 2026-10-30).
- **DeFi and prediction markets:** Polymarket named Chainlink its official oracle for up/down markets, over 11B USD of trading volume powered by Chainlink (Link:NYC recap). SVR has recaptured over 24.4M USD from liquidations (Q3 review).
- **Retention:** the Aave, GMX and Polymarket integrations have lasted and expanded over multiple years (quarterly reviews 2026). No churn of a major lending protocol found. Formal retention metric: not enough data.

Caution: most adoption figures are self-reported by Chainlink. Independent revenue (about 61M USD a year) is small next to the headline numbers.

## 5. Competition and moat

Main competitors:
- **Oracles:** Pyth (strong in perps and low-latency data; TVS figures range from 4.2B to 16.1B USD depending on source, Q4 2025 to April 2026, secondary), RedStone (about 9-10B USD TVS by late 2025, secondary), Chronicle. Chainlink's oracle share is about 59% of tracked TVS (May 2026, secondary).
- **Interoperability:** LayerZero (claimed about 70-75% of cross-chain messaging volume, unverified blog sources, 2026), Wormhole (dominant on Solana by bridge TVL, Feb 2026 analysis), Axelar.
- **Traditional:** Bloomberg, LSEG and S&P Global for data; Swift for messaging. These are also partners, not only rivals.

Where Chainlink is ahead: lending-market integrations, institutional relationships (DTCC, Swift, SIX, Euroclear-style post-trade players), a security record that was stress-tested by the 2026 LayerZero exploit (protocols moved toward CCIP, not away), a SOC 2 Type 2 examination by Deloitte for CCIP and Data Feeds (Q1 2026 review), and a US regulatory position strengthened by the SEC/CFTC joint interpretation of 2026-03-17 (Chainlink and its general counsel say it classifies LINK as a digital commodity; the SEC press release itself names no assets, so this is not confirmed from a primary regulator text).

Where it is behind: raw speed and cost in perps data (Pyth), and developer mindshare and message count in general-purpose messaging (LayerZero, per unverified sources).

Why it is hard to copy (opinion): a lending protocol that replaces its oracle takes on liquidation risk for little saving, so switching costs are high. Each new institution built on CRE or CCIP makes it more likely the next one picks the same standard. That is a network effect on standards, similar to how Swift won messaging.

## 6. Traditional finance comparison

- **Comparable company or industry:** Financial market data vendors (Bloomberg, LSEG, S&P Global Market Intelligence). Secondary comparable for CCIP: Swift (interbank messaging), not sized here.
- **Size of that market (source):** 49.2B USD global spend on financial market data and analysis in 2025, +6.5% YoY (Burton-Taylor, via FOW, 2026). BCG Expand puts 2025 above 50B USD on a different method.
- **Value if the project takes 1% / 3% / 5% of it:** Revenue of 0.49B / 1.48B / 2.46B USD a year. At an assumed 10x revenue multiple (opinion, not sourced; a rough level for a growing data infrastructure business), network value of 4.9B / 14.8B / 24.6B USD.
- **Implied value vs. today's market cap:** 0.6x / 1.8x / 3.0x the 8.25B USD market cap, and 0.46x / 1.37x / 2.29x the 10.76B USD FDV. Today's annualised fees (about 61M USD) equal about 0.12% of the market data spend, so the 1% case already needs roughly 8x revenue growth. The market cap is about 135x annualised fees (my arithmetic). Note that not all network revenue flows to the token (see section 7).

## 7. Value capture

One check: does usage turn into demand for LINK?

- **Reserve (the main mechanism):** Since 2025-08-07, offchain enterprise payments and onchain service revenue are converted into LINK and held in the Chainlink Reserve, with no planned withdrawals for several years (The Block, 2025-08-07). Holdings: 3.06M LINK at end Q1 2026 (Q1 review), 4.5M at end Q2 (Q2 review), 6,047,498 LINK at end Q3 after adding 1,543,330 LINK in Q3 (Q3 review). That is about 65M USD at 10.76 USD (my arithmetic). A podcast-sourced figure of 6.4M+ LINK in early November is unverified (Coinedition, 2026-11-04).
- **Staking:** Real demand to lock tokens (the 40.875M community pool has been full since December 2023 and was still described as full in May 2026, Everstake). But rewards come from fixed emissions, not fees, with a 4.5% floor when full (chain.link/economics/staking, read 2026-11-07). Fee-funded staking is planned, not live.
- **Required use:** Weak. Users can pay in stablecoins (Payment Abstraction).
- **Offset - supply from insiders:** About 233M LINK (23.3% of max supply) is not yet circulating (CoinGecko, 2026-11-07, my arithmetic). Chainlink-controlled non-circulating wallets release roughly 18-21M LINK per quarter, mostly to Binance: about 19M on 2026-04-03/04 and 18.4-21M around 2026-06-20 (Rallies.ai, DefiLlama unlocks via search, read 2026-11-07). The Reserve absorbs about 1.5M LINK per quarter, roughly one twelfth of that quarterly release.
  - *Correction 2026-11-17 (onchain, see `tokenomics.md`):* 233,150,030 LINK sits in nine multisigs. Releases are 70.0M LINK a year in four windows of 19.0M / 21.0M / 18.75M / 11.25M, so a quarter is not always 18-21M. Releases on 2026-04-03 (19.0M), 2026-06-19 (21.0M) and 2026-10-09 (18.75M) are confirmed onchain. The Reserve added 5.82M LINK in the last 12 months, a coverage ratio of 8.3%.

### Long-term case: supply ends around 2030 (added 2026-11-17)

The portfolio manager's thesis: Chainlink becomes the rails that connect institutions and chains for tokenisation. Insider supply runs out around 2030. After that, revenue that is by then live and public flows into LINK buybacks without insider selling against it. Evidence from `tokenomics.md` (onchain data, 2026-11-17):

- **Supply end date: supported as an extrapolation.** 233.15M LINK remains in nine Chainlink multisigs. Chainlink states a release rate of 7% of supply a year (chain.link/circulating-supply, read 2026-11-17), and releases have been exactly 70M LINK a year since 2024 (onchain). At that pace the last LINK is released around Q1 2030 (my arithmetic). It is a policy, not code: the wallets are multisigs, not vesting contracts.
- **"All revenue goes to buybacks": not supported as worded.** Three claims compete for the same revenue after 2030:
  1. Chainlink Labs. Today it is funded mainly by released LINK: 58.85M LINK in the last 12 months went to a wallet that forwards to a Binance-labelled address, roughly 550-650M USD at recent prices (onchain; the USD figure is my estimate, and Labs discloses neither costs nor sales). When releases end, Labs' costs must be paid from revenue first.
  2. Node operators. Chainlink deposits LINK into the Payment Abstraction contract that goes straight out to node operators, about 5.0M LINK since April 2025. Staking rewards add about 2.03M LINK a year, topped up from a Chainlink multisig (onchain).
  3. The Reserve. It is held, not burned. Chainlink calls it a strategic reserve for long-term sustainability and expects no withdrawals "for multiple years" (Chainlink blog, 2025-08-07). Opinion: the most natural reading is that the Reserve is designed to replace the multisigs as the network's funding source after 2030. In that case Reserve LINK is later spent, not retired.
- **The testable version:** by 2030, network revenue exceeds the cost of Chainlink Labs, node operators and stakers, and the surplus is used to buy LINK that is locked or burned. Sizing (my arithmetic, at the 7.08B USD market cap of 2026-11-17): 60M USD a year of buybacks (about today's pace) is 0.85% of market cap; 350M USD is 5%; 700M USD is 10%. Because Labs' costs come first, total revenue would probably need to exceed 1B USD a year, about 15-20x today's measured fees (opinion). The 1% market data case in section 6 (about 0.5B USD) is not enough on its own.
- **Cost of waiting:** holders absorb about 64M LINK a year of net new supply, about 8.4% of circulating, until about 2030 (tokenomics.md). Under the mandate that is a fundamental cost, not a price risk. Price weakness before 2030 is expected under this thesis and is not evidence against it. The milestones in section 12 and kill criteria 7-9 in section 11 are the things to check.

Answer to the portfolio manager's question: yes, the token captures value, through a real revenue-funded buyback (the Reserve), plus staking demand. Opinion: the mechanism is real and growing, but small. At today's scale it does not offset insider supply. The value capture test passes on design and fails on magnitude, so it scores 3.

## 8. Sector and timing

Sector: oracle and interoperability infrastructure, sitting under the tokenisation / real-world-asset sector. The RWA wave is in its institutional build-out phase: DTCC, Swift and large asset managers are moving from pilots to first production systems in Q4 2026 to 2027 (DTCC press release 2026-05-12; Chainlink Q3 review). Citi projects tokenised asset markets of 8.2T USD by 2030 (cited in Chainlink Q2 review, third-party forecast). Opinion: the sector is early in adoption and out of favour in price, which is the gap the mandate says to look for.

Liquidity and rates: the Fed raised rates in September 2026 and held at 3.75-4.00% on 2026-10-28 by a 10-2 vote, with two dissents for a further hike (federalreserve.gov, 2026-10-28). Markets were pricing a possible December hike (Admiral Markets, October 2026). Binance suffered a suspected hack of about 6.3B USD on 2026-10-29 and suspended withdrawals (TechCrunch / The Week, 2026-10-30), a hit to crypto liquidity and confidence. Opinion: tightening rates plus an exchange shock is a headwind for all crypto prices in the coming months, regardless of Chainlink's fundamentals.


## 9. Hard disqualifiers

| Disqualifier | Pass / Fail | Evidence |
| --- | --- | --- |
| Anonymous team with no track record | Pass | Named founders (Nazarov, Ellis, Juels), whitepaper 2017-09-04, Nazarov on the CFTC Innovation Advisory Committee (Q1 2026 review). |
| Large insider unlock in next 6 months | Pass (borderline, flagged for red team) | If the pattern holds, two quarterly releases of about 18-21M LINK each from Chainlink-controlled wallets, about 36-42M LINK, or 4.7-5.5% of circulating supply, by May 2027 (Rallies.ai and DefiLlama via search; CoinGecko supply, 2026-11-07). It is scheduled, predictable and has run for years, not a cliff. The mandate does not define "large". I judge it below that line, but it is a judgment call. September/October 2026 releases not confirmed: not enough data. *Correction 2026-11-17 (onchain, `tokenomics.md`):* the 2026-10-09 release of 18.75M is confirmed. If the yearly pattern holds, the next six months bring about 11.25M (around mid-December 2026) plus about 19M (around March/April 2027), about 30M LINK, or 3.9% of circulating supply, not 36-42M. The question of what counts as "large" remains for the portfolio manager. |
| No working product two years after launch | Pass | Data feeds live since 2019; fees of about 15.3M USD in Q3 2026 (DefiLlama); CCIP and CRE in production. |

## 10. Scores

| Test | Score (1-5) | Why |
| --- | --- | --- |
| Need | 5 | DeFi lending and tokenised funds cannot work without reliable outside data, and protocols and institutions pay for it today (about 61M USD a year in fees, DefiLlama Q3 2026; DTCC, Swift, Hanwha adoption 2026). |
| Blockchain fit | 3 | The service only exists because of blockchains, but users can pay in stablecoins, so the token is a design choice for node payment and staking collateral, not a strict requirement. |
| Team and developers | 5 | Nine years of continuous shipping, about 40 core-repo commits a week over 52 weeks (GitHub API, 2026-11-07) and a heavy 2026 release list (CCIP 2.0, CRE, ACE, Fulcrum, 24/7). |
| Traction | 4 | Fees up about 60% YoY to about 15.2-15.3M USD in Q3 2026, CCIP volume +353% YoY in Q2, real institutional production use. Not a 5 because absolute revenue is small and most headline metrics are self-reported. |
| Moat | 4 | Default oracle in DeFi lending (about 59% of tracked oracle TVS, May 2026) with high switching costs, plus an institutional standards lead; Pyth and LayerZero still lead in some segments. |
| Value capture | 3 | A real revenue-funded Reserve (6.05M LINK at end Q3 2026) and full staking pool, but staking rewards are emissions, and Reserve inflow is about one twelfth of quarterly insider releases. |
| **Average** | **4.0** | |

## 11. Kill criteria

Specific, checkable, each with a date to check it.

1. **Fees shrink:** Chainlink fees on DefiLlama below 10M USD per quarter for two quarters in a row (Q3 2026 was about 15.3M USD). Check 2027-01-31 (Q4 2026) and 2027-04-30 (Q1 2027).
2. **Value capture reversed:** Chainlink Labs withdraws from the Reserve, stops converting fees into LINK, or quarterly Reserve additions fall below 750k LINK for two quarters in a row (Q3 2026 was 1.54M). Check at each quarterly review, next 2027-01-31.
3. **Institutional anchor fails:** DTCC Collateral AppChain not live in production with Chainlink CRE by 2027-03-31, or DTCC, Swift or a comparable anchor publicly moves to a competitor. Check 2027-04-07.
4. **Security failure:** A Chainlink oracle or CCIP failure that causes user losses above 100M USD attributable to Chainlink. Check continuously; formal check at every quarterly review.
5. **Share loss:** Chainlink's share of DefiLlama oracle TVS falls below 45% (about 59% in May 2026), or Aave moves its main markets to another oracle. Check 2027-02-07.
6. **Supply accelerates:** Any quarterly release from non-circulating wallets above 30M LINK, or a change to the unlock pattern announced without explanation. Check at each quarterly review, next 2027-01-31.

Added 2026-11-17 for the long-term 2030 case (section 7). Thresholds are proposals for the portfolio manager to confirm.

7. **Supply end date slips:** Chainlink extends releases past 2030, raises the stated rate above 7% a year, or releases more than 70M LINK in any rolling 12 months (onchain sum of the nine non-circulating multisigs; 70.0M in the 12 months to 2026-11-17). Check every quarterly review, next 2027-01-31 (expected December release about 11.25M).
8. **Reserve spent before 2030:** Any LINK leaves the Reserve contract (0x9A709B7B69EA42D5eeb1ceBC48674C69E1569eC6) for any purpose before 2030. The timelock should make it visible days in advance. Check continuously; formal check every quarterly review.
9. **Institutional revenue never reaches the token:** Reserve purchases over the trailing four quarters below 100M USD at the 2028-01-31 review (about 60-75M USD in the 12 months to October 2026, my estimate from monthly LINK amounts and Chainlink's monthly USD posts). If institutional deals keep being announced and Reserve buying in USD has not grown by about half in two years, the revenue is staying with Chainlink Labs. Check 2028-01-31, with a progress look at each quarterly review.

## 12. Milestones to watch

What should happen in the next 3-12 months if the thesis is right.

- DTCC Collateral AppChain goes live with CRE (target Q4 2026, DTCC press release 2026-05-12).
- Chainlink Q4 2026 review (expected late January 2027) shows Reserve holdings of 7.5M LINK or more and fees above Q3 2026.
- Swift ledger connectivity built on CRE and Bottomline Global Pay Connect move to live bank transactions.
- Fee-funded staking or a staking upgrade beyond v0.2, so staking rewards come from usage rather than emissions.
- Chainlink publishes, or a third party measures, offchain enterprise revenue (closes the biggest data gap).
- Continued CCIP migrations and Chainlink 24/7 adoption beyond Aave (Link:NYC recap, 2026-10-30).
- LINK ETF holdings (16.65M LINK at end Q3 2026 across Grayscale GLNK and Bitwise CLNK, Q3 review) keep growing - context for demand, not proof of fundamentals.

Milestones for the long-term 2030 case (added 2026-11-17; evidence in `tokenomics.md`):

- **Staking reward period renewed or replaced by 2027-03-17**, when the current funded period ends (RewardVault, onchain). Best outcome: rewards partly funded by fees. Check 2027-04-07.
- **Fee-funded staking live by 2027-12-31**, so node operators and stakers are paid from usage, not Chainlink's own LINK. Check 2028-01-31.
- **Chainlink Labs publishes revenue, or shows enterprise payments routed through Payment Abstraction, by 2027-07-31.** This is the only way to see whether institutional revenue reaches the token. Check 2027-07-31.
- **Reserve purchases in USD grow faster than DefiLlama onchain fees** for two quarters in a row. Today they are about equal, which suggests offchain revenue barely reaches the Reserve. Check every quarterly review, first 2027-01-31.
- **A published post-2030 policy for the Reserve by 2028-12-31**: what it is for, who can withdraw, and whether any LINK is locked or burned. Check 2029-01-31.
- **Releases stay at or below 70M LINK a year** and the last LINK is released by about Q1 2030 (onchain; 233.15M remaining on 2026-11-17). Check every quarterly review.

## 13. Strongest counter-argument

Chainlink may be a great network attached to a mediocre token. Independent data shows about 61M USD a year in fees against an 8.25B USD market cap (about 135x fees), and the institutional wins that drive the story (DTCC, Swift, banks) are paid offchain to Chainlink Labs, a private company, on undisclosed terms. Customers do not need to hold LINK because Payment Abstraction lets them pay in stablecoins, staking rewards are funded by emissions rather than fees, and the Reserve buys about 1.5M LINK a quarter while Chainlink-controlled wallets release about 18-21M LINK a quarter, mostly to Binance. So the insiders are net sellers into the very demand the Reserve creates. In addition, the 1% market-share case is worth less than today's market cap at a 10x multiple. If tokenisation grows but Chainlink Labs keeps capturing the value as company revenue, the network can win while LINK holders are diluted. That is a fundamental risk, not a price risk.

## Sources

- [CoinGecko API - Chainlink coin data](https://api.coingecko.com/api/v3/coins/chainlink) - read on 2026-11-07
- [Chainlink Quarterly Review: Q1, 2026](https://chain.link/blog/quarterly-review-q1-2026) - read on 2026-11-07
- [Chainlink Quarterly Review: Q2, 2026](https://chain.link/blog/quarterly-review-q2-2026) - read on 2026-11-07
- [Chainlink Quarterly Review: Q3, 2026](https://chain.link/blog/quarterly-review-q3-2026) - read on 2026-11-07
- [Link:NYC Recap 2026](https://chain.link/blog/link-nyc-recap-2026) - read on 2026-11-07
- [Chainlink staking economics page](https://chain.link/economics/staking) - read on 2026-11-07
- [The Block - Chainlink launches strategic LINK reserve (2025-08-07)](https://www.theblock.co/post/365988/chainlink-strategic-link-reserve) - read on 2026-11-07
- [Hokanews - Chainlink reserve surpasses 6 million (2026-10-03)](https://www.hokanews.com/2026/10/chainlink-reserve-surpasses-6-million.html) - read on 2026-11-07
- [Coinedition - Chainlink November 2026, Chainlink 24/7 and Hanwha (2026-11-04)](https://coinedition.com/chainlink-price-prediction-november-2026-will-link-recover-in-november-after-chainlink-24-7-launches/) - read on 2026-11-07 (facts only, price content ignored)
- [DTCC - DTCC collaborates with Chainlink to advance 24/7 collateral management (2026-05-12)](https://www.dtcc.com/news/2026/may/12/dtcc-collaborates-with-chainlink-to-advance-24-7-collateral-management) - read on 2026-11-07
- [GitHub API - smartcontractkit/chainlink participation stats](https://api.github.com/repos/smartcontractkit/chainlink/stats/participation) - read on 2026-11-07
- [GitHub API - smartcontractkit/chainlink repository and commits](https://api.github.com/repos/smartcontractkit/chainlink) - read on 2026-11-07
- [GitHub API - smartcontractkit organisation](https://api.github.com/orgs/smartcontractkit) - read on 2026-11-07
- [DefiLlama - LINK token page, monthly fees and revenue](https://defillama.com/token/link) - read via search on 2026-11-07 (direct page load returned HTTP 403)
- [DefiLlama - Chainlink unlocks](https://defillama.com/unlocks/chainlink) - read via search on 2026-11-07 (direct page load returned HTTP 403)
- [Intellectia - Chainlink Q3 2026 fees citing Motley Fool (2026-10-10/11)](https://intellectia.ai/news/etf/chainlink-token-expected-to-soar-2400) - read on 2026-11-07
- [Bankless Times - Chainlink revenue via Token Terminal (2026-01-30)](https://www.banklesstimes.com/articles/2026/01/30/chainlink-price-slips-despite-strong-revenue-signals/) - read on 2026-11-07
- [Rallies.ai - quarterly unlock and Binance flows (April 2026)](https://rallies.ai/news/chainlink-link-climbs-as-quarterly-token-unlock-and-binance-flows-dominate-tape) - read on 2026-11-07
- [Rallies.ai - 165M USD quarterly LINK unlock (June 2026)](https://rallies.ai/news/chainlink-drops-as-165m-quarterly-link-unlock-drives-large-binance-inflows) - read on 2026-11-07
- [Everstake - Chainlink staking guide (May 2026)](https://everstake.one/resources/blog/chainlink-staking-multi-chain-guide) - read on 2026-11-07
- [crypto.news - Chainlink CCIP draws 4B USD from LayerZero exodus (May 2026)](https://crypto.news/chainlink-ccip-draws-4b-from-layerzero-exodus/) - read on 2026-11-07
- [crypto.news - CCIP stack drives 110B USD in value secured](https://crypto.news/chainlinks-ccip-stack-drives-110b-in-value-secured) - read on 2026-11-07
- [blockeden.xyz - Oracle wars: Chainlink, Pyth, RedStone (2026-01-19)](https://blockeden.xyz/blog/2026/01/19/blockchain-oracle-wars-chainlink-pyth-redstone-defi-infrastructure/) - read on 2026-11-07
- [blockeden.xyz - Cross-chain interoperability wars (2026-01-26)](https://blockeden.xyz/blog/2026/01/26/cross-chain-interoperability-wars-layerzero-wormhole-ccip-axelar/) - read on 2026-11-07
- [CoinStats - Pyth Network analysis (October 2026)](https://coinstats.app/ai/a/investment-analysis-pyth-network) - read on 2026-11-07
- [FOW - Market data spend hits 49.2B USD (Burton-Taylor)](https://www.fow.com/insights/market-data-spend-hits-usd49-2bn-as-ai-volatility-and-algos-drive-growth) - read on 2026-11-07
- [WatersTechnology - Data industry spend hits 50B USD (BCG Expand)](https://waterstechnology.com/data-management/7953031/data-industry-spend-hits-50b-for-first-time-in-new-report) - read on 2026-11-07
- [SEC press release 2026-30 - SEC clarifies application of federal securities laws to crypto assets (2026-03-17)](https://www.sec.gov/newsroom/press-releases/2026-30-sec-clarifies-application-federal-securities-laws-crypto-assets) - read on 2026-11-07
- [Croke Fairchild - SEC/CFTC joint interpretation client alert (March 2026)](https://crokefairchild.com/2026/03/client-alert-sec-cftc-joint-interpretation-on-crypto-asset-classification) - read on 2026-11-07
- [Federal Reserve FOMC statement (2026-10-28)](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm) - read on 2026-11-07
- [Admiral Markets - FOMC October 2026](https://admiralmarkets.com/analytics/traders-blog/fomc-october-2026-fed-holds-rates) - read on 2026-11-07
- [The Week - Binance breach (2026-10-30)](https://www.theweek.in/news/biz-tech/2026/10/30/binance-breach-did-compromised-engineers-laptop-lead-to-dollar63-billion-crypto-heist.html) - read on 2026-11-07
- [Wikipedia - Chainlink (blockchain)](https://en.wikipedia.org/wiki/Chainlink_(blockchain)) - read on 2026-11-07
- `projects/LINK/inputs.md` (portfolio manager notes, context only) - read on 2026-11-07
- `projects/LINK/tokenomics.md` (onchain supply, Reserve and staking data) - written on 2026-11-17
- [Chainlink - Circulating supply page](https://chain.link/circulating-supply) - read on 2026-11-17
- [Chainlink - Introducing the Chainlink Reserve (2025-08-07)](https://chain.link/blog/chainlink-reserve-strategic-link-reserve) - read on 2026-11-17

# Valuation frameworks for a chain (SUI) and an oracle (LINK): what exists and what has been right

- **Date:** 2026-11-28
- **Question from the portfolio manager:** Research past frameworks for valuing a blockchain aimed at the agentic economy (SUI) and an oracle (LINK) with its tokenomics. Report on all of them and say which has been more "correct" over time.
- **Status:** Research note, not a recommendation. Supports `projects/SUI/thesis.md` (2026-11-09), `projects/LINK/thesis.md` (2026-11-07) and `projects/LINK/tokenomics.md` (2026-11-17).
- **Format note:** No template in `templates/` covers a framework study, so this is a free-form note, like the LINK tokenomics note.
- **Data:** Tests are in `research/valuation_frameworks/test_frameworks.py`, output in `results.txt`. Monthly LINK and SUI price and fees come from `research/growth_compare/output/*_monthly.csv` (CoinGecko, DefiLlama, built 2026-11-18). BTC price and total DeFi TVL from the same cache. Sui TVL, Sui DEX volume and Sui stablecoin supply fetched from the DefiLlama free API on 2026-11-28. Months are month-end values; the partial month is dropped, so the tests end 2026-09.

## 0. Summary

1. Ten frameworks have been used on tokens like these since 2016. They fall into four families: **how much money must sit in the token** (equation of exchange, velocity), **how big the network is** (Metcalfe, NVT, usage share, value secured), **what cash reaches the holder** (price to fees, REV, DCF, Visa-style take rate) and **what the market will pay for a story or a reserve asset** (fat protocols, monetary premium). Two lenses sit outside: liquidity (BTC and rates) and supply (unlocks).
2. **No framework has predicted prices.** None of the published frameworks has a clean out-of-sample record, and the earlier fund's own backtests found "not established" for cheapness on revenue (`research/prior-evidence.md`, BT11).
3. **What has explained prices best, in the fund's own data:**
   - **Liquidity explains the most month to month.** BTC's monthly move explains 42% of LINK's monthly move (2019-01 to 2026-09, beta 1.11) and 29% of SUI's (2023-05 to 2026-09, beta 1.14) (script output).
   - **Usage share explains the level, and adds to BTC.** LINK's FDV has stayed between 0.12x and 0.21x total DeFi TVL since mid-2022, after falling from 7.0x in 2019. SUI's FDV has stayed between 13x and 23x Sui TVL since January 2025, after starting at 523x in May 2023. Adding usage to BTC lifts the explained share of monthly moves from 42% to 53% for LINK and from 29% to 50% for SUI (script output).
4. **Cash-flow frameworks never explained the level, but their warning was right.** LINK trades at about 233x trailing fees and SUI at about 3,290x (FDV, 2026-09, script output). A cash-flow value at any sane multiple is a small fraction of either price. The frameworks still called the direction of 2025-2026: the chain with almost no fees (SUI) fell harder than the one with growing fees (LINK).
5. **The oldest warning matters most for the agentic thesis.** The velocity problem (Samani, 2017) said payment tokens get bypassed. That has happened in both cases. Chainlink lets users pay in any token and converts later (Payment Abstraction). Sui made stablecoin transfers free (2026-05-20). More than 99% of x402 agent payment value on Base settles in USDC (Galaxy and Fireblocks summaries, via search 2026-11-28). In the fund's data, Sui stablecoin supply has almost no link to SUI's price (monthly change correlation 0.11).

**Answer (opinion):** over time, the most "correct" framework has been **usage share: value as a steady fraction of what the network carries** (DeFi TVL for LINK, chain TVL for SUI), read together with **liquidity**. It is the only lens that held a stable ratio for several years for both tokens. It is descriptive, not predictive, and it has a weakness: TVL is priced in crypto, so it partly measures the same liquidity. For an agentic-economy chain, the agent payment volume frameworks are too young to have any record, and the evidence so far says payment volume does not reach the token.

## 1. The frameworks

Each entry: who proposed it and when, what it counts, what it says about SUI and LINK today, and its track record. Facts carry sources; verdicts are opinions.

### 1.1 Equation of exchange (MV = PQ) and the velocity problem

- **Origin:** Chris Burniske, "Cryptoasset Valuations" (Medium, 2017) and the book "Cryptoassets" (2017). The velocity critique: Kyle Samani, Multicoin (CoinDesk, 2017), also Vitalik Buterin and others (freeCodeCamp summary, via search 2026-11-28).
- **What it counts:** the money that must sit in the token to support the network's economy. Value = yearly payments through the network (PQ) divided by how many times a token changes hands a year (V). Price is that value divided by supply.
- **SUI:** PQ is gas paid in SUI, about 2.4M USD in the last 365 days (DefiLlama, growth_compare 2026-11-18). Payments in stablecoins do not count, because they never touch SUI. At any velocity above 1 the implied value is under 3M USD. Market cap is 2.95B USD (CoinGecko, 2026-11-18).
- **LINK:** PQ is fees paid in LINK. Since Payment Abstraction (2025), users pay in their own token and Chainlink converts it to LINK afterwards (`projects/LINK/tokenomics.md` section 3). The LINK leg is about 50-65M USD a year of conversion. At V = 5 to 20, the implied value is 3-13M USD.
- **Track record:** as a price model, wrong. It has implied values near zero for every utility token since 2017 while they traded in the billions. As a warning, right: high velocity tokens leak value, and both projects later designed the token out of the payment path. A 2024 refinement (Kampakis and Yuan, arXiv 2403.04914) notes the model only applies to tokens used as a medium of exchange.

### 1.2 Metcalfe's law (value grows with users squared)

- **Origin:** Bob Metcalfe on telecom networks (1980s). Applied to Bitcoin by Timothy Peterson (2018, R-squared 85% on wallets, later revised through 2019 with periods excluded for "manipulation") and to Bitcoin, Ethereum and Dash by Ken Alabi (2017) (Wikipedia and paper summaries, via search 2026-11-28).
- **What it counts:** active users or addresses.
- **SUI:** address counts on fast L1s are inflated by bots and airdrop farming, and free transactions make that cheaper. Not tested here: the fund has no clean user series for Sui (not enough data).
- **LINK:** the users are applications, not wallets. No reliable user series (not enough data).
- **Track record:** good in-sample fit for Bitcoin; a UNC Charlotte thesis found it could not explain Ether over time (Juhl, via search 2026-11-28); Civitarese rejected it for Bitcoin with a cointegration test. Opinion: describes, does not predict, and depends on a user count the market cannot easily fake. Neither SUI nor LINK has one.

### 1.3 NVT: network value to transactions

- **Origin:** Willy Woo (2017), with Dmitry Kalichkin's 90-day version, "NVT Signal" (2018).
- **What it counts:** market cap divided by onchain transfer volume, like a price to sales ratio for a currency.
- **SUI:** transfer volume is dominated by stablecoins and DEX trading. Stablecoin transfers are free since 2026-05-20, so volume no longer links to the token.
- **LINK:** LINK transfer volume is mostly exchange trading and the 70M LINK a year of releases, not oracle use. The ratio would measure speculation.
- **Track record:** Kalichkin's own critique was that the original NVT "neither predicts nor coincides" with bubbles; Glassnode says it tracks trends but "lacks precision" (Glassnode docs, via search 2026-11-28). Woo said it weakened as volume moved offchain. Opinion: built for Bitcoin, not useful for either token here.

### 1.4 Fat protocols

- **Origin:** Joel Monegro, Union Square Ventures, August 2016.
- **What it says:** in crypto, the shared base layer captures more value than the apps on top, the opposite of the web.
- **SUI:** this is the implicit case for any L1: apps on Sui (56.6M USD of app fees in the last 365 days) are worth less than the chain (DefiLlama, 2026-11-18). It holds on market caps.
- **LINK:** Chainlink is middleware, not a base layer, so the thesis says little.
- **Track record:** right on market caps for 2017-2024: L1 tokens hold most of crypto's value. Wrong on cash: SUI's apps earn about 23x what the chain earns (56.6M vs 2.4M USD, DefiLlama). Since about 2022, critics argue for "fat apps" (Messy Problems; Pheasant Network; via search 2026-11-28). Opinion: describes where the market puts value, not where cash goes.

### 1.5 Monetary premium (store-of-value L1)

- **Origin:** Bitcoin's "digital gold" argument; extended to smart contract chains (ETH as "ultrasound money", 2021; Multicoin and others on SOL; Delphi Digital, "Valuing Layer 1s: Memes, Money, or More?").
- **What it counts:** the value people pay to hold the token as money, collateral or a reserve, on top of any cash flow. Measured indirectly as market cap over fees: BTC about 1,400x, SOL about 250x, ETH about 105x in one undated estimate (ChainScore Labs, via search 2026-11-28).
- **SUI:** at 3,290x FDV to fees (2026-09), almost all of SUI's value is premium. The premium peaked at 52.4B USD FDV on 2025-01-05 and is down 86% since (growth_compare, 2026-11-18).
- **LINK:** LINK is not money and is rarely used as collateral, so the premium is speculative, not monetary.
- **Track record:** the best descriptive fit for L1 valuations in bull markets (opinion). Blockworks calls it the explanation left "once fees look weak" (Blockworks, via search 2026-11-28). It fails in downturns and concentrates in one or two assets: the premium held up for BTC and ETH, not for most others. It cannot be checked in advance, which makes it a story, not a framework.

### 1.6 Price to fees, price to revenue, REV

- **Origin:** Token Terminal (from 2020) popularised price to fees and price to revenue; Blockworks Research's REV (2024) adds priority fees and MEV tips to base fees for L1s.
- **What it counts:** cash users pay, and the part that reaches holders.
- **SUI:** FDV 3,290x trailing fees (2026-09). Implied value at 100x fees: 0.35B USD vs 11.5B FDV at 2026-09 (script output). DefiLlama counts almost no holder revenue (memory note, fund-tooling).
- **LINK:** FDV 233x trailing fees at 2026-09, the first month with a clean 365-day window after the 2025-08 coverage break. Implied value at 100x fees: 6.3B USD vs 14.6B FDV at 2026-09 (script output). Earlier months are not comparable: DefiLlama fees jump about 15x in 2025-08 when the Reserve launched (coverage break flagged by `tools/growth_compare.py`).
- **Track record:** has never explained price levels for either token. Cheapness did not reliably predict returns in the earlier fund's backtest: it worked 2025-10 to 2026-07 and reversed 2023-04 to 2024-06 (BT11). Artemis reports a fee-based factor working since 2022, but with no out-of-sample test (vendor research, via search 2026-11-28). In the fund's data, SUI months in the cheaper half of its own price-to-fees history beat the dearer half by 0.42 log points over the next 6 months relative to BTC. That is 11 overlapping months, so it is not evidence. LINK has too few clean months to test.
- Opinion: REV was designed to show that L1 fees are bigger than base fees suggest; for SUI it does not change the answer, because priority fees and MEV on Sui are small next to a 3B USD market cap (not measured here: not enough data).

### 1.7 Discounted cash flow and staking yield

- **Origin:** applied to tokens by many funds (e.g. Placeholder and Multicoin writing in 2018-2021); stakers are treated as owners receiving fees net of issuance.
- **What it counts:** future fees to stakers minus dilution, discounted.
- **SUI:** about 72-75% of supply is staked (Coinbase, Stacky.fi, read 2026-11-09, SUI thesis). Staking rewards are mostly new issuance, not fees, so the real cash yield is near zero.
- **LINK:** staking emits about 2.03M LINK a year funded by Chainlink, not by fees; fee-funded staking is not live (`projects/LINK/tokenomics.md` section 0).
- **Track record:** in both cases there is no cash stream to discount yet, so a DCF is only an assumption about the future (opinion). It is the right frame once fee-funded staking exists.

### 1.8 Value secured and cost of corruption (oracle specific)

- **Origin:** Chainlink 2.0 whitepaper (2021) and super-linear staking: oracle security should cost more to attack than an attacker could steal. Analysts and Chainlink marketing use Total Value Secured (TVS) as the size of the business.
- **What it counts:** value that depends on Chainlink's data. Implied rule: the stake that secures it should grow with it.
- **LINK:** TVS is reported from about 11B to over 110B USD depending on tracker and date (DefiLlama, crypto.news, May 2026, via search 2026-11-28), so it is not a clean input. Only 42.57M LINK is staked (`projects/LINK/tokenomics.md`), about 390M USD at 9.23 USD, against tens of billions secured. Security is mostly enforced by node reputation and contracts, not by stake.
- **Track record:** Coinbase noted in 2022 that TVS growth was not matched by LINK's price (CoinDesk, 2022-03-18, via search 2026-11-28). The fund's proxy test (total DeFi TVL) agrees for the early years and disagrees since: see section 2.2. Cost of corruption is a security test, not a valuation: it sets a floor for stake, not a price (opinion).

### 1.9 Traditional comparable and market share (the mandate's method)

- **Origin:** mandate section 4. Value = share of a real industry's revenue pool times that industry's multiple.
- **SUI:** 1% of Visa's 45.9B USD net revenue at 14x is 6.4B USD, 2.1x the market cap at the time (SUI thesis, section 6).
- **LINK:** the thesis compares with market data and infrastructure (`projects/LINK/thesis.md`).
- **Track record:** no record yet. It sizes the outcome; it says nothing about when or whether the share is reached (opinion).

### 1.10 Agent payment volume and take rate (agentic economy specific)

- **Origin:** 2025-2026 research on x402 and agent commerce (Galaxy, Fireblocks, BeInCrypto, via search 2026-11-28). No standard framework exists.
- **What it counts:** agent payment volume times the share the chain or token keeps.
- **Data:** about 196M lifetime x402 transactions across 12 chains settling about 42M USD by 2026-11-01 (Fireblocks, via search). Allium: agent payments doubled to 68.3M in Q3 2026 while value fell to 3.7M USD, about 5 cents each. Token Terminal: monthly agent payment value fell 94.5%, from 29M USD (2025-11) to 1.59M USD (2026-10). TRM Labs: only a single-digit percentage is real agent commerce (all via Crypto Briefing summary, search 2026-11-28).
- **SUI:** payments run in stablecoins and stablecoin transfers are free, so the take rate to SUI is close to zero by design.
- **Track record:** none. Opinion: the market is too small to value and the first data say value accrues to the stablecoin and the app, not the chain's token.

### Outside lenses

- **Liquidity (mandate belief 1):** crypto prices follow global liquidity and rates in the short and medium term. Tested in section 2.1.
- **Supply and unlocks:** not a valuation, but every framework above divides by supply. LINK releases 70M LINK a year while the Reserve absorbs about 5.8M (`projects/LINK/tokenomics.md`). The mandate treats large insider unlocks as a hard disqualifier. Not tested here.

## 2. Tests on the fund's own data

Script: `research/valuation_frameworks/test_frameworks.py`. Monthly log changes, FDV (price times max supply). These are in-sample fits on short histories. A fit is not a forecast.

### 2.1 Liquidity lens

| Token | Months | Correlation of monthly returns with BTC | Share explained (R-squared) | Beta |
| --- | --- | --- | --- | --- |
| LINK | 2019-01 to 2026-09 (93) | 0.65 | 0.42 | 1.11 |
| SUI | 2023-05 to 2026-09 (41) | 0.54 | 0.29 | 1.14 |

Reading: BTC is the single biggest driver of both, and both move a little more than BTC. Most of each month's move is still not explained by BTC.

### 2.2 Usage share lens

| Token | Usage measure | Correlation of monthly changes with FDV | Level correlation | BTC alone R-squared | BTC plus usage R-squared |
| --- | --- | --- | --- | --- | --- |
| LINK | Total DeFi TVL (proxy for what oracles secure) | 0.66 | 0.86 | 0.42 | 0.53 |
| SUI | Sui TVL | 0.66 | 0.76 | 0.29 | 0.50 |
| SUI | Sui DEX volume | 0.55 | 0.85 | - | - |
| SUI | Sui stablecoin supply | 0.11 | 0.22 | - | - |

LINK FDV as a multiple of total DeFi TVL (script output):

| Month | LINK FDV | DeFi TVL | FDV / TVL |
| --- | --- | --- | --- |
| 2019-06 | 3.8B | 1B | 7.00 |
| 2020-08 | 16.5B | 8B | 2.00 |
| 2021-05 | 27.2B | 83B | 0.33 |
| 2022-06 | 6.2B | 52B | 0.12 |
| 2023-06 | 6.3B | 44B | 0.14 |
| 2024-03 | 18.9B | 91B | 0.21 |
| 2025-01 | 24.5B | 120B | 0.20 |
| 2026-10 | 11.4B | 82B | 0.14 |

SUI FDV as a multiple of Sui TVL (script output):

| Month | SUI FDV | Sui TVL | FDV / TVL | Sui stablecoins |
| --- | --- | --- | --- | --- |
| 2023-05 | 9.8B | 0.02B | about 520 | 0.00B |
| 2024-01 | 15.2B | 0.44B | 35 | 0.01B |
| 2025-01 | 41.2B | 1.76B | 23 | 0.47B |
| 2025-06 | 29.0B | 1.76B | 16 | 1.03B |
| 2026-01 | 12.7B | 0.79B | 16 | 0.50B |
| 2026-10 | 9.0B | 0.47B | 19 | 0.45B |

Reading:
- Both tokens started priced for the future (LINK at 7x the whole of DeFi, SUI at 520x its own TVL) and compressed to a band once usage arrived. Anyone valuing LINK in 2019-2020 by "TVS will grow 50x" was right about TVS and wrong about the token: TVL grew about 80x, the ratio fell about 50x, and the price rose only about 3x.
- Since mid-2022 for LINK and since early 2025 for SUI, the ratio has been steady. Price changes since then are mostly changes in what the network carries.
- The payments metric the agentic thesis depends on, Sui stablecoin supply, has almost no relation to SUI's price.

### 2.3 Cash-flow lens

| Token | FDV / trailing 365-day fees (2026-09) | Range in clean data | Implied value at 100x fees |
| --- | --- | --- | --- |
| LINK | 233x | only one clean month (break in 2025-08) | 6.3B USD vs 14.6B FDV |
| SUI | 3,290x | 1,000x to 3,290x (2025-05 to 2026-09) | 0.35B USD vs 11.5B FDV |

Reading: fees did not explain either price. For SUI the multiple rose while the price fell, because fees fell faster (-81% like for like, growth_compare 2026-11-18).

## 3. Verdict: which framework has been more correct

Opinion, from the evidence above.

| Framework | Explained price levels? | Predicted returns? | Its warning came true? | For SUI | For LINK |
| --- | --- | --- | --- | --- | --- |
| Equation of exchange and velocity | No | No | Yes: tokens were designed out of payments | Implies under 3M USD | Implies under 15M USD |
| Metcalfe | Bitcoin only | No | - | Not enough data | Not enough data |
| NVT | No | No (lags) | - | Not useful | Not useful |
| Fat protocols | Yes for market caps, no for cash | No | Partly: apps out-earn chains | Chain worth more than apps, earns less | Little to say |
| Monetary premium | Yes in bull markets | No | Yes: premium collapses outside the top assets | Explains the 2025 peak and the fall | Not applicable |
| Price to fees, REV | No | Not established (BT11) | Yes in 2025-2026 | 3,290x | 233x |
| DCF and staking yield | No | No | - | No fee cash to stakers | No fee cash to stakers |
| Value secured, cost of corruption | No before 2022, yes after (as a ratio) | No | Yes: TVS grew faster than the token | - | Steady 0.12-0.21x DeFi TVL since 2022 |
| TradFi comparable | Not tested | Not tested | - | 1% of Visa = 2.1x | See thesis |
| Agent payment take rate | Too young | Too young | Early data: value goes to stablecoins | Near zero to SUI | Not applicable |
| Liquidity (BTC) | Partly | Partly, short term | Yes | 29% of monthly moves | 42% of monthly moves |

1. **Most correct over time: usage share plus liquidity.** It is the only lens with a stable ratio across years for both tokens, and it adds explanatory power on top of BTC.
2. **Most correct about the future: the velocity problem.** In 2017 it said value would not flow to tokens used only to pay. Nine years later both projects route payments around their token, and the agentic economy settles in USDC.
3. **Most popular and least tested: monetary premium and TVS-to-the-moon.** Both explain a rally after it happens and neither said when it would end.
4. **Cash-flow lenses are a discipline check, not a timer**, as BT11 already found.

What this means for the two theses (opinion, not a recommendation):
- **SUI:** the frameworks that worked say SUI's price follows Sui TVL and DEX activity, both down about 70-90% from their 2025 highs (section 2.2). Agent payments, the thesis's core, do not show up in the price or in fees. A SUI case built on the agentic economy needs a reason that agent demand reaches the token (staking, collateral, gas) before any payment volume framework can apply.
- **LINK:** LINK has priced like a fixed share of DeFi for four years. A LINK case built on tokenization and agents needs TVS outside DeFi (banks, funds, CCIP) to grow, and the Reserve and fee-funded staking to make cash reach the token, so that the share rises instead of staying flat.

## 4. Strongest counter-argument

The usage share result may be an illusion. TVL is counted in crypto prices: when ETH and SOL rise, TVL rises, so FDV over TVL is partly one crypto price divided by another, and a "stable ratio" would appear even if usage did nothing. Section 2.2 shows usage adds 0.10 (LINK) to 0.21 (SUI) of explained variance beyond BTC, but altcoin moves beyond BTC are also correlated with each other, which this test does not remove. The samples are short (93 and 41 months), the tests are in-sample, and the LINK cash-flow history has only one clean month. A fair conclusion is that usage share describes how these tokens have been priced, not that it will hold. A cleaner test would divide by TVL in constant token amounts or use usage measures not priced in crypto (stablecoin volume, oracle calls). For Sui, stablecoin supply is such a measure, and it did not track SUI's price.

## 5. Gaps

- No reliable user or address series for either network (Metcalfe untested).
- Chainlink TVS history is behind a paid DefiLlama endpoint; total DeFi TVL is a proxy.
- LINK fee history before 2025-08 is not comparable with after.
- No test of supply and unlocks against price.
- No out-of-sample test of any framework; the earlier fund's BT9 and BT11 remain the best out-of-sample evidence.

## Sources

- [Burniske, Cryptoasset Valuations](https://medium.com/@cburniske/cryptoasset-valuations-ac83479ffca7) - via search summary, read on 2026-11-28
- [freeCodeCamp, the single biggest problem with token models](https://www.freecodecamp.org/news/single-biggest-problem-with-token-models-part-2-52c0eca2115c/) - via search summary, read on 2026-11-28
- [Kampakis and Yuan, Improving the Equation of Exchange (arXiv 2403.04914)](https://arxiv.org/pdf/2403.04914) - via search summary, read on 2026-11-28
- [Metcalfe's law, Wikipedia](https://en.wikipedia.org/wiki/Metcalfe%27s_law) - via search summary, read on 2026-11-28
- [Juhl, UNC Charlotte thesis on Metcalfe and Ether](https://ninercommons.charlotte.edu/record/79/files/Juhl_uncc_0694N_11715.pdf) - via search summary, read on 2026-11-28
- [Kalichkin, Rethinking NVT](https://medium.com/cryptolab/https-medium-com-kalichkin-rethinking-nvt-ratio-2cf810df0ab0) - via search summary, read on 2026-11-28
- [Glassnode, NVT Signal](https://docs.glassnode.com/guides-and-tutorials/metric-guides/nvt/nvt-signal) - via search summary, read on 2026-11-28
- [Messy Problems, Cracks in the Fat Protocol Theory](https://messyproblems.substack.com/p/cracks-in-the-fat-protocol-theory) - via search summary, read on 2026-11-28
- [Blockworks, Valuing blockchains: the great REV debate](https://blockworks.co/news/valuing-blockchains-rev-debate) - via search summary, read on 2026-11-28
- [Blockworks, Crypto's enduring mystery: why L1 blockchains have value](https://blockworks.co/newsletter/daily/issue/post_bd397625-7256-4e8a-97cc-56a0778861b2) - via search summary, read on 2026-11-28
- [ChainScore Labs, L1s as reserve assets](https://www.chainscorelabs.com/blog/history-of-money-and-the-crypto-thesis/fiat-systems-and-crypto-hedge/why-layer-1-blockchains-are-the-new-reserve-assets) - via search summary, undated, read on 2026-11-28
- [Delphi Digital, Valuing Layer 1s: Memes, Money, or More?](https://members.delphidigital.io/reports/valuing-layer-1s-memes-money-or-more) - title only (paywalled), read on 2026-11-28
- [Artemis, Crypto factor model: Fundamentals 1](https://research.artemisanalytics.com/p/crypto-factor-model-analysis-launching) - via search summary, read on 2026-11-28
- [Chainlink, Super-linear staking in Chainlink 2.0](https://chain.link/blog/explicit-staking-in-chainlink-2-0) - via search summary, read on 2026-11-28
- [CoinDesk, Chainlink TVS expansion not matched by LINK](https://dev.coindesk.com/es/markets/2022/03/18/chainlink-total-value-secured-expansion-isnt-matched-by-link-tokens-growth) - via search summary, read on 2026-11-28
- [crypto.news, CCIP drives 110B in value secured](https://crypto.news/chainlinks-ccip-stack-drives-110b-in-value-secured) - via search summary, read on 2026-11-28
- [Galaxy, x402 and AI agent payments](https://www.galaxy.com/insights/research/x402-ai-agents-crypto-payments) - via search summary, read on 2026-11-28
- [Crypto Briefing, AI agent payment value drops 94%](https://cryptobriefing.com/ai-agent-payment-value-drops-94-percent/) - via search summary, read on 2026-11-28
- [DefiLlama API: Sui TVL, DEX volume, stablecoins](https://api.llama.fi/v2/historicalChainTvl/Sui) - fetched 2026-11-28, saved in `research/valuation_frameworks/data/`

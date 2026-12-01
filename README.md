# Crypto Research Fund

A research system for my own crypto investing, built with Claude agents since August 2026. Its job is to follow my investment rules and show me where to look. The agents research, score and argue; I decide.

## How it got here

1. **Trading on charts.** I started by trading on technical analysis with no risk limits, and lost money.
2. **A quant engine.** My first build was a 7-layer engine: market data, scoring of the top 150 coins, AI-written analyst notes, a portfolio optimizer, risk limits and a Streamlit terminal where every trade needed my approval.
3. **Testing my own ideas.** I backtested what I believed. Most of it failed: support levels did no better than chance, and buying tokens that look cheap on revenue was not proven. Low volatility was the one signal that held up in every period since 2019. The studies are in [`research/backtests/`](research/backtests/) and summarised in [`research/prior-evidence.md`](research/prior-evidence.md).
4. **Rebuilt around what survived.** This repo is the current version: fundamentals first, and every thesis attacked by a second agent before I act on it.

## How it works

- [`mandate.md`](mandate.md) - the fund's philosophy, universe, and the six tests a project must pass to count as creating value. Frozen until 2027-05-19 so I can't change the rules after a bad week.
- `/analyze <TOKEN>` runs the **analyst** agent ([`.claude/agents/analyst.md`](.claude/agents/analyst.md)), which writes `projects/<TOKEN>/thesis.md` from [`templates/thesis.md`](templates/thesis.md). Every fact carries a source and a date.
- `/red-team <TOKEN>` runs the **red-team** agent, which argues against the thesis and re-scores it.
- I read both and decide. Each thesis adds dated, checkable milestones; [`tools/check_milestones.py`](tools/check_milestones.py) lists the ones that have come due.

Example: [`projects/LINK/`](projects/LINK/) - the red team cut the thesis score from 4.0 to 3.67.

## Tools

- [`tools/token_model.py`](tools/token_model.py) - simulates 20,000 ten-year paths to show which assumptions a token's price needs.
- [`tools/growth_compare.py`](tools/growth_compare.py) - compares token growth with Microsoft and Alphabet using SEC filings, and flags breaks in the data.
- [`research/valuation_frameworks/`](research/valuation_frameworks/) - tests liquidity, usage and cash-flow lenses on LINK and SUI.

## Note

Research only, not investment advice. My own positions, amounts and decision log are kept private and are not in this repo.

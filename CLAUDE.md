# Crypto Research Fund

This is a pure research project. Agents research, score and rank crypto projects. The portfolio manager (Konstantin) decides what to buy, how much and when.

## Before any task

1. Read `mandate.md`. It is the fund's philosophy and overrides any default habit.
2. Use the templates in `templates/`. Never invent a new format.

## Pipeline

1. `/analyze <TOKEN>` runs the **analyst** agent. Output: `projects/<TOKEN>/thesis.md`.
2. `/red-team <TOKEN>` runs the **red-team** agent. Output: `projects/<TOKEN>/redteam.md`.
3. The portfolio manager reads both, writes `projects/<TOKEN>/plan.md` (format: `templates/plan.md`) before any buy or add, and records the decision in `decisions/log.md`.
4. Every thesis adds 3-5 dated, checkable milestones to `decisions/milestones.md` (no probabilities). `python tools/check_milestones.py` lists the ones that have come due.

Later stages (not built yet): scout, macro, monitor.

## Where things live

- `mandate.md` - philosophy, universe, definition of value, decision rules.
- `templates/` - thesis, red team, screen and monthly macro formats.
- `macro/YYYY-MM.md` - monthly macro and liquidity page (format: `templates/macro.md`). Context only, never evidence for a thesis. Theses take their liquidity paragraph from the latest page.
- `projects/<TOKEN>/` - one folder per project. `inputs.md` holds the portfolio manager's own notes and chart levels; read it, never overwrite it.
- `decisions/log.md` - decisions, written by the portfolio manager.
- `projects/<TOKEN>/plan.md` - the position plan: amount, buy zones with cash reserved, downside, upside, exit. Agents may pre-fill facts; amounts, zones and exits are the portfolio manager's.
- `decisions/milestones.md` - the milestone checklist: what each thesis says should happen, and by when. `decisions/milestone_status.md` is generated from it.
- `decisions/proposed-changes.md` - ideas for changing the mandate or the system while the mandate is frozen.
- `decisions/scorecard.md` - the monthly progress scorecard.
- `research/prior-evidence.md` - what the earlier fund's backtests proved, with paths to the studies.
- `tools/` - data and valuation scripts (`growth_compare.py`, `token_model.py` with `model_inputs.json`, `fetch_old_filings.py`, `check_milestones.py`).

## Ground rules

- Facts carry a source and a date. Opinions are labelled as opinions.
- "Not enough data" beats a guess.
- Price action is context, never evidence for or against a thesis.
- Recommend, never decide. No sizing or timing calls.
- Do not use em dashes or en dashes in any file. Use a plain hyphen (-).
- The mandate is frozen until 2027-05-19. Do not edit it or propose a new system; log ideas in `decisions/proposed-changes.md`.
- Every row in `decisions/log.md` needs a reason and a "sell if" condition. When reading the log, flag any row missing either.
- No buy or add without a `plan.md`. If the portfolio manager asks about a buy with no plan, say so first.
- Before a growth figure is used, check the series for coverage breaks (a month more than 5x the three before it). `tools/growth_compare.py` does this.

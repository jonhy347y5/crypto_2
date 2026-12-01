"""Check the milestone checklist (decisions/milestones.md).

Lists milestones whose date has passed without a result, shows how many came true per token, and writes
decisions/milestone_status.md. No probabilities: a milestone either happened by its date or it did not.

Run:  python tools/check_milestones.py
"""

from __future__ import annotations

import datetime as dt
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "decisions" / "milestones.md"
OUT = ROOT / "decisions" / "milestone_status.md"


def read_rows(path: Path) -> list[dict]:
    rows, header = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            if cells and cells[0] == "ID":
                header = cells
            continue
        if set("".join(cells)) <= set("- "):
            continue
        rows.append(dict(zip(header, cells)))
    return rows


def result(text: str) -> bool | None:
    t = text.strip().lower()
    if t in ("yes", "y"):
        return True
    if t in ("no", "n"):
        return False
    return None


def main(ledger: Path = LEDGER, out: Path = OUT) -> str:
    today = dt.date.today()
    due, upcoming, done = [], [], defaultdict(list)
    for r in read_rows(ledger):
        by = r.get("By", "")
        date = dt.date.fromisoformat(by) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", by) else None
        res = result(r.get("Happened", ""))
        if res is not None:
            done[r.get("Token", "?")].append((r, res))
        elif date and date <= today:
            due.append(r)
        else:
            upcoming.append((date, r))

    lines = ["# Milestone status", "",
             f"Generated {today.isoformat()} by `tools/check_milestones.py` from `decisions/milestones.md`. "
             "Do not edit by hand.", "", "## Due: date passed, result not filled in", ""]
    lines += [f"- {r['ID']} ({r['By']}): {r['What should happen']} - settled by {r.get('Settled by', '')}"
              for r in due] or ["- none"]

    lines += ["", "## Results so far", ""]
    if done:
        lines += ["| Token | Checked | Happened | Missed | Missed milestones |", "| --- | --- | --- | --- | --- |"]
        for token, items in sorted(done.items()):
            hit = sum(1 for _, ok in items if ok)
            missed = [r["ID"] for r, ok in items if not ok]
            lines.append(f"| {token} | {len(items)} | {hit} | {len(missed)} | {', '.join(missed) or '-'} |")
        lines += ["", "A miss is not a sell signal by itself; it goes into the next thesis review."]
    else:
        lines.append("Nothing checked yet.")

    lines += ["", "## Coming up", ""]
    for date, r in sorted(upcoming, key=lambda x: (x[0] or dt.date.max)):
        lines.append(f"- {r['By']}: {r['ID']} {r['What should happen']}")
    if not upcoming:
        lines.append("- none")
    text = "\n".join(lines) + "\n"
    out.write_text(text, encoding="utf-8")
    print(text)
    return text


if __name__ == "__main__":
    main()

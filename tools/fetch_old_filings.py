"""Download pre-2009 10-K filings from SEC EDGAR and extract their "Selected Financial Data" text.

SEC's archive (www.sec.gov) only serves scripts that name a contact in the User-Agent header.
Set it yourself, in one of two ways (this script never stores or prints it):
  - environment variable SEC_CONTACT, e.g.  "Your Name you@example.com"
  - or a one-line file tools/sec_contact.txt with the same text

Run:  python tools/fetch_old_filings.py
Output: research/growth_compare/old_filings/<name>.txt, one excerpt per filing. The figures are then
transcribed into research/growth_compare/pre_xbrl_financials.csv with the filing URL on every row.
"""

from __future__ import annotations

import html
import os
import re
import sys
import time
from pathlib import Path

import requests

try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "growth_compare" / "old_filings"

FILINGS = {
    # name: (URL, what it covers)
    "msft_10k_fy2003": ("https://www.sec.gov/Archives/edgar/data/789019/000119312503045632/d10k.htm",
                        "Microsoft fiscal years 1999-2003"),
    "msft_10k_fy2008": ("https://www.sec.gov/Archives/edgar/data/789019/000119312508162768/d10k.htm",
                        "Microsoft fiscal years 2004-2008"),
    "goog_10k_fy2008": ("https://www.sec.gov/Archives/edgar/data/1288776/000119312509029448/d10k.htm",
                        "Google fiscal years 2004-2008"),
}


def contact() -> str:
    c = os.environ.get("SEC_CONTACT", "").strip()
    f = ROOT / "tools" / "sec_contact.txt"
    if not c and f.exists():
        c = f.read_text(encoding="utf-8").strip()
    if "@" not in c:
        sys.exit("Set SEC_CONTACT or create tools/sec_contact.txt with a name and email (see the docstring).")
    return c


def to_text(raw: str) -> str:
    t = re.sub(r"(?is)<(script|style).*?</\1>", " ", raw)
    t = re.sub(r"(?i)</(tr|p|div|br)>", "\n", t)
    t = re.sub(r"(?i)</t[dh]>", " | ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    t = re.sub(r"[ \t\xa0]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n", t)


def main() -> None:
    headers = {"User-Agent": f"crypto-research-script/1.0 {contact()}"}
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (url, covers) in FILINGS.items():
        r = requests.get(url, headers=headers, timeout=60)
        r.raise_for_status()
        if "Undeclared Automated Tool" in r.text[:2000]:
            sys.exit("SEC refused the request: check the contact text.")
        text = to_text(r.text)
        hits = [m.start() for m in re.finditer(r"(?i)selected (consolidated )?financial data", text)]
        # the first hit is usually the table of contents; keep every later hit's next 4,000 characters
        parts = [text[h:h + 4000] for h in hits[1:4]] or [text[:4000]]
        excerpt = f"Source: {url}\nCovers: {covers}\n\n" + "\n\n=====\n\n".join(parts)
        (OUT / f"{name}.txt").write_text(excerpt, encoding="utf-8")
        print(f"{name}: {len(hits)} matches, saved {OUT / (name + '.txt')}")
        time.sleep(0.5)


if __name__ == "__main__":
    main()

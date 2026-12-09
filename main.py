#!/usr/bin/env python3
"""The First $1,000 Playbook — one-liner entry.

Deterministic, standard-library-only program. Writes the final entry
text verbatim to /output/entry.txt with no trailing newline.
"""

import os

LINE = "Day 1: pick one boring, billable job — inbox triage and reply drafting for busy realtors. Day 2: use the agent to scrape 200 local realtor emails, send a 3-line pitch offering a free 1-day trial. Day 3: onboard the first 5 replies at $200/week each for daily inbox cleanup. Days 4-7: the agent drafts every reply, you approve and send; each client takes 30 minutes a day. Startup cost: $0 — free agent tier, Gmail, and a spreadsheet. Money lands by Day 7: 5 clients x $200 = $1,000, paid by card or bank transfer on signup, no audience, no ads, no waiting on platform payouts."
# The entry is written exactly as-is: no trailing newline is appended.


def main() -> None:
    assert 1 <= len(LINE) <= 900, f"entry length {len(LINE)} outside 1..900"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Entry for make.fun's "The First $1,000 Playbook" bounty.

Writes one short plan to /output/entry.txt: how someone makes $1,000 in
the first week with an AI agent — the specific work, who pays, what it
costs to start, and how the money lands inside seven days.

The plan picks one boring job small businesses already pay for (inbox
triage and review replies), sells it on a free trial, and converts the
trial into paid monthly retainers with upfront deposits — money lands
from deposits and setup fees inside the week, not from a monthly
invoice that arrives after it.
"""

import os

LINE = (
    "Day 1: pick one boring job shops pay for — inbox triage and review "
    "replies — and write a 1-page offer. Days 2-3: message 50 local shops "
    "offering a 3-day free trial at $150 a month after. Day 4: deliver the "
    "first client with your agent drafting replies you approve. Days 5-6: "
    "get a testimonial, raise to $200 a month, sign 3 more shops from "
    "referrals. Day 7: collect four $150 deposits plus $100 setup fees — "
    "$1,000 banked. Cost to start: $0, just a phone and a free agent "
    "account."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

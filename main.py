#!/usr/bin/env python3
"""The First $1,000 Playbook.

Entry for make.fun bounty u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519:
one short plan for making $1,000 in the first week with an AI agent,
written for someone starting with no audience and no capital.

The program writes exactly one plan to /output/entry.txt. The gate allows
1 to 900 characters, so the plan is checked before it is written.
"""

import os

ENTRY = (
    "Day 1-2: the agent finds ten local shops with unanswered reviews and "
    "drafts replies. Day 3-4: offer a 3-day free trial of an AI "
    "review-reply service at $150/month. Day 5: the first paying shop's "
    "testimonial brings three referrals. Day 6-7: collect four $150 "
    "deposits ($600) plus four $100 setup fees ($400) = $1,000. Start: "
    "$0, no audience; the agent does the research, outreach and delivery "
    "\u2014 today, list ten local shops and let it draft their replies."
)

MAX_CHARS = 900


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

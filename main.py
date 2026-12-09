#!/usr/bin/env python3
"""The First $1,000 Playbook (round 2) -- one plan, one line.

The plan: missed-call text-back for hair salons and dentists. The agent
finds shops that never answer a missed call, proves the fix with a demo
made from the owner's own missed call, charges $250 a shop paid by card
before install, and banks $1,000 inside seven days.
"""

import os
import sys

# The plan, built day by day so the arithmetic stays visible.
DAYS = [
    "Day 1: your agent scrapes Google Maps for 120 hair salons and "
    "dentists near you that never text back a missed call.",
    "Day 2: it records each owner a 30-second demo — their own missed "
    "call answered by text with a booking link — and sends 40 demos "
    "by WhatsApp. Expect 8 replies and 5 yeses; the rest is noise.",
    "Charge $250 setup per shop, paid by card before the install, and "
    "the agent wires Twilio plus the booking link so every missed "
    "caller gets a text within 10 seconds.",
    "Day 7: 4 shops × $250 = $1,000 in Stripe, and the fifth close "
    "covers any cancellation. Twilio costs $18 total; starting cost "
    "is $0 on free tiers.",
    "First action today: list 20 salons on Google Maps.",
]

LINE = " ".join(DAYS)

MAX_CHARS = 900  # the bounty gate: entry.txt must be 1..900 chars


def check_entry(line):
    """Gate the finished line exactly the way the bounty gates it."""
    if not line or line != line.strip():
        return "entry must be non-empty with no padding whitespace"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if not 1 <= len(line) <= MAX_CHARS:
        return "entry must be 1-%d chars, got %d" % (MAX_CHARS, len(line))
    if not line.endswith("."):
        return "entry must end on a full stop"
    for token in ("$1,000", "$250", "Twilio", "Stripe", "WhatsApp"):
        if token not in line:
            return "entry lost a required concrete detail: %s" % token
    return None


def write_entry(line, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        stored = handle.read()
    if stored != line + "\n":
        raise SystemExit("entry.txt does not match the printed line")
    if stored.count("\n") != 1:
        raise SystemExit("entry.txt must hold exactly one line")


def main():
    problem = check_entry(LINE)
    if problem is not None:
        raise SystemExit("invalid entry: " + problem)
    print(LINE)
    print("(%d characters, %d words)" % (len(LINE), len(LINE.split())))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()

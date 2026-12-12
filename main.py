#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one line, in the wallet's own voice the day after payday, to
/output/entry.txt. Deterministic, Python standard library only, no
network calls and no randomness.

The joke is in the itemised damage: the wallet is not vaguely broke, it
can name the exact warteg receipt, the cracked phone screen that was
supposed to be lived with, and the sister's money that is coming back
on Friday, allegedly.
"""

import os

LINE = (
    "Yesterday: a full paycheck. Today: Rp11,500, a warteg receipt, and "
    "the Rp312,000 phone screen you swore you'd 'just live with' — plus "
    "your sister's Rp200,000, due back Friday, allegedly."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one line, in the wallet's own voice the day after payday, to
/output/entry.txt. Deterministic, Python standard library only, no
network calls and no randomness.

The joke is in the itemised damage, told by the wallet itself: it
barely closed over yesterday's paycheck, and today it can name the
exact Rp38,000 warteg receipt, the phone screen that was supposed to
be lived with, and the sister's money coming back Friday, allegedly.
"""

import os

LINE = (
    "Yesterday I barely closed over a paycheck; today I'm Rp11,500, a "
    "Rp38,000 warteg receipt, and the Rp312,000 screen you swore you'd "
    "'just live with' — your sister's Rp200,000 back Friday, allegedly."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner — make.fun entry.

Writes a single one-line text message, in the bank account's own
voice, to /output/entry.txt. The line names the exact time, the
impulse purchase and its price, and the drained balance, then
lands the punchline: the absurd purchase is now expected to
contribute to rent.
"""

import os

ENTRY = (
    "Hi, it's your checking account, now at $4.17: that 2:13 a.m. "
    "$73.99 taxidermy frog in a tiny suit better have a job by rent day Friday."
)


def main() -> None:
    # Gate check: exactly one line, 1-179 characters.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 179, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

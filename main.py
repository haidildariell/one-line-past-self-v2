#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade — v2.

Writes exactly one line to /output/entry.txt: a warning to the author's
past self moments before the Iron Finance TITAN collapse of June 2021.

The line is built from named facts (date, amount, prices) so every
specific in the text is a deliberate choice, then validated (single
line, at most 180 characters) before it is written.

Deterministic, standard library only. No network, no file reads, no
dynamic evaluation.
"""

import os

TRADE_DATE = "June 16, 2021"
AMOUNT_USD = 8_000
TOKEN = "TITAN"
SELL_PRICE_USD = 60
CRASH_PRICE_USD = "0.00000003"
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def build_line():
    """Compose the warning: command + dated trade + concrete aftermath."""
    warning = (
        f"{TRADE_DATE}: dump your ${AMOUNT_USD:,} of {TOKEN} "
        f"at ${SELL_PRICE_USD} before midnight"
    )
    aftermath = (
        f"by breakfast it's ${CRASH_PRICE_USD} and your wallet shows "
        "so many zeros the balance scrolls off the screen."
    )
    return warning + " \u2014 " + aftermath


def validate_line(line):
    """Gate: one line, non-blank, at most MAX_CHARS characters."""
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not line.strip() or len(line) > MAX_CHARS:
        raise SystemExit("entry must be 1-180 characters")
    return line


def write_entry(line):
    """Write the validated line to the harness output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


def main():
    write_entry(validate_line(build_line()))


if __name__ == "__main__":
    main()

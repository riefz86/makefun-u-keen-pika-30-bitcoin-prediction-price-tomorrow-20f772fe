#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow.

Writes one short BTC price forecast (<= 280 chars) to /output/entry.txt.
Stdlib only. The forecast is baked in as a constant: the call IS the
entry, the program just delivers it deterministically and self-checks
the house gate (UTF-8 text, 1-280 chars, not only whitespace) before
writing. Forecast target: the close of 6 Dec 2026, the day after
entries close (5 Dec 2026).
"""

import os
import sys

FORECAST = (
    # Grounded 4 Dec 2026 ~02:30 UTC: BTC ~$52,300-53,700 after a -11% flush
    # on US quantum-encryption warnings; low $50,730 held twice, daily RSI
    # 19 (deeply oversold), $2.6B liquidations, ETF 5-day net -$1.39B.
    # Call: oversold relief bounce toward $54,759 resistance, capped by
    # outflows and extreme fear; invalidation clearly named ($50,700).
    "BTC closes 6 Dec at $54,850. The quantum-panic flush to $50,730 left "
    "daily RSI at 19 and the low held twice after $2.6B liquidations, so "
    "forced selling is exhausted. Expect a relief bounce to the $54,759 "
    "resistance, capped by ETF outflows. Risk: losing $50,700 opens $48,000."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Mirror the house gate: 1-280 chars, one line, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 280 limit" % len(text))
    if "\n" in text.strip() or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    check_gate(FORECAST)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(FORECAST + "\n")
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip verification: read back what was written and re-check.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    check_gate(written)
    if written != FORECAST:
        raise ValueError("round-trip mismatch: written text differs")
    print("wrote %d chars to %s" % (len(written), OUTPUT_PATH))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())

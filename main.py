#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes a tight, evidence-based Bitcoin outlook with one Christmas Day
2026 price call to /output/entry.txt. The text is fixed: the program is
deterministic and needs no input, network, or environment.

The entry text is assembled from named evidence constants so each
figure (price, range, confidence, drivers, falsifiers) can be checked
and updated independently. The assembled output is byte-identical to
the original single-literal version.
"""

import os

# --- Evidence: market snapshot (7 Dec) ---
PRICE_NOW = "$47,300"
DAY_CHANGE = "up 6.5% in a day"
DROP_FROM_PEAK = "37% below its 8 Nov close near $74,800"
WASHOUT_LOW = "$40,953"
WASHOUT_NOTE = "the lowest since January 2024"

# --- Evidence: drivers behind the move ---
DRIVER_ENCRYPTION_FEAR = (
    "warnings from US agencies and tech firms that AI advances threaten "
    "current encryption"
)
DRIVER_ETF_REDEMPTIONS = (
    "spot ETF redemptions hit a record $6.2bn in November and $1.4bn in "
    "December's first four sessions (IBIT -$1.1bn)"
)
DRIVER_OUTFLOW_BREAK = "the 10-day ETF outflow streak broke on 2 Dec (+$190m)"
DRIVER_FED_PRICED_IN = "the Fed's 25bp hike on 9 Dec is ~98% priced in"

# --- The call ---
HEADLINE_PRICE = "$49,000"
RANGE_LOW = "$42,000"
RANGE_HIGH = "$55,000"
CONFIDENCE_PCT = 55

# --- Falsifiers: what would make the call wrong ---
FALSIFIER_ETF = "ETF outflows re-accelerate past $500m a day"
FALSIFIER_FED = "the Fed signals more hikes"
FALSIFIER_AI = "fresh AI-crypto warnings push BTC back under $41,000"


def build_entry() -> str:
    """Assemble the entry text from the named evidence constants."""
    snapshot = (
        f"Bitcoin trades near {PRICE_NOW} on 7 Dec, {DAY_CHANGE} yet "
        f"{DROP_FROM_PEAK}. "
    )
    drawdown = (
        f"The weekend washout to {WASHOUT_LOW} \u2014 {WASHOUT_NOTE} \u2014 "
        f"followed {DRIVER_ENCRYPTION_FEAR}, while {DRIVER_ETF_REDEMPTIONS}. "
    )
    offset = (
        f"The panic looks overshot: {DRIVER_OUTFLOW_BREAK}, and "
        f"{DRIVER_FED_PRICED_IN}. "
    )
    risk = "But the encryption fear is unresolved and ETF selling has not reversed. "
    call = (
        f"Christmas Day call: {HEADLINE_PRICE}, range "
        f"{RANGE_LOW}\u2013{RANGE_HIGH}, confidence {CONFIDENCE_PCT}%. "
    )
    falsifiers = (
        f"Wrong if {FALSIFIER_ETF}, {FALSIFIER_FED}, or {FALSIFIER_AI}."
    )
    return snapshot + drawdown + offset + risk + call + falsifiers


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = build_entry()
    assert 1 <= len(text) <= 800, f"entry length {len(text)} outside 1-800"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

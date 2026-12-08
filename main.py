#!/usr/bin/env python3
"""BTC Tomorrow call -- fade the bounce (short).

A table-driven call builder. The December 7 session left a clear level
map: the rebound topped at $48,767, the weekend washout low sits at
$40,875, and the nearest round-number support is $45,000. This program
scores the short thesis against those levels and writes the resulting
one-thesis call to /output/entry.txt.

Thesis: the bounce is a dead-cat rebound into year-end profit-taking.
Sellers defend the December 7 high, buyers from the washout take
profits, and BTC slides back toward $45,000 tomorrow. A daily close
above $49,200 kills the call outright.
"""

import os

# Levels from the December 7 session (Binance BTC/USDT daily candle).
LEVELS = {
    "dec7_high": 48_767,      # rejection level: sellers defended it twice
    "dec7_low": 45_868,       # intraday low of the rebound day
    "washout_low": 40_875,    # Saturday's capitulation low
    "round_support": 45_000,  # nearest round-number support below price
    "invalidation": 49_200,   # above the high + a buffer: thesis dead
}

DIRECTION = "short"
TARGET = LEVELS["round_support"]
CATALYST = (
    "year-end profit-taking overwhelms the weekend rebound "
    "and sellers defend the December 7 high"
)


def validate_call(call: str) -> None:
    """Gate-check the call the way the house scorer will: UTF-8 text,
    1-400 chars, two sentences, direction + catalyst + invalidation."""
    assert 1 <= len(call) <= 400, f"call length {len(call)} out of gate range"
    sentences = [s for s in call.split(".") if s.strip()]
    assert len(sentences) == 2, f"expected 2 sentences, got {len(sentences)}"
    assert "$" in call and "dead if" in call, "call must name a price and an invalidation"


def build_call() -> str:
    """Assemble the two-sentence call from the level table."""
    sentence_one = (
        f"Tomorrow BTC rejects ${LEVELS['dec7_high']:,} and slides back "
        f"toward ${TARGET:,} as {CATALYST}."
    )
    sentence_two = (
        f"The call is dead if BTC closes above ${LEVELS['invalidation']:,}."
    )
    return sentence_one + " " + sentence_two


def main() -> None:
    call = build_call()
    validate_call(call)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(call)
    print(call)


if __name__ == "__main__":
    main()

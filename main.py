#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single Bitcoin price call for the Binance BTC/USDT daily close
at 00:00 UTC on the day after the entry deadline, plus one sentence of
reasoning, to /output/entry.txt.

Price basis (CoinGecko public API, checked 2026-12-06 10:19-10:21 WIB):
  BTC spot $44,182, +0.65% in 24h, 24h range $41,034-$45,275, -25.53% over 7 days.
  The call: after a -25% weekly washout, Bitcoin bounced off the $41,034 low
  and reclaimed the $44,000 round level. The close grinds one leg higher
  as spot dip-buyers keep defending that floor.
"""

import os
import re

ENTRY = (
    "Bitcoin closes tomorrow at $44,500. "
    "Spot buyers are defending the $44,000 round-number floor after the bounce "
    "off the $41,034 low, and that defended floor plus steady dip-buying grinds "
    "the close one leg higher."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    # One exact price for the call: the first sentence (the call itself)
    # holds exactly one $ amount; the reasoning sentence may name levels.
    call_sentence = text.split(".")[0]
    prices = re.findall(r"\$\d[\d,]*", call_sentence)
    assert len(prices) == 1, f"call sentence must hold one price, found {prices}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    print(f"({len(text)} chars)")


if __name__ == "__main__":
    main()

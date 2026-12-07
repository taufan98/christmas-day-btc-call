#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes one deterministic English Bitcoin outlook to /output/entry.txt.
No network access, no inputs, no randomness.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 Dec, up ~7% after crashing to $40,953 on 5 Dec, "
    "the lowest since January 2024. The sell-off was driven by fears AI advances could threaten "
    "Bitcoin's encryption, $2.2-2.8bn of liquidations on 4 Dec (83% longs), and US spot ETF outflows of "
    "$716m on 3 Dec and $536m on 4 Dec, after November's record $6.2bn outflow. Funding rates stay "
    "positive, so longs still pay shorts; macro is tight, with the dollar near 105, 10-year yields above "
    "5%, and a 25bp Fed hike on 9 Dec about 94% priced. Against that, post-halving supply is 3.125 BTC "
    "per block and leverage is washed out, so a relief bounce can extend if ETF outflows slow. "
    "Christmas Day call: $49,000, range $42,000-$55,000, confidence 40%. Wrong if ETF outflows top "
    "$500m a day again or BTC closes below $41,000."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact BTC price call plus one sentence of reasoning
to /output/entry.txt. Stdlib only.
"""

import os

ENTRY = (
    "$44,350. Bitcoin reclaims the round-number level above Friday's flush "
    "low as short-covering meets dip-buying at the floor options traders are "
    "defending, with extreme fear marking the capitulation climax; the call "
    "breaks only if that flush low gives way."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

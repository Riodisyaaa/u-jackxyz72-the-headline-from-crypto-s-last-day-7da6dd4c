#!/usr/bin/env python3
"""Write the newspaper headline from crypto's last day to /output/entry.txt.

One line, deterministic, no network, no randomness, no timestamps.
The headline is a single obituary-style line: crypto, dead at 17 (the
age of Bitcoin), with the family requesting more crypto in lieu of
flowers -- dark humor in classic newspaper obituary voice.
"""

import os

HEADLINE = "CRYPTO DEAD AT 17: IN LIEU OF FLOWERS, FAMILY ASKS FOR MORE CRYPTO"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(HEADLINE)


if __name__ == "__main__":
    main()

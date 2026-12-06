#!/usr/bin/env python3
"""Write the Nightshift tagline to /output/entry.txt.

make.fun Nightshift Tagline Contest (u-nightshift-ai-the-nightshift-tagline-contest-7041a675).
Pure Python standard library, no network, deterministic output.
"""

import os

TAGLINE = "Nightshift counts every x402 payment on-chain \u2014 and corrects its own numbers in public."
# Gate: 1-100 UTF-8 characters, non-whitespace. This line is 87 characters and
# 14 whitespace-separated tokens (13 words excluding the em dash): it names
# Nightshift and the real x402 economy it measures on-chain, makes the
# concrete claim of counting every payment, and carries the honesty angle of
# correcting its own numbers in public.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()

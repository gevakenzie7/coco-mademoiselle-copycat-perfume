"""Mademoiselle, Kitchen-Table Edition.

Writes one short DIY perfume recipe, inspired by the public notes of
Coco Mademoiselle, to /output/entry.txt for the make.fun bounty
"The Coco Mademoiselle Copycat Perfume Recipe Contest".
"""

import os

RECIPE = """Mademoiselle, Kitchen-Table Edition (10 ml spray)
You need: a 10 ml glass spray bottle, a dropper, perfumer's alcohol (or 95% vodka), and the oils below — fragrance oils are fine.
1. Base first, into the bottle: patchouli 4 drops, vetiver 2, vanilla 6, white musk 6 — the warm, all-day trail.
2. Heart: May rose 6 drops, jasmine 5, lychee 4. The lychee is the trick: it keeps the rose juicy, never soapy.
3. Top: Sicilian orange 8 drops, bergamot 6 — the bright sparkle you smell first.
4. Fill to the shoulder with alcohol (about 8 ml), cap, roll gently 10 seconds. Rest 48 hours in a dark drawer, shaking daily.
5. Patch-test, then spray pulse points. Citrus sparkles 15 minutes, rose-lychee blooms for hours, musk-vanilla stays till evening — Paris, mixed at your kitchen table."""


def main():
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()

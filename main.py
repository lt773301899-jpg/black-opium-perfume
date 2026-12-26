#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by Black Opium Recipe.

make.fun bounty entry: "Kitchen Perfumery: An Inspired-by Black Opium Recipe"
(https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)

Running this writes the recipe to /output/entry.txt and prints it:
1000 characters or fewer.
"""

import os

RECIPE = (
    "Black Opium-inspired kitchen perfume, 30ml: perfumer's alcohol 24g. "
    "Add coffee absolute 1.2g, vanilla absolute 1.0g, jasmine absolute "
    "0.6g, orange blossom absolute 0.5g, pear accord 0.8g, pink pepper "
    "oil 0.3g, patchouli oil 0.5g, cedarwood oil 0.6g. Stir, then add the "
    "coffee last so it stays dark and bitter against the vanilla. Rest "
    "sealed in a dark bottle 4 weeks, shaking weekly, then chill-filter "
    "and bottle. Patch-test: dab a drop on your inner arm, wait 24 hours, "
    "and skip it if skin reddens; never spray on broken skin."
)

if __name__ == "__main__":
    if not 1 <= len(RECIPE) <= 1000:
        raise SystemExit("recipe must be 1-1000 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)

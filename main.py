"""Frosted Teakwood Kitchen Candle: an original inspired-by recipe.

Built only from the public notes named in the bounty brief: rich
mahogany, black teakwood, dark oak and frosted lavender. This is my
own kitchen blend, not any brand's proprietary formula. The program
writes the recipe text the judge reads to /output/entry.txt.
"""

import os

# One 220 ml amber jar, 75 mm across, filled to about 200 g total.
# Fragrance load is 16 g on 200 g of wax: exactly 8 percent, inside
# the usual 6-10 percent window for container soy wax.
RECIPE_LINES = [
    "Frosted Teakwood Kitchen Candle (original inspired-by blend)",
    "One 220 ml jar, 75 mm wide. Weigh everything; do not eyeball.",
    "Wax: 200 g container soy wax flakes.",
    "Fragrance, 16 g total (8% load): 6 g rich mahogany, 4 g black "
    "teakwood, 3.5 g dark oak, 2.5 g frosted lavender oil.",
    "Wick: one cotton-core CD-14 wick, tabbed and centred.",
    "1. Melt the 200 g wax in a jug in simmering water (double boiler, "
    "never direct heat) to 75 C, stirring gently.",
    "2. Off heat, cool to 60 C; stir in all 16 g fragrance for 2 full "
    "minutes so the lavender binds instead of flashing off.",
    "3. At 55 C pour slowly into the warmed jar; tap sides 10 times to "
    "free air pockets. Leave 12 mm headspace.",
    "4. Cool 4 hours undisturbed, lid on, then cure 10 days before the "
    "first burn so the woods settle under the lavender.",
    "Safety: trim wick to 5 mm each burn, max 4 hours, never unattended "
    "or near drafts, curtains, kids or pets; stop at 12 mm wax left.",
]


def recipe_text():
    """Join the recipe lines and guard the 1000-character gate."""
    text = "\n".join(RECIPE_LINES)
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    return text


def main():
    text = recipe_text()
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)
    print(f"[{len(text)} characters, written to {path}]")


if __name__ == "__main__":
    main()

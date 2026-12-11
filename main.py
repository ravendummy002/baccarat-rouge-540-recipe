"""Write one original DIY Baccarat Rouge 540 home recipe to /output/entry.txt.

The recipe is an original inspired-by blend built from the scent's public
notes: saffron and jasmine on top, amberwood and ambergris in the heart,
fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base.
"""

import os

RECIPE = """DIY Baccarat Rouge 540, 10 ml EDP

Day ahead: steep 3 saffron threads in 8 ml perfumer's alcohol overnight. Buy saffron, jasmine absolute, amberwood, ambergris tincture, fir balsam, cedarwood, sugar-cane absolute, ambroxan and oakmoss from a perfumery supplier online (Eden Botanicals style shops).

Blend in a 10 ml dark-glass bottle, base first: 2 drops sugar-cane absolute, 4 drops fir balsam, 3 drops cedarwood, 2 drops ambroxan, 1 drop oakmoss absolute (trace only, IFRA-restricted). Then the heart: 5 drops amberwood, 2 drops ambergris tincture. Then the top: 3 drops jasmine absolute and the saffron alcohol. Top up with perfumer's alcohol to 10 ml -- about 20% concentrate, EDP strength.

Macerate 5 weeks in a dark cupboard, shaking once a week. Ready when it smells rounded, not sharp.

Wear: 2-3 sprays on pulse points. Store in dark glass, cool and away from light; use within 12 months. Patch-test on skin first; keep away from eyes.
"""


def main():
    # Gate: entry text must be 1..1000 characters, not only white space.
    assert 1 <= len(RECIPE) <= 1000, f"recipe length {len(RECIPE)} outside 1..1000"
    assert RECIPE.strip(), "recipe must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output"
        if not os.path.isdir(out_dir):
            out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()

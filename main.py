"""Emit a weighed, inspired-by perfume formula; no proprietary formula claim."""

import os
from pathlib import Path

# Integer centigrams keep all mass checks exact, including diluted stocks.
WEIGHTS = {
    "Top": {"cardamom oil": 35, "bergamot FCF oil": 30,
            "violet leaf absolute 10% in DPG": 35, "pink pepper oil": 20},
    "Heart": {"orris butter 10% in DPG": 70, "cypriol oil": 45,
              "rose absolute 10% in DPG": 25, "alpha-isomethyl ionone": 70,
              "hedione": 50},
    "Base": {"Australian sandalwood oil": 210, "Javanol": 55,
             "Iso E Super": 135, "ambroxan": 65, "Virginia cedarwood oil": 75,
             "birch tar 10% in DPG": 10, "ethylene brassylate": 70},
}
assert {section: sum(items.values()) for section, items in WEIGHTS.items()} == {
    "Top": 120, "Heart": 260, "Base": 620,
}
assert sum(sum(items.values()) for items in WEIGHTS.values()) == 1000
assert 1000 + 4000 == 5000 and 1000 * 100 == 20 * 5000

ENTRY = """Santal 33-inspired. 10.00g concentrate + 40g alcohol = 50g at 20%. g; *=10% in DPG.
Top 1.20: cardamom oil .35, bergamot FCF oil .30, violet leaf absolute* .35, pink pepper oil .20.
Heart 2.60: orris butter* .70, cypriol oil .45, rose absolute* .25, alpha-isomethyl ionone .70, hedione .50.
Base 6.20: Australian sandalwood oil 2.10, Javanol .55, Iso E Super 1.35, ambroxan .65, Virginia cedarwood oil .75, birch tar* .10, ethylene brassylate .70.
0.01g scale/glass: base, heart, top; gently warm solids in water bath, no flame. Slowly stir in perfumer's alcohol (96% denatured ethanol); amber glass. Macerate sealed/cool/dark 4 weeks; shake every 3 days. Rest cool 48h; filter if cloudy.
Before use check supplier SDS/IFRA limits; reduce excess. Patch test 1 spray inner forearm 24–48h; stop if red/itchy. Avoid broken skin/eyes/mucosa. Flammable; no heat/flame; keep from children; never ingest. Allergens: linalool/limonene. Uncertain FCF? No sun 12h. Birch tar: rectified 10% only; never neat."""
assert 1 <= len(ENTRY) <= 1000

if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(ENTRY, encoding="utf-8")

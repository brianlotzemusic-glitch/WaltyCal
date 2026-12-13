"""Valentine pictures for the colour-by-note set: nine line drawings with their colourable spaces.

The drawings live in art/valentines/ (copied into this folder): `NN-name-lines.png` is the black
line art that the worksheet prints, `NN-name.json` lists every white space of that drawing as a
polygon (WKT, PostScript points, y down, on a 540 x 500 canvas) with its colour from the five-colour
palette (red, pink, purple, yellow, blue), plus `ink_wkt` for the lines.

`load(slug)` returns what gen.py's region code expects: layers (painter's order, bottom first)
[{"geom", "color", "cuts": []}] and `ink`, a list of shapely polygons. Exactly one layer per space.
`ART[slug]` says where the line PNG sits on the canvas.
"""
import json
import os

from PIL import Image
from shapely import wkt
from shapely.geometry import box

HERE = os.path.dirname(os.path.abspath(__file__))
ART_DIR = os.path.join(HERE, "art", "valentines")
W, H = 540, 500
FRAME = box(-5, -5, W + 5, H + 5)   # clips nothing; the drawings already sit inside the canvas
MIN_SPACE = 150.0     # pt^2: smaller white slivers of the drawing are printed as ink, not offered as spaces
PALETTE = ("red", "pink", "purple", "yellow", "blue")

# (slug, title, file stem)
_FILES = [
    ("loveletter", "Love Letter", "01-love-letter"),
    ("balloon", "Heart Balloon", "02-heart-balloon"),
    ("cupcake", "Cupcake", "03-cupcake"),
    ("stainedglass", "Stained-Glass Heart", "04-stained-glass-heart"),
    ("tulips", "Tulips", "05-tulips"),
    ("giftbox", "Gift Box", "06-gift-box"),
    ("teddybear", "Teddy Bear", "07-teddy-bear"),
    ("hedgehogs", "Hedgehogs", "08-hedgehogs"),
    ("owls", "Owls", "09-owls"),
]

# In the source art a leaf has the same colour as the band behind it (tulips: the two leaves, owls: the two
# leaves under the bench). They get yellow, which none of their neighbours use, so the key reads clearly.
# {slug: {region id in the JSON: colour}}
RECOLOR = {"tulips": {13: "yellow", 14: "yellow"}, "owls": {21: "yellow", 22: "yellow"}}

ART = {}      # slug -> {"png": path, "x", "y", "w", "h": placement of the line PNG on the canvas, "json": path}


def json_path(stem):
    return os.path.join(ART_DIR, stem + ".json")


def _load(slug, stem):
    data = json.load(open(json_path(stem)))
    png = os.path.join(ART_DIR, stem + "-lines.png")
    pw, ph = Image.open(png).size
    s = min(data["W"] / pw, data["H"] / ph)          # same fit as tools/cbn_art.py
    ART[slug] = {"png": png, "json": json_path(stem), "x": (data["W"] - pw * s) / 2, "y": (data["H"] - ph * s) / 2,
                 "w": pw * s, "h": ph * s}
    layers, ink = [], [wkt.loads(data["ink_wkt"])]
    for r in data["regions"]:
        if r["area"] < MIN_SPACE:       # a sliver nobody can colour (two grass blades in the hedgehogs, two ribbon-end slivers on the gift box): printed black
            ink.append(wkt.loads(r["wkt"]).buffer(0.3))
            continue
        color = RECOLOR.get(slug, {}).get(r["id"], r["color"])
        assert color in PALETTE, (slug, r["id"], color)
        layers.append({"geom": wkt.loads(r["wkt"]), "color": color, "cuts": [], "src_id": r["id"], "src_color": r["color"]})
    return layers, ink


def _make(slug, stem):
    def fn():
        return _load(slug, stem)
    return fn


PICTURES = [(slug, title, _make(slug, stem)) for slug, title, stem in _FILES]
for _slug, _title, _fn in PICTURES:   # fill ART right away so gen.py can read placements
    _fn()

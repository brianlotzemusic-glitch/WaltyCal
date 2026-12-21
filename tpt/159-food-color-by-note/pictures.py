"""Food pictures (pizza, ice cream, fruit and treats) for the colour-by-note set: nine line drawings with their colourable spaces.

The drawings live in art/food/ (copied into this folder): `NN-name-lines.png` is the black
line art that the worksheet prints, `NN-name.json` lists every white space of that drawing as a
polygon (WKT, PostScript points, y down, on a 540 x 500 canvas) with its colour from the five-colour
palette (orange, yellow, red, green, blue), plus `ink_wkt` for the lines.

`load(slug)` returns what gen.py's region code expects: layers (painter's order, bottom first)
[{"geom", "color", "cuts": []}] and `ink`, a list of shapely polygons. Exactly one layer per space.
`ART[slug]` says where the line PNG sits on the canvas.
"""
import json
import os

from PIL import Image
from shapely import wkt
from shapely import affinity
from shapely.geometry import box, Point, LineString
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
ART_DIR = os.path.join(HERE, "art", "food")
W, H = 540, 500
FRAME = box(-5, -5, W + 5, H + 5)   # clips nothing; the drawings already sit inside the canvas
MIN_SPACE = 150.0     # pt^2: smaller white slivers of the drawing are printed as ink, not offered as spaces
PALETTE = ("orange", "yellow", "red", "green", "blue")

# (slug, title, file stem)
_FILES = [
    ("pizza", "Pizza slice", "01-pizza"),
    ("icecream", "Ice cream cone", "02-ice-cream"),
    ("apple", "Apple", "03-apple"),
    ("watermelon", "Watermelon", "04-watermelon"),
    ("cupcake", "Cupcake", "05-cupcake"),
    ("hamburger", "Hamburger", "06-hamburger"),
    ("strawberry", "Strawberry", "07-strawberry"),
    ("banana", "Banana", "08-banana"),
    ("cookie", "Cookie and milk", "09-cookie-and-milk"),
]

# In the source art a leaf has the same colour as the band behind it (tulips: the two leaves, owls: the two
# leaves under the bench). They get yellow, which none of their neighbours use, so the key reads clearly.
# {slug: {region id in the JSON: colour}}
RECOLOR = {}

# The tulips source drawing is cut flat by its own bottom border: the vase has no base. Its lowest space (id 20) gets a
# rounded closed bottom: everything of that space below an ellipse becomes solid ink (a foot), so the whole vase shows.
# The space keeps its colour and its place in the key; only its lowest strip is printed black.
# {slug: {region id: (cx, cy, rx, ry)}}
TRIM = {}

# The strawberry's big serrated leaf has a 3 pt gap in its outline (between the vein tip and the lower edge), so in the
# source art its white inside is joined to the blue background and the leaf was one ghost bulge of the background: an
# outlined shape with no symbol, filled blue in the keys. A short ink bridge closes the outline, and the leaf becomes
# a space of its own (new id, colour yellow: none of its neighbours uses yellow) with its own symbol / letter / name.
# {slug: [{"patch": LineString points, "width": buffer, "from_id": source space the piece is cut from, "probe": (x, y) inside the piece,
#          "id": id of the new space, "color": its colour}]}
SPLIT = {"strawberry": [{"patch": [(388, 277.5), (394, 277.5)], "width": 1.8, "from_id": 0, "probe": (440, 150),
                         "id": 100, "color": "yellow"}]}

ART = {}      # slug -> {"png": path, "x", "y", "w", "h": placement of the line PNG on the canvas, "json": path}


def json_path(stem):
    return os.path.join(ART_DIR, stem + ".json")


def source_regions(stem, slug=None):
    """The spaces of the source JSON as dicts {id, color, area, wkt}, plus the pieces SPLIT cuts out of a space; and the
    ink bridges that close their outlines (list of shapely polygons)."""
    data = json.load(open(json_path(stem)))
    regs, patches = [dict(r) for r in data["regions"]], []
    for sp in SPLIT.get(slug, []):
        patch = LineString(sp["patch"]).buffer(sp["width"])
        patches.append(patch)
        for r in list(regs):
            if r["id"] != sp["from_id"]:
                continue
            g = wkt.loads(r["wkt"]).difference(patch)
            parts = list(g.geoms) if hasattr(g, "geoms") else [g]
            hit = [p for p in parts if p.contains(Point(*sp["probe"]))]
            assert len(hit) == 1, (slug, "bridge does not cut a separate space out of", r["id"])
            rest = unary_union([p for p in parts if p is not hit[0]])
            r["wkt"], r["area"] = rest.wkt, rest.area
            regs.append({"id": sp["id"], "color": sp["color"], "area": hit[0].area, "wkt": hit[0].wkt})
    return regs, patches


def _load(slug, stem):
    data = json.load(open(json_path(stem)))
    data["regions"], patches = source_regions(stem, slug)
    png = os.path.join(ART_DIR, stem + "-lines.png")
    pw, ph = Image.open(png).size
    s = min(data["W"] / pw, data["H"] / ph)          # same fit as tools/cbn_art.py
    ART[slug] = {"png": png, "json": json_path(stem), "x": (data["W"] - pw * s) / 2, "y": (data["H"] - ph * s) / 2,
                 "w": pw * s, "h": ph * s}
    ink0 = wkt.loads(data["ink_wkt"])
    if slug in TIDY_EDGES:     # the frame comes from the tidied PNG; the ink polygon loses its 16 px edge band (the stray ticks)
        b = 16 * s
        x0, y0, x1, y1 = ART[slug]["x"], ART[slug]["y"], ART[slug]["x"] + ART[slug]["w"], ART[slug]["y"] + ART[slug]["h"]
        ink0 = ink0.difference(box(x0 - 5, y0 - 5, x1 + 5, y0 + b)).difference(box(x0 - 5, y1 - b, x1 + 5, y1 + 5)) \
                   .difference(box(x0 - 5, y0 - 5, x0 + b, y1 + 5)).difference(box(x1 - b, y0 - 5, x1 + 5, y1 + 5))
    layers, ink = [], [ink0] + patches
    for r in data["regions"]:
        if r["area"] < MIN_SPACE:       # a sliver nobody can colour (two grass blades in the hedgehogs, two ribbon-end slivers on the gift box): printed black
            ink.append(wkt.loads(r["wkt"]).buffer(0.3))
            continue
        g = wkt.loads(r["wkt"])
        if r["id"] in TRIM.get(slug, {}):
            cx, cy, rx, ry = TRIM[slug][r["id"]]
            keep = g.intersection(affinity.scale(Point(cx, cy).buffer(1.0, 64), rx, ry))
            ink.append(g.difference(keep).buffer(0.3))
            g = keep
        color = RECOLOR.get(slug, {}).get(r["id"], r["color"])
        assert color in PALETTE, (slug, r["id"], color)
        layers.append({"geom": g, "color": color, "cuts": [], "src_id": r["id"], "src_color": r["color"]})
    return layers, ink


TIDY_EDGES = ()     # their frame line has short stray ticks / dashes along its edge


def line_gray(slug, png):
    """The line art as a grey array. For TIDY_EDGES pictures, the 16 px next to each side of the image loses every
    run of ink shorter than 80 px along that side (stray hairline dashes beside the frame; the frame itself is one long run)."""
    import numpy as np
    g = np.array(Image.open(png).convert("L"))
    if slug not in TIDY_EDGES:
        return g
    ink = g < 160
    out = g.copy()
    band, minrun = 16, 80

    def clean(view_ink, view_out):          # rows of a strip: clear short horizontal runs
        for r in range(view_ink.shape[0]):
            row = view_ink[r]
            j = 0
            n = len(row)
            while j < n:
                if row[j]:
                    k = j
                    while k < n and row[k]:
                        k += 1
                    if k - j < minrun:
                        view_out[r, j:k] = 255
                    j = k
                else:
                    j += 1

    clean(ink[:band], out[:band])
    clean(ink[-band:], out[-band:])
    clean(ink[:, :band].T, out[:, :band].T)
    clean(ink[:, -band:].T, out[:, -band:].T)
    ink = out < 160                     # nothing beyond the outermost solid line of the frame
    h, w = out.shape
    rs, cs = ink.sum(1), ink.sum(0)
    rows = [i for i in range(h) if rs[i] > 0.6 * w]
    cols = [j for j in range(w) if cs[j] > 0.6 * h]
    out[:rows[0]], out[rows[-1] + 1:] = 255, 255
    out[:, :cols[0]], out[:, cols[-1] + 1:] = 255, 255
    return out


def trimmed_area(slug, rid):
    """Area of a space of the source art after its TRIM (None if it is not trimmed)."""
    if rid not in TRIM.get(slug, {}):
        return None
    for sl, _t, stem in _FILES:
        if sl == slug:
            for r in json.load(open(json_path(stem)))["regions"]:
                if r["id"] == rid:
                    cx, cy, rx, ry = TRIM[slug][rid]
                    return wkt.loads(r["wkt"]).intersection(affinity.scale(Point(cx, cy).buffer(1.0, 64), rx, ry)).area


def _make(slug, stem):
    def fn():
        return _load(slug, stem)
    return fn


PICTURES = [(slug, title, _make(slug, stem)) for slug, title, stem in _FILES]
for _slug, _title, _fn in PICTURES:   # fill ART right away so gen.py can read placements
    _fn()

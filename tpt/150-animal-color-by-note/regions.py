"""Turn picture layers into colourable regions and place symbols inside them."""
import numpy as np
import shapely
from shapely.geometry import Polygon, MultiPolygon, GeometryCollection, box
from shapely.ops import unary_union, split, polylabel

from pictures import FRAME

MIN_SLIVER = 30.0      # pt^2; anything smaller is a numerical sliver and is merged away
BIG_AREA = 21000.0    # pt^2 per extra symbol in a large region


def explode(g):
    if g.is_empty:
        return []
    if isinstance(g, Polygon):
        return [g]
    if isinstance(g, (MultiPolygon, GeometryCollection)):
        out = []
        for p in g.geoms:
            out += explode(p)
        return out
    return []


def build_regions(layers, ink):
    ink_u = unary_union(ink) if ink else Polygon()
    covered = ink_u
    regions = []
    for layer in reversed(layers):
        geom = layer["geom"].intersection(FRAME)
        vis = geom.difference(covered)
        covered = unary_union([covered, geom])
        pieces = explode(vis)
        for cut in layer["cuts"]:
            nxt = []
            for p in pieces:
                nxt += explode(split(p, cut)) if p.intersects(cut) else [p]
            pieces = nxt
        for p in pieces:
            p = p.buffer(0)
            if p.area >= MIN_SLIVER:
                regions.append({"poly": p, "color": layer["color"], "src_id": layer.get("src_id")})
    regions.reverse()  # painter's order again, bottom first
    for i, r in enumerate(regions):
        r["id"] = i
    return regions, ink_u


def n_symbols(poly):
    """Every space of the nine pictures carries exactly one symbol (or one letter / name)."""
    return 1


def place(poly, obstacles, bw, bh, count, step=2.0):
    """Find up to `count` centres where a bw x bh box fits inside poly, away from obstacles.

    Returns list of (cx, cy). Deterministic: grid search, best clearance first.
    """
    avail = poly.difference(obstacles) if not obstacles.is_empty else poly
    minx, miny, maxx, maxy = avail.bounds
    xs, ys = np.meshgrid(np.arange(minx, maxx, step), np.arange(miny, maxy, step))
    xs, ys = xs.ravel(), ys.ravel()
    inside = shapely.contains_xy(avail, xs, ys)
    xs, ys = xs[inside], ys[inside]
    if len(xs) == 0:
        return []
    pts = shapely.points(xs, ys)
    d = shapely.distance(avail.boundary, pts)
    order = np.argsort(-d, kind="stable")
    chosen = []
    min_sep = max(bw, bh) * 2.4
    for idx in order:
        cx, cy = float(xs[idx]), float(ys[idx])
        if any((cx - a) ** 2 + (cy - b) ** 2 < min_sep ** 2 for a, b in chosen):
            continue
        b = box(cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2)
        if b.within(avail):
            chosen.append((cx, cy))
            if len(chosen) >= count:
                break
    return chosen


# ---------------------------------------------------------------- letters / names for small spaces
import os
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen

_FONT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts", "source-sans-3-latin-700-normal.woff2")
_tt = TTFont(_FONT)
_gs, _cmap, _hmtx = _tt.getGlyphSet(), _tt.getBestCmap(), _tt["hmtx"]
_UPM = _tt["head"].unitsPerEm
LABEL_MIN, LABEL_MAX, LABEL_PAD = 6.0, 17.0, 0.8   # font size range (pt) and clearance to the region edge (pt)


def _line_ink(text):
    """Ink bounds (x0, y0, x1, y1) of one line in font units, y up, origin at the first pen position."""
    x, box_ = 0, None
    for ch in text:
        g = _cmap[ord(ch)]
        bp = BoundsPen(_gs)
        _gs[g].draw(bp)
        if bp.bounds:
            b = (bp.bounds[0] + x, bp.bounds[1], bp.bounds[2] + x, bp.bounds[3])
            box_ = b if box_ is None else (min(box_[0], b[0]), min(box_[1], b[1]), max(box_[2], b[2]), max(box_[3], b[3]))
        x += _hmtx[g][0]
    return box_


def label_layout(text, size):
    """Where the text is drawn so that its INK is centred on (0, 0): returns (x_start, baseline_y, half_w, half_h)
    in pt, y down (SVG), for text-anchor start."""
    x0, y0, x1, y1 = _line_ink(text)
    k = size / _UPM
    return -(x0 + x1) / 2 * k, (y0 + y1) / 2 * k, (x1 - x0) / 2 * k, (y1 - y0) / 2 * k


def fit_label(poly, text, field=None):
    """Largest font size (LABEL_MAX..LABEL_MIN, 0.25 pt steps) at which the text's ink box, plus LABEL_PAD all round,
    fits inside poly. Centred at the region's polylabel; if the box does not fit there (long words in odd shapes),
    at the best spot place() finds. Words that do not fit across a tall narrow space are turned 90 degrees (read
    bottom to top); single letters always stand upright. Returns (cx, cy, size, rot) with rot 0 or -90, or None."""
    main = max(explode(poly), key=lambda p: p.area)
    pl = polylabel(main, 0.1)
    size = LABEL_MAX
    if field is not None:       # ink-aware: the largest size / rotation that keeps CLEAR_FIT pt from the printed lines
        rots = (0, -90) if len(text) > 1 else (0,)
        for clear in CLEAR_STEPS:
            size = LABEL_MAX
            while size >= LABEL_MIN - 1e-9:
                _, _, hw, hh = label_layout(text, size)
                for rot in rots:
                    w, h = (hw, hh) if rot == 0 else (hh, hw)
                    c = field.fit(poly, 2 * w, 2 * h, clear)
                    if c:
                        return c[0], c[1], size, rot
                size -= 0.25
        return None
    rots = (0, -90) if len(text) > 1 else (0,)
    while size >= LABEL_MIN - 1e-9:
        _, _, hw, hh = label_layout(text, size)
        for rot in rots:
            w, h = (hw, hh) if rot == 0 else (hh, hw)
            bw, bh = 2 * (w + LABEL_PAD), 2 * (h + LABEL_PAD)
            if box(pl.x - bw / 2, pl.y - bh / 2, pl.x + bw / 2, pl.y + bh / 2).within(poly):
                return pl.x, pl.y, size, rot
            pts = place(poly, Polygon(), bw, bh, 1, step=1.0)
            if pts:
                return pts[0][0], pts[0][1], size, rot
        size -= 0.25
    return None


# ---------------------------------------------------------------- distance to the printed ink
from PIL import Image
from scipy import ndimage

RES = 2            # raster pixels per pt for the ink field
CLEAR_FIT = 2.0    # pt of white kept between ink and a label / symbol when placing (pixel-sampled, so about 0.4 pt less in print)
CLEAR_STEPS = (2.0, 1.75, 1.6)   # clearances tried in turn (the first that lets a label of 6 pt or more fit)
CLEAR_MIN = 1.5    # pt: --check fails below this (same pessimistic measure; about 1.1 pt of real white; the owner floor is 0.8)


class InkField:
    """Distance (pt) from every point of the 540 x 500 canvas to the nearest printed ink: the line art PNG as it is
    printed, plus the ink polygons (slivers, trimmed feet). Sampled at RES pixels per pt."""

    def __init__(self, gray, art, ink_geom, w, h):
        self.nx, self.ny = int(w * RES) + 1, int(h * RES) + 1
        ink = np.zeros((self.ny, self.nx), bool)
        im = Image.fromarray(gray).resize((round(art["w"] * RES), round(art["h"] * RES)), Image.BOX)
        g = np.array(im) < 128
        x0, y0 = round(art["x"] * RES), round(art["y"] * RES)
        hh, ww = g.shape
        ink[y0:y0 + hh, x0:x0 + ww] |= g[:self.ny - y0, :self.nx - x0]
        xs, ys = (np.arange(self.nx) + .5) / RES, (np.arange(self.ny) + .5) / RES
        X, Y = np.meshgrid(xs, ys)
        ink |= shapely.contains_xy(ink_geom, X, Y)
        self.dist = ndimage.distance_transform_edt(~ink) / RES
        self.X, self.Y = X, Y

    def clearance(self, geom):
        """Smallest distance (pt) from the shape to any ink (pixel-sampled, pessimistic by about 0.4 pt)."""
        b = geom.buffer(0.4)
        minx, miny, maxx, maxy = b.bounds
        j0, j1 = max(int(minx * RES), 0), min(int(maxx * RES) + 2, self.nx)
        i0, i1 = max(int(miny * RES), 0), min(int(maxy * RES) + 2, self.ny)
        X, Y = self.X[i0:i1, j0:j1], self.Y[i0:i1, j0:j1]
        m = shapely.contains_xy(b, X, Y)
        return float(self.dist[i0:i1, j0:j1][m].min()) if m.any() else 99.0

    def fit(self, poly, w, h, clear):
        """Centre (cx, cy) of a w x h box that lies inside poly with `clear` pt to all ink (the point with the most room
        among the places where it fits), or None."""
        minx, miny, maxx, maxy = poly.bounds
        j0, j1 = max(int(minx * RES) - 1, 0), min(int(maxx * RES) + 2, self.nx)
        i0, i1 = max(int(miny * RES) - 1, 0), min(int(maxy * RES) + 2, self.ny)
        X, Y = self.X[i0:i1, j0:j1], self.Y[i0:i1, j0:j1]
        ok = shapely.contains_xy(poly, X, Y) & (self.dist[i0:i1, j0:j1] >= clear)
        bh, bw = int(np.ceil((h + 0.8) * RES)) | 1, int(np.ceil((w + 0.8) * RES)) | 1
        fits = ndimage.minimum_filter(ok.astype(np.uint8), size=(bh, bw), mode="constant", cval=0).astype(bool)
        if not fits.any():
            return None
        room = ndimage.distance_transform_edt(np.pad(ok, 1))[1:-1, 1:-1]
        room = np.where(fits, room, -1)
        i, j = np.unravel_index(np.argmax(room), room.shape)
        return float(X[i, j]), float(Y[i, j])

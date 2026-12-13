#!/usr/bin/env python3
"""Turn AI line art into colour-by-note regions (owner, 13 Dec 2026: Higgsfield draws the
picture, code places the notes; the answer key still comes from the same data).

    python3 tools/cbn_art.py <lineart.png> <coloured.png> <out.json> \
        --palette red=#D6402F,pink=#F48FB1,purple=#9467C9,yellow=#FFD94A,blue=#4F88DA \
        [--size 540x500] [--preview out-preview.png]

lineart.png   black outlines on white (no text, no shading), from Higgsfield
coloured.png  the same drawing coloured by Higgsfield with ONLY the palette colours
              (generate it from lineart.png as a reference image; see tpt/QUEUE.md)

Output JSON (PostScript points, y down, fitted and centred in W x H):
  {"W":540,"H":500,"regions":[{"id":0,"wkt":"POLYGON(...)","color":"red","area":1234.5,
    "inner_r":17.2}], "ink_wkt":"MULTIPOLYGON(...)", "stats":{...}}
Every white space of the drawing becomes one region; its colour is the palette colour
nearest to the median of that space in coloured.png. The black lines become `ink`
(pre-printed, never coloured). `staff_fits` says whether the --staff box fits inside the region
(gen.py's place() makes the final call); where it does not, the region gets the letter
name instead of a note on a staff (owner, 13 Dec 2026: "For the sections that are too
small, maybe just use the letter and not the note on staff").

How a product uses it: copy a colour-by-note product's gen.py; replace pictures.py with
a loader that reads these JSON files and returns, per picture, layers
[{"geom": region polygon, "color": name, "cuts": []}] and ink [ink polygon]. Keep
regions.py's place(); where place() returns no position for a staff, print the letter
at the region's polylabel instead, and check it fits.

Needs: pip install numpy pillow scipy scikit-image shapely
"""
import argparse, json, sys
import numpy as np
from PIL import Image
from scipy import ndimage
from skimage import measure
from shapely.geometry import Polygon
from shapely.ops import unary_union, polylabel
from shapely import affinity

MIN_REGION_PT2 = 40.0     # smaller white specks are merged into the ink


def hex_rgb(h):
    h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)


def mask_polygon(mask):
    """Polygon (with holes) of one connected pixel mask, in pixel coordinates."""
    pad = np.pad(mask, 1).astype(float)
    cs = measure.find_contours(pad, 0.5)
    polys = [Polygon(c[:, ::-1] - 1) for c in cs if len(c) >= 4]
    polys = [p.buffer(0) for p in polys]
    polys = [p for p in polys if not p.is_empty]
    if not polys:
        return Polygon()
    polys.sort(key=lambda p: -p.area)
    outer, holes = polys[0], [p for p in polys[1:] if polys[0].contains(p.representative_point())]
    return outer.difference(unary_union(holes)) if holes else outer


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('lineart'); ap.add_argument('coloured'); ap.add_argument('out')
    ap.add_argument('--palette', required=True)
    ap.add_argument('--size', default='540x500')
    ap.add_argument('--preview')
    ap.add_argument('--staff', default='34x41', help='staff box incl. margin, pt (B_SPACE 4.6: 6.6x4.6 by ~8x4.6, +2pt each side)')
    a = ap.parse_args()
    W, H = map(float, a.size.split('x'))
    pal = dict(kv.split('=') for kv in a.palette.split(','))
    palrgb = {k: hex_rgb(v) for k, v in pal.items()}

    g = np.array(Image.open(a.lineart).convert('L'))
    ph, pw = g.shape
    white = g > 128
    lab, n = ndimage.label(white)
    ref = np.array(Image.open(a.coloured).convert('RGB').resize((pw, ph)))
    s = min(W / pw, H / ph); ox, oy = (W - pw * s) / 2, (H - ph * s) / 2
    min_px = MIN_REGION_PT2 / (s * s)
    dt = ndimage.distance_transform_edt(white)
    sw, sh = map(float, a.staff.split('x'))
    kw, kh = max(1, int(sw / s)), max(1, int(sh / s))

    regions, dropped_margin, specks = [], 0, 0
    objs = ndimage.find_objects(lab)
    for i, sl in enumerate(objs, start=1):
        m = lab[sl] == i
        area = m.sum()
        if area < min_px:
            specks += 1; continue
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        touches = (x0 == 0) + (y0 == 0) + (x1 == pw) + (y1 == ph)
        if touches >= 3 and area / ((x1 - x0) * (y1 - y0)) < 0.25:
            dropped_margin += 1; continue          # white margin outside the drawing's frame
        er = ndimage.binary_erosion(m, iterations=6)
        pix = ref[sl][er if er.sum() > 30 else m]
        med = np.median(pix, axis=0)
        colour = min(palrgb, key=lambda k: ((palrgb[k] - med) ** 2).sum())
        poly = mask_polygon(m)
        poly = affinity.translate(poly, x0, y0)
        poly = affinity.affine_transform(poly, [s, 0, 0, s, ox, oy]).simplify(0.35).buffer(0)
        if poly.is_empty:
            continue
        inner = float(dt[sl][m].max()) * s
        fits = bool(m.shape[0] >= kh and m.shape[1] >= kw and ndimage.minimum_filter(np.pad(m, 1).astype(np.uint8), size=(kh, kw), mode='constant').any())
        regions.append({"color": colour, "poly": poly, "inner_r": round(inner, 2), "staff_fits": fits,
                        "dist": round(float(np.sqrt(((palrgb[colour] - med) ** 2).sum())), 1)})
    frame = unary_union([r["poly"] for r in regions]).envelope
    ink = frame.difference(unary_union([r["poly"].buffer(0.05) for r in regions]))
    out = {"W": W, "H": H, "regions": [], "ink_wkt": ink.wkt}
    for k, r in enumerate(regions):
        out["regions"].append({"id": k, "color": r["color"], "wkt": r["poly"].wkt,
                               "area": round(r["poly"].area, 1), "inner_r": r["inner_r"], "staff_fits": r["staff_fits"],
                               "colour_distance": r["dist"]})
    staff_ok = sum(r["staff_fits"] for r in regions)
    out["stats"] = {"regions": len(regions), "staff_size": staff_ok, "letter_size": len(regions) - staff_ok,
                    "specks_merged_into_ink": specks, "margin_dropped": dropped_margin,
                    "colours_used": sorted({r["color"] for r in regions}),
                    "worst_colour_distance": max((r["dist"] for r in regions), default=0)}
    json.dump(out, open(a.out, 'w'))
    print(json.dumps(out["stats"]))
    if a.preview:
        from PIL import ImageDraw
        sc = 3
        im = Image.new('RGB', (int(W * sc), int(H * sc)), 'white'); d = ImageDraw.Draw(im)
        for r in sorted(regions, key=lambda r: -r["poly"].area):   # big first; holes hold smaller regions
            c = tuple(int(x) for x in hex_rgb(pal[r["color"]]))
            for p in getattr(r["poly"], 'geoms', [r["poly"]]):
                d.polygon([(x * sc, y * sc) for x, y in p.exterior.coords], fill=c)
        lines = np.array(Image.open(a.lineart).convert('L').resize((int(pw * s * sc), int(ph * s * sc)))) < 128
        arr = np.array(im); oyx = (int(oy * sc), int(ox * sc))
        sub = arr[oyx[0]:oyx[0] + lines.shape[0], oyx[1]:oyx[1] + lines.shape[1]]
        sub[lines[:sub.shape[0], :sub.shape[1]]] = 0
        im = Image.fromarray(arr); d = ImageDraw.Draw(im)
        for r in regions:
            lx, ly = polylabel(max(getattr(r["poly"], 'geoms', [r["poly"]]), key=lambda q: q.area), 0.5).coords[0]
            d.text((lx * sc, ly * sc), 'S' if r["staff_fits"] else 'L', fill='black', anchor='mm')
        im.save(a.preview)


if __name__ == '__main__':
    main()

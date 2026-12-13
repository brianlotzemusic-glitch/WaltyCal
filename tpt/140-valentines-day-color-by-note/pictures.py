"""Valentine pictures for the colour-by-note set, drawn in code (hearts, an envelope, a candy box and similar plain shapes).

Style rules shared by all nine pictures (so they read as one product line):
  * every picture is a hero object on a simple scene, in a rounded frame
  * all outlines are one weight (the renderer strokes every region the same); no thick
    black strokes except small solid "ink" details: stems, eyes, antlers
  * shapes are soft and rounded
  * never more than five colours per picture (one per note in the key); every region is
    big enough for the largest note label (a staff of about 40 x 43 pt)
  * hearts and simple geometric objects only (envelope, candy box, balloons, card, gift box);
    no people, animals or instruments; no characters, brands or songs

Each picture is a list of layers in painter's order (bottom first). A layer is a shapely
geometry with a colour name; optional `cuts` split its visible part into more regions.
`ink` shapes are pre-printed black details (not regions). Coordinates are PostScript
points, y pointing down, on a W x H canvas.
"""
import math
import re
from shapely.geometry import Point, Polygon, LineString, box
from shapely import affinity
from shapely.ops import unary_union

W, H = 540, 500
OUTLINE = 1.6          # matches the stroke the renderer draws round every region


# ---------- geometry helpers ----------
def circle(cx, cy, r):
    return Point(cx, cy).buffer(r, quad_segs=32)


def ellipse(cx, cy, rx, ry, rot=0):
    e = affinity.scale(Point(0, 0).buffer(1, quad_segs=48), rx, ry)
    if rot:
        e = affinity.rotate(e, rot, origin=(0, 0))
    return affinity.translate(e, cx, cy)


def rrect(x0, y0, x1, y1, r):
    return box(x0 + r, y0 + r, x1 - r, y1 - r).buffer(r, quad_segs=12)


def _bez(p0, p1, p2, p3, n=22):
    out = []
    for k in range(1, n + 1):
        t = k / n
        u = 1 - t
        out.append((u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
                    u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]))
    return out


def path_points(d):
    """Sample an SVG-style path (absolute M L C Q Z only) into a list of points."""
    toks = re.findall(r"[MLCQZ]|-?\d+\.?\d*", d)
    pts, i, cmd, cur = [], 0, None, (0, 0)
    while i < len(toks):
        t = toks[i]
        if t in "MLCQZ":
            cmd = t
            i += 1
            if cmd == "Z":
                continue
        nums = lambda k: [float(x) for x in toks[i:i + k]]
        if cmd == "M" or cmd == "L":
            x, y = nums(2)
            i += 2
            cur = (x, y)
            pts.append(cur)
            cmd = "L"
        elif cmd == "C":
            a = nums(6)
            i += 6
            pts += _bez(cur, (a[0], a[1]), (a[2], a[3]), (a[4], a[5]))
            cur = (a[4], a[5])
        elif cmd == "Q":
            a = nums(4)
            i += 4
            c1 = (cur[0] + 2 / 3 * (a[0] - cur[0]), cur[1] + 2 / 3 * (a[1] - cur[1]))
            c2 = (a[2] + 2 / 3 * (a[0] - a[2]), a[3] + 2 / 3 * (a[1] - a[3]))
            pts += _bez(cur, c1, c2, (a[2], a[3]))
            cur = (a[2], a[3])
    return pts


def P(d):
    """Closed filled shape from path data."""
    return Polygon(path_points(d)).buffer(0)


def S(d, w=OUTLINE):
    """Thin ink line (same weight as the outline) from path data."""
    return LineString(path_points(d)).buffer(w / 2, quad_segs=6)


def line(d):
    return LineString(path_points(d))


def soft(g, r=6):
    """Round off corners: opening rounds convex corners, closing rounds concave ones."""
    return g.buffer(-r, quad_segs=10).buffer(2 * r, quad_segs=10).buffer(-r, quad_segs=10)


def stem(d, w=5.5):
    """Small solid black stem or curl."""
    return LineString(path_points(d)).buffer(w / 2, quad_segs=8)


def dot(cx, cy, r=6.5):
    return circle(cx, cy, r)


def eye(cx, cy, r=8.5):
    """Black eye with a small white highlight (a hole in the ink)."""
    hr = min(r * .3, 6.0)          # small enough that the hole never becomes a colouring space
    return circle(cx, cy, r).difference(circle(cx + r * .32, cy - r * .32, hr))


def rot(g, a, origin):
    return affinity.rotate(g, a, origin=origin)


def mv(g, dx, dy):
    return affinity.translate(g, dx, dy)


def mirror(g, cx=W / 2):
    return affinity.scale(g, -1, 1, origin=(cx, 0))


def sym(g, cx=W / 2):
    return unary_union([g, mirror(g, cx)])


def sector(cx, cy, r0, r1, a0, a1, n=30):
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((cx + r1 * math.cos(a), cy + r1 * math.sin(a)))
    for i in range(n, -1, -1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((cx + r0 * math.cos(a), cy + r0 * math.sin(a)))
    return Polygon(pts)


def polar(cx, cy, r, a):
    return (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))


def tube(centre_pts, radii, n=60):
    """Smooth tapering tube swept along a centre line (list of points) with radii list."""
    cl = LineString(centre_pts)
    parts = []
    for k in range(n + 1):
        t = k / n
        p = cl.interpolate(t, normalized=True)
        # piecewise-linear radius along the line
        x = t * (len(radii) - 1)
        j = min(int(x), len(radii) - 2)
        r = radii[j] + (radii[j + 1] - radii[j]) * (x - j)
        parts.append(circle(p.x, p.y, r))
    return unary_union(parts)


FRAME = rrect(0, 0, W, H, 28)


def L(geom, color, cuts=None):
    return {"geom": geom, "color": color, "cuts": cuts or []}


# ---------- shared scene pieces ----------
def hill(y, amp=14, left=-30, right=570):
    """Rolling ground, filled down to the bottom of the frame."""
    return P(f"M{left} {y + amp * .3} C 90 {y - amp} 200 {y - amp} 290 {y - amp * .1} "
             f"C 370 {y + amp * .7} 450 {y - amp * .9} {right} {y - amp * .2} L{right} 530 L{left} 530 Z")


def leaf_shape(length, width, bend=0.0):
    """Pointed leaf lying along +x from (0,0) to (length,0), with an optional bend."""
    h = width / 2
    return P(f"M0 0 C {length * .18} {-h * 1.05 - bend} {length * .62} {-h * 1.15 - bend} {length} 0 "
             f"C {length * .62} {h * 1.15 - bend} {length * .18} {h * 1.05 - bend} 0 0 Z")


def leaf_at(x, y, length, width, ang, bend=0.0):
    return rot(mv(leaf_shape(length, width, bend), x, y), ang, (x, y))


def scallops(cx, cy, r, n, rb, phase=0.0):
    return unary_union([circle(*polar(cx, cy, r, phase + k * 360 / n), rb) for k in range(n)])



# ---------- Valentine shapes ----------
def heart(cx, cy, w):
    """Heart with bounding-box width w, centred on (cx, cy) by its bounding box."""
    pts = []
    for k in range(121):
        t = 2 * math.pi * k / 120
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((x, y))
    g = Polygon(pts).buffer(0)
    x0, y0, x1, y1 = g.bounds
    k = w / (x1 - x0)
    g = affinity.scale(g, k, k, origin=(0, 0))
    x0, y0, x1, y1 = g.bounds
    return affinity.translate(g, cx - (x0 + x1) / 2, cy - (y0 + y1) / 2)


def hearts_ink(pts, w=18):
    return [heart(x, y, w) for x, y in pts]


def band(cx, cy, length, width, ang):
    """Rotated strip centred on (cx, cy)."""
    return rot(box(cx - length / 2, cy - width / 2, cx + length / 2, cy + width / 2), ang, (cx, cy))


# 1 ----------------------------------------------------------------- big heart
def big_heart():
    layers = [L(FRAME, "pink"), L(heart(270, 262, 440), "red"), L(heart(270, 262, 290), "white"), L(heart(270, 262, 150), "yellow")]
    ink = hearts_ink([(60, 58), (480, 58), (44, 440), (496, 440), (270, 40)], 20)
    return layers, ink


# 2 ----------------------------------------------------------------- envelope
def envelope():
    x0, x1, y0, y1, ym = 56, 484, 170, 420, 320
    left = Polygon([(x0, y0), (x0, y1), (270, ym)])
    right = Polygon([(x1, y0), (x1, y1), (270, ym)])
    bottom = Polygon([(x0, y1), (x1, y1), (270, ym - 2)])
    flap = Polygon([(x0, y0), (x1, y0), (270, ym + 10)])
    layers = [L(FRAME, "pink"), L(box(x0, y0, x1, y1), "white"), L(left, "white"), L(right, "white"), L(bottom, "yellow"),
              L(flap, "red"), L(heart(270, 286, 140), "purple")]
    ink = hearts_ink([(110, 74), (270, 54), (430, 74), (60, 460), (480, 460)], 22)
    return layers, ink


# 3 ----------------------------------------------------------------- candy box
def candy_box():
    layers = [L(FRAME, "white"), L(heart(270, 262, 480), "red"), L(heart(270, 262, 372), "pink")]
    for x, y, c in [(212, 206, "brown"), (328, 206, "yellow"), (212, 298, "yellow"), (328, 298, "brown")]:
        layers.append(L(circle(x, y, 42), c))
    ink = hearts_ink([(46, 46), (494, 46), (46, 454), (494, 454)], 20)
    return layers, ink


# 4 ----------------------------------------------------------------- heart balloons
def balloons():
    layers = [L(FRAME, "blue"), L(hill(462, 8), "green")]
    ink = []
    for x, y, w, c in [(104, 190, 196, "red"), (270, 148, 236, "pink"), (436, 196, 196, "purple")]:
        layers.append(L(heart(x, y, w), c))
        hy = y + w * 0.46
        ink.append(S(f"M{x} {hy:.0f} C {x} {hy + 70:.0f} 270 {hy + 40:.0f} 270 430", 3.2))
    ink.append(rrect(256, 418, 284, 436, 5))
    ink += hearts_ink([(40, 40), (500, 40), (150, 60), (400, 40)], 16)
    return layers, ink


# 5 ----------------------------------------------------------------- heart bunting
def bunting():
    layers = [L(FRAME, "pink")]
    ink = [S("M-20 34 C 140 120 400 120 560 34", 3.4), S("M-20 250 C 140 330 400 330 560 250", 3.4)]
    row1 = [(100, 178, "red"), (270, 202, "white"), (440, 178, "purple")]
    row2 = [(180, 372, "yellow"), (360, 372, "red")]
    for x, y, c in row1 + row2:
        layers.append(L(heart(x, y, 150), c))
    for x, y in [(100, 98), (270, 112), (440, 98)]:
        ink.append(S(f"M{x} {y} L{x} {y + 52}", 3.2))
    for x, y in [(180, 314), (360, 314)]:
        ink.append(S(f"M{x} {y - 10} L{x} {y + 6}", 3.2))
    ink += hearts_ink([(40, 320), (500, 320), (270, 460), (50, 470), (490, 470)], 16)
    return layers, ink


# 6 ----------------------------------------------------------------- nested hearts
def nested_hearts():
    layers = [L(FRAME, "white"), L(heart(270, 256, 480), "red"), L(heart(270, 256, 350), "pink"), L(heart(270, 256, 220), "purple")]
    ink = hearts_ink([(46, 46), (494, 46), (46, 454), (494, 454)], 20)
    return layers, ink


# 7 ----------------------------------------------------------------- striped heart
def striped_heart():
    h = heart(270, 258, 450)
    cols = ["red", "pink", "yellow", "purple"]
    layers = [L(FRAME, "white")]
    for k in range(-2, 3):
        strip = band(270 + k * 100, 258, 100, 700, 12)
        layers.append(L(h.intersection(strip), cols[(k + 2) % len(cols)]))
    ink = hearts_ink([(46, 46), (494, 46), (46, 454), (494, 454)], 20)
    return layers, ink


# 8 ----------------------------------------------------------------- valentine card
def valentine_card():
    layers = [L(FRAME, "yellow"), L(rrect(70, 58, 470, 442, 18), "white"), L(heart(270, 244, 320), "red"), L(heart(270, 244, 170), "pink")]
    ink = [rrect(150, 410, 390, 416, 3)] + hearts_ink([(116, 106), (424, 106), (116, 394), (424, 394)], 28)
    return layers, ink


# 9 ----------------------------------------------------------------- gift box
def gift_box():
    layers = [L(FRAME, "pink"), L(box(-10, 436, 550, 510), "white")]
    bx0, bx1 = 92, 448
    layers.append(L(rrect(bx0 + 14, 262, bx1 - 14, 428, 6), "red"))
    layers.append(L(rrect(bx0 - 8, 190, bx1 + 8, 274, 8), "purple"))
    layers.append(L(box(235, 262, 305, 428), "yellow"))
    layers.append(L(box(235, 190, 305, 274), "yellow"))
    layers.append(L(unary_union([ellipse(200, 168, 66, 40, -22), ellipse(340, 168, 66, 40, 22), circle(270, 180, 36)]), "yellow"))
    ink = hearts_ink([(60, 70), (480, 70), (60, 160), (480, 160), (270, 60)], 18)
    return layers, ink


PICTURES = [
    ("heart", "Big Heart", big_heart),
    ("envelope", "Envelope", envelope),
    ("candybox", "Candy Box", candy_box),
    ("balloons", "Heart Balloons", balloons),
    ("bunting", "Heart Bunting", bunting),
    ("nested", "Nested Hearts", nested_hearts),
    ("striped", "Striped Heart", striped_heart),
    ("card", "Valentine Card", valentine_card),
    ("giftbox", "Gift Box", gift_box),
]

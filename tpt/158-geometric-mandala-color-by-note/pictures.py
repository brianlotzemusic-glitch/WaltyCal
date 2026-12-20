"""Geometric mandalas for the colour-by-note set: six pictures drawn entirely in code (no image files).

Every mandala is a set of boundary lines (concentric circles, radial lines, circle arcs, zig-zags, triangles,
diamonds, petals) on a 540 x 500 canvas centred on (CX, CY). The lines are noded and polygonised: every enclosed
face is one colourable space. Line weight is real ink (a buffered line), so a space is the face minus half a line
weight on each side, exactly as printed.

`load(slug)` returns what gen.py's region code expects: `layers` (one per space: {"geom", "color", "cuts": [],
"src_id"}) and `ink` (a list with the shapely ink polygon). Colours are given to whole symmetry classes of spaces
(`colour_classes`) so each mandala keeps its rotational and mirror pattern, and no two spaces that share an edge
have the same colour (checked here and again by gen.py --check).
"""
import itertools
import math
import random

from shapely.geometry import LineString, Point, Polygon, MultiLineString, box
from shapely.ops import unary_union, polygonize
from shapely import affinity

W, H = 540, 500
CX, CY = 270.0, 250.0
R_OUT = 242.0
FRAME = box(-5, -5, W + 5, H + 5)
LINE_W = 1.9            # pt: weight of every interior line
OUT_W = 3.4             # pt: weight of the outer circle
MIN_SPACE = 150.0
PALETTE = ("red", "yellow", "green", "blue", "purple")


# ---------------------------------------------------------------- primitives (y down, angle 0 = up, clockwise)
def P(r, t):
    return (CX + r * math.sin(t), CY - r * math.cos(t))


def deg(a):
    return math.radians(a)


def circle(r, cx=CX, cy=CY, n=360):
    pts = [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
    return LineString(pts + [pts[0]])


def arc_pts(cx, cy, r, a0, a1, step=1.0):
    """Points of a circle arc from angle a0 to a1 (radians, standard maths angle, y down)."""
    n = max(2, int(abs(a1 - a0) / math.radians(step)))
    return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


def arc_through(p, q, bulge_centre):
    """Arc of the circle centred at bulge_centre from p to q (the short way); both points must be at equal distance."""
    cx, cy = bulge_centre
    r = math.hypot(p[0] - cx, p[1] - cy)
    a0, a1 = math.atan2(p[1] - cy, p[0] - cx), math.atan2(q[1] - cy, q[0] - cx)
    d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
    return LineString(arc_pts(cx, cy, r, a0, a0 + d))


def seg(p, q):
    return LineString([p, q])


def rotated(lines, n):
    out = []
    for k in range(n):
        for l in lines:
            out.append(affinity.rotate(l, 360.0 * k / n, origin=(CX, CY)))
    return out


def ring_arc(r, t0, t1):
    """Arc of the circle of radius r about the centre from clock angle t0 to t1 (radians)."""
    n = max(2, int(abs(t1 - t0) / math.radians(1)))
    return LineString([P(r, t0 + (t1 - t0) * i / n) for i in range(n + 1)])


def poly_lines(pts):
    return [seg(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]


# ---------------------------------------------------------------- the six mandalas
# Each returns (lines, n): the lines and the rotational order of the pattern.
def radial(r0, r1, a):
    return seg(P(r0, a), P(r1, a))


def zigzag(r_in, r_out, m, off=0.0):
    """Closed zig-zag with m teeth: points touch r_in at angle k/m and r_out half a tooth later."""
    pts = []
    for k in range(m):
        pts.append(P(r_in, (k + off) * 2 * math.pi / m))
        pts.append(P(r_out, (k + off + 0.5) * 2 * math.pi / m))
    return LineString(pts + [pts[0]])


def spokes(r0, r1, m, off=0.0):
    return [radial(r0, r1, (k + off) * 2 * math.pi / m) for k in range(m)]


def m_rings():
    """Four rings of brick-offset cells round a disc cut in four: the cells are about 50 pt thick."""
    L = [circle(R_OUT), circle(190), circle(138), circle(86)]
    L += spokes(190, R_OUT, 24) + spokes(138, 190, 16, 0.5) + spokes(86, 138, 12)
    L += [radial(0, 86, k * math.pi / 2) for k in range(4)]
    return L, 4


def m_triangles():
    L = [circle(R_OUT), circle(146), circle(92)]
    L += [zigzag(146, R_OUT, 12)]
    L += spokes(92, 146, 12, 0.5)
    L += [radial(0, 92, (k + 0.5) * math.pi / 3) for k in range(6)]
    return L, 6


def m_diamonds():
    """Nested diamonds (squares turned 45 degrees) in a circle; the corners of the biggest touch the rim."""
    L = [circle(R_OUT)]
    cr = [R_OUT, 161.0, 80.0]
    for r in cr:
        L += poly_lines([P(r, k * math.pi / 2) for k in range(4)])
    for k in range(4):                         # the two diagonals of the squares = the axes: corner to corner
        L.append(radial(0, R_OUT, k * math.pi / 2))
    # cross cuts of the rings: on every side of the outer ring 3 cuts, on every side of the middle ring 2 cuts
    def side_pts(r_out, r_in, k, frac):
        a0, a1 = k * math.pi / 2, (k + 1) * math.pi / 2
        po0, po1 = P(r_out, a0), P(r_out, a1)
        pi0, pi1 = P(r_in, a0), P(r_in, a1)
        return ((po0[0] + (po1[0] - po0[0]) * frac, po0[1] + (po1[1] - po0[1]) * frac),
                (pi0[0] + (pi1[0] - pi0[0]) * frac, pi0[1] + (pi1[1] - pi0[1]) * frac))
    for k in range(4):
        for frac in (0.25, 0.5, 0.75):
            p, q = side_pts(R_OUT, 161.0, k, frac)
            L.append(seg(p, q))
        for frac in (1 / 3, 2 / 3):
            p, q = side_pts(161.0, 80.0, k, frac)
            L.append(seg(p, q))
    # the circle segments outside the biggest diamond: each cut in two on the diagonal-free axis (the side's mid-line)
    for k in range(4):
        a = (k + 0.5) * math.pi / 2
        L.append(radial(R_OUT / math.sqrt(2) * 1.0, R_OUT, a))
    return L, 4


def lens(r0, r1, a, half, bulge):
    """A petal on the axis at angle a from radius r0 to r1: two circle arcs of radius `bulge` through both tips."""
    p0, p1 = P(r0, a), P(r1, a)
    mid = P((r0 + r1) / 2, a)
    dx, dy = math.cos(a), math.sin(a)
    off = math.sqrt(bulge * bulge - half * half)
    out = []
    for s_ in (1, -1):
        c = (mid[0] - s_ * off * dx, mid[1] - s_ * off * dy)
        out.append(arc_through(p0, p1, c))
    return out


def m_petals():
    """Seed of life (seven circles of one size) with a ring of cells round it, cut by spokes that start on the circles."""
    rho = 95.0
    pts = [(0.0, 0.0)]
    for k in range(6):
        a = k * math.pi / 3
        pts.append((rho * math.sin(a), -rho * math.cos(a)))
    discs = unary_union([Point(CX + x, CY + y).buffer(rho + 0.15, 128) for x, y in pts])
    L = [circle(R_OUT)] + [circle(rho + 0.15, CX + x, CY + y) for x, y in pts]
    for k in range(18):
        a = (k + 0.5) * 2 * math.pi / 18
        hit = discs.boundary.intersection(seg(P(0, a), P(R_OUT, a)))
        pts_ = [g for g in (hit.geoms if hasattr(hit, "geoms") else [hit]) if not g.is_empty]
        r0 = max(math.hypot(g.x - CX, g.y - CY) for g in pts_)
        L.append(radial(r0 - 0.3, R_OUT, a))
    return L, 6


def m_circles():
    n = 6
    d = R_OUT / (1 + math.sin(math.pi / n))
    rho = d * math.sin(math.pi / n) + 0.25          # circles overlap by half a point: they touch, and meet the rim
    L = [circle(R_OUT), circle(34)]
    for k in range(n):
        a = k * 2 * math.pi / n
        c = P(d, a)
        L.append(circle(rho, c[0], c[1]))
        L.append(radial(d - rho - 1.0, d + rho + 1.0, a))                 # diameter along the axis
        pa = (c[0] + math.cos(a) * (rho + 1), c[1] + math.sin(a) * (rho + 1))
        pb = (c[0] - math.cos(a) * (rho + 1), c[1] - math.sin(a) * (rho + 1))
        L.append(seg(pa, pb))                                              # diameter across the axis
    # spokes from the little centre circle to the points where neighbouring circles touch
    for k in range(n):
        a = (k + 0.5) * 2 * math.pi / n
        L.append(radial(34, d * math.cos(math.pi / n), a))
        L.append(radial(d * math.cos(math.pi / n), R_OUT, a))          # splits the rim gap in two
    return L, n


def m_star():
    n = 8
    r1 = 190.0
    ro = r1 * math.cos(math.pi / 4) / math.cos(math.pi / 8)         # octagon corner radius
    L = [circle(R_OUT), circle(50), circle(95)]
    for k in range(4):                                                # two squares: an eight-point star
        for off in (0.0, 0.5):
            a0 = (k + off) * math.pi / 2
            L.append(seg(P(r1, a0), P(r1, a0 + math.pi / 2)))
    L = L[:3] + [LineString([P(r1, (k + off) * math.pi / 2) for k in range(4)] + [P(r1, off * math.pi / 2)]) for off in (0.0, 0.5)]
    for k in range(8):
        a = (k + 0.5) * 2 * math.pi / 8
        L.append(radial(50, ro, a))                                   # to the octagon corners
        L.append(radial(ro, R_OUT, a))                                # valley spokes
        L.append(radial(r1, R_OUT, k * 2 * math.pi / 8))              # tip spokes
    return [circle(R_OUT), circle(50), circle(95)] + L[3:], n


MANDALAS = [
    ("rings", "Bullseye Rings", m_rings),
    ("triangles", "Triangle Star", m_triangles),
    ("diamonds", "Nested Diamonds", m_diamonds),
    ("petals", "Petal Flower", m_petals),
    ("circles", "Circle Garland", m_circles),
    ("star", "Eight-Point Star", m_star),
]


def node(lines, tol=0.4):
    """Snap every line to the end points of all the others, so lines that should meet really do."""
    from shapely import snap
    from shapely.geometry import MultiPoint
    pts = MultiPoint([Point(c) for l in lines for c in (l.coords[0], l.coords[-1])] +
                     [Point(c) for l in lines for c in list(l.coords)[1:-1:1] if len(l.coords) <= 12])
    out = []
    for l in lines:
        s = snap(l, pts, tol)
        if l.is_closed:                     # snapping may move the first vertex of a ring: keep it closed
            c = list(s.coords)
            c[-1] = c[0]
            s = LineString(c)
        out.append(s)
    return out


def faces_of(lines):
    u = unary_union(node(lines))
    return [f for f in polygonize(u)]


# ---------------------------------------------------------------- spaces, symmetry classes, colours
ART = {}        # slug -> placement of the drawing on the canvas (the whole canvas; nothing is an image file)
META = {}       # slug -> {"n": fold, "adj": set of (i, j), "classes": {face id: class id}, "faces": raw faces}


def _is_rim(line):
    return line.bounds[2] - line.bounds[0] > 2 * R_OUT - 1


def _union_find(n):
    p = list(range(n))

    def find(x):
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x
    return p, find


def _orbits(faces, n):
    """Faces grouped by the pattern's symmetry (rotation by 360/n and mirror left-right about the vertical axis)."""
    p, find = _union_find(len(faces))
    cache = [f.buffer(0) for f in faces]

    def same(a, b):
        return a.symmetric_difference(b).area < 0.004 * max(a.area, b.area) + 0.5

    def image(f, op):
        return affinity.rotate(f, 360.0 / n, origin=(CX, CY)) if op == "rot" else affinity.scale(f, xfact=-1, yfact=1, origin=(CX, CY))

    for op in ("rot", "mir"):
        for i, f in enumerate(cache):
            g = image(f, op)
            for j, h in enumerate(cache):
                if abs(g.area - h.area) < 0.01 * h.area + 0.5 and g.centroid.distance(h.centroid) < 1.0 and same(g, h):
                    ra, rb = find(i), find(j)
                    if ra != rb:
                        p[ra] = rb
                    break
    return [find(i) for i in range(len(faces))]


def _adjacent(faces):
    adj = set()
    for i, j in itertools.combinations(range(len(faces)), 2):
        if faces[i].distance(faces[j]) < 0.05:
            if faces[i].boundary.intersection(faces[j].boundary).length > 3.0:
                adj.add((i, j))
    return adj


def _colour_classes(slug, faces, n, adj):
    """Class of every face: its symmetry orbit, split in two by alternate position when the orbit touches itself."""
    orb = _orbits(faces, n)
    cls = {}
    for o in sorted(set(orb)):
        mem = [i for i in range(len(faces)) if orb[i] == o]
        touch = any((a, b) in adj for a in mem for b in mem if a < b)
        if not touch:
            for i in mem:
                cls[i] = (o, 0)
        else:
            def ang(i):
                c = faces[i].centroid
                return round(math.atan2(c.x - CX, CY - c.y) % (2 * math.pi), 6)
            for rank, i in enumerate(sorted(mem, key=ang)):
                cls[i] = (o, rank % 2)
    return cls


def _colouring(slug, cls, adj, ncol=5):
    ids = sorted(set(cls.values()))
    nb = {c: set() for c in ids}
    for a, b in adj:
        if cls[a] == cls[b]:
            raise ValueError(f"{slug}: touching spaces {a} and {b} share a symmetry class")
        nb[cls[a]].add(cls[b])
        nb[cls[b]].add(cls[a])
    rng = random.Random(f"mandala-{slug}")
    best = None
    for attempt in range(300):
        order = sorted(ids, key=lambda c: (-len(nb[c]), rng.random()))
        col = {}

        def solve(k):
            if k == len(order):
                return True
            c = order[k]
            opts = [x for x in range(ncol) if all(col.get(m) != x for m in nb[c])]
            rng.shuffle(opts)
            for x in opts:
                col[c] = x
                if solve(k + 1):
                    return True
                del col[c]
            return False
        if not solve(0):
            continue
        used = len(set(col.values()))
        weight = [0] * ncol
        for c in ids:
            weight[col[c]] += 1
        score = (used, -(max(weight) - min(w for w in weight if w)))
        if best is None or score > best[0]:
            best = (score, dict(col))
        if used == ncol and score[1] >= -2:
            break
    if best is None:
        raise ValueError(f"{slug}: cannot colour the classes with {ncol} colours")
    return best[1]


def load(slug, fn):
    lines, n = fn()
    raw = [f for f in faces_of(lines) if f.area > 5.0]
    ink_lines = [l.buffer(OUT_W / 2 if _is_rim(l) else LINE_W / 2, cap_style=1, join_style=1, quad_segs=8) for l in lines]
    ink_u = unary_union(ink_lines)
    keep, faces = [], []
    for f in raw:
        g = f.difference(ink_u)
        if g.is_empty:
            continue
        parts = [p for p in (g.geoms if hasattr(g, "geoms") else [g]) if p.area > 1.0]
        if not parts:
            continue
        g = max(parts, key=lambda p: p.area)
        if g.area < MIN_SPACE:
            raise ValueError(f"{slug}: a space of only {g.area:.0f} pt2 near ({f.centroid.x:.0f},{f.centroid.y:.0f})")
        keep.append(f)
        faces.append(g)
    adj = _adjacent(keep)
    cls = _colour_classes(slug, keep, n, adj)
    col = _colouring(slug, cls, adj)
    order = list(PALETTE)
    random.Random(f"palette-{slug}").shuffle(order)
    layers = []
    for i, g in enumerate(faces):
        layers.append({"geom": g, "color": order[col[cls[i]]], "cuts": [], "src_id": i})
    META[slug] = {"n": n, "adj": adj, "classes": cls, "faces": keep}
    ART[slug] = {"x": CX - 246.0, "y": CY - 246.0, "w": 492.0, "h": 492.0}
    return layers, [ink_u]


def _make(slug, title, fn):
    cache = []

    def run():
        if not cache:
            cache.append(load(slug, fn))
        return cache[0]
    return run


PICTURES = [(slug, title, _make(slug, title, fn)) for slug, title, fn in MANDALAS]

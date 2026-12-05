"""Drum parts that grow the players: snare and bass drum rudiments (rolls, flams, drags, paradiddles) that change from example to example, and a separate
auxiliary-percussion book (cymbals, triangle, tambourine, shaker, wood block). Layers on top of compose.perc_bar, which still supplies the groove,
the section crashes and the timpani. Deterministic: the same piece always gets the same drum plan.
   perc_bar2(c, style, spec)  -> {"sd": [...], "bd": [...], "tp": [...], "ax": [...]}
   make_plan(piece)           -> plan dict (rudiments featured in this example, the aux instrument of each section)
   drum_note(piece, which)    -> focus note for the percussion books ('snd' snare + bass drum, 'aux')"""
import random
from compose import perc_bar, mkev, HL

# rudiment: (first level at which it appears, label printed above its first use, how it is written)
RUD = {"buzz": (1.5, "buzz roll"), "flam": (1.8, "flam"), "r5": (2.1, "5-stroke roll"), "drag": (2.1, "drag"), "flamtap": (2.4, "flam tap"),
       "para": (2.6, "paradiddle"), "r7": (2.7, "7-stroke roll"), "r9": (2.9, "9-stroke roll")}
HOW = {"buzz": "a smooth, closed (buzz) roll: press the sticks lightly and let the sound stay even from start to finish",
       "flam": "a flam: a quiet grace note played from a low stick just before the main note, which comes from a high stick; the two sounds are almost together",
       "r5": "a 5-stroke roll: two double strokes and an accented final note, written as four sixteenths and an accent",
       "drag": "a drag: two quick grace notes before the main note; keep the two small notes soft and close, then play the main note strongly",
       "flamtap": "flam taps: a flam, then a single tap, with hands alternating; keep the taps lighter than the flams",
       "para": "a paradiddle (R L R R, L R L L): the accent falls on the first note of each group, and the hands alternate through it",
       "r7": "a 7-stroke roll: three double strokes and an accented final note",
       "r9": "a 9-stroke roll: four double strokes and an accented final note"}

# the instrument each style likes (the seed picks one, different examples pick different ones)
STYLE_AUX = {"march": ["cym", "tamb", "cymr", "tri"], "waltz": ["tri", "cymr", "tamb", "mar"], "swing": ["ride"], "jig": ["tamb", "tri", "cym"],
             "rock": ["cymr", "tamb", "mar"], "latin": ["mar", "tamb", "wbh", "cymr"], "drive": ["cym", "cymr", "tamb"],
             "pulse": ["tamb", "wbh", "mar", "tri"], "walk": ["wbh", "mar", "tamb", "tri"], "sync": ["tamb", "mar", "wbh", "cymr"],
             "homo": ["cymr", "tri"], "half": ["cymr", "tri"]}
AUX_NAME = {"ride": "Ride cymbal", "cym": "Crash cymbals", "cymr": "Suspended cymbal", "tri": "Triangle", "tamb": "Tambourine", "mar": "Shaker", "wbh": "Wood block"}
AUX_HOW = {"ride": "Play the swing ride pattern: a quarter on 1, then 2 and the 'and' of 2 together, a quarter on 3, then 4 and the 'and' of 4; the pairs are swung (long-short), and the crash marked Cr. replaces the ride on the downbeat.", "cym": "Hold the cymbals loosely, let them ring, and stop the sound on the rests; play the marked beats only.",
           "cymr": "Use soft mallets or a stick: a roll swells from nothing, and a single stroke is a clean, short sound.",
           "tri": "Hold the triangle by the clip and strike it near the bottom corner; let it ring and keep every stroke light and even.",
           "tamb": "Hold the tambourine at an angle, strike it with your fingertips or the heel of your hand, and shake it for the long notes.",
           "mar": "Keep the shaker small and quick: the accented notes come from a firmer push, and the rest are barely heard.",
           "wbh": "Strike the wood block near the edge with a medium stick; play short, dry notes that never cover the melody."}
STYLE_ROLE = {"march": "a steady two-step pulse", "waltz": "a gentle lilt on beats 2 and 3", "swing": "a light, rolling pulse (swing the eighth notes)",
              "jig": "a bouncy, dancing pulse", "rock": "a steady backbeat", "latin": "a light, even, off-beat dance",
              "drive": "an energetic, driving pulse", "pulse": "an even pulse that never rushes", "walk": "a walking pulse that moves with the bass line",
              "sync": "a syncopated, offbeat pulse", "homo": "a subtle accent on the strong beats", "half": "quiet, long strokes under the melody"}

# ------------------------------------------------------------------ plan
def make_plan(piece):
    lv = piece.level; rng = random.Random(piece.num * 7919 + 13)
    avail = sorted((k for k, (mn, _) in RUD.items() if mn <= lv + 1e-9), key=lambda k: RUD[k][0])
    newest = avail[-1]; k = 1 if lv < 2.1 else 2 if lv < 2.7 else 3
    older = [a for a in avail[:-1]]; rng.shuffle(older)
    feat = [newest] + older[:k - 1]
    if len(avail) > 1 and "buzz" not in feat and rng.random() < 0.5: feat.append("buzz")
    aux = {}
    for si, sec in enumerate(piece.sections):
        opts = STYLE_AUX.get(sec.style, ["cymr"])
        # one example, one or two instruments: keep the first section's instrument if it also suits this style
        first = aux.get(0)
        aux[si] = first if (first in opts and rng.random() < 0.6) else rng.choice(opts)
    return {"rud": feat, "aux": aux, "seed": piece.num, "seen": set(), "used": [], "aux_label": None, "aux_used": []}

LAST = {}          # piece number -> the plan of its latest build (what was really written)

def drum_note(piece, which):
    """focus note for a percussion book, from the rudiments and instruments that really appear in the example"""
    from build import build
    build(piece); plan = LAST[piece.num]; styles = [s.style for s in piece.sections]
    base = next((s for s in styles if s not in HL), styles[0]); role = STYLE_ROLE.get(base, "a steady pulse")
    if which == "aux":
        used = plan["aux_used"] or [plan["aux"][0]]; uniq = []
        for i in used:
            if i not in uniq: uniq.append(i)
        first = uniq[0]
        names = " and ".join(AUX_NAME[i] for i in uniq[:2])
        more = "".join(" " + AUX_HOW[i] for i in uniq[1:2])
        return f"{names}. {AUX_HOW[first]}{more} Play {role}, and listen so that you add colour without covering the melody."
    used = []
    for r in plan["used"]:
        if r not in used: used.append(r)
    if used:
        tail = f" This example features {HOW[used[0]]}."
        if len(used) > 1: tail += " It also uses " + " and ".join(HOW[r].split(":")[0] for r in used[1:3]) + "."
    else: tail = " Keep the strokes even, the accents clear and the entrances clean."
    bd = {"march": "Bass drum: two short, firm steps per bar with the tuba.", "waltz": "Bass drum: soft and round on beat 1 of every bar.",
          "swing": "Bass drum: feather the beats, very light.", "jig": "Bass drum: the first beat of each group.",
          "rock": "Bass drum: lock with the bass line.", "latin": "Bass drum: lock with the bass line, soft and short.",
          "drive": "Bass drum: strong and short on every group."}.get(base, "Bass drum: support the bass line and match its note lengths.")
    return f"Snare: {role}." + tail + " " + bd


# ------------------------------------------------------------------ banks of one-bar snare / bass drum cells (tick, duration, accent)
SN = {48: [[(12, 12, ">"), (36, 12, ">")], [(0, 12), (12, 12), (24, 12), (36, 12)], [(0, 6), (6, 6), (12, 12, ">"), (24, 6), (30, 6), (36, 12, ">")],
           [(0, 18, ">"), (18, 6), (24, 12, ">"), (36, 12)], [(6, 6), (18, 6), (30, 6), (42, 6)], [(0, 12, ">"), (24, 6), (30, 6), (36, 12, ">")],
           [(12, 12), (24, 6), (30, 6), (36, 6), (42, 6)], [(0, 24, ">"), (24, 12), (36, 12)],
           [(0, 6, ">"), (6, 6), (12, 6), (18, 6), (24, 6, ">"), (30, 6), (36, 6), (42, 6)]],
      36: [[(12, 12), (24, 12)], [(0, 12), (12, 12), (24, 12)], [(12, 6), (18, 6), (24, 12, ">")], [(0, 12, ">"), (24, 6), (30, 6)],
           [(12, 12, ">"), (24, 6), (30, 6)], [(0, 6), (6, 6), (12, 12), (24, 12, ">")]],
      24: [[(12, 12)], [(0, 12), (12, 12)], [(0, 6), (6, 6), (12, 12, ">")], [(12, 6), (18, 6)], [(0, 12, ">"), (12, 6), (18, 6)]]}
BD = {48: [[(0, 24), (24, 24)], [(0, 12), (24, 12)], [(0, 24), (24, 12), (36, 12)], [(0, 36)], [(0, 12), (12, 12), (24, 24)], [(0, 24), (36, 12)]],
      36: [[(0, 12)], [(0, 24)], [(0, 12), (24, 12)], [(0, 36)], [(0, 12), (12, 12)], [(0, 18), (18, 18)]],
      24: [[(0, 12)], [(0, 24)], [(0, 12), (12, 12)], [(12, 12)], [(0, 18), (18, 6)], [(0, 6), (6, 6), (12, 12)]]}
VARY_SN = {"march", "waltz", "drive", "pulse", "walk", "sync", "homo", "half"}
VARY_BD = {"march", "waltz", "drive", "pulse", "walk", "sync", "homo", "half"}

# ------------------------------------------------------------------ rudiment fills: (start tick, [(t, dur, accent, grace, sticking)], roll)
# stickings follow the standard rudiment charts (starting on the left so that the accent lands on the right hand where possible)
def _s(t0, n, stk, art_first=""):          # n sixteenths from t0, one sticking letter each
    return [(t0 + 3 * k, 3, art_first if k == 0 else "", 0, stk[k]) for k in range(n)]

def rud_fill(name, T, comp):
    """-> (start_tick, hits, roll) for the end of a bar of T ticks, or None if the figure does not fit this bar"""
    if comp and T == 36:     # 6/8: two dotted-quarter groups
        return {"buzz": (18, [(18, 18, ">", 0, "")], True), "flam": (18, [(18, 6, "", 1, "R"), (24, 6, "", 0, "L"), (30, 6, ">", 1, "R")], False),
                "drag": (18, [(18, 6, "", 0, "R"), (24, 6, "", 0, "L"), (30, 6, ">", 2, "R")], False), "r5": (18, _s(18, 4, "LLRR") + [(30, 6, ">", 0, "L")], False),
                "r7": (12, _s(12, 6, "LLRRLL") + [(30, 6, ">", 0, "R")], False), "r9": (6, _s(6, 8, "LLRRLLRR") + [(30, 6, ">", 0, "L")], False),
                "flamtap": (18, [(18, 6, "", 1, "R"), (24, 6, "", 0, "L"), (30, 6, "", 1, "L")], False), "para": (18, [(18, 6, ">", 0, "R"), (24, 6, "", 0, "L"), (30, 6, "", 0, "R")], False)}.get(name)
    if T == 48:
        return {"buzz": (24, [(24, 24, ">", 0, "")], True), "flam": (24, [(24, 12, "", 1, "R"), (36, 12, ">", 1, "L")], False),
                "drag": (24, [(24, 12, "", 0, "R"), (36, 12, ">", 2, "L")], False), "r5": (24, _s(24, 4, "LLRR") + [(36, 12, ">", 0, "L")], False),
                "r7": (18, _s(18, 6, "LLRRLL") + [(36, 12, ">", 0, "R")], False), "r9": (12, _s(12, 8, "LLRRLLRR") + [(36, 12, ">", 0, "L")], False),
                "flamtap": (24, [(24, 6, "", 1, "R"), (30, 6, "", 0, "L"), (36, 6, "", 1, "L"), (42, 6, "", 0, "R")], False),
                "para": (24, _s(24, 4, "RLRR", ">") + _s(36, 4, "LRLL", ">"), False)}.get(name)
    if T == 36:
        return {"buzz": (12, [(12, 24, ">", 0, "")], True), "flam": (12, [(12, 12, "", 1, "R"), (24, 12, ">", 1, "L")], False),
                "drag": (12, [(12, 12, "", 0, "R"), (24, 12, ">", 2, "L")], False), "r5": (12, _s(12, 4, "LLRR") + [(24, 12, ">", 0, "L")], False),
                "r7": (6, _s(6, 6, "LLRRLL") + [(24, 12, ">", 0, "R")], False),
                "flamtap": (12, [(12, 6, "", 1, "R"), (18, 6, "", 0, "L"), (24, 6, "", 1, "L"), (30, 6, "", 0, "R")], False),
                "para": (12, _s(12, 4, "RLRR", ">") + _s(24, 4, "LRLL", ">"), False)}.get(name)
    if T == 24:
        return {"buzz": (12, [(12, 12, ">", 0, "")], True), "flam": (12, [(12, 12, ">", 1, "R")], False), "drag": (12, [(12, 12, ">", 2, "R")], False),
                "r5": (0, _s(0, 4, "LLRR") + [(12, 12, ">", 0, "L")], False), "flamtap": (12, [(12, 6, "", 1, "R"), (18, 6, "", 0, "L")], False),
                "para": (0, _s(0, 4, "RLRR", ">") + _s(12, 4, "LRLL", ">"), False)}.get(name)
    return None

def _label(plan, name, e):
    """note that a rudiment was used (the focus note names the rudiments that really appear); no text is printed on the staff"""
    if name not in plan["seen"]:
        plan["seen"].add(name); plan["used"].append(name)

# ------------------------------------------------------------------ auxiliary percussion
def aux_bar(c, style, spec, inst, plan, rng):
    T = c.ticks; gs = list(c.cx.meter.beats); pos = c.i % 4; lv = spec.get("level", 1.5); n = c.cx.n; out = []
    starts = []; t = 0
    for g in gs: starts.append(t); t += g
    newsec = c.i == 0 and not c.sec.get("first"); last = c.last_of_piece
    nm = {"ride": "cymr", "cym": "cymc", "cymr": "cymr", "tri": "tri", "tamb": "tamb", "mar": "mar", "wbh": "wbh"}[inst]
    def hit(t, d, art=""):
        d = min(d, T - t)
        if d > 0: out.append(mkev(t, d, None, drum=inst, art=art))
    def roll(t, d, art=""):
        d = min(d, T - t)
        if d > 0: out.append(mkev(t, d, None, drum=inst, art=art, roll=True))
    var = (c.i // 4 + plan["seed"]) % 3
    if inst == "cym":
        hit(0, gs[0], ">" if pos == 0 else "")
        if len(gs) >= 4 and pos in (0, 2): hit(starts[2], gs[2])
        if len(gs) == 3 and pos in (0, 2): hit(starts[2], gs[2])
        if pos == 3 and len(gs) >= 4: hit(starts[-1], gs[-1], ">")
    elif inst == "ride":
        if T == 48: [hit(t, d, "") for (t, d) in ((0, 12), (12, 6), (18, 6), (24, 12), (36, 6), (42, 6))]
        else: [hit(s0, g, "") for s0, g in zip(starts, gs)]
    elif inst == "cymr":
        if style in HL or style in ("homo", "half"):
            if pos == 0: roll(0, T, "")
            elif pos == 2: hit(0, gs[0], "-")
            elif pos == 3: hit(starts[-1], gs[-1], "-") if len(gs) > 1 else None
            else: hit(0, gs[0], "-")
        elif var == 0:  [hit(s, g, "-") for s, g in zip(starts, gs)]
        elif var == 1:
            for s, g in zip(starts, gs):
                if pos in (0, 2) or g != 12: hit(s, g, "-")
                else: hit(s, 6, "-"); hit(s + 6, 6, "")
        else:
            hit(0, gs[0] * 2 if len(gs) > 2 else gs[0], ">" if pos == 0 else "-")
            if len(gs) > 2: hit(starts[2], gs[2] * (len(gs) - 2), "")
    elif inst == "tri":
        if var == 0 or pos == 1:
            for k in range(1, len(gs)):
                if k % 2 == 1 or len(gs) == 3: hit(starts[k], gs[k], "")
        elif var == 1:
            hit(0, gs[0], ">")
            if pos == 3 and len(gs) > 1: roll(starts[-1], gs[-1])
        else:
            for s, g in zip(starts, gs): hit(s, g, ">" if s == 0 else "")
    elif inst == "tamb":
        if pos == 0 and var == 2: roll(0, T)
        elif var == 0:
            for k, (s, g) in enumerate(zip(starts, gs)):
                hit(s, 6 if g >= 12 else g, ">" if k == 0 else ""); hit(s + 6, 6, "") if g == 12 else None
        elif var == 1:
            for k in range(len(gs)):
                if k % 2 == 1 or len(gs) == 2: hit(starts[k], gs[k], ">")
            if pos == 3 and len(gs) > 2: hit(0, gs[0])
        else:
            for k, (s, g) in enumerate(zip(starts, gs)): hit(s, g, ">" if k == 0 else "")
    elif inst == "mar":
        for k, (s, g) in enumerate(zip(starts, gs)):
            sub = 3 if (lv >= 2.3 and pos == 3 and g == 12) else 6
            for u in range(0, g, sub): hit(s + u, sub, ">" if u == 0 and (k % 2 == 0) else "")
    elif inst == "wbh":
        cell = [[0, 18, 36], [12, 24]] if T == 48 else [[0, 12, 24], [12]] if T == 36 else [[0, 12], [12]]
        for t in cell[(c.i + var) % 2]: hit(t, 6 if T == 48 else 12, "")
    # crash/accent where a section begins and on the last bar
    if not out: pass
    if newsec or last:
        d0 = gs[0] if not last else T
        keep = [e for e in out if e.t >= d0]
        out = keep + [mkev(0, d0 if inst in ("cym", "cymr", "tri") else min(gs[0], 12), None, drum=("cym" if inst in ("cymr", "cym", "ride") else inst), lbl=("Cr." if inst in ("cymr", "ride") else ""), art=">", roll=(last and inst in ("cymr", "tamb", "tri")))]
    out.sort(key=lambda e: e.t); safe, end = [], 0
    for e in out:                       # never two hits at once, never a hit running into the next one
        if e.t < end: continue
        safe.append(e); end = e.t + e.dur
    return safe

# ------------------------------------------------------------------ the drum bar
def perc_bar2(c, style, spec):
    out = perc_bar(c, style, spec); plan = spec["plan"]; T = c.ticks; pos = c.i % 4; n = c.cx.n; lv = spec.get("level", 1.5)
    rest = n in spec.get("rest", []); comp = c.cx.meter.den == 8; hl = style in HL
    newsec = c.i == 0 and not c.sec.get("first"); endsec = c.i == c.nb - 1
    # 1. the cymbals of the old pattern move to the auxiliary book; the bass drum stays
    bd = []
    for e in out["bd"]:
        if "bd" in e.drum.split("+"): e.drum = "bd"; bd.append(e)
    out["bd"] = bd
    out["ax"] = []
    if rest: return out
    rng = random.Random(plan["seed"] * 1009 + n)
    ph = random.Random(plan["seed"] * 31 + c.i // 4 + 7 * spec.get("si", 0))
    # 2. the snare and bass drum choose their cells from a bank, per four-bar phrase
    crash = n in spec.get("crash", []) or (newsec and not hl)
    if T in SN and not comp:
        if (style in VARY_SN or hl) and not crash and not spec.get("roll") and not any(e.roll for e in out["sd"]) and out["sd"]:
            bank = [x for x in SN[T] if not hl or len(x) <= 5]          # the chorale-like textures keep it quiet: few hits, no accents
            cells = ph.sample(bank, 3); sel = [cells[0], cells[2], cells[1], cells[0]][pos] if style != "march" else [cells[0], cells[2], cells[1], cells[2]][pos]
            out["sd"] = [mkev(t, d, None, drum="sn", art=("" if hl else (a[0] if a else ""))) for (t, d, *a) in sel]
        if (style in VARY_BD or hl) and out["bd"] and T in BD and not crash:
            cb = ph.sample(BD[T], 3); sel = [cb[0], cb[1], cb[0], cb[2]][pos]
            out["bd"] = [mkev(t, d, None, drum="bd") for (t, d, *a) in sel]
    # swing (as in a drum-set part): the bass drum feathers every beat
    if style == "swing" and out["bd"] and T in (24, 36, 48): out["bd"] = [mkev(t, 12, None, drum="bd") for t in range(0, T, 12)]
    # swing: the snare simply plays the backbeat, beats 2 and 4 (beat 2 and 3 in 3/4)
    if style == "swing" and out["sd"] and not spec.get("roll") and not any(e.roll for e in out["sd"]):
        bk = {48: [12, 36], 36: [12, 24], 24: [12]}.get(T)
        if bk: out["sd"] = [mkev(t, 12, None, drum="sn", art=(">" if (pos == 2 and t == bk[-1]) else "")) for t in bk]      # the last backbeat of every third bar is accented, so the line breathes with the phrase
    # 3. rudiments: phrase-end fills, cadence rolls
    fillbar = (pos == 3 and not hl and c.nb >= 8 and not (c.i == 3 and spec.get("si", 0) == 0 and lv < 2.0)) or (endsec and not c.last_of_piece) or (hl and c.i % 8 == 7 and not c.last_of_piece)
    if fillbar and style == "swing" and T == 48 and not hl:           # swung fills are written in triplets, as in a drum-set part
        k = (c.i // 4 + spec.get("si", 0) + plan["seed"]) % 3
        hits = [[(24, 4, "", 0, "R"), (28, 4, "", 0, "L"), (32, 4, "", 0, "R"), (36, 12, ">", 0, "L")], [(24, 8, "", 0, "R"), (32, 8, "", 0, "L"), (40, 8, ">", 0, "R")],
                [(36, 4, "", 0, "R"), (40, 4, "", 0, "L"), (44, 4, ">", 0, "R")]][k]
        kept = [e for e in out["sd"] if e.t + e.dur <= hits[0][0]] + [mkev(t, d, None, drum="sn", art=a2, stk=k2) for (t, d, a2, g, k2) in hits]
        out["sd"] = sorted(kept, key=lambda e: e.t)
    elif fillbar and out["sd"] is not None:
        r = plan["rud"][(c.i // 4 + spec.get("si", 0)) % len(plan["rud"])]
        f = rud_fill(r, T, comp)
        if f is None: f = rud_fill("flam", T, comp); r = "flam"
        if f is not None:
            t0, hits, rl = f
            kept = [e for e in out["sd"] if e.t + e.dur <= t0]
            first = True
            for (t, d, a, g, k) in hits:
                e = mkev(t, d, None, drum="sn", art=a, roll=rl, grace=g, stk=k)
                if first: _label(plan, r, e); first = False
                kept.append(e)
            out["sd"] = sorted(kept, key=lambda e: e.t)
    # the last bar: a roll, a flam or a plain accent, depending on the example
    if c.last_of_piece:
        ending = ("roll", "flam", "hit")[plan["seed"] % 3] if lv >= 1.8 else ("roll", "hit")[plan["seed"] % 2]
        if ending == "roll": e = mkev(0, T, None, drum="sn", art=">", roll=True); _label(plan, "buzz", e)
        elif ending == "flam": e = mkev(0, min(T, 12), None, drum="sn", art=">", grace=1); _label(plan, "flam", e)
        else: e = mkev(0, min(T, 12), None, drum="sn", art=">")
        out["sd"] = [e]; out["bd"] = [mkev(0, min(T, 24), None, drum="bd")]
    # 4. the auxiliary line
    inst = plan["aux"][spec.get("si", 0)]
    spec2 = dict(spec)
    cx_last = c.last_of_piece
    c.last_of_piece = cx_last
    ax = aux_bar(c, style, spec2, inst, plan, rng)
    if ax and plan["aux_label"] != inst:
        ax[0].lbl = AUX_NAME[inst]; plan["aux_label"] = inst; plan["aux_used"].append(inst)
    out["ax"] = ax
    # drums are not marked staccato or tenuto and the bass drum carries no accents: only the snare's and the aux's accents stay (fewer marks, easier to read)
    for e in out["sd"] + ax: e.art = ">" if ">" in e.art else ""
    for e in out["bd"]: e.art = ""
    return out

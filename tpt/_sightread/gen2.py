"""Foundation steps 2-10 (examples 11-100, Level 1.65 to 3.0): general cohesive-piece composer.
One motive per piece (motif form) or a ground bass (chaconne) or a staggered-entry round, in any of the Foundation meters and in major or minor, with the rhythm vocabulary of the step.
Everything is chosen per example by a CHARACTER (form, key, meter, tempo, texture sequence, orchestration, dynamics, articulation); every candidate must pass ALL the automatic checks."""
import random, dataclasses
from collections import Counter
from core import *
from build import *
from checks import *
from plans30 import FOUNDATION_PLANS, FULL_L1
import plans30

TRI = {"I": (1, 3, 5), "ii": (2, 4, 6), "iii": (3, 5, 7), "IV": (4, 6, 1), "V": (5, 7, 2), "vi": (6, 1, 3),
       "i": (1, 3, 5), "iv": (4, 6, 1), "VI": (6, 1, 3), "III": (3, 5, 7), "VII": (7, 2, 4)}
SETS = {"major": ["I", "ii", "iii", "IV", "V", "vi"], "minor": ["i", "iv", "V", "VI", "III", "VII"]}
TRANS = {
 "I": {"I": 2, "ii": 2, "iii": 3, "IV": 1, "V": 1, "vi": 1}, "ii": {"V": 0, "I": 5, "IV": 3, "ii": 3, "vi": 3, "iii": 4},
 "iii": {"vi": 1, "IV": 1, "ii": 2, "I": 3, "V": 3, "iii": 3}, "IV": {"V": 1, "I": 1, "ii": 1, "IV": 2, "vi": 3, "iii": 3},
 "V": {"I": 0, "vi": 3, "V": 3, "IV": 6, "ii": 7, "iii": 7, "i": 0, "VI": 2, "iv": 6, "VII": 5, "III": 6}, "vi": {"ii": 1, "IV": 1, "V": 2, "I": 3, "iii": 2, "vi": 2},
 "i": {"i": 2, "iv": 1, "V": 1, "VI": 1, "III": 2, "VII": 2}, "iv": {"V": 1, "i": 1, "VI": 2, "VII": 2, "III": 3, "iv": 2},
 "VI": {"iv": 1, "V": 1, "VII": 1, "III": 2, "i": 2, "VI": 2}, "III": {"VI": 1, "iv": 1, "VII": 1, "i": 2, "V": 3, "III": 3}, "VII": {"III": 0, "i": 1, "VI": 2, "iv": 3, "V": 3, "VII": 3}}
def deg(n): return (n - 1) % 7 + 1

# ---------------------------------------------------------------- rhythm vocabulary: bar patterns (in quarter-note beats) per meter and feature set
BPB = {"4/4": 4, "2/2": 4, "3/4": 3, "2/4": 2, "6/8": 3}
def cells(meter, feats, kind="mid"):
    f = set(feats); b = BPB[meter]; out = []
    if meter in ("4/4", "2/2"):
        out += [[2, 2], [2, 1, 1], [1, 1, 2], [1, 1, 1, 1]] + ([[4]] if kind == "slow" else [])
        if "dotted_half" in f: out += [[3, 1], [1, 3]]
        if "eighths" in f: out += [[1, 1, .5, .5, 1], [.5, .5, 1, 2], [2, .5, .5, 1], [1, .5, .5, 1, 1], [.5, .5, .5, .5, 2], [1, 1, 1, .5, .5]]
        if "dotted_quarter" in f: out += [[1.5, .5, 2], [1.5, .5, 1, 1], [1, 1, 1.5, .5], [2, 1.5, .5]]
        if "sync" in f: out += [[.5, 1, .5, 2], [1, .5, 1, .5, 1], [.5, 1, 1, 1, .5], [1, .5, 1, 1.5]]
        if "sixteenths" in f: out += [[.5, .25, .25, 1, 2], [1, .5, .25, .25, 2], [1, 1, .5, .25, .25, 1], [.25, .25, .5, 1, 2]]
        if "dotted_eighth" in f: out += [[.75, .25, 1, 2], [1, .75, .25, 2], [1, 1, .75, .25, 1]]
    elif meter == "3/4":
        out += [[2, 1], [1, 2], [1, 1, 1], [3]]
        if "eighths" in f: out += [[1, 1, .5, .5], [.5, .5, 1, 1], [2, .5, .5], [1, .5, .5, 1]]
        if "dotted_quarter" in f: out += [[1.5, .5, 1], [1, 1.5, .5]]
        if "sync" in f: out += [[1, .5, 1, .5], [.5, 1, 1, .5]]
        if "sixteenths" in f: out += [[1, .5, .25, .25, 1], [.5, .25, .25, 1, 1]]
        if "dotted_eighth" in f: out += [[.75, .25, 1, 1], [1, .75, .25, 1]]
    elif meter == "2/4":
        out += [[2], [1, 1]]
        if "eighths" in f: out += [[1, .5, .5], [.5, .5, 1], [.5, .5, .5, .5]]
        if "dotted_quarter" in f: out += [[1.5, .5]]
        if "sync" in f: out += [[.5, 1, .5]]
        if "sixteenths" in f: out += [[.5, .25, .25, 1], [1, .25, .25, .5]]
        if "dotted_eighth" in f: out += [[.75, .25, 1]]
    elif meter == "6/8":
        out += [[1.5, 1.5], [3], [1, .5, 1.5], [1.5, 1, .5], [.5, .5, .5, 1.5], [1, .5, .5, .5, .5]]
    return out

# ---------------------------------------------------------------- tune tokens
DURN = {4: "w", 3: "h.", 2: "h", 1.5: "q.", 1: "q", .5: "e", .25: "s", .75: "e."}
def tok(n, b, raise7=False):
    d = (n - 1) % 7 + 1; o = (n - 1) // 7
    return f"{'#' if raise7 and d == 7 else ''}{d}{chr(39) * o if o > 0 else ',' * -o}:{DURN[b]}"
ARTS = {None: lambda n, b, i, k: "", "stacc": lambda n, b, i, k: "!" if b <= 1 else "", "marc": lambda n, b, i, k: ">" if i == 0 else "", "ten": lambda n, b, i, k: "-" if b >= 2 else ""}
def bar_text(bar, art=None, v_chord=False, minor=False): return " ".join(tok(n, b, minor and v_chord) + ARTS[art](n, b, i, len(bar)) for i, (n, b) in enumerate(bar))
def shift(bars, k): return [[(n + k, b) for n, b in bar] for bar in bars]
def invert(bars):
    pivot = bars[0][0][0]; return [[(2 * pivot - n, b) for n, b in bar] for bar in bars]

def fit(unit, lo, hi):
    t = max(n for bar in unit for n, _ in bar); m = min(n for bar in unit for n, _ in bar)
    for k in (0, -7, 7, -14, 14):
        if m + k >= lo and t + k <= hi: return shift(unit, k) if k else unit
    return None

def approach_bar(rhythm, end_note, via):
    k = len(rhythm)
    if k == 1: return [(end_note, rhythm[0])]
    notes = [round(via + (end_note - via) * i / (k - 1)) for i in range(k)]
    return [(n, b) for n, b in zip(notes, rhythm)]

def to_bpb(bars, bpb):
    """the same tune in a shorter bar (4 -> 3 or 2 beats): the last notes of each bar are shortened or dropped"""
    out = []
    for bar in bars:
        tot = sum(b for _, b in bar); cur = []; t = 0
        for n, b in bar:
            if t >= bpb - 1e-9: break
            d = min(b, bpb - t); cur.append((n, d)); t += d
        out.append(cur)
    return out

def vary_rhythm(bar, rng):
    out = list(bar)
    for i, (n, b) in enumerate(out):
        if b == 2 and rng.random() < .6: return out[:i] + [(n, 1), (n, 1)] + out[i + 1:]
        if i + 1 < len(out) and b == 1 and out[i + 1][1] == 1: return out[:i] + [(n, 2)] + out[i + 2:]
    return out

def augment4(bar):
    notes = [(n, b * 2) for n, b in bar]; first, second, t = [], [], 0
    for n, b in notes:
        if t < 4 and t + b > 4 + 1e-9: raise ValueError("augmentation crosses the bar")
        (first if t < 4 else second).append((n, b)); t += b
    return first, second

def make_motive(rng, lo, hi, D, cellsA, cellsB, bpb):
    for _ in range(400):
        ra, rb = rng.choice(cellsA), rng.choice(cellsB)
        if len(ra) < 2 or sum(ra) != bpb or sum(rb) != bpb: continue
        n = rng.choice([D(1), D(3), D(5), D(5), D(3)]); notes = [n]; leaps = 0
        for _i in range(len(ra) + len(rb) - 1):
            step = rng.choices([0, 1, -1, 2, -2, 3, -3, 4], [2, 4, 4, 2, 2, 1, 1, 1])[0]
            if abs(step) >= 3: leaps += 1
            n = min(hi, max(lo, n + step)); notes.append(n)
        prev = notes[-2] if len(notes) > 1 else notes[0]
        ends = [x for x in (D(3), D(5), D(2)) if abs(x - prev) <= 2]
        if not ends: continue
        notes[-1] = rng.choice(ends)
        if leaps > 1 or len(set(notes)) < 3 or max(notes) - min(notes) > 6 or min(notes) < lo or max(notes) > hi: continue
        if sum(1 for a, b in zip(notes, notes[1:]) if a == b) > 2: continue
        bars, i = [], 0
        for r in (ra, rb):
            bars.append([(notes[i + j], d) for j, d in enumerate(r)]); i += len(r)
        return bars
    raise RuntimeError("no motive")

def compose(seed, lo, hi, meter, feats, kind, minor=False, modulate=False):
    """-> 32 bars, motive. Same four-phrase plan as step 1 (statement, sequence, variation + close | inversion, fragment, half close | return, climb, half close | augmentation or return, cadence)."""
    bpb = BPB[meter]; rng = random.Random(seed); ctr = (lo + hi) / 2
    def D(d): return min((n for n in range(lo, hi + 1) if deg(n) == d), key=lambda n: abs(n - ctr))
    cA = [c for c in cells(meter, feats, kind) if len(c) >= 2]; cB = cells(meter, feats, kind)
    if kind == "slow": cA = [c for c in cA if sum(1 for x in c if x < 1) == 0] or cA
    M = make_motive(rng, lo, hi, D, cA, cB, bpb); r1 = [b for _, b in M[0]]
    k = rng.choice([-1, 1, 2]); bars = []
    u2 = fit(shift(M, k), lo, hi)
    if u2 is None: raise ValueError("sequence out of range")
    bars += M + u2 + [vary_rhythm(M[0], rng), M[1]] + [approach_bar(r1, D(2), D(5)), [(D(1), bpb)]]
    inv = fit(invert(M), lo, hi)
    if inv is None: raise ValueError("inversion out of range")
    inv2 = fit(shift(inv, -1), lo, hi)
    if inv2 is None: raise ValueError("inversion sequence out of range")
    f2 = shift([M[0]], 1)[0]
    if max(n for n, _ in f2) > hi: f2 = M[0]
    bars += inv + inv2 + [M[0], f2] + [approach_bar(r1, D(4), D(3) if rng.random() < .5 else D(6)), [(D(5) if modulate else rng.choice([D(5), D(5), D(2)]), bpb)]]
    u10 = fit(shift(M, 2), lo, hi); u11 = fit(shift(M, 3 + rng.choice([0, 1])), lo, hi)
    if u10 is None or u11 is None: raise ValueError("climb out of range")
    bars += M + u10 + u11 + [approach_bar(r1, D(4), D(6)), [(D(5), bpb)]]
    try:
        a1, a2 = augment4(M[0]) if bpb == 4 else (None, None); b1, b2 = augment4(shift([M[0]], -1)[0]) if bpb == 4 else (None, None)
    except ValueError: a1 = None
    if bpb == 4 and a1 is not None: bars += [a1, a2, b1, b2]
    else:
        d1 = fit(shift(M, -1), lo, hi); bars += (d1 or M) + M
    last = [(D(5), 1.5), (D(2), 1.5)] if meter == "6/8" else [(D(5), bpb - 1), (D(2), 1)] if bpb >= 3 else [(D(2), bpb)]
    bars += [approach_bar(r1, D(5), D(6)), approach_bar(r1, D(2), D(4)), last, [(D(1), bpb)]]
    if any(n < lo or n > hi for bar in bars for n, _ in bar): raise ValueError("out of range")
    if any(abs(sum(b for _, b in bar) - bpb) > 1e-9 for bar in bars): raise ValueError("bar sum")
    return [list(b) for b in bars], M

def harmonize(bars, minor=False, bpb=4):
    names = SETS["minor" if minor else "major"]; tonic = names[0]; forced = {1: {tonic}, 7: {"V"}, 8: {tonic}, 16: {"V"}, 24: {"V"}, 31: {"V"}, 32: {tonic}}
    mid = {"ii", "IV", "I", "vi"} if not minor else {"iv", "i", "VI", "VII"}
    forced.update({15: mid, 23: mid, 30: {"ii", "IV", "vi"} if not minor else {"iv", "VI", "VII"}})
    INF = 10 ** 6; best = [{} for _ in bars]; back = [{} for _ in bars]
    def local(i, c):
        if c not in forced.get(i + 1, set(names)): return INF
        t = 0; cost = 0
        for n, b in bars[i]:
            inn = deg(n) in TRI[c] or (minor and c == "V" and deg(n) == 7)
            if t == 0 and not inn: cost += 100
            elif abs(t - bpb / 2) < 1e-9 and not inn: cost += 7
            elif not inn: cost += 1
            t += b
        return cost
    for c in names: best[0][c] = local(0, c)
    for i in range(1, len(bars)):
        for c in names:
            l = local(i, c); bv, bp = INF * 3, None
            for p in names:
                v = best[i - 1][p] + TRANS[p].get(c, 8)
                if v < bv: bv, bp = v, p
            best[i][c] = bv + l; back[i][c] = bp
    c = min(best[-1], key=best[-1].get); out = [c]
    for i in range(len(bars) - 1, 0, -1): c = back[i][c]; out.append(c)
    out.reverse(); return out, best[-1][out[-1]]

def tune_score(bars):
    seq = [n for bar in bars for n, _ in bar]; sc = 0
    for a, b in zip(seq, seq[1:]):
        d = abs(a - b); sc += 4 if d >= 4 else 1.5 if d == 3 else 0
    sc += sum(1 for a, b in zip(seq, seq[1:]) if a == b) * 0.4
    peak = max(seq); where = [i for i, bar in enumerate(bars) if any(n == peak for n, _ in bar)]
    if not any(16 <= i < 24 for i in where): sc += 6
    return sc

# ---------------------------------------------------------------- windows from the instruments' ranges at a level
def n_midi(key, reg, n): return reg + key.scale[(n - 1) % 7] + 12 * ((n - 1) // 7)
def key_reg(key):
    t = key.tonic_pc; return min((m for m in range(44, 60) if m % 12 == t), key=lambda m: abs(m - 54))
def concert(p, level, shift_=0):
    lo, hi = range_at(p, level); return lo - p.semis + shift_, hi - p.semis + shift_
def win(keyname, level, narrow=False):
    key = key_of(keyname); reg = key_reg(key)
    if narrow:
        rs = [concert(PART["Alto Saxophone 1"], level), concert(PART["Trombone 1"], level, 12), concert(PART["Euphonium (bass clef)"], level, 12)]
    else:
        names = ["Flute 1", "Clarinet in Bb 1", "Trumpet in Bb 1"] + (["Oboe 1"] if level >= 2.25 else [])
        rs = [concert(PART[x], level) for x in names]
    a, b = max(r[0] for r in rs), min(r[1] for r in rs)
    ns = [n for n in range(-12, 30) if a <= n_midi(key, reg, n) <= b]
    return reg, min(ns), max(ns)

def plans_for(level):
    if level < 2.25: return FOUNDATION_PLANS
    out = {}
    for k, v in FOUNDATION_PLANS.items():
        d = dict(v)
        if d.get("Oboe 1") == "h1": d["Oboe 1"] = "mel"; d["Oboe 2"] = "h1"
        out[k] = d
    return out

# ---------------------------------------------------------------- general forms: chaconne and round in any meter / mode
def tune_over(rng, chords, lo, hi, cl, bpb, end_on=None, start_near=None, tries=100):
    cl = [c for c in cl if abs(sum(c) - bpb) < 1e-9]; mid = (lo + hi) / 2; best, bc = None, 1e9
    for _ in range(tries):
        bars = []; prev = start_near if start_near is not None else rng.choice([n for n in range(lo, hi + 1) if deg(n) in (1, 3, 5)]); cost = 0
        for i, ch in enumerate(chords):
            if i == len(chords) - 1 and end_on is not None: bars.append([(end_on, bpb)]); cost += abs(end_on - prev) * 1.5; prev = end_on; continue
            r = rng.choice(cl); tones = [n for n in range(lo, hi + 1) if deg(n) in TRI[ch]]
            first = min(tones, key=lambda n: abs(n - prev) + rng.random() * 1.5); cost += abs(first - prev) * (1.5 if abs(first - prev) > 2 else .3); notes = [first]
            for _k in r[1:]:
                step = rng.choices([0, 1, -1, 2, -2, 3], [2, 4, 4, 2, 2, 1])[0]; nn = min(hi, max(lo, notes[-1] + step)); cost += (3 if abs(step) >= 3 else 0) + (.5 if step == 0 else 0); notes.append(nn)
            bars.append(list(zip(notes, r))); prev = notes[-1]
        seq = [n for bar in bars for n, _ in bar]; pk = max(seq)
        cost += abs(pk - mid) * .3 + (0 if seq.index(pk) > len(seq) * .3 else 3) + (max(seq) - min(seq) > 9) * 5
        if cost < bc: best, bc = bars, cost
    return best

GROUNDS = {"major": [["I", "V", "vi", "iii", "IV", "I", "IV", "V"], ["I", "vi", "IV", "V", "I", "vi", "IV", "V"], ["I", "IV", "vi", "V", "I", "IV", "ii", "V"]],
           "minor": [["i", "VII", "VI", "V", "i", "iv", "VI", "V"], ["i", "VI", "iv", "V", "i", "VI", "iv", "V"], ["i", "iv", "VII", "III", "VI", "iv", "V", "V"]]}
LOOPS = {"major": [["I", "V", "vi", "IV"], ["I", "vi", "IV", "V"], ["I", "IV", "V", "IV"], ["I", "V", "IV", "V"]],
         "minor": [["i", "VII", "VI", "V"], ["i", "iv", "VII", "V"], ["i", "VI", "iv", "V"]]}

def chaconne(seed, lo, hi, nlo, nhi, meter, feats, minor):
    rng = random.Random(seed); bpb = BPB[meter]; mode = "minor" if minor else "major"; g = list(rng.choice(GROUNDS[mode])); tonic = SETS[mode][0]
    slow = cells(meter, set(), "slow"); busy = cells(meter, feats, "mid")
    ch4 = g[:6] + ["V", tonic]
    t1 = tune_over(rng, g, lo, hi, slow, bpb); t2n = tune_over(rng, g, nlo, nhi, busy, bpb)
    cen = lambda a, b: min((n for n in range(a, b + 1) if deg(n) == 1), key=lambda n: abs(n - (a + b) / 2))
    t2c = tune_over(rng, ch4, lo, hi, busy, bpb, end_on=cen(lo, hi)); t1n = tune_over(rng, ch4, nlo, nhi, slow, bpb, end_on=cen(nlo, nhi))
    return dict(chords=[g, g, g, ch4], mel=[[None] * 8, t1, t1, t2c], ctr=[[None] * 8, [None] * 8, t2n, t1n])

def roundform(seed, nlo, nhi, meter, feats, minor):
    rng = random.Random(seed); bpb = BPB[meter]; mode = "minor" if minor else "major"; L = list(rng.choice(LOOPS[mode])); tonic = SETS[mode][0]; sub = "iv" if minor else "IV"
    cen = min((n for n in range(nlo, nhi + 1) if deg(n) == 1), key=lambda n: abs(n - (nlo + nhi) / 2)); cl = cells(meter, feats, "mid")
    A = tune_over(rng, L, nlo, nhi, cl, bpb); B = tune_over(rng, L, nlo, nhi, cl, bpb, start_near=A[-1][-1][0]); cad = [tonic, sub, "V", tonic]
    C = tune_over(rng, cad, nlo, nhi, cl, bpb, end_on=cen, start_near=B[-1][-1][0]); cyc = A + B
    chords = (L * 7)[:28] + cad; mel = [cyc[i % 8] for i in range(28)] + C
    ctr = [None] * 4 + [cyc[(i - 4) % 8] for i in range(4, 28)] + C
    return dict(chords=chords, mel=mel, ctr=ctr)

# ---------------------------------------------------------------- characters
FAMILIES = {  # name: (meters, textures per phrase, tempo spec (text list, (lo, hi), unit), dynamics, articulation, focus sentences)
 "Hymn": (["4/4", "2/2"], [("half", "pulse", "walk", "homo")], (["Andante", "Adagio", "Moderato"], (58, 76), "q"), ["p", "mp", "f", "mf"], "ten", ["Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.", "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even."]),
 "Waltz": (["3/4"], [("waltz", "waltz", "waltz", "homo")], (["Waltz", "Moderato waltz", "Tempo di valse"], (104, 138), "q"), ["mp", "mf", "f", "mf"], None, ["Feel one big beat to the bar: a light first beat, then two soft ones.", "Keep the accompaniment short and soft so the tune floats on top."]),
 "March": (["2/2", "2/4", "4/4"], [("march", "march", "march", "march")], (["March", "Alla marcia", "Tempo di marcia"], (100, 116), "q"), ["mf", "f", "f", "ff"], "stacc", ["Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.", "Every beat 1 is the strongest: lean into it, and match your note lengths exactly."]),
 "Dance": (["4/4"], [("sync", "pulse", "sync", "walk")], (["Allegretto", "Allegro moderato", "Vivace"], (96, 120), "q"), ["mf", "mp", "mf", "f"], "stacc", ["Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.", "Short notes, bright sound: do not let the tempo drag."]),
 "Lullaby": (["4/4", "3/4"], [("half", "half", "pulse", "half")], (["Lento", "Adagio", "Andante"], (48, 62), "q"), ["pp", "p", "mp", "p"], "ten", ["Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.", "Listen so no one sticks out: the tune should float and everyone else should support."]),
 "Folk": (["4/4", "2/4"], [("pulse", "sync", "walk", "half")], (["Allegretto", "Andante", "Moderato"], (84, 104), "q"), ["mf", "mp", "mf", "f"], None, ["Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune."]),
 "Fanfare": (["2/2", "4/4"], [("homo", "sync", "walk", "march")], (["Maestoso", "Allegro maestoso", "Moderato"], (46, 54), "h"), ["f", "mp", "f", "ff"], "marc", ["Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar."]),
 "Jig": (["6/8"], [("jig", "homo", "jig", "jig")], (["Jig tempo", "Allegro", "Allegretto"], (60, 78), "q."), ["mf", "mp", "f", "mf"], None, ["Feel two big beats to the bar, each in three: lilting and light, never heavy.", "The dotted rhythms bounce: play the short note short and light."]),
 "Swing": (["4/4"], [("swing", "swing", "swing", "swing")], (["Medium swing", "Easy swing", "Swing"], (100, 126), "q"), ["mf", "mp", "f", "mf"], None, ["Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.", "Play the off-beats lightly so the groove bounces."]),
 "Latin": (["4/4"], [("latin", "latin", "latin", "latin")], (["Latin groove", "Bossa nova", "Rhumba"], (100, 116), "q"), ["mf", "mp", "mf", "f"], "stacc", ["Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short."]),
 "Rock": (["4/4"], [("rock", "rock", "rock", "rock")], (["Driving rock", "Rock", "Straight eighths"], (108, 130), "q"), ["mf", "mp", "f", "ff"], "marc", ["Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones."]),
 "Ground": (["4/4", "3/4"], None, (["Adagio", "Andante", "Moderato"], (56, 76), "q"), ["p", "mp", "mf", "f"], None, ["A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance."]),
 "Round": (["4/4", "2/2"], None, (["Moderato", "Allegro", "Allegretto"], (80, 100), "q"), ["mp", "mp", "mf", "f"], "stacc", ["The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance."]),
}
STEPS = {  # step: (feature set, meters allowed, keys, families, modulation, meter change, tempo change)
 2: ({"dotted_half", "eighths"}, ["4/4", "3/4", "2/2"], ["Bb", "Eb", "F", "Gm", "Cm", "Dm"], ["Hymn", "Waltz", "March", "Dance", "Lullaby", "Folk"], False, False, False),
 3: ({"dotted_half", "eighths"}, ["4/4", "3/4", "2/2", "2/4"], ["Bb", "Eb", "F", "C", "Ab", "Gm", "Cm", "Dm", "Am", "Fm"], ["Hymn", "Waltz", "March", "Dance", "Lullaby", "Folk"], False, False, False),
 4: ({"dotted_half", "eighths", "dotted_quarter"}, ["4/4", "3/4", "2/2", "2/4"], ["Bb", "Eb", "F", "C", "Ab", "Gm", "Cm", "Dm", "Am", "Fm"], ["Hymn", "Waltz", "March", "Dance", "Lullaby", "Folk", "Fanfare"], False, False, False),
 5: ({"dotted_half", "eighths", "dotted_quarter", "sync"}, ["4/4", "3/4", "2/2", "2/4", "6/8"], ["Bb", "Eb", "F", "C", "Ab", "Gm", "Cm", "Dm", "Am", "Fm"], ["Hymn", "Waltz", "March", "Dance", "Jig", "Swing", "Folk", "Fanfare"], True, False, False),
 6: ({"dotted_half", "eighths", "dotted_quarter", "sync", "sixteenths"}, ["4/4", "3/4", "2/2", "2/4", "6/8"], ["Bb", "Eb", "F", "C", "Ab", "Gm", "Cm", "Dm", "Am", "Fm"], ["March", "Dance", "Jig", "Swing", "Waltz", "Folk", "Fanfare", "Hymn"], True, False, True),
 7: ({"dotted_half", "eighths", "dotted_quarter", "sync", "sixteenths", "dotted_eighth"}, ["4/4", "3/4", "2/2", "2/4", "6/8"], ["Bb", "Eb", "F", "C", "Ab", "G", "Gm", "Cm", "Em", "Am"], ["Latin", "Rock", "Swing", "March", "Dance", "Jig", "Waltz", "Fanfare"], True, False, True),
 8: ({"dotted_half", "eighths", "dotted_quarter", "sync", "sixteenths", "dotted_eighth"}, ["4/4", "3/4", "2/2", "2/4", "6/8"], ["Bb", "Eb", "F", "C", "Ab", "G", "Gm", "Cm", "Em", "Am", "Dm"], ["Latin", "Rock", "Swing", "March", "Dance", "Waltz", "Fanfare", "Jig"], True, True, True),
 9: ({"dotted_half", "eighths", "dotted_quarter", "sync", "sixteenths", "dotted_eighth"}, ["4/4", "3/4", "2/2", "2/4", "6/8"], ["Bb", "Eb", "F", "C", "G", "D", "Gm", "Cm", "Em", "Bm", "Dm"], ["Latin", "Rock", "Swing", "March", "Dance", "Waltz", "Fanfare", "Jig"], True, True, True),
 10: ({"dotted_half", "eighths", "dotted_quarter", "sync", "sixteenths", "dotted_eighth"}, ["4/4", "3/4", "2/2", "2/4", "6/8"], ["Bb", "Eb", "F", "C", "G", "D", "Gm", "Cm", "Em", "Bm", "Dm", "Am"], ["Latin", "Rock", "Swing", "March", "Dance", "Waltz", "Fanfare", "Jig", "Hymn"], True, True, True),
}
FORM_AT = ["motif", "motif", "chaconne", "motif", "round", "motif", "motif", "chaconne", "round", "motif"]
ORCH = [[("woods", 0), ("brass", 1), ("tutti", 1), ("tutti_r", 1)], [("brass", 0), ("woods_r", 1), ("tutti", 1), ("tutti_r", 1)], [("tutti", 0), ("woods", 1), ("brass_r", 1), ("tutti", 1)],
        [("woods", 0), ("tutti", 1), ("brass", 1), ("tutti_r", 1)], [("brass", 0), ("tutti", 1), ("woods", 1), ("tutti_r", 1)], [("tutti", 0), ("brass", 1), ("woods_r", 1), ("tutti", 1)]]
DOM = {"Bb": "F", "Eb": "Bb", "F": "C", "C": "G", "G": "D", "Ab": "Eb", "D": "A"}
REL = {"Gm": "Bb", "Cm": "Eb", "Dm": "F", "Am": "C", "Em": "G", "Fm": "Ab", "Bm": "D"}

def character(n):
    s = (n - 1) // 10 + 1; i = (n - 1) % 10; feats, meters, keys, fams, mod, mchg, tchg = STEPS[s]; rng = random.Random(1000 + n)
    form = FORM_AT[i]
    if form == "motif": fam = fams[(i + s * 3) % len(fams)]
    else: fam = "Ground" if form == "chaconne" else "Round"
    fm = FAMILIES[fam]; ms = [m for m in fm[0] if m in meters] or ["4/4"]; meter = ms[(i + s) % len(ms)]
    key = keys[(i * 3 + s * 2) % len(keys)]
    if fam in ("Ground", "Round"): pass
    tt, (a, b), unit = fm[2]; bpm = round(rng.uniform(a, b) / 2) * 2; tname = tt[(i + s) % len(tt)]
    ft = {"dotted_half": "dotted half notes", "eighths": "eighth notes", "dotted_quarter": "dotted quarters", "sync": "syncopation", "sixteenths": "sixteenth notes", "dotted_eighth": "dotted-eighth and sixteenth rhythms"}
    new = [x for x in ("dotted_half", "eighths", "dotted_quarter", "sync", "sixteenths", "dotted_eighth") if x in feats]
    newest = {2: "dotted_half", 3: "eighths", 4: "dotted_quarter", 5: "sync", 6: "sixteenths", 7: "dotted_eighth"}.get(s)
    sent = rng.choice(fm[5]) if fm[5] else ""
    extra = f" This piece uses {ft[newest]}: count them carefully before you play." if newest and i % 2 == 0 else ""
    minor = key.endswith("m")
    if minor: extra += " It is in a minor key, so listen for the darker colour and watch for accidentals."
    if mod and i % 3 == 0 and form == "motif": extra += " Watch for the key change in the second phrase."
    if mchg and i % 3 == 1 and form == "motif" and meter == "4/4": extra += " The meter changes in the second phrase: keep the beat steady through the change."
    focus = sent
    for e in [x for x in (extra.split(". ")) if x]:
        add = (" " if focus else "") + (e if e.endswith(".") else e + ".")
        if len(focus + add) <= 215: focus += add
    return dict(n=n, step=s, form=form, family=fam, meter=meter, key=key, minor=minor, tempo=(tname, bpm, unit), feats=feats, art=fm[4], dyn=fm[3],
                kind="slow" if fam in ("Hymn", "Lullaby") else "lively" if fam in ("March", "Dance", "Latin", "Rock", "Jig") else "mid",
                textures=(fm[1][0] if fm[1] else None), orch=ORCH[(n + s) % len(ORCH)], focus=focus.strip(),
                modulate=bool(mod and i % 3 == 0 and form == "motif"), metchg=bool(mchg and i % 3 == 1 and form == "motif" and meter == "4/4"), tchg=bool(tchg and i % 2 == 1))

def make_example(n, why=None, want=10, nomod=False):
    ch = character(n)
    if nomod: ch = dict(ch, modulate=False, focus=ch["focus"].replace(" Watch for the key change in the second phrase.", ""))
    why = Counter() if why is None else why; lvl = level_of("Foundation", n); key = ch["key"]; minor = ch["minor"]; meter = ch["meter"]; bpb = BPB[meter]
    reg, lo, hi = win(key, lvl); _, nlo, nhi = win(key, lvl, True); plans = plans_for(lvl); found = []
    for seed in range(13 * n, 13 * n + 1200):
        try:
            if ch["form"] == "motif":
                bars, M = compose(seed, lo, hi, meter, ch["feats"], ch["kind"], minor, ch["modulate"])
                chords, cost = harmonize(bars, minor, bpb)
                if cost >= 100: why["harmony"] += 1; continue
                meters = [meter] * 4; keys = [key] * 4; regs = [reg] * 4
                if ch["modulate"]:
                    nk = DOM.get(key) if not minor else REL.get(key)
                    if nk and nk in STEPS[ch["step"]][2] + ["A"]:
                        r2, lo2, hi2 = win(nk, lvl); mn2 = nk.endswith("m")
                        bB = [fit([bars[8 + 2 * j], bars[9 + 2 * j]], lo2, hi2) for j in range(4)]
                        if any(x is None for x in bB): why["mod-range"] += 1; continue
                        bB = [bar for u in bB for bar in u]
                        # the phrase must end on a long note (half cadence in the new key): keep the last bar's shape
                        cB, costB = harmonize_seg(bB, mn2, bpb)
                        if costB >= 100: why["mod-harmony"] += 1; continue
                        bars = bars[:8] + bB + bars[16:]; chords = chords[:8] + cB + chords[16:]; keys[1] = nk; regs[1] = r2
                if ch["metchg"]:
                    bB = to_bpb(bars[8:16], 3); bars = bars[:8] + bB + bars[16:]; meters[1] = "3/4"
                mels = [bars[p * 8:(p + 1) * 8] for p in range(4)]; chs = [chords[p * 8:(p + 1) * 8] for p in range(4)]; ctrs = None; score = tune_score(bars)
                styles = [(t, o[0], bool(o[1])) for t, o in zip(ch["textures"], ch["orch"])]
                if meters[1] == "3/4": styles[1] = ("waltz", styles[1][1], styles[1][2])
            elif ch["form"] == "chaconne":
                d = chaconne(seed, lo, hi, nlo, nhi, meter, ch["feats"], minor); mels = d["mel"]; ctrs = d["ctr"]; chs = d["chords"]; score = 0; meters = [meter] * 4; keys = [key] * 4; regs = [reg] * 4
                styles = [("half", "bassonly", False), ("pulse" if bpb == 4 else "walk", "tutti", False), ("walk", "tutti", True), ("sync" if bpb == 4 else "walk", "tutti_r", True)]
            else:
                d = roundform(seed, nlo, nhi, meter, ch["feats"], minor); chs = [d["chords"][i * 8:(i + 1) * 8] for i in range(4)]
                mels = [d["mel"][i * 8:(i + 1) * 8] for i in range(4)]; ctrs = [d["ctr"][i * 8:(i + 1) * 8] for i in range(4)]; score = 0; meters = [meter] * 4; keys = [key] * 4; regs = [reg] * 4
                styles = [("half", "woods", True), ("pulse" if bpb == 4 else "walk", "tutti", True), ("walk", "brass_r", True), ("sync" if bpb == 4 else "walk", "tutti_r", True)]
        except Exception as e: why["compose:" + str(e)[:30]] += 1; continue
        secs = sections(ch, keys, regs, meters, mels, ctrs, chs, styles, minor)
        piece = Piece(n, 1, f"Foundation {n}", ch["family"], secs, plans, blurb=ch["focus"], level=lvl, book="Foundation")
        try:
            b = build(piece); asg, errs = assign_all(b)
            if errs: why["assign:" + errs[0][:90]] += 1; continue
            bads = [(nm, x[:1]) for nm, x in run_all(b, asg) if x]
            if bads: why["check:" + bads[0][0] + " " + str(bads[0][1])[:80]] += 1; continue
        except Exception as e: why["build:" + str(e)[:70]] += 1; continue
        found.append((score, seed, piece))
        if ch["form"] != "motif" or len(found) >= want: break
    if found: found.sort(key=lambda x: x[0]); return found[0][2], found[0][1]
    if ch["modulate"]: return make_example(n, None, want, True)       # this key change did not fit the instruments' ranges: the piece stays in one key
    raise RuntimeError(f"no passing seed for example {n} ({ch['family']} {meter} {key}): {dict(why.most_common(6))}")

def harmonize_seg(bars8, minor, bpb):
    """an 8-bar segment in its own key: starts on the tonic, closes on the tonic (the home key's dominant)"""
    names = SETS["minor" if minor else "major"]; tonic = names[0]; forced = {1: {tonic, "IV" if not minor else "iv", "V"}, 8: {tonic}}
    INF = 10 ** 6; best = [{} for _ in bars8]; back = [{} for _ in bars8]
    def local(i, c):
        if c not in forced.get(i + 1, set(names)): return INF
        t = 0; cost = 0
        for n, b in bars8[i]:
            inn = deg(n) in TRI[c] or (minor and c == "V" and deg(n) == 7)
            if t == 0 and not inn: cost += 100
            elif abs(t - bpb / 2) < 1e-9 and not inn: cost += 7
            elif not inn: cost += 1
            t += b
        return cost
    for c in names: best[0][c] = local(0, c)
    for i in range(1, 8):
        for c in names:
            l = local(i, c); bv, bp = INF * 3, None
            for p in names:
                v = best[i - 1][p] + TRANS[p].get(c, 8)
                if v < bv: bv, bp = v, p
            best[i][c] = bv + l; back[i][c] = bp
    c = min(best[-1], key=best[-1].get); out = [c]
    for i in range(7, 0, -1): c = back[i][c]; out.append(c)
    out.reverse(); return out, best[-1][out[-1]]

TEMPO_UNIT = {"4/4": "q", "3/4": "q", "2/4": "q", "2/2": "h", "6/8": "q."}
def sections(ch, keys, regs, meters, mels, ctrs, chs, styles, minor):
    secs = []; art = ch["art"]; T = ch["tempo"]
    for p in range(4):
        style, plan, ctr = styles[p]; key = keys[p]; mn = key.endswith("m"); bp = BPB[meters[p]]
        def txt(bars, ch_=chs[p]):
            out = []
            for i, b in enumerate(bars):
                out.append("r:" + {4: "w", 3: "h.", 2: "h"}[bp] if b is None else bar_text(b, art, ch_[i] == "V", mn))
            return " | ".join(out)
        plan_name = plan if (plan == "bassonly" or not (plan and (plan.endswith("woods") or plan.endswith("brass") or plan.endswith("tutti") or plan.endswith("_r")))) else plan
        pname = plan if plan == "bassonly" else plan + ("" if ctr else "_n")
        perc = [dict(tp=True), dict(tp=True, sdp=True, bdp=True), dict(tp=True, sdp=True, bdp=True, crash=[1]), dict(tp=True, sdp=True, bdp=True, crash=[8])][p]
        hp = [[], [(5, 8, "cresc")], [(5, 8, "cresc")], [(5, 8, "dim")]][p]
        tempo = T if p == 0 else None
        if p == 1 and meters[1] != meters[0]: tempo = (None, None, None)
        tm = None
        if p == 0: tm = (T[0], T[1], T[2])
        elif p == 2 and ch["tchg"]: tm = ("Più mosso", int(T[1] * 1.08), T[2])
        elif p == 1 and meters[1] != meters[0]: tm = ("Meno mosso" if False else "Tempo", T[1], TEMPO_UNIT[meters[1]])
        elif p == 2 and meters[2] != meters[1]: tm = ("A tempo", T[1], T[2])
        secs.append(Section("ABCD"[p], key, meters[p], 8, regs[p], txt(mels[p]), " | ".join(chs[p]), style=style, plan=pname,
                            ctr=txt(ctrs[p]) if ctrs and any(c is not None for c in ctrs[p]) else None, ctr_auto=bool(ctr) and not (ctrs and any(c is not None for c in ctrs[p])),
                            tempo=tm, dyn={1: ch["dyn"][p], **({8: "mp"} if p == 3 else {})}, hairpins=hp, perc=perc, text={7: "rit."} if p == 3 else {}))
    return secs

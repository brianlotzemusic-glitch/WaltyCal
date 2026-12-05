"""Cohesive 32-bar compositions from ONE motive (Foundation, step 1: 4/4, major keys, whole/half/quarter notes).
The whole piece is derived from a two-bar motive M: M is stated, answered by a sequence, varied; turned upside down and fragmented in the contrast;
restated and driven to a climax; and finally augmented (longer notes) into the closing cadence. Harmony is chosen AFTER the tune by a progression grammar
so every strong-beat tune note is a chord tone and the cadences (half at 16, half at 24, full at 8 and 32) are fixed.
A bar is a list of (n, beats) with n = a diatonic scale step (1 = tonic, 8 = tonic an octave up, 0 = the 7th below, ...) and beats 1, 2 or 4."""
import random

# ------------------------------------------------------------------ helpers
DUR = {4: "w", 2: "h", 1: "q"}
ARTS = {None: lambda n, b, i, k: "", "stacc": lambda n, b, i, k: "!" if b == 1 else "", "marc": lambda n, b, i, k: ">" if i == 0 else "", "ten": lambda n, b, i, k: "-" if b >= 2 else ""}
def tok(n, beats):
    deg = (n - 1) % 7 + 1; octv = (n - 1) // 7
    return f"{deg}{chr(39) * octv if octv > 0 else ',' * -octv}:{DUR[beats]}"
def bar_text(bar, art=None): return " ".join(tok(n, b) + ARTS[art](n, b, i, len(bar)) for i, (n, b) in enumerate(bar))
def shift(bars, k): return [[(n + k, b) for n, b in bar] for bar in bars]
def invert(bars):
    pivot = bars[0][0][0]; return [[(2 * pivot - n, b) for n, b in bar] for bar in bars]
def beats(bar): return sum(b for _, b in bar)

RHYTHMS_A = [[1, 1, 2], [2, 1, 1], [1, 1, 1, 1], [2, 2], [1, 1, 2]]      # first bar of the motive
RHYTHMS_B = [[1, 1, 2], [2, 2], [4], [1, 1, 2], [2, 1, 1]]                            # second bar: ends on a long note

RH = {"slow": ([[2, 2], [2, 1, 1], [1, 1, 2]], [[2, 2], [4], [2, 1, 1]]), "lively": ([[1, 1, 1, 1], [1, 1, 2], [2, 1, 1]], [[1, 1, 2], [1, 1, 1, 1], [2, 2]]), "mid": (RHYTHMS_A, RHYTHMS_B)}

def make_motive(rng, lo, hi, D, kind="mid"):
    """two bars. Mostly steps and repeated notes, at most one leap, starts on a tonic-chord tone and ends on an open note (3rd, 5th or 2nd above the tonic T)."""
    for _ in range(300):
        ra, rb = rng.choice(RH[kind][0]), rng.choice(RH[kind][1]); n = rng.choice([D(1), D(3), D(5), D(5), D(3)]); notes = [n]; leaps = 0
        for i in range(len(ra) + len(rb) - 1):
            step = rng.choices([0, 1, -1, 2, -2, 3, -3, 4], [2, 4, 4, 2, 2, 1, 1, 1])[0]
            if abs(step) >= 3: leaps += 1
            n = min(hi, max(lo, n + step)); notes.append(n)
        prev = notes[-2] if len(notes) > 1 else notes[0]
        cands = [x for x in (D(3), D(5), D(2)) if abs(x - prev) <= 2]
        if not cands: continue
        notes[-1] = rng.choice(cands)
        if leaps > 1 or len(set(notes)) < 3 or max(notes) - min(notes) > 5 or min(notes) < lo or max(notes) > hi: continue
        if sum(1 for a, b in zip(notes, notes[1:]) if a == b) > 2: continue
        bars, i = [], 0
        for r in (ra, rb):
            bars.append([(notes[i + j], d) for j, d in enumerate(r)]); i += len(r)
        return bars
    raise RuntimeError("no motive")

def vary_rhythm(bar, rng):
    """same tune, different surface: merge two quarters into a half, or split a half into two quarters (repeat the pitch)"""
    out = list(bar)
    for i, (n, b) in enumerate(out):
        if b == 2 and rng.random() < .6: return out[:i] + [(n, 1), (n, 1)] + out[i + 1:]
        if i + 1 < len(out) and b == 1 and out[i + 1][1] == 1: return out[:i] + [(n, 2)] + out[i + 2:]
    return out

def augment(bar):
    """a bar's tune stretched over two bars (note values doubled)"""
    notes = [(n, b * 2) for n, b in bar]; first, second, t = [], [], 0
    for n, b in notes:
        (first if t < 4 else second).append((n, b)); t += b
    return first, second

def approach_bar(rhythm, end_note, via):
    """a bar whose notes walk in steps from `via` to `end_note` (one note per rhythm value)"""
    k = len(rhythm)
    if k == 1: return [(end_note, rhythm[0])]
    notes = [round(via + (end_note - via) * i / (k - 1)) for i in range(k)]
    return [(n, b) for n, b in zip(notes, rhythm)]

def fit(unit, lo, hi):
    """bring a two-bar unit inside [lo, hi] by octaves (keeps the shape); None when it cannot fit"""
    t = max(n for bar in unit for n, _ in bar); m = min(n for bar in unit for n, _ in bar)
    for k in (0, -7, 7, -14):
        if m + k >= lo and t + k <= hi: return shift(unit, k) if k else unit
    return None

def compose(seed, lo, hi, form=0, kind="mid"):
    """-> 32 bars (lists of (n, beats)) and the motive. One idea, four phrases:
    A  bars 1-8   M, M in sequence, M with a varied rhythm, full close
    B  bars 9-16  M turned upside down, a fragment of M climbing, half close
    C  bars 17-24 M returns, climbs by sequence to the climax, half close
    D  bars 25-32 M in long notes (augmentation), then the cadence
    n is a diatonic step; T is the n of the tonic the tune closes on; every note stays inside [lo, hi] (the range the first-year oboe and flute can play)."""
    ctr = (lo + hi) / 2
    def D(d): return min((n for n in range(lo, hi + 1) if (n - 1) % 7 + 1 == d), key=lambda n: abs(n - ctr))      # the step with scale degree d nearest the middle of the range
    rng = random.Random(seed); M = make_motive(rng, lo, hi, D, kind); r1 = [b for _, b in M[0]]
    k = rng.choice([-1, 1, 2]); bars = []
    u2 = fit(shift(M, k), lo, hi)
    if u2 is None: raise ValueError("sequence out of range")
    bars += M + u2 + [vary_rhythm(M[0], rng), M[1]] + [approach_bar(r1, D(2), D(5)), [(D(1), 4)]]
    inv = fit(invert(M), lo, hi)
    if inv is None: raise ValueError("inversion out of range")
    inv2 = fit(shift(inv, -1), lo, hi)
    if inv2 is None: raise ValueError("inversion sequence out of range")
    f2 = shift([M[0]], 1)[0]
    if max(n for n, _ in f2) > hi: f2 = M[0]
    bars += inv + inv2 + [M[0], f2] + [approach_bar(r1, D(4), D(3) if rng.random() < .5 else D(6)), [(rng.choice([D(5), D(5), D(2)]), 4)]]
    u10 = fit(shift(M, 2), lo, hi); u11 = fit(shift(M, 3 + (1 if form else 0)), lo, hi)
    if u10 is None or u11 is None: raise ValueError("climb out of range")
    bars += M + u10 + u11 + [approach_bar(r1, D(4), D(6)), [(D(5), 4)]]
    a1, a2 = augment(M[0]); b1, b2 = augment(shift([M[0]], -1)[0])
    bars += [a1, a2, b1, b2, approach_bar(r1, D(5), D(6)), approach_bar(r1, D(2), D(4)), [(D(5), 2), (D(2), 2)], [(D(1), 4)]]
    if any(n < lo or n > hi for bar in bars for n, _ in bar): raise ValueError("out of range")
    return [list(b) for b in bars], M

# ------------------------------------------------------------------ harmony chosen to fit the tune
TRI = {"I": (1, 3, 5), "ii": (2, 4, 6), "iii": (3, 5, 7), "IV": (4, 6, 1), "V": (5, 7, 2), "vi": (6, 1, 3)}
TRANS = {"I": {"I": 2, "ii": 2, "iii": 3, "IV": 1, "V": 1, "vi": 1}, "ii": {"V": 0, "I": 5, "IV": 3, "ii": 3, "vi": 3, "iii": 4},
         "iii": {"vi": 1, "IV": 1, "ii": 2, "I": 3, "V": 3, "iii": 3}, "IV": {"V": 1, "I": 1, "ii": 1, "IV": 2, "vi": 3, "iii": 3},
         "V": {"I": 0, "vi": 3, "V": 3, "IV": 6, "ii": 7, "iii": 7}, "vi": {"ii": 1, "IV": 1, "V": 2, "I": 3, "iii": 2, "vi": 2}}
def deg(n): return (n - 1) % 7 + 1
def harmonize(bars, forced=None):
    """one chord per bar by dynamic programming; the first note of every bar must be a chord tone, beat 3 should be, the rest are passing notes"""
    forced = forced or {1: {"I"}, 7: {"V"}, 8: {"I"}, 16: {"V"}, 24: {"V"}, 31: {"V"}, 32: {"I"}, 15: {"ii", "IV", "I"}, 23: {"ii", "IV", "I"}, 30: {"ii", "IV"}}
    names = list(TRI); INF = 10 ** 6; best = [{} for _ in bars]; back = [{} for _ in bars]
    def local(i, c):
        if c not in forced.get(i + 1, set(names)): return INF
        bar = bars[i]; t = 0; cost = 0
        for n, b in bar:
            inn = deg(n) in TRI[c]
            if t == 0 and not inn: cost += 100
            elif t == 2 and not inn: cost += 7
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
    """lower is better: singable (few leaps), shaped (one clear climax in phrase C), varied (not too many repeated notes)"""
    seq = [n for bar in bars for n, _ in bar]; sc = 0
    for a, b in zip(seq, seq[1:]):
        d = abs(a - b); sc += 4 if d >= 4 else 1.5 if d == 3 else 0
    sc += sum(1 for a, b in zip(seq, seq[1:]) if a == b) * 0.4
    peak = max(seq); where = [i for i, bar in enumerate(bars) if any(n == peak for n, _ in bar)]
    if not any(16 <= i < 24 for i in where): sc += 6                    # the climax belongs in the third phrase
    sc += (max(seq) - min(seq) - 8) * 1.0 if max(seq) - min(seq) > 8 else 0
    return sc

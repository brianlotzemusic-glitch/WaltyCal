"""Cohesive 32-bar compositions from ONE motive (Foundation, step 1: 4/4, major keys, whole/half/quarter notes).
The whole piece is derived from a two-bar motive M: M is stated, answered by a sequence, varied; turned upside down and fragmented in the contrast;
restated and driven to a climax; and finally augmented (longer notes) into the closing cadence. Harmony is chosen AFTER the tune by a progression grammar
so every strong-beat tune note is a chord tone and the cadences (half at 16, half at 24, full at 8 and 32) are fixed.
A bar is a list of (n, beats) with n = a diatonic scale step (1 = tonic, 8 = tonic an octave up, 0 = the 7th below, ...) and beats 1, 2 or 4."""
import random

# ------------------------------------------------------------------ helpers
DUR = {4: "w", 2: "h", 1: "q"}
def tok(n, beats):
    deg = (n - 1) % 7 + 1; octv = (n - 1) // 7
    return f"{deg}{chr(39) * octv if octv > 0 else ',' * -octv}:{DUR[beats]}"
def bar_text(bar): return " ".join(tok(n, b) for n, b in bar)
def shift(bars, k): return [[(n + k, b) for n, b in bar] for bar in bars]
def invert(bars):
    pivot = bars[0][0][0]; return [[(2 * pivot - n, b) for n, b in bar] for bar in bars]
def beats(bar): return sum(b for _, b in bar)

RHYTHMS_A = [[1, 1, 2], [2, 1, 1], [1, 1, 1, 1], [2, 2], [1, 1, 2], [1, 2, 1]]      # first bar of the motive
RHYTHMS_B = [[1, 1, 2], [2, 2], [4], [1, 1, 2], [2, 1, 1]]                            # second bar: ends on a long note

def make_motive(rng, lo=1, hi=8):
    """two bars. Mostly steps and repeated notes, at most one leap, ends on an open note (3, 5 or 2)."""
    for _ in range(200):
        ra, rb = rng.choice(RHYTHMS_A), rng.choice(RHYTHMS_B); n = rng.choice([1, 3, 5, 5, 3]); notes = [n]; leaps = 0
        for i in range(len(ra) + len(rb) - 1):
            step = rng.choices([0, 1, -1, 2, -2, 3, -3, 4], [2, 4, 4, 2, 2, 1, 1, 1])[0]
            if abs(step) >= 3: leaps += 1
            n = min(hi, max(lo, n + step)); notes.append(n)
        notes[-1] = rng.choice([3, 5, 2, 5])
        if leaps > 1 or len(set(notes)) < 3 or max(notes) - min(notes) > 5: continue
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
    """a bar that walks in steps from `via` to `end_note` using the motive's rhythm"""
    k = len(rhythm); notes = [via]
    for i in range(1, k): notes.append(notes[-1] + (1 if end_note > notes[-1] else -1 if end_note < notes[-1] else 0))
    notes[-1] = end_note if k > 1 else via
    return [(n, b) for n, b in zip(notes, rhythm)]

# ------------------------------------------------------------------ the whole piece
def compose(seed, form=0):
    """-> 32 bars (lists of (n, beats)), the motive, and a description of the form"""
    rng = random.Random(seed); M = make_motive(rng); r1 = [b for _, b in M[0]]
    m_end = M[1][-1][0]
    bars = []
    # phrase A (1-8): statement, sequence answer, varied restatement, full close
    u1 = M
    u2 = shift(M, rng.choice([-1, 1, 2]) if form != 2 else -2)
    u3 = [vary_rhythm(M[0], rng), M[1]] if form != 1 else shift(M, 0)
    pac = [approach_bar(r1, 2, rng.choice([5, 4, 3])) if sum(r1) == 4 else [(2, 4)], [(1, 4)]]
    bars += u1 + u2 + u3 + pac
    # phrase B (9-16): the motive turned upside down, fragmented and sequenced upward, half close
    inv = invert(M); inv = shift(inv, 1 + max(0, 3 - min(n for b in inv for n, _ in b)))        # keep it in range
    u5 = inv; u6 = shift(inv, -1)
    frag = M[0]; u7 = [shift([frag], 0)[0], shift([frag], 1)[0]]
    hc = [approach_bar(r1, 4, rng.choice([2, 3, 4])), [(5, 4)]]
    bars += u5 + u6 + u7 + hc
    # phrase C (17-24): the motive returns, climbs to a climax, half close
    u9 = M; u10 = shift(M, 2); u11 = shift(M, 3 if form != 2 else 4)
    hc2 = [approach_bar(r1, 6, rng.choice([5, 4])), [(5, 4)]]
    bars += u9 + u10 + u11 + hc2
    # phrase D (25-32): the motive in long notes, then the cadence
    a1, a2 = augment(M[0]); b1, b2 = augment(shift([M[0]], -1)[0])
    pen = [approach_bar(r1, 2, rng.choice([4, 3, 5])), [(2, 2), (2, 2)]] if form != 1 else [[(4, 2), (2, 2)], [(2, 2), (2, 2)]]
    final = [(1, 4)]
    bars += [a1, a2, b1, b2] if True else []
    bars = bars[:24] + [a1, a2, b1, b2] + [approach_bar(r1, 2, 4), [(5, 2), (2, 2)], [(1, 4)]][:0]
    # bars 25-28 augmented; 29-30 penultimate (ii-V area), 31 dominant, 32 tonic
    bars = bars[:28] + [approach_bar(r1, 4, 6), approach_bar(r1, 2, 4) if sum(r1) == 4 else [(2, 4)], [(2, 2), (7 - 7 + 2, 2)], [(1, 4)]]
    bars = [b for b in bars]
    return bars, M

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

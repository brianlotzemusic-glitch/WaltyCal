"""Phrase-grammar composer for the Upper books (replaces the single fixed four-phrase plan of gen_up.compose).

A tune is four 8-bar phrases. Each phrase is a BODY chosen from several builders (statement, answer by inversion, dialogue between two motives,
sequence chain, riff, lyric arcs, augmentation) followed by a CADENCE pair. The cadence bars keep the same arrival notes as before
(bar 7 on 2, bar 16 on 5, bar 24 on 5, bar 31 on 2, bar 32 on the tonic) so harmony, voicing and the automatic checks are unchanged;
what varies is everything in between: which phrase types appear, in which order, with which motives, rhythms, contours and approach figures.
compose(seed, ...) -> (32 bars, first motive)."""
import random
from gen_up import BPB, cells, fit, shift, invert, approach_bar, vary_rhythm, augment4, make_motive, deg

P1 = [("stmt", 5), ("dialog", 3), ("riff", 2), ("lyric", 3), ("chain", 1)]
P2 = [("answer", 4), ("chain", 3), ("dialog", 2), ("lyric", 2), ("contrast", 4), ("riff", 1)]
P3 = [("stmt_up", 3), ("chain_up", 4), ("riff_up", 2), ("dialog_up", 2), ("lyric_up", 2)]
P4 = [("aug", 3), ("return", 4), ("return_p1", 3), ("contrast", 2), ("tag", 2)]


def pick(rng, table): return rng.choices([t for t, _ in table], [w for _, w in table])[0]


def compose(seed, lo, hi, meter, feats, kind, minor=False, modulate=False):
    bpb = BPB[meter]; rng = random.Random(seed); ctr = (lo + hi) / 2
    def D(d): return min((n for n in range(lo, hi + 1) if deg(n) == d), key=lambda n: abs(n - ctr))
    allc = cells(meter, feats, kind); cA = [c for c in allc if len(c) >= 2]
    if kind == "slow": cA = [c for c in cA if sum(1 for x in c if x < 1) == 0] or cA
    slowc = [c for c in cells(meter, set(), "slow") if len(c) >= 2 and all(x >= 1 for x in c)] or cA
    M = make_motive(rng, lo, hi, D, cA, allc, bpb)
    N = None
    for _ in range(12):                                      # a second, rhythmically different motive
        N = make_motive(rng, lo, hi, D, cA, allc, bpb)
        if [b for _, b in N[0]] != [b for _, b in M[0]]: break
    L = make_motive(rng, lo, hi, D, slowc, slowc, bpb)       # a lyric (long-note) motive
    r1 = [b for _, b in M[0]]; rN = [b for _, b in N[0]]; rL = [b for _, b in L[0]]
    def F(unit):
        out = fit(unit, lo, hi)
        if out is None: raise ValueError("phrase out of range")
        return out
    def S(unit, k): return F(shift(unit, k))
    k1 = rng.choice([-1, 1, 2])
    def RV(unit, p=.55):
        """rhythmic development: the same notes in a different rhythm of the same length (keeps contour, changes feel)"""
        out = []
        for bar in unit:
            cur = [b for _, b in bar]; alts = [c for c in allc if len(c) == len(bar) and abs(sum(c) - bpb) < 1e-9 and list(c) != cur]
            if alts and rng.random() < p: c = rng.choice(alts); out.append([(n, d) for (n, _), d in zip(bar, c)])
            else: out.append(bar)
        return out

    def body(kind_, n, top=0):
        """n bars (6 or 4) of a phrase; top raises the whole phrase (climax phrases)"""
        if kind_ in ("stmt", "stmt_up", "return"):
            u = M if kind_ != "stmt_up" else S(M, top)
            return (u + RV(S(u, k1)) + [vary_rhythm(u[0], rng), u[1]])[:n]
        if kind_ == "return_p1": return None                  # filled in by the caller (a repeat of phrase 1)
        if kind_ == "answer":
            inv = F(invert(M)); inv2 = S(inv, -1)
            return (inv + RV(inv2) + [M[0], S([M[0]], 1)[0]])[:n]
        if kind_ == "contrast":
            u = N if rng.random() < .7 else L
            return (u + RV(S(u, rng.choice([-1, 1, 2]))) + [u[0], S([u[1]], 1)[0]])[:n]
        if kind_ in ("dialog", "dialog_up"):
            a, b = (M, N) if rng.random() < .5 else (N, M)
            if kind_ == "dialog_up": a, b = S(a, top), S(b, top)
            return [a[0], b[0], S([a[0]], 1)[0], S([b[0]], -1)[0], a[0], vary_rhythm(b[0], rng)][:n]
        if kind_ in ("chain", "chain_up"):
            step = rng.choice([-1, -1, 1]) if kind_ == "chain" else rng.choice([1, 1, 2])
            u = M if rng.random() < .6 else N
            if kind_ == "chain_up": u = S(u, top)
            return (u + RV(S(u, step)) + RV(S(u, 2 * step), .7))[:n]
        if kind_ in ("riff", "riff_up"):
            r = M[0] if rng.random() < .6 else N[0]
            if kind_ == "riff_up": r = S([r], top)[0]
            pat = rng.choice([[0, 0, 1, 0, -1, 0], [0, 1, 2, 1, 0, -1], [0, 0, 0, 2, 2, 0], [0, -1, 0, 1, 0, 2], [0, 0, 2, 2, 1, 0]])
            return [S([r], p)[0] if i == 0 else RV(S([r], p), .35)[0] for i, p in enumerate(pat)][:n]
        if kind_ in ("lyric", "lyric_up"):
            u = L if kind_ == "lyric" else S(L, top)
            return (u + RV(S(u, 1), .4) + RV(S(u, rng.choice([-1, 2])), .5))[:n]
        if kind_ == "tag":
            return (N + S(M, 1) + [M[0], vary_rhythm(M[0], rng)])[:n]
        raise ValueError(kind_)

    def cad(r_a, d_end1, via1, d_end2):
        """bar A approaches d_end1 along rhythm r_a from via1; bar B is one long note on d_end2"""
        return [approach_bar(r_a, d_end1, via1), [(d_end2, bpb)]]

    rc = rng.choice([r1, rN, rL])                           # rhythm of the approach bars
    bars = []
    # phrase 1: 6 body bars, bar 7 -> 2, bar 8 -> 1
    k = pick(rng, P1); bars += body(k, 6) + cad(rc, D(2), D(5), D(1))
    # phrase 2: bar 15 approaches 4, bar 16 on 5 (or 2 when the tune does not modulate)
    k2 = pick(rng, P2); b2 = body(k2, 6)
    bars += b2 + cad(rc, D(4), D(3) if rng.random() < .5 else D(6), D(5) if modulate else rng.choice([D(5), D(5), D(2)]))
    # phrase 3: climax, bar 23 approaches 4 from 6, bar 24 on 5
    k3 = pick(rng, P3); top = rng.choice([2, 3, 3, 4])
    b3 = None
    for t in (top, top - 1, top - 2, 1):
        try: b3 = body(k3, 6, t); break
        except ValueError: continue
    if b3 is None: raise ValueError("climax out of range")
    bars += b3 + cad(rc, D(4), D(6), D(5))
    # phrase 4: four body bars, then the closing figure (5 -> 2 -> 1) as before
    k4 = pick(rng, P4)
    if k4 == "aug" and bpb == 4:
        try:
            a1, a2 = augment4(M[0]); b1, b2_ = augment4(shift([M[0]], -1)[0]); b4 = [a1, a2, b1, b2_]
        except ValueError: b4 = body("return", 4)
    elif k4 == "return_p1": b4 = bars[:4]
    elif k4 == "aug": b4 = body("return", 4)
    else: b4 = body(k4, 4)
    last = [(D(5), 1.5), (D(2), 1.5)] if meter == "6/8" else [(D(5), 3), (D(2), 3)] if meter == "12/8" else [(D(5), bpb - 1), (D(2), 1)] if bpb >= 3 else [(D(2), bpb)]
    bars += b4 + [approach_bar(rc, D(5), D(6)), approach_bar(rc, D(2), D(4)), last, [(D(1), bpb)]]
    if any(n < lo or n > hi for bar in bars for n, _ in bar): raise ValueError("out of range")
    if any(abs(sum(b for _, b in bar) - bpb) > 1e-9 for bar in bars): raise ValueError("bar sum")
    return [list(b) for b in bars], M

"""Two more ways to make a cohesive 32-bar Foundation piece, taken from techniques seen in the owner's scores (no notes copied, only forms and textures):
 * CHACONNE (Holst, First Suite in Eb, I): an 8-bar ground bass repeated four times; each repetition adds a layer (bass alone, + slow tune, + a moving counter-tune, tutti with the two tunes swapped).
 * ROUND (the staggered entries at the start of the Danny Boy arrangement and the classic round): an 8-bar tune over a 4-chord loop, and the same tune entering again four bars later, so two lines are
   always different bars of the same tune over the same chords."""
import random
from motif import TRI, bar_text, deg, shift

CELLS = {"slow": [[4], [2, 2], [4], [2, 2], [2, 1, 1]], "mid": [[2, 2], [2, 1, 1], [1, 1, 2], [4], [1, 1, 1, 1]], "busy": [[1, 1, 2], [2, 1, 1], [1, 1, 1, 1], [1, 1, 2], [2, 2]]}
CHORD_DEG = lambda name: set(TRI[name])

def tune_over(rng, chords, lo, hi, kind="mid", end_on=None, start_near=None, tries=120):
    """a tune of len(chords) bars over the given chords: the first note of every bar is a chord tone, steps mostly, one climax, joined bar to bar.
    end_on: n of the closing note (last bar is then a whole note); start_near: n the first bar should begin near."""
    best, best_cost = None, 1e9; mid = (lo + hi) / 2
    for _ in range(tries):
        bars = []; prev = start_near if start_near is not None else rng.choice([n for n in range(lo, hi + 1) if deg(n) in (1, 3, 5)]); cost = 0
        for i, ch in enumerate(chords):
            last = i == len(chords) - 1
            if last and end_on is not None: bars.append([(end_on, 4)]); cost += abs(end_on - prev) * 1.5; prev = end_on; continue
            r = rng.choice(CELLS[kind])
            tones = [n for n in range(lo, hi + 1) if deg(n) in CHORD_DEG(ch)]
            first = min(tones, key=lambda n: abs(n - prev) + rng.random() * 1.5); cost += abs(first - prev) * (1.5 if abs(first - prev) > 2 else .3)
            notes = [first]
            for _k in r[1:]:
                step = rng.choices([0, 1, -1, 2, -2, 3], [2, 4, 4, 2, 2, 1])[0]; nn = min(hi, max(lo, notes[-1] + step)); cost += (3 if abs(step) >= 3 else 0) + (.5 if step == 0 else 0); notes.append(nn)
            bars.append([(n, b) for n, b in zip(notes, r)]); prev = notes[-1]
        seq = [n for bar in bars for n, _ in bar]; peak = max(seq)
        cost += abs(peak - mid) * .3 + (0 if seq.index(peak) > len(seq) * .3 else 3) + (max(seq) - min(seq) > 9) * 5
        if cost < best_cost: best, best_cost = bars, cost
    return best

GROUNDS = [["I", "V", "vi", "iii", "IV", "I", "IV", "V"], ["I", "vi", "IV", "V", "I", "vi", "IV", "V"], ["I", "IV", "vi", "V", "I", "IV", "ii", "V"]]
LOOPS = [["I", "V", "vi", "IV"], ["I", "vi", "IV", "V"], ["I", "IV", "V", "IV"], ["I", "V", "IV", "V"]]

def chaconne(seed, lo, hi):
    """-> dict with per-variation melody bars, counter bars and chords. Variation 4 closes (V, I) on a long tonic."""
    rng = random.Random(seed); g = list(rng.choice(GROUNDS))
    T1 = tune_over(rng, g, lo, hi, "slow"); T2 = tune_over(rng, g, lo, hi, "busy")
    chords4 = g[:6] + ["V", "I"]
    tonic = min((n for n in range(lo, hi + 1) if deg(n) == 1), key=lambda n: abs(n - (lo + hi) / 2))
    T1c = tune_over(rng, chords4, lo, hi, "slow", end_on=tonic); T2c = tune_over(rng, chords4, lo, hi, "busy", end_on=tonic)
    rest = [[(1, 4)]] * 0
    return dict(chords=[g, g, g, chords4], mel=[None, T1, T1, T2c], ctr=[None, None, T2, T1c], ground=g)

def roundform(seed, lo, hi):
    """-> mel and ctr bar lists (32 each) and chords (32). The tune is 8 bars (A over the loop, B over the loop); entry 2 starts four bars later; bars 29-32 close together."""
    rng = random.Random(seed); L = list(rng.choice(LOOPS))
    tonic = min((n for n in range(lo, hi + 1) if deg(n) == 1), key=lambda n: abs(n - (lo + hi) / 2))
    A = tune_over(rng, L, lo, hi, "mid"); B = tune_over(rng, L, lo, hi, "mid", start_near=A[-1][-1][0])
    cad_chords = ["I", "IV", "V", "I"]
    C = tune_over(rng, cad_chords, lo, hi, "mid", end_on=tonic, start_near=B[-1][-1][0])
    chords = (L * 7)[:28] + cad_chords
    cycle = A + B
    mel = [cycle[i % 8] for i in range(28)] + C
    ctr = [[(1, 4)] for _ in range(4)]            # placeholder rests, replaced below
    ctr = [None] * 4 + [cycle[(i - 4) % 8] for i in range(4, 28)] + shift(C, 0)
    return dict(chords=chords, mel=mel, ctr=ctr, loop=L)

"""Foundation book, step 1 (examples 1-10, Level 1.5 to 1.65): cohesive 32-bar chorales and folk-song style pieces built from one motive (see motif.py).
Each piece is composed, harmonized, built, and put through ALL the automatic checks; a seed that fails any check is skipped."""
import sys, os, dataclasses
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import *
from checks import *
from plans30 import FOUNDATION_PLANS
from motif import compose, harmonize, bar_text, DUR, tune_score

# per key: (concert pitch of scale step 1, lo, hi, T): the tune stays inside the first-year trumpet, flute and clarinet range at Level 1.5 (C4 to Eb5 concert) and closes on the tonic step T
KEYS = {"Bb": (58, 2, 11), "Eb": (63, -1, 8), "F": (65, -2, 6)}
TEMPI = [("Andante", 72), ("Moderato", 88), ("Adagio", 60), ("Andante", 80), ("Moderato", 92), ("Andante", 76), ("Adagio", 66), ("Moderato", 84), ("Andante", 84), ("Moderato", 96)]
PLANS = FOUNDATION_PLANS

# phrase-by-phrase orchestration: (accompaniment texture, who carries the tune, counter-melody on?)  Every phrase has a different texture and the tune changes hands.
TEMPLATES = [
 [("pulse", "woods", False), ("walk", "brass", True), ("sync", "tutti", True), ("homo", "tutti_r", False)],
 [("half", "brass", False), ("pulse", "woods_r", True), ("walk", "tutti", True), ("sync", "tutti_r", True)],
 [("sync", "woods", False), ("homo", "brass_r", False), ("walk", "tutti", True), ("pulse", "tutti_r", True)],
 [("walk", "tutti", False), ("half", "woods", True), ("pulse", "brass", True), ("homo", "tutti_r", True)],
 [("pulse", "brass", False), ("sync", "woods", True), ("walk", "tutti_r", True), ("half", "tutti", False)],
 [("half", "woods_r", False), ("walk", "brass", True), ("sync", "tutti", True), ("pulse", "tutti_r", False)],
]

def focus(M, key, n):
    """one or two sentences on execution and musicality, from what this piece actually does"""
    r1 = [b for _, b in M[0]]
    lead = ("Aim each short note at the long note it leads to, and let the long note sing." if 1 in r1 else "Play the long notes full and connected and keep the half-note pulse steady.")
    arc = ["The opening idea comes back in every phrase, so listen for it in the other parts and match its shape.",
           "Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics.",
           "The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume.",
           "Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change."][n % 4]
    return f"{lead} {arc}"

def make_piece(n, key, tempo, seed0, level_book="Foundation", why=None, want=14):
    from collections import Counter
    why = Counter() if why is None else why
    found = []
    for seed in range(seed0, seed0 + 600):
        reg, lo, hi = KEYS[key]
        try: bars, M = compose(seed, lo, hi)
        except Exception: why['compose'] += 1; continue
        if any(sum(b for _, b in bar) != 4 for bar in bars): continue
        chords, cost = harmonize(bars)
        if cost >= 100: why['harmony'] += 1; continue
        if len({tuple(bar_text(b) for b in bars[i:i + 2]) for i in range(0, 32, 2)}) < 8: why['dup'] += 1; continue        # too many identical 2-bar units
        secs = []
        for p in range(4):
            mel = " | ".join(bar_text(b) for b in bars[p * 8:(p + 1) * 8]); ch = " | ".join(chords[p * 8:(p + 1) * 8])
            perc = [dict(tp=True), dict(tp=True, sdp=True, bdp=True), dict(tp=True, sdp=True, bdp=True, crash=[1]), dict(tp=True, sdp=True, bdp=True, crash=[8])][p]
            dyn = [{1: "mp"}, {1: "mp"}, {1: "f"}, {1: "f", 8: "mp"}][p]; hp = [[], [(5, 8, "cresc")], [], [(5, 8, "dim")]][p]
            style, who, ctr = TEMPLATES[(n - 1) % len(TEMPLATES)][p]
            secs.append(Section("ABCD"[p], key, "4/4", 8, reg, mel, ch, style=style, plan=who + ('' if ctr else '_n'), ctr_auto=ctr,
                                tempo=(tempo[0], tempo[1], "q") if p == 0 else None, dyn=dyn, hairpins=hp, perc=perc, text={7: "rit."} if p == 3 else {}))
        piece = Piece(n, 1, f"Foundation {n}", "Chorale", secs, PLANS, blurb=focus(M, key, n), level=level_of(level_book, n), book=level_book)
        try:
            b = build(piece); asg, errs = assign_all(b)
            if errs: why['assign:' + errs[0][:80]] += 1; continue
            bads = [(nm, x[:1]) for nm, x in run_all(b, asg) if x]
            if bads: why['check:' + bads[0][0] + ' ' + str(bads[0][1])[:90]] += 1; continue
        except Exception as e: why['build:' + str(e)[:60]] += 1; continue
        found.append((tune_score(bars), seed, piece))
        if len(found) >= want: break
    if found:
        found.sort(key=lambda x: x[0]); return found[0][2], found[0][1]
    raise RuntimeError(f"no passing seed for example {n}: {dict(why.most_common(8))}")

def step1():
    order = ["Bb", "Eb", "F", "Bb", "Eb", "F", "Bb", "F", "Eb", "Bb"]; out = []; used = set(); seed0 = 0
    for n in range(1, 11):
        piece, seed = make_piece(n, order[n - 1], TEMPI[n - 1], seed0)
        out.append(piece); seed0 = seed0 + 120
    return out

if __name__ == "__main__":
    for p in step1(): print(p.num, p.level, p.sections[0].key, "ok")

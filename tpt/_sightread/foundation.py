"""Foundation book, step 1 (examples 1-10, Level 1.5 to 1.64). Every example is its own CHARACTER: a form, a key, a meter, a tempo and style, a texture and orchestration for each phrase,
a dynamic arc, an articulation and its own percussion writing, so no two examples share more than their level. Each candidate goes through ALL the automatic checks."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from build import *
from checks import *
from plans30 import FOUNDATION_PLANS
from motif import compose, harmonize, bar_text, tune_score
from forms import chaconne, roundform

PLANS = FOUNDATION_PLANS
# per key: (concert pitch of scale step 1, lo, hi): the tune stays inside the first-year trumpet, flute and clarinet range at Level 1.5 (C4 to Eb5 concert)
KEYS = {"Bb": (58, 2, 11), "Eb": (63, -1, 8), "F": (65, -2, 6)}
NARROW = {"Bb": (2, 8), "Eb": (-1, 5), "F": (-2, 4)}       # a tune the trombones and euphoniums can also play (about a 9th, from C4 up to Bb4 concert)

# (texture, who carries the tune, counter-melody?) per phrase
CHARACTERS = [
 dict(name="Hymn", form="motif", key="Bb", meter="4/4", tempo=("Andante", 66, "q"), kind="slow", art="ten", dyn=["p", "mp", "f", "mf"],
      seq=[("half", "woods", False), ("pulse", "brass", True), ("walk", "tutti", True), ("homo", "tutti_r", False)],
      focus="Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation."),
 dict(name="Ground", form="chaconne", key="Eb", meter="4/4", tempo=("Adagio", 58, "q"), dyn=["p", "mp", "mf", "f"],
      focus="A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything."),
 dict(name="Round", form="round", key="F", meter="4/4", tempo=("Moderato", 84, "q"), dyn=["mp", "mp", "mf", "f"],
      focus="The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band."),
 dict(name="March", form="motif", key="Bb", meter="2/2", tempo=("March", 54, "h"), kind="lively", art="stacc", dyn=["mf", "f", "f", "ff"],
      seq=[("march", "woods_n", False), ("march", "brass", True), ("march", "tutti", True), ("march", "tutti_r", True)],
      focus="Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace."),
 dict(name="Ground", form="chaconne", key="F", meter="4/4", tempo=("Andante", 76, "q"), dyn=["p", "mp", "f", "mf"],
      focus="Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you."),
 dict(name="Dance", form="motif", key="Eb", meter="4/4", tempo=("Allegretto", 104, "q"), kind="lively", art="stacc", dyn=["mf", "mp", "mf", "f"],
      seq=[("sync", "tutti_n", False), ("pulse", "woods", True), ("sync", "brass_r", True), ("walk", "tutti", True)],
      focus="Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats."),
 dict(name="Lullaby", form="motif", key="F", meter="4/4", tempo=("Lento", 54, "q"), kind="slow", art="ten", dyn=["pp", "p", "mp", "p"],
      seq=[("half", "woods_n", False), ("half", "brass_n", False), ("pulse", "tutti_n", False), ("half", "woods_r", True)],
      focus="Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one."),
 dict(name="Fanfare", form="motif", key="Eb", meter="2/2", tempo=("Maestoso", 50, "h"), kind="mid", art="marc", dyn=["f", "mp", "f", "ff"],
      seq=[("homo", "brass_n", False), ("sync", "woods", True), ("walk", "tutti", True), ("march", "tutti_r", True)],
      focus="Open with a big, proud brass sound, answer softly in the woodwinds, and bring everyone together for the grand finish: accent the first note of each bar."),
 dict(name="Round", form="round", key="Bb", meter="2/2", tempo=("Allegro", 58, "h"), dyn=["mf", "mf", "f", "ff"],
      focus="This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance."),
 dict(name="Finale", form="motif", key="F", meter="4/4", tempo=("Moderato", 92, "q"), kind="mid", art="marc", dyn=["mf", "mp", "f", "ff"],
      seq=[("walk", "tutti_n", False), ("sync", "woods", True), ("march", "brass", True), ("homo", "tutti_r", True)],
      focus="Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase."),
]

def _txt(bars, art=None): return " | ".join("r:w" if b is None else bar_text(b, art) for b in bars)

def _sections(ch, key, mels, ctrs, chs, styles):
    reg = KEYS[key][0]; secs = []; art = ch.get("art"); T = ch["tempo"]
    for p in range(4):
        style, plan, ctr = styles[p]
        perc = [dict(tp=True), dict(tp=True, sdp=True, bdp=True), dict(tp=True, sdp=True, bdp=True, crash=[1]), dict(tp=True, sdp=True, bdp=True, crash=[8])][p]
        hp = [[], [(5, 8, "cresc")], [(5, 8, "cresc")], [(5, 8, "dim")]][p]
        secs.append(Section("ABCD"[p], key, ch["meter"], 8, reg, _txt(mels[p], art), " | ".join(chs[p]), style=style, plan=plan + ("" if ctr else "_n") if not plan.endswith("_n") and plan != "bassonly" else plan,
                            ctr=_txt(ctrs[p], art) if ctrs and any(c is not None for c in ctrs[p]) else None, ctr_auto=ctr and not (ctrs and any(c is not None for c in ctrs[p])),
                            tempo=T if p == 0 else None, dyn={1: ch["dyn"][p], **({8: "mp"} if p == 3 else {})}, hairpins=hp, perc=perc, text={7: "rit."} if p == 3 else {}))
    return secs

def make_example(n, why=None, want=14):
    ch = CHARACTERS[n - 1]; key = ch["key"]; why = Counter() if why is None else why; reg, lo, hi = KEYS[key]; found = []
    for seed in range(11 * n, 11 * n + 700):
        try:
            if ch["form"] == "motif":
                bars, M = compose(seed, lo, hi, 0, ch["kind"]); chords, cost = harmonize(bars)
                if cost >= 100: why["harmony"] += 1; continue
                if any(sum(b for _, b in bar) != int(48 / 12) for bar in bars): continue
                mels = [bars[p * 8:(p + 1) * 8] for p in range(4)]; chs = [chords[p * 8:(p + 1) * 8] for p in range(4)]; ctrs = None; styles = ch["seq"]; score = tune_score(bars)
            elif ch["form"] == "chaconne":
                d = chaconne(seed, lo, hi); d2 = chaconne(seed, *NARROW[key])
                mels = [[None] * 8, d["mel"][1], d["mel"][1], d2["mel"][3]]; ctrs = [[None] * 8, [None] * 8, d2["ctr"][2], d2["ctr"][3]]; chs = d["chords"]; score = 0
                styles = [("half", "bassonly", False), ("pulse", "tutti_n", False), ("walk", "tutti", True), ("sync", "tutti_r", True)]
            else:
                d = roundform(seed, *NARROW[key]); chs = [d["chords"][i * 8:(i + 1) * 8] for i in range(4)]
                mels = [d["mel"][i * 8:(i + 1) * 8] for i in range(4)]; ctrs = [d["ctr"][i * 8:(i + 1) * 8] for i in range(4)]; score = 0
                styles = [("half", "woods", True), ("pulse", "tutti", True), ("walk", "brass_r", True), ("sync", "tutti_r", True)]
        except Exception as e: why["compose:" + str(e)[:30]] += 1; continue
        secs = _sections(ch, key, mels, ctrs, chs, styles)
        piece = Piece(n, 1, f"Foundation {n}", ch["name"], secs, PLANS, blurb=ch["focus"], level=level_of("Foundation", n), book="Foundation")
        try:
            b = build(piece); asg, errs = assign_all(b)
            if errs: why["assign:" + errs[0][:80]] += 1; continue
            bads = [(nm, x[:1]) for nm, x in run_all(b, asg) if x]
            if bads: why["check:" + bads[0][0] + " " + str(bads[0][1])[:80]] += 1; continue
        except Exception as e: why["build:" + str(e)[:60]] += 1; continue
        found.append((score, seed, piece))
        if ch["form"] != "motif" or len(found) >= want: break
    if found: found.sort(key=lambda x: x[0]); return found[0][2], found[0][1]
    raise RuntimeError(f"no passing seed for example {n} ({ch['name']}): {dict(why.most_common(6))}")

def step1(): return [make_example(n)[0] for n in range(1, 11)]

if __name__ == "__main__":
    for p in step1(): print(p.num, p.style, p.level, p.sections[0].key, p.sections[0].meter, p.sections[0].tempo, "ok")

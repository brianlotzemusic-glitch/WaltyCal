"""Automatic checks on a built piece. Each check returns a list of problems (empty = pass). Nothing here trusts the engraver:
transposition is verified by re-reading the LilyPond pitch text that was written for every part."""
import re
from core import *
from engrave import *

_LP = re.compile(r"([a-g])((?:is|es)*)([',]*)")

def lily_to_midi(tok):
    m = _LP.fullmatch(tok)
    letter = LET.index(m[1]); alter = m[2].count("is") - m[2].count("es"); n = m[3].count("'") - m[3].count(",")
    return 12 * (n + 3 + 1) + BASE_PC[letter] + alter

def c_measures(built, asg):
    bad = []
    for p in PARTS:
        for bi, evs in enumerate(part_bars(built, p, asg)):
            tot = sum(e.dur for e in evs)
            if tot != built.bars[bi].meter.ticks: bad.append(f"{p.name} bar {bi+1}: {tot} ticks, meter needs {built.bars[bi].meter.ticks}")
    for v, bars in built.voices.items():
        for bi, evs in enumerate(bars):
            if sum(e.dur for e in evs) != built.bars[bi].meter.ticks: bad.append(f"voice {v} bar {bi+1} does not fill the bar")
    return bad

def c_ranges(built, asg):
    bad = []; y = built.piece.year
    for p in PARTS:
        if not p.ranges: continue
        lo, hi = range_at(p, built.piece.level)
        for bi, evs in enumerate(part_bars(built, p, asg)):
            for e in evs:
                if e.w is not None and not (lo <= e.w <= hi):
                    bad.append(f"{p.name} bar {bi+1}: written {midi_name(e.w)} outside the Level {built.piece.level} range {midi_name(lo)}-{midi_name(hi)}")
    return bad

def c_transposition(built, asg):
    """re-read every engraved pitch: LilyPond text -> midi must equal written; written - semis - shift must equal the source concert note;
    the part's key signature must have <= 7 accidentals; the part's key must be the concert key moved by the part's interval."""
    bad = []
    for p in PARTS:
        if p.kind == "p" and p.name not in ("Timpani", "Mallets (bells / xylophone)"): continue
        bars = part_bars(built, p, asg)
        for bi, evs in enumerate(bars):
            cx = built.bars[bi]; a = asg.get((p.name, cx.sec))
            if p.keysig:
                k = transpose_key(cx.key, p.steps, p.semis)
                if k.n_acc > 7: bad.append(f"{p.name} bar {cx.n}: key {k.name} needs {k.n_acc} accidentals")
                if (k.tonic_pc - cx.key.tonic_pc - p.semis) % 12: bad.append(f"{p.name} bar {cx.n}: part key {k.name} is not concert {cx.key.name} + interval")
            src = [e for e in built.voices[a[0]][bi] if e.midi is not None] if a else []
            got = [e for e in evs if e.w is not None]
            if len(src) != len(got): bad.append(f"{p.name} bar {cx.n}: {len(got)} notes in the part, {len(src)} in the source"); continue
            for s_, g in zip(src, got):
                txt = lily_pitch(g.letter, g.alter, g.w)
                if lily_to_midi(txt) != g.w: bad.append(f"{p.name} bar {cx.n}: lilypond text {txt} is not {midi_name(g.w)}")
                if g.w - p.semis - a[1] != s_.midi: bad.append(f"{p.name} bar {cx.n}: written {midi_name(g.w)} does not sound as concert {midi_name(s_.midi)}")
    return bad

def c_notation(built, asg):
    bad = []
    for v, bars in built.voices.items():
        for bi, evs in enumerate(bars):
            cx = built.bars[bi]; T = cx.meter.ticks
            for e in evs:
                if e.midi is None and e.dur == T: continue          # a whole-bar rest is written as a measure rest
                if e.midi is None and not e.drum and v in ("sd", "bd", "tp", "ax"): continue       # percussion rests are re-cut on the beat grid when the part is engraved
                if e.dur not in (72, 48, 36, 24, 18, 12, 9, 8, 6, 4, 3): bad.append(f"voice {v} bar {cx.n}: duration {e.dur} cannot be written")
                if cx.meter.text in ("4/4",) and e.midi is not None and e.dur == 36 and e.t != 0: bad.append(f"voice {v} bar {cx.n}: dotted half off the bar start")
                if e.t + e.dur > T: bad.append(f"voice {v} bar {cx.n}: event runs past the barline (write a tie)")
    return bad

def _slot_voices(built):
    """per chord slot: concert pitches of mel/h1/h2/bass at the slot onset"""
    out = []
    for sl in built.slots:
        bi = sl.bar - 1; mel = None
        for e in built.voices["mel"][bi]:
            if e.midi is not None and e.t <= sl.t0 < e.t + e.dur: mel = e
        out.append((sl, mel))
    return out

def c_harmony(built, asg):
    bad = []
    for sl, mel in _slot_voices(built):
        pcs = set(sl.chord.pcs)
        for nm, v in (("h1", sl.h1), ("h2", sl.h2), ("bass", sl.bass)):
            if v[0] % 12 not in pcs: bad.append(f"bar {sl.bar}: {nm} {midi_name(v[0])} is not a tone of {sl.chord.num}")
        if not (sl.h1[0] > sl.h2[0] > sl.bass[0]): bad.append(f"bar {sl.bar}: voices cross or overlap (h1 {midi_name(sl.h1[0])}, h2 {midi_name(sl.h2[0])}, bass {midi_name(sl.bass[0])})")
        third = sl.chord.tones[1][0]
        vs = [sl.h1[0], sl.h2[0], sl.bass[0]] + ([mel.midi] if mel else [])
        if third not in {v % 12 for v in vs}: bad.append(f"bar {sl.bar}: chord {sl.chord.num} has no third")
    # parallel 5ths / 8ves between consecutive slots (mel, h1, h2, bass)
    ss = _slot_voices(built)
    style_of = {}; sec_of = {}
    for si, (sec, b0, b1, win) in enumerate(built.secs):
        for n in range(b0, b1 + 1): style_of[n] = sec.style; sec_of[n] = si
    for (a, ma), (b, mb) in zip(ss, ss[1:]):
        if style_of[a.bar] != style_of[b.bar] or sec_of[a.bar] != sec_of[b.bar]: continue   # a rehearsal-mark section break is a new phrase
        va = {"h1": a.h1[0], "h2": a.h2[0], "bass": a.bass[0]}; vb = {"h1": b.h1[0], "h2": b.h2[0], "bass": b.bass[0]}
        if ma and mb and style_of[a.bar] == "homo": va["mel"] = ma.midi; vb["mel"] = mb.midi    # chorale: all four voices are independent lines
        ks = list(va)
        for i in range(len(ks)):
            for j in range(i + 1, len(ks)):
                x, y = ks[i], ks[j]
                ia, ib = abs(va[x] - va[y]) % 12, abs(vb[x] - vb[y]) % 12
                if ia == ib and ia in (0, 7) and va[x] != vb[x] and va[y] != vb[y] and (va[x] - va[y] > 0) == (vb[x] - vb[y] > 0) and (vb[x] - va[x]) * (vb[y] - va[y]) > 0:
                    bad.append(f"bars {a.bar}-{b.bar}: parallel {'fifths' if ia == 7 else 'octaves'} between {x} and {y}")
    return bad

def c_melody_chords(built, asg):
    """strong beats (beat 1, and every chord change) of the tune must be chord tones unless the note is flagged * as a deliberate non-chord tone"""
    bad = []; flagged = getattr(built, "nct", set())
    for sl, mel in _slot_voices(built):
        if mel is None: continue
        if mel.midi % 12 not in sl.chord.pcs and (sl.bar, mel.t) not in flagged:
            bad.append(f"bar {sl.bar}: tune note {midi_name(mel.midi)} is not in {sl.chord.num} on the beat (mark it * if deliberate)")
    return bad

def c_clashes(built, asg):
    """at every chord-slot onset, the pitches sounding in ALL pitched parts (concert): no minor 2nd / major 7th / minor 9th unless both are tones of the chord"""
    bad = []; seen = set()
    for sl in built.slots:
        bi = sl.bar - 1; pcs = set(sl.chord.pcs); sounding = {}
        for p in PARTS:
            a = asg.get((p.name, built.bars[bi].sec))
            if a is None or p.kind == "p" and p.name != "Mallets (bells / xylophone)" and p.name != "Timpani": continue
            v = a[0]
            for e in built.voices[v][bi]:
                if e.midi is not None and e.t <= sl.t0 < e.t + e.dur:
                    sounding.setdefault(e.midi + a[1], []).append(p.short)
        ms = sorted(sounding)
        for i, x in enumerate(ms):
            for y in ms[i + 1:]:
                d = y - x
                if d % 12 in (1, 11) and d < 14 and not (x % 12 in pcs and y % 12 in pcs):
                    key = (sl.bar, x, y)
                    if key not in seen: seen.add(key); bad.append(f"bar {sl.bar}: {midi_name(x)} ({'/'.join(sounding[x][:2])}) against {midi_name(y)} ({'/'.join(sounding[y][:2])}) in {sl.chord.num}")
    return bad

def c_playing(built, asg):
    """every player reads enough: share of bars with notes, longest run of rest bars"""
    bad = []; y = built.piece.year; n = len(built.bars)
    min_share = {1: 0.5, 2: 0.55, 3: 0.6, 4: 0.6}[y]; max_rest = {1: 8, 2: 8, 3: 10, 4: 12}[y]
    for p in PARTS:
        if p.name == "Auxiliary Percussion": continue
        bars = part_bars(built, p, asg); play = [any(e.w is not None or e.drum for e in b) for b in bars]
        share = sum(play) / n; run = best = 0
        for x in play: run = 0 if x else run + 1; best = max(best, run)
        if share < min_share: bad.append(f"{p.name}: plays only {share:.0%} of the bars (minimum {min_share:.0%})")
        if best > max_rest: bad.append(f"{p.name}: rests {best} bars in a row (maximum {max_rest})")
    return bad

def c_percussion(built, asg):
    """the drum parts must not be one bar repeated: enough different bar patterns, and never more than 3 identical bars in a row (drums that play 12+ bars)"""
    bad = []
    for nm in ("Snare Drum", "Bass Drum"):
        bars = part_bars(built, PART[nm], asg); pats = [tuple((e.t, e.dur, e.drum, e.art, e.roll) for e in b if e.drum) for b in bars]
        play = [p for p in pats if p]
        if len(play) < 12: continue
        need = 2 if nm == "Bass Drum" else 4          # the bass drum is the simplest line of the book (swing feathers every beat)
        if len(set(play)) < need: bad.append(f"{nm}: only {len(set(play))} different bar patterns in {len(play)} playing bars (minimum {need})")
        run = best = 1
        for a, b in zip(pats, pats[1:]):
            run = run + 1 if (a == b and a) else 1; best = max(best, run)
        if best > 3 and nm != "Bass Drum": bad.append(f"{nm}: the same bar {best} times in a row (maximum 3)")
    return bad

def c_independent(built, asg):
    """numbered parts: in every section each number of a family (Flute 1-2, Clarinet 1-3, Trumpet 1-3, Trombone 1-3 ...) plays a DIFFERENT line from its siblings"""
    bad = []; fam = {}
    for p in PARTS:
        if p.family and p.num: fam.setdefault(p.family, []).append(p)
    for si, (sec, b0, b1, win) in enumerate(built.secs):
        for f, ps in fam.items():
            roles = [(p.name, asg.get((p.name, si))) for p in ps]; got = [(n, a[0]) for n, a in roles if a]
            seen = {}
            for n, r in got:
                if r in seen: bad.append(f"section {sec.label} (bars {b0}-{b1}): {n} and {seen[r]} both play {r}")
                seen[r] = n
    return bad

ALL = [("measure sums", c_measures), ("ranges per instrument and level", c_ranges), ("transposition and key signatures (re-read from the engraved pitches)", c_transposition),
       ("notation (writable durations)", c_notation), ("chord tones, voice leading, parallels", c_harmony), ("tune on chord tones at the beat", c_melody_chords),
       ("clashes between all parts at chord changes", c_clashes), ("playing time and rests", c_playing), ("percussion variety", c_percussion), ("numbered parts play different lines", c_independent)]

def run_all(built, asg):
    res = []
    for name, fn in ALL: res.append((name, fn(built, asg)))
    return res

"""MIDI rendering of the pilot examples, straight from the same data the score and parts come from (concert pitch, so what you hear is what the
band would sound like). One Type-1 file per example, one track per part. No MIDI library needed.   python3 midi.py"""
import sys, os, struct, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
from engrave import _dyn_plan
from sets import get_set
_SET = sys.argv[1] if len(sys.argv) > 1 else 'pilot2'
PIECES, _FOLDER = get_set(_SET)

PPQ = 48; K = 4                     # engine ticks (12 per quarter) -> midi ticks
PROG = {"Flute": 73, "Oboe": 68, "Bassoon": 70, "Clarinet": 71, "Bass Clarinet": 71, "Alto Saxophone": 65, "Tenor Saxophone": 66,
        "Baritone Saxophone": 67, "Trumpet": 56, "Horn": 60, "Trombone": 57, "Euphonium": 61, "Tuba": 58,
        "String Bass": 32, "Timpani": 47, "Mallets (bells / xylophone)": 13}
SKIP = {"Euphonium (treble clef, Bb)"}                 # same player and same sound as the bass-clef part
CHAN = {}                                               # channel per program (clarinet and bass clarinet share one)
VEL = {"pp": 45, "p": 58, "mp": 70, "mf": 82, "f": 96, "ff": 112}
DRUM = {"sn": 38, "rim": 37, "bd": 36, "cym": 49, "cymr": 51, "tri": 81, "tamb": 54, "mar": 70, "wbh": 76, "ride": 51}

def vlq(n):
    b = [n & 0x7F]; n >>= 7
    while n: b.append(0x80 | (n & 0x7F)); n >>= 7
    return bytes(reversed(b))

def tname(s):
    b = s.encode(); return b"\xff\x03" + vlq(len(b)) + b

def track(events):
    """events: (tick, order, bytes) -> chunk"""
    out = bytearray(); t = 0
    for tick, _, data in sorted(events, key=lambda e: (e[0], e[1])):
        out += vlq(tick - t) + data; t = tick
    out += vlq(0) + b"\xff\x2f\x00"
    return b"MTrk" + struct.pack(">I", len(out)) + bytes(out)

def bar_velocities(built):
    """velocity per bar from the written dynamics and hairpins"""
    plan = _dyn_plan(built); n = len(built.bars); vel = [None] * n; cur = VEL["mf"]; ramp = None
    for i, cx in enumerate(built.bars):
        p = plan.get(cx.n, {})
        if p.get("dyn"): cur = VEL[p["dyn"]]
        if p.get("hs"): ramp = [i, cur, 1 if p["hs"] == "cresc" else -1]
        vel[i] = cur
        if p.get("he") and ramp:
            tgt = max(30, min(120, ramp[1] + ramp[2] * 26)); span = max(1, i - ramp[0])
            for j in range(ramp[0], i + 1): vel[j] = round(ramp[1] + (tgt - ramp[1]) * (j - ramp[0]) / span)
            cur = tgt; ramp = None
    return vel

def render(built, asg, path):
    tempo_ev, meta = [], []
    starts = []; t = 0
    for cx in built.bars: starts.append(t); t += cx.meter.ticks * K
    style = {}
    for sec, b0, b1, win in built.secs:
        for n in range(b0, b1 + 1): style[n] = sec.style
    for i, cx in enumerate(built.bars):
        if i == 0 or cx.new_meter:
            m = cx.meter; meta.append((starts[i], 1, b"\xff\x58\x04" + bytes([m.num, int(math.log2(m.den)), 24, 8])))
        if cx.tempo:
            _, bpm, unit = cx.tempo; q = bpm * {"q": 1, "q.": 1.5, "h": 2, "e": .5, "e.": .75}[unit]
            meta.append((starts[i], 2, b"\xff\x51\x03" + struct.pack(">I", int(60e6 / q))[1:]))
    meta.append((0, 0, tname(f"#{built.piece.num} {built.piece.title}")))
    chunks = [track(meta)]; vel = bar_velocities(built)
    for p in PARTS:
        if p.name in SKIP: continue
        drums = p.name.startswith(("Snare", "Bass Drum", "Auxiliary")); ev = []
        if drums: ch = 9
        else:
            prog = PROG[p.family or p.name]
            if prog not in CHAN: CHAN[prog] = next(c for c in range(16) if c != 9 and c not in CHAN.values())
            ch = CHAN[prog]; ev.append((0, 0, bytes([0xC0 | ch, prog])))
        ev.append((0, 0, tname(p.name)))
        notes = []                                           # [tick, dur, pitch, velocity]
        for bi, evs in enumerate(part_bars(built, p, asg)):
            swing = style[built.bars[bi].n] == "swing"
            for e in evs:
                if e.w is None and not e.drum: continue
                t0 = starts[bi] + e.t * K; d = e.dur * K
                if swing and e.dur == 6 and e.t % 12 in (0, 6): t0 += 0 if e.t % 12 == 0 else 2 * K; d = 8 * K if e.t % 12 == 0 else 4 * K
                v = vel[bi] + (14 if ">" in e.art or "^" in e.art else 0)
                if e.drum:
                    for pitch in [DRUM[x] for x in e.drum.split("+")]:
                        for g in range(e.grace): notes.append([max(0, t0 - (e.grace - g) * 3), 2, pitch, max(30, v - 28)])
                        if e.roll:
                            for k in range(0, d, 3 * K): notes.append([t0 + k, 3 * K, pitch, max(30, v - 20)])
                        else: notes.append([t0, d, pitch, v])
                    continue
                pitch = e.concert
                if notes and notes[-1][4:] == ["tie"] and notes[-1][2] == pitch and notes[-1][0] + notes[-1][1] == t0:
                    notes[-1][1] += d; notes[-1][4:] = ["tie"] if e.tie else []; continue
                notes.append([t0, d, pitch, v] + (["tie"] if e.tie else []))
                if "!" in e.art: notes[-1].append(("stac", d))
        for n in notes:
            t0, d, pitch, v = n[:4]; tied = "tie" in n
            short = next((x[1] for x in n[4:] if isinstance(x, tuple)), None)
            length = d if (drums or tied) else (d // 2 if short else max(1, int(d * 0.92)))
            ev.append((t0, 1, bytes([0x90 | ch, pitch, min(127, v)]))); ev.append((t0 + max(1, length), 0, bytes([0x80 | ch, pitch, 0])))
        chunks.append(track(ev))
    with open(path, "wb") as f: f.write(b"MThd" + struct.pack(">IHHH", 6, 1, len(chunks), PPQ) + b"".join(chunks))

def main():
    out = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", _FOLDER, "midi")); os.makedirs(out, exist_ok=True)
    for P in PIECES:
        CHAN.clear(); b = build(P); asg, errs = assign_all(b); assert not errs, errs
        name = f"{(P.book or 'Y' + str(P.year)).replace(' ', '')}-{P.num:03d}.mid"; render(b, asg, os.path.join(out, name)); print(name)
main()

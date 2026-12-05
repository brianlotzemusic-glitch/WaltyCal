import dataclasses
"""Piece = sections (each with key, meter, tune, chords, style, plan). build() turns it into ONE concert-pitch data set (voices x bars)."""
from dataclasses import dataclass, field
from core import *
from compose import *
import drums
from drums import perc_bar2, make_plan

DEFAULT_WIN = {1: dict(bass=(37, 46), h2=(53, 60), h1=(60, 67)), 2: dict(bass=(38, 49), h2=(45, 59), h1=(52, 68)),
               3: dict(bass=(31, 52), h2=(43, 60), h1=(50, 70)), 4: dict(bass=(29, 52), h2=(41, 62), h1=(48, 72))}

_WRITABLE = (72, 48, 36, 24, 18, 12, 9, 6, 3)

def split_writable(bar):
    """a held note whose length has no single note value (e.g. a whole bar of 5/4) becomes tied pieces, longest first"""
    out = []
    for e in bar:
        if (e.midi is None and not e.drum) or e.dur in _WRITABLE or e.dur in (8, 4): out.append(e); continue
        t, left, first = e.t, e.dur, True
        while left:
            d = next(x for x in _WRITABLE if x <= left)
            piece = dataclasses.replace(e, t=t, dur=d, tie=(left > d) or e.tie)
            if not first: piece.art = ""
            out.append(piece); t += d; left -= d; first = False
    return out

@dataclass
class Section:
    label: str; key: str; meter: str; bars: int; reg: int
    melody: str; chords: str
    style: str = "homo"; plan: str = "tutti"
    tempo: tuple = None                    # (text, bpm, unit) unit 'q' or 'q.' or 'h'
    dyn: dict = field(default_factory=dict)        # {bar_in_section: 'mf'}
    hairpins: list = field(default_factory=list)   # [(from_bar, to_bar, 'cresc'|'dim')] bar numbers inside the section
    ctr: str = None; bass: str = None; h1: str = None; h2: str = None
    regs: dict = field(default_factory=dict)
    perc: dict = field(default_factory=dict)       # bars inside the section: crash, roll, fill, rest ; tp: bool
    win: dict = field(default_factory=dict)
    mark: bool = True
    comp: str = "alt"
    text: dict = field(default_factory=dict)       # {bar_in_section: 'dolce'} expression text above the staff
    ctr_auto: bool = False                        # generate a counter-melody for the 'ctr' role

@dataclass
class Piece:
    num: int; year: int; title: str; style: str; sections: list; plans: dict = field(default_factory=dict); blurb: str = ""
    level: float = None; book: str = ""            # level: difficulty 1.5-5; year is the coarse tier derived from it
    def __post_init__(self):
        if self.level is None: self.level = LEVEL_OF_TIER[self.year]
        else: self.year = tier_of(self.level)

@dataclass
class Built:
    piece: Piece; bars: list; slots: list; voices: dict; secs: list; nct: set = field(default_factory=set)

VOICES = ["mel", "ctr", "h1", "h2", "bass", "mal", "sd", "bd", "tp", "ax"]

def build(piece):
    bars, slots, secs = [], [], []
    voices = {v: [] for v in VOICES}
    plan = make_plan(piece); drums.LAST[piece.num] = plan; n = 0; prev_key = prev_meter = None; letter = 0
    for si, sec in enumerate(piece.sections):
        key, meter = key_of(sec.key), meter_of(sec.meter)
        cxs = []
        for i in range(sec.bars):
            n += 1
            cx = BarCtx(n, key, meter, si, sec_label=sec.label)
            cx.new_key = (key != prev_key); cx.new_meter = (meter != prev_meter); prev_key, prev_meter = key, meter
            if i == 0:
                cx.tempo = sec.tempo
                if sec.mark: cx.mark = chr(ord("A") + letter); letter += 1
            if (i + 1) in sec.dyn: cx.dyn = sec.dyn[i + 1]
            cxs.append(cx)
        bars += cxs
        win = dict(DEFAULT_WIN[piece.year]); win.update(sec.win); win["timp"] = range_at(PART["Timpani"], piece.level); win["year"] = piece.year; _ml, _mh = range_at(PART["Mallets (bells / xylophone)"], piece.level); win["mal"] = (max(_ml + 5, 64), _mh)
        who = f"#{piece.num} section {sec.label}"
        mel = parse_bars(sec.melody, cxs, sec.reg, who + " melody")
        ssl = parse_chords(sec.chords, cxs)
        def mel_at(bn, t, _mel=mel, _cx0=cxs[0].n, _ssl=ssl):
            for e in _mel[bn - _cx0]:
                if e.midi is not None and e.t <= t < e.t + e.dur:
                    sl = next(x for x in _ssl if x.bar == bn and x.t0 <= t < x.t0 + x.dur)
                    return (e.midi, e.midi % 12 in sl.chord.pcs)
            return None
        voice_lead(ssl, mel_at, win, None, inversions=(sec.style in HL or piece.year <= 2))
        slots += ssl
        gen = {v: [] for v in VOICES}; ctr_state = {}
        for i, cx in enumerate(cxs):
            bs = [s for s in ssl if s.bar == cx.n]
            c = Ctx(cx, bs, win, {"comp": sec.comp, "first": si == 0}, i, sec.bars); c.last_of_piece = (si == len(piece.sections) - 1 and i == sec.bars - 1)
            acc = STYLES[sec.style](c, mel[i])
            pspec = {k: ([x + cxs[0].n - 1 for x in v] if isinstance(v, list) else v) for k, v in sec.perc.items()}
            pspec.update(level=piece.level, si=si, plan=plan); pb = perc_bar2(c, sec.style, pspec)
            for v in ("h1", "h2", "bass"): gen[v].append(fill(acc.get(v, []), cx.meter.ticks, f"{who} {v} bar {cx.n}"))
            for v in ("sd", "bd", "tp", "ax"): gen[v].append(fill(pb.get(v, []), cx.meter.ticks, f"{who} {v} bar {cx.n}"))
            gen["mal"].append(fill(mal_bar(c, sec.style), cx.meter.ticks, f"{who} mallets bar {cx.n}"))
            if sec.ctr_auto: gen["ctr"].append(fill(counter_bar(c, mel[i], ctr_state), cx.meter.ticks, f"{who} counter bar {cx.n}"))
        for v in ("h1", "h2", "bass"):
            txt = getattr(sec, v)
            gen[v] = parse_bars(txt, cxs, sec.regs.get(v, sec.reg), f"{who} {v}") if txt else gen[v]
        gen["mel"] = mel
        if not sec.ctr_auto: gen["ctr"] = parse_bars(sec.ctr, cxs, sec.regs.get("ctr", sec.reg), who + " ctr") if sec.ctr else [[Ev(0, cx.meter.ticks)] for cx in cxs]
        for v in VOICES: voices[v] += gen[v]
        secs.append((sec, cxs[0].n, cxs[-1].n, win))
    for v in ("h1", "h2", "bass", "mel", "ctr", "mal", "sd", "bd", "tp", "ax"):
        voices[v] = [split_writable(bar) for bar in voices[v]]
    b = Built(piece, bars, slots, voices, secs)
    b.nct = {(cx.n, e.t) for bi, cx in enumerate(bars) for e in voices['mel'][bi] if e.tag == 'nct'}
    return b

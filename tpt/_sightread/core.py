"""Band sight-reading engine, core: pitch spelling, keys, transposition, the 19-part table, ranges, rhythm tokens.
One source of truth: every note is stored ONCE in concert pitch as (midi, s, a): s = scale-step offset from the key's tonic letter,
a = accidental relative to the key signature. Every part (and the score) spells it from that, so score and parts cannot disagree."""
import re
from dataclasses import dataclass, field

TPQ = 12                                   # ticks per quarter note
BASE_PC = [0, 2, 4, 5, 7, 9, 11]           # C D E F G A B
LET = "cdefgab"
MAJ = [0, 2, 4, 5, 7, 9, 11]
MIN = [0, 2, 3, 5, 7, 8, 10]               # natural minor; raised notes are written with a = +1
SHARPS = [3, 0, 4, 1, 5, 2, 6]             # F C G D A E B
FLATS = [6, 2, 5, 1, 4, 0, 3]              # B E A D G C F
_F5 = [0, 2, 4, -1, 1, 3, 5]               # fifths of C D E F G A B major

MODES = {"major": (MAJ, 0, ""), "minor": (MIN, -3, "m"), "dorian": ([0, 2, 3, 5, 7, 9, 10], -2, "dor"), "phrygian": ([0, 1, 3, 5, 7, 8, 10], -4, "phr"),
         "lydian": ([0, 2, 4, 6, 7, 9, 11], 1, "lyd"), "mixolydian": ([0, 2, 4, 5, 7, 9, 10], -1, "mix")}
MODE_OF_SUFFIX = {v[2]: k for k, v in MODES.items()}

@dataclass(frozen=True)
class Key:
    letter: int; alter: int; mode: str     # mode 'major' | 'minor'
    @property
    def fifths(self): return _F5[self.letter] + 7 * self.alter + MODES[self.mode][1]
    @property
    def tonic_pc(self): return (BASE_PC[self.letter] + self.alter) % 12
    @property
    def scale(self): return MODES[self.mode][0]
    @property
    def sig(self):
        f, d = self.fifths, {}
        for i in range(abs(f)):
            d[(SHARPS if f > 0 else FLATS)[i]] = 1 if f > 0 else -1
        return d
    @property
    def n_acc(self): return abs(self.fifths)
    @property
    def lily(self):
        n = LET[self.letter] + ("is" * self.alter if self.alter > 0 else "es" * -self.alter)
        return f"\\key {n} \\{self.mode}"
    @property
    def name(self):
        return "CDEFGAB"[self.letter] + ("#" * self.alter if self.alter > 0 else "b" * -self.alter) + MODES[self.mode][2]
    @property
    def title(self):
        return "CDEFGAB"[self.letter] + ("#" * self.alter if self.alter > 0 else "b" * -self.alter) + " " + {"major": "major", "minor": "minor"}.get(self.mode, self.mode.capitalize())

def key_of(name):
    """'Bb' -> B-flat major; 'Gm' -> G minor; 'F#m'."""
    m = re.fullmatch(r"([A-G])(#|b)?(m|dor|phr|lyd|mix)?", name)
    if not m: raise ValueError(f"bad key {name!r}")
    return Key("CDEFGAB".index(m[1]), {"#": 1, "b": -1, None: 0}[m[2]], MODE_OF_SUFFIX[m[3] or ""])

def transpose_key(key, steps, semis):
    """Key of a transposed part: tonic moved by (diatonic steps, semitones); respelled enharmonically if it would need > 7 accidentals."""
    pc = (key.tonic_pc + semis) % 12
    letter = (key.letter + steps) % 7
    k = Key(letter, (pc - BASE_PC[letter] + 6) % 12 - 6, key.mode)
    if abs(k.alter) <= 1 and k.n_acc <= 7: return k
    best = None
    for L in range(7):
        for al in (-1, 0, 1):
            if (BASE_PC[L] + al) % 12 == pc:
                kk = Key(L, al, key.mode)
                if kk.n_acc <= 7 and (best is None or kk.n_acc < best.n_acc): best = kk
    return best

def spelled(key, s, a):
    """(letter, alter) of the note with step offset s and accidental a in this key."""
    L = (key.letter + s) % 7
    return L, key.sig.get(L, 0) + a

def lily_pitch(letter, alter, written_midi):
    octave = (written_midi - alter - BASE_PC[letter]) // 12 - 1
    name = LET[letter] + ("is" * alter if alter > 0 else "es" * -alter)
    n = octave - 3
    return name + ("'" * n if n > 0 else "," * -n)

def midi_of(name):                           # "Bb3" -> 58
    m = re.fullmatch(r"([A-G])(#|b)?(-?\d)", name)
    return 12 * (int(m[3]) + 1) + BASE_PC["CDEFGAB".index(m[1])] + {"#": 1, "b": -1, None: 0}[m[2]]

def midi_name(m): return "C C# D Eb E F F# G Ab A Bb B".split()[m % 12] + str(m // 12 - 1)

# ------------------------------------------------------------------ meters
@dataclass(frozen=True)
class Meter:
    num: int; den: int; groups: tuple
    @property
    def ticks(self): return self.num * 48 // self.den
    @property
    def lily(self):
        g = ",".join(map(str, self.groups)) + " " if self.groups else ""
        return f"\\time {g}{self.num}/{self.den}"
    @property
    def beats(self):                         # beat lengths in ticks (what a conductor would beat)
        u = 48 // self.den
        if self.groups: return [g * u for g in self.groups]
        if self.den == 8 and self.num % 3 == 0: return [18] * (self.num // 3)
        if self.den == 2: return [24] * self.num
        return [u] * self.num
    @property
    def text(self): return f"{self.num}/{self.den}"

def meter_of(s):
    """'4/4', '2/2', '6/8', '7/8:2+2+3', '5/4:3+2'"""
    m = re.fullmatch(r"(\d+)/(\d+)(?::([\d+]+))?", s)
    g = tuple(int(x) for x in m[3].split("+")) if m[3] else ()
    return Meter(int(m[1]), int(m[2]), g)

# ------------------------------------------------------------------ events
@dataclass
class Ev:
    t: int; dur: int; midi: int = None       # midi None = rest
    s: int = 0; a: int = 0
    tie: bool = False; art: str = ""; slur: str = ""; breath: bool = False
    drum: str = ""; roll: bool = False; tag: str = ""; grace: int = 0; lbl: str = ""; stk: str = ""    # grace: 1 flam, 2 drag; lbl: rudiment name printed above; drum: 'sn','bd','cym' ; tag: 'strong' etc. for checks

@dataclass
class BarCtx:
    n: int; key: Key; meter: Meter; sec: int
    tempo: tuple = None; mark: str = ""; dyn: str = ""; sec_label: str = ""
    new_key: bool = False; new_meter: bool = False

# ------------------------------------------------------------------ the 19 parts
PL = {"Flute": None}
@dataclass(frozen=True)
class Part:
    name: str; short: str; clef: str; steps: int; semis: int; kind: str; center: int; ranges: dict   # ranges: year -> (lo, hi) WRITTEN midi
    keysig: bool = True; family: str = ""; num: int = 0

def _r(**kw): return {int(k[1]): (midi_of(v[0]), midi_of(v[1])) for k, v in kw.items()}
PARTS = [
 # numbered parts: every number is its own line; part 1 sits highest (centre), 2 and 3 a little lower, 3rd clarinet and 3rd trombone in the lower part of the range
 Part("Flute 1", "Fl. 1", "treble", 0, 0, "w", 79, _r(y1=("C4", "A5"), y2=("C4", "C6"), y3=("C4", "D6"), y4=("C4", "F6")), family="Flute", num=1),
 Part("Flute 2", "Fl. 2", "treble", 0, 0, "w", 74, _r(y1=("C4", "A5"), y2=("C4", "C6"), y3=("C4", "D6"), y4=("C4", "F6")), family="Flute", num=2),
 Part("Oboe 1", "Ob. 1", "treble", 0, 0, "w", 72, _r(y1=("C4", "E5"), y2=("Bb3", "G5"), y3=("Bb3", "A5"), y4=("Bb3", "C6")), family="Oboe", num=1),
 Part("Oboe 2", "Ob. 2", "treble", 0, 0, "w", 67, _r(y1=("C4", "E5"), y2=("Bb3", "G5"), y3=("Bb3", "A5"), y4=("Bb3", "C6")), family="Oboe", num=2),
 Part("Bassoon 1", "Bsn. 1", "bass", 0, 0, "w", 52, _r(y1=("C2", "C4"), y2=("Bb1", "D4"), y3=("Bb1", "F4"), y4=("Bb1", "A4")), family="Bassoon", num=1),
 Part("Bassoon 2", "Bsn. 2", "bass", 0, 0, "w", 46, _r(y1=("C2", "C4"), y2=("Bb1", "D4"), y3=("Bb1", "F4"), y4=("Bb1", "A4")), family="Bassoon", num=2),
 Part("Clarinet in Bb 1", "Cl. 1", "treble", 1, 2, "w", 74, _r(y1=("E3", "G5"), y2=("E3", "C6"), y3=("E3", "E6"), y4=("E3", "G6")), family="Clarinet", num=1),
 Part("Clarinet in Bb 2", "Cl. 2", "treble", 1, 2, "w", 68, _r(y1=("E3", "G5"), y2=("E3", "C6"), y3=("E3", "E6"), y4=("E3", "G6")), family="Clarinet", num=2),
 Part("Clarinet in Bb 3", "Cl. 3", "treble", 1, 2, "w", 60, _r(y1=("E3", "G5"), y2=("E3", "C6"), y3=("E3", "E6"), y4=("E3", "G6")), family="Clarinet", num=3),
 Part("Bass Clarinet", "B. Cl.", "treble", 8, 14, "w", 55, _r(y1=("E3", "C5"), y2=("E3", "E5"), y3=("E3", "G5"), y4=("E3", "C6")), family="Bass Clarinet", num=0),
 Part("Alto Saxophone 1", "A. Sx. 1", "treble", 5, 9, "w", 68, _r(y1=("C4", "G5"), y2=("Bb3", "A5"), y3=("Bb3", "C6"), y4=("Bb3", "E6")), family="Alto Saxophone", num=1),
 Part("Alto Saxophone 2", "A. Sx. 2", "treble", 5, 9, "w", 62, _r(y1=("C4", "G5"), y2=("Bb3", "A5"), y3=("Bb3", "C6"), y4=("Bb3", "E6")), family="Alto Saxophone", num=2),
 Part("Tenor Saxophone", "T. Sx.", "treble", 8, 14, "w", 58, _r(y1=("C4", "F5"), y2=("Bb3", "A5"), y3=("Bb3", "C6"), y4=("Bb3", "E6")), family="Tenor Saxophone", num=0),
 Part("Baritone Saxophone", "B. Sx.", "treble", 12, 21, "w", 45, _r(y1=("Bb3", "F5"), y2=("Bb3", "A5"), y3=("Bb3", "C6"), y4=("Bb3", "D6")), family="Baritone Saxophone", num=0),
 Part("Trumpet in Bb 1", "Tpt. 1", "treble", 1, 2, "b", 74, _r(y1=("C4", "F5"), y2=("C4", "G5"), y3=("A3", "Bb5"), y4=("F#3", "C6")), family="Trumpet", num=1),
 Part("Trumpet in Bb 2", "Tpt. 2", "treble", 1, 2, "b", 69, _r(y1=("C4", "F5"), y2=("C4", "G5"), y3=("A3", "Bb5"), y4=("F#3", "C6")), family="Trumpet", num=2),
 Part("Trumpet in Bb 3", "Tpt. 3", "treble", 1, 2, "b", 64, _r(y1=("C4", "F5"), y2=("C4", "G5"), y3=("A3", "Bb5"), y4=("F#3", "C6")), family="Trumpet", num=3),
 Part("Horn in F 1", "Hn. 1", "treble", 4, 7, "b", 64, _r(y1=("C4", "D5"), y2=("A3", "E5"), y3=("F#3", "F5"), y4=("C3", "G5")), family="Horn", num=1),
 Part("Horn in F 2", "Hn. 2", "treble", 4, 7, "b", 58, _r(y1=("C4", "D5"), y2=("A3", "E5"), y3=("F#3", "F5"), y4=("C3", "G5")), family="Horn", num=2),
 Part("Trombone 1", "Tbn. 1", "bass", 0, 0, "b", 56, _r(y1=("F2", "Bb3"), y2=("E2", "C4"), y3=("E2", "Eb4"), y4=("E2", "F4")), family="Trombone", num=1),
 Part("Trombone 2", "Tbn. 2", "bass", 0, 0, "b", 52, _r(y1=("F2", "Bb3"), y2=("E2", "C4"), y3=("E2", "Eb4"), y4=("E2", "F4")), family="Trombone", num=2),
 Part("Trombone 3", "Tbn. 3", "bass", 0, 0, "b", 47, _r(y1=("F2", "Bb3"), y2=("E2", "C4"), y3=("E2", "Eb4"), y4=("E2", "F4")), family="Trombone", num=3),
 Part("Euphonium (bass clef)", "Euph.", "bass", 0, 0, "b", 52, _r(y1=("F2", "Bb3"), y2=("Bb1", "C4"), y3=("Bb1", "Eb4"), y4=("E1", "F4")), family="Euphonium", num=0),
 Part("Euphonium (treble clef, Bb)", "Euph. TC", "treble", 8, 14, "b", 52, _r(y1=("F3", "Bb4"), y2=("Bb2", "C5"), y3=("Bb2", "Eb5"), y4=("E2", "F5")), family="Euphonium", num=0),
 Part("Tuba", "Tuba", "bass", 0, 0, "b", 40, _r(y1=("Bb1", "F3"), y2=("F1", "G3"), y3=("Eb1", "Bb3"), y4=("D1", "C4")), family="Tuba", num=0),
 Part("String Bass", "Bass", "bass", 7, 12, "w", 40, _r(y1=("E2", "C4"), y2=("E2", "D4"), y3=("E2", "F4"), y4=("E2", "A4")), family="String Bass", num=0),
 Part("Snare Drum", "S.D.", "perc", 0, 0, "p", 0, {}, keysig=False),
 Part("Bass Drum", "B.D.", "perc", 0, 0, "p", 0, {}, keysig=False),
 Part("Auxiliary Percussion", "Aux.", "perc", 0, 0, "p", 0, {}, keysig=False),
 Part("Timpani", "Timp.", "bass", 0, 0, "p", 46, _r(y1=("F2", "F3"), y2=("D2", "A3"), y3=("D2", "A3"), y4=("D2", "A3")), keysig=False),
 Part("Mallets (bells / xylophone)", "Mal.", "treble", 0, 0, "p", 79, _r(y1=("C4", "A5"), y2=("C4", "C6"), y3=("C4", "C6"), y4=("C4", "C6"))),
]
_bc = next(p for p in PARTS if p.name == "Euphonium (bass clef)")
PARTS = [Part(p.name, p.short, p.clef, p.steps, p.semis, p.kind, p.center, {y: (lo + 14, hi + 14) for y, (lo, hi) in _bc.ranges.items()}, p.keysig, p.family, p.num)
         if p.name == "Euphonium (treble clef, Bb)" else p for p in PARTS]
PART = {p.name: p for p in PARTS}
# ---- Difficulty LEVELS (band grade scale) replace the old Year 1-4 ladder. Written ranges are defined at three anchor levels, 1.5, 3 and 5; any level in
# between is interpolated, so a Foundation example at Level 2.2 or an Upper example at Level 4 gets its own range automatically.
#   level 1.5 = first-year range (the old Year 1 table), level 3 = a solid middle-school / easy high-school range (old Year 3),
#   level 5 = a strong high-school band (old Year 4 extended: +2 semitones on top, +1-2 semitones lower for the low instruments).
_LOW = {"Bassoon", "Bass Clarinet", "Baritone Saxophone", "Trombone", "Euphonium", "Tuba", "String Bass"}
for _p in PARTS:
    if _p.ranges:
        _lo, _hi = _p.ranges[4]
        _p.ranges[5] = (_lo - (1 if _p.family in _LOW else 0), _hi + (3 if _p.name.startswith("Mallets") else 0 if _p.name == "Timpani" else 2))
LEVEL_ANCHORS = ((1.5, 1), (3.0, 3), (5.0, 5))          # level -> key in Part.ranges
def range_at(part, level):
    """written (lo, hi) of a pitched part at a difficulty level (1.5 to 5), interpolated between the three anchors"""
    a = LEVEL_ANCHORS; level = min(max(level, a[0][0]), a[-1][0])
    for (l0, k0), (l1, k1) in zip(a, a[1:]):
        if level <= l1:
            f = (level - l0) / (l1 - l0); (lo0, hi0), (lo1, hi1) = part.ranges[k0], part.ranges[k1]
            return (round(lo0 + (lo1 - lo0) * f), round(hi0 + (hi1 - hi0) * f))
def tier_of(level):
    """coarse 1-4 tier used for texture, percussion and register choices"""
    return 1 if level < 2.25 else 2 if level < 3.25 else 3 if level < 4.25 else 4
LEVEL_OF_TIER = {1: 1.5, 2: 2.25, 3: 3.5, 4: 5.0}
def level_of(book, n):
    """difficulty of example n (1-100): Foundation runs 1.5 to 3, each Upper book 3 to 5"""
    return round(1.5 + 1.5 * (n - 1) / 99, 2) if book == "Foundation" else round(3.0 + 2.0 * (n - 1) / 99, 2)
PITCHED = [p for p in PARTS if p.kind != "p" or p.name in ("Timpani", "Mallets (bells / xylophone)")]
# conductor-score order and groups
SCORE_ORDER = [["Flute 1", "Flute 2", "Oboe 1", "Oboe 2", "Bassoon 1", "Bassoon 2", "Clarinet in Bb 1", "Clarinet in Bb 2", "Clarinet in Bb 3", "Bass Clarinet",
                "Alto Saxophone 1", "Alto Saxophone 2", "Tenor Saxophone", "Baritone Saxophone"],
               ["Trumpet in Bb 1", "Trumpet in Bb 2", "Trumpet in Bb 3", "Horn in F 1", "Horn in F 2", "Trombone 1", "Trombone 2", "Trombone 3",
                "Euphonium (bass clef)", "Euphonium (treble clef, Bb)", "Tuba", "String Bass"],
               ["Timpani", "Mallets (bells / xylophone)", "Snare Drum", "Bass Drum", "Auxiliary Percussion"]]

# ------------------------------------------------------------------ rhythm / pitch tokens
_D = {"w": 48, "h": 24, "q": 12, "e": 6, "s": 3, "t": 4, "T": 8}
def dur_of(tok):
    m = re.fullmatch(r"([whqestT])(\.?)", tok)
    if not m: raise ValueError(f"bad duration {tok!r}")
    d = _D[m[1]]
    return d * 3 // 2 if m[2] else d

def pitch_of(key, spec, reg):
    """degree spec: '5' '#4' 'b7' with ' (octave up) or , (down). reg = midi of the tonic '1' of the reference octave. -> (midi, s, a)"""
    m = re.fullmatch(r"([#b]*)([1-7])([',]*)", spec)
    if not m: raise ValueError(f"bad pitch {spec!r}")
    a = m[1].count("#") - m[1].count("b"); s = int(m[2]) - 1
    o = m[3].count("'") - m[3].count(",")
    return reg + key.scale[s] + a + 12 * o, s, a

def parse_bars(text, ctxs, reg, who=""):
    """melody text 'deg:dur flags ... | ...' -> list of bars (lists of Ev). Flags: > accent, ! staccato, - tenuto, ^ marcato, ~ tie, ( ) slur, B breath after."""
    out = []
    bars = [b.strip() for b in text.split("|")]
    if len(bars) != len(ctxs): raise ValueError(f"{who}: {len(bars)} bars written, {len(ctxs)} expected")
    for bi, (btxt, cx) in enumerate(zip(bars, ctxs)):
        evs, t = [], 0
        for tok in btxt.split():
            m = re.fullmatch(r"([#b]*[1-7][',]*|r):([whqestT]\.?)([>!\-^~()B*]*)", tok)
            if not m: raise ValueError(f"{who} bar {cx.n}: bad token {tok!r}")
            d = dur_of(m[2]); fl = m[3]
            e = Ev(t, d)
            if m[1] != "r": e.midi, e.s, e.a = pitch_of(cx.key, m[1], reg)
            e.art = "".join(c for c in fl if c in ">!-^"); e.tie = "~" in fl
            e.slur = "(" if "(" in fl else (")" if ")" in fl else ""); e.breath = "B" in fl; e.tag = "nct" if "*" in fl else ""
            evs.append(e); t += d
        if t != cx.meter.ticks: raise ValueError(f"{who} bar {cx.n}: rhythm adds to {t} ticks, the {cx.meter.text} bar needs {cx.meter.ticks}")
        out.append(evs)
    return out

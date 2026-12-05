"""Writes the draft range table (from core.PARTS, so the document can never disagree with the checks) into the pilot folder."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "109-band-sight-reading-pilot", "RANGES.md")
rows = ["| Part | Sounds | Year 1 | Year 2 | Year 3 | Year 4 |", "|---|---|---|---|---|---|"]
def sounds(p):
    if p.kind == "p": return "concert pitch" if p.name == "Timpani" else "concert pitch (reads as written)"
    if p.semis == 0: return "as written (concert)"
    names = {2: "a major 2nd lower", 7: "a perfect 5th lower", 9: "a major 6th lower", 12: "an octave lower", 14: "a major 9th lower", 21: "an octave + major 6th lower"}
    return names[p.semis]
for p in PARTS:
    if not p.ranges: rows.append(f"| {p.name} | unpitched | rhythm only | rhythm only | rhythm only | rhythm only |"); continue
    rows.append(f"| {p.name} | {sounds(p)} | " + " | ".join(f"{midi_name(p.ranges[y][0])} – {midi_name(p.ranges[y][1])}" for y in (1, 2, 3, 4)) + " |")
doc = """# Draft written-range table (for the owner to correct)

Ranges are **written** pitches (what the player sees), middle C = C4. They are DRAFTS: first estimates from standard band-method ranges,
chosen so a first-year player can read every page. `tpt/_sightread/core.py` (PARTS) holds the same numbers and the automatic check
"ranges per instrument and year" fails the build if any engraved note falls outside them. Change a number there and everything re-checks.

""" + "\n".join(rows) + """

Notes on the draft:
- Year 1 is deliberately narrow: no part leaves its first-year band (e.g. trumpet C4–F5, horn C4–D5, bass line one octave so Baritone Sax and
  String Bass can read it too). Years 2–4 widen by roughly a 2nd–3rd each, top end first.
- Euphonium treble clef (Bb) is the bass-clef part read a major 9th higher; same player, both clefs are in the pack.
- String Bass sounds an octave lower than written; the table is written pitch.
- Mallets are given the upper-harmony voice when the tune lies outside their range (Year 4 finale does this).
- Snare and bass drum are unpitched. Timpani play the key's tonic or dominant, whichever is a tone of the current chord (root preferred), inside the range shown.

## Year 1 ladder (draft)

| Step | Pieces | Rhythm | Meter | Key |
|---|---|---|---|---|
| 1 | 1–15 | whole, half, quarter, quarter rest; ties none | 4/4 | Concert F, Bb, Eb (≤ 3 flats) |
| 2 | 16–35 | dotted half; half rest | 3/4 added | + C, Ab |
| 3 | 36–55 | eighth pairs on beats; dotted quarter + eighth not yet | 2/4 (march) added | + G (1 sharp) |
| 4 | 56–75 | eighth/quarter syncopation introduced slowly; swing eighths | 4/4 swing | + minor: Cm, Gm, Dm |
| 5 | 76–90 | dotted quarter–eighth; pickup bars | 4/4, 3/4, 2/4 | all of the above |
| 6 | 91–100 | review plus first 6/8, cut time 2/2; key and tempo changes inside a piece | + 6/8, 2/2 | + Fm; changes between sections |

## Year 4 ladder (draft)

| Step | Pieces | Rhythm | Meter | Key |
|---|---|---|---|---|
| 1 | 1–20 | sixteenths in groups, dotted rhythms, syncopation | 4/4, 3/4, 2/2, 6/8 | up to 4 sharps/flats concert |
| 2 | 21–45 | ties over the barline, triplets, rests of any length | + 5/4 (3+2 and 2+3) | up to 5 flats / 5 sharps concert |
| 3 | 46–75 | mixed groupings, hemiola, accented off-beats | + 7/8 (2+2+3, 3+2+2), 5/8 | all 12 major, relative minors |
| 4 | 76–100 | meter changes inside a piece, tempo changes, soloistic lines | all of the above | key changes inside a piece, including keys that force enharmonic respelling in transposed parts (concert B major → alto/bari read Ab) |

Every concert key whose transposed signature would need more than 7 accidentals is respelled automatically for that part (`transpose_key` in core.py);
the check "transposition and key signatures" re-reads every engraved pitch to verify it.
"""
open(out, "w").write(doc); print("ok")

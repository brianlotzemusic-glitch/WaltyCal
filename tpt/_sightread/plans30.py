"""Role plans for the 30 numbered parts: which line (mel, ctr, h1, h2, bass, mal) each part plays in a section. Every number of a family gets its own line."""
FAM = {  # family -> part names in number order
 "Flute": ["Flute 1", "Flute 2"], "Oboe": ["Oboe 1", "Oboe 2"], "Bassoon": ["Bassoon 1", "Bassoon 2"],
 "Clarinet": ["Clarinet in Bb 1", "Clarinet in Bb 2", "Clarinet in Bb 3"], "Alto": ["Alto Saxophone 1", "Alto Saxophone 2"],
 "Trumpet": ["Trumpet in Bb 1", "Trumpet in Bb 2", "Trumpet in Bb 3"], "Horn": ["Horn in F 1", "Horn in F 2"],
 "Trombone": ["Trombone 1", "Trombone 2", "Trombone 3"]}
SINGLE = {"Bass Clarinet": "Bass Clarinet", "Tenor": "Tenor Saxophone", "Bari": "Baritone Saxophone", "Euph": "Euphonium (bass clef)", "EuphTC": "Euphonium (treble clef, Bb)",
          "Tuba": "Tuba", "Bass": "String Bass", "Mallets": "Mallets (bells / xylophone)"}

def build(roles, singles):
    """roles: family -> list of roles by number; singles: single-part key -> role"""
    d = {}
    for fam, rs in roles.items():
        for name, r in zip(FAM[fam], rs):
            if r: d[name] = r
    for k, r in singles.items():
        if r: d[SINGLE[k]] = r
    return d

# full band: 1st parts carry the tune in the upper winds and trumpets, 2nds and 3rds are real harmony lines
FULL = build({"Flute": ["mel", "h1"], "Oboe": ["mel", "h1"], "Bassoon": ["h2", "bass"], "Clarinet": ["mel", "h1", "h2"], "Alto": ["h1", "h2"],
              "Trumpet": ["mel", "h1", "h2"], "Horn": ["h1", "h2"], "Trombone": ["h1", "h2", "bass"]},
             dict(Tenor="h2", Bari="bass", **{"Bass Clarinet": "h2"}, Euph="h2", EuphTC="h2", Tuba="bass", Bass="bass", Mallets="mal"))
# soft sections: woodwinds and horns, no trumpets, trombones or tuba
SOFT = build({"Flute": ["mel", "h1"], "Oboe": ["mel", "h1"], "Bassoon": ["h2", "bass"], "Clarinet": ["mel", "h1", "h2"], "Alto": ["h1", "h2"], "Horn": ["h1", "h2"]},
             dict(Tenor="h2", Bari="bass", Euph="h2", EuphTC="h2", Bass="bass", Mallets="mal", **{"Bass Clarinet": "h2"}))
# march trio: woodwinds on the tune, trombones and euphonium on a counter-melody, the lower trombones as harmony
TRIO = build({"Flute": ["mel", "h1"], "Oboe": ["mel", "h1"], "Bassoon": ["h2", "bass"], "Clarinet": ["mel", "h1", "h2"], "Alto": ["h1", "h2"], "Horn": ["h1", "h2"],
              "Trombone": ["ctr", "h2", "bass"]},
             dict(Tenor="h2", Bari="bass", Euph="ctr", EuphTC="ctr", Tuba="bass", Bass="bass", Mallets="mel", **{"Bass Clarinet": "h2"}))

# Level 1.5 to about 2.25: the first-year oboe range (C4 to E5) is too narrow for the tune, so the oboes play the inner lines
def _oboe_inner(plan):
    d = dict(plan); d["Oboe 1"] = "h1"; d["Oboe 2"] = "h2"; return d
FULL_L1, SOFT_L1 = _oboe_inner(FULL), _oboe_inner(SOFT)

ROTATABLE = ("Flute", "Oboe", "Clarinet", "Trumpet", "Alto", "Horn")
def rotated(plan, k=1):
    """roles rotate inside each upper family (the 2nd and 3rd players get the tune): number n takes the role of number n+k"""
    d = dict(plan)
    for fam in ROTATABLE:
        names = [n for n in FAM[fam] if n in plan]
        if len(names) > 1:
            rs = [plan[n] for n in names]; rs = rs[k % len(rs):] + rs[:k % len(rs)]
            for n, r in zip(names, rs): d[n] = r
    return d

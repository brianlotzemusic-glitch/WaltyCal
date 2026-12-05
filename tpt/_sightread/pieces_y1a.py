"""Pilot pieces, Year 1 part A: #1 First Light (chorale)."""
from build import *

# role plans: part -> voice. '-' = tacet. Rotated between pieces so every player gets the tune and the support parts.
from plans30 import FULL as Y1_CHORALE_FULL, SOFT as Y1_CHORALE_SOFT

FIRST_LIGHT = Piece(1, 1, "First Light", "Chorale", [
    Section("A", "Bb", "4/4", 8, 58,
        melody="5:q 5:q 1':h | 6:q 6:q 1':h | 2':h 7:h | 2':q 1':q 7:h | 5:q 5:q 1':h | 1':q 1':q 3':h | 4':q 3':q 2':q 7:q | 1':w",
        chords="I | IV | ii V | V | I | vi | ii V | I", style="homo", plan="soft", tempo=("Andante", 72, "q"), dyn={1: "mp"},
        perc=dict(tp=True)),
    Section("A", "Bb", "4/4", 8, 58,
        melody="5:q 5:q 1':q 3':q | 6:q 6:q 1':q 4':q | 2':h 7:q 2':q | 2':q 1':q 7:h | 5:q 5:q 1':q 3':q | 1':q 1':q 3':q 4':q | 4':q 3':q 2':q 7:q | 3':w",
        chords="I | IV | ii V | V | I | vi | ii V | I", style="homo", plan="full", dyn={1: "mf"}, mark=True,
        perc=dict(tp=True, sdp=True, bdp=True)),
    Section("B", "Gm", "4/4", 8, 55,
        melody="5:q 1':q 3':h | 3':q 2':q 1':q 3':q | 4':h 1':h | 2':q #7:q 5:h | 5:q 1':q 3':h | 3':h 5':h | 4':q 6':q 4':h | 2':w",
        chords="i | VI | iv | V | i | III | iv6 | VII", style="homo", plan="soft", dyn={1: "p"}, hairpins=[(5, 8, "cresc")],
        text={1: "dolce"}, perc=dict(tp=True)),
    Section("A", "Bb", "4/4", 8, 58,
        melody="5:q 5:q 1':q 3':q | 6:q 6:q 1':q 4':q | 2':h 7:q 2':q | 2':q 1':q 7:h | 3':h 1':q 3':q | 4':h 1':h | 4':q 3':q 2':q 7:q | 1':w",
        chords="I | IV | ii V | V | I | IV | ii V | I", style="homo", plan="full", dyn={1: "f", 8: "mf"}, hairpins=[(1, 1, "cresc")] if False else [],
        text={7: "rit."}, perc=dict(tp=True, sdp=True, bdp=True, crash=[1, 8], roll=[8])),
], plans={"full": Y1_CHORALE_FULL, "soft": Y1_CHORALE_SOFT}, blurb="Breathe together and keep every long note full and connected, with a steady half-note pulse. Listen across the band so the chords balance.")
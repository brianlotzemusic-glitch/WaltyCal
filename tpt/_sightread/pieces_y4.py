"""Pilot piece, Year 4 #100: Crossroads (7/8 -> 5/4 -> concert B major, which forces enharmonic respelling for the alto and baritone saxes)."""
from build import *
from pieces_y1b import FULL, SOFT, MAL
FULL_C = dict(FULL); FULL_C[MAL] = 'h1'      # the mallets cannot span the finale's tune, so they double the upper harmony

A7 = "1:q 3:q 5:q. | 5:q 4:q 3:q. | 4:q 6:q 1':q. | 5:q 3:q 1:q. | 6:q 1':q 3':q. | 2':q 4':q 5':q. | #7:q 5:q 2':q. | 1':h. r:e"
B5 = "5:h 3:q 1:h | 2:h 4:q 5:h | 3:h 1':q 6:h | 4:h 6:q 4:h | 5:h 3:q 5:h | 1':h 6:q 4:h | 2:q 4:q #7:q 5:h | 1:w r:q"
C4 = "1:q 1:e 2:e 3:q 5:q | 6:q 5:q 4:h | 5:q 7:e 5:e 2:h | 1':w | 3:q 5:q 1':q 3':q | 4':q 3':q 2':q 1':q | 7:q 5:q 4:q 2:q | 1':h 1:h"
CROSSROADS = Piece(100, 4, "Crossroads", "Odd meters and a key change", [
    Section("A", "Cm", "7/8:2+2+3", 8, 60, A7, "i | i | iv | i | VI | V7 | V7 | i", style="drive", plan="full",
            tempo=("Driving", 96, "q"), dyn={1: "mf"}, text={1: "2 + 2 + 3"}),
    Section("B", "Gm", "5/4:3+2", 8, 67, B5, "i | V7 | VI | iv | i | iv | V7 | i", style="homo", plan="soft",
            tempo=("Lyrical", 72, "q"), dyn={1: "p"}, hairpins=[(5, 8, "cresc")], text={1: "legato"}, perc=dict(roll=[8])),
    Section("A", "Cm", "7/8:2+2+3", 8, 60, A7, "i | i | iv | i | VI | V7 | V7 | i", style="drive", plan="full",
            tempo=("Tempo I", 96, "q"), dyn={1: "f"}, perc=dict(fill=[8])),
    Section("C", "B", "4/4", 8, 59, C4, "I | IV | V7 | I | I | IV | V7 | I", style="march", plan="full_c",
            tempo=("Maestoso", 76, "q"), dyn={1: "f", 8: "ff"}, hairpins=[(5, 8, "cresc")], perc=dict(crash=[1, 8])),
], plans={"full": FULL, "soft": SOFT, "full_c": FULL_C}, blurb="Count 7/8 as 2+2+3 and 5/4 as 3+2, keeping the eighth note constant. Read the new key signature at the finale before you play it.")
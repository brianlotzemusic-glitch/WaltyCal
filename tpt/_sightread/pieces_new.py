"""Style studies: Year 2 #60 (Latin groove) and Year 3 #80 (pop-rock anthem). Original tunes in the manner of the styles, not quotations."""
from build import *
from pieces_y1b import FULL, SOFT

LAT_A = "1:q. 3:e 5:q 3:q | 5:q. 6:e 5:q 3:q | 4:q. 6:e 1':q 6:q | 5:q. #7:e 5:h | 1:q. 3:e 5:q 1':q | 6:q. 5:e 3:q 1:q | 4:q. 2:e 4:q 5:q | 5:h #7:q 5:q"
LAT_B = "3:q. 5:e 3:q 1:q | 4:q. 6:e 4:q 2:q | 5:q. 7:e 5:q 2:q | 1:h 3:h | 6:q. 5:e 3:q 1:q | 4:q. 3:e 2:q 4:q | 5:q. 7:e 2':q 5:q | 1':h 5:q 3:q"
LAT_C = "1:q. 3:e 5:q 1':q | 6:q. 5:e 3:q 1:q | 4:q. 6:e 1':q 4:q | 5:q. 7:e 5:h | 1:q. 3:e 5:q 1':q | 2':q. 1':e 6:q 4:q | 5:q. 7:e 5:q 2:q | 1':w"
LATIN = Piece(60, 2, "Latin groove", "Latin", [
    Section("A", "Dm", "4/4", 8, 62, LAT_A, "i | i | iv | V7 | i | VI | iv | V7", style="latin", plan="full", tempo=("Latin groove", 112, "q"), dyn={1: "mf"}, text={1: "light and bouncy"}),
    Section("B", "F", "4/4", 8, 65, LAT_B, "I | IV | V7 | I | vi | ii | V7 | I", style="latin", plan="soft", dyn={1: "mp"}, hairpins=[(5, 8, "cresc")], text={1: "sing"}),
    Section("A", "Dm", "4/4", 8, 62, LAT_A, "i | i | iv | V7 | i | VI | iv | V7", style="latin", plan="full", dyn={1: "f"}),
    Section("C", "D", "4/4", 8, 62, LAT_C, "I | vi | IV | V7 | I | ii | V7 | I", style="latin", plan="full", dyn={1: "f", 8: "ff"}, text={1: "brighter"}, perc=dict(crash=[1, 8])),
], plans={"full": FULL, "soft": SOFT},
 blurb="Lock your eighth notes to the rhythm section and keep the anticipations (the \"and\" of 2 and 4) light and short. The last section turns to major, so let it shine.")

RK_A = "5:q. 3:e 1:q 3:q | 6:q. 5:e 3:q 1:q | 3:q. 5:e 7:q 5:q | 7:q. 5:e 2:q 4:q | 1':q. 7:e 5:q 3:q | 6:q. 5:e 3:q 5:q | 4:q. 6:e 1':q 6:q | 5:h #7:q 5:q"
RK_B = "1:q. 3:e 5:h | 5:q. 7:e 5:q 2:q | 6:q. 5:e 3:q 1:q | 4:q. 6:e 1':q 6:q | 1:q. 3:e 5:q 1':q | 2':q. 1':e 7:q 5:q | 4:q. 3:e 4:q 6:q | 5:w"
RK_A2 = "5:q. 3:e 1:q 3:q | 6:q. 5:e 3:q 1:q | 3:q. 5:e 7:q 5:q | 7:q. 5:e 2:q 4:q | 1':q. 7:e 5:q 3:q | 6:q. 5:e 3:q 5:q | 4:q. 6:e 1':q 6:q | 1:w"
RK_B2 = RK_B.replace("2':q. 1':e 7:q 5:q", "5:q. 1':e 7:q 5:q")
ROCK = Piece(80, 3, "Pop-rock anthem", "Rock", [
    Section("A", "Em", "4/4", 8, 64, RK_A, "i | VI | III | VII | i | VI | iv | V", style="rock", win=dict(bass=(36, 50)), plan="full", tempo=("Driving rock", 126, "q"), dyn={1: "mf"}, text={1: "straight eighths"}),
    Section("B", "G", "4/4", 8, 67, RK_B, "I | V | vi | IV | I | V | IV | V", style="rock", win=dict(bass=(36, 50)), plan="full", dyn={1: "f"}, hairpins=[(5, 8, "cresc")], text={1: "chorus: open up"}),
    Section("A", "Em", "4/4", 8, 64, RK_A2, "i | VI | III | VII | i | VI | iv | i", style="rock", win=dict(bass=(36, 50)), plan="soft", dyn={1: "mp"}, hairpins=[(5, 8, "cresc")]),
    Section("B", "A", "4/4", 8, 69, RK_B2, "I | V | vi | IV | I | V | IV | V", style="rock", plan="full", dyn={1: "ff"}, text={1: "key change: lift"}, perc=dict(crash=[1, 8]), win=dict(bass=(36, 50))),
], plans={"full": FULL, "soft": SOFT},
 blurb="Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4. Play the accents sharply, make the chorus bigger than the verse, and let the key change lift the whole band.")

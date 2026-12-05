"""Pilot pieces, Year 1 part B: #25 Harvest Waltz, #50 Parade Ground, #75 Blue Lantern, #100 Harbor Lights."""
from build import *

def plan(mel, h1, h2, bass, ctr=(), mal=()):
    d = {}
    for role, names in (("mel", mel), ("h1", h1), ("h2", h2), ("bass", bass), ("ctr", ctr), ("mal", mal)):
        for n in names: d[n] = role
    return d

FL, OB, CL, BCL, AS, TS, BS = "Flute", "Oboe", "Clarinet in Bb", "Bass Clarinet", "Alto Saxophone", "Tenor Saxophone", "Baritone Saxophone"
TP, HN, TB, EU, ET, TU, SB, BN, MAL = "Trumpet in Bb", "Horn in F", "Trombone", "Euphonium (bass clef)", "Euphonium (treble clef, Bb)", "Tuba", "String Bass", "Bassoon", "Mallets (bells / xylophone)"

FULL = plan([FL, OB, CL, TP], [AS, HN], [TS, BCL, TB, EU, ET], [BN, BS, TU, SB], mal=[MAL])
SOFT = plan([FL, OB, CL], [AS, HN], [TS, BCL, EU, ET], [BN, BS, SB], mal=[MAL])

# ---------------------------------------------------------------- #25 Harvest Waltz
A_MEL = "3:q 5:q 3:q | 5:h 3:q | 2:q 4:q 2:q | 3:h. | 4:q 6:q 4:q | 6:q. 4:e 2:q | 5:q 2:q 4:q | 1:h."
HARVEST = Piece(25, 1, "Harvest Waltz", "Waltz, folk-song style", [
    Section("A", "F", "3/4", 8, 65, A_MEL, "I | I | V7 | I | IV | ii | V7 | I", style="waltz", plan="full",
            tempo=("Moderato waltz", 120, "q"), dyn={1: "mf"}),
    Section("A", "F", "3/4", 8, 65, "3:q 5:e 6:e 5:q | 5:q. 3:e 1:q | 2:q 4:q 5:q | 3:h. | 4:q 6:e 4:e 6:q | 6:q. 4:e 2:q | 5:q 4:e 2:e 5,:q | 3:h.",
            "I | I | V7 | I | IV | ii | V7 | I", style="waltz", plan="full", dyn={1: "f"}),
    Section("B", "Bb", "3/4", 8, 70, "3:h 2:q | 1:h 6,:q | 5,:h 7,:q | 7,:h 5,:q | 6,:h 1:q | 2:h 1:q | 7,:q 1:q 2:q | 1:h.",
            "I | IV | I | V7 | vi | ii | V7 | I", style="homo", plan="soft", tempo=("Più calmo", 108, "q"), dyn={1: "p"},
            hairpins=[(5, 7, "cresc")], text={1: "dolce"}, perc=dict(roll=[8])),
    Section("A", "F", "3/4", 8, 65, A_MEL, "I | I | V7 | I | IV | ii | V7 | I", style="waltz", plan="full",
            tempo=("A tempo", 120, "q"), dyn={1: "mf", 8: "f"}, hairpins=[(5, 7, "cresc")], perc=dict(crash=[8])),
], plans={"full": FULL, "soft": SOFT}, blurb="Feel one beat to the bar: a gentle \"one\", then two light pulses. Sing the slower middle section softly, then return to the first tempo.")

# ---------------------------------------------------------------- #50 Parade Ground
TRIO_PLAN = plan([FL, OB, CL, MAL], [AS, HN], [TS, BCL], [BN, BS, TU, SB], ctr=[TB, EU, ET])
PARADE = Piece(50, 1, "Parade Ground", "March", [
    Section("A", "Eb", "2/4", 4, 63, "1:e! 1:e! 3:e! 5:e! | 1':q> 5:q> | 5:e! 5:e! 7:e! 5:e! | 5:h>", "I | I | V7 | V7", style="march", plan="full",
            tempo=("March", 116, "q"), dyn={1: "f"}, perc=dict(fill=[4])),
    Section("B", "Eb", "2/4", 8, 63, "3:e! 5:e! 1':q> | 5:e! 3:e! 1:q> | 4:e! 6:e! 1':q> | 5:q 3:q | 7:e! 5:e! 4:e! 2:e! | 3:q 1:q | 7:e! 5:e! 4:e! 2:e! | 1:h>",
            "I | I | IV | I | V7 | I | V7 | I", style="march", plan="full", dyn={1: "mf"}, perc=dict(crash=[1])),
    Section("C", "Eb", "2/4", 8, 63, "6:q 5:q | 4:q 6:q | 7:q 5:q | 1':q 5:q | 6:q 5:q | 4:q 6:q | 7:e! 5:e! 4:e! 2:e! | 1:h>",
            "vi | ii | V7 | I | vi | ii | V7 | I", style="march", plan="full", dyn={1: "f"}, perc=dict(fill=[8])),
    Section("D", "Ab", "2/4", 8, 68, "3:q( 5:q) | 4:q( 1:q) | 5:q.( 3:e) | 2:q( 7,:q) | 1:q( 3:q) | 2:q( 4:q) | 5:e 4:e 2:e 7,:e | 1:h",
            "I | IV | I | V7 | I | ii | V7 | I", style="march", plan="trio", tempo=("Trio", 108, "q"), dyn={1: "p"}, text={1: "legato"},
            ctr="5:q 3:q | 4:q 6:q | 1':h | 7:q 5:q | 3:q 5:q | 2:q 4:q | 5:q 7:q | 1:h", regs={"ctr": 44}),
    Section("E", "Eb", "2/4", 4, 63, "5:e! 7:e! 5:e! 4:e! | 1':q> 5:q> | 7:q> 5:q> | 1':h>", "V7 | I | V7 | I", style="march", plan="full",
            tempo=("Più mosso", 126, "q"), dyn={1: "ff"}, text={1: "grandioso"}, perc=dict(crash=[4], roll=[])),
], plans={"full": FULL, "trio": TRIO_PLAN}, blurb="Play the eighths short and the accents strong, and keep the march tempo steady. Make the trio smooth and legato, then drive into the finish.")

# ---------------------------------------------------------------- #75 Blue Lantern (swing)
SW_A = "1:q 3:e 4:e 5:h | 5:q 6:e 5:e 3:h | 4:q 6:e 1':e 6:q 4:q | 3:h 5:q r:q | 6:q 1':e 3':e 1':h | 2':q 1':e #7:e 5:h | 3:q 5:q 1':h | #7:q 5:q 2:h"
BLUE = Piece(75, 1, "Blue Lantern", "Medium swing", [
    Section("A", "Cm", "4/4", 8, 60, SW_A, "i | i | iv | i | VI | V7 | i | V7", style="swing", plan="full",
            tempo=("Medium swing", 108, "q"), dyn={1: "mf"}, text={1: "swing eighths"}),
    Section("A", "Cm", "4/4", 8, 60, SW_A, "i | i | iv | i | VI | V7 | i | V7", style="swing", plan="full", dyn={1: "mf"}),
    Section("B", "Eb", "4/4", 8, 63, "3:q 5:q 1':h | 4:q 6:q 1':h | 5:q 3:q 1:h | 2:q 4:q 5:h | 2:q 4:q 6:h | 5:q 4:q 2:h | 3:q 5:q 1':q 5:q | 3:q #5:q 7:h",
            "I | IV | I | V7 | ii | V7 | I | III7", style="swing", plan="soft", dyn={1: "mp"}, hairpins=[(5, 8, "cresc")], text={1: "bridge"}, comp="same"),
    Section("A", "Cm", "4/4", 8, 60, "1:q 3:e 4:e 5:h | 5:q 6:e 5:e 3:h | 4:q 6:e 1':e 6:q 4:q | 3:h 5:q r:q | 6:q 1':e 3':e 1':h | 2':q 1':e #7:e 5:h | #7:q 5:q 4:q 2:q | 1:h r:h",
            "i | i | iv | i | VI | V7 | V7 | i", style="swing", plan="full", dyn={1: "f", 8: "mf"}, text={7: "rit."}, perc=dict(crash=[1, 8])),
], plans={"full": FULL, "soft": SOFT}, blurb="Swing the eighth notes, long then short, over a relaxed, steady quarter-note pulse. Phrase the bridge softly and build into the last section.")

# ---------------------------------------------------------------- #100 Harbor Lights (jig / lyrical / maestoso: keys, meters, tempi change)
JIG_A = "5:q. 3:e 1:e 3:e | 5:e 6:e 5:e 3:q. | 4:q. 6:e 4:e 1:e | 3:q. 1:q. | 2:q. #7,:q. | 5,:e 1:e 3:e 5:q. | 5:q. 2:q. | 1:q. r:q."
HARBOR = Piece(100, 1, "Harbor Lights", "Jig, hymn and maestoso", [
    Section("A", "Fm", "6/8", 8, 65, JIG_A, "i | i | iv | i | V | i | V | i", style="jig", plan="full", tempo=("Jig tempo", 84, "q."),
            dyn={1: "mf"}, text={1: "dancing"}),
    Section("B", "Ab", "6/8", 8, 68, "3:q.( 1:q.) | 6,:q.( 1:q.) | 4:q.( 1:q.) | 5:q.( 2:q.) | 3:q.( 5:q.) | 3:q.( 1:q.) | 4:q.( 2:q.) | 1:h.",
            "I | vi | IV | V | I | vi | ii V | I", style="homo", plan="soft", tempo=("Lyrical", 72, "q."), dyn={1: "p"}, hairpins=[(5, 8, "cresc")],
            text={1: "legato"}, perc=dict(roll=[8])),
    Section("C", "Eb", "2/2", 8, 63, "1:h 3:q 5:q | 4:h 6:q 1':q | 5:h 7:q 5:q | 1':w | 1:q 3:q 5:q 3:q | 4:q 6:q 1':h | 7:q 5:q 4:q 2:q | 5:h 3:h",
            "I | IV | V7 | I | I | IV | V7 | I", style="march", plan="full", tempo=("Maestoso", 80, "h"), dyn={1: "f"}, perc=dict(crash=[1], fill=[8])),
    Section("A", "Fm", "6/8", 8, 65, "5:q. 3:e 1:e 3:e | 5:e 6:e 5:e 3:q. | 4:q. 6:e 4:e 1:e | 3:q. 1:q. | 2:q. #7,:q. | 5,:e 1:e 3:e 5:q. | 5:e 2:e 5,:e #7,:e 2:e 5:e | 1:h.",
            "i | i | iv | i | V | i | V | i", style="jig", plan="full", tempo=("Più mosso", 96, "q."), dyn={1: "f", 8: "ff"},
            hairpins=[(5, 7, "cresc")], perc=dict(crash=[8], fill=[7])),
], plans={"full": FULL, "soft": SOFT}, blurb="The tempo and key change at nearly every rehearsal letter, so read each key signature and tempo mark before you play and keep the beat steady through every change.")
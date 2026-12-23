#!/usr/bin/env python3
"""Science of Sound with Music, Grade 1 (TpT 167): build the resource and verify it.

    python3 gen.py            build everything (PDFs, PNGs, UPLOAD.md, tpt.json) into this folder
    python3 gen.py --lowres   same, but square images at scale 1 (self-check only; --check rejects them)
    python3 gen.py --check    verify data, keys (read back from the PDF), timings, page references, sentences, fonts, images, layout and files

A no-tech, no-instrument science unit for a grade 1 classroom teacher with no music training: five short lessons (20-30 minutes each)
that build toward NGSS 1-PS4-1 (plan and carry out investigations that show vibrating materials can make sound and that sound can make
materials vibrate). Each lesson has a timed teacher script with CORE and OPTIONAL steps, a materials list, an "I think... I found..."
student page, an activity page, a vocabulary strip and an exit ticket. Around them: unit overview, a plain-words page for teachers, a
materials and prep page, a listening guide that names public-domain compositions (no audio is included), a word wall, a two-page unit
assessment, a science journal page, answer keys and the terms page.

Every answer key is computed from the same data as the sheets: expected findings of each test, sorting and matching answers (wiggle
pictures are drawn from their own amplitude and speed numbers), cause chains, listening expectations, exit tickets and the assessment
score. Minutes printed on each script add up to the short and full times on the overview. Sample answers are checked against their own
task rules, and every generated sentence is checked for number agreement. Rendering uses Playwright + Chromium through ../tools/render.js.
"""
import hashlib
import json
import math
import os
import re
import subprocess
import sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TPT = os.path.dirname(HERE)
FONTS = os.path.join(TPT, "fonts")
BUILD = os.path.join(HERE, "build")
RENDER_JS = os.path.join(TPT, "tools", "render.js")
HERO = os.path.join(HERE, "art", "hero.png")
HERO_SHA = "10701dfdb33c20ea64ccc3bb2da89b9c3d5c8f133d991cc48c085f585185d8e2"

SLUG = "science-of-sound-with-music-grade-1"
PDF = os.path.join(HERE, f"{SLUG}.pdf")
PREVIEW_PDF = os.path.join(HERE, f"{SLUG}-PREVIEW.pdf")
COVER_PNG = os.path.join(HERE, "cover.png")
PREVIEW_PNGS = [os.path.join(HERE, f"preview-{i}.png") for i in (1, 2, 3)]
UPLOAD = os.path.join(HERE, "UPLOAD.md")
TPT_JSON = os.path.join(HERE, "tpt.json")

STORE = "Brian Lotze"
BRAND = "Hudson Beat"
YEAR = 2026
ACCENT = "#4E8A0B"          # grass green: not used by the covers 152-166 (forest green 166 is blue-green, olive 160 is dull; this is a yellow-green)
TITLE = "Science of Sound"
LISTING_TITLE = "Science of Sound with Music, Grade 1 | Sound and Vibration | NGSS 1-PS4-1"
PRICE = "7.00"
LOW_RES = "--lowres" in sys.argv

BANNED = ("christmas", "xmas", "santa", "hanukkah", "chanukah", "kwanzaa", "halloween", "thanksgiving", "easter", "holiday",
          "advent", "nativity", "valentine", "youtube", "spotify", "netflix", "pandora", "classroom-tested", "tested in")

# ---------------------------------------------------------------- vocabulary
VOCAB = [("vibrate", "to shake back and forth very fast"), ("sound", "something you hear"),
         ("loud", "a big sound"), ("quiet", "a small, soft sound"),
         ("high", "a thin, squeaky sound"), ("low", "a deep, rumbly sound"),
         ("feel", "to touch and notice with your fingers"), ("hear", "to notice sound with your ears")]
VWORDS = [w for w, _ in VOCAB]
NEW_WORDS = {1: ["vibrate", "sound", "feel", "hear"], 2: ["vibrate", "feel", "hear"], 3: ["sound", "vibrate"],
             4: ["loud", "quiet", "high", "low"], 5: ["loud", "quiet", "high", "low"]}

# ---------------------------------------------------------------- lessons
LNAME = {1: "Sound Is a Vibration", 2: "Vibrations Make Sound", 3: "Sound Makes Things Vibrate", 4: "Loud and Quiet, High and Low",
         5: "Listening to Music"}
LBIG = {1: "What is happening when something makes a sound?",
        2: "Which things shake when they make a sound?",
        3: "Can a sound make something else shake?",
        4: "What do vibrations look like when a sound is loud or quiet, high or low?",
        5: "How can we describe music with what we know about sound?"}
LGOAL = {1: "Students feel and see that a sound-making thing is vibrating, and that the sound stops when the vibration stops.",
         2: "Students test four things at stations and collect evidence (saw, felt, heard) that vibrating materials make sound.",
         3: "Students see and feel that a sound can make other materials vibrate: paper cup, bits on a stretched wrap, and (if you have one) a speaker.",
         4: "Students link bigger and smaller vibrations to loud and quiet, and faster and slower vibrations to high and low.",
         5: "Students listen to short public-domain music and describe it with loud, quiet, fast and slow, then link those words to vibration."}

# step = (minutes, core?, heading, text); PG:key is replaced by "page N"
STEPS = {
    1: [
        (3, True, "Quiet listen", "Say: <span class=say>“Close your eyes. Be as quiet as you can for thirty seconds. Listen for sounds.”</span> Then ask: "
                                   "<span class=say>“What did you hear?”</span> Write three of their sounds on the board. Say: <span class=say>“Today we find out what "
                                   "is happening when something makes a sound.”</span>"),
        (4, True, "Hum and feel", "Have each student rest two fingertips gently on their throat. Say: <span class=say>“Hum like a bee. Mmmmm. What do your fingers feel?”</span> "
                                  "Hum for five seconds, then stop and ask what changed. Teach the word: <span class=say>“Your throat <b>vibrates</b>. "
                                  "Vibrate means to shake back and forth very fast.”</span> Point to the word strip on PG:l1x."),
        (5, True, "Ruler demo", "Ask first: <span class=say>“I think the end of the ruler will…?”</span> and let students predict. Press one end of a ruler flat on the "
                                "desk so about 6 inches hang over the edge. Flick the free end down, then watch and listen. Flick again, and this time touch the "
                                "wiggling end with a finger. Ask: <span class=say>“What happened to the sound when it stopped wiggling?”</span>"),
        (6, True, "Student page", "Hand out PG:l1a. Read each line aloud. Students circle what they think, then you repeat the demo (or small groups do it) "
                                  "and they circle what they found. Then do PG:l1b: sort the pictures and finish the sentence. Answers are on PG:key1."),
        (6, False, "Rubber band on a cup", "In pairs, stretch a rubber band around a plastic cup or an open box so it crosses the open top. One partner plucks it "
                                           "gently, low on the table and away from faces. The other watches the band and listens. Swap. Ask: <span class=say>“What does the band do when you "
                                           "hear the sound?”</span>"),
        (3, False, "Stop the sound", "Pluck the band (or flick the ruler) and call out <span class=say>“Stop!”</span> Students tell you how to stop the sound. "
                                     "(Touch the band to stop the shaking.) Say: <span class=say>“No shaking, no sound.”</span>"),
        (2, True, "Exit ticket", "Hand out the exit tickets (PG:l1x, cut apart) and collect them at the door."),
    ],
    2: [
        (3, True, "Review", "Hold up the ruler. Ask: <span class=say>“What does vibrate mean?”</span> Let students show it with fast shaking hands. "
                            "Say: <span class=say>“Today we are scientists. We will test four things and collect evidence. Evidence is what we see, feel and hear.”</span>"),
        (5, True, "Explain the stations", "Show the four station cards (PG:l2c) and read the three steps of each. Teach the safety rules: pluck gently, keep bands low "
                                          "and away from faces, hum near the tubes but never put a shared tube in your mouth, and wipe up spills. Students write one "
                                          "guess on PG:l2a under <b>I think</b> for each station."),
        (12, True, "Station tests", "Four groups rotate through stations A to D, three minutes each. You stay at station D (the water bowl). Students circle what they "
                                    "found on PG:l2a. Call <span class=say>“Switch!”</span> every three minutes."),
        (4, True, "Share the evidence", "Gather the class. Ask for one finding from each station and use the frame: <span class=say>“I found that the ___ vibrates. "
                                        "I know because I saw / felt / heard it.”</span> Students finish PG:l2b."),
        (2, True, "Exit ticket", "Hand out the exit tickets (PG:l2x, cut apart) and collect them at the door."),
        (4, False, "Sound hunt", "Ask students to look around the room for one more thing that could vibrate when it makes a sound (a tapped desk, a plucked paper clip "
                                 "on a box). Test two ideas together and decide: did you see it, feel it or hear it?"),
    ],
    3: [
        (3, True, "Review", "Ask: <span class=say>“What have we found out? Things that make sound…?”</span> Students answer: <span class=say>“vibrate.”</span> "
                            "Then ask: <span class=say>“Can a sound make something else shake?”</span> Let students guess."),
        (4, True, "Hum on a cup", "Give each student a paper cup. Hold it lightly by the bottom with fingertips. Hum a low “mmm” near the open end. "
                                  "Ask: <span class=say>“What do your fingers feel?”</span> Say: <span class=say>“Your sound made the cup vibrate.”</span> "
                                  "(Many students feel a tickle. If one does not, try a lower hum.)"),
        (6, True, "Rice on the wrap", "Stretch plastic wrap tightly over a large bowl and sprinkle on a spoonful of rice or torn paper bits. Ask students to predict. "
                                      "With your mouth close to the bowl edge, say a loud, low “aaah” and watch the rice. Then tap a pot lid gently with a spoon beside the bowl. "
                                      "Any wiggle counts as evidence (tips below)."),
        (6, True, "Student page", "Hand out PG:l3a and PG:l3b. Students circle what they think, watch the demo again and circle what they found, then finish the "
                                  "cause chain on PG:l3b. Answers are on PG:key1."),
        (2, True, "Exit ticket", "Hand out the exit tickets (PG:l3x, cut apart) and collect them at the door."),
        (5, False, "Hand on a speaker", "Only if you have a speaker. Play a low steady sound at a comfortable volume. Students lightly touch the speaker’s case with one "
                                        "finger (not the round cone) and say what they feel. Keep the volume at conversation level and never hold ears to a speaker."),
        (4, False, "Loud and soft rice", "Do the rice test twice: once with a soft hum and once with a loud one. Ask which jumped more. (You will use this in Lesson 4.)"),
    ],
    4: [
        (3, True, "Review", "Ask: <span class=say>“Things that make sound…?”</span> (vibrate) <span class=say>“And sound can make things…?”</span> (vibrate). "
                            "Say: <span class=say>“Today we look at how the vibration is different for loud and quiet, high and low.”</span>"),
        (6, True, "Big and small flicks", "Hold a ruler flat on the desk with about 6 inches over the edge. Ask: <span class=say>“I think the louder sound will come from the "
                                         "…?”</span> Flick the end a little, then a bit more (not hard enough to bend the ruler far). Say: <span class=say>“Watch the end. "
                                         "A big vibration is a big wiggle. A small vibration is a small wiggle.”</span> A big wiggle makes a louder sound."),
        (6, True, "Long and short", "Slide the ruler so about 8 inches hang over the edge and flick. Then slide it so about 3 inches hang over and flick. Ask which sound "
                                    "was higher. Say: <span class=say>“The short end wiggles faster. A faster vibration makes a higher sound. "
                                    "A slower vibration makes a lower sound.”</span> Students can try it in pairs."),
        (6, True, "Student pages", "Hand out PG:l4a (the tests) and PG:l4b (match the wiggle pictures). Read each line aloud. Answers are on PG:key2."),
        (2, True, "Exit ticket", "Hand out the exit tickets (PG:l4x, cut apart) and collect them at the door."),
        (4, False, "Voice game", "Students rest two fingertips on their throat. Call out <span class=say>“Hum high… hum low… hum loud… hum quiet.”</span> "
                                 "Ask what they notice. (A loud hum can feel stronger.)"),
        (3, False, "Draw the wiggle", "On scrap paper, students draw a big wiggle line and a small wiggle line, then label which would be loud and which quiet."),
    ],
    5: [
        (3, True, "Warm-up", "Say: <span class=say>“Show me LOUD with big arms. Show me QUIET with tiny hands. Show me FAST with quick hands. Show me SLOW with slow hands.”</span> "
                             "Say: <span class=say>“Today we listen to music and tell what the sound is like.”</span>"),
        (5, True, "Listen: “Aquarium”", "Before you play it, students circle a prediction on PG:l5a. Play about one minute of “Aquarium” (Saint-Saëns). Students listen with "
                                        "eyes closed, then circle what they found. See the listening guide on PG:listen for choosing a recording."),
        (6, True, "Listen: “Mountain King”", "Play the first minute and a half of “In the Hall of the Mountain King” (Grieg). Ask first: <span class=say>“Will it stay the same, or "
                                             "change?”</span> Students listen and circle what they found. Play it a second time if needed."),
        (6, True, "Student pages", "Hand out PG:l5a and PG:l5b. Read the lines aloud. Students link loud and quiet, high and low to the size and speed of vibration. "
                                   "Answers are on PG:key2."),
        (2, True, "Exit ticket", "Hand out the exit tickets (PG:l5x, cut apart) and collect them at the door."),
        (3, False, "A third piece", "Play the first twenty seconds of the Beethoven Symphony No. 5 opening. Ask: <span class=say>“Is the start LOUD or QUIET?”</span>"),
        (5, False, "Move to the music", "Replay a minute of any piece. Students show with their hands how big the vibrations are: small hands for quiet, big arms for loud. "
                                        "Then show how fast: slow hands for slow, quick hands for fast."),
    ],
}
MIN_FULL = {n: sum(s[0] for s in STEPS[n]) for n in STEPS}
MIN_SHORT = {n: sum(s[0] for s in STEPS[n] if s[1]) for n in STEPS}
ALL_LO, ALL_HI = min(MIN_SHORT.values()), max(MIN_FULL.values())

LNEED = {
    1: ["A ruler (12 inch, plastic or wood) and a desk with an edge", "2 or 3 rubber bands and a plastic cup or an open box (for the optional step)",
        "Pencils and the student pages", "A word strip or the word wall (PG:wall)"],
    2: ["4 station cards (PG:l2c) and a table for each station", "Station A: 3 rubber bands and 2 plastic cups or open boxes",
        "Station B: 3 rulers and a desk edge", "Station C: 3 cardboard tubes and 3 paper cups",
        "Station D (you): a metal or plastic bowl of water, a plastic or wooden spoon, a towel", "A timer"],
    3: ["A paper cup for each student", "A large bowl, plastic wrap, a spoonful of rice or torn paper bits", "A metal pot lid and a spoon; a small speaker if you have one"],
    4: ["A ruler for the demo and one for each pair", "Pencils and the student pages", "Scrap paper (optional step)"],
    5: ["Any way to play audio (computer, tablet or speaker)", "Public-domain or CC0 recordings of the pieces (see PG:listen)",
        "Pencils and the student pages", "A short pre-listen of each recording (about 5 minutes)"],
}
LSAFE = {
    1: "Pluck rubber bands low on the table and never toward a face. Use latex-free bands if anyone has a latex allergy.",
    2: "Bands low and away from faces; hum near tubes, never put a shared tube in your mouth; wipe water spills at once (slippery floor).",
    3: "Rice and paper bits are not for mouths, ears or noses; sweep spills at once. Keep any speaker at conversation volume.",
    4: "Flick the ruler gently so it does not snap. Keep humming comfortable: stop if anyone feels dizzy.",
    5: "Keep the volume comfortable, never loud. Preview each recording first for loud surprises.",
}

# ---------------------------------------------------------------- tests ("I think ... I found ...")
# each test = (what we do, think options, found options, index of the expected finding)
TESTS = {
    1: [("Flick the ruler. The end will…", ["wiggle", "stay still"], ["it wiggled", "it stayed still"], 0),
        ("Listen to the ruler. It will…", ["make a sound", "be silent"], ["I heard a sound", "I heard nothing"], 0),
        ("Touch the wiggling end. Then…", ["the sound stops", "the sound keeps going"], ["the sound stopped", "the sound kept going"], 0)],
    2: [("Station A, rubber band. Does it vibrate?", ["yes", "no"], ["the band moved", "the box moved", "the table moved"], 0),
        ("Station B, ruler. Does it vibrate?", ["yes", "no"], ["the desk moved", "the ruler end moved", "the pencil moved"], 1),
        ("Station C, tube. Does it vibrate?", ["yes", "no"], ["I felt nothing", "I felt a tickle"], 1),
        ("Station D, water bowl. Does it vibrate?", ["yes", "no"], ["I saw tiny ripples", "I saw nothing"], 0)],
    3: [("Say a loud “aaah” near the bowl. The rice will…", ["jump", "stay still"], ["it jumped", "it stayed still"], 0),
        ("Hum near a paper cup. Touch its side. I will feel…", ["a tickle", "nothing"], ["I felt a tickle", "I felt nothing"], 0),
        ("Only if you have a speaker: touch it while it plays a low sound. I will feel…", ["shaking", "nothing"], ["I felt shaking", "I felt nothing"], 0)],
    4: [("Flick a little, then flick more. The louder sound comes from…", ["a little flick", "a bigger flick"], ["a little flick", "a bigger flick"], 1),
        ("A LONG part of the ruler hangs over. The sound is…", ["higher", "lower"], ["higher", "lower"], 1),
        ("A SHORT part of the ruler hangs over. The sound is…", ["higher", "lower"], ["higher", "lower"], 0)],
    5: [("“Aquarium.” The music is…", ["loud", "quiet"], ["loud", "quiet"], 1),
        ("“Mountain King.” The speed…", ["gets faster", "gets slower"], ["gets faster", "gets slower"], 0),
        ("“Mountain King.” The sound…", ["gets louder", "gets quieter"], ["gets louder", "gets quieter"], 0),
        ("Only if you play it: the start of Beethoven’s Symphony No. 5 is…", ["loud", "quiet"], ["loud", "quiet"], 0)],
}
TEST_Q = {2: "What moved or what did you feel?"}
# extra line printed under the test on page A for lessons where the found options are a "what moved" list
TEST_FOUND_LABEL = {1: "I found", 2: "I found", 3: "I found", 4: "I found", 5: "I found"}
LTITLE_A = {1: "Test the ruler", 2: "Four station tests", 3: "Sound moves things", 4: "Big, small, fast, slow", 5: "Listen and find"}

# ---------------------------------------------------------------- lesson 1 page B: sort
L1_SORT = [("a plucked rubber band", True), ("a rubber band lying on the desk", False), ("a flicked ruler end", True),
           ("a ruler lying still", False), ("a humming throat", True), ("a quiet throat", False)]
L1_FILL = ("Sound is made when things", "vibrate", ["vibrate", "sleep"])

# ---------------------------------------------------------------- lesson 2 page B: evidence
SENSES = ["saw", "felt", "heard"]
L2_STATIONS = [("A", "Rubber band", ["saw", "heard"]), ("B", "Ruler", ["saw", "heard"]), ("C", "Tube", ["felt", "heard"]),
               ("D", "Water bowl", ["saw", "heard"])]
L2_STEPS = {
    "A": ["Put a rubber band around a cup or box so it crosses the opening.", "Pluck it gently. Keep it low.", "Watch the band. Listen."],
    "B": ["Press one end of the ruler flat on the desk.", "Flick the other end down.", "Watch the end. Listen."],
    "C": ["Hold the tube loosely.", "Hum near the end. Do not touch your mouth to it.", "Touch the side with a fingertip."],
    "D": ["Your teacher taps the side of the bowl with a spoon.", "Watch the top of the water.", "Listen."],
}
L2_FRAMES = [("I know the", ["band", "ruler", "tube", "water"]), ("vibrates because I", SENSES), ("it.", None)]

# ---------------------------------------------------------------- lesson 3 page B: cause chain and labels
L3_CHAIN = [("1", "A loud sound", None), ("2", "The wrap", ("shakes", ["shakes", "stays still"])), ("3", "The rice", ("jumps", ["jumps", "stays still"]))]
L3_LABELS = [("sound", "a"), ("wrap", "b"), ("rice", "c")]            # word -> letter placed on the picture
L3_LABEL_SHOWN = ["wrap", "rice", "sound"]                             # printed word-bank order

# ---------------------------------------------------------------- lesson 4 page B: wiggle pictures
# (amplitude 1 small / 2 big, speed 1 slow / 2 fast)
WIGGLES = {"A": (1, 1), "B": (2, 1), "C": (1, 2), "D": (2, 2)}
SOUND_CARDS = [("a quiet, low hum", "quiet", "low"), ("a loud, low rumble", "loud", "low"), ("a quiet, high squeak", "quiet", "high"),
               ("a loud, high squeak", "loud", "high")]
SOUND_SHOWN = [3, 0, 2, 1]
L4_STATEMENTS = [("A loud sound has", "bigger", ["bigger", "smaller"], "vibrations."), ("A quiet sound has", "smaller", ["bigger", "smaller"], "vibrations."),
                 ("A high sound has", "faster", ["faster", "slower"], "vibrations."), ("A low sound has", "slower", ["faster", "slower"], "vibrations.")]


def wiggle_letter_for(loud_quiet, high_low):
    amp = 2 if loud_quiet == "loud" else 1
    spd = 2 if high_low == "high" else 1
    return [k for k, v in WIGGLES.items() if v == (amp, spd)][0]


# ---------------------------------------------------------------- lesson 5: listening
LISTEN = [
    dict(id="aq", piece="Aquarium", work="Carnival of the Animals", composer="Camille Saint-Saëns", year="composed 1886, published 1922",
         first=("quiet", "slow"), find="Gentle and smooth. Quiet and slow.", use="about the first minute"),
    dict(id="mk", piece="In the Hall of the Mountain King", work="Peer Gynt suite", composer="Edvard Grieg", year="composed 1875",
         first=("quiet", "slow"), last=("loud", "fast"), find="Starts quiet and slow, then keeps getting faster and louder.",
         use="the first minute and a half"),
    dict(id="bt", piece="Symphony No. 5, first movement (opening)", work="Symphony No. 5", composer="Ludwig van Beethoven", year="composed 1804 to 1808",
         first=("loud", None), find="The opening is loud.", use="the first twenty seconds"),
]
L5_LINK = [("A loud sound", "has bigger vibrations"), ("A quiet sound", "has smaller vibrations"), ("A high sound", "has faster vibrations"),
           ("A low sound", "has slower vibrations")]
L5_LINK_SHOWN = [2, 0, 3, 1]                  # printed order of the right-hand phrases (a scramble of L5_LINK order)
L5_WORDS = ["loud", "quiet", "fast", "slow"]

# ---------------------------------------------------------------- exit tickets (question, options, answer index)
EXIT = {
    1: [("Sound is made when things…", ["vibrate", "sleep"], 0), ("When I hummed, my throat felt like it was…", ["shaking", "still"], 0)],
    2: [("Which one vibrates when it makes a sound?", ["a plucked rubber band", "a rubber band lying still"], 0),
        ("I know a thing vibrates when I can…", ["see or feel it shake", "not see it at all"], 0)],
    3: [("A sound can make the rice…", ["jump", "freeze"], 0), ("Sound can make things…", ["vibrate", "stay still"], 0)],
    4: [("A loud sound has ___ vibrations.", ["bigger", "smaller"], 0), ("A high sound has ___ vibrations.", ["faster", "slower"], 0)],
    5: [("“Mountain King” gets…", ["louder", "quieter"], 0), ("“Aquarium” is…", ["quiet", "loud"], 0)],
}

# ---------------------------------------------------------------- unit assessment
AS_A = [("Sound is made when things…", ["vibrate", "stay still"], 0, None),
        ("Which ruler makes a sound?", ["A", "B"], 1, "rulers"),
        ("You hum with your fingers on your throat. You feel…", ["shaking", "nothing"], 0, None),
        ("The rice jumped on the bowl. What made it shake?", ["a loud sound", "the table"], 0, None),
        ("Which sound is louder?", ["the one with bigger vibrations", "the one with smaller vibrations"], 0, None),
        ("Which sound is higher?", ["the one with faster vibrations", "the one with slower vibrations"], 0, None)]
AS_B_MATERIALS = ["ruler", "rubber band", "paper cup"]
AS_B_ACTIONS = {"ruler": ["flick"], "rubber band": ["pluck"], "paper cup": ["hum near"]}
AS_B_LOOK = ["wiggles", "shaking", "a sound"]
AS_B_SAMPLE = ("rubber band", "pluck", "wiggles")
AS_B_POINTS = 3
AS_POINTS = len(AS_A) + AS_B_POINTS

# ---------------------------------------------------------------- materials page
MATS = [
    ("Lesson 1", "ruler (12 inch, plastic or wood)", "1 for you", "classroom"),
    ("Lessons 1, 2", "rubber bands (wide and thin)", "6", "classroom or home"),
    ("Lessons 1, 2", "plastic cups or open boxes (tissue box with the slot)", "4", "home or classroom"),
    ("Lessons 2, 4", "rulers", "1 per pair", "classroom"),
    ("Lesson 2", "cardboard tubes (paper towel roll cut in half)", "3", "home"),
    ("Lessons 2, 3", "paper cups", "1 per student", "classroom or dollar store"),
    ("Lesson 2", "metal or plastic bowl (not glass), water, spoon, towel", "1 set", "kitchen"),
    ("Lesson 3", "large bowl, plastic wrap, a spoonful of rice or torn paper bits", "1 set", "kitchen"),
    ("Lesson 3", "metal pot lid and a spoon", "1 set", "kitchen"),
    ("Lesson 3", "small speaker (optional)", "1 if you have one", "classroom"),
    ("Lesson 5", "device to play audio, plus 2 or 3 public-domain recordings", "1", "classroom"),
    ("Every lesson", "pencils, scrap paper, a timer", "class set", "classroom"),
]
def font_css():
    f = os.path.relpath(FONTS, BUILD)
    faces = [("Oswald", 300, "normal", "oswald-latin-300-normal"), ("Oswald", 500, "normal", "oswald-latin-500-normal"),
             ("Oswald", 700, "normal", "oswald-latin-700-normal"),
             ("Source Sans 3", 400, "normal", "source-sans-3-latin-400-normal"),
             ("Source Sans 3", 400, "italic", "source-sans-3-latin-400-italic"),
             ("Source Sans 3", 600, "normal", "source-sans-3-latin-600-normal"),
             ("Source Sans 3", 700, "normal", "source-sans-3-latin-700-normal")]
    return "".join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url('{f}/{file}.woff2') format('woff2');}}"
                   for n, w, s, file in faces)


CSS = """
@page { size: 8.5in 11in; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #fff; color: #000; }
body { font-family: 'Source Sans 3', sans-serif; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 8.5in; height: 11in; position: relative; overflow: hidden; page-break-after: always; break-after: page;
        padding: 0.42in 0.5in 0.38in; display: flex; flex-direction: column; }
.page:last-child { page-break-after: auto; break-after: auto; }
.h { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .01em; line-height: 1; }
.l { font-family: 'Oswald'; font-weight: 300; }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.2pt solid #000; padding-bottom: 6pt; }
.top .t { font-size: 25pt; }
.top .t small { display: block; font-family: 'Oswald'; font-weight: 300; text-transform: none; font-size: 12pt; letter-spacing: 0; margin-top: 4pt; }
.tag { text-align: right; }
.tag .lv { display: inline-block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 15pt; padding: 3pt 9pt 4pt; border-radius: 4pt; letter-spacing: .04em; }
.tag .lv.ak { background: ACCENT; }
.tag .ln { font-family: 'Oswald'; font-weight: 300; font-size: 11pt; margin-top: 3pt; }
.name { display: flex; gap: 18pt; font-size: 12pt; margin: 9pt 0 5pt; }
.name span { flex: 1; border-bottom: 1pt solid #000; height: 15pt; }
.name span.d { flex: 0 0 1.6in; }
.how { font-size: 11.5pt; margin: 7pt 0 6pt; }
.main { flex: 1; display: flex; flex-direction: column; min-height: 0; }
.foot { display: flex; justify-content: space-between; font-size: 8.5pt; color: #333; border-top: .8pt solid #000; padding-top: 3pt; }
.wm { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(-38deg); font-family: 'Oswald'; font-weight: 700;
      font-size: 150pt; color: rgba(0,0,0,.13); letter-spacing: .06em; white-space: nowrap; pointer-events: none; z-index: 9; }
.doc h1 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; margin: 0 0 4pt; line-height: 1; }
.doc h2, .sec { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13.5pt; margin: 10pt 0 4pt; letter-spacing: .02em; }
.doc h2 .acc, .sec .acc { color: ACCENT; }
.doc p, .doc li { font-size: 10.6pt; line-height: 1.32; margin: 0 0 4pt; }
.doc ul, .doc ol { margin: 0 0 4pt; padding-left: 15pt; }
.tn p, .tn li { font-size: 10pt !important; line-height: 1.28 !important; margin-bottom: 3pt !important; }
.tn h2 { margin: 8pt 0 3pt !important; font-size: 12.5pt !important; }
.tn table.t { font-size: 9pt; }
.tn table.t td { padding: 2pt 4pt; }
.doc .rule { border-bottom: 2.2pt solid #000; margin-bottom: 6pt; padding-bottom: 6pt; }
table.t { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
table.t td, table.t th { border: 1pt solid #000; padding: 2.6pt 5pt; text-align: left; vertical-align: middle; }
table.t th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; letter-spacing: .04em; }
.cols { display: flex; gap: 22pt; }
.cols > div { flex: 1; min-width: 0; }
.small { font-size: 9pt !important; color: #333; }
.box { border: 1.4pt solid #000; border-radius: 8pt; padding: 7pt 10pt; }
.part { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; letter-spacing: .03em; margin: 9pt 0 4pt; }
.part .acc { color: ACCENT; }
.part small { font-family: 'Source Sans 3'; font-weight: 400; text-transform: none; font-size: 11pt; letter-spacing: 0; margin-left: 6pt; }
.fl { display: flex; align-items: flex-end; gap: 6pt; font-size: 10.5pt; margin: 0 0 7pt; }
.fl b { font-weight: 600; white-space: nowrap; }
.fl span { flex: 1; border-bottom: 1pt solid #000; height: 14pt; }
.ln2 { border-bottom: 1pt solid #000; height: 22pt; }
.ans { font-family: 'Oswald'; font-weight: 700; color: ACCENT; }
.circ { display: inline-block; font-family: 'Oswald'; font-weight: 500; letter-spacing: .05em; padding: 0 7pt; border: 1.3pt solid transparent; border-radius: 10pt; }
.circ.on { border-color: ACCENT; color: ACCENT; font-weight: 700; }
.steps { list-style: none; padding: 0; margin: 4pt 0 0; }
.steps li { display: flex; gap: 10pt; margin: 0 0 11pt; font-size: 12pt; line-height: 1.36; }
.steps .tm { flex: 0 0 46pt; text-align: center; }
.steps .tm b { display: block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; border-radius: 4pt; padding: 2pt 0 3pt; }
.steps .tm span { display: block; font-family: 'Oswald'; font-weight: 300; font-size: 9.5pt; margin-top: 2pt; }
.steps .tx b.hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; letter-spacing: .02em; }
.say { font-style: italic; }
.meta { display: flex; gap: 10pt; margin: 8pt 0 2pt; }
.meta > div { flex: 1; border: 1.3pt solid #000; border-radius: 7pt; padding: 6pt 9pt; font-size: 11pt; line-height: 1.3; }
.meta b.k { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10pt; letter-spacing: .05em; color: ACCENT; }
.cover { align-items: center; justify-content: space-between; padding: 0.55in 0.6in 0.5in; }
.store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.ctitle { text-align: center; }
.ctitle .a { font-family: 'Oswald'; font-weight: 700; font-size: 44pt; line-height: 1; letter-spacing: .02em; }
.ctitle .b { white-space: nowrap; font-family: 'Oswald'; font-weight: 700; font-size: 64pt; line-height: .95; letter-spacing: .01em; }
.ctitle .c { font-family: 'Oswald'; font-weight: 300; font-size: 16pt; margin-top: 8pt; }
.cband { width: 100%; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; font-size: 14pt;
         letter-spacing: .08em; text-transform: uppercase; padding: 8pt 0 9pt; border-radius: 4pt; }
.cband em { font-style: normal; color: ACCENT; }
""".replace("ACCENT", ACCENT)


def html_doc(pages, title="doc"):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{escape(title)}</title>'
            f'<style>{font_css()}{CSS}</style></head><body>{"".join(pages)}</body></html>')


COPY = f"© {YEAR} {STORE} · {BRAND} · For single-classroom use"


def foot(right):
    return f'<div class="foot"><span>{COPY}</span><span>{right}</span></div>'


def top(sub, tag, tagsub, ak=False, title=TITLE):
    return (f'<div class="top"><div class="h t">{escape(title)}<small>{sub}</small></div>'
            f'<div class="tag"><div class="lv{" ak" if ak else ""}">{tag}</div><div class="ln">{tagsub}</div></div></div>')


NAME = '<div class="name">Name<span></span>Date<span class="d"></span></div>'


def wm(on):
    return '<div class="wm">PREVIEW</div>' if on else ""


def svg(w, h, body, style="display:block"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}pt" height="{h}pt" viewBox="0 0 {w} {h}" style="{style}">{body}</svg>'


def text(x, y, s, size, weight=700, family="Oswald", anchor="middle", fill="#000", extra=""):
    family = f"'{family}'" if " " in family else family
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{escape(s)}</text>')


def page(sub, tag, tagsub, inner, n, watermark=False, name=False, ak=False, right=None, title=TITLE):
    r = f"Page {n}" if right is None else f"{right} · Page {n}"
    return (f'<section class="page">{wm(watermark)}{top(sub, tag, tagsub, ak=ak, title=title)}{NAME if name else ""}'
            f'<div class="main">{inner}</div>{foot(r)}</section>')


def fl(label, extra=""):
    return f'<div class="fl" {extra}><b>{label}</b><span></span></div>'


def circ(word, on=False):
    return f'<span class="circ{" on" if on else ""}">{word}</span>'


def checkbox(size=11, ticked=False):
    tick = (f'<path d="M{size * .2:.1f} {size * .52:.1f} L{size * .42:.1f} {size * .75:.1f} L{size * .82:.1f} {size * .25:.1f}" '
            f'fill="none" stroke="{ACCENT}" stroke-width="{size * .14:.1f}" stroke-linecap="round" stroke-linejoin="round"/>' if ticked else "")
    return (f'<svg width="{size}pt" height="{size}pt" viewBox="0 0 {size} {size}" style="display:inline-block;vertical-align:-2pt">'
            f'<rect x=".7" y=".7" width="{size - 1.4}" height="{size - 1.4}" rx="2" fill="#fff" stroke="#000" stroke-width="1.2"/>{tick}</svg>')





# ---------------------------------------------------------------- diagrams (drawn in code; house line style, no people, no instruments)
SW = 1.8                       # house line width


def svgv(vw, vh, body, w, h):
    """SVG with its own view box (vw x vh), scaled uniformly to fit inside w x h points."""
    sc = min(w / vw, h / vh)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{vw * sc:.1f}pt" height="{vh * sc:.1f}pt" viewBox="0 0 {vw} {vh}" '
            f'style="display:block;margin:0 auto">{body}</svg>')



def ln(x1, y1, x2, y2, w=SW, col="#000", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"{d}/>'


def path(d, w=SW, col="#000", fill="none", dash=None, extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{da} {extra}/>'


def rect(x, y, w, h, rx=3, fill="#fff", sw=SW, col="#000", extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'


def circle(cx, cy, r, fill="#fff", sw=SW, col="#000"):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'


def ellipse(cx, cy, rx, ry, fill="none", sw=SW, col="#000", dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{col}" stroke-width="{sw}"{da}/>'


def sound_arcs(cx, cy, radii, face=1, half=52, w=SW + .4, col=None):
    """Concentric sound arcs centred on (cx, cy) that open toward the right (face=1) or left (face=-1)."""
    col = col or ACCENT
    out = []
    for r in radii:
        a = math.radians(half)
        x1, y1 = cx + face * r * math.cos(a), cy - r * math.sin(a)
        x2, y2 = cx + face * r * math.cos(a), cy + r * math.sin(a)
        out.append(path(f"M{x1:.1f} {y1:.1f} A{r} {r} 0 0 {1 if face == 1 else 0} {x2:.1f} {y2:.1f}", w=w, col=col))
    return "".join(out)


def wiggle_d(x0, y0, width, amp, cycles, steps=60):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        pts.append((x0 + width * t, y0 - amp * math.sin(2 * math.pi * cycles * t)))
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def wiggle_svg(amp, spd, w=150, h=70):
    """A wiggle picture: bigger wiggles (amp 2) and more wiggles in the same box (spd 2)."""
    a = 9 if amp == 1 else 25
    cyc = 2 if spd == 1 else 5
    vw, vh = 150, 70
    body = (rect(2.5, 2.5, vw - 5, vh - 5, rx=6, sw=1.4, col="#777")
            + ln(8, vh / 2, vw - 8, vh / 2, w=.8, col="#bbb")
            + path(wiggle_d(10, vh / 2, vw - 20, a, cyc), w=2.6, col="#000"))
    return svgv(150, 70, body, w, h)


def ruler_ticks(x0, x1, ytop, n=16):
    out = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        out.append(ln(x, ytop, x, ytop + (6 if i % 4 == 0 else 3.5), w=.9))
    return "".join(out)


def ruler_desk_svg(state="still", w=300, h=124, hang=100):
    """Side view: a ruler pressed on a desk with its end hanging over the edge. state: still | flick."""
    dx0, dx1, dy = 14, 160, 78
    rx0, ry = 52, 68
    tip = dx1 + hang
    vw, vh = tip + 50, 112
    out = [rect(dx0, dy, dx1 - dx0, 26, rx=3)]
    if state == "flick":
        for ang in (-14, 14):
            out.append(f'<g transform="rotate({ang} {dx1} {ry + 5})"><rect x="{dx1}" y="{ry}" width="{hang}" height="10" rx="2" fill="none" '
                       f'stroke="{ACCENT}" stroke-width="2" stroke-dasharray="4 3"/></g>')
        out.append(sound_arcs(tip + 12, ry + 5, [10, 19, 28], face=1, half=48))
    out.append(rect(rx0, ry, tip - rx0, 10, rx=2, fill="#fff"))
    out.append(ruler_ticks(rx0 + 6, tip - 6, ry, 18))
    out.append(ln(96, 28, 96, 58, w=2.2, col=ACCENT))
    out.append(path("M89 51 L96 61 L103 51", w=2.2, col=ACCENT))
    out.append(text(dx0 + (dx1 - dx0) / 2 - 20, dy + 18, "desk", 12, 500, "Oswald", "middle", "#555", 'letter-spacing=".08em"'))
    out.append(text(96, 20, "press", 11, 500, "Oswald", "middle", ACCENT, 'letter-spacing=".06em"'))
    return svgv(vw, vh, "".join(out), w, h)


def band_box_svg(state="still", w=190, h=130):
    """Top view of an open box with a rubber band stretched across its opening."""
    out = [rect(40, 16, 110, 98, rx=6), rect(66, 30, 58, 70, rx=4, fill="#f2f2f2", sw=1.4)]
    out.append(path("M72 10 L72 118 Q72 124 95 124 Q118 124 118 118 L118 10 Q118 4 95 4 Q72 4 72 10 Z", w=2.6, col="#000"))
    if state == "pluck":
        out.append(path("M72 30 Q58 65 72 100", w=2, col=ACCENT, dash="4 3"))
        out.append(path("M72 30 Q86 65 72 100", w=2, col=ACCENT, dash="4 3"))
        out.append(path("M118 30 Q104 65 118 100", w=2, col=ACCENT, dash="4 3"))
        out.append(path("M118 30 Q132 65 118 100", w=2, col=ACCENT, dash="4 3"))
        out.append(sound_arcs(158, 65, [10, 19, 28], face=1, half=48))
    return svgv(190, 130, "".join(out), w, h)


def cup_svg(w=130, h=120, tickle=True):
    """Side view of a paper cup with small vibration marks beside it."""
    out = [path("M30 22 L90 22 L80 104 Q60 110 40 104 Z", w=SW, fill="#fff"), ellipse(60, 22, 30, 6, fill="#fff"),
           ellipse(60, 22, 24, 4, sw=1.2, col="#888")]
    if tickle:
        for dx in (-1, 1):
            xb = 60 + dx * 52
            out.append(path(f"M{xb:.1f} 46 q{dx * 5} 5 0 10 q{-dx * 5} 5 0 10 q{dx * 5} 5 0 10", w=2.2, col=ACCENT))
    return svgv(130, 120, "".join(out), w, h)


def tube_svg(w=250, h=110):
    """A cardboard tube lying on its side, a hum arriving at its end and a fingertip mark on the wall."""
    out = [path("M66 28 L180 28 L180 80 L66 80", w=SW, fill="#fff"), ellipse(66, 54, 11, 26, fill="#fff"),
           path("M180 28 A11 26 0 0 1 180 80", w=SW), ellipse(66, 54, 6, 17, sw=1.2, col="#888")]
    out.append(sound_arcs(46, 54, [10, 20, 30], face=-1, half=46))
    out.append(path("M118 14 q4 5 0 10 q-4 5 0 10", w=2.2, col=ACCENT))
    out.append(path("M128 14 q4 5 0 10 q-4 5 0 10", w=2.2, col=ACCENT))
    return svgv(250, 110, "".join(out), w, h)


def water_bowl_svg(w=230, h=120, ripples=True):
    out = [path("M20 44 Q20 108 110 108 Q200 108 200 44", w=SW, fill="#fff"), ellipse(110, 44, 90, 16, fill="#fff"),
           ellipse(110, 50, 74, 11, sw=1.2, col="#888")]
    if ripples:
        for rx, ry in ((14, 3), (28, 5.5), (42, 8)):
            out.append(ellipse(110, 50, rx, ry, sw=1.8, col=ACCENT))
    return svgv(230, 120, "".join(out), w, h)


def wrap_bowl_svg(state="still", w=270, h=140, show_arcs=True, vw=270, vh=140):
    """Side view of a bowl with plastic wrap stretched over it and bits on top. state: still | jump."""
    out = [path("M64 66 Q64 122 140 122 Q216 122 216 66", w=SW, fill="#fff"), ln(60, 66, 220, 66, w=3),
           ln(56, 62, 224, 62, w=1.2, col="#555")]
    xs = [88, 108, 126, 142, 160, 178, 196]
    if state == "still":
        for x in xs:
            out.append(circle(x, 58, 2.6, fill="#000", sw=1))
    else:
        ys = [48, 36, 50, 30, 44, 34, 52]
        for x, y in zip(xs, ys):
            out.append(circle(x, y, 2.6, fill="#000", sw=1))
            out.append(path(f"M{x} {y + 6} l0 4", w=1.4, col=ACCENT))
    if show_arcs:
        out.append(sound_arcs(26, 58, [10, 19, 28], face=1, half=50))
    return svgv(vw, vh, "".join(out), w, h)


def cause_arrow(w=36, h=18):
    return svgv(36, 18, ln(2, 9, 28, 9, w=2.6) + path("M22 3 L33 9 L22 15", w=2.6), w, h)


def glyph(word, w=80, h=76):
    """Small abstract picture for a word-wall card (no objects, people or instruments). View box 80 x 76."""
    vw, vh = 80, 76
    cy = vh / 2
    if word == "vibrate":
        body = path(wiggle_d(6, cy, vw - 12, 9, 3), w=2.6)
    elif word == "sound":
        body = sound_arcs(14, cy, [10, 20, 30], face=1, half=55, w=3)
    elif word == "loud":
        body = sound_arcs(10, cy, [10, 20, 30, 40], face=1, half=58, w=3.4)
    elif word == "quiet":
        body = sound_arcs(24, cy, [6, 12], face=1, half=55, w=2.4)
    elif word == "high":
        body = path(wiggle_d(6, cy, vw - 12, 7, 7, 90), w=2.6)
    elif word == "low":
        body = path(wiggle_d(6, cy, vw - 12, 12, 1.5, 70), w=2.6)
    elif word == "feel":
        body = path(wiggle_d(8, cy + 14, vw - 16, 3.5, 5), w=2, col=ACCENT) + rect(vw / 2 - 6, 14, 12, 24, rx=6, fill="#fff")
    else:                                              # hear: sound arcs arriving at a small closed circle
        body = sound_arcs(vw - 30, cy, [10, 20, 30], face=-1, half=55, w=3) + circle(vw - 14, cy, 6, fill="#000", sw=1)
    return svgv(vw, vh, body, w, h)


CSS_EXTRA = """
.main { padding-bottom: 8pt; }
.doc.tn2 p, .doc.tn2 li { font-size: 12.2pt; line-height: 1.36; margin-bottom: 5pt; }
.doc.tn2 h2 { font-size: 15pt; margin: 13pt 0 5pt; }
.doc.tn2 table.t { font-size: 11.2pt; } .doc.tn2 table.t td { padding: 4pt 6pt; }
.spt .steps li { font-size: 10.1pt; line-height: 1.27; margin-bottom: 5.5pt; }
.spt .steps .tx b.hd { font-size: 12pt; }
.spt .meta > div { font-size: 9.8pt; }
.spt .meta { margin: 6pt 0 0; }
.spt .box { padding: 5pt 9pt; }
.pa .trow { margin-bottom: 14pt; padding-bottom: 12pt; }
.spt .tip { font-size: 9.4pt !important; }
.big14 { font-size: 14pt; }
.how { font-size: 12.5pt; margin: 6pt 0 5pt; line-height: 1.3; }
.part2 { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 14pt; letter-spacing: .03em; margin: 11pt 0 5pt; }
.part2 span { color: ACCENT; }
.part2 small { font-family: 'Source Sans 3'; font-weight: 400; text-transform: none; font-size: 11pt; letter-spacing: 0; margin-left: 6pt; }
.tagc { display: inline-block; font-family: 'Oswald'; font-weight: 700; font-size: 8.5pt; letter-spacing: .08em; border-radius: 3pt; padding: 0 5pt 1pt; margin-left: 6pt; vertical-align: 1pt; }
.tagc.core { background: #000; color: #fff; }
.tagc.op { border: 1.2pt solid #000; }
.opt { margin: 0 0 7pt; font-size: 11pt; line-height: 1.3; display: flex; gap: 7pt; }
.cb { font-size: 11pt; margin: 0 0 5pt; line-height: 1.25; }
.ch2 { display: inline-flex; gap: 7pt; flex-wrap: wrap; vertical-align: middle; }
.oc { display: inline-block; font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .02em; padding: 1pt 11pt 3pt; border: 1.5pt solid #000; border-radius: 14pt; background: #fff; }
.oc.on { border-color: ACCENT; color: ACCENT; font-weight: 700; border-width: 2.2pt; }
.trow { display: flex; gap: 10pt; align-items: flex-start; margin: 0 0 10pt; border-bottom: .8pt solid #bbb; padding-bottom: 8pt; }
.trow:last-child { border-bottom: 0; }
.trow .tnum { flex: 0 0 24pt; height: 24pt; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 14pt; text-align: center; line-height: 24pt; margin-top: 1pt; }
.trow .tbd { flex: 1; min-width: 0; }
.trow .tq { font-size: 13.5pt; font-weight: 600; line-height: 1.22; margin: 0 0 5pt; }
.trow .tl { display: flex; align-items: flex-start; gap: 9pt; margin: 0 0 5pt; font-size: 12.5pt; }
.trow .tl b { flex: 0 0 62pt; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; font-size: 11pt; }
.diag { display: flex; justify-content: center; align-items: center; gap: 18pt; margin: 2pt 0 4pt; }
.diag figure { margin: 0; text-align: center; }
.diag figcaption { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; letter-spacing: .06em; font-size: 10.5pt; margin-top: 2pt; }
.drawbox { flex: 1; border: 1.4pt dashed #444; border-radius: 8pt; position: relative; min-height: 70pt; }
.drawbox span { position: absolute; left: 8pt; top: 4pt; font-family: 'Oswald'; font-weight: 500; font-size: 10pt; text-transform: uppercase; letter-spacing: .05em; }
.two { display: flex; gap: 12pt; }
.ln2 { border-bottom: 1pt solid #000; height: 24pt; }
.fl span { height: 16pt; }
.sortg { display: grid; grid-template-columns: 1fr 1fr; gap: 9pt 14pt; }
.sorti { border: 1.5pt solid #000; border-radius: 10pt; padding: 9pt 12pt; font-size: 14pt; font-weight: 600; line-height: 1.2; text-align: center; min-height: 46pt; display: flex; align-items: center; justify-content: center; }
.sorti.on { border-color: ACCENT; border-width: 2.6pt; color: ACCENT; }
.ans { font-family: 'Oswald'; font-weight: 700; color: ACCENT; }
.vstrip { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5pt 6pt; margin: 6pt 0 8pt; }
.vstrip div { border: 1.3pt solid #000; border-radius: 7pt; text-align: center; padding: 2pt 2pt 3pt; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; letter-spacing: .03em; position: relative; }
.vstrip div.new { background: #000; color: #fff; }
.vstrip div small { display: block; font-family: 'Source Sans 3'; font-weight: 400; text-transform: none; font-size: 8pt; letter-spacing: 0; }
.tix2 { display: flex; flex-direction: column; gap: 12pt; flex: 1; }
.tkt { border: 1.6pt dashed #000; border-radius: 10pt; padding: 8pt 14pt 8pt; flex: 1; display: flex; flex-direction: column; justify-content: space-between; }
.tkt .th { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 13pt; letter-spacing: .04em; }
.tkt .th span { background: ACCENT; color: #fff; border-radius: 3pt; padding: 0 6pt 1pt; margin-left: 6pt; font-size: 10pt; }
.tkt .qq { font-size: 13pt; line-height: 1.25; }
.tkt .nm { display: flex; gap: 5pt; align-items: flex-end; font-size: 11pt; }
.tkt .nm span { flex: 1; border-bottom: 1pt solid #000; height: 14pt; }
.cut { text-align: center; font-family: 'Oswald'; font-weight: 300; font-size: 9pt; letter-spacing: .3em; color: #555; }
table.t { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 4pt; }
table.t td, table.t th { border: 1pt solid #000; padding: 3pt 6pt; text-align: left; vertical-align: middle; }
table.t th { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 9.5pt; background: #000; color: #fff; letter-spacing: .04em; }
.meta { display: flex; gap: 10pt; margin: 8pt 0 2pt; }
.meta > div { flex: 1; border: 1.3pt solid #000; border-radius: 7pt; padding: 6pt 9pt; font-size: 10.5pt; line-height: 1.3; }
.meta b.k { display: block; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 10pt; letter-spacing: .05em; color: ACCENT; }
.meta ul { margin: 0; padding-left: 12pt; } .meta li { margin: 0 0 1pt; }
.steps { list-style: none; padding: 0; margin: 4pt 0 0; }
.steps li { display: flex; gap: 10pt; margin: 0 0 8pt; font-size: 10.9pt; line-height: 1.3; }
.steps .tm { flex: 0 0 46pt; text-align: center; }
.steps .tm b { display: block; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; border-radius: 4pt; padding: 2pt 0 3pt; }
.steps .tm span { display: block; font-family: 'Oswald'; font-weight: 300; font-size: 9.5pt; margin-top: 2pt; }
.steps .tx b.hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12.5pt; letter-spacing: .02em; }
.say { font-style: italic; }
.box { border: 1.4pt solid #000; border-radius: 8pt; padding: 7pt 10pt; }
.box.tip { border-color: ACCENT; }
.kvg { display: grid; grid-template-columns: repeat(var(--kc, 2), 1fr); gap: 2pt 14pt; margin: 0 0 4pt; }
.kv { font-size: 9.6pt; padding: 1.5pt 0; border-bottom: .6pt solid #bbb; line-height: 1.25; }
.kv b { font-family: 'Oswald'; font-weight: 700; margin-right: 4pt; }
.kv span { font-weight: 600; color: ACCENT; }
.keyh { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 12pt; margin: 6pt 0 2pt; letter-spacing: .03em; }
.keyh span { color: ACCENT; }
.wall { display: grid; grid-template-columns: 1fr 1fr; gap: 8pt 10pt; flex: 1; margin-top: 6pt; grid-auto-rows: 1fr; }
.wcard { border: 1.8pt solid #000; border-radius: 12pt; padding: 6pt 12pt 6pt; display: flex; align-items: center; gap: 12pt; }
.wcard .wt { flex: 1; } .wcard .ww { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30pt; line-height: 1; letter-spacing: .02em; }
.wcard .wd { font-size: 12pt; line-height: 1.2; margin-top: 3pt; }
.wcard .wg { flex: 0 0 auto; }
.stc { border: 2pt solid #000; border-radius: 14pt; padding: 8pt 14pt 8pt; display: flex; gap: 12pt; align-items: center; flex: 1; }
.stc .sl { flex: 0 0 60pt; height: 60pt; border-radius: 50%; background: ACCENT; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 38pt; text-align: center; line-height: 56pt; }
.stc .sb { flex: 1; } .stc .sn { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 20pt; letter-spacing: .03em; line-height: 1; margin-bottom: 5pt; }
.stc ol { margin: 0; padding-left: 18pt; } .stc li { font-size: 13.5pt; line-height: 1.22; margin: 0 0 3pt; }
.stc .sd { flex: 0 0 auto; }
.stp { display: flex; flex-direction: column; gap: 9pt; flex: 1; margin-top: 4pt; }
.rubr td.c { text-align: center; }
.lines5 .ln2 { height: 27pt; }
.cover .panel2 { width: 7.3in; background: ACCENT; border-radius: 14pt; padding: 0.26in 0.3in; display: flex; gap: 0.3in; align-items: center; }
.cover .panel2 .card { background: #fff; border-radius: 10pt; width: 3.9in; height: 3.9in; padding: 0.08in; display: flex; }
.cover .panel2 .chp { flex: 1; display: flex; flex-direction: column; gap: 7pt; }
.cover .panel2 .chp div { background: #fff; border: 1.6pt solid #000; border-radius: 16pt; font-family: 'Oswald'; font-weight: 700; font-size: 11pt; letter-spacing: .03em; padding: 3pt 8pt 4pt; white-space: nowrap; text-transform: uppercase; }
.cover .panel2 .chp div i { font-style: normal; display: inline-block; background: #000; color: #fff; border-radius: 50%; width: 16pt; height: 16pt; text-align: center; line-height: 16pt; font-size: 10pt; margin-right: 5pt; }
.cover .store { font-family: 'Oswald'; font-weight: 500; font-size: 13pt; letter-spacing: .32em; text-transform: uppercase; }
.sc2 { display: flex; gap: 14pt; align-items: center; margin: 0 0 8pt; }
.sc2 .num { flex: 0 0 24pt; height: 24pt; border-radius: 50%; background: #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 14pt; text-align: center; line-height: 24pt; }
.pair { display: flex; align-items: center; gap: 12pt; margin: 0 0 11pt; font-size: 14pt; }
.pair .pl { flex: 0 0 150pt; font-weight: 600; } .pair .pm { flex: 0 0 74pt; border-bottom: 1.2pt solid #000; height: 20pt; } .pair .pr { flex: 1; }
.drawlbl { font-family: 'Oswald'; font-weight: 500; text-transform: uppercase; font-size: 10.5pt; letter-spacing: .05em; }
.bigtxt p, .bigtxt li { font-size: 12.4pt; line-height: 1.42; margin: 0 0 5pt; }
.doc h2 { margin: 9pt 0 3pt; }
""".replace("ACCENT", ACCENT)
CSS = CSS + CSS_EXTRA


# ---------------------------------------------------------------- watermark placement (measured per page so it never covers an answer box)
WMPOS = {}
WM_STATE = [None]


def wm(on):
    if not on:
        return ""
    x, y, size = WM_STATE[0] or (50, 50, 110)
    return (f'<div class="wm" style="left:{x}%;top:{y}%;font-size:{size}pt">PREVIEW</div>')


# ---------------------------------------------------------------- page plan
PLAN = ["cover", "notes", "overview", "say", "mats", "listen", "wall",
        "l1t", "l1a", "l1b", "l1x", "l2t", "l2c", "l2a", "l2b", "l2x", "l3t", "l3a", "l3b", "l3x",
        "l4t", "l4a", "l4b", "l4x", "l5t", "l5a", "l5b", "l5x",
        "as1", "as2", "jour", "key1", "key2", "terms"]
IX = {k: i + 1 for i, k in enumerate(PLAN)}
TOTAL = len(PLAN)
PAGE_NAMES = {"l1t": "Lesson 1 teacher script", "l1a": "Lesson 1 · I think, I found", "l2c": "Lesson 2 station cards", "l2a": "Lesson 2 · I think, I found",
              "l3b": "Lesson 3 · cause chain", "l4b": "Lesson 4 · wiggle pictures", "l5b": "Lesson 5 · music and vibration",
              "wall": "Vocabulary word wall", "as1": "Unit assessment", "jour": "Science journal", "overview": "Unit overview",
              "say": "What to say", "mats": "Materials and prep", "l4x": "Lesson 4 exit ticket", "listen": "Listening guide", "l2t": "Lesson 2 teacher script",
              "l3t": "Lesson 3 teacher script", "l4t": "Lesson 4 teacher script", "l5t": "Lesson 5 teacher script", "l3a": "Lesson 3 · I think, I found",
              "l4a": "Lesson 4 · I think, I found", "l5a": "Lesson 5 · I think, I found", "l1b": "Lesson 1 · sort it", "l2b": "Lesson 2 · my evidence"}


def pg(k):
    return f"page {IX[k]}"


def fill_pages(t):
    return re.sub(r"PG:(\w+)", lambda m: pg(m.group(1)), t)


def prange(a, b):
    return f"{IX[a]}–{IX[b]}"


def pcls(h, c):
    return h.replace('<section class="page"', f'<section class="page {c}"', 1)


CB = checkbox(16)


def oc(t, on=False):
    return f'<span class="oc{" on" if on else ""} ab">{escape(t)}</span>'


def ocs(opts, on=None):
    return '<span class="ch2">' + "".join(oc(o, on == i) for i, o in enumerate(opts)) + "</span>"


def blank(w=90, h=16):
    return f'<span class="ab" style="display:inline-block;width:{w}pt;border-bottom:1.2pt solid #000;height:{h}pt;vertical-align:bottom"></span>'


def lines(k, h=24):
    return "".join(f'<div class="ln2 ab" style="height:{h}pt"></div>' for _ in range(k))


def fl(label, extra=""):
    return f'<div class="fl" {extra}><b>{label}</b><span class="ab"></span></div>'


def drawbox(label, h=110, extra=""):
    return f'<div class="drawbox ab" style="min-height:{h}pt;{extra}"><span>{label}</span></div>'


def lpage(L, sub, tagsub, inner, n, watermark=False, name=False, cls=""):
    h = page(f"Lesson {L} · {LNAME[L]} · {sub}", f"LESSON {L}", tagsub, inner, n, watermark, name=name,
             right=f"Answers on {pg('key1' if L <= 3 else 'key2')}" if name else None)
    return pcls(h, cls) if cls else h


# ---------------------------------------------------------------- front pages
def cover_page():
    chips = "".join(f'<div><i>{k}</i>{LNAME[k]}</div>' for k in range(1, 6))
    return (f'<section class="page cover"><div class="store">{BRAND}</div>'
            f'<div class="panel2"><div class="card"><img src="../art/hero.png" style="width:100%;height:100%;display:block;object-fit:contain"></div>'
            f'<div class="chp">{chips}</div></div>'
            f'<div class="ctitle"><div class="a" style="font-size:30pt">GRADE 1 UNIT · NGSS 1-PS4-1</div>'
            f'<div class="b" style="font-size:66pt">SCIENCE OF SOUND</div><div class="a" style="font-size:25pt;margin-top:2pt">WITH MUSIC</div>'
            f'<div class="c">5 hands-on lessons · no music training needed · no instruments needed</div></div>'
            f'<div class="cband">Grade 1 <em>·</em> 5 lessons <em>·</em> {TOTAL} pages <em>·</em> keys included</div></section>')


def lesson_rows():
    rows = []
    for L in range(1, 6):
        rows.append(f"<tr><td><b>{L}. {LNAME[L]}</b></td><td style='white-space:nowrap'>{MIN_SHORT[L]} / {MIN_FULL[L]} min</td>"
                    f"<td style='white-space:nowrap'>{prange(f'l{L}t', f'l{L}x')}</td><td>{LBIG[L]}</td></tr>")
    return "".join(rows)


def notes_page(n):
    parts = [("Cover, teacher notes, unit overview", "cover", "overview", "the standard, the practice and the plan"),
             ("What to say and Materials and prep", "say", "mats", "plain words for a teacher with no music training; shopping and prep list"),
             ("Listening guide and word wall", "listen", "wall", "the named compositions and how to find recordings; 8 vocabulary cards"),
             ("Lesson 1 · Sound Is a Vibration", "l1t", "l1x", "script, 2 student pages, vocabulary strip and exit tickets"),
             ("Lesson 2 · Vibrations Make Sound", "l2t", "l2x", "script, station cards, 2 student pages, exit tickets"),
             ("Lesson 3 · Sound Makes Things Vibrate", "l3t", "l3x", "script, 2 student pages, exit tickets"),
             ("Lesson 4 · Loud and Quiet, High and Low", "l4t", "l4x", "script, 2 student pages, exit tickets"),
             ("Lesson 5 · Listening to Music", "l5t", "l5x", "script, 2 student pages, exit tickets"),
             ("Unit assessment and science journal", "as1", "jour", "two assessment pages and a journal page"),
             ("Answer keys and terms of use", "key1", "terms", "all keys computed from the same data as the pages")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{prange(f, l)}</td><td>{u}</td></tr>" for a, f, l, u in parts)
    return (f'<section class="page doc tn"><div class="rule"><h1>Teacher Notes</h1>'
            f'<div class="l" style="font-size:13pt">Science of Sound with Music · Grade 1 · 5 lessons · {TOTAL} pages</div></div>'
            f'<div class="cols"><div>'
            f'<h2>What it is</h2><p>A short science unit about vibration and sound, with music as the listening context. Students feel and see that '
            f'vibrating things make sound, that sound can make other things vibrate, and how big and fast vibrations link to loud, quiet, high and low. '
            f'You do not need music training, instruments, singing or an ear for pitch. You need a ruler, a few rubber bands and cups, '
            f'and a way to play short public-domain recordings in Lesson 5.</p>'
            f'<h2>How to use it</h2><ol>'
            f'<li>Read “What to say” ({pg("say")}) and gather materials from the prep page ({pg("mats")}). Allow about 15 minutes.</li>'
            f'<li>Find recordings for Lesson 5 using the listening guide ({pg("listen")}) before the day you teach it.</li>'
            f'<li>Teach one lesson at a time. Each script lists minutes for every step. Do the CORE steps for a short lesson or all steps for a full one.</li>'
            f'<li>Copy the student pages and cut the exit tickets apart. Put the word wall ({pg("wall")}) on the board.</li>'
            f'<li>Use the unit assessment ({pg("as1")}, {pg("as2")}) at the end. Answer keys are on {pg("key1")} and {pg("key2")}.</li></ol>'
            f'<h2>Pacing</h2><p>Five days, one lesson a day, or spread over two weeks. Each lesson takes 20 to 30 minutes.</p>'
            f'<table class="t"><tr><th>Lesson</th><th>Short / full</th><th>Pages</th><th>Big question</th></tr>{lesson_rows()}</table>'
            f'</div><div>'
            f'<h2>What’s inside</h2><table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
            f'<h2>Good to know</h2><ul><li>No audio, video or copyrighted material is included. Lesson 5 names public-domain compositions only; you choose a '
            f'public-domain or CC0 recording (see {pg("listen")}).</li>'
            f'<li>No instruments are used. The “instruments” are a ruler, rubber bands, cups, a tube and a bowl.</li>'
            f'<li>All items are ordinary classroom or kitchen items. Safety notes are on every script and on {pg("mats")}.</li>'
            f'<li>Lesson 4 goes one step past the standard to link vibration size and speed with loud, quiet, high and low. It uses no unit words.</li>'
            f'<li>Prints well in black and white. Every sheet uses words, circles and boxes.</li>'
            f'<li>Evergreen: nothing is tied to a month or season.</li></ul>'
            f'</div></div><div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def overview_page(n):
    can = ["I can say that a vibrating thing can make a sound.", "I can show that a sound can make something else vibrate.",
           "I can plan a simple test and tell what I found.", "I can use loud, quiet, high and low to tell about a sound."]
    cans = "".join(f"<li>{c}</li>" for c in can)
    return (f'<section class="page doc tn tn2"><div class="rule"><h1>Unit Overview</h1>'
            f'<div class="l" style="font-size:13pt">Vibration and sound · aligned to NGSS 1-PS4-1</div></div>'
            f'<h2>The performance expectation (in plain words)</h2>'
            f'<div class="box"><p style="margin:0"><b>1-PS4-1.</b> Students plan and carry out simple investigations that give evidence that vibrating materials can '
            f'make sound, and that sound can make materials vibrate.</p></div>'
            f'<div class="cols"><div><h2>Science and engineering practice</h2><p><b>Planning and Carrying Out Investigations.</b> Students make a prediction, '
            f'run a simple test with classroom items, and record what they saw, felt and heard (“I think… I found…”).</p>'
            f'<h2>Disciplinary core idea</h2><p><b>PS4.A Wave Properties.</b> Sound can make matter vibrate, and vibrating matter can make sound.</p>'
            f'<h2>Crosscutting concept</h2><p><b>Cause and Effect.</b> Plucking a band causes it to vibrate, and the vibration causes sound. Sound causes a bowl’s wrap to shake.</p></div>'
            f'<div><h2>Evidence students give</h2><ul><li>Things that make sound are vibrating (they see a wiggle or feel a shake).</li>'
            f'<li>When the vibration stops, the sound stops.</li><li>A sound can make a cup, a wrap or a speaker’s case vibrate.</li>'
            f'<li>They say what they predicted and what they found.</li></ul>'
            f'<h2>“I can” statements</h2><ul>{cans}</ul></div></div>'
            f'<h2>Vocabulary</h2><p>vibrate · sound · loud · quiet · high · low · feel · hear (word wall on {pg("wall")}; a vocabulary strip is on every exit-ticket page)</p>'
            f'<h2>Unit at a glance</h2><table class="t"><tr><th>Lesson</th><th>Short / full</th><th>Pages</th><th>Big question</th></tr>{lesson_rows()}</table>'
            f'<p class="small">Lessons 1 to 3 build the standard. Lesson 4 is an extension and Lesson 5 puts it all into listening. This unit is aligned to NGSS 1-PS4-1; '
            f'see the terms page ({pg("terms")}) for the NGSS notice.</p>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def say_page(n):
    gl = "".join(f"<tr><td><b>{w}</b></td><td>{d}</td></tr>" for w, d in VOCAB)
    return (f'<section class="page doc tn tn2"><div class="rule"><h1>What to Say</h1>'
            f'<div class="l" style="font-size:13pt">For a teacher with no music training</div></div>'
            f'<p>You do not need to sing, read music or play anything. Science words are enough. Say these things and you are right.</p>'
            f'<div class="cols"><div><h2>Eight words, in plain words</h2><table class="t"><tr><th>Word</th><th>Say</th></tr>{gl}</table>'
            f'<h2>Four true sentences</h2><ul><li><b>Sound is made when something vibrates.</b></li>'
            f'<li><b>When the vibration stops, the sound stops.</b></li>'
            f'<li><b>A sound can make other things vibrate.</b></li>'
            f'<li><b>Bigger vibrations make a louder sound. Faster vibrations make a higher sound.</b></li></ul></div>'
            f'<div><h2>If a student asks…</h2>'
            f'<p><b>“Why does the sound stop when I touch it?”</b> Touching stops the shaking, and no shaking means no sound.</p>'
            f'<p><b>“How does the sound get to my ears?”</b> The shaking pushes on the air around it. The moving air carries the shaking to your ears.</p>'
            f'<p><b>“What is high and low?”</b> High is a thin, squeaky sound. Low is a deep, rumbly one. It does not mean up or down in the room.</p>'
            f'<p><b>“Is a loud sound a fast sound?”</b> No. Loud is a big vibration. High is a fast vibration. They are different.</p>'
            f'<h2>If nothing happens</h2><p>Say: “That is a finding. Let us look closer.” Try again with a tighter band, a harder (not rough) flick or a lower hum. '
            f'A test that does not work the first time is still science.</p></div></div>'
            f'<h2>Good words to use in every lesson</h2><p>“I think… I found… I saw… I felt… I heard… What is your evidence?”</p>'
            f'<h2>Sentence frames to post</h2><div class="box"><p style="margin:0"><b>I think…</b> &nbsp; <b>I found…</b> &nbsp; <b>I know because I saw / felt / heard…</b></p></div>'
            f'<h2>A 30-second science talk (read it aloud)</h2><p>“When something shakes back and forth very fast, we say it vibrates. A vibrating thing can make a sound. '
            f'The sound can make other things shake too. A big shake makes a loud sound. A fast shake makes a high sound.”</p>'
            f'<h2>Please avoid</h2><ul><li>Unit words like frequency or amplitude. “Bigger and smaller”, “faster and slower” are right for grade 1.</li>'
            f'<li>Saying that a quiet sound has no vibration. It has a small one.</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def mats_page(n):
    rows = "".join(f"<tr><td style='white-space:nowrap'>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in MATS)
    return (f'<section class="page doc tn tn2"><div class="rule"><h1>Materials and Prep</h1>'
            f'<div class="l" style="font-size:13pt">Everything is a classroom or kitchen item · for a class of about 24 in 4 groups</div></div>'
            f'<table class="t"><tr><th>Lesson</th><th>Item</th><th>How many</th><th>Where to find it</th></tr>{rows}</table>'
            f'<div class="cols"><div><h2>Prep (about 15 minutes)</h2><ul>'
            f'<li>Copy the student pages for each lesson, and cut the exit tickets apart.</li>'
            f'<li>Cut a paper towel tube in half to make two or three short tubes.</li>'
            f'<li>Test the rubber band and cup, the ruler overhang and the bowl of water yourself once.</li>'
            f'<li>Stretch plastic wrap tightly over the large bowl just before Lesson 3. Wrap that sags will not work.</li>'
            f'<li>Choose and preview the recordings for Lesson 5 ({pg("listen")}).</li></ul>'
            f'<h2>Safe-item notes</h2><ul><li>Use a metal or plastic bowl for the water, never glass.</li>'
            f'<li>Use plastic or wood rulers with a flat edge.</li><li>Rice, salt and paper bits are for testing only, not for eating.</li></ul></div>'
            f'<div><h2>Safety</h2><ul><li>Rubber bands stay low on the table and never point at a face. Use latex-free bands if anyone has a latex allergy.</li>'
            f'<li>Students hum near tubes and cups. They never put a shared tube or cup to their mouths.</li>'
            f'<li>Wipe up water at once so no one slips.</li><li>Sweep up rice and paper bits right away.</li>'
            f'<li>Keep any speaker and any recording at a comfortable volume. Never hold an ear against a speaker.</li>'
            f'<li>Check food allergies before using rice, salt or sugar. Paper bits work just as well.</li></ul></div></div>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def listen_page(n):
    rows = ""
    for d in LISTEN:
        rows += (f"<tr><td><b>{d['piece']}</b><br><span class='small'>from {d['work']}</span></td><td>{d['composer']}<br><span class='small'>{d['year']}</span></td>"
                 f"<td>{d['use']}</td><td>{d['find']}</td></tr>")
    return (f'<section class="page doc tn tn2"><div class="rule"><h1>Listening Guide</h1>'
            f'<div class="l" style="font-size:13pt">Lesson 5 · public-domain compositions · no audio is included</div></div>'
            f'<p>This unit names three compositions. You choose the recording. <b>No audio, video or copyrighted material is in this resource.</b></p>'
            f'<table class="t"><tr><th>Piece</th><th>Composer</th><th>Play</th><th>Listen for</th></tr>{rows}</table>'
            f'<div class="cols"><div><h2>Finding a recording</h2><ul>'
            f'<li>Search for the piece’s name together with “public domain” or “CC0”. Musopen and the Internet Archive list many recordings with their licenses; '
            f'the IMSLP site links to scores and to some recordings.</li>'
            f'<li><b>Check each recording’s own license.</b> The compositions are in the public domain, but a recording of them can have its own copyright. '
            f'Use one that clearly says public domain, CC0 or another license that lets you play it in class.</li>'
            f'<li>Play only a short part. A school or district may have its own rules about media in class: follow them.</li></ul></div>'
            f'<div><h2>Before you play</h2><ul><li>Preview each recording for sudden loud parts and set the volume to comfortable.</li>'
            f'<li>Recordings differ in speed and loudness. If yours sounds different from the listening guide, accept any answer a student can explain.</li>'
            f'<li>Other public-domain choices if you prefer: Mozart, “Eine kleine Nachtmusik”, first movement (1787, lively and fast).</li>'
            f'<li>Students never need to name instruments, read music or know the composer. The names are for you.</li></ul></div></div>'
            f'<h2>A simple listening routine</h2><ol><li>Say what you will listen for (loud or quiet, fast or slow).</li><li>Students predict on the student page.</li>'
            f'<li>Play the excerpt once with eyes closed or looking down.</li><li>Students circle what they found.</li>'
            f'<li>Ask: “What do you think is vibrating to make this sound?” Any sensible answer is welcome.</li></ol>'
            f'<h2>Questions to ask about any piece</h2><ul><li>Is it loud or quiet? Does it stay the same or change?</li><li>Is it fast or slow? Does it speed up?</li>'
            f'<li>Which parts have bigger vibrations? Which have faster vibrations?</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


def wall_page(n, watermark=False):
    cards = "".join(f'<div class="wcard"><div class="wt"><div class="ww">{w}</div><div class="wd">{d}</div></div><div class="wg">{glyph(w, 90, 60)}</div></div>'
                    for w, d in VOCAB)
    inner = (f'<div class="how">Cut out the cards. Put them on the board or word wall. Say each word and its meaning with your class.</div>'
             f'<div class="wall">{cards}</div>')
    return page("Vocabulary word wall", "WORD WALL", "8 words", inner, n, watermark)


# ---------------------------------------------------------------- lesson scripts
LTIPS = {2: "<b>Water bowl tip.</b> The ripples are tiny. Dim the lights or shine a lamp across the water, and tap the side of the bowl once, gently. "
            "If students see none, that is still a finding: ask how we could look more closely.",
         3: "<b>If the rice does not move:</b> stretch the wrap tighter, use lighter bits (torn paper, or a little salt or sugar), come closer and use a lower, louder “aaah”. "
            "A pot lid tapped beside the bowl often helps. Results depend on the room.",
         5: "<b>Recording tip.</b> Cue each recording to the start and know where to stop. Keep the volume comfortable. If a student wants a replay, say yes: "
            "careful listening is the work."}


def script_page(L, n, watermark=False):
    steps = "".join(
        f'<li><div class="tm"><b>{m} min</b><span>Step {i + 1}</span></div><div class="tx"><b class="hd">{escape(h)}</b>'
        f'<span class="tagc {"core" if core else "op"}">{"CORE" if core else "OPTIONAL"}</span><br>{fill_pages(t)}</div></li>'
        for i, (m, core, h, t) in enumerate(STEPS[L]))
    need = "".join(f"<li>{fill_pages(x)}</li>" for x in LNEED[L])
    tip = f'<div class="box tip" style="font-size:10pt;margin:0 0 6pt">{LTIPS[L]}</div>' if L in LTIPS else ""
    inner = (f'<div class="box" style="margin-top:7pt;font-size:11pt;line-height:1.3"><b class="ans" style="font-size:10pt;letter-spacing:.05em">BIG QUESTION</b> {LBIG[L]}<br>'
             f'<b class="ans" style="font-size:10pt;letter-spacing:.05em">GOAL</b> {LGOAL[L]}</div>'
             f'<div class="meta"><div><b class="k">You need</b><ul>{need}</ul></div><div style="flex:0 0 2.35in"><b class="k">Safety</b>{LSAFE[L]}'
             f'<br><b class="k" style="margin-top:4pt">Student pages</b>{pg(f"l{L}a")}, {pg(f"l{L}b")}{", station cards " + pg("l2c") if L == 2 else ""}</div></div>'
             f'<div class="part2" style="margin-top:7pt">Step by step<span> ·</span><small>Italic lines are words you can say.</small></div>'
             f'<ol class="steps">{steps}</ol>{tip}'
             f'<div class="box" style="margin-top:auto;font-size:10.8pt"><b>Short lesson?</b> Do the CORE steps only: <b>{MIN_SHORT[L]} minutes</b>. '
             f'<b>Full lesson?</b> Do every step: <b>{MIN_FULL[L]} minutes</b>. Answers are on {pg("key1" if L <= 3 else "key2")}.</div>')
    return pcls(lpage(L, "teacher script", "Teacher script", inner, n, watermark), "spt")


# ---------------------------------------------------------------- student pages A: I think ... I found ...
def diagrams_a(L):
    if L == 1:
        return (f'<div class="diag"><figure>{ruler_desk_svg("still", 250, 104, 90)}<figcaption>Before</figcaption></figure>'
                f'<figure>{ruler_desk_svg("flick", 250, 104, 90)}<figcaption>After the flick</figcaption></figure></div>')
    if L == 3:
        return (f'<div class="diag"><figure>{wrap_bowl_svg("still", 240, 124, False)}<figcaption>Before</figcaption></figure>'
                f'<figure>{wrap_bowl_svg("jump", 240, 124, True)}<figcaption>After the sound</figcaption></figure></div>')
    if L == 4:
        return (f'<div class="diag"><figure>{ruler_desk_svg("flick", 255, 104, 100)}<figcaption>Long part hangs over</figcaption></figure>'
                f'<figure>{ruler_desk_svg("flick", 255, 104, 44)}<figcaption>Short part hangs over</figcaption></figure></div>')
    if L == 5:
        chips = "".join(f'<div class="oc" style="display:flex;gap:7pt;align-items:center;padding:3pt 12pt 4pt">{glyph(g, 40, 32)}{escape(t)}</div>'
                        for g, t in (("quiet", "“Aquarium”"), ("loud", "“Mountain King”")))
        return f'<div class="diag">{chips}</div>'
    return ""


def thumbs_l2():
    return [band_box_svg("pluck", 120, 84), ruler_desk_svg("flick", 150, 70, 60), tube_svg(150, 66), water_bowl_svg(130, 68, True)]


def test_rows(L, thumbs=None):
    out = []
    for i, (stem, think, found, ans) in enumerate(TESTS[L]):
        th = f'<div style="flex:0 0 auto;align-self:center">{thumbs[i]}</div>' if thumbs else ""
        out.append(f'<div class="trow"><div class="tnum">{i + 1}</div><div class="tbd"><div class="tq">{stem}</div>'
                   f'<div class="tl"><b>I think</b>{ocs(think)}</div><div class="tl"><b>I found</b>{ocs(found)}</div></div>{th}</div>')
    return "".join(out)


def page_a(L, n, watermark=False):
    how = {1: "Your teacher reads each line. Circle what you think. Then do the test and circle what you found.",
           2: "Visit each station. Circle what you think. Then test it and circle what you found.",
           3: "Your teacher reads each line. Circle what you think. Then watch and circle what you found.",
           4: "Your teacher reads each line. Circle what you think. Then do the test and circle what you found.",
           5: "Your teacher reads each line. Circle what you think. Then listen and circle what you found."}[L]
    inner = (f'<div class="how">{how}</div>{diagrams_a(L)}'
             f'<div class="part2">I think… I found…<span> ·</span></div>{test_rows(L, thumbs_l2() if L == 2 else None)}')
    if L in (1, 3, 5):
        inner += f'<div class="part2">Draw what you {"heard" if L == 5 else "saw"}<span> ·</span></div>{drawbox("My drawing", 30, "flex:1")}'
    if L == 4:
        inner += f'<div class="part2">Draw it<span> ·</span></div>{drawbox("A big wiggle and a small wiggle", 30, "flex:1")}'
    return lpage(L, "student page", "I think… I found…", inner, n, watermark, name=True, cls="pa")


# ---------------------------------------------------------------- station cards (lesson 2)
def station_cards(n, watermark=False):
    cards = ""
    svgs = {"A": band_box_svg("pluck", 150, 100), "B": ruler_desk_svg("flick", 170, 80, 64), "C": tube_svg(170, 76), "D": water_bowl_svg(150, 82, True)}
    for k, name, _ in L2_STATIONS:
        st = "".join(f"<li>{s}</li>" for s in L2_STEPS[k])
        cards += (f'<div class="stc"><div class="sl">{k}</div><div class="sb"><div class="sn">{name}</div><ol>{st}</ol></div>'
                  f'<div class="sd">{svgs[k]}</div></div>')
    inner = f'<div class="how">Cut apart. Put one card at each station. Three minutes at each one.</div><div class="stp">{cards}</div>'
    return lpage(2, "station cards", "Station cards", inner, n, watermark)


# ---------------------------------------------------------------- student pages B
def labelled_bowl():
    """Wrap bowl with lettered leader lines: a = the sound, b = the wrap, c = the rice."""
    base = wrap_bowl_svg("still", 300, 150, True, 300, 150)[:-6]                      # strip </svg>
    letters = {"a": (28, 20), "b": (262, 98), "c": (140, 14)}
    extra = (ln(28, 30, 28, 44, w=1.4) + ln(255, 91, 232, 68, w=1.4) + ln(140, 24, 140, 49, w=1.4))
    for l, (x, y) in letters.items():
        extra += circle(x, y, 9, fill="#fff", sw=1.5) + text(x, y + 4.6, l, 13, 700, "Oswald", "middle", "#000")
    return base + extra + "</svg>"


def page_b(L, n, watermark=False):
    if L == 1:
        items = "".join(f'<div class="sorti ab">{escape(t[0].upper() + t[1:])}</div>' for t, _ in L1_SORT)
        inner = (f'<div class="how">Circle the things that vibrate and make a sound.</div><div class="sortg">{items}</div>'
                 f'<div class="part2">Finish the sentence<span> ·</span></div>'
                 f'<div style="font-size:16pt;display:flex;gap:10pt;align-items:center;flex-wrap:wrap">{L1_FILL[0]} {ocs(L1_FILL[2])}.</div>'
                 f'<div class="part2">Draw it<span> ·</span></div>{drawbox("A vibrating ruler end", 90, "flex:1")}')
        return lpage(L, "sort it", "Sort and finish", inner, n, watermark, name=True)
    if L == 2:
        rows = "".join(f'<tr><td><b>{k}</b> · {nm}</td>' + "".join(f'<td class="c ab">{CB}</td>' for _ in SENSES) + "</tr>" for k, nm, _ in L2_STATIONS)
        inner = (f'<div class="how">Tick how you know each one vibrates. You can tick more than one.</div>'
                 f'<table class="t rubr"><tr><th>Station</th>' + "".join(f"<th>I {s}</th>" for s in SENSES) + f'</tr>{rows}</table>'
                 f'<div class="part2">My evidence sentence<span> ·</span></div>'
                 f'<div style="font-size:15pt;line-height:2.1">I know the {ocs(L2_FRAMES[0][1])}<br>vibrates because I {ocs(L2_FRAMES[1][1])} it.</div>'
                 f'<div class="part2">Draw it<span> ·</span></div>{drawbox("What I saw or felt", 90, "flex:1")}')
        return lpage(L, "my evidence", "Evidence", inner, n, watermark, name=True)
    if L == 3:
        chain = ""
        for k, (num, who, opt) in enumerate(L3_CHAIN):
            cell = f'<div class="box" style="flex:1;text-align:center;padding:8pt 6pt"><div class="tnum" style="margin:0 auto 4pt;width:22pt;height:22pt;border-radius:50%;background:#000;color:#fff;font-family:Oswald;font-weight:700;line-height:22pt">{num}</div>'
            cell += f'<div style="font-size:14pt;font-weight:600">{who}</div>' + (f'<div style="margin-top:5pt">{ocs(opt[1])}</div>' if opt else '<div style="font-size:12pt;margin-top:5pt">hums near the bowl</div>') + "</div>"
            chain += cell + (f'<div style="align-self:center">{cause_arrow()}</div>' if k < 2 else "")
        bank = " ".join(oc(w) for w in L3_LABEL_SHOWN)
        lab = "".join(f'<div style="font-size:15pt;margin:0 0 9pt"><b style="font-family:Oswald;font-size:16pt">{l}</b> = {blank(90, 17)}</div>' for _, l in L3_LABELS)
        inner = (f'<div class="how">Finish the cause chain. Circle the words.</div><div style="display:flex;gap:6pt;align-items:stretch">{chain}</div>'
                 f'<div class="part2">Label the picture<span> ·</span><small>Write the word that goes with each letter.</small></div>'
                 f'<div style="display:flex;gap:18pt;align-items:center"><div style="flex:0 0 auto">{labelled_bowl()}</div><div style="flex:1">{lab}</div></div>'
                 f'<div style="margin:6pt 0 0;font-size:13pt"><b>Word bank</b> {bank}</div>'
                 f'<div class="part2">Finish the sentence<span> ·</span></div>'
                 f'<div style="font-size:16pt">Sound can make things {ocs(["vibrate", "stay still"])}.</div>'
                 f'<div class="part2">Draw it<span> ·</span></div>{drawbox("What the sound did", 60, "flex:1")}')
        return lpage(L, "cause chain", "Cause and effect", inner, n, watermark, name=True)
    if L == 4:
        pics = "".join(f'<div style="text-align:center"><div class="drawlbl" style="font-size:16pt;font-weight:700">{k}</div>{wiggle_svg(*WIGGLES[k], 190, 78)}</div>' for k in "ABCD")
        cards = "".join(f'<div class="pair"><span class="pl">{SOUND_CARDS[i][0]}</span><span class="pm ab"></span><span class="pr"></span></div>' for i in SOUND_SHOWN)
        sts = "".join(f'<div style="font-size:14.5pt;margin:0 0 9pt">{a} {ocs(opts)} {z}</div>' for a, _, opts, z in L4_STATEMENTS)
        inner = (f'<div class="how">A wiggle picture shows how the end of a ruler moves. Match each sound to a picture.</div>'
                 f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:8pt 12pt;justify-items:center">{pics}</div>'
                 f'<div class="part2">Match<span> ·</span></div>{cards}'
                 f'<div class="part2">Finish the sentences<span> ·</span></div>{sts}')
        return lpage(L, "wiggle pictures", "Wiggle pictures", inner, n, watermark, name=True)
    # lesson 5
    rights = "".join(f'<div style="font-size:14pt;margin:0 0 9pt"><b style="font-family:Oswald">{"ABCD"[j]}</b> &nbsp;{L5_LINK[i][1]}</div>' for j, i in enumerate(L5_LINK_SHOWN))
    lefts = "".join(f'<div class="pair"><span class="pl">{a}</span><span class="pm ab"></span></div>' for a, _ in L5_LINK)
    bank = " ".join(oc(w) for w in L5_WORDS)
    inner = (f'<div class="how">Music is sound, so it is made of vibrations. Match each sound to what its vibrations are like.</div>'
             f'<div style="display:flex;gap:18pt"><div style="flex:1.1">{lefts}</div><div style="flex:1">{rights}</div></div>'
             f'<div class="part2">My favorite music<span> ·</span></div>'
             f'<div style="font-size:15pt;line-height:2.1">My favorite piece was {blank(150, 18)} because it was {blank(90, 18)}.</div>'
             f'<div style="margin-top:4pt;font-size:13pt"><b>Word bank</b> {bank}</div>'
             f'<div class="part2">Draw it<span> ·</span></div>{drawbox("What the music looked like to me", 90, "flex:1")}')
    return lpage(L, "music and vibration", "Music and vibration", inner, n, watermark, name=True)


# ---------------------------------------------------------------- vocabulary strip + exit tickets
def vstrip(L):
    cells = "".join(f'<div class="{"new" if w in NEW_WORDS[L] else ""}">{w}<small>{d}</small></div>' for w, d in VOCAB)
    return f'<div class="vstrip">{cells}</div>'


def exit_page(L, n, watermark=False):
    qs = EXIT[L]
    tk = ""
    for t in range(2):
        body = "".join(f'<div class="qq"><b>{i + 1}.</b> {escape(q)} {ocs(o)}</div>' for i, (q, o, _) in enumerate(qs))
        tk += (f'<div class="tkt"><div class="th">Exit ticket<span>Lesson {L}</span></div>{body}'
               f'<div class="nm">Name<span class="ab"></span></div></div>')
        if t == 0:
            tk += '<div class="cut">cut here - - - - - - - - - - - - - - - - - -</div>'
    inner = (f'<div class="how">Words for this unit. Black boxes are the new words for Lesson {L}. Read them with your teacher.</div>{vstrip(L)}'
             f'<div class="tix2">{tk}</div>')
    return lpage(L, "words and exit ticket", "Exit ticket", inner, n, watermark, name=False)


# ---------------------------------------------------------------- unit assessment, journal
def assessment_1(n, watermark=False):
    rows = ""
    for i, (q, opts, ans, fig) in enumerate(AS_A, 1):
        fg = ""
        if fig == "rulers":
            fg = (f'<div style="display:flex;gap:16pt;margin:4pt 0"><div style="text-align:center"><b style="font-family:Oswald;font-size:15pt">A</b>{ruler_desk_svg("still", 210, 90, 80)}</div>'
                  f'<div style="text-align:center"><b style="font-family:Oswald;font-size:15pt">B</b>{ruler_desk_svg("flick", 210, 90, 80)}</div></div>')
        rows += (f'<div class="trow"><div class="tnum">{i}</div><div class="tbd"><div class="tq">{q}</div>{fg}<div class="tl">{ocs(opts)}</div></div></div>')
    inner = f'<div class="how">Your teacher reads each question. Circle your answer.</div>{rows}'
    return pcls(page("Unit assessment · Part A", "ASSESSMENT", "Part A", inner, n, watermark, name=True, right=f"Answers on {pg('key2')}"), "pa")


def assessment_2(n, watermark=False):
    mats = " ".join(oc(m) for m in AS_B_MATERIALS)
    acts = " ".join(oc(a) for a in ["flick", "pluck", "hum near"])
    look = " ".join(oc(a) for a in AS_B_LOOK)
    inner = (f'<div class="how">Plan a test that shows a vibrating thing makes a sound. Fill in the plan.</div>'
             f'<div class="diag"><figure>{band_box_svg("pluck", 190, 120)}</figure><figure>{ruler_desk_svg("flick", 230, 100, 80)}</figure>'
             f'<figure>{cup_svg(110, 100)}</figure></div>'
             f'<div class="part2">My plan<span> ·</span></div>'
             f'<div style="font-size:15pt;line-height:2.3">1. I will test the {blank(120, 18)}.<br>2. I will {blank(90, 18)} it.<br>3. I will look and listen for {blank(110, 18)}.</div>'
             f'<div style="font-size:12.5pt;line-height:2.2;margin-top:4pt"><b>Word bank</b><br>Things: {mats}<br>Actions: {acts}<br>Look and listen for: {look}</div>'
             f'<div class="part2">Draw what you will see<span> ·</span></div>{drawbox("My test", 90, "flex:1")}'
             f'<div class="part2">What would it show?<span> ·</span></div>'
             f'<div style="font-size:14.5pt">Vibrating things can {ocs(["make sound", "make no sound"])}.</div>')
    return pcls(page("Unit assessment · Part B", "ASSESSMENT", "Part B", inner, n, watermark, name=True, right=f"Answers on {pg('key2')}"), "pa")


def journal_page(n, watermark=False):
    inner = (f'<div class="how">Write or draw. Your teacher may help with words.</div>'
             f'<div style="font-size:15pt;line-height:2.2">Today I learned that sound comes from things that {blank(120, 18)}.<br>'
             f'I felt {blank(140, 18)}.<br>I heard {blank(140, 18)}.</div>'
             f'<div class="part2">Draw something that vibrates<span> ·</span></div>{drawbox("Something that vibrates", 80, "flex:1")}'
             f'<div class="part2">Draw something sound can make vibrate<span> ·</span></div>{drawbox("Something sound can make vibrate", 80, "flex:1")}'
             f'<div class="part2">My favorite test<span> ·</span></div>{lines(2, 26)}'
             f'<div style="margin-top:6pt;font-size:14pt">I want to find out more about {blank(200, 18)}.</div>')
    return page("My science journal", "JOURNAL", "Think back", inner, n, watermark, name=True)


# ---------------------------------------------------------------- answer keys (computed from the data above)
L2_NOUN = {"A": "band", "B": "ruler", "C": "tube", "D": "water"}
L5_LETTER = {i: "ABCD"[j] for j, i in enumerate(L5_LINK_SHOWN)}                    # L5_LINK index -> printed letter


def sentence_l2(k):
    senses = [s for kk, _, s in L2_STATIONS if kk == k][0]
    return f"I know the {L2_NOUN[k]} vibrates because I {senses[0]} it."


def sample_l5():
    d = LISTEN[0]
    return f"My favorite piece was {d['piece']} because it was {d['first'][0]}."


def sample_as_b():
    m, a, lk = AS_B_SAMPLE
    return [f"1. I will test the {m}.", f"2. I will {a} it.", f"3. I will look and listen for {lk}."]


def sample_journal():
    return "Today I learned that sound comes from things that vibrate."


def tests_items(L):
    out = []
    for i, (stem, think, found, ans) in enumerate(TESTS[L], 1):
        out.append((f"Test {i}:", found[ans]))
    return out


def exit_items(L):
    return [(f"{i}.", EXIT[L][i - 1][1][EXIT[L][i - 1][2]]) for i in range(1, len(EXIT[L]) + 1)]


def key_blocks():
    k1, k2 = [], []
    # lesson 1
    k1.append(("Lesson 1 · I think… I found… (predictions can be anything)", tests_items(1)))
    k1.append(("Lesson 1 · Sort it and finish", [("Circle:", "; ".join(t for t, v in L1_SORT if v)), ("Sentence:", L1_FILL[1])]))
    k1.append(("Lesson 1 · Exit ticket", exit_items(1)))
    # lesson 2
    k1.append(("Lesson 2 · I think… I found…", [(f"Station {chr(65 + i)}:", TESTS[2][i][2][TESTS[2][i][3]]) for i in range(4)]))
    k1.append(("Lesson 2 · My evidence (typical ticks)", [(f"{k} {nm}:", ", ".join(f"I {s}" for s in sn)) for k, nm, sn in L2_STATIONS]
               + [("Sample:", sentence_l2("A")), ("Sample:", sentence_l2("C"))]))
    k1.append(("Lesson 2 · Exit ticket", exit_items(2)))
    # lesson 3
    k1.append(("Lesson 3 · I think… I found… (test 3 only with a speaker)", tests_items(3)))
    k1.append(("Lesson 3 · Cause chain and labels",
               [("Step 2:", L3_CHAIN[1][2][0]), ("Step 3:", L3_CHAIN[2][2][0])] + [(f"{l} =", w) for w, l in L3_LABELS] + [("Sentence:", "vibrate")]))
    k1.append(("Lesson 3 · Exit ticket", exit_items(3)))
    # lesson 4
    k2.append(("Lesson 4 · I think… I found…", tests_items(4)))
    k2.append(("Lesson 4 · Wiggle pictures", [(SOUND_CARDS[i][0] + ":", wiggle_letter_for(SOUND_CARDS[i][1], SOUND_CARDS[i][2])) for i in SOUND_SHOWN]
               + [(f"{a}:", ans) for a, ans, _, z in L4_STATEMENTS]))
    k2.append(("Lesson 4 · Exit ticket", exit_items(4)))
    # lesson 5
    k2.append(("Lesson 5 · I think… I found… (any recording: accept answers a student can explain)", tests_items(5)))
    k2.append(("Lesson 5 · Music and vibration", [(f"{a}:", L5_LETTER[i]) for i, (a, _) in enumerate(L5_LINK)] + [("Sample:", sample_l5())]))
    k2.append(("Lesson 5 · Exit ticket", exit_items(5)))
    # assessment
    k2.append((f"Unit assessment · Part A ({len(AS_A)} points)", [(f"{i}.", opts[ans]) for i, (q, opts, ans, _) in enumerate(AS_A, 1)]))
    k2.append((f"Unit assessment · Part B ({AS_B_POINTS} points)",
               [("Points:", "1 for a thing from the bank, 1 for an action that fits it, 1 for what to look or listen for"), ("Sample:", " ".join(sample_as_b()))]))
    k2.append((f"Scoring ({AS_POINTS} points)", [("Meeting:", f"{math.ceil(AS_POINTS * .85)} to {AS_POINTS}"), ("Approaching:", f"{round(AS_POINTS * .65)} to {math.ceil(AS_POINTS * .85) - 1}"),
                                                  ("Reteach Lessons 1 to 3:", f"{round(AS_POINTS * .65) - 1} or fewer")]))
    k1.append(("Science journal", [("Sample:", sample_journal())]))
    return {"key1": k1, "key2": k2}


def keys_page(which, n, watermark=False):
    blocks = key_blocks()[which]
    html = ""
    for title, items in blocks:
        cols = 1 if any(len(a) + len(b) > 46 for a, b in items) else 2
        cells = "".join(f'<div class="kv"><b>{escape(a)}</b> <span>{escape(b)}</span></div>' for a, b in items)
        html += f'<div class="keyh">{escape(title)}</div><div class="kvg" style="--kc:{cols}">{cells}</div>'
    sub = "Lessons 1 to 3" if which == "key1" else "Lessons 4 and 5, unit assessment"
    return page(f"Answer key · {sub}", "ANSWER KEY", "teacher only", f'<div style="column-gap:20pt">{html}</div>', n, watermark, ak=True)


# ---------------------------------------------------------------- terms
def terms_page(n):
    return (f'<section class="page doc bigtxt"><div class="rule"><h1>Terms of Use</h1>'
            f'<div class="l" style="font-size:13pt">Thank you and please rate this resource</div></div>'
            f'<p>© {YEAR} {STORE}. {BRAND} by {STORE}. All rights reserved. This purchase gives <b>one teacher</b> a license to use this resource with their own students.</p>'
            f'<h2>You may</h2><ul><li>Print and copy pages for your own classroom and students, year after year.</li>'
            f'<li>Share pages with your own students through a password-protected class site or learning platform.</li>'
            f'<li>Use it with your own students when you have a substitute.</li></ul>'
            f'<h2>You may not</h2><ul><li>Share, email or copy this resource for other teachers, a whole school or a district. '
            f'Additional licenses are available on Teachers Pay Teachers.</li>'
            f'<li>Post any part of it on a public site, shared drive or social media.</li>'
            f'<li>Sell, give away or claim any part of it as your own, or edit it into a new product.</li></ul>'
            f'<h2>Thank you</h2><p>Thank you for choosing this resource. Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find it. '
            f'Follow the {BRAND} store for new music resources every week.</p>'
            f'<h2>Questions?</h2><p>Please use the Q&amp;A tab on the {BRAND} by {STORE} store on Teachers Pay Teachers.</p>'
            f'<h2>Standards and music notices</h2><p style="font-size:10.4pt !important">This resource is aligned to NGSS 1-PS4-1. NGSS is a registered trademark of WestEd. '
            f'Neither WestEd nor the lead states and partners that developed the Next Generation Science Standards were involved in the production of this product, and do not endorse it. '
            f'The compositions named in Lesson 5 are in the public domain; no recordings are included, and you are responsible for checking the license of any recording you use.</p>'
            f'<h2>Credits</h2><ul><li>Lessons, scripts, sheets, diagrams and layouts: original work, {BRAND} by {STORE}.</li>'
            f'<li>Text fonts: Oswald (The Oswald Project Authors) and Source Sans 3 (Adobe), SIL Open Font License 1.1.</li>'
            f'<li>Cover picture: original art for {BRAND}.</li></ul>'
            f'<div style="flex:1"></div>{foot(f"Page {n}")}</section>')


# ---------------------------------------------------------------- page dispatch
def render_page(key, watermark=False):
    WM_STATE[0] = WMPOS.get(key)
    n = IX[key]
    m = re.fullmatch(r"l(\d)([tabxc])", key)
    if m:
        L, kind = int(m.group(1)), m.group(2)
        if kind == "t":
            return script_page(L, n, watermark)
        if kind == "a":
            return page_a(L, n, watermark)
        if kind == "b":
            return page_b(L, n, watermark)
        if kind == "x":
            return exit_page(L, n, watermark)
        if kind == "c":
            return station_cards(n, watermark)
    return {"cover": cover_page, "notes": lambda: notes_page(n), "overview": lambda: overview_page(n), "say": lambda: say_page(n),
            "mats": lambda: mats_page(n), "listen": lambda: listen_page(n), "wall": lambda: wall_page(n, watermark),
            "as1": lambda: assessment_1(n, watermark), "as2": lambda: assessment_2(n, watermark), "jour": lambda: journal_page(n, watermark),
            "key1": lambda: keys_page("key1", n, watermark), "key2": lambda: keys_page("key2", n, watermark), "terms": lambda: terms_page(n)}[key]()


PREVIEW_PICKS = ["l1t", "l1a", "l2c", "l4b"]


def preview_pages():
    return [render_page(p, watermark=True) for p in PREVIEW_PICKS]


# ---------------------------------------------------------------- square images (2000 x 2000)
SQ_CSS = """
.sq { width: 1000px; height: 1000px; position: relative; overflow: hidden; background: #fff; display: flex; flex-direction: column; align-items: center; }
.sq .store { font-family: 'Oswald'; font-weight: 500; letter-spacing: .32em; text-transform: uppercase; font-size: 22px; margin-top: 30px; }
.sq .hd { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; text-align: center; line-height: .95; }
.sq .sub { font-family: 'Oswald'; font-weight: 300; text-align: center; }
.sq .band { position: absolute; left: 0; right: 0; bottom: 0; background: #000; color: #fff; text-align: center; font-family: 'Oswald';
            font-weight: 500; text-transform: uppercase; letter-spacing: .1em; font-size: 26px; padding: 16px 0 18px; }
.sq .band em { font-style: normal; color: #fff; opacity: .55; }
.shot { background: #fff; border: 2px solid #000; box-shadow: 8px 8px 0 #000; position: relative; overflow: hidden; }
.shot img { display: block; width: 100%; }
.lbl { font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 22px; text-align: center; margin-top: 16px; }
.lbl span { font-weight: 300; text-transform: none; display: block; font-size: 18px; }
.pill { border: 2px solid #000; border-radius: 30px; padding: 6px 22px; font-family: Oswald; font-weight: 500; font-size: 24px; letter-spacing: .06em; text-transform: uppercase; white-space: nowrap; }
.rib { position: absolute; background: #000; color: #fff; font-family: Oswald; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; text-align: center; white-space: nowrap; padding: 6px 12px 8px; border-radius: 4px; }
.tg { display: grid; grid-template-columns: repeat(4, 196px); gap: 20px 26px; }
.sq .ser { position: absolute; left: 48px; right: 48px; background: #000; color: #fff; text-align: center; font-family: 'Oswald'; font-weight: 500; letter-spacing: .14em; text-transform: uppercase; font-size: 21px; padding: 9px 0 11px; border-radius: 6px; }
.sq .num { width: 52px; height: 52px; border-radius: 50%; background: ACCENT; border: 3px solid #000; color: #fff; font-family: 'Oswald'; font-weight: 700; font-size: 30px; text-align: center; line-height: 46px; }
.sq .cap { font-family: 'Oswald'; font-weight: 300; font-size: 21px; line-height: 1.25; text-align: center; }
.sq .cap b { display: block; font-weight: 700; text-transform: uppercase; font-size: 25px; margin-bottom: 3px; }
.sq .call { background: ACCENT; color: #fff; border: 3px solid #000; border-radius: 12px; padding: 12px 16px 14px; font-family: 'Oswald'; font-weight: 700; text-transform: uppercase; font-size: 30px; line-height: 1.05; text-align: center; }
.sq .pt { display: flex; gap: 12px; align-items: flex-start; font-family: 'Oswald'; font-weight: 300; font-size: 25px; line-height: 1.2; }
.sq .pt b { font-weight: 700; text-transform: uppercase; }
""".replace("ACCENT", ACCENT)


def sq_doc(body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}'
            f'html,body{{margin:0;background:#fff;font-family:"Source Sans 3",sans-serif}}{SQ_CSS}</style></head><body>{body}</body></html>')


def shot(src, w):
    return f'<div class="shot" style="width:{w}px"><img src="{src}"></div>'


def cover_square(mock):
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div>'
        f'<div style="position:absolute;left:40px;top:66px;width:920px;height:624px;background:{ACCENT};border-radius:16px"></div>'
        f'<div class="herocard" style="position:absolute;left:58px;top:78px;width:604px;height:600px;background:#fff;border-radius:12px;border:3px solid #000">'
        f'<img src="../art/hero.png" style="position:absolute;left:0;top:-3px;width:598px;height:598px;display:block"></div>'
        f'<div class="shot" style="position:absolute;left:716px;top:96px;width:196px;transform:rotate(3deg);box-shadow:5px 5px 0 #000"><img src="{mock}"></div>'
        f'<div class="rib" style="left:684px;top:404px;font-size:37px;width:252px;white-space:normal;line-height:1.02;padding:10px 10px 12px">No music training needed</div>'
        f'<div class="rib" style="left:684px;top:566px;font-size:40px;width:252px;line-height:1;padding:10px 10px 12px;background:#fff;color:#000;border:3px solid #000">5 lessons</div>'
        f'<div style="position:absolute;left:24px;width:952px;top:690px;text-align:center">'
        f'<div class="hd" style="font-size:122px;letter-spacing:-.005em;line-height:.95;white-space:nowrap">Science of Sound</div>'
        f'<div class="hd" style="font-size:46px;letter-spacing:.03em;margin-top:8px">with Music · Grade 1 Unit</div>'
        f'<div class="sub" style="font-size:28px;margin-top:2px;line-height:1.15">Aligned to NGSS 1-PS4-1 · no instruments needed</div></div>'
        f'<div class="band">Grade 1 <em>·</em> 5 lessons <em>·</em> {TOTAL} pages <em>·</em> keys included</div></div>')


def preview_square_1(img):
    pts = [("Timed steps", "Every step shows its minutes."), ("Words to say", "Italic lines you can read aloud."),
           ("Core or optional", "Short lesson or full lesson: you pick."), ("No music training", "Science words are all you need.")]
    right = "".join(f'<div class="pt"><div class="num" style="flex:0 0 52px">{i + 1}</div><div><b>{a}</b><br>{b}</div></div>' for i, (a, b) in enumerate(pts))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:70px;margin-top:24px">A script any teacher can run</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">A real lesson script, shown full size</div>'
        f'<div style="position:absolute;left:52px;top:200px">{shot(img, 536)}</div>'
        f'<div style="position:absolute;left:660px;top:214px;width:290px;display:flex;flex-direction:column;gap:22px">'
        f'<div class="call">5 lessons<br>{ALL_LO} to {ALL_HI} minutes<br>each</div>{right}</div>'
        f'<div class="band">No instruments <em>·</em> classroom items <em>·</em> NGSS 1-PS4-1</div></div>')


def preview_square_2(imgs):
    steps = [("Predict", "“I think…” on a student page."), ("Test", "Hands-on stations with classroom items."), ("Find evidence", "Wiggle pictures and “I found…”.")]
    cols = "".join(f'<div style="width:272px;display:flex;flex-direction:column;align-items:center;gap:12px"><div class="num">{i + 1}</div>'
                   f'{shot(imgs[i], 272)}<div class="cap"><b>{steps[i][0]}</b>{steps[i][1]}</div></div>' for i in range(3))
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:24px">How it works</div>'
        f'<div class="sub" style="font-size:26px;margin-top:6px">Students plan, test and report, like scientists</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding-bottom:70px">'
        f'<div style="display:flex;gap:44px;align-items:flex-start">{cols}</div>'
        f'<div style="display:flex;gap:12px;flex-wrap:nowrap">' + "".join(f'<div class="pill">{t}</div>' for t in ["Vocabulary", "Exit tickets", "Assessment", "Answer keys"]) + '</div></div>'
        f'<div class="band">Look <em>·</em> feel <em>·</em> listen <em>·</em> write what you found</div></div>')


def preview_square_3(imgs):
    cells = "".join(f'<div style="width:196px">{shot(src, 196).replace("8px 8px 0 #000", "5px 5px 0 #000")}'
                    f'<div class="lbl" style="font-size:17px;margin-top:9px">{lab}</div></div>' for src, lab in imgs)
    return sq_doc(
        f'<div class="sq"><div class="store">{BRAND}</div><div class="hd" style="font-size:72px;margin-top:26px">What’s included</div>'
        f'<div class="sub" style="font-size:27px;margin-top:8px">{TOTAL} printable pages: 5 lessons, notes, assessment and keys</div>'
        f'<div style="flex:1;display:flex;align-items:center;padding-bottom:70px"><div class="tg">{cells}</div></div>'
        f'<div class="band">{TOTAL} pages <em>·</em> US Letter PDF <em>·</em> prints in black &amp; white</div></div>')


SHOTS1 = ["l1t"]
SHOTS2 = ["l1a", "l2c", "l4b"]
SHOTS3 = ["overview", "say", "l1a", "l2c", "l3b", "l4b", "wall", "listen"]


# ---------------------------------------------------------------- listing
GRADES = ["kindergarten", "1st-grade", "2nd-grade"]
SUBJECTS = ["Music", "General Science", "Physical Science"]
TAGS = ["Unit Plans", "Lessons", "Activities", "Worksheets", "Printables", "Assessment"]


def tpt_json(pages):
    return {
        "price": PRICE, "license_price": PRICE,
        "tax_code": "Other Digital Goods - No Physical Media",
        "grades": GRADES, "subjects": SUBJECTS, "tags": TAGS,
        "formats": ["PDF"], "pages": pages, "answer_key": "Included",
        "files": {"product": f"{SLUG}.pdf", "preview": f"{SLUG}-PREVIEW.pdf", "thumb1": "cover.png",
                  "thumb2": "preview-1.png", "thumb3": "preview-2.png", "thumb4": "preview-3.png"},
    }


PARTS = [("Cover, teacher notes and unit overview", "cover", "overview", "the standard in plain words, the practice, the plan"),
         ("What to say and materials and prep", "say", "mats", "plain words for a teacher with no music training; shopping and prep list with safety notes"),
         ("Listening guide and word wall", "listen", "wall", "the public-domain pieces named for Lesson 5, how to find a recording, 8 vocabulary cards"),
         ("Lesson 1 · Sound Is a Vibration", "l1t", "l1x", "script, 2 student pages, vocabulary strip, exit tickets"),
         ("Lesson 2 · Vibrations Make Sound", "l2t", "l2x", "script, station cards, 2 student pages, exit tickets"),
         ("Lesson 3 · Sound Makes Things Vibrate", "l3t", "l3x", "script, 2 student pages, exit tickets"),
         ("Lesson 4 · Loud and Quiet, High and Low", "l4t", "l4x", "script, 2 student pages, exit tickets"),
         ("Lesson 5 · Listening to Music", "l5t", "l5x", "script, 2 student pages, exit tickets"),
         ("Unit assessment and science journal", "as1", "jour", "two assessment pages and one journal page"),
         ("Answer keys", "key1", "key2", "every test, sheet, ticket and the assessment, with scoring"),
         ("Terms of use and thank you", "terms", "terms", "")]


def rng(f, l):
    return f"page {IX[f]}" if f == l else f"pages {IX[f]}–{IX[l]}"


def pagecount(f, l):
    return IX[l] - IX[f] + 1


DESC = f"""Teaching sound and vibration to first graders and no music training? This unit gives you five short, hands-on lessons that build toward NGSS 1-PS4-1, with a script you can read, classroom items you already have, and listening to public-domain music. No instruments, no singing and no music reading are needed.

WHAT'S INCLUDED ({TOTAL} pages, PDF, US Letter)
• Cover, teacher notes and unit overview with the standard in plain words (3 pages)
• What to say: plain words and answers for a teacher with no music training (1 page)
• Materials and prep list with safety notes (1 page)
• Listening guide for Lesson 5 (1 page)
• Vocabulary word wall: vibrate, sound, loud, quiet, high, low, feel, hear (1 page)
• Lesson 1, Sound Is a Vibration: script, 2 student pages, vocabulary strip, exit tickets (4 pages)
• Lesson 2, Vibrations Make Sound: script, 4 station cards, 2 student pages, exit tickets (5 pages)
• Lesson 3, Sound Makes Things Vibrate: script, 2 student pages, exit tickets (4 pages)
• Lesson 4, Loud and Quiet, High and Low: script, 2 student pages, exit tickets (4 pages)
• Lesson 5, Listening to Music: script, 2 student pages, exit tickets (4 pages)
• Unit assessment, 2 pages, and a science journal page (3 pages)
• Answer keys for every page and the assessment, with scoring (2 pages)
• Terms of use and thank you (1 page)

HOW IT WORKS
Every lesson runs {ALL_LO} to {ALL_HI} minutes. Each script marks every step CORE or OPTIONAL with its minutes, so you can teach a short lesson or a full one. Students write "I think…" before a test and "I found…" after it, just as scientists do. They flick a ruler, pluck a rubber band, hum near a tube, tap a bowl of water, watch rice jump on stretched plastic wrap and listen to short pieces of music.

GOOD TO KNOW
• Aligned to NGSS 1-PS4-1. Lesson 4 goes one step past the standard to link bigger and smaller vibrations to loud and quiet, and faster and slower vibrations to high and low.
• No audio, video or copyrighted material is included. Lesson 5 names public-domain compositions only; you choose a public-domain or CC0 recording and check its own license.
• Some demonstrations depend on the room, the bowl and the wrap. The scripts give tips for what to try if the rice or the water does not move.
• Grade 1, evergreen. Prints well in black and white. Everything is original.

Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this. Follow the Hudson Beat store for new music resources every week.

NGSS is a registered trademark of WestEd. Neither WestEd nor the lead states and partners that developed the Next Generation Science Standards were involved in the production of this product, and do not endorse it."""


def upload_md():
    contents = "\n".join(f"- {a}: {rng(f, l)}" + (f" ({u})" if u else "") for a, f, l, u in PARTS)
    return f"""# UPLOAD: {LISTING_TITLE} (TpT 167)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`.

**Files to attach**
- Resource (digital download): `{SLUG}.pdf`, {TOTAL} pages, US Letter portrait.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

## 1. Title

```
{LISTING_TITLE}
```
({len(LISTING_TITLE)} characters; the limit is 80.) No seasonal word, so it can be listed and found all year. "Aligned to" wording is in the description; the title does not claim endorsement.

## 2. Description

```
{DESC}
```

## 3. Grades

Kindergarten, 1st, 2nd (`kindergarten`, `1st-grade`, `2nd-grade` in tpt.json). Written for grade 1; the neighbours are there so teachers who browse K or 2 find it.

## 4. Subjects

{", ".join(SUBJECTS)} (TpT's "Science" is a heading, so General Science and Physical Science are used)

## 5. Tags

{", ".join(TAGS)}

## 6. Format and answer key

PDF, {TOTAL} pages, answer key included.

## 7. Price

${PRICE} (single license; multiple-license price the same in tpt.json). Evergreen: no seasonal word, no date.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the Lesson 1 teacher script, the Lesson 1 "I think… I found…" student page, the Lesson 2 station cards and the Lesson 4 wiggle-picture page. No answer key page is shown.

## 9. Contents

{contents}

## 10. Before you click publish

- [ ] Cover and previews show "HUDSON BEAT" in type; footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] Cover picture is `hero.png` (tuning fork with sound-wave arcs), logged in the art library's USAGE.md as 167.
- [ ] Description keeps the NGSS notice; it says "aligned to" and never claims endorsement.
- [ ] Run `node tools/tpt.js publish tpt/167-science-of-sound-with-music-grade-1 --dry-run` first to confirm the tags and tax code.
"""


# ---------------------------------------------------------------- build
def node_env():
    env = dict(os.environ)
    if not env.get("NODE_PATH"):
        env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    return env


def render(jobs):
    path = os.path.join(BUILD, "jobs.json")
    with open(path, "w") as f:
        json.dump(jobs, f)
    subprocess.run(["node", RENDER_JS, path], check=True, env=node_env())


def write(name, txt):
    p = os.path.join(BUILD, name)
    with open(p, "w") as f:
        f.write(txt)
    return p


def pdf_png(src, page_no, out, res=110):
    subprocess.run(["pdftoppm", "-png", "-r", str(res), "-f", str(page_no), "-l", str(page_no), "-singlefile", src,
                    os.path.join(BUILD, out)], check=True)


WMPOS_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1056 } });
  await p.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const res = await p.evaluate(() => {
    const out = [];
    const pages = [...document.querySelectorAll('.page')];
    const sizes = [128, 112, 98, 86, 76, 66];
    const th = -38 * Math.PI / 180;
    pages.forEach((pg, i) => {
      const pr = pg.getBoundingClientRect();
      const abs = [...pg.querySelectorAll('.ab')].map(e => e.getBoundingClientRect()).filter(r => r.width > 0 && r.height > 0);
      let best = null;
      for (const size of sizes) {
        const t = document.createElement('div');
        t.className = 'wm'; t.textContent = 'PREVIEW'; t.style.fontSize = size + 'pt'; t.style.visibility = 'hidden';
        pg.appendChild(t);
        const w = t.offsetWidth, h = t.offsetHeight * 0.74;
        pg.removeChild(t);
        for (let yy = 24; yy <= 78; yy += 3) for (let xx = 32; xx <= 68; xx += 3) {
          const cx = pr.left + pr.width * xx / 100, cy = pr.top + pr.height * yy / 100;
          let ov = 0;
          for (const r of abs) {
            let hit = false;
            for (let a = 0; a <= 4 && !hit; a++) for (let c = 0; c <= 2 && !hit; c++) {
              const px = r.left + r.width * a / 4, py = r.top + r.height * c / 2;
              const dx = px - cx, dy = py - cy;
              const lx = dx * Math.cos(-th) - dy * Math.sin(-th), ly = dx * Math.sin(-th) + dy * Math.cos(-th);
              if (Math.abs(lx) < w / 2 + 8 && Math.abs(ly) < h / 2 + 8) hit = true;
            }
            if (hit) ov++;
          }
          const dist = Math.hypot(xx - 50, yy - 50);
          if (!best || ov < best.ov || (ov === best.ov && size === best.size && dist < best.dist)) best = { xx, yy, size, ov, dist };
        }
        if (best && best.ov === 0) break;
        if (size === sizes[sizes.length - 1]) break;
      }
      out.push([best.xx, best.yy, best.size, best.ov]);
    });
    return out;
  });
  console.log(JSON.stringify(res));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def measure_wm(html_path):
    js = write("wmpos.js", WMPOS_JS)
    r = subprocess.run(["node", js, html_path], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        sys.exit("watermark placement failed: " + r.stderr[-300:])
    return json.loads(r.stdout.strip().splitlines()[-1])


def with_wm(html, on):
    if on and 'class="wm"' not in html:
        return re.sub(r"(<section[^>]*>)", lambda m: m.group(1) + wm(True), html, 1)
    return html


def build():
    os.makedirs(BUILD, exist_ok=True)
    problems = verify_data()
    if problems:
        print("\n".join(problems))
        sys.exit("data check failed; not rendering")
    WMPOS.clear()
    full = write("resource.html", html_doc([render_page(p) for p in PLAN], TITLE))
    pos = measure_wm(full)
    for k, (x, y, size, ov) in zip(PLAN, pos):
        WMPOS[k] = (x, y, size)
    wm_report = [f"{k}:{size}pt@{x},{y}" + ("" if not ov else f" OVERLAPS {ov}") for k, (x, y, size, ov) in zip(PLAN, pos) if k != "cover"]
    write("wm-positions.txt", "\n".join(wm_report))
    WMALL = [k for k in PLAN if k in set(SHOTS1 + SHOTS2 + SHOTS3 + PREVIEW_PICKS)]
    pages_wm = [with_wm(render_page(p, watermark=True), True) for p in WMALL]
    wmall = write("wmall.html", html_doc(pages_wm, "all pages watermarked"))
    prev = write("preview.html", html_doc([with_wm(render_page(p, watermark=True), True) for p in PREVIEW_PICKS], "Preview"))
    render([{"html": full, "pdf": PDF}, {"html": prev, "pdf": PREVIEW_PDF}, {"html": wmall, "pdf": os.path.join(BUILD, "wmall.pdf")}])
    wmpdf = os.path.join(BUILD, "wmall.pdf")
    for key in set(SHOTS1 + SHOTS2 + SHOTS3):
        big = key in SHOTS1
        pdf_png(wmpdf, WMALL.index(key) + 1, key, (50 if LOW_RES else 130) if big else ((50 if LOW_RES else 110) if key in SHOTS2 else (40 if LOW_RES else 80)))
    pdf_png(PDF, IX["l1a"], "mock", 60 if LOW_RES else 100)
    sq = [write("cover.html", cover_square("mock.png")), write("p1.html", preview_square_1(f"{SHOTS1[0]}.png")),
          write("p2.html", preview_square_2([f"{k}.png" for k in SHOTS2])),
          write("p3.html", preview_square_3([(f"{k}.png", PAGE_NAMES.get(k, k)) for k in SHOTS3]))]
    render([{"html": h, "png": o, "width": 1000, "height": 1000, "scale": 1 if LOW_RES else 2}
            for h, o in zip(sq, [COVER_PNG] + PREVIEW_PNGS)])
    with open(UPLOAD, "w") as f:
        f.write(upload_md())
    with open(TPT_JSON, "w") as f:
        json.dump(tpt_json(TOTAL), f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"built {PDF} ({TOTAL} pages), {PREVIEW_PDF}, cover + 3 previews, UPLOAD.md, tpt.json" + (" [LOW RES]" if LOW_RES else ""))
    bad = [r for r in wm_report if "OVERLAPS" in r and r.split(":")[0] in set(WMALL)]
    if bad:
        print("WARNING watermark could not avoid answer boxes on: " + ", ".join(bad))


# ---------------------------------------------------------------- checks
LAYOUT_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const b = await chromium.launch();
  const out = [];
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 1000, height: 1056 }, deviceScaleFactor: 1 });
    await p.goto(url.pathToFileURL(f).href, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => {
      const res = [];
      const BOX = '.drawbox, .two, .kvg, .box, .top, .doc table, .doc p, .doc ul, .doc ol, .trow, .sorti, .stc, .wcard, .tkt, .vstrip, .diag, .pair, .meta, .steps, table.t, .wall, .stp, .sortg';
      const FILL = '.trow, .sorti, .stc, .wcard, .tkt, .vstrip, .diag, .pair, .drawbox, .kvg, .keyh, .box, .meta, .steps, table, .ln2, .fl, .tix2, .wall, .stp, .sortg, .part2, .how, .cut, .sc2, p, ul, ol, h2';
      document.querySelectorAll('.page').forEach((pg, i) => {
        const pr = pg.getBoundingClientRect();
        const ft = pg.querySelector('.foot');
        if (pg.scrollHeight > pg.clientHeight + 1) res.push(`page ${i + 1}: content overflows the page`);
        if (!ft) return;
        const ftop = ft.getBoundingClientRect().top;
        const skip = el => ft.contains(el) || el.closest('.wm');
        pg.querySelectorAll(BOX + ', svg, img').forEach(el => {
          if (skip(el)) return;
          const r = el.getBoundingClientRect();
          if (r.height === 0) return;
          if (r.bottom > ftop - 8) res.push(`page ${i + 1}: ${el.tagName}.${el.getAttribute('class')} bottom ${(r.bottom - ftop).toFixed(1)}px vs footer rule (needs <= -8)`);
          if (r.right > pr.right - 0.35 * 96 + 0.5 || r.left < pr.left + 0.35 * 96 - 0.5) res.push(`page ${i + 1}: ${el.tagName}.${el.getAttribute('class')} too close to the page edge`);
        });
        pg.querySelectorAll('*').forEach(el => {
          if (skip(el) || el.children.length || !(el.textContent || '').trim() || el.closest('svg')) return;
          const r = el.getBoundingClientRect();
          if (r.height && r.bottom > ftop - 8) res.push(`page ${i + 1}: text "${el.textContent.trim().slice(0, 30)}" ends ${(r.bottom - ftop).toFixed(1)}px from the footer rule`);
        });
        pg.querySelectorAll('.box, .tkt, .stc, .wcard, .sorti, .trow, .drawbox, .vstrip > div').forEach(bx => {
          if (bx.scrollWidth > bx.clientWidth + 1 || bx.scrollHeight > bx.clientHeight + 1) res.push(`page ${i + 1}: content overflows a ${bx.className} box`);
          const br = bx.getBoundingClientRect();
          bx.querySelectorAll(':scope > *').forEach(ch => { const r = ch.getBoundingClientRect(); if (r.height && (r.bottom > br.bottom + 0.5 || r.right > br.right + 0.5)) res.push(`page ${i + 1}: a child spills out of a ${bx.className} box`); });
        });
        // svg drawings: nothing may touch or leave its own view box
        pg.querySelectorAll('svg').forEach(sv => {
          const vb = sv.viewBox && sv.viewBox.baseVal; if (!vb || !vb.width || vb.width <= 20) return;
          let bb; try { bb = sv.getBBox(); } catch (e) { return; }
          if (bb.x < vb.x + 0.2 || bb.y < vb.y + 0.2 || bb.x + bb.width > vb.x + vb.width - 0.2 || bb.y + bb.height > vb.y + vb.height - 0.2)
            res.push(`page ${i + 1}: a drawing touches or leaves its view box (bbox ${bb.x.toFixed(1)},${bb.y.toFixed(1)} ${bb.width.toFixed(1)}x${bb.height.toFixed(1)} in ${vb.width}x${vb.height})`);
        });
        let maxb = 0;
        pg.querySelectorAll('*').forEach(el => { if (skip(el)) return; const r = el.getBoundingClientRect(); if (r.height > 0 && r.width > 0 && ((el.children.length === 0 && ((el.textContent || '').trim() || el.matches('svg, img'))) || el.matches(FILL))) maxb = Math.max(maxb, r.bottom); });
        if (i > 0 && ftop - maxb > 105) res.push(`page ${i + 1}: blank band of ${(ftop - maxb).toFixed(0)}px above the footer (over 10% of the page)`);
        // watermark must not run over answer boxes
        pg.querySelectorAll('.wm').forEach(w => {
          const wr = w.getBoundingClientRect();
          const cx = wr.left + wr.width / 2, cy = wr.top + wr.height / 2;
          const ww = w.offsetWidth, hh = w.offsetHeight * 0.74, th = -38 * Math.PI / 180;
          let hits = 0;
          pg.querySelectorAll('.ab').forEach(e => {
            const r = e.getBoundingClientRect(); if (!r.width) return;
            let hit = false;
            for (let a = 0; a <= 4 && !hit; a++) for (let c = 0; c <= 2 && !hit; c++) {
              const dx = r.left + r.width * a / 4 - cx, dy = r.top + r.height * c / 2 - cy;
              const lx = dx * Math.cos(-th) - dy * Math.sin(-th), ly = dx * Math.sin(-th) + dy * Math.cos(-th);
              if (Math.abs(lx) < ww / 2 && Math.abs(ly) < hh / 2) hit = true;
            }
            if (hit) hits++;
          });
          if (hits) res.push(`page ${i + 1}: the PREVIEW watermark runs over ${hits} answer box(es)`);
        });
      });
      document.querySelectorAll('.sq').forEach((sq, i) => {
        const sr = sq.getBoundingClientRect();
        const band = sq.querySelector('.band');
        const btop = band.getBoundingClientRect().top;
        const shots = [];
        sq.querySelectorAll('.shot').forEach(sh => {
          const r = sh.getBoundingClientRect();
          shots.push(r);
          if (r.left < sr.left + 24 || r.right + 8 > sr.right - 24) res.push(`square ${i + 1}: a page shot is too close to the side edge`);
          if (r.bottom + 8 > btop - 8) res.push(`square ${i + 1}: a page shot shadow is within 8px of the band`);
          if (r.top < sr.top + 20) res.push(`square ${i + 1}: a page shot is too close to the top edge`);
        });
        for (let a = 0; a < shots.length; a++) for (let c = a + 1; c < shots.length; c++) if (shots[a].right + 8 + 8 > shots[c].left && shots[a].left < shots[c].left && shots[a].bottom > shots[c].top) res.push(`square ${i + 1}: page shots lack a gutter`);
        sq.querySelectorAll('.lbl, .lbl span, .pill, .sub, .hd, .tg, .gtl').forEach(el => {
          const r = el.getBoundingClientRect();
          if (r.bottom > btop - 8) res.push(`square ${i + 1}: ${el.className} "${el.textContent.trim().slice(0, 24)}" within 8px of the band`);
          if (r.left < sr.left + 24 || r.right > sr.right - 24) res.push(`square ${i + 1}: text "${el.textContent.trim().slice(0, 24)}" too close to the side edge`);
        });
        sq.querySelectorAll('img').forEach(im => { if (!im.complete || im.naturalWidth === 0) res.push(`square ${i + 1}: an image did not load`); });
        // cover: nothing may overlap anything else (hero card, page mock-up, ribbons, title, bars)
        const parts = [...sq.querySelectorAll('.herocard, .rib, .shot, .ser, .hd')].map(e => [e, e.getBoundingClientRect()]);
        if (sq.querySelector('.herocard')) {
          for (let a = 0; a < parts.length; a++) for (let c = a + 1; c < parts.length; c++) {
            const A = parts[a][1], B = parts[c][1];
            if (A.left < B.right && B.left < A.right && A.top < B.bottom && B.top < A.bottom)
              res.push(`square ${i + 1}: ${parts[a][0].className.split(' ')[0]} overlaps ${parts[c][0].className.split(' ')[0]}`);
          }
          sq.querySelectorAll('.rib').forEach(e => { const r = e.getBoundingClientRect(); if (e.scrollWidth > e.clientWidth + 1) res.push(`square ${i + 1}: a ribbon overflows`); if (r.right > sr.right - 24) res.push(`square ${i + 1}: ribbon too close to the edge`); });
          const hc = sq.querySelector('.herocard').getBoundingClientRect();
          if (hc.height < 0.6 * sr.height - 1) res.push(`square ${i + 1}: hero box is under 60% of the height`);
          const big = sq.querySelector('.hd'); if (big && parseFloat(getComputedStyle(big).fontSize) < 0.12 * sr.height) res.push(`square ${i + 1}: big title line under 12% of the height`);
        }
      });
      document.querySelectorAll('.cover').forEach(pg => {
        const pr = pg.getBoundingClientRect();
        pg.querySelectorAll('.ctitle .b, .cband, .ctitle .c, img').forEach(el => {
          const r = el.getBoundingClientRect();
          if (r.left < pr.left + 0.45 * 96 || r.right > pr.right - 0.45 * 96) res.push(`cover: ${el.className || el.tagName} too close to the side edge`);
        });
        const kids = [...pg.children].map(c => c.getBoundingClientRect());
        for (let a = 0; a < kids.length - 1; a++) if (kids[a].bottom + 8 > kids[a + 1].top) res.push('cover: blocks lack a gutter');
      });
      return res;
    });
    out.push(...r.map(x => f.split('/').pop() + ': ' + x));
    await p.close();
  }
  await b.close();
  console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
"""
def norm(t):
    import unicodedata
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", t)).strip()


def pdf_fonts(path):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    return [(p.split()[0], p.split()[-5]) for p in out]


def footer_errors(path, safe=0.35 * 72):
    out = subprocess.run(["pdftotext", "-bbox", path, "-"], capture_output=True, text=True, check=True).stdout
    errs = []
    for i, pg_ in enumerate(re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', out, re.S)):
        ph = float(pg_[1])
        ys = [float(m) for m in re.findall(r'yMax="([\d.]+)">Lotze', pg_[2])]
        if i == 0 and not ys:
            continue
        if not ys:
            errs.append(f"{os.path.basename(path)} p{i + 1}: footer not found on the page")
        elif max(ys) > ph - safe:
            errs.append(f"{os.path.basename(path)} p{i + 1}: footer ends {ph - max(ys):.1f}pt from the bottom edge (< {safe:.0f}pt)")
    return errs


def count(html, needle):
    return html.count(needle)



def verify_images():
    errs = []
    from PIL import Image
    if hashlib.sha256(open(HERO, "rb").read()).hexdigest() != HERO_SHA:
        errs.append("art/hero.png differs from the supplied hero (never crop or redraw it)")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        name = os.path.basename(p)
        im = Image.open(p).convert("L")
        if im.size != (2000, 2000):
            errs.append(f"{name}: not 2000x2000")
            continue
        px = im.load()
        rows = [sum(1 for x in range(0, 2000, 8) if px[x, y] < 200) for y in range(0, 2000, 2)]
        ytop = 2000
        for y in range(1999, 0, -1):
            if px[2, y] < 60 and px[1997, y] < 60:
                ytop = y
            else:
                break
        for edge, pts in (("top", [(x, y) for x in range(0, 2000, 2) for y in range(0, 14)]),
                          ("left", [(x, y) for x in range(0, 14) for y in range(0, ytop - 4, 2)]),
                          ("right", [(x, y) for x in range(1986, 2000) for y in range(0, ytop - 4, 2)])):
            if any(px[x, y] < 235 for x, y in pts):
                errs.append(f"{name}: art or ink touches the {edge} edge")
        if ytop > 1990 or ytop < 1700:
            errs.append(f"{name}: bottom band not found (starts at {ytop})")
            continue
        run = best = 0
        for y in range(120, ytop, 2):
            if rows[y // 2] == 0:
                run += 2
                best = max(best, run)
            else:
                run = 0
        if best > 200:
            errs.append(f"{name}: blank band of {best}px")
        cols = [x for x in range(0, 2000, 2) if any(px[x, y] < 200 for y in range(120, ytop - 4, 4))]
        if cols and (min(cols) < 40 or max(cols) > 1960):
            errs.append(f"{name}: content within 40px of the left or right edge")
    names = set(PAGE_NAMES.values())
    for hn in ("p1.html", "p2.html", "p3.html"):
        t = open(os.path.join(BUILD, hn)).read()
        for cap in re.findall(r'<div class="lbl"[^>]*>([^<]+)(?:<span>[^<]*</span>)?</div>', t):
            if cap not in names:
                errs.append(f"{hn}: label '{cap}' is not a page name")
        if "answer key" in re.sub(r"<[^>]+>", " ", t).lower().replace("answer keys", ""):
            errs.append(f"{hn}: shows an answer key")
    for k in SHOTS1 + SHOTS2 + SHOTS3:
        if k.startswith("key"):
            errs.append(f"preview image uses key page {k}")
    cv = open(os.path.join(BUILD, "cover.html")).read()
    txt = re.sub(r"<[^>]+>", " ", cv)
    for need in ("Science of Sound", "Grade 1", "5 lessons", f"{TOTAL} pages", "No music training needed", "NGSS 1-PS4-1", "keys included"):
        if need not in txt:
            errs.append(f"cover lacks '{need}'")
    if 'src="../art/hero.png"' not in cv or "object-fit" in cv or "clip" in cv.lower():
        errs.append("cover must show art/hero.png unmodified (no crop)")
    if "tpt/" + "_art" in open(os.path.join(HERE, "gen.py")).read():
        errs.append("gen.py references the art library")
    return errs


def verify_layout():
    js = write("layout.js", LAYOUT_JS.replace("bb.x < vb.x + 0.2 || bb.y < vb.y + 0.2 || bb.x + bb.width > vb.x + vb.width - 0.2 || bb.y + bb.height > vb.y + vb.height - 0.2",
                                              "bb.x < vb.x + 1.6 || bb.y < vb.y + 1.6 || bb.x + bb.width > vb.x + vb.width - 1.6 || bb.y + bb.height > vb.y + vb.height - 1.6"))
    files = [os.path.join(BUILD, x) for x in ("resource.html", "preview.html", "wmall.html", "cover.html", "p1.html", "p2.html", "p3.html")]
    if not all(os.path.exists(x) for x in files):
        return ["build html missing: run gen.py first"]
    r = subprocess.run(["node", js, *files], capture_output=True, text=True, env=node_env())
    if r.returncode != 0:
        return [f"layout script failed: {r.stderr[-300:]}"]
    res = json.loads(r.stdout.strip().splitlines()[-1])
    # the watermark-only builds repeat the page-level checks of resource.html: keep one copy of each message
    seen, out = set(), []
    for x in res:
        key = x.split(": ", 1)[1]
        if key in seen and not x.startswith(("preview.html", "wmall.html")):
            continue
        seen.add(key)
        out.append(x)
    return out


GRAMMAR_OK_PLURAL = {"is", "as", "has", "was", "this", "its", "does", "us", "plus", "class", "pass", "glass", "across", "less", "yes", "focus", "bus"}
A_BEFORE_VOWEL_OK = {"unit", "use", "used", "user", "one", "once", "uniform", "united", "universal", "usual", "usually", "useful"}
AN_BEFORE_CONS_OK = {"hour", "honest", "ngss", "mp3", "fm"}


def grammar_errors(text, where, prose=True):
    errs = []
    t = re.sub(r"\s+", " ", text)
    for m in re.finditer(r"(?<![\w.])1 ([A-Za-z]+s)\b", t):
        if m.group(1).lower() not in GRAMMAR_OK_PLURAL:
            errs.append(f"{where}: number agreement '1 {m.group(1)}'")
    for m in re.finditer(r"\b0 ([A-Za-z]+)\b", t):
        if not m.group(1).lower().endswith("s") and m.group(1).lower() not in ("of", "to"):
            errs.append(f"{where}: number agreement '0 {m.group(1)}'")
    for m in re.finditer(r"\b[2-9]\d* ([a-z]+)\b", t):
        w = m.group(1)
        if w in ("minute", "step", "lesson", "page", "piece", "pair", "ruler", "band", "cup", "tube", "bowl"):
            errs.append(f"{where}: number agreement '{m.group(0)}'")
    for m in (re.finditer(r"\b[Aa] ([aeiouAEIOU]\w*)", t) if prose else []):
        if m.group(1).lower() not in A_BEFORE_VOWEL_OK:
            errs.append(f"{where}: article 'a {m.group(1)}'")
    for m in (re.finditer(r"\b[Aa]n ([^aeiouAEIOU\W]\w*)", t) if prose else []):
        if m.group(1).lower() not in AN_BEFORE_CONS_OK:
            errs.append(f"{where}: article 'an {m.group(1)}'")
    for pat, lab in ((r"\s,", "space before comma"), (r"\.\.(?!\.)", "double period"), (r"\b(\w+) \1\b", "repeated word")):
        if not prose and lab == "repeated word":
            continue
        for m in re.finditer(pat, t):
            if lab == "repeated word" and m.group(1).lower() in ("that", "had", "very", "ha", "yes", "no", "bye"):
                continue
            errs.append(f"{where}: {lab} near '{t[max(0, m.start() - 15):m.end() + 15]}'")
    return errs


def verify_data():
    errs = []
    for L in range(1, 6):
        st = STEPS[L]
        core_heads = [s[2] for s in st if s[1]]
        if core_heads.count("Exit ticket") != 1 or sum(1 for s in st if not s[1]) < 1:
            errs.append(f"lesson {L}: needs exactly one core exit-ticket step and at least one optional step")
        if not (20 <= MIN_SHORT[L] <= 30) or not (24 <= MIN_FULL[L] <= 30):
            errs.append(f"lesson {L}: short {MIN_SHORT[L]} / full {MIN_FULL[L]} minutes outside 20-30 (short >= 20, full 24-30)")
        for stem, think, found, ans in TESTS[L]:
            if not (0 <= ans < len(found)) or len(think) < 2 or len(found) < 2 or len(set(found)) != len(found):
                errs.append(f"lesson {L} test '{stem[:30]}': options or expected finding invalid")
        for q, opts, a in EXIT[L]:
            if not 0 <= a < len(opts):
                errs.append(f"lesson {L} exit ticket answer invalid")
        if not set(NEW_WORDS[L]) <= set(VWORDS):
            errs.append(f"lesson {L}: new words not in the vocabulary")
        if L not in LGOAL or L not in LBIG or L not in LSAFE or L not in LNEED:
            errs.append(f"lesson {L}: missing goal, question, safety or materials")
    if VWORDS != ["vibrate", "sound", "loud", "quiet", "high", "low", "feel", "hear"]:
        errs.append("vocabulary must be the eight required words")
    # lesson 1
    if [v for _, v in L1_SORT].count(True) != 3 or len(L1_SORT) != 6 or L1_FILL[1] not in L1_FILL[2]:
        errs.append("lesson 1 sort: need 3 vibrating of 6 and a valid fill-in")
    # lesson 2
    if len(L2_STATIONS) != 4 or any(len(L2_STEPS[k]) != 3 for k, _, _ in L2_STATIONS) or len(TESTS[2]) != 4:
        errs.append("lesson 2: four stations with three steps each")
    for k, nm, senses in L2_STATIONS:
        if not senses or not set(senses) <= set(SENSES):
            errs.append(f"lesson 2 station {k}: senses invalid")
        s = sentence_l2(k)
        m = re.fullmatch(r"I know the (\w+) vibrates because I (\w+) it\.", s)
        if not m or m.group(1) not in L2_FRAMES[0][1] or m.group(2) not in L2_FRAMES[1][1] or m.group(2) not in senses:
            errs.append(f"lesson 2 sample sentence for station {k} breaks its own frame: {s}")
    # lesson 3
    if [w for w, _ in L3_LABELS] != ["sound", "wrap", "rice"] or sorted(L3_LABEL_SHOWN) != sorted(w for w, _ in L3_LABELS):
        errs.append("lesson 3 labels changed")
    for _, _, o in L3_CHAIN:
        if o and o[0] not in o[1]:
            errs.append("lesson 3 chain answer not in its options")
    # lesson 4
    if sorted(WIGGLES) != list("ABCD") or len(set(WIGGLES.values())) != 4:
        errs.append("lesson 4: four different wiggle pictures needed")
    letters = [wiggle_letter_for(c[1], c[2]) for c in SOUND_CARDS]
    if sorted(letters) != list("ABCD") or sorted(SOUND_SHOWN) != list(range(4)) or SOUND_SHOWN == list(range(4)):
        errs.append("lesson 4: sound cards must map to A-D once each and be shown scrambled")
    truth = {"loud": "bigger", "quiet": "smaller", "high": "faster", "low": "slower"}
    for a, ans, opts, z in L4_STATEMENTS:
        word = a.split()[1]
        if truth[word] != ans or ans not in opts:
            errs.append(f"lesson 4 statement '{a}' has the wrong answer {ans}")
    if (TESTS[4][0][2][TESTS[4][0][3]], TESTS[4][1][2][TESTS[4][1][3]], TESTS[4][2][2][TESTS[4][2][3]]) != ("a bigger flick", "lower", "higher"):
        errs.append("lesson 4: long = lower, short = higher, bigger flick = louder")
    if EXIT[4][0][1][EXIT[4][0][2]] != truth["loud"] or EXIT[4][1][1][EXIT[4][1][2]] != truth["high"]:
        errs.append("lesson 4 exit ticket contradicts the vibration rules")
    # lesson 5
    aq, mk = LISTEN[0], LISTEN[1]
    if TESTS[5][0][2][TESTS[5][0][3]] != aq["first"][0]:
        errs.append("lesson 5 test 1 disagrees with the listening data for Aquarium")
    exp_speed = "gets faster" if (mk["first"][1], mk["last"][1]) == ("slow", "fast") else "gets slower"
    exp_loud = "gets louder" if (mk["first"][0], mk["last"][0]) == ("quiet", "loud") else "gets quieter"
    if TESTS[5][1][2][TESTS[5][1][3]] != exp_speed or TESTS[5][2][2][TESTS[5][2][3]] != exp_loud:
        errs.append("lesson 5 tests 2 and 3 disagree with the listening data for Mountain King")
    if TESTS[5][3][2][TESTS[5][3][3]] != LISTEN[2]["first"][0]:
        errs.append("lesson 5 test 4 disagrees with the listening data for Beethoven")
    if EXIT[5][0][1][EXIT[5][0][2]] != exp_loud.replace("gets ", "") or EXIT[5][1][1][EXIT[5][1][2]] != aq["first"][0]:
        errs.append("lesson 5 exit ticket disagrees with the listening data")
    if sorted(L5_LINK_SHOWN) != list(range(4)) or L5_LINK_SHOWN == list(range(4)):
        errs.append("lesson 5 matching must be scrambled")
    want = {"A loud sound": "bigger", "A quiet sound": "smaller", "A high sound": "faster", "A low sound": "slower"}
    for a, b in L5_LINK:
        if want[a] not in b:
            errs.append(f"lesson 5 match '{a}' -> '{b}' is wrong")
    sm = sample_l5()
    mm = re.fullmatch(r"My favorite piece was (.+) because it was (\w+)\.", sm)
    if not mm or mm.group(2) not in L5_WORDS or mm.group(1) not in [d["piece"] for d in LISTEN] or mm.group(2) != aq["first"][0]:
        errs.append(f"lesson 5 sample sentence breaks its own rules: {sm}")
    # assessment
    m_, a_, l_ = AS_B_SAMPLE
    if m_ not in AS_B_MATERIALS or a_ not in AS_B_ACTIONS[m_] or l_ not in AS_B_LOOK or len(sample_as_b()) != 3:
        errs.append("assessment part B sample answer breaks the task rules")
    for q, opts, a, _ in AS_A:
        if not 0 <= a < len(opts):
            errs.append("assessment answer invalid")
    if AS_POINTS != 9:
        errs.append(f"assessment total changed: {AS_POINTS}")
    if sample_journal().split(" that ")[-1].rstrip(".").split()[-1] != "vibrate":
        errs.append("journal sample sentence wrong")
    # timing sums
    for t in (LISTING_TITLE,):
        if len(t) > 80:
            errs.append(f"title is {len(t)} characters")
    for L in range(1, 6):
        for s in STEPS[L]:
            for ref in re.findall(r"PG:(\w+)", s[3]):
                if ref not in IX:
                    errs.append(f"lesson {L}: reference to unknown page key {ref}")
    for blob in (STEPS, LNEED, LSAFE, LGOAL, LBIG):
        errs += grammar_errors(json.dumps(blob, ensure_ascii=False), "data")
    return errs


def key_text_errors(flat):
    errs = []
    blocks = key_blocks()
    for which in ("key1", "key2"):
        kp = flat[IX[which] - 1]
        for title, items in blocks[which]:
            if norm(title).lower() not in kp.lower():
                errs.append(f"{which}: heading '{title[:40]}' missing")
            for a, b in items:
                if norm(f"{a} {b}") not in kp:
                    errs.append(f"{which}: '{a} {b}' not printed")
    for L in range(1, 6):
        pa = flat[IX[f"l{L}a"] - 1]
        for stem, think, found, ans in TESTS[L]:
            if norm(stem) not in pa:
                errs.append(f"l{L}a: test text missing: {stem[:30]}")
            for o in think + found:
                if norm(o) not in pa:
                    errs.append(f"l{L}a: option '{o}' missing")
        px = flat[IX[f"l{L}x"] - 1]
        for q, o, a in EXIT[L]:
            if norm(q) not in px or any(norm(x) not in px for x in o):
                errs.append(f"l{L}x: exit ticket text missing")
        if px.lower().count("exit ticket") < 2:
            errs.append(f"l{L}x: two tickets expected")
    for w, d in VOCAB:
        if norm(w.upper()) not in flat[IX["wall"] - 1].upper() or norm(d) not in flat[IX["wall"] - 1]:
            errs.append(f"word wall lacks {w}")
    for q, opts, a, _ in AS_A:
        if norm(q) not in flat[IX["as1"] - 1]:
            errs.append(f"assessment lacks '{q}'")
    for nm, _, _ in [(s[1], 0, 0) for s in L2_STATIONS]:
        if nm not in flat[IX["l2b"] - 1]:
            errs.append(f"lesson 2 evidence page lacks {nm}")
    for t, _ in L1_SORT:
        if norm(t[0].upper() + t[1:]) not in flat[IX["l1b"] - 1]:
            errs.append(f"l1b: '{t}' missing")
    for c in SOUND_CARDS:
        if c[0] not in flat[IX["l4b"] - 1]:
            errs.append(f"l4b: '{c[0]}' missing")
    return errs


def verify_files():
    errs = []
    from pypdf import PdfReader
    from PIL import Image
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON, HERO]:
        if not os.path.exists(p):
            errs.append(f"missing {os.path.relpath(p, HERE)}")
    if errs:
        return errs
    gen_t = os.path.getmtime(os.path.join(HERE, "gen.py"))
    for p in [PDF, PREVIEW_PDF, COVER_PNG, *PREVIEW_PNGS, UPLOAD, TPT_JSON]:
        if os.path.getmtime(p) < gen_t:
            errs.append(f"{os.path.basename(p)} is older than gen.py: rebuild")
    for path, items in ((PDF, PLAN), (PREVIEW_PDF, PREVIEW_PICKS)):
        rd = PdfReader(path)
        if len(rd.pages) != len(items):
            errs.append(f"{os.path.basename(path)}: {len(rd.pages)} pages, expected {len(items)}")
        for i, pg_ in enumerate(rd.pages):
            w, h = float(pg_.mediabox.width), float(pg_.mediabox.height)
            if abs(w - 612) > 1 or abs(h - 792) > 1:
                errs.append(f"{os.path.basename(path)} p{i + 1}: {w:.0f}x{h:.0f}pt, not US Letter")
        errs += footer_errors(path)
        fonts = pdf_fonts(path)
        for name, emb in fonts:
            if emb != "yes":
                errs.append(f"{os.path.basename(path)}: font {name} not embedded")
            if not re.search(r"oswald|sourcesans", name.lower()):
                errs.append(f"{os.path.basename(path)}: unexpected font {name}")
        names = " ".join(n for n, _ in fonts).lower().replace(" ", "")
        for fam in ("oswald", "sourcesans3"):
            if fam not in names:
                errs.append(f"{os.path.basename(path)}: {fam} not found in PDF fonts")
    if not 30 <= TOTAL <= 40:
        errs.append(f"{TOTAL} pages: the brief asks for 30 to 40")
    rd = PdfReader(PDF)
    txt = [subprocess.run(["pdftotext", "-f", str(i + 1), "-l", str(i + 1), PDF, "-"], capture_output=True, text=True,
                          check=True).stdout for i in range(len(rd.pages))]
    flat = [norm(t) for t in txt]
    for i, t in enumerate(flat):
        if i > 0 and "Brian Lotze · Hudson Beat" not in t:
            errs.append(f"page {i + 1}: footer missing")
        if i > 0 and not re.search(rf"Page {i + 1}\s*$", t.strip()) and not re.search(rf"Page {i + 1}(?! \d)", t[-40:]):
            errs.append(f"page {i + 1}: page number in the footer is wrong")
    errs += key_text_errors(flat)
    for L in range(1, 6):
        sp = flat[IX[f"l{L}t"] - 1]
        mins = [int(x) for x in re.findall(r"(\d+) min\b", sp)]
        if sum(mins) != MIN_FULL[L] or len(mins) != len(STEPS[L]):
            errs.append(f"lesson {L} script minutes add to {sum(mins)} over {len(mins)} steps, not {MIN_FULL[L]}")
        if f"{MIN_SHORT[L]} minutes" not in sp or f"{MIN_FULL[L]} minutes" not in sp:
            errs.append(f"lesson {L} script lacks its short/full times")
        if len(re.findall(r"\bCORE\b", sp)) - 1 != sum(1 for s in STEPS[L] if s[1]) or sp.count("OPTIONAL") != sum(1 for s in STEPS[L] if not s[1]):
            errs.append(f"lesson {L} script: CORE/OPTIONAL tags do not match the data")
        for ref in set(re.findall(r"PG:(\w+)", " ".join(s[3] for s in STEPS[L]) + " " + " ".join(LNEED[L]))):
            if f"page {IX[ref]}" not in sp:
                errs.append(f"lesson {L} script does not point to {ref} (page {IX[ref]})")
        for kind in "ab":
            if f"Answers on page {IX['key1' if L <= 3 else 'key2']}" not in flat[IX[f"l{L}{kind}"] - 1]:
                errs.append(f"lesson {L}{kind}: answer key reference missing")
        for need in ("BIG QUESTION", "GOAL", "You need", "Safety", LBIG[L][:30]):
            if need.lower() not in sp.lower():
                errs.append(f"lesson {L} script lacks '{need}'")
    for L in range(1, 6):
        for src in ("notes", "overview"):
            if f"{MIN_SHORT[L]} / {MIN_FULL[L]} min" not in flat[IX[src] - 1] or prange(f"l{L}t", f"l{L}x") not in flat[IX[src] - 1]:
                errs.append(f"{src}: lesson {L} row (minutes or page range) missing")
    ov = flat[IX["overview"] - 1]
    for need in ("1-PS4-1", "Planning and Carrying Out Investigations", "PS4.A", "Cause and Effect", "aligned to NGSS 1-PS4-1"):
        if need not in ov:
            errs.append(f"overview lacks '{need}'")
    if "endorse" in " ".join(flat[:IX["terms"] - 1]).lower().replace("do not endorse", ""):
        errs.append("a page claims endorsement")
    tp = flat[IX["terms"] - 1]
    if "registered trademark of WestEd" not in tp or "do not endorse it" not in tp:
        errs.append("terms page lacks the NGSS notice")
    nt = flat[IX["notes"] - 1]
    if f"{TOTAL} pages" not in nt:
        errs.append("teacher notes: page count missing")
    for a, f, l, _ in PARTS:
        if f != l and prange(f, l) not in " ".join(flat[:IX["notes"]]) and a.startswith(("Lesson", "Listening", "What to say", "Unit")):
            errs.append(f"teacher notes: pages {prange(f, l)} not found")
    alltext = " ".join(flat).lower()
    for bad in BANNED:
        if re.search(rf"\b{bad}\b", alltext):
            errs.append(f"resource text mentions '{bad}'")
    if re.search(r"\bai\b", alltext) or "%" in alltext:
        errs.append("resource text mentions AI or a percentage")
    for i, t in enumerate(txt):
        errs += grammar_errors(t, f"page {i + 1}", prose=False)
    for m in re.finditer(r"\b[Pp]ages? (\d+)(?:–(\d+))?(?: and (\d+))?", " ".join(flat[1:])):
        for g in m.groups():
            if g and not 1 <= int(g) <= TOTAL:
                errs.append(f"cross-reference to page {g} does not exist")
    ptxt = [PdfReader(PREVIEW_PDF).pages[i].extract_text() for i in range(len(PREVIEW_PICKS))]
    if sum("PREVIEW" in t for t in ptxt) != len(PREVIEW_PICKS):
        errs.append("preview PDF: watermark missing on some pages")
    if any(k.startswith("key") for k in PREVIEW_PICKS):
        errs.append("preview PDF contains a key page")
    for p in [COVER_PNG, *PREVIEW_PNGS]:
        if Image.open(p).size != (2000, 2000):
            errs.append(f"{os.path.basename(p)}: not 2000x2000 (low-res build?)")
    tj = json.load(open(TPT_JSON))
    if tj["pages"] != len(rd.pages):
        errs.append("tpt.json pages != PDF pages")
    if tj["price"] != PRICE or tj["license_price"] != PRICE or not tj.get("tax_code"):
        errs.append("tpt.json price/license_price/tax_code")
    for k, f in tj["files"].items():
        if not os.path.exists(os.path.join(HERE, f)):
            errs.append(f"tpt.json file {k} missing: {f}")
    if not (1 <= len(tj["grades"]) <= 4 and 1 <= len(tj["subjects"]) <= 3 and 1 <= len(tj["tags"]) <= 6):
        errs.append("tpt.json grade/subject/tag counts out of range")
    opts = json.load(open(os.path.join(TPT, "TAG-OPTIONS.json")))["options"]
    for tg in tj["tags"]:
        if tg not in opts:
            errs.append(f"tag '{tg}' not in TAG-OPTIONS.json")
    so = json.load(open(os.path.join(TPT, "SUBJECT-OPTIONS.json")))
    so = so if isinstance(so, list) else so.get("options", [])
    for sb in tj["subjects"]:
        if sb not in so:
            errs.append(f"subject '{sb}' not in SUBJECT-OPTIONS.json")
    up = open(UPLOAD).read()
    m = re.search(r"^## 1\. Title\s*\n+```\n(.+?)\n```\n\((\d+) characters", up, re.M | re.S)
    if not m:
        errs.append("UPLOAD.md: title block or its character count not found")
    else:
        title = m.group(1).strip()
        if len(title) > 80 or int(m.group(2)) != len(title) or title != LISTING_TITLE:
            errs.append(f"UPLOAD.md: title length/count wrong ({len(title)})")
        low = title.lower()
        if not (low.startswith("science of sound") and "ngss 1-ps4-1" in low and "grade 1" in low and "vibration" in low):
            errs.append("title must lead with Science of Sound and carry Grade 1, Sound and Vibration and NGSS 1-PS4-1")
    m2 = re.search(r"^## 2\. Description\s*\n+```\n(.+?)\n```", up, re.M | re.S)
    if not m2:
        errs.append("UPLOAD.md: description block missing")
    else:
        d = m2.group(1)
        low = d.lower()
        if any(re.search(rf"\b{b}\b", low) for b in BANNED) or re.search(r"\bai\b", low):
            errs.append("UPLOAD.md: description uses a banned word")
        for need in (f"({TOTAL} pages", "leave a rating", "Follow the Hudson Beat store", "registered trademark of WestEd", "aligned to NGSS 1-PS4-1",
                     "No audio, video or copyrighted material", f"{ALL_LO} to {ALL_HI} minutes", "no music training", "check its own license"):
            if need.lower() not in low:
                errs.append(f"UPLOAD.md: description lacks '{need}'")
        if re.search(r"\bendorse(d|s)? by|\bapproved by|\bofficial\b", low.replace("do not endorse it", "")):
            errs.append("UPLOAD.md: description claims endorsement")
        pg_counts = [int(x) for x in re.findall(r"\((\d+) pages?\)", d.split("WHAT'S INCLUDED", 1)[1].split("HOW IT WORKS")[0])]
        if sum(pg_counts) != TOTAL:
            errs.append(f"UPLOAD.md: described page counts add to {sum(pg_counts)}, not {TOTAL}")
        errs += grammar_errors(d, "UPLOAD description")
    for need in (f"${PRICE}", f"{TOTAL} pages"):
        if need not in up:
            errs.append(f"UPLOAD.md: missing '{need}'")
    for f in ("release", "uploaded", "QA.md"):
        if os.path.exists(os.path.join(HERE, f)):
            errs.append(f"{f} exists: not written by the builder")
    errs += verify_images()
    errs += verify_layout()
    return errs


def check():
    errs = verify_data() + verify_files()
    if errs:
        print("CHECK FAILED")
        print("\n".join(" - " + e for e in errs))
        sys.exit(1)
    nk = sum(len(i) for v in key_blocks().values() for _, i in v)
    print(f"CHECK OK: {nk} printed answers read back from the two key pages and equal to the data; 5 lessons of "
          f"{'/'.join(f'{MIN_SHORT[L]}-{MIN_FULL[L]}' for L in range(1, 6))} min with CORE/OPTIONAL tags and minutes checked; "
          f"wiggle pictures, vibration rules, listening data and sample answers consistent; sentences grammar-checked; "
          f"{TOTAL} Letter pages, footers, page references ok; only Oswald/Source Sans 3, all embedded; preview {len(PREVIEW_PICKS)} watermarked pages, no key page, "
          f"watermark clear of answer boxes; hero unmodified; images 2000x2000, edges ok; layout ok; tpt.json and UPLOAD.md ok.")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        build()

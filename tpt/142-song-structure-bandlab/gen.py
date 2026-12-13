#!/usr/bin/env python3
"""BandLab project kit: Song Structure in BandLab, a pop song form unit (TpT 142): the teacher resource, the intro deck and the listing files.

    python3 gen.py            build everything into this folder (also writes UPLOAD.md)
    python3 gen.py --lowres   same, but square images at scale 1 and small page shots (self-check only; --check rejects it)
    python3 gen.py --check    verify content and layout: the model 32-bar form (ten sections, bars add up to 32, start bars and start seconds at 120 BPM, 2 s a bar, 64 s in all),
                              the layer plan (counts per section, the chorus has the most layers, the verse fewer, the outro fewer), seconds per beat, per bar, per 8 bars and per 32 bars at four tempos
                              (exact fractions, an independent float method and hand-typed values), the drawings recounted from the data, 'Step N' references, page references computed from the plan,
                              class badges, drawings rendered alone on a transparent ground (no ink within 4 px of the edge), files, fonts, fit and overlap, dead space, footer gap, black-box padding,
                              cover and preview edges, banned strings, tpt.json and UPLOAD.md

An ORIGINAL Hudson Beat project (dmp2.ORIGINAL = True), a port of the idea of 010 (song form: intro, verse, pre-chorus, chorus, bridge, outro) for the free, web-based BandLab Studio. Students learn an original
"form map" vocabulary, map a song they hear by ear, plan a 32-bar form with a layer plan, build loops or their own beat in BandLab, arrange them over 32 bars at 120 BPM (64 seconds), label every section on
the timeline, mix, export a mixdown, present and reflect. No audio ships and no existing song is named. The hero is a form-map drawing made in code. The shared builder is forked here as dmp2.py (the shared
copy in ../_dmp2_common is untouched) so the kit can name another program and list grades 7-12.
"""
import json
import math
import os
import re
import subprocess
import sys
from fractions import Fraction
from html import escape

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dmp2 as D  # noqa: E402

ORIGINAL = True
DAW = "BandLab"
SLUG = "song-structure-bandlab-project"
TITLE = "Song Structure"
ACCENT = "#C2410C"          # this product's single accent: burnt orange
ACC_LIGHT = "#FBE3D3"
PRICE = "8.00"
CLASSES = 4
GRADES_TEXT = "7–12"
GRADES_OK = True            # dmp2.py (forked here) accepts this kit's grade list
GRADE_SLUGS = ["7th-grade", "8th-grade", "9th-grade", "10th-grade"]     # TpT takes at most four grades; the listing text says 7-12
TAGS = ["Project-based Learning", "Projects", "Unit Plans", "Career and Technical Education", "Activities", "Printables"]     # exact entries of tpt/TAG-OPTIONS.json, none a heading
SUBJECTS = ["Music", "Music Composition", "Computer Science - Technology"]     # all in SUBJECT-OPTIONS.json, none a heading
ANSWER_KEY = None
LISTING_TITLE = "BandLab Song Structure Unit | Pop Song Form Project | Music Tech Gr 7-12"
DESC_START = "BandLab song structure unit for middle and high school music technology:"
DESC_MUST = ["32 bars", "120 BPM", "64 seconds", "pre-chorus", "bridge", "free", "no audio"]
ZIP_DIR = "Song Structure in BandLab - Hudson Beat"
ZIP_DATE = (2026, 12, 13, 12, 0, 0)
TYPE = "Original Project"
PROJ_LINE = "Music Technology | <i>Plan a 32-bar pop song form, build it from loops or your own beat, and label every section</i> | 4 class periods"
DECK_STRAP = "A song form unit"
REFLECT_ROW = "Presentation &amp; Reflection"
TRADEMARK = ("BandLab is a trademark of its owner, named only to describe compatibility; this resource is not affiliated with or endorsed by BandLab. "
             "It contains no BandLab logos, screenshots or content.")
REF_NOTE = ("Written from BandLab’s public help pages and blog. BandLab changes its Studio from time to time and the web and phone apps differ, so check each step in your own Studio before you teach it. "
            "BandLab is named only to describe what the project needs; this resource is not affiliated with or endorsed by BandLab, and it shows no BandLab logo or screenshot.")
# split so this file never contains them (the --check scan reads every file in this folder)
BANNED_EXTRA = ["Rud" + "olph", "Fro" + "sty", "Gri" + "nch", "Santa Claus " + "Is", "Jingle Bell " + "Rock", "Feliz " + "Navidad",
                "Mari" + "ah Carey", "Spoti" + "fy", "You" + "Tube", "Nin" + "tendo", "Ro" + "land", "Ab" + "leton", "FL " + "Studio", "Sound" + "Cloud", "Tik" + "Tok",
                "Pro " + "Tools", "Chat" + "GPT", "Ale" + "xa", "Si" + "ri", "Garage" + "Band", "Logic" + " Pro", "Apple" + " Loops", "Billie" + " Jean", "Michael" + " Jackson",
                "Beat" + "les", "Dis" + "ney", "Bill" + "board", "Ben" + "sound", "Sound" + "trap", "Chrome" + "book", "Google" + " Drive", "Can" + "va", "Wik" + "ipedia",
                "Blinding" + " Lights", "Anti" + "-Hero", "Uptown" + " Funk", "Levi" + "tating", "good 4" + " u", "Crazy" + " 8", "Taylor" + " Swift", "The" + " Weeknd"]

# ================================================================ page plan (cover, teacher pages 2-9, student pages 10-21, terms 22)
PLAN = ["cover", "howto", "overview", "setup", "pacing", "tn1", "tn2", "logicref", "example",
        "kit", "listen", "beat", "groove", "form", "proj1", "proj2", "proj3", "rubric", "vocab", "present", "reflect", "terms"]


def pg(k):
    return PLAN.index(k) + 1


# ================================================================ the music (every number is verified in --check)
F = Fraction
BPM = 120
BEATS_BAR = 4
TOTAL_BARS = 32
TEMPOS = (80, 100, 120, 128)                # the timing table's rows
# the model form: (name, letter, bars); the unit's worked example and the drawings use it
FORM = [("Intro", "I", 2), ("Verse", "V", 4), ("Pre-chorus", "P", 2), ("Chorus", "C", 4), ("Verse", "V", 4),
        ("Pre-chorus", "P", 2), ("Chorus", "C", 4), ("Bridge", "B", 4), ("Chorus", "C", 4), ("Outro", "O", 2)]
SECTIONS = []
_b = 1
for _nm, _lt, _n in FORM:
    SECTIONS.append((_nm, _lt, _b, _b + _n - 1, _n))
    _b += _n
TRACKS = [("D", "DRUMS"), ("B", "BASS"), ("C", "CHORDS"), ("L", "LEAD")]
# the worked example's layer plan: which layers play in each section (the chords never stop, so their regions carry the section names)
EX_LAYERS = ["C", "BC", "DBC", "DBCL", "BC", "DBC", "DBCL", "CL", "DBCL", "C"]
LETTER_NAME = {"I": "Intro", "V": "Verse", "P": "Pre-chorus", "C": "Chorus", "B": "Bridge", "O": "Outro"}
TINT = "#F2B48F"           # a light tint of the accent (pre-chorus blocks)
GREY = "#D9D9D9"           # intro and outro blocks


def spb_at(bpm):
    return F(60, bpm)


def bar_len(bpm):
    return BEATS_BAR * spb_at(bpm)


def rnd(x, nd):
    s = F(10) ** nd
    return F(math.floor(F(x) * s + F(1, 2)), 1) / s


def dec(x, nd):
    return f"{float(rnd(x, nd)):.{nd}f}".replace("-", "−")


def fmt(x):
    x = float(x)
    x = round(x + 1e-9, 4)
    return f"{x:.0f}" if x == int(x) else f"{x:g}"


def padded(body, W, H, M=10):
    """Wrap a drawing's body with M units of clear padding on all four sides (wider than the thickest outer stroke), so no edge pixel is ever inked."""
    return f'<g transform="translate({M},{M})">{body}</g>', W + 2 * M, H + 2 * M


def bar_start(b):
    """Seconds from the start to the start of bar b (b may be 33: the end of bar 32); every bar lasts 240 / 120 = 2 s."""
    return (b - 1) * bar_len(BPM)


def piece_len():
    return bar_start(TOTAL_BARS + 1)


def beats_total():
    return TOTAL_BARS * BEATS_BAR


def layers_of(i):
    return len(EX_LAYERS[i])


# ================================================================ the project text (original; students read these pages)
OVERVIEW = ("Plan and build a song form in BandLab. Students learn an original form map (intro, verse, pre-chorus, chorus, bridge, outro), map a song they hear by ear, "
            "then plan a 32-bar form at 120 BPM, which lasts 64 seconds, with a layer plan that builds into each chorus. They build loops or their own beat in BandLab, arrange them over the 32 bars, "
            "label every section on the timeline, mix, export a mixdown, present it and reflect. Nobody needs to read notation.")
GOALS = ["Name the six parts of a pop song form, say what each does, and spot them when you listen",
         "Work out bars and seconds: at 120 BPM a bar lasts 2 seconds, so 32 bars last 64 seconds",
         "Plan a 32-bar form and a layer plan, so the chorus is the biggest section and each section starts clearly",
         "Build, arrange and label the form in BandLab, mix it, and explain your choices to classmates"]
VOCAB = [("Song form", "The plan of a song: which sections it has, in what order, and how long each lasts"),
         ("Section", "One part of a song that lasts a set number of bars, such as a verse or a chorus"),
         ("Verse", "The steady part that sets the scene; it comes back with new words or small changes"),
         ("Pre-chorus", "A short build that leans toward the chorus, often with more energy"),
         ("Chorus", "The main idea of the song; the biggest, most repeated section"),
         ("Bridge", "A late section that sounds different, to give contrast before the last chorus"),
         ("Intro and outro", "The start that sets the mood, and the ending that winds the song down"),
         ("Layer", "One sound or track that plays in a section, such as drums, bass, chords or a lead")]
REQS = ["Hear a song your teacher plays and map its sections by ear (page @LISTEN)",
        "Work out bars and seconds at 120 BPM and fill in the timing table (page @BEAT)",
        "Plan a 32-bar form that uses all six section types, with the chorus at least twice (page @GROOVE)",
        "Plan your layers: the chorus has more layers than the verse, and the outro has fewer than the chorus (page @GROOVE)",
        "Build loops or your own beat in BandLab and arrange them over 32 bars, 64 seconds (page @FORM)",
        "Label every section on the timeline in BandLab (page @FORM)",
        "Mix, export a mixdown, present your song and complete the reflection (pages @FORM, @PRESENT and @REFLECT)"]
FILE_NAME = "“Your Name – Song Structure”"
STEP_NAMES = ["Learn the parts of a song", "Work out bars and seconds", "Plan your 32-bar form", "Build your sections", "Arrange and label", "Mix and export", "Present &amp; get feedback"]
STEPS = ["<b>Learn the parts of a song</b> — Name the six parts of a form, say what each does, and map a song you hear by ear (pages @KIT and @LISTEN)",
         "<b>Work out bars and seconds</b> — At 120 BPM a bar lasts 2 seconds; work out when each section starts and fill in the timing table (page @BEAT)",
         "<b>Plan your 32-bar form</b> — Choose your sections and bar counts, make them add up to 32, and plan the layers in each section (page @GROOVE)",
         "<b>Build your sections</b> — In BandLab, set 120 BPM, then add loops from the loop library or build a beat in the Drum Machine, a few short layers that fit together (page @FORM)",
         "<b>Arrange and label</b> — Place the layers over bars 1–32 as planned, using copy, repeat and slice, and name each section on the timeline (page @FORM)",
         "<b>Mix and export</b> — Set volume and pan so every layer can be heard, then export a mixdown of the 32 bars (page @FORM)",
         "<b>Present &amp; get feedback</b> — Write three questions for classmates. Play your song, point out each section, "
         "and answer at least 2 of each classmate’s questions. Then reflect (page @REFLECT)."]
TIPS = ["Say the section names out loud as you listen. If you can name it, you can plan it.",
        "Start small: build the verse and the chorus first, then add the rest.",
        "Add or remove one layer at a time and listen after each change, so you know what it did.",
        "Turn things down before you turn anything up, and keep a little room in the volume."]
CHECK = ["Exported mixdown of your 32 bars, about 64 seconds long",
         "Your BandLab project saved in your account",
         f"Files named correctly: {FILE_NAME}",
         "Form and layers planned on page @GROOVE",
         "Rubric self-score done (page @RUBRIC)",
         "I can say what changes between my verse and my chorus"]
RUBRIC_NOTE = "Each category is scored 1–5. Score yourself first; the final grade is the average of your score and your teacher’s."
LEVELS = [1, 2, 3, 4, 5]
RUBRIC = [
    ("Form & Sections", ["No form plan", "A form plan, but it has fewer than four of the six section types, or the bars do not add up to 32",
                         "All six section types, the chorus at least twice, and the bars add up to 32",
                         "Correct, and each section’s job is clear from how it sounds", "Correct and confident; you can say why each section has the length you chose"]),
    ("Layers & Arrangement", ["No layer plan", "Layers added, but the sections sound alike",
                              "The chorus has more layers than the verse, and the outro has fewer than the chorus",
                              "A clear build into each chorus and a bridge that sounds different from the chorus",
                              "Layers build and release on purpose; you can point to the bars where they change"]),
    ("Timing & Labels", ["No labels on the timeline", "Some sections labeled, or the project is not 32 bars",
                         "32 bars at 120 BPM, 64 seconds, and every section labeled on the timeline",
                         "Correct, and the labels match your plan and the start time of every section", "Correct and checked: you can give any section’s start in bars and seconds"]),
    ("Mix & Sound", ["Nothing can be heard clearly", "Some layers are too loud or too quiet, or the sound is crunchy", "Every layer can be heard and nothing sounds crunchy or distorted",
                     "Clear levels, with the main layer strongest in each section; pan used on purpose", "A balanced mix with sounds chosen on purpose for the mood"]),
    ("Presentation & Reflection", ["Presentation or reflection missing", "A short presentation, or a thin reflection", "A presentation that points out each section, and a completed reflection",
                                   "A clear presentation, specific answers to classmates and a thoughtful reflection", "A confident presentation, thoughtful answers and an insightful reflection"]),
]
RUBRIC_TOTAL = 25
RUBRIC_SHORT = ["All six sections, 32 bars, chorus twice",
                "A build into each chorus, a different bridge",
                "32 bars, 64 seconds, every section labeled",
                "Every layer heard, with nothing crunchy",
                "A clear talk and an insightful reflection"]
RUBRIC_SLIDE_LINE = "Scored 1–5 · final grade = average of your score and mine, out of 25"
RUBRIC_ROW_PITCH = 0.86
RUBRIC_LINE_Y = 6.3

# ================================================================ teacher notes
TN_REINFORCES = ("Teaches song form by making it audible and buildable. Students name the six parts of a pop form, hear them in a song, work out what 120 BPM means in bars and seconds, "
                 "plan a 32-bar form with a layer plan, arrange and label it in BandLab, and finish with a first mixing lesson in volume and pan.")
STRUGGLES = ["The sections all sound alike: ask which layer changes at each section start, and use the layer plan on page @GROOVE; the chorus should have the most layers and the verse fewer.",
             "The bars do not add up to 32: have the student add the bar counts down the plan on page @GROOVE and check that the last section ends at bar 32; the model form is on page @KIT.",
             "The labels or section starts are in the wrong place: use the timing table on page @BEAT; bar b starts at (b − 1) × 2 seconds, so bar 9 starts at 16 seconds.",
             "The export is the wrong length or has silence at the end: keep everything inside bars 1 to 32, and check the length of the exported file against 64 seconds (page @FORM)."]
VAR_EASY = ("Use the model form on page " + str(pg("kit")) + " exactly, with three layers (bass, chords and drums), and have students only arrange and label it. "
            "If time is short, use a 16-bar form with one chorus: intro 2, verse 4, pre-chorus 2, chorus 4, bridge 2 and outro 2, which lasts 32 seconds at 120 BPM.")
VAR_HARD = ("Ask for a form the model does not use: a different order, a second bridge, or a section of a length not used in the model, and a layer plan that explains it; "
            "or have students add automation of volume if their version has it (page " + str(pg("form")) + ").")
RESOURCES = [("Kit and listen pages (pages @KIT and @LISTEN)",
              "The six parts of a song with their jobs, the model 32-bar form map, and a listening page to map a song you choose."),
             ("Bars page (page @BEAT)",
              "Seconds per beat, bar, 8 bars and 32 bars at four tempos, the formulas, and the model form’s start bars and start seconds."),
             ("Plan page (page @GROOVE)",
              "A blank form-and-layer plan with the rules to check: 32 bars, six section types, chorus twice, the chorus with the most layers."),
             ("Build page (page @FORM)",
              "A blank 32-bar strip to label, the build, arrange and label steps in BandLab, and mix and export checklists."),
             ("BandLab quick reference and worked example (pages @LOGICREF and @EXAMPLE)",
              "Where to find each tool, hedged where versions differ, and an invented plan with its layer map and section times.")]
TN_NOTE = ("A good listening day: play about a minute of a song your class knows and ask two questions. Where does the energy change, and what would you call that part? "
           "If a student is lost, count bars together, one two three four, and stop each time something new starts. This resource includes no recordings and names no song.")
GRADING = ["The rubric: five categories, each scored 1–5, /25 (page @RUBRIC). Students score themselves first; the final grade is the "
           "average of their score and yours.",
           "Form & Sections (rubric row 1): compare the plan on page @GROOVE with the exported song; all six section types, a chorus at least twice, bars adding up to 32.",
           "Layers & Arrangement (rubric row 2): listen for a build into each chorus; compare the layers with the plan (page @GROOVE).",
           "Timing & Labels (rubric row 3): play the exported file and find each section; check about 64 seconds and that the timeline labels match the plan (page @FORM).",
           "Mix & Sound (rubric row 4): listen for clear levels and no crunch (page @FORM).",
           "Presentation & Reflection (rubric row 5): the talk, the feedback questions and the Reflection page are the evidence (pages @PRESENT and @REFLECT)."]

SONG_NOTE = ("No audio, recordings, lyrics, notation, loops, drum kits, presets or BandLab project files are included, and no existing song is reproduced or named. "
             "You choose any song for the listening page; students make every sound in BandLab themselves. "
             "The form map vocabulary, the plan pages, the layer plan and the worked example are original to this kit.")
VOICE_NOTE = ("Every form in this kit is original and described by its features (how long each section is and which layers play). Students use only the sounds and loops that BandLab provides, "
              "and they plan their own songs. They do not copy an existing song, and no song is named in this kit.")
CREDITS = ["The form map vocabulary, planning pages, layer plan, checklists and worked example: original work, Hudson Beat. The numbers are computed in code and checked. "
           "No recording, notation of an existing song, loop, drum kit, preset or BandLab project is included.",
           "The cover drawing and the form maps are made in code. No audio, video, album art, screenshots, logos, presets or templates from other sources are included. No student work is included."]
LOGIC_INTRO = ("Where to find the tools this project uses in BandLab’s Studio. Demonstrate what your class needs on Classes 1 and 2 and then let students work. "
               "Names come from BandLab’s public help pages and blog; labels move between versions and between the web and the phone app, so check yours.")
LOGIC_REF = [("Open the Studio", "BandLab’s Studio runs in a web browser, so nothing is installed. Students usually sign in to a BandLab account (check what your school allows), then start a new project. "
              "Headphones are best."),
             ("Tempo and metronome", "In the Studio on the web, open the arrow beside the Metronome icon in the transport bar to find the metronome and tempo settings, and enter 120 BPM in the tempo box, if your version has it. "
              "On a phone the same settings are under the Studio’s Settings icon. BandLab may limit the tempo range, so check that your version accepts 120 BPM."),
             ("Add loops", "BandLab has a library of loops (called BandLab Sounds, with Loop Packs, in its help pages). In a project, open the loop library, if your version has it (for example BandLab Sounds or Browse Loops; the button’s name and place vary by version), and browse the Loop Packs, then add the loop you want; "
              "on the web you can also drag or double-click a loop from the BandLab Sounds library into the Studio, if your version has it. On a phone, look for Browse Loops. Pick a few short loops that fit together."),
             ("Or build your own beat", "Choose Add Track, then Drum Machine, pick a kit, then pick a pattern with the A to H selector and click boxes in the grid to switch hits on. "
              "A kit may come with ready-made patterns; students can use them, change them or draw their own. A Drum Machine is one layer of the song, not the whole project."),
             ("Name your tracks", "Use the three-dot menu beside each track in the track list (or in Mix View on a phone) and choose Rename, if your version has it. Names such as Drums, Bass, Chords and Lead make the plan easy to follow."),
             ("Place and repeat regions", "Select a region, right-click and choose Copy (or press Ctrl or Cmd with C on the web), then paste it at a later bar. Or, on the web, drag the Loop control at the top right of a region to the right to repeat it, if your version has it. "
              "Use the ruler to check where each region starts: bar 1 is the start of the project."),
             ("Slice and label sections", "Move the playhead to where a section starts, right-click the region and choose Slice (on the web the S key does the same), if your version has it; on a phone tap the region and choose Slice. "
              "To name a region, right-click it and choose Rename Region, or click its name (BandLab’s web Studio only). Name the regions on the track that plays all the way through. "
              "If your version cannot rename regions, write the section names on the printed form map instead."),
             ("Volume and pan", "Each track has a volume fader and a pan knob: in the track header or in Mix View, depending on your version. Drag volume down before up and keep the main layer in each section strongest. "
              "Volume and pan changes over time (automation) are optional: the Automation button above the track headers, or the A key on the web, if your version has it."),
             ("Save and export a mixdown", "Check the project has saved to your BandLab account before closing the tab. For an audio file, use the project menu at the top left of the Studio, then Download, then Mixdown As, and pick a format from the list "
              "(the formats vary, so tell students which one to choose). Keep everything within bars 1 to 32 and check the length of the file you get.")]
PRESENT_CHECK = [f"Files named {FILE_NAME}; the exported mixdown handed in",
                 "Reflection page done (page @REFLECT)", "Three questions for classmates written",
                 "Rubric self-score done (page @RUBRIC)"]
VOCAB_PROMPT = "Where it shows up in my song:"
TN1_EXTRA = (
    '<div class="box acc-b" style="margin-top:4pt"><span class="k">Where this kit helps with each struggle</span><ul style="margin:0">'
    '<li style="font-size:12.4pt;margin-bottom:4pt">Sections that sound alike: the plan page (page @GROOVE) has a layer plan for every section.</li>'
    '<li style="font-size:12.4pt;margin-bottom:4pt">Bars that do not add up: the plan page has a bars column and a total to check, and the model form is on page @KIT.</li>'
    '<li style="font-size:12.4pt;margin-bottom:4pt">Labels in the wrong place: the bars page (page @BEAT) gives every start time.</li>'
    '<li style="font-size:12.4pt;margin-bottom:0">The wrong length: the build page (page @FORM) has the export checklist.</li></ul></div>')
TN1_SIZE = 12.6
PROJ_SIZE = 11.9
VOCAB_GAP = 5
LOGIC_SIZE = 8.9
PROJ1_EXTRA = ""
RUBRIC_EXTRA = ""

# ================================================================ the worked example: an invented plan
EX_WEAK = "I will make a really long song with lots of parts. I will copy the parts of a song I like, put loops on top and make it as loud as I can."
EX_STRONG = ("My song is at 120 BPM, so a beat is 0.5 seconds and a bar is 2 seconds. My form has ten sections in 32 bars: intro 2, verse 4, pre-chorus 2, chorus 4, verse 4, pre-chorus 2, chorus 4, bridge 4, chorus 4 and outro 2. "
             "The first chorus starts at bar 9, which is 16 seconds, and the bridge starts at bar 23, which is 44 seconds. I have four layers: chords, bass, drums and a lead. "
             "The chords play the whole way through, so I name the regions on the chords track with the section names. The verse adds the bass, the pre-chorus adds the drums, the chorus adds the lead, "
             "the bridge drops the bass and drums, and the outro is the chords alone. I will keep the chorus layers balanced and pan the lead a little to the right.")
EX_QUESTIONS = ["Could you hear the build into each chorus?",
                "How did the bridge differ from the chorus?",
                "Did the ending feel finished?"]
EX_NOTE = ("the chords never stop, so the song holds together, and each new layer arrives at the start of a section, so a listener hears exactly where the parts begin")


# ================================================================ drawings (all in code; labels logged for the fit check)
GL = 170                   # width of the row-label column in the maps
BLOCK_FILL = {"I": GREY, "V": "#000", "P": TINT, "C": ACCENT, "B": "#fff", "O": GREY}
BLOCK_INK = {"I": "#000", "V": "#fff", "P": "#000", "C": "#fff", "B": "#000", "O": "#000"}


def form_body(W=1600, name="form"):
    """The model form map: ten blocks (one letter and the bar count), the 32 bars numbered, the start time of every section, and a legend."""
    out = []
    gw = W - GL - 12
    bw = gw / TOTAL_BARS
    y1, y2, y3 = 10, 108, 168
    for nm, lt, a, z, n in SECTIONS:
        x = GL + (a - 1) * bw
        w = n * bw
        out.append(f'<rect class="sec" x="{x + 2:.1f}" y="{y1}" width="{w - 4:.1f}" height="84" rx="10" fill="{BLOCK_FILL[lt]}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x + w / 2, y1 + 44, lt, 44, 700, fill_=BLOCK_INK[lt]))
        out.append(D.t_(x + w / 2, y1 + 72, str(n), 26, 600, "Source Sans 3", fill_=BLOCK_INK[lt]))
        D.lab(name + " blocks", lt, 44, w - 24)
    for b in range(1, TOTAL_BARS + 1):
        x = GL + (b - 1) * bw
        out.append(f'<rect class="bar" x="{x:.1f}" y="{y2}" width="{bw:.1f}" height="44" fill="{"#EDEDED" if ((b - 1) // 2) % 2 == 0 else "#fff"}" stroke="#000" stroke-width="{3 if b in (s[2] for s in SECTIONS) else .9}"/>')
        out.append(D.t_(x + bw / 2, y2 + 31, str(b), 22, 700))
    out.append(f'<rect x="{GL}" y="{y2}" width="{gw:.1f}" height="44" fill="none" stroke="#000" stroke-width="4"/>')
    for lbl, yy in (("FORM", y1 + 52), ("BAR", y2 + 31), ("TIME", y3 + 20)):
        out.append(D.t_(GL - 16, yy, lbl, 28, 700, anchor="end"))
        D.lab(name + " lanes", "FORM", 28, GL - 24)
    marks = [s[2] for s in SECTIONS] + [TOTAL_BARS + 1]
    for k, b in enumerate(marks):
        x = GL + (b - 1) * bw
        anchor = "start" if k == 0 else ("end" if k == len(marks) - 1 else "middle")
        s = f"{fmt(bar_start(b))} s"
        out.append(f'<line x1="{x:.1f}" y1="{y2 + 44}" x2="{x:.1f}" y2="{y3 - 6}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x, y3 + 22, s, 26, 700, anchor=anchor))
    # legend: the six letters with their names
    ly = y3 + 70
    lx = GL
    step = gw / 6
    for i, lt in enumerate("IVPCBO"):
        x = lx + i * step
        out.append(f'<rect class="key" x="{x:.1f}" y="{ly}" width="34" height="34" rx="6" fill="{BLOCK_FILL[lt]}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x + 17, ly + 26, lt, 24, 700, fill_=BLOCK_INK[lt]))
        out.append(D.t_(x + 46, ly + 26, LETTER_NAME[lt], 26, 600, "Source Sans 3", anchor="start"))
        D.lab(name + " legend", LETTER_NAME[lt], 26, step - 58)
    cap = "The number in each block is its bars. 32 bars = 128 beats = 32 × 2 s = 64 s at 120 BPM"
    out.append(D.t_(GL + gw / 2, ly + 78, cap, 26, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 26, gw)
    return padded("".join(out), W, ly + 92, 14)


def layers_body(W=1600, name="layers"):
    """The worked example's layer map: four layer rows over the 32 bars, the section letters above and the layer count of each section below."""
    out = []
    gw = W - GL - 12
    bw = gw / TOTAL_BARS
    rh = 54
    top = 70
    for nm, lt, a, z, n in SECTIONS:
        x = GL + (a - 1) * bw
        w = n * bw
        out.append(f'<rect x="{x + 2:.1f}" y="6" width="{w - 4:.1f}" height="50" rx="8" fill="{BLOCK_FILL[lt]}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x + w / 2, 42, lt, 36, 700, fill_=BLOCK_INK[lt]))
    for r, (tk, tn) in enumerate(TRACKS):
        yy = top + r * rh
        out.append(D.t_(GL - 16, yy + rh * 0.66, tn, 26, 700, anchor="end"))
        D.lab(name + " lanes", "CHORDS", 26, GL - 24)
        for b in range(TOTAL_BARS):
            x = GL + b * bw
            out.append(f'<rect x="{x:.1f}" y="{yy}" width="{bw:.1f}" height="{rh}" fill="{"#EDEDED" if (b // 2) % 2 == 0 else "#fff"}" stroke="#000" stroke-width=".9"/>')
        for i, (nm, lt, a, z, n) in enumerate(SECTIONS):
            if tk in EX_LAYERS[i]:
                x = GL + (a - 1) * bw
                out.append(f'<rect class="lay" x="{x + 3:.1f}" y="{yy + 7}" width="{n * bw - 6:.1f}" height="{rh - 14}" rx="8" fill="{ACCENT if tk == "L" else (TINT if tk == "D" else "#555")}" stroke="#000" stroke-width="3"/>')
    yb = top + 4 * rh
    out.append(f'<rect x="{GL}" y="{top}" width="{gw:.1f}" height="{4 * rh}" fill="none" stroke="#000" stroke-width="4"/>')
    out.append(D.t_(GL - 16, yb + 34, "LAYERS", 26, 700, anchor="end"))
    for i, (nm, lt, a, z, n) in enumerate(SECTIONS):
        x = GL + (a - 1) * bw + n * bw / 2
        out.append(D.t_(x, yb + 38, str(layers_of(i)), 34, 700))
    cap = "Layers playing in each section: 1, 2, 3, 4, 2, 3, 4, 2, 4, 1. The chords never stop"
    out.append(D.t_(GL + gw / 2, yb + 92, cap, 26, 600, "Source Sans 3"))
    D.lab(name + " cap", cap, 26, gw)
    return padded("".join(out), W, yb + 106, 14)


def hero_body():
    """The hero: the model form drawn as blocks over layered rows (no text, no instruments)."""
    W, H = 760, 520
    out = [f'<rect x="3" y="3" width="{W - 6}" height="{H - 6}" rx="40" fill="#fff" stroke="#000" stroke-width="8"/>']
    gx, gw = 52, W - 104
    bw = gw / TOTAL_BARS
    for nm, lt, a, z, n in SECTIONS:
        x = gx + (a - 1) * bw
        out.append(f'<rect x="{x + 2:.1f}" y="62" width="{n * bw - 4:.1f}" height="92" rx="9" fill="{BLOCK_FILL[lt]}" stroke="#000" stroke-width="5"/>')
    for r, (tk, tn) in enumerate(TRACKS):
        yy = 190 + r * 70
        out.append(f'<rect x="{gx}" y="{yy}" width="{gw}" height="52" rx="10" fill="#F1F1F1" stroke="#000" stroke-width="2.5"/>')
        for i, (nm, lt, a, z, n) in enumerate(SECTIONS):
            if tk in EX_LAYERS[i]:
                x = gx + (a - 1) * bw
                out.append(f'<rect x="{x + 3:.1f}" y="{yy + 6}" width="{n * bw - 6:.1f}" height="40" rx="8" fill="{ACCENT if tk == "L" else (TINT if tk == "D" else "#555")}" stroke="#000" stroke-width="4"/>')
    return padded("".join(out), W, H, 12)


DRAWINGS = {"hero": hero_body, "form": lambda: form_body(1600, "form deck"), "layers": lambda: layers_body(1600, "layers deck")}
DRAWING_PX = {"hero": 1300, "form": 2000, "layers": 2000}
SIDE = {"form": ["32 bars at 120 BPM last 64 seconds", "First chorus: bar 9, at 16 seconds"],
        "layers": ["The verse has 2 layers, the chorus 4", "The chords play all 32 bars"]}
# extra drawings used on pages only, rendered alone on a transparent ground by --check as well
PAGE_DRAWINGS = {"kit-page": lambda: form_body(1600, "kit page"), "ex-page": lambda: layers_body(1600, "ex page")}


def label_extras():
    for k, fn in PAGE_DRAWINGS.items():
        fn()


def fig(drawing, pct=100, mb=3):
    """A drawing at pct percent of the page width, centred."""
    return f'<div style="width:{pct}%;margin:0 auto {mb}pt">{D.body_svg(drawing)}</div>'


# ================================================================ intro deck: (class, kind, title, body, speaker notes)
SLIDES = [
    (1, "title", "Song Structure", "A song form unit in BandLab",
     "Class 1, the first minute. No audio is included in this deck. Open with the idea: songs are built from parts, and you will plan a song form and build it in BandLab, a music program that runs in a web browser. "
     "By the end you will have a 32-bar song in the form you planned, with every section labeled on the timeline, and you will have mixed it and played it for the class. Nobody needs to read music. "
     "BandLab is named only to describe the program this project needs; check each step in your own Studio before class."),
    (1, "listen", "Where does it change?", "Think, then share|Teacher: play about a minute of a song you choose. No recording is included.|"
     "Where did the music change?|Which part felt the biggest?|What would you call each part?",
     "Before class, pick a song your school allows, in four beats to a bar, and cue about a minute. Play it and ask the three questions. "
     "Students will say it got louder, the singing changed, or the drums came in; write their words on the board. "
     "By the end of Class 1 they will use the six names of a form map and count how many bars each part lasts."),
    (1, "bullets", "What is Song Structure?", "Learn the parts of a pop song form|Plan a 32-bar form with layers|Build and arrange it in BandLab|Label every section, mix, export and present",
     "The project in four lines. Every student learns the parts of a song form, plans a form of exactly 32 bars at 120 BPM, which lasts 64 seconds, and a layer plan that builds into each chorus, "
     "builds loops or their own beat in BandLab, arranges them over the 32 bars, labels every section on the timeline, mixes, exports a mixdown, and plays it for the class. "
     "No audio ships with this resource: students make every sound with BandLab's own loops or their own beat."),
    (1, "days", "Four classes", "",
     "The shape of the unit. Class 1: learn the parts of a song, map one by ear and work out bars and seconds. Class 2: plan the 32-bar form and the layers, then start building. "
     "Class 3: arrange, label, mix and export. Class 4: present, give feedback and reflect. The badge on this slide reads Classes 1 to 4 because it covers all four. "
     "With three periods, present in the last 15 minutes of Class 3; with two, see the pacing page. Hand out the kit and listen pages now."),
    (1, "bullets", "The parts of a song", "Intro and outro: the start and the ending|Verse: the steady part that sets the scene|Pre-chorus: a short build toward the chorus|Chorus: the biggest, most repeated part|Bridge: a change before the last chorus",
     f"Class 1. Name the six parts and say what each does. The intro sets the mood and the tempo, the verse is the steady part that sets the scene, the pre-chorus is a short build that leans toward the chorus, "
     f"the chorus is the main idea and usually the biggest part, the bridge is a late change that gives contrast, and the outro winds the song down. Songs differ, so treat these as common patterns, not rules. "
     f"Ask which parts the class heard in the opening song. The kit page is page {pg('kit')}."),
    (1, "pic", "A 32-bar form map", "form",
     f"Class 1. The model form: intro 2 bars, verse 4, pre-chorus 2, chorus 4, verse 4, pre-chorus 2, chorus 4, bridge 4, chorus 4, outro 2. That adds up to 32 bars. At 120 BPM a bar lasts 2 seconds, so the sections start at "
     f"0, 4, 12, 16, 24, 32, 36, 44, 52 and 60 seconds, and the song ends at 64 seconds. The first chorus starts at bar 9. Students may choose other lengths for their own song if the bars add up to 32. The kit page is page {pg('kit')}."),
    (1, "bullets", "Bars and seconds", "At 120 BPM a beat lasts 0.5 seconds|A bar of 4 beats lasts 2 seconds|8 bars last 16 seconds|32 bars last 64 seconds",
     f"Class 1. Beats per minute, BPM, says how many beats fit in 60 seconds, so one beat lasts 60 divided by the BPM: 0.5 seconds at 120 BPM. A bar of four beats lasts 240 divided by the BPM, 2 seconds. "
     f"Thirty-two bars last 32 times 2, 64 seconds. Ask what 32 bars would last at 100 BPM: 76.8 seconds. The table is on page {pg('beat')}. Students then map the song from the opening on the listen page, counting bars as they listen."),
    (2, "bullets", "Layers: build and release", "A layer is one sound that plays in a section|Add a layer to build energy|Take layers away for a break|The chorus should have the most layers",
     f"Class 2. A layer is one sound or track playing in a section: drums, bass, chords, a lead. Adding a layer builds energy and taking one away releases it. A common plan is a chorus with the most layers and a verse with fewer, "
     f"so the chorus feels bigger. In the model form the verse has 2 layers and the chorus 4. Ask students to say what they would add for the pre-chorus. The plan page is page {pg('groove')}."),
    (2, "pic", "The model layer map", "layers",
     f"Class 2. The layer map for the model form. The chords play all 32 bars, so their regions can carry the section names. The verse adds the bass, the pre-chorus adds the drums, the chorus adds the lead, "
     f"the bridge drops the bass and the drums, and the outro is the chords alone. The layer counts are 1, 2, 3, 4, 2, 3, 4, 2, 4 and 1. This is one invented plan; students make their own. The plan page is page {pg('groove')}."),
    (2, "steps", "Plan your form", "List your sections in order, with their bars|Add the bar counts: they must total 32|Work out each start bar and start time in seconds|Plan the layers in every section|Check the rules at the bottom of the plan page",
     f"Class 2. Students fill in the plan page before they touch BandLab. The rules to check are: the bars add up to 32, all six section types appear, the chorus appears at least twice, "
     f"the chorus has more layers than the verse, and the outro has fewer layers than the chorus. A start time is (start bar minus 1) times 2 seconds. Walk the room and ask each student where their first chorus starts. The plan page is page {pg('groove')}."),
    (2, "steps", "Build your sections in BandLab", "Set 120 BPM in the tempo settings, if your version has them|Add loops from the loop library, or draw a Drum Machine beat|Build a few layers that fit: chords, bass, drums, a lead|Rename each track, if your version has it|Listen, then check the project is saved",
     f"Class 2. Demonstrate on the projector, using the names on BandLab's own help pages. The loop library is called BandLab Sounds, with Loop Packs; in a track area, open the loop library, if your version has it (for example BandLab Sounds or Browse Loops; the button’s name and place vary by version), and on the web you can drag a loop in. "
     f"Or choose Add Track, then Drum Machine, pick a pattern with the A to H selector and click boxes in the grid. Tracks have a menu with Rename. Where your version differs, say what it does instead. Remind students that a loop here is a short repeating sound, not a finished song. "
     f"The quick reference is page {pg('logicref')}."),
    (3, "steps", "Arrange the 32 bars", "Place your layers at the bars your plan says|Copy and paste a region, or use its Loop control, if available|Slice a region where a section ends|Keep each layer only where the plan says it plays|Check the ruler: your first chorus should start where the plan says",
     f"Class 3. Demonstrate the arrangement. Select a region, right-click and choose Copy, then paste it later in the timeline; on the web you can instead drag the Loop control at the top right of a region to repeat it. "
     f"To end a region at a section start, put the playhead there, right-click and choose Slice (the S key on the web). Use the ruler to check bar numbers. If your version differs, describe what it does. The build page is page {pg('form')}."),
    (3, "steps", "Label every section", "Name each region on the chords track with its section|Rename Region: right-click it (web), if your version has it|Write the same names on your printed form map|Play the song and check each label against the sound|Fix any section that starts early or late",
     f"Class 3. The labels are the point of the unit: a listener should see Intro, Verse, Pre-chorus, Chorus, Bridge and Outro on the timeline. In BandLab's web Studio you can rename a region by right-clicking it, or by clicking its name. "
     f"The phone app may not offer this, so students there write the names on the printed form map instead. Ask each student to play one section start and have the class call out the label. The build page is page {pg('form')}."),
    (3, "bullets", "Mix: volume and pan", "Turn things down before you turn anything up|Keep the main layer in each section strongest|Pan a layer a little to one side|Export a mixdown of bars 1 to 32",
     f"Class 3. A first mixing lesson with two controls. Volume sets how loud each track is: turn the loud one down before turning the quiet one up, so there is room left. Pan moves a sound left or right. "
     f"Listen on headphones. The export is from the project menu at the top left of the Studio: Download, then Mixdown As, then a format from the list your version offers. "
     f"A crunchy or crackly sound means something is too loud: turn it down and export again. The mix checks are on page {pg('form')}."),
    (3, "check", "What you turn in", "Exported mixdown, 32 bars, about 64 seconds|Your BandLab project saved in your account|Named: Your Name – Song Structure|Form and layers planned on the plan page|Rubric self-score|Reflection page",
     "Class 3. The submission checklist, shortened to fit the slide. Show where students hand in the exported file. The file name is Your Name, then Song Structure. Check the length before students export: "
     "the mixdown should run all 32 bars, which is 64 seconds at 120 BPM, and nothing should sit after bar 32."),
    (3, "rubric", "How it’s scored", "",
     "The rubric: five categories, each scored 1 to 5, for a total out of 25. Students score themselves first; the final grade is the average of their score and yours. "
     "The slide reads the 5 column of each category aloud. Hand out the rubric page so students can self-score before they present."),
    (4, "bullets", "Presentation day", "Play your song from the top|Point out each section as it starts|Say how the layers change into the chorus|Answer at least 2 of each classmate’s questions",
     "Class 4, presentations. Each student plays the song and points out each section as it starts, says how the layers change into the chorus and why, and answers questions. Students write three "
     "questions they want classmates to answer, and answer at least two of each classmate's. Keep each share to two or three minutes; with a large class, share in groups and then pick a few for the whole room."),
    (4, "closer", "One last thing…", "Name the parts.|Plan the layers.|Label the sections.|Say why you chose it.",
     "Close with a listening round: play one song and ask the class where the chorus began and what layer arrived. Then return to the opening: the song had parts all along, and now you can name and build them. "
     "Ask a few students what they would try next. No audio is included in this resource; the music is the students' own."),
]
SL = {}
for _i, _s in enumerate(SLIDES, start=1):
    SL.setdefault(_s[0], [_i, _i])[1] = _i


def sl(c):
    return SL[c][0], SL[c][1]


PACING = [
    {"n": 1, "owner": "Hear the parts of a song, map one by ear and work out bars and seconds.",
     "do": f"Slides {sl(1)[0]}–{sl(1)[1]}: think-and-share, the project, the parts of a song, the model form and bars and seconds. Play your chosen song for the listening page.",
     "slides": sl(1), "pages": ["kit", "listen", "beat", "proj1", "proj2", "proj3", "vocab"],
     "deck": "Parts of a song · the form map · bars and seconds"},
    {"n": 2, "owner": "Plan the 32-bar form and the layers, then start building the sections.",
     "do": f"Slides {sl(2)[0]}–{sl(2)[1]}: layers, the model layer map, planning and building in BandLab. Check each plan before students open BandLab.",
     "slides": sl(2), "pages": ["groove", "form", "proj2"], "deck": "Layers · plan your form · build"},
    {"n": 3, "owner": "Arrange, label, mix and export.",
     "do": f"Slides {sl(3)[0]}–{sl(3)[1]}: arranging, labeling, mixing, what to turn in and the rubric. Students arrange, label, mix and export.",
     "slides": sl(3), "pages": ["form", "present", "rubric"], "deck": "Arrange · label · mix and export"},
    {"n": 4, "owner": "Present, give feedback and reflect.",
     "do": f"Slides {sl(4)[0]}–{sl(4)[1]}: presentation day and the wrap-up. Students play their songs and answer questions.",
     "slides": sl(4), "pages": ["present", "rubric"], "deck": "Presentations · reflection"},
]
PACING_EXTRA = (
    '<div class="cols" style="margin-top:4pt;gap:14pt"><div class="box acc-b"><span class="k">The one thing to do on Class 2</span>'
    '<p style="margin:0;font-size:11.4pt">Check every plan before students open BandLab: the bars add up to 32, all six section types appear, and the chorus has the most layers. '
    'A good plan on paper saves most of Class 3.</p></div>'
    '<div class="box"><span class="k">With two, three or five periods</span><p style="margin:0;font-size:11.4pt"><b>Three:</b> do Classes 1 and 2 as written, arrange, label, mix and export in Class 3, and share in two-minute turns in the last 15 minutes. '
    '<b>Two:</b> Class 1 is the parts, the model form and the plan; Class 2 is building, labeling, the export and short shares. <b>Five:</b> add a period for a second form, such as a different order of sections.</p></div></div>')
PACING_SIZE = 11.8
TN2_SIZE = 9.6

SHOTS1 = [("pacing", "Pacing guide", "4 class periods, slide by slide"), ("kit", "The kit page", "six parts, one form map"), ("beat", "Bars and seconds", "beat, bar, 8 and 32 bars"),
          ("form", "Build page", "32 bars, 64 seconds"), ("groove", "Plan your form", "sections and layers"), ("listen", "Hear it, map it", "a song by ear")]     # 120 dpi page shots: the cover mockup and thumbnails 2 and 3
SHOTS2 = [1, 6, 9, 11, 12, 16]
SHOTS3 = [("tn1", "Teacher notes"), ("example", "Worked example"), ("rubric", "Rubric"), ("groove", "Plan your form"), ("form", "Build page"), ("listen", "Hear it, map it")]     # 80 dpi page shots for thumbnail 4
PREVIEW_PICKS = ["pacing", "kit", "beat", "form"]

COVER_A = "A BandLab song form unit"
COVER_C = "BandLab · form map · 32 bars"
PDF_COVER = dict(a=24, b=56, c=17, art=6.0)
SQ_COVER = dict(a=32, b=136, c=24, art=500, gap=18)
SQ_B_LINES = ["Song", "Structure"]
SQ_SUB = "4 class periods · 6 sections · 32 bars"
SQ_HEADS = {1: ("Ready to teach Monday", 76, "Pacing, form, plan and build pages and the /25 rubric in one PDF", 28),
            2: ("How it works", 80, "Three steps from a blank timeline to a song form", 28),
            3: ("Everything inside", 72, f"Teacher notes, rubric, worked example and a {len(SLIDES)}-slide deck", 28)}
SQ_BANDS = {1: "120 BPM <em>·</em> 32 bars <em>·</em> 64 seconds",
            2: "Parts <em>·</em> layers <em>·</em> form",
            3: f"{len(PLAN)} pages <em>·</em> US Letter PDF <em>·</em> no audio included"}


CSS_CC = ("<style>table.cc td { text-align: center; padding: 2pt 3pt; font-size: 9.4pt; line-height: 1.15; } table.cc th { text-align: center; font-size: 9pt; } "
          "table.cc td.l { text-align: left; } table.cc tr.hi td { background: #e3eef8; }</style>")


def P_(text, size=10.2, mb=3, extra=""):
    return f'<p style="margin:0 0 {mb}pt;font-size:{size}pt;line-height:1.36;{extra}">{text}</p>'


def blank_fl(parts):
    """A fill-in line: parts is a list of ('b', text) labels and ('s', width or None) blanks."""
    out = []
    for kind, v in parts:
        if kind == "b":
            out.append(f"<b>{v}</b>")
        else:
            out.append(f'<span style="flex:0 0 {v}"></span>' if v else "<span></span>")
    return f'<div class="fl" style="margin:3pt 0 3pt;font-size:10pt">{"".join(out)}</div>'


def checks(items, size=9.8, mb=2):
    return "".join(D.chk(c, 11, f"font-size:{size}pt;line-height:1.28;margin-bottom:{mb}pt") for c in items)







# ================================================================ the teacher pages
def howto_page(n, wm=False):
    parts = [("Teacher pages", "howto", "example", "How to use, overview, setup, pacing, teacher notes, BandLab quick reference, worked example"),
             ("Student pages", "kit", "reflect", "Kit, listen, bars, plan and build pages, project sheet (3 pages), rubric, vocabulary, feedback planner, reflection page"),
             ("Intro deck (separate file)", None, None, f"{len(SLIDES)} slides, .pptx + PDF, speaker notes on every slide")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{('pages ' + str(D.IX(f)) + '–' + str(D.IX(l))) if f else 'deck'}</td>"
                  f"<td>{u}</td></tr>" for a, f, l, u in parts)
    inner = (f'<div class="cols"><div>'
             f'{D.H2("What this is", True)}'
             f'<p style="font-size:11.4pt;line-height:1.42">A {CLASSES}-class-period unit on pop song form for middle and high school music technology, written for BandLab’s Studio, which runs in a web browser. Every '
             f'student learns the six parts of a song form (intro, verse, pre-chorus, chorus, bridge, outro), maps a song by ear, plans a 32-bar form with a layer plan at 120 BPM, '
             f'builds it from BandLab loops or their own beat, and labels every section on the timeline. A first mix with volume and pan, an exported mixdown, a short talk and a reflection finish the unit. '
             f'It is an original Hudson Beat unit.</p>'
             f'{D.H2("Quick start")}<ol>'
             f'<li style="margin-bottom:3pt">Read the pacing guide (page {D.IX("pacing")}) and the teacher notes (pages {D.IX("tn1")}–{D.IX("tn2")}).</li>'
             f'<li style="margin-bottom:3pt">Read the setup page (page {D.IX("setup")}), try the steps on the BandLab quick reference (page {D.IX("logicref")}) in your own Studio, and look at the worked example (page {D.IX("example")}).</li>'
             f'<li style="margin-bottom:3pt">Look at the kit, listen, bars, plan and build pages (pages {D.IX("kit")}–{D.IX("form")}).</li>'
             f'<li style="margin-bottom:3pt">Print the student pages (pages {D.IX("kit")}–{D.IX("reflect")}), one set per student.</li>'
             f'<li>Open the intro deck and read the speaker notes for Class 1.</li></ol>'
             f'{D.H2("The intro deck")}'
             f'<p>Every slide has a class: {D.deck_class_line()}. The slide about the four classes carries the badge for all four. Every slide has speaker notes.</p>'
             f'<p class="small">Fonts: the deck uses Oswald and Source Sans 3 (free on Google Fonts, built into Google Slides). If PowerPoint or '
             f'Keynote shows a different font, install the two fonts or present the PDF copy, which shows the intended look.</p>'
             f'</div><div>'
             f'{D.H2("What’s inside", True)}<table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
             f'<div class="box acc-b" style="margin-top:6pt"><span class="k">No audio included</span><p style="margin:0">{D.fill(SONG_NOTE)}</p></div>'
             f'{D.H2("Make it fit your class")}<ul>'
             f'<li><b>Easier or harder:</b> see the variations on page {D.IX("tn1")}.</li>'
             f'<li><b>Pace:</b> Class 1 the parts and the bars; Class 2 the plan and the build; Class 3 arrange, label, mix and export; Class 4 presentations (page {D.IX("pacing")}, which also shows two, three and five periods).</li>'
             f'<li><b>Software:</b> BandLab’s Studio, on a computer with a web browser and headphones. Check the account and sharing rules at your school before Class 1.</li>'
             f'<li><b>Grading:</b> the rubric, /{RUBRIC_TOTAL}, the average of the student’s and your score (page {D.IX("rubric")}).</li></ul>'
             f'<div class="box" style="margin-top:6pt"><span class="k">In one sentence</span><p style="margin:0;font-size:12pt">Students learn that '
             f'a song is a plan of parts, that a tempo turns bars into seconds, and that adding or removing one layer is how a chorus feels bigger.</p></div>'
             f'</div></div>')
    return D.page("How to use this resource", "START HERE", "Teacher", inner, n, key="howto")


def overview_page(n, wm=False):
    inner = (f'<div class="cols"><div>'
             f'<div class="box inv" style="margin-bottom:6pt"><span class="k">The unit in one line</span><p style="margin:0;font-size:12pt">'
             f'<b>{TITLE}</b> · a pop song form unit in BandLab<br>A 32-bar form at 120 BPM, six kinds of section and a layer plan, labeled on the timeline.</p></div>'
             f'{D.H2("What students make")}'
             f'<p style="font-size:12.4pt;line-height:1.46">A 64-second song form. Students plan their own order of sections, with intro, verse, pre-chorus, chorus, bridge and outro all present and the chorus at least twice, '
             f'in exactly 32 bars. They plan which layers (drums, bass, chords, a lead) play in each section so the chorus is the biggest, build the layers from BandLab loops or their own beat, '
             f'arrange them, and label every section on the timeline. Students hand in an exported mixdown and the reflection, then play the song and take questions.</p>'
             f'{D.H2("What this unit reinforces")}<p style="font-size:12.4pt;line-height:1.46">{TN_REINFORCES}</p>'
             f'{D.H2("Standards")}<p style="font-size:12.4pt">Supports the National Core Arts Standards for Music (Music Technology): generating '
             f'and developing ideas (MU:Cr2.1), refining work (MU:Cr3.1), presenting work (MU:Pr6.1) and analyzing what is heard (MU:Re7.2).</p>'
             f'</div><div>'
             f'{D.H2("Goals", True)}<ul>' + "".join(f"<li style='font-size:12.4pt;line-height:1.44'>{g}</li>" for g in GOALS) + '</ul>'
             f'{D.H2("About the software")}<div class="box acc-b" style="padding:5pt 9pt"><p style="margin:0;font-size:11.2pt;line-height:1.4">BandLab’s Studio is a music program that runs in a web browser. This unit uses its loop library or its Drum Machine for sounds, '
             f'the tempo and metronome settings, copying, repeating and slicing regions, naming regions, the track volume and pan controls, and the mixdown download. It does not use recording or any paid feature that this resource knows of; '
             f'check what your students’ accounts can use before Class 1.</p></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">At a glance</span><p style="margin:0;font-size:11.4pt;line-height:1.42"><b>Grades</b> {GRADES_TEXT}, music technology, general music or music production · '
             f'<b>Length</b> {CLASSES} class periods (two, three and five also shown) · <b>Software</b> BandLab Studio · <b>You supply</b> computers with a web browser, headphones and one song of your choice for the listening page; no recording or keyboard needed · '
             f'<b>Assessment</b> rubric, 5 categories scored 1–5, /{RUBRIC_TOTAL} (page {D.IX("rubric")})</p></div>'
             f'</div></div>')
    return D.page("Unit overview", "OVERVIEW", "Song Structure unit", inner, n, key="overview")


def setup_page(n, wm=False):
    inner = (f'<style>.sb p, .sb li {{ font-size: 11.6pt; line-height: 1.4; margin-bottom: 5pt; }}</style><div class="cols"><div class="big sb">'
             f'{D.H2("You need", True)}<ul>'
             f'<li><b>A computer with a web browser</b> for each student, a BandLab account for each student (check what your school allows) and <b>headphones</b> for everyone. No keyboard or microphone is needed.</li>'
             f'<li><b>BandLab’s own sounds:</b> loops from its loop library, or a Drum Machine track you build yourself, or both. Nobody needs to read notation.</li>'
             f'<li><b>One song of your choice</b> to play for the listening page, in four beats to a bar. This kit includes no song and names none.</li>'
             f'<li><b>A place to hand in</b> the exported mixdown (the file and the reflection).</li>'
             f'<li><b>Printed student pages</b>, one set each (pages {D.IX("kit")}–{D.IX("reflect")}).</li></ul>'
             f'{D.H2("Before Class 1")}'
             + "".join(D.chk(c, 13, "font-size:11.6pt;margin-bottom:6pt") for c in [
                 f"Open the Studio and try each step on the BandLab quick reference (page {D.IX('logicref')}) in your own version.",
                 "Type 120 into the tempo settings and check that your version accepts it (see the box below).",
                 f"Choose a song for the listen page (page {D.IX('listen')}), cue about a minute of it, and map it yourself first so you know where the parts start.",
                 "Check the account, privacy and sharing rules with your school, and how students will hand in the exported file."]) +
             f'<div class="box acc-b" style="margin-top:6pt"><span class="k">My tempo check</span>'
             + blank_fl([("b", "Tempo shown after I type 120:"), ("s", "0.7in"), ("b", "BPM")]) +
             f'<p style="margin:0;font-size:10.4pt;line-height:1.36">If your version will not take 120, pick the nearest tempo it offers and use the bars page (page {D.IX("beat")}) to work out new section times.</p></div>'
             f'</div><div class="big sb">'
             f'{D.H2("What to watch", True)}'
             f'<p style="font-size:11.4pt">Watch for forms whose bars do not add up to 32, a chorus that is not the biggest section, a project that runs past bar 32, labels that do not match the sound, and a crunchy sound from turning everything up. {TN_NOTE}</p>'
             f'{D.H2("Original music only")}'
             f'<div class="box"><p style="margin:0;font-size:11.2pt;line-height:1.4">{VOICE_NOTE}</p></div>'
             f'<div class="box acc-b" style="margin-top:6pt"><span class="k">The software can change</span><p style="margin:0;font-size:11.2pt;line-height:1.4">The steps in this resource come from BandLab’s public help pages and blog. '
             f'BandLab updates its Studio, and the web and phone versions differ, so every step is written with the name BandLab uses and, where a control may be somewhere else, with “if your version has it”. '
             f'Try the unit once yourself before you teach it.</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">Sharing and privacy</span><p style="margin:0;font-size:11.2pt;line-height:1.4">Students only need to hand you a file. '
             f'Check the account and sharing settings and your school’s rules before anyone posts anything online. Keep headphone volume at a comfortable level.</p></div>'
             f'</div></div>')
    return D.page("Setup and what to watch", "SETUP", "Teacher", inner, n, key="setup")


# ================================================================ the student pages
def beat_rows():
    rows = []
    for bpm in TEMPOS:
        cls = ' class="hi"' if bpm == BPM else ""
        rows.append(f"<tr{cls}><td><b>{bpm}</b></td><td>{dec(spb_at(bpm), 3)}</td><td>{dec(bar_len(bpm), 3)}</td><td>{fmt(8 * bar_len(bpm))}</td><td>{fmt(TOTAL_BARS * bar_len(bpm))}</td></tr>")
    return "".join(rows)


PARTS = [("Intro", "sets the mood and the tempo", "few layers, short", "2 bars in the model"),
         ("Verse", "the steady part that sets the scene", "a few layers; comes back", "4 bars each"),
         ("Pre-chorus", "a short build toward the chorus", "a layer arrives", "2 bars each"),
         ("Chorus", "the main idea, the biggest part", "the most layers", "4 bars each"),
         ("Bridge", "a late change for contrast", "different layers", "4 bars"),
         ("Outro", "the ending that winds down", "layers drop away", "2 bars")]


def kit_page(n, wm=False):
    prow = "".join(f"<tr><td class='l'><b>{a}</b></td><td class='l'>{b}</td><td class='l'>{c}</td><td class='l'>{d}</td></tr>" for a, b, c, d in PARTS)
    inner = (CSS_CC +
             P_('Step 1: learn the parts of a song. A pop song is built from sections, and each section lasts a set number of bars. Your <b>form map</b> names the sections in order. '
                'Common patterns are below; real songs vary, and you may use your own order in your project.', 10.2, 3) +
             f'<span class="k">The six parts</span><table class="t cc" style="margin-top:1pt"><tr><th>Section</th><th>Its job</th><th>What you often hear</th><th>Bars in the model</th></tr>{prow}</table>'
             f'<div style="height:5pt"></div>' +
             f'<span class="k">The model form: 32 bars, 64 seconds at 120 BPM</span>' +
             fig(form_body(1600, "kit page"), 100, 4) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box" style="padding:5pt 9pt;flex:1"><span class="k">How to read the map</span>'
             f'<p style="margin:0;font-size:9.6pt;line-height:1.34">Each block is a section: the letter is its type and the number is its bars. The numbers under the blocks are the bars (1 to 32) and the start time in seconds. '
             f'The first chorus (C) starts at bar 9, 16 seconds in.</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">Try it (answers below)</span><p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32">'
             f'1. How many bars is the first verse? 2. Which section comes right after the bridge? 3. How many choruses are in the model form?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 4 bars. 2. A chorus (bars 27 to 30). 3. Three (3 × 4 = 12 bars).</p></div></div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Name it (answers below)</span>'
             + blank_fl([("b", "Bars 7 to 8 are the"), ("s", "1.1in"), ("b", "Bars 23 to 26 are the"), ("s", "1.0in"), ("b", "Bars 31 to 32 are the"), ("s", None)]) +
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: bars 7 to 8 are a pre-chorus, bars 23 to 26 the bridge and bars 31 to 32 the outro.</p></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">My sound source</span>'
             + blank_fl([("b", "I will use:"), ("s", "3.4in"), ("b", "(loops, my own beat, or both)")]) + '</div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my understanding</span>'
             + checks(["I can name the six parts and say what each one does.", "I can say why the chorus is usually the biggest part.",
                       "I can read the model map: where each section starts, in bars and in seconds."], 9.4, 1) + '</div>')
    return D.page("Kit page · the parts of a song and the form map", "STUDENT", "Class 1", inner, n, wm, name=True, key="kit")


def listen_rows(k=10):
    cells = "".join(f"<tr><td style='height:21pt;text-align:center'>{i + 1}</td><td></td><td></td><td></td><td></td></tr>" for i in range(k))
    return (f'<table class="t cc" style="margin-top:1pt;table-layout:fixed;width:100%"><tr><th style="width:6%">#</th><th style="width:15%">Starts at bar</th><th style="width:24%">Section (name it)</th>'
            f'<th style="width:13%">Bars</th><th>The clue that told me</th></tr>{cells}</table>')


def listen_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 1, part 2: hear it and map it. Your teacher plays a song, a few times. Count the beats out loud, 1 2 3 4, in every bar, and write down the bar number where something new starts. '
                'Name each section with one of the six names, count its bars, and note the clue that told you. Compare your map with a partner.', 10.2, 4) +
             f'<span class="k">My song map</span>' + listen_rows(10) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:4pt 9pt;flex:1.2"><span class="k">Clues to listen for</span>'
             f'<ul style="margin:0;font-size:9.6pt;line-height:1.36"><li>Drums or bass start, stop or change</li><li>The energy rises or falls</li><li>A new sound arrives</li>'
             f'<li>A tune or words come back</li><li>Everything drops away for a moment</li></ul></div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Count check</span>'
             + blank_fl([("b", "Total bars I counted:"), ("s", None)]) + blank_fl([("b", "At about this tempo:"), ("s", "0.7in"), ("b", "BPM")]) + '</div></div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">What I noticed</span>'
             + blank_fl([("b", "The section with the most going on was:"), ("s", None)]) + blank_fl([("b", "One section that came back more than once:"), ("s", None)]) + '</div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my map</span>'
             + checks(["I used the six names and counted the bars of every section.", "Each section starts on a bar I can point to.", "I wrote a clue for every change."], 9.4, 1) + '</div>')
    return D.page("Listen page · hear it, map it", "STUDENT", "Class 1", D.fill(inner), n, wm, name=True, key="listen")


def time_rows():
    rows = []
    for nm, lt, a, z, nb in SECTIONS:
        rows.append(f"<tr><td class='l'><b>{lt}</b> {nm}</td><td>{nb}</td><td>{a}–{z}</td><td>{fmt(bar_start(a))}</td><td>{fmt(bar_start(z + 1))}</td></tr>")
    return "".join(rows)


def beat_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 2: work out bars and seconds. A bar of four beats lasts 240 ÷ BPM seconds, so you can turn any bar number into a time. '
                'Use the tables to fill in your own plan on the next pages.', 10.0, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.35"><span class="k">The song at four tempos (seconds; this project: 120 BPM, shaded)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>BPM</th><th>Beat (s)</th><th>Bar (s)</th><th>8 bars (s)</th><th>32 bars (s)</th></tr>{beat_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">The faster the tempo, the shorter the song.</p></div>'
             f'<div class="box acc-b" style="padding:5pt 9pt;flex:1"><span class="k">The formulas</span>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Beat</b> = 60 ÷ BPM s</p>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Bar</b> = 4 beats = 240 ÷ BPM s</p>'
             f'<p style="margin:0 0 2pt;font-size:9.4pt;line-height:1.32"><b>Start of bar b</b> = (b − 1) × bar</p>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.32"><b>32 bars</b> = 32 × bar</p></div></div>'
             f'<span class="k" style="margin-top:5pt">The model form at 120 BPM: where each section starts and ends (seconds)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Section</th><th>Bars</th><th>Bar numbers</th><th>Starts (s)</th><th>Ends (s)</th></tr>{time_rows()}</table>'
             f'<p class="small" style="margin:1pt 0 0;font-size:8.6pt">Every bar lasts 2 s. The bar numbers add up: 2 + 4 + 2 + 4 + 4 + 2 + 4 + 4 + 4 + 2 = 32.</p>'
             f'<div class="box" style="margin-top:5pt;padding:5pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 2pt;font-size:9.8pt;line-height:1.34">'
             f'1. How long is one bar at 100 BPM? &nbsp; 2. At 120 BPM, how many seconds does a 4-bar chorus last? &nbsp; 3. At what second does bar 23 (the bridge) start?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 2.4 s (240 ÷ 100). 2. 8 s (4 × 2). 3. 44 s ((23 − 1) × 2).</p></div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">My timing</span>'
             + blank_fl([("b", "My tempo:"), ("s", "0.7in"), ("b", "BPM. One bar lasts"), ("s", "0.8in"), ("b", "seconds; my 32 bars last"), ("s", None)]) + '</div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my timing</span>'
             + checks(["I can work out a bar in seconds from any tempo.", "I can find the start time of any bar."], 9.4, 1) + '</div>')
    return D.page("Bars page · bars and seconds", "STUDENT", "Class 1", inner, n, wm, name=True, key="beat")


def blank_plan(rows=11):
    head = ("<tr><th style='width:4%'>#</th><th style='width:18%'>Section</th><th style='width:8%'>Bars</th><th style='width:9%'>Start bar</th><th style='width:10%'>Start (s)</th>"
            "<th>Layer 1<br>name:</th><th>Layer 2<br>name:</th><th>Layer 3<br>name:</th><th>Layer 4<br>name:</th></tr>")
    body = "".join(f"<tr><td style='height:22pt;text-align:center'>{i + 1}</td>" + "<td></td>" * 8 + "</tr>" for i in range(rows))
    return f'<table class="t cc" style="margin-top:1pt;table-layout:fixed;width:100%">{head}{body}</table>'


def groove_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 3: plan your 32-bar form. List your sections in order and give each a bar count. Work out its start bar and its start time in seconds (page @BEAT), then tick which layers play in it. '
                'Name your layers in the column heads, for example Drums, Bass, Chords and Lead.', 10.0, 3) +
             f'<span class="k" style="margin-top:2pt">My form and layer plan</span>' + blank_plan(11) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:4pt 9pt;flex:1.1"><span class="k">Add it up</span>'
             + blank_fl([("b", "My bars add up to:"), ("s", "0.6in"), ("b", "(32 needed)")]) + blank_fl([("b", "My last section ends at second:"), ("s", "0.6in"), ("b", "(64 at 120 BPM)")]) + '</div>'
             f'<div class="box" style="padding:4pt 9pt;flex:1"><span class="k">Layers in my sections</span>'
             + blank_fl([("b", "Verse:"), ("s", "0.5in"), ("b", "Chorus:"), ("s", "0.5in"), ("b", "Outro:"), ("s", None)]) + '</div></div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">The plan rules</span>'
             + checks(["The bars add up to 32 and the last section ends at bar 32.", "All six types are used: intro, verse, pre-chorus, chorus, bridge and outro.",
                       "The chorus appears at least twice and has more layers than the verse.", "The outro has fewer layers than the chorus.",
                       "The bridge has different layers from the chorus."], 9.4, 1) + '</div>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">One thing I want a listener to notice</span>'
             + blank_fl([("b", "I want them to hear:"), ("s", None)]) + blank_fl([("b", "It happens at bar:"), ("s", "0.6in"), ("b", "which is second:"), ("s", None)]) + '</div>')
    return D.page("Plan page · your 32-bar form and layers", "STUDENT", "Class 2", D.fill(inner), n, wm, name=True, key="groove")


def blank_strip():
    """Two rows of 16 bars (1-16 and 17-32), each with a tall empty cell above the bar numbers to write the section name in."""
    def row(a):
        cells = "".join(f"<td style='padding:0;height:40pt;border-left:{'1.8pt solid #000' if i % 4 == 0 else '0.5pt solid #999'}'></td>" for i in range(16))
        nums = "".join(f"<td style='padding:0;text-align:center;font-size:8pt;font-weight:700;border-left:{'1.8pt solid #000' if i % 4 == 0 else '0.5pt solid #999'}'>{a + i}</td>" for i in range(16))
        return f"<tr><td style='font-family:Oswald;font-weight:700;font-size:8pt;width:0.5in'>NAME</td>{cells}</tr><tr><td style='font-family:Oswald;font-weight:700;font-size:8pt'>BAR</td>{nums}</tr>"
    return f'<table class="t" style="margin-top:1pt;table-layout:fixed;width:100%">{row(1)}<tr><td colspan="17" style="height:5pt;border:0"></td></tr>{row(17)}</table>'


def form_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 4: build your sections. In BandLab set 120 BPM, then add a few short layers that fit together: loops from the loop library, a Drum Machine beat, or both. '
                'Rename each track (Drums, Bass, Chords, Lead). Step 5: arrange and label. Place the layers as your plan says, using copy, repeat and slice, then name each section on the timeline.', 10.8, 4) +
             f'<span class="k" style="margin-top:2pt">My 32 bars: write each section’s name above its bars</span>' + blank_strip() +
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Build</span>'
             + checks(["My project is at 120 BPM (or the tempo my plan used).", "I have three or four layers that fit together.", "I renamed my tracks.", "I used no loops or beat that belongs to someone else’s song."], 10.6) + '</div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Arrange and label</span>'
             + checks(["Each layer plays only where my plan says.", "I sliced regions at section starts.", "Every section is named on the timeline, or on this page if my version cannot name regions.", "I checked each section start against the ruler."], 10.6) + '</div></div>'
             f'<div class="box" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.4pt;line-height:1.3">'
             f'1. In the model form, at what second does the second chorus start? 2. How many bars are between the start of the bridge and the end of the song? 3. How many beats are in the whole song?</p>'
             f'<p class="small" style="margin:0;font-size:8.6pt">Answers: 1. 36 s (bar 19, (19 − 1) × 2). 2. 10 bars (bars 23 to 32). 3. 128 beats (32 bars × 4).</p></div>'
             f'{P_("Step 6: mix and export. Balance the layers, then export a mixdown of bars 1 to 32.", 10.8, 4, "margin-top:5pt")}'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Mix</span>'
             + checks(["I can hear every layer in every section.", "Nothing sounds crunchy; I turned things down before turning anything up.", "The main layer is strongest in each section."], 10.6) + '</div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Export</span>'
             + checks(["Nothing sits after bar 32, so the mixdown is about 64 seconds.", "My project is saved in my account.", f"The file is named {FILE_NAME}."], 10.6) + '</div></div>')
    return D.page("Build page · build, arrange, label, mix and export", "STUDENT", "Classes 2–3", inner, n, wm, name=True, key="form")


# ================================================================ worked example (1 page)
def example_page(n, wm=False):
    qs = " ".join(f"{i + 1}. {q}" for i, q in enumerate(EX_QUESTIONS))
    tm = "".join(f"<tr><td class='l'><b>{lt}</b> {nm}</td><td>{a}–{z}</td><td>{nb}</td><td>{fmt(bar_start(a))}</td><td>{layers_of(i)}</td></tr>" for i, (nm, lt, a, z, nb) in enumerate(SECTIONS))
    inner = (CSS_CC +
             f'<p style="margin:0 0 5pt;font-size:10.4pt">An <b>invented plan on paper</b>: a student’s plan for the unit, with its layer map. No audio is included. Student projects will differ.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box"><span class="k">1 · A weak plan</span><p style="margin:0;font-size:10.4pt">{EX_WEAK}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt">It has no tempo, bars or numbers, and it copies someone else’s song.</p></div>'
             f'<div class="box acc-b"><span class="k">2 · A clear plan</span><p style="margin:0;font-size:8.6pt;line-height:1.3">{EX_STRONG}</p></div></div>'
             f'{D.H2("3 · The layer map")}'
             f'<div style="width:96%;margin:0 auto">{D.body_svg(layers_body(1600, "ex page"))}</div>'
             f'{D.H2("4 · The sections")}'
             f'<table class="t cc" style="font-size:8.8pt"><tr><th>Section</th><th>Bar numbers</th><th>Bars</th><th>Starts (s)</th><th>Layers</th></tr>{tm}</table>'
             f'<p style="margin:4pt 0 0;font-size:9.4pt;line-height:1.32"><b>5 · Feedback questions (invented):</b> {qs}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt;line-height:1.32"><b>6 · Why these choices:</b> in this plan, {EX_NOTE}.</p>')
    return D.page("Worked example · the plan, the layer map and the times", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example")


PAGES = {"howto": howto_page, "overview": overview_page, "setup": setup_page, "example": example_page,
         "kit": kit_page, "listen": listen_page, "beat": beat_page, "groove": groove_page, "form": form_page}


def alpha_bbox(path):
    from PIL import Image
    import numpy as np
    a = np.array(Image.open(path).convert("RGBA"))[..., 3]
    ys, xs = np.where(a > 10)
    return xs.min(), ys.min(), xs.max(), ys.max()


DANGLING = {"a", "an", "the", "of", "to", "at", "in", "on", "for", "and", "or", "with", "your", "each", "every", "their", "its", "from", "by",
            "as", "is", "are", "that", "than", "but", "my", "then", "this", "these", "those", "into", "than", "so"}


def truncated(b):
    """A bullet that ends mid-sentence: ends in a possessive 's, a dangling article, preposition or conjunction, or a comma or colon."""
    last = re.sub(r"[^\w’']", "", b.split()[-1]).lower()
    if b.endswith("& a") or re.search(r"\b[C-G] A$", b):          # the count 1 e & a, or a note name, ends in the letter a
        return False
    return b.endswith(("’s", "'s", ",", ":", "…")) or last in DANGLING



TRANSPARENT_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  for (const j of jobs) {
    const page = await browser.newPage({ viewport: { width: j.width, height: j.height } });
    await page.goto(url.pathToFileURL(j.html).href, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: j.png, omitBackground: true, clip: { x: 0, y: 0, width: j.width, height: j.height } });
    await page.close();
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
"""
def drawing_edge_errors():
    """Rendered-pixel check: every reusable drawing, rendered alone on a TRANSPARENT ground at the size it is used, has no inked pixel
    (alpha above 8) within 4 px of any of its four edges, and is not empty."""
    from PIL import Image
    import numpy as np
    import json
    errs = []
    bd = D.build_dir()
    jobs = []
    allk = {**DRAWINGS, **PAGE_DRAWINGS}
    for k, fn in allk.items():
        svg = D.body_svg(fn())
        vw, vh = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
        w = 1400
        h = int(round(w * vh / vw)) + 2
        html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{D.font_css()}html,body{{margin:0;background:transparent}}</style></head>'
                f'<body><div style="width:{w}px;height:{h}px;overflow:hidden;background:transparent">{svg}</div></body></html>')
        hp = D.write(f"tr-{k}.html", html)
        jobs.append({"html": hp, "png": os.path.join(bd, f"tr-{k}.png"), "width": w, "height": h})
    jp = D.write("tr-jobs.json", json.dumps(jobs))
    js = D.write("tr.js", TRANSPARENT_JS)
    subprocess.run(["node", js, jp], check=True, env=D.node_env())
    for j in jobs:
        k = os.path.basename(j["png"])[3:-4]
        a = np.array(Image.open(j["png"]).convert("RGBA"))[..., 3]
        if (a > 8).sum() == 0:
            errs.append(f"drawing '{k}' rendered empty on a transparent ground")
            continue
        e = 4
        for side, strip in (("top", a[:e, :]), ("bottom", a[-e - 2:-2, :]), ("left", a[:, :e]), ("right", a[:, -e:])):
            if strip.max() > 8:
                errs.append(f"drawing '{k}' has ink within {e}px of its {side} edge when rendered alone on a transparent ground (clipped art)")
    return errs
def class_set(badge):
    m = re.fullmatch(r"Class(?:es)? (\d)(?:–(\d))?", badge)
    if not m:
        return None
    return set(range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1))
def badge_errors(flat):
    """Every page badge that names classes agrees with the pacing page's student-page lists, and is printed on the page."""
    errs = []
    for k, bd in BADGE.items():
        want = class_set(bd)
        have = {d["n"] for d in PACING if k in d["pages"]}
        if want != have:
            errs.append(f"class badge of page {pg(k)} ({k}) says '{bd}' but the pacing page lists it in classes {sorted(have)}")
        if bd not in flat[D.IX(k) - 1]:
            errs.append(f"page {pg(k)} ({k}): badge '{bd}' is not printed on it")
    for d in PACING:
        for k in d["pages"]:
            if k not in BADGE and k not in ("proj1", "proj2", "proj3", "vocab", "rubric", "reflect"):
                errs.append(f"class {d['n']} lists page '{k}', which has no class badge")
    return errs
STEP_REF = re.compile(r"\bStep (\d+)\b(?:: ([A-Za-z][A-Za-z &;]*))?")


def step_ref_errors(text, where):
    """Every capital 'Step N' is one of the project sheet's steps (1..7); when it is followed by a name ('Step 4: swing it') the name is that step's.
    A lower-case 'step N' that is not a grid step ('grid step 6') can only be the last step (the feedback planner says 'step 7')."""
    errs = []
    text = re.sub(r"\s+", " ", text)
    names = [re.sub(r"&amp;", "&", n).lower() for n in STEP_NAMES]
    for m in STEP_REF.finditer(text):
        n = int(m.group(1))
        if not 1 <= n <= len(STEPS):
            errs.append(f"{where}: 'Step {n}' is not a step on the project sheet (1 to {len(STEPS)})")
            continue
        nm = (m.group(2) or "").strip().lower().replace("&amp;", "&")
        if nm and not names[n - 1].startswith(nm.rstrip(".")) and not nm.startswith(names[n - 1]):
            errs.append(f"{where}: 'Step {n}: {nm}' does not match the project sheet's Step {n} ({names[n - 1]})")
    return errs

def edge_errors(path, label):
    """Rendered-pixel check: no art touching the image edges. The top rows and the left and right columns above the black band are
    white; the black band, if any, runs to the bottom edge; the blank strip above the band is no taller than 10% of the image."""
    from PIL import Image
    import numpy as np
    errs = []
    g = np.array(Image.open(path).convert("L"))
    h, w = g.shape
    dark = (g < 60).mean(axis=1)
    top = h
    while top > 0 and dark[top - 1] > 0.6:
        top -= 1
    if top == h:
        errs.append(f"{label}: no black band along the bottom edge")
        top = h - 1
    edge = max(6, w // 250)
    if g[:edge, :].min() < 215:
        errs.append(f"{label}: something touches the top edge")
    if g[:top - 4, :edge].min() < 215 or g[:top - 4, w - edge:].min() < 215:
        errs.append(f"{label}: something touches the left or right edge")
    rows = (g[:top, edge:w - edge].min(axis=1) > 225)
    run = 0
    y = top - 1
    while y >= 0 and rows[y]:
        run += 1
        y -= 1
    if run > 0.1 * h:
        errs.append(f"{label}: a blank band of {run}px sits above the black band (more than 10% of the image)")
    # art must keep clear of the band too: the last inked row above the band sits at least 8 px above it
    inked = np.where(g[:top - 2, edge:w - edge].min(axis=1) < 200)[0]
    if len(inked) and top - 1 - inked.max() < 8 and top != h - 1:
        errs.append(f"{label}: art touches the black band")
    return errs

def deck_art_transparent():
    """Deck art as PNGs with a transparent background (the slides are white, and a JPEG-recompressed white box would show as an off-white
    rectangle): every drawing in DRAWINGS rendered with the brand fonts at its own aspect ratio, nothing behind it."""
    import json
    bd = D.build_dir()
    jobs, out = [], {}
    for k, fn in DRAWINGS.items():
        w = DRAWING_PX.get(k, 2000)
        svg = D.body_svg(fn())
        vw, vh = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
        h = int(round(w * vh / vw)) + 2
        html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{D.font_css()}html,body{{margin:0;background:transparent}}</style></head>'
                f'<body><div style="width:{w}px;height:{h}px;overflow:hidden;background:transparent">{svg}</div></body></html>')
        hp = D.write(f"deck-{k}.html", html)
        p = os.path.join(bd, f"deck-{k}.png")
        jobs.append({"html": hp, "png": p, "width": w, "height": h})
        out[k] = (p, (w, h))
    jp = D.write("deck-jobs.json", json.dumps(jobs))
    js = D.write("tr.js", TRANSPARENT_JS)
    subprocess.run(["node", js, jp], check=True, env=D.node_env())
    return [], out


# ---- footer clearance: nothing in a page's content area may sit on the footer rule (shared dmp2.py stays untouched; patched here only)
FOOT_GAP = 8        # --check: smallest allowed gap (CSS px at the render scale, 96 per inch) between any content box and the footer rule
D.CSS += ".main { padding-bottom: 10px; }\n"       # reserves 10 px above the footer rule on every page; ruled lines and boxes end before it
GAP_JS = r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.emulateMedia({ media: 'print' });
  const res = await page.evaluate(() => [...document.querySelectorAll('section.page')].map((s, i) => {
    const f = s.querySelector('.foot'), m = s.querySelector('.main');
    let gap = null, who = '';
    if (f && m) {
      const rule = f.getBoundingClientRect().top;
      let maxb = -1e9;
      m.querySelectorAll('*').forEach(el => {
        if (el.closest('svg') && el.tagName.toLowerCase() !== 'svg') return;
        const r = el.getBoundingClientRect();
        if (r.width && r.height && r.bottom > maxb) { maxb = r.bottom; who = el.tagName + '.' + el.className; }
      });
      gap = rule - maxb;
    }
    return { page: i + 1, key: s.dataset.key, gap: gap, who: who };
  }));
  require('fs').writeFileSync(process.argv[3], JSON.stringify(res));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def footer_gap_errors():
    """Rendered-DOM check: on every page of the product PDF and of the preview PDF, the lowest content box, ruled line or text block is at
    least FOOT_GAP px above the footer rule (the cover has no footer and is skipped)."""
    errs = []
    js = D.write("gap.js", GAP_JS)
    for name, label in (("resource.html", "PDF"), ("preview.html", "PREVIEW")):
        html = os.path.join(D.build_dir(), name)
        if not os.path.exists(html):
            errs.append(f"{name} missing: run python3 gen.py before --check")
            continue
        out = os.path.join(D.build_dir(), "gap-" + name + ".json")
        subprocess.run(["node", js, html, out], check=True, env=D.node_env())
        for o in json.load(open(out)):
            if o["gap"] is not None and o["gap"] < FOOT_GAP:
                errs.append(f"{label} page {o['page']} ({o['key']}): content ({o['who']}) ends {o['gap']:.1f}px above the footer rule (< {FOOT_GAP}px)")
    return errs
DECK_BOX_PAD_IN = 16 / 96        # --check: least padding below the last text line in any black box on a deck slide (16 px at the 1280 px slide scale)











# ================================================================ the checks
BADGE = {"kit": "Class 1", "listen": "Class 1", "beat": "Class 1", "groove": "Class 2", "form": "Classes 2–3", "present": f"Classes {CLASSES - 1}–{CLASSES}"}
EXPECT_STEP = {"kit": {1}, "listen": {1}, "beat": {2}, "groove": {3}, "form": {4, 5, 6}}
# hand-typed expectations, worked out on paper before the code
# BPM: beat (s), bar (s), 8 bars (s), 32 bars (s)
WANT_TEMPO = {80: ("0.750", "3.000", "24", "96"), 100: ("0.600", "2.400", "19.2", "76.8"), 120: ("0.500", "2.000", "16", "64"), 128: ("0.469", "1.875", "15", "60")}
# letter, bars, first bar, last bar, start (s)
WANT_FORM = [("I", 2, 1, 2, "0"), ("V", 4, 3, 6, "4"), ("P", 2, 7, 8, "12"), ("C", 4, 9, 12, "16"), ("V", 4, 13, 16, "24"),
             ("P", 2, 17, 18, "32"), ("C", 4, 19, 22, "36"), ("B", 4, 23, 26, "44"), ("C", 4, 27, 30, "52"), ("O", 2, 31, 32, "60")]
WANT_LAYER_COUNTS = [1, 2, 3, 4, 2, 3, 4, 2, 4, 1]
NEGATIONS = ("not", "no ", "never", "nor ", "n’t", "without", "none")


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))


def verify_content():
    errs = []
    counts = dict(goals=(GOALS, 4), vocab=(VOCAB, 8), reqs=(REQS, 7), steps=(STEPS, 7), tips=(TIPS, 4), check=(CHECK, 6),
                  rubric=(RUBRIC, 5), struggles=(STRUGGLES, 4), resources=(RESOURCES, 5), slides=(SLIDES, 18), plan=(PLAN, 22),
                  logic=(LOGIC_REF, 9), sections=(SECTIONS, 10), steps_names=(STEP_NAMES, 7), form=(FORM, 10), pacing=(PACING, 4), parts=(PARTS, 6))
    for nm, (lst, nexp) in counts.items():
        if len(lst) != nexp:
            errs.append(f"{nm}: {len(lst)} items, expected {nexp}")
    if RUBRIC_TOTAL != 25 or LEVELS != [1, 2, 3, 4, 5] or len(RUBRIC_SHORT) != 5 or len(RUBRIC) * max(LEVELS) != RUBRIC_TOTAL:
        errs.append("rubric is /25, levels 1-5")
    if FILE_NAME not in CHECK[2]:
        errs.append("file name format must be on the checklist")
    # ---- the model form, against hand-typed bars, starts and seconds
    if [(lt, n_, a, z, fmt(bar_start(a))) for _, lt, a, z, n_ in SECTIONS] != [(lt, n_, a, z, s) for lt, n_, a, z, s in WANT_FORM]:
        errs.append("the model form: letters, bars, first and last bar and start seconds differ from the hand-typed table")
    if sum(n_ for _, _, n_ in FORM) != 32 or SECTIONS[-1][3] != 32 or SECTIONS[0][2] != 1:
        errs.append("the model form adds up to 32 bars, bar 1 to bar 32")
    for (nm, lt, a, z, n_), nxt in zip(SECTIONS, SECTIONS[1:] + [None]):
        if z - a + 1 != n_ or (nxt and nxt[2] != z + 1):
            errs.append(f"section {nm} at bar {a}: sections must follow each other with no gap")
    if {lt for _, lt, _ in FORM} != set("IVPCBO") or sum(1 for _, lt, _ in FORM if lt == "C") < 2:
        errs.append("the model form uses all six section types and the chorus at least twice")
    if SECTIONS[0][1] != "I" or SECTIONS[-1][1] != "O":
        errs.append("the model form opens with the intro and ends with the outro")
    if {LETTER_NAME[lt] for lt in LETTER_NAME} != {nm for nm, _, _ in FORM}:
        errs.append("letter names match the section names")
    if [p[0] for p in PARTS] != ["Intro", "Verse", "Pre-chorus", "Chorus", "Bridge", "Outro"]:
        errs.append("the kit page lists the six parts in order")
    # ---- the layer plan
    if [layers_of(i) for i in range(10)] != WANT_LAYER_COUNTS or sum(layers_of(i) * SECTIONS[i][4] for i in range(10)) != 88:
        errs.append("the layer plan: counts 1 2 3 4 2 3 4 2 4 1, 88 layer-bars")
    chor = [i for i, (_, lt, _, _, _) in enumerate(SECTIONS) if lt == "C"]
    verse = [i for i, (_, lt, _, _, _) in enumerate(SECTIONS) if lt == "V"]
    if max(layers_of(i) for i in range(10)) != 4 or any(layers_of(i) != 4 for i in chor):
        errs.append("the chorus has the most layers (4)")
    if any(layers_of(i) >= layers_of(chor[0]) for i in verse) or layers_of(9) >= layers_of(chor[0]):
        errs.append("the verse and the outro have fewer layers than the chorus")
    if set(EX_LAYERS[7]) == set(EX_LAYERS[3]) or any("C" not in s_ for s_ in EX_LAYERS):
        errs.append("the bridge's layers differ from the chorus's, and the chords play in every section")
    if any(not set(s_) <= set("DBCL") for s_ in EX_LAYERS) or len(EX_LAYERS) != len(SECTIONS):
        errs.append("EX_LAYERS: one string of D B C L per section")
    # ---- the tempo table and the timing: exact fractions, an independent float method and hand-typed values
    for bpm in TEMPOS:
        beat = 60 / bpm
        got = (dec(spb_at(bpm), 3), dec(bar_len(bpm), 3), fmt(8 * bar_len(bpm)), fmt(TOTAL_BARS * bar_len(bpm)))
        flo = (dec(beat, 3), dec(240 / bpm, 3), fmt(round(8 * 240 / bpm, 4)), fmt(round(32 * 240 / bpm, 4)))
        if got != WANT_TEMPO[bpm] or flo != WANT_TEMPO[bpm]:
            errs.append(f"timing at {bpm} BPM: {got}, hand-typed {WANT_TEMPO[bpm]}")
    if BPM != 120 or TOTAL_BARS != 32 or beats_total() != 128 or bar_len(BPM) != 2:
        errs.append("the piece is 120 BPM, 32 bars, 128 beats, 2 s a bar")
    if fmt(piece_len()) != "64" or piece_len() != F(64) or abs(float(piece_len()) - 32 * 240 / 120) > 1e-9:
        errs.append("the piece: 32 bars = 128 beats = 32 x 2 = 64 seconds")
    if dec(bar_len(100), 1) != "2.4" or fmt(4 * bar_len(120)) != "8" or fmt(bar_start(23)) != "44":
        errs.append("the bars page 'Try it' answers: 2.4 s, 8 s, 44 s")
    if fmt(bar_start(19)) != "36" or 32 - 23 + 1 != 10 or beats_total() != 128:
        errs.append("the build page 'Try it' answers: 36 s, 10 bars, 128 beats")
    if SECTIONS[0][4] + 0 != 2 or SECTIONS[1][4] != 4 or SECTIONS[8][3] != 30 or SECTIONS[9][2] != 31 or sum(1 for s_ in SECTIONS if s_[1] == "C") != 3:
        errs.append("the kit page 'Try it' answers: 4 bars, a chorus at bars 27-30, three choruses; bars 7-8 pre-chorus, 23-26 bridge, 31-32 outro")
    if (SECTIONS[2][1], SECTIONS[2][2], SECTIONS[2][3]) != ("P", 7, 8) or (SECTIONS[7][1], SECTIONS[7][2], SECTIONS[7][3]) != ("B", 23, 26) or (SECTIONS[9][1], SECTIONS[9][2], SECTIONS[9][3]) != ("O", 31, 32):
        errs.append("the kit page 'Name it' answers")
    if fmt(32 * bar_len(100)) != "76.8" or fmt(16 * bar_len(BPM)) != "32":
        errs.append("the slide notes: 32 bars at 100 BPM last 76.8 s; the 16-bar short form lasts 32 s")
    if fmt(bar_start(9)) != "16":
        errs.append("the first chorus starts at bar 9, 16 seconds")
    # ---- drawings recounted from the data
    fsvg = D.body_svg(form_body(1600, "recount form"))
    bw = (1600 - GL - 12) / TOTAL_BARS
    if svg_count(fsvg, "sec") != 10 or svg_count(fsvg, "bar") != 32 or svg_count(fsvg, "key") != 6:
        errs.append("form map: 10 section blocks, 32 bar cells and 6 legend keys")
    secx = [round((float(x) - 2 - GL) / bw) + 1 for x in re.findall(r'class="sec" x="([\d.]+)"', fsvg)]
    secw = [round((float(w) + 4) / bw) for w in re.findall(r'class="sec" x="[\d.]+" y="\d+" width="([\d.]+)"', fsvg)]
    if secx != [a for _, _, a, _, _ in SECTIONS] or secw != [n_ for _, _, _, _, n_ in SECTIONS]:
        errs.append(f"form map: sections start at bars {secx} with widths {secw}")
    if re.findall(r'class="sec"[^>]*/><text[^>]*>([A-Z])</text>', fsvg) != [lt for _, lt, _, _, _ in SECTIONS]:
        errs.append("form map: the section letters are I V P C V P C B C O")
    if re.findall(r">(\d+ s)<", fsvg) != ["0 s", "4 s", "12 s", "16 s", "24 s", "32 s", "36 s", "44 s", "52 s", "60 s", "64 s"]:
        errs.append("form map: the time marks are 0, 4, 12, 16, 24, 32, 36, 44, 52, 60 and 64 seconds")
    lsvg = D.body_svg(layers_body(1600, "recount layers"))
    got = {}
    for x, y, w in re.findall(r'class="lay" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"', lsvg):
        r = round((float(y) - 7 - 70) / 54)
        got.setdefault("DBCL"[r], []).append((round((float(x) - 3 - GL) / bw) + 1, round((float(w) + 6) / bw)))
    want = {tk: [(SECTIONS[i][2], SECTIONS[i][4]) for i in range(10) if tk in EX_LAYERS[i]] for tk, _ in TRACKS}
    if got != want:
        errs.append(f"layer map drawing differs from EX_LAYERS: {got} vs {want}")
    if re.findall(r">(\d)<", lsvg)[-10:] != [str(c) for c in WANT_LAYER_COUNTS]:
        errs.append("layer map: the layer counts under the sections")
    # ---- the title and the metadata
    if re.search(r"january|february|christmas|halloween|winter|spring|summer|fall|autumn|valentine|thanksgiving", LISTING_TITLE, re.I):
        errs.append("LISTING_TITLE must not carry a season word")
    if "BandLab" not in LISTING_TITLE[:30] or len(LISTING_TITLE) > 80:
        errs.append("LISTING_TITLE: 'BandLab' in the first 30 characters, 80 characters at most")
    if len(GRADE_SLUGS) > 4 or GRADES_TEXT != "7–12":
        errs.append("grades: at most four slugs; the text says 7–12")
    return errs


def count_claim_errors(texts):
    """Every stated number of bars equals a bar count from the plan."""
    errs = []
    allowed_bars = {1, 2, 3, 4, 8, 10, 12, 16, 32}
    for label, t in texts:
        for m in re.finditer(r"(?<![\d.–])\b(\d+) bars\b", t):
            if int(m.group(1)) not in allowed_bars:
                errs.append(f"{label}: '{m.group(0)}' is not a bar count from the plan")
    return errs


def verify_outputs(flat, stext, notes):
    errs = []
    alldeck = " ".join(stext + notes)
    txt = " ".join(flat)
    if "No audio" not in notes[0]:
        errs.append("deck slide 1 notes must say 'No audio'")
    for need in ("No audio, recordings, lyrics, notation, loops", "invented plan on paper", "loop library", "Slice", "Rename Region", "Mixdown As", "Metronome", "120 BPM", "64 seconds", "32 bars", "if your version",
                 "pre-chorus", "Bridge", "Chorus", "Intro", "Outro", "Verse", "0.5", "form map", "BandLab"):
        if need.lower() not in txt.lower().replace("- ", "-") and need.lower() not in alldeck.lower():
            errs.append(f"PDF must say: '{need}'")
    for need in ("120 BPM", "64 seconds", "No audio", "pre-chorus", "BandLab", "Rename Region", "Slice"):
        if need.lower() not in alldeck.lower():
            errs.append(f"the deck must say: '{need}'")
    if "What changed" in txt or "Kept as I wrote it" in txt or "my project menu" in txt or "my Digital Music Production" in txt:
        errs.append("ORIGINAL kit: no wording about changes to an owner's sheet")
    if GRADES_TEXT != "7–12" or "Grades 7–12" not in txt:
        errs.append("PDF: 'Grades 7–12'")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre", "organis", "recognis", "practise", "analyse", "whilst", "crotchet", "quaver", "initialis", "neighbour", "labelled", "labelling"):
        if w in txt.lower().replace("greyscale", ""):
            errs.append(f"US spelling: '{w}' in the PDF")
    if re.search(r"\b(QA|inspector|gen\.py|--check)\b", txt + " " + alldeck):
        errs.append("internal QA wording in buyer-facing text")
    if re.search(r"\bAI\b|artificial intelligence|AI tools|AI-generated|handmade|hand-checked|classroom-tested|generated", txt + " " + alldeck, re.I):
        errs.append("no AI wording, no 'generated', and no handmade / hand-checked / classroom-tested claims anywhere")
    low = (txt + " " + alldeck).lower()
    for bad in ("logic" + " pro", "garage" + "band", "logo", "screenshot"):
        for m in re.finditer(bad, low):
            ctx = low[max(0, m.start() - 40): m.end() + 40]
            if bad in ("logo", "screenshot") and ("no bandlab" in ctx or "no audio" in ctx or "shows no" in ctx or "logos, screenshots" in ctx or "no logos" in ctx or "logo or screenshot" in ctx or "no screenshots" in ctx or "logos," in ctx):
                continue
            errs.append(f"wording: '{bad}' in '{ctx.strip()}'")
    for bad in ("official", "endorses", "partnered", "approved by bandlab", "free for schools", "free for all", "royalty-free", "royalty free"):
        if bad in low:
            errs.append(f"unverifiable claim: '{bad}'")
    for m in re.finditer(r"endorse", low):
        ctx = low[max(0, m.start() - 30): m.end() + 10]
        if "not affiliated with or endorsed" not in low[max(0, m.start() - 40): m.end() + 10]:
            errs.append(f"endorsement wording: '{ctx}'")
    # never a numeric limit of the Studio itself (tempo range, track count, region count)
    for m in re.finditer(r"(\d+)\s*(?:to|-|–)\s*(\d+)\s*bpm|up to \d+ tracks|\d+ tracks (?:max|at most)|maximum of \d+|limit of \d+", low):
        errs.append(f"numeric limit stated: '{m.group(0)}'")
    for k in PLAN:
        t = flat[D.IX(k) - 1]
        errs += step_ref_errors(t, f"page {D.IX(k)} ({k})")
        found = {int(m.group(1)) for m in re.finditer(r"\bSteps? (\d+)\b", t)} | {int(x) for m in re.finditer(r"\bSteps (\d+) and (\d+)\b", t) for x in m.groups()}
        if k in EXPECT_STEP and not EXPECT_STEP[k] <= found:
            errs.append(f"page {D.IX(k)} ({k}) should cite Step {sorted(EXPECT_STEP[k])}, cites {sorted(found)}")
        if k not in EXPECT_STEP and found:
            errs.append(f"page {D.IX(k)} ({k}) cites Step {sorted(found)} unexpectedly")
    errs += step_ref_errors(" ".join(stext), "deck slides")
    errs += count_claim_errors([("PDF", txt), ("deck", " ".join(stext)), ("deck notes", " ".join(notes))])
    errs += dark_box_errors()
    errs += dark_box_page_errors()
    errs += drawing_edge_errors()
    errs += footer_gap_errors()
    errs += badge_errors(flat)
    import subprocess as sp

    def raw(key):
        return re.sub(r"\s+", " ", sp.run(["pdftotext", "-raw", "-f", str(D.IX(key)), "-l", str(D.IX(key)), D.files()["pdf"], "-"],
                                          capture_output=True, text=True, check=True).stdout).replace("- ", "-")

    def need_all(rtxt, label, needs):
        for need in needs:
            if need.lower() not in rtxt.lower():
                errs.append(f"{label} must say '{need}'")
    rk = raw("kit")
    need_all(rk, "kit page", ("Step 1: learn the parts of a song", "The six parts", "Intro", "Verse", "Pre-chorus", "Chorus", "Bridge", "Outro", "The model form: 32 bars, 64 seconds at 120 BPM",
                              "How to read the map", "Answers: 1. 4 bars. 2. A chorus (bars 27 to 30). 3. Three (3 × 4 = 12 bars).",
                              "Answers: bars 7 to 8 are a pre-chorus, bars 23 to 26 the bridge and bars 31 to 32 the outro.", "My sound source", "Check my understanding",
                              "32 bars = 128 beats = 32 × 2 s = 64 s at 120 BPM"))
    rl = raw("listen")
    need_all(rl, "listen page", ("Step 1, part 2: hear it and map it", "My song map", "Starts at bar", "Clues to listen for", "Count check", "What I noticed", "Check my map"))
    rb = raw("beat")
    for bpm in TEMPOS:
        w = WANT_TEMPO[bpm]
        row = f"{bpm} {w[0]} {w[1]} {w[2]} {w[3]}"
        if row not in rb:
            errs.append(f"bars page: row '{row}' is not printed")
    for nm, lt, a, z, nb in SECTIONS:
        row = f"{lt} {nm} {nb} {a}–{z} {fmt(bar_start(a))} {fmt(bar_start(z + 1))}"
        if row not in rb:
            errs.append(f"bars page: section row '{row}' is not printed")
    need_all(rb, "bars page", ("Step 2: work out bars and seconds", "Beat = 60 ÷ BPM s", "Bar = 4 beats = 240 ÷ BPM s", "Start of bar b = (b − 1) × bar", "32 bars = 32 × bar",
                               "Answers: 1. 2.4 s (240 ÷ 100). 2. 8 s (4 × 2). 3. 44 s ((23 − 1) × 2).", "2 + 4 + 2 + 4 + 4 + 2 + 4 + 4 + 4 + 2 = 32", "My timing", "Check my timing"))
    rg = raw("groove")
    need_all(rg, "plan page", ("Step 3: plan your 32-bar form", "My form and layer plan", "Add it up", "(32 needed)", "The plan rules", "at least twice", "fewer layers than the chorus", "One thing I want a listener to notice"))
    rf = raw("form")
    need_all(rf, "build page", ("Step 4: build your sections", "Step 5: arrange and label", "Step 6: mix and export", "write each section’s name above its bars", "Build", "Arrange and label", "Mix", "Export",
                                "Answers: 1. 36 s (bar 19, (19 − 1) × 2). 2. 10 bars (bars 23 to 32). 3. 128 beats (32 bars × 4)."))
    rx = raw("example")
    need_all(rx, "worked example", ("an invented plan on paper", "0.5 seconds", "2 seconds", "bar 9, which is 16 seconds", "bar 23, which is 44 seconds", "copies someone else’s song", "The layer map", "Layers playing in each section: 1, 2, 3, 4, 2, 3, 4, 2, 4, 1"))
    for i, (nm, lt, a, z, nb) in enumerate(SECTIONS):
        row = f"{lt} {nm} {a}–{z} {nb} {fmt(bar_start(a))} {layers_of(i)}"
        if row not in rx:
            errs.append(f"worked example: section row '{row}' is not printed")
    rr = raw("logicref")
    need_all(rr, "BandLab quick reference", ("loop library", "Drum Machine", "Metronome", "tempo range", "Slice", "Rename Region", "Copy", "Mixdown As", "Download", "A to H", "if your version"))
    up = open(os.path.join(HERE, "UPLOAD.md"), encoding="utf8").read()
    errs += step_ref_errors(up, "UPLOAD.md")
    errs += count_claim_errors([("UPLOAD.md", up)])
    if "Grades 7-12" not in up or "`7th-grade`, `8th-grade`, `9th-grade`, `10th-grade`" not in up:
        errs.append("UPLOAD.md: grades 7-12 in the description and the four grade slugs in section 3")
    if "no audio" not in up.lower() or "Open questions" not in up or "Sources" not in up:
        errs.append("UPLOAD.md: must say no audio is included, point to the sources and list the open questions")
    if re.search(r"\bAI\b", up) or "AI tools" in up or re.search(r"handmade|hand-checked|classroom-tested|generated", up, re.I):
        errs.append("UPLOAD.md: no AI wording, no 'generated' and no handmade claims")
    for closing in ("Part of the Hudson Beat BandLab project series", "Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this", "Follow the Hudson Beat store for new music resources every week"):
        if closing not in up:
            errs.append(f"UPLOAD.md: closing line missing: {closing}")
    m = re.search(r"= 1 cover \+ (\d+) teacher \+ (\d+) student \+ 1 terms page", up)
    if not m or 2 + int(m.group(1)) + int(m.group(2)) != len(PLAN):
        errs.append("UPLOAD.md: teacher and student page counts must match the plan")
    m3 = re.search(r"plus (\d+) slides = (\d+) for TpT", up)
    if not m3 or int(m3.group(1)) != len(SLIDES) or int(m3.group(2)) != len(PLAN) + len(SLIDES):
        errs.append("UPLOAD.md: slides and the total for TpT must match the deck and the PDF")
    bl = re.findall(r"^• (Teacher pages|Student pages): .*\((\d+) pages\)$", up, re.M)
    if len(bl) != 2 or sum(int(c) for _, c in bl) + 2 != len(PLAN):
        errs.append("UPLOAD.md: the page counts in the 'what's included' bullets must add up to the PDF (with the cover and terms page)")
    for t in TAGS:
        if t not in up:
            errs.append(f"UPLOAD.md: tag {t} missing")
    for c in range(1, CLASSES + 1):
        if f"Class {c}:" not in up:
            errs.append(f"UPLOAD.md: the class list must name Class {c}")
    for d_ in DESC_MUST:
        if d_.lower() not in up.lower():
            errs.append(f"UPLOAD.md: description must say '{d_}'")
    from pptx import Presentation
    prs = Presentation(D.files()["deck"])
    for i, s in enumerate(prs.slides, start=1):
        for sh in s.shapes:
            if sh.has_text_frame and sh.shape_type == 17:
                r = sh.text_frame.paragraphs[0].runs
                if r and r[0].font.name == "Source Sans 3" and r[0].font.size and r[0].font.size.pt >= 22:
                    for p in sh.text_frame.paragraphs:
                        if p.text.strip() and truncated(p.text.strip().rstrip(".")) and not p.text.strip().endswith((".", "?")):
                            errs.append(f"deck slide {i}: text '{p.text.strip()}' looks truncated (dangling last word)")
    for i, s in enumerate(prs.slides, start=1):
        badges = [sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and abs(sh.left / 914400 - 11.18) < 0.01 and abs(sh.top / 914400 - 0.3) < 0.01 and sh.text_frame.text.strip()]
        want = f"CLASSES 1–{CLASSES}" if SLIDES[i - 1][1] == "days" else f"CLASS {SLIDES[i - 1][0]}"
        if SLIDES[i - 1][1] == "title":
            continue
        if badges != [want]:
            errs.append(f"deck slide {i}: class badge {badges}, expected {want}")
    for i, s in enumerate(prs.slides, start=1):
        rule = min((sh.top for sh in s.shapes if sh.top / 914400 > 6.9 and sh.height / 914400 < 0.05), default=None)
        if rule is None:
            continue
        for sh in s.shapes:
            if sh.top < rule and (rule - (sh.top + sh.height)) / 914400 * 96 < FOOT_GAP and sh.top / 914400 < 6.9:
                errs.append(f"deck slide {i}: a shape ends {(rule - (sh.top + sh.height)) / 914400 * 96:.1f}px above the footer rule (< {FOOT_GAP}px)")
    from PIL import Image
    for k in DRAWINGS:
        im = Image.open(os.path.join(D.build_dir(), f"deck-{k}.png"))
        if im.mode != "RGBA" or im.getpixel((1, 1))[3] != 0 or im.getpixel((im.width - 2, im.height - 2))[3] != 0:
            errs.append(f"deck art '{k}' must be a PNG with a transparent background (no box on the slide)")
    F_ = D.files()
    for p in [F_["cover"], *F_["pv"]]:
        errs += edge_errors(p, os.path.basename(p))
    gen_m = os.path.getmtime(os.path.join(HERE, "gen.py"))
    for p in [F_["pdf"], F_["deck"], F_["deck_pdf"], F_["zip"], F_["preview"], F_["cover"], *F_["pv"], F_["upload"], F_["tpt"]]:
        if os.path.getmtime(p) < gen_m:
            errs.append(f"{os.path.basename(p)} is older than gen.py: rebuild")
    if not os.path.exists(os.path.join(HERE, "QA.md")) or "## Sources" not in open(os.path.join(HERE, "QA.md"), encoding="utf8").read():
        errs.append("QA.md with a '## Sources' heading is required (BandLab features and their help pages)")
    return errs


def check_summary():
    return ("the model 32-bar form (ten sections, hand-typed bars, first and last bars and start seconds; 32 bars = 128 beats = 64 s at 120 BPM, 2 s a bar; all six section types, the chorus three times); "
            "the layer plan (counts 1, 2, 3, 4, 2, 3, 4, 2, 4, 1; the chorus has the most layers, the verse and outro fewer, the bridge differs, the chords never stop); seconds per beat, per bar, per 8 bars and per 32 bars at four tempos "
            "(exact fractions, an independent float method and hand-typed values); the form map and layer map recounted from the data; 'Step N' references, page references and class badges agree "
            "with the plan; every drawing renders alone on a transparent ground with no ink at its edges; footer gap and dark-box padding on pages and slides; edges of cover.png and previews clear; "
            "no audio, lyrics, existing song or student work; BandLab named only as a compatibility word, with no logo, screenshot or endorsement claim, no numeric Studio limit, and every feature hedged where unverified; "
            "QA.md has the sources; no AI wording and no 'generated'; grades 7-12 text with four grade slugs; tags and subjects are not headings; no 'what changed' page (ORIGINAL); outputs newer than gen.py.")

def vocab8_page(n, wm=False):
    cells = "".join(
        f'<div class="box" style="padding:8pt 9pt 6pt"><p style="margin:0 0 2pt;font-size:11.2pt;line-height:1.3"><b style="font-family:Oswald;font-size:12.5pt;'
        f'text-transform:uppercase;letter-spacing:.02em">{a}</b> — {b}</p>'
        f'<div class="fl" style="margin:21pt 0 19pt"><b>In my own words:</b><span></span></div>'
        f'<div class="fl" style="margin:0 0 12pt"><b>{VOCAB_PROMPT}</b><span></span></div></div>' for a, b in VOCAB)
    inner = (f'<p style="font-size:11.4pt;margin:0 0 7pt">The eight words from your project sheet, with definitions. Rewrite each in your '
             f'own words, then show where it happens in your own piece.</p><div style="display:grid;grid-template-columns:1fr 1fr;gap:12pt">{cells}</div>')
    return D.page("Key vocabulary", "STUDENT", "Vocabulary", inner, n, wm, name=True, key="vocab")


PAGES["vocab"] = vocab8_page


def proj2_roomy(n, wm=False):
    """The shared requirements-and-steps page at a larger size, so the page does not end with a wide blank band (the shared builder stays untouched)."""
    global PROJ_SIZE
    old = PROJ_SIZE
    PROJ_SIZE = 12.7
    try:
        return D.proj2_page(n, wm)
    finally:
        PROJ_SIZE = old


PAGES["proj2"] = proj2_roomy











# ================================================================ UPLOAD.md, written by gen.py so every number matches the build
def write_upload():
    np_, ns = len(PLAN), len(SLIDES)
    n_teacher = (PLAN.index("example") + 1) - 1
    n_student = (PLAN.index("reflect") + 1) - (PLAN.index("kit") + 1) + 1
    assert 2 + n_teacher + n_student == np_, "page-count list must total the PDF"
    nt = len(LISTING_TITLE)
    desc = (f"{DESC_START} students plan and build a 32-bar pop song form in BandLab’s free web-based Studio, using an original form map: intro, verse, pre-chorus, chorus, bridge and outro. In this {CLASSES}-class-period unit they hear the parts in a song, "
            f"plan a form of exactly 32 bars at 120 BPM, which lasts 64 seconds, with a layer plan that makes the chorus the biggest section, build it from BandLab’s loops or their own beat, arrange it, and label every section on the timeline. "
            f"A first mix with volume and pan and an exported mixdown finish the project, and a short talk and a reflection close the unit.\n\n"
            f"Short on a tech unit that runs in a browser? Everything students need is the Studio, headphones and the printed pages. There is no audio in this resource and no song to license: you choose one song for the listening page, "
            f"and students map its sections by ear, plan every section and layer on paper, and then build their own.\n\n"
            f"Every number is worked out and checked: a beat at 120 BPM is 60 ÷ 120 = 0.5 seconds, a bar is 2 seconds, 8 bars last 16 seconds and 32 bars last 64 seconds, so in the model form the first chorus starts at bar 9, 16 seconds in, and the bridge at bar 23, 44 seconds in. "
            f"The steps are written for BandLab’s Studio (the loop library, the Drum Machine, the tempo and metronome settings, copying, repeating and slicing regions, renaming regions, volume and pan, and the Download and Mixdown As menu); "
            f"where a control may sit somewhere else in your version, the pages say “if your version has it”. The music ideas (song form, layers, bars and seconds) carry over to other music software.\n\n"
            f"WHAT'S INCLUDED (ZIP: {np_}-page PDF = 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page, plus {ns}-slide intro deck as .pptx and PDF)\n"
            f"• Teacher pages: how to use, unit overview, setup (with a tempo check box), a {CLASSES}-class pacing guide with the deck slides for each class, two pages of teacher notes (struggles, variations, resources, grading), a BandLab quick reference and a worked example with its layer map and section times ({n_teacher} pages)\n"
            f"• Student pages: a kit page (the six parts of a song and the 32-bar model form map), a listen page (a blank map to fill in for a song you choose), a bars page (seconds per beat, bar, 8 and 32 bars at four tempos, section start times, practice questions with answers), "
            f"a plan page (a blank form and layer plan with the rules to check), a build page (a blank 32-bar strip to label, build, arrange, label, mix and export checklists), the 3-page project sheet (overview, goals, vocabulary, requirements, steps, tips, submission checklist), "
            f"the /{RUBRIC_TOTAL} rubric, a vocabulary page, a feedback planner and a reflection page ({n_student} pages)\n"
            f"• Teacher-presented intro deck, {ns} slides with speaker notes on every slide: a think-and-share, the parts of a song, the 32-bar form map, bars and seconds, layers, planning, the BandLab steps, labeling, mixing, what to turn in and the rubric\n\n"
            f"THE FOUR CLASS PERIODS\n"
            f"• Class 1: learn the parts of a song, map one by ear and work out bars and seconds\n"
            f"• Class 2: plan the 32-bar form and the layers, then start building the sections in BandLab\n"
            f"• Class 3: arrange, label every section, mix with volume and pan, export a mixdown\n"
            f"• Class 4: present, give feedback and reflect\n\n"
            f"WHAT STUDENTS LEARN\n"
            f"• Song form: intro, verse, pre-chorus, chorus, bridge and outro, and what each one does\n"
            f"• Bars and tempo: BPM as seconds per beat and per bar, and the start time of any bar\n"
            f"• Layers: building energy into the chorus by adding a layer, and releasing it by taking one away\n"
            f"• A first mix: volume before pan, turning things down before turning anything up\n\n"
            f"GOOD TO KNOW\n"
            f"• There is no audio in this resource, no loops, no drum kits, no lyrics, no existing song, no BandLab project files and no student work. Every form and plan is original and students make every sound themselves\n"
            f"• Needs BandLab’s Studio in a web browser, a BandLab account for each student (check what your school allows) and headphones; nobody has to read notation. Features are written from BandLab’s public help pages and blog and the pages ask you to try each step in your own version first\n"
            f"• Rubric: 5 categories scored 1-5, /{RUBRIC_TOTAL}; the final grade is the average of the student's and the teacher's score\n"
            f"• Grades 7-12; 4 class periods; music technology, general music and music production classes\n"
            f"• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present the PDF copy, which shows the intended look\n"
            f"• Every student page prints well in black and white\n\n"
            f"BandLab is a trademark of its owner, named only to describe compatibility. This resource is not affiliated with or endorsed by BandLab, and it contains no BandLab logos or screenshots.\n\n"
            f"Part of the Hudson Beat BandLab project series\n"
            f"Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this\n"
            f"Follow the Hudson Beat store for new music resources every week")
    md = f"""# UPLOAD: Song Structure in BandLab, original pop song form unit (TpT 142)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`; edit the text there.

**Files to attach**
- Resource (digital download): `{SLUG}.zip`. It holds three files in a folder "{ZIP_DIR}":
  - `{SLUG}.pdf`: the teacher and student resource, {np_} pages, US Letter portrait.
  - `{SLUG}-intro-deck.pptx`: the teacher-presented intro deck, {ns} slides (16:9), speaker notes and a Class badge on every slide (the four-classes slide carries "Classes 1-4").
  - `{SLUG}-intro-deck.pdf`: a PDF copy of the deck, {ns} pages.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

TpT takes one product file, so the PDF, the .pptx and the deck PDF go up together as the ZIP (`files.product` in tpt.json; `zip_contents` lists what is inside). **No audio, video, lyrics, existing songs, recordings, loops, drum kits, presets, logos, screenshots, student work or BandLab project files are in the ZIP.**

**Page count, adding up to the PDF:** 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page = {np_} pages; plus {ns} slides = {np_ + ns} for TpT's "Number of pages or slides".

## 1. Title

```
{LISTING_TITLE}
```
({nt} characters; the limit is 80.) "BandLab" opens the title (within the first 30 characters), as a compatibility word only; the plain search phrases follow ("Song Structure", "Pop Song Form", "Music Tech"). No season word.

## 2. Description

```
{desc}
```

## 3. Grades

7th, 8th, 9th, 10th (`7th-grade`, `8th-grade`, `9th-grade`, `10th-grade` in tpt.json). TpT allows four grade levels and the unit is written for grades 7-12, so the four lowest levels are listed and the description and cover say "Grades 7-12".

## 4. Subjects and tags

- Subjects in tpt.json: {"; ".join(SUBJECTS)} (all are in `tpt/SUBJECT-OPTIONS.json` and none is a heading)
- Tags in tpt.json: {", ".join(TAGS)} (six exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6).
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (the practice answers are printed under each "Try it" box and the worked example gives the model form's start bars and seconds)

## 5. Resource type

- Unit Plans
- Projects
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology): MU:Cr2.1, MU:Cr3.1, MU:Pr6.1, MU:Re7.2. Tag only if it matches how the teacher uses it.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}. Set by the queue ($8, evergreen) for a unit with {np_} pages + {ns} slides, a 32-bar model form map with computed start times, a layer plan and a worked example.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the {CLASSES}-class pacing guide, the kit page, the bars page and the build page. "Number of pages or slides" is {np_ + ns} ({np_} pages + {ns} slides).

## 9. Before you click publish

- [ ] **Needs QA approval first.** This is a new unit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. Evergreen: no season rule.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording, BandLab logo, BandLab screenshot or project file anywhere (`gen.py --check` scans every output and every file in this folder). BandLab is named only as a compatibility word and the terms page and the quick reference say it is not affiliated with or endorsed by BandLab.
- [ ] **Every BandLab feature is sourced or hedged.** QA.md has a "Sources" section listing each feature named (the loop library (BandLab Sounds, Loop Packs, Browse Loops), the Drum Machine, copying regions, the Loop control, Slice, Rename Region, track rename, volume and pan, the metronome and tempo arrow, Download and Mixdown As) with the public BandLab page that confirms it. Section markers were searched for and not confirmed, so they are not named: sections are labeled by renaming regions (web) and on the printed form map. No numeric limit of the Studio is stated.
- [ ] **Numbers checked (all recomputed in `gen.py --check`).** Beat = 60 / BPM, bar = 240 / BPM: at 120 BPM a beat is 0.5 s and a bar 2 s. The model form is 2 + 4 + 2 + 4 + 4 + 2 + 4 + 4 + 4 + 2 = 32 bars = 128 beats = 64 s, with sections starting at 0, 4, 12, 16, 24, 32, 36, 44, 52 and 60 s. The layer counts are 1, 2, 3, 4, 2, 3, 4, 2, 4, 1.
- [ ] **Original project.** Built with `ORIGINAL = True` in this folder's copy of the builder (`dmp2.py`, forked from the BandLab sibling 138 so the kit can say BandLab and list grades 7-12; the shared copy is untouched): no "what changed" page and no disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Presentation & Reflection" row. The form vocabulary and the plan are original; no song from the owner's DMP1 song-form sheets is named.
- [ ] **Open questions for the owner:** (1) **Grades.** TpT allows four, so tpt.json lists 7th-10th while the text says 7-12; say if you want 9th-12th instead. (2) **Series line.** The closing line says "Part of the Hudson Beat BandLab project series"; no bundle is promised. (3) **Free account.** The description says BandLab's Studio is free and needs an account for each student; confirm that matches your own school's BandLab setup. (4) **Listening song.** The listen page has no song and no key: the teacher picks any song. Say if you want a suggested-songs list like the DMP1 unit (that would name real songs). (5) **Section labels.** Sections are labeled with Rename Region (web Studio) because markers were not confirmed; say if you want markers added after checking a live Studio.
"""
    with open(os.path.join(HERE, "UPLOAD.md"), "w", encoding="utf8") as f:
        f.write(md)

def dark_box_errors():
    """Rendered check on the deck PDF: for every black box (filled rectangle taller than 0.5 in) on every slide, the lowest text line inside it ends at least
    DECK_BOX_PAD_IN above the box's bottom edge (and no line crosses the edge)."""
    errs = []
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    prs = Presentation(D.P(f"{SLUG}-intro-deck.pptx"))
    pdf = D.P(f"{SLUG}-intro-deck.pdf")
    xml = subprocess.run(["pdftotext", "-bbox", pdf, "-"], capture_output=True, text=True, check=True).stdout
    pages = xml.split("<page ")[1:]
    if len(pages) != len(prs.slides):
        return [f"deck PDF has {len(pages)} pages but the deck has {len(prs.slides)} slides"]
    for i, (sl, pg_xml) in enumerate(zip(prs.slides, pages), start=1):
        words = [(float(a) / 72, float(b) / 72, float(c) / 72, float(d) / 72) for a, b, c, d in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)"', pg_xml)]
        for sh in sl.shapes:
            try:
                dark = sh.fill.type == 1 and sh.fill.fore_color.rgb == RGBColor(0, 0, 0)
            except Exception:
                continue
            x0, y0, w, h = (sh.left / 914400, sh.top / 914400, sh.width / 914400, sh.height / 914400)
            if not dark or h < 0.5 or sh.auto_shape_type not in (MSO_SHAPE.RECTANGLE, MSO_SHAPE.ROUNDED_RECTANGLE):    # step-number circles are not boxes
                continue
            bottom = y0 + h
            ins = [wd for wd in words if x0 <= (wd[0] + wd[2]) / 2 <= x0 + w and wd[3] > y0 and wd[1] < bottom]
            if ins and max(wd[3] for wd in ins) > bottom - DECK_BOX_PAD_IN:
                errs.append(f"deck slide {i}: text in the black box at y {y0:.2f} in ends {max(wd[3] for wd in ins):.2f} in, within {DECK_BOX_PAD_IN * 96:.0f} px of the box bottom {bottom:.2f} in")
    return errs


def dark_box_page_errors():
    """Rendered-DOM check on the product and preview PDFs: text inside a dark (black or very dark) box on a page stays at least 8 px above the box's bottom edge."""
    errs = []
    js = D.write("dark.js", r"""
const { chromium } = require('playwright');
const url = require('url');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto(url.pathToFileURL(process.argv[2]).href, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.emulateMedia({ media: 'print' });
  const res = await page.evaluate(() => {
    const out = [];
    document.querySelectorAll('section.page').forEach((s, i) => {
      s.querySelectorAll('*').forEach(el => {
        const cs = getComputedStyle(el);
        const m = cs.backgroundColor.match(/rgba?\((\d+), (\d+), (\d+)(?:, ([\d.]+))?\)/);
        if (!m || (m[4] !== undefined && parseFloat(m[4]) < 0.5)) return;
        if (['TH', 'TD', 'TR', 'TABLE'].includes(el.tagName) || /\blv\b/.test(el.className)) return;
        if (+m[1] > 60 || +m[2] > 60 || +m[3] > 60) return;
        const r = el.getBoundingClientRect();
        if (r.height < 20 || r.width < 60) return;
        let low = -1e9;
        const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
        let n;
        while ((n = w.nextNode())) {
          if (!n.textContent.trim()) continue;
          const rg = document.createRange(); rg.selectNodeContents(n);
          Array.from(rg.getClientRects()).forEach(q => { if (q.bottom > low) low = q.bottom; });
        }
        if (low > -1e8) out.push({ page: i + 1, key: s.dataset.key, gap: r.bottom - low, cls: el.className });
      });
    });
    return out;
  });
  require('fs').writeFileSync(process.argv[3], JSON.stringify(res));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
""")
    for name, label in (("resource.html", "PDF"), ("preview.html", "PREVIEW")):
        html = os.path.join(D.build_dir(), name)
        if not os.path.exists(html):
            continue
        out = os.path.join(D.build_dir(), "dark-" + name + ".json")
        subprocess.run(["node", js, html, out], check=True, env=D.node_env())
        for o in json.load(open(out)):
            if o["gap"] < FOOT_GAP:
                errs.append(f"{label} page {o['page']} ({o['key']}): text in a dark box ({o['cls']}) ends {o['gap']:.1f}px above the box bottom (< {FOOT_GAP}px)")
    return errs


def thank_you_terms(n, wm=False):
    """The shared terms page plus a thank-you and rating note above the disclosure line (the shared builder stays untouched)."""
    html = D.terms_page(n, wm)
    note = ('<div class="box acc-b" style="margin:4pt 0 6pt;padding:6pt 10pt"><span class="k">Thank you, and please rate this resource</span>'
            '<p style="margin:0;font-size:10.4pt;line-height:1.38">Thank you for choosing this project for your students. If you leave a rating on Teachers Pay Teachers you earn TpT credits for feedback, '
            'and it helps other teachers find the resource. Follow the Hudson Beat store for new music resources every week.</p></div>')
    marker = f'<p class="small">{D.DISCLOSURE}</p>'
    assert marker in html, "terms page marker not found"
    return html.replace(marker, note + marker)


PAGES["terms"] = thank_you_terms


# the deck's "three classes" slide covers all classes, so its badge reads Classes 1-3 (applied after the shared deck builder runs; the shared builder stays untouched)
_orig_build_deck = D.build_deck


def _build_deck_with_true_badges(img):
    _orig_build_deck(img)
    from pptx import Presentation
    path = D.P(f"{SLUG}-intro-deck.pptx")
    prs = Presentation(path)
    for i, s in enumerate(prs.slides, start=1):
        if SLIDES[i - 1][1] != "days":
            continue
        done = 0
        for sh in s.shapes:
            if sh.has_text_frame and abs(sh.left / 914400 - 11.18) < 0.01 and abs(sh.top / 914400 - 0.3) < 0.01 and sh.text_frame.text.strip().upper().startswith("CLASS"):
                sh.text_frame.paragraphs[0].runs[0].text = f"CLASSES 1–{CLASSES}"
                done += 1
        assert done == 1, f"slide {i}: class badge not found"
    prs.save(path)


D.build_deck = _build_deck_with_true_badges

# the "listen" slide's black box: the shared builder leaves an empty subtitle line between the heading and the teacher line and sets the teacher line on the box's bottom edge.
# Re-lay it out here (the shared builder stays untouched): heading, a tight gap, the body, then DECK_BOX_PAD_IN of padding below the last line.
_build_deck_shared = D.build_deck


def _build_deck_with_listen_box(img):
    _build_deck_shared(img)
    from pptx import Presentation
    from pptx.util import Inches
    path = D.P(f"{SLUG}-intro-deck.pptx")
    prs = Presentation(path)
    for i, s in enumerate(prs.slides, start=1):
        if SLIDES[i - 1][1] != "listen":
            continue
        shapes = list(s.shapes)
        box = [sh for sh in shapes if abs(sh.left / 914400 - 0.6) < 0.01 and abs(sh.top / 914400 - 2.0) < 0.01 and abs(sh.height / 914400 - 2.0) < 0.01]
        sub = [sh for sh in shapes if sh.has_text_frame and abs(sh.top / 914400 - 2.82) < 0.01 and not sh.text_frame.text.strip()]
        body = [sh for sh in shapes if sh.has_text_frame and abs(sh.top / 914400 - 3.38) < 0.01 and sh.text_frame.text.strip()]
        assert len(box) == 1 and len(sub) == 1 and len(body) == 1, f"slide {i}: listen box shapes not found"
        sub[0]._element.getparent().remove(sub[0]._element)
        body[0].top, body[0].height = Inches(2.78), Inches(0.62)       # two 18 pt lines, straight under the heading
        box[0].height = Inches(1.75)                                   # box bottom 3.75 in; last line ends near 3.4 in
    prs.save(path)


D.build_deck = _build_deck_with_listen_box



# ================================================================ Cover 2.0 (STYLE.md 3b): the cover and thumbnails 2-4 (the shared builder stays untouched; its square-image functions are replaced here)
def _sq2(inner, band):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{D.font_css()}html,body{{margin:0;background:#fff}}{D.SQ_CSS.replace("ACCENT", ACCENT)}'
            f'.rib {{ position:absolute; background:#000; color:#fff; font-family:Oswald; font-weight:700; text-transform:uppercase; letter-spacing:.04em; white-space:nowrap; padding:6px 22px 8px; }}'
            f'.stepn {{ width:58px; height:58px; border-radius:50%; background:{ACCENT}; color:#fff; font-family:Oswald; font-weight:700; font-size:38px; line-height:58px; text-align:center; flex:0 0 auto; }}'
            f'</style></head><body><div class="sq"><div class="store">{D.BRAND}</div>{inner}<div class="band">{band}</div></div></body></html>')


def cover2():
    band = D.sq_band().replace(" · ", " <em>·</em> ")
    s = SQ_COVER
    inner = (
        # the colour block behind the title
        f'<div style="position:absolute;left:44px;right:44px;top:548px;height:372px;background:{ACCENT};border-radius:18px"></div>'
        # the hero art, whole, overlapping the block's top edge
        f'<div style="position:absolute;left:60px;top:92px;width:500px">{D.body_svg(hero_body())}</div>'
        # a real page, slightly rotated, fully on the white ground
        f'<div class="shot" style="position:absolute;left:640px;top:70px;width:250px;transform:rotate(3deg);box-shadow:5px 5px 0 rgba(0,0,0,.35)"><img src="kit.png"></div>'
        # two callout ribbons, clear of the page above and at least 40 px clear of the title block below
        f'<div class="rib" style="right:52px;top:412px;font-size:28px;transform:rotate(-3deg)">{len(SLIDES)}-slide deck included</div>'
        f'<div class="rib" style="right:52px;top:460px;font-size:28px;background:{ACCENT};border:3px solid #000;transform:rotate(-3deg)">{CLASSES} class periods</div>'
        # the title block, white on the colour block
        f'<div style="position:absolute;left:44px;right:44px;top:566px;text-align:center;color:#fff">'
        f'<div class="hd" style="font-size:{s["a"]}px">{COVER_A}</div>'
        + "".join(f'<div class="hd" style="font-size:{s["b"]}px;margin-top:2px">{escape(x)}</div>' for x in SQ_B_LINES) +
        f'<div style="font-family:Oswald;font-weight:500;letter-spacing:.2em;font-size:19px;margin-top:14px;text-transform:uppercase">Hudson Beat <span style="opacity:.7">·</span> BandLab project series</div></div>')
    return _sq2(inner, band)


def _shot(src, style, wm=60):
    return f'<div class="shot" style="position:absolute;{style}"><img src="{src}"><div class="swm" style="font-size:{wm}px">PREVIEW</div></div>'


def preview2_1(img):
    """Thumbnail 2: the real pacing page at full size and a callout about the count."""
    inner = (f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center">{D.sq_head(1)}</div>'
             + _shot("pacing.png", "left:70px;top:222px;width:490px;transform:rotate(-2deg)", 80) +
             f'<div style="position:absolute;left:612px;top:236px;width:332px;background:{ACCENT};border:3px solid #000;border-radius:14px;color:#fff;text-align:center;padding:16px 0 20px">'
             f'<div class="hd" style="font-size:80px">{len(PLAN)} pages</div><div class="hd" style="font-size:50px;margin-top:4px">+ {len(SLIDES)} slides</div>'
             f'<div class="sub" style="font-size:30px;margin-top:8px">{CLASSES} class periods</div></div>'
             f'<div style="position:absolute;left:612px;top:560px;width:340px;font-family:Oswald;font-weight:500;text-transform:uppercase;font-size:26px;line-height:1.2;letter-spacing:.03em">'
             + "".join(f'<div style="margin-bottom:16px;display:flex;gap:12px"><span style="color:{ACCENT}">■</span><span>{t}</span></div>' for t in
                       ("Pacing guide, slide by slide", "Worked example", f"/{RUBRIC_TOTAL} rubric and feedback planner", "Vocabulary and reflection")) + '</div>')
    return _sq2(inner, SQ_BANDS[1])


def preview2_2(slides):
    """Thumbnail 3: how it works, three numbered steps with a page crop each."""
    steps = [("1", "Learn the parts", "kit.png", "Six sections, one form map"),
             ("2", "Plan the layers", "groove.png", "Who plays, and when"),
             ("3", "Build and label", "form.png", "32 bars, 64 seconds")]
    cols = ""
    for i, (n, t, img, cap) in enumerate(steps):
        x = 30 + i * 322
        cols += (f'<div style="position:absolute;left:{x}px;top:252px;width:298px">'
                 f'<div style="display:flex;gap:12px;align-items:center;height:84px"><div class="stepn">{n}</div><div class="hd" style="font-size:27px;text-align:left;white-space:normal;line-height:1.02">{t}</div></div>'
                 f'<div class="shot" style="margin-top:20px;margin-right:10px"><img src="{img}"><div class="swm" style="font-size:40px">PREVIEW</div></div>'
                 f'<div class="sub" style="font-size:27px;margin-top:24px;line-height:1.15;white-space:normal;font-weight:400">{cap}</div></div>')
    call = (f'<div style="position:absolute;left:44px;right:44px;top:830px;background:{ACCENT};border:3px solid #000;border-radius:14px;color:#fff;text-align:center;padding:10px 0 12px">'
            f'<div class="hd" style="font-size:34px">Also: listening page, rubric and {len(SLIDES)} slides</div></div>')
    inner = f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center">{D.sq_head(2)}</div>' + cols + call
    return _sq2(inner, SQ_BANDS[2])


def preview2_3(imgs):
    """Thumbnail 4: what is included: three pages side by side, each whole, and a deck slide with the list."""
    items = ("Kit, listen, bars, plan and build pages", "Form map and worked example", f"{len(SLIDES)}-slide intro deck, .pptx + PDF", "No audio files")
    lst = "".join(f'<div style="margin-bottom:14px;display:flex;gap:12px"><span style="color:{ACCENT}">■</span><span>{t}</span></div>' for t in items)
    pages = ("tn1", "Teacher notes"), ("example", "Worked example"), ("rubric", "Rubric")
    row = "".join(_shot(f"{k}.png", f"left:{44 + i * 316}px;top:224px;width:286px", 44) +
                  f'<div class="hd" style="position:absolute;left:{44 + i * 316}px;top:614px;width:286px;font-size:24px;text-align:center">{lbl}</div>' for i, (k, lbl) in enumerate(pages))
    inner = (f'<div style="position:absolute;left:0;right:0;top:56px;text-align:center">{D.sq_head(3)}</div>' + row
             + _shot("slide16.png", "left:44px;top:672px;width:400px", 44)
             + f'<div style="position:absolute;left:482px;top:676px;width:480px;font-family:Oswald;font-weight:500;text-transform:uppercase;font-size:25px;line-height:1.12;letter-spacing:.03em">{lst}</div>')
    return _sq2(inner, SQ_BANDS[3])


D.cover_square, D.preview_square_1, D.preview_square_2, D.preview_square_3 = cover2, preview2_1, preview2_2, preview2_3


if __name__ == "__main__":
    if "--check" not in sys.argv:
        write_upload()
        D.deck_art = deck_art_transparent
    D.main(sys.modules[__name__])

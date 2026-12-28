#!/usr/bin/env python3
"""Logic Pro project kit: Mixing Basics, a before-and-after mix of the student's own song (TpT 182): the teacher resource, the intro deck and the listing files.

    python3 gen.py            build everything into this folder (also writes UPLOAD.md)
    python3 gen.py --lowres   same, but square images at scale 1 and small page shots (self-check only; --check rejects it)
    python3 gen.py --check    verify content and layout: the compressor arithmetic (output = threshold + (input - threshold) / ratio above the threshold; gain reduction = input - output; exact fractions, a float
                              method and hand-typed values), the frequency map (bands touch, cover 20 Hz to 20 kHz, about 10 octaves, log positions recomputed), the stereo plan, the drawings recounted from the
                              data, the pacing minutes (every class adds up to the period), page and slide counts, rubric total, 'Step N' references, class badges, page references, drawings rendered alone on a transparent
                              ground, the hero art, files, fonts, fit and overlap, dead space, footer gap, black-box padding, cover and preview edges, banned strings, tpt.json and UPLOAD.md

An ORIGINAL Hudson Beat project (dmp2.ORIGINAL = True). Students open a song they made earlier, bounce a 'Before', then balance and pan the tracks, shape them with Channel EQ, control them with Compressor,
add space with ChromaVerb on an aux channel strip, set the output level, bounce an 'After' and compare, with a listening checklist before and after and a peer checklist. No audio ships. The hero is the pre-made
four-fader mixer art (art/hero.png, from tpt/_art/next). The shared builder is ../_dmp2_common/dmp2.py (untouched).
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
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "_dmp2_common"))
import dmp2 as D  # noqa: E402

ORIGINAL = True
SLUG = "mixing-basics-in-logic-pro-project"
TITLE = "Mixing Basics"
ACCENT = "#2A8530"          # this product's single accent: leaf green (hue about 124), not used by covers 169-181 (teal, blue, indigo, brown, orange-gold, rose, yellow, slate, sand, red, tangerine, purple, wine) or by 148 (icy blue)
ACC_LIGHT = "#DCEFDD"
PRICE = "8.00"
CLASSES = 3
TITLE_SLIDE_NO_CLASS = True   # the title slide covers all three classes, so it carries no single-class text and no badge (the shared deck check honors this)
PERIOD = 50                 # minutes in a class period (the pacing page says so, and every class's minutes add up to it)
GRADES_TEXT = "9–12"
GRADE_SLUGS = ["9th-grade", "10th-grade", "11th-grade", "12th-grade"]
TAGS = ["Project-based Learning", "Projects", "Unit Plans", "Career and Technical Education", "Activities"]     # exact entries of tpt/TAG-OPTIONS.json, none a heading
SUBJECTS = ["Music", "Computer Science - Technology"]     # both in SUBJECT-OPTIONS.json, none a heading
ANSWER_KEY = None
LISTING_TITLE = "Logic Pro Mixing Basics Project | Channel EQ, Compressor, ChromaVerb | Gr 9-12"
DESC_START = "Mixing project for high school music technology:"
DESC_MUST = ["Channel EQ", "Compressor", "ChromaVerb", "balance", "pan", "gain reduction", "Before", "After", "listening checklist", "50-minute", "no audio"]
ZIP_DIR = "Mixing Basics in Logic Pro - Hudson Beat"
ZIP_DATE = (2026, 12, 28, 12, 0, 0)
TYPE = "Original Project"
PROJ_LINE = "Music Technology | <i>A before-and-after mix of a song you made: balance, pan, Channel EQ, Compressor, ChromaVerb</i> | 3 class periods"
DECK_STRAP = "A mixing project in Logic Pro"
REFLECT_ROW = "Listening &amp; Reflection"
# split so this file never contains them (the --check scan reads every file in this folder)
BANNED_EXTRA = ["Rud" + "olph", "Fro" + "sty", "Gri" + "nch", "Santa Claus " + "Is", "Jingle Bell " + "Rock", "Feliz " + "Navidad",
                "Mari" + "ah Carey", "Spoti" + "fy", "You" + "Tube", "Nin" + "tendo", "Ro" + "land",
                "Star " + "Wars", "Hans " + "Zimmer", "John " + "Williams", "Harry " + "Potter", "Pix" + "ar", "Lord of the " + "Rings",
                "Ak" + "ai", "Ab" + "leton", "FL " + "Studio", "Sound" + "Cloud", "Tik" + "Tok", "Spl" + "ice", "Ser" + "um", "Ama" + "zon",
                "Mas" + "sive", "Sylen" + "th", "Vit" + "al", "Dia" + "na", "Omni" + "sphere", "Pro" + "phet",
                "Mini" + "moog", "Jun" + "o", "Ober" + "heim", "Pro " + "Tools", "Audi" + "tion", "Ban" + "dLab",
                "Pod" + "cast", "Chat" + "GPT", "Ale" + "xa", "Si" + "ri", "Fab" + "Filter", "i" + "Zotope", "Uni" + "versal Audio", "Pul" + "tec", "LA-" + "2A"]

# ================================================================ page plan (cover, teacher pages 2-9, student pages 10-23, terms 24)
PLAN = ["cover", "howto", "overview", "setup", "pacing", "tn1", "tn2", "logicref", "example",
        "listen", "balance", "eq", "comp", "fix", "space", "export", "proj1", "proj2", "proj3", "rubric", "vocab", "present", "reflect", "terms"]


def pg(k):
    return PLAN.index(k) + 1


# ================================================================ the numbers (every number is verified in --check)
F = Fraction
# ---- the compressor model: above the threshold every RATIO dB of input gives 1 dB of output; below it nothing changes
COMP_T = -20                    # the model threshold (dB), an illustration and not a setting to copy
COMP_R = 4                      # the model ratio, 4:1
COMP_IN = -8                    # the model peak (dB)
RATIOS = (2, 3, 4, 8)           # the ratio table's rows (at the model threshold and the model peak)
INPUTS = (-30, -20, -14, -8, -2, 0)    # the input table's rows (at the model threshold and ratio)


def comp_out(inp, t=COMP_T, r=COMP_R):
    inp = F(inp)
    return F(inp) if inp <= t else F(t) + (inp - t) / F(r)


def comp_gr(inp, t=COMP_T, r=COMP_R):
    return F(inp) - comp_out(inp, t, r)


def db(x):
    """A dB value for print: a true minus sign and at most one decimal."""
    x = float(x)
    s = f"{abs(x):.1f}".rstrip("0").rstrip(".")
    return ("−" if x < 0 else "") + s


# ---- the frequency map (a rough guide: sources draw these edges a little differently)
BANDS = [("SUB", 20, 60, "felt more than heard"), ("BASS", 60, 250, "weight and thump"), ("LOW MID", 250, 500, "can sound muddy or boxy"),
         ("MID", 500, 2000, "body of most sounds"), ("PRESENCE", 2000, 6000, "clarity and bite"), ("AIR", 6000, 20000, "sparkle, and hiss")]
F_LO, F_HI = 20, 20000
LOGSPAN = math.log10(F_HI / F_LO)           # 3 decades


def band_text(lo, hi):
    return f"{lo:,}–{hi:,} Hz"


def band_of(hz):
    for nm, lo, hi, _ in BANDS:
        if lo <= hz < hi:
            return nm
    return BANDS[-1][0]


def octaves(a, b):
    return math.log2(b / a)


# ---- the sample stereo plan (a starting idea, not a rule): pan position from -1 (hard left) to +1 (hard right)
STEREO_PLAN = [("Lead", 0.0), ("Bass", 0.0), ("Drums", 0.0), ("Keys", -0.5), ("Guitar", 0.5), ("Pad", -1.0), ("Shaker", 1.0)]
PAN_MARKS = [("HARD LEFT", -1.0), ("LEFT", -0.5), ("CENTER", 0.0), ("RIGHT", 0.5), ("HARD RIGHT", 1.0)]
# ---- the pacing minutes (a 50-minute period): every class adds up to PERIOD
MINUTES = {1: [("Think and share, slides 2–5", 8), ("Open the song and bounce the Before (slide 6)", 7), ("Demonstrate the strip, balance and pan (slides 7–9)", 10), ("Students balance and pan", 25)],
           2: [("Recap and listen", 5), ("Demonstrate Channel EQ (slides 10–12)", 10), ("Students use Channel EQ", 10), ("Demonstrate Compressor and the fix-it table (slides 13–15)", 10), ("Students use Compressor", 15)],
           3: [("Recap and listen", 5), ("Demonstrate a send and ChromaVerb (slides 16–17)", 7), ("Students add ChromaVerb", 13), ("Set the level and bounce the After (slide 18)", 5), ("Compare in small groups and peer checklists (slide 21)", 10), ("Reflection", 10)]}


def fmt(x):
    x = float(x)
    x = round(x + 1e-9, 4)
    return f"{x:.0f}" if x == int(x) else f"{x:g}"


def padded(body, W, H, M=10):
    """Wrap a drawing's body with M units of clear padding on all four sides (wider than the thickest outer stroke), so no edge pixel is ever inked."""
    return f'<g transform="translate({M},{M})">{body}</g>', W + 2 * M, H + 2 * M


SS_LABELS = []


def lab_ss(diagram, text, size, room):
    """A Source Sans label: its width is measured with Source Sans metrics in --check."""
    SS_LABELS.append((diagram, text, size, room))


# ================================================================ the project text (original; students read these pages)
THEME = ("A mix is the balance between the tracks of a song: how loud each is, where it sits from left to right, how its tone is shaped, how steady its level is and how much room it seems to be in. "
         "In this project students open a song they made earlier, bounce it as it is (Before), then balance and pan the tracks, use Channel EQ and Compressor, add ChromaVerb on an aux channel strip, "
         "set the output level and bounce it again (After). They compare the two with a listening checklist. Students make every sound themselves, so no existing recording is used.")
THEME_NOTE = ("Every setting named in this kit is a starting idea and not a rule. Songs, speakers and ears differ, so the pages give ranges and questions to try (for example ‘a few dB’), never one correct setting. "
              "Mixing is learned by listening: the checklists ask what students hear, not what a meter says.")
OVERVIEW = ("Mix a song you made earlier in Logic Pro. Students choose a section of at least 8 bars with four or more tracks and bounce it as it is, the Before. They balance the volume faders and pan the tracks, use Channel EQ to make room, "
            "use Compressor to even out a track and read its gain reduction meter, and send tracks to ChromaVerb on an aux channel strip. They keep the output below 0 dBFS, bounce the After, "
            "compare the two with a listening checklist and a classmate’s checklist, and present what they changed and why.")
GOALS = ["Balance the volume faders and pan the tracks so every part can be heard, and say where each track sits in the stereo picture",
         "Use Channel EQ to shape a track and to make room for another, and read a frequency map from low to high",
         "Use Compressor, explain threshold and ratio, and work out the output level and the gain reduction for a given input",
         "Add space with ChromaVerb on a send, set the output level with headroom, and judge the work by comparing a Before bounce with an After bounce"]
VOCAB = [("Balance", "How loud each track is compared with the others, set with the volume faders"),
         ("Pan", "A track’s position from left to right in the stereo picture"),
         ("Frequency", "How high or low a sound is, measured in hertz (Hz); doubling the frequency raises the pitch by one octave"),
         ("Channel EQ", "Logic’s equalizer for one channel strip; it turns parts of the frequency range up or down"),
         ("Compressor", "An effect that turns down the part of the signal above the threshold, so loud and quiet parts are closer in level"),
         ("Reverb", "The sound of a space: many quick echoes that fade away; ChromaVerb is Logic’s reverb"),
         ("Headroom", "The room left between the loudest peak and 0 dBFS, the top of the digital scale, where clipping begins"),
         ("Bounce", "To render the project, or the cycle range, to an audio file such as an .mp3 or .wav")]
REQS = ["Choose a song you made earlier with four or more tracks and a section of at least 8 bars to mix (page @LISTEN)",
        "Bounce the section as it is and name it Before; fill in the Before listening checklist (page @LISTEN)",
        "Balance every track with the volume faders and pan at least two tracks away from the center (page @BALANCE)",
        "Use Channel EQ on at least two tracks and write what you changed and why (pages @EQ and @FIX)",
        "Use Compressor on at least one track and read its gain reduction meter (page @COMP)",
        "Send at least one track to ChromaVerb on an aux channel strip and set the amount by ear (page @SPACE)",
        "Keep the output peaks below 0 dBFS, bounce the section as After, then compare, trade checklists and reflect (pages @EXPORT, @PRESENT and @REFLECT)"]
FILE_NAME = "“Your Name – Mix”"
STEP_NAMES = ["Listen and plan", "Balance and pan", "Shape with Channel EQ", "Control with Compressor", "Add space with ChromaVerb", "Set the level and bounce", "Compare, listen &amp; present"]
STEPS = ["<b>Listen and plan</b> — Choose your song and section, bounce the Before, listen with the checklist and write your mix plan (page @LISTEN)",
         "<b>Balance and pan</b> — Set the faders one track at a time and place the tracks from left to right (page @BALANCE)",
         "<b>Shape with Channel EQ</b> — Read the frequency map, remove what a track does not need and make room where tracks crowd (pages @EQ and @FIX)",
         "<b>Control with Compressor</b> — Even out a track, read the gain reduction meter and work out the numbers (pages @COMP and @FIX)",
         "<b>Add space with ChromaVerb</b> — Send tracks to a reverb on an aux channel strip and set the amount by ear (page @SPACE)",
         "<b>Set the level and bounce</b> — Check the output meter, leave headroom and bounce the After (page @EXPORT)",
         "<b>Compare, listen &amp; present</b> — Play the Before and the After at the same loudness, fill in the checklists, then present and reflect (pages @EXPORT, @PRESENT and @REFLECT)."]
TIPS = ["Change one thing at a time and listen after each change, so you know what it did.",
        "Take breaks and keep the volume moderate: tired ears and loud headphones mislead you and can harm hearing.",
        "Compare the Before and the After at the same loudness. A louder version often sounds better even when it is not.",
        "If you are not sure an effect helps, switch it off and listen again. Less is often more."]
CHECK = ["Bounced Before and After (.mp3 or .wav), each cut to the same section",
         "Zipped .logicx project file handed in",
         f"Files named correctly: {FILE_NAME}",
         "Mix log (page @EQ, page @COMP and page @SPACE) filled in",
         "Rubric self-score done (page @RUBRIC)",
         "I can say what I changed on each track and why"]
RUBRIC_NOTE = "Each category is scored 1–5. Score yourself first; the final grade is the average of your score and your teacher’s."
LEVELS = [1, 2, 3, 4, 5]
RUBRIC = [
    ("Balance & Pan", ["No balancing done", "Some faders moved, but some tracks are buried or too loud", "Every track can be heard; at least two tracks panned away from the center",
                       "Clear balance with a reason for each fader and pan position", "A balanced, spacious picture, explained track by track and checked on a second playback system"]),
    ("Channel EQ", ["No EQ used", "Channel EQ on one track, with no reason given", "Channel EQ on two tracks with a written reason for each change",
                    "EQ moves that make room between tracks, checked with the plug-in switched off", "Small moves that solve a named problem, explained with the frequency map"]),
    ("Compressor", ["No compressor used", "A compressor inserted but the gain reduction meter never moves", "Compressor on one track with the meter moving on the loud notes",
                    "Threshold, ratio and gain chosen by ear; the output level matched when comparing", "Settings explained with the numbers and checked against the meter"]),
    ("Space & Level", ["No reverb and no level check", "Reverb added but drowning the mix, or peaks over 0 dBFS", "ChromaVerb on a send with the amount set by ear; peaks below 0 dBFS",
                       "Reverb that fits the song, with headroom left on the output", "Space and level planned together and explained"]),
    ("Listening & Reflection", ["Checklists or reflection missing", "Thin checklists; little said about the choices", "Before and After checklists complete; reflection complete",
                                "Checklists name specific differences; thoughtful reflection", "Insightful reflection; a change made from a classmate’s feedback"]),
]
RUBRIC_TOTAL = 25
RUBRIC_SHORT = ["A balanced, spacious picture, explained",
                "Small EQ moves that solve a named problem",
                "Compression explained with the numbers",
                "Space and level planned together",
                "Insightful listening and reflection"]
RUBRIC_SLIDE_LINE = "Scored 1–5 · final grade = average of your score and mine, out of 25"
RUBRIC_ROW_PITCH = 0.86
RUBRIC_LINE_Y = 6.3

# ================================================================ teacher notes
TN_REINFORCES = ("Teaches the basic tools of a mix on a song the student made. Students balance and pan, shape tone with Channel EQ using a frequency map, control level with Compressor and work out its numbers, "
                 "add space with ChromaVerb on an aux channel strip, leave headroom, and judge their work by comparing a Before bounce with an After bounce. The listening checklists and the reflection connect each choice to what a listener hears.")
STRUGGLES = ["Everything sounds louder but not better: compare the two bounces at the same loudness, and turn the Before up or the After down until they match (page @EXPORT).",
             "The tracks fight each other: mute all but two, find the pair that crowds, and give one of them a cut in the range the other needs (pages @EQ and @FIX).",
             "The EQ makes it worse: switch the plug-in off and on while the section plays; if the off sound is better, undo the move and try a smaller cut instead of a boost (page @EQ).",
             "The compressor does nothing, or squashes everything: check that the gain reduction meter moves on the loud notes; raise the threshold or lower the ratio if it never lets go (page @COMP).",
             "The reverb washes out the track: lower the send knob, shorten the decay and listen with the send switched off (page @SPACE)."]
VAR_EASY = ("Mix only four tracks, use ChromaVerb with a preset and leave Channel EQ on one track and Compressor on one track, write the mix log for those only, and compare the Before and After in pairs "
            "(page " + str(pg("export")) + ").")
VAR_HARD = ("Draw volume automation for the chorus on page " + str(pg("export")) + ", set the left and right of two tracks differently, build a second reverb send with a short decay for drums, "
            "or mix the same section for two kinds of speakers and write how the choices differ.")
RESOURCES = [("Listen and balance pages (pages @LISTEN and @BALANCE)",
              "A Before listening checklist, a mix plan, a drawn channel strip, a stereo-picture diagram and a balance log."),
             ("EQ and compressor pages (pages @EQ and @COMP)",
              "A frequency map from 20 Hz to 20 kHz with about 10 octaves marked, Channel EQ steps, a compression curve and two tables that work out output level and gain reduction."),
             ("Fix-it and space pages (pages @FIX and @SPACE)",
              "A table from what the student hears to what to try, a signal-path diagram, and the steps for a send, an aux channel strip and ChromaVerb."),
             ("Export page (page @EXPORT)",
              "The output level check, the Before and After bounce steps, and the self and peer listening checklists."),
             ("Worked example and Logic quick reference (pages @EXAMPLE and @LOGICREF)",
              "An invented mix log with timings and numbers, and where to find each tool, hedged where versions differ.")]
TN_NOTE = ("A good listening day: play each pair of bounces, Before and After, twice and ask the class two questions. Which change came first to your ear, the balance, the tone or the space? Which change would you keep if you could only keep one? "
           "If a student is lost, solo one track at a time and rebuild the mix from the drums and the bass. This kit includes no recordings and reproduces no existing music.")
GRADING = ["The rubric: five categories, each scored 1–5, /25 (page @RUBRIC). Students score themselves first; the final grade is the "
           "average of their score and yours.",
           "Balance & Pan (rubric row 1): play the After and ask the student to point to each track in the stereo picture (page @BALANCE).",
           "Channel EQ (rubric row 2): read the mix log and switch the plug-in off and on while the section plays (page @EQ).",
           "Compressor (rubric row 3): check that the gain reduction meter moves and that the student can explain the numbers (page @COMP).",
           "Space & Level (rubric row 4): listen with the send off and on, and check the output peaks against 0 dBFS (pages @SPACE and @EXPORT).",
           "Listening & Reflection (rubric row 5): the Before and After checklists, the peer checklist and the Reflection page are the evidence (pages @EXPORT and @REFLECT)."]

SONG_NOTE = ("No audio, recordings, lyrics, notation, presets or Logic project files are included, and no existing music is reproduced. Students mix a song they made themselves, so every sound is theirs. "
             "The tables, diagrams, checklists and the worked example are original to this kit.")
VOICE_NOTE = ("Students mix their own work, made with Logic’s own sounds, loops and instruments. They do not mix a recording they do not own. If a student has no song, a short section built from "
              "Logic’s own Apple Loops with four tracks is enough for this project. No artist, band, song or brand is named anywhere in the kit.")
CREDITS = ["The listening, balance, EQ, compressor, fix-it, space and export pages, the tables, the checklists and the worked example: original work, Hudson Beat. "
           "The numbers are computed in code and checked. No recording, notation of an existing piece, preset or published patch is included.",
           "The cover illustration is a pre-made drawing of a four-fader mixer section; the other drawings are made in code (the channel strip, the stereo picture, the frequency map, the compression curve and the signal path). "
           "No audio, video, screenshots, presets or templates from other sources are included. No student work is included. The Logic Pro features named in this kit are described in Apple’s Logic Pro User Guide (support.apple.com/guide/logicpro)."]
LOGIC_INTRO = ("Where to find the tools Mixing Basics is likely to use. Demonstrate what your class needs on Classes 1 to 3 and then "
               "let students work. Names are from current Logic Pro versions; labels move between versions, so check yours.")
LOGIC_REF = [("Open the Mixer", "Show the Mixer to see every channel strip side by side (the Mixer button in the toolbar, or key command X if your version has it). The Inspector also shows the strip of the selected track."),
             ("Volume and Pan", "Drag a strip’s fader to set its volume; the field above it shows the level in dB. On a mono track the Pan knob sets the left–right position; on a stereo track the knob is a Balance control. Option-click the knob to return it to the center."),
             ("Mute and Solo", "The M button mutes a track and the S button solos it. Solo one track to hear its job; mute it to hear what is missing."),
             ("Level meters", "Every strip has a level meter. Watch the output channel strip (Stereo Out) while the loudest part plays. A Level Meter plug-in (Metering group) can show peaks, and a Loudness Meter shows loudness in LUFS; both are optional."),
             ("Channel EQ", "Click the EQ display area at the top of a channel strip to insert Channel EQ. Drag a band’s handle to change its frequency and gain. The low end has a high-pass filter, and an Analyzer button, if your version has it, shows the spectrum of the sound."),
             ("Compressor", "Click an Audio FX slot and choose Compressor from the Dynamics group. Its main controls are Threshold, Ratio, Attack and Release, plus a gain reduction meter and an output gain control. Some versions offer several circuit types: choose by ear."),
             ("Sends and aux", "Click a Send slot on a channel strip and choose a Bus. The aux channel strip that receives it appears in the Mixer (add one if yours does not). Turn the Send knob to set how much of the track goes to the bus."),
             ("ChromaVerb", "On the aux, click an Audio FX slot and choose ChromaVerb from the Reverb group. Pick a preset in the library at the top of the plug-in, then adjust the controls in its Main view, such as Attack, Size, Density, Distance and Decay."),
             ("Bounce and compare", "With Cycle on, choose File › Bounce › Project or Section (Command-B), MP3 or WAV; the bounce range follows the cycle area. Name one file Before and one After. Switch a plug-in’s power button off and on to hear what it does."),
             ("Automation (optional)", "Press A to show automation, choose Volume and draw a change, for example to bring a track up in the chorus.")]
PRESENT_CHECK = [f"Files named {FILE_NAME}; the Before and After files and the zipped .logicx handed in",
                 "Reflection page done (page @REFLECT)", "Three questions for classmates written",
                 "Rubric self-score done (page @RUBRIC)"]
VOCAB_PROMPT = "Where it shows up in my mix:"
TN1_EXTRA = (
    '<div class="box acc-b" style="margin-top:4pt"><span class="k">Where this kit helps with each struggle</span><ul style="margin:0">'
    '<li style="font-size:10.4pt;margin-bottom:2pt">Louder, not better: the export page (page @EXPORT) has the matched-loudness steps.</li>'
    '<li style="font-size:10.4pt;margin-bottom:2pt">Tracks that fight: the EQ and fix-it pages (pages @EQ and @FIX) map the frequency ranges and the symptoms.</li>'
    '<li style="font-size:10.4pt;margin-bottom:2pt">EQ that hurts: the EQ page (page @EQ) tells students to compare with the plug-in switched off.</li>'
    '<li style="font-size:10.4pt;margin-bottom:2pt">A compressor that does nothing: the compressor page (page @COMP) works out output level and gain reduction.</li>'
    '<li style="font-size:10.4pt;margin-bottom:0">A reverb that washes out: the space page (page @SPACE) sets the send low first.</li></ul></div>')
TN1_SIZE = 10.4
PROJ_SIZE = 10.9
VOCAB_GAP = 5
LOGIC_SIZE = 9.2
PROJ1_EXTRA = ""
RUBRIC_EXTRA = ""

# ================================================================ the worked example: an invented mix log
EX_WEAK = "I will make my song sound better. I will turn everything up and put a lot of reverb on it so it sounds like a real record."
EX_STRONG = ("My section is 8 bars of my song with four tracks: drums, bass, keys and a lead. In the Before the lead was buried and the keys and the bass both felt muddy. I balanced the drums and the bass first, then the keys, then the lead, "
             "and panned the keys a little left. On the keys I used Channel EQ to take out a little at the low-mids and a high-pass filter below the lowest note. On the bass I used Compressor: the threshold was −20 dB, the ratio 4:1, "
             "and a peak of −8 dB came out at −17 dB, so the gain reduction was 9 dB, and the meter moved on the loud notes only. I sent the lead to ChromaVerb with a short decay and a low send. The output peaks stay below 0 dBFS. "
             "When I compared the Before and the After at the same loudness, the lead was clear and the low end was tighter.")
EX_ROWS = [("Drums", "centered", "none", "none", "none"), ("Bass", "centered", "none", "Compressor, 4:1", "none"), ("Keys", "a little left", "high-pass, low-mid cut", "none", "none"),
           ("Lead", "centered", "none", "none", "ChromaVerb, short decay, low send")]
EX_QUESTIONS = ["Could you hear the lead clearly in the After?",
                "Did the low end sound tighter or just quieter?",
                "Did the reverb fit the song, or was it too much?"]
EX_NOTE = ("the Before is described first, each change has a reason, the compressor’s numbers are worked out and the two bounces are compared at the same loudness")

# ================================================================ drawings (all in code except the hero, labels logged for the fit check)
def strip_body(name="strip", W=1500):
    """One channel strip as the Mixer shows it, top to bottom: EQ display, Audio FX slots, a Send, the Pan knob, M and S, the fader beside the level meter, the name. Seven callouts on the right."""
    out = []
    out.append(f'<rect x="40" y="0" width="300" height="640" rx="22" fill="#fff" stroke="#000" stroke-width="5"/>')
    out.append(f'<rect x="60" y="20" width="260" height="80" rx="8" fill="{ACC_LIGHT}" stroke="#000" stroke-width="3"/>')
    out.append(f'<path d="M 72 78 C 110 78 120 36 160 36 C 200 36 210 78 240 62 C 262 50 280 66 308 62" fill="none" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round"/>')
    out.append(f'<rect class="fxslot" x="60" y="118" width="260" height="34" rx="6" fill="#fff" stroke="#000" stroke-width="3"/>')
    out.append(D.t_(190, 143, "Compressor", 22, 700))
    D.lab(name + " strip", "Compressor", 22, 240)
    out.append(f'<rect class="fxslot" x="60" y="158" width="260" height="34" rx="6" fill="#EDEDED" stroke="#000" stroke-width="3"/>')
    out.append(f'<rect x="60" y="206" width="260" height="34" rx="6" fill="#fff" stroke="#000" stroke-width="3"/>')
    out.append(D.t_(76, 231, "Bus 1", 22, 700, anchor="start"))
    out.append(f'<circle cx="290" cy="223" r="12" fill="#fff" stroke="#000" stroke-width="3"/><line x1="290" y1="223" x2="290" y2="214" stroke="#000" stroke-width="3" stroke-linecap="round"/>')
    out.append(f'<circle cx="190" cy="300" r="30" fill="#fff" stroke="#000" stroke-width="4"/><line x1="190" y1="300" x2="180" y2="276" stroke="#000" stroke-width="5" stroke-linecap="round"/>')
    for x, ch in ((118, "M"), (178, "S")):
        out.append(f'<rect x="{x}" y="350" width="44" height="34" rx="6" fill="#fff" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x + 22, 376, ch, 24, 700))
    out.append(f'<rect x="108" y="405" width="18" height="170" rx="9" fill="#EDEDED" stroke="#000" stroke-width="3"/>')
    out.append(f'<rect x="90" y="446" width="54" height="28" rx="10" fill="{ACCENT}" stroke="#000" stroke-width="3.5"/>')
    for x in (228, 252):
        out.append(f'<rect x="{x}" y="405" width="16" height="170" rx="4" fill="#fff" stroke="#000" stroke-width="3"/>')
        out.append(f'<rect x="{x + 2}" y="{505 if x == 228 else 490}" width="12" height="{68 if x == 228 else 83}" rx="2" fill="{ACCENT}"/>')
    out.append(f'<rect x="60" y="592" width="260" height="38" rx="8" fill="#000"/>')
    out.append(D.t_(190, 620, "Bass", 26, 700, fill_="#fff"))
    calls = [(60, "EQ display: click it to add Channel EQ", 322), (135, "Audio FX slots hold plug-ins such as Compressor", 322), (223, "Send: a copy of the sound goes to a bus", 306),
             (300, "Pan: where the track sits, left to right", 226), (367, "M mutes the track, S solos it", 224), (490, "Volume fader and level meter", 272), (610, "Channel name", 322)]
    for y, txt, x0 in calls:
        out.append(f'<line class="callout" x1="{x0}" y1="{y}" x2="418" y2="{y}" stroke="#000" stroke-width="3"/><circle cx="{x0}" cy="{y}" r="6" fill="#000"/>')
        out.append(D.t_(432, y + 10, txt, 30, 600, "Source Sans 3", anchor="start"))
        lab_ss(name + " callouts", txt, 30, W - 432 - 40)
    return padded("".join(out), W, 640, 16)


def strip_deck_body(name="strip deck", W=1480):
    """The channel strip for the projected slide: the same strip and seven callouts, drawn compact so every label is 40 units (18 pt or more on the slide)."""
    out = []
    F = 42
    out.append(f'<rect x="20" y="0" width="340" height="640" rx="22" fill="#fff" stroke="#000" stroke-width="5"/>')
    out.append(f'<rect x="40" y="18" width="300" height="70" rx="8" fill="{ACC_LIGHT}" stroke="#000" stroke-width="3"/>')
    out.append(f'<path d="M 52 70 C 100 70 112 30 160 30 C 208 30 222 70 252 56 C 276 46 300 62 328 56" fill="none" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round"/>')
    out.append(f'<rect class="fxslot" x="40" y="102" width="300" height="52" rx="7" fill="#fff" stroke="#000" stroke-width="3"/>')
    out.append(D.t_(190, 102 + 38, "Compressor", F, 700))
    D.lab(name + " strip", "Compressor", F, 280)
    out.append(f'<rect class="fxslot" x="40" y="162" width="300" height="52" rx="7" fill="#EDEDED" stroke="#000" stroke-width="3"/>')
    out.append(f'<rect x="40" y="228" width="300" height="52" rx="7" fill="#fff" stroke="#000" stroke-width="3"/>')
    out.append(D.t_(56, 228 + 38, "Bus 1", F, 700, anchor="start"))
    D.lab(name + " strip", "Bus 1", F, 180)
    out.append(f'<circle cx="306" cy="254" r="14" fill="#fff" stroke="#000" stroke-width="3"/><line x1="306" y1="254" x2="306" y2="243" stroke="#000" stroke-width="3" stroke-linecap="round"/>')
    out.append(f'<circle cx="190" cy="338" r="34" fill="#fff" stroke="#000" stroke-width="4"/><line x1="190" y1="338" x2="179" y2="311" stroke="#000" stroke-width="5" stroke-linecap="round"/>')
    for x, ch in ((104, "M"), (196, "S")):
        out.append(f'<rect x="{x}" y="386" width="60" height="52" rx="7" fill="#fff" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x + 30, 386 + 38, ch, F, 700))
    out.append(f'<rect x="96" y="456" width="20" height="108" rx="10" fill="#EDEDED" stroke="#000" stroke-width="3"/>')
    out.append(f'<rect x="76" y="490" width="60" height="30" rx="10" fill="{ACCENT}" stroke="#000" stroke-width="3.5"/>')
    for x in (236, 266):
        out.append(f'<rect x="{x}" y="456" width="18" height="108" rx="4" fill="#fff" stroke="#000" stroke-width="3"/>')
        out.append(f'<rect x="{x + 2}" y="{520 if x == 236 else 506}" width="14" height="{42 if x == 236 else 56}" rx="2" fill="{ACCENT}"/>')
    out.append(f'<rect x="40" y="578" width="300" height="50" rx="8" fill="#000"/>')
    out.append(D.t_(190, 578 + 38, "Bass", F, 700, fill_="#fff"))
    x1 = 430
    calls = [(53, "EQ display: click it to add Channel EQ", 340), (128, "Audio FX slots hold plug-ins such as Compressor", 340), (254, "Send: a copy of the sound goes to a bus", 340),
             (338, "Pan: where the track sits, left to right", 226), (412, "M mutes the track, S solos it", 262), (510, "Volume fader and level meter", 290), (603, "Channel name", 340)]
    for y, txt, x0 in calls:
        out.append(f'<line class="callout" x1="{x0}" y1="{y}" x2="{x1 - 14}" y2="{y}" stroke="#000" stroke-width="3"/><circle cx="{x0}" cy="{y}" r="6" fill="#000"/>')
        out.append(D.t_(x1, y + 13, txt, F, 600, "Source Sans 3", anchor="start"))
        lab_ss(name + " callouts", txt, F, W - x1 - 20)
    return padded("".join(out), W, 640, 16)


def stereo_body(name="stereo", W=1500, deck=False):
    """The stereo picture: one row for every track of the sample plan, a dot at its pan position, guide lines at the five marks."""
    out = []
    x0, x1 = 120, 1380
    cx, half = (x0 + x1) / 2, (x1 - x0) / 2
    pitch = 62 if deck else 54
    fn_, fm_, fcap = (40, 40, 40) if deck else (26, 24, 28)       # track-name, mark and caption sizes
    rd = 24 if deck else 19
    n = len(STEREO_PLAN)
    top = 16
    ya = top + n * pitch + 16
    for lbl, v in PAN_MARKS:
        x = cx + v * half
        out.append(f'<line x1="{x:.1f}" y1="{top - 8}" x2="{x:.1f}" y2="{ya}" stroke="{"#000" if v == 0 else "#bdbdbd"}" stroke-width="{3 if v == 0 else 2}"/>')
    for i, (nm, v) in enumerate(STEREO_PLAN):
        y = top + i * pitch + pitch / 2
        x = cx + v * half
        out.append(f'<circle class="dot" cx="{x:.1f}" cy="{y:.1f}" r="{rd}" fill="{ACCENT}" stroke="#000" stroke-width="4"/>')
        if v >= 0.99:
            out.append(D.t_(x - (38 if deck else 32), y + (fn_ / 3 if deck else 9), nm, fn_, 700, anchor="end"))
            D.span(name + " names", f"row{i}", nm, fn_, x - (38 if deck else 32), "end", lo=0)
        else:
            out.append(D.t_(x + (38 if deck else 32), y + (fn_ / 3 if deck else 9), nm, fn_, 700, anchor="start"))
            D.span(name + " names", f"row{i}", nm, fn_, x + (38 if deck else 32), "start", hi=W)
    out.append(f'<rect x="{x0}" y="{ya}" width="{x1 - x0}" height="16" rx="8" fill="{ACC_LIGHT}" stroke="#000" stroke-width="3.4"/>')
    for lbl, v in PAN_MARKS:
        x = cx + v * half
        out.append(f'<line x1="{x:.1f}" y1="{ya + 16}" x2="{x:.1f}" y2="{ya + 30}" stroke="#000" stroke-width="3"/>')
        out.append(D.t_(x, ya + (30 + fm_ + 6 if deck else 62), lbl, fm_, 700))
        D.span(name + " marks", "marks", lbl, fm_, x, "middle", lo=0, hi=W)
    cap = "A sample plan: a starting idea, not a rule"
    out.append(D.t_(cx, ya + (30 + fm_ + 6 + 14 + fcap if deck else 112), cap, fcap, 400, "Source Sans 3"))
    lab_ss(name + " cap", cap, fcap, W - 40)
    return padded("".join(out), W, ya + (30 + fm_ + 6 + 14 + fcap + 16 if deck else 124), 16)


def fx(hz, x0=60, x1=1440):
    return x0 + (x1 - x0) * math.log10(hz / F_LO) / LOGSPAN


def freq_body(name="freq", W=1500, deck=False):
    """The frequency map: six bands side by side on a log axis from 20 Hz to 20,000 Hz, octave ticks, and the octave count."""
    out = []
    by, bh = 20, (150 if deck else 100)
    fn_, fr_, fa_, fcap = (32, 32, 32, 36) if deck else (28, 20, 24, 28)       # band name, range, axis and caption sizes
    for i, (nm, lo, hi, _) in enumerate(BANDS):
        xa, xb = fx(lo), fx(hi)
        out.append(f'<rect class="band" x="{xa:.1f}" y="{by}" width="{xb - xa:.1f}" height="{bh}" fill="{ACC_LIGHT if i % 2 == 0 else "#fff"}" stroke="#000" stroke-width="3.4"/>')
        out.append(D.t_((xa + xb) / 2, by + (58 if deck else 46), nm, fn_, 700))
        D.lab(name + " names", nm, fn_, xb - xa - 16)
        t = band_text(lo, hi)
        if deck:
            t = t[:-3]         # the unit is in the axis and the caption; the digits alone fit the narrow bands
        out.append(D.t_((xa + xb) / 2, by + (112 if deck else 82), t, fr_, 500, fill_="#333"))
        D.lab(name + " ranges", t, fr_, xb - xa - 14)
    ay = by + bh + 24
    out.append(f'<line x1="{fx(F_LO):.1f}" y1="{ay}" x2="{fx(F_HI):.1f}" y2="{ay}" stroke="#000" stroke-width="4"/>')
    for k in range(10):
        x = fx(F_LO * 2 ** k)
        out.append(f'<line class="oct" x1="{x:.1f}" y1="{ay}" x2="{x:.1f}" y2="{ay + 16}" stroke="#555" stroke-width="3"/>')
    for hz, lbl, anc in ((F_LO, "20 Hz", "start"), (100, "100", "middle"), (1000, "1,000", "middle"), (10000, "10,000", "middle"), (F_HI, "20k" if deck else "20 kHz", "end")):
        x = fx(hz)
        out.append(f'<line x1="{x:.1f}" y1="{ay}" x2="{x:.1f}" y2="{ay + 28}" stroke="#000" stroke-width="4"/>')
        out.append(D.t_(x, ay + (28 + fa_ + 6 if deck else 60), lbl, fa_, 700, anchor=anc))
        D.span(name + " axis", "axis", lbl, fa_, x, anc, lo=0, hi=W)
    cap = "20 Hz to 20,000 Hz is about 10 octaves; each small tick doubles the frequency"
    out.append(D.t_(fx(F_LO) + 690, ay + (28 + fa_ + 6 + 18 + fcap if deck else 118), cap, fcap, 400, "Source Sans 3"))
    lab_ss(name + " cap", cap, fcap, 1380)
    return padded("".join(out), W, ay + (28 + fa_ + 6 + 18 + fcap + 16 if deck else 134), 16)


COMP_PX = 14        # plot units per dB
COMP_GEOM = {}      # per drawing name: the plot rectangle and the RATIO panel's left edge and width, for the --check clearance test


def comp_body(name="comp", W=960, deck=False):
    """Output level against input level for the model compressor (threshold -20 dB, ratio 4:1), the 1:1 line, and the example peak at -8 dB with its gain reduction.
    The RATIO label sits in a panel to the right of the plot, clear of the axis and every gridline. deck=True: the same drawing with bigger labels for the projected slide."""
    out = []
    ppd = 11 if deck else COMP_PX
    px0, py0, S = (170 if deck else 110), 30, 40 * ppd
    f_tick, f_ax, f_thr, f_gr, f_rat, f_sub = (42, 44, 40, 42, 52, 40) if deck else (22, 24, 22, 26, 44, 24)
    if deck:
        W = 1020

    def X(v):
        return px0 + (v + 40) * ppd

    def Y(v):
        return py0 + (0 - v) * ppd
    for v in range(-40, 1, 10):
        out.append(f'<line x1="{X(v):.1f}" y1="{py0}" x2="{X(v):.1f}" y2="{py0 + S}" stroke="#d6d6d6" stroke-width="2"/>')
        out.append(f'<line x1="{px0}" y1="{Y(v):.1f}" x2="{px0 + S}" y2="{Y(v):.1f}" stroke="#d6d6d6" stroke-width="2"/>')
        out.append(D.t_(X(v), py0 + S + (f_tick + 14 if deck else 32), db(v), f_tick, 500, fill_="#333"))
        out.append(D.t_(px0 - 14, Y(v) + f_tick / 3, db(v), f_tick, 500, anchor="end", fill_="#333"))
    out.append(f'<rect x="{px0}" y="{py0}" width="{S}" height="{S}" fill="none" stroke="#000" stroke-width="4"/>')
    out.append(f'<line x1="{X(-40):.1f}" y1="{Y(-40):.1f}" x2="{X(0):.1f}" y2="{Y(0):.1f}" stroke="#777" stroke-width="3.4" stroke-dasharray="10 8"/>')
    t = COMP_T
    out.append(f'<line x1="{X(t):.1f}" y1="{py0}" x2="{X(t):.1f}" y2="{py0 + S}" stroke="#000" stroke-width="3" stroke-dasharray="3 7"/>')
    pts = [(-40, comp_out(-40)), (t, comp_out(t)), (0, comp_out(0))]
    out.append(f'<polyline class="ccurve" points="{" ".join(f"{X(a):.1f},{Y(float(b)):.1f}" for a, b in pts)}" fill="none" stroke="{ACCENT}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>')
    out.append(D.t_(X(t) - 12, py0 + f_thr + 14, "THRESHOLD", f_thr, 700, anchor="end"))
    out.append(D.t_(X(t) - 12, py0 + 2 * f_thr + 18, f"{db(t)} dB", f_thr, 500, anchor="end"))
    D.lab(name + " thr", "THRESHOLD", f_thr, X(t) - 12 - px0 - 6)
    yi, yo = Y(COMP_IN), Y(float(comp_out(COMP_IN)))
    out.append(f'<line x1="{X(COMP_IN):.1f}" y1="{py0 + S}" x2="{X(COMP_IN):.1f}" y2="{yo:.1f}" stroke="#000" stroke-width="2.4" stroke-dasharray="6 6"/>')
    out.append(f'<circle class="cpt" cx="{X(COMP_IN):.1f}" cy="{yi:.1f}" r="9" fill="#fff" stroke="#000" stroke-width="4"/>')
    out.append(f'<circle class="cpt" cx="{X(COMP_IN):.1f}" cy="{yo:.1f}" r="9" fill="{ACCENT}" stroke="#000" stroke-width="4"/>')
    bx = X(COMP_IN) + 28
    out.append(f'<path d="M {bx - 8:.1f} {yi:.1f} L {bx:.1f} {yi:.1f} L {bx:.1f} {yo:.1f} L {bx - 8:.1f} {yo:.1f}" fill="none" stroke="#000" stroke-width="4"/>')
    ym = (yi + yo) / 2
    gr = comp_gr(COMP_IN)
    out.append(f'<line x1="{bx:.1f}" y1="{ym:.1f}" x2="{px0 + S + 28}" y2="{ym:.1f}" stroke="#000" stroke-width="3"/>')
    t1 = f"{db(gr)} dB gain reduction"
    out.append(D.t_(px0 + S + 40, ym + f_gr / 3, t1, f_gr, 700, anchor="start", fill_=ACCENT))
    D.lab(name + " gr", t1, f_gr, W - (px0 + S + 40) - 24)
    out.append(D.t_(px0 + S / 2, py0 + S + (f_tick + f_ax + 30 if deck else 76), "INPUT LEVEL (dB)", f_ax, 700))
    out.append(D.t_(f_ax * 0.75, py0 + S / 2, "OUTPUT LEVEL (dB)", f_ax, 700, extra=f'transform="rotate(-90 {f_ax * 0.75:.0f} {py0 + S / 2})"'))
    # the RATIO panel: right of the plot border (px0 + S), below the gain-reduction label, so no axis or gridline can cross it
    rx, ry = px0 + S + 40, Y(-27)
    out.append(D.t_(rx, ry, f"RATIO {COMP_R}:1", f_rat, 700, anchor="start", fill_=ACCENT))
    D.lab(name + " ratio", f"RATIO {COMP_R}:1", f_rat, W - rx - 16)
    COMP_GEOM[name] = {"plot": (px0, py0, px0 + S, py0 + S), "W": W, "ratio_x": rx, "ratio_w": max(D.text_w(f"RATIO {COMP_R}:1", f_rat), *(D.text_w(x_, f_sub, "ss") for x_ in (f"{COMP_R} dB in gives", "1 dB out")))}
    for i, sx in enumerate((f"{COMP_R} dB in gives", "1 dB out")):
        out.append(D.t_(rx, ry + f_sub * 1.25 + i * f_sub * 1.2, sx, f_sub, 400, "Source Sans 3", anchor="start"))
        lab_ss(name + " panel", sx, f_sub, W - rx - 16)
    return padded("".join(out), W, py0 + S + (f_tick + f_ax + 52 if deck else 90), 16)


def chain_body(name="chain", W=1500, deck=False):
    """The signal path: inserts on the track (Channel EQ, Compressor), then volume and pan to the output; a send takes some of the track to a bus and an aux with ChromaVerb, which also goes to the output.
    deck=True: the same drawing with bigger labels (34 units) for the projected slide."""
    out = []
    bw, bh, gap, x0 = (252, 112, 56, 20) if deck else (230, 90, 62, 20)
    fb, fi, fc = (34, 34, 34) if deck else (28, 24, 28)        # box, inserts and caption label sizes
    if deck:
        W = 1540
    row1 = ["TRACK", "CHANNEL EQ", "COMPRESSOR", "VOLUME + PAN", "OUTPUT"]
    y1 = 80 if deck else 60

    def bx(i):
        return x0 + i * (bw + gap)

    def arrow(xa, ya, xb, yb):
        return (f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="#000" stroke-width="5"/>')

    def head(x, y, d):
        if d == "r":
            return f'<path d="M {x - 16:.1f} {y - 12:.1f} L {x:.1f} {y:.1f} L {x - 16:.1f} {y + 12:.1f} Z" fill="#000"/>'
        if d == "d":
            return f'<path d="M {x - 12:.1f} {y - 16:.1f} L {x:.1f} {y:.1f} L {x + 12:.1f} {y - 16:.1f} Z" fill="#000"/>'
        return f'<path d="M {x - 12:.1f} {y + 16:.1f} L {x:.1f} {y:.1f} L {x + 12:.1f} {y + 16:.1f} Z" fill="#000"/>'
    ty = bh / 2 + fb * 0.35          # baseline of a one-line box label
    for i, t in enumerate(row1):
        hot = i in (1, 2)
        out.append(f'<rect class="box" x="{bx(i)}" y="{y1}" width="{bw}" height="{bh}" rx="14" fill="{ACC_LIGHT if hot else "#fff"}" stroke="#000" stroke-width="5"/>')
        out.append(D.t_(bx(i) + bw / 2, y1 + (ty if deck else 56), t, fb, 700))
        D.lab(name + " boxes", t, fb, bw - 24)
        if i:
            out.append(arrow(bx(i - 1) + bw, y1 + bh / 2, bx(i) - 18, y1 + bh / 2) + head(bx(i) - 2, y1 + bh / 2, "r"))
    out.append(f'<path d="M {bx(1)} {y1 - 18} L {bx(1)} {y1 - 30} L {bx(2) + bw} {y1 - 30} L {bx(2) + bw} {y1 - 18}" fill="none" stroke="{ACCENT}" stroke-width="5"/>')
    out.append(D.t_((bx(1) + bx(2) + bw) / 2, y1 - 40, "INSERTS: they shape this one track", fi, 700, fill_=ACCENT))
    D.lab(name + " inserts", "INSERTS: they shape this one track", fi, 2 * bw + gap)
    y2 = y1 + bh + (110 if deck else 100)
    out.append(f'<rect class="box" x="{bx(3)}" y="{y2}" width="{bw}" height="{bh}" rx="14" fill="#fff" stroke="#000" stroke-width="5"/>')
    out.append(D.t_(bx(3) + bw / 2, y2 + (ty if deck else 56), "SEND TO BUS", fb, 700))
    D.lab(name + " boxes", "SEND TO BUS", fb, bw - 24)
    out.append(f'<rect class="box" x="{bx(4)}" y="{y2}" width="{bw}" height="{bh}" rx="14" fill="{ACC_LIGHT}" stroke="#000" stroke-width="5"/>')
    out.append(D.t_(bx(4) + bw / 2, y2 + (bh / 2 - 6 if deck else 40), "AUX CHANNEL", fb if deck else 26, 700))
    out.append(D.t_(bx(4) + bw / 2, y2 + (bh / 2 + 6 + fb * 0.8 if deck else 72), "ChromaVerb", fb if deck else 26, 500))
    D.lab(name + " boxes", "AUX CHANNEL", fb if deck else 26, bw - 24)
    D.lab(name + " boxes", "ChromaVerb", fb if deck else 26, bw - 24)
    out.append(arrow(bx(3) + bw / 2, y1 + bh, bx(3) + bw / 2, y2 - 20) + head(bx(3) + bw / 2, y2 - 2, "d"))
    out.append(arrow(bx(3) + bw, y2 + bh / 2, bx(4) - 18, y2 + bh / 2) + head(bx(4) - 2, y2 + bh / 2, "r"))
    out.append(arrow(bx(4) + bw / 2, y2, bx(4) + bw / 2, y1 + bh + 20) + head(bx(4) + bw / 2, y1 + bh + 2, "u"))
    cap = "Inserts shape one track. A send lets many tracks share one reverb."
    if deck:
        out.append(D.t_(x0 + 4, y2 + bh / 2 + fc * 0.35 - 30, "Inserts shape one track.", fc, 400, "Source Sans 3", anchor="start"))
        out.append(D.t_(x0 + 4, y2 + bh / 2 + fc * 0.35 + 14, "A send lets many tracks", fc, 400, "Source Sans 3", anchor="start"))
        out.append(D.t_(x0 + 4, y2 + bh / 2 + fc * 0.35 + 58, "share one reverb.", fc, 400, "Source Sans 3", anchor="start"))
        for part in ("Inserts shape one track.", "A send lets many tracks", "share one reverb."):
            lab_ss(name + " cap", part, fc, bx(3) - 40 - x0)
        return padded("".join(out), W, y2 + bh + 30, 16)
    out.append(D.t_(x0 + 3 * (bw + gap) / 2 - 20, y2 + bh + 60, cap, fc, 400, "Source Sans 3"))
    lab_ss(name + " cap", cap, fc, 1000)
    return padded("".join(out), W, y2 + bh + 80, 16)


HX, HY, HW, HH = 383, 372, 641, 653          # the hero art's drawn area (its bounding box 423..984 x 412..985 plus 40 clear on every side)


def hero_body():
    """The pre-made art (art/hero.png, unchanged). The viewBox is the drawn area of the 1400 x 1400 file plus 40 units of clear padding on every side, which --check proves from the file."""
    return (f'<image href="../art/hero.png" x="{-HX}" y="{-HY}" width="1400" height="1400"/>', HW, HH)


DRAWINGS = {"hero": hero_body, "strip": lambda: strip_deck_body("strip deck"), "stereo": lambda: stereo_body("stereo deck", deck=True), "freq": lambda: freq_body("freq deck", deck=True),
            "comp": lambda: comp_body("comp deck", deck=True), "chain": lambda: chain_body("chain deck", deck=True)}
DRAWING_PX = {"hero": 1000, "strip": 2000, "stereo": 2000, "freq": 2000, "comp": 2000, "chain": 2000}
SIDE = {"strip": ["Every strip has pan, fader and meter", "The Mixer shows every strip at once"],
        "stereo": ["A sample plan: a starting idea only", "Keep bass and lead near the center"],
        "freq": ["20 Hz to 20,000 Hz is about 10 octaves", "A rough guide: sources differ a little"],
        "comp": ["At 4:1, 12 dB over becomes 3 dB over", "A peak of −8 dB comes out at −17 dB"],
        "chain": ["Inserts shape one track", "A send shares one reverb"]}
# extra drawings used on pages only, rendered alone on a transparent ground by --check as well
PAGE_DRAWINGS = {"strip-page": lambda: strip_body("strip page"), "stereo-page": lambda: stereo_body("stereo page"), "freq-page": lambda: freq_body("freq page"),
                 "comp-page": lambda: comp_body("comp page"), "chain-page": lambda: chain_body("chain page")}


def label_extras():
    for k, fn in PAGE_DRAWINGS.items():
        fn()


def fig(drawing, pct=100, mb=3):
    """A drawing at pct percent of the page width, centred."""
    return f'<div style="width:{pct}%;margin:0 auto {mb}pt">{D.body_svg(drawing)}</div>'


# ================================================================ intro deck: (class, kind, title, body, speaker notes)
SLIDES = [
    (1, "title", "Mixing Basics", "A mixing project in Logic Pro",
     "Class 1, the first minute. No audio is included in this deck. Open with the idea: you will take a song you made earlier, bounce it as it is, then balance, pan, shape and add space to it in Logic Pro, bounce it again and compare. "
     "Nobody needs to read music. Everything in the deck is a starting idea, not a rule, and no existing music, artist or brand is used."),
    (1, "listen", "Listen like a mixer", "Think, then share|Teacher: ask the class to think of any song they like, no names needed.|"
     "Which sound did you notice first, and why?|Could you hear every instrument?|What would you turn down, or move to one side?",
     "Ask the three questions as the slide says. Nothing is played from a speaker. Students will say they noticed the voice or the drums first, that some parts were hard to hear, and that a part felt too loud or too close. "
     "Write their words on the board. The project gives names and tools to each: balance, pan, tone, level and space."),
    (1, "bullets", "What is the mixing project?", "Start from a song you made earlier|Balance and pan the tracks|Shape them with Channel EQ and Compressor|Add ChromaVerb, then bounce a Before and an After",
     "The project in four lines. Every student opens a song of their own with four or more tracks and picks a section of at least 8 bars. They bounce it as it is, balance and pan the tracks, use Channel EQ and Compressor, send tracks to ChromaVerb, "
     "keep the output below 0 dBFS and bounce the After. They compare the two with a listening checklist. No audio ships with this kit: students use their own work. A student with no song can build a short section from Logic’s own loops."),
    (1, "days", "Three classes", "",
     "The shape of the project, for 50-minute class periods. Class 1: listen, bounce the Before, balance and pan. Class 2: Channel EQ, Compressor and the fix-it table. Class 3: ChromaVerb, the output level, the After, comparing and reflection. "
     "The badge on this slide reads Classes 1 to 3 because it covers all three. With two periods, do Classes 1 and 2 together; with four, add a day for a second pass at the mix. The pacing page has the minutes."),
    (1, "bullets", "What is a mix?", "Balance: the loudness of each track|Pan: the left-to-right place of each track|Tone: Channel EQ shapes the frequencies|Control: Compressor evens out the level|Space: ChromaVerb adds a room",
     "Class 1. Five ideas, one for each tool. Balance is the faders and it matters most: a mix with a good balance and no effects often sounds better than the reverse. Pan places tracks across the stereo picture. "
     "Channel EQ turns parts of the frequency range up or down. Compressor narrows the gap between loud and quiet. A reverb such as ChromaVerb gives the sound a space. Each has a page in the student pages, starting on page " + str(pg("listen")) + "."),
    (1, "steps", "Bounce the Before first", "Open your song and pick a section of at least 8 bars|Turn on Cycle and set the cycle area over the section|Bounce the section and name it Before|Fill in the Before listening checklist|Save a copy of the project before you change it",
     f"Class 1. Demonstrate on the projector. Pick a section with four or more tracks, turn on Cycle (press C) and drag in the upper part of the bar ruler. Choose File, Bounce, Project or Section and name the file Before. "
     f"Save a copy of the project too, so a student can go back. The listening checklist and the mix plan are on page {pg('listen')}. The quick reference is page {pg('logicref')}."),
    (1, "pic", "A channel strip", "strip",
     f"Class 1. One channel strip, top to bottom: the EQ display, the Audio FX slots, a Send, the Pan knob, the M and S buttons, the volume fader beside the level meter, and the name. Open the Mixer to see all the strips at once; "
     f"the Inspector shows the strip of the selected track. Layouts differ a little between versions. The drawing is on page {pg('balance')}."),
    (1, "steps", "Balance the faders", "Pull every fader down|Bring up the drums and the bass first|Add the track that carries the tune|Add the other tracks one at a time|Solo and mute to check, then un-solo",
     f"Class 1. Demonstrate on the projector. Start with the faders low so there is room to add. The drums and the bass set the base; the lead or the voice goes on top. Add each remaining track and listen after each. "
     f"Use solo to hear one track and mute to hear what is missing, and remember to un-solo. The balance log is on page {pg('balance')}."),
    (1, "pic", "Pan: place each track", "stereo",
     f"Class 1. Panning places a track between the left and right speakers. A common starting plan keeps the bass and the lead near the center and moves other tracks to the sides so they do not sit on top of each other; this is a starting idea, not a rule. "
     f"On a mono track the knob pans; on a stereo track it is a balance control. Option-click the knob to return it to the center. The page is page {pg('balance')}."),
    (2, "pic", "The frequency map", "freq",
     f"Class 2. Sound spans about 10 octaves from 20 Hz to 20,000 Hz, and every octave doubles the frequency, so the map is drawn on a log scale. The six bands are a rough guide: books and engineers draw the edges a little differently. "
     f"Low bands carry weight, the low mids can sound muddy, the presence band carries clarity, the air band carries sparkle. The map and the practice questions are on page {pg('eq')}."),
    (2, "steps", "Use Channel EQ", "Click the EQ display of a channel strip to add Channel EQ|Watch the Analyzer, if your version has it|Add a high-pass filter below the lowest note|Make small cuts where tracks crowd each other|Boost gently, then switch the EQ off to compare",
     f"Class 2. Demonstrate on the projector. Click the EQ display area at the top of a strip to insert Channel EQ. Drag a band’s handle to move its frequency and gain. The high-pass filter removes rumble below the lowest note of a part; "
     f"students can find the lowest note in the Piano Roll. After each change, switch the plug-in off and on while the section plays. The Analyzer button, if your version has it, shows the spectrum. The page is page {pg('eq')}."),
    (2, "bullets", "EQ moves to try", "Cut before you boost|Start with small moves, a few dB|Roll off lows a track does not need|Let one track own each crowded range",
     "Class 2. Four habits, all starting ideas. Cutting is often more natural than boosting because it makes room. A few dB is a clear change to the ear, so start small and compare with the EQ off. A high-pass filter on tracks with no deep notes "
     "clears space for the bass and the kick. If two tracks fight in the same range, cut a little from one so the other can be heard."),
    (2, "pic", "What a compressor does", "comp",
     f"Class 2. The curve shows output against input for a model threshold of −20 dB and a ratio of 4:1. Below the threshold nothing changes; above it, every 4 dB of input gives 1 dB of output. A peak at −8 dB is 12 dB over; "
     f"12 ÷ 4 = 3, so it comes out at −20 + 3 = −17 dB, and the gain reduction is 9 dB. These are illustration numbers, not settings to copy. The page, with two tables to work out, is page {pg('comp')}."),
    (2, "steps", "Use Compressor", "Open Compressor in an Audio FX slot|Lower the Threshold until the gain reduction meter moves|Choose a gentle Ratio|Set Attack and Release by ear|Match the output gain, then bypass to compare",
     f"Class 2. Demonstrate on the projector. Insert Compressor on a bass or a vocal. Play the loud part and lower the threshold until the gain reduction meter moves on the loudest notes. A gentle ratio is a good start. A slower attack keeps the start of a note; "
     f"a faster release lets the meter return before the next note. Compression makes the track quieter, so raise the output gain to match before comparing. Settings are starting points; the page is page {pg('comp')}."),
    (2, "bullets", "Hear it, name it, fix it", "Muddy: too much in the low mids, try a small cut there|Harsh: too much in the upper range, try a small cut|Buried: raise the fader or make room with EQ|Spiky: peaks too large, try the Compressor",
     f"Class 2. Four symptoms and an idea for each; the fix-it table on page {pg('fix')} has more. Every row is a hypothesis to test by ear, not a rule: switch the move on and off and ask whether the problem got better. "
     "Students write the symptom they heard in their own mix and what they tried. Walk the room and ask each student to play one before-and-after of a single change."),
    (3, "pic", "The signal path", "chain",
     f"Class 3. Channel EQ and Compressor are inserts: they shape one track. A send takes a copy of the track to a bus, which arrives on an aux channel strip where ChromaVerb sits; the aux goes to the output with everything else. "
     f"The benefit is that many tracks can share one reverb, each with its own send level. The diagram is on page {pg('space')}."),
    (3, "steps", "Add ChromaVerb on a send", "Click a Send slot on a channel strip and choose a Bus|Find the aux channel strip that receives it|Choose ChromaVerb in an Audio FX slot on the aux|Raise the Send knob a little at a time|Adjust Decay and Size, then listen with the send off",
     f"Class 3. Demonstrate on the projector. Choose a bus in a send slot; the aux channel strip that receives it appears in the Mixer. Insert ChromaVerb in an Audio FX slot on the aux and pick a preset from the library. "
     f"Raise the send knob slowly; too much reverb pushes a track back and blurs it. Adjust Decay and Size, and check the reverb plug-in is giving the effect only, since the dry track already reaches the output. Page {pg('space')}."),
    (3, "bullets", "Set the level, then bounce", "Play the loudest part and watch the output meter|Keep the peaks below 0 dBFS|Leave headroom: aim for −6 to −3 dBFS as a start|Bounce with Cycle on and name it After",
     f"Class 3. Play the loudest part of the section with the output channel strip in view. 0 dBFS is the top of the digital scale: above it the sound clips. A starting range for a mix before mastering is peaks between −6 and −3 dBFS, "
     f"but the rule that matters is no clipping and a little headroom. If the output is too hot, lower the faders, not just the output. Bounce with Cycle on. The export page is page {pg('export')}."),
    (3, "check", "What you turn in", "Before and After, bounced|Zipped .logicx project|Named: Your Name – Mix|A completed mix log|Before, After and peer checklists|Reflection page and rubric self-score",
     "Class 3. The submission checklist, shortened to fit the slide. Show where students hand in. The file name is Your Name, then Mix, and each bounce adds Before or After. Check that both bounces cover the same section, "
     "so the comparison is fair, and that the mix log shows at least two EQ changes, one compressor and one send."),
    (3, "rubric", "How it’s scored", "",
     "The rubric: five categories, each scored 1 to 5, for a total out of 25. Students score themselves first; the final grade is the average of their score and yours. "
     "The slide reads the 5 column of each category aloud. Hand out the rubric page so students can self-score before they present."),
    (3, "bullets", "Compare and present", "Play the Before, then the After, at the same loudness|Say what you changed and why|Name one thing you would fix next|Fill in a classmate’s peer checklist",
     "Class 3, comparing. In small groups each student plays the Before and then the After and says what changed first and what they would fix next. Remind them to match the loudness, because a louder version tends to sound better. "
     "Listeners fill in the peer checklist: could you hear every track, did the After sound clearer, did the space fit the song. Then the Reflection page."),
    (3, "closer", "One last thing…", "Listen first.|Change one thing at a time.|Compare at the same loudness.|Trust your ears.",
     "Close with a listening day: play one Before and After pair twice and ask the class which change made the biggest difference and which one they would remove. "
     "Ask a few students what they changed after their classmate’s checklist. No audio is included in this resource; the music is the students’ own."),
]
SL = {}
for _i, _s in enumerate(SLIDES, start=1):
    SL.setdefault(_s[0], [_i, _i])[1] = _i


def sl(c):
    return SL[c][0], SL[c][1]


PACING = [
    {"n": 1, "owner": "Listen, bounce the Before, then balance and pan the tracks.",
     "do": f"Slides {sl(1)[0]}–{sl(1)[1]}: the think-and-share, the project, the three classes, what a mix is, the Before bounce, the channel strip, balance and pan. Hand out the listen and balance pages. "
           "Before they leave, students have a Before bounce, a filled Before checklist and a mix plan, and every track balanced and panned.",
     "slides": sl(1), "pages": ["listen", "balance", "proj1", "proj2", "proj3", "vocab"],
     "deck": "Listen · Before · balance and pan"},
    {"n": 2, "owner": "Shape tone with Channel EQ and even out level with Compressor.",
     "do": f"Slides {sl(2)[0]}–{sl(2)[1]}: the frequency map, Channel EQ, EQ habits, the compression curve, Compressor and the fix-it table. Demonstrate each tool once, then walk the room with one question: "
           "what did you hear before you changed it, and what did you hear after?",
     "slides": sl(2), "pages": ["eq", "comp", "fix", "present"], "deck": "Channel EQ · Compressor · fix it"},
    {"n": 3, "owner": "Add space, set the level, bounce the After, compare, present and reflect.",
     "do": f"Slides {sl(3)[0]}–{sl(3)[1]}: the signal path, ChromaVerb on a send, the output level, what to turn in, the rubric and comparing. Students finish the mix, bounce the After, trade peer checklists and compare in small groups.",
     "slides": sl(3), "pages": ["space", "export", "rubric", "present", "reflect"], "deck": "ChromaVerb · level · After"},
]
MIN_ROWS = "".join(
    f'<tr><td style="white-space:nowrap"><b>Class {c}</b></td><td style="font-size:9.0pt;line-height:1.25">' + "; ".join(f"{t} ({m} min)" for t, m in MINUTES[c]) + f'</td><td style="white-space:nowrap">{sum(m for _, m in MINUTES[c])} min</td></tr>'
    for c in (1, 2, 3))
PACING_EXTRA = (
    f'<div class="box acc-b" style="margin-top:4pt;padding:4pt 9pt"><span class="k">Minutes in a {PERIOD}-minute period</span>'
    f'<table class="t" style="margin-top:2pt"><tr><th style="width:11%">Class</th><th>Plan</th><th style="width:11%">Total</th></tr>{MIN_ROWS}</table></div>'
    '<div class="box" style="margin-top:4pt;padding:4pt 9pt"><span class="k">With two or four periods; and the one thing to do on Class 1</span><p style="margin:0;font-size:9.6pt;line-height:1.3"><b>Two classes:</b> Class 1 is listen, Before, balance, pan and Channel EQ; '
    'Class 2 is Compressor, ChromaVerb, the After and the comparison. <b>Four classes:</b> keep Classes 1 to 3 and spend Class 4 on a second pass at the mix, presentations and reflection. '
    '<b>On Class 1</b> make sure every student leaves with the Before saved under that name, and a copy of the project, so the After can always be compared with it.</p></div>')
PACING_SIZE = 9.0
TN2_SIZE = 9.6

SHOTS1 = [("pacing", "Pacing guide", "3 class periods, minute by minute"), ("balance", "Balance and pan", "strip, stereo picture, log"), ("eq", "Channel EQ", "frequency map and mix log"),
          ("comp", "Compressor", "the numbers worked out"), ("space", "ChromaVerb", "send, aux and the amount")]     # 120 dpi page shots: the cover mockup and thumbnails 2 and 3
SHOTS2 = [7, 9, 10, 13, 16, 20]
SHOTS3 = [("tn1", "Teacher notes"), ("example", "Worked example"), ("rubric", "Rubric"), ("listen", "Listen page"), ("fix", "Fix-it table"), ("export", "Export")]     # 80 dpi page shots for thumbnail 4
PREVIEW_PICKS = ["pacing", "balance", "comp", "fix"]

COVER_A = "A before-and-after mix of your own song"
COVER_C = "Logic Pro · balance · EQ · compression · reverb"
PDF_COVER = dict(a=24, b=66, c=17, art=4.6)
SQ_COVER = dict(a=33, b=136, c=26, art=420, gap=18)
SQ_B_LINES = ["Mixing", "Basics"]
SQ_SUB = "3 class periods · balance, EQ, Compressor, ChromaVerb"
SQ_HEADS = {1: ("Ready to teach Monday", 76, "Pacing in minutes, the channel strip, the frequency map and a /25 rubric in one PDF", 26),
            2: ("How it works", 80, "Three steps from a rough song to a Before and After", 28),
            3: ("Everything inside", 72, f"Teacher notes, rubric, worked example and a {len(SLIDES)}-slide deck", 28)}
SQ_BANDS = {1: "Balance <em>·</em> EQ <em>·</em> Compressor <em>·</em> ChromaVerb",
            2: "Before <em>·</em> after <em>·</em> compare",
            3: f"{len(PLAN)} pages <em>·</em> US Letter PDF <em>·</em> no audio included"}

# ================================================================ small page helpers
CSS_CC = ("<style>table.cc td { text-align: center; padding: 2pt 3pt; font-size: 9.4pt; line-height: 1.15; } table.cc th { text-align: center; font-size: 9pt; } "
          "table.cc td.l { text-align: left; } table.cc tr.hi td { background: #e4f1e5; }</style>")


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


def chk_box(items, size=9.8, mb=2):
    return "".join(D.chk(c, 11, f"font-size:{size}pt;line-height:1.28;margin-bottom:{mb}pt") for c in items)


def li(text, size=9.4, mb=1):
    return f'<li style="font-size:{size}pt;line-height:1.3;margin-bottom:{mb}pt">{text}</li>'


def blank_rows(n, cols, h=15):
    return "".join("<tr>" + "".join(f"<td style='height:{h}pt'></td>" for _ in range(cols)) + "</tr>" for _ in range(n))


# ================================================================ the teacher pages
def howto_page(n, wm=False):
    parts = [("Teacher pages", "howto", "example", "How to use, overview, setup, pacing, teacher notes, Logic quick reference, worked example"),
             ("Student pages", "listen", "reflect", "Listen and plan, balance and pan, Channel EQ, Compressor, fix-it table, ChromaVerb and space, export and listening checklists, "
              "project sheet (3 pages), rubric, vocabulary, feedback planner, reflection page"),
             ("Intro deck (separate file)", None, None, f"{len(SLIDES)} slides, .pptx + PDF, speaker notes on every slide")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td style='white-space:nowrap'>{('pages ' + str(D.IX(f)) + '–' + str(D.IX(l))) if f else 'deck'}</td>"
                  f"<td>{u}</td></tr>" for a, f, l, u in parts)
    inner = (f'<div class="cols"><div>'
             f'{D.H2("What this is", True)}'
             f'<p style="font-size:11.4pt;line-height:1.42">A {CLASSES}-class-period mixing project for high school music technology. Every '
             f'student takes a song they made earlier, bounces a Before, then balances and pans the tracks, shapes them with Channel EQ, controls them with Compressor, adds space with ChromaVerb on an aux channel strip, '
             f'sets the output level and bounces an After. They compare the two with a listening checklist and a classmate’s checklist. It is an original Hudson Beat project.</p>'
             f'{D.H2("Quick start")}<ol>'
             f'<li style="margin-bottom:3pt">Read the pacing guide (page {D.IX("pacing")}) and the teacher notes (pages {D.IX("tn1")}–{D.IX("tn2")}).</li>'
             f'<li style="margin-bottom:3pt">Look at the setup page (page {D.IX("setup")}) and the worked example (page {D.IX("example")}).</li>'
             f'<li style="margin-bottom:3pt">Look at the listen, balance, EQ, compressor, fix-it, space and export pages (pages {D.IX("listen")}–{D.IX("export")}).</li>'
             f'<li style="margin-bottom:3pt">Print the student pages (pages {D.IX("listen")}–{D.IX("reflect")}), one set per student.</li>'
             f'<li>Open the intro deck and read the speaker notes for Class 1.</li></ol>'
             f'{D.H2("The intro deck")}'
             f'<p>Every slide after the title slide has a class badge: {D.deck_class_line()}. The slide about the three classes carries the badge for all three. Every slide has speaker notes.</p>'
             f'<p class="small">Fonts: the deck uses Oswald and Source Sans 3 (free on Google Fonts, built into Google Slides). If PowerPoint or '
             f'Keynote shows a different font, install the two fonts or present the PDF copy, which shows the intended look.</p>'
             f'</div><div>'
             f'{D.H2("What’s inside", True)}<table class="t"><tr><th>Part</th><th>Pages</th><th>Use</th></tr>{trs}</table>'
             f'<div class="box acc-b" style="margin-top:6pt"><span class="k">No audio included</span><p style="margin:0">{D.fill(SONG_NOTE)}</p></div>'
             f'{D.H2("Make it fit your class")}<ul>'
             f'<li><b>Easier or harder:</b> see the variations on page {D.IX("tn1")}.</li>'
             f'<li><b>Pace:</b> Class 1 listen, Before, balance and pan; Class 2 Channel EQ and Compressor; Class 3 ChromaVerb, the After and the comparison (page {D.IX("pacing")}, which has the minutes for {PERIOD}-minute periods and also shows two and four periods).</li>'
             f'<li><b>Any time of year:</b> nothing here depends on a season or a holiday.</li>'
             f'<li><b>Grading:</b> the rubric, /{RUBRIC_TOTAL}, the average of the student’s and your score (page {D.IX("rubric")}).</li></ul>'
             f'<div class="box" style="margin-top:6pt"><span class="k">In one sentence</span><p style="margin:0;font-size:12pt">Students learn that '
             f'a mix is built one decision at a time, and that the way to know a decision helped is to compare it with what came before.</p></div>'
             f'</div></div>')
    return D.page("How to use this resource", "START HERE", "Teacher", inner, n, key="howto")


def overview_page(n, wm=False):
    inner = (f'<div class="cols"><div>'
             f'<div class="box inv" style="margin-bottom:6pt"><span class="k">The project in one line</span><p style="margin:0;font-size:12pt">'
             f'<b>{TITLE}</b> · A mixing project · Logic Pro<br>A Before, then balance, pan, Channel EQ, Compressor and ChromaVerb, then an After to compare.</p></div>'
             f'{D.H2("What students make")}'
             f'<p style="font-size:11.2pt;line-height:1.42">Two bounces of a section of their own song, at least 8 bars with four or more tracks: the Before, as it is, and the After, mixed. In between they set the faders and the pan positions, '
             f'use Channel EQ on at least two tracks with a written reason for each change, use Compressor on at least one track and read its gain reduction meter, and send at least one track to ChromaVerb on an aux channel strip. '
             f'They keep the output peaks below 0 dBFS. Students hand in both bounces, the zipped .logicx project, the mix log, the checklists and a reflection, then play the two files for a small group and take questions.</p>'
             f'{D.H2("What this project reinforces")}<p style="font-size:11.2pt;line-height:1.42">{TN_REINFORCES}</p>'
             f'{D.H2("Standards")}<p style="font-size:11.4pt">Supports the National Core Arts Standards for Music (Music Technology, high school): generating '
             f'and developing ideas (MU:Cr2.1), refining work (MU:Cr3.1), presenting work (MU:Pr6.1) and responding to it (MU:Re7.2).</p>'
             f'</div><div>'
             f'{D.H2("Goals", True)}<ul>' + "".join(f"<li style='font-size:11.2pt;line-height:1.4'>{g}</li>" for g in GOALS) + '</ul>'
             f'{D.H2("About mixing and the settings in this kit")}<div class="box acc-b" style="padding:5pt 9pt"><p style="margin:0 0 3pt;font-size:9.4pt;line-height:1.3">{THEME}</p>'
             f'<p style="margin:0;font-size:9.4pt;line-height:1.3">{D.fill(THEME_NOTE)}</p></div>'
             f'<div class="box" style="margin-top:6pt;padding:5pt 9pt"><span class="k">At a glance</span><p style="margin:0;font-size:10.2pt;line-height:1.38"><b>Grades</b> {GRADES_TEXT}, music technology or music production · '
             f'<b>Length</b> {CLASSES} class periods of {PERIOD} minutes (two and four also shown) · <b>Software</b> Logic Pro · <b>You supply</b> Macs with Logic Pro, headphones and a song each student made earlier · '
             f'<b>Assessment</b> rubric, 5 categories scored 1–5, /{RUBRIC_TOTAL} (page {D.IX("rubric")})</p></div>'
             f'</div></div>')
    return D.page("Project overview", "OVERVIEW", "Mixing project", inner, n, key="overview")


def setup_page(n, wm=False):
    inner = (f'<style>.sb p, .sb li {{ font-size: 11.4pt; line-height: 1.42; margin-bottom: 5pt; }}</style><div class="cols"><div class="big sb">'
             f'{D.H2("You need", True)}<ul>'
             f'<li><b>A Mac with Logic Pro</b> for each student and <b>headphones</b> for everyone. Speakers are a useful second check if you have them.</li>'
             f'<li><b>A song each student made earlier</b> in Logic, with four or more tracks and a section of at least 8 bars. A student without one can build a short section from Logic’s own loops on four tracks.</li>'
             f'<li><b>Logic’s own plug-ins:</b> Channel EQ, Compressor and ChromaVerb, which come with Logic Pro. If a plug-in is missing in an older version, use the nearest EQ, compressor or reverb and say so.</li>'
             f'<li><b>A place to hand in</b> the two bounces, the zipped .logicx and the reflection.</li>'
             f'<li><b>Printed student pages</b>, one set each (pages {D.IX("listen")}–{D.IX("reflect")}).</li></ul>'
             f'{D.H2("Before Class 1")}'
             + "".join(D.chk(c, 13, "font-size:11.4pt;margin-bottom:7pt") for c in [
                 f"Open a project of your own and find the Mixer, a channel strip’s Pan knob and fader, and the Cycle button (see page {D.IX('logicref')}).",
                 f"Find Channel EQ, Compressor and ChromaVerb in your version and check each opens.",
                 f"Read the worked example (page {D.IX('example')}) and decide when to show it.",
                 f"Decide where students will save and name their Before so nobody overwrites it."]) +
             f'</div><div class="big sb">'
             f'{D.H2("What to watch", True)}'
             f'<p style="font-size:11.2pt">Watch for faders that are all pushed up together, a Before that was bounced after the first change, an EQ boosted a lot instead of cut a little, a compressor that never moves its meter, reverb that drowns the lead, and peaks over 0 dBFS. {TN_NOTE}</p>'
             f'<div class="box acc-b" style="margin-top:2pt"><span class="k">Starting ideas, not rules</span><p style="margin:0;font-size:10.2pt;line-height:1.38">{D.fill(THEME_NOTE)}</p></div>'
             f'{D.H2("Students’ own music only")}'
             f'<div class="box"><p style="margin:0;font-size:10.2pt;line-height:1.38">{VOICE_NOTE}</p></div>'
             f'<div class="box" style="margin-top:6pt"><span class="k">Hearing care</span><p style="margin:0;font-size:10.2pt;line-height:1.38">Mixing means a lot of listening. '
             f'Keep headphone volume moderate, ask students to take short breaks, and remind them that turning a mix up makes it sound better for a moment but not be better.</p></div>'
             f'</div></div>')
    return D.page("Setup and what to watch", "SETUP", "Teacher", inner, n, key="setup")


# ================================================================ the student pages
def ratio_rows():
    rows = []
    over = COMP_IN - COMP_T
    for r in RATIOS:
        hi = ' class="hi"' if r == COMP_R else ''
        o = comp_out(COMP_IN, COMP_T, r)
        rows.append(f"<tr{hi}><td>{r}:1</td><td>{over} dB</td><td>{db(o)} dB</td><td>{db(comp_gr(COMP_IN, COMP_T, r))} dB</td></tr>")
    return "".join(rows)


def input_rows():
    rows = []
    for i in INPUTS:
        hi = ' class="hi"' if i == COMP_IN else ''
        rows.append(f"<tr{hi}><td>{db(i)} dB</td><td>{db(comp_out(i))} dB</td><td>{db(comp_gr(i))} dB</td></tr>")
    return "".join(rows)


def band_rows():
    ideas = {"SUB": ("the lowest notes of a kick or a bass", "often more than small speakers can play; a high-pass filter on tracks with no deep notes keeps it clear"),
             "BASS": ("the weight of the kick and the bass", "too much feels boomy"),
             "LOW MID": ("warmth and body; where many tracks crowd", "too much sounds muddy or boxy"),
             "MID": ("the main body of voices and most instruments", "too much sounds honky or nasal"),
             "PRESENCE": ("clarity, the bite of a snare, the consonants of a voice", "too much sounds harsh"),
             "AIR": ("shimmer on cymbals, breath, sparkle", "too much sounds hissy")}
    return "".join(f"<tr><td class='l'><b>{nm}</b></td><td>{band_text(lo, hi)}</td><td class='l'>{ideas[nm][0]}</td><td class='l'>{ideas[nm][1]}</td></tr>" for nm, lo, hi, _ in BANDS)


# Try-it questions and their answers, computed here and recomputed by hand in --check
TRY_COMP = [(-20, 2, -10), (-20, 4, -26), (-18, 3, -6)]      # (threshold, ratio, input) in dB


def try_answers():
    out = []
    for i, (t, r, x) in enumerate(TRY_COMP, start=1):
        out.append(f"{i}. output {db(comp_out(x, t, r))} dB, gain reduction {db(comp_gr(x, t, r))} dB")
    return out


def listen_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 1: listen and plan. Choose a song you made earlier with four or more tracks and pick a section of at least 8 bars. Turn on Cycle, bounce the section as it is and name it <b>Before</b>. '
                'Save a copy of the project. Then listen with your eyes closed and fill in the checklist and the plan below: do not change anything yet.', 10.6, 4) +
             f'<div class="box" style="padding:5pt 9pt"><span class="k">My song and my section</span>'
             + blank_fl([("b", "Song:"), ("s", None), ("b", "Tracks:"), ("s", "0.6in"), ("b", "Section: bars"), ("s", "0.6in"), ("b", "to"), ("s", "0.6in")]) + '</div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:5pt"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Before listening checklist (tick what is true)</span>'
             + chk_box(["I can hear every track.", "A track I care about is hard to hear.", "Some sounds feel muddy or boomy.", "Some sounds feel harsh or sharp.",
                        "Some notes jump out much louder than the rest.", "Everything seems to come from the middle.", "It sounds dry, like a small empty room.", "It sounds washed out or far away."], 9.6) + '</div>'
             f'<div class="box" style="padding:5pt 9pt"><span class="k">Every track has a job</span><ul style="margin:0">'
             + li("<b>Rhythm:</b> drums and percussion keep the pulse.", 9.6, 2) + li("<b>Low end:</b> the bass and the kick give weight.", 9.6, 2) + li("<b>Harmony:</b> keys, guitars and pads fill in the chords.", 9.6, 2)
             + li("<b>Melody:</b> the lead or the voice carries the tune.", 9.6, 2) + li("<b>Extras:</b> shakers, effects and fills add color.", 9.6, 0) + '</ul></div></div>'
             f'<span class="k" style="margin-top:6pt">My mix plan (what I hear and one idea to try; page {pg("fix")} has ideas)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:17%">Track</th><th style="width:15%">Its job</th><th>What I hear in the Before</th><th style="width:30%">One thing I will try</th></tr>{blank_rows(6, 4, 19)}</table>'
             f'<div class="box acc-b" style="margin-top:6pt;padding:5pt 9pt"><span class="k">Three questions to answer in one sentence each</span>'
             + blank_fl([("b", "Which track should the listener notice first?"), ("s", None)])
             + blank_fl([("b", "Which two tracks crowd each other the most?"), ("s", None)])
             + blank_fl([("b", "What do I most want to be different in the After?"), ("s", None)]) + '</div>'
             f'<div class="box" style="margin-top:6pt;padding:4pt 9pt"><span class="k">Check my start</span>'
             + chk_box(["I bounced the section as it is and named it Before.", "I saved a copy of the project before changing anything.", "I filled in the checklist and the plan."]) + '</div>')
    return D.page("Listen page · the Before and my plan", "STUDENT", "Class 1", inner, n, wm, name=True, key="listen")


def balance_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 2: balance and pan. Balance is how loud each track is; pan is where it sits from left to right. Balance first: it matters more than any effect. '
                'Open the Mixer, pull every fader down and bring the tracks up one at a time, drums and bass first, then the track with the tune, then the rest. Use Solo and Mute to check, and un-solo when you are done.', 10.2, 3) +
             fig(strip_body("strip page"), 84, 3) + fig(stereo_body("stereo page"), 78, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:4pt 9pt"><span class="k">Pan ideas to try</span><ul style="margin:0">'
             + li("Pan to give tracks their own place, not to fill every spot.", 9.2) + li("Pairs of similar sounds, such as two guitars, often sit on opposite sides.", 9.2)
             + li("On a stereo track the knob is a Balance control. Option-click it to return to the center.", 9.2, 0) + '</ul></div>'
             f'<div class="box" style="padding:4pt 9pt"><span class="k">Check my balance and pan</span>'
             + chk_box(["Every track can be heard.", "At least two tracks are panned away from the center.", "I listened on headphones and, if I could, on speakers."], 9.2, 1) + '</div></div>'
             f'<span class="k" style="margin-top:4pt">My balance log (read the fader level in dB from the field above the fader)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:18%">Track</th><th style="width:14%">Fader (dB)</th><th style="width:22%">Pan (side and how far)</th><th>Why I set it there</th></tr>{blank_rows(5, 4, 15)}</table>')
    return D.page("Balance page · faders and pan", "STUDENT", "Class 1", inner, n, wm, name=True, key="balance")


def eq_page(n, wm=False):
    inner = (CSS_CC +
             P_('Step 3: shape with Channel EQ. Frequency is how high or low a sound is, in hertz (Hz). The map shows the whole range of hearing on a log scale: each small tick is one octave, a doubling of the frequency. '
                'The bands are a rough guide and every ear and room is different, so treat the ideas as places to look first.', 10.0, 2) +
             fig(freq_body("freq page"), 100, 3) +
             f'<table class="t cc" style="margin-top:0"><tr><th style="width:12%">Band</th><th style="width:16%">Range</th><th style="width:33%">What lives here</th><th>A starting idea</th></tr>{band_rows()}</table>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div class="box acc-b" style="padding:4pt 9pt"><span class="k">Use Channel EQ</span><ul style="margin:0">'
             + li("Click the EQ display on a strip to add Channel EQ.", 9.0) + li("Cut before you boost. Start with a few dB.", 9.0)
             + li("Add a high-pass filter below the lowest note a track plays.", 9.0) + li("Switch the plug-in off and on while the section plays. If the off sound is better, undo.", 9.0, 0) + '</ul></div>'
             f'<div class="box" style="padding:4pt 9pt"><span class="k">Octave practice (answers below)</span><p style="margin:0 0 1pt;font-size:9.2pt;line-height:1.3">1. How many octaves from 100 Hz to 1,600 Hz? 2. What is two octaves above 250 Hz? '
             f'3. Which band holds 3,000 Hz? 4. About how many octaves from 20 Hz to 20,000 Hz?</p>'
             f'<p class="small" style="margin:0;font-size:8.4pt">Answers: 1. 4 (100, 200, 400, 800, 1,600). 2. 1,000 Hz. 3. PRESENCE. 4. About 10 (9.97).</p></div></div>'
             f'<span class="k" style="margin-top:4pt">My EQ log (at least two tracks)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:16%">Track</th><th style="width:20%">Band and move (cut or boost)</th><th style="width:11%">About (dB)</th><th>Why</th><th style="width:15%">Better with EQ on?</th></tr>{blank_rows(3, 5, 15)}</table>'
             f'<div class="box" style="margin-top:4pt;padding:3pt 9pt"><span class="k">Check my EQ</span>'
             + chk_box(["I used Channel EQ on at least two tracks.", "I wrote a reason for each change.", "I compared each with the plug-in switched off."], 9.0, 1) + '</div>')
    return D.page("EQ page · Channel EQ and the frequency map", "STUDENT", "Class 2", inner, n, wm, name=True, key="eq")


def comp_page(n, wm=False):
    gr_ = comp_gr(COMP_IN)
    inner = (CSS_CC +
             P_(f'Step 4: control with Compressor. A compressor turns down the part of the signal that goes above the threshold. The ratio says by how much: above the threshold, output = threshold + (input − threshold) ÷ ratio, '
                f'and gain reduction = input − output. Logic’s gain reduction meter shows it as the track plays. The numbers are an illustration, not settings to copy.', 10.0, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div style="flex:1.02">{D.body_svg(comp_body("comp page"))}</div>'
             f'<div style="flex:1"><div class="box acc-b" style="padding:4pt 9pt"><span class="k">Example: a peak of {db(COMP_IN)} dB</span>'
             f'<p style="margin:0;font-size:9.2pt;line-height:1.32">The peak is {COMP_IN - COMP_T} dB over the threshold. At {COMP_R}:1 that is {COMP_IN - COMP_T} ÷ {COMP_R} = {(COMP_IN - COMP_T) // COMP_R} dB over, so the output is {db(comp_out(COMP_IN))} dB '
             f'and the gain reduction is {db(COMP_IN)} − ({db(comp_out(COMP_IN))}) = {db(gr_)} dB.</p></div>'
             f'<span class="k" style="margin-top:4pt">Ratio changes the result (input {db(COMP_IN)} dB, {COMP_IN - COMP_T} dB over)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Ratio</th><th>Over</th><th>Output</th><th>Gain reduction</th></tr>{ratio_rows()}</table>'
             f'<span class="k" style="margin-top:4pt">Input changes the result (ratio {COMP_R}:1)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th>Input</th><th>Output</th><th>Gain reduction</th></tr>{input_rows()}</table></div></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:4pt"><div class="box" style="padding:4pt 9pt"><span class="k">Try it (answers below)</span><p style="margin:0 0 1pt;font-size:9.2pt;line-height:1.3">'
             f'Work out the output and the gain reduction. 1. Threshold −20 dB, ratio 2:1, input −10 dB. 2. Threshold −20 dB, ratio 4:1, input −26 dB. 3. Threshold −18 dB, ratio 3:1, input −6 dB.</p>'
             f'<p class="small" style="margin:0;font-size:8.4pt">Answers: {"; ".join(try_answers())}.</p></div>'
             f'<div class="box acc-b" style="padding:4pt 9pt"><span class="k">Starting points for the controls</span><ul style="margin:0">'
             + li("Ratio: try 2:1 to 4:1.", 9.0) + li("Threshold: lower it until the meter moves on the loudest notes.", 9.0) + li("Attack and Release: by ear; the meter should let go before the next note.", 9.0)
             + li("Many mixes need only a few dB of gain reduction. Then match the output gain and bypass to compare.", 9.0, 0) + '</ul></div></div>'
             f'<span class="k" style="margin-top:4pt">My compressor log (at least one track)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:15%">Track</th><th style="width:13%">Threshold</th><th style="width:11%">Ratio</th><th style="width:20%">Meter on the loud notes</th><th>What I heard</th></tr>{blank_rows(2, 5, 13)}</table>'
             f'<div class="box" style="margin-top:4pt;padding:3pt 9pt"><span class="k">Check my compressor</span>'
             + chk_box(["The gain reduction meter moves on the loud notes.", "I matched the output level before comparing.", "I can explain threshold and ratio in my own words."], 9.0, 1) + '</div>')
    return D.page("Compressor page · threshold, ratio and gain reduction", "STUDENT", "Class 2", inner, n, wm, name=True, key="comp")


FIX_ROWS = [("Muddy or boomy", "Too much in the bass and low-mid bands, or tracks that overlap there", "A high-pass filter on tracks without deep notes; a small cut in the low mids on the crowded track", "Channel EQ"),
            ("Harsh or sharp", "Too much in the presence band, or one loud track in that range", "A small cut in the presence band; lower the fader a little", "Channel EQ, fader"),
            ("Thin or weak", "Not enough bass or low-mid body, or a high-pass set too high", "Lower the high-pass frequency; try a small boost in the bass band", "Channel EQ"),
            ("A part is buried", "Its fader is low, or another track covers its range", "Raise the fader a little; cut a little on the track that covers it", "Fader, Channel EQ"),
            ("Some notes jump out", "A few peaks are much louder than the rest of the part", "A gentle ratio; watch the gain reduction meter", "Compressor"),
            ("Flat and squashed", "Too much compression: the meter is always deep", "Raise the threshold or lower the ratio", "Compressor"),
            ("Dry and small", "No sense of a space", "A little ChromaVerb on a send", "Send, ChromaVerb"),
            ("Washed out and far away", "Too much reverb", "Lower the send; shorten the decay", "Send, ChromaVerb"),
            ("One side is crowded", "Too many tracks panned to the same side", "Move one track across", "Pan")]


def fix_page(n, wm=False):
    trs = "".join(f"<tr><td class='l'><b>{a}</b></td><td class='l'>{b}</td><td class='l'>{c}</td><td class='l'>{d}</td></tr>" for a, b, c, d in FIX_ROWS)
    inner = (CSS_CC +
             P_('Steps 3 and 4 in practice: hear it, name it, fix it. Mixing starts with a word for what you hear. Each row is a starting idea to test by ear, not a rule: make the change, switch it off and on, '
                'and ask whether the problem got better. Change one thing at a time.', 10.4, 4) +
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:15%">I hear</th><th style="width:29%">A likely reason</th><th style="width:38%">Try this first</th><th>Tool</th></tr>{trs}</table>'
             f'<div class="box acc-b" style="margin-top:8pt;padding:5pt 9pt"><span class="k">Order of work that often helps</span><ol style="margin:0;padding-left:15pt">'
             + li("Balance the faders and pan the tracks.", 10, 2) + li("Fix the biggest problem with the smallest move.", 10, 2) + li("Compare with the plug-in off, then keep or undo.", 10, 2)
             + li("Add space last, so you can hear what the reverb adds.", 10, 0) + '</ol></div>'
             f'<span class="k" style="margin-top:8pt">My fix-it log (at least three rows)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:24%">What I heard</th><th style="width:20%">Track</th><th>What I tried</th><th style="width:15%">Better?</th></tr>{blank_rows(5, 4, 19)}</table>'
             f'<div class="box" style="margin-top:8pt;padding:5pt 9pt"><span class="k">Check my fixes</span>'
             + chk_box(["I named each problem in words before I used a tool.", "I changed one thing at a time.", "I switched each change off and on to check it helped."]) + '</div>')
    return D.page("Fix-it page · hear it, name it, fix it", "STUDENT", "Class 2", inner, n, wm, name=True, key="fix")


def space_page(n, wm=False):
    cv = [("Attack", "roughly, how quickly the reverb builds up"), ("Size", "roughly, how big the room feels"), ("Density", "roughly, how thick the echoes are"),
          ("Distance", "roughly, how far away the sound seems"), ("Decay", "roughly, how long the reverb takes to fade")]
    trs = "".join(f"<tr><td class='l'><b>{a}</b></td><td class='l'>{b}</td></tr>" for a, b in cv)
    inner = (CSS_CC +
             P_('Step 5: add space with ChromaVerb. Reverb is the sound of a space. Instead of putting a reverb on every track, send some of each track to one aux channel strip that holds a ChromaVerb: the tracks share one space, and each send knob sets how much of that track goes there.', 10.2, 3) +
             fig(chain_body("chain page"), 96, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:5pt 9pt"><span class="k">Set up a send</span><ol style="margin:0;padding-left:15pt">'
             + li("Click a Send slot on a channel strip and choose a Bus.", 9.6, 2) + li("Find the aux channel strip that receives it in the Mixer.", 9.6, 2) + li("Click an Audio FX slot on the aux and choose ChromaVerb.", 9.6, 2)
             + li("Pick a preset, then raise the Send knob a little at a time.", 9.6, 2) + li("Check the reverb gives the effect only: the dry track already reaches the output.", 9.6, 0) + '</ol></div>'
             f'<div style="flex:.9"><span class="k">ChromaVerb, Main view</span><table class="t cc" style="margin-top:1pt"><tr><th style="width:24%">Control</th><th>What it does</th></tr>{trs}</table></div></div>'
             f'<div class="box" style="margin-top:5pt;padding:5pt 9pt"><span class="k">Starting ideas for space</span><ul style="margin:0">'
             + li("Start with the send low and raise it until you can just hear the space, then back off a little.", 9.6, 2) + li("A busier or faster song often suits a shorter decay.", 9.6, 2)
             + li("Drums and bass usually need little or no reverb; a lead or a pad can take more.", 9.6, 2) + li("Switch the send off and on: if you cannot tell, it is probably too low or too high to help.", 9.6, 0) + '</ul></div>'
             f'<span class="k" style="margin-top:5pt">My space log (at least one track)</span>'
             f'<table class="t cc" style="margin-top:1pt"><tr><th style="width:16%">Track</th><th style="width:18%">Send (low, mid, high)</th><th style="width:18%">Decay (short, mid, long)</th><th>Does it fit the song? What I heard</th></tr>{blank_rows(3, 4, 16)}</table>'
             f'<div class="box acc-b" style="margin-top:5pt;padding:4pt 9pt"><span class="k">Check my space</span>'
             + chk_box(["At least one track goes to ChromaVerb on an aux channel strip.", "I set the amount by ear and compared with the send off.", "The reverb does not hide the lead."], 9.4, 1) + '</div>')
    return D.page("Space page · sends, aux and ChromaVerb", "STUDENT", "Class 3", inner, n, wm, name=True, key="space")


BOX = '<span style="display:inline-block;width:10pt;height:10pt;border:1.2pt solid #000;border-radius:2pt;vertical-align:middle"></span>'


def export_page(n, wm=False):
    rows = ["I can hear every track.", "The lead is clear.", "The low end is tight, not muddy.", "Nothing sounds harsh or sharp.", "The space fits the song.", "Nothing clips and the peaks stay below 0 dBFS."]
    both = "".join(f"<tr><td class='l'>{r}</td><td style='width:11%'>{BOX}</td><td style='width:11%'>{BOX}</td></tr>" for r in rows)
    inner = (CSS_CC +
             P_('Step 6: set the level and bounce. Step 7: compare, listen &amp; present. Check that the loudest part stays below 0 dBFS, bounce the After over the same section as the Before, then compare the two at the same loudness and fill in the checklists.', 10.2, 3) +
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box acc-b" style="padding:6pt 10pt"><span class="k">Check the level (Step 6)</span><ol style="margin:0;padding-left:15pt">'
             + li("Play the loudest part with the output channel strip in view.", 10, 2) + li("Keep the peaks below 0 dBFS, the top of the digital scale.", 10, 2)
             + li("Leave some headroom: peaks between −6 and −3 dBFS are a starting range.", 10, 2) + li("If it is too hot, lower the faders, not only the output.", 10, 0) + '</ol></div>'
             f'<div class="box" style="padding:6pt 10pt"><span class="k">Bounce the After (Step 6)</span><ul style="margin:0">'
             + li("Use the same cycle area as the Before.", 10, 2) + li("File › Bounce › Project or Section (Command-B), MP3 or WAV.", 10, 2) + li("Name it After and keep the Before beside it.", 10, 2)
             + li("Optional: a Level Meter or a Loudness Meter on the output shows peaks or loudness.", 10, 0) + '</ul></div></div>'
             f'<div class="box" style="margin-top:6pt;padding:6pt 10pt"><span class="k">Compare fairly (Step 7)</span><p style="margin:0;font-size:10.2pt;line-height:1.34">A louder version usually sounds better, even when it is not. Before you decide, match the loudness: '
             f'turn the quieter one up, or the louder one down, until they sound equally loud. Play the Before, then the After, then the Before again, and listen for one thing at a time: balance, tone, then space.</p></div>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start;margin-top:6pt"><div class="box acc-b" style="padding:6pt 10pt"><span class="k">Self listening checklist (tick for the Before, then the After)</span>'
             f'<table class="t cc" style="margin-top:2pt"><tr><th>I hear that…</th><th>Before</th><th>After</th></tr>{both}</table></div>'
             f'<div class="box" style="padding:6pt 10pt"><span class="k">Peer listening checklist</span><p style="margin:0 0 2pt;font-size:9.2pt">Listener’s name: ____________________</p>'
             + chk_box(["I could hear every track in the After.", "The After was clearer than the Before.", "I could tell what changed first.", "The reverb fit the song.",
                        "One thing I would change:", "One thing I would keep:"], 10) + '</div></div>'
             f'<div class="box" style="margin-top:6pt;padding:6pt 10pt"><span class="k">After the checklists, I made these changes</span>'
             + blank_fl([("b", "Change 1:"), ("s", None)]) + blank_fl([("b", "Change 2:"), ("s", None)]) + blank_fl([("b", "My files are named:"), ("s", None)]) + '</div>')
    return D.page("Export page · level, bounce and compare", "STUDENT", "Class 3", inner, n, wm, name=True, key="export")


# ================================================================ worked example (1 page)
def example_page(n, wm=False):
    qs = " ".join(f"{i + 1}. {q}" for i, q in enumerate(EX_QUESTIONS))
    srows = "".join(f"<tr><td class='l'><b>{a}</b></td><td class='l'>{b}</td><td class='l'>{c}</td><td class='l'>{d}</td><td class='l'>{e}</td></tr>" for a, b, c, d, e in EX_ROWS)
    inner = (CSS_CC +
             f'<p style="margin:0 0 5pt;font-size:10.4pt">An <b>invented plan on paper</b>: a student’s notes for mixing an 8-bar section of their own song. No audio is included. Student projects will differ.</p>'
             f'<div class="cols" style="gap:10pt;align-items:flex-start"><div class="box"><span class="k">1 · A weak plan</span><p style="margin:0;font-size:10.4pt">{EX_WEAK}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt">It names no problem, no track, no tool and no way to tell whether the song got better.</p></div>'
             f'<div class="box acc-b"><span class="k">2 · A clear plan</span><p style="margin:0;font-size:8.6pt;line-height:1.3">{EX_STRONG}</p></div></div>'
             f'{D.H2("3 · The mix log")}'
             f'<table class="t cc" style="font-size:9.4pt"><tr><th style="width:12%">Track</th><th style="width:16%">Pan</th><th style="width:24%">Channel EQ</th><th style="width:18%">Compressor</th><th>Send</th></tr>{srows}</table>'
             f'{D.H2("4 · The compressor numbers on the bass, checked")}'
             f'<p style="margin:0;font-size:9.8pt;line-height:1.34">Threshold {db(COMP_T)} dB, ratio {COMP_R}:1, peak {db(COMP_IN)} dB. The peak is {COMP_IN - COMP_T} dB over the threshold, and {COMP_IN - COMP_T} ÷ {COMP_R} = {(COMP_IN - COMP_T) // COMP_R}, '
             f'so the output is {db(COMP_T)} + {(COMP_IN - COMP_T) // COMP_R} = {db(comp_out(COMP_IN))} dB and the gain reduction is {db(COMP_IN)} − ({db(comp_out(COMP_IN))}) = {db(comp_gr(COMP_IN))} dB. '
             f'A peak at {db(COMP_T - 10)} dB is below the threshold and comes out unchanged, with 0 dB of gain reduction.</p>'
             f'{D.H2("5 · What the student heard")}'
             f'<table class="t cc" style="font-size:9.4pt"><tr><th style="width:12%"></th><th>Before</th><th>After</th></tr>'
             f'<tr><td class="l"><b>Balance</b></td><td class="l">The lead is buried under the keys.</td><td class="l">The lead sits on top; the keys are a little to the left.</td></tr>'
             f'<tr><td class="l"><b>Tone</b></td><td class="l">The keys and the bass are both muddy.</td><td class="l">The low end is tighter; the keys have a high-pass filter and a small low-mid cut.</td></tr>'
             f'<tr><td class="l"><b>Space</b></td><td class="l">Dry, like a small room.</td><td class="l">The lead has a short, low reverb; the drums and bass stay dry.</td></tr></table>'
             f'<p style="margin:4pt 0 0;font-size:9.4pt;line-height:1.32"><b>6 · Feedback questions (invented):</b> {qs}</p>'
             f'<p style="margin:3pt 0 0;font-size:9.4pt;line-height:1.32"><b>7 · Why these choices:</b> in this plan, {EX_NOTE}.</p>')
    return D.page("Worked example · the mix log, the numbers and the listening", "EXAMPLE", "Teacher", inner, n, wm, ak=True, key="example")


PAGES = {"howto": howto_page, "overview": overview_page, "setup": setup_page, "example": example_page,
         "listen": listen_page, "balance": balance_page, "eq": eq_page, "comp": comp_page, "fix": fix_page, "space": space_page, "export": export_page}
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
    if b.endswith("& a"):          # the count 1 e & a ends in the letter a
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
    allk = {**{k: v for k, v in DRAWINGS.items() if k != "hero"}, **PAGE_DRAWINGS}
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
    for m in re.finditer(r"(?<!grid )(?<![A-Za-z-])steps? (\d+)\b(?! of )", text):
        if int(m.group(1)) != len(STEPS) and "Step Sequencer" not in m.group(0):
            errs.append(f"{where}: '{m.group(0)}' is not a grid step (needs 'grid') and not the last project step")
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


def vocab8_page(n, wm=False):
    cells = "".join(
        f'<div class="box" style="padding:6pt 8pt 4pt"><p style="margin:0 0 2pt;font-size:10.4pt;line-height:1.3"><b style="font-family:Oswald;font-size:12.5pt;'
        f'text-transform:uppercase;letter-spacing:.02em">{a}</b> — {b}</p>'
        f'<div class="fl" style="margin:15pt 0 13pt"><b>In my own words:</b><span></span></div>'
        f'<div class="fl" style="margin:0 0 8pt"><b>{VOCAB_PROMPT}</b><span></span></div></div>' for a, b in VOCAB)
    inner = (f'<p style="font-size:11.4pt;margin:0 0 7pt">The eight words from your project sheet, with definitions. Rewrite each in your '
             f'own words, then show where it happens in your own piece.</p><div style="display:grid;grid-template-columns:1fr 1fr;gap:8pt">{cells}</div>')
    return D.page("Key vocabulary", "STUDENT", "Vocabulary", inner, n, wm, name=True, key="vocab")


PAGES["vocab"] = vocab8_page


def proj2_roomy(n, wm=False):
    """The shared requirements-and-steps page at a larger size, so the page does not end with a wide blank band (the shared builder stays untouched)."""
    global PROJ_SIZE
    old = PROJ_SIZE
    PROJ_SIZE = 11.3
    try:
        return D.proj2_page(n, wm)
    finally:
        PROJ_SIZE = old


PAGES["proj2"] = proj2_roomy


# ================================================================ the checks
BADGE = {"listen": "Class 1", "balance": "Class 1", "eq": "Class 2", "comp": "Class 2", "fix": "Class 2", "space": "Class 3", "export": "Class 3", "present": f"Classes {CLASSES - 1}–{CLASSES}"}
EXPECT_STEP = {"listen": {1}, "balance": {2}, "eq": {3}, "comp": {4}, "fix": {3, 4}, "space": {5}, "export": {6, 7}}
# hand-typed expectations, worked out on paper before the code
# ratio table: ratio -> (output, gain reduction) for a -8 dB peak over a -20 dB threshold (12 dB over)
WANT_RATIO = {2: ("−14", "6"), 3: ("−16", "8"), 4: ("−17", "9"), 8: ("−18.5", "10.5")}
# input table at -20 dB and 4:1: input -> (output, gain reduction)
WANT_INPUT = {-30: ("−30", "0"), -20: ("−20", "0"), -14: ("−18.5", "4.5"), -8: ("−17", "9"), -2: ("−15.5", "13.5"), 0: ("−15", "15")}
WANT_TRY = "Answers: 1. output −15 dB, gain reduction 5 dB; 2. output −26 dB, gain reduction 0 dB; 3. output −14 dB, gain reduction 8 dB."
WANT_BANDS = [("SUB", 20, 60), ("BASS", 60, 250), ("LOW MID", 250, 500), ("MID", 500, 2000), ("PRESENCE", 2000, 6000), ("AIR", 6000, 20000)]
NEGATIONS = ("not", "no ", "never", "nor ", "n’t", "without", "none")


def svg_count(svg, cls):
    return len(re.findall(rf'class="{cls}"', svg))


def verify_content():
    errs = []
    counts = dict(goals=(GOALS, 4), vocab=(VOCAB, 8), reqs=(REQS, 7), steps=(STEPS, 7), tips=(TIPS, 4), check=(CHECK, 6),
                  rubric=(RUBRIC, 5), struggles=(STRUGGLES, 5), resources=(RESOURCES, 5), slides=(SLIDES, 22), plan=(PLAN, 24),
                  logic=(LOGIC_REF, 10), steps_names=(STEP_NAMES, 7), bands=(BANDS, 6), stereo=(STEREO_PLAN, 7), fix=(FIX_ROWS, 9))
    for nm, (lst, nexp) in counts.items():
        if len(lst) != nexp:
            errs.append(f"{nm}: {len(lst)} items, expected {nexp}")
    if RUBRIC_TOTAL != 25 or LEVELS != [1, 2, 3, 4, 5] or len(RUBRIC_SHORT) != 5 or len(RUBRIC) * max(LEVELS) != RUBRIC_TOTAL:
        errs.append("rubric is /25, levels 1-5")
    if FILE_NAME not in CHECK[2]:
        errs.append("file name format must be on the checklist")
    # ---- pacing minutes: every class adds up to the period, and the slides named in the minutes sit in that class's slot
    for c in (1, 2, 3):
        if sum(m for _, m in MINUTES[c]) != PERIOD:
            errs.append(f"Class {c}: minutes add up to {sum(m for _, m in MINUTES[c])}, not {PERIOD}")
        a, b = SL[c]
        for t, _ in MINUTES[c]:
            for a_, b_ in re.findall(r"[Ss]lides? (\d+)(?:–(\d+))?", t):
                named = set(range(int(a_), int(b_ or a_) + 1))
                if not named <= set(range(a, b + 1)):
                    errs.append(f"Class {c} minutes name slides {sorted(named)} outside its slot {a}-{b}")
    if len(MINUTES) != CLASSES:
        errs.append("minutes for every class")
    # ---- the compressor arithmetic: exact fractions, an independent float method and hand-typed values
    for r, (wo, wg) in WANT_RATIO.items():
        o, g = comp_out(COMP_IN, COMP_T, r), comp_gr(COMP_IN, COMP_T, r)
        fo = COMP_T + (COMP_IN - COMP_T) / r
        if (db(o), db(g)) != (wo, wg) or abs(float(o) - fo) > 1e-9 or abs(float(g) - (COMP_IN - fo)) > 1e-9:
            errs.append(f"compressor at ratio {r}:1: output {db(o)}, gain reduction {db(g)}, hand-typed {wo}, {wg}")
    for i, (wo, wg) in WANT_INPUT.items():
        o, g = comp_out(i), comp_gr(i)
        fo = i if i <= COMP_T else COMP_T + (i - COMP_T) / COMP_R
        if (db(o), db(g)) != (wo, wg) or abs(float(o) - fo) > 1e-9:
            errs.append(f"compressor at input {i} dB: output {db(o)}, gain reduction {db(g)}, hand-typed {wo}, {wg}")
    if tuple(RATIOS) != tuple(WANT_RATIO) or tuple(INPUTS) != tuple(WANT_INPUT):
        errs.append("the compressor tables' rows")
    if "Answers: " + "; ".join(try_answers()) + "." != WANT_TRY:
        errs.append(f"compressor try-it answers: {try_answers()}")
    if (COMP_T, COMP_R, COMP_IN) != (-20, 4, -8) or COMP_IN - COMP_T != 12 or comp_out(COMP_IN) != -17 or comp_gr(COMP_IN) != 9:
        errs.append("the model compressor: -20 dB threshold, 4:1, a -8 dB peak is 12 dB over, comes out at -17 dB, 9 dB of gain reduction")
    if any(comp_gr(x) < 0 for x in range(-60, 1)) or any(comp_out(x) > comp_out(x + 1) for x in range(-60, 0)):
        errs.append("a compressor never adds gain and never turns a louder input into a quieter output")
    if (EX_STRONG.count("−20 dB") != 1 or "−8 dB came out at −17 dB" not in EX_STRONG or "9 dB" not in EX_STRONG):
        errs.append("worked example text must carry its compressor numbers")
    # ---- the frequency map
    if [(a, b, c) for a, b, c, _ in BANDS] != WANT_BANDS:
        errs.append("the six bands")
    for (a, lo, hi, _), (b, lo2, hi2, _) in zip(BANDS, BANDS[1:]):
        if hi != lo2:
            errs.append(f"bands {a} and {b} must touch")
    if BANDS[0][1] != 20 or BANDS[-1][2] != 20000:
        errs.append("the bands cover 20 Hz to 20,000 Hz")
    if round(octaves(100, 1600)) != 4 or octaves(100, 1600) != 4 or 250 * 4 != 1000 or band_of(3000) != "PRESENCE" or band_of(1000) != "MID" or band_of(60) != "BASS":
        errs.append("frequency practice answers: 4 octaves, 1,000 Hz, PRESENCE")
    if round(octaves(20, 20000), 2) != 9.97 or round(octaves(20, 20000)) != 10 or abs(fx(2000) - (60 + 1380 * 2 / 3)) > 1e-6 or abs(fx(20) - 60) > 1e-9 or abs(fx(20000) - 1440) > 1e-9:
        errs.append("the log axis: 20 Hz to 20 kHz is 9.97 octaves (about 10); 2,000 Hz is two thirds of the way along")
    if abs(fx(200) - fx(100) - (fx(400) - fx(200))) > 1e-9:
        errs.append("each octave is the same width on the log axis")
    # ---- the stereo plan
    if not all(-1 <= v <= 1 for _, v in STEREO_PLAN) or sum(1 for _, v in STEREO_PLAN if v == 0) != 3 or {v for _, v in STEREO_PLAN} != {-1.0, -0.5, 0.0, 0.5, 1.0}:
        errs.append("stereo plan: three tracks at the center and every pan mark used")
    # ---- drawings recounted from the data
    ssvg = D.body_svg(strip_body("recount strip"))
    if svg_count(ssvg, "callout") != 7 or svg_count(ssvg, "fxslot") != 2:
        errs.append("channel strip: 7 callouts and 2 Audio FX slots")
    st = D.body_svg(stereo_body("recount stereo"))
    if svg_count(st, "dot") != len(STEREO_PLAN):
        errs.append("stereo picture: one dot for every track")
    fsv = D.body_svg(freq_body("recount freq"))
    if svg_count(fsv, "band") != 6 or svg_count(fsv, "oct") != 10 or [m for m in re.findall(r">(SUB|BASS|LOW MID|MID|PRESENCE|AIR)<", fsv)] != [b[0] for b in BANDS]:
        errs.append("frequency map: six bands in order and ten octave ticks")
    csv = D.body_svg(comp_body("recount comp"))
    if svg_count(csv, "ccurve") != 1 or svg_count(csv, "cpt") != 2:
        errs.append("compression curve: one curve and two example points")
    m = re.search(r'class="ccurve" points="([^"]+)"', csv)
    pts = [tuple(map(float, p.split(","))) for p in m.group(1).split()]
    px0, py0 = 110, 30
    want = [(px0 + (-40 + 40) * COMP_PX, py0 + 40 * COMP_PX), (px0 + 20 * COMP_PX, py0 + 20 * COMP_PX), (px0 + 40 * COMP_PX, py0 + 15 * COMP_PX)]
    if [(round(a, 1), round(b, 1)) for a, b in pts] != [(round(a, 1), round(b, 1)) for a, b in want]:
        errs.append(f"compression curve points {pts}, expected {want}")
    chs = D.body_svg(chain_body("recount chain"))
    if svg_count(chs, "box") != 7:
        errs.append("signal path: seven boxes")
    # ---- labels set in Source Sans must fit their room
    SS_LABELS.clear()
    for fn in list(DRAWINGS.values()) + list(PAGE_DRAWINGS.values()):
        fn()
    for d, t, s, r in SS_LABELS:
        if D.text_w(t, s, "ss") > r:
            errs.append(f"{d}: label '{t}' at {s} is {D.text_w(t, s, 'ss'):.0f} wide, room {r:.0f}")
    # ---- art
    hero = os.path.join(HERE, "art", "hero.png")
    if not os.path.exists(hero):
        errs.append("art/hero.png missing")
    else:
        x0, y0, x1, y1 = alpha_bbox(hero)
        if x0 - HX < 38 or y0 - HY < 38 or HX + HW - x1 < 38 or HY + HH - y1 < 38:
            errs.append(f"hero: drawn area {(x0, y0, x1, y1)} is not inside the viewBox with 38+ units of padding")
    for nm, txt in (("TITLE", TITLE), ("LISTING_TITLE", LISTING_TITLE)):
        if re.search(r"black history|february|valentine|winter|mlk|christmas|halloween", txt, re.I):
            errs.append(f"{nm} must not carry a seasonal word")
    if len(LISTING_TITLE) > 80 or "Logic Pro" not in LISTING_TITLE[:30]:
        errs.append("listing title: at most 80 characters, Logic Pro in the first 30")
    return errs


def count_claim_errors(texts):
    """Every stated number of bars equals the plan's 8 (the section is 'at least 8 bars'); every stated count of octaves is 10 or the practice answers."""
    errs = []
    for label, t in texts:
        for m in re.finditer(r"(?<![\d.–])\b(\d+) bars\b", t):
            if int(m.group(1)) != 8:
                errs.append(f"{label}: '{m.group(0)}' is not a bar count from the plan (8)")
        for m in re.finditer(r"(?<![\d.])(\d+) octaves", t):
            if int(m.group(1)) not in (4, 10):
                errs.append(f"{label}: '{m.group(0)}' is not an octave count from the plan (4 or 10)")
        for m in re.finditer(r"(\d+)-minute", t):
            if int(m.group(1)) != PERIOD:
                errs.append(f"{label}: '{m.group(0)}' is not the period length ({PERIOD})")
    return errs


def verify_outputs(flat, stext, notes):
    errs = []
    alldeck = " ".join(stext + notes)
    txt = " ".join(flat)
    if "No audio" not in notes[0]:
        errs.append("deck slide 1 notes must say 'No audio'")
    for need in ("No audio, recordings, lyrics, notation, presets", "invented plan on paper", "Channel EQ", "Compressor", "ChromaVerb", "aux channel strip", "Before", "After", "gain reduction", "threshold", "ratio",
                 "0 dBFS", "50-minute", "if your version", "Analyzer", "high-pass", "Option-click", "Loudness Meter", "Level Meter", "automation", "starting idea", "Mixer", "Solo", "headroom", "match the loudness"):
        if need.lower() not in txt.lower().replace("- ", "-"):
            errs.append(f"PDF must say: '{need}'")
    if "What changed" in txt or "Kept as I wrote it" in txt or "my project menu" in txt or "my Digital Music Production" in txt:
        errs.append("ORIGINAL kit: no wording about changes to an owner's sheet")
    if GRADES_TEXT != "9–12" or "Grades 9–12" not in txt:
        errs.append("PDF: 'Grades 9–12'")
    for w in ("colour", "favour", "centre", "licence", "grey", "metre", "organis", "recognis", "practise", "analyse", "whilst", "crotchet", "quaver", "initialis"):
        if w in txt.lower().replace("greyscale", ""):
            errs.append(f"US spelling: '{w}' in the PDF")
    if re.search(r"\b(QA|inspector|gen\.py|--check)\b", txt + " " + alldeck):
        errs.append("internal QA wording in buyer-facing text")
    if re.search(r"\bAI\b|artificial intelligence|AI tools|AI-generated", txt + " " + alldeck):
        errs.append("no AI-disclosure line or AI wording anywhere")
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
    # ---- pacing: every class's minutes are printed and add up
    rp = raw("pacing")
    need_all(rp, "pacing page", ("Minutes in a 50-minute period", "Reflection (page"))
    if rp.count("50 min") < 3:
        errs.append("pacing page: each class's total (50 min) must be printed")
    for c in (1, 2, 3):
        for t_, m_ in MINUTES[c]:
            if f"{t_} ({m_} min)" not in rp:
                errs.append(f"pacing page: '{t_} ({m_} min)' is not printed")
    # ---- listen, balance
    need_all(raw("listen"), "listen page", ("Step 1: listen and plan", "Before listening checklist", "My mix plan", "Check my start", "Every track has a job"))
    need_all(raw("balance"), "balance page", ("Step 2: balance and pan", "My balance log", "Option-click", "Pan ideas to try", "Check my balance and pan", "Volume fader and level meter", "A sample plan: a starting idea, not a rule",
                                              "HARD LEFT", "HARD RIGHT", "CENTER"))
    # ---- eq page
    re_ = raw("eq")
    for nm, lo, hi in WANT_BANDS:
        if f"{nm} {band_text(lo, hi)}" not in re_ and f"{nm} {lo:,}–{hi:,} Hz" not in re_:
            errs.append(f"EQ page: band '{nm} {band_text(lo, hi)}' is not printed")
    need_all(re_, "EQ page", ("Step 3: shape with Channel EQ", "Answers: 1. 4 (100, 200, 400, 800, 1,600). 2. 1,000 Hz. 3. PRESENCE. 4. About 10 (9.97).", "My EQ log", "Check my EQ", "20,000 Hz is about 10 octaves", "high-pass filter"))
    # ---- compressor page
    rc = raw("comp")
    for r in RATIOS:
        row = f"{r}:1 12 dB {WANT_RATIO[r][0]} dB {WANT_RATIO[r][1]} dB"
        if row not in rc:
            errs.append(f"compressor page: row '{row}' is not printed")
    for i, (o, g) in WANT_INPUT.items():
        row = f"{db(i)} dB {o} dB {g} dB"
        if row not in rc:
            errs.append(f"compressor page: row '{row}' is not printed")
    need_all(rc, "compressor page", ("Step 4: control with Compressor", WANT_TRY, "gain reduction = input − output", "THRESHOLD", "RATIO 4:1", "9 dB gain reduction", "12 ÷ 4 = 3 dB over", "−8 − (−17) = 9 dB", "My compressor log", "Check my compressor"))
    # ---- fix-it page
    rf = raw("fix")
    for a, b, c, d in FIX_ROWS:
        if a.lower() not in rf.lower():
            errs.append(f"fix-it page: row '{a}' is not printed")
    need_all(rf, "fix-it page", ("hear it, name it, fix it", "My fix-it log", "Check my fixes"))
    # ---- space and export pages
    need_all(raw("space"), "space page", ("Step 5: add space with ChromaVerb", "Set up a send", "ChromaVerb, Main view", "Decay", "Distance", "My space log", "INSERTS", "Check my space"))
    need_all(raw("export"), "export page", ("Step 6: set the level and bounce", "Step 7: compare, listen & present", "Self listening checklist", "Peer listening checklist", "Compare fairly", "Command-B", "0 dBFS", "Bounce the After"))
    # ---- the worked example prints its numbers
    rx = raw("example")
    need_all(rx, "worked example", ("12 ÷ 4 = 3", "−20 + 3 = −17 dB", "−8 − (−17) = 9 dB", "an invented plan on paper", "no way to tell whether the song got better", "0 dB of gain reduction"))
    up = open(os.path.join(HERE, "UPLOAD.md"), encoding="utf8").read()
    errs += step_ref_errors(up, "UPLOAD.md")
    errs += count_claim_errors([("UPLOAD.md", up)])
    if "Grades 9-12" not in up or "`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade`" not in up:
        errs.append("UPLOAD.md: grades 9-12 in the description and section 3")
    if "no audio" not in up.lower() or "Open questions" not in up or "Sources" not in up:
        errs.append("UPLOAD.md: must say no audio is included, list the sources and the open questions")
    if re.search(r"\bAI\b", up) or "AI tools" in up:
        errs.append("UPLOAD.md: no AI-disclosure line")
    for closing in ("Part of the Hudson Beat Logic Pro project series", "Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this", "Follow the Hudson Beat store for new music resources every week"):
        if closing not in up:
            errs.append(f"UPLOAD.md: closing line missing: {closing}")
    m = re.search(r"= 1 cover \+ (\d+) teacher \+ (\d+) student \+ 1 terms page", up)
    if not m or 2 + int(m.group(1)) + int(m.group(2)) != len(PLAN) + 0:
        errs.append("UPLOAD.md: teacher and student page counts must match the plan")
    m3 = re.search(r"plus (\d+) slides = (\d+) for TpT", up)
    if not m3 or int(m3.group(1)) != len(SLIDES) or int(m3.group(2)) != len(PLAN) + len(SLIDES):
        errs.append("UPLOAD.md: slides and the total for TpT must match the deck and the PDF")
    for t in TAGS:
        if t not in up:
            errs.append(f"UPLOAD.md: tag {t} missing")
    for c in range(1, CLASSES + 1):
        if f"Class {c}:" not in up:
            errs.append(f"UPLOAD.md: the class list must name Class {c}")
    for banned in ["Billie", "Beatles", "Disney", "Radiohead", "Billboard", "Bensound"]:
        if banned in alldeck or banned in txt:
            errs.append(f"must not name artists, albums, songs, sites, services or other brands ({banned})")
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
    # ---- the RATIO label must clear the plot's axis lines and gridlines (all inside the plot rectangle) by 8 px at 250 dpi, at the smallest the drawing is ever shown
    for nm_ in ("comp page", "comp deck"):
        COMP_GEOM.pop(nm_, None)
    comp_body("comp page")
    comp_body("comp deck", deck=True)
    for nm_, min_in in (("comp page", 2.6), ("comp deck", 5.0)):         # drawing widths on the page (about 3.7 in) and on the slide (about 7 in), rounded down
        g = COMP_GEOM[nm_]
        gap_units = g["ratio_x"] - g["plot"][2]
        gap_px = gap_units * (min_in / g["W"]) * 250
        if gap_px < 8:
            errs.append(f"{nm_}: the RATIO label is {gap_px:.1f} px (at 250 dpi) from the plot's right axis line, needs 8 px or more")
        if g["ratio_x"] + g["ratio_w"] > g["W"] - 16:
            errs.append(f"{nm_}: the RATIO label runs off the drawing")
    # ---- deck diagram labels must be readable when projected: every text in a deck drawing, at its size on the slide, is at least 17.5 pt
    for i, s in enumerate(prs.slides, start=1):
        if SLIDES[i - 1][1] != "pic":
            continue
        key = SLIDES[i - 1][3]
        svg = D.body_svg(DRAWINGS[key]())
        vw = float(re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).group(1))
        sizes = [float(x) for x in re.findall(r'font-size="([\d.]+)"', svg)]
        pic_w = max(sh.width for sh in s.shapes if sh.shape_type == 13) / 914400
        pt = min(sizes) * pic_w / vw * 72
        if pt < 17.5:
            errs.append(f"deck slide {i}: the smallest diagram label is {pt:.1f} pt on the slide (needs 17.5 pt or more)")
    # ---- the title slide: a true strap, and the badge claim in UPLOAD.md is literally true (every slide after the title slide has a Class badge; the title slide has none)
    strap = " ".join(sh.text_frame.text for sh in prs.slides[0].shapes if sh.has_text_frame and abs(sh.top / 914400 - 6.68) < 0.01)
    if f"CLASSES 1–{CLASSES}" not in strap.upper() or re.search(r"CLASS 1\b", strap.upper()):
        errs.append(f"deck slide 1: the strap must say Classes 1–{CLASSES} and not Class 1 ('{strap}')")
    if [sh for sh in prs.slides[0].shapes if sh.has_text_frame and abs(sh.left / 914400 - 11.18) < 0.01 and abs(sh.top / 914400 - 0.3) < 0.01]:
        errs.append("deck slide 1 must not carry a class badge (UPLOAD.md says every slide after the title slide has one)")
    if "Class badge on every slide after the title slide" not in open(D.files()["upload"], encoding="utf-8").read():
        errs.append("UPLOAD.md: the badge claim must say every slide after the title slide")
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
    # no stale cached rasters: every page shot and slide shot in build/ is newer than the PDF it was cut from
    for key, _, _ in SHOTS1:
        sp_ = os.path.join(D.build_dir(), f"{key}.png")
        if not os.path.exists(sp_) or os.path.getmtime(sp_) < os.path.getmtime(F_["pdf"]) - 5:
            errs.append(f"build/{key}.png is stale (older than the PDF)")
    for s_ in SHOTS2:
        sp_ = os.path.join(D.build_dir(), f"slide{s_}.png")
        if not os.path.exists(sp_) or os.path.getmtime(sp_) < os.path.getmtime(F_["deck_pdf"]) - 5:
            errs.append(f"build/slide{s_}.png is stale (older than the deck PDF)")
    return errs


def check_summary():
    return ("the compressor arithmetic (output = threshold + (input − threshold) ÷ ratio above the threshold; gain reduction = input − output) for the model −20 dB, 4:1, −8 dB peak (−17 dB, 9 dB) as exact fractions, an independent float method and hand-typed values, "
            "in the ratio table (2:1, 3:1, 4:1, 8:1), the input table (six inputs) and the three try-it answers; the frequency map (six bands that touch, 20 Hz to 20 kHz = 9.97 octaves, equal octaves on the log axis, ten octave ticks) and its practice answers; "
            "the stereo plan (seven tracks, three at the center); the channel strip, stereo picture, frequency map, compression curve and signal path recounted from the data; every class's minutes add up to the 50-minute period and name only slides in that class; "
            "'Step N' references, page references and class badges agree with the plan; every drawing renders alone on a transparent ground with no ink at its edges; the hero is the pre-made art whole inside its viewBox; "
            "footer gap and dark-box padding on pages and slides; edges of cover.png and previews clear; page shots newer than their PDFs; no audio, lyrics, existing tune, artist or brand name, or student work; only features of Logic Pro are named and version-specific "
            "controls are hedged; no AI wording; grades 9-12; tags and subjects are not headings; no 'what changed' page (ORIGINAL); outputs newer than gen.py.")


def write_upload():
    np_, ns = len(PLAN), len(SLIDES)
    n_teacher = (PLAN.index("example") + 1) - 1
    n_student = (PLAN.index("reflect") + 1) - (PLAN.index("listen") + 1) + 1
    assert 2 + n_teacher + n_student == np_, "page-count list must total the PDF"
    nt = len(LISTING_TITLE)
    desc = (f"{DESC_START} students take a song they made earlier and mix it in Logic Pro, with a Before and an After to compare. They bounce the section as it is (Before), balance the volume faders and pan the tracks, "
            f"shape tone with Channel EQ using a frequency map, even out a track with Compressor and read its gain reduction meter, add space with ChromaVerb on an aux channel strip, keep the output below 0 dBFS, "
            f"bounce the After, and compare the two with a listening checklist and a classmate's checklist. Every setting is a starting idea, never one correct answer, so students learn to listen and decide.\n\n"
            f"The numbers are worked out, not guessed: a compression curve and two tables show how threshold and ratio give the output level and the gain reduction (a -8 dB peak over a -20 dB threshold at 4:1 comes out at -17 dB, 9 dB of gain reduction), "
            f"and a frequency map from 20 Hz to 20,000 Hz marks about 10 octaves and six bands. A fix-it table turns what students hear (muddy, harsh, buried, spiky, dry) into something to try. "
            f"The project takes {CLASSES} class periods (the pacing guide gives the minutes for 50-minute periods and also shows two and four) and is an original Hudson Beat project; the steps are written for Logic Pro, while the ideas (balance, pan, EQ, compression, reverb) carry over to GarageBand and other music software.\n\n"
            f"WHAT'S INCLUDED (ZIP: {np_}-page PDF = 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page, plus {ns}-slide intro deck as .pptx and PDF)\n"
            f"• Teacher pages: how to use, project overview, setup, a {CLASSES}-class pacing guide with minutes and the deck slides for each class, two pages of teacher notes (struggles, variations, resources, grading), a Logic quick reference and a worked example with a mix log and the compressor numbers ({n_teacher} pages)\n"
            f"• Student pages: a listen page (Before checklist and mix plan), a balance page (a drawn channel strip, a stereo-picture diagram and a balance log), an EQ page (the frequency map, band table, octave practice and an EQ log), "
            f"a compressor page (the compression curve, two worked tables, try-it questions and a log), a fix-it page (nine symptoms with a likely reason and a first thing to try), a space page (the signal path, sends, aux and ChromaVerb), "
            f"an export page (level check, bounce, matched-loudness comparison, self and peer listening checklists), the 3-page project sheet, the /{RUBRIC_TOTAL} rubric, a vocabulary page, a feedback planner and a reflection page ({n_student} pages)\n"
            f"• Teacher-presented intro deck, {ns} slides with speaker notes on every slide: a think-and-share, what a mix is, the Before bounce, the channel strip, balance, pan, the frequency map, Channel EQ, Compressor, the fix-it table, sends and ChromaVerb, the output level and the rubric\n\n"
            f"THE THREE CLASS PERIODS\n"
            f"• Class 1: listen, bounce the Before, balance and pan\n"
            f"• Class 2: Channel EQ, Compressor and the fix-it table\n"
            f"• Class 3: ChromaVerb, set the level, bounce the After, compare, present and reflect\n\n"
            f"WHAT STUDENTS LEARN\n"
            f"• Balance and pan: faders, the stereo picture, solo and mute\n"
            f"• Tone: frequency, octaves, bands, Channel EQ and the high-pass filter\n"
            f"• Level: threshold, ratio, gain reduction and headroom below 0 dBFS\n"
            f"• Space: sends, an aux channel strip and ChromaVerb\n"
            f"• Judging a mix: comparing a Before with an After at the same loudness\n\n"
            f"GOOD TO KNOW\n"
            f"• There is no audio in this resource, no lyrics, no existing music, no presets and no student work. Students mix a song of their own; a student without one can build a short section from Logic's own loops. No artist, band or brand is named\n"
            f"• Requires Logic Pro on a Mac; nobody has to read notation. Channel EQ, Compressor and ChromaVerb come with Logic Pro. Where a control may differ between versions, the pages say \"if your version has it\" and describe controls generically\n"
            f"• Rubric: 5 categories scored 1-5, /{RUBRIC_TOTAL}; the final grade is the average of the student's and the teacher's score\n"
            f"• Grades 9-12; music technology or music production classes; evergreen, any time of year\n"
            f"• The deck uses the free Oswald and Source Sans 3 fonts (built into Google Slides); install them for PowerPoint or Keynote, or present the PDF copy, which shows the intended look\n"
            f"• Every student page prints well in black and white\n\n"
            f"Logic Pro is a product of Apple Inc., named only to describe compatibility. This resource is not affiliated with Apple.\n\n"
            f"Part of the Hudson Beat Logic Pro project series\n"
            f"Please leave a rating: you earn TpT credits for feedback, and it helps other teachers find this\n"
            f"Follow the Hudson Beat store for new music resources every week")
    md = f"""# UPLOAD: Mixing Basics, original Logic Pro project (TpT 182)

These fields follow the order of TpT's "Add a resource" form. `tools/tpt.js publish` reads the title and description from the code blocks under 1 and 2, and everything else from `tpt.json`. This file is written by `gen.py`; edit the text there.

**Files to attach**
- Resource (digital download): `{SLUG}.zip`. It holds three files in a folder "{ZIP_DIR}":
  - `{SLUG}.pdf`: the teacher and student resource, {np_} pages, US Letter portrait.
  - `{SLUG}-intro-deck.pptx`: the teacher-presented intro deck, {ns} slides (16:9), speaker notes and a Class badge on every slide after the title slide (the three-classes slide carries "Classes 1-3"; the title slide has no badge).
  - `{SLUG}-intro-deck.pdf`: a PDF copy of the deck, {ns} pages.
- Thumbnails, in this order: `cover.png`, `preview-1.png`, `preview-2.png`, `preview-3.png` (all 2000 × 2000).
- Preview file: `{SLUG}-PREVIEW.pdf`, 4 watermarked pages.

TpT takes one product file, so the PDF, the .pptx and the deck PDF go up together as the ZIP (`files.product` in tpt.json; `zip_contents` lists what is inside). **No audio, video, lyrics, existing tunes, recordings, presets, screenshots, student work or Logic sessions are in the ZIP.**

**Page count, adding up to the PDF:** 1 cover + {n_teacher} teacher + {n_student} student + 1 terms page = {np_} pages; plus {ns} slides = {np_ + ns} for TpT's "Number of pages or slides".

## 1. Title

```
{LISTING_TITLE}
```
({nt} characters; the limit is 80.) "Logic Pro" opens the title (METADATA-GUIDE: in the first 30 characters). No season word: the product is evergreen. The plain search phrases are "mixing", "Channel EQ", "Compressor" and "before and after".

## 2. Description

```
{desc}
```

## 3. Grades

9th, 10th, 11th, 12th (`9th-grade`, `10th-grade`, `11th-grade`, `12th-grade` in tpt.json), as tpt/METADATA-GUIDE.md prescribes for every music-production item.

## 4. Subjects and tags

- Subjects in tpt.json: {"; ".join(SUBJECTS)} (both are in `tpt/SUBJECT-OPTIONS.json` and neither is a heading)
- Tags in tpt.json: {", ".join(TAGS)} (exact entries of `tpt/TAG-OPTIONS.json`, checked with `tools/tpt-validate.py`; the limit is 6). No season or holiday tag: the product is evergreen.
- Formats: PDF (add PowerPoint or ZIP if TpT offers it)
- Answer key: left out of tpt.json (there is none; the worked example is a model, and the try-it answers sit on the pages)

## 5. Resource type

- Projects
- Unit Plans
- PowerPoint Presentations

## 6. Standards (optional)

National Core Arts Standards, Music (Music Technology, high school): MU:Cr2.1, MU:Cr3.1, MU:Pr6.1, MU:Re7.2. Tag only if it matches how the teacher uses it.

## 7. Price

**${PRICE}** (paid), multiple-license price ${PRICE}, as the queue set it ("weekly Logic Pro units", $8, evergreen), for a kit with {np_} pages + {ns} slides, a compression curve with worked tables, a frequency map and a fix-it table. Build date 28 Dec 2026.

## 8. Free or paid / free preview pages

Paid. Preview PDF (4 watermarked pages): the {CLASSES}-class pacing guide, the balance page, the compressor page and the fix-it page. "Number of pages or slides" is {np_ + ns} ({np_} pages + {ns} slides).

## 9. Before you click publish

- [ ] **Needs QA approval first.** This is a new kit (not yet on TpT); the Manager releases it only after a QA `**Verdict: APPROVED**`. No season rule: evergreen.
- [ ] Cover and previews show "HUDSON BEAT" in type; PDF footers read "© 2026 Brian Lotze · Hudson Beat · For single-classroom use".
- [ ] No school name, logo, student names or work, audio, video, lyrics, recording or Logic session anywhere (`gen.py --check` scans every output and every file in this folder).
- [ ] **No copyrighted music, no brand or product names beyond Logic's own tools.** The kit names only Logic Pro and its own Channel EQ, Compressor and ChromaVerb, as compatibility words. No artist, band, song or plug-in maker is named.
- [ ] **Art.** The cover, the deck and the PDF cover use the pre-made four-fader mixer drawing (`tpt/_art/next/mixing-basics-in-logic-pro/hero.png`, copied unchanged to `art/hero.png`, cropped to its drawn area; logged in `tpt/_art/USAGE.md`). It is a drawn device (four faders, four knobs), checked against the pictured hardware idea, with no text. The other drawings are made in code (channel strip, stereo picture, frequency map, compression curve, signal path): no people, animals or instruments.
- [ ] **Accent colour.** Leaf green (#2A8530): none of the covers 169-181 is green, and 148 (the previous Logic cover) is blue.
- [ ] **Numbers checked (all recomputed in `gen.py --check`).** Output = threshold + (input - threshold) / ratio above the threshold; gain reduction = input - output. The model: -20 dB threshold, 4:1, a -8 dB peak (12 dB over) comes out at -17 dB, 9 dB of gain reduction. 20 Hz to 20,000 Hz is 9.97 octaves (about 10). Every class's minutes add up to 50.
- [ ] **Original project.** Built with `ORIGINAL = True` in `tpt/_dmp2_common/dmp2.py`: no "what changed" page and no disclosure line. The reflection page is the shared Reflection element, scored in the rubric's "Listening & Reflection" row. `dmp2.py` is unchanged.
- [ ] **Sources (Logic Pro features, each checked against Apple's Logic Pro User Guide).** Listed in full, with the page consulted, in `SOURCES.md`.
- [ ] **Open questions for the owner:** (1) **Versions.** Compressor circuit types, the Channel EQ Analyzer and the Mixer key command differ between versions; the pages hedge with "if your version has it". QA should confirm on a Mac with current Logic. (2) **Starting ranges.** The ratio, gain reduction, headroom (-6 to -3 dBFS) and "a few dB" ranges are framed as starting points, not rules. (3) **Price.** $8.00 as the queue set it.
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


# the title slide's strap said "CLASS 1" although the deck covers all the classes, and the picture slides' drawings were too small to read when projected.
# Applied after the shared builder runs (the shared builder stays untouched): a true strap, and each drawing at the biggest size its space allows,
# with its two side points moved down to a single row under it.
DECK_STRAP_TEXT = f"Logic Pro project · Classes 1–{CLASSES} · Teacher intro deck"
PIC_MAX_H = 4.12          # inches: drawing top at 1.98 in, so its bottom is at 6.10 in at most
SIDE_Y = 6.2              # inches: top of the single row of side points under a drawing (22 pt text, 0.5 in tall, ends 6.7 in, clear of the footer rule at 7.0 in)
_build_deck_prev = D.build_deck


def _build_deck_big_art(img):
    _build_deck_prev(img)
    from pptx import Presentation
    from pptx.util import Inches
    path = D.P(f"{SLUG}-intro-deck.pptx")
    prs = Presentation(path)
    for i, s in enumerate(prs.slides, start=1):
        kind = SLIDES[i - 1][1]
        if kind == "title":
            hit = [sh for sh in s.shapes if sh.has_text_frame and abs(sh.top / 914400 - 6.68) < 0.01]
            assert len(hit) == 1, "title strap not found"
            hit[0].text_frame.paragraphs[0].runs[0].text = DECK_STRAP_TEXT.upper()
        if kind != "pic":
            continue
        pics = [sh for sh in s.shapes if sh.shape_type == 13 and abs(sh.top / 914400 - 1.98) < 0.01]
        assert len(pics) == 1, f"slide {i}: drawing not found"
        pic = pics[0]
        ar = pic.width / pic.height
        w = min(12.13, PIC_MAX_H * ar)
        pic.width, pic.height = Inches(w), Inches(w / ar)
        pic.left = Inches(0.6 + (12.13 - w) / 2)
        side = [sh for sh in s.shapes if sh is not pic and 5.0 < sh.top / 914400 < 6.9 and sh.top / 914400 + sh.height / 914400 < 7.0 + 0.4
                and (sh.has_text_frame and sh.text_frame.text.strip() or sh.shape_type == 1)]
        row_top = min(sh.top for sh in side if sh.has_text_frame and sh.text_frame.text.strip())
        for sh in side:
            sh.top = sh.top + (Inches(SIDE_Y) - row_top)
    prs.save(path)


D.build_deck = _build_deck_big_art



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
        f'<div style="position:absolute;left:44px;right:44px;top:556px;height:362px;background:{ACCENT};border-radius:18px"></div>'
        # the hero art, whole, overlapping the block's top edge
        f'<div style="position:absolute;left:60px;top:96px;width:{s["art"]}px">{D.body_svg(hero_body())}</div>'
        # a real page, slightly rotated, fully on the white ground
        f'<div class="shot" style="position:absolute;left:668px;top:78px;width:250px;transform:rotate(3deg);box-shadow:5px 5px 0 rgba(0,0,0,.35)"><img src="eq.png"></div>'
        # two callout ribbons, clear of the page above and at least 40 px clear of the title block below
        f'<div class="rib" style="right:52px;top:420px;font-size:28px;transform:rotate(-3deg)">{len(SLIDES)}-slide deck included</div>'
        f'<div class="rib" style="right:52px;top:470px;font-size:28px;background:{ACCENT};border:3px solid #000;transform:rotate(-3deg)">{CLASSES} class periods</div>'
        # the title block, white on the colour block
        f'<div style="position:absolute;left:44px;right:44px;top:568px;text-align:center;color:#fff">'
        f'<div class="hd" style="font-size:{s["a"]}px">{COVER_A}</div>'
        + "".join(f'<div class="hd" style="font-size:{s["b"]}px;margin-top:2px">{escape(x)}</div>' for x in SQ_B_LINES) +
        f'<div style="font-family:Oswald;font-weight:500;letter-spacing:.2em;font-size:19px;margin-top:14px;text-transform:uppercase">Hudson Beat <span style="opacity:.7">·</span> Logic Pro project series</div></div>')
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
    steps = [("1", "Balance and pan", "balance.png", "The channel strip and the stereo picture"),
             ("2", "Shape and control", "eq.png", "The frequency map and Channel EQ"),
             ("3", "Compress and add space", "comp.png", "The numbers worked out, then ChromaVerb")]
    cols = ""
    for i, (n, t, img, cap) in enumerate(steps):
        x = 30 + i * 322
        cols += (f'<div style="position:absolute;left:{x}px;top:252px;width:298px">'
                 f'<div style="display:flex;gap:12px;align-items:center;height:84px"><div class="stepn">{n}</div><div class="hd" style="font-size:27px;text-align:left;white-space:normal;line-height:1.02">{t}</div></div>'
                 f'<div class="shot" style="margin-top:20px;margin-right:10px"><img src="{img}"><div class="swm" style="font-size:40px">PREVIEW</div></div>'
                 f'<div class="sub" style="font-size:27px;margin-top:24px;line-height:1.15;white-space:normal;font-weight:400">{cap}</div></div>')
    call = (f'<div style="position:absolute;left:44px;right:44px;top:830px;background:{ACCENT};border:3px solid #000;border-radius:14px;color:#fff;text-align:center;padding:10px 0 12px">'
            f'<div class="hd" style="font-size:34px">Also: fix-it table, ChromaVerb and {len(SLIDES)} slides</div></div>')
    inner = f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center">{D.sq_head(2)}</div>' + cols + call
    return _sq2(inner, SQ_BANDS[2])


def preview2_3(imgs):
    """Thumbnail 4: what is included: three pages side by side, each whole, and a deck slide with the list."""
    items = ("Compression curve, worked tables", "Frequency map, octave practice", f"{len(SLIDES)}-slide intro deck, .pptx + PDF", "No audio files")
    lst = "".join(f'<div style="margin-bottom:14px;display:flex;gap:12px"><span style="color:{ACCENT}">■</span><span>{t}</span></div>' for t in items)
    pages = ("tn1", "Teacher notes"), ("example", "Worked example"), ("rubric", "Rubric")
    row = "".join(_shot(f"{k}.png", f"left:{44 + i * 316}px;top:224px;width:286px", 44) +
                  f'<div class="hd" style="position:absolute;left:{44 + i * 316}px;top:614px;width:286px;font-size:24px;text-align:center">{lbl}</div>' for i, (k, lbl) in enumerate(pages))
    inner = (f'<div style="position:absolute;left:0;right:0;top:56px;text-align:center">{D.sq_head(3)}</div>' + row
             + _shot("slide13.png", "left:44px;top:672px;width:400px", 44)
             + f'<div style="position:absolute;left:482px;top:676px;width:480px;font-family:Oswald;font-weight:500;text-transform:uppercase;font-size:25px;line-height:1.12;letter-spacing:.03em">{lst}</div>')
    return _sq2(inner, SQ_BANDS[3])


D.cover_square, D.preview_square_1, D.preview_square_2, D.preview_square_3 = cover2, preview2_1, preview2_2, preview2_3


if __name__ == "__main__":
    if "--check" not in sys.argv:
        write_upload()
        D.deck_art = deck_art_transparent
    D.main(sys.modules[__name__])

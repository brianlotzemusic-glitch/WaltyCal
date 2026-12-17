# SOURCES: Music Sub Plans for the Non-Music Sub, Grades 1-2 (TpT 147)

Every idea, term and fact in the product, and where it can be checked. All text, questions, worksheets, patterns and numbers are original; the ideas are
basic music-education concepts stated in the builder's own words. No song, lyric, score or recording is quoted or used. Checked from general knowledge of
standard references; none was fetched during the build (no network use), so the QA agent should confirm the items marked CONFIRM.

## Day 1: Beat Buddies (steady beat)
- Steady beat (an even, repeating pulse that does not speed up or slow down) and patting or marching to it: standard early-childhood and elementary music teaching; any elementary music methods text, e.g. Feierabend, *First Steps in Music*; Grove Music Online, "Beat" and "Pulse".
- A clock's tick as a picture of a steady pulse: an everyday comparison, no figure or date is claimed. The script says to use the second hand of a clock "if it ticks" and gives a fallback (say "tick" at a calm walking pace), so no tempo number is stated.
- "Your heart has a beat too": an everyday fact (the heartbeat can be felt at rest); no rate or health claim is made. Source: any children's anatomy text; U.S. National Library of Medicine, MedlinePlus, "Pulse".
- Counting dots, "every second/fourth dot" and addition sums (2+2, 3+1, 4+3, 5+3, 6+2): original arithmetic, computed in gen.py.

## Day 2: Long and Short (ta, ti-ti, ta-a)
- Rhythm syllables "ta" (one beat), "ti-ti" (two even sounds in one beat) and "ta-a" (two beats): in common use in elementary music classes in the Kodály-inspired tradition. Sources: Zoltán Kodály (1882-1967) and the Kodály method as described in Grove Music Online, "Kodály, Zoltán"; Choksy, *The Kodály Method* (Prentice Hall). The syllables are used as plain words here; no method trademark or lesson is copied. CONFIRM spelling "ti-ti" and "ta-a" against the Choksy text.
- Stick notation (a stem for each sound, a beam joining two stems for ti-ti, an open head for a two-beat sound): the widely used simplified form of note values. Drawn in gen.py as SVG: ta = stem, ti-ti = two stems with one beam, ta-a = stem with an open head. Quarter note = 1 beat, two eighth notes = 1 beat, half note = 2 beats in 4/4: Grove Music Online, "Note values" / "Rhythm"; any music theory primer.
- Every drawn row is checked in gen.py to add up to its stated beats (4 in a full bar; 2, 3 and 4 for the "how many beats" rows).

## Day 3: High and Low (pitch)
- Pitch is how high or low a sound is: Grove Music Online, "Pitch"; any elementary music text. Examples used: a whistle, a squeak, a tweet and a ding are high; thunder, a rumble, a boom, a growl and a thud are low. These are the usual associations and are phrased as such; the key tells the teacher to accept a differing answer with a reason.
- A mouse squeak as a high sound and thunder as a low sound: everyday acoustic comparisons (small things tend to make high sounds, large things low); no animal or object is drawn.
- Up, down and same shapes of a sound (melodic contour): Grove Music Online, "Contour (melodic)". The ladders and lines are drawn in gen.py and classified by code.

## Day 4: Body Patterns
- Body percussion (pat, clap, tap): standard elementary music practice; e.g. Orff Schulwerk (Carl Orff and Gunild Keetman, *Musik für Kinder*, Schott, 1950-54) uses patschen (pat), clapping, snapping and stamping. Here only pat, clap and tap are used; stamping and snapping are left out so a sub's room stays quiet and easy to manage. Grove Music Online, "Orff, Carl".
- Pattern: a group of sounds or shapes that repeats: basic early mathematics and music vocabulary.
- The shapes (circle = pat, star = clap, triangle = tap) are an original key made for this resource.

## Day 5: Listening Walk
- Loud and soft (dynamics) and fast and slow (tempo) as qualities of sound: Grove Music Online, "Dynamics" and "Tempo"; any elementary music text. The words used are everyday ones; "dynamics" and "tempo" are not taught as terms.
- Listening walks and soundscape listening with young children: widely used classroom practice. R. Murray Schafer (Canadian composer, born 1933), *The Tuning of the World* (1977), is a source for the soundscape idea; the product does not name him.
- The listening-walk read-aloud is an original story with no real people, places or songs. The word lists (whisper, shout, thunder, fire siren, turtle crawling, race car and so on) are original and ordinary.

## Standards
- National Core Arts Standards, Music (2014, National Association for Music Education): MU:Cr1.1 (imagine and plan: ideas), MU:Pr4.2 (analyze the structure and the elements of music: rhythm, pitch) and MU:Re7.2 (analyze how the elements of music and expressive qualities support a response). The product says it "supports" these at the grades 1-2 level; no stronger claim is made.

## Art
- Cover art: library line art "metronome" (tpt/_art/library/metronome.png), copied to art/hero.png and logged in tpt/_art/USAGE.md. All notation, shapes, ladders, dots and worksheets are drawn in code. No real-world object is drawn on a page.
- Fonts: Oswald and Source Sans 3 (SIL Open Font License 1.1), in tpt/fonts.

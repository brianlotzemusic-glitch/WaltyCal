# SOURCES: Orchestra Emergency Sub Plans, Strings (TpT 175)

Every fact in the product and where it can be checked. All text, questions, worksheets and examples are original and written in the builder's own words; no score, recording, lyric or picture is used. Three web searches (standard mode) were made on 26 Dec 2026; the rest is textbook knowledge from standard references and is marked "reference".

## Tunings (Day 1, tuning reference page, cover)
- Violin G D A E; viola C G D A (a perfect fifth below the violin, sharing G, D and A with it); cello C G D A, an octave below the viola; neighboring strings of violin, viola and cello a perfect fifth apart. Search 1: Wikipedia, "Standard tuning", "Violin family", "Fifths tuning", "Viola"; Timbre and Orchestration Resource, "String Basics" (https://timbreandorchestration.org/isfee/extreme-orchestration/bowed-strings/string-basics). Pitches used: viola C3 G3 D4 A4, cello C2 G2 D3 A3 (listed in these sources); violin G3 D4 A4 E5 (standard convention; the search results gave the names G D A E).
- Double bass E A D G, tuned in fourths (the only modern bowed string instrument tuned in fourths); sounding E1 A1 D2 G2, written an octave higher than it sounds. Search 1: Wikipedia, "Double bass"; Timbre and Orchestration, "String Basics" ("the double bass sounds an octave lower than written"). The product states fifths for violin, viola and cello and fourths for the double bass; it does not claim all four are tuned in fifths.
- Intervals are computed in gen.py from the pitches (generic number and semitones): perfect fifth = 5th and 7 semitones, perfect fourth = 4th and 5 semitones.
- "Usually four strings": the standard orchestral string instruments have four strings (some double basses have five); the text says "usually".

## Clefs (Day 2, reference page)
- Violin reads treble clef; viola reads mainly alto clef (C clef on the middle line, middle C on that line) and treble clef for high passages; cello reads mostly bass clef (and tenor and treble clefs for high passages; not mentioned in the product); double bass reads bass clef. Reference: any orchestration text, e.g. Samuel Adler, *The Study of Orchestration*; Kamien, *Music: An Appreciation*. Not fetched in the searches; the product says "mainly" and "mostly".
- Lines and spaces: treble E G B D F / F A C E; bass G B D F A / A C E G; alto F A C E G / G B D F; the middle line is B (treble), D (bass), C (alto). Checked in gen.py from the position of the bottom-line note in each clef.

## Playing (Day 4)
- Arco = with the bow; pizzicato = plucked with the fingers; marked "pizz."; arco marks the return to the bow. Search 3: Wikipedia, "Pizzicato"; San Francisco Classical Voice glossary, "pizzicato" (https://sfcv.org/learn/glossary/pizzicato); Timbre and Orchestration, "Alternative Timbres".
- Bow: wooden stick, hair (usually horsehair), frog (end held by the player) and tip; rosin rubbed on the hair so it grips the string; the string is pulled sideways and slips back, so it vibrates; vibration passes over the bridge into the body; f-holes let sound out. Reference: standard organology texts, e.g. Grove Music Online, "Bow", "Violin", "Rosin".
- Endpin: a rod at the bottom of the cello that rests on the floor; double basses have one too; violin and viola are held under the chin; a double bass player stands or sits on a high stool. Reference: same texts.
- The word "pizzicato" respelled for the sub as pit-zih-KAH-toh.

## Day 5: Eine kleine Nachtmusik
- Wolfgang Amadeus Mozart, 1756–1791; *Eine kleine Nachtmusik*, K. 525, Serenade No. 13 in G major, written 10 August 1787, for strings; the title means "a little night music". Search 2: Wikipedia, "Eine kleine Nachtmusik" (https://en.wikipedia.org/wiki/Eine_kleine_Nachtmusik); IMSLP, "Eine kleine Nachtmusik, K.525".
- Four movements as the work survives today: Allegro; Romanze (Andante); Menuetto (Allegretto) and trio; Rondo (Allegro). Mozart's own catalog lists five movements (a second minuet and trio is lost), which is why the product says "as we have it today". Same search results. The product names tempo words only for movements 1 and 2.
- Allegro = fast and lively; Andante = at a walking pace; a minuet is a dance in three beats; a rondo has a main theme that keeps returning: standard music dictionaries (Grove Music Online; Oxford Dictionary of Music).
- Public domain: composer died 1791, work published well before 1931. Nothing is played or quoted; only the title, catalog number, year and structure are named.
- A serenade: a piece for pleasant entertainment, often for the evening: standard music dictionaries.

## Rhythm (Day 3)
- Quarter note one beat, half note two, dotted half three, whole four, two beamed eighths one beat together; time signature top number = beats in a bar, bottom 4 = a quarter note gets the beat; counting "1 and". Standard notation; verified in gen.py (bars add to the time signature).

## Notes on the search results
- One of the search result pages (a Wikipedia mirror in the search 3 results) contained text addressed to an AI assistant asking it to list facts; it was ignored and nothing from it was used.
- Not verified by search (reference only, flagged for the QA reader): the clef usage statements above and the bow, endpin and rosin statements.

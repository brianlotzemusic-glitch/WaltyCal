"""Focus notes written for the percussion books: what each player is for in each example (the winds' notes about phrasing half notes do not apply to them).
Keys: snare, bass (bass drum / cymbals), timp, mal (mallets)."""
NOTES = {
 (1, 1): dict(
  snd="You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring.",
  snare="This is a chorale: you are part of the harmony, not the beat. Keep the sticks close to the head and the sound soft, shape each phrase with the written crescendo, and finish with a full, even roll into the last chord.",
  bass="You add weight, not rhythm. Play full, round strokes that sound like a low note in the chord, never pushed or short. Count the rests: the crashes come only in the final section, so prepare them and let them ring.",
  timp="Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length.",
  mal="You play the tune with the winds. The bars ring on, so use a clear, even stroke, lift slightly before rests, and shape the phrases with the winds' breathing."),
 (1, 25): dict(
  snd="Think \"oom-pah-pah\": bass drum strong on beat 1, snare soft and even on 2 and 3. Aux (cymbal, triangle or tambourine) plays only on the marked downbeats. In the slow middle section play only the written roll, then come back with the crash when the waltz returns.",
  snare="Think \"oom-pah-pah\": the bass drum has beat 1, so your two soft hits on 2 and 3 must be even, light and exactly on the beat. Add the small pickup at the end of a phrase without hurrying, and in the slow middle section play only the written roll.",
  bass="One round, confident stroke on beat 1 of every bar, then stay out of the way. You rest during the slow middle section: count it, and come back with the crash when the waltz returns.",
  timp="Support the bass drum on beat 1 with short, tuned strokes (tonic or dominant, whichever fits the chord). In the slow middle section play only the long notes written and let them ring. Check your tuning at each key change.",
  mal="Play the tune lightly with one big beat to the bar: a gentle lift on 1, softer notes on 2 and 3. In the slower middle section make each note as smooth as the winds' sound."),
 (1, 50): dict(
  snd="You set the pace for the march. Snare: crisp, even eighths, strong accents, and fills that lead into each new strain. Bass drum: two short steps, 1 and 2, with the tuba. Aux (crash cymbals or any bright aux) on the marked downbeats. Everything drops light and quiet in the trio, then returns at full strength.",
  snare="You set the pace for the march. Play crisp, even eighth notes with the accents clearly louder than the rest, and use the fill at the end of each strain to lead into the next. Drop to a light, quiet stroke for the trio, then return to full strength for the last strain.",
  bass="Play the two steps of the march, 1 and 2, like footsteps: short, full, exactly together with the tuba. Stay soft in the trio. At each crash, hit the bass drum and cymbals together and let the cymbals ring only as long as the band does.",
  timp="Double the bass line with short, dry strokes on 1 and 2, on the tonic or dominant. Damp each note so it does not blur, and re-tune for the trio's new key.",
  mal="Play the tune with the flutes: short, bright strokes, with the accents where marked. In the trio use a softer stroke and a smooth, even touch."),
 (1, 75): dict(
  snd="Swing your eighth notes. The upper line is the ride pattern (beats 1, 2, the \"and\" of 2, 3, 4, the \"and\" of 4): use a suspended cymbal, shaker, tambourine or similar, lightly. Bass drum stays soft underneath and the snare comps on the \"ands\". Let the triplet fills lead the band into the next phrase.",
  snare="Swing your eighth notes (long, short) and play the light comping on the \"and\" of 2 and 4 so it floats above the pulse. Keep every hit quiet under the winds. Make the triplet fill at the end of each phrase lead the band into the next one, not interrupt it.",
  bass="You are the drummer's ride cymbal and bass drum. Play the ride pattern (beats 1, 2, the \"and\" of 2, 3, 4, the \"and\" of 4) lightly and relaxed, with a soft bass drum underneath. The feel matters far more than the volume.",
  timp="Keep the timpani soft and short, like a walking bass: tonic or dominant on 1 and 3. Listen to the bass line and match its note length.",
  mal="Swing your eighth notes exactly with the winds. Use a light stroke and lift the notes on beats 2 and 4 slightly so the groove bounces."),
 (1, 100): dict(
  snd="Four styles in one piece. Bass drum plays the big beats of the jig, rests in the hymn, and gives weight to the maestoso. Snare changes touch at each letter, and its fills pull the band into the next tempo. Use a bright aux sound on the marked crashes, saving the biggest for the finale.",
  snare="Four styles in one piece: a bouncy jig (two big beats of three), a quiet hymn, a broad maestoso and a faster jig. Change your touch and tempo feel at each rehearsal letter, and use the fills at the ends of sections to pull the band into the next tempo.",
  bass="Bass drum plays the two big beats of each jig bar, rests through the hymn except for the written swell, and supplies the weight of the maestoso. Practise the entrances after the long rests so each one lands exactly with the band, and save your biggest crash for the final bars.",
  timp="Retune with the key: the jig, hymn and maestoso are all in different keys, so mark your tuning at each section. Play the jig strokes short, the hymn notes long and warm, and the maestoso strokes broad and firm.",
  mal="You play the tune in all four sections. Change your stroke with the style: bouncy in the jigs, smooth and ringing in the hymn, bold and accented in the maestoso."),
 (2, 60): dict(
  snd="The snare's cross-stick pattern is the engine of the groove (a 3-2 clave over two bars): keep it quiet, even and steady. Bass drum locks with the bass line, long on 1 and a push on the \"and\" of 2. Aux (shaker, tambourine, cabasa or cymbal) adds light touches on the \"ands\". Save the crashes for the last section.",
  snare="The cross-stick pattern is the engine of the groove (a 3-2 clave over two bars). Play it quietly, evenly and dead steady, exactly where written. Keep the fills for the ends of phrases and do not let them rush.",
  bass="Lock with the bass line: a long stroke on 1, a light push on the \"and\" of 2, and the small cymbal touches on the off-beats. Keep it relaxed and let the accents speak softly. Save the crash for the start of the last section.",
  timp="Match the bass line's long-short rhythm: a long note on 1 and a short push on the \"and\" of 2, tonic or dominant. Keep the strokes dry and warm, never loud.",
  mal="Play the tune with a Latin lilt: detach the notes slightly before the syncopations and keep the \"and\" of 2 and 4 short and crisp so the rhythm dances."),
 (3, 80): dict(
  snd="A backbeat part: the snare accents on 2 and 4 are the loudest, steadiest thing in the band, and the soft notes between them are barely heard. Bass drum locks with the bass line on 1 and 3 plus the pushes. Aux (suspended cymbal, tambourine or hi-hat) keeps steady quarter notes. Fills land on the next downbeat, and crashes mark each chorus and the key change.",
  snare="This is a backbeat part: the accents on 2 and 4 are the loudest and steadiest thing in the band. Keep the softer notes between them barely audible. Fills must land exactly on the next downbeat, and the chorus should feel bigger than the verse.",
  bass="Lock the bass drum to the bass line: beats 1 and 3 with the written pushes, and keep the cymbal pulse (quarter notes) steady and even. A crash with the bass drum marks each chorus and the key change.",
  timp="Double the bass line on 1 and 3 with short, tight strokes on the tonic or dominant, like a heavy low drum rather than a classical timpani part. Retune for the key change.",
  mal="Use a firm stroke on the accents and keep the eighth notes dead straight. Your bright sound cuts through the band, so balance it with the winds."),
 (4, 100): dict(
  snd="The meter changes the feel, not the speed. In 7/8, bass drum plays each group (2+2+3) and the snare answers; in 5/4 rest and count 3+2 except for the written roll; in the finale play a full march, with a crash or any bright aux on each marked downbeat. Write the groupings above your part before you play.",
  snare="The meter changes the feel, not the speed. In 7/8 mark the groups 2+2+3, in 5/4 play almost nothing but the written roll under the lyrical tune, and in the finale play a full march. Keep the eighth note steady through every change, and make the fill before the key change lead the band in.",
  bass="In 7/8 the bass drum falls on the first beat of each group (2+2+3); in 5/4 you rest and count 3+2; in the finale you play full marching strokes with the crash on each marked downbeat. Write the groupings above your part before you play.",
  timp="Strike the first note of each group in the 7/8 (2+2+3), tuned to the tonic or dominant, and retune for the finale's key before you reach it. Keep the strokes tight in the 7/8 and long and warm in the 5/4.",
  mal="In the 7/8 and 5/4 sections you double the melody and feel the group accents. In the finale you play the upper harmony with the band, so listen for the chord rather than the tune."),
}
KEY = {"Snare Drum / Aux": "snd", "Bass Drum / Aux": "snd", "Timpani": "timp", "Mallets (bells / xylophone)": "mal"}
def note_for(year, num, part_name, default):
    return NOTES.get((year, num), {}).get(KEY.get(part_name), default)

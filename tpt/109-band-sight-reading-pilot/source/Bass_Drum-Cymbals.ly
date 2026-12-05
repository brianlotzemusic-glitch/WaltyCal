\version "2.24.3"
#(set-global-staff-size 16)

\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.55\in right-margin = 0.55\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 0 ragged-right = ##f ragged-bottom = ##t ragged-last-bottom = ##t page-breaking = #ly:minimal-breaking
  system-system-spacing = #'((basic-distance . 15) (minimum-distance . 11) (padding . 3) (stretchability . 3))
  score-system-spacing = #'((basic-distance . 12) (minimum-distance . 9) (padding . 2) (stretchability . 0))
  markup-system-spacing = #'((basic-distance . 6) (minimum-distance . 4) (padding . 1) (stretchability . 0))
  score-markup-spacing = #'((basic-distance . 9) (minimum-distance . 6) (padding . 1) (stretchability . 0))
  scoreTitleMarkup = \markup { \column { \vspace #1.5
       \fill-line { \fontsize #6 \fromproperty #'header:piece }
       \vspace #0.2
       \override #'(line-width . 118) \fontsize #-1 \italic \wordwrap-field #'header:opus \vspace #0.6 } }
  bookTitleMarkup = ##f
  oddHeaderMarkup = \markup { \fill-line { \bold \fromproperty #'header:instrument \fromproperty #'page:page-number-string } }
  evenHeaderMarkup = \markup { \fill-line { \bold \fromproperty #'header:instrument \fromproperty #'page:page-number-string } }
  oddFooterMarkup = \markup { \fill-line { \fontsize #-3 \fromproperty #'header:footer } }
  evenFooterMarkup = \markup { \fill-line { \fontsize #-3 \fromproperty #'header:footer } } }
\layout { \context { \Score \override BarNumber.break-visibility = #end-of-line-invisible barNumberVisibility = #all-bar-numbers-visible
    \override BarNumber.font-size = #-3 \override RehearsalMark.stencil = #(make-stencil-boxer 0.1 0.8 ly:text-interface::print)
    \override RehearsalMark.font-size = #1 \override MultiMeasureRest.expand-limit = #1 \override MetronomeMark.padding = #1.2
    \override RehearsalMark.padding = #0.8 }
  \context { \Staff \override TimeSignature.break-align-anchor-alignment = #CENTER } }

\header { tagline = ##f }

\bookpart { \header { title = "No. 1" instrument = \markup { Bass Drum / Cymbals — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "You add weight, not rhythm. Play full, round strokes that sound like a low note in the chord, never pushed or short. Count the rests: the crashes come only in the final section, so prepare them and let them ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bd2\mf bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  \break
  \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default cymc2->\f r2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2^\markup { \italic "rit." } bd4 bd4 | % 31
  cymc2->\mf r2 | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 25" opus = "One round, confident stroke on beat 1 of every bar, then stay out of the way. You rest during the slow middle section: count it, and come back with the crash when the waltz returns." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 3/4 \tempo "Moderato waltz" 4 = 120 \mark \default bd4\mf r2 | % 1
  bd4 r4 bd4-- | % 2
  bd4 r2 | % 3
  bd4 r4 bd4-- | % 4
  bd4 r2 | % 5
  bd4 r4 bd4-- | % 6
  bd4 r2 | % 7
  bd4 r4 bd4-- | % 8
  \break
  \mark \default <bd cymc>4->\f r2 | % 9
  bd4 r4 bd4-- | % 10
  bd4 r2 | % 11
  bd4 r4 bd4-- | % 12
  bd4 r2 | % 13
  bd4 r4 bd4-- | % 14
  bd4 r2 | % 15
  bd4 r4 bd4-- | % 16
  \break
  \tempo "Più calmo" 4 = 108 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \tempo "A tempo" 4 = 120 \mark \default <bd cymc>4->\mf r2 | % 25
  bd4 r4 bd4-- | % 26
  bd4 r2 | % 27
  bd4 r4 bd4-- | % 28
  bd4\< r2 | % 29
  bd4 r4 bd4-- | % 30
  bd4\! r2 | % 31
  <bd cymc>4->\f r4 bd4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 50" instrument = \markup { Bass Drum / Cymbals — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "Play the two steps of the march, 1 and 2, like footsteps: short, full, exactly together with the tuba. Stay soft in the trio. At each crash, hit the bass drum and cymbals together and let the cymbals ring only as long as the band does." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 2/4 \tempo "March" 4 = 116 \mark \default bd4\f bd4 | % 1
  bd2 | % 2
  bd4 bd4 | % 3
  bd4 bd8 bd8 | % 4
  \mark \default <bd cymc>4->\mf bd4 | % 5
  bd2 | % 6
  bd4 bd4 | % 7
  bd4 bd8 bd8 | % 8
  \break
  bd4 bd4 | % 9
  bd2 | % 10
  bd4 bd4 | % 11
  bd4 bd8 bd8 | % 12
  \mark \default <bd cymc>4->\f bd4 | % 13
  bd2 | % 14
  bd4 bd4 | % 15
  bd4 bd8 bd8 | % 16
  \break
  bd4 bd4 | % 17
  bd2 | % 18
  bd4 bd4 | % 19
  bd4 bd8 bd8 | % 20
  \tempo "Trio" 4 = 108 \mark \default <bd cymc>4->\p^\markup { \italic "legato" } bd4 | % 21
  bd2 | % 22
  bd4 bd4 | % 23
  bd4 bd8 bd8 | % 24
  \break
  bd4 bd4 | % 25
  bd2 | % 26
  bd4 bd4 | % 27
  bd4 bd8 bd8 | % 28
  \tempo "Più mosso" 4 = 126 \mark \default <bd cymc>4->\ff^\markup { \italic "grandioso" } bd4 | % 29
  bd2 | % 30
  bd4 bd4 | % 31
  <bd cymc>4-> bd8 bd8 | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 75" opus = "You are the drummer's ride cymbal and bass drum. Play the ride pattern (beats 1, 2, the 'and' of 2, 3, 4, the 'and' of 4) lightly and relaxed, with a soft bass drum underneath. The feel matters far more than the volume." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 4/4 \tempo "Medium swing" 4 = 108 \mark \default <bd cymr>4\mf^\markup { \italic "swing eighths" } cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 1
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 2
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 3
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 r4 | % 4
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 5
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 6
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 7
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 r4 | % 8
  \break
  \mark \default <bd cymc>4-> cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 9
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 10
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 11
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 r4 | % 12
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 13
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 14
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 15
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 r4 | % 16
  \break
  \mark \default <bd cymc>4->\mp^\markup { \italic "bridge" } cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 17
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 18
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 19
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 r4 | % 20
  <bd cymr>4\< cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 21
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 22
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 23
  <bd cymr>4\! cymr8 cymr8 <bd cymr>4 r4 | % 24
  \break
  \mark \default <bd cymc>4->\f cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 25
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 26
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 27
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 r4 | % 28
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 29
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 30
  <bd cymr>4^\markup { \italic "rit." } cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 31
  <bd cymc>4->\mf cymr8 cymr8 <bd cymr>4 r4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Bass Drum / Cymbals — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "Bass drum plays the two big beats of each jig bar, rests through the hymn except for the written swell, and supplies the weight of the maestoso. Practise the entrances after the long rests so each one lands exactly with the band, and save your biggest crash for the final bars." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 6/8 \tempo "Jig tempo" 4. = 84 \mark \default bd4.\mf^\markup { \italic "dancing" } bd4. | % 1
  bd4. bd8 r8 bd8 | % 2
  bd4. bd4. | % 3
  bd4. bd8 bd8 r8 | % 4
  bd4. bd4. | % 5
  bd4. bd8 r8 bd8 | % 6
  bd4. bd4. | % 7
  bd4. bd8 bd8 r8 | % 8
  \break
  \tempo "Lyrical" 4. = 72 \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  R1*6/8 | % 16
  \break
  \time 2/2 \tempo "Maestoso" 2 = 80 \mark \default <bd cymc>2->\f bd2 | % 17
  bd1 | % 18
  bd2 bd2 | % 19
  bd2 bd4 bd4 | % 20
  bd2 bd2 | % 21
  bd1 | % 22
  bd2 bd2 | % 23
  bd2 bd4 bd4 | % 24
  \break
  \time 6/8 \tempo "Più mosso" 4. = 96 \mark \default <bd cymc>4.-> bd4. | % 25
  bd4. bd8 r8 bd8 | % 26
  bd4. bd4. | % 27
  bd4. bd8 bd8 r8 | % 28
  bd4.\< bd4. | % 29
  bd4. bd8 r8 bd8 | % 30
  bd4.\! bd4. | % 31
  <bd cymc>4.->\ff bd8 bd8 r8 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 60" instrument = \markup { Bass Drum / Cymbals — Year 2 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 60" opus = "Lock with the bass line: a long stroke on 1, a light push on the 'and' of 2, and the small cymbal touches on the off-beats. Keep it relaxed and let the accents speak softly. Save the crash for the start of the last section." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 4/4 \tempo "Latin groove" 4 = 112 \mark \default bd4\mf^\markup { \italic "light and bouncy" } r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 1
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 2
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 3
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 4
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 5
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 6
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 7
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 8
  \break
  \mark \default <bd cymc>4->\mp^\markup { \italic "sing" } r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 9
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 10
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 11
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 12
  bd4\< r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 13
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 14
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 15
  bd4\! r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 16
  \break
  \mark \default <bd cymc>4->\f r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 17
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 18
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 19
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 20
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 21
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 22
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 23
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 24
  \break
  \mark \default <bd cymc>4->^\markup { \italic "brighter" } r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 25
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 26
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 27
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 28
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 29
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 30
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 31
  <bd cymc>4->\ff r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 80" instrument = \markup { Bass Drum / Cymbals — Year 3 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 80" opus = "Lock the bass drum to the bass line: beats 1 and 3 with the written pushes, and keep the cymbal pulse (quarter notes) steady and even. A crash with the bass drum marks each chorus and the key change." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 4/4 \tempo "Driving rock" 4 = 126 \mark \default <bd cymr>4\mf^\markup { \italic "straight eighths" } cymr4 <bd cymr>4 cymr4 | % 1
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 2
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 3
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 4
  <bd cymr>4 cymr4 <bd cymr>4 cymr4 | % 5
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 6
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 7
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 8
  \break
  \mark \default <bd cymc>4->\f^\markup { \italic "chorus: open up" } cymr4 <bd cymr>4 cymr4 | % 9
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 10
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 11
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 12
  <bd cymr>4\< cymr4 <bd cymr>4 cymr4 | % 13
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 14
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 15
  <bd cymr>4\! cymr4 <bd cymr>8 bd8 cymr4 | % 16
  \break
  \mark \default <bd cymc>4->\mp cymr4 <bd cymr>4 cymr4 | % 17
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 18
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 19
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 20
  <bd cymr>4\< cymr4 <bd cymr>4 cymr4 | % 21
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 22
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 23
  <bd cymr>4\! cymr4 <bd cymr>8 bd8 cymr4 | % 24
  \break
  \mark \default <bd cymc>4->\ff^\markup { \italic "key change: lift" } cymr4 <bd cymr>4 cymr4 | % 25
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 26
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 27
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 28
  <bd cymr>4 cymr4 <bd cymr>4 cymr4 | % 29
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 30
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 31
  <bd cymc>4-> cymr4 <bd cymr>8 bd8 cymr4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Bass Drum / Cymbals — Year 4 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "In 7/8 the bass drum falls on the first beat of each group (2+2+3); in 5/4 you rest and count 3+2; in the finale you play full marching strokes with the crash on each marked downbeat. Write the groupings above your part before you play." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-1 1) drumStyleTable = #(alist->hash-table #'((bassdrum default #f -1) (crashcymbal cross #f 1) (ridecymbal cross #f 1))) \override Clef.stencil = ##f } \drummode { \compressMMRests \time 2,2,3 7/8 \tempo "Driving" 4 = 96 \mark \default bd4->\mf^\markup { \italic "2 + 2 + 3" } bd4-> bd4-> r8 | % 1
  bd4-> bd4-> bd4-> r8 | % 2
  bd4-> <bd cymr>8-> r8 bd4-> r8 | % 3
  bd4-> bd4-> bd4-> r8 | % 4
  bd4-> bd4-> bd4-> r8 | % 5
  bd4-> bd4-> bd4-> r8 | % 6
  bd4-> <bd cymr>8-> r8 bd4-> r8 | % 7
  bd4-> bd4-> bd4-> r8 | % 8
  \break
  \time 3,2 5/4 \tempo "Lyrical" 4 = 72 \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \time 2,2,3 7/8 \tempo "Tempo I" 4 = 96 \mark \default <bd cymc>4->\f bd4-> bd4-> r8 | % 17
  bd4-> bd4-> bd4-> r8 | % 18
  bd4-> <bd cymr>8-> r8 bd4-> r8 | % 19
  bd4-> bd4-> bd4-> r8 | % 20
  bd4-> bd4-> bd4-> r8 | % 21
  bd4-> bd4-> bd4-> r8 | % 22
  bd4-> <bd cymr>8-> r8 bd4-> r8 | % 23
  bd4-> bd4-> bd4-> r8 | % 24
  \break
  \time 4/4 \tempo "Maestoso" 4 = 76 \mark \default <bd cymc>2-> bd2 | % 25
  bd2 bd4 bd4 | % 26
  bd2 <bd cymr>2 | % 27
  bd2 bd4 bd4 | % 28
  bd2\< bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd2 <bd cymr>2 | % 31
  <bd cymc>2->\!\ff bd4 bd4 | % 32
 \bar "|." }
 } }

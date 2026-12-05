\version "2.24.3"
#(set-global-staff-size 14)

\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.55\in right-margin = 0.55\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 0 ragged-right = ##f ragged-bottom = ##t ragged-last-bottom = ##t page-breaking = #ly:minimal-breaking
  system-system-spacing = #'((basic-distance . 13.5) (minimum-distance . 9) (padding . 2) (stretchability . 3))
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
    \override RehearsalMark.padding = #0.8 \override StaffGrouper.staff-staff-spacing.basic-distance = #7 \override StaffGrouper.staff-staff-spacing.minimum-distance = #5 \override StaffGrouper.staff-staff-spacing.padding = #0.5 }
  \context { \Staff \override TimeSignature.break-align-anchor-alignment = #CENTER } }

\header { tagline = ##f }

\bookpart { \header { title = "No. 1" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\mf r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 2" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Moderato" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 4" opus = "You set the pace. Snare: crisp quarter notes with strong accents on beat 1, and the fill at the end of each phrase leads into the next. Bass drum: two steps per bar, together with the tuba. Aux (crash or any bright sound) on the marked downbeats. Everything gets louder to the last phrase." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "March" 2 = 54 \mark \default sn4->\mf sn4 sn4-> sn4 | % 1
  sn4 sn4 sn2-> | % 2
  sn4-> sn4 sn4 sn4-> | % 3
  sn4 sn4 sn4-> sn4-> | % 4
  sn4-> sn4 sn4-> sn4 | % 5
  sn4 sn4 sn2-> | % 6
  sn4-> sn4 sn4 sn4-> | % 7
  sn4 sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default <sn cymc>4->\f sn4 sn4-> sn4 | % 9
  sn4 sn4 sn2-> | % 10
  sn4-> sn4 sn4 sn4-> | % 11
  sn4 sn4 sn4-> sn4-> | % 12
  sn4->\< sn4 sn4-> sn4 | % 13
  sn4 sn4 sn2-> | % 14
  sn4-> sn4 sn4 sn4-> | % 15
  sn4\! sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default <sn cymc>4-> sn4 sn4-> sn4 | % 17
  sn4 sn4 sn2-> | % 18
  sn4-> sn4 sn4 sn4-> | % 19
  sn4 sn4 sn4-> sn4-> | % 20
  sn4->\< sn4 sn4-> sn4 | % 21
  sn4 sn4 sn2-> | % 22
  sn4-> sn4 sn4 sn4-> | % 23
  sn4\! sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default <sn cymc>4->\ff sn4 sn4-> sn4 | % 25
  sn4 sn4 sn2-> | % 26
  sn4-> sn4 sn4 sn4-> | % 27
  sn4 sn4 sn4-> sn4-> | % 28
  sn4->\> sn4 sn4-> sn4 | % 29
  sn4 sn4 sn2-> | % 30
  sn4->^\markup { \italic "rit." } sn4 sn4 sn4-> | % 31
  <sn cymc>4->\!\mp sn4 sn4-> sn4-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 bd2 bd2 | % 1
  bd1 | % 2
  bd2 bd2 | % 3
  bd2 bd4 bd4 | % 4
  bd2 bd2 | % 5
  bd1 | % 6
  bd2 bd2 | % 7
  bd2 bd4 bd4 | % 8
  
  bd2-> bd2 | % 9
  bd1 | % 10
  bd2 bd2 | % 11
  bd2 bd4 bd4 | % 12
  bd2 bd2 | % 13
  bd1 | % 14
  bd2 bd2 | % 15
  bd2 bd4 bd4 | % 16
  
  bd2-> bd2 | % 17
  bd1 | % 18
  bd2 bd2 | % 19
  bd2 bd4 bd4 | % 20
  bd2 bd2 | % 21
  bd1 | % 22
  bd2 bd2 | % 23
  bd2 bd4 bd4 | % 24
  
  bd2-> bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd1 | % 30
  bd2 bd2 | % 31
  bd2-> bd4 bd4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\mf r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 6" opus = "Keep everything light and bouncy. Snare: short, even strokes and small fills at the ends of phrases. Bass drum: soft and on the beat. Aux (tambourine, shaker or similar) adds the off-beat sparkle. Do not drown the winds." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Allegretto" 4 = 104 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Almost nothing, and very soft: sticks close to the head, brushes if you have them. Play only the written notes, evenly, and let the rests be silent. Aux: one gentle sound (triangle or a soft cymbal) where marked." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Lento" 4 = 54 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\p r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mp sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\p r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 8" opus = "Big and proud. Snare: strong accents on the first note of each bar and clean fills into the louder phrases. Bass drum: full strokes with the tuba. Aux (crash cymbals) on the marked downbeats and the big final chord." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Maestoso" 2 = 50 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default <sn cymc>4->\ff sn4 sn4-> sn4 | % 25
  sn4 sn4 sn2-> | % 26
  sn4-> sn4 sn4 sn4-> | % 27
  sn4 sn4 sn4-> sn4-> | % 28
  sn4->\> sn4 sn4-> sn4 | % 29
  sn4 sn4 sn2-> | % 30
  sn4->^\markup { \italic "rit." } sn4 sn4 sn4-> | % 31
  <sn cymc>4->\!\mp sn4 sn4-> sn4-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2-> bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd1 | % 30
  bd2 bd2 | % 31
  bd2-> bd4 bd4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Allegro" 2 = 58 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mf r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\ff r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*2/2 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 10" opus = "Build from a steady, quiet pattern to the biggest sound in the last phrase. Snare: accents where marked and a strong fill into the ending. Bass drum with the bass line. Aux (crash) on the marked downbeats and the last chord." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Moderato" 4 = 92 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default <sn cymc>4->\f sn4 sn4-> sn4 | % 17
  sn4 sn4 sn2-> | % 18
  sn4-> sn4 sn4 sn4-> | % 19
  sn4 sn4 sn4-> sn4-> | % 20
  sn4->\< sn4 sn4-> sn4 | % 21
  sn4 sn4 sn2-> | % 22
  sn4-> sn4 sn4 sn4-> | % 23
  sn4\! sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default r4 sn4\ff r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  bd2-> bd2 | % 17
  bd1 | % 18
  bd2 bd2 | % 19
  bd2 bd4 bd4 | % 20
  bd2 bd2 | % 21
  bd1 | % 22
  bd2 bd2 | % 23
  bd2 bd4 bd4 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 11" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 11" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Moderato" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\mf r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 12" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Waltz" 4 = 116 \mark \default r4 sn4-.\mp sn4-. | % 1
  r4 sn8-. sn8 sn4-. | % 2
  r4 sn4-. sn4-> | % 3
  r4 sn4-. sn8-> sn8-> | % 4
  r4 sn4-. sn4-. | % 5
  r4 sn8-. sn8 sn4-. | % 6
  r4 sn4-. sn4-> | % 7
  r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default cymc4->\mf sn4-. sn4-. | % 9
  r4 sn8-. sn8 sn4-. | % 10
  r4 sn4-. sn4-> | % 11
  r4 sn4-. sn8-> sn8-> | % 12
  r4 sn4-.\< sn4-. | % 13
  r4 sn8-. sn8 sn4-. | % 14
  r4 sn4-. sn4-> | % 15
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default cymc4->\f sn4-. sn4-. | % 17
  r4 sn8-. sn8 sn4-. | % 18
  r4 sn4-. sn4-> | % 19
  r4 sn4-. sn8-> sn8-> | % 20
  r4 sn4-.\< sn4-. | % 21
  r4 sn8-. sn8 sn4-. | % 22
  r4 sn4-. sn4-> | % 23
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default r4 sn4\mf sn4 | % 25
  sn4 sn4 sn4 | % 26
  sn4 r4 sn4 | % 27
  r2 sn8 sn8-> | % 28
  r4 sn4\> sn4 | % 29
  sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } r4 sn4 | % 31
  cymc2->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 bd4 r2 | % 1
  bd4 r4 bd4-- | % 2
  bd4 r2 | % 3
  bd4 r4 bd4-- | % 4
  bd4 r2 | % 5
  bd4 r4 bd4-- | % 6
  bd4 r2 | % 7
  bd4 r4 bd4-- | % 8
  
  bd4-> r2 | % 9
  bd4 r4 bd4-- | % 10
  bd4 r2 | % 11
  bd4 r4 bd4-- | % 12
  bd4 r2 | % 13
  bd4 r4 bd4-- | % 14
  bd4 r2 | % 15
  bd4 r4 bd4-- | % 16
  
  bd4-> r2 | % 17
  bd4 r4 bd4-- | % 18
  bd4 r2 | % 19
  bd4 r4 bd4-- | % 20
  bd4 r2 | % 21
  bd4 r4 bd4-- | % 22
  bd4 r2 | % 23
  bd4 r4 bd4-- | % 24
  
  bd4 r2 | % 25
  bd2 r4 | % 26
  bd4 r4 bd4 | % 27
  bd2. | % 28
  bd4 r2 | % 29
  bd2 r4 | % 30
  bd4 r4 bd4 | % 31
  R1*3/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 13" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 13" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 74 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 14" opus = "Keep everything light and bouncy. Snare: short, even strokes and small fills at the ends of phrases. Bass drum: soft and on the beat. Aux (tambourine, shaker or similar) adds the off-beat sparkle. Do not drown the winds." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Vivace" 4 = 108 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 15" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 15" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 16" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 92 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 17" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 17" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Moderato" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\mf r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 18" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default r4 sn4\mp sn4 | % 9
  sn4 sn4 sn4 | % 10
  sn4 r4 sn4 | % 11
  r2 sn8 sn8-> | % 12
  r4 sn4\< sn4 | % 13
  sn4 sn4 sn4 | % 14
  sn4 r4 sn4 | % 15
  r2 sn8\! sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 sn4 | % 17
  sn4 sn4 sn4 | % 18
  sn4 r4 sn4 | % 19
  r2 sn8 sn8-> | % 20
  r4 sn4\< sn4 | % 21
  sn4 sn4 sn4 | % 22
  sn4 r4 sn4 | % 23
  r2 sn8\! sn8-> | % 24
  \break
  \mark \default r4 sn4\f sn4 | % 25
  sn4 sn4 sn4 | % 26
  sn4 r4 sn4 | % 27
  r2 sn8 sn8-> | % 28
  r4 sn4\> sn4 | % 29
  sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } r4 sn4 | % 31
  cymc2->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd4 r2 | % 9
  bd2 r4 | % 10
  bd4 r4 bd4 | % 11
  bd2. | % 12
  bd4 r2 | % 13
  bd2 r4 | % 14
  bd4 r4 bd4 | % 15
  bd2. | % 16
  
  R1*3/4 | % 17
  bd2 r4 | % 18
  bd4 r4 bd4 | % 19
  bd2. | % 20
  bd4 r2 | % 21
  bd2 r4 | % 22
  bd4 r4 bd4 | % 23
  bd2. | % 24
  
  bd4 r2 | % 25
  bd2 r4 | % 26
  bd4 r4 bd4 | % 27
  bd2. | % 28
  bd4 r2 | % 29
  bd2 r4 | % 30
  bd4 r4 bd4 | % 31
  R1*3/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 19" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 19" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Allegro" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 20" opus = "Keep everything light and bouncy. Snare: short, even strokes and small fills at the ends of phrases. Bass drum: soft and on the beat. Aux (tambourine, shaker or similar) adds the off-beat sparkle. Do not drown the winds." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Vivace" 4 = 98 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 21" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 21" opus = "Keep everything light and bouncy. Snare: short, even strokes and small fills at the ends of phrases. Bass drum: soft and on the beat. Aux (tambourine, shaker or similar) adds the off-beat sparkle. Do not drown the winds." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Allegretto" 4 = 108 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 22" opus = "Almost nothing, and very soft: sticks close to the head, brushes if you have them. Play only the written notes, evenly, and let the rests be silent. Aux: one gentle sound (triangle or a soft cymbal) where marked." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Adagio" 4 = 50 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\p r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mp sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\p r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 23" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 23" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Moderato" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default r4 sn4\mp sn4 | % 9
  sn4 sn4 sn4 | % 10
  sn4 r4 sn4 | % 11
  r2 sn8 sn8-> | % 12
  r4 sn4\< sn4 | % 13
  sn4 sn4 sn4 | % 14
  sn4 r4 sn4 | % 15
  r2 sn8\! sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 sn4 | % 17
  sn4 sn4 sn4 | % 18
  sn4 r4 sn4 | % 19
  r2 sn8 sn8-> | % 20
  r4 sn4\< sn4 | % 21
  sn4 sn4 sn4 | % 22
  sn4 r4 sn4 | % 23
  r2 sn8\! sn8-> | % 24
  \break
  \mark \default r4 sn4\f sn4 | % 25
  sn4 sn4 sn4 | % 26
  sn4 r4 sn4 | % 27
  r2 sn8 sn8-> | % 28
  r4 sn4\> sn4 | % 29
  sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } r4 sn4 | % 31
  cymc2->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd4 r2 | % 9
  bd2 r4 | % 10
  bd4 r4 bd4 | % 11
  bd2. | % 12
  bd4 r2 | % 13
  bd2 r4 | % 14
  bd4 r4 bd4 | % 15
  bd2. | % 16
  
  R1*3/4 | % 17
  bd2 r4 | % 18
  bd4 r4 bd4 | % 19
  bd2. | % 20
  bd4 r2 | % 21
  bd2 r4 | % 22
  bd4 r4 bd4 | % 23
  bd2. | % 24
  
  bd4 r2 | % 25
  bd2 r4 | % 26
  bd4 r4 bd4 | % 27
  bd2. | % 28
  bd4 r2 | % 29
  bd2 r4 | % 30
  bd4 r4 bd4 | % 31
  R1*3/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 24" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\mf r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 25" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 25" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Allegro" 4 = 84 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*2/2 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 26" opus = "You set the pace. Snare: crisp quarter notes with strong accents on beat 1, and the fill at the end of each phrase leads into the next. Bass drum: two steps per bar, together with the tuba. Aux (crash or any bright sound) on the marked downbeats. Everything gets louder to the last phrase." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Tempo di marcia" 4 = 100 \mark \default sn4->\mf sn4 sn4-> sn4 | % 1
  sn4 sn4 sn2-> | % 2
  sn4-> sn4 sn4 sn4-> | % 3
  sn4 sn4 sn4-> sn4-> | % 4
  sn4-> sn4 sn4-> sn4 | % 5
  sn4 sn4 sn2-> | % 6
  sn4-> sn4 sn4 sn4-> | % 7
  sn4 sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default <sn cymc>4->\f sn4 sn4-> sn4 | % 9
  sn4 sn4 sn2-> | % 10
  sn4-> sn4 sn4 sn4-> | % 11
  sn4 sn4 sn4-> sn4-> | % 12
  sn4->\< sn4 sn4-> sn4 | % 13
  sn4 sn4 sn2-> | % 14
  sn4-> sn4 sn4 sn4-> | % 15
  sn4\! sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default <sn cymc>4-> sn4 sn4-> sn4 | % 17
  sn4 sn4 sn2-> | % 18
  sn4-> sn4 sn4 sn4-> | % 19
  sn4 sn4 sn4-> sn4-> | % 20
  sn4->\< sn4 sn4-> sn4 | % 21
  sn4 sn4 sn2-> | % 22
  sn4-> sn4 sn4 sn4-> | % 23
  sn4\! sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default <sn cymc>4->\ff sn4 sn4-> sn4 | % 25
  sn4 sn4 sn2-> | % 26
  sn4-> sn4 sn4 sn4-> | % 27
  sn4 sn4 sn4-> sn4-> | % 28
  sn4->\> sn4 sn4-> sn4 | % 29
  sn4 sn4 sn2-> | % 30
  sn4->^\markup { \italic "rit." } sn4 sn4 sn4-> | % 31
  <sn cymc>4->\!\mp sn4 sn4-> sn4-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd2 bd2 | % 1
  bd1 | % 2
  bd2 bd2 | % 3
  bd2 bd4 bd4 | % 4
  bd2 bd2 | % 5
  bd1 | % 6
  bd2 bd2 | % 7
  bd2 bd4 bd4 | % 8
  
  bd2-> bd2 | % 9
  bd1 | % 10
  bd2 bd2 | % 11
  bd2 bd4 bd4 | % 12
  bd2 bd2 | % 13
  bd1 | % 14
  bd2 bd2 | % 15
  bd2 bd4 bd4 | % 16
  
  bd2-> bd2 | % 17
  bd1 | % 18
  bd2 bd2 | % 19
  bd2 bd4 bd4 | % 20
  bd2 bd2 | % 21
  bd1 | % 22
  bd2 bd2 | % 23
  bd2 bd4 bd4 | % 24
  
  bd2-> bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd1 | % 30
  bd2 bd2 | % 31
  bd2-> bd4 bd4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 27" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 27" opus = "Keep everything light and bouncy. Snare: short, even strokes and small fills at the ends of phrases. Bass drum: soft and on the beat. Aux (tambourine, shaker or similar) adds the off-beat sparkle. Do not drown the winds." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Allegretto" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 28" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 29" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 29" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Allegretto" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*2/2 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 30" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\mf r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 31" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 31" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 98 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 32" opus = "Big and proud. Snare: strong accents on the first note of each bar and clean fills into the louder phrases. Bass drum: full strokes with the tuba. Aux (crash cymbals) on the marked downbeats and the big final chord." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Moderato" 2 = 50 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default <sn cymc>4->\ff sn4 sn4-> sn4 | % 25
  sn4 sn4 sn2-> | % 26
  sn4-> sn4 sn4 sn4-> | % 27
  sn4 sn4 sn4-> sn4-> | % 28
  sn4->\> sn4 sn4-> sn4 | % 29
  sn4 sn4 sn2-> | % 30
  sn4->^\markup { \italic "rit." } sn4 sn4 sn4-> | % 31
  <sn cymc>4->\!\mp sn4 sn4-> sn4-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2-> bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd1 | % 30
  bd2 bd2 | % 31
  bd2-> bd4 bd4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 33" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 33" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 34" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Moderato waltz" 4 = 132 \mark \default r4 sn4-.\mp sn4-. | % 1
  r4 sn8-. sn8 sn4-. | % 2
  r4 sn4-. sn4-> | % 3
  r4 sn4-. sn8-> sn8-> | % 4
  r4 sn4-. sn4-. | % 5
  r4 sn8-. sn8 sn4-. | % 6
  r4 sn4-. sn4-> | % 7
  r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default cymc4->\mf sn4-. sn4-. | % 9
  r4 sn8-. sn8 sn4-. | % 10
  r4 sn4-. sn4-> | % 11
  r4 sn4-. sn8-> sn8-> | % 12
  r4 sn4-.\< sn4-. | % 13
  r4 sn8-. sn8 sn4-. | % 14
  r4 sn4-. sn4-> | % 15
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default cymc4->\f sn4-. sn4-. | % 17
  r4 sn8-. sn8 sn4-. | % 18
  r4 sn4-. sn4-> | % 19
  r4 sn4-. sn8-> sn8-> | % 20
  r4 sn4-.\< sn4-. | % 21
  r4 sn8-. sn8 sn4-. | % 22
  r4 sn4-. sn4-> | % 23
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default r4 sn4\mf sn4 | % 25
  sn4 sn4 sn4 | % 26
  sn4 r4 sn4 | % 27
  r2 sn8 sn8-> | % 28
  r4 sn4\> sn4 | % 29
  sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } r4 sn4 | % 31
  cymc2->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 bd4 r2 | % 1
  bd4 r4 bd4-- | % 2
  bd4 r2 | % 3
  bd4 r4 bd4-- | % 4
  bd4 r2 | % 5
  bd4 r4 bd4-- | % 6
  bd4 r2 | % 7
  bd4 r4 bd4-- | % 8
  
  bd4-> r2 | % 9
  bd4 r4 bd4-- | % 10
  bd4 r2 | % 11
  bd4 r4 bd4-- | % 12
  bd4 r2 | % 13
  bd4 r4 bd4-- | % 14
  bd4 r2 | % 15
  bd4 r4 bd4-- | % 16
  
  bd4-> r2 | % 17
  bd4 r4 bd4-- | % 18
  bd4 r2 | % 19
  bd4 r4 bd4-- | % 20
  bd4 r2 | % 21
  bd4 r4 bd4-- | % 22
  bd4 r2 | % 23
  bd4 r4 bd4-- | % 24
  
  bd4 r2 | % 25
  bd2 r4 | % 26
  bd4 r4 bd4 | % 27
  bd2. | % 28
  bd4 r2 | % 29
  bd2 r4 | % 30
  bd4 r4 bd4 | % 31
  R1*3/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 35" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 35" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Allegretto" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 36" opus = "Keep everything light and bouncy. Snare: short, even strokes and small fills at the ends of phrases. Bass drum: soft and on the beat. Aux (tambourine, shaker or similar) adds the off-beat sparkle. Do not drown the winds." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Allegretto" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 37" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 37" opus = "Almost nothing, and very soft: sticks close to the head, brushes if you have them. Play only the written notes, evenly, and let the rests be silent. Aux: one gentle sound (triangle or a soft cymbal) where marked." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Adagio" 4 = 50 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\p r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mp sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\p r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 38" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Moderato" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default r4 sn4\mp sn4 | % 9
  sn4 sn4 sn4 | % 10
  sn4 r4 sn4 | % 11
  r2 sn8 sn8-> | % 12
  r4 sn4\< sn4 | % 13
  sn4 sn4 sn4 | % 14
  sn4 r4 sn4 | % 15
  r2 sn8\! sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 sn4 | % 17
  sn4 sn4 sn4 | % 18
  sn4 r4 sn4 | % 19
  r2 sn8 sn8-> | % 20
  r4 sn4\< sn4 | % 21
  sn4 sn4 sn4 | % 22
  sn4 r4 sn4 | % 23
  r2 sn8\! sn8-> | % 24
  \break
  \mark \default r4 sn4\f sn4 | % 25
  sn4 sn4 sn4 | % 26
  sn4 r4 sn4 | % 27
  r2 sn8 sn8-> | % 28
  r4 sn4\> sn4 | % 29
  sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } r4 sn4 | % 31
  cymc2->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd4 r2 | % 9
  bd2 r4 | % 10
  bd4 r4 bd4 | % 11
  bd2. | % 12
  bd4 r2 | % 13
  bd2 r4 | % 14
  bd4 r4 bd4 | % 15
  bd2. | % 16
  
  R1*3/4 | % 17
  bd2 r4 | % 18
  bd4 r4 bd4 | % 19
  bd2. | % 20
  bd4 r2 | % 21
  bd2 r4 | % 22
  bd4 r4 bd4 | % 23
  bd2. | % 24
  
  bd4 r2 | % 25
  bd2 r4 | % 26
  bd4 r4 bd4 | % 27
  bd2. | % 28
  bd4 r2 | % 29
  bd2 r4 | % 30
  bd4 r4 bd4 | % 31
  R1*3/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 39" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 39" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Moderato" 4 = 94 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 40" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Adagio" 4 = 64 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\mf r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*2/2 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 41" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 41" opus = "Big and proud. Snare: strong accents on the first note of each bar and clean fills into the louder phrases. Bass drum: full strokes with the tuba. Aux (crash cymbals) on the marked downbeats and the big final chord." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Moderato" 2 = 50 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default <sn cymc>4->\ff sn4 sn4-> sn4 | % 25
  sn4 sn4 sn2-> | % 26
  sn4-> sn4 sn4 sn4-> | % 27
  sn4 sn4 sn4-> sn4-> | % 28
  sn4->\> sn4 sn4-> sn4 | % 29
  sn4 sn4 sn2-> | % 30
  sn4->^\markup { \italic "rit." } sn4 sn4 sn4-> | % 31
  <sn cymc>4->\!\mp sn4 sn4-> sn4-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2-> bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd1 | % 30
  bd2 bd2 | % 31
  bd2-> bd4 bd4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 42" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 62 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\mf r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 43" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 43" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Andante" 4 = 76 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default r4 sn4\mp sn4 | % 9
  sn4 sn4 sn4 | % 10
  sn4 r4 sn4 | % 11
  r2 sn8 sn8-> | % 12
  r4 sn4\< sn4 | % 13
  sn4 sn4 sn4 | % 14
  sn4 r4 sn4 | % 15
  r2 sn8\! sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 sn4 | % 17
  sn4 sn4 sn4 | % 18
  sn4 r4 sn4 | % 19
  r2 sn8 sn8-> | % 20
  r4 sn4\< sn4 | % 21
  sn4 sn4 sn4 | % 22
  sn4 r4 sn4 | % 23
  r2 sn8\! sn8-> | % 24
  \break
  \mark \default r4 sn4\f sn4 | % 25
  sn4 sn4 sn4 | % 26
  sn4 r4 sn4 | % 27
  r2 sn8 sn8-> | % 28
  r4 sn4\> sn4 | % 29
  sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } r4 sn4 | % 31
  cymc2->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd4 r2 | % 9
  bd2 r4 | % 10
  bd4 r4 bd4 | % 11
  bd2. | % 12
  bd4 r2 | % 13
  bd2 r4 | % 14
  bd4 r4 bd4 | % 15
  bd2. | % 16
  
  R1*3/4 | % 17
  bd2 r4 | % 18
  bd4 r4 bd4 | % 19
  bd2. | % 20
  bd4 r2 | % 21
  bd2 r4 | % 22
  bd4 r4 bd4 | % 23
  bd2. | % 24
  
  bd4 r2 | % 25
  bd2 r4 | % 26
  bd4 r4 bd4 | % 27
  bd2. | % 28
  bd4 r2 | % 29
  bd2 r4 | % 30
  bd4 r4 bd4 | % 31
  R1*3/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 44" opus = "You set the pace. Snare: crisp quarter notes with strong accents on beat 1, and the fill at the end of each phrase leads into the next. Bass drum: two steps per bar, together with the tuba. Aux (crash or any bright sound) on the marked downbeats. Everything gets louder to the last phrase." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Tempo di marcia" 4 = 112 \mark \default sn4->\mf sn4 sn4-> sn4 | % 1
  sn4 sn4 sn2-> | % 2
  sn4-> sn4 sn4 sn4-> | % 3
  sn4 sn4 sn4-> sn4-> | % 4
  sn4-> sn4 sn4-> sn4 | % 5
  sn4 sn4 sn2-> | % 6
  sn4-> sn4 sn4 sn4-> | % 7
  sn4 sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default <sn cymc>4->\f sn4 sn4-> sn4 | % 9
  sn4 sn4 sn2-> | % 10
  sn4-> sn4 sn4 sn4-> | % 11
  sn4 sn4 sn4-> sn4-> | % 12
  sn4->\< sn4 sn4-> sn4 | % 13
  sn4 sn4 sn2-> | % 14
  sn4-> sn4 sn4 sn4-> | % 15
  sn4\! sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default <sn cymc>4-> sn4 sn4-> sn4 | % 17
  sn4 sn4 sn2-> | % 18
  sn4-> sn4 sn4 sn4-> | % 19
  sn4 sn4 sn4-> sn4-> | % 20
  sn4->\< sn4 sn4-> sn4 | % 21
  sn4 sn4 sn2-> | % 22
  sn4-> sn4 sn4 sn4-> | % 23
  sn4\! sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default <sn cymc>4->\ff sn4 sn4-> sn4 | % 25
  sn4 sn4 sn2-> | % 26
  sn4-> sn4 sn4 sn4-> | % 27
  sn4 sn4 sn4-> sn4-> | % 28
  sn4->\> sn4 sn4-> sn4 | % 29
  sn4 sn4 sn2-> | % 30
  sn4->^\markup { \italic "rit." } sn4 sn4 sn4-> | % 31
  <sn cymc>4->\!\mp sn4 sn4-> sn4-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd2 bd2 | % 1
  bd1 | % 2
  bd2 bd2 | % 3
  bd2 bd4 bd4 | % 4
  bd2 bd2 | % 5
  bd1 | % 6
  bd2 bd2 | % 7
  bd2 bd4 bd4 | % 8
  
  bd2-> bd2 | % 9
  bd1 | % 10
  bd2 bd2 | % 11
  bd2 bd4 bd4 | % 12
  bd2 bd2 | % 13
  bd1 | % 14
  bd2 bd2 | % 15
  bd2 bd4 bd4 | % 16
  
  bd2-> bd2 | % 17
  bd1 | % 18
  bd2 bd2 | % 19
  bd2 bd4 bd4 | % 20
  bd2 bd2 | % 21
  bd1 | % 22
  bd2 bd2 | % 23
  bd2 bd4 bd4 | % 24
  
  bd2-> bd2 | % 25
  bd1 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd1 | % 30
  bd2 bd2 | % 31
  bd2-> bd4 bd4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 45" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 45" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Moderato" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*2/2 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 46" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 6/8 \tempo "Allegro" 4. = 68 \mark \default sn8->\mf sn8 sn8 sn8-> sn8 sn8 | % 1
  sn4.-> sn8 sn8 sn8 | % 2
  sn8-> sn8 sn8 sn4.-> | % 3
  sn4.-> sn8 sn8 sn8-> | % 4
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 5
  sn4.-> sn8 sn8 sn8 | % 6
  sn8-> sn8 sn8 sn4.-> | % 7
  r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default r4. sn4.\mp | % 9
  sn4. sn4. | % 10
  sn4. sn8 sn8 sn8 | % 11
  r4. sn8 sn8 sn8-> | % 12
  r4. sn4.\< | % 13
  sn4. sn4. | % 14
  sn4. sn8 sn8 sn8 | % 15
  r4. sn8\! sn8 sn8-> | % 16
  \break
  \mark \default <sn cymc>8->\f sn8 sn8 sn8-> sn8 sn8 | % 17
  sn4.-> sn8 sn8 sn8 | % 18
  sn8-> sn8 sn8 sn4.-> | % 19
  sn4.-> sn8 sn8 sn8-> | % 20
  sn8->\< sn8 sn8 sn8-> sn8 sn8 | % 21
  sn4.-> sn8 sn8 sn8 | % 22
  sn8-> sn8 sn8 sn4.-> | % 23
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default <sn cymc>8->\mf sn8 sn8 sn8-> sn8 sn8 | % 25
  sn4.-> sn8 sn8 sn8 | % 26
  sn8-> sn8 sn8 sn4.-> | % 27
  sn4.-> sn8 sn8 sn8-> | % 28
  sn8->\> sn8 sn8 sn8-> sn8 sn8 | % 29
  sn4.-> sn8 sn8 sn8 | % 30
  sn8->^\markup { \italic "rit." } sn8 sn8 sn4.-> | % 31
  <sn cymc>4.->\!\mp sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 6/8 bd4. bd4. | % 1
  bd4. bd8 r8 bd8 | % 2
  bd4. bd4. | % 3
  bd4. bd8 bd8 r8 | % 4
  bd4. bd4. | % 5
  bd4. bd8 r8 bd8 | % 6
  bd4. bd4. | % 7
  bd4. bd8 bd8 r8 | % 8
  
  bd4. r4. | % 9
  bd4. bd4. | % 10
  bd2. | % 11
  bd4. bd8 bd8 r8 | % 12
  bd4. r4. | % 13
  bd4. bd4. | % 14
  bd2. | % 15
  bd4. bd8 bd8 r8 | % 16
  
  bd4.-> bd4. | % 17
  bd4. bd8 r8 bd8 | % 18
  bd4. bd4. | % 19
  bd4. bd8 bd8 r8 | % 20
  bd4. bd4. | % 21
  bd4. bd8 r8 bd8 | % 22
  bd4. bd4. | % 23
  bd4. bd8 bd8 r8 | % 24
  
  bd4.-> bd4. | % 25
  bd4. bd8 r8 bd8 | % 26
  bd4. bd4. | % 27
  bd4. bd8 bd8 r8 | % 28
  bd4. bd4. | % 29
  bd4. bd8 r8 bd8 | % 30
  bd4. bd4. | % 31
  bd4.-> bd8 bd8 r8 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 47" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 47" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Swing" 4 = 102 \mark \default cymr4\mf cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 1
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 2
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 3
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 4
  cymr4 cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 5
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 6
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 7
  cymr4 cymr8 cymr8 <sn cymr>16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default cymc4->\mp cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 9
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 10
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 11
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 12
  cymr4\< cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 13
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 14
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 15
  cymr4\! cymr8 cymr8 <sn cymr>16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default cymc4->\f cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 17
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 18
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 19
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 20
  cymr4\< cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 21
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 22
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 23
  cymr4\! cymr8 cymr8 <sn cymr>16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default cymc4->\mf cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 25
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 26
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 27
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 28
  cymr4\> cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 29
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 30
  cymr8^\markup { \italic "rit." } sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 31
  cymc4->\!\mp cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd4 r4 bd4 r4 | % 1
  bd4 r2. | % 2
  bd4 r4 bd4 bd4 | % 3
  bd4 r4 bd4 r4 | % 4
  bd4 r4 bd4 r4 | % 5
  bd4 r2. | % 6
  bd4 r4 bd4 bd4 | % 7
  bd4 r4 bd4 r4 | % 8
  
  bd4-> r4 bd4 r4 | % 9
  bd4 r2. | % 10
  bd4 r4 bd4 bd4 | % 11
  bd4 r4 bd4 r4 | % 12
  bd4 r4 bd4 r4 | % 13
  bd4 r2. | % 14
  bd4 r4 bd4 bd4 | % 15
  bd4 r4 bd4 r4 | % 16
  
  bd4-> r4 bd4 r4 | % 17
  bd4 r2. | % 18
  bd4 r4 bd4 bd4 | % 19
  bd4 r4 bd4 r4 | % 20
  bd4 r4 bd4 r4 | % 21
  bd4 r2. | % 22
  bd4 r4 bd4 bd4 | % 23
  bd4 r4 bd4 r4 | % 24
  
  bd4-> r4 bd4 r4 | % 25
  bd4 r2. | % 26
  bd4 r4 bd4 bd4 | % 27
  bd4 r4 bd4 r4 | % 28
  bd4 r4 bd4 r4 | % 29
  bd4 r2. | % 30
  bd4 r4 bd4 bd4 | % 31
  bd4-> r4 bd4 r4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 48" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 49" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 49" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Allegro" 4 = 100 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*2/2 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 50" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Moderato" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\mf r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 51" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 51" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 6/8 \tempo "Jig tempo" 4. = 60 \mark \default sn8->\mf sn8 sn8 sn8-> sn8 sn8 | % 1
  sn4.-> sn8 sn8 sn8 | % 2
  sn8-> sn8 sn8 sn4.-> | % 3
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 | % 4
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 5
  sn4.-> sn8 sn8 sn8 | % 6
  sn8-> sn8 sn8 sn4.-> | % 7
  r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default r4. sn4.\mp | % 9
  sn4. sn4. | % 10
  sn4. sn8 sn8 sn8 | % 11
  r4. sn8 sn8 sn8-> | % 12
  r4. sn4.\< | % 13
  sn4. sn4. | % 14
  sn4. sn8 sn8 sn8 | % 15
  r4. sn8\! sn8 sn8-> | % 16
  \break
  \mark \default <sn cymc>8->\f sn8 sn8 sn8-> sn8 sn8 | % 17
  sn4.-> sn8 sn8 sn8 | % 18
  sn8-> sn8 sn8 sn4.-> | % 19
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 | % 20
  sn8->\< sn8 sn8 sn8-> sn8 sn8 | % 21
  sn4.-> sn8 sn8 sn8 | % 22
  sn8-> sn8 sn8 sn4.-> | % 23
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default <sn cymc>8->\mf sn8 sn8 sn8-> sn8 sn8 | % 25
  sn4.-> sn8 sn8 sn8 | % 26
  sn8-> sn8 sn8 sn4.-> | % 27
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 | % 28
  sn8->\> sn8 sn8 sn8-> sn8 sn8 | % 29
  sn4.-> sn8 sn8 sn8 | % 30
  sn8->^\markup { \italic "rit." } sn8 sn8 sn4.-> | % 31
  <sn cymc>4.->\!\mp sn16 sn16 sn16 sn16 sn16 sn16 | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 6/8 bd4. bd4. | % 1
  bd4. bd8 r8 bd8 | % 2
  bd4. bd4. | % 3
  bd4. bd8 bd8 r8 | % 4
  bd4. bd4. | % 5
  bd4. bd8 r8 bd8 | % 6
  bd4. bd4. | % 7
  bd4. bd8 bd8 r8 | % 8
  
  bd4. r4. | % 9
  bd4. bd4. | % 10
  bd2. | % 11
  bd4. bd8 bd8 r8 | % 12
  bd4. r4. | % 13
  bd4. bd4. | % 14
  bd2. | % 15
  bd4. bd8 bd8 r8 | % 16
  
  bd4.-> bd4. | % 17
  bd4. bd8 r8 bd8 | % 18
  bd4. bd4. | % 19
  bd4. bd8 bd8 r8 | % 20
  bd4. bd4. | % 21
  bd4. bd8 r8 bd8 | % 22
  bd4. bd4. | % 23
  bd4. bd8 bd8 r8 | % 24
  
  bd4.-> bd4. | % 25
  bd4. bd8 r8 bd8 | % 26
  bd4. bd4. | % 27
  bd4. bd8 bd8 r8 | % 28
  bd4. bd4. | % 29
  bd4. bd8 r8 bd8 | % 30
  bd4. bd4. | % 31
  bd4.-> bd8 bd8 r8 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 52" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Easy swing" 4 = 124 \mark \default cymr4\mf cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 1
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 2
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 3
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 4
  cymr4 cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 5
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 6
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 7
  cymr4 cymr8 cymr8 <sn cymr>16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default cymc4->\mp cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 9
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 10
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 11
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 12
  cymr4\< cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 13
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 14
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 15
  cymr4\! cymr8 cymr8 <sn cymr>16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default cymc4->\f cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 17
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 18
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 19
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 20
  cymr4\< cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 21
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 22
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 23
  cymr4\! cymr8 cymr8 <sn cymr>16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default cymc4->\mf cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 25
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 26
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 27
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 28
  cymr4\> cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 29
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 30
  cymr8^\markup { \italic "rit." } sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 31
  cymc4->\!\mp cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd4 bd8 r8 bd4 bd8 r8 | % 1
  bd4 bd8 r8 bd4 bd8 r8 | % 2
  bd4 bd8 r8 bd4 bd8 r8 | % 3
  bd4 bd8 r8 bd4 bd8-- r8 | % 4
  bd4 bd8 r8 bd4 bd8 r8 | % 5
  bd4 bd8 r8 bd4 bd8 r8 | % 6
  bd4 bd8 r8 bd4 bd8 r8 | % 7
  bd4 bd8 r8 bd4 bd8-- r8 | % 8
  
  bd4-> bd8 r8 bd4 bd8 r8 | % 9
  bd4 bd8 r8 bd4 bd8 r8 | % 10
  bd4 bd8 r8 bd4 bd8 r8 | % 11
  bd4 bd8 r8 bd4 bd8-- r8 | % 12
  bd4 bd8 r8 bd4 bd8 r8 | % 13
  bd4 bd8 r8 bd4 bd8 r8 | % 14
  bd4 bd8 r8 bd4 bd8 r8 | % 15
  bd4 bd8 r8 bd4 bd8-- r8 | % 16
  
  bd4-> bd8 r8 bd4 bd8 r8 | % 17
  bd4 bd8 r8 bd4 bd8 r8 | % 18
  bd4 bd8 r8 bd4 bd8 r8 | % 19
  bd4 bd8 r8 bd4 bd8-- r8 | % 20
  bd4 bd8 r8 bd4 bd8 r8 | % 21
  bd4 bd8 r8 bd4 bd8 r8 | % 22
  bd4 bd8 r8 bd4 bd8 r8 | % 23
  bd4 bd8 r8 bd4 bd8-- r8 | % 24
  
  bd4-> bd8 r8 bd4 bd8 r8 | % 25
  bd4 bd8 r8 bd4 bd8 r8 | % 26
  bd4 bd8 r8 bd4 bd8 r8 | % 27
  bd4 bd8 r8 bd4 bd8-- r8 | % 28
  bd4 bd8 r8 bd4 bd8 r8 | % 29
  bd4 bd8 r8 bd4 bd8 r8 | % 30
  bd4 bd8 r8 bd4 bd8 r8 | % 31
  bd4-> bd8 r8 bd4 bd8-- r8 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 53" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 53" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Moderato" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 54" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/4 \tempo "Allegretto" 4 = 86 \mark \default R1*2/4 | % 1
  R1*2/4 | % 2
  R1*2/4 | % 3
  R1*2/4 | % 4
  R1*2/4 | % 5
  R1*2/4 | % 6
  R1*2/4 | % 7
  R1*2/4 | % 8
  \break
  \mark \default r4 sn4\mp | % 9
  sn4 sn4 | % 10
  sn2 | % 11
  r4 sn8 sn8-> | % 12
  r4 sn4\< | % 13
  sn4 sn4 | % 14
  sn2 | % 15
  r4 sn8\! sn8-> | % 16
  \break
  \tempo "Più mosso" 4 = 92 \mark \default cymc4->\mf sn4 | % 17
  sn4 sn4 | % 18
  sn2 | % 19
  r4 sn8 sn8-> | % 20
  r4 sn4\< | % 21
  sn4 sn4 | % 22
  sn2 | % 23
  r4 sn8\! sn8-> | % 24
  \break
  \mark \default r4 sn4\f | % 25
  sn4 sn4 | % 26
  sn2 | % 27
  r4 sn8 sn8-> | % 28
  r4 sn4\> | % 29
  sn4 sn4 | % 30
  sn2^\markup { \italic "rit." } | % 31
  cymc4->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/4 s1*2/4 | % 1
  s1*2/4 | % 2
  s1*2/4 | % 3
  s1*2/4 | % 4
  s1*2/4 | % 5
  s1*2/4 | % 6
  s1*2/4 | % 7
  s1*2/4 | % 8
  
  bd4 r4 | % 9
  bd2 | % 10
  bd4 bd4 | % 11
  bd2 | % 12
  bd4 r4 | % 13
  bd2 | % 14
  bd4 bd4 | % 15
  bd2 | % 16
  
  R1*2/4 | % 17
  bd2 | % 18
  bd4 bd4 | % 19
  bd2 | % 20
  bd4 r4 | % 21
  bd2 | % 22
  bd4 bd4 | % 23
  bd2 | % 24
  
  bd4 r4 | % 25
  bd2 | % 26
  bd4 bd4 | % 27
  bd2 | % 28
  bd4 r4 | % 29
  bd2 | % 30
  bd4 bd4 | % 31
  R1*2/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 55" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 55" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Allegro" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 56" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Moderato" 4 = 60 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\mf r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*2/2 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 57" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 57" opus = "You set the pace. Snare: crisp quarter notes with strong accents on beat 1, and the fill at the end of each phrase leads into the next. Bass drum: two steps per bar, together with the tuba. Aux (crash or any bright sound) on the marked downbeats. Everything gets louder to the last phrase." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "March" 4 = 114 \mark \default sn4->\mf sn4 sn4-> sn4 | % 1
  sn4.-> sn8 sn4-> sn4 | % 2
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 3
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 4
  sn4-> sn4 sn4-> sn4 | % 5
  sn4.-> sn8 sn4-> sn4 | % 6
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 7
  sn4-> sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default <sn cymc>4->\f sn4 sn4-> sn4 | % 9
  sn4.-> sn8 sn4-> sn4 | % 10
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 11
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 12
  sn4->\< sn4 sn4-> sn4 | % 13
  sn4.-> sn8 sn4-> sn4 | % 14
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 15
  sn4->\! sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default <sn cymc>4-> sn4 sn4-> sn4 | % 17
  sn4.-> sn8 sn4-> sn4 | % 18
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 19
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 20
  sn4->\< sn4 sn4-> sn4 | % 21
  sn4.-> sn8 sn4-> sn4 | % 22
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 23
  sn4->\! sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default <sn cymc>4->\ff sn4 sn4-> sn4 | % 25
  sn4.-> sn8 sn4-> sn4 | % 26
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 27
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 28
  sn4->\> sn4 sn4-> sn4 | % 29
  sn4.-> sn8 sn4-> sn4 | % 30
  sn4->^\markup { \italic "rit." } sn8 sn8 <sn cymr>4-> sn8 sn8 | % 31
  <sn cymc>4->\!\mp sn4 sn8 sn8 sn8 sn8 | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 bd2 bd2 | % 1
  bd2 bd4 bd4 | % 2
  bd2 bd2 | % 3
  bd2 bd4 bd4 | % 4
  bd2 bd2 | % 5
  bd2 bd4 bd4 | % 6
  bd2 bd2 | % 7
  bd2 bd4 bd4 | % 8
  
  bd2-> bd2 | % 9
  bd2 bd4 bd4 | % 10
  bd2 bd2 | % 11
  bd2 bd4 bd4 | % 12
  bd2 bd2 | % 13
  bd2 bd4 bd4 | % 14
  bd2 bd2 | % 15
  bd2 bd4 bd4 | % 16
  
  bd2-> bd2 | % 17
  bd2 bd4 bd4 | % 18
  bd2 bd2 | % 19
  bd2 bd4 bd4 | % 20
  bd2 bd2 | % 21
  bd2 bd4 bd4 | % 22
  bd2 bd2 | % 23
  bd2 bd4 bd4 | % 24
  
  bd2-> bd2 | % 25
  bd2 bd4 bd4 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd2 bd2 | % 31
  bd2-> bd4 bd4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 58" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default r4 sn4\mp sn4 | % 9
  sn4 sn4 sn4 | % 10
  sn4 r4 sn4 | % 11
  r2 sn8 sn8-> | % 12
  r4 sn4\< sn4 | % 13
  sn4 sn4 sn4 | % 14
  sn4 r4 sn4 | % 15
  r2 sn8\! sn8-> | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default cymc4->\mf sn4 sn4 | % 17
  sn4 sn4 sn4 | % 18
  sn4 r4 sn4 | % 19
  r2 sn8 sn8-> | % 20
  r4 sn4\< sn4 | % 21
  sn4 sn4 sn4 | % 22
  sn4 r4 sn4 | % 23
  r2 sn8\! sn8-> | % 24
  \break
  \mark \default r4 sn4\f sn4 | % 25
  sn4 sn4 sn4 | % 26
  sn4 r4 sn4 | % 27
  r2 sn8 sn8-> | % 28
  r4 sn4\> sn4 | % 29
  sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } r4 sn4 | % 31
  cymc2->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd4 r2 | % 9
  bd2 r4 | % 10
  bd4 r4 bd4 | % 11
  bd2. | % 12
  bd4 r2 | % 13
  bd2 r4 | % 14
  bd4 r4 bd4 | % 15
  bd2. | % 16
  
  R1*3/4 | % 17
  bd2 r4 | % 18
  bd4 r4 bd4 | % 19
  bd2. | % 20
  bd4 r2 | % 21
  bd2 r4 | % 22
  bd4 r4 bd4 | % 23
  bd2. | % 24
  
  bd4 r2 | % 25
  bd2 r4 | % 26
  bd4 r4 bd4 | % 27
  bd2. | % 28
  bd4 r2 | % 29
  bd2 r4 | % 30
  bd4 r4 bd4 | % 31
  R1*3/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 59" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 59" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Allegretto" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 60" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Medium swing" 4 = 106 \mark \default cymr4\mf cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 1
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 2
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 3
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 4
  cymr4 cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 5
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 6
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 7
  cymr4 cymr8 cymr8 <sn cymr>16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default cymc4->\mp cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 9
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 10
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 11
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 12
  cymr4\< cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 13
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 14
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 15
  cymr4\! cymr8 cymr8 <sn cymr>16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default cymc4->\f cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 17
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 18
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 19
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 20
  cymr4\< cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 21
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 22
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 23
  cymr4\! cymr8 cymr8 <sn cymr>16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default cymc4->\mf cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 25
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 26
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 27
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 28
  cymr4\> cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 29
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 30
  cymr8^\markup { \italic "rit." } sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 31
  cymc4->\!\mp cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd4 bd8 r8 bd4 bd8 r8 | % 1
  bd4 bd8 r8 bd4 bd8 r8 | % 2
  bd4 bd8 r8 bd4 bd8 r8 | % 3
  bd4 bd8 r8 bd4 bd8-- r8 | % 4
  bd4 bd8 r8 bd4 bd8 r8 | % 5
  bd4 bd8 r8 bd4 bd8 r8 | % 6
  bd4 bd8 r8 bd4 bd8 r8 | % 7
  bd4 bd8 r8 bd4 bd8-- r8 | % 8
  
  bd4-> bd8 r8 bd4 bd8 r8 | % 9
  bd4 bd8 r8 bd4 bd8 r8 | % 10
  bd4 bd8 r8 bd4 bd8 r8 | % 11
  bd4 bd8 r8 bd4 bd8-- r8 | % 12
  bd4 bd8 r8 bd4 bd8 r8 | % 13
  bd4 bd8 r8 bd4 bd8 r8 | % 14
  bd4 bd8 r8 bd4 bd8 r8 | % 15
  bd4 bd8 r8 bd4 bd8-- r8 | % 16
  
  bd4-> bd8 r8 bd4 bd8 r8 | % 17
  bd4 bd8 r8 bd4 bd8 r8 | % 18
  bd4 bd8 r8 bd4 bd8 r8 | % 19
  bd4 bd8 r8 bd4 bd8-- r8 | % 20
  bd4 bd8 r8 bd4 bd8 r8 | % 21
  bd4 bd8 r8 bd4 bd8 r8 | % 22
  bd4 bd8 r8 bd4 bd8 r8 | % 23
  bd4 bd8 r8 bd4 bd8-- r8 | % 24
  
  bd4-> bd8 r8 bd4 bd8 r8 | % 25
  bd4 bd8 r8 bd4 bd8 r8 | % 26
  bd4 bd8 r8 bd4 bd8 r8 | % 27
  bd4 bd8 r8 bd4 bd8-- r8 | % 28
  bd4 bd8 r8 bd4 bd8 r8 | % 29
  bd4 bd8 r8 bd4 bd8 r8 | % 30
  bd4 bd8 r8 bd4 bd8 r8 | % 31
  bd4-> bd8 r8 bd4 bd8-- r8 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 61" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 61" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 6/8 \tempo "Allegro" 4. = 70 \mark \default sn8->\mf sn8 sn8 sn8-> sn8 sn8 | % 1
  sn4.-> sn8 sn8 sn8 | % 2
  sn8-> sn8 sn8 sn4.-> | % 3
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 | % 4
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 5
  sn4.-> sn8 sn8 sn8 | % 6
  sn8-> sn8 sn8 sn4.-> | % 7
  r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default r4. sn4.\mp | % 9
  sn4. sn4. | % 10
  sn4. sn8 sn8 sn8 | % 11
  r4. sn8 sn8 sn8-> | % 12
  r4. sn4.\< | % 13
  sn4. sn4. | % 14
  sn4. sn8 sn8 sn8 | % 15
  r4. sn8\! sn8 sn8-> | % 16
  \break
  \mark \default <sn cymc>8->\f sn8 sn8 sn8-> sn8 sn8 | % 17
  sn4.-> sn8 sn8 sn8 | % 18
  sn8-> sn8 sn8 sn4.-> | % 19
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 | % 20
  sn8->\< sn8 sn8 sn8-> sn8 sn8 | % 21
  sn4.-> sn8 sn8 sn8 | % 22
  sn8-> sn8 sn8 sn4.-> | % 23
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default <sn cymc>8->\mf sn8 sn8 sn8-> sn8 sn8 | % 25
  sn4.-> sn8 sn8 sn8 | % 26
  sn8-> sn8 sn8 sn4.-> | % 27
  sn4.-> sn16 sn16 sn16 sn16 sn16 sn16 | % 28
  sn8->\> sn8 sn8 sn8-> sn8 sn8 | % 29
  sn4.-> sn8 sn8 sn8 | % 30
  sn8->^\markup { \italic "rit." } sn8 sn8 sn4.-> | % 31
  <sn cymc>4.->\!\mp sn16 sn16 sn16 sn16 sn16 sn16 | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 6/8 bd4. bd4. | % 1
  bd4. bd8 r8 bd8 | % 2
  bd4. bd4. | % 3
  bd4. bd8 bd8 r8 | % 4
  bd4. bd4. | % 5
  bd4. bd8 r8 bd8 | % 6
  bd4. bd4. | % 7
  bd4. bd8 bd8 r8 | % 8
  
  bd4. r4. | % 9
  bd4. bd4. | % 10
  bd2. | % 11
  bd4. bd8 bd8 r8 | % 12
  bd4. r4. | % 13
  bd4. bd4. | % 14
  bd2. | % 15
  bd4. bd8 bd8 r8 | % 16
  
  bd4.-> bd4. | % 17
  bd4. bd8 r8 bd8 | % 18
  bd4. bd4. | % 19
  bd4. bd8 bd8 r8 | % 20
  bd4. bd4. | % 21
  bd4. bd8 r8 bd8 | % 22
  bd4. bd4. | % 23
  bd4. bd8 bd8 r8 | % 24
  
  bd4.-> bd4. | % 25
  bd4. bd8 r8 bd8 | % 26
  bd4. bd4. | % 27
  bd4. bd8 bd8 r8 | % 28
  bd4. bd4. | % 29
  bd4. bd8 r8 bd8 | % 30
  bd4. bd4. | % 31
  bd4.-> bd8 bd8 r8 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 62" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Tempo di valse" 4 = 108 \mark \default r4 sn4-.\mp sn4-. | % 1
  r4 sn8-. sn8 sn4-. | % 2
  r4 sn4-. sn8 sn8 | % 3
  r4 sn4-. sn16 sn16 sn16 sn16 | % 4
  r4 sn4-. sn4-. | % 5
  r4 sn8-. sn8 sn4-. | % 6
  r4 sn4-. sn8 sn8 | % 7
  r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default cymc4->\mf sn4-. sn4-. | % 9
  r4 sn8-. sn8 sn4-. | % 10
  r4 sn4-. sn8 sn8 | % 11
  r4 sn4-. sn16 sn16 sn16 sn16 | % 12
  r4 sn4-.\< sn4-. | % 13
  r4 sn8-. sn8 sn4-. | % 14
  r4 sn4-. sn8 sn8 | % 15
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default cymc4->\f sn4-. sn4-. | % 17
  r4 sn8-. sn8 sn4-. | % 18
  r4 sn4-. sn8 sn8 | % 19
  r4 sn4-. sn16 sn16 sn16 sn16 | % 20
  r4 sn4-.\< sn4-. | % 21
  r4 sn8-. sn8 sn4-. | % 22
  r4 sn4-. sn8 sn8 | % 23
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default r4 sn4\mf sn4 | % 25
  sn4 sn4 sn4 | % 26
  sn4 r4 sn4 | % 27
  r2 sn8 sn8-> | % 28
  r4 sn4\> sn4 | % 29
  sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } r4 sn4 | % 31
  cymc2->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 bd4 r2 | % 1
  bd4 r4 bd4-- | % 2
  bd4 r2 | % 3
  bd4 r4 bd4-- | % 4
  bd4 r2 | % 5
  bd4 r4 bd4-- | % 6
  bd4 r2 | % 7
  bd4 r4 bd4-- | % 8
  
  bd4-> r2 | % 9
  bd4 r4 bd4-- | % 10
  bd4 r2 | % 11
  bd4 r4 bd4-- | % 12
  bd4 r2 | % 13
  bd4 r4 bd4-- | % 14
  bd4 r2 | % 15
  bd4 r4 bd4-- | % 16
  
  bd4-> r2 | % 17
  bd4 r4 bd4-- | % 18
  bd4 r2 | % 19
  bd4 r4 bd4-- | % 20
  bd4 r2 | % 21
  bd4 r4 bd4-- | % 22
  bd4 r2 | % 23
  bd4 r4 bd4-- | % 24
  
  bd4 r2 | % 25
  bd2 r4 | % 26
  bd4 r4 bd4 | % 27
  bd2. | % 28
  bd4 r2 | % 29
  bd2 r4 | % 30
  bd4 r4 bd4 | % 31
  R1*3/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 63" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 63" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Adagio" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default r4 sn4\mp sn4 | % 9
  sn4 sn4 sn4 | % 10
  sn4 r4 sn4 | % 11
  r2 sn8 sn8-> | % 12
  r4 sn4\< sn4 | % 13
  sn4 sn4 sn4 | % 14
  sn4 r4 sn4 | % 15
  r2 sn8\! sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 sn4 | % 17
  sn4 sn4 sn4 | % 18
  sn4 r4 sn4 | % 19
  r2 sn8 sn8-> | % 20
  r4 sn4\< sn4 | % 21
  sn4 sn4 sn4 | % 22
  sn4 r4 sn4 | % 23
  r2 sn8\! sn8-> | % 24
  \break
  \mark \default r4 sn4\f sn4 | % 25
  sn4 sn4 sn4 | % 26
  sn4 r4 sn4 | % 27
  r2 sn8 sn8-> | % 28
  r4 sn4\> sn4 | % 29
  sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } r4 sn4 | % 31
  cymc2->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd4 r2 | % 9
  bd2 r4 | % 10
  bd4 r4 bd4 | % 11
  bd2. | % 12
  bd4 r2 | % 13
  bd2 r4 | % 14
  bd4 r4 bd4 | % 15
  bd2. | % 16
  
  R1*3/4 | % 17
  bd2 r4 | % 18
  bd4 r4 bd4 | % 19
  bd2. | % 20
  bd4 r2 | % 21
  bd2 r4 | % 22
  bd4 r4 bd4 | % 23
  bd2. | % 24
  
  bd4 r2 | % 25
  bd2 r4 | % 26
  bd4 r4 bd4 | % 27
  bd2. | % 28
  bd4 r2 | % 29
  bd2 r4 | % 30
  bd4 r4 bd4 | % 31
  R1*3/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 64" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Bossa nova" 4 = 104 \mark \default ss8\mf r4 <ss cymr>8-- r4 ss8 cymr8-- | % 1
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 2
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 3
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 4
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 5
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 6
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 7
  r4 ss8 cymr8-- sn16 sn16 sn16 sn16 sn16 sn16 <sn cymr>16-- sn16 | % 8
  \break
  \mark \default <ss cymc>8->\mp r4 <ss cymr>8-- r4 ss8 cymr8-- | % 9
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 10
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 11
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 12
  ss8\< r4 <ss cymr>8-- r4 ss8 cymr8-- | % 13
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 14
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 15
  r4 ss8\! cymr8-- sn16 sn16 sn16 sn16 sn16 sn16 <sn cymr>16-- sn16 | % 16
  \break
  \tempo "Più mosso" 4 = 112 \mark \default <ss cymc>8->\mf r4 <ss cymr>8-- r4 ss8 cymr8-- | % 17
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 18
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 19
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 20
  ss8\< r4 <ss cymr>8-- r4 ss8 cymr8-- | % 21
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 22
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 23
  r4 ss8\! cymr8-- sn16 sn16 sn16 sn16 sn16 sn16 <sn cymr>16-- sn16 | % 24
  \break
  \mark \default <ss cymc>8->\f r4 <ss cymr>8-- r4 ss8 cymr8-- | % 25
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 26
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 27
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 28
  ss8\> r4 <ss cymr>8-- r4 ss8 cymr8-- | % 29
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 30
  ss8^\markup { \italic "rit." } r4 <ss cymr>8-- r4 ss8 cymr8-- | % 31
  cymc4->\!\mp ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd4 r8 bd8-- bd4 r8 bd8-- | % 1
  bd4 r8 bd8-- bd4 bd8 r8 | % 2
  bd4 r8 bd8-- bd4 r8 bd8-- | % 3
  bd4 r8 bd8-- bd4 bd8 r8 | % 4
  bd4 r8 bd8-- bd4 r8 bd8-- | % 5
  bd4 r8 bd8-- bd4 bd8 r8 | % 6
  bd4 r8 bd8-- bd4 r8 bd8-- | % 7
  bd4 r8 bd8-- bd4 bd8 r8 | % 8
  
  bd4-> r8 bd8-- bd4 r8 bd8-- | % 9
  bd4 r8 bd8-- bd4 bd8 r8 | % 10
  bd4 r8 bd8-- bd4 r8 bd8-- | % 11
  bd4 r8 bd8-- bd4 bd8 r8 | % 12
  bd4 r8 bd8-- bd4 r8 bd8-- | % 13
  bd4 r8 bd8-- bd4 bd8 r8 | % 14
  bd4 r8 bd8-- bd4 r8 bd8-- | % 15
  bd4 r8 bd8-- bd4 bd8 r8 | % 16
  
  bd4-> r8 bd8-- bd4 r8 bd8-- | % 17
  bd4 r8 bd8-- bd4 bd8 r8 | % 18
  bd4 r8 bd8-- bd4 r8 bd8-- | % 19
  bd4 r8 bd8-- bd4 bd8 r8 | % 20
  bd4 r8 bd8-- bd4 r8 bd8-- | % 21
  bd4 r8 bd8-- bd4 bd8 r8 | % 22
  bd4 r8 bd8-- bd4 r8 bd8-- | % 23
  bd4 r8 bd8-- bd4 bd8 r8 | % 24
  
  bd4-> r8 bd8-- bd4 r8 bd8-- | % 25
  bd4 r8 bd8-- bd4 bd8 r8 | % 26
  bd4 r8 bd8-- bd4 r8 bd8-- | % 27
  bd4 r8 bd8-- bd4 bd8 r8 | % 28
  bd4 r8 bd8-- bd4 r8 bd8-- | % 29
  bd4 r8 bd8-- bd4 bd8 r8 | % 30
  bd4 r8 bd8-- bd4 r8 bd8-- | % 31
  bd4-> r8 bd8-- bd4 bd8 r8 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 65" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 65" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Allegretto" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*2/2 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 66" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Medium swing" 4 = 124 \mark \default cymr4\mf cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 1
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 2
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 3
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 4
  cymr4 cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 5
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 6
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 7
  cymr4 cymr8 cymr8 <sn cymr>16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default cymc4->\mp cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 9
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 10
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 11
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 12
  cymr4\< cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 13
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 14
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 15
  cymr4\! cymr8 cymr8 <sn cymr>16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default cymc4->\f cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 17
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 18
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 19
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 20
  cymr4\< cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 21
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 22
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 23
  cymr4\! cymr8 cymr8 <sn cymr>16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default cymc4->\mf cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 25
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 26
  cymr8 sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 27
  cymr4 cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 28
  cymr4\> cymr8 <sn cymr>8-. cymr4 cymr8 <sn cymr>8-. | % 29
  cymr4 cymr8 <sn cymr>8-. cymr8 sn8-. cymr8 <sn cymr>8-. | % 30
  cymr8^\markup { \italic "rit." } sn8-. cymr8 <sn cymr>8-. cymr4 <sn cymr>8-> r8 | % 31
  cymc4->\!\mp cymr8 cymr8 \tuplet 3/2 { <sn cymr>4 sn4 sn4-> } | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd4 bd8 r8 bd4 bd8 r8 | % 1
  bd4 bd8 r8 bd4 bd8 r8 | % 2
  bd4 bd8 r8 bd4 bd8 r8 | % 3
  bd4 bd8 r8 bd4 bd8-- r8 | % 4
  bd4 bd8 r8 bd4 bd8 r8 | % 5
  bd4 bd8 r8 bd4 bd8 r8 | % 6
  bd4 bd8 r8 bd4 bd8 r8 | % 7
  bd4 bd8 r8 bd4 bd8-- r8 | % 8
  
  bd4-> bd8 r8 bd4 bd8 r8 | % 9
  bd4 bd8 r8 bd4 bd8 r8 | % 10
  bd4 bd8 r8 bd4 bd8 r8 | % 11
  bd4 bd8 r8 bd4 bd8-- r8 | % 12
  bd4 bd8 r8 bd4 bd8 r8 | % 13
  bd4 bd8 r8 bd4 bd8 r8 | % 14
  bd4 bd8 r8 bd4 bd8 r8 | % 15
  bd4 bd8 r8 bd4 bd8-- r8 | % 16
  
  bd4-> bd8 r8 bd4 bd8 r8 | % 17
  bd4 bd8 r8 bd4 bd8 r8 | % 18
  bd4 bd8 r8 bd4 bd8 r8 | % 19
  bd4 bd8 r8 bd4 bd8-- r8 | % 20
  bd4 bd8 r8 bd4 bd8 r8 | % 21
  bd4 bd8 r8 bd4 bd8 r8 | % 22
  bd4 bd8 r8 bd4 bd8 r8 | % 23
  bd4 bd8 r8 bd4 bd8-- r8 | % 24
  
  bd4-> bd8 r8 bd4 bd8 r8 | % 25
  bd4 bd8 r8 bd4 bd8 r8 | % 26
  bd4 bd8 r8 bd4 bd8 r8 | % 27
  bd4 bd8 r8 bd4 bd8-- r8 | % 28
  bd4 bd8 r8 bd4 bd8 r8 | % 29
  bd4 bd8 r8 bd4 bd8 r8 | % 30
  bd4 bd8 r8 bd4 bd8 r8 | % 31
  bd4-> bd8 r8 bd4 bd8-- r8 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 67" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 67" opus = "You set the pace. Snare: crisp quarter notes with strong accents on beat 1, and the fill at the end of each phrase leads into the next. Bass drum: two steps per bar, together with the tuba. Aux (crash or any bright sound) on the marked downbeats. Everything gets louder to the last phrase." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/4 \tempo "Alla marcia" 4 = 100 \mark \default sn8->\mf sn8 sn8-> sn8 | % 1
  sn8.-> sn16 sn8-> sn8 | % 2
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 3
  sn8-> sn8 sn16 sn16 sn16 sn16 | % 4
  sn8-> sn8 sn8-> sn8 | % 5
  sn8.-> sn16 sn8-> sn8 | % 6
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 7
  sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default <sn cymc>8->\f sn8 sn8-> sn8 | % 9
  sn8.-> sn16 sn8-> sn8 | % 10
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 11
  sn8-> sn8 sn16 sn16 sn16 sn16 | % 12
  sn8->\< sn8 sn8-> sn8 | % 13
  sn8.-> sn16 sn8-> sn8 | % 14
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 15
  sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default <sn cymc>8-> sn8 sn8-> sn8 | % 17
  sn8.-> sn16 sn8-> sn8 | % 18
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 19
  sn8-> sn8 sn16 sn16 sn16 sn16 | % 20
  sn8->\< sn8 sn8-> sn8 | % 21
  sn8.-> sn16 sn8-> sn8 | % 22
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 23
  sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default <sn cymc>8->\ff sn8 sn8-> sn8 | % 25
  sn8.-> sn16 sn8-> sn8 | % 26
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 27
  sn8-> sn8 sn16 sn16 sn16 sn16 | % 28
  sn8->\> sn8 sn8-> sn8 | % 29
  sn8.-> sn16 sn8-> sn8 | % 30
  sn8->^\markup { \italic "rit." } sn16 sn16 <sn cymr>8-> sn16 sn16 | % 31
  <sn cymc>8->\!\mp sn8 sn16 sn16 sn16 sn16 | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/4 bd4 bd4 | % 1
  bd4 bd8 bd8 | % 2
  bd4 bd4 | % 3
  bd4 bd8 bd8 | % 4
  bd4 bd4 | % 5
  bd4 bd8 bd8 | % 6
  bd4 bd4 | % 7
  bd4 bd8 bd8 | % 8
  
  bd4-> bd4 | % 9
  bd4 bd8 bd8 | % 10
  bd4 bd4 | % 11
  bd4 bd8 bd8 | % 12
  bd4 bd4 | % 13
  bd4 bd8 bd8 | % 14
  bd4 bd4 | % 15
  bd4 bd8 bd8 | % 16
  
  bd4-> bd4 | % 17
  bd4 bd8 bd8 | % 18
  bd4 bd4 | % 19
  bd4 bd8 bd8 | % 20
  bd4 bd4 | % 21
  bd4 bd8 bd8 | % 22
  bd4 bd4 | % 23
  bd4 bd8 bd8 | % 24
  
  bd4-> bd4 | % 25
  bd4 bd8 bd8 | % 26
  bd4 bd4 | % 27
  bd4 bd8 bd8 | % 28
  bd4 bd4 | % 29
  bd4 bd8 bd8 | % 30
  bd4 bd4 | % 31
  bd4-> bd8 bd8 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 68" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Moderato" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 69" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 69" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Moderato" 4 = 100 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*2/2 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 70" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Moderato waltz" 4 = 116 \mark \default r4 sn4-.\mp sn4-. | % 1
  r4 sn8-. sn8 sn4-. | % 2
  r4 sn4-. sn8 sn8 | % 3
  r4 sn4-. sn16 sn16 sn16 sn16 | % 4
  r4 sn4-. sn4-. | % 5
  r4 sn8-. sn8 sn4-. | % 6
  r4 sn4-. sn8 sn8 | % 7
  r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default cymc4->\mf sn4-. sn4-. | % 9
  r4 sn8-. sn8 sn4-. | % 10
  r4 sn4-. sn8 sn8 | % 11
  r4 sn4-. sn16 sn16 sn16 sn16 | % 12
  r4 sn4-.\< sn4-. | % 13
  r4 sn8-. sn8 sn4-. | % 14
  r4 sn4-. sn8 sn8 | % 15
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default cymc4->\f sn4-. sn4-. | % 17
  r4 sn8-. sn8 sn4-. | % 18
  r4 sn4-. sn8 sn8 | % 19
  r4 sn4-. sn16 sn16 sn16 sn16 | % 20
  r4 sn4-.\< sn4-. | % 21
  r4 sn8-. sn8 sn4-. | % 22
  r4 sn4-. sn8 sn8 | % 23
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default r4 sn4\mf sn4 | % 25
  sn4 sn4 sn4 | % 26
  sn4 r4 sn4 | % 27
  r2 sn8 sn8-> | % 28
  r4 sn4\> sn4 | % 29
  sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } r4 sn4 | % 31
  cymc2->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 bd4 r2 | % 1
  bd4 r4 bd4-- | % 2
  bd4 r2 | % 3
  bd4 r4 bd4-- | % 4
  bd4 r2 | % 5
  bd4 r4 bd4-- | % 6
  bd4 r2 | % 7
  bd4 r4 bd4-- | % 8
  
  bd4-> r2 | % 9
  bd4 r4 bd4-- | % 10
  bd4 r2 | % 11
  bd4 r4 bd4-- | % 12
  bd4 r2 | % 13
  bd4 r4 bd4-- | % 14
  bd4 r2 | % 15
  bd4 r4 bd4-- | % 16
  
  bd4-> r2 | % 17
  bd4 r4 bd4-- | % 18
  bd4 r2 | % 19
  bd4 r4 bd4-- | % 20
  bd4 r2 | % 21
  bd4 r4 bd4-- | % 22
  bd4 r2 | % 23
  bd4 r4 bd4-- | % 24
  
  bd4 r2 | % 25
  bd2 r4 | % 26
  bd4 r4 bd4 | % 27
  bd2. | % 28
  bd4 r2 | % 29
  bd2 r4 | % 30
  bd4 r4 bd4 | % 31
  R1*3/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 71" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 71" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Rhumba" 4 = 102 \mark \default ss8\mf r4 <ss cymr>8-- r4 ss8 cymr8-- | % 1
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 2
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 3
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 4
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 5
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 6
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 7
  r4 ss8 cymr8-- sn16 sn16 sn16 sn16 sn16 sn16 <sn cymr>16-- sn16 | % 8
  \break
  \mark \default <ss cymc>8->\mp r4 <ss cymr>8-- r4 ss8 cymr8-- | % 9
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 10
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 11
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 12
  ss8\< r4 <ss cymr>8-- r4 ss8 cymr8-- | % 13
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 14
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 15
  r4 ss8\! cymr8-- sn16 sn16 sn16 sn16 sn16 sn16 <sn cymr>16-- sn16 | % 16
  \break
  \mark \default <ss cymc>8->\mf r4 <ss cymr>8-- r4 ss8 cymr8-- | % 17
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 18
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 19
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 20
  ss8\< r4 <ss cymr>8-- r4 ss8 cymr8-- | % 21
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 22
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 23
  r4 ss8\! cymr8-- sn16 sn16 sn16 sn16 sn16 sn16 <sn cymr>16-- sn16 | % 24
  \break
  \mark \default <ss cymc>8->\f r4 <ss cymr>8-- r4 ss8 cymr8-- | % 25
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 26
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 27
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 28
  ss8\> r4 <ss cymr>8-- r4 ss8 cymr8-- | % 29
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 30
  ss8^\markup { \italic "rit." } r4 <ss cymr>8-- r4 ss8 cymr8-- | % 31
  cymc4->\!\mp ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd4 r8 bd8-- bd4 r8 bd8-- | % 1
  bd4 r8 bd8-- bd4 bd8 r8 | % 2
  bd4 r8 bd8-- bd4 r8 bd8-- | % 3
  bd4 r8 bd8-- bd4 bd8 r8 | % 4
  bd4 r8 bd8-- bd4 r8 bd8-- | % 5
  bd4 r8 bd8-- bd4 bd8 r8 | % 6
  bd4 r8 bd8-- bd4 r8 bd8-- | % 7
  bd4 r8 bd8-- bd4 bd8 r8 | % 8
  
  bd4-> r8 bd8-- bd4 r8 bd8-- | % 9
  bd4 r8 bd8-- bd4 bd8 r8 | % 10
  bd4 r8 bd8-- bd4 r8 bd8-- | % 11
  bd4 r8 bd8-- bd4 bd8 r8 | % 12
  bd4 r8 bd8-- bd4 r8 bd8-- | % 13
  bd4 r8 bd8-- bd4 bd8 r8 | % 14
  bd4 r8 bd8-- bd4 r8 bd8-- | % 15
  bd4 r8 bd8-- bd4 bd8 r8 | % 16
  
  bd4-> r8 bd8-- bd4 r8 bd8-- | % 17
  bd4 r8 bd8-- bd4 bd8 r8 | % 18
  bd4 r8 bd8-- bd4 r8 bd8-- | % 19
  bd4 r8 bd8-- bd4 bd8 r8 | % 20
  bd4 r8 bd8-- bd4 r8 bd8-- | % 21
  bd4 r8 bd8-- bd4 bd8 r8 | % 22
  bd4 r8 bd8-- bd4 r8 bd8-- | % 23
  bd4 r8 bd8-- bd4 bd8 r8 | % 24
  
  bd4-> r8 bd8-- bd4 r8 bd8-- | % 25
  bd4 r8 bd8-- bd4 bd8 r8 | % 26
  bd4 r8 bd8-- bd4 r8 bd8-- | % 27
  bd4 r8 bd8-- bd4 bd8 r8 | % 28
  bd4 r8 bd8-- bd4 r8 bd8-- | % 29
  bd4 r8 bd8-- bd4 bd8 r8 | % 30
  bd4 r8 bd8-- bd4 r8 bd8-- | % 31
  bd4-> r8 bd8-- bd4 bd8 r8 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 72" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Driving rock" 4 = 126 \mark \default cymr4\mf <sn cymr>4-> cymr4 <sn cymr>4-> | % 1
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 2
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 3
  cymr4 <sn cymr>4-> cymr8 r8 <sn cymr>16 sn16 sn16 sn16-> | % 4
  cymr4 <sn cymr>4-> cymr4 <sn cymr>4-> | % 5
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 6
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 7
  cymr4 <sn cymr>4-> <sn cymr>16 sn16 sn16 sn16 <sn cymr>16 sn16 sn16 sn16 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 126 \mark \default cymc4->\mp sn4-. sn4-. | % 9
  r4 sn8-. sn8 sn4-. | % 10
  r4 sn4-. sn8 sn8 | % 11
  r4 sn4-. sn16 sn16 sn16 sn16 | % 12
  r4 sn4-.\< sn4-. | % 13
  r4 sn8-. sn8 sn4-. | % 14
  r4 sn4-. sn8 sn8 | % 15
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 136 \mark \default cymc4->\f <sn cymr>4-> cymr4 <sn cymr>4-> | % 17
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 18
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 19
  cymr4 <sn cymr>4-> cymr8 r8 <sn cymr>16 sn16 sn16 sn16-> | % 20
  cymr4\< <sn cymr>4-> cymr4 <sn cymr>4-> | % 21
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 22
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 23
  cymr4\! <sn cymr>4-> <sn cymr>16 sn16 sn16 sn16 <sn cymr>16 sn16 sn16 sn16 | % 24
  \break
  \mark \default cymc4->\ff <sn cymr>4-> cymr4 <sn cymr>4-> | % 25
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 26
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 27
  cymr4 <sn cymr>4-> cymr8 r8 <sn cymr>16 sn16 sn16 sn16-> | % 28
  cymr4\> <sn cymr>4-> cymr4 <sn cymr>4-> | % 29
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 30
  cymr8^\markup { \italic "rit." } sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 31
  cymc4->\!\mp <sn cymr>4-> cymr8 r8 <sn cymr>16 sn16 sn16 sn16-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd4 r4 bd4 r4 | % 1
  bd4 r8 bd8 bd4 r4 | % 2
  bd8 bd8 r4 bd4 bd4 | % 3
  bd4 r4 bd8 bd8 r4 | % 4
  bd4 r4 bd4 r4 | % 5
  bd4 r8 bd8 bd4 r4 | % 6
  bd8 bd8 r4 bd4 bd4 | % 7
  bd4 r4 bd8 bd8 r4 | % 8
  
  \time 3/4 bd4-> r2 | % 9
  bd4 r4 bd4-- | % 10
  bd4 r2 | % 11
  bd4 r4 bd4-- | % 12
  bd4 r2 | % 13
  bd4 r4 bd4-- | % 14
  bd4 r2 | % 15
  bd4 r4 bd4-- | % 16
  
  \time 4/4 bd4-> r4 bd4 r4 | % 17
  bd4 r8 bd8 bd4 r4 | % 18
  bd8 bd8 r4 bd4 bd4 | % 19
  bd4 r4 bd8 bd8 r4 | % 20
  bd4 r4 bd4 r4 | % 21
  bd4 r8 bd8 bd4 r4 | % 22
  bd8 bd8 r4 bd4 bd4 | % 23
  bd4 r4 bd8 bd8 r4 | % 24
  
  bd4-> r4 bd4 r4 | % 25
  bd4 r8 bd8 bd4 r4 | % 26
  bd8 bd8 r4 bd4 bd4 | % 27
  bd4 r4 bd8 bd8 r4 | % 28
  bd4 r4 bd4 r4 | % 29
  bd4 r8 bd8 bd4 r4 | % 30
  bd8 bd8 r4 bd4 bd4 | % 31
  bd4-> r4 bd8 bd8 r4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 73" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 73" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 62 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 74" opus = "You set the pace. Snare: crisp quarter notes with strong accents on beat 1, and the fill at the end of each phrase leads into the next. Bass drum: two steps per bar, together with the tuba. Aux (crash or any bright sound) on the marked downbeats. Everything gets louder to the last phrase." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Tempo di marcia" 4 = 112 \mark \default sn4->\mf sn4 sn4-> sn4 | % 1
  sn4.-> sn8 sn4-> sn4 | % 2
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 3
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 4
  sn4-> sn4 sn4-> sn4 | % 5
  sn4.-> sn8 sn4-> sn4 | % 6
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 7
  sn4-> sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default <sn cymc>4->\f sn4 sn4-> sn4 | % 9
  sn4.-> sn8 sn4-> sn4 | % 10
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 11
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 12
  sn4->\< sn4 sn4-> sn4 | % 13
  sn4.-> sn8 sn4-> sn4 | % 14
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 15
  sn4->\! sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \tempo "Più mosso" 4 = 120 \mark \default <sn cymc>4-> sn4 sn4-> sn4 | % 17
  sn4.-> sn8 sn4-> sn4 | % 18
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 19
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 20
  sn4->\< sn4 sn4-> sn4 | % 21
  sn4.-> sn8 sn4-> sn4 | % 22
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 23
  sn4->\! sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default <sn cymc>4->\ff sn4 sn4-> sn4 | % 25
  sn4.-> sn8 sn4-> sn4 | % 26
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 27
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 28
  sn4->\> sn4 sn4-> sn4 | % 29
  sn4.-> sn8 sn4-> sn4 | % 30
  sn4->^\markup { \italic "rit." } sn8 sn8 <sn cymr>4-> sn8 sn8 | % 31
  <sn cymc>4->\!\mp sn4 sn8 sn8 sn8 sn8 | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd2 bd2 | % 1
  bd2 bd4 bd4 | % 2
  bd2 bd2 | % 3
  bd2 bd4 bd4 | % 4
  bd2 bd2 | % 5
  bd2 bd4 bd4 | % 6
  bd2 bd2 | % 7
  bd2 bd4 bd4 | % 8
  
  bd2-> bd2 | % 9
  bd2 bd4 bd4 | % 10
  bd2 bd2 | % 11
  bd2 bd4 bd4 | % 12
  bd2 bd2 | % 13
  bd2 bd4 bd4 | % 14
  bd2 bd2 | % 15
  bd2 bd4 bd4 | % 16
  
  bd2-> bd2 | % 17
  bd2 bd4 bd4 | % 18
  bd2 bd2 | % 19
  bd2 bd4 bd4 | % 20
  bd2 bd2 | % 21
  bd2 bd4 bd4 | % 22
  bd2 bd2 | % 23
  bd2 bd4 bd4 | % 24
  
  bd2-> bd2 | % 25
  bd2 bd4 bd4 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd2 bd2 | % 31
  bd2-> bd4 bd4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 75" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 75" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Moderato" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 76" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Moderato waltz" 4 = 116 \mark \default r4 sn4-.\mp sn4-. | % 1
  r4 sn8-. sn8 sn4-. | % 2
  r4 sn4-. sn8 sn8 | % 3
  r4 sn4-. sn16 sn16 sn16 sn16 | % 4
  r4 sn4-. sn4-. | % 5
  r4 sn8-. sn8 sn4-. | % 6
  r4 sn4-. sn8 sn8 | % 7
  r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default cymc4->\mf sn4-. sn4-. | % 9
  r4 sn8-. sn8 sn4-. | % 10
  r4 sn4-. sn8 sn8 | % 11
  r4 sn4-. sn16 sn16 sn16 sn16 | % 12
  r4 sn4-.\< sn4-. | % 13
  r4 sn8-. sn8 sn4-. | % 14
  r4 sn4-. sn8 sn8 | % 15
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default cymc4->\f sn4-. sn4-. | % 17
  r4 sn8-. sn8 sn4-. | % 18
  r4 sn4-. sn8 sn8 | % 19
  r4 sn4-. sn16 sn16 sn16 sn16 | % 20
  r4 sn4-.\< sn4-. | % 21
  r4 sn8-. sn8 sn4-. | % 22
  r4 sn4-. sn8 sn8 | % 23
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default r4 sn4\mf sn4 | % 25
  sn4 sn4 sn4 | % 26
  sn4 r4 sn4 | % 27
  r2 sn8 sn8-> | % 28
  r4 sn4\> sn4 | % 29
  sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } r4 sn4 | % 31
  cymc2->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 bd4 r2 | % 1
  bd4 r4 bd4-- | % 2
  bd4 r2 | % 3
  bd4 r4 bd4-- | % 4
  bd4 r2 | % 5
  bd4 r4 bd4-- | % 6
  bd4 r2 | % 7
  bd4 r4 bd4-- | % 8
  
  bd4-> r2 | % 9
  bd4 r4 bd4-- | % 10
  bd4 r2 | % 11
  bd4 r4 bd4-- | % 12
  bd4 r2 | % 13
  bd4 r4 bd4-- | % 14
  bd4 r2 | % 15
  bd4 r4 bd4-- | % 16
  
  bd4-> r2 | % 17
  bd4 r4 bd4-- | % 18
  bd4 r2 | % 19
  bd4 r4 bd4-- | % 20
  bd4 r2 | % 21
  bd4 r4 bd4-- | % 22
  bd4 r2 | % 23
  bd4 r4 bd4-- | % 24
  
  bd4 r2 | % 25
  bd2 r4 | % 26
  bd4 r4 bd4 | % 27
  bd2. | % 28
  bd4 r2 | % 29
  bd2 r4 | % 30
  bd4 r4 bd4 | % 31
  R1*3/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 77" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 77" opus = "Big and proud. Snare: strong accents on the first note of each bar and clean fills into the louder phrases. Bass drum: full strokes with the tuba. Aux (crash cymbals) on the marked downbeats and the big final chord." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Moderato" 2 = 52 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default <sn cymc>4->\ff sn4 sn4-> sn4 | % 25
  sn4.-> sn8 sn4-> sn4 | % 26
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 27
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 28
  sn4->\> sn4 sn4-> sn4 | % 29
  sn4.-> sn8 sn4-> sn4 | % 30
  sn4->^\markup { \italic "rit." } sn8 sn8 <sn cymr>4-> sn8 sn8 | % 31
  <sn cymc>4->\!\mp sn4 sn8 sn8 sn8 sn8 | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2-> bd2 | % 25
  bd2 bd4 bd4 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd2 bd2 | % 31
  bd2-> bd4 bd4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 78" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Adagio" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default r4 sn4\mp sn4 | % 9
  sn4 sn4 sn4 | % 10
  sn4 r4 sn4 | % 11
  r2 sn8 sn8-> | % 12
  r4 sn4\< sn4 | % 13
  sn4 sn4 sn4 | % 14
  sn4 r4 sn4 | % 15
  r2 sn8\! sn8-> | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default cymc4->\mf sn4 sn4 | % 17
  sn4 sn4 sn4 | % 18
  sn4 r4 sn4 | % 19
  r2 sn8 sn8-> | % 20
  r4 sn4\< sn4 | % 21
  sn4 sn4 sn4 | % 22
  sn4 r4 sn4 | % 23
  r2 sn8\! sn8-> | % 24
  \break
  \mark \default r4 sn4\f sn4 | % 25
  sn4 sn4 sn4 | % 26
  sn4 r4 sn4 | % 27
  r2 sn8 sn8-> | % 28
  r4 sn4\> sn4 | % 29
  sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } r4 sn4 | % 31
  cymc2->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd4 r2 | % 9
  bd2 r4 | % 10
  bd4 r4 bd4 | % 11
  bd2. | % 12
  bd4 r2 | % 13
  bd2 r4 | % 14
  bd4 r4 bd4 | % 15
  bd2. | % 16
  
  R1*3/4 | % 17
  bd2 r4 | % 18
  bd4 r4 bd4 | % 19
  bd2. | % 20
  bd4 r2 | % 21
  bd2 r4 | % 22
  bd4 r4 bd4 | % 23
  bd2. | % 24
  
  bd4 r2 | % 25
  bd2 r4 | % 26
  bd4 r4 bd4 | % 27
  bd2. | % 28
  bd4 r2 | % 29
  bd2 r4 | % 30
  bd4 r4 bd4 | % 31
  R1*3/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 79" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 79" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Allegro" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 80" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Straight eighths" 4 = 126 \mark \default cymr4\mf <sn cymr>4-> cymr4 <sn cymr>4-> | % 1
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 2
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 3
  cymr4 <sn cymr>4-> cymr8 r8 <sn cymr>16 sn16 sn16 sn16-> | % 4
  cymr4 <sn cymr>4-> cymr4 <sn cymr>4-> | % 5
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 6
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 7
  cymr4 <sn cymr>4-> <sn cymr>16 sn16 sn16 sn16 <sn cymr>16 sn16 sn16 sn16 | % 8
  \break
  \mark \default cymc4->\mp <sn cymr>4-> cymr4 <sn cymr>4-> | % 9
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 10
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 11
  cymr4 <sn cymr>4-> cymr8 r8 <sn cymr>16 sn16 sn16 sn16-> | % 12
  cymr4\< <sn cymr>4-> cymr4 <sn cymr>4-> | % 13
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 14
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 15
  cymr4\! <sn cymr>4-> <sn cymr>16 sn16 sn16 sn16 <sn cymr>16 sn16 sn16 sn16 | % 16
  \break
  \tempo "Più mosso" 4 = 136 \mark \default cymc4->\f <sn cymr>4-> cymr4 <sn cymr>4-> | % 17
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 18
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 19
  cymr4 <sn cymr>4-> cymr8 r8 <sn cymr>16 sn16 sn16 sn16-> | % 20
  cymr4\< <sn cymr>4-> cymr4 <sn cymr>4-> | % 21
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 22
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 23
  cymr4\! <sn cymr>4-> <sn cymr>16 sn16 sn16 sn16 <sn cymr>16 sn16 sn16 sn16 | % 24
  \break
  \mark \default cymc4->\ff <sn cymr>4-> cymr4 <sn cymr>4-> | % 25
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 26
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 27
  cymr4 <sn cymr>4-> cymr8 r8 <sn cymr>16 sn16 sn16 sn16-> | % 28
  cymr4\> <sn cymr>4-> cymr4 <sn cymr>4-> | % 29
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 30
  cymr8^\markup { \italic "rit." } sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 31
  cymc4->\!\mp <sn cymr>4-> cymr8 r8 <sn cymr>16 sn16 sn16 sn16-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd4 r4 bd4 r4 | % 1
  bd4 r8 bd8 bd4 r4 | % 2
  bd8 bd8 r4 bd4 bd4 | % 3
  bd4 r4 bd8 bd8 r4 | % 4
  bd4 r4 bd4 r4 | % 5
  bd4 r8 bd8 bd4 r4 | % 6
  bd8 bd8 r4 bd4 bd4 | % 7
  bd4 r4 bd8 bd8 r4 | % 8
  
  bd4-> r4 bd4 r4 | % 9
  bd4 r8 bd8 bd4 r4 | % 10
  bd8 bd8 r4 bd4 bd4 | % 11
  bd4 r4 bd8 bd8 r4 | % 12
  bd4 r4 bd4 r4 | % 13
  bd4 r8 bd8 bd4 r4 | % 14
  bd8 bd8 r4 bd4 bd4 | % 15
  bd4 r4 bd8 bd8 r4 | % 16
  
  bd4-> r4 bd4 r4 | % 17
  bd4 r8 bd8 bd4 r4 | % 18
  bd8 bd8 r4 bd4 bd4 | % 19
  bd4 r4 bd8 bd8 r4 | % 20
  bd4 r4 bd4 r4 | % 21
  bd4 r8 bd8 bd4 r4 | % 22
  bd8 bd8 r4 bd4 bd4 | % 23
  bd4 r4 bd8 bd8 r4 | % 24
  
  bd4-> r4 bd4 r4 | % 25
  bd4 r8 bd8 bd4 r4 | % 26
  bd8 bd8 r4 bd4 bd4 | % 27
  bd4 r4 bd8 bd8 r4 | % 28
  bd4 r4 bd4 r4 | % 29
  bd4 r8 bd8 bd4 r4 | % 30
  bd8 bd8 r4 bd4 bd4 | % 31
  bd4-> r4 bd8 bd8 r4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 81" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 81" opus = "You set the pace. Snare: crisp quarter notes with strong accents on beat 1, and the fill at the end of each phrase leads into the next. Bass drum: two steps per bar, together with the tuba. Aux (crash or any bright sound) on the marked downbeats. Everything gets louder to the last phrase." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "March" 4 = 108 \mark \default sn4->\mf sn4 sn4-> sn4 | % 1
  sn4.-> sn8 sn4-> sn4 | % 2
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 3
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 4
  sn4-> sn4 sn4-> sn4 | % 5
  sn4.-> sn8 sn4-> sn4 | % 6
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 7
  sn4-> sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default <sn cymc>4->\f sn4 sn4-> sn4 | % 9
  sn4.-> sn8 sn4-> sn4 | % 10
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 11
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 12
  sn4->\< sn4 sn4-> sn4 | % 13
  sn4.-> sn8 sn4-> sn4 | % 14
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 15
  sn4->\! sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default <sn cymc>4-> sn4 sn4-> sn4 | % 17
  sn4.-> sn8 sn4-> sn4 | % 18
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 19
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 20
  sn4->\< sn4 sn4-> sn4 | % 21
  sn4.-> sn8 sn4-> sn4 | % 22
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 23
  sn4->\! sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default <sn cymc>4->\ff sn4 sn4-> sn4 | % 25
  sn4.-> sn8 sn4-> sn4 | % 26
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 27
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 28
  sn4->\> sn4 sn4-> sn4 | % 29
  sn4.-> sn8 sn4-> sn4 | % 30
  sn4->^\markup { \italic "rit." } sn8 sn8 <sn cymr>4-> sn8 sn8 | % 31
  <sn cymc>4->\!\mp sn4 sn8 sn8 sn8 sn8 | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 bd2 bd2 | % 1
  bd2 bd4 bd4 | % 2
  bd2 bd2 | % 3
  bd2 bd4 bd4 | % 4
  bd2 bd2 | % 5
  bd2 bd4 bd4 | % 6
  bd2 bd2 | % 7
  bd2 bd4 bd4 | % 8
  
  bd2-> bd2 | % 9
  bd2 bd4 bd4 | % 10
  bd2 bd2 | % 11
  bd2 bd4 bd4 | % 12
  bd2 bd2 | % 13
  bd2 bd4 bd4 | % 14
  bd2 bd2 | % 15
  bd2 bd4 bd4 | % 16
  
  bd2-> bd2 | % 17
  bd2 bd4 bd4 | % 18
  bd2 bd2 | % 19
  bd2 bd4 bd4 | % 20
  bd2 bd2 | % 21
  bd2 bd4 bd4 | % 22
  bd2 bd2 | % 23
  bd2 bd4 bd4 | % 24
  
  bd2-> bd2 | % 25
  bd2 bd4 bd4 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd2 bd2 | % 31
  bd2-> bd4 bd4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 82" opus = "Keep everything light and bouncy. Snare: short, even strokes and small fills at the ends of phrases. Bass drum: soft and on the beat. Aux (tambourine, shaker or similar) adds the off-beat sparkle. Do not drown the winds." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Allegro moderato" 4 = 100 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default cymc4->\mp sn4-. sn4-. | % 9
  r4 sn8-. sn8 sn4-. | % 10
  r4 sn4-. sn8 sn8 | % 11
  r4 sn4-. sn16 sn16 sn16 sn16 | % 12
  r4 sn4-.\< sn4-. | % 13
  r4 sn8-. sn8 sn4-. | % 14
  r4 sn4-. sn8 sn8 | % 15
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  \time 3/4 bd4-> r2 | % 9
  bd4 r4 bd4-- | % 10
  bd4 r2 | % 11
  bd4 r4 bd4-- | % 12
  bd4 r2 | % 13
  bd4 r4 bd4-- | % 14
  bd4 r2 | % 15
  bd4 r4 bd4-- | % 16
  
  \time 4/4 R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 83" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 83" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Moderato" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default r4 sn4\mp sn4 | % 9
  sn4 sn4 sn4 | % 10
  sn4 r4 sn4 | % 11
  r2 sn8 sn8-> | % 12
  r4 sn4\< sn4 | % 13
  sn4 sn4 sn4 | % 14
  sn4 r4 sn4 | % 15
  r2 sn8\! sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 sn4 | % 17
  sn4 sn4 sn4 | % 18
  sn4 r4 sn4 | % 19
  r2 sn8 sn8-> | % 20
  r4 sn4\< sn4 | % 21
  sn4 sn4 sn4 | % 22
  sn4 r4 sn4 | % 23
  r2 sn8\! sn8-> | % 24
  \break
  \mark \default r4 sn4\f sn4 | % 25
  sn4 sn4 sn4 | % 26
  sn4 r4 sn4 | % 27
  r2 sn8 sn8-> | % 28
  r4 sn4\> sn4 | % 29
  sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } r4 sn4 | % 31
  cymc2->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd4 r2 | % 9
  bd2 r4 | % 10
  bd4 r4 bd4 | % 11
  bd2. | % 12
  bd4 r2 | % 13
  bd2 r4 | % 14
  bd4 r4 bd4 | % 15
  bd2. | % 16
  
  R1*3/4 | % 17
  bd2 r4 | % 18
  bd4 r4 bd4 | % 19
  bd2. | % 20
  bd4 r2 | % 21
  bd2 r4 | % 22
  bd4 r4 bd4 | % 23
  bd2. | % 24
  
  bd4 r2 | % 25
  bd2 r4 | % 26
  bd4 r4 bd4 | % 27
  bd2. | % 28
  bd4 r2 | % 29
  bd2 r4 | % 30
  bd4 r4 bd4 | % 31
  R1*3/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 84" opus = "Big and proud. Snare: strong accents on the first note of each bar and clean fills into the louder phrases. Bass drum: full strokes with the tuba. Aux (crash cymbals) on the marked downbeats and the big final chord." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Maestoso" 2 = 52 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \tempo "Più mosso" 2 = 56 \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default <sn cymc>4->\ff sn4 sn4-> sn4 | % 25
  sn4.-> sn8 sn4-> sn4 | % 26
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 27
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 28
  sn4->\> sn4 sn4-> sn4 | % 29
  sn4.-> sn8 sn4-> sn4 | % 30
  sn4->^\markup { \italic "rit." } sn8 sn8 <sn cymr>4-> sn8 sn8 | % 31
  <sn cymc>4->\!\mp sn4 sn8 sn8 sn8 sn8 | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2-> bd2 | % 25
  bd2 bd4 bd4 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd2 bd2 | % 31
  bd2-> bd4 bd4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 85" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 85" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Allegro" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*2/2 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 86" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Rhumba" 4 = 114 \mark \default ss8\mf r4 <ss cymr>8-- r4 ss8 cymr8-- | % 1
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 2
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 3
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 4
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 5
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 6
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 7
  r4 ss8 cymr8-- sn16 sn16 sn16 sn16 sn16 sn16 <sn cymr>16-- sn16 | % 8
  \break
  \mark \default <ss cymc>8->\mp r4 <ss cymr>8-- r4 ss8 cymr8-- | % 9
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 10
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 11
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 12
  ss8\< r4 <ss cymr>8-- r4 ss8 cymr8-- | % 13
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 14
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 15
  r4 ss8\! cymr8-- sn16 sn16 sn16 sn16 sn16 sn16 <sn cymr>16-- sn16 | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default <ss cymc>8->\mf r4 <ss cymr>8-- r4 ss8 cymr8-- | % 17
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 18
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 19
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 20
  ss8\< r4 <ss cymr>8-- r4 ss8 cymr8-- | % 21
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 22
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 23
  r4 ss8\! cymr8-- sn16 sn16 sn16 sn16 sn16 sn16 <sn cymr>16-- sn16 | % 24
  \break
  \mark \default <ss cymc>8->\f r4 <ss cymr>8-- r4 ss8 cymr8-- | % 25
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 26
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 27
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 28
  ss8\> r4 <ss cymr>8-- r4 ss8 cymr8-- | % 29
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 30
  ss8^\markup { \italic "rit." } r4 <ss cymr>8-- r4 ss8 cymr8-- | % 31
  cymc4->\!\mp ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd4 r8 bd8-- bd4 r8 bd8-- | % 1
  bd4 r8 bd8-- bd4 bd8 r8 | % 2
  bd4 r8 bd8-- bd4 r8 bd8-- | % 3
  bd4 r8 bd8-- bd4 bd8 r8 | % 4
  bd4 r8 bd8-- bd4 r8 bd8-- | % 5
  bd4 r8 bd8-- bd4 bd8 r8 | % 6
  bd4 r8 bd8-- bd4 r8 bd8-- | % 7
  bd4 r8 bd8-- bd4 bd8 r8 | % 8
  
  bd4-> r8 bd8-- bd4 r8 bd8-- | % 9
  bd4 r8 bd8-- bd4 bd8 r8 | % 10
  bd4 r8 bd8-- bd4 r8 bd8-- | % 11
  bd4 r8 bd8-- bd4 bd8 r8 | % 12
  bd4 r8 bd8-- bd4 r8 bd8-- | % 13
  bd4 r8 bd8-- bd4 bd8 r8 | % 14
  bd4 r8 bd8-- bd4 r8 bd8-- | % 15
  bd4 r8 bd8-- bd4 bd8 r8 | % 16
  
  bd4-> r8 bd8-- bd4 r8 bd8-- | % 17
  bd4 r8 bd8-- bd4 bd8 r8 | % 18
  bd4 r8 bd8-- bd4 r8 bd8-- | % 19
  bd4 r8 bd8-- bd4 bd8 r8 | % 20
  bd4 r8 bd8-- bd4 r8 bd8-- | % 21
  bd4 r8 bd8-- bd4 bd8 r8 | % 22
  bd4 r8 bd8-- bd4 r8 bd8-- | % 23
  bd4 r8 bd8-- bd4 bd8 r8 | % 24
  
  bd4-> r8 bd8-- bd4 r8 bd8-- | % 25
  bd4 r8 bd8-- bd4 bd8 r8 | % 26
  bd4 r8 bd8-- bd4 r8 bd8-- | % 27
  bd4 r8 bd8-- bd4 bd8 r8 | % 28
  bd4 r8 bd8-- bd4 r8 bd8-- | % 29
  bd4 r8 bd8-- bd4 bd8 r8 | % 30
  bd4 r8 bd8-- bd4 r8 bd8-- | % 31
  bd4-> r8 bd8-- bd4 bd8 r8 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 87" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 87" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Driving rock" 4 = 112 \mark \default cymr4\mf <sn cymr>4-> cymr4 <sn cymr>4-> | % 1
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 2
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 3
  cymr4 <sn cymr>4-> cymr8 r8 <sn cymr>16 sn16 sn16 sn16-> | % 4
  cymr4 <sn cymr>4-> cymr4 <sn cymr>4-> | % 5
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 6
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 7
  cymr4 <sn cymr>4-> <sn cymr>16 sn16 sn16 sn16 <sn cymr>16 sn16 sn16 sn16 | % 8
  \break
  \mark \default cymc4->\mp <sn cymr>4-> cymr4 <sn cymr>4-> | % 9
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 10
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 11
  cymr4 <sn cymr>4-> cymr8 r8 <sn cymr>16 sn16 sn16 sn16-> | % 12
  cymr4\< <sn cymr>4-> cymr4 <sn cymr>4-> | % 13
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 14
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 15
  cymr4\! <sn cymr>4-> <sn cymr>16 sn16 sn16 sn16 <sn cymr>16 sn16 sn16 sn16 | % 16
  \break
  \mark \default cymc4->\f <sn cymr>4-> cymr4 <sn cymr>4-> | % 17
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 18
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 19
  cymr4 <sn cymr>4-> cymr8 r8 <sn cymr>16 sn16 sn16 sn16-> | % 20
  cymr4\< <sn cymr>4-> cymr4 <sn cymr>4-> | % 21
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 22
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 23
  cymr4\! <sn cymr>4-> <sn cymr>16 sn16 sn16 sn16 <sn cymr>16 sn16 sn16 sn16 | % 24
  \break
  \mark \default cymc4->\ff <sn cymr>4-> cymr4 <sn cymr>4-> | % 25
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 26
  cymr8 sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 27
  cymr4 <sn cymr>4-> cymr8 r8 <sn cymr>16 sn16 sn16 sn16-> | % 28
  cymr4\> <sn cymr>4-> cymr4 <sn cymr>4-> | % 29
  cymr4 <sn cymr>8-> r8 cymr8 sn8-. <sn cymr>4-> | % 30
  cymr8^\markup { \italic "rit." } sn8-. <sn cymr>4-> <sn cymr>8-. r8 <sn cymr>4-> | % 31
  cymc4->\!\mp <sn cymr>4-> cymr8 r8 <sn cymr>16 sn16 sn16 sn16-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd4 r4 bd4 r4 | % 1
  bd4 r8 bd8 bd4 r4 | % 2
  bd8 bd8 r4 bd4 bd4 | % 3
  bd4 r4 bd8 bd8 r4 | % 4
  bd4 r4 bd4 r4 | % 5
  bd4 r8 bd8 bd4 r4 | % 6
  bd8 bd8 r4 bd4 bd4 | % 7
  bd4 r4 bd8 bd8 r4 | % 8
  
  bd4-> r4 bd4 r4 | % 9
  bd4 r8 bd8 bd4 r4 | % 10
  bd8 bd8 r4 bd4 bd4 | % 11
  bd4 r4 bd8 bd8 r4 | % 12
  bd4 r4 bd4 r4 | % 13
  bd4 r8 bd8 bd4 r4 | % 14
  bd8 bd8 r4 bd4 bd4 | % 15
  bd4 r4 bd8 bd8 r4 | % 16
  
  bd4-> r4 bd4 r4 | % 17
  bd4 r8 bd8 bd4 r4 | % 18
  bd8 bd8 r4 bd4 bd4 | % 19
  bd4 r4 bd8 bd8 r4 | % 20
  bd4 r4 bd4 r4 | % 21
  bd4 r8 bd8 bd4 r4 | % 22
  bd8 bd8 r4 bd4 bd4 | % 23
  bd4 r4 bd8 bd8 r4 | % 24
  
  bd4-> r4 bd4 r4 | % 25
  bd4 r8 bd8 bd4 r4 | % 26
  bd8 bd8 r4 bd4 bd4 | % 27
  bd4 r4 bd8 bd8 r4 | % 28
  bd4 r4 bd4 r4 | % 29
  bd4 r8 bd8 bd4 r4 | % 30
  bd8 bd8 r4 bd4 bd4 | % 31
  bd4-> r4 bd8 bd8 r4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 88" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 89" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 89" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Allegretto" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*2/2 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 90" opus = "Keep everything light and bouncy. Snare: short, even strokes and small fills at the ends of phrases. Bass drum: soft and on the beat. Aux (tambourine, shaker or similar) adds the off-beat sparkle. Do not drown the winds." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Allegretto" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 91" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 91" opus = "You set the pace. Snare: crisp quarter notes with strong accents on beat 1, and the fill at the end of each phrase leads into the next. Bass drum: two steps per bar, together with the tuba. Aux (crash or any bright sound) on the marked downbeats. Everything gets louder to the last phrase." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/4 \tempo "Alla marcia" 4 = 106 \mark \default sn8->\mf sn8 sn8-> sn8 | % 1
  sn8.-> sn16 sn8-> sn8 | % 2
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 3
  sn8-> sn8 sn16 sn16 sn16 sn16 | % 4
  sn8-> sn8 sn8-> sn8 | % 5
  sn8.-> sn16 sn8-> sn8 | % 6
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 7
  sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default <sn cymc>8->\f sn8 sn8-> sn8 | % 9
  sn8.-> sn16 sn8-> sn8 | % 10
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 11
  sn8-> sn8 sn16 sn16 sn16 sn16 | % 12
  sn8->\< sn8 sn8-> sn8 | % 13
  sn8.-> sn16 sn8-> sn8 | % 14
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 15
  sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default <sn cymc>8-> sn8 sn8-> sn8 | % 17
  sn8.-> sn16 sn8-> sn8 | % 18
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 19
  sn8-> sn8 sn16 sn16 sn16 sn16 | % 20
  sn8->\< sn8 sn8-> sn8 | % 21
  sn8.-> sn16 sn8-> sn8 | % 22
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 23
  sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default <sn cymc>8->\ff sn8 sn8-> sn8 | % 25
  sn8.-> sn16 sn8-> sn8 | % 26
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 27
  sn8-> sn8 sn16 sn16 sn16 sn16 | % 28
  sn8->\> sn8 sn8-> sn8 | % 29
  sn8.-> sn16 sn8-> sn8 | % 30
  sn8->^\markup { \italic "rit." } sn16 sn16 <sn cymr>8-> sn16 sn16 | % 31
  <sn cymc>8->\!\mp sn8 sn16 sn16 sn16 sn16 | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/4 bd4 bd4 | % 1
  bd4 bd8 bd8 | % 2
  bd4 bd4 | % 3
  bd4 bd8 bd8 | % 4
  bd4 bd4 | % 5
  bd4 bd8 bd8 | % 6
  bd4 bd4 | % 7
  bd4 bd8 bd8 | % 8
  
  bd4-> bd4 | % 9
  bd4 bd8 bd8 | % 10
  bd4 bd4 | % 11
  bd4 bd8 bd8 | % 12
  bd4 bd4 | % 13
  bd4 bd8 bd8 | % 14
  bd4 bd4 | % 15
  bd4 bd8 bd8 | % 16
  
  bd4-> bd4 | % 17
  bd4 bd8 bd8 | % 18
  bd4 bd4 | % 19
  bd4 bd8 bd8 | % 20
  bd4 bd4 | % 21
  bd4 bd8 bd8 | % 22
  bd4 bd4 | % 23
  bd4 bd8 bd8 | % 24
  
  bd4-> bd4 | % 25
  bd4 bd8 bd8 | % 26
  bd4 bd4 | % 27
  bd4 bd8 bd8 | % 28
  bd4 bd4 | % 29
  bd4 bd8 bd8 | % 30
  bd4 bd4 | % 31
  bd4-> bd8 bd8 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 92" opus = "Keep everything light and bouncy. Snare: short, even strokes and small fills at the ends of phrases. Bass drum: soft and on the beat. Aux (tambourine, shaker or similar) adds the off-beat sparkle. Do not drown the winds." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Vivace" 4 = 110 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default cymc4->\mp sn4-. sn4-. | % 9
  r4 sn8-. sn8 sn4-. | % 10
  r4 sn4-. sn8 sn8 | % 11
  r4 sn4-. sn16 sn16 sn16 sn16 | % 12
  r4 sn4-.\< sn4-. | % 13
  r4 sn8-. sn8 sn4-. | % 14
  r4 sn4-. sn8 sn8 | % 15
  r4 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  \time 3/4 bd4-> r2 | % 9
  bd4 r4 bd4-- | % 10
  bd4 r2 | % 11
  bd4 r4 bd4-- | % 12
  bd4 r2 | % 13
  bd4 r4 bd4-- | % 14
  bd4 r2 | % 15
  bd4 r4 bd4-- | % 16
  
  \time 4/4 R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 93" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 93" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 94" opus = "Big and proud. Snare: strong accents on the first note of each bar and clean fills into the louder phrases. Bass drum: full strokes with the tuba. Aux (crash cymbals) on the marked downbeats and the big final chord." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Allegro maestoso" 2 = 50 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \tempo "Più mosso" 2 = 54 \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default <sn cymc>4->\ff sn4 sn4-> sn4 | % 25
  sn4.-> sn8 sn4-> sn4 | % 26
  sn4-> sn8 sn8 <sn cymr>4-> sn8 sn8 | % 27
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 28
  sn4->\> sn4 sn4-> sn4 | % 29
  sn4.-> sn8 sn4-> sn4 | % 30
  sn4->^\markup { \italic "rit." } sn8 sn8 <sn cymr>4-> sn8 sn8 | % 31
  <sn cymc>4->\!\mp sn4 sn8 sn8 sn8 sn8 | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2-> bd2 | % 25
  bd2 bd4 bd4 | % 26
  bd2 bd2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd2 bd2 | % 31
  bd2-> bd4 bd4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 95" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 95" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Allegretto" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 96" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/2 \tempo "Andante" 4 = 70 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default cymc4->\f sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\mf r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/2 s1*2/2 | % 1
  s1*2/2 | % 2
  s1*2/2 | % 3
  s1*2/2 | % 4
  s1*2/2 | % 5
  s1*2/2 | % 6
  s1*2/2 | % 7
  s1*2/2 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*2/2 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*2/2 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 97" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 97" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Bossa nova" 4 = 108 \mark \default ss8\mf r4 <ss cymr>8-- r4 ss8 cymr8-- | % 1
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 2
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 3
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 4
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 5
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 6
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 7
  r4 ss8 cymr8-- sn16 sn16 sn16 sn16 sn16 sn16 <sn cymr>16-- sn16 | % 8
  \break
  \mark \default <ss cymc>8->\mp r4 <ss cymr>8-- r4 ss8 cymr8-- | % 9
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 10
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 11
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 12
  ss8\< r4 <ss cymr>8-- r4 ss8 cymr8-- | % 13
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 14
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 15
  r4 ss8\! cymr8-- sn16 sn16 sn16 sn16 sn16 sn16 <sn cymr>16-- sn16 | % 16
  \break
  \mark \default <ss cymc>8->\mf r4 <ss cymr>8-- r4 ss8 cymr8-- | % 17
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 18
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 19
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 20
  ss8\< r4 <ss cymr>8-- r4 ss8 cymr8-- | % 21
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 22
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 23
  r4 ss8\! cymr8-- sn16 sn16 sn16 sn16 sn16 sn16 <sn cymr>16-- sn16 | % 24
  \break
  \mark \default <ss cymc>8->\f r4 <ss cymr>8-- r4 ss8 cymr8-- | % 25
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 26
  ss8 r4 <ss cymr>8-- r4 ss8 cymr8-- | % 27
  r4 ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 28
  ss8\> r4 <ss cymr>8-- r4 ss8 cymr8-- | % 29
  r4 ss8 cymr8-- ss8 r4 cymr8-- | % 30
  ss8^\markup { \italic "rit." } r4 <ss cymr>8-- r4 ss8 cymr8-- | % 31
  cymc4->\!\mp ss8 cymr8-- ss8 r4 <sn cymr>16-- sn16-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd4 r8 bd8-- bd4 r8 bd8-- | % 1
  bd4 r8 bd8-- bd4 bd8 r8 | % 2
  bd4 r8 bd8-- bd4 r8 bd8-- | % 3
  bd4 r8 bd8-- bd4 bd8 r8 | % 4
  bd4 r8 bd8-- bd4 r8 bd8-- | % 5
  bd4 r8 bd8-- bd4 bd8 r8 | % 6
  bd4 r8 bd8-- bd4 r8 bd8-- | % 7
  bd4 r8 bd8-- bd4 bd8 r8 | % 8
  
  bd4-> r8 bd8-- bd4 r8 bd8-- | % 9
  bd4 r8 bd8-- bd4 bd8 r8 | % 10
  bd4 r8 bd8-- bd4 r8 bd8-- | % 11
  bd4 r8 bd8-- bd4 bd8 r8 | % 12
  bd4 r8 bd8-- bd4 r8 bd8-- | % 13
  bd4 r8 bd8-- bd4 bd8 r8 | % 14
  bd4 r8 bd8-- bd4 r8 bd8-- | % 15
  bd4 r8 bd8-- bd4 bd8 r8 | % 16
  
  bd4-> r8 bd8-- bd4 r8 bd8-- | % 17
  bd4 r8 bd8-- bd4 bd8 r8 | % 18
  bd4 r8 bd8-- bd4 r8 bd8-- | % 19
  bd4 r8 bd8-- bd4 bd8 r8 | % 20
  bd4 r8 bd8-- bd4 r8 bd8-- | % 21
  bd4 r8 bd8-- bd4 bd8 r8 | % 22
  bd4 r8 bd8-- bd4 r8 bd8-- | % 23
  bd4 r8 bd8-- bd4 bd8 r8 | % 24
  
  bd4-> r8 bd8-- bd4 r8 bd8-- | % 25
  bd4 r8 bd8-- bd4 bd8 r8 | % 26
  bd4 r8 bd8-- bd4 r8 bd8-- | % 27
  bd4 r8 bd8-- bd4 bd8 r8 | % 28
  bd4 r8 bd8-- bd4 r8 bd8-- | % 29
  bd4 r8 bd8-- bd4 bd8 r8 | % 30
  bd4 r8 bd8-- bd4 r8 bd8-- | % 31
  bd4-> r8 bd8-- bd4 bd8 r8 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 98" opus = "Steady and supportive. Bass drum with the ground bass, snare light and even as the layers build, aux only where marked. Add weight as each repeat adds players, never more than the winds can balance." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Moderato" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default r4 sn4\mp sn4 | % 9
  sn4 sn4 sn4 | % 10
  sn4 r4 sn4 | % 11
  r2 sn8 sn8-> | % 12
  r4 sn4\< sn4 | % 13
  sn4 sn4 sn4 | % 14
  sn4 r4 sn4 | % 15
  r2 sn8\! sn8-> | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default cymc4->\mf sn4 sn4 | % 17
  sn4 sn4 sn4 | % 18
  sn4 r4 sn4 | % 19
  r2 sn8 sn8-> | % 20
  r4 sn4\< sn4 | % 21
  sn4 sn4 sn4 | % 22
  sn4 r4 sn4 | % 23
  r2 sn8\! sn8-> | % 24
  \break
  \mark \default r4 sn4\f sn4 | % 25
  sn4 sn4 sn4 | % 26
  sn4 r4 sn4 | % 27
  r2 sn8 sn8-> | % 28
  r4 sn4\> sn4 | % 29
  sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } r4 sn4 | % 31
  cymc2->\!\mp sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 s1*3/4 | % 1
  s1*3/4 | % 2
  s1*3/4 | % 3
  s1*3/4 | % 4
  s1*3/4 | % 5
  s1*3/4 | % 6
  s1*3/4 | % 7
  s1*3/4 | % 8
  
  bd4 r2 | % 9
  bd2 r4 | % 10
  bd4 r4 bd4 | % 11
  bd2. | % 12
  bd4 r2 | % 13
  bd2 r4 | % 14
  bd4 r4 bd4 | % 15
  bd2. | % 16
  
  R1*3/4 | % 17
  bd2 r4 | % 18
  bd4 r4 bd4 | % 19
  bd2. | % 20
  bd4 r2 | % 21
  bd2 r4 | % 22
  bd4 r4 bd4 | % 23
  bd2. | % 24
  
  bd4 r2 | % 25
  bd2 r4 | % 26
  bd4 r4 bd4 | % 27
  bd2. | % 28
  bd4 r2 | % 29
  bd2 r4 | % 30
  bd4 r4 bd4 | % 31
  R1*3/4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 99" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 99" opus = "Keep a clear, steady pulse so the entrances line up. Snare: light and even; bass drum: on the beat with the bass line; aux only on the marked downbeats. Count your rests so every entry is exact." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Moderato" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mp r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4\< r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8\! sn8 sn8 sn8-> | % 16
  \break
  \mark \default cymc4->\mf sn4 r4 sn4 | % 17
  sn4 sn4 sn4 sn4 | % 18
  sn4 sn4 sn2 | % 19
  r2 sn8 sn8 sn8 sn8-> | % 20
  r4 sn4\< r4 sn4 | % 21
  sn4 sn4 sn4 sn4 | % 22
  sn4 sn4 sn2 | % 23
  r2 sn8\! sn8 sn8 sn8-> | % 24
  \break
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4\> r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  cymc2->\!\mp sn8 sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 s1*4/4 | % 1
  s1*4/4 | % 2
  s1*4/4 | % 3
  s1*4/4 | % 4
  s1*4/4 | % 5
  s1*4/4 | % 6
  s1*4/4 | % 7
  s1*4/4 | % 8
  
  bd2 bd2 | % 9
  bd4 r4 bd4 r4 | % 10
  bd2 bd4 bd4 | % 11
  bd1 | % 12
  bd2 bd2 | % 13
  bd4 r4 bd4 r4 | % 14
  bd2 bd4 bd4 | % 15
  bd1 | % 16
  
  R1*4/4 | % 17
  bd4 r4 bd4 r4 | % 18
  bd2 bd4 bd4 | % 19
  bd1 | % 20
  bd2 bd2 | % 21
  bd4 r4 bd4 r4 | % 22
  bd2 bd4 bd4 | % 23
  bd1 | % 24
  
  bd2 bd2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  R1*4/4 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 100" opus = "You set the pace. Snare: crisp quarter notes with strong accents on beat 1, and the fill at the end of each phrase leads into the next. Bass drum: two steps per bar, together with the tuba. Aux (crash or any bright sound) on the marked downbeats. Everything gets louder to the last phrase." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-4 -2 0 2 4) drumStyleTable = #(alist->hash-table '((snare default #f 1) (sidestick cross #f 1) (bassdrum default #f -3) (crashcymbal cross #f 5) (ridecymbal cross #f 5))) } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/4 \tempo "Alla marcia" 4 = 116 \mark \default sn8->\mf sn8 sn8-> sn8 | % 1
  sn8.-> sn16 sn8-> sn8 | % 2
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 3
  sn8-> sn8 sn16 sn16 sn16 sn16 | % 4
  sn8-> sn8 sn8-> sn8 | % 5
  sn8.-> sn16 sn8-> sn8 | % 6
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 7
  sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default <sn cymc>8->\f sn8 sn8-> sn8 | % 9
  sn8.-> sn16 sn8-> sn8 | % 10
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 11
  sn8-> sn8 sn16 sn16 sn16 sn16 | % 12
  sn8->\< sn8 sn8-> sn8 | % 13
  sn8.-> sn16 sn8-> sn8 | % 14
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 15
  sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default <sn cymc>8-> sn8 sn8-> sn8 | % 17
  sn8.-> sn16 sn8-> sn8 | % 18
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 19
  sn8-> sn8 sn16 sn16 sn16 sn16 | % 20
  sn8->\< sn8 sn8-> sn8 | % 21
  sn8.-> sn16 sn8-> sn8 | % 22
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 23
  sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default <sn cymc>8->\ff sn8 sn8-> sn8 | % 25
  sn8.-> sn16 sn8-> sn8 | % 26
  sn8-> sn16 sn16 <sn cymr>8-> sn16 sn16 | % 27
  sn8-> sn8 sn16 sn16 sn16 sn16 | % 28
  sn8->\> sn8 sn8-> sn8 | % 29
  sn8.-> sn16 sn8-> sn8 | % 30
  sn8->^\markup { \italic "rit." } sn16 sn16 <sn cymr>8-> sn16 sn16 | % 31
  <sn cymc>8->\!\mp sn8 sn16 sn16 sn16 sn16 | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/4 bd4 bd4 | % 1
  bd4 bd8 bd8 | % 2
  bd4 bd4 | % 3
  bd4 bd8 bd8 | % 4
  bd4 bd4 | % 5
  bd4 bd8 bd8 | % 6
  bd4 bd4 | % 7
  bd4 bd8 bd8 | % 8
  
  bd4-> bd4 | % 9
  bd4 bd8 bd8 | % 10
  bd4 bd4 | % 11
  bd4 bd8 bd8 | % 12
  bd4 bd4 | % 13
  bd4 bd8 bd8 | % 14
  bd4 bd4 | % 15
  bd4 bd8 bd8 | % 16
  
  bd4-> bd4 | % 17
  bd4 bd8 bd8 | % 18
  bd4 bd4 | % 19
  bd4 bd8 bd8 | % 20
  bd4 bd4 | % 21
  bd4 bd8 bd8 | % 22
  bd4 bd4 | % 23
  bd4 bd8 bd8 | % 24
  
  bd4-> bd4 | % 25
  bd4 bd8 bd8 | % 26
  bd4 bd4 | % 27
  bd4 bd8 bd8 | % 28
  bd4 bd4 | % 29
  bd4 bd8 bd8 | % 30
  bd4 bd4 | % 31
  bd4-> bd8 bd8 | % 32
 \bar "|." } } >>
 } }

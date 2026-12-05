\version "2.24.3"
#(set-global-staff-size 14)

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
    \override RehearsalMark.padding = #0.8 \override StaffGrouper.staff-staff-spacing.basic-distance = #7 \override StaffGrouper.staff-staff-spacing.minimum-distance = #5 \override StaffGrouper.staff-staff-spacing.padding = #0.5 }
  \context { \Staff \override TimeSignature.break-align-anchor-alignment = #CENTER } }

\header { tagline = ##f }

\bookpart { \header { title = "No. 1" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "You are part of the harmony, not the beat. Snare: soft sticks, and finish with a steady, even roll. Bass drum: full, round strokes that sound like a low note in the chord, never pushed. Aux (cymbal, or a similar sustained sound) appears only in the final section: prepare it and let it ring." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-2 0 2) drumStyleTable = #(alist->hash-table #'((snare default #f 2) (sidestick cross #f 2) (bassdrum default #f -2) (crashcymbal cross #f 0) (ridecymbal cross #f 0))) \override Clef.stencil = ##f } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 sn4\mf r4 sn4 | % 9
  sn4 sn4 sn4 sn4 | % 10
  sn4 sn4 sn2 | % 11
  r2 sn8 sn8 sn8 sn8-> | % 12
  r4 sn4 r4 sn4 | % 13
  sn4 sn4 sn4 sn4 | % 14
  sn4 sn4 sn2 | % 15
  r2 sn8 sn8 sn8 sn8-> | % 16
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
  \mark \default r4 sn4\f r4 sn4 | % 25
  sn4 sn4 sn4 sn4 | % 26
  sn4 sn4 sn2 | % 27
  r2 sn8 sn8 sn8 sn8-> | % 28
  r4 sn4 r4 sn4 | % 29
  sn4 sn4 sn4 sn4 | % 30
  sn4^\markup { \italic "rit." } sn4 sn2 | % 31
  sn1:32\mf | % 32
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
  
  s1*4/4 | % 17
  s1*4/4 | % 18
  s1*4/4 | % 19
  s1*4/4 | % 20
  s1*4/4 | % 21
  s1*4/4 | % 22
  s1*4/4 | % 23
  s1*4/4 | % 24
  
  cymc2-> r2 | % 25
  bd4 r4 bd4 r4 | % 26
  bd2 bd4 bd4 | % 27
  bd1 | % 28
  bd2 bd2 | % 29
  bd4 r4 bd4 r4 | % 30
  bd2 bd4 bd4 | % 31
  cymc2-> r2 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 25" opus = "Think 'oom-pah-pah': bass drum strong on beat 1, snare soft and even on 2 and 3. Aux (cymbal, triangle or tambourine) plays only on the marked downbeats. In the slow middle section play only the written roll, then come back with the crash when the waltz returns." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-2 0 2) drumStyleTable = #(alist->hash-table #'((snare default #f 2) (sidestick cross #f 2) (bassdrum default #f -2) (crashcymbal cross #f 0) (ridecymbal cross #f 0))) \override Clef.stencil = ##f } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 3/4 \tempo "Moderato waltz" 4 = 120 \mark \default r4 sn4-.\mf sn4-. | % 1
  r4 sn8-. sn8 sn4-. | % 2
  r4 sn4-. sn4-> | % 3
  r4 sn4-. sn8-> sn8-> | % 4
  r4 sn4-. sn4-. | % 5
  r4 sn8-. sn8 sn4-. | % 6
  r4 sn4-. sn4-> | % 7
  r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default r4 sn4-.\f sn4-. | % 9
  r4 sn8-. sn8 sn4-. | % 10
  r4 sn4-. sn4-> | % 11
  r4 sn4-. sn8-> sn8-> | % 12
  r4 sn4-. sn4-. | % 13
  r4 sn8-. sn8 sn4-. | % 14
  r4 sn4-. sn4-> | % 15
  r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \tempo "Più calmo" 4 = 108 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  sn2.:32 | % 24
  \break
  \tempo "A tempo" 4 = 120 \mark \default r4 sn4-.\mf sn4-. | % 25
  r4 sn8-. sn8 sn4-. | % 26
  r4 sn4-. sn4-> | % 27
  r4 sn4-. sn8-> sn8-> | % 28
  r4 sn4-.\< sn4-. | % 29
  r4 sn8-. sn8 sn4-. | % 30
  r4 sn4-.\! sn4-> | % 31
  r4 sn4-.\f sn8-> sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 3/4 bd4 r2 | % 1
  bd4 r4 bd4-- | % 2
  bd4 r2 | % 3
  bd4 r4 bd4-- | % 4
  bd4 r2 | % 5
  bd4 r4 bd4-- | % 6
  bd4 r2 | % 7
  bd4 r4 bd4-- | % 8
  
  <bd cymc>4-> r2 | % 9
  bd4 r4 bd4-- | % 10
  bd4 r2 | % 11
  bd4 r4 bd4-- | % 12
  bd4 r2 | % 13
  bd4 r4 bd4-- | % 14
  bd4 r2 | % 15
  bd4 r4 bd4-- | % 16
  
  s1*3/4 | % 17
  s1*3/4 | % 18
  s1*3/4 | % 19
  s1*3/4 | % 20
  s1*3/4 | % 21
  s1*3/4 | % 22
  s1*3/4 | % 23
  R1*3/4 | % 24
  
  <bd cymc>4-> r2 | % 25
  bd4 r4 bd4-- | % 26
  bd4 r2 | % 27
  bd4 r4 bd4-- | % 28
  bd4 r2 | % 29
  bd4 r4 bd4-- | % 30
  bd4 r2 | % 31
  <bd cymc>4-> r4 bd4-- | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 50" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "You set the pace for the march. Snare: crisp, even eighths, strong accents, and fills that lead into each new strain. Bass drum: two short steps, 1 and 2, with the tuba. Aux (crash cymbals or any bright aux) on the marked downbeats. Everything drops light and quiet in the trio, then returns at full strength." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-2 0 2) drumStyleTable = #(alist->hash-table #'((snare default #f 2) (sidestick cross #f 2) (bassdrum default #f -2) (crashcymbal cross #f 0) (ridecymbal cross #f 0))) \override Clef.stencil = ##f } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2/4 \tempo "March" 4 = 116 \mark \default sn8->\f sn8 sn8-> sn8 | % 1
  sn8 sn8 sn4-> | % 2
  sn8-> sn8 sn8 sn8-> | % 3
  sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 4
  \mark \default sn8->\mf sn8 sn8-> sn8 | % 5
  sn8 sn8 sn4-> | % 6
  sn8-> sn8 sn8 sn8-> | % 7
  sn8 sn8 sn8-> sn8-> | % 8
  \break
  sn8-> sn8 sn8-> sn8 | % 9
  sn8 sn8 sn4-> | % 10
  sn8-> sn8 sn8 sn8-> | % 11
  sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 12
  \mark \default sn8->\f sn8 sn8-> sn8 | % 13
  sn8 sn8 sn4-> | % 14
  sn8-> sn8 sn8 sn8-> | % 15
  sn8 sn8 sn8-> sn8-> | % 16
  \break
  sn8-> sn8 sn8-> sn8 | % 17
  sn8 sn8 sn4-> | % 18
  sn8-> sn8 sn8 sn8-> | % 19
  sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 20
  \tempo "Trio" 4 = 108 \mark \default sn8->\p^\markup { \italic "legato" } sn8 sn8-> sn8 | % 21
  sn8 sn8 sn4-> | % 22
  sn8-> sn8 sn8 sn8-> | % 23
  sn8 sn8 sn8-> sn8-> | % 24
  \break
  sn8-> sn8 sn8-> sn8 | % 25
  sn8 sn8 sn4-> | % 26
  sn8-> sn8 sn8 sn8-> | % 27
  sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 28
  \tempo "Più mosso" 4 = 126 \mark \default sn8->\ff^\markup { \italic "grandioso" } sn8 sn8-> sn8 | % 29
  sn8 sn8 sn4-> | % 30
  sn8-> sn8 sn8 sn8-> | % 31
  sn8 sn8 sn8-> sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2/4 bd4 bd4 | % 1
  bd2 | % 2
  bd4 bd4 | % 3
  bd4 bd8 bd8 | % 4
  <bd cymc>4-> bd4 | % 5
  bd2 | % 6
  bd4 bd4 | % 7
  bd4 bd8 bd8 | % 8
  
  bd4 bd4 | % 9
  bd2 | % 10
  bd4 bd4 | % 11
  bd4 bd8 bd8 | % 12
  <bd cymc>4-> bd4 | % 13
  bd2 | % 14
  bd4 bd4 | % 15
  bd4 bd8 bd8 | % 16
  
  bd4 bd4 | % 17
  bd2 | % 18
  bd4 bd4 | % 19
  bd4 bd8 bd8 | % 20
  <bd cymc>4-> bd4 | % 21
  bd2 | % 22
  bd4 bd4 | % 23
  bd4 bd8 bd8 | % 24
  
  bd4 bd4 | % 25
  bd2 | % 26
  bd4 bd4 | % 27
  bd4 bd8 bd8 | % 28
  <bd cymc>4-> bd4 | % 29
  bd2 | % 30
  bd4 bd4 | % 31
  <bd cymc>4-> bd8 bd8 | % 32
 \bar "|." } } >>
 }
\score { \header { piece = "No. 75" opus = "Swing your eighth notes. The upper line is the ride pattern (beats 1, 2, the 'and' of 2, 3, 4, the 'and' of 4): use a suspended cymbal, shaker, tambourine or similar, lightly. Bass drum stays soft underneath and the snare comps on the 'ands'. Let the triplet fills lead the band into the next phrase." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-2 0 2) drumStyleTable = #(alist->hash-table #'((snare default #f 2) (sidestick cross #f 2) (bassdrum default #f -2) (crashcymbal cross #f 0) (ridecymbal cross #f 0))) \override Clef.stencil = ##f } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Medium swing" 4 = 108 \mark \default r4. sn8-.\mf^\markup { \italic "swing eighths" } r4. sn8-. | % 1
  r4. sn8-. r8 sn8-. r8 sn8-. | % 2
  r8 sn8-. r8 sn8-. r4 sn8-> r8 | % 3
  r2 \tuplet 3/2 { sn4 sn4 sn4-> } | % 4
  r4. sn8-. r4. sn8-. | % 5
  r4. sn8-. r8 sn8-. r8 sn8-. | % 6
  r8 sn8-. r8 sn8-. r4 sn8-> r8 | % 7
  r2 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default r4. sn8-. r4. sn8-. | % 9
  r4. sn8-. r8 sn8-. r8 sn8-. | % 10
  r8 sn8-. r8 sn8-. r4 sn8-> r8 | % 11
  r2 \tuplet 3/2 { sn4 sn4 sn4-> } | % 12
  r4. sn8-. r4. sn8-. | % 13
  r4. sn8-. r8 sn8-. r8 sn8-. | % 14
  r8 sn8-. r8 sn8-. r4 sn8-> r8 | % 15
  r2 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default r4. sn8-.\mp^\markup { \italic "bridge" } r4. sn8-. | % 17
  r4. sn8-. r8 sn8-. r8 sn8-. | % 18
  r8 sn8-. r8 sn8-. r4 sn8-> r8 | % 19
  r2 \tuplet 3/2 { sn4 sn4 sn4-> } | % 20
  r4. sn8-.\< r4. sn8-. | % 21
  r4. sn8-. r8 sn8-. r8 sn8-. | % 22
  r8 sn8-. r8 sn8-. r4 sn8-> r8 | % 23
  r2 sn16\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default r4. sn8-.\f r4. sn8-. | % 25
  r4. sn8-. r8 sn8-. r8 sn8-. | % 26
  r8 sn8-. r8 sn8-. r4 sn8-> r8 | % 27
  r2 \tuplet 3/2 { sn4 sn4 sn4-> } | % 28
  r4. sn8-. r4. sn8-. | % 29
  r4. sn8-. r8 sn8-. r8 sn8-. | % 30
  r8 sn8-.^\markup { \italic "rit." } r8 sn8-. r4 sn8-> r8 | % 31
  r2 \tuplet 3/2 { sn4\mf sn4 sn4-> } | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 <bd cymr>4 cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 1
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 2
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 3
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 r4 | % 4
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 5
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 6
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 7
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 r4 | % 8
  
  <bd cymc>4-> cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 9
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 10
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 11
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 r4 | % 12
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 13
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 14
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 15
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 r4 | % 16
  
  <bd cymc>4-> cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 17
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 18
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 19
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 r4 | % 20
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 21
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 22
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 23
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 r4 | % 24
  
  <bd cymc>4-> cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 25
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 26
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 27
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 r4 | % 28
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 cymr8 cymr8 | % 29
  <bd cymr>4 cymr8 cymr8 cymr4 cymr8 cymr8 | % 30
  <bd cymr>4 cymr8 cymr8 <bd cymr>4 <bd cymr>4 | % 31
  <bd cymc>4-> cymr8 cymr8 <bd cymr>4 r4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "Four styles in one piece. Bass drum plays the big beats of the jig, rests in the hymn, and gives weight to the maestoso. Snare changes touch at each letter, and its fills pull the band into the next tempo. Use a bright aux sound on the marked crashes, saving the biggest for the finale." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-2 0 2) drumStyleTable = #(alist->hash-table #'((snare default #f 2) (sidestick cross #f 2) (bassdrum default #f -2) (crashcymbal cross #f 0) (ridecymbal cross #f 0))) \override Clef.stencil = ##f } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 6/8 \tempo "Jig tempo" 4. = 84 \mark \default sn8->\mf^\markup { \italic "dancing" } sn8 sn8 sn8-> sn8 sn8 | % 1
  sn4.-> sn8 sn8 sn8 | % 2
  sn8-> sn8 sn8 sn4.-> | % 3
  sn4.-> sn8 sn8 sn8-> | % 4
  sn8-> sn8 sn8 sn8-> sn8 sn8 | % 5
  sn4.-> sn8 sn8 sn8 | % 6
  sn8-> sn8 sn8 sn4.-> | % 7
  r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \tempo "Lyrical" 4. = 72 \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  sn2.:32 | % 16
  \break
  \time 2/2 \tempo "Maestoso" 2 = 80 \mark \default sn4->\f sn4 sn4-> sn4 | % 17
  sn4 sn4 sn2-> | % 18
  sn4-> sn4 sn4 sn4-> | % 19
  sn4 sn4 sn4-> sn4-> | % 20
  sn4-> sn4 sn4-> sn4 | % 21
  sn4 sn4 sn2-> | % 22
  sn4-> sn4 sn4 sn4-> | % 23
  sn4 sn4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \time 6/8 \tempo "Più mosso" 4. = 96 \mark \default sn8-> sn8 sn8 sn8-> sn8 sn8 | % 25
  sn4.-> sn8 sn8 sn8 | % 26
  sn8-> sn8 sn8 sn4.-> | % 27
  sn4.-> sn8 sn8 sn8-> | % 28
  sn8->\< sn8 sn8 sn8-> sn8 sn8 | % 29
  sn4.-> sn8 sn8 sn8 | % 30
  sn8->\! sn8 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 31
  sn4.->\ff sn8 sn8 sn8-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 6/8 bd4. bd4. | % 1
  bd4. bd8 r8 bd8 | % 2
  bd4. bd4. | % 3
  bd4. bd8 bd8 r8 | % 4
  bd4. bd4. | % 5
  bd4. bd8 r8 bd8 | % 6
  bd4. bd4. | % 7
  bd4. bd8 bd8 r8 | % 8
  
  s1*6/8 | % 9
  s1*6/8 | % 10
  s1*6/8 | % 11
  s1*6/8 | % 12
  s1*6/8 | % 13
  s1*6/8 | % 14
  s1*6/8 | % 15
  R1*6/8 | % 16
  
  \time 2/2 <bd cymc>2-> bd2 | % 17
  bd1 | % 18
  bd2 bd2 | % 19
  bd2 bd4 bd4 | % 20
  bd2 bd2 | % 21
  bd1 | % 22
  bd2 bd2 | % 23
  bd2 bd4 bd4 | % 24
  
  \time 6/8 <bd cymc>4.-> bd4. | % 25
  bd4. bd8 r8 bd8 | % 26
  bd4. bd4. | % 27
  bd4. bd8 bd8 r8 | % 28
  bd4. bd4. | % 29
  bd4. bd8 r8 bd8 | % 30
  bd4. bd4. | % 31
  <bd cymc>4.-> bd8 bd8 r8 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 60" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Year 2 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 60" opus = "The snare's cross-stick pattern is the engine of the groove (a 3-2 clave over two bars): keep it quiet, even and steady. Bass drum locks with the bass line, long on 1 and a push on the 'and' of 2. Aux (shaker, tambourine, cabasa or cymbal) adds light touches on the 'ands'. Save the crashes for the last section." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-2 0 2) drumStyleTable = #(alist->hash-table #'((snare default #f 2) (sidestick cross #f 2) (bassdrum default #f -2) (crashcymbal cross #f 0) (ridecymbal cross #f 0))) \override Clef.stencil = ##f } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Latin groove" 4 = 112 \mark \default ss8\mf^\markup { \italic "light and bouncy" } r4 ss8 r4 ss8 r8 | % 1
  r4 ss8 r8 ss8 r4. | % 2
  ss8 r4 ss8 r4 ss8 r8 | % 3
  r4 ss8 r8 ss8 r4 sn16 sn16-> | % 4
  ss8 r4 ss8 r4 ss8 r8 | % 5
  r4 ss8 r8 ss8 r4. | % 6
  ss8 r4 ss8 r4 ss8 r8 | % 7
  r4 ss8 r8 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default ss8\mp^\markup { \italic "sing" } r4 ss8 r4 ss8 r8 | % 9
  r4 ss8 r8 ss8 r4. | % 10
  ss8 r4 ss8 r4 ss8 r8 | % 11
  r4 ss8 r8 ss8 r4 sn16 sn16-> | % 12
  ss8\< r4 ss8 r4 ss8 r8 | % 13
  r4 ss8 r8 ss8 r4. | % 14
  ss8 r4 ss8 r4 ss8 r8 | % 15
  r4 ss8\! r8 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default ss8\f r4 ss8 r4 ss8 r8 | % 17
  r4 ss8 r8 ss8 r4. | % 18
  ss8 r4 ss8 r4 ss8 r8 | % 19
  r4 ss8 r8 ss8 r4 sn16 sn16-> | % 20
  ss8 r4 ss8 r4 ss8 r8 | % 21
  r4 ss8 r8 ss8 r4. | % 22
  ss8 r4 ss8 r4 ss8 r8 | % 23
  r4 ss8 r8 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default ss8^\markup { \italic "brighter" } r4 ss8 r4 ss8 r8 | % 25
  r4 ss8 r8 ss8 r4. | % 26
  ss8 r4 ss8 r4 ss8 r8 | % 27
  r4 ss8 r8 ss8 r4 sn16 sn16-> | % 28
  ss8 r4 ss8 r4 ss8 r8 | % 29
  r4 ss8 r8 ss8 r4. | % 30
  ss8 r4 ss8 r4 ss8 r8 | % 31
  r4 ss8\ff r8 ss8 r4 sn16 sn16-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 1
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 2
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 3
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 4
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 5
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 6
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 7
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 8
  
  <bd cymc>4-> r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 9
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 10
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 11
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 12
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 13
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 14
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 15
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 16
  
  <bd cymc>4-> r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 17
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 18
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 19
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 20
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 21
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 22
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 23
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 24
  
  <bd cymc>4-> r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 25
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 26
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 27
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 28
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 29
  bd4 r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 30
  bd4 r8 <bd cymr>8-- bd4 r8 <bd cymr>8-- | % 31
  <bd cymc>4-> r8 <bd cymr>8-- bd4 bd8 cymr8-- | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 80" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Year 3 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 80" opus = "A backbeat part: the snare accents on 2 and 4 are the loudest, steadiest thing in the band, and the soft notes between them are barely heard. Bass drum locks with the bass line on 1 and 3 plus the pushes. Aux (suspended cymbal, tambourine or hi-hat) keeps steady quarter notes. Fills land on the next downbeat, and crashes mark each chorus and the key change." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-2 0 2) drumStyleTable = #(alist->hash-table #'((snare default #f 2) (sidestick cross #f 2) (bassdrum default #f -2) (crashcymbal cross #f 0) (ridecymbal cross #f 0))) \override Clef.stencil = ##f } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 4/4 \tempo "Driving rock" 4 = 126 \mark \default r4 sn4->\mf^\markup { \italic "straight eighths" } r4 sn4-> | % 1
  r4 sn4-> r8 sn8-. sn4-> | % 2
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 3
  r4 sn4-> r4 sn16 sn16 sn16 sn16-> | % 4
  r4 sn4-> r4 sn4-> | % 5
  r4 sn4-> r8 sn8-. sn4-> | % 6
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 7
  r4 sn4-> sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \mark \default r4 sn4->\f^\markup { \italic "chorus: open up" } r4 sn4-> | % 9
  r4 sn4-> r8 sn8-. sn4-> | % 10
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 11
  r4 sn4-> r4 sn16 sn16 sn16 sn16-> | % 12
  r4 sn4->\< r4 sn4-> | % 13
  r4 sn4-> r8 sn8-. sn4-> | % 14
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 15
  r4 sn4->\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 16
  \break
  \mark \default r4 sn4->\mp r4 sn4-> | % 17
  r4 sn4-> r8 sn8-. sn4-> | % 18
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 19
  r4 sn4-> r4 sn16 sn16 sn16 sn16-> | % 20
  r4 sn4->\< r4 sn4-> | % 21
  r4 sn4-> r8 sn8-. sn4-> | % 22
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 23
  r4 sn4->\! sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \mark \default r4 sn4->\ff^\markup { \italic "key change: lift" } r4 sn4-> | % 25
  r4 sn4-> r8 sn8-. sn4-> | % 26
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 27
  r4 sn4-> r4 sn16 sn16 sn16 sn16-> | % 28
  r4 sn4-> r4 sn4-> | % 29
  r4 sn4-> r8 sn8-. sn4-> | % 30
  r8 sn8-. sn4-> sn8-. r8 sn4-> | % 31
  r4 sn4-> r4 sn16 sn16 sn16 sn16-> | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 4/4 <bd cymr>4 cymr4 <bd cymr>4 cymr4 | % 1
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 2
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 3
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 4
  <bd cymr>4 cymr4 <bd cymr>4 cymr4 | % 5
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 6
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 7
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 8
  
  <bd cymc>4-> cymr4 <bd cymr>4 cymr4 | % 9
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 10
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 11
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 12
  <bd cymr>4 cymr4 <bd cymr>4 cymr4 | % 13
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 14
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 15
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 16
  
  <bd cymc>4-> cymr4 <bd cymr>4 cymr4 | % 17
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 18
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 19
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 20
  <bd cymr>4 cymr4 <bd cymr>4 cymr4 | % 21
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 22
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 23
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 24
  
  <bd cymc>4-> cymr4 <bd cymr>4 cymr4 | % 25
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 26
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 27
  <bd cymr>4 cymr4 <bd cymr>8 bd8 cymr4 | % 28
  <bd cymr>4 cymr4 <bd cymr>4 cymr4 | % 29
  <bd cymr>4 cymr8 bd8 <bd cymr>4 cymr4 | % 30
  <bd cymr>8 bd8 cymr4 <bd cymr>4 <bd cymr>4 | % 31
  <bd cymc>4-> cymr4 <bd cymr>8 bd8 cymr4 | % 32
 \bar "|." } } >>
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Snare Drum, Bass Drum & Aux Percussion — Year 4 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "The meter changes the feel, not the speed. In 7/8, bass drum plays each group (2+2+3) and the snare answers; in 5/4 rest and count 3+2 except for the written roll; in the finale play a full march, with a crash or any bright aux on each marked downbeat. Write the groupings above your part before you play." } \new DrumStaff \with { \override StaffSymbol.line-positions = #'(-2 0 2) drumStyleTable = #(alist->hash-table #'((snare default #f 2) (sidestick cross #f 2) (bassdrum default #f -2) (crashcymbal cross #f 0) (ridecymbal cross #f 0))) \override Clef.stencil = ##f } << \new DrumVoice { \voiceOne \drummode { \compressMMRests \time 2,2,3 7/8 \tempo "Driving" 4 = 96 \mark \default r4 sn8->\mf^\markup { \italic "2 + 2 + 3" } r2 | % 1
  r4 sn8-> r8 sn8-> sn8 r8 | % 2
  r4 sn8-> r2 | % 3
  sn8-> r4. sn16 sn16 sn16 sn16 sn16 sn16-> | % 4
  r4 sn8-> r2 | % 5
  r4 sn8-> r8 sn8-> sn8 r8 | % 6
  r4 sn8-> r2 | % 7
  sn8-> r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 8
  \break
  \time 3,2 5/4 \tempo "Lyrical" 4 = 72 \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  sn1:32 sn4:32 | % 16
  \break
  \time 2,2,3 7/8 \tempo "Tempo I" 4 = 96 \mark \default r4 sn8->\f r2 | % 17
  r4 sn8-> r8 sn8-> sn8 r8 | % 18
  r4 sn8-> r2 | % 19
  sn8-> r4. sn16 sn16 sn16 sn16 sn16 sn16-> | % 20
  r4 sn8-> r2 | % 21
  r4 sn8-> r8 sn8-> sn8 r8 | % 22
  r4 sn8-> r2 | % 23
  sn8-> r4 sn16 sn16 sn16 sn16 sn16 sn16 sn16 sn16 | % 24
  \break
  \time 4/4 \tempo "Maestoso" 4 = 76 \mark \default sn4-> sn4 sn4-> sn4 | % 25
  sn4.-> sn8 sn4-> sn4 | % 26
  sn4-> sn8 sn8 sn4-> sn8 sn8 | % 27
  sn4-> sn4 sn8 sn8 sn8 sn8 | % 28
  sn4->\< sn4 sn4-> sn4 | % 29
  sn4.-> sn8 sn4-> sn4 | % 30
  sn4-> sn8 sn8 sn4-> sn8 sn8 | % 31
  sn4->\!\ff sn4 sn8 sn8 sn8 sn8 | % 32
 \bar "|." } } \new DrumVoice { \voiceTwo \drummode { \time 2,2,3 7/8 bd4-> bd4-> bd4-> r8 | % 1
  bd4-> bd4-> bd4-> r8 | % 2
  bd4-> <bd cymr>8-> r8 bd4-> r8 | % 3
  bd4-> bd4-> bd4-> r8 | % 4
  bd4-> bd4-> bd4-> r8 | % 5
  bd4-> bd4-> bd4-> r8 | % 6
  bd4-> <bd cymr>8-> r8 bd4-> r8 | % 7
  bd4-> bd4-> bd4-> r8 | % 8
  
  \time 3,2 5/4 s1*5/4 | % 9
  s1*5/4 | % 10
  s1*5/4 | % 11
  s1*5/4 | % 12
  s1*5/4 | % 13
  s1*5/4 | % 14
  s1*5/4 | % 15
  R1*5/4 | % 16
  
  \time 2,2,3 7/8 <bd cymc>4-> bd4-> bd4-> r8 | % 17
  bd4-> bd4-> bd4-> r8 | % 18
  bd4-> <bd cymr>8-> r8 bd4-> r8 | % 19
  bd4-> bd4-> bd4-> r8 | % 20
  bd4-> bd4-> bd4-> r8 | % 21
  bd4-> bd4-> bd4-> r8 | % 22
  bd4-> <bd cymr>8-> r8 bd4-> r8 | % 23
  bd4-> bd4-> bd4-> r8 | % 24
  
  \time 4/4 <bd cymc>2-> bd2 | % 25
  bd2 bd4 bd4 | % 26
  bd2 <bd cymr>2 | % 27
  bd2 bd4 bd4 | % 28
  bd2 bd2 | % 29
  bd2 bd4 bd4 | % 30
  bd2 <bd cymr>2 | % 31
  <bd cymc>2-> bd4 bd4 | % 32
 \bar "|." } } >>
 } }

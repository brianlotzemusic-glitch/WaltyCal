\version "2.24.3"
#(set-global-staff-size 14.5)

\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.55\in right-margin = 0.55\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 0 ragged-right = ##f ragged-bottom = ##t ragged-last-bottom = ##t page-breaking = #ly:minimal-breaking
  system-system-spacing = #'((basic-distance . 16) (minimum-distance . 11) (padding . 3) (stretchability . 3))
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
    \override BarNumber.font-size = #-3 \override BarNumber.padding = #1.4 \override RehearsalMark.stencil = #(make-stencil-boxer 0.1 0.8 ly:text-interface::print)
    \override RehearsalMark.font-size = #1 \override MultiMeasureRest.expand-limit = #2 \override MetronomeMark.padding = #1.8 \override MetronomeMark.outside-staff-padding = #1.2
    \override RehearsalMark.padding = #2.0 \override RehearsalMark.outside-staff-padding = #1.4 \override TextScript.padding = #1.4 \override TextScript.outside-staff-padding = #1.0
    \override Script.padding = #0.9
    \override StaffGrouper.staff-staff-spacing.basic-distance = #7 \override StaffGrouper.staff-staff-spacing.minimum-distance = #5 \override StaffGrouper.staff-staff-spacing.padding = #0.5 }
  \context { \Voice \override DynamicLineSpanner.staff-padding = #3.2 \override DynamicLineSpanner.outside-staff-padding = #1.0 }
  \context { \Staff \override TimeSignature.break-align-anchor-alignment = #CENTER } }

\header { tagline = ##f }

\bookpart {  \header { title = "No. 1" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Andante" 4 = 66 \mark \default bes,1--\p | % 1
  ees,1-- \breathe | % 2
  ees,1-- | % 3
  bes,1-- \breathe | % 4
  bes,1-- | % 5
  ees,1-- \breathe | % 6
  a,1-- | % 7
  bes,1-- \breathe | % 8
  \break
  \mark \default d,4-.\mp r4 a,4-. r4 | % 9
  ees,4-. r4 bes,4-. r4 | % 10
  ees,4-. r4 bes,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  bes,4-.\< r4 f,4-. r4 | % 13
  ees,4-. r4 bes,4-. r4 | % 14
  ees,4-. r4 g,4-. r4 | % 15
  f,4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default bes,4--\f d,4-- f,4-- bes,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- \breathe | % 18
  d,4-- f,4-- a,4-- ees,4-- | % 19
  g,4-- d,4-- d,4-- a,4-- \breathe | % 20
  ees,4--\< g,4-- bes,4-- f,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- \breathe | % 22
  ees,4-- ees,4-- g,4-- f,4-- | % 23
  f,4--\! a,4-- a,4-- g,4-- \breathe | % 24
  \break
  \mark \default bes,2\mf bes,2 | % 25
  bes,1 \breathe | % 26
  ees,2 ees,2 | % 27
  f,1 \breathe | % 28
  bes,4\> bes,4 bes,2 | % 29
  ees,4 ees,4 ees,2 \breathe | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 58 \mark \default ees,1--\p | % 1
  bes,1-- \breathe | % 2
  ees,1-- | % 3
  g,1-- \breathe | % 4
  aes,1-- | % 5
  ees,1-- \breathe | % 6
  aes,1-- | % 7
  bes,1-- \breathe | % 8
  \break
  \mark \default ees,4-.\mp r4 bes,4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  ees,4-. r4 g,4-. r4 | % 11
  bes,4-. r4 d,4-. r4 | % 12
  aes,4-.\< r4 ees,4-. r4 | % 13
  ees,4-. r4 bes,4-. r4 | % 14
  aes,4-. r4 ees,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees,4--\mf g,4-- bes,4-- f,4-- | % 17
  bes,4-- f,4-- f,4-- bes,4-- \breathe | % 18
  ees,4-- ees,4-- g,4-- f,4-- | % 19
  bes,4-- d,4-- d,4-- bes,4-- \breathe | % 20
  aes,4--\< ees,4-- ees,4-- bes,4-- | % 21
  ees,4-- bes,4-- bes,4-- f,4-- \breathe | % 22
  aes,4-- ees,4-- ees,4-- bes,4-- | % 23
  bes,4--\! f,4-- f,4-- bes,4-- \breathe | % 24
  \break
  \mark \default ees,2--\f bes,2-- | % 25
  bes,2-- \breathe f,2-- | % 26
  ees,2-- g,2-- \breathe | % 27
  bes,2-- d,2-- | % 28
  aes,2--\> \breathe ees,2-- | % 29
  ees,2-- bes,2-- \breathe | % 30
  d,2--^\markup { \italic "rit." } f,2-- | % 31
  ees,2--\!\mp \breathe bes,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default f,1--\mp | % 1
  d,1-- | % 2
  bes,1-- \breathe | % 3
  e,1-- | % 4
  a,1-- | % 5
  d,1-- \breathe | % 6
  bes,1-- | % 7
  e,1-- | % 8
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 9
  d,4-. r4 a,4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  e,4-. r4 g,4-. r4 | % 12
  a,4-.\< r4 a,4-. r4 | % 13
  d,4-. r4 a,4-. r4 | % 14
  bes,4-. r4 f,4-. r4 | % 15
  e,4-.\! r4 g,4-. r4 | % 16
  \break
  \mark \default f,4--\mf a,4-- a,4-- g,4-- | % 17
  d,4-- a,4-- a,4-- e,4-- | % 18
  bes,4-- d,4-- f,4-- bes,4-- \breathe | % 19
  e,4-- g,4-- g,4-- f,4-- | % 20
  a,4--\< a,4-- a,4-- bes,4-- | % 21
  d,4-- a,4-- a,4-- e,4-- \breathe | % 22
  bes,4-- d,4-- f,4-- bes,4-- | % 23
  e,4--\! g,4-- g,4-- f,4-- | % 24
  \break
  \mark \default f,2--\f \breathe a,2-- | % 25
  d,2-- a,2-- | % 26
  bes,2-- f,2-- \breathe | % 27
  e,2-- g,2-- | % 28
  a,2--\> a,2-- | % 29
  bes,2-- \breathe f,2-- | % 30
  e,2--^\markup { \italic "rit." } g,2-- | % 31
  f,2--\!\mp a,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "March" 2 = 54 \mark \default bes,4-.\mf r4 f,4-. r4 | % 1
  bes,4-. r4 f,4-. r4 | % 2
  f,4-. r4 a,4-. r4 | % 3
  f,4-. r4 a,4-. r4 | % 4
  bes,4-. r4 f,4-. r4 | % 5
  bes,4-. r4 f,4-. r4 | % 6
  a,4-. r4 a,4-. r4 | % 7
  bes,4-. r4 f,4-. r4 | % 8
  \break
  \mark \default bes,4-.\f r4 f,4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  f,4-. r4 a,4-. r4 | % 11
  f,4-. r4 a,4-. r4 | % 12
  bes,4-.\< r4 f,4-. r4 | % 13
  ees,4-. r4 bes,4-. r4 | % 14
  ees,4-. r4 g,4-. r4 | % 15
  f,4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default bes,4-. r4 f,4-. r4 | % 17
  bes,4-. r4 f,4-. r4 | % 18
  d,4-. r4 a,4-. r4 | % 19
  d,4-. r4 a,4-. r4 | % 20
  g,4-.\< r4 d,4-. r4 | % 21
  ees,4-. r4 bes,4-. r4 | % 22
  ees,4-. r4 g,4-. r4 | % 23
  f,4-.\! r4 a,4-. r4 | % 24
  \break
  \mark \default bes,4-.\ff r4 f,4-. r4 | % 25
  bes,4-. r4 f,4-. r4 | % 26
  ees,4-. r4 g,4-. r4 | % 27
  ees,4-. r4 bes,4-. r4 | % 28
  ees,4-.\> r4 bes,4-. r4 | % 29
  ees,4-. r4 g,4-. r4 | % 30
  a,4-.^\markup { \italic "rit." } r4 a,4-. r4 | % 31
  bes,4-.\!\mp r4 f,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default f,1--\p | % 1
  e,1-- \breathe | % 2
  d,1-- | % 3
  a,1-- \breathe | % 4
  bes,1-- | % 5
  f,1-- \breathe | % 6
  bes,1-- | % 7
  e,1-- \breathe | % 8
  \break
  \mark \default a,4-.\mp r4 a,4-. r4 | % 9
  e,4-. r4 g,4-. r4 | % 10
  d,4-. r4 a,4-. r4 | % 11
  a,4-. r4 e,4-. r4 | % 12
  d,4-.\< r4 f,4-. r4 | % 13
  f,4-. r4 a,4-. r4 | % 14
  bes,4-. r4 f,4-. r4 | % 15
  e,4-.\! r4 g,4-. r4 | % 16
  \break
  \mark \default a,4--\f a,4-- a,4-- bes,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- \breathe | % 18
  d,4-- f,4-- a,4-- e,4-- | % 19
  a,4-- e,4-- e,4-- bes,4-- \breathe | % 20
  d,4--\< d,4-- f,4-- e,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- \breathe | % 22
  bes,4-- d,4-- f,4-- bes,4-- | % 23
  e,4--\! g,4-- g,4-- f,4-- \breathe | % 24
  \break
  \mark \default f,2--\mf a,2-- | % 25
  e,2-- g,2-- \breathe | % 26
  d,2-- a,2-- | % 27
  a,2-- e,2-- \breathe | % 28
  bes,2--\> f,2-- | % 29
  a,2-- a,2-- \breathe | % 30
  e,2--^\markup { \italic "rit." } g,2-- | % 31
  a,2--\!\mp a,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 104 \mark \default ees,2--\mf bes,2-- | % 1
  ees,2-- g,2-- | % 2
  aes,2-- aes,2-- \breathe | % 3
  bes,2-- f,2-- | % 4
  ees,2-- bes,2-- | % 5
  ees,2-- bes,2-- \breathe | % 6
  d,2-- f,2-- | % 7
  ees,2-- bes,2-- | % 8
  \break
  \mark \default ees,4-.\mp r4 g,4-. r4 | % 9
  g,4-. r4 d,4-. r4 | % 10
  f,4-. r4 aes,4-. r4 | % 11
  f,4-. r4 aes,4-. r4 | % 12
  bes,4-.\< r4 d,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  ees,4-. r4 bes,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees,2--\mf bes,2-- | % 17
  ees,2-- bes,2-- | % 18
  d,2-- f,2-- \breathe | % 19
  ees,2-- bes,2-- | % 20
  ees,2--\< g,2-- | % 21
  aes,2-- ees,2-- \breathe | % 22
  f,2-- aes,2-- | % 23
  bes,2--\! f,2-- | % 24
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- \breathe | % 25
  ees,4-- g,4-- g,4-- f,4-- | % 26
  f,4-- aes,4-- aes,4-- g,4-- | % 27
  bes,4-- f,4-- f,4-- bes,4-- \breathe | % 28
  ees,4--\> ees,4-- g,4-- f,4-- | % 29
  f,4-- aes,4-- aes,4-- g,4-- | % 30
  d,4--^\markup { \italic "rit." } d,4-- f,4-- ees,4-- \breathe | % 31
  ees,4--\!\mp bes,4-- bes,4-- f,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Lento" 4 = 54 \mark \default f,1--\pp | % 1
  f,1-- \breathe | % 2
  f,1-- | % 3
  e,1-- \breathe | % 4
  f,1-- | % 5
  f,1-- \breathe | % 6
  e,1-- | % 7
  f,1-- \breathe | % 8
  \break
  \mark \default f,1--\p | % 9
  d,1-- \breathe | % 10
  g,1-- | % 11
  e,1-- \breathe | % 12
  f,1--\< | % 13
  g,1-- \breathe | % 14
  f,1-- | % 15
  e,1--\! \breathe | % 16
  \break
  \mark \default f,4-.\mp r4 a,4-. r4 | % 17
  f,4-. r4 a,4-. r4 | % 18
  f,4-. r4 a,4-. r4 | % 19
  f,4-. r4 a,4-. r4 | % 20
  bes,4-.\< r4 f,4-. r4 | % 21
  bes,4-. r4 f,4-. r4 | % 22
  g,4-. r4 d,4-. r4 | % 23
  e,4-.\! r4 g,4-. r4 | % 24
  \break
  \mark \default f,1--\p | % 25
  bes,1-- \breathe | % 26
  g,1-- | % 27
  a,1-- \breathe | % 28
  g,1--\> | % 29
  g,1-- \breathe | % 30
  e,1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" opus = "Open with a big, proud brass sound, answer softly in the woodwinds, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ees \major \tempo "Maestoso" 2 = 50 \mark \default ees4\f ees4 ees2 | % 1
  ees1 | % 2
  f4 f4 f2 \breathe | % 3
  bes1 | % 4
  ees2 ees2 | % 5
  ees1 \breathe | % 6
  d4 d4 d2 | % 7
  ees1 | % 8
  \break
  \mark \default ees,2--\mp \breathe bes,2-- | % 9
  ees,2-- bes,2-- | % 10
  bes,2-- f,2-- \breathe | % 11
  bes,2-- f,2-- | % 12
  ees,2--\< bes,2-- | % 13
  aes,2-- \breathe ees,2-- | % 14
  f,2-- aes,2-- | % 15
  bes,2--\! f,2-- \breathe | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  bes,4-- d,4-- f,4-- bes,4-- \breathe | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  ees,4--\< ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- \breathe | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  bes,4--\! f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,4-.\ff r4 bes,4-. r4 | % 25
  ees,4-. r4 bes,4-. r4 | % 26
  aes,4-. r4 aes,4-. r4 | % 27
  aes,4-. r4 ees,4-. r4 | % 28
  aes,4-.\> r4 ees,4-. r4 | % 29
  f,4-. r4 aes,4-. r4 | % 30
  d,4-.^\markup { \italic "rit." } r4 f,4-. r4 | % 31
  ees,4-.\!\mp r4 bes,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro" 2 = 58 \mark \default bes,1--\mf | % 1
  f,1-- | % 2
  g,1-- \breathe | % 3
  f,1-- | % 4
  bes,1-- | % 5
  f,1-- \breathe | % 6
  ees,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default bes,4-. r4 f,4-. r4 | % 9
  f,4-. r4 a,4-. r4 | % 10
  g,4-. r4 bes,4-. r4 | % 11
  f,4-. r4 a,4-. r4 | % 12
  bes,4-.\< r4 f,4-. r4 | % 13
  f,4-. r4 a,4-. r4 | % 14
  ees,4-. r4 bes,4-. r4 | % 15
  f,4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default bes,4--\f d,4-- f,4-- bes,4-- | % 17
  f,4-- a,4-- a,4-- g,4-- | % 18
  g,4-- g,4-- bes,4-- a,4-- \breathe | % 19
  f,4-- a,4-- a,4-- g,4-- | % 20
  bes,4--\< d,4-- f,4-- bes,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- \breathe | % 22
  ees,4-- g,4-- bes,4-- f,4-- | % 23
  f,4--\! a,4-- a,4-- g,4-- | % 24
  \break
  \mark \default bes,2--\ff f,2-- \breathe | % 25
  f,2-- a,2-- | % 26
  g,2-- bes,2-- | % 27
  f,2-- a,2-- \breathe | % 28
  bes,2--\> f,2-- | % 29
  ees,2-- bes,2-- | % 30
  f,2--^\markup { \italic "rit." } a,2-- \breathe | % 31
  bes,2--\!\mp f,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default f,4--\mf a,4-- a,4-- g,4-- | % 1
  d,4-- a,4-- a,4-- e,4-- | % 2
  a,4-- e,4-- e,4-- bes,4-- \breathe | % 3
  e,4-- g,4-- g,4-- f,4-- | % 4
  f,4-- a,4-- a,4-- g,4-- | % 5
  f,4-- a,4-- a,4-- g,4-- \breathe | % 6
  e,4-- e,4-- g,4-- f,4-- | % 7
  f,4-- a,4-- a,4-- g,4-- | % 8
  \break
  \mark \default bes,2--\mp \breathe f,2-- | % 9
  bes,2-- d,2-- | % 10
  e,2-- g,2-- \breathe | % 11
  f,2-- a,2-- | % 12
  d,2--\< f,2-- | % 13
  e,2-- \breathe g,2-- | % 14
  f,2-- a,2-- | % 15
  e,2--\! g,2-- \breathe | % 16
  \break
  \mark \default f,4-.\f r4 a,4-. r4 | % 17
  f,4-. r4 a,4-. r4 | % 18
  d,4-. r4 a,4-. r4 | % 19
  a,4-. r4 e,4-. r4 | % 20
  bes,4-.\< r4 f,4-. r4 | % 21
  bes,4-. r4 f,4-. r4 | % 22
  g,4-. r4 d,4-. r4 | % 23
  e,4-.\! r4 g,4-. r4 | % 24
  \break
  \mark \default f,2\ff f,2 | % 25
  d,1 | % 26
  a,2 \breathe a,2 | % 27
  a,1 | % 28
  bes,4\> bes,4 bes,2 \breathe | % 29
  g,4 g,4 g,2 | % 30
  e,2^\markup { \italic "rit." } e,2 | % 31
  f,1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 11" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 64 \mark \default ees,1--\p | % 1
  g,1-- \breathe | % 2
  aes,1-- | % 3
  aes,1-- \breathe | % 4
  g,1-- | % 5
  g,1-- \breathe | % 6
  g,1-- | % 7
  ees,1-- \breathe | % 8
  \break
  \mark \default ees,4-.\mp r4 g,4-. r4 | % 9
  aes,4-. r4 ees,4-. r4 | % 10
  d,4-. r4 f,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  f,4-. r4 aes,4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default g,4--\f d,4-- d,4-- aes,4-- | % 17
  g,4-- d,4-- d,4-- aes,4-- \breathe | % 18
  g,4-- d,4-- d,4-- aes,4-- | % 19
  g,4-- d,4-- d,4-- aes,4-- \breathe | % 20
  ees,4--\< ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- \breathe | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  g,4--\! d,4-- d,4-- aes,4-- \breathe | % 24
  \break
  \mark \default ees,1\mf | % 25
  ees,2 ees,2 \breathe | % 26
  f,1 | % 27
  f,2 f,2 \breathe | % 28
  aes,2\> aes,4 aes,4 | % 29
  aes,2 aes,4 aes,4 \breathe | % 30
  g,2.^\markup { \italic "rit." } g,4 | % 31
  ees,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Waltz" 4 = 116 \mark \default ees,4--\mp r2 | % 1
  aes,4-- r2 | % 2
  aes,4-- r2 | % 3
  bes,4-- r2 | % 4
  ees,4-- r2 | % 5
  aes,4-- r2 | % 6
  d,4-- r2 | % 7
  bes,4-- r2 | % 8
  \break
  \mark \default ees,4--\mf r2 | % 9
  aes,4-- r2 | % 10
  bes,4-- r2 | % 11
  bes,4-- r2 | % 12
  ees,4--\< r2 | % 13
  ees,4-- r2 | % 14
  f,4-- r2 | % 15
  f,4--\! r2 | % 16
  \break
  \mark \default ees,4--\f r2 | % 17
  f,4-- r2 | % 18
  g,4-- r2 | % 19
  ees,4-- r2 | % 20
  g,4--\< r2 | % 21
  ees,4-- r2 | % 22
  f,4-- r2 | % 23
  f,4--\! r2 | % 24
  \break
  \mark \default bes,4\mf bes,2 | % 25
  ees,4 ees,2 | % 26
  ees,4 ees,2 | % 27
  f,4 f,2 \breathe | % 28
  aes,4\> aes,2 | % 29
  f,4 f,2 | % 30
  bes,2^\markup { \italic "rit." } bes,4 | % 31
  g,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Andante" 4 = 74 \mark \default ees,1--\p | % 1
  aes,1-- \breathe | % 2
  aes,1-- | % 3
  g,1-- \breathe | % 4
  ees,1-- | % 5
  aes,1-- \breathe | % 6
  aes,1-- | % 7
  g,1-- \breathe | % 8
  \break
  \mark \default ees,4-.\mp r4 g,4-. r4 | % 9
  aes,4-. r4 ees,4-. r4 | % 10
  aes,4-. r4 aes,4-. r4 | % 11
  g,4-. r4 d,4-. r4 | % 12
  ees,4-.\< r4 g,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  aes,4-. r4 aes,4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default ees,4--\mf ees,4-- g,4-- f,4-- | % 17
  aes,4-- ees,4-- ees,4-- bes,4-- \breathe | % 18
  aes,4-- aes,4-- aes,4-- bes,4-- | % 19
  g,4-- d,4-- d,4-- aes,4-- \breathe | % 20
  ees,4--\< ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- \breathe | % 22
  aes,4-- aes,4-- aes,4-- bes,4-- | % 23
  g,4--\! d,4-- d,4-- aes,4-- \breathe | % 24
  \break
  \mark \default ees,2--\f g,2-- | % 25
  aes,2-- ees,2-- \breathe | % 26
  f,2-- aes,2-- | % 27
  g,2-- d,2-- \breathe | % 28
  ees,2--\> g,2-- | % 29
  aes,2-- ees,2-- \breathe | % 30
  g,2--^\markup { \italic "rit." } d,2-- | % 31
  ees,2--\!\mp g,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Vivace" 4 = 108 \mark \default ees,2--\mf bes,2-- | % 1
  bes,2-- f,2-- | % 2
  ees,2-- bes,2-- \breathe | % 3
  bes,2-- f,2-- | % 4
  ees,2-- bes,2-- | % 5
  ees,2-- bes,2-- \breathe | % 6
  d,2-- f,2-- | % 7
  ees,2-- bes,2-- | % 8
  \break
  \mark \default ees,4-.\mp r4 bes,4-. r4 | % 9
  ees,4-. r4 g,4-. r4 | % 10
  aes,4-. r4 aes,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  f,4-. r4 aes,4-. r4 | % 14
  f,4-. r4 aes,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees,2--\mf bes,2-- | % 17
  bes,2-- f,2-- | % 18
  ees,2-- bes,2-- \breathe | % 19
  bes,2-- d,2-- | % 20
  aes,2--\< ees,2-- | % 21
  aes,2-- ees,2-- \breathe | % 22
  aes,2-- aes,2-- | % 23
  bes,2--\! f,2-- | % 24
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- \breathe | % 25
  ees,4-- g,4-- g,4-- f,4-- | % 26
  aes,4-- aes,4-- aes,4-- bes,4-- | % 27
  bes,4-- f,4-- f,4-- bes,4-- \breathe | % 28
  ees,4--\> ees,4-- g,4-- f,4-- | % 29
  f,4-- aes,4-- aes,4-- g,4-- | % 30
  d,4--^\markup { \italic "rit." } d,4-- f,4-- ees,4-- \breathe | % 31
  ees,4--\!\mp bes,4-- bes,4-- f,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 82 \mark \default ees,1--\mp | % 1
  aes,1-- | % 2
  f,1-- \breathe | % 3
  g,1-- | % 4
  ees,1-- | % 5
  aes,1-- \breathe | % 6
  aes,1-- | % 7
  g,1-- | % 8
  \break
  \mark \default ees,4-. r4 g,4-. r4 | % 9
  aes,4-. r4 ees,4-. r4 | % 10
  f,4-. r4 aes,4-. r4 | % 11
  g,4-. r4 d,4-. r4 | % 12
  ees,4-.\< r4 g,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  aes,4-. r4 aes,4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default ees,4--\mf ees,4-- g,4-- f,4-- | % 17
  aes,4-- ees,4-- ees,4-- bes,4-- | % 18
  f,4-- aes,4-- aes,4-- g,4-- \breathe | % 19
  g,4-- d,4-- d,4-- aes,4-- | % 20
  ees,4--\< ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- \breathe | % 22
  aes,4-- aes,4-- aes,4-- bes,4-- | % 23
  g,4--\! d,4-- d,4-- aes,4-- | % 24
  \break
  \mark \default ees,2--\f \breathe g,2-- | % 25
  aes,2-- ees,2-- | % 26
  f,2-- aes,2-- \breathe | % 27
  g,2-- d,2-- | % 28
  ees,2--\> g,2-- | % 29
  aes,2-- \breathe aes,2-- | % 30
  g,2--^\markup { \italic "rit." } d,2-- | % 31
  ees,2--\!\mp g,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Andante" 4 = 92 \mark \default ees,4-.\mf r4 bes,4-. r4 | % 1
  aes,4-. r4 ees,4-. r4 | % 2
  f,4-. r4 aes,4-. r4 | % 3
  bes,4-. r4 f,4-. r4 | % 4
  ees,4-. r4 bes,4-. r4 | % 5
  aes,4-. r4 ees,4-. r4 | % 6
  bes,4-. r4 f,4-. r4 | % 7
  g,4-. r4 bes,4-. r4 | % 8
  \break
  \mark \default ees,2--\mp bes,2-- | % 9
  f,2-- aes,2-- | % 10
  aes,2-- \breathe ees,2-- | % 11
  ees,2-- bes,2-- | % 12
  ees,2--\< bes,2-- \breathe | % 13
  aes,2-- ees,2-- | % 14
  ees,2-- bes,2-- | % 15
  bes,2--\! \breathe f,2-- | % 16
  \break
  \mark \default ees,4--\mf g,4-- bes,4-- f,4-- | % 17
  aes,4-- ees,4-- ees,4-- bes,4-- \breathe | % 18
  bes,4-- d,4-- f,4-- bes,4-- | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  bes,4--\< d,4-- f,4-- bes,4-- \breathe | % 21
  ees,4-- bes,4-- bes,4-- f,4-- | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  bes,4--\! f,4-- f,4-- bes,4-- \breathe | % 24
  \break
  \mark \default ees,1--\f | % 25
  ees,1-- | % 26
  aes,1-- \breathe | % 27
  f,1-- | % 28
  aes,1--\> | % 29
  f,1-- \breathe | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  g,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 17" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 66 \mark \default ees,1--\p | % 1
  ees,1-- \breathe | % 2
  f,1-- | % 3
  f,1-- \breathe | % 4
  ees,1-- | % 5
  ees,1-- \breathe | % 6
  g,1-- | % 7
  ees,1-- \breathe | % 8
  \break
  \mark \default aes,4-.\mp r4 ees,4-. r4 | % 9
  aes,4-. r4 aes,4-. r4 | % 10
  g,4-. r4 d,4-. r4 | % 11
  g,4-. r4 d,4-. r4 | % 12
  ees,4-.\< r4 g,4-. r4 | % 13
  aes,4-. r4 aes,4-. r4 | % 14
  f,4-. r4 aes,4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default ees,4--\f ees,4-- g,4-- f,4-- | % 17
  ees,4-- g,4-- g,4-- f,4-- \breathe | % 18
  ees,4-- g,4-- bes,4-- f,4-- | % 19
  bes,4-- f,4-- f,4-- bes,4-- \breathe | % 20
  f,4--\< aes,4-- aes,4-- g,4-- | % 21
  ees,4-- g,4-- g,4-- f,4-- \breathe | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  g,4--\! d,4-- d,4-- aes,4-- \breathe | % 24
  \break
  \mark \default ees,1\mf | % 25
  ees,1 \breathe | % 26
  bes,1 | % 27
  aes,1 \breathe | % 28
  aes,2\> aes,2 | % 29
  bes,2 bes,2 \breathe | % 30
  g,2.^\markup { \italic "rit." } g,4 | % 31
  ees,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Adagio" 4 = 64 \mark \default ees,2.--\p | % 1
  ees,2.-- | % 2
  aes,2.-- \breathe | % 3
  bes,2.-- | % 4
  ees,2.-- | % 5
  ees,2.-- \breathe | % 6
  aes,2.-- | % 7
  bes,2.-- | % 8
  \break
  \mark \default ees,4--\mp g,4-- bes,4-- \breathe | % 9
  ees,4-- g,4-- g,4-- | % 10
  aes,4-- ees,4-- ees,4-- | % 11
  bes,4-- f,4-- f,4-- \breathe | % 12
  ees,4--\< g,4-- bes,4-- | % 13
  ees,4-- g,4-- g,4-- | % 14
  aes,4-- ees,4-- ees,4-- \breathe | % 15
  bes,4--\! f,4-- f,4-- | % 16
  \break
  \mark \default ees,4--\mf g,4-- bes,4-- | % 17
  ees,4-- g,4-- g,4-- \breathe | % 18
  aes,4-- ees,4-- ees,4-- | % 19
  bes,4-- f,4-- f,4-- | % 20
  ees,4--\< g,4-- bes,4-- \breathe | % 21
  ees,4-- g,4-- g,4-- | % 22
  aes,4-- ees,4-- ees,4-- | % 23
  bes,4--\! f,4-- f,4-- \breathe | % 24
  \break
  \mark \default ees,4--\f g,4-- bes,4-- | % 25
  ees,4-- g,4-- g,4-- | % 26
  aes,4-- ees,4-- ees,4-- \breathe | % 27
  d,4-- f,4-- f,4-- | % 28
  ees,4--\> g,4-- bes,4-- | % 29
  ees,4-- g,4-- g,4-- \breathe | % 30
  bes,4--^\markup { \italic "rit." } d,4-- f,4-- | % 31
  ees,4--\!\mp bes,4-- bes,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 80 \mark \default ees,1--\mp | % 1
  f,1-- \breathe | % 2
  bes,1-- | % 3
  g,1-- \breathe | % 4
  ees,1-- | % 5
  f,1-- \breathe | % 6
  bes,1-- | % 7
  g,1-- \breathe | % 8
  \break
  \mark \default ees,4-. r4 g,4-. r4 | % 9
  f,4-. r4 aes,4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  g,4-. r4 d,4-. r4 | % 12
  ees,4-.\< r4 g,4-. r4 | % 13
  f,4-. r4 aes,4-. r4 | % 14
  bes,4-. r4 f,4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default ees,4--\mf ees,4-- g,4-- f,4-- | % 17
  f,4-- aes,4-- aes,4-- g,4-- \breathe | % 18
  bes,4-- d,4-- f,4-- bes,4-- | % 19
  g,4-- d,4-- d,4-- aes,4-- \breathe | % 20
  ees,4--\< ees,4-- g,4-- f,4-- | % 21
  f,4-- aes,4-- aes,4-- g,4-- \breathe | % 22
  bes,4-- d,4-- f,4-- bes,4-- | % 23
  g,4--\! d,4-- d,4-- aes,4-- \breathe | % 24
  \break
  \mark \default ees,2--\f g,2-- | % 25
  f,2-- aes,2-- \breathe | % 26
  bes,2-- f,2-- | % 27
  g,2-- d,2-- \breathe | % 28
  ees,2--\> g,2-- | % 29
  f,2-- aes,2-- \breathe | % 30
  g,2--^\markup { \italic "rit." } d,2-- | % 31
  ees,2--\!\mp g,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" opus = "Short notes, bright sound: do not let the tempo drag." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Vivace" 4 = 98 \mark \default ees,2--\mf bes,2-- | % 1
  aes,2-- aes,2-- | % 2
  aes,2-- \breathe ees,2-- | % 3
  ees,2-- bes,2-- | % 4
  ees,2-- g,2-- \breathe | % 5
  f,2-- aes,2-- | % 6
  d,2-- f,2-- | % 7
  ees,2-- \breathe bes,2-- | % 8
  \break
  \mark \default ees,4-.\mp r4 g,4-. r4 | % 9
  f,4-. r4 aes,4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  ees,4-. r4 bes,4-. r4 | % 12
  ees,4-.\< r4 g,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  f,4-. r4 aes,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees,2--\mf bes,2-- | % 17
  bes,2-- f,2-- | % 18
  g,2-- \breathe bes,2-- | % 19
  aes,2-- ees,2-- | % 20
  g,2--\< d,2-- \breathe | % 21
  aes,2-- ees,2-- | % 22
  f,2-- aes,2-- | % 23
  bes,2--\! \breathe f,2-- | % 24
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 25
  ees,4-- g,4-- g,4-- f,4-- \breathe | % 26
  f,4-- aes,4-- aes,4-- g,4-- | % 27
  bes,4-- f,4-- f,4-- bes,4-- | % 28
  ees,4--\> ees,4-- g,4-- f,4-- \breathe | % 29
  f,4-- aes,4-- aes,4-- g,4-- | % 30
  d,4--^\markup { \italic "rit." } d,4-- f,4-- ees,4-- | % 31
  ees,4--\!\mp bes,4-- bes,4-- f,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 21" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 108 \mark \default ees,2--\mf g,2-- | % 1
  ees,2-- bes,2-- | % 2
  f,2-- aes,2-- \breathe | % 3
  f,2-- aes,2-- | % 4
  ees,2-- g,2-- | % 5
  g,2-- d,2-- \breathe | % 6
  g,2-- d,2-- | % 7
  ees,2-- g,2-- | % 8
  \break
  \mark \default g,4-.\mp r4 d,4-. r4 | % 9
  ees,4-. r4 g,4-. r4 | % 10
  aes,4-. r4 aes,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  f,4-. r4 aes,4-. r4 | % 14
  ees,4-. r4 g,4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default ees,2--\mf g,2-- | % 17
  ees,2-- bes,2-- | % 18
  bes,2-- f,2-- \breathe | % 19
  g,2-- d,2-- | % 20
  ees,2--\< g,2-- | % 21
  aes,2-- ees,2-- \breathe | % 22
  f,2-- aes,2-- | % 23
  g,2--\! d,2-- | % 24
  \break
  \mark \default f,4--\f aes,4-- aes,4-- g,4-- \breathe | % 25
  f,4-- aes,4-- aes,4-- g,4-- | % 26
  ees,4-- ees,4-- g,4-- f,4-- | % 27
  g,4-- d,4-- d,4-- aes,4-- \breathe | % 28
  aes,4--\> ees,4-- ees,4-- bes,4-- | % 29
  aes,4-- aes,4-- aes,4-- bes,4-- | % 30
  g,4--^\markup { \italic "rit." } d,4-- d,4-- aes,4-- \breathe | % 31
  ees,4--\!\mp g,4-- g,4-- f,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 50 \mark \default f,1--\pp | % 1
  e,1-- \breathe | % 2
  f,1-- | % 3
  ees,1-- \breathe | % 4
  aes,1-- | % 5
  g,1-- \breathe | % 6
  e,1-- | % 7
  f,1-- \breathe | % 8
  \break
  \mark \default des,1--\p | % 9
  bes,1-- \breathe | % 10
  e,1-- | % 11
  f,1-- \breathe | % 12
  f,1--\< | % 13
  bes,1-- \breathe | % 14
  f,1-- | % 15
  e,1--\! \breathe | % 16
  \break
  \mark \default f,4-.\mp r4 aes,4-. r4 | % 17
  e,4-. r4 g,4-. r4 | % 18
  f,4-. r4 aes,4-. r4 | % 19
  ees,4-. r4 bes,4-. r4 | % 20
  aes,4-.\< r4 ees,4-. r4 | % 21
  bes,4-. r4 f,4-. r4 | % 22
  bes,4-. r4 f,4-. r4 | % 23
  e,4-.\! r4 g,4-. r4 | % 24
  \break
  \mark \default e,1--\p | % 25
  des,1-- \breathe | % 26
  f,1-- | % 27
  e,1-- \breathe | % 28
  f,1--\> | % 29
  bes,1-- \breathe | % 30
  e,1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \major \tempo "Moderato" 4 = 66 \mark \default f,2.--\p | % 1
  d,2.-- | % 2
  bes,2.-- \breathe | % 3
  e,2.-- | % 4
  f,2.-- | % 5
  d,2.-- \breathe | % 6
  bes,2.-- | % 7
  e,2.-- | % 8
  \break
  \mark \default f,4--\mp a,4-- a,4-- \breathe | % 9
  d,4-- a,4-- a,4-- | % 10
  bes,4-- d,4-- f,4-- | % 11
  e,4-- g,4-- g,4-- \breathe | % 12
  f,4--\< a,4-- a,4-- | % 13
  f,4-- a,4-- a,4-- | % 14
  bes,4-- d,4-- f,4-- \breathe | % 15
  e,4--\! g,4-- g,4-- | % 16
  \break
  \mark \default f,4--\mf a,4-- a,4-- | % 17
  d,4-- a,4-- a,4-- \breathe | % 18
  bes,4-- d,4-- f,4-- | % 19
  e,4-- g,4-- g,4-- | % 20
  f,4--\< a,4-- a,4-- \breathe | % 21
  f,4-- a,4-- a,4-- | % 22
  bes,4-- d,4-- f,4-- | % 23
  e,4--\! g,4-- g,4-- \breathe | % 24
  \break
  \mark \default f,4--\f a,4-- a,4-- | % 25
  d,4-- a,4-- a,4-- | % 26
  bes,4-- d,4-- f,4-- \breathe | % 27
  e,4-- g,4-- g,4-- | % 28
  f,4--\> a,4-- a,4-- | % 29
  f,4-- a,4-- a,4-- \breathe | % 30
  e,4--^\markup { \italic "rit." } e,4-- g,4-- | % 31
  a,4--\!\mp a,4-- a,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Andante" 4 = 72 \mark \default g,1--\p | % 1
  bes,1-- \breathe | % 2
  bes,1-- | % 3
  ees,1-- \breathe | % 4
  ees,1-- | % 5
  d,1-- \breathe | % 6
  fis,1-- | % 7
  g,1-- \breathe | % 8
  \break
  \mark \default ees,4-.\mp r4 bes,4-. r4 | % 9
  f,4-. r4 a,4-. r4 | % 10
  d,4-. r4 a,4-. r4 | % 11
  g,4-. r4 d,4-. r4 | % 12
  ees,4-.\< r4 g,4-. r4 | % 13
  d,4-. r4 a,4-. r4 | % 14
  g,4-. r4 d,4-. r4 | % 15
  d,4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  d,4-- a,4-- a,4-- ees,4-- \breathe | % 18
  g,4-- bes,4-- d,4-- a,4-- | % 19
  d,4-- a,4-- a,4-- ees,4-- \breathe | % 20
  bes,4--\< bes,4-- d,4-- bes,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- \breathe | % 22
  ees,4-- ees,4-- g,4-- f,4-- | % 23
  fis,4--\! a,4-- a,4-- g,4-- \breathe | % 24
  \break
  \mark \default bes,1\mf | % 25
  ees,1 \breathe | % 26
  d,1 | % 27
  g,1 \breathe | % 28
  ees,2\> ees,2 | % 29
  f,2 f,2 \breathe | % 30
  fis,2.^\markup { \italic "rit." } fis,4 | % 31
  g,1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \minor \tempo "Allegro" 4 = 84 \mark \default a,1--\mp | % 1
  a,1-- | % 2
  f,1-- \breathe | % 3
  e,1-- | % 4
  a,1-- | % 5
  f,1-- \breathe | % 6
  d,1-- | % 7
  gis,1-- | % 8
  \break
  \mark \default a,4-. r4 e,4-. r4 | % 9
  a,4-. r4 a,4-. r4 | % 10
  f,4-. r4 a,4-. r4 | % 11
  e,4-. r4 gis,4-. r4 | % 12
  a,4-.\< r4 e,4-. r4 | % 13
  f,4-. r4 a,4-. r4 | % 14
  d,4-. r4 a,4-. r4 | % 15
  gis,4-.\! r4 gis,4-. r4 | % 16
  \break
  \mark \default a,4--\mf e,4-- e,4-- a,4-- | % 17
  a,4-- a,4-- a,4-- a,4-- | % 18
  f,4-- f,4-- a,4-- g,4-- \breathe | % 19
  e,4-- gis,4-- gis,4-- f,4-- | % 20
  a,4--\< e,4-- e,4-- a,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- \breathe | % 22
  d,4-- f,4-- a,4-- e,4-- | % 23
  gis,4--\! gis,4-- gis,4-- a,4-- | % 24
  \break
  \mark \default a,2--\f \breathe e,2-- | % 25
  a,2-- a,2-- | % 26
  f,2-- a,2-- \breathe | % 27
  e,2-- gis,2-- | % 28
  a,2--\> e,2-- | % 29
  f,2-- \breathe a,2-- | % 30
  e,2--^\markup { \italic "rit." } gis,2-- | % 31
  a,2--\!\mp e,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Tempo di marcia" 4 = 100 \mark \default ees,4-.\mf r4 bes,4-. r4 | % 1
  f,4-. r4 aes,4-. r4 | % 2
  bes,4-. r4 f,4-. r4 | % 3
  ees,4-. r4 bes,4-. r4 | % 4
  ees,4-. r4 g,4-. r4 | % 5
  f,4-. r4 aes,4-. r4 | % 6
  d,4-. r4 f,4-. r4 | % 7
  ees,4-. r4 bes,4-. r4 | % 8
  \break
  \mark \default ees,4-.\f r4 g,4-. r4 | % 9
  f,4-. r4 aes,4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  ees,4-. r4 bes,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  f,4-. r4 aes,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees,4-. r4 bes,4-. r4 | % 17
  bes,4-. r4 f,4-. r4 | % 18
  ees,4-. r4 bes,4-. r4 | % 19
  aes,4-. r4 ees,4-. r4 | % 20
  aes,4-.\< r4 ees,4-. r4 | % 21
  ees,4-. r4 bes,4-. r4 | % 22
  aes,4-. r4 aes,4-. r4 | % 23
  bes,4-.\! r4 f,4-. r4 | % 24
  \break
  \mark \default ees,4-.\ff r4 bes,4-. r4 | % 25
  ees,4-. r4 g,4-. r4 | % 26
  f,4-. r4 aes,4-. r4 | % 27
  bes,4-. r4 f,4-. r4 | % 28
  ees,4-.\> r4 g,4-. r4 | % 29
  f,4-. r4 aes,4-. r4 | % 30
  d,4-.^\markup { \italic "rit." } r4 f,4-. r4 | % 31
  ees,4-.\!\mp r4 bes,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 27" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Allegretto" 4 = 96 \mark \default aes,2--\mf ees,2-- | % 1
  bes,2-- f,2-- | % 2
  ees,2-- \breathe bes,2-- | % 3
  aes,2-- ees,2-- | % 4
  f,2-- aes,2-- \breathe | % 5
  bes,2-- f,2-- | % 6
  g,2-- bes,2-- | % 7
  aes,2-- \breathe ees,2-- | % 8
  \break
  \mark \default f,4-.\mp r4 aes,4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  ees,4-. r4 bes,4-. r4 | % 11
  aes,4-. r4 ees,4-. r4 | % 12
  aes,4-.\< r4 ees,4-. r4 | % 13
  f,4-. r4 aes,4-. r4 | % 14
  bes,4-. r4 f,4-. r4 | % 15
  ees,4-.\! r4 bes,4-. r4 | % 16
  \break
  \mark \default aes,2--\mf ees,2-- | % 17
  ees,2-- bes,2-- | % 18
  aes,2-- \breathe ees,2-- | % 19
  des,2-- aes,2-- | % 20
  des,2--\< aes,2-- \breathe | % 21
  aes,2-- ees,2-- | % 22
  des,2-- f,2-- | % 23
  ees,2--\! \breathe bes,2-- | % 24
  \break
  \mark \default aes,4--\f ees,4-- ees,4-- bes,4-- | % 25
  f,4-- aes,4-- aes,4-- g,4-- \breathe | % 26
  bes,4-- des,4-- f,4-- bes,4-- | % 27
  ees,4-- bes,4-- bes,4-- f,4-- | % 28
  f,4--\> aes,4-- aes,4-- g,4-- \breathe | % 29
  bes,4-- f,4-- f,4-- bes,4-- | % 30
  g,4--^\markup { \italic "rit." } g,4-- bes,4-- aes,4-- | % 31
  aes,4--\!\mp ees,4-- ees,4-- bes,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Andante" 4 = 66 \mark \default d,1--\p | % 1
  e,1-- \breathe | % 2
  bes,1-- | % 3
  a,1-- \breathe | % 4
  f,1-- | % 5
  g,1-- \breathe | % 6
  bes,1-- | % 7
  a,1-- \breathe | % 8
  \break
  \mark \default d,4-.\mp r4 a,4-. r4 | % 9
  e,4-. r4 g,4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  cis,4-. r4 e,4-. r4 | % 12
  d,4-.\< r4 a,4-. r4 | % 13
  g,4-. r4 d,4-. r4 | % 14
  bes,4-. r4 f,4-. r4 | % 15
  cis,4-.\! r4 e,4-. r4 | % 16
  \break
  \mark \default d,4--\mf f,4-- a,4-- e,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- \breathe | % 18
  bes,4-- d,4-- f,4-- bes,4-- | % 19
  cis,4-- e,4-- e,4-- d,4-- \breathe | % 20
  d,4--\< f,4-- a,4-- e,4-- | % 21
  g,4-- d,4-- d,4-- a,4-- \breathe | % 22
  bes,4-- d,4-- f,4-- bes,4-- | % 23
  cis,4--\! e,4-- e,4-- d,4-- \breathe | % 24
  \break
  \mark \default f,2--\f a,2-- | % 25
  e,2-- g,2-- \breathe | % 26
  bes,2-- f,2-- | % 27
  a,2-- e,2-- \breathe | % 28
  d,2--\> a,2-- | % 29
  g,2-- d,2-- \breathe | % 30
  a,2--^\markup { \italic "rit." } e,2-- | % 31
  d,2--\!\mp a,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegretto" 4 = 92 \mark \default bes,1--\mp | % 1
  f,1-- | % 2
  g,1-- \breathe | % 3
  g,1-- | % 4
  bes,1-- | % 5
  f,1-- \breathe | % 6
  g,1-- | % 7
  ees,1-- | % 8
  \break
  \mark \default bes,4-. r4 f,4-. r4 | % 9
  f,4-. r4 a,4-. r4 | % 10
  g,4-. r4 d,4-. r4 | % 11
  g,4-. r4 bes,4-. r4 | % 12
  bes,4-.\< r4 f,4-. r4 | % 13
  f,4-. r4 a,4-. r4 | % 14
  g,4-. r4 d,4-. r4 | % 15
  ees,4-.\! r4 bes,4-. r4 | % 16
  \break
  \mark \default bes,4--\mf d,4-- f,4-- bes,4-- | % 17
  f,4-- a,4-- a,4-- g,4-- | % 18
  g,4-- bes,4-- d,4-- a,4-- \breathe | % 19
  g,4-- bes,4-- bes,4-- a,4-- | % 20
  bes,4--\< d,4-- f,4-- bes,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- \breathe | % 22
  g,4-- bes,4-- d,4-- a,4-- | % 23
  ees,4--\! bes,4-- bes,4-- f,4-- | % 24
  \break
  \mark \default bes,2--\f \breathe f,2-- | % 25
  f,2-- a,2-- | % 26
  g,2-- d,2-- \breathe | % 27
  g,2-- bes,2-- | % 28
  bes,2--\> f,2-- | % 29
  ees,2-- \breathe bes,2-- | % 30
  f,2--^\markup { \italic "rit." } a,2-- | % 31
  bes,2--\!\mp f,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 76 \mark \default e,1--\p | % 1
  g,1-- \breathe | % 2
  g,1-- | % 3
  g,1-- \breathe | % 4
  e,1-- | % 5
  g,1-- \breathe | % 6
  g,1-- | % 7
  e,1-- \breathe | % 8
  \break
  \mark \default g,4-.\mp r4 d,4-. r4 | % 9
  e,4-. r4 g,4-. r4 | % 10
  a,4-. r4 a,4-. r4 | % 11
  d,4-. r4 a,4-. r4 | % 12
  e,4-.\< r4 g,4-. r4 | % 13
  f,4-. r4 a,4-. r4 | % 14
  e,4-. r4 g,4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default e,4--\f e,4-- g,4-- f,4-- | % 17
  g,4-- d,4-- d,4-- a,4-- \breathe | % 18
  g,4-- d,4-- d,4-- a,4-- | % 19
  g,4-- d,4-- d,4-- a,4-- \breathe | % 20
  e,4--\< e,4-- g,4-- f,4-- | % 21
  a,4-- e,4-- e,4-- a,4-- \breathe | % 22
  f,4-- f,4-- a,4-- g,4-- | % 23
  g,4--\! d,4-- d,4-- a,4-- \breathe | % 24
  \break
  \mark \default e,1\mf | % 25
  e,2 e,2 \breathe | % 26
  f,1 | % 27
  d,2 d,2 \breathe | % 28
  f,2\> f,4 f,4 | % 29
  d,2 d,4 d,4 \breathe | % 30
  g,2.^\markup { \italic "rit." } g,4 | % 31
  e,1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 31" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Andante" 4 = 98 \mark \default a,4-.\mf r4 e,4-. r4 | % 1
  a,4-. r4 e,4-. r4 | % 2
  d,4-. r4 a,4-. r4 | % 3
  d,4-. r4 a,4-. r4 | % 4
  gis,4-. r4 gis,4-. r4 | % 5
  a,4-. r4 e,4-. r4 | % 6
  gis,4-. r4 gis,4-. r4 | % 7
  a,4-. r4 e,4-. r4 | % 8
  \break
  \mark \default e,2--\mp gis,2-- | % 9
  a,2-- e,2-- | % 10
  d,2-- \breathe a,2-- | % 11
  g,2-- d,2-- | % 12
  e,2--\< g,2-- \breathe | % 13
  d,2-- a,2-- | % 14
  a,2-- e,2-- | % 15
  e,2--\! \breathe gis,2-- | % 16
  \break
  \mark \default a,4--\mf e,4-- e,4-- a,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- \breathe | % 18
  g,4-- d,4-- d,4-- a,4-- | % 19
  e,4-- g,4-- g,4-- f,4-- | % 20
  d,4--\< f,4-- a,4-- e,4-- \breathe | % 21
  a,4-- e,4-- e,4-- a,4-- | % 22
  d,4-- f,4-- a,4-- e,4-- | % 23
  gis,4--\! gis,4-- gis,4-- a,4-- \breathe | % 24
  \break
  \mark \default a,1--\f | % 25
  a,1-- | % 26
  d,1-- \breathe | % 27
  d,1-- | % 28
  a,1--\> | % 29
  g,1-- \breathe | % 30
  gis,1--^\markup { \italic "rit." } | % 31
  a,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Moderato" 2 = 50 \mark \default ees,4\f ees,4 ees,2 | % 1
  d,2 d,2 | % 2
  aes,4 aes,4 aes,2 \breathe | % 3
  ees,2 ees,2 | % 4
  ees,2 ees,2 | % 5
  bes,2 \breathe bes,2 | % 6
  bes,4 bes,4 bes,2 | % 7
  g,1 \breathe | % 8
  \break
  \mark \default ees,2--\mp g,2-- | % 9
  aes,2-- ees,2-- | % 10
  f,2-- \breathe aes,2-- | % 11
  g,2-- d,2-- | % 12
  ees,2--\< g,2-- \breathe | % 13
  aes,2-- ees,2-- | % 14
  ees,2-- bes,2-- | % 15
  bes,2--\! \breathe f,2-- | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  bes,4-- f,4-- f,4-- bes,4-- | % 18
  ees,4-- g,4-- bes,4-- f,4-- \breathe | % 19
  bes,4-- d,4-- d,4-- bes,4-- | % 20
  aes,4--\< ees,4-- ees,4-- bes,4-- | % 21
  ees,4-- bes,4-- bes,4-- f,4-- \breathe | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  bes,4--\! f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,4-.\ff r4 bes,4-. r4 | % 25
  ees,4-. r4 g,4-. r4 | % 26
  f,4-. r4 aes,4-. r4 | % 27
  bes,4-. r4 f,4-. r4 | % 28
  ees,4-.\> r4 g,4-. r4 | % 29
  f,4-. r4 aes,4-. r4 | % 30
  d,4-.^\markup { \italic "rit." } r4 f,4-. r4 | % 31
  ees,4-.\!\mp r4 bes,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Adagio" 4 = 76 \mark \default aes,1--\p | % 1
  ees,1-- \breathe | % 2
  f,1-- | % 3
  ees,1-- \breathe | % 4
  des,1-- | % 5
  aes,1-- \breathe | % 6
  des,1-- | % 7
  ees,1-- \breathe | % 8
  \break
  \mark \default aes,4-.\mp r4 ees,4-. r4 | % 9
  ees,4-. r4 bes,4-. r4 | % 10
  aes,4-. r4 aes,4-. r4 | % 11
  ees,4-. r4 g,4-. r4 | % 12
  f,4-.\< r4 aes,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  des,4-. r4 aes,4-. r4 | % 15
  g,4-.\! r4 bes,4-. r4 | % 16
  \break
  \mark \default aes,4--\mf ees,4-- ees,4-- bes,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- \breathe | % 18
  aes,4-- aes,4-- aes,4-- bes,4-- | % 19
  ees,4-- g,4-- g,4-- f,4-- \breathe | % 20
  f,4--\< f,4-- aes,4-- g,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- \breathe | % 22
  des,4-- f,4-- aes,4-- ees,4-- | % 23
  g,4--\! bes,4-- bes,4-- aes,4-- \breathe | % 24
  \break
  \mark \default aes,2--\f ees,2-- | % 25
  g,2-- bes,2-- \breathe | % 26
  f,2-- aes,2-- | % 27
  ees,2-- g,2-- \breathe | % 28
  des,2--\> aes,2-- | % 29
  aes,2-- ees,2-- \breathe | % 30
  ees,2--^\markup { \italic "rit." } bes,2-- | % 31
  aes,2--\!\mp ees,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Moderato waltz" 4 = 132 \mark \default d,4--\mp r2 | % 1
  e,4-- r2 | % 2
  f,4-- r2 | % 3
  d,4-- r2 | % 4
  d,4-- r2 | % 5
  e,4-- r2 | % 6
  a,4-- r2 | % 7
  a,4-- r2 | % 8
  \break
  \mark \default bes,4--\mf r2 | % 9
  d,4-- r2 | % 10
  a,4-- r2 | % 11
  a,4-- r2 | % 12
  bes,4--\< r2 | % 13
  d,4-- r2 | % 14
  d,4-- r2 | % 15
  e,4--\! r2 | % 16
  \break
  \mark \default d,4--\f r2 | % 17
  e,4-- r2 | % 18
  d,4-- r2 | % 19
  g,4-- r2 | % 20
  f,4--\< r2 | % 21
  f,4-- r2 | % 22
  g,4-- r2 | % 23
  e,4--\! r2 | % 24
  \break
  \mark \default a2.\mf | % 25
  d4 d2 | % 26
  bes2. | % 27
  cis4 cis2 | % 28
  d2.\> \breathe | % 29
  g2. | % 30
  cis2^\markup { \italic "rit." } cis4 | % 31
  d2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 96 \mark \default bes,1--\mp | % 1
  f,1-- | % 2
  bes,1-- \breathe | % 3
  ees,1-- | % 4
  d,1-- | % 5
  f,1-- \breathe | % 6
  g,1-- | % 7
  ees,1-- | % 8
  \break
  \mark \default bes,4-. r4 f,4-. r4 | % 9
  f,4-. r4 a,4-. r4 | % 10
  bes,4-. r4 d,4-. r4 | % 11
  ees,4-. r4 bes,4-. r4 | % 12
  d,4-.\< r4 f,4-. r4 | % 13
  f,4-. r4 a,4-. r4 | % 14
  g,4-. r4 d,4-. r4 | % 15
  ees,4-.\! r4 bes,4-. r4 | % 16
  \break
  \mark \default bes,4--\mf d,4-- f,4-- bes,4-- | % 17
  f,4-- a,4-- a,4-- g,4-- | % 18
  bes,4-- bes,4-- d,4-- bes,4-- \breathe | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  d,4--\< d,4-- f,4-- ees,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- \breathe | % 22
  g,4-- bes,4-- d,4-- a,4-- | % 23
  ees,4--\! bes,4-- bes,4-- f,4-- | % 24
  \break
  \mark \default bes,2--\f \breathe f,2-- | % 25
  f,2-- a,2-- | % 26
  bes,2-- d,2-- \breathe | % 27
  ees,2-- bes,2-- | % 28
  bes,2--\> f,2-- | % 29
  g,2-- \breathe bes,2-- | % 30
  f,2--^\markup { \italic "rit." } a,2-- | % 31
  bes,2--\!\mp f,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Allegretto" 4 = 106 \mark \default e,2--\mf g,2-- | % 1
  f,2-- a,2-- | % 2
  d,2-- a,2-- \breathe | % 3
  g,2-- d,2-- | % 4
  e,2-- g,2-- | % 5
  d,2-- a,2-- \breathe | % 6
  g,2-- d,2-- | % 7
  e,2-- g,2-- | % 8
  \break
  \mark \default e,4-.\mp r4 g,4-. r4 | % 9
  f,4-. r4 a,4-. r4 | % 10
  a,4-. r4 a,4-. r4 | % 11
  e,4-. r4 g,4-. r4 | % 12
  e,4-.\< r4 g,4-. r4 | % 13
  f,4-. r4 a,4-. r4 | % 14
  d,4-. r4 a,4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default e,2--\mf g,2-- | % 17
  d,2-- a,2-- | % 18
  g,2-- d,2-- \breathe | % 19
  e,2-- g,2-- | % 20
  g,2--\< d,2-- | % 21
  e,2-- g,2-- \breathe | % 22
  d,2-- a,2-- | % 23
  g,2--\! d,2-- | % 24
  \break
  \mark \default d,4--\f f,4-- a,4-- e,4-- \breathe | % 25
  g,4-- d,4-- d,4-- a,4-- | % 26
  e,4-- e,4-- g,4-- f,4-- | % 27
  a,4-- e,4-- e,4-- a,4-- \breathe | % 28
  f,4--\> a,4-- a,4-- g,4-- | % 29
  d,4-- a,4-- a,4-- e,4-- | % 30
  g,4--^\markup { \italic "rit." } d,4-- d,4-- a,4-- \breathe | % 31
  e,4--\!\mp g,4-- g,4-- f,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 37" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Adagio" 4 = 50 \mark \default ees,1--\pp | % 1
  aes,1-- \breathe | % 2
  d,1-- | % 3
  g,1-- \breathe | % 4
  ees,1-- | % 5
  aes,1-- \breathe | % 6
  g,1-- | % 7
  ees,1-- \breathe | % 8
  \break
  \mark \default ees,1--\p | % 9
  ees,1-- \breathe | % 10
  f,1-- | % 11
  f,1-- \breathe | % 12
  ees,1--\< | % 13
  f,1-- \breathe | % 14
  f,1-- | % 15
  g,1--\! \breathe | % 16
  \break
  \mark \default ees,4-.\mp r4 g,4-. r4 | % 17
  aes,4-. r4 ees,4-. r4 | % 18
  g,4-. r4 d,4-. r4 | % 19
  ees,4-. r4 g,4-. r4 | % 20
  aes,4-.\< r4 ees,4-. r4 | % 21
  f,4-. r4 aes,4-. r4 | % 22
  f,4-. r4 aes,4-. r4 | % 23
  g,4-.\! r4 d,4-. r4 | % 24
  \break
  \mark \default ees,1--\p | % 25
  aes,1-- \breathe | % 26
  f,1-- | % 27
  g,1-- \breathe | % 28
  aes,1--\> | % 29
  bes,1-- \breathe | % 30
  g,1--^\markup { \italic "rit." } | % 31
  ees,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \minor \tempo "Moderato" 4 = 58 \mark \default f,2.--\p | % 1
  bes,2.-- \breathe | % 2
  ees,2.-- | % 3
  aes,2.-- \breathe | % 4
  des,2.-- | % 5
  bes,2.-- \breathe | % 6
  e,2.-- | % 7
  e,2.-- \breathe | % 8
  \break
  \mark \default f,4--\mp aes,4-- aes,4-- | % 9
  bes,4-- f,4-- f,4-- \breathe | % 10
  ees,4-- g,4-- bes,4-- | % 11
  aes,4-- ees,4-- ees,4-- \breathe | % 12
  des,4--\< f,4-- aes,4-- | % 13
  bes,4-- f,4-- f,4-- \breathe | % 14
  e,4-- e,4-- g,4-- | % 15
  e,4--\! g,4-- g,4-- \breathe | % 16
  \break
  \mark \default f,4--\mf aes,4-- aes,4-- | % 17
  bes,4-- f,4-- f,4-- \breathe | % 18
  ees,4-- g,4-- bes,4-- | % 19
  aes,4-- ees,4-- ees,4-- \breathe | % 20
  des,4--\< f,4-- aes,4-- | % 21
  bes,4-- f,4-- f,4-- \breathe | % 22
  e,4-- e,4-- g,4-- | % 23
  e,4--\! g,4-- g,4-- \breathe | % 24
  \break
  \mark \default f,4--\f aes,4-- aes,4-- | % 25
  bes,4-- f,4-- f,4-- \breathe | % 26
  ees,4-- g,4-- bes,4-- | % 27
  aes,4-- ees,4-- ees,4-- \breathe | % 28
  des,4--\> f,4-- aes,4-- | % 29
  bes,4-- f,4-- f,4-- \breathe | % 30
  e,4--^\markup { \italic "rit." } e,4-- g,4-- | % 31
  aes,4--\!\mp aes,4-- aes,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 94 \mark \default f,1--\mp | % 1
  e,1-- | % 2
  bes,1-- \breathe | % 3
  e,1-- | % 4
  f,1-- | % 5
  e,1-- \breathe | % 6
  bes,1-- | % 7
  e,1-- | % 8
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 9
  e,4-. r4 g,4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  e,4-. r4 g,4-. r4 | % 12
  f,4-.\< r4 a,4-. r4 | % 13
  e,4-. r4 g,4-. r4 | % 14
  bes,4-. r4 f,4-. r4 | % 15
  e,4-.\! r4 g,4-. r4 | % 16
  \break
  \mark \default f,4--\mf a,4-- a,4-- g,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- | % 18
  bes,4-- d,4-- f,4-- bes,4-- \breathe | % 19
  e,4-- g,4-- g,4-- f,4-- | % 20
  f,4--\< a,4-- a,4-- g,4-- | % 21
  e,4-- g,4-- g,4-- f,4-- \breathe | % 22
  bes,4-- d,4-- f,4-- bes,4-- | % 23
  e,4--\! g,4-- g,4-- f,4-- | % 24
  \break
  \mark \default f,2--\f \breathe a,2-- | % 25
  e,2-- g,2-- | % 26
  bes,2-- f,2-- \breathe | % 27
  e,2-- g,2-- | % 28
  f,2--\> a,2-- | % 29
  bes,2-- \breathe f,2-- | % 30
  e,2--^\markup { \italic "rit." } g,2-- | % 31
  a,2--\!\mp a,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \minor \tempo "Adagio" 4 = 64 \mark \default g,1--\p | % 1
  fis,1-- \breathe | % 2
  g,1-- | % 3
  ees,1-- \breathe | % 4
  g,1-- | % 5
  d,1-- \breathe | % 6
  d,1-- | % 7
  g,1-- \breathe | % 8
  \break
  \mark \default ees,4-.\mp r4 bes,4-. r4 | % 9
  ees,4-. r4 g,4-. r4 | % 10
  d,4-. r4 a,4-. r4 | % 11
  g,4-. r4 d,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  ees,4-. r4 g,4-. r4 | % 14
  g,4-. r4 d,4-. r4 | % 15
  d,4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default g,4--\f bes,4-- d,4-- a,4-- | % 17
  d,4-- a,4-- a,4-- ees,4-- \breathe | % 18
  bes,4-- bes,4-- d,4-- bes,4-- | % 19
  f,4-- a,4-- a,4-- g,4-- \breathe | % 20
  d,4--\< d,4-- f,4-- ees,4-- | % 21
  ees,4-- bes,4-- bes,4-- f,4-- \breathe | % 22
  ees,4-- ees,4-- g,4-- f,4-- | % 23
  d,4--\! a,4-- a,4-- ees,4-- \breathe | % 24
  \break
  \mark \default g2\mf g2 | % 25
  g2 g2 \breathe | % 26
  d2 d2 | % 27
  d2 d2 \breathe | % 28
  ees4\> ees4 ees4 ees4 | % 29
  ees4 ees4 ees4 ees4 \breathe | % 30
  d2.^\markup { \italic "rit." } d4 | % 31
  g1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 41" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Moderato" 2 = 50 \mark \default bes,2\f bes,4 bes,4 | % 1
  bes,2 bes,2 | % 2
  f,2 \breathe f,4 f,4 | % 3
  f,2 f,2 | % 4
  bes,4 bes,4 bes,4 bes,4 | % 5
  bes,2 \breathe bes,2 | % 6
  a,2 a,4 a,4 | % 7
  bes,1 \breathe | % 8
  \break
  \key f \major \mark \default e,2--\mp g,2-- | % 9
  f,2-- a,2-- | % 10
  bes,2-- \breathe f,2-- | % 11
  bes,2-- f,2-- | % 12
  f,2--\< a,2-- \breathe | % 13
  bes,2-- f,2-- | % 14
  bes,2-- f,2-- | % 15
  f,2--\! \breathe a,2-- | % 16
  \break
  \key bes \major \mark \default bes,4--\f d,4-- f,4-- bes,4-- | % 17
  bes,4-- f,4-- f,4-- bes,4-- | % 18
  f,4-- a,4-- a,4-- g,4-- \breathe | % 19
  f,4-- a,4-- a,4-- g,4-- | % 20
  f,4--\< a,4-- a,4-- g,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- \breathe | % 22
  bes,4-- bes,4-- d,4-- bes,4-- | % 23
  f,4--\! a,4-- a,4-- g,4-- | % 24
  \break
  \mark \default bes,4-.\ff r4 f,4-. r4 | % 25
  bes,4-. r4 d,4-. r4 | % 26
  ees,4-. r4 g,4-. r4 | % 27
  f,4-. r4 a,4-. r4 | % 28
  bes,4-.\> r4 d,4-. r4 | % 29
  ees,4-. r4 g,4-. r4 | % 30
  a,4-.^\markup { \italic "rit." } r4 a,4-. r4 | % 31
  bes,4-.\!\mp r4 f,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 62 \mark \default e,1--\p | % 1
  d,1-- \breathe | % 2
  g,1-- | % 3
  e,1-- \breathe | % 4
  a,1-- | % 5
  d,1-- \breathe | % 6
  g,1-- | % 7
  e,1-- \breathe | % 8
  \break
  \mark \default a,4-.\mp r4 e,4-. r4 | % 9
  e,4-. r4 g,4-. r4 | % 10
  e,4-. r4 g,4-. r4 | % 11
  f,4-. r4 a,4-. r4 | % 12
  e,4-.\< r4 g,4-. r4 | % 13
  d,4-. r4 a,4-. r4 | % 14
  a,4-. r4 e,4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default e,4--\f e,4-- g,4-- f,4-- | % 17
  d,4-- a,4-- a,4-- e,4-- \breathe | % 18
  e,4-- g,4-- g,4-- f,4-- | % 19
  f,4-- a,4-- a,4-- g,4-- \breathe | % 20
  e,4--\< g,4-- g,4-- f,4-- | % 21
  a,4-- a,4-- a,4-- a,4-- \breathe | % 22
  d,4-- f,4-- a,4-- e,4-- | % 23
  g,4--\! d,4-- d,4-- a,4-- \breathe | % 24
  \break
  \mark \default e,1\mf | % 25
  a,2 a,2 \breathe | % 26
  g,1 | % 27
  d,2 d,2 \breathe | % 28
  f,2\> f,4 f,4 | % 29
  d,2 d,4 d,4 \breathe | % 30
  g,2.^\markup { \italic "rit." } g,4 | % 31
  e,1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \minor \tempo "Andante" 4 = 76 \mark \default ees,2.--\p | % 1
  bes,2.-- | % 2
  aes,2.-- \breathe | % 3
  g,2.-- | % 4
  ees,2.-- | % 5
  f,2.-- \breathe | % 6
  aes,2.-- | % 7
  g,2.-- | % 8
  \break
  \mark \default ees,4--\mp ees,4-- g,4-- \breathe | % 9
  bes,4-- f,4-- f,4-- | % 10
  aes,4-- ees,4-- ees,4-- | % 11
  g,4-- d,4-- d,4-- \breathe | % 12
  ees,4--\< ees,4-- g,4-- | % 13
  aes,4-- aes,4-- aes,4-- | % 14
  aes,4-- ees,4-- ees,4-- \breathe | % 15
  g,4--\! d,4-- d,4-- | % 16
  \break
  \mark \default ees,4--\mf ees,4-- g,4-- | % 17
  bes,4-- f,4-- f,4-- \breathe | % 18
  aes,4-- ees,4-- ees,4-- | % 19
  g,4-- d,4-- d,4-- | % 20
  ees,4--\< ees,4-- g,4-- \breathe | % 21
  aes,4-- aes,4-- aes,4-- | % 22
  aes,4-- ees,4-- ees,4-- | % 23
  g,4--\! d,4-- d,4-- \breathe | % 24
  \break
  \mark \default ees,4--\f ees,4-- g,4-- | % 25
  d,4-- f,4-- f,4-- | % 26
  aes,4-- ees,4-- ees,4-- \breathe | % 27
  g,4-- d,4-- d,4-- | % 28
  ees,4--\> ees,4-- g,4-- | % 29
  f,4-- aes,4-- aes,4-- \breathe | % 30
  g,4--^\markup { \italic "rit." } d,4-- d,4-- | % 31
  ees,4--\!\mp g,4-- g,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Tempo di marcia" 4 = 112 \mark \default f,4-.\mf r4 aes,4-. r4 | % 1
  ees,4-. r4 bes,4-. r4 | % 2
  e,4-. r4 g,4-. r4 | % 3
  f,4-. r4 aes,4-. r4 | % 4
  f,4-. r4 aes,4-. r4 | % 5
  ees,4-. r4 bes,4-. r4 | % 6
  e,4-. r4 g,4-. r4 | % 7
  f,4-. r4 aes,4-. r4 | % 8
  \break
  \key aes \major \mark \default aes,4-.\f r4 ees,4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  ees,4-. r4 bes,4-. r4 | % 11
  aes,4-. r4 ees,4-. r4 | % 12
  f,4-.\< r4 aes,4-. r4 | % 13
  des,4-. r4 aes,4-. r4 | % 14
  aes,4-. r4 ees,4-. r4 | % 15
  aes,4-.\! r4 ees,4-. r4 | % 16
  \break
  \key f \minor \mark \default f,4-. r4 aes,4-. r4 | % 17
  ees,4-. r4 bes,4-. r4 | % 18
  aes,4-. r4 ees,4-. r4 | % 19
  bes,4-. r4 f,4-. r4 | % 20
  des,4-.\< r4 aes,4-. r4 | % 21
  aes,4-. r4 ees,4-. r4 | % 22
  bes,4-. r4 f,4-. r4 | % 23
  e,4-.\! r4 g,4-. r4 | % 24
  \break
  \mark \default e,4-.\ff r4 g,4-. r4 | % 25
  f,4-. r4 aes,4-. r4 | % 26
  des,4-. r4 aes,4-. r4 | % 27
  g,4-. r4 bes,4-. r4 | % 28
  des,4-.\> r4 aes,4-. r4 | % 29
  bes,4-. r4 f,4-. r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  f,4-.\!\mp r4 aes,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \major \tempo "Moderato" 4 = 98 \mark \default f,1--\mp | % 1
  e,1-- | % 2
  d,1-- \breathe | % 3
  bes,1-- | % 4
  f,1-- | % 5
  e,1-- \breathe | % 6
  d,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 9
  e,4-. r4 g,4-. r4 | % 10
  d,4-. r4 a,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  f,4-.\< r4 a,4-. r4 | % 13
  e,4-. r4 g,4-. r4 | % 14
  d,4-. r4 a,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default f,4--\mf a,4-- a,4-- g,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- | % 18
  d,4-- f,4-- a,4-- e,4-- \breathe | % 19
  bes,4-- f,4-- f,4-- bes,4-- | % 20
  f,4--\< a,4-- a,4-- g,4-- | % 21
  e,4-- g,4-- g,4-- f,4-- \breathe | % 22
  d,4-- f,4-- a,4-- e,4-- | % 23
  bes,4--\! f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default f,2--\f \breathe a,2-- | % 25
  e,2-- g,2-- | % 26
  d,2-- a,2-- \breathe | % 27
  bes,2-- f,2-- | % 28
  f,2--\> a,2-- | % 29
  bes,2-- \breathe f,2-- | % 30
  e,2--^\markup { \italic "rit." } g,2-- | % 31
  a,2--\!\mp a,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key g \minor \tempo "Allegro" 4. = 68 \mark \default g,4.--\mf d,4.-- | % 1
  f,4.-- a,4.-- | % 2
  bes,4.-- f,4.-- | % 3
  ees,4.-- g,4.-- \breathe | % 4
  g,4.-- d,4.-- | % 5
  f,4.-- a,4.-- | % 6
  d,4.-- a,4.-- | % 7
  g,4.-- d,4.-- \breathe | % 8
  \break
  \mark \default ees,4.\mp ees,4. | % 9
  f,4. f,4. | % 10
  d,4. d,4. | % 11
  g,4. g,4. \breathe | % 12
  ees,4.\< ees,4. | % 13
  ees,4. ees,4. | % 14
  g,4. g,4. | % 15
  d,2.\! \breathe | % 16
  \break
  \mark \default g,4.--\f d,4.-- | % 17
  f,4.-- a,4.-- | % 18
  bes,4.-- f,4.-- | % 19
  ees,4.-- g,4.-- \breathe | % 20
  d,4.--\< a,4.-- | % 21
  ees,4.-- bes,4.-- | % 22
  ees,4.-- g,4.-- | % 23
  d,4.--\! a,4.-- \breathe | % 24
  \break
  \mark \default d,4.--\mf a,4.-- | % 25
  g,4.-- d,4.-- | % 26
  ees,4.-- bes,4.-- | % 27
  a,4.-- a,4.-- \breathe | % 28
  ees,4.--\> bes,4.-- | % 29
  f,4.-- a,4.-- | % 30
  d,4.--^\markup { \italic "rit." } a,4.-- | % 31
  g,4.--\!\mp d,4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 47" opus = "Play the off-beats lightly so the groove bounces.  This piece uses syncopation: count them carefully before you play. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 102 \mark \default a,4--\mf e,4-- e,4-- a,4-- | % 1
  g,4-- d,4-- g,4-- a,4-- | % 2
  e,4-- e,4-- g,4-- f,4-- \breathe | % 3
  g,4-- d,4-- g,4-- a,4-- | % 4
  a,4-- e,4-- e,4-- a,4-- | % 5
  e,4-- gis,4-- e,4-- f,4-- \breathe | % 6
  gis,4-- gis,4-- gis,4-- a,4-- | % 7
  a,4-- e,4-- a,4-- e,4-- | % 8
  \break
  \key c \major \mark \default g,4--\mp d,4-- d,4-- a,4-- \breathe | % 9
  e,4-- g,4-- e,4-- f,4-- | % 10
  d,4-- f,4-- a,4-- e,4-- | % 11
  g,4-- d,4-- g,4-- a,4-- \breathe | % 12
  e,4--\< e,4-- g,4-- f,4-- | % 13
  f,4-- a,4-- f,4-- g,4-- | % 14
  e,4-- e,4-- g,4-- f,4-- \breathe | % 15
  e,4--\! g,4-- e,4-- g,4-- | % 16
  \break
  \key a \minor \mark \default a,4--\f e,4-- e,4-- a,4-- | % 17
  g,4-- d,4-- g,4-- a,4-- \breathe | % 18
  e,4-- e,4-- g,4-- f,4-- | % 19
  g,4-- d,4-- g,4-- a,4-- | % 20
  g,4--\< d,4-- d,4-- a,4-- \breathe | % 21
  d,4-- a,4-- d,4-- e,4-- | % 22
  d,4-- f,4-- a,4-- e,4-- | % 23
  gis,4--\! gis,4-- gis,4-- gis,4-- \breathe | % 24
  \break
  \mark \default d,4--\mf f,4-- a,4-- e,4-- | % 25
  d,4-- a,4-- d,4-- e,4-- | % 26
  a,4-- e,4-- e,4-- a,4-- \breathe | % 27
  e,4-- gis,4-- e,4-- f,4-- | % 28
  f,4--\> a,4-- a,4-- g,4-- | % 29
  d,4-- a,4-- d,4-- e,4-- \breathe | % 30
  gis,4--^\markup { \italic "rit." } gis,4-- gis,4-- a,4-- | % 31
  a,4--\!\mp e,4-- a,4-- e,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 62 \mark \default ees,1--\p | % 1
  ees,1-- \breathe | % 2
  aes,1-- | % 3
  bes,1-- \breathe | % 4
  ees,1-- | % 5
  ees,1-- \breathe | % 6
  aes,1-- | % 7
  bes,1-- \breathe | % 8
  \break
  \mark \default ees,4-.\mp r4 bes,4-. r4 | % 9
  ees,4-. r4 g,4-. r4 | % 10
  aes,4-. r4 ees,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  ees,4-. r4 g,4-. r4 | % 14
  aes,4-. r4 ees,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees,4--\mf g,4-- bes,4-- f,4-- | % 17
  ees,4-- g,4-- g,4-- f,4-- \breathe | % 18
  aes,4-- ees,4-- ees,4-- bes,4-- | % 19
  bes,4-- f,4-- f,4-- bes,4-- \breathe | % 20
  ees,4--\< g,4-- bes,4-- f,4-- | % 21
  ees,4-- g,4-- g,4-- f,4-- \breathe | % 22
  aes,4-- ees,4-- ees,4-- bes,4-- | % 23
  bes,4--\! f,4-- f,4-- bes,4-- \breathe | % 24
  \break
  \mark \default ees,2--\f bes,2-- | % 25
  ees,2-- g,2-- \breathe | % 26
  aes,2-- ees,2-- | % 27
  bes,2-- f,2-- \breathe | % 28
  ees,2--\> bes,2-- | % 29
  ees,2-- g,2-- \breathe | % 30
  bes,2--^\markup { \italic "rit." } f,2-- | % 31
  ees,2--\!\mp bes,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key aes \major \tempo "Allegro" 4 = 100 \mark \default aes1--\mp | % 1
  ees1-- | % 2
  des1-- \breathe | % 3
  ees1-- | % 4
  aes1-- | % 5
  ees1-- \breathe | % 6
  des1-- | % 7
  ees1-- | % 8
  \break
  \mark \default aes,4-. r4 ees,4-. r4 | % 9
  ees,4-. r4 bes,4-. r4 | % 10
  des,4-. r4 aes,4-. r4 | % 11
  ees,4-. r4 bes,4-. r4 | % 12
  aes,4-.\< r4 ees,4-. r4 | % 13
  ees,4-. r4 bes,4-. r4 | % 14
  des,4-. r4 aes,4-. r4 | % 15
  ees,4-.\! r4 bes,4-. r4 | % 16
  \break
  \mark \default aes,4--\mf ees,4-- ees,4-- bes,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  des,4-- f,4-- aes,4-- ees,4-- \breathe | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  aes,4--\< ees,4-- ees,4-- bes,4-- | % 21
  ees,4-- bes,4-- bes,4-- f,4-- \breathe | % 22
  des,4-- f,4-- aes,4-- ees,4-- | % 23
  ees,4--\! bes,4-- bes,4-- f,4-- | % 24
  \break
  \mark \default aes,2--\f \breathe ees,2-- | % 25
  ees,2-- bes,2-- | % 26
  des,2-- aes,2-- \breathe | % 27
  ees,2-- bes,2-- | % 28
  aes,2--\> ees,2-- | % 29
  f,2-- \breathe aes,2-- | % 30
  ees,2--^\markup { \italic "rit." } bes,2-- | % 31
  aes,2--\!\mp ees,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Moderato" 4 = 64 \mark \default d,1--\p | % 1
  e,1-- \breathe | % 2
  a,1-- | % 3
  d,1-- \breathe | % 4
  bes,1-- | % 5
  e,1-- \breathe | % 6
  cis,1-- | % 7
  d,1-- \breathe | % 8
  \break
  \key f \major \mark \default f,4-.\mp r4 a,4-. r4 | % 9
  g,4-. r4 d,4-. r4 | % 10
  e,4-. r4 g,4-. r4 | % 11
  f,4-. r4 a,4-. r4 | % 12
  d,4-.\< r4 a,4-. r4 | % 13
  bes,4-. r4 f,4-. r4 | % 14
  bes,4-. r4 f,4-. r4 | % 15
  f,4-.\! r4 a,4-. r4 | % 16
  \break
  \key d \minor \mark \default d,4--\f f,4-- a,4-- e,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- \breathe | % 18
  a,4-- a,4-- a,4-- bes,4-- | % 19
  g,4-- d,4-- d,4-- a,4-- \breathe | % 20
  a,4--\< cis,4-- e,4-- bes,4-- | % 21
  bes,4-- f,4-- f,4-- bes,4-- \breathe | % 22
  g,4-- bes,4-- d,4-- a,4-- | % 23
  cis,4--\! e,4-- e,4-- d,4-- \breathe | % 24
  \break
  \mark \default a,2.\mf a,4 | % 25
  d,8 d,4. d,2 \breathe | % 26
  bes,2. bes,4 | % 27
  e,8 e,4. e,2 \breathe | % 28
  d,2.\> d,4 | % 29
  g,2. \breathe g,4 | % 30
  cis,2.^\markup { \italic "rit." } cis,4 | % 31
  d,1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 51" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  This piece uses sixteenth notes: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key f \major \tempo "Jig tempo" 4. = 60 \mark \default f,4.--\mf c4.-- | % 1
  f,4.-- c4.-- | % 2
  bes,4.-- f,4.-- | % 3
  g,4.-- d,4.-- \breathe | % 4
  e,4.-- g,4.-- | % 5
  f,4.-- c4.-- | % 6
  e,4.-- g,4.-- | % 7
  f,4.-- c4.-- \breathe | % 8
  \break
  \key c \major \mark \default c4.\mp c4. | % 9
  c2. | % 10
  d,4. d,4. | % 11
  d,2. \breathe | % 12
  b,4.\< b,4. | % 13
  a,4. a,4. | % 14
  f,4. f,4. | % 15
  c2.\! \breathe | % 16
  \break
  \key f \major \mark \default c4.--\f g,4.-- | % 17
  f,4.-- c4.-- | % 18
  c4.-- g,4.-- | % 19
  a,4.-- e,4.-- \breathe | % 20
  g,4.--\< d,4.-- | % 21
  g,4.-- d,4.-- | % 22
  g,4.-- d,4.-- | % 23
  c4.--\! g,4.-- \breathe | % 24
  \break
  \mark \default bes,4.--\mf f,4.-- | % 25
  g,4.-- d,4.-- | % 26
  c4.-- g,4.-- | % 27
  f,4.-- c4.-- \breathe | % 28
  bes,4.--\> f,4.-- | % 29
  g,4.-- d,4.-- | % 30
  e,4.--^\markup { \italic "rit." } g,4.-- | % 31
  f,4.--\!\mp c4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Easy swing" 4 = 124 \mark \default g,4--\mf bes,4-- d,4-- a,4-- | % 1
  bes,4-- f,4-- bes,4-- c4-- | % 2
  f,4-- a,4-- c4-- g,4-- | % 3
  c4-- g,4-- c4-- c4-- \breathe | % 4
  g,4-- bes,4-- d,4-- a,4-- | % 5
  d,4-- a,4-- d,4-- ees,4-- | % 6
  d,4-- fis,4-- a,4-- ees,4-- | % 7
  g,4-- d,4-- g,4-- d,4-- \breathe | % 8
  \break
  \mark \default ees,4--\mp g,4-- bes,4-- f,4-- | % 9
  c4-- g,4-- c4-- c4-- | % 10
  f,4-- a,4-- c4-- g,4-- | % 11
  bes,4-- f,4-- bes,4-- c4-- \breathe | % 12
  ees,4--\< g,4-- bes,4-- f,4-- | % 13
  c4-- g,4-- c4-- c4-- | % 14
  c4-- ees,4-- g,4-- c4-- | % 15
  d,4--\! a,4-- d,4-- a,4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default g,4--\f bes,4-- d,4-- a,4-- | % 17
  d,4-- a,4-- d,4-- ees,4-- | % 18
  g,4-- bes,4-- d,4-- a,4-- | % 19
  f,4-- c4-- f,4-- g,4-- | % 20
  bes,4--\< d,4-- f,4-- c4-- \breathe | % 21
  f,4-- c4-- f,4-- g,4-- | % 22
  c4-- ees,4-- g,4-- c4-- | % 23
  d,4--\! a,4-- d,4-- a,4-- | % 24
  \break
  \mark \default g,4--\mf bes,4-- d,4-- a,4-- | % 25
  g,4-- bes,4-- g,4-- a,4-- \breathe | % 26
  d,4-- fis,4-- a,4-- ees,4-- | % 27
  d,4-- a,4-- d,4-- ees,4-- | % 28
  ees,4--\> g,4-- bes,4-- f,4-- | % 29
  f,4-- c4-- f,4-- g,4-- | % 30
  d,4--^\markup { \italic "rit." } fis,4-- a,4-- ees,4-- \breathe | % 31
  g,4--\!\mp d,4-- g,4-- d,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Moderato" 4 = 72 \mark \default a,1--\p | % 1
  d,1-- | % 2
  g,1-- \breathe | % 3
  c1-- | % 4
  f,1-- | % 5
  d,1-- \breathe | % 6
  e,1-- | % 7
  e,1-- | % 8
  \break
  \mark \default a,4-.\mp r4 e,4-. r4 | % 9
  d,4-. r4 a,4-. r4 | % 10
  g,4-. r4 d,4-. r4 | % 11
  c4-. r4 g,4-. r4 | % 12
  f,4-.\< r4 c4-. r4 | % 13
  d,4-. r4 a,4-. r4 | % 14
  gis,4-. r4 b,4-. r4 | % 15
  e,4-.\! r4 b,4-. r4 | % 16
  \break
  \mark \default a,4--\mf c4-- e,4-- b,4-- | % 17
  d,4-- a,4-- a,4-- e,4-- | % 18
  g,4-- b,4-- d,4-- a,4-- \breathe | % 19
  c4-- g,4-- g,4-- c4-- | % 20
  f,4--\< a,4-- c4-- g,4-- | % 21
  d,4-- a,4-- a,4-- e,4-- \breathe | % 22
  gis,4-- gis,4-- b,4-- a,4-- | % 23
  e,4--\! b,4-- b,4-- f,4-- | % 24
  \break
  \mark \default a,2--\f \breathe e,2-- | % 25
  d,2-- a,2-- | % 26
  g,2-- d,2-- \breathe | % 27
  c2-- g,2-- | % 28
  f,2--\> c2-- | % 29
  f,2-- \breathe a,2-- | % 30
  e,2--^\markup { \italic "rit." } b,2-- | % 31
  a,2--\!\mp e,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key ees \major \tempo "Allegretto" 4 = 86 \mark \default ees,4-.\mf r4 | % 1
  c4-. r4 | % 2
  aes,4-. r4 | % 3
  f,4-. r4 | % 4
  bes,4-. r4 | % 5
  ees,4-. r4 | % 6
  d,4-. r4 | % 7
  ees,4-. r4 | % 8
  \break
  \key bes \major \mark \default bes,2--\mp | % 9
  d,2-- | % 10
  ees,2-- | % 11
  ees,2-- | % 12
  bes,2--\< | % 13
  g,2-- \breathe | % 14
  ees,2-- | % 15
  bes,2--\! | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 92 \mark \default ees,4--\mf g,4-- | % 17
  ees,4-- bes,4-- | % 18
  bes,4-- d,4-- | % 19
  ees,4-- bes,4-- \breathe | % 20
  c4--\< ees,4-- | % 21
  aes,4-- ees,4-- | % 22
  f,4-- aes,4-- | % 23
  bes,4--\! f,4-- | % 24
  \break
  \mark \default aes,2--\f | % 25
  aes,2-- \breathe | % 26
  bes,2-- | % 27
  ees,2-- | % 28
  aes,2--\> | % 29
  f,2-- | % 30
  bes,2--^\markup { \italic "rit." } | % 31
  ees,2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Allegro" 4 = 82 \mark \default aes,1--\mp | % 1
  f,1-- | % 2
  ees,1-- \breathe | % 3
  des1-- | % 4
  c1-- | % 5
  des1-- \breathe | % 6
  ees,1-- | % 7
  des1-- | % 8
  \break
  \mark \default aes,4-. r4 ees,4-. r4 | % 9
  f,4-. r4 aes,4-. r4 | % 10
  ees,4-. r4 bes,4-. r4 | % 11
  des4-. r4 aes,4-. r4 | % 12
  c4-.\< r4 ees,4-. r4 | % 13
  des4-. r4 aes,4-. r4 | % 14
  ees,4-. r4 bes,4-. r4 | % 15
  des4-.\! r4 aes,4-. r4 | % 16
  \break
  \mark \default aes,4--\mf c4-- ees,4-- bes,4-- | % 17
  f,4-- aes,4-- aes,4-- g,4-- | % 18
  ees,4-- g,4-- bes,4-- f,4-- \breathe | % 19
  des4-- aes,4-- aes,4-- des4-- | % 20
  c4--\< c4-- ees,4-- des4-- | % 21
  des4-- aes,4-- aes,4-- des4-- \breathe | % 22
  ees,4-- g,4-- bes,4-- f,4-- | % 23
  des4--\! aes,4-- aes,4-- des4-- | % 24
  \break
  \mark \default aes,2--\f ees,2-- \breathe | % 25
  f,2-- aes,2-- | % 26
  ees,2-- bes,2-- | % 27
  des2-- aes,2-- \breathe | % 28
  aes,2--\> ees,2-- | % 29
  des2-- aes,2-- | % 30
  ees,2--^\markup { \italic "rit." } bes,2-- \breathe | % 31
  aes,2--\!\mp ees,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \minor \tempo "Moderato" 4 = 60 \mark \default d,1--\p | % 1
  g,1-- \breathe | % 2
  g,1-- | % 3
  d,1-- \breathe | % 4
  d,1-- | % 5
  bes,1-- \breathe | % 6
  a,1-- | % 7
  d,1-- \breathe | % 8
  \break
  \mark \default d,4-.\mp r4 a,4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  bes,4-. r4 d,4-. r4 | % 11
  a,4-. r4 e,4-. r4 | % 12
  d,4-.\< r4 a,4-. r4 | % 13
  bes,4-. r4 f,4-. r4 | % 14
  g,4-. r4 d,4-. r4 | % 15
  a,4-.\! r4 e,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default d,4--\f f,4-- a,4-- e,4-- | % 17
  c4-- g,4-- g,4-- c4-- \breathe | % 18
  f,4-- a,4-- c4-- g,4-- | % 19
  g,4-- d,4-- d,4-- a,4-- \breathe | % 20
  d,4--\< f,4-- a,4-- e,4-- | % 21
  f,4-- c4-- c4-- g,4-- \breathe | % 22
  g,4-- bes,4-- d,4-- a,4-- | % 23
  a,4--\! e,4-- e,4-- bes,4-- \breathe | % 24
  \break
  \mark \default c4\mf c2. | % 25
  d,2 d,4 d,4 \breathe | % 26
  f,4 f,2. | % 27
  c2 c4 c4 \breathe | % 28
  bes,4\> bes,2. | % 29
  bes,4 bes,2. \breathe | % 30
  a,2.^\markup { \italic "rit." } a,4 | % 31
  d,1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 57" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "March" 4 = 114 \mark \default bes,4-.\mf r4 f,4-. r4 | % 1
  f,4-. r4 c4-. r4 | % 2
  f,4-. r4 c4-. r4 | % 3
  ees,4-. r4 bes,4-. r4 | % 4
  bes,4-. r4 f,4-. r4 | % 5
  f,4-. r4 c4-. r4 | % 6
  f,4-. r4 c4-. r4 | % 7
  d,4-. r4 f,4-. r4 | % 8
  \break
  \key f \major \mark \default f,4-.\f r4 c4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  g,4-. r4 d,4-. r4 | % 11
  a,4-. r4 e,4-. r4 | % 12
  d,4-.\< r4 a,4-. r4 | % 13
  bes,4-. r4 f,4-. r4 | % 14
  bes,4-. r4 f,4-. r4 | % 15
  f,4-.\! r4 c4-. r4 | % 16
  \break
  \key bes \major \mark \default bes,4-. r4 f,4-. r4 | % 17
  f,4-. r4 c4-. r4 | % 18
  bes,4-. r4 f,4-. r4 | % 19
  d,4-. r4 a,4-. r4 | % 20
  ees,4-.\< r4 bes,4-. r4 | % 21
  bes,4-. r4 f,4-. r4 | % 22
  c4-. r4 g,4-. r4 | % 23
  f,4-.\! r4 c4-. r4 | % 24
  \break
  \mark \default f,4-.\ff r4 c4-. r4 | % 25
  ees,4-. r4 bes,4-. r4 | % 26
  bes,4-. r4 f,4-. r4 | % 27
  f,4-. r4 c4-. r4 | % 28
  g,4-.\> r4 d,4-. r4 | % 29
  c4-. r4 g,4-. r4 | % 30
  a,4-.^\markup { \italic "rit." } r4 c4-. r4 | % 31
  bes,4-.\!\mp r4 f,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \major \tempo "Andante" 4 = 62 \mark \default c2.--\p | % 1
  g,2.-- | % 2
  a,2.-- \breathe | % 3
  e,2.-- | % 4
  f,2.-- | % 5
  c2.-- \breathe | % 6
  f,2.-- | % 7
  g,2.-- | % 8
  \break
  \mark \default c4--\mp e,4-- g,4-- \breathe | % 9
  g,4-- d,4-- d,4-- | % 10
  a,4-- c4-- e,4-- | % 11
  e,4-- b,4-- b,4-- \breathe | % 12
  a,4--\< a,4-- c4-- | % 13
  c4-- g,4-- g,4-- | % 14
  f,4-- a,4-- c4-- \breathe | % 15
  g,4--\! d,4-- d,4-- | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default c4--\mf e,4-- g,4-- | % 17
  g,4-- d,4-- d,4-- \breathe | % 18
  a,4-- c4-- e,4-- | % 19
  e,4-- b,4-- b,4-- | % 20
  a,4--\< a,4-- c4-- \breathe | % 21
  c4-- g,4-- g,4-- | % 22
  f,4-- a,4-- c4-- | % 23
  g,4--\! d,4-- d,4-- \breathe | % 24
  \break
  \mark \default c4--\f e,4-- g,4-- | % 25
  g,4-- d,4-- d,4-- | % 26
  a,4-- c4-- e,4-- \breathe | % 27
  e,4-- b,4-- b,4-- | % 28
  a,4--\> a,4-- c4-- | % 29
  c4-- g,4-- g,4-- \breathe | % 30
  g,4--^\markup { \italic "rit." } b,4-- d,4-- | % 31
  c4--\!\mp g,4-- g,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 80 \mark \default c1--\mp | % 1
  f,1-- | % 2
  bes,1-- \breathe | % 3
  g,1-- | % 4
  c1-- | % 5
  f,1-- \breathe | % 6
  bes,1-- | % 7
  g,1-- | % 8
  \break
  \mark \default c4-. r4 g,4-. r4 | % 9
  f,4-. r4 c4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  g,4-. r4 d,4-. r4 | % 12
  c4-.\< r4 g,4-. r4 | % 13
  f,4-. r4 c4-. r4 | % 14
  bes,4-. r4 f,4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default c4--\mf ees,4-- g,4-- c4-- | % 17
  f,4-- c4-- c4-- g,4-- | % 18
  bes,4-- d,4-- f,4-- c4-- \breathe | % 19
  g,4-- d,4-- d,4-- aes,4-- | % 20
  c4--\< ees,4-- g,4-- c4-- | % 21
  f,4-- c4-- c4-- g,4-- \breathe | % 22
  bes,4-- d,4-- f,4-- c4-- | % 23
  g,4--\! d,4-- d,4-- aes,4-- | % 24
  \break
  \mark \default c2--\f \breathe g,2-- | % 25
  f,2-- c2-- | % 26
  bes,2-- f,2-- \breathe | % 27
  g,2-- d,2-- | % 28
  c2--\> g,2-- | % 29
  f,2-- \breathe c2-- | % 30
  b,2--^\markup { \italic "rit." } d,2-- | % 31
  c2--\!\mp g,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Medium swing" 4 = 106 \mark \default f,4--\mf aes,4-- c4-- g,4-- | % 1
  c4-- g,4-- c4-- des4-- | % 2
  c4-- e,4-- g,4-- des4-- | % 3
  des4-- aes,4-- des4-- des4-- \breathe | % 4
  f,4-- aes,4-- c4-- g,4-- | % 5
  c4-- g,4-- c4-- des4-- | % 6
  e,4-- e,4-- g,4-- f,4-- | % 7
  f,4-- c4-- f,4-- c4-- \breathe | % 8
  \break
  \key aes \major \mark \default aes,4--\mp c4-- ees,4-- bes,4-- | % 9
  bes,4-- f,4-- bes,4-- c4-- | % 10
  g,4-- g,4-- bes,4-- aes,4-- | % 11
  aes,4-- ees,4-- aes,4-- bes,4-- \breathe | % 12
  aes,4--\< aes,4-- c4-- bes,4-- | % 13
  des4-- aes,4-- des4-- des4-- | % 14
  des4-- f,4-- aes,4-- des4-- | % 15
  aes,4--\! ees,4-- aes,4-- ees,4-- \breathe | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 114 \mark \default f,4--\f aes,4-- c4-- g,4-- | % 17
  c4-- g,4-- c4-- des4-- | % 18
  f,4-- aes,4-- c4-- g,4-- | % 19
  ees,4-- bes,4-- ees,4-- f,4-- \breathe | % 20
  bes,4--\< des4-- f,4-- c4-- | % 21
  f,4-- c4-- f,4-- g,4-- | % 22
  bes,4-- des4-- f,4-- c4-- | % 23
  c4--\! g,4-- c4-- g,4-- \breathe | % 24
  \break
  \mark \default f,4--\mf aes,4-- c4-- g,4-- | % 25
  f,4-- aes,4-- f,4-- g,4-- | % 26
  c4-- e,4-- g,4-- des4-- | % 27
  c4-- g,4-- c4-- des4-- \breathe | % 28
  des4--\> f,4-- aes,4-- des4-- | % 29
  ees,4-- bes,4-- ees,4-- f,4-- | % 30
  e,4--^\markup { \italic "rit." } e,4-- g,4-- f,4-- | % 31
  f,4--\!\mp c4-- f,4-- c4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 61" opus = "The dotted rhythms bounce: play the short note short and light.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key aes \major \tempo "Allegro" 4. = 70 \mark \default aes,4.--\mf ees,4.-- | % 1
  ees,4.-- bes,4.-- | % 2
  aes,4.-- ees,4.-- | % 3
  bes,4.-- f,4.-- | % 4
  des4.-- aes,4.-- \breathe | % 5
  ees,4.-- bes,4.-- | % 6
  g,4.-- bes,4.-- | % 7
  aes,4.-- ees,4.-- | % 8
  \break
  \mark \default aes,4.\mp aes,4. | % 9
  ees,4. ees,4. \breathe | % 10
  ees,4. ees,4. | % 11
  f,4. f,4. | % 12
  des4.\< des4. | % 13
  ees,4. ees,4. | % 14
  bes,4. bes,4. \breathe | % 15
  ees,2.\! | % 16
  \break
  \mark \default f,4.--\f c4.-- | % 17
  ees,4.-- bes,4.-- | % 18
  aes,4.-- ees,4.-- | % 19
  bes,4.-- f,4.-- \breathe | % 20
  c4.--\< g,4.-- | % 21
  des4.-- aes,4.-- | % 22
  bes,4.-- f,4.-- | % 23
  ees,4.--\! bes,4.-- | % 24
  \break
  \mark \default ees,4.--\mf bes,4.-- \breathe | % 25
  f,4.-- c4.-- | % 26
  des4.-- aes,4.-- | % 27
  ees,4.-- bes,4.-- | % 28
  f,4.--\> c4.-- | % 29
  bes,4.-- f,4.-- \breathe | % 30
  g,4.--^\markup { \italic "rit." } bes,4.-- | % 31
  aes,4.--\!\mp ees,4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \minor \tempo "Tempo di valse" 4 = 108 \mark \default c4--\mp r2 | % 1
  ees,4-- r2 | % 2
  bes,4-- r2 | % 3
  d,4-- r2 | % 4
  c4-- r2 | % 5
  ees,4-- r2 | % 6
  b,4-- r2 | % 7
  g,4-- r2 | % 8
  \break
  \mark \default aes,4--\mf r2 | % 9
  g,4-- r2 | % 10
  g,4-- r2 | % 11
  d,4-- r2 | % 12
  c4--\< r2 | % 13
  c4-- r2 | % 14
  c4-- r2 | % 15
  d,4--\! r2 | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default c4--\f r2 | % 17
  ees,4-- r2 | % 18
  g,4-- r2 | % 19
  g,4-- r2 | % 20
  bes,4--\< r2 | % 21
  bes,4-- r2 | % 22
  f,4-- r2 | % 23
  d,4--\! r2 | % 24
  \break
  \mark \default g,2.\mf | % 25
  g,2. | % 26
  c2. | % 27
  aes,2. | % 28
  f,2.\> \breathe | % 29
  f,2. | % 30
  b,2^\markup { \italic "rit." } b,4 | % 31
  c2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 60 \mark \default bes,2.--\p | % 1
  g,2.-- | % 2
  ees,2.-- \breathe | % 3
  f,2.-- | % 4
  bes,2.-- | % 5
  g,2.-- \breathe | % 6
  ees,2.-- | % 7
  f,2.-- | % 8
  \break
  \mark \default d,4--\mp d,4-- f,4-- \breathe | % 9
  g,4-- d,4-- d,4-- | % 10
  ees,4-- g,4-- bes,4-- | % 11
  f,4-- c4-- c4-- \breathe | % 12
  bes,4--\< d,4-- f,4-- | % 13
  g,4-- d,4-- d,4-- | % 14
  g,4-- g,4-- bes,4-- \breathe | % 15
  f,4--\! c4-- c4-- | % 16
  \break
  \mark \default d,4--\mf d,4-- f,4-- | % 17
  g,4-- d,4-- d,4-- \breathe | % 18
  ees,4-- g,4-- bes,4-- | % 19
  f,4-- c4-- c4-- | % 20
  bes,4--\< d,4-- f,4-- \breathe | % 21
  g,4-- d,4-- d,4-- | % 22
  g,4-- g,4-- bes,4-- | % 23
  f,4--\! c4-- c4-- \breathe | % 24
  \break
  \mark \default bes,4--\f d,4-- f,4-- | % 25
  g,4-- d,4-- d,4-- | % 26
  ees,4-- g,4-- bes,4-- \breathe | % 27
  f,4-- c4-- c4-- | % 28
  d,4--\> d,4-- f,4-- | % 29
  g,4-- d,4-- d,4-- \breathe | % 30
  f,4--^\markup { \italic "rit." } a,4-- c4-- | % 31
  bes,4--\!\mp f,4-- f,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Bossa nova" 4 = 104 \mark \default c4.--\mf g,8-. c4.-- c8-. | % 1
  c4.-- g,8-. c4-- c4-- | % 2
  g,4.-- d,8-. g,4.-- a,8-. | % 3
  c4.-- g,8-. c4-- c4-- \breathe | % 4
  g,4.-- d,8-. g,4.-- a,8-. | % 5
  c4.-- g,8-. c4-- c4-- | % 6
  g,4.-- d,8-. g,4.-- a,8-. | % 7
  e,4.-- g,8-. e,4-- f,4-- \breathe | % 8
  \break
  \key g \major \mark \default g,4.--\mp d,8-. g,4.-- a,8-. | % 9
  d,4.-- fis,8-. d,4-- e,4-- | % 10
  c4.-- g,8-. c4.-- c8-. | % 11
  c4.-- g,8-. c4-- c4-- \breathe | % 12
  g,4.--\< d,8-. g,4.-- a,8-. | % 13
  c4.-- g,8-. c4-- c4-- | % 14
  g,4.-- d,8-. g,4.-- a,8-. | % 15
  g,4.--\! d,8-. g,4-- a,4-- \breathe | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 112 \mark \default c4.--\mf g,8-. c4.-- c8-. | % 17
  c4.-- g,8-. c4-- c4-- | % 18
  g,4.-- d,8-. g,4.-- a,8-. | % 19
  c4.-- g,8-. c4-- c4-- \breathe | % 20
  d,4.--\< a,8-. d,4.-- e,8-. | % 21
  g,4.-- d,8-. g,4-- a,4-- | % 22
  a,4.-- e,8-. a,4.-- b,8-. | % 23
  b,4.--\! d,8-. b,4-- c4-- \breathe | % 24
  \break
  \mark \default f,4.--\f c8-. f,4.-- g,8-. | % 25
  f,4.-- a,8-. f,4-- g,4-- | % 26
  g,4.-- d,8-. g,4.-- a,8-. | % 27
  c4.-- g,8-. c4-- c4-- \breathe | % 28
  f,4.--\> c8-. f,4.-- g,8-. | % 29
  d,4.-- a,8-. d,4-- e,4-- | % 30
  b,4.--^\markup { \italic "rit." } d,8-. b,4.-- c8-. | % 31
  c4.--\!\mp g,8-. c4-- c4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \minor \tempo "Allegretto" 4 = 98 \mark \default g,1--\mp | % 1
  a,1-- | % 2
  g,1-- | % 3
  d,1-- \breathe | % 4
  g,1-- | % 5
  a,1-- | % 6
  g,1-- | % 7
  d,1-- \breathe | % 8
  \break
  \mark \default g,4-. r4 d,4-. r4 | % 9
  a,4-. r4 c4-. r4 | % 10
  g,4-. r4 bes,4-. r4 | % 11
  d,4-. r4 a,4-. r4 | % 12
  g,4-.\< r4 d,4-. r4 | % 13
  a,4-. r4 c4-. r4 | % 14
  g,4-. r4 bes,4-. r4 | % 15
  d,4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default g,4--\mf bes,4-- d,4-- a,4-- | % 17
  a,4-- c4-- c4-- bes,4-- | % 18
  g,4-- g,4-- bes,4-- a,4-- | % 19
  d,4-- a,4-- a,4-- ees,4-- \breathe | % 20
  g,4--\< bes,4-- d,4-- a,4-- | % 21
  a,4-- c4-- c4-- bes,4-- | % 22
  g,4-- g,4-- bes,4-- a,4-- | % 23
  d,4--\! a,4-- a,4-- ees,4-- \breathe | % 24
  \break
  \mark \default g,2--\f d,2-- | % 25
  a,2-- c2-- | % 26
  g,2-- bes,2-- | % 27
  d,2-- \breathe a,2-- | % 28
  g,2--\> d,2-- | % 29
  c2-- g,2-- | % 30
  fis,2--^\markup { \italic "rit." } a,2-- \breathe | % 31
  g,2--\!\mp d,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Medium swing" 4 = 124 \mark \default a,4--\mf c4-- e,4-- b,4-- | % 1
  e,4-- b,4-- e,4-- f,4-- | % 2
  a,4-- c4-- e,4-- b,4-- | % 3
  d,4-- a,4-- d,4-- e,4-- \breathe | % 4
  a,4-- c4-- e,4-- b,4-- | % 5
  e,4-- b,4-- e,4-- f,4-- | % 6
  e,4-- gis,4-- b,4-- f,4-- | % 7
  c4-- e,4-- c4-- e,4-- \breathe | % 8
  \break
  \mark \default f,4--\mp a,4-- c4-- g,4-- | % 9
  g,4-- d,4-- g,4-- a,4-- | % 10
  c4-- e,4-- g,4-- c4-- | % 11
  d,4-- a,4-- d,4-- e,4-- \breathe | % 12
  a,4--\< c4-- e,4-- b,4-- | % 13
  g,4-- d,4-- g,4-- a,4-- | % 14
  a,4-- c4-- e,4-- b,4-- | % 15
  e,4--\! b,4-- e,4-- b,4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default a,4--\f c4-- e,4-- b,4-- | % 17
  g,4-- d,4-- g,4-- a,4-- | % 18
  c4-- e,4-- g,4-- c4-- | % 19
  g,4-- d,4-- g,4-- a,4-- | % 20
  c4--\< e,4-- g,4-- c4-- \breathe | % 21
  f,4-- c4-- f,4-- g,4-- | % 22
  d,4-- f,4-- a,4-- e,4-- | % 23
  e,4--\! b,4-- e,4-- b,4-- | % 24
  \break
  \mark \default a,4--\mf c4-- e,4-- b,4-- | % 25
  f,4-- c4-- f,4-- g,4-- \breathe | % 26
  e,4-- e,4-- g,4-- f,4-- | % 27
  g,4-- d,4-- g,4-- a,4-- | % 28
  f,4--\> a,4-- c4-- g,4-- | % 29
  g,4-- d,4-- g,4-- a,4-- | % 30
  gis,4--^\markup { \italic "rit." } gis,4-- b,4-- a,4-- \breathe | % 31
  a,4--\!\mp e,4-- a,4-- e,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 67" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key f \major \tempo "Alla marcia" 4 = 100 \mark \default f,8-.\mf r8 c8-. r8 | % 1
  f,8-. r8 c8-. r8 | % 2
  e,8-. r8 g,8-. r8 | % 3
  f,8-. r8 c8-. r8 | % 4
  d,8-. r8 a,8-. r8 | % 5
  bes,8-. r8 f,8-. r8 | % 6
  c8-. r8 g,8-. r8 | % 7
  a,8-. r8 c8-. r8 | % 8
  \break
  \key c \major \mark \default c8-.\f r8 g,8-. r8 | % 9
  c8-. r8 g,8-. r8 | % 10
  f,8-. r8 a,8-. r8 | % 11
  f,8-. r8 c8-. r8 | % 12
  c8-.\< r8 g,8-. r8 | % 13
  f,8-. r8 c8-. r8 | % 14
  f,8-. r8 c8-. r8 | % 15
  c8-.\! r8 g,8-. r8 | % 16
  \break
  \key f \major \mark \default f,8-. r8 c8-. r8 | % 17
  f,8-. r8 c8-. r8 | % 18
  e,8-. r8 g,8-. r8 | % 19
  f,8-. r8 c8-. r8 | % 20
  c8-.\< r8 g,8-. r8 | % 21
  a,8-. r8 c8-. r8 | % 22
  g,8-. r8 d,8-. r8 | % 23
  c8-.\! r8 g,8-. r8 | % 24
  \break
  \mark \default c8-.\ff r8 g,8-. r8 | % 25
  c8-. r8 g,8-. r8 | % 26
  f,8-. r8 c8-. r8 | % 27
  d,8-. r8 a,8-. r8 | % 28
  bes,8-.\> r8 f,8-. r8 | % 29
  g,8-. r8 d,8-. r8 | % 30
  c8-.^\markup { \italic "rit." } r8 g,8-. r8 | % 31
  f,8-.\!\mp r8 c8-. r8 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \major \tempo "Moderato" 4 = 64 \mark \default g,1--\p | % 1
  c1-- \breathe | % 2
  e,1-- | % 3
  d,1-- \breathe | % 4
  g,1-- | % 5
  c1-- \breathe | % 6
  a,1-- | % 7
  d,1-- \breathe | % 8
  \break
  \mark \default g,4-.\mp r4 d,4-. r4 | % 9
  c4-. r4 g,4-. r4 | % 10
  g,4-. r4 b,4-. r4 | % 11
  d,4-. r4 a,4-. r4 | % 12
  g,4-.\< r4 d,4-. r4 | % 13
  c4-. r4 g,4-. r4 | % 14
  a,4-. r4 e,4-. r4 | % 15
  d,4-.\! r4 a,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default g,4--\mf b,4-- d,4-- a,4-- | % 17
  c4-- g,4-- g,4-- c4-- | % 18
  g,4-- g,4-- b,4-- a,4-- \breathe | % 19
  d,4-- a,4-- a,4-- e,4-- | % 20
  g,4--\< b,4-- d,4-- a,4-- | % 21
  c4-- g,4-- g,4-- c4-- \breathe | % 22
  a,4-- c4-- e,4-- b,4-- | % 23
  d,4--\! a,4-- a,4-- e,4-- | % 24
  \break
  \mark \default g,2--\f \breathe d,2-- | % 25
  c2-- g,2-- | % 26
  e,2-- b,2-- \breathe | % 27
  fis,2-- a,2-- | % 28
  g,2--\> d,2-- | % 29
  e,2-- \breathe g,2-- | % 30
  d,2--^\markup { \italic "rit." } a,2-- | % 31
  g,2--\!\mp d,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \minor \tempo "Moderato" 4 = 100 \mark \default g,1--\mp | % 1
  a,1-- | % 2
  d,1-- | % 3
  b,1-- \breathe | % 4
  e,1-- | % 5
  a,1-- | % 6
  d,1-- | % 7
  b,1-- \breathe | % 8
  \break
  \mark \default g,4-. r4 b,4-. r4 | % 9
  a,4-. r4 e,4-. r4 | % 10
  d,4-. r4 a,4-. r4 | % 11
  b,4-. r4 fis,4-. r4 | % 12
  e,4-.\< r4 b,4-. r4 | % 13
  a,4-. r4 e,4-. r4 | % 14
  d,4-. r4 a,4-. r4 | % 15
  b,4-.\! r4 fis,4-. r4 | % 16
  \break
  \mark \default g,4--\mf g,4-- b,4-- a,4-- | % 17
  a,4-- e,4-- e,4-- b,4-- | % 18
  d,4-- fis,4-- a,4-- e,4-- | % 19
  b,4-- fis,4-- fis,4-- c4-- \breathe | % 20
  e,4--\< g,4-- b,4-- fis,4-- | % 21
  a,4-- e,4-- e,4-- b,4-- | % 22
  d,4-- fis,4-- a,4-- e,4-- | % 23
  b,4--\! fis,4-- fis,4-- c4-- \breathe | % 24
  \break
  \mark \default g,2--\f b,2-- | % 25
  a,2-- e,2-- | % 26
  d,2-- a,2-- | % 27
  b,2-- \breathe fis,2-- | % 28
  e,2--\> b,2-- | % 29
  a,2-- e,2-- | % 30
  b,2--^\markup { \italic "rit." } fis,2-- \breathe | % 31
  e,2--\!\mp b,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Moderato waltz" 4 = 116 \mark \default ees,4--\mp r2 | % 1
  bes,4-- r2 | % 2
  f,4-- r2 | % 3
  c4-- r2 | % 4
  c4-- r2 | % 5
  bes,4-- r2 | % 6
  d,4-- r2 | % 7
  bes,4-- r2 | % 8
  \break
  \key bes \major \mark \default bes,4--\mf r2 | % 9
  d,4-- r2 | % 10
  c4-- r2 | % 11
  c4-- r2 | % 12
  bes,4--\< r2 | % 13
  bes,4-- r2 | % 14
  bes,4-- r2 | % 15
  f,4--\! r2 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 125 \mark \default ees,4--\f r2 | % 17
  bes,4-- r2 | % 18
  ees,4-- r2 | % 19
  d,4-- r2 | % 20
  c4--\< r2 | % 21
  ees,4-- r2 | % 22
  f,4-- r2 | % 23
  f,4--\! r2 | % 24
  \break
  \mark \default f,2\mf f,4 | % 25
  f,8 f,4 f,4. | % 26
  c2 c4 | % 27
  g,8 g,4 g,4. | % 28
  aes,2\> aes,4 | % 29
  f,2 \breathe f,4 | % 30
  d,2^\markup { \italic "rit." } d,4 | % 31
  ees,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 71" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \major \tempo "Rhumba" 4 = 102 \mark \default g,4.--\mf d,8-. g,4.-- a,8-. | % 1
  c4.-- g,8-. c4-- c4-- | % 2
  c4.-- e,8-. c4.-- c8-. | % 3
  e,4.-- b,8-. e,4-- fis,4-- \breathe | % 4
  b,4.-- fis,8-. b,4.-- c8-. | % 5
  a,4.-- e,8-. a,4-- b,4-- | % 6
  d,4.-- a,8-. d,4.-- e,8-. | % 7
  g,4.-- d,8-. g,4-- a,4-- \breathe | % 8
  \break
  \mark \default e,4.--\mp b,8-. e,4.-- fis,8-. | % 9
  a,4.-- e,8-. a,4-- b,4-- | % 10
  d,4.-- a,8-. d,4.-- e,8-. | % 11
  g,4.-- d,8-. g,4-- a,4-- \breathe | % 12
  g,4.--\< d,8-. g,4.-- a,8-. | % 13
  c4.-- g,8-. c4-- c4-- | % 14
  g,4.-- d,8-. g,4.-- a,8-. | % 15
  d,4.--\! a,8-. d,4-- e,4-- \breathe | % 16
  \break
  \mark \default g,4.--\mf d,8-. g,4.-- a,8-. | % 17
  c4.-- g,8-. c4-- c4-- | % 18
  b,4.-- fis,8-. b,4.-- c8-. | % 19
  c4.-- g,8-. c4-- c4-- \breathe | % 20
  d,4.--\< a,8-. d,4.-- e,8-. | % 21
  g,4.-- d,8-. g,4-- a,4-- | % 22
  g,4.-- b,8-. g,4.-- a,8-. | % 23
  d,4.--\! a,8-. d,4-- e,4-- \breathe | % 24
  \break
  \mark \default g,4.--\f d,8-. g,4.-- a,8-. | % 25
  g,4.-- d,8-. g,4-- a,4-- | % 26
  a,4.-- e,8-. a,4.-- b,8-. | % 27
  a,4.-- e,8-. a,4-- b,4-- \breathe | % 28
  e,4.--\> b,8-. e,4.-- fis,8-. | % 29
  a,4.-- e,8-. a,4-- b,4-- | % 30
  d,4.--^\markup { \italic "rit." } a,8-. d,4.-- e,8-. | % 31
  g,4.--\!\mp d,8-. g,4-- a,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Driving rock" 4 = 126 \mark \default e,8->\mf e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 1
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 2
  d,8-> d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 3
  b,8-> b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. c8-. \breathe | % 4
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 5
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 6
  b,8-> b,8-. b,8-. b,8-. b,8-> b,8-. fis,8-. c8-. | % 7
  g,8-> g,8-. g,8-. g,8-. g,8-> b,8-. g,8-. a,8-. \breathe | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 126 \mark \default c4--\mp r2 | % 9
  d,4-- r2 | % 10
  d,4-- r2 | % 11
  a,4-- r2 | % 12
  g,4--\< r2 | % 13
  e,4-- r2 | % 14
  a,4-- r2 | % 15
  fis,4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 136 \mark \default e,8->\f e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 17
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 18
  b,8-> b,8-. b,8-. b,8-. b,8-> b,8-. fis,8-. c8-. | % 19
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 20
  d,8->\< d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. \breathe | % 21
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. | % 22
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 23
  b,8->\! b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. c8-. | % 24
  \break
  \mark \default e,8->\ff e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 25
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. \breathe | % 26
  d,8-> d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 27
  c8-> c8-. c8-. c8-. c8-> e,8-. c8-. c8-. | % 28
  c8->\> c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 29
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 30
  dis,8->^\markup { \italic "rit." } dis,8-. dis,8-. dis,8-. dis,8-> dis,8-. fis,8-. e,8-. \breathe | % 31
  e,8->\!\mp e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Andante" 4 = 62 \mark \default bes,1--\p | % 1
  f,1-- \breathe | % 2
  g,1-- | % 3
  d,1-- \breathe | % 4
  ees,1-- | % 5
  bes,1-- \breathe | % 6
  ees,1-- | % 7
  f,1-- \breathe | % 8
  \break
  \mark \default bes,4-.\mp r4 f,4-. r4 | % 9
  a,4-. r4 c4-. r4 | % 10
  g,4-. r4 d,4-. r4 | % 11
  d,4-. r4 a,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  d,4-. r4 f,4-. r4 | % 14
  ees,4-. r4 bes,4-. r4 | % 15
  f,4-.\! r4 c4-. r4 | % 16
  \break
  \mark \default bes,4--\mf d,4-- f,4-- c4-- | % 17
  a,4-- c4-- c4-- bes,4-- \breathe | % 18
  g,4-- bes,4-- d,4-- a,4-- | % 19
  d,4-- a,4-- a,4-- ees,4-- \breathe | % 20
  ees,4--\< g,4-- bes,4-- f,4-- | % 21
  d,4-- f,4-- f,4-- ees,4-- \breathe | % 22
  ees,4-- g,4-- bes,4-- f,4-- | % 23
  f,4--\! c4-- c4-- g,4-- \breathe | % 24
  \break
  \mark \default bes,2--\f f,2-- | % 25
  a,2-- c2-- \breathe | % 26
  g,2-- d,2-- | % 27
  d,2-- a,2-- \breathe | % 28
  ees,2--\> bes,2-- | % 29
  bes,2-- f,2-- \breathe | % 30
  f,2--^\markup { \italic "rit." } c2-- | % 31
  bes,2--\!\mp f,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Tempo di marcia" 4 = 112 \mark \default c4-.\mf r4 g,4-. r4 | % 1
  c4-. r4 g,4-. r4 | % 2
  f,4-. r4 c4-. r4 | % 3
  f,4-. r4 a,4-. r4 | % 4
  g,4-. r4 d,4-. r4 | % 5
  c4-. r4 g,4-. r4 | % 6
  g,4-. r4 d,4-. r4 | % 7
  e,4-. r4 g,4-. r4 | % 8
  \break
  \key g \major \mark \default g,4-.\f r4 d,4-. r4 | % 9
  d,4-. r4 fis,4-. r4 | % 10
  c4-. r4 g,4-. r4 | % 11
  c4-. r4 g,4-. r4 | % 12
  g,4-.\< r4 d,4-. r4 | % 13
  c4-. r4 g,4-. r4 | % 14
  c4-. r4 g,4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 120 \mark \default c4-. r4 g,4-. r4 | % 17
  c4-. r4 g,4-. r4 | % 18
  e,4-. r4 b,4-. r4 | % 19
  e,4-. r4 b,4-. r4 | % 20
  d,4-.\< r4 a,4-. r4 | % 21
  g,4-. r4 d,4-. r4 | % 22
  d,4-. r4 a,4-. r4 | % 23
  g,4-.\! r4 d,4-. r4 | % 24
  \break
  \mark \default c4-.\ff r4 g,4-. r4 | % 25
  c4-. r4 g,4-. r4 | % 26
  f,4-. r4 c4-. r4 | % 27
  d,4-. r4 a,4-. r4 | % 28
  f,4-.\> r4 c4-. r4 | % 29
  d,4-. r4 a,4-. r4 | % 30
  b,4-.^\markup { \italic "rit." } r4 d,4-. r4 | % 31
  c4-.\!\mp r4 g,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 88 \mark \default g,1--\mp | % 1
  c1-- | % 2
  f,1-- \breathe | % 3
  fis,1-- | % 4
  g,1-- | % 5
  c1-- \breathe | % 6
  f,1-- | % 7
  d,1-- | % 8
  \break
  \mark \default g,4-. r4 d,4-. r4 | % 9
  c4-. r4 g,4-. r4 | % 10
  f,4-. r4 c4-. r4 | % 11
  fis,4-. r4 a,4-. r4 | % 12
  g,4-.\< r4 d,4-. r4 | % 13
  c4-. r4 g,4-. r4 | % 14
  f,4-. r4 c4-. r4 | % 15
  d,4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default g,4--\mf bes,4-- d,4-- a,4-- | % 17
  c4-- g,4-- g,4-- c4-- | % 18
  f,4-- a,4-- c4-- g,4-- \breathe | % 19
  fis,4-- a,4-- a,4-- g,4-- | % 20
  g,4--\< bes,4-- d,4-- a,4-- | % 21
  c4-- g,4-- g,4-- c4-- \breathe | % 22
  f,4-- a,4-- c4-- g,4-- | % 23
  d,4--\! a,4-- a,4-- ees,4-- | % 24
  \break
  \mark \default g,2--\f d,2-- \breathe | % 25
  c2-- g,2-- | % 26
  a,2-- c2-- | % 27
  d,2-- a,2-- \breathe | % 28
  g,2--\> d,2-- | % 29
  c2-- g,2-- | % 30
  d,2--^\markup { \italic "rit." } a,2-- \breathe | % 31
  g,2--\!\mp d,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \minor \tempo "Moderato waltz" 4 = 116 \mark \default a,4--\mp r2 | % 1
  b,4-- r2 | % 2
  f,4-- r2 | % 3
  e,4-- r2 | % 4
  a,4-- r2 | % 5
  b,4-- r2 | % 6
  e,4-- r2 | % 7
  e,4-- r2 | % 8
  \break
  \mark \default e,4--\mf r2 | % 9
  e,4-- r2 | % 10
  d,4-- r2 | % 11
  b,4-- r2 | % 12
  a,4--\< r2 | % 13
  c4-- r2 | % 14
  d,4-- r2 | % 15
  b,4--\! r2 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default a,4--\f r2 | % 17
  d,4-- r2 | % 18
  c4-- r2 | % 19
  a,4-- r2 | % 20
  e,4--\< r2 | % 21
  c4-- r2 | % 22
  d,4-- r2 | % 23
  b,4--\! r2 | % 24
  \break
  \mark \default g,4\mf g,2 | % 25
  a,2 a,4 | % 26
  a,4 a,2 | % 27
  e,2 e,4 | % 28
  f,4\> f,2 | % 29
  d,4 d,2 \breathe | % 30
  gis,2^\markup { \italic "rit." } gis,4 | % 31
  a,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 77" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ees \major \tempo "Moderato" 2 = 52 \mark \default ees,8\f ees,4. ees,2 | % 1
  g,2 g,2 | % 2
  aes,8 aes,4. aes,2 | % 3
  aes,2 \breathe aes,2 | % 4
  ees,8 ees,4. ees,2 | % 5
  bes,2 bes,2 | % 6
  d,8 d,4. d,2 \breathe | % 7
  ees,1 | % 8
  \break
  \key bes \major \mark \default bes,2--\mp f,2-- | % 9
  ees,2-- bes,2-- | % 10
  f,2-- \breathe c2-- | % 11
  f,2-- c2-- | % 12
  bes,2--\< f,2-- | % 13
  ees,2-- bes,2-- \breathe | % 14
  bes,2-- f,2-- | % 15
  bes,2--\! f,2-- | % 16
  \break
  \key ees \major \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  bes,4-- f,4-- f,4-- c4-- \breathe | % 18
  bes,4-- d,4-- f,4-- c4-- | % 19
  bes,4-- f,4-- f,4-- c4-- | % 20
  bes,4--\< d,4-- f,4-- c4-- | % 21
  f,4-- c4-- c4-- g,4-- \breathe | % 22
  f,4-- aes,4-- c4-- g,4-- | % 23
  bes,4--\! f,4-- f,4-- c4-- | % 24
  \break
  \mark \default ees,4-.\ff r4 bes,4-. r4 | % 25
  ees,4-. r4 bes,4-. r4 | % 26
  aes,4-. r4 c4-. r4 | % 27
  aes,4-. r4 ees,4-. r4 | % 28
  aes,4-.\> r4 ees,4-. r4 | % 29
  f,4-. r4 c4-. r4 | % 30
  d,4-.^\markup { \italic "rit." } r4 f,4-. r4 | % 31
  ees,4-.\!\mp r4 bes,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Adagio" 4 = 58 \mark \default aes,2.--\p | % 1
  des2.-- | % 2
  f,2.-- \breathe | % 3
  ees,2.-- | % 4
  aes,2.-- | % 5
  des2.-- \breathe | % 6
  bes,2.-- | % 7
  ees,2.-- | % 8
  \break
  \mark \default aes,4--\mp c4-- ees,4-- \breathe | % 9
  des4-- aes,4-- aes,4-- | % 10
  f,4-- aes,4-- c4-- | % 11
  g,4-- bes,4-- bes,4-- \breathe | % 12
  aes,4--\< c4-- ees,4-- | % 13
  des4-- aes,4-- aes,4-- | % 14
  bes,4-- des4-- f,4-- \breathe | % 15
  ees,4--\! bes,4-- bes,4-- | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default aes,4--\mf c4-- ees,4-- | % 17
  des4-- aes,4-- aes,4-- \breathe | % 18
  f,4-- aes,4-- c4-- | % 19
  g,4-- bes,4-- bes,4-- | % 20
  aes,4--\< c4-- ees,4-- \breathe | % 21
  des4-- aes,4-- aes,4-- | % 22
  bes,4-- des4-- f,4-- | % 23
  ees,4--\! bes,4-- bes,4-- \breathe | % 24
  \break
  \mark \default aes,4--\f c4-- ees,4-- | % 25
  f,4-- aes,4-- aes,4-- | % 26
  f,4-- aes,4-- c4-- \breathe | % 27
  ees,4-- bes,4-- bes,4-- | % 28
  aes,4--\> c4-- ees,4-- | % 29
  f,4-- aes,4-- aes,4-- \breathe | % 30
  ees,4--^\markup { \italic "rit." } g,4-- bes,4-- | % 31
  aes,4--\!\mp ees,4-- ees,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 90 \mark \default c1--\mp | % 1
  aes,1-- | % 2
  aes,1-- \breathe | % 3
  g,1-- | % 4
  c1-- | % 5
  aes,1-- \breathe | % 6
  f,1-- | % 7
  g,1-- | % 8
  \break
  \mark \default c4-. r4 g,4-. r4 | % 9
  aes,4-. r4 ees,4-. r4 | % 10
  aes,4-. r4 c4-. r4 | % 11
  g,4-. r4 d,4-. r4 | % 12
  c4-.\< r4 g,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  f,4-. r4 c4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default c4--\mf ees,4-- g,4-- c4-- | % 17
  aes,4-- ees,4-- ees,4-- bes,4-- | % 18
  aes,4-- aes,4-- c4-- bes,4-- \breathe | % 19
  g,4-- d,4-- d,4-- aes,4-- | % 20
  c4--\< ees,4-- g,4-- c4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- \breathe | % 22
  f,4-- aes,4-- c4-- g,4-- | % 23
  g,4--\! d,4-- d,4-- aes,4-- | % 24
  \break
  \mark \default c2--\f g,2-- \breathe | % 25
  aes,2-- ees,2-- | % 26
  aes,2-- c2-- | % 27
  g,2-- d,2-- \breathe | % 28
  c2--\> g,2-- | % 29
  f,2-- c2-- | % 30
  g,2--^\markup { \italic "rit." } d,2-- \breathe | % 31
  c2--\!\mp g,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Straight eighths" 4 = 126 \mark \default d,8->\mf d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 1
  a,8-> a,8-. a,8-. a,8-. a,8-> c8-. a,8-. bes,8-. | % 2
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 3
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. \breathe | % 4
  d,8-> d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 5
  a,8-> a,8-. a,8-. a,8-. a,8-> e,8-. a,8-. bes,8-. | % 6
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. bes,8-. | % 7
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. \breathe | % 8
  \break
  \key f \major \mark \default c8->\mp c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 9
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. | % 10
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 11
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. \breathe | % 12
  f,8->\< f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 13
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 14
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 15
  f,8->\! f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. \breathe | % 16
  \break
  \key d \minor \tempo "Più mosso" 4 = 136 \mark \default d,8->\f d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 17
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 18
  f,8-> f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 19
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 20
  c8->\< c8-. c8-. c8-. c8-> c8-. g,8-. c8-. \breathe | % 21
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. | % 22
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 23
  a,8->\! a,8-. a,8-. a,8-. a,8-> e,8-. a,8-. bes,8-. | % 24
  \break
  \mark \default g,8->\ff g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 25
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. \breathe | % 26
  d,8-> d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 27
  a,8-> a,8-. a,8-. a,8-. a,8-> e,8-. a,8-. bes,8-. | % 28
  bes,8->\> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 29
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> d,8-. bes,8-. c8-. | % 30
  a,8->^\markup { \italic "rit." } a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. bes,8-. \breathe | % 31
  d,8->\!\mp d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 81" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "March" 4 = 108 \mark \default c4-.\mf r4 g,4-. r4 | % 1
  c4-. r4 g,4-. r4 | % 2
  aes,4-. r4 c4-. r4 | % 3
  bes,4-. r4 f,4-. r4 | % 4
  g,4-. r4 bes,4-. r4 | % 5
  c4-. r4 g,4-. r4 | % 6
  b,4-. r4 d,4-. r4 | % 7
  c4-. r4 g,4-. r4 | % 8
  \break
  \key ees \major \mark \default ees,4-.\f r4 bes,4-. r4 | % 9
  ees,4-. r4 bes,4-. r4 | % 10
  d,4-. r4 f,4-. r4 | % 11
  f,4-. r4 c4-. r4 | % 12
  g,4-.\< r4 d,4-. r4 | % 13
  c4-. r4 ees,4-. r4 | % 14
  aes,4-. r4 ees,4-. r4 | % 15
  ees,4-.\! r4 bes,4-. r4 | % 16
  \break
  \key c \minor \mark \default ees,4-. r4 bes,4-. r4 | % 17
  ees,4-. r4 g,4-. r4 | % 18
  g,4-. r4 d,4-. r4 | % 19
  c4-. r4 g,4-. r4 | % 20
  aes,4-.\< r4 ees,4-. r4 | % 21
  f,4-. r4 c4-. r4 | % 22
  f,4-. r4 c4-. r4 | % 23
  g,4-.\! r4 d,4-. r4 | % 24
  \break
  \mark \default c4-.\ff r4 g,4-. r4 | % 25
  ees,4-. r4 bes,4-. r4 | % 26
  bes,4-. r4 f,4-. r4 | % 27
  aes,4-. r4 ees,4-. r4 | % 28
  f,4-.\> r4 c4-. r4 | % 29
  bes,4-. r4 f,4-. r4 | % 30
  b,4-.^\markup { \italic "rit." } r4 d,4-. r4 | % 31
  c4-.\!\mp r4 g,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Allegro moderato" 4 = 100 \mark \default d,2--\mf a,2-- | % 1
  a,2-- e,2-- | % 2
  bes,2-- f,2-- | % 3
  g,2-- \breathe d,2-- | % 4
  f,2-- a,2-- | % 5
  a,2-- e,2-- | % 6
  a,2-- e,2-- \breathe | % 7
  d,2-- a,2-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default a,4--\mp r2 | % 9
  a,4-- r2 | % 10
  g,4-- r2 | % 11
  e,4-- r2 | % 12
  d,4--\< r2 | % 13
  f,4-- r2 | % 14
  g,4-- r2 | % 15
  e,4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default d,2--\mf a,2-- | % 17
  c2-- g,2-- | % 18
  a,2-- c2-- | % 19
  c2-- \breathe g,2-- | % 20
  d,2--\< a,2-- | % 21
  bes,2-- f,2-- | % 22
  g,2-- d,2-- \breathe | % 23
  a,2--\! e,2-- | % 24
  \break
  \mark \default d,4--\f f,4-- a,4-- e,4-- | % 25
  d,4-- a,4-- a,4-- e,4-- | % 26
  g,4-- bes,4-- d,4-- a,4-- \breathe | % 27
  bes,4-- d,4-- d,4-- c4-- | % 28
  bes,4--\> d,4-- f,4-- c4-- | % 29
  bes,4-- d,4-- d,4-- c4-- | % 30
  a,4--^\markup { \italic "rit." } cis4-- e,4-- bes,4-- \breathe | % 31
  d,4--\!\mp a,4-- a,4-- e,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \major \tempo "Moderato" 4 = 60 \mark \default f,2.--\p | % 1
  bes,2.-- | % 2
  d,2.-- \breathe | % 3
  c2.-- | % 4
  f,2.-- | % 5
  bes,2.-- \breathe | % 6
  g,2.-- | % 7
  c2.-- | % 8
  \break
  \mark \default f,4--\mp a,4-- c4-- \breathe | % 9
  bes,4-- f,4-- f,4-- | % 10
  d,4-- f,4-- a,4-- | % 11
  c4-- g,4-- g,4-- \breathe | % 12
  f,4--\< a,4-- c4-- | % 13
  d,4-- f,4-- f,4-- | % 14
  g,4-- bes,4-- d,4-- \breathe | % 15
  c4--\! g,4-- g,4-- | % 16
  \break
  \mark \default f,4--\mf a,4-- c4-- | % 17
  bes,4-- f,4-- f,4-- \breathe | % 18
  d,4-- f,4-- a,4-- | % 19
  c4-- g,4-- g,4-- | % 20
  f,4--\< a,4-- c4-- \breathe | % 21
  d,4-- f,4-- f,4-- | % 22
  g,4-- bes,4-- d,4-- | % 23
  c4--\! g,4-- g,4-- \breathe | % 24
  \break
  \mark \default f,4--\f a,4-- c4-- | % 25
  bes,4-- f,4-- f,4-- | % 26
  d,4-- f,4-- a,4-- \breathe | % 27
  c4-- g,4-- g,4-- | % 28
  f,4--\> a,4-- c4-- | % 29
  bes,4-- f,4-- f,4-- \breathe | % 30
  e,4--^\markup { \italic "rit." } e,4-- g,4-- | % 31
  f,4--\!\mp c4-- c4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \major \tempo "Maestoso" 2 = 52 \mark \default d2.\f d4 | % 1
  d4 d4 d2 | % 2
  d2. d4 | % 3
  a4 a4 a2 \breathe | % 4
  d2. d4 | % 5
  d4 d4 d2 | % 6
  a2. a4 | % 7
  d1 \breathe | % 8
  \break
  \key a \major \mark \default a,2--\mp e,2-- | % 9
  fis,2-- cis2-- | % 10
  b,2-- fis,2-- | % 11
  e,2-- \breathe b,2-- | % 12
  a,2--\< e,2-- | % 13
  d,2-- a,2-- | % 14
  d,2-- a,2-- \breathe | % 15
  a,2--\! e,2-- | % 16
  \break
  \key d \major \tempo "Più mosso" 2 = 56 \mark \default d,4--\f fis,4-- a,4-- e,4-- | % 17
  d,4-- a,4-- a,4-- e,4-- | % 18
  d,4-- fis,4-- a,4-- e,4-- \breathe | % 19
  a,4-- e,4-- e,4-- b,4-- | % 20
  a,4--\< cis4-- e,4-- b,4-- | % 21
  a,4-- e,4-- e,4-- b,4-- | % 22
  b,4-- d,4-- fis,4-- cis4-- \breathe | % 23
  cis4--\! e,4-- e,4-- cis4-- | % 24
  \break
  \mark \default e,4-.\ff r4 b,4-. r4 | % 25
  e,4-. r4 b,4-. r4 | % 26
  b,4-. r4 fis,4-. r4 | % 27
  fis,4-. r4 cis4-. r4 | % 28
  g,4-.\> r4 d,4-. r4 | % 29
  e,4-. r4 b,4-. r4 | % 30
  a,4-.^\markup { \italic "rit." } r4 e,4-. r4 | % 31
  d,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \minor \tempo "Allegro" 4 = 92 \mark \default e,1--\mp | % 1
  d,1-- | % 2
  c1-- \breathe | % 3
  b,1-- | % 4
  e,1-- | % 5
  d,1-- \breathe | % 6
  c1-- | % 7
  b,1-- | % 8
  \break
  \mark \default e,4-. r4 b,4-. r4 | % 9
  d,4-. r4 a,4-. r4 | % 10
  c4-. r4 g,4-. r4 | % 11
  b,4-. r4 fis,4-. r4 | % 12
  e,4-.\< r4 b,4-. r4 | % 13
  d,4-. r4 a,4-. r4 | % 14
  c4-. r4 g,4-. r4 | % 15
  b,4-.\! r4 fis,4-. r4 | % 16
  \break
  \mark \default e,4--\mf g,4-- b,4-- fis,4-- | % 17
  d,4-- a,4-- a,4-- e,4-- | % 18
  c4-- e,4-- g,4-- c4-- \breathe | % 19
  b,4-- fis,4-- fis,4-- c4-- | % 20
  e,4--\< g,4-- b,4-- fis,4-- | % 21
  d,4-- a,4-- a,4-- e,4-- \breathe | % 22
  c4-- e,4-- g,4-- c4-- | % 23
  b,4--\! fis,4-- fis,4-- c4-- | % 24
  \break
  \mark \default e,2--\f b,2-- \breathe | % 25
  d,2-- a,2-- | % 26
  c2-- g,2-- | % 27
  b,2-- fis,2-- \breathe | % 28
  e,2--\> b,2-- | % 29
  a,2-- e,2-- | % 30
  b,2--^\markup { \italic "rit." } fis,2-- \breathe | % 31
  e,2--\!\mp b,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Rhumba" 4 = 114 \mark \default bes,4.--\mf f,8-. bes,4.-- c8-. | % 1
  bes,4.-- f,8-. bes,4-- c4-- | % 2
  f,4.-- c8-. f,4.-- g,8-. | % 3
  f,4.-- c8-. f,4-- g,4-- \breathe | % 4
  bes,4.-- f,8-. bes,4.-- c8-. | % 5
  bes,4.-- f,8-. bes,4-- c4-- | % 6
  a,4.-- c8-. a,4.-- bes,8-. | % 7
  bes,4.-- f,8-. bes,4-- c4-- \breathe | % 8
  \break
  \mark \default bes,4.--\mp f,8-. bes,4.-- c8-. | % 9
  d,4.-- a,8-. d,4-- ees,4-- | % 10
  ees,4.-- bes,8-. ees,4.-- f,8-. | % 11
  c4.-- g,8-. c4-- c4-- \breathe | % 12
  f,4.--\< c8-. f,4.-- g,8-. | % 13
  bes,4.-- d,8-. bes,4-- c4-- | % 14
  c4.-- g,8-. c4.-- c8-. | % 15
  f,4.--\! c8-. f,4-- g,4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default bes,4.--\mf f,8-. bes,4.-- c8-. | % 17
  bes,4.-- f,8-. bes,4-- c4-- | % 18
  f,4.-- c8-. f,4.-- g,8-. | % 19
  a,4.-- c8-. a,4-- bes,4-- \breathe | % 20
  bes,4.--\< f,8-. bes,4.-- c8-. | % 21
  bes,4.-- d,8-. bes,4-- c4-- | % 22
  c4.-- g,8-. c4.-- c8-. | % 23
  f,4.--\! c8-. f,4-- g,4-- \breathe | % 24
  \break
  \mark \default ees,4.--\f bes,8-. ees,4.-- f,8-. | % 25
  c4.-- g,8-. c4-- c4-- | % 26
  f,4.-- c8-. f,4.-- g,8-. | % 27
  bes,4.-- f,8-. bes,4-- c4-- \breathe | % 28
  ees,4.--\> bes,8-. ees,4.-- f,8-. | % 29
  c4.-- g,8-. c4-- c4-- | % 30
  a,4.--^\markup { \italic "rit." } c8-. a,4.-- bes,8-. | % 31
  bes,4.--\!\mp f,8-. bes,4-- c4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 87" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Driving rock" 4 = 112 \mark \default c8->\mf c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 1
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. | % 2
  d,8-> d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 3
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. \breathe | % 4
  c8-> c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 5
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 6
  b,8-> b,8-. b,8-. b,8-. b,8-> b,8-. d,8-. c8-. | % 7
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. \breathe | % 8
  \break
  \key g \major \mark \default d,8->\mp d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 9
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 10
  c8-> c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 11
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. \breathe | % 12
  g,8->\< g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 13
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 14
  c8-> c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 15
  g,8->\! g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. \breathe | % 16
  \break
  \key c \major \mark \default c8->\f c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 17
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. | % 18
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. f,8-. | % 19
  a,8-> a,8-. a,8-. a,8-. a,8-> e,8-. a,8-. b,8-. \breathe | % 20
  f,8->\< f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 21
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. | % 22
  d,8-> d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 23
  g,8->\! g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. \breathe | % 24
  \break
  \mark \default g,8->\ff g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 25
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 26
  f,8-> f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 27
  f,8-> f,8-. f,8-. f,8-. f,8-> a,8-. f,8-. g,8-. \breathe | % 28
  f,8->\> f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 29
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 30
  b,8->^\markup { \italic "rit." } b,8-. b,8-. b,8-. b,8-> b,8-. d,8-. c8-. | % 31
  c8->\!\mp c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Andante" 4 = 66 \mark \default g,1--\p | % 1
  c1-- | % 2
  a,1-- \breathe | % 3
  bes,1-- | % 4
  ees,1-- | % 5
  c1-- \breathe | % 6
  d,1-- | % 7
  d,1-- | % 8
  \break
  \mark \default g,4-.\mp r4 d,4-. r4 | % 9
  c4-. r4 g,4-. r4 | % 10
  a,4-. r4 c4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  c4-. r4 g,4-. r4 | % 14
  d,4-. r4 a,4-. r4 | % 15
  d,4-.\! r4 a,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default g,4--\mf bes,4-- d,4-- a,4-- | % 17
  c4-- g,4-- g,4-- c4-- | % 18
  a,4-- a,4-- c4-- bes,4-- \breathe | % 19
  bes,4-- f,4-- f,4-- c4-- | % 20
  ees,4--\< g,4-- bes,4-- f,4-- | % 21
  c4-- g,4-- g,4-- c4-- \breathe | % 22
  d,4-- fis,4-- a,4-- ees,4-- | % 23
  d,4--\! a,4-- a,4-- ees,4-- | % 24
  \break
  \mark \default g,2--\f \breathe d,2-- | % 25
  c2-- g,2-- | % 26
  f,2-- c2-- \breathe | % 27
  bes,2-- f,2-- | % 28
  ees,2--\> bes,2-- | % 29
  c2-- \breathe g,2-- | % 30
  d,2--^\markup { \italic "rit." } a,2-- | % 31
  g,2--\!\mp d,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \minor \tempo "Allegretto" 4 = 86 \mark \default b,1--\mp | % 1
  g,1-- | % 2
  g,1-- \breathe | % 3
  fis,1-- | % 4
  b,1-- | % 5
  g,1-- \breathe | % 6
  e,1-- | % 7
  fis,1-- | % 8
  \break
  \mark \default b,4-. r4 fis,4-. r4 | % 9
  g,4-. r4 d,4-. r4 | % 10
  g,4-. r4 b,4-. r4 | % 11
  fis,4-. r4 cis4-. r4 | % 12
  b,4-.\< r4 fis,4-. r4 | % 13
  g,4-. r4 d,4-. r4 | % 14
  e,4-. r4 b,4-. r4 | % 15
  fis,4-.\! r4 cis4-. r4 | % 16
  \break
  \mark \default b,4--\mf d,4-- fis,4-- cis4-- | % 17
  g,4-- d,4-- d,4-- a,4-- | % 18
  g,4-- g,4-- b,4-- a,4-- \breathe | % 19
  fis,4-- cis4-- cis4-- g,4-- | % 20
  b,4--\< d,4-- fis,4-- cis4-- | % 21
  g,4-- d,4-- d,4-- a,4-- \breathe | % 22
  e,4-- g,4-- b,4-- fis,4-- | % 23
  fis,4--\! cis4-- cis4-- g,4-- | % 24
  \break
  \mark \default b,2--\f fis,2-- \breathe | % 25
  g,2-- d,2-- | % 26
  g,2-- b,2-- | % 27
  fis,2-- cis2-- \breathe | % 28
  d,2--\> fis,2-- | % 29
  g,2-- b,2-- | % 30
  fis,2--^\markup { \italic "rit." } cis2-- \breathe | % 31
  b,2--\!\mp fis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 106 \mark \default ees,2--\mf bes,2-- | % 1
  aes,2-- ees,2-- | % 2
  f,2-- c2-- | % 3
  bes,2-- \breathe f,2-- | % 4
  ees,2-- bes,2-- | % 5
  f,2-- c2-- | % 6
  bes,2-- f,2-- \breathe | % 7
  ees,2-- bes,2-- | % 8
  \break
  \key bes \major \mark \default f,4-.\mp r4 c4-. r4 | % 9
  ees,4-. r4 bes,4-. r4 | % 10
  ees,4-. r4 bes,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  bes,4-.\< r4 f,4-. r4 | % 13
  ees,4-. r4 bes,4-. r4 | % 14
  ees,4-. r4 bes,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 114 \mark \default ees,2--\mf bes,2-- | % 17
  aes,2-- ees,2-- | % 18
  g,2-- d,2-- | % 19
  c2-- g,2-- \breathe | % 20
  aes,2--\< ees,2-- | % 21
  bes,2-- f,2-- | % 22
  f,2-- c2-- | % 23
  bes,2--\! f,2-- \breathe | % 24
  \break
  \mark \default bes,4--\f d,4-- f,4-- c4-- | % 25
  ees,4-- bes,4-- bes,4-- f,4-- | % 26
  aes,4-- c4-- ees,4-- bes,4-- | % 27
  aes,4-- c4-- c4-- bes,4-- \breathe | % 28
  aes,4--\> c4-- ees,4-- bes,4-- | % 29
  f,4-- c4-- c4-- g,4-- | % 30
  bes,4--^\markup { \italic "rit." } d,4-- f,4-- c4-- | % 31
  ees,4--\!\mp bes,4-- bes,4-- f,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 91" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key e \minor \tempo "Alla marcia" 4 = 106 \mark \default e,8-.\mf r8 b,8-. r8 | % 1
  e,8-. r8 b,8-. r8 | % 2
  c8-. r8 g,8-. r8 | % 3
  a,8-. r8 e,8-. r8 | % 4
  b,8-. r8 fis,8-. r8 | % 5
  e,8-. r8 b,8-. r8 | % 6
  dis,8-. r8 fis,8-. r8 | % 7
  e,8-. r8 b,8-. r8 | % 8
  \break
  \key g \major \mark \default d,8-.\f r8 a,8-. r8 | % 9
  g,8-. r8 d,8-. r8 | % 10
  c8-. r8 g,8-. r8 | % 11
  c8-. r8 g,8-. r8 | % 12
  g,8-.\< r8 d,8-. r8 | % 13
  c8-. r8 g,8-. r8 | % 14
  g,8-. r8 d,8-. r8 | % 15
  g,8-.\! r8 d,8-. r8 | % 16
  \break
  \key e \minor \mark \default e,8-. r8 b,8-. r8 | % 17
  g,8-. r8 d,8-. r8 | % 18
  d,8-. r8 a,8-. r8 | % 19
  g,8-. r8 d,8-. r8 | % 20
  c8-.\< r8 e,8-. r8 | % 21
  e,8-. r8 b,8-. r8 | % 22
  a,8-. r8 e,8-. r8 | % 23
  b,8-.\! r8 fis,8-. r8 | % 24
  \break
  \mark \default a,8-.\ff r8 e,8-. r8 | % 25
  c8-. r8 e,8-. r8 | % 26
  b,8-. r8 fis,8-. r8 | % 27
  e,8-. r8 b,8-. r8 | % 28
  c8-.\> r8 g,8-. r8 | % 29
  c8-. r8 e,8-. r8 | % 30
  b,8-.^\markup { \italic "rit." } r8 fis,8-. r8 | % 31
  e,8-.\!\mp r8 b,8-. r8 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Vivace" 4 = 110 \mark \default a,2--\mf e,2-- | % 1
  e,2-- b,2-- | % 2
  f,2-- c2-- | % 3
  d,2-- \breathe a,2-- | % 4
  a,2-- e,2-- | % 5
  e,2-- b,2-- | % 6
  gis,2-- b,2-- \breathe | % 7
  a,2-- e,2-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default e,4--\mp r2 | % 9
  e,4-- r2 | % 10
  d,4-- r2 | % 11
  d,4-- r2 | % 12
  c4--\< r2 | % 13
  c4-- r2 | % 14
  d,4-- r2 | % 15
  b,4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default a,2--\mf e,2-- | % 17
  e,2-- g,2-- | % 18
  g,2-- d,2-- | % 19
  e,2-- b,2-- \breathe | % 20
  a,2--\< e,2-- | % 21
  f,2-- c2-- | % 22
  d,2-- a,2-- | % 23
  e,2--\! b,2-- \breathe | % 24
  \break
  \mark \default d,4--\f f,4-- a,4-- e,4-- | % 25
  d,4-- a,4-- a,4-- e,4-- | % 26
  a,4-- c4-- e,4-- b,4-- | % 27
  e,4-- b,4-- b,4-- f,4-- \breathe | % 28
  f,4--\> a,4-- c4-- g,4-- | % 29
  d,4-- a,4-- a,4-- e,4-- | % 30
  e,4--^\markup { \italic "rit." } gis,4-- b,4-- f,4-- | % 31
  c4--\!\mp e,4-- e,4-- c4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Adagio" 4 = 62 \mark \default f,1--\p | % 1
  bes,1-- \breathe | % 2
  d,1-- | % 3
  c1-- \breathe | % 4
  f,1-- | % 5
  bes,1-- \breathe | % 6
  g,1-- | % 7
  c1-- \breathe | % 8
  \break
  \mark \default f,4-.\mp r4 c4-. r4 | % 9
  d,4-. r4 f,4-. r4 | % 10
  d,4-. r4 a,4-. r4 | % 11
  c4-. r4 g,4-. r4 | % 12
  f,4-.\< r4 c4-. r4 | % 13
  bes,4-. r4 f,4-. r4 | % 14
  bes,4-. r4 d,4-. r4 | % 15
  c4-.\! r4 g,4-. r4 | % 16
  \break
  \mark \default f,4--\mf a,4-- c4-- g,4-- | % 17
  d,4-- f,4-- f,4-- e,4-- \breathe | % 18
  d,4-- f,4-- a,4-- e,4-- | % 19
  c4-- g,4-- g,4-- c4-- \breathe | % 20
  f,4--\< a,4-- c4-- g,4-- | % 21
  bes,4-- f,4-- f,4-- c4-- \breathe | % 22
  bes,4-- bes,4-- d,4-- c4-- | % 23
  c4--\! g,4-- g,4-- c4-- \breathe | % 24
  \break
  \mark \default f,2--\f c2-- | % 25
  bes,2-- f,2-- \breathe | % 26
  d,2-- a,2-- | % 27
  c2-- g,2-- \breathe | % 28
  f,2--\> c2-- | % 29
  d,2-- f,2-- \breathe | % 30
  c2--^\markup { \italic "rit." } g,2-- | % 31
  f,2--\!\mp c2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Allegro maestoso" 2 = 50 \mark \default d,2.\f d,4 | % 1
  a,2 a,2 | % 2
  b,2. b,4 | % 3
  b,2 \breathe b,2 | % 4
  d,2. d,4 | % 5
  a,2 a,2 | % 6
  a,2. \breathe a,4 | % 7
  d,1 | % 8
  \break
  \key a \major \mark \default e,2--\mp b,2-- | % 9
  a,2-- e,2-- \breathe | % 10
  d,2-- a,2-- | % 11
  d,2-- fis,2-- | % 12
  e,2--\< b,2-- | % 13
  a,2-- \breathe cis2-- | % 14
  d,2-- a,2-- | % 15
  a,2--\! e,2-- | % 16
  \break
  \key d \major \tempo "Più mosso" 2 = 54 \mark \default d,4--\f fis,4-- a,4-- e,4-- \breathe | % 17
  a,4-- e,4-- e,4-- b,4-- | % 18
  a,4-- cis4-- e,4-- b,4-- | % 19
  a,4-- e,4-- e,4-- b,4-- | % 20
  d,4--\< fis,4-- a,4-- e,4-- \breathe | % 21
  d,4-- fis,4-- fis,4-- e,4-- | % 22
  e,4-- g,4-- b,4-- fis,4-- | % 23
  a,4--\! e,4-- e,4-- b,4-- | % 24
  \break
  \mark \default g,4-.\ff r4 d,4-. r4 | % 25
  g,4-. r4 d,4-. r4 | % 26
  fis,4-. r4 a,4-. r4 | % 27
  fis,4-. r4 cis4-. r4 | % 28
  g,4-.\> r4 d,4-. r4 | % 29
  e,4-. r4 b,4-. r4 | % 30
  a,4-.^\markup { \italic "rit." } r4 e,4-. r4 | % 31
  d,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Allegretto" 4 = 84 \mark \default e,1--\mp | % 1
  c1-- | % 2
  c1-- \breathe | % 3
  b,1-- | % 4
  e,1-- | % 5
  c1-- \breathe | % 6
  a,1-- | % 7
  b,1-- | % 8
  \break
  \mark \default e,4-. r4 b,4-. r4 | % 9
  c4-. r4 g,4-. r4 | % 10
  c4-. r4 e,4-. r4 | % 11
  b,4-. r4 fis,4-. r4 | % 12
  e,4-.\< r4 b,4-. r4 | % 13
  c4-. r4 g,4-. r4 | % 14
  a,4-. r4 e,4-. r4 | % 15
  b,4-.\! r4 fis,4-. r4 | % 16
  \break
  \mark \default e,4--\mf g,4-- b,4-- fis,4-- | % 17
  c4-- g,4-- g,4-- c4-- | % 18
  c4-- c4-- e,4-- c4-- \breathe | % 19
  b,4-- fis,4-- fis,4-- c4-- | % 20
  e,4--\< g,4-- b,4-- fis,4-- | % 21
  c4-- g,4-- g,4-- c4-- \breathe | % 22
  a,4-- c4-- e,4-- b,4-- | % 23
  b,4--\! fis,4-- fis,4-- c4-- | % 24
  \break
  \mark \default e,2--\f b,2-- \breathe | % 25
  c2-- g,2-- | % 26
  a,2-- e,2-- | % 27
  dis,2-- fis,2-- \breathe | % 28
  e,2--\> b,2-- | % 29
  a,2-- e,2-- | % 30
  dis,2--^\markup { \italic "rit." } fis,2-- \breathe | % 31
  e,2--\!\mp b,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \minor \tempo "Andante" 4 = 70 \mark \default a,1--\p | % 1
  f,1-- | % 2
  a,1-- \breathe | % 3
  a,1-- | % 4
  d,1-- | % 5
  a,1-- \breathe | % 6
  gis,1-- | % 7
  a,1-- | % 8
  \break
  \mark \default f,4-.\mp r4 c4-. r4 | % 9
  d,4-. r4 a,4-. r4 | % 10
  g,4-. r4 d,4-. r4 | % 11
  c4-. r4 g,4-. r4 | % 12
  d,4-.\< r4 a,4-. r4 | % 13
  gis,4-. r4 b,4-. r4 | % 14
  a,4-. r4 e,4-. r4 | % 15
  e,4-.\! r4 b,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default a,4--\f c4-- e,4-- b,4-- | % 17
  f,4-- c4-- c4-- g,4-- | % 18
  a,4-- c4-- e,4-- b,4-- \breathe | % 19
  a,4-- e,4-- e,4-- b,4-- | % 20
  d,4--\< f,4-- a,4-- e,4-- | % 21
  d,4-- a,4-- a,4-- e,4-- \breathe | % 22
  d,4-- f,4-- a,4-- e,4-- | % 23
  e,4--\! b,4-- b,4-- f,4-- | % 24
  \break
  \mark \default e,2.\mf \breathe e,4 | % 25
  e,4 e,4 e,2 | % 26
  a,2. a,4 | % 27
  f,4 f,4 f,2 \breathe | % 28
  d,2.\> d,4 | % 29
  d,2. d,4 | % 30
  e,2.^\markup { \italic "rit." } \breathe e,4 | % 31
  c1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 97" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Bossa nova" 4 = 108 \mark \default f,4.--\mf c8-. f,4.-- g,8-. | % 1
  f,4.-- c8-. f,4-- g,4-- | % 2
  f,4.-- c8-. f,4.-- g,8-. | % 3
  c4.-- g,8-. c4-- c4-- \breathe | % 4
  f,4.-- c8-. f,4.-- g,8-. | % 5
  f,4.-- c8-. f,4-- g,4-- | % 6
  e,4.-- g,8-. e,4.-- f,8-. | % 7
  f,4.-- c8-. f,4-- g,4-- \breathe | % 8
  \break
  \key c \major \mark \default c4.--\mp g,8-. c4.-- c8-. | % 9
  a,4.-- e,8-. a,4-- b,4-- | % 10
  d,4.-- a,8-. d,4.-- e,8-. | % 11
  g,4.-- d,8-. g,4-- a,4-- \breathe | % 12
  c4.--\< g,8-. c4.-- c8-. | % 13
  d,4.-- a,8-. d,4-- e,4-- | % 14
  f,4.-- c8-. f,4.-- g,8-. | % 15
  c4.--\! g,8-. c4-- c4-- \breathe | % 16
  \break
  \key f \major \mark \default f,4.--\mf c8-. f,4.-- g,8-. | % 17
  f,4.-- c8-. f,4-- g,4-- | % 18
  f,4.-- c8-. f,4.-- g,8-. | % 19
  f,4.-- c8-. f,4-- g,4-- \breathe | % 20
  c4.--\< e,8-. c4.-- c8-. | % 21
  c4.-- e,8-. c4-- c4-- | % 22
  g,4.-- d,8-. g,4.-- a,8-. | % 23
  c4.--\! g,8-. c4-- c4-- \breathe | % 24
  \break
  \mark \default f,4.--\f c8-. f,4.-- g,8-. | % 25
  bes,4.-- f,8-. bes,4-- c4-- | % 26
  g,4.-- d,8-. g,4.-- a,8-. | % 27
  c4.-- g,8-. c4-- c4-- \breathe | % 28
  d,4.--\> a,8-. d,4.-- e,8-. | % 29
  g,4.-- d,8-. g,4-- a,4-- | % 30
  e,4.--^\markup { \italic "rit." } g,8-. e,4.-- f,8-. | % 31
  f,4.--\!\mp c8-. f,4-- g,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \major \tempo "Moderato" 4 = 60 \mark \default d,2.--\p | % 1
  a,2.-- | % 2
  b,2.-- \breathe | % 3
  fis,2.-- | % 4
  g,2.-- | % 5
  d,2.-- \breathe | % 6
  g,2.-- | % 7
  a,2.-- | % 8
  \break
  \mark \default d,4--\mp fis,4-- a,4-- \breathe | % 9
  a,4-- e,4-- e,4-- | % 10
  b,4-- d,4-- fis,4-- | % 11
  fis,4-- cis4-- cis4-- \breathe | % 12
  b,4--\< b,4-- d,4-- | % 13
  d,4-- a,4-- a,4-- | % 14
  g,4-- b,4-- d,4-- \breathe | % 15
  a,4--\! e,4-- e,4-- | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default d,4--\mf fis,4-- a,4-- | % 17
  a,4-- e,4-- e,4-- \breathe | % 18
  b,4-- d,4-- fis,4-- | % 19
  fis,4-- cis4-- cis4-- | % 20
  b,4--\< b,4-- d,4-- \breathe | % 21
  d,4-- a,4-- a,4-- | % 22
  g,4-- b,4-- d,4-- | % 23
  a,4--\! e,4-- e,4-- \breathe | % 24
  \break
  \mark \default d,4--\f fis,4-- a,4-- | % 25
  a,4-- e,4-- e,4-- | % 26
  b,4-- d,4-- fis,4-- \breathe | % 27
  a,4-- cis4-- cis4-- | % 28
  g,4--\> b,4-- d,4-- | % 29
  d,4-- a,4-- a,4-- \breathe | % 30
  a,4--^\markup { \italic "rit." } cis4-- e,4-- | % 31
  d,4--\!\mp a,4-- a,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Bassoon 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Moderato" 4 = 88 \mark \default e,1--\mp | % 1
  c1-- | % 2
  a,1-- \breathe | % 3
  b,1-- | % 4
  e,1-- | % 5
  c1-- \breathe | % 6
  a,1-- | % 7
  b,1-- | % 8
  \break
  \mark \default e,4-. r4 b,4-. r4 | % 9
  c4-. r4 g,4-. r4 | % 10
  a,4-. r4 e,4-. r4 | % 11
  b,4-. r4 fis,4-. r4 | % 12
  e,4-.\< r4 b,4-. r4 | % 13
  c4-. r4 g,4-. r4 | % 14
  a,4-. r4 e,4-. r4 | % 15
  b,4-.\! r4 fis,4-. r4 | % 16
  \break
  \mark \default e,4--\mf g,4-- b,4-- fis,4-- | % 17
  c4-- g,4-- g,4-- c4-- | % 18
  a,4-- c4-- e,4-- b,4-- \breathe | % 19
  b,4-- fis,4-- fis,4-- c4-- | % 20
  e,4--\< g,4-- b,4-- fis,4-- | % 21
  c4-- g,4-- g,4-- c4-- \breathe | % 22
  a,4-- c4-- e,4-- b,4-- | % 23
  b,4--\! fis,4-- fis,4-- c4-- | % 24
  \break
  \mark \default e,2--\f b,2-- \breathe | % 25
  c2-- g,2-- | % 26
  c2-- e,2-- | % 27
  b,2-- fis,2-- \breathe | % 28
  e,2--\> b,2-- | % 29
  a,2-- e,2-- | % 30
  b,2--^\markup { \italic "rit." } fis,2-- \breathe | % 31
  e,2--\!\mp b,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key a \minor \tempo "Alla marcia" 4 = 116 \mark \default a,8-.\mf r8 e,8-. r8 | % 1
  a,8-. r8 e,8-. r8 | % 2
  d,8-. r8 a,8-. r8 | % 3
  d,8-. r8 a,8-. r8 | % 4
  a,8-. r8 e,8-. r8 | % 5
  a,8-. r8 e,8-. r8 | % 6
  gis,8-. r8 b,8-. r8 | % 7
  a,8-. r8 e,8-. r8 | % 8
  \break
  \key c \major \mark \default g,8-.\f r8 d,8-. r8 | % 9
  c8-. r8 g,8-. r8 | % 10
  f,8-. r8 c8-. r8 | % 11
  f,8-. r8 c8-. r8 | % 12
  c8-.\< r8 g,8-. r8 | % 13
  f,8-. r8 c8-. r8 | % 14
  f,8-. r8 c8-. r8 | % 15
  c8-.\! r8 g,8-. r8 | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 125 \mark \default a,8-. r8 e,8-. r8 | % 17
  a,8-. r8 e,8-. r8 | % 18
  e,8-. r8 g,8-. r8 | % 19
  c8-. r8 g,8-. r8 | % 20
  g,8-.\< r8 d,8-. r8 | % 21
  g,8-. r8 d,8-. r8 | % 22
  d,8-. r8 a,8-. r8 | % 23
  e,8-.\! r8 b,8-. r8 | % 24
  \break
  \mark \default g,8-.\ff r8 d,8-. r8 | % 25
  g,8-. r8 d,8-. r8 | % 26
  c8-. r8 g,8-. r8 | % 27
  a,8-. r8 e,8-. r8 | % 28
  f,8-.\> r8 c8-. r8 | % 29
  b,8-. r8 d,8-. r8 | % 30
  e,8-.^\markup { \italic "rit." } r8 b,8-. r8 | % 31
  a,8-.\!\mp r8 e,8-. r8 | % 32
 \bar "|." } }
 } }

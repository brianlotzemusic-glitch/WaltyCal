\version "2.24.3"
#(set-global-staff-size 15.5)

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

\bookpart { \header { title = "No. 1" instrument = \markup { Bassoon 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 66 \mark \default bes,1--\p | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Adagio" 4 = 58 \mark \default ees,1--\p | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Bassoon 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default f,1--\mp | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef bass \compressMMRests \time 2/2 \key bes \major \tempo "March" 2 = 54 \mark \default bes,4-.\mf r4 f,4-. r4 | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Bassoon 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default f,1--\p | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Allegretto" 4 = 104 \mark \default ees,2--\mf bes,2-- | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Bassoon 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Lento" 4 = 54 \mark \default f,1--\pp | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Open with a big, proud brass sound, answer softly in the woodwinds, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests \time 2/2 \key ees \major \tempo "Maestoso" 2 = 50 \mark \default ees4\f ees4 ees2 | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Bassoon 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef bass \compressMMRests \time 2/2 \key bes \major \tempo "Allegro" 2 = 58 \mark \default bes,1--\mf | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default f,4--\mf a,4-- a,4-- g,4-- | % 1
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
 \bar "|." }
 } }

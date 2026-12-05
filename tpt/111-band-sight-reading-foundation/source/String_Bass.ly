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

\bookpart {  \header { title = "No. 1" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Andante" 4 = 66 \mark \default bes1--\p | % 1
  ees1-- \breathe | % 2
  ees1-- | % 3
  bes1-- \breathe | % 4
  bes1-- | % 5
  ees1-- \breathe | % 6
  a1-- | % 7
  bes1-- \breathe | % 8
  \break
  \mark \default d4-.\mp r4 a4-. r4 | % 9
  ees4-. r4 bes4-. r4 | % 10
  ees4-. r4 bes4-. r4 | % 11
  bes4-. r4 f4-. r4 | % 12
  bes4-.\< r4 f4-. r4 | % 13
  ees4-. r4 bes4-. r4 | % 14
  ees4-. r4 g4-. r4 | % 15
  f4-.\! r4 a4-. r4 | % 16
  \break
  \mark \default bes4--\f d4-- f4-- bes4-- | % 17
  ees4-- bes4-- bes4-- f4-- \breathe | % 18
  d4-- f4-- a4-- ees4-- | % 19
  g4-- d4-- d4-- a4-- \breathe | % 20
  ees4--\< g4-- bes4-- f4-- | % 21
  f4-- a4-- a4-- g4-- \breathe | % 22
  ees4-- ees4-- g4-- f4-- | % 23
  f4--\! a4-- a4-- g4-- \breathe | % 24
  \break
  \mark \default bes2\mf bes2 | % 25
  bes1 \breathe | % 26
  ees2 ees2 | % 27
  f1 \breathe | % 28
  bes4\> bes4 bes2 | % 29
  ees4 ees4 ees2 \breathe | % 30
  a2^\markup { \italic "rit." } a2 | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 58 \mark \default ees1--\p | % 1
  bes1-- \breathe | % 2
  ees1-- | % 3
  g1-- \breathe | % 4
  aes1-- | % 5
  ees1-- \breathe | % 6
  aes1-- | % 7
  bes1-- \breathe | % 8
  \break
  \mark \default ees4-.\mp r4 bes4-. r4 | % 9
  bes4-. r4 f4-. r4 | % 10
  ees4-. r4 g4-. r4 | % 11
  bes4-. r4 d4-. r4 | % 12
  aes4-.\< r4 ees4-. r4 | % 13
  ees4-. r4 bes4-. r4 | % 14
  aes4-. r4 ees4-. r4 | % 15
  bes4-.\! r4 f4-. r4 | % 16
  \break
  \mark \default ees4--\mf g4-- bes4-- f4-- | % 17
  bes4-- f4-- f4-- bes4-- \breathe | % 18
  ees4-- ees4-- g4-- f4-- | % 19
  bes4-- d4-- d4-- bes4-- \breathe | % 20
  aes4--\< ees4-- ees4-- bes4-- | % 21
  ees4-- bes4-- bes4-- f4-- \breathe | % 22
  aes4-- ees4-- ees4-- bes4-- | % 23
  bes4--\! f4-- f4-- bes4-- \breathe | % 24
  \break
  \mark \default ees2--\f bes2-- | % 25
  bes2-- \breathe f2-- | % 26
  ees2-- g2-- \breathe | % 27
  bes2-- d2-- | % 28
  aes2--\> \breathe ees2-- | % 29
  ees2-- bes2-- \breathe | % 30
  d2--^\markup { \italic "rit." } f2-- | % 31
  ees2--\!\mp \breathe bes2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default f1--\mp | % 1
  d1-- | % 2
  bes1-- \breathe | % 3
  e1-- | % 4
  a1-- | % 5
  d1-- \breathe | % 6
  bes1-- | % 7
  e1-- | % 8
  \break
  \mark \default f4-. r4 a4-. r4 | % 9
  d4-. r4 a4-. r4 | % 10
  bes4-. r4 f4-. r4 | % 11
  e4-. r4 g4-. r4 | % 12
  a4-.\< r4 a4-. r4 | % 13
  d4-. r4 a4-. r4 | % 14
  bes4-. r4 f4-. r4 | % 15
  e4-.\! r4 g4-. r4 | % 16
  \break
  \mark \default f4--\mf a4-- a4-- g4-- | % 17
  d4-- a4-- a4-- e4-- | % 18
  bes4-- d4-- f4-- bes4-- \breathe | % 19
  e4-- g4-- g4-- f4-- | % 20
  a4--\< a4-- a4-- bes4-- | % 21
  d4-- a4-- a4-- e4-- \breathe | % 22
  bes4-- d4-- f4-- bes4-- | % 23
  e4--\! g4-- g4-- f4-- | % 24
  \break
  \mark \default f2--\f \breathe a2-- | % 25
  d2-- a2-- | % 26
  bes2-- f2-- \breathe | % 27
  e2-- g2-- | % 28
  a2--\> a2-- | % 29
  bes2-- \breathe f2-- | % 30
  e2--^\markup { \italic "rit." } g2-- | % 31
  f2--\!\mp a2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "March" 2 = 54 \mark \default bes4-.\mf r4 f4-. r4 | % 1
  bes4-. r4 f4-. r4 | % 2
  f4-. r4 a4-. r4 | % 3
  f4-. r4 a4-. r4 | % 4
  bes4-. r4 f4-. r4 | % 5
  bes4-. r4 f4-. r4 | % 6
  a4-. r4 a4-. r4 | % 7
  bes4-. r4 f4-. r4 | % 8
  \break
  \mark \default bes4-.\f r4 f4-. r4 | % 9
  bes4-. r4 f4-. r4 | % 10
  f4-. r4 a4-. r4 | % 11
  f4-. r4 a4-. r4 | % 12
  bes4-.\< r4 f4-. r4 | % 13
  ees4-. r4 bes4-. r4 | % 14
  ees4-. r4 g4-. r4 | % 15
  f4-.\! r4 a4-. r4 | % 16
  \break
  \mark \default bes4-. r4 f4-. r4 | % 17
  bes4-. r4 f4-. r4 | % 18
  d4-. r4 a4-. r4 | % 19
  d4-. r4 a4-. r4 | % 20
  g4-.\< r4 d4-. r4 | % 21
  ees4-. r4 bes4-. r4 | % 22
  ees4-. r4 g4-. r4 | % 23
  f4-.\! r4 a4-. r4 | % 24
  \break
  \mark \default bes4-.\ff r4 f4-. r4 | % 25
  bes4-. r4 f4-. r4 | % 26
  ees4-. r4 g4-. r4 | % 27
  ees4-. r4 bes4-. r4 | % 28
  ees4-.\> r4 bes4-. r4 | % 29
  ees4-. r4 g4-. r4 | % 30
  a4-.^\markup { \italic "rit." } r4 a4-. r4 | % 31
  bes4-.\!\mp r4 f4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default f1--\p | % 1
  e1-- \breathe | % 2
  d1-- | % 3
  a1-- \breathe | % 4
  bes1-- | % 5
  f1-- \breathe | % 6
  bes1-- | % 7
  e1-- \breathe | % 8
  \break
  \mark \default a4-.\mp r4 a4-. r4 | % 9
  e4-. r4 g4-. r4 | % 10
  d4-. r4 a4-. r4 | % 11
  a4-. r4 e4-. r4 | % 12
  d4-.\< r4 f4-. r4 | % 13
  f4-. r4 a4-. r4 | % 14
  bes4-. r4 f4-. r4 | % 15
  e4-.\! r4 g4-. r4 | % 16
  \break
  \mark \default a4--\f a4-- a4-- bes4-- | % 17
  e4-- g4-- g4-- f4-- \breathe | % 18
  d4-- f4-- a4-- e4-- | % 19
  a4-- e4-- e4-- bes4-- \breathe | % 20
  d4--\< d4-- f4-- e4-- | % 21
  f4-- a4-- a4-- g4-- \breathe | % 22
  bes4-- d4-- f4-- bes4-- | % 23
  e4--\! g4-- g4-- f4-- \breathe | % 24
  \break
  \mark \default f2--\mf a2-- | % 25
  e2-- g2-- \breathe | % 26
  d2-- a2-- | % 27
  a2-- e2-- \breathe | % 28
  bes2--\> f2-- | % 29
  a2-- a2-- \breathe | % 30
  e2--^\markup { \italic "rit." } g2-- | % 31
  a2--\!\mp a2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 104 \mark \default ees2--\mf bes2-- | % 1
  ees2-- g2-- | % 2
  aes2-- aes2-- \breathe | % 3
  bes2-- f2-- | % 4
  ees2-- bes2-- | % 5
  ees2-- bes2-- \breathe | % 6
  d2-- f2-- | % 7
  ees2-- bes2-- | % 8
  \break
  \mark \default ees4-.\mp r4 g4-. r4 | % 9
  g4-. r4 d4-. r4 | % 10
  f4-. r4 aes4-. r4 | % 11
  f4-. r4 aes4-. r4 | % 12
  bes4-.\< r4 d4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  ees4-. r4 bes4-. r4 | % 15
  bes4-.\! r4 f4-. r4 | % 16
  \break
  \mark \default ees2--\mf bes2-- | % 17
  ees2-- bes2-- | % 18
  d2-- f2-- \breathe | % 19
  ees2-- bes2-- | % 20
  ees2--\< g2-- | % 21
  aes2-- ees2-- \breathe | % 22
  f2-- aes2-- | % 23
  bes2--\! f2-- | % 24
  \break
  \mark \default ees4--\f g4-- bes4-- f4-- \breathe | % 25
  ees4-- g4-- g4-- f4-- | % 26
  f4-- aes4-- aes4-- g4-- | % 27
  bes4-- f4-- f4-- bes4-- \breathe | % 28
  ees4--\> ees4-- g4-- f4-- | % 29
  f4-- aes4-- aes4-- g4-- | % 30
  d4--^\markup { \italic "rit." } d4-- f4-- ees4-- \breathe | % 31
  ees4--\!\mp bes4-- bes4-- f4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Lento" 4 = 54 \mark \default f1--\pp | % 1
  f1-- \breathe | % 2
  f1-- | % 3
  e1-- \breathe | % 4
  f1-- | % 5
  f1-- \breathe | % 6
  e1-- | % 7
  f1-- \breathe | % 8
  \break
  \mark \default f1--\p | % 9
  d1-- \breathe | % 10
  g1-- | % 11
  e1-- \breathe | % 12
  f1--\< | % 13
  g1-- \breathe | % 14
  f1-- | % 15
  e1--\! \breathe | % 16
  \break
  \mark \default f4-.\mp r4 a4-. r4 | % 17
  f4-. r4 a4-. r4 | % 18
  f4-. r4 a4-. r4 | % 19
  f4-. r4 a4-. r4 | % 20
  bes4-.\< r4 f4-. r4 | % 21
  bes4-. r4 f4-. r4 | % 22
  g4-. r4 d4-. r4 | % 23
  e4-.\! r4 g4-. r4 | % 24
  \break
  \mark \default f1--\p | % 25
  bes1-- \breathe | % 26
  g1-- | % 27
  a1-- \breathe | % 28
  g1--\> | % 29
  g1-- \breathe | % 30
  e1--^\markup { \italic "rit." } | % 31
  f1--\!\mp | % 32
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
  \mark \default ees2--\mp \breathe bes2-- | % 9
  ees2-- bes2-- | % 10
  bes2-- f2-- \breathe | % 11
  bes2-- f2-- | % 12
  ees2--\< bes2-- | % 13
  aes2-- \breathe ees2-- | % 14
  f2-- aes2-- | % 15
  bes2--\! f2-- \breathe | % 16
  \break
  \mark \default ees4--\f g4-- bes4-- f4-- | % 17
  ees4-- bes4-- bes4-- f4-- | % 18
  bes4-- d4-- f4-- bes4-- \breathe | % 19
  ees4-- bes4-- bes4-- f4-- | % 20
  ees4--\< ees4-- g4-- f4-- | % 21
  aes4-- ees4-- ees4-- bes4-- \breathe | % 22
  f4-- aes4-- aes4-- g4-- | % 23
  bes4--\! f4-- f4-- bes4-- | % 24
  \break
  \mark \default ees4-.\ff r4 bes4-. r4 | % 25
  ees4-. r4 bes4-. r4 | % 26
  aes4-. r4 aes4-. r4 | % 27
  aes4-. r4 ees4-. r4 | % 28
  aes4-.\> r4 ees4-. r4 | % 29
  f4-. r4 aes4-. r4 | % 30
  d4-.^\markup { \italic "rit." } r4 f4-. r4 | % 31
  ees4-.\!\mp r4 bes4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro" 2 = 58 \mark \default bes1--\mf | % 1
  f1-- | % 2
  g1-- \breathe | % 3
  f1-- | % 4
  bes1-- | % 5
  f1-- \breathe | % 6
  ees1-- | % 7
  f1-- | % 8
  \break
  \mark \default bes4-. r4 f4-. r4 | % 9
  f4-. r4 a4-. r4 | % 10
  g4-. r4 bes4-. r4 | % 11
  f4-. r4 a4-. r4 | % 12
  bes4-.\< r4 f4-. r4 | % 13
  f4-. r4 a4-. r4 | % 14
  ees4-. r4 bes4-. r4 | % 15
  f4-.\! r4 a4-. r4 | % 16
  \break
  \mark \default bes4--\f d4-- f4-- bes4-- | % 17
  f4-- a4-- a4-- g4-- | % 18
  g4-- g4-- bes4-- a4-- \breathe | % 19
  f4-- a4-- a4-- g4-- | % 20
  bes4--\< d4-- f4-- bes4-- | % 21
  f4-- a4-- a4-- g4-- \breathe | % 22
  ees4-- g4-- bes4-- f4-- | % 23
  f4--\! a4-- a4-- g4-- | % 24
  \break
  \mark \default bes2--\ff f2-- \breathe | % 25
  f2-- a2-- | % 26
  g2-- bes2-- | % 27
  f2-- a2-- \breathe | % 28
  bes2--\> f2-- | % 29
  ees2-- bes2-- | % 30
  f2--^\markup { \italic "rit." } a2-- \breathe | % 31
  bes2--\!\mp f2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default f4--\mf a4-- a4-- g4-- | % 1
  d4-- a4-- a4-- e4-- | % 2
  a4-- e4-- e4-- bes4-- \breathe | % 3
  e4-- g4-- g4-- f4-- | % 4
  f4-- a4-- a4-- g4-- | % 5
  f4-- a4-- a4-- g4-- \breathe | % 6
  e4-- e4-- g4-- f4-- | % 7
  f4-- a4-- a4-- g4-- | % 8
  \break
  \mark \default bes2--\mp \breathe f2-- | % 9
  bes2-- d2-- | % 10
  e2-- g2-- \breathe | % 11
  f2-- a2-- | % 12
  d2--\< f2-- | % 13
  e2-- \breathe g2-- | % 14
  f2-- a2-- | % 15
  e2--\! g2-- \breathe | % 16
  \break
  \mark \default f4-.\f r4 a4-. r4 | % 17
  f4-. r4 a4-. r4 | % 18
  d4-. r4 a4-. r4 | % 19
  a4-. r4 e4-. r4 | % 20
  bes4-.\< r4 f4-. r4 | % 21
  bes4-. r4 f4-. r4 | % 22
  g4-. r4 d4-. r4 | % 23
  e4-.\! r4 g4-. r4 | % 24
  \break
  \mark \default f2\ff f2 | % 25
  d1 | % 26
  a2 \breathe a2 | % 27
  a1 | % 28
  bes4\> bes4 bes2 \breathe | % 29
  g4 g4 g2 | % 30
  e2^\markup { \italic "rit." } e2 | % 31
  f1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 11" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 64 \mark \default ees1--\p | % 1
  g1-- \breathe | % 2
  aes1-- | % 3
  aes1-- \breathe | % 4
  g1-- | % 5
  g1-- \breathe | % 6
  g1-- | % 7
  ees1-- \breathe | % 8
  \break
  \mark \default ees4-.\mp r4 g4-. r4 | % 9
  aes4-. r4 ees4-. r4 | % 10
  d4-. r4 f4-. r4 | % 11
  bes4-. r4 f4-. r4 | % 12
  ees4-.\< r4 bes4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  f4-. r4 aes4-. r4 | % 15
  g4-.\! r4 d4-. r4 | % 16
  \break
  \mark \default g4--\f d4-- d4-- aes4-- | % 17
  g4-- d4-- d4-- aes4-- \breathe | % 18
  g4-- d4-- d4-- aes4-- | % 19
  g4-- d4-- d4-- aes4-- \breathe | % 20
  ees4--\< ees4-- g4-- f4-- | % 21
  aes4-- ees4-- ees4-- bes4-- \breathe | % 22
  f4-- aes4-- aes4-- g4-- | % 23
  g4--\! d4-- d4-- aes4-- \breathe | % 24
  \break
  \mark \default ees1\mf | % 25
  ees2 ees2 \breathe | % 26
  f1 | % 27
  f2 f2 \breathe | % 28
  aes2\> aes4 aes4 | % 29
  aes2 aes4 aes4 \breathe | % 30
  g2.^\markup { \italic "rit." } g4 | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Waltz" 4 = 116 \mark \default ees4--\mp r2 | % 1
  aes4-- r2 | % 2
  aes4-- r2 | % 3
  bes4-- r2 | % 4
  ees4-- r2 | % 5
  aes4-- r2 | % 6
  d4-- r2 | % 7
  bes4-- r2 | % 8
  \break
  \mark \default ees4--\mf r2 | % 9
  aes4-- r2 | % 10
  bes4-- r2 | % 11
  bes4-- r2 | % 12
  ees4--\< r2 | % 13
  ees4-- r2 | % 14
  f4-- r2 | % 15
  f4--\! r2 | % 16
  \break
  \mark \default ees4--\f r2 | % 17
  f4-- r2 | % 18
  g4-- r2 | % 19
  ees4-- r2 | % 20
  g4--\< r2 | % 21
  ees4-- r2 | % 22
  f4-- r2 | % 23
  f4--\! r2 | % 24
  \break
  \mark \default bes4\mf bes2 | % 25
  ees4 ees2 | % 26
  ees4 ees2 | % 27
  f4 f2 \breathe | % 28
  aes4\> aes2 | % 29
  f4 f2 | % 30
  bes2^\markup { \italic "rit." } bes4 | % 31
  g2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Andante" 4 = 74 \mark \default ees1--\p | % 1
  aes1-- \breathe | % 2
  aes1-- | % 3
  g1-- \breathe | % 4
  ees1-- | % 5
  aes1-- \breathe | % 6
  aes1-- | % 7
  g1-- \breathe | % 8
  \break
  \mark \default ees4-.\mp r4 g4-. r4 | % 9
  aes4-. r4 ees4-. r4 | % 10
  aes4-. r4 aes4-. r4 | % 11
  g4-. r4 d4-. r4 | % 12
  ees4-.\< r4 g4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  aes4-. r4 aes4-. r4 | % 15
  g4-.\! r4 d4-. r4 | % 16
  \break
  \mark \default ees4--\mf ees4-- g4-- f4-- | % 17
  aes4-- ees4-- ees4-- bes4-- \breathe | % 18
  aes4-- aes4-- aes4-- bes4-- | % 19
  g4-- d4-- d4-- aes4-- \breathe | % 20
  ees4--\< ees4-- g4-- f4-- | % 21
  aes4-- ees4-- ees4-- bes4-- \breathe | % 22
  aes4-- aes4-- aes4-- bes4-- | % 23
  g4--\! d4-- d4-- aes4-- \breathe | % 24
  \break
  \mark \default ees2--\f g2-- | % 25
  aes2-- ees2-- \breathe | % 26
  f2-- aes2-- | % 27
  g2-- d2-- \breathe | % 28
  ees2--\> g2-- | % 29
  aes2-- ees2-- \breathe | % 30
  g2--^\markup { \italic "rit." } d2-- | % 31
  ees2--\!\mp g2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Vivace" 4 = 108 \mark \default ees2--\mf bes2-- | % 1
  bes2-- f2-- | % 2
  ees2-- bes2-- \breathe | % 3
  bes2-- f2-- | % 4
  ees2-- bes2-- | % 5
  ees2-- bes2-- \breathe | % 6
  d2-- f2-- | % 7
  ees2-- bes2-- | % 8
  \break
  \mark \default ees4-.\mp r4 bes4-. r4 | % 9
  ees4-. r4 g4-. r4 | % 10
  aes4-. r4 aes4-. r4 | % 11
  bes4-. r4 f4-. r4 | % 12
  ees4-.\< r4 bes4-. r4 | % 13
  f4-. r4 aes4-. r4 | % 14
  f4-. r4 aes4-. r4 | % 15
  bes4-.\! r4 f4-. r4 | % 16
  \break
  \mark \default ees2--\mf bes2-- | % 17
  bes2-- f2-- | % 18
  ees2-- bes2-- \breathe | % 19
  bes2-- d2-- | % 20
  aes2--\< ees2-- | % 21
  aes2-- ees2-- \breathe | % 22
  aes2-- aes2-- | % 23
  bes2--\! f2-- | % 24
  \break
  \mark \default ees4--\f g4-- bes4-- f4-- \breathe | % 25
  ees4-- g4-- g4-- f4-- | % 26
  aes4-- aes4-- aes4-- bes4-- | % 27
  bes4-- f4-- f4-- bes4-- \breathe | % 28
  ees4--\> ees4-- g4-- f4-- | % 29
  f4-- aes4-- aes4-- g4-- | % 30
  d4--^\markup { \italic "rit." } d4-- f4-- ees4-- \breathe | % 31
  ees4--\!\mp bes4-- bes4-- f4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 82 \mark \default ees1--\mp | % 1
  aes1-- | % 2
  f1-- \breathe | % 3
  g1-- | % 4
  ees1-- | % 5
  aes1-- \breathe | % 6
  aes1-- | % 7
  g1-- | % 8
  \break
  \mark \default ees4-. r4 g4-. r4 | % 9
  aes4-. r4 ees4-. r4 | % 10
  f4-. r4 aes4-. r4 | % 11
  g4-. r4 d4-. r4 | % 12
  ees4-.\< r4 g4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  aes4-. r4 aes4-. r4 | % 15
  g4-.\! r4 d4-. r4 | % 16
  \break
  \mark \default ees4--\mf ees4-- g4-- f4-- | % 17
  aes4-- ees4-- ees4-- bes4-- | % 18
  f4-- aes4-- aes4-- g4-- \breathe | % 19
  g4-- d4-- d4-- aes4-- | % 20
  ees4--\< ees4-- g4-- f4-- | % 21
  aes4-- ees4-- ees4-- bes4-- \breathe | % 22
  aes4-- aes4-- aes4-- bes4-- | % 23
  g4--\! d4-- d4-- aes4-- | % 24
  \break
  \mark \default ees2--\f \breathe g2-- | % 25
  aes2-- ees2-- | % 26
  f2-- aes2-- \breathe | % 27
  g2-- d2-- | % 28
  ees2--\> g2-- | % 29
  aes2-- \breathe aes2-- | % 30
  g2--^\markup { \italic "rit." } d2-- | % 31
  ees2--\!\mp g2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Andante" 4 = 92 \mark \default ees4-.\mf r4 bes4-. r4 | % 1
  aes4-. r4 ees4-. r4 | % 2
  f4-. r4 aes4-. r4 | % 3
  bes4-. r4 f4-. r4 | % 4
  ees4-. r4 bes4-. r4 | % 5
  aes4-. r4 ees4-. r4 | % 6
  bes4-. r4 f4-. r4 | % 7
  g4-. r4 bes4-. r4 | % 8
  \break
  \mark \default ees2--\mp bes2-- | % 9
  f2-- aes2-- | % 10
  aes2-- \breathe ees2-- | % 11
  ees2-- bes2-- | % 12
  ees2--\< bes2-- \breathe | % 13
  aes2-- ees2-- | % 14
  ees2-- bes2-- | % 15
  bes2--\! \breathe f2-- | % 16
  \break
  \mark \default ees4--\mf g4-- bes4-- f4-- | % 17
  aes4-- ees4-- ees4-- bes4-- \breathe | % 18
  bes4-- d4-- f4-- bes4-- | % 19
  ees4-- bes4-- bes4-- f4-- | % 20
  bes4--\< d4-- f4-- bes4-- \breathe | % 21
  ees4-- bes4-- bes4-- f4-- | % 22
  f4-- aes4-- aes4-- g4-- | % 23
  bes4--\! f4-- f4-- bes4-- \breathe | % 24
  \break
  \mark \default ees1--\f | % 25
  ees1-- | % 26
  aes1-- \breathe | % 27
  f1-- | % 28
  aes1--\> | % 29
  f1-- \breathe | % 30
  bes1--^\markup { \italic "rit." } | % 31
  g1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 17" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 66 \mark \default ees1--\p | % 1
  ees1-- \breathe | % 2
  f1-- | % 3
  f1-- \breathe | % 4
  ees1-- | % 5
  ees1-- \breathe | % 6
  g1-- | % 7
  ees1-- \breathe | % 8
  \break
  \mark \default aes4-.\mp r4 ees4-. r4 | % 9
  aes4-. r4 aes4-. r4 | % 10
  g4-. r4 d4-. r4 | % 11
  g4-. r4 d4-. r4 | % 12
  ees4-.\< r4 g4-. r4 | % 13
  aes4-. r4 aes4-. r4 | % 14
  f4-. r4 aes4-. r4 | % 15
  g4-.\! r4 d4-. r4 | % 16
  \break
  \mark \default ees4--\f ees4-- g4-- f4-- | % 17
  ees4-- g4-- g4-- f4-- \breathe | % 18
  ees4-- g4-- bes4-- f4-- | % 19
  bes4-- f4-- f4-- bes4-- \breathe | % 20
  f4--\< aes4-- aes4-- g4-- | % 21
  ees4-- g4-- g4-- f4-- \breathe | % 22
  f4-- aes4-- aes4-- g4-- | % 23
  g4--\! d4-- d4-- aes4-- \breathe | % 24
  \break
  \mark \default ees1\mf | % 25
  ees1 \breathe | % 26
  bes1 | % 27
  aes1 \breathe | % 28
  aes2\> aes2 | % 29
  bes2 bes2 \breathe | % 30
  g2.^\markup { \italic "rit." } g4 | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Adagio" 4 = 64 \mark \default ees2.--\p | % 1
  ees2.-- | % 2
  aes2.-- \breathe | % 3
  bes2.-- | % 4
  ees2.-- | % 5
  ees2.-- \breathe | % 6
  aes2.-- | % 7
  bes2.-- | % 8
  \break
  \mark \default ees4--\mp g4-- bes4-- \breathe | % 9
  ees4-- g4-- g4-- | % 10
  aes4-- ees4-- ees4-- | % 11
  bes4-- f4-- f4-- \breathe | % 12
  ees4--\< g4-- bes4-- | % 13
  ees4-- g4-- g4-- | % 14
  aes4-- ees4-- ees4-- \breathe | % 15
  bes4--\! f4-- f4-- | % 16
  \break
  \mark \default ees4--\mf g4-- bes4-- | % 17
  ees4-- g4-- g4-- \breathe | % 18
  aes4-- ees4-- ees4-- | % 19
  bes4-- f4-- f4-- | % 20
  ees4--\< g4-- bes4-- \breathe | % 21
  ees4-- g4-- g4-- | % 22
  aes4-- ees4-- ees4-- | % 23
  bes4--\! f4-- f4-- \breathe | % 24
  \break
  \mark \default ees4--\f g4-- bes4-- | % 25
  ees4-- g4-- g4-- | % 26
  aes4-- ees4-- ees4-- \breathe | % 27
  d4-- f4-- f4-- | % 28
  ees4--\> g4-- bes4-- | % 29
  ees4-- g4-- g4-- \breathe | % 30
  bes4--^\markup { \italic "rit." } d4-- f4-- | % 31
  ees4--\!\mp bes4-- bes4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 80 \mark \default ees1--\mp | % 1
  f1-- \breathe | % 2
  bes1-- | % 3
  g1-- \breathe | % 4
  ees1-- | % 5
  f1-- \breathe | % 6
  bes1-- | % 7
  g1-- \breathe | % 8
  \break
  \mark \default ees4-. r4 g4-. r4 | % 9
  f4-. r4 aes4-. r4 | % 10
  bes4-. r4 f4-. r4 | % 11
  g4-. r4 d4-. r4 | % 12
  ees4-.\< r4 g4-. r4 | % 13
  f4-. r4 aes4-. r4 | % 14
  bes4-. r4 f4-. r4 | % 15
  g4-.\! r4 d4-. r4 | % 16
  \break
  \mark \default ees4--\mf ees4-- g4-- f4-- | % 17
  f4-- aes4-- aes4-- g4-- \breathe | % 18
  bes4-- d4-- f4-- bes4-- | % 19
  g4-- d4-- d4-- aes4-- \breathe | % 20
  ees4--\< ees4-- g4-- f4-- | % 21
  f4-- aes4-- aes4-- g4-- \breathe | % 22
  bes4-- d4-- f4-- bes4-- | % 23
  g4--\! d4-- d4-- aes4-- \breathe | % 24
  \break
  \mark \default ees2--\f g2-- | % 25
  f2-- aes2-- \breathe | % 26
  bes2-- f2-- | % 27
  g2-- d2-- \breathe | % 28
  ees2--\> g2-- | % 29
  f2-- aes2-- \breathe | % 30
  g2--^\markup { \italic "rit." } d2-- | % 31
  ees2--\!\mp g2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" opus = "Short notes, bright sound: do not let the tempo drag." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Vivace" 4 = 98 \mark \default ees2--\mf bes2-- | % 1
  aes2-- aes2-- | % 2
  aes2-- \breathe ees2-- | % 3
  ees2-- bes2-- | % 4
  ees2-- g2-- \breathe | % 5
  f2-- aes2-- | % 6
  d2-- f2-- | % 7
  ees2-- \breathe bes2-- | % 8
  \break
  \mark \default ees4-.\mp r4 g4-. r4 | % 9
  f4-. r4 aes4-. r4 | % 10
  bes4-. r4 f4-. r4 | % 11
  ees4-. r4 bes4-. r4 | % 12
  ees4-.\< r4 g4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  f4-. r4 aes4-. r4 | % 15
  bes4-.\! r4 f4-. r4 | % 16
  \break
  \mark \default ees2--\mf bes2-- | % 17
  bes2-- f2-- | % 18
  g2-- \breathe bes2-- | % 19
  aes2-- ees2-- | % 20
  g2--\< d2-- \breathe | % 21
  aes2-- ees2-- | % 22
  f2-- aes2-- | % 23
  bes2--\! \breathe f2-- | % 24
  \break
  \mark \default ees4--\f g4-- bes4-- f4-- | % 25
  ees4-- g4-- g4-- f4-- \breathe | % 26
  f4-- aes4-- aes4-- g4-- | % 27
  bes4-- f4-- f4-- bes4-- | % 28
  ees4--\> ees4-- g4-- f4-- \breathe | % 29
  f4-- aes4-- aes4-- g4-- | % 30
  d4--^\markup { \italic "rit." } d4-- f4-- ees4-- | % 31
  ees4--\!\mp bes4-- bes4-- f4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 21" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 108 \mark \default ees2--\mf g2-- | % 1
  ees2-- bes2-- | % 2
  f2-- aes2-- \breathe | % 3
  f2-- aes2-- | % 4
  ees2-- g2-- | % 5
  g2-- d2-- \breathe | % 6
  g2-- d2-- | % 7
  ees2-- g2-- | % 8
  \break
  \mark \default g4-.\mp r4 d4-. r4 | % 9
  ees4-. r4 g4-. r4 | % 10
  aes4-. r4 aes4-. r4 | % 11
  bes4-. r4 f4-. r4 | % 12
  ees4-.\< r4 bes4-. r4 | % 13
  f4-. r4 aes4-. r4 | % 14
  ees4-. r4 g4-. r4 | % 15
  g4-.\! r4 d4-. r4 | % 16
  \break
  \mark \default ees2--\mf g2-- | % 17
  ees2-- bes2-- | % 18
  bes2-- f2-- \breathe | % 19
  g2-- d2-- | % 20
  ees2--\< g2-- | % 21
  aes2-- ees2-- \breathe | % 22
  f2-- aes2-- | % 23
  g2--\! d2-- | % 24
  \break
  \mark \default f4--\f aes4-- aes4-- g4-- \breathe | % 25
  f4-- aes4-- aes4-- g4-- | % 26
  ees4-- ees4-- g4-- f4-- | % 27
  g4-- d4-- d4-- aes4-- \breathe | % 28
  aes4--\> ees4-- ees4-- bes4-- | % 29
  aes4-- aes4-- aes4-- bes4-- | % 30
  g4--^\markup { \italic "rit." } d4-- d4-- aes4-- \breathe | % 31
  ees4--\!\mp g4-- g4-- f4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 50 \mark \default f1--\pp | % 1
  e1-- \breathe | % 2
  f1-- | % 3
  ees1-- \breathe | % 4
  aes1-- | % 5
  g1-- \breathe | % 6
  e1-- | % 7
  f1-- \breathe | % 8
  \break
  \mark \default des1--\p | % 9
  bes1-- \breathe | % 10
  e1-- | % 11
  f1-- \breathe | % 12
  f1--\< | % 13
  bes1-- \breathe | % 14
  f1-- | % 15
  e1--\! \breathe | % 16
  \break
  \mark \default f4-.\mp r4 aes4-. r4 | % 17
  e4-. r4 g4-. r4 | % 18
  f4-. r4 aes4-. r4 | % 19
  ees4-. r4 bes4-. r4 | % 20
  aes4-.\< r4 ees4-. r4 | % 21
  bes4-. r4 f4-. r4 | % 22
  bes4-. r4 f4-. r4 | % 23
  e4-.\! r4 g4-. r4 | % 24
  \break
  \mark \default e1--\p | % 25
  des1-- \breathe | % 26
  f1-- | % 27
  e1-- \breathe | % 28
  f1--\> | % 29
  bes1-- \breathe | % 30
  e1--^\markup { \italic "rit." } | % 31
  f1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \major \tempo "Moderato" 4 = 66 \mark \default f2.--\p | % 1
  d2.-- | % 2
  bes2.-- \breathe | % 3
  e2.-- | % 4
  f2.-- | % 5
  d2.-- \breathe | % 6
  bes2.-- | % 7
  e2.-- | % 8
  \break
  \mark \default f4--\mp a4-- a4-- \breathe | % 9
  d4-- a4-- a4-- | % 10
  bes4-- d4-- f4-- | % 11
  e4-- g4-- g4-- \breathe | % 12
  f4--\< a4-- a4-- | % 13
  f4-- a4-- a4-- | % 14
  bes4-- d4-- f4-- \breathe | % 15
  e4--\! g4-- g4-- | % 16
  \break
  \mark \default f4--\mf a4-- a4-- | % 17
  d4-- a4-- a4-- \breathe | % 18
  bes4-- d4-- f4-- | % 19
  e4-- g4-- g4-- | % 20
  f4--\< a4-- a4-- \breathe | % 21
  f4-- a4-- a4-- | % 22
  bes4-- d4-- f4-- | % 23
  e4--\! g4-- g4-- \breathe | % 24
  \break
  \mark \default f4--\f a4-- a4-- | % 25
  d4-- a4-- a4-- | % 26
  bes4-- d4-- f4-- \breathe | % 27
  e4-- g4-- g4-- | % 28
  f4--\> a4-- a4-- | % 29
  f4-- a4-- a4-- \breathe | % 30
  e4--^\markup { \italic "rit." } e4-- g4-- | % 31
  a4--\!\mp a4-- a4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Andante" 4 = 72 \mark \default g1--\p | % 1
  bes1-- \breathe | % 2
  bes1-- | % 3
  ees1-- \breathe | % 4
  ees1-- | % 5
  d1-- \breathe | % 6
  fis1-- | % 7
  g1-- \breathe | % 8
  \break
  \mark \default ees4-.\mp r4 bes4-. r4 | % 9
  f4-. r4 a4-. r4 | % 10
  d4-. r4 a4-. r4 | % 11
  g4-. r4 d4-. r4 | % 12
  ees4-.\< r4 g4-. r4 | % 13
  d4-. r4 a4-. r4 | % 14
  g4-. r4 d4-. r4 | % 15
  d4-.\! r4 a4-. r4 | % 16
  \break
  \mark \default ees4--\f g4-- bes4-- f4-- | % 17
  d4-- a4-- a4-- ees4-- \breathe | % 18
  g4-- bes4-- d4-- a4-- | % 19
  d4-- a4-- a4-- ees4-- \breathe | % 20
  bes4--\< bes4-- d4-- bes4-- | % 21
  f4-- a4-- a4-- g4-- \breathe | % 22
  ees4-- ees4-- g4-- f4-- | % 23
  fis4--\! a4-- a4-- g4-- \breathe | % 24
  \break
  \mark \default bes1\mf | % 25
  ees1 \breathe | % 26
  d1 | % 27
  g1 \breathe | % 28
  ees2\> ees2 | % 29
  f2 f2 \breathe | % 30
  fis2.^\markup { \italic "rit." } fis4 | % 31
  g1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \minor \tempo "Allegro" 4 = 84 \mark \default a1--\mp | % 1
  a1-- | % 2
  f1-- \breathe | % 3
  e1-- | % 4
  a1-- | % 5
  f1-- \breathe | % 6
  d1-- | % 7
  gis1-- | % 8
  \break
  \mark \default a4-. r4 e4-. r4 | % 9
  a4-. r4 a4-. r4 | % 10
  f4-. r4 a4-. r4 | % 11
  e4-. r4 gis4-. r4 | % 12
  a4-.\< r4 e4-. r4 | % 13
  f4-. r4 a4-. r4 | % 14
  d4-. r4 a4-. r4 | % 15
  gis4-.\! r4 gis4-. r4 | % 16
  \break
  \mark \default a4--\mf e4-- e4-- a4-- | % 17
  a4-- a4-- a4-- a4-- | % 18
  f4-- f4-- a4-- g4-- \breathe | % 19
  e4-- gis4-- gis4-- f4-- | % 20
  a4--\< e4-- e4-- a4-- | % 21
  f4-- a4-- a4-- g4-- \breathe | % 22
  d4-- f4-- a4-- e4-- | % 23
  gis4--\! gis4-- gis4-- a4-- | % 24
  \break
  \mark \default a2--\f \breathe e2-- | % 25
  a2-- a2-- | % 26
  f2-- a2-- \breathe | % 27
  e2-- gis2-- | % 28
  a2--\> e2-- | % 29
  f2-- \breathe a2-- | % 30
  e2--^\markup { \italic "rit." } gis2-- | % 31
  a2--\!\mp e2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Tempo di marcia" 4 = 100 \mark \default ees4-.\mf r4 bes4-. r4 | % 1
  f4-. r4 aes4-. r4 | % 2
  bes4-. r4 f4-. r4 | % 3
  ees4-. r4 bes4-. r4 | % 4
  ees4-. r4 g4-. r4 | % 5
  f4-. r4 aes4-. r4 | % 6
  d4-. r4 f4-. r4 | % 7
  ees4-. r4 bes4-. r4 | % 8
  \break
  \mark \default ees4-.\f r4 g4-. r4 | % 9
  f4-. r4 aes4-. r4 | % 10
  bes4-. r4 f4-. r4 | % 11
  ees4-. r4 bes4-. r4 | % 12
  ees4-.\< r4 bes4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  f4-. r4 aes4-. r4 | % 15
  bes4-.\! r4 f4-. r4 | % 16
  \break
  \mark \default ees4-. r4 bes4-. r4 | % 17
  bes4-. r4 f4-. r4 | % 18
  ees4-. r4 bes4-. r4 | % 19
  aes4-. r4 ees4-. r4 | % 20
  aes4-.\< r4 ees4-. r4 | % 21
  ees4-. r4 bes4-. r4 | % 22
  aes4-. r4 aes4-. r4 | % 23
  bes4-.\! r4 f4-. r4 | % 24
  \break
  \mark \default ees4-.\ff r4 bes4-. r4 | % 25
  ees4-. r4 g4-. r4 | % 26
  f4-. r4 aes4-. r4 | % 27
  bes4-. r4 f4-. r4 | % 28
  ees4-.\> r4 g4-. r4 | % 29
  f4-. r4 aes4-. r4 | % 30
  d4-.^\markup { \italic "rit." } r4 f4-. r4 | % 31
  ees4-.\!\mp r4 bes4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 27" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Allegretto" 4 = 96 \mark \default aes2--\mf ees2-- | % 1
  bes2-- f2-- | % 2
  ees2-- \breathe bes2-- | % 3
  aes2-- ees2-- | % 4
  f2-- aes2-- \breathe | % 5
  bes2-- f2-- | % 6
  g2-- bes2-- | % 7
  aes2-- \breathe ees2-- | % 8
  \break
  \mark \default f4-.\mp r4 aes4-. r4 | % 9
  bes4-. r4 f4-. r4 | % 10
  ees4-. r4 bes4-. r4 | % 11
  aes4-. r4 ees4-. r4 | % 12
  aes4-.\< r4 ees4-. r4 | % 13
  f4-. r4 aes4-. r4 | % 14
  bes4-. r4 f4-. r4 | % 15
  ees4-.\! r4 bes4-. r4 | % 16
  \break
  \mark \default aes2--\mf ees2-- | % 17
  ees2-- bes2-- | % 18
  aes2-- \breathe ees2-- | % 19
  des2-- aes2-- | % 20
  des2--\< aes2-- \breathe | % 21
  aes2-- ees2-- | % 22
  des2-- f2-- | % 23
  ees2--\! \breathe bes2-- | % 24
  \break
  \mark \default aes4--\f ees4-- ees4-- bes4-- | % 25
  f4-- aes4-- aes4-- g4-- \breathe | % 26
  bes4-- des4-- f4-- bes4-- | % 27
  ees4-- bes4-- bes4-- f4-- | % 28
  f4--\> aes4-- aes4-- g4-- \breathe | % 29
  bes4-- f4-- f4-- bes4-- | % 30
  g4--^\markup { \italic "rit." } g4-- bes4-- aes4-- | % 31
  aes4--\!\mp ees4-- ees4-- bes4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Andante" 4 = 66 \mark \default d1--\p | % 1
  e1-- \breathe | % 2
  bes1-- | % 3
  a1-- \breathe | % 4
  f1-- | % 5
  g1-- \breathe | % 6
  bes1-- | % 7
  a1-- \breathe | % 8
  \break
  \mark \default d4-.\mp r4 a4-. r4 | % 9
  e4-. r4 g4-. r4 | % 10
  bes4-. r4 f4-. r4 | % 11
  cis4-. r4 e4-. r4 | % 12
  d4-.\< r4 a4-. r4 | % 13
  g4-. r4 d4-. r4 | % 14
  bes4-. r4 f4-. r4 | % 15
  cis4-.\! r4 e4-. r4 | % 16
  \break
  \mark \default d4--\mf f4-- a4-- e4-- | % 17
  e4-- g4-- g4-- f4-- \breathe | % 18
  bes4-- d4-- f4-- bes4-- | % 19
  cis4-- e4-- e4-- d4-- \breathe | % 20
  d4--\< f4-- a4-- e4-- | % 21
  g4-- d4-- d4-- a4-- \breathe | % 22
  bes4-- d4-- f4-- bes4-- | % 23
  cis4--\! e4-- e4-- d4-- \breathe | % 24
  \break
  \mark \default f2--\f a2-- | % 25
  e2-- g2-- \breathe | % 26
  bes2-- f2-- | % 27
  a2-- e2-- \breathe | % 28
  d2--\> a2-- | % 29
  g2-- d2-- \breathe | % 30
  a2--^\markup { \italic "rit." } e2-- | % 31
  d2--\!\mp a2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegretto" 4 = 92 \mark \default bes1--\mp | % 1
  f1-- | % 2
  g1-- \breathe | % 3
  g1-- | % 4
  bes1-- | % 5
  f1-- \breathe | % 6
  g1-- | % 7
  ees1-- | % 8
  \break
  \mark \default bes4-. r4 f4-. r4 | % 9
  f4-. r4 a4-. r4 | % 10
  g4-. r4 d4-. r4 | % 11
  g4-. r4 bes4-. r4 | % 12
  bes4-.\< r4 f4-. r4 | % 13
  f4-. r4 a4-. r4 | % 14
  g4-. r4 d4-. r4 | % 15
  ees4-.\! r4 bes4-. r4 | % 16
  \break
  \mark \default bes4--\mf d4-- f4-- bes4-- | % 17
  f4-- a4-- a4-- g4-- | % 18
  g4-- bes4-- d4-- a4-- \breathe | % 19
  g4-- bes4-- bes4-- a4-- | % 20
  bes4--\< d4-- f4-- bes4-- | % 21
  f4-- a4-- a4-- g4-- \breathe | % 22
  g4-- bes4-- d4-- a4-- | % 23
  ees4--\! bes4-- bes4-- f4-- | % 24
  \break
  \mark \default bes2--\f \breathe f2-- | % 25
  f2-- a2-- | % 26
  g2-- d2-- \breathe | % 27
  g2-- bes2-- | % 28
  bes2--\> f2-- | % 29
  ees2-- \breathe bes2-- | % 30
  f2--^\markup { \italic "rit." } a2-- | % 31
  bes2--\!\mp f2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 76 \mark \default e1--\p | % 1
  g1-- \breathe | % 2
  g1-- | % 3
  g1-- \breathe | % 4
  e1-- | % 5
  g1-- \breathe | % 6
  g1-- | % 7
  e1-- \breathe | % 8
  \break
  \mark \default g4-.\mp r4 d4-. r4 | % 9
  e4-. r4 g4-. r4 | % 10
  a4-. r4 a4-. r4 | % 11
  d4-. r4 a4-. r4 | % 12
  e4-.\< r4 g4-. r4 | % 13
  f4-. r4 a4-. r4 | % 14
  e4-. r4 g4-. r4 | % 15
  g4-.\! r4 d4-. r4 | % 16
  \break
  \mark \default e4--\f e4-- g4-- f4-- | % 17
  g4-- d4-- d4-- a4-- \breathe | % 18
  g4-- d4-- d4-- a4-- | % 19
  g4-- d4-- d4-- a4-- \breathe | % 20
  e4--\< e4-- g4-- f4-- | % 21
  a4-- e4-- e4-- a4-- \breathe | % 22
  f4-- f4-- a4-- g4-- | % 23
  g4--\! d4-- d4-- a4-- \breathe | % 24
  \break
  \mark \default e1\mf | % 25
  e2 e2 \breathe | % 26
  f1 | % 27
  d2 d2 \breathe | % 28
  f2\> f4 f4 | % 29
  d2 d4 d4 \breathe | % 30
  g2.^\markup { \italic "rit." } g4 | % 31
  e1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 31" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Andante" 4 = 98 \mark \default a4-.\mf r4 e4-. r4 | % 1
  a4-. r4 e4-. r4 | % 2
  d4-. r4 a4-. r4 | % 3
  d4-. r4 a4-. r4 | % 4
  gis4-. r4 gis4-. r4 | % 5
  a4-. r4 e4-. r4 | % 6
  gis4-. r4 gis4-. r4 | % 7
  a4-. r4 e4-. r4 | % 8
  \break
  \mark \default e2--\mp gis2-- | % 9
  a2-- e2-- | % 10
  d2-- \breathe a2-- | % 11
  g2-- d2-- | % 12
  e2--\< g2-- \breathe | % 13
  d2-- a2-- | % 14
  a2-- e2-- | % 15
  e2--\! \breathe gis2-- | % 16
  \break
  \mark \default a4--\mf e4-- e4-- a4-- | % 17
  e4-- g4-- g4-- f4-- \breathe | % 18
  g4-- d4-- d4-- a4-- | % 19
  e4-- g4-- g4-- f4-- | % 20
  d4--\< f4-- a4-- e4-- \breathe | % 21
  a4-- e4-- e4-- a4-- | % 22
  d4-- f4-- a4-- e4-- | % 23
  gis4--\! gis4-- gis4-- a4-- \breathe | % 24
  \break
  \mark \default a1--\f | % 25
  a1-- | % 26
  d1-- \breathe | % 27
  d1-- | % 28
  a1--\> | % 29
  g1-- \breathe | % 30
  gis1--^\markup { \italic "rit." } | % 31
  a1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Moderato" 2 = 50 \mark \default ees4\f ees4 ees2 | % 1
  d2 d2 | % 2
  aes4 aes4 aes2 \breathe | % 3
  ees2 ees2 | % 4
  ees2 ees2 | % 5
  bes2 \breathe bes2 | % 6
  bes4 bes4 bes2 | % 7
  g1 \breathe | % 8
  \break
  \mark \default ees2--\mp g2-- | % 9
  aes2-- ees2-- | % 10
  f2-- \breathe aes2-- | % 11
  g2-- d2-- | % 12
  ees2--\< g2-- \breathe | % 13
  aes2-- ees2-- | % 14
  ees2-- bes2-- | % 15
  bes2--\! \breathe f2-- | % 16
  \break
  \mark \default ees4--\f g4-- bes4-- f4-- | % 17
  bes4-- f4-- f4-- bes4-- | % 18
  ees4-- g4-- bes4-- f4-- \breathe | % 19
  bes4-- d4-- d4-- bes4-- | % 20
  aes4--\< ees4-- ees4-- bes4-- | % 21
  ees4-- bes4-- bes4-- f4-- \breathe | % 22
  f4-- aes4-- aes4-- g4-- | % 23
  bes4--\! f4-- f4-- bes4-- | % 24
  \break
  \mark \default ees4-.\ff r4 bes4-. r4 | % 25
  ees4-. r4 g4-. r4 | % 26
  f4-. r4 aes4-. r4 | % 27
  bes4-. r4 f4-. r4 | % 28
  ees4-.\> r4 g4-. r4 | % 29
  f4-. r4 aes4-. r4 | % 30
  d4-.^\markup { \italic "rit." } r4 f4-. r4 | % 31
  ees4-.\!\mp r4 bes4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Adagio" 4 = 76 \mark \default aes1--\p | % 1
  ees1-- \breathe | % 2
  f1-- | % 3
  ees1-- \breathe | % 4
  des1-- | % 5
  aes1-- \breathe | % 6
  des1-- | % 7
  ees1-- \breathe | % 8
  \break
  \mark \default aes4-.\mp r4 ees4-. r4 | % 9
  ees4-. r4 bes4-. r4 | % 10
  aes4-. r4 aes4-. r4 | % 11
  ees4-. r4 g4-. r4 | % 12
  f4-.\< r4 aes4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  des4-. r4 aes4-. r4 | % 15
  g4-.\! r4 bes4-. r4 | % 16
  \break
  \mark \default aes4--\mf ees4-- ees4-- bes4-- | % 17
  ees4-- bes4-- bes4-- f4-- \breathe | % 18
  aes4-- aes4-- aes4-- bes4-- | % 19
  ees4-- g4-- g4-- f4-- \breathe | % 20
  f4--\< f4-- aes4-- g4-- | % 21
  aes4-- ees4-- ees4-- bes4-- \breathe | % 22
  des4-- f4-- aes4-- ees4-- | % 23
  g4--\! bes4-- bes4-- aes4-- \breathe | % 24
  \break
  \mark \default aes2--\f ees2-- | % 25
  g2-- bes2-- \breathe | % 26
  f2-- aes2-- | % 27
  ees2-- g2-- \breathe | % 28
  des2--\> aes2-- | % 29
  aes2-- ees2-- \breathe | % 30
  ees2--^\markup { \italic "rit." } bes2-- | % 31
  aes2--\!\mp ees2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Moderato waltz" 4 = 132 \mark \default d4--\mp r2 | % 1
  e4-- r2 | % 2
  f4-- r2 | % 3
  d4-- r2 | % 4
  d4-- r2 | % 5
  e4-- r2 | % 6
  a4-- r2 | % 7
  a4-- r2 | % 8
  \break
  \mark \default bes4--\mf r2 | % 9
  d4-- r2 | % 10
  a4-- r2 | % 11
  a4-- r2 | % 12
  bes4--\< r2 | % 13
  d4-- r2 | % 14
  d4-- r2 | % 15
  e4--\! r2 | % 16
  \break
  \mark \default d4--\f r2 | % 17
  e4-- r2 | % 18
  d4-- r2 | % 19
  g4-- r2 | % 20
  f4--\< r2 | % 21
  f4-- r2 | % 22
  g4-- r2 | % 23
  e4--\! r2 | % 24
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

\bookpart {  \header { title = "No. 35" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 96 \mark \default bes1--\mp | % 1
  f1-- | % 2
  bes1-- \breathe | % 3
  ees1-- | % 4
  d1-- | % 5
  f1-- \breathe | % 6
  g1-- | % 7
  ees1-- | % 8
  \break
  \mark \default bes4-. r4 f4-. r4 | % 9
  f4-. r4 a4-. r4 | % 10
  bes4-. r4 d4-. r4 | % 11
  ees4-. r4 bes4-. r4 | % 12
  d4-.\< r4 f4-. r4 | % 13
  f4-. r4 a4-. r4 | % 14
  g4-. r4 d4-. r4 | % 15
  ees4-.\! r4 bes4-. r4 | % 16
  \break
  \mark \default bes4--\mf d4-- f4-- bes4-- | % 17
  f4-- a4-- a4-- g4-- | % 18
  bes4-- bes4-- d4-- bes4-- \breathe | % 19
  ees4-- bes4-- bes4-- f4-- | % 20
  d4--\< d4-- f4-- ees4-- | % 21
  f4-- a4-- a4-- g4-- \breathe | % 22
  g4-- bes4-- d4-- a4-- | % 23
  ees4--\! bes4-- bes4-- f4-- | % 24
  \break
  \mark \default bes2--\f \breathe f2-- | % 25
  f2-- a2-- | % 26
  bes2-- d2-- \breathe | % 27
  ees2-- bes2-- | % 28
  bes2--\> f2-- | % 29
  g2-- \breathe bes2-- | % 30
  f2--^\markup { \italic "rit." } a2-- | % 31
  bes2--\!\mp f2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Allegretto" 4 = 106 \mark \default e2--\mf g2-- | % 1
  f2-- a2-- | % 2
  d2-- a2-- \breathe | % 3
  g2-- d2-- | % 4
  e2-- g2-- | % 5
  d2-- a2-- \breathe | % 6
  g2-- d2-- | % 7
  e2-- g2-- | % 8
  \break
  \mark \default e4-.\mp r4 g4-. r4 | % 9
  f4-. r4 a4-. r4 | % 10
  a4-. r4 a4-. r4 | % 11
  e4-. r4 g4-. r4 | % 12
  e4-.\< r4 g4-. r4 | % 13
  f4-. r4 a4-. r4 | % 14
  d4-. r4 a4-. r4 | % 15
  g4-.\! r4 d4-. r4 | % 16
  \break
  \mark \default e2--\mf g2-- | % 17
  d2-- a2-- | % 18
  g2-- d2-- \breathe | % 19
  e2-- g2-- | % 20
  g2--\< d2-- | % 21
  e2-- g2-- \breathe | % 22
  d2-- a2-- | % 23
  g2--\! d2-- | % 24
  \break
  \mark \default d4--\f f4-- a4-- e4-- \breathe | % 25
  g4-- d4-- d4-- a4-- | % 26
  e4-- e4-- g4-- f4-- | % 27
  a4-- e4-- e4-- a4-- \breathe | % 28
  f4--\> a4-- a4-- g4-- | % 29
  d4-- a4-- a4-- e4-- | % 30
  g4--^\markup { \italic "rit." } d4-- d4-- a4-- \breathe | % 31
  e4--\!\mp g4-- g4-- f4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 37" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Adagio" 4 = 50 \mark \default ees1--\pp | % 1
  aes1-- \breathe | % 2
  d1-- | % 3
  g1-- \breathe | % 4
  ees1-- | % 5
  aes1-- \breathe | % 6
  g1-- | % 7
  ees1-- \breathe | % 8
  \break
  \mark \default ees1--\p | % 9
  ees1-- \breathe | % 10
  f1-- | % 11
  f1-- \breathe | % 12
  ees1--\< | % 13
  f1-- \breathe | % 14
  f1-- | % 15
  g1--\! \breathe | % 16
  \break
  \mark \default ees4-.\mp r4 g4-. r4 | % 17
  aes4-. r4 ees4-. r4 | % 18
  g4-. r4 d4-. r4 | % 19
  ees4-. r4 g4-. r4 | % 20
  aes4-.\< r4 ees4-. r4 | % 21
  f4-. r4 aes4-. r4 | % 22
  f4-. r4 aes4-. r4 | % 23
  g4-.\! r4 d4-. r4 | % 24
  \break
  \mark \default ees1--\p | % 25
  aes1-- \breathe | % 26
  f1-- | % 27
  g1-- \breathe | % 28
  aes1--\> | % 29
  bes1-- \breathe | % 30
  g1--^\markup { \italic "rit." } | % 31
  ees1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \minor \tempo "Moderato" 4 = 58 \mark \default f2.--\p | % 1
  bes2.-- \breathe | % 2
  ees2.-- | % 3
  aes2.-- \breathe | % 4
  des2.-- | % 5
  bes2.-- \breathe | % 6
  e2.-- | % 7
  e2.-- \breathe | % 8
  \break
  \mark \default f4--\mp aes4-- aes4-- | % 9
  bes4-- f4-- f4-- \breathe | % 10
  ees4-- g4-- bes4-- | % 11
  aes4-- ees4-- ees4-- \breathe | % 12
  des4--\< f4-- aes4-- | % 13
  bes4-- f4-- f4-- \breathe | % 14
  e4-- e4-- g4-- | % 15
  e4--\! g4-- g4-- \breathe | % 16
  \break
  \mark \default f4--\mf aes4-- aes4-- | % 17
  bes4-- f4-- f4-- \breathe | % 18
  ees4-- g4-- bes4-- | % 19
  aes4-- ees4-- ees4-- \breathe | % 20
  des4--\< f4-- aes4-- | % 21
  bes4-- f4-- f4-- \breathe | % 22
  e4-- e4-- g4-- | % 23
  e4--\! g4-- g4-- \breathe | % 24
  \break
  \mark \default f4--\f aes4-- aes4-- | % 25
  bes4-- f4-- f4-- \breathe | % 26
  ees4-- g4-- bes4-- | % 27
  aes4-- ees4-- ees4-- \breathe | % 28
  des4--\> f4-- aes4-- | % 29
  bes4-- f4-- f4-- \breathe | % 30
  e4--^\markup { \italic "rit." } e4-- g4-- | % 31
  aes4--\!\mp aes4-- aes4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 94 \mark \default f1--\mp | % 1
  e1-- | % 2
  bes1-- \breathe | % 3
  e1-- | % 4
  f1-- | % 5
  e1-- \breathe | % 6
  bes1-- | % 7
  e1-- | % 8
  \break
  \mark \default f4-. r4 a4-. r4 | % 9
  e4-. r4 g4-. r4 | % 10
  bes4-. r4 f4-. r4 | % 11
  e4-. r4 g4-. r4 | % 12
  f4-.\< r4 a4-. r4 | % 13
  e4-. r4 g4-. r4 | % 14
  bes4-. r4 f4-. r4 | % 15
  e4-.\! r4 g4-. r4 | % 16
  \break
  \mark \default f4--\mf a4-- a4-- g4-- | % 17
  e4-- g4-- g4-- f4-- | % 18
  bes4-- d4-- f4-- bes4-- \breathe | % 19
  e4-- g4-- g4-- f4-- | % 20
  f4--\< a4-- a4-- g4-- | % 21
  e4-- g4-- g4-- f4-- \breathe | % 22
  bes4-- d4-- f4-- bes4-- | % 23
  e4--\! g4-- g4-- f4-- | % 24
  \break
  \mark \default f2--\f \breathe a2-- | % 25
  e2-- g2-- | % 26
  bes2-- f2-- \breathe | % 27
  e2-- g2-- | % 28
  f2--\> a2-- | % 29
  bes2-- \breathe f2-- | % 30
  e2--^\markup { \italic "rit." } g2-- | % 31
  a2--\!\mp a2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \minor \tempo "Adagio" 4 = 64 \mark \default g1--\p | % 1
  fis1-- \breathe | % 2
  g1-- | % 3
  ees1-- \breathe | % 4
  g1-- | % 5
  d1-- \breathe | % 6
  d1-- | % 7
  g1-- \breathe | % 8
  \break
  \mark \default ees4-.\mp r4 bes4-. r4 | % 9
  ees4-. r4 g4-. r4 | % 10
  d4-. r4 a4-. r4 | % 11
  g4-. r4 d4-. r4 | % 12
  ees4-.\< r4 bes4-. r4 | % 13
  ees4-. r4 g4-. r4 | % 14
  g4-. r4 d4-. r4 | % 15
  d4-.\! r4 a4-. r4 | % 16
  \break
  \mark \default g4--\f bes4-- d4-- a4-- | % 17
  d4-- a4-- a4-- ees4-- \breathe | % 18
  bes4-- bes4-- d4-- bes4-- | % 19
  f4-- a4-- a4-- g4-- \breathe | % 20
  d4--\< d4-- f4-- ees4-- | % 21
  ees4-- bes4-- bes4-- f4-- \breathe | % 22
  ees4-- ees4-- g4-- f4-- | % 23
  d4--\! a4-- a4-- ees4-- \breathe | % 24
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

\bookpart {  \header { title = "No. 41" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 41" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Moderato" 2 = 50 \mark \default bes2\f bes4 bes4 | % 1
  bes2 bes2 | % 2
  f2 \breathe f4 f4 | % 3
  f2 f2 | % 4
  bes4 bes4 bes4 bes4 | % 5
  bes2 \breathe bes2 | % 6
  a2 a4 a4 | % 7
  bes1 \breathe | % 8
  \break
  \key f \major \mark \default e2--\mp g2-- | % 9
  f2-- a2-- | % 10
  bes2-- \breathe f2-- | % 11
  bes2-- f2-- | % 12
  f2--\< a2-- \breathe | % 13
  bes2-- f2-- | % 14
  bes2-- f2-- | % 15
  f2--\! \breathe a2-- | % 16
  \break
  \key bes \major \mark \default bes4--\f d4-- f4-- bes4-- | % 17
  bes4-- f4-- f4-- bes4-- | % 18
  f4-- a4-- a4-- g4-- \breathe | % 19
  f4-- a4-- a4-- g4-- | % 20
  f4--\< a4-- a4-- g4-- | % 21
  f4-- a4-- a4-- g4-- \breathe | % 22
  bes4-- bes4-- d4-- bes4-- | % 23
  f4--\! a4-- a4-- g4-- | % 24
  \break
  \mark \default bes4-.\ff r4 f4-. r4 | % 25
  bes4-. r4 d4-. r4 | % 26
  ees4-. r4 g4-. r4 | % 27
  f4-. r4 a4-. r4 | % 28
  bes4-.\> r4 d4-. r4 | % 29
  ees4-. r4 g4-. r4 | % 30
  a4-.^\markup { \italic "rit." } r4 a4-. r4 | % 31
  bes4-.\!\mp r4 f4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 62 \mark \default e1--\p | % 1
  d1-- \breathe | % 2
  g1-- | % 3
  e1-- \breathe | % 4
  a1-- | % 5
  d1-- \breathe | % 6
  g1-- | % 7
  e1-- \breathe | % 8
  \break
  \mark \default a4-.\mp r4 e4-. r4 | % 9
  e4-. r4 g4-. r4 | % 10
  e4-. r4 g4-. r4 | % 11
  f4-. r4 a4-. r4 | % 12
  e4-.\< r4 g4-. r4 | % 13
  d4-. r4 a4-. r4 | % 14
  a4-. r4 e4-. r4 | % 15
  g4-.\! r4 d4-. r4 | % 16
  \break
  \mark \default e4--\f e4-- g4-- f4-- | % 17
  d4-- a4-- a4-- e4-- \breathe | % 18
  e4-- g4-- g4-- f4-- | % 19
  f4-- a4-- a4-- g4-- \breathe | % 20
  e4--\< g4-- g4-- f4-- | % 21
  a4-- a4-- a4-- a4-- \breathe | % 22
  d4-- f4-- a4-- e4-- | % 23
  g4--\! d4-- d4-- a4-- \breathe | % 24
  \break
  \mark \default e1\mf | % 25
  a2 a2 \breathe | % 26
  g1 | % 27
  d2 d2 \breathe | % 28
  f2\> f4 f4 | % 29
  d2 d4 d4 \breathe | % 30
  g2.^\markup { \italic "rit." } g4 | % 31
  e1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \minor \tempo "Andante" 4 = 76 \mark \default ees2.--\p | % 1
  bes2.-- | % 2
  aes2.-- \breathe | % 3
  g2.-- | % 4
  ees2.-- | % 5
  f2.-- \breathe | % 6
  aes2.-- | % 7
  g2.-- | % 8
  \break
  \mark \default ees4--\mp ees4-- g4-- \breathe | % 9
  bes4-- f4-- f4-- | % 10
  aes4-- ees4-- ees4-- | % 11
  g4-- d4-- d4-- \breathe | % 12
  ees4--\< ees4-- g4-- | % 13
  aes4-- aes4-- aes4-- | % 14
  aes4-- ees4-- ees4-- \breathe | % 15
  g4--\! d4-- d4-- | % 16
  \break
  \mark \default ees4--\mf ees4-- g4-- | % 17
  bes4-- f4-- f4-- \breathe | % 18
  aes4-- ees4-- ees4-- | % 19
  g4-- d4-- d4-- | % 20
  ees4--\< ees4-- g4-- \breathe | % 21
  aes4-- aes4-- aes4-- | % 22
  aes4-- ees4-- ees4-- | % 23
  g4--\! d4-- d4-- \breathe | % 24
  \break
  \mark \default ees4--\f ees4-- g4-- | % 25
  d4-- f4-- f4-- | % 26
  aes4-- ees4-- ees4-- \breathe | % 27
  g4-- d4-- d4-- | % 28
  ees4--\> ees4-- g4-- | % 29
  f4-- aes4-- aes4-- \breathe | % 30
  g4--^\markup { \italic "rit." } d4-- d4-- | % 31
  ees4--\!\mp g4-- g4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Tempo di marcia" 4 = 112 \mark \default f4-.\mf r4 aes4-. r4 | % 1
  ees4-. r4 bes4-. r4 | % 2
  e4-. r4 g4-. r4 | % 3
  f4-. r4 aes4-. r4 | % 4
  f4-. r4 aes4-. r4 | % 5
  ees4-. r4 bes4-. r4 | % 6
  e4-. r4 g4-. r4 | % 7
  f4-. r4 aes4-. r4 | % 8
  \break
  \key aes \major \mark \default aes4-.\f r4 ees4-. r4 | % 9
  bes4-. r4 f4-. r4 | % 10
  ees4-. r4 bes4-. r4 | % 11
  aes4-. r4 ees4-. r4 | % 12
  f4-.\< r4 aes4-. r4 | % 13
  des4-. r4 aes4-. r4 | % 14
  aes4-. r4 ees4-. r4 | % 15
  aes4-.\! r4 ees4-. r4 | % 16
  \break
  \key f \minor \mark \default f4-. r4 aes4-. r4 | % 17
  ees4-. r4 bes4-. r4 | % 18
  aes4-. r4 ees4-. r4 | % 19
  bes4-. r4 f4-. r4 | % 20
  des4-.\< r4 aes4-. r4 | % 21
  aes4-. r4 ees4-. r4 | % 22
  bes4-. r4 f4-. r4 | % 23
  e4-.\! r4 g4-. r4 | % 24
  \break
  \mark \default e4-.\ff r4 g4-. r4 | % 25
  f4-. r4 aes4-. r4 | % 26
  des4-. r4 aes4-. r4 | % 27
  g4-. r4 bes4-. r4 | % 28
  des4-.\> r4 aes4-. r4 | % 29
  bes4-. r4 f4-. r4 | % 30
  e4-.^\markup { \italic "rit." } r4 g4-. r4 | % 31
  f4-.\!\mp r4 aes4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \major \tempo "Moderato" 4 = 98 \mark \default f1--\mp | % 1
  e1-- | % 2
  d1-- \breathe | % 3
  bes1-- | % 4
  f1-- | % 5
  e1-- \breathe | % 6
  d1-- | % 7
  bes1-- | % 8
  \break
  \mark \default f4-. r4 a4-. r4 | % 9
  e4-. r4 g4-. r4 | % 10
  d4-. r4 a4-. r4 | % 11
  bes4-. r4 f4-. r4 | % 12
  f4-.\< r4 a4-. r4 | % 13
  e4-. r4 g4-. r4 | % 14
  d4-. r4 a4-. r4 | % 15
  bes4-.\! r4 f4-. r4 | % 16
  \break
  \mark \default f4--\mf a4-- a4-- g4-- | % 17
  e4-- g4-- g4-- f4-- | % 18
  d4-- f4-- a4-- e4-- \breathe | % 19
  bes4-- f4-- f4-- bes4-- | % 20
  f4--\< a4-- a4-- g4-- | % 21
  e4-- g4-- g4-- f4-- \breathe | % 22
  d4-- f4-- a4-- e4-- | % 23
  bes4--\! f4-- f4-- bes4-- | % 24
  \break
  \mark \default f2--\f \breathe a2-- | % 25
  e2-- g2-- | % 26
  d2-- a2-- \breathe | % 27
  bes2-- f2-- | % 28
  f2--\> a2-- | % 29
  bes2-- \breathe f2-- | % 30
  e2--^\markup { \italic "rit." } g2-- | % 31
  a2--\!\mp a2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key g \minor \tempo "Allegro" 4. = 68 \mark \default g4.--\mf d4.-- | % 1
  f4.-- a4.-- | % 2
  bes4.-- f4.-- | % 3
  ees4.-- g4.-- \breathe | % 4
  g4.-- d4.-- | % 5
  f4.-- a4.-- | % 6
  d4.-- a4.-- | % 7
  g4.-- d4.-- \breathe | % 8
  \break
  \mark \default ees4.\mp ees4. | % 9
  f4. f4. | % 10
  d4. d4. | % 11
  g4. g4. \breathe | % 12
  ees4.\< ees4. | % 13
  ees4. ees4. | % 14
  g4. g4. | % 15
  d2.\! \breathe | % 16
  \break
  \mark \default g4.--\f d4.-- | % 17
  f4.-- a4.-- | % 18
  bes4.-- f4.-- | % 19
  ees4.-- g4.-- \breathe | % 20
  d4.--\< a4.-- | % 21
  ees4.-- bes4.-- | % 22
  ees4.-- g4.-- | % 23
  d4.--\! a4.-- \breathe | % 24
  \break
  \mark \default d4.--\mf a4.-- | % 25
  g4.-- d4.-- | % 26
  ees4.-- bes4.-- | % 27
  a4.-- a4.-- \breathe | % 28
  ees4.--\> bes4.-- | % 29
  f4.-- a4.-- | % 30
  d4.--^\markup { \italic "rit." } a4.-- | % 31
  g4.--\!\mp d4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 47" opus = "Play the off-beats lightly so the groove bounces.  This piece uses syncopation: count them carefully before you play. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 102 \mark \default a4--\mf e4-- e4-- a4-- | % 1
  g4-- d4-- g4-- a4-- | % 2
  e4-- e4-- g4-- f4-- \breathe | % 3
  g4-- d4-- g4-- a4-- | % 4
  a4-- e4-- e4-- a4-- | % 5
  e4-- gis4-- e4-- f4-- \breathe | % 6
  gis4-- gis4-- gis4-- a4-- | % 7
  a4-- e4-- a4-- e4-- | % 8
  \break
  \key c \major \mark \default g4--\mp d4-- d4-- a4-- \breathe | % 9
  e4-- g4-- e4-- f4-- | % 10
  d4-- f4-- a4-- e4-- | % 11
  g4-- d4-- g4-- a4-- \breathe | % 12
  e4--\< e4-- g4-- f4-- | % 13
  f4-- a4-- f4-- g4-- | % 14
  e4-- e4-- g4-- f4-- \breathe | % 15
  e4--\! g4-- e4-- g4-- | % 16
  \break
  \key a \minor \mark \default a4--\f e4-- e4-- a4-- | % 17
  g4-- d4-- g4-- a4-- \breathe | % 18
  e4-- e4-- g4-- f4-- | % 19
  g4-- d4-- g4-- a4-- | % 20
  g4--\< d4-- d4-- a4-- \breathe | % 21
  d4-- a4-- d4-- e4-- | % 22
  d4-- f4-- a4-- e4-- | % 23
  gis4--\! gis4-- gis4-- gis4-- \breathe | % 24
  \break
  \mark \default d4--\mf f4-- a4-- e4-- | % 25
  d4-- a4-- d4-- e4-- | % 26
  a4-- e4-- e4-- a4-- \breathe | % 27
  e4-- gis4-- e4-- f4-- | % 28
  f4--\> a4-- a4-- g4-- | % 29
  d4-- a4-- d4-- e4-- \breathe | % 30
  gis4--^\markup { \italic "rit." } gis4-- gis4-- a4-- | % 31
  a4--\!\mp e4-- a4-- e4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 62 \mark \default ees1--\p | % 1
  ees1-- \breathe | % 2
  aes1-- | % 3
  bes1-- \breathe | % 4
  ees1-- | % 5
  ees1-- \breathe | % 6
  aes1-- | % 7
  bes1-- \breathe | % 8
  \break
  \mark \default ees4-.\mp r4 bes4-. r4 | % 9
  ees4-. r4 g4-. r4 | % 10
  aes4-. r4 ees4-. r4 | % 11
  bes4-. r4 f4-. r4 | % 12
  ees4-.\< r4 bes4-. r4 | % 13
  ees4-. r4 g4-. r4 | % 14
  aes4-. r4 ees4-. r4 | % 15
  bes4-.\! r4 f4-. r4 | % 16
  \break
  \mark \default ees4--\mf g4-- bes4-- f4-- | % 17
  ees4-- g4-- g4-- f4-- \breathe | % 18
  aes4-- ees4-- ees4-- bes4-- | % 19
  bes4-- f4-- f4-- bes4-- \breathe | % 20
  ees4--\< g4-- bes4-- f4-- | % 21
  ees4-- g4-- g4-- f4-- \breathe | % 22
  aes4-- ees4-- ees4-- bes4-- | % 23
  bes4--\! f4-- f4-- bes4-- \breathe | % 24
  \break
  \mark \default ees2--\f bes2-- | % 25
  ees2-- g2-- \breathe | % 26
  aes2-- ees2-- | % 27
  bes2-- f2-- \breathe | % 28
  ees2--\> bes2-- | % 29
  ees2-- g2-- \breathe | % 30
  bes2--^\markup { \italic "rit." } f2-- | % 31
  ees2--\!\mp bes2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key aes \major \tempo "Allegro" 4 = 100 \mark \default aes1--\mp | % 1
  ees1-- | % 2
  des1-- \breathe | % 3
  ees1-- | % 4
  aes1-- | % 5
  ees1-- \breathe | % 6
  des1-- | % 7
  ees1-- | % 8
  \break
  \mark \default aes4-. r4 ees4-. r4 | % 9
  ees4-. r4 bes4-. r4 | % 10
  des4-. r4 aes4-. r4 | % 11
  ees4-. r4 bes4-. r4 | % 12
  aes4-.\< r4 ees4-. r4 | % 13
  ees4-. r4 bes4-. r4 | % 14
  des4-. r4 aes4-. r4 | % 15
  ees4-.\! r4 bes4-. r4 | % 16
  \break
  \mark \default aes4--\mf ees4-- ees4-- bes4-- | % 17
  ees4-- bes4-- bes4-- f4-- | % 18
  des4-- f4-- aes4-- ees4-- \breathe | % 19
  ees4-- bes4-- bes4-- f4-- | % 20
  aes4--\< ees4-- ees4-- bes4-- | % 21
  ees4-- bes4-- bes4-- f4-- \breathe | % 22
  des4-- f4-- aes4-- ees4-- | % 23
  ees4--\! bes4-- bes4-- f4-- | % 24
  \break
  \mark \default aes2--\f \breathe ees2-- | % 25
  ees2-- bes2-- | % 26
  des2-- aes2-- \breathe | % 27
  ees2-- bes2-- | % 28
  aes2--\> ees2-- | % 29
  f2-- \breathe aes2-- | % 30
  ees2--^\markup { \italic "rit." } bes2-- | % 31
  aes2--\!\mp ees2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Moderato" 4 = 64 \mark \default d1--\p | % 1
  e1-- \breathe | % 2
  a1-- | % 3
  d1-- \breathe | % 4
  bes1-- | % 5
  e1-- \breathe | % 6
  cis1-- | % 7
  d1-- \breathe | % 8
  \break
  \key f \major \mark \default f4-.\mp r4 a4-. r4 | % 9
  g4-. r4 d4-. r4 | % 10
  e4-. r4 g4-. r4 | % 11
  f4-. r4 a4-. r4 | % 12
  d4-.\< r4 a4-. r4 | % 13
  bes4-. r4 f4-. r4 | % 14
  bes4-. r4 f4-. r4 | % 15
  f4-.\! r4 a4-. r4 | % 16
  \break
  \key d \minor \mark \default d4--\f f4-- a4-- e4-- | % 17
  e4-- g4-- g4-- f4-- \breathe | % 18
  a4-- a4-- a4-- bes4-- | % 19
  g4-- d4-- d4-- a4-- \breathe | % 20
  a4--\< cis4-- e4-- bes4-- | % 21
  bes4-- f4-- f4-- bes4-- \breathe | % 22
  g4-- bes4-- d4-- a4-- | % 23
  cis4--\! e4-- e4-- d4-- \breathe | % 24
  \break
  \mark \default a2.\mf a4 | % 25
  d8 d4. d2 \breathe | % 26
  bes2. bes4 | % 27
  e8 e4. e2 \breathe | % 28
  d2.\> d4 | % 29
  g2. \breathe g4 | % 30
  cis2.^\markup { \italic "rit." } cis4 | % 31
  d1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 51" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  This piece uses sixteenth notes: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key f \major \tempo "Jig tempo" 4. = 60 \mark \default f4.--\mf c'4.-- | % 1
  f4.-- c'4.-- | % 2
  bes4.-- f4.-- | % 3
  g4.-- d4.-- \breathe | % 4
  e4.-- g4.-- | % 5
  f4.-- c'4.-- | % 6
  e4.-- g4.-- | % 7
  f4.-- c'4.-- \breathe | % 8
  \break
  \key c \major \mark \default c'4.\mp c'4. | % 9
  c'2. | % 10
  d4. d4. | % 11
  d2. \breathe | % 12
  b4.\< b4. | % 13
  a4. a4. | % 14
  f4. f4. | % 15
  c'2.\! \breathe | % 16
  \break
  \key f \major \mark \default c'4.--\f g4.-- | % 17
  f4.-- c'4.-- | % 18
  c'4.-- g4.-- | % 19
  a4.-- e4.-- \breathe | % 20
  g4.--\< d4.-- | % 21
  g4.-- d4.-- | % 22
  g4.-- d4.-- | % 23
  c'4.--\! g4.-- \breathe | % 24
  \break
  \mark \default bes4.--\mf f4.-- | % 25
  g4.-- d4.-- | % 26
  c'4.-- g4.-- | % 27
  f4.-- c'4.-- \breathe | % 28
  bes4.--\> f4.-- | % 29
  g4.-- d4.-- | % 30
  e4.--^\markup { \italic "rit." } g4.-- | % 31
  f4.--\!\mp c'4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Easy swing" 4 = 124 \mark \default g4--\mf bes4-- d4-- a4-- | % 1
  bes4-- f4-- bes4-- c'4-- | % 2
  f4-- a4-- c'4-- g4-- | % 3
  c'4-- g4-- c'4-- c'4-- \breathe | % 4
  g4-- bes4-- d4-- a4-- | % 5
  d4-- a4-- d4-- ees4-- | % 6
  d4-- fis4-- a4-- ees4-- | % 7
  g4-- d4-- g4-- d4-- \breathe | % 8
  \break
  \mark \default ees4--\mp g4-- bes4-- f4-- | % 9
  c'4-- g4-- c'4-- c'4-- | % 10
  f4-- a4-- c'4-- g4-- | % 11
  bes4-- f4-- bes4-- c'4-- \breathe | % 12
  ees4--\< g4-- bes4-- f4-- | % 13
  c'4-- g4-- c'4-- c'4-- | % 14
  c'4-- ees4-- g4-- c'4-- | % 15
  d4--\! a4-- d4-- a4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default g4--\f bes4-- d4-- a4-- | % 17
  d4-- a4-- d4-- ees4-- | % 18
  g4-- bes4-- d4-- a4-- | % 19
  f4-- c'4-- f4-- g4-- | % 20
  bes4--\< d4-- f4-- c'4-- \breathe | % 21
  f4-- c'4-- f4-- g4-- | % 22
  c'4-- ees4-- g4-- c'4-- | % 23
  d4--\! a4-- d4-- a4-- | % 24
  \break
  \mark \default g4--\mf bes4-- d4-- a4-- | % 25
  g4-- bes4-- g4-- a4-- \breathe | % 26
  d4-- fis4-- a4-- ees4-- | % 27
  d4-- a4-- d4-- ees4-- | % 28
  ees4--\> g4-- bes4-- f4-- | % 29
  f4-- c'4-- f4-- g4-- | % 30
  d4--^\markup { \italic "rit." } fis4-- a4-- ees4-- \breathe | % 31
  g4--\!\mp d4-- g4-- d4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Moderato" 4 = 72 \mark \default a1--\p | % 1
  d1-- | % 2
  g1-- \breathe | % 3
  c'1-- | % 4
  f1-- | % 5
  d1-- \breathe | % 6
  e1-- | % 7
  e1-- | % 8
  \break
  \mark \default a4-.\mp r4 e4-. r4 | % 9
  d4-. r4 a4-. r4 | % 10
  g4-. r4 d4-. r4 | % 11
  c'4-. r4 g4-. r4 | % 12
  f4-.\< r4 c'4-. r4 | % 13
  d4-. r4 a4-. r4 | % 14
  gis4-. r4 b4-. r4 | % 15
  e4-.\! r4 b4-. r4 | % 16
  \break
  \mark \default a4--\mf c'4-- e4-- b4-- | % 17
  d4-- a4-- a4-- e4-- | % 18
  g4-- b4-- d4-- a4-- \breathe | % 19
  c'4-- g4-- g4-- c'4-- | % 20
  f4--\< a4-- c'4-- g4-- | % 21
  d4-- a4-- a4-- e4-- \breathe | % 22
  gis4-- gis4-- b4-- a4-- | % 23
  e4--\! b4-- b4-- f4-- | % 24
  \break
  \mark \default a2--\f \breathe e2-- | % 25
  d2-- a2-- | % 26
  g2-- d2-- \breathe | % 27
  c'2-- g2-- | % 28
  f2--\> c'2-- | % 29
  f2-- \breathe a2-- | % 30
  e2--^\markup { \italic "rit." } b2-- | % 31
  a2--\!\mp e2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key ees \major \tempo "Allegretto" 4 = 86 \mark \default ees4-.\mf r4 | % 1
  c'4-. r4 | % 2
  aes4-. r4 | % 3
  f4-. r4 | % 4
  bes4-. r4 | % 5
  ees4-. r4 | % 6
  d4-. r4 | % 7
  ees4-. r4 | % 8
  \break
  \key bes \major \mark \default bes2--\mp | % 9
  d2-- | % 10
  ees2-- | % 11
  ees2-- | % 12
  bes2--\< | % 13
  g2-- \breathe | % 14
  ees2-- | % 15
  bes2--\! | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 92 \mark \default ees4--\mf g4-- | % 17
  ees4-- bes4-- | % 18
  bes4-- d4-- | % 19
  ees4-- bes4-- \breathe | % 20
  c'4--\< ees4-- | % 21
  aes4-- ees4-- | % 22
  f4-- aes4-- | % 23
  bes4--\! f4-- | % 24
  \break
  \mark \default aes2--\f | % 25
  aes2-- \breathe | % 26
  bes2-- | % 27
  ees2-- | % 28
  aes2--\> | % 29
  f2-- | % 30
  bes2--^\markup { \italic "rit." } | % 31
  ees2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Allegro" 4 = 82 \mark \default aes1--\mp | % 1
  f1-- | % 2
  ees1-- \breathe | % 3
  des'1-- | % 4
  c'1-- | % 5
  des'1-- \breathe | % 6
  ees1-- | % 7
  des'1-- | % 8
  \break
  \mark \default aes4-. r4 ees4-. r4 | % 9
  f4-. r4 aes4-. r4 | % 10
  ees4-. r4 bes4-. r4 | % 11
  des'4-. r4 aes4-. r4 | % 12
  c'4-.\< r4 ees4-. r4 | % 13
  des'4-. r4 aes4-. r4 | % 14
  ees4-. r4 bes4-. r4 | % 15
  des'4-.\! r4 aes4-. r4 | % 16
  \break
  \mark \default aes4--\mf c'4-- ees4-- bes4-- | % 17
  f4-- aes4-- aes4-- g4-- | % 18
  ees4-- g4-- bes4-- f4-- \breathe | % 19
  des'4-- aes4-- aes4-- des'4-- | % 20
  c'4--\< c'4-- ees4-- des'4-- | % 21
  des'4-- aes4-- aes4-- des'4-- \breathe | % 22
  ees4-- g4-- bes4-- f4-- | % 23
  des'4--\! aes4-- aes4-- des'4-- | % 24
  \break
  \mark \default aes2--\f ees2-- \breathe | % 25
  f2-- aes2-- | % 26
  ees2-- bes2-- | % 27
  des'2-- aes2-- \breathe | % 28
  aes2--\> ees2-- | % 29
  des'2-- aes2-- | % 30
  ees2--^\markup { \italic "rit." } bes2-- \breathe | % 31
  aes2--\!\mp ees2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \minor \tempo "Moderato" 4 = 60 \mark \default d1--\p | % 1
  g1-- \breathe | % 2
  g1-- | % 3
  d1-- \breathe | % 4
  d1-- | % 5
  bes1-- \breathe | % 6
  a1-- | % 7
  d1-- \breathe | % 8
  \break
  \mark \default d4-.\mp r4 a4-. r4 | % 9
  bes4-. r4 f4-. r4 | % 10
  bes4-. r4 d4-. r4 | % 11
  a4-. r4 e4-. r4 | % 12
  d4-.\< r4 a4-. r4 | % 13
  bes4-. r4 f4-. r4 | % 14
  g4-. r4 d4-. r4 | % 15
  a4-.\! r4 e4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default d4--\f f4-- a4-- e4-- | % 17
  c'4-- g4-- g4-- c'4-- \breathe | % 18
  f4-- a4-- c'4-- g4-- | % 19
  g4-- d4-- d4-- a4-- \breathe | % 20
  d4--\< f4-- a4-- e4-- | % 21
  f4-- c'4-- c'4-- g4-- \breathe | % 22
  g4-- bes4-- d4-- a4-- | % 23
  a4--\! e4-- e4-- bes4-- \breathe | % 24
  \break
  \mark \default c'4\mf c'2. | % 25
  d2 d4 d4 \breathe | % 26
  f4 f2. | % 27
  c'2 c'4 c'4 \breathe | % 28
  bes4\> bes2. | % 29
  bes4 bes2. \breathe | % 30
  a2.^\markup { \italic "rit." } a4 | % 31
  d1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 57" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "March" 4 = 114 \mark \default bes4-.\mf r4 f4-. r4 | % 1
  f4-. r4 c'4-. r4 | % 2
  f4-. r4 c'4-. r4 | % 3
  ees4-. r4 bes4-. r4 | % 4
  bes4-. r4 f4-. r4 | % 5
  f4-. r4 c'4-. r4 | % 6
  f4-. r4 c'4-. r4 | % 7
  d4-. r4 f4-. r4 | % 8
  \break
  \key f \major \mark \default f4-.\f r4 c'4-. r4 | % 9
  bes4-. r4 f4-. r4 | % 10
  g4-. r4 d4-. r4 | % 11
  a4-. r4 e4-. r4 | % 12
  d4-.\< r4 a4-. r4 | % 13
  bes4-. r4 f4-. r4 | % 14
  bes4-. r4 f4-. r4 | % 15
  f4-.\! r4 c'4-. r4 | % 16
  \break
  \key bes \major \mark \default bes4-. r4 f4-. r4 | % 17
  f4-. r4 c'4-. r4 | % 18
  bes4-. r4 f4-. r4 | % 19
  d4-. r4 a4-. r4 | % 20
  ees4-.\< r4 bes4-. r4 | % 21
  bes4-. r4 f4-. r4 | % 22
  c'4-. r4 g4-. r4 | % 23
  f4-.\! r4 c'4-. r4 | % 24
  \break
  \mark \default f4-.\ff r4 c'4-. r4 | % 25
  ees4-. r4 bes4-. r4 | % 26
  bes4-. r4 f4-. r4 | % 27
  f4-. r4 c'4-. r4 | % 28
  g4-.\> r4 d4-. r4 | % 29
  c'4-. r4 g4-. r4 | % 30
  a4-.^\markup { \italic "rit." } r4 c'4-. r4 | % 31
  bes4-.\!\mp r4 f4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \major \tempo "Andante" 4 = 62 \mark \default c'2.--\p | % 1
  g2.-- | % 2
  a2.-- \breathe | % 3
  e2.-- | % 4
  f2.-- | % 5
  c'2.-- \breathe | % 6
  f2.-- | % 7
  g2.-- | % 8
  \break
  \mark \default c'4--\mp e4-- g4-- \breathe | % 9
  g4-- d4-- d4-- | % 10
  a4-- c'4-- e4-- | % 11
  e4-- b4-- b4-- \breathe | % 12
  a4--\< a4-- c'4-- | % 13
  c'4-- g4-- g4-- | % 14
  f4-- a4-- c'4-- \breathe | % 15
  g4--\! d4-- d4-- | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default c'4--\mf e4-- g4-- | % 17
  g4-- d4-- d4-- \breathe | % 18
  a4-- c'4-- e4-- | % 19
  e4-- b4-- b4-- | % 20
  a4--\< a4-- c'4-- \breathe | % 21
  c'4-- g4-- g4-- | % 22
  f4-- a4-- c'4-- | % 23
  g4--\! d4-- d4-- \breathe | % 24
  \break
  \mark \default c'4--\f e4-- g4-- | % 25
  g4-- d4-- d4-- | % 26
  a4-- c'4-- e4-- \breathe | % 27
  e4-- b4-- b4-- | % 28
  a4--\> a4-- c'4-- | % 29
  c'4-- g4-- g4-- \breathe | % 30
  g4--^\markup { \italic "rit." } b4-- d4-- | % 31
  c'4--\!\mp g4-- g4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 80 \mark \default c'1--\mp | % 1
  f1-- | % 2
  bes1-- \breathe | % 3
  g1-- | % 4
  c'1-- | % 5
  f1-- \breathe | % 6
  bes1-- | % 7
  g1-- | % 8
  \break
  \mark \default c'4-. r4 g4-. r4 | % 9
  f4-. r4 c'4-. r4 | % 10
  bes4-. r4 f4-. r4 | % 11
  g4-. r4 d4-. r4 | % 12
  c'4-.\< r4 g4-. r4 | % 13
  f4-. r4 c'4-. r4 | % 14
  bes4-. r4 f4-. r4 | % 15
  g4-.\! r4 d4-. r4 | % 16
  \break
  \mark \default c'4--\mf ees4-- g4-- c'4-- | % 17
  f4-- c'4-- c'4-- g4-- | % 18
  bes4-- d4-- f4-- c'4-- \breathe | % 19
  g4-- d4-- d4-- aes4-- | % 20
  c'4--\< ees4-- g4-- c'4-- | % 21
  f4-- c'4-- c'4-- g4-- \breathe | % 22
  bes4-- d4-- f4-- c'4-- | % 23
  g4--\! d4-- d4-- aes4-- | % 24
  \break
  \mark \default c'2--\f \breathe g2-- | % 25
  f2-- c'2-- | % 26
  bes2-- f2-- \breathe | % 27
  g2-- d2-- | % 28
  c'2--\> g2-- | % 29
  f2-- \breathe c'2-- | % 30
  b2--^\markup { \italic "rit." } d2-- | % 31
  c'2--\!\mp g2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Medium swing" 4 = 106 \mark \default f4--\mf aes4-- c'4-- g4-- | % 1
  c'4-- g4-- c'4-- des'4-- | % 2
  c'4-- e4-- g4-- des'4-- | % 3
  des'4-- aes4-- des'4-- des'4-- \breathe | % 4
  f4-- aes4-- c'4-- g4-- | % 5
  c'4-- g4-- c'4-- des'4-- | % 6
  e4-- e4-- g4-- f4-- | % 7
  f4-- c'4-- f4-- c'4-- \breathe | % 8
  \break
  \key aes \major \mark \default aes4--\mp c'4-- ees4-- bes4-- | % 9
  bes4-- f4-- bes4-- c'4-- | % 10
  g4-- g4-- bes4-- aes4-- | % 11
  aes4-- ees4-- aes4-- bes4-- \breathe | % 12
  aes4--\< aes4-- c'4-- bes4-- | % 13
  des'4-- aes4-- des'4-- des'4-- | % 14
  des'4-- f4-- aes4-- des'4-- | % 15
  aes4--\! ees4-- aes4-- ees4-- \breathe | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 114 \mark \default f4--\f aes4-- c'4-- g4-- | % 17
  c'4-- g4-- c'4-- des'4-- | % 18
  f4-- aes4-- c'4-- g4-- | % 19
  ees4-- bes4-- ees4-- f4-- \breathe | % 20
  bes4--\< des'4-- f4-- c'4-- | % 21
  f4-- c'4-- f4-- g4-- | % 22
  bes4-- des'4-- f4-- c'4-- | % 23
  c'4--\! g4-- c'4-- g4-- \breathe | % 24
  \break
  \mark \default f4--\mf aes4-- c'4-- g4-- | % 25
  f4-- aes4-- f4-- g4-- | % 26
  c'4-- e4-- g4-- des'4-- | % 27
  c'4-- g4-- c'4-- des'4-- \breathe | % 28
  des'4--\> f4-- aes4-- des'4-- | % 29
  ees4-- bes4-- ees4-- f4-- | % 30
  e4--^\markup { \italic "rit." } e4-- g4-- f4-- | % 31
  f4--\!\mp c'4-- f4-- c'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 61" opus = "The dotted rhythms bounce: play the short note short and light.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key aes \major \tempo "Allegro" 4. = 70 \mark \default aes4.--\mf ees4.-- | % 1
  ees4.-- bes4.-- | % 2
  aes4.-- ees4.-- | % 3
  bes4.-- f4.-- | % 4
  des'4.-- aes4.-- \breathe | % 5
  ees4.-- bes4.-- | % 6
  g4.-- bes4.-- | % 7
  aes4.-- ees4.-- | % 8
  \break
  \mark \default aes4.\mp aes4. | % 9
  ees4. ees4. \breathe | % 10
  ees4. ees4. | % 11
  f4. f4. | % 12
  des'4.\< des'4. | % 13
  ees4. ees4. | % 14
  bes4. bes4. \breathe | % 15
  ees2.\! | % 16
  \break
  \mark \default f4.--\f c'4.-- | % 17
  ees4.-- bes4.-- | % 18
  aes4.-- ees4.-- | % 19
  bes4.-- f4.-- \breathe | % 20
  c'4.--\< g4.-- | % 21
  des'4.-- aes4.-- | % 22
  bes4.-- f4.-- | % 23
  ees4.--\! bes4.-- | % 24
  \break
  \mark \default ees4.--\mf bes4.-- \breathe | % 25
  f4.-- c'4.-- | % 26
  des'4.-- aes4.-- | % 27
  ees4.-- bes4.-- | % 28
  f4.--\> c'4.-- | % 29
  bes4.-- f4.-- \breathe | % 30
  g4.--^\markup { \italic "rit." } bes4.-- | % 31
  aes4.--\!\mp ees4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \minor \tempo "Tempo di valse" 4 = 108 \mark \default c'4--\mp r2 | % 1
  ees4-- r2 | % 2
  bes4-- r2 | % 3
  d4-- r2 | % 4
  c'4-- r2 | % 5
  ees4-- r2 | % 6
  b4-- r2 | % 7
  g4-- r2 | % 8
  \break
  \mark \default aes4--\mf r2 | % 9
  g4-- r2 | % 10
  g4-- r2 | % 11
  d4-- r2 | % 12
  c'4--\< r2 | % 13
  c'4-- r2 | % 14
  c'4-- r2 | % 15
  d4--\! r2 | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default c'4--\f r2 | % 17
  ees4-- r2 | % 18
  g4-- r2 | % 19
  g4-- r2 | % 20
  bes4--\< r2 | % 21
  bes4-- r2 | % 22
  f4-- r2 | % 23
  d4--\! r2 | % 24
  \break
  \mark \default g2.\mf | % 25
  g2. | % 26
  c'2. | % 27
  aes2. | % 28
  f2.\> \breathe | % 29
  f2. | % 30
  b2^\markup { \italic "rit." } b4 | % 31
  c'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 60 \mark \default bes2.--\p | % 1
  g2.-- | % 2
  ees2.-- \breathe | % 3
  f2.-- | % 4
  bes2.-- | % 5
  g2.-- \breathe | % 6
  ees2.-- | % 7
  f2.-- | % 8
  \break
  \mark \default d4--\mp d4-- f4-- \breathe | % 9
  g4-- d4-- d4-- | % 10
  ees4-- g4-- bes4-- | % 11
  f4-- c'4-- c'4-- \breathe | % 12
  bes4--\< d4-- f4-- | % 13
  g4-- d4-- d4-- | % 14
  g4-- g4-- bes4-- \breathe | % 15
  f4--\! c'4-- c'4-- | % 16
  \break
  \mark \default d4--\mf d4-- f4-- | % 17
  g4-- d4-- d4-- \breathe | % 18
  ees4-- g4-- bes4-- | % 19
  f4-- c'4-- c'4-- | % 20
  bes4--\< d4-- f4-- \breathe | % 21
  g4-- d4-- d4-- | % 22
  g4-- g4-- bes4-- | % 23
  f4--\! c'4-- c'4-- \breathe | % 24
  \break
  \mark \default bes4--\f d4-- f4-- | % 25
  g4-- d4-- d4-- | % 26
  ees4-- g4-- bes4-- \breathe | % 27
  f4-- c'4-- c'4-- | % 28
  d4--\> d4-- f4-- | % 29
  g4-- d4-- d4-- \breathe | % 30
  f4--^\markup { \italic "rit." } a4-- c'4-- | % 31
  bes4--\!\mp f4-- f4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Bossa nova" 4 = 104 \mark \default c'4.--\mf g8-. c'4.-- c'8-. | % 1
  c'4.-- g8-. c'4-- c'4-- | % 2
  g4.-- d8-. g4.-- a8-. | % 3
  c'4.-- g8-. c'4-- c'4-- \breathe | % 4
  g4.-- d8-. g4.-- a8-. | % 5
  c'4.-- g8-. c'4-- c'4-- | % 6
  g4.-- d8-. g4.-- a8-. | % 7
  e4.-- g8-. e4-- f4-- \breathe | % 8
  \break
  \key g \major \mark \default g4.--\mp d8-. g4.-- a8-. | % 9
  d4.-- fis8-. d4-- e4-- | % 10
  c'4.-- g8-. c'4.-- c'8-. | % 11
  c'4.-- g8-. c'4-- c'4-- \breathe | % 12
  g4.--\< d8-. g4.-- a8-. | % 13
  c'4.-- g8-. c'4-- c'4-- | % 14
  g4.-- d8-. g4.-- a8-. | % 15
  g4.--\! d8-. g4-- a4-- \breathe | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 112 \mark \default c'4.--\mf g8-. c'4.-- c'8-. | % 17
  c'4.-- g8-. c'4-- c'4-- | % 18
  g4.-- d8-. g4.-- a8-. | % 19
  c'4.-- g8-. c'4-- c'4-- \breathe | % 20
  d4.--\< a8-. d4.-- e8-. | % 21
  g4.-- d8-. g4-- a4-- | % 22
  a4.-- e8-. a4.-- b8-. | % 23
  b4.--\! d8-. b4-- c'4-- \breathe | % 24
  \break
  \mark \default f4.--\f c'8-. f4.-- g8-. | % 25
  f4.-- a8-. f4-- g4-- | % 26
  g4.-- d8-. g4.-- a8-. | % 27
  c'4.-- g8-. c'4-- c'4-- \breathe | % 28
  f4.--\> c'8-. f4.-- g8-. | % 29
  d4.-- a8-. d4-- e4-- | % 30
  b4.--^\markup { \italic "rit." } d8-. b4.-- c'8-. | % 31
  c'4.--\!\mp g8-. c'4-- c'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \minor \tempo "Allegretto" 4 = 98 \mark \default g1--\mp | % 1
  a1-- | % 2
  g1-- | % 3
  d1-- \breathe | % 4
  g1-- | % 5
  a1-- | % 6
  g1-- | % 7
  d1-- \breathe | % 8
  \break
  \mark \default g4-. r4 d4-. r4 | % 9
  a4-. r4 c'4-. r4 | % 10
  g4-. r4 bes4-. r4 | % 11
  d4-. r4 a4-. r4 | % 12
  g4-.\< r4 d4-. r4 | % 13
  a4-. r4 c'4-. r4 | % 14
  g4-. r4 bes4-. r4 | % 15
  d4-.\! r4 a4-. r4 | % 16
  \break
  \mark \default g4--\mf bes4-- d4-- a4-- | % 17
  a4-- c'4-- c'4-- bes4-- | % 18
  g4-- g4-- bes4-- a4-- | % 19
  d4-- a4-- a4-- ees4-- \breathe | % 20
  g4--\< bes4-- d4-- a4-- | % 21
  a4-- c'4-- c'4-- bes4-- | % 22
  g4-- g4-- bes4-- a4-- | % 23
  d4--\! a4-- a4-- ees4-- \breathe | % 24
  \break
  \mark \default g2--\f d2-- | % 25
  a2-- c'2-- | % 26
  g2-- bes2-- | % 27
  d2-- \breathe a2-- | % 28
  g2--\> d2-- | % 29
  c'2-- g2-- | % 30
  fis2--^\markup { \italic "rit." } a2-- \breathe | % 31
  g2--\!\mp d2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Medium swing" 4 = 124 \mark \default a4--\mf c'4-- e4-- b4-- | % 1
  e4-- b4-- e4-- f4-- | % 2
  a4-- c'4-- e4-- b4-- | % 3
  d4-- a4-- d4-- e4-- \breathe | % 4
  a4-- c'4-- e4-- b4-- | % 5
  e4-- b4-- e4-- f4-- | % 6
  e4-- gis4-- b4-- f4-- | % 7
  c'4-- e4-- c'4-- e4-- \breathe | % 8
  \break
  \mark \default f4--\mp a4-- c'4-- g4-- | % 9
  g4-- d4-- g4-- a4-- | % 10
  c'4-- e4-- g4-- c'4-- | % 11
  d4-- a4-- d4-- e4-- \breathe | % 12
  a4--\< c'4-- e4-- b4-- | % 13
  g4-- d4-- g4-- a4-- | % 14
  a4-- c'4-- e4-- b4-- | % 15
  e4--\! b4-- e4-- b4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default a4--\f c'4-- e4-- b4-- | % 17
  g4-- d4-- g4-- a4-- | % 18
  c'4-- e4-- g4-- c'4-- | % 19
  g4-- d4-- g4-- a4-- | % 20
  c'4--\< e4-- g4-- c'4-- \breathe | % 21
  f4-- c'4-- f4-- g4-- | % 22
  d4-- f4-- a4-- e4-- | % 23
  e4--\! b4-- e4-- b4-- | % 24
  \break
  \mark \default a4--\mf c'4-- e4-- b4-- | % 25
  f4-- c'4-- f4-- g4-- \breathe | % 26
  e4-- e4-- g4-- f4-- | % 27
  g4-- d4-- g4-- a4-- | % 28
  f4--\> a4-- c'4-- g4-- | % 29
  g4-- d4-- g4-- a4-- | % 30
  gis4--^\markup { \italic "rit." } gis4-- b4-- a4-- \breathe | % 31
  a4--\!\mp e4-- a4-- e4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 67" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key f \major \tempo "Alla marcia" 4 = 100 \mark \default f8-.\mf r8 c'8-. r8 | % 1
  f8-. r8 c'8-. r8 | % 2
  e8-. r8 g8-. r8 | % 3
  f8-. r8 c'8-. r8 | % 4
  d8-. r8 a8-. r8 | % 5
  bes8-. r8 f8-. r8 | % 6
  c'8-. r8 g8-. r8 | % 7
  a8-. r8 c'8-. r8 | % 8
  \break
  \key c \major \mark \default c'8-.\f r8 g8-. r8 | % 9
  c'8-. r8 g8-. r8 | % 10
  f8-. r8 a8-. r8 | % 11
  f8-. r8 c'8-. r8 | % 12
  c'8-.\< r8 g8-. r8 | % 13
  f8-. r8 c'8-. r8 | % 14
  f8-. r8 c'8-. r8 | % 15
  c'8-.\! r8 g8-. r8 | % 16
  \break
  \key f \major \mark \default f8-. r8 c'8-. r8 | % 17
  f8-. r8 c'8-. r8 | % 18
  e8-. r8 g8-. r8 | % 19
  f8-. r8 c'8-. r8 | % 20
  c'8-.\< r8 g8-. r8 | % 21
  a8-. r8 c'8-. r8 | % 22
  g8-. r8 d8-. r8 | % 23
  c'8-.\! r8 g8-. r8 | % 24
  \break
  \mark \default c'8-.\ff r8 g8-. r8 | % 25
  c'8-. r8 g8-. r8 | % 26
  f8-. r8 c'8-. r8 | % 27
  d8-. r8 a8-. r8 | % 28
  bes8-.\> r8 f8-. r8 | % 29
  g8-. r8 d8-. r8 | % 30
  c'8-.^\markup { \italic "rit." } r8 g8-. r8 | % 31
  f8-.\!\mp r8 c'8-. r8 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \major \tempo "Moderato" 4 = 64 \mark \default g1--\p | % 1
  c'1-- \breathe | % 2
  e1-- | % 3
  d1-- \breathe | % 4
  g1-- | % 5
  c'1-- \breathe | % 6
  a1-- | % 7
  d1-- \breathe | % 8
  \break
  \mark \default g4-.\mp r4 d4-. r4 | % 9
  c'4-. r4 g4-. r4 | % 10
  g4-. r4 b4-. r4 | % 11
  d4-. r4 a4-. r4 | % 12
  g4-.\< r4 d4-. r4 | % 13
  c'4-. r4 g4-. r4 | % 14
  a4-. r4 e4-. r4 | % 15
  d4-.\! r4 a4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default g4--\mf b4-- d4-- a4-- | % 17
  c'4-- g4-- g4-- c'4-- | % 18
  g4-- g4-- b4-- a4-- \breathe | % 19
  d4-- a4-- a4-- e4-- | % 20
  g4--\< b4-- d4-- a4-- | % 21
  c'4-- g4-- g4-- c'4-- \breathe | % 22
  a4-- c'4-- e4-- b4-- | % 23
  d4--\! a4-- a4-- e4-- | % 24
  \break
  \mark \default g2--\f \breathe d2-- | % 25
  c'2-- g2-- | % 26
  e2-- b2-- \breathe | % 27
  fis2-- a2-- | % 28
  g2--\> d2-- | % 29
  e2-- \breathe g2-- | % 30
  d2--^\markup { \italic "rit." } a2-- | % 31
  g2--\!\mp d2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \minor \tempo "Moderato" 4 = 100 \mark \default g1--\mp | % 1
  a1-- | % 2
  d1-- | % 3
  b1-- \breathe | % 4
  e1-- | % 5
  a1-- | % 6
  d1-- | % 7
  b1-- \breathe | % 8
  \break
  \mark \default g4-. r4 b4-. r4 | % 9
  a4-. r4 e4-. r4 | % 10
  d4-. r4 a4-. r4 | % 11
  b4-. r4 fis4-. r4 | % 12
  e4-.\< r4 b4-. r4 | % 13
  a4-. r4 e4-. r4 | % 14
  d4-. r4 a4-. r4 | % 15
  b4-.\! r4 fis4-. r4 | % 16
  \break
  \mark \default g4--\mf g4-- b4-- a4-- | % 17
  a4-- e4-- e4-- b4-- | % 18
  d4-- fis4-- a4-- e4-- | % 19
  b4-- fis4-- fis4-- c'4-- \breathe | % 20
  e4--\< g4-- b4-- fis4-- | % 21
  a4-- e4-- e4-- b4-- | % 22
  d4-- fis4-- a4-- e4-- | % 23
  b4--\! fis4-- fis4-- c'4-- \breathe | % 24
  \break
  \mark \default g2--\f b2-- | % 25
  a2-- e2-- | % 26
  d2-- a2-- | % 27
  b2-- \breathe fis2-- | % 28
  e2--\> b2-- | % 29
  a2-- e2-- | % 30
  b2--^\markup { \italic "rit." } fis2-- \breathe | % 31
  e2--\!\mp b2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Moderato waltz" 4 = 116 \mark \default ees4--\mp r2 | % 1
  bes4-- r2 | % 2
  f4-- r2 | % 3
  c'4-- r2 | % 4
  c'4-- r2 | % 5
  bes4-- r2 | % 6
  d4-- r2 | % 7
  bes4-- r2 | % 8
  \break
  \key bes \major \mark \default bes4--\mf r2 | % 9
  d4-- r2 | % 10
  c'4-- r2 | % 11
  c'4-- r2 | % 12
  bes4--\< r2 | % 13
  bes4-- r2 | % 14
  bes4-- r2 | % 15
  f4--\! r2 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 125 \mark \default ees4--\f r2 | % 17
  bes4-- r2 | % 18
  ees4-- r2 | % 19
  d4-- r2 | % 20
  c'4--\< r2 | % 21
  ees4-- r2 | % 22
  f4-- r2 | % 23
  f4--\! r2 | % 24
  \break
  \mark \default f2\mf f4 | % 25
  f8 f4 f4. | % 26
  c'2 c'4 | % 27
  g8 g4 g4. | % 28
  aes2\> aes4 | % 29
  f2 \breathe f4 | % 30
  d2^\markup { \italic "rit." } d4 | % 31
  ees2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 71" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \major \tempo "Rhumba" 4 = 102 \mark \default g4.--\mf d8-. g4.-- a8-. | % 1
  c'4.-- g8-. c'4-- c'4-- | % 2
  c'4.-- e8-. c'4.-- c'8-. | % 3
  e4.-- b8-. e4-- fis4-- \breathe | % 4
  b4.-- fis8-. b4.-- c'8-. | % 5
  a4.-- e8-. a4-- b4-- | % 6
  d4.-- a8-. d4.-- e8-. | % 7
  g4.-- d8-. g4-- a4-- \breathe | % 8
  \break
  \mark \default e4.--\mp b8-. e4.-- fis8-. | % 9
  a4.-- e8-. a4-- b4-- | % 10
  d4.-- a8-. d4.-- e8-. | % 11
  g4.-- d8-. g4-- a4-- \breathe | % 12
  g4.--\< d8-. g4.-- a8-. | % 13
  c'4.-- g8-. c'4-- c'4-- | % 14
  g4.-- d8-. g4.-- a8-. | % 15
  d4.--\! a8-. d4-- e4-- \breathe | % 16
  \break
  \mark \default g4.--\mf d8-. g4.-- a8-. | % 17
  c'4.-- g8-. c'4-- c'4-- | % 18
  b4.-- fis8-. b4.-- c'8-. | % 19
  c'4.-- g8-. c'4-- c'4-- \breathe | % 20
  d4.--\< a8-. d4.-- e8-. | % 21
  g4.-- d8-. g4-- a4-- | % 22
  g4.-- b8-. g4.-- a8-. | % 23
  d4.--\! a8-. d4-- e4-- \breathe | % 24
  \break
  \mark \default g4.--\f d8-. g4.-- a8-. | % 25
  g4.-- d8-. g4-- a4-- | % 26
  a4.-- e8-. a4.-- b8-. | % 27
  a4.-- e8-. a4-- b4-- \breathe | % 28
  e4.--\> b8-. e4.-- fis8-. | % 29
  a4.-- e8-. a4-- b4-- | % 30
  d4.--^\markup { \italic "rit." } a8-. d4.-- e8-. | % 31
  g4.--\!\mp d8-. g4-- a4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Driving rock" 4 = 126 \mark \default e8->\mf e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 1
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. c'8-. | % 2
  d8-> d8-. d8-. d8-. d8-> d8-. a8-. e8-. | % 3
  b8-> b8-. b8-. b8-. b8-> fis8-. b8-. c'8-. \breathe | % 4
  e8-> e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 5
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. c'8-. | % 6
  b8-> b8-. b8-. b8-. b8-> b8-. fis8-. c'8-. | % 7
  g8-> g8-. g8-. g8-. g8-> b8-. g8-. a8-. \breathe | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 126 \mark \default c'4--\mp r2 | % 9
  d4-- r2 | % 10
  d4-- r2 | % 11
  a4-- r2 | % 12
  g4--\< r2 | % 13
  e4-- r2 | % 14
  a4-- r2 | % 15
  fis4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 136 \mark \default e8->\f e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 17
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. c'8-. | % 18
  b8-> b8-. b8-. b8-. b8-> b8-. fis8-. c'8-. | % 19
  e8-> e8-. e8-. e8-. e8-> b8-. e8-. fis8-. | % 20
  d8->\< d8-. d8-. d8-. d8-> d8-. a8-. e8-. \breathe | % 21
  g8-> g8-. g8-. g8-. g8-> d8-. g8-. a8-. | % 22
  a8-> a8-. a8-. a8-. a8-> a8-. e8-. b8-. | % 23
  b8->\! b8-. b8-. b8-. b8-> fis8-. b8-. c'8-. | % 24
  \break
  \mark \default e8->\ff e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 25
  g8-> g8-. g8-. g8-. g8-> d8-. g8-. a8-. \breathe | % 26
  d8-> d8-. d8-. d8-. d8-> d8-. a8-. e8-. | % 27
  c'8-> c'8-. c'8-. c'8-. c'8-> e8-. c'8-. c'8-. | % 28
  c'8->\> c'8-. c'8-. c'8-. c'8-> c'8-. g8-. c'8-. | % 29
  d8-> d8-. d8-. d8-. d8-> a8-. d8-. e8-. | % 30
  dis8->^\markup { \italic "rit." } dis8-. dis8-. dis8-. dis8-> dis8-. fis8-. e8-. \breathe | % 31
  e8->\!\mp e8-. e8-. e8-. e8-> b8-. e8-. fis8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Andante" 4 = 62 \mark \default bes1--\p | % 1
  f1-- \breathe | % 2
  g1-- | % 3
  d1-- \breathe | % 4
  ees1-- | % 5
  bes1-- \breathe | % 6
  ees1-- | % 7
  f1-- \breathe | % 8
  \break
  \mark \default bes4-.\mp r4 f4-. r4 | % 9
  a4-. r4 c'4-. r4 | % 10
  g4-. r4 d4-. r4 | % 11
  d4-. r4 a4-. r4 | % 12
  ees4-.\< r4 bes4-. r4 | % 13
  d4-. r4 f4-. r4 | % 14
  ees4-. r4 bes4-. r4 | % 15
  f4-.\! r4 c'4-. r4 | % 16
  \break
  \mark \default bes4--\mf d4-- f4-- c'4-- | % 17
  a4-- c'4-- c'4-- bes4-- \breathe | % 18
  g4-- bes4-- d4-- a4-- | % 19
  d4-- a4-- a4-- ees4-- \breathe | % 20
  ees4--\< g4-- bes4-- f4-- | % 21
  d4-- f4-- f4-- ees4-- \breathe | % 22
  ees4-- g4-- bes4-- f4-- | % 23
  f4--\! c'4-- c'4-- g4-- \breathe | % 24
  \break
  \mark \default bes2--\f f2-- | % 25
  a2-- c'2-- \breathe | % 26
  g2-- d2-- | % 27
  d2-- a2-- \breathe | % 28
  ees2--\> bes2-- | % 29
  bes2-- f2-- \breathe | % 30
  f2--^\markup { \italic "rit." } c'2-- | % 31
  bes2--\!\mp f2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Tempo di marcia" 4 = 112 \mark \default c'4-.\mf r4 g4-. r4 | % 1
  c'4-. r4 g4-. r4 | % 2
  f4-. r4 c'4-. r4 | % 3
  f4-. r4 a4-. r4 | % 4
  g4-. r4 d4-. r4 | % 5
  c'4-. r4 g4-. r4 | % 6
  g4-. r4 d4-. r4 | % 7
  e4-. r4 g4-. r4 | % 8
  \break
  \key g \major \mark \default g4-.\f r4 d4-. r4 | % 9
  d4-. r4 fis4-. r4 | % 10
  c'4-. r4 g4-. r4 | % 11
  c'4-. r4 g4-. r4 | % 12
  g4-.\< r4 d4-. r4 | % 13
  c'4-. r4 g4-. r4 | % 14
  c'4-. r4 g4-. r4 | % 15
  g4-.\! r4 d4-. r4 | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 120 \mark \default c'4-. r4 g4-. r4 | % 17
  c'4-. r4 g4-. r4 | % 18
  e4-. r4 b4-. r4 | % 19
  e4-. r4 b4-. r4 | % 20
  d4-.\< r4 a4-. r4 | % 21
  g4-. r4 d4-. r4 | % 22
  d4-. r4 a4-. r4 | % 23
  g4-.\! r4 d4-. r4 | % 24
  \break
  \mark \default c'4-.\ff r4 g4-. r4 | % 25
  c'4-. r4 g4-. r4 | % 26
  f4-. r4 c'4-. r4 | % 27
  d4-. r4 a4-. r4 | % 28
  f4-.\> r4 c'4-. r4 | % 29
  d4-. r4 a4-. r4 | % 30
  b4-.^\markup { \italic "rit." } r4 d4-. r4 | % 31
  c'4-.\!\mp r4 g4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 88 \mark \default g1--\mp | % 1
  c'1-- | % 2
  f1-- \breathe | % 3
  fis1-- | % 4
  g1-- | % 5
  c'1-- \breathe | % 6
  f1-- | % 7
  d1-- | % 8
  \break
  \mark \default g4-. r4 d4-. r4 | % 9
  c'4-. r4 g4-. r4 | % 10
  f4-. r4 c'4-. r4 | % 11
  fis4-. r4 a4-. r4 | % 12
  g4-.\< r4 d4-. r4 | % 13
  c'4-. r4 g4-. r4 | % 14
  f4-. r4 c'4-. r4 | % 15
  d4-.\! r4 a4-. r4 | % 16
  \break
  \mark \default g4--\mf bes4-- d4-- a4-- | % 17
  c'4-- g4-- g4-- c'4-- | % 18
  f4-- a4-- c'4-- g4-- \breathe | % 19
  fis4-- a4-- a4-- g4-- | % 20
  g4--\< bes4-- d4-- a4-- | % 21
  c'4-- g4-- g4-- c'4-- \breathe | % 22
  f4-- a4-- c'4-- g4-- | % 23
  d4--\! a4-- a4-- ees4-- | % 24
  \break
  \mark \default g2--\f d2-- \breathe | % 25
  c'2-- g2-- | % 26
  a2-- c'2-- | % 27
  d2-- a2-- \breathe | % 28
  g2--\> d2-- | % 29
  c'2-- g2-- | % 30
  d2--^\markup { \italic "rit." } a2-- \breathe | % 31
  g2--\!\mp d2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \minor \tempo "Moderato waltz" 4 = 116 \mark \default a4--\mp r2 | % 1
  b4-- r2 | % 2
  f4-- r2 | % 3
  e4-- r2 | % 4
  a4-- r2 | % 5
  b4-- r2 | % 6
  e4-- r2 | % 7
  e4-- r2 | % 8
  \break
  \mark \default e4--\mf r2 | % 9
  e4-- r2 | % 10
  d4-- r2 | % 11
  b4-- r2 | % 12
  a4--\< r2 | % 13
  c'4-- r2 | % 14
  d4-- r2 | % 15
  b4--\! r2 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default a4--\f r2 | % 17
  d4-- r2 | % 18
  c'4-- r2 | % 19
  a4-- r2 | % 20
  e4--\< r2 | % 21
  c'4-- r2 | % 22
  d4-- r2 | % 23
  b4--\! r2 | % 24
  \break
  \mark \default g4\mf g2 | % 25
  a2 a4 | % 26
  a4 a2 | % 27
  e2 e4 | % 28
  f4\> f2 | % 29
  d4 d2 \breathe | % 30
  gis2^\markup { \italic "rit." } gis4 | % 31
  a2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 77" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ees \major \tempo "Moderato" 2 = 52 \mark \default ees8\f ees4. ees2 | % 1
  g2 g2 | % 2
  aes8 aes4. aes2 | % 3
  aes2 \breathe aes2 | % 4
  ees8 ees4. ees2 | % 5
  bes2 bes2 | % 6
  d8 d4. d2 \breathe | % 7
  ees1 | % 8
  \break
  \key bes \major \mark \default bes2--\mp f2-- | % 9
  ees2-- bes2-- | % 10
  f2-- \breathe c'2-- | % 11
  f2-- c'2-- | % 12
  bes2--\< f2-- | % 13
  ees2-- bes2-- \breathe | % 14
  bes2-- f2-- | % 15
  bes2--\! f2-- | % 16
  \break
  \key ees \major \mark \default ees4--\f g4-- bes4-- f4-- | % 17
  bes4-- f4-- f4-- c'4-- \breathe | % 18
  bes4-- d4-- f4-- c'4-- | % 19
  bes4-- f4-- f4-- c'4-- | % 20
  bes4--\< d4-- f4-- c'4-- | % 21
  f4-- c'4-- c'4-- g4-- \breathe | % 22
  f4-- aes4-- c'4-- g4-- | % 23
  bes4--\! f4-- f4-- c'4-- | % 24
  \break
  \mark \default ees4-.\ff r4 bes4-. r4 | % 25
  ees4-. r4 bes4-. r4 | % 26
  aes4-. r4 c'4-. r4 | % 27
  aes4-. r4 ees4-. r4 | % 28
  aes4-.\> r4 ees4-. r4 | % 29
  f4-. r4 c'4-. r4 | % 30
  d4-.^\markup { \italic "rit." } r4 f4-. r4 | % 31
  ees4-.\!\mp r4 bes4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Adagio" 4 = 58 \mark \default aes2.--\p | % 1
  des'2.-- | % 2
  f2.-- \breathe | % 3
  ees2.-- | % 4
  aes2.-- | % 5
  des'2.-- \breathe | % 6
  bes2.-- | % 7
  ees2.-- | % 8
  \break
  \mark \default aes4--\mp c'4-- ees4-- \breathe | % 9
  des'4-- aes4-- aes4-- | % 10
  f4-- aes4-- c'4-- | % 11
  g4-- bes4-- bes4-- \breathe | % 12
  aes4--\< c'4-- ees4-- | % 13
  des'4-- aes4-- aes4-- | % 14
  bes4-- des'4-- f4-- \breathe | % 15
  ees4--\! bes4-- bes4-- | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default aes4--\mf c'4-- ees4-- | % 17
  des'4-- aes4-- aes4-- \breathe | % 18
  f4-- aes4-- c'4-- | % 19
  g4-- bes4-- bes4-- | % 20
  aes4--\< c'4-- ees4-- \breathe | % 21
  des'4-- aes4-- aes4-- | % 22
  bes4-- des'4-- f4-- | % 23
  ees4--\! bes4-- bes4-- \breathe | % 24
  \break
  \mark \default aes4--\f c'4-- ees4-- | % 25
  f4-- aes4-- aes4-- | % 26
  f4-- aes4-- c'4-- \breathe | % 27
  ees4-- bes4-- bes4-- | % 28
  aes4--\> c'4-- ees4-- | % 29
  f4-- aes4-- aes4-- \breathe | % 30
  ees4--^\markup { \italic "rit." } g4-- bes4-- | % 31
  aes4--\!\mp ees4-- ees4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 90 \mark \default c'1--\mp | % 1
  aes1-- | % 2
  aes1-- \breathe | % 3
  g1-- | % 4
  c'1-- | % 5
  aes1-- \breathe | % 6
  f1-- | % 7
  g1-- | % 8
  \break
  \mark \default c'4-. r4 g4-. r4 | % 9
  aes4-. r4 ees4-. r4 | % 10
  aes4-. r4 c'4-. r4 | % 11
  g4-. r4 d4-. r4 | % 12
  c'4-.\< r4 g4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  f4-. r4 c'4-. r4 | % 15
  g4-.\! r4 d4-. r4 | % 16
  \break
  \mark \default c'4--\mf ees4-- g4-- c'4-- | % 17
  aes4-- ees4-- ees4-- bes4-- | % 18
  aes4-- aes4-- c'4-- bes4-- \breathe | % 19
  g4-- d4-- d4-- aes4-- | % 20
  c'4--\< ees4-- g4-- c'4-- | % 21
  aes4-- ees4-- ees4-- bes4-- \breathe | % 22
  f4-- aes4-- c'4-- g4-- | % 23
  g4--\! d4-- d4-- aes4-- | % 24
  \break
  \mark \default c'2--\f g2-- \breathe | % 25
  aes2-- ees2-- | % 26
  aes2-- c'2-- | % 27
  g2-- d2-- \breathe | % 28
  c'2--\> g2-- | % 29
  f2-- c'2-- | % 30
  g2--^\markup { \italic "rit." } d2-- \breathe | % 31
  c'2--\!\mp g2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Straight eighths" 4 = 126 \mark \default d8->\mf d8-. d8-. d8-. d8-> d8-. a8-. e8-. | % 1
  a8-> a8-. a8-. a8-. a8-> c'8-. a8-. bes8-. | % 2
  g8-> g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 3
  g8-> g8-. g8-. g8-. g8-> d8-. g8-. a8-. \breathe | % 4
  d8-> d8-. d8-. d8-. d8-> d8-. a8-. e8-. | % 5
  a8-> a8-. a8-. a8-. a8-> e8-. a8-. bes8-. | % 6
  a8-> a8-. a8-. a8-. a8-> a8-. e8-. bes8-. | % 7
  d8-> d8-. d8-. d8-. d8-> a8-. d8-. e8-. \breathe | % 8
  \break
  \key f \major \mark \default c'8->\mp c'8-. c'8-. c'8-. c'8-> c'8-. g8-. c'8-. | % 9
  f8-> f8-. f8-. f8-. f8-> c'8-. f8-. g8-. | % 10
  g8-> g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 11
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. c'8-. \breathe | % 12
  f8->\< f8-. f8-. f8-. f8-> f8-. c'8-. g8-. | % 13
  d8-> d8-. d8-. d8-. d8-> a8-. d8-. e8-. | % 14
  bes8-> bes8-. bes8-. bes8-. bes8-> bes8-. f8-. c'8-. | % 15
  f8->\! f8-. f8-. f8-. f8-> c'8-. f8-. g8-. \breathe | % 16
  \break
  \key d \minor \tempo "Più mosso" 4 = 136 \mark \default d8->\f d8-. d8-. d8-. d8-> d8-. a8-. e8-. | % 17
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. c'8-. | % 18
  f8-> f8-. f8-. f8-. f8-> f8-. c'8-. g8-. | % 19
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. c'8-. | % 20
  c'8->\< c'8-. c'8-. c'8-. c'8-> c'8-. g8-. c'8-. \breathe | % 21
  g8-> g8-. g8-. g8-. g8-> d8-. g8-. a8-. | % 22
  g8-> g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 23
  a8->\! a8-. a8-. a8-. a8-> e8-. a8-. bes8-. | % 24
  \break
  \mark \default g8->\ff g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 25
  g8-> g8-. g8-. g8-. g8-> d8-. g8-. a8-. \breathe | % 26
  d8-> d8-. d8-. d8-. d8-> d8-. a8-. e8-. | % 27
  a8-> a8-. a8-. a8-. a8-> e8-. a8-. bes8-. | % 28
  bes8->\> bes8-. bes8-. bes8-. bes8-> bes8-. f8-. c'8-. | % 29
  bes8-> bes8-. bes8-. bes8-. bes8-> d8-. bes8-. c'8-. | % 30
  a8->^\markup { \italic "rit." } a8-. a8-. a8-. a8-> a8-. e8-. bes8-. \breathe | % 31
  d8->\!\mp d8-. d8-. d8-. d8-> a8-. d8-. e8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 81" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "March" 4 = 108 \mark \default c'4-.\mf r4 g4-. r4 | % 1
  c'4-. r4 g4-. r4 | % 2
  aes4-. r4 c'4-. r4 | % 3
  bes4-. r4 f4-. r4 | % 4
  g4-. r4 bes4-. r4 | % 5
  c'4-. r4 g4-. r4 | % 6
  b4-. r4 d4-. r4 | % 7
  c'4-. r4 g4-. r4 | % 8
  \break
  \key ees \major \mark \default ees4-.\f r4 bes4-. r4 | % 9
  ees4-. r4 bes4-. r4 | % 10
  d4-. r4 f4-. r4 | % 11
  f4-. r4 c'4-. r4 | % 12
  g4-.\< r4 d4-. r4 | % 13
  c'4-. r4 ees4-. r4 | % 14
  aes4-. r4 ees4-. r4 | % 15
  ees4-.\! r4 bes4-. r4 | % 16
  \break
  \key c \minor \mark \default ees4-. r4 bes4-. r4 | % 17
  ees4-. r4 g4-. r4 | % 18
  g4-. r4 d4-. r4 | % 19
  c'4-. r4 g4-. r4 | % 20
  aes4-.\< r4 ees4-. r4 | % 21
  f4-. r4 c'4-. r4 | % 22
  f4-. r4 c'4-. r4 | % 23
  g4-.\! r4 d4-. r4 | % 24
  \break
  \mark \default c'4-.\ff r4 g4-. r4 | % 25
  ees4-. r4 bes4-. r4 | % 26
  bes4-. r4 f4-. r4 | % 27
  aes4-. r4 ees4-. r4 | % 28
  f4-.\> r4 c'4-. r4 | % 29
  bes4-. r4 f4-. r4 | % 30
  b4-.^\markup { \italic "rit." } r4 d4-. r4 | % 31
  c'4-.\!\mp r4 g4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Allegro moderato" 4 = 100 \mark \default d2--\mf a2-- | % 1
  a2-- e2-- | % 2
  bes2-- f2-- | % 3
  g2-- \breathe d2-- | % 4
  f2-- a2-- | % 5
  a2-- e2-- | % 6
  a2-- e2-- \breathe | % 7
  d2-- a2-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default a4--\mp r2 | % 9
  a4-- r2 | % 10
  g4-- r2 | % 11
  e4-- r2 | % 12
  d4--\< r2 | % 13
  f4-- r2 | % 14
  g4-- r2 | % 15
  e4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default d2--\mf a2-- | % 17
  c'2-- g2-- | % 18
  a2-- c'2-- | % 19
  c'2-- \breathe g2-- | % 20
  d2--\< a2-- | % 21
  bes2-- f2-- | % 22
  g2-- d2-- \breathe | % 23
  a2--\! e2-- | % 24
  \break
  \mark \default d4--\f f4-- a4-- e4-- | % 25
  d4-- a4-- a4-- e4-- | % 26
  g4-- bes4-- d4-- a4-- \breathe | % 27
  bes4-- d4-- d4-- c'4-- | % 28
  bes4--\> d4-- f4-- c'4-- | % 29
  bes4-- d4-- d4-- c'4-- | % 30
  a4--^\markup { \italic "rit." } cis'4-- e4-- bes4-- \breathe | % 31
  d4--\!\mp a4-- a4-- e4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \major \tempo "Moderato" 4 = 60 \mark \default f2.--\p | % 1
  bes2.-- | % 2
  d2.-- \breathe | % 3
  c'2.-- | % 4
  f2.-- | % 5
  bes2.-- \breathe | % 6
  g2.-- | % 7
  c'2.-- | % 8
  \break
  \mark \default f4--\mp a4-- c'4-- \breathe | % 9
  bes4-- f4-- f4-- | % 10
  d4-- f4-- a4-- | % 11
  c'4-- g4-- g4-- \breathe | % 12
  f4--\< a4-- c'4-- | % 13
  d4-- f4-- f4-- | % 14
  g4-- bes4-- d4-- \breathe | % 15
  c'4--\! g4-- g4-- | % 16
  \break
  \mark \default f4--\mf a4-- c'4-- | % 17
  bes4-- f4-- f4-- \breathe | % 18
  d4-- f4-- a4-- | % 19
  c'4-- g4-- g4-- | % 20
  f4--\< a4-- c'4-- \breathe | % 21
  d4-- f4-- f4-- | % 22
  g4-- bes4-- d4-- | % 23
  c'4--\! g4-- g4-- \breathe | % 24
  \break
  \mark \default f4--\f a4-- c'4-- | % 25
  bes4-- f4-- f4-- | % 26
  d4-- f4-- a4-- \breathe | % 27
  c'4-- g4-- g4-- | % 28
  f4--\> a4-- c'4-- | % 29
  bes4-- f4-- f4-- \breathe | % 30
  e4--^\markup { \italic "rit." } e4-- g4-- | % 31
  f4--\!\mp c'4-- c'4-- | % 32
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
  \key a \major \mark \default a2--\mp e2-- | % 9
  fis2-- cis'2-- | % 10
  b2-- fis2-- | % 11
  e2-- \breathe b2-- | % 12
  a2--\< e2-- | % 13
  d2-- a2-- | % 14
  d2-- a2-- \breathe | % 15
  a2--\! e2-- | % 16
  \break
  \key d \major \tempo "Più mosso" 2 = 56 \mark \default d4--\f fis4-- a4-- e4-- | % 17
  d4-- a4-- a4-- e4-- | % 18
  d4-- fis4-- a4-- e4-- \breathe | % 19
  a4-- e4-- e4-- b4-- | % 20
  a4--\< cis'4-- e4-- b4-- | % 21
  a4-- e4-- e4-- b4-- | % 22
  b4-- d4-- fis4-- cis'4-- \breathe | % 23
  cis'4--\! e4-- e4-- cis'4-- | % 24
  \break
  \mark \default e4-.\ff r4 b4-. r4 | % 25
  e4-. r4 b4-. r4 | % 26
  b4-. r4 fis4-. r4 | % 27
  fis4-. r4 cis'4-. r4 | % 28
  g4-.\> r4 d4-. r4 | % 29
  e4-. r4 b4-. r4 | % 30
  a4-.^\markup { \italic "rit." } r4 e4-. r4 | % 31
  d4-.\!\mp r4 a4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \minor \tempo "Allegro" 4 = 92 \mark \default e1--\mp | % 1
  d1-- | % 2
  c'1-- \breathe | % 3
  b1-- | % 4
  e1-- | % 5
  d1-- \breathe | % 6
  c'1-- | % 7
  b1-- | % 8
  \break
  \mark \default e4-. r4 b4-. r4 | % 9
  d4-. r4 a4-. r4 | % 10
  c'4-. r4 g4-. r4 | % 11
  b4-. r4 fis4-. r4 | % 12
  e4-.\< r4 b4-. r4 | % 13
  d4-. r4 a4-. r4 | % 14
  c'4-. r4 g4-. r4 | % 15
  b4-.\! r4 fis4-. r4 | % 16
  \break
  \mark \default e4--\mf g4-- b4-- fis4-- | % 17
  d4-- a4-- a4-- e4-- | % 18
  c'4-- e4-- g4-- c'4-- \breathe | % 19
  b4-- fis4-- fis4-- c'4-- | % 20
  e4--\< g4-- b4-- fis4-- | % 21
  d4-- a4-- a4-- e4-- \breathe | % 22
  c'4-- e4-- g4-- c'4-- | % 23
  b4--\! fis4-- fis4-- c'4-- | % 24
  \break
  \mark \default e2--\f b2-- \breathe | % 25
  d2-- a2-- | % 26
  c'2-- g2-- | % 27
  b2-- fis2-- \breathe | % 28
  e2--\> b2-- | % 29
  a2-- e2-- | % 30
  b2--^\markup { \italic "rit." } fis2-- \breathe | % 31
  e2--\!\mp b2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Rhumba" 4 = 114 \mark \default bes4.--\mf f8-. bes4.-- c'8-. | % 1
  bes4.-- f8-. bes4-- c'4-- | % 2
  f4.-- c'8-. f4.-- g8-. | % 3
  f4.-- c'8-. f4-- g4-- \breathe | % 4
  bes4.-- f8-. bes4.-- c'8-. | % 5
  bes4.-- f8-. bes4-- c'4-- | % 6
  a4.-- c'8-. a4.-- bes8-. | % 7
  bes4.-- f8-. bes4-- c'4-- \breathe | % 8
  \break
  \mark \default bes4.--\mp f8-. bes4.-- c'8-. | % 9
  d4.-- a8-. d4-- ees4-- | % 10
  ees4.-- bes8-. ees4.-- f8-. | % 11
  c'4.-- g8-. c'4-- c'4-- \breathe | % 12
  f4.--\< c'8-. f4.-- g8-. | % 13
  bes4.-- d8-. bes4-- c'4-- | % 14
  c'4.-- g8-. c'4.-- c'8-. | % 15
  f4.--\! c'8-. f4-- g4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default bes4.--\mf f8-. bes4.-- c'8-. | % 17
  bes4.-- f8-. bes4-- c'4-- | % 18
  f4.-- c'8-. f4.-- g8-. | % 19
  a4.-- c'8-. a4-- bes4-- \breathe | % 20
  bes4.--\< f8-. bes4.-- c'8-. | % 21
  bes4.-- d8-. bes4-- c'4-- | % 22
  c'4.-- g8-. c'4.-- c'8-. | % 23
  f4.--\! c'8-. f4-- g4-- \breathe | % 24
  \break
  \mark \default ees4.--\f bes8-. ees4.-- f8-. | % 25
  c'4.-- g8-. c'4-- c'4-- | % 26
  f4.-- c'8-. f4.-- g8-. | % 27
  bes4.-- f8-. bes4-- c'4-- \breathe | % 28
  ees4.--\> bes8-. ees4.-- f8-. | % 29
  c'4.-- g8-. c'4-- c'4-- | % 30
  a4.--^\markup { \italic "rit." } c'8-. a4.-- bes8-. | % 31
  bes4.--\!\mp f8-. bes4-- c'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 87" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Driving rock" 4 = 112 \mark \default c'8->\mf c'8-. c'8-. c'8-. c'8-> c'8-. g8-. c'8-. | % 1
  f8-> f8-. f8-. f8-. f8-> c'8-. f8-. g8-. | % 2
  d8-> d8-. d8-. d8-. d8-> d8-. a8-. e8-. | % 3
  g8-> g8-. g8-. g8-. g8-> d8-. g8-. a8-. \breathe | % 4
  c'8-> c'8-. c'8-. c'8-. c'8-> c'8-. g8-. c'8-. | % 5
  d8-> d8-. d8-. d8-. d8-> a8-. d8-. e8-. | % 6
  b8-> b8-. b8-. b8-. b8-> b8-. d8-. c'8-. | % 7
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. c'8-. \breathe | % 8
  \break
  \key g \major \mark \default d8->\mp d8-. d8-. d8-. d8-> d8-. a8-. e8-. | % 9
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. c'8-. | % 10
  c'8-> c'8-. c'8-. c'8-. c'8-> c'8-. g8-. c'8-. | % 11
  g8-> g8-. g8-. g8-. g8-> d8-. g8-. a8-. \breathe | % 12
  g8->\< g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 13
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. c'8-. | % 14
  c'8-> c'8-. c'8-. c'8-. c'8-> c'8-. g8-. c'8-. | % 15
  g8->\! g8-. g8-. g8-. g8-> d8-. g8-. a8-. \breathe | % 16
  \break
  \key c \major \mark \default c'8->\f c'8-. c'8-. c'8-. c'8-> c'8-. g8-. c'8-. | % 17
  f8-> f8-. f8-. f8-. f8-> c'8-. f8-. g8-. | % 18
  e8-> e8-. e8-. e8-. e8-> e8-. b8-. f8-. | % 19
  a8-> a8-. a8-. a8-. a8-> e8-. a8-. b8-. \breathe | % 20
  f8->\< f8-. f8-. f8-. f8-> f8-. c'8-. g8-. | % 21
  g8-> g8-. g8-. g8-. g8-> d8-. g8-. a8-. | % 22
  d8-> d8-. d8-. d8-. d8-> d8-. a8-. e8-. | % 23
  g8->\! g8-. g8-. g8-. g8-> d8-. g8-. a8-. \breathe | % 24
  \break
  \mark \default g8->\ff g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 25
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. c'8-. | % 26
  f8-> f8-. f8-. f8-. f8-> f8-. c'8-. g8-. | % 27
  f8-> f8-. f8-. f8-. f8-> a8-. f8-. g8-. \breathe | % 28
  f8->\> f8-. f8-. f8-. f8-> f8-. c'8-. g8-. | % 29
  d8-> d8-. d8-. d8-. d8-> a8-. d8-. e8-. | % 30
  b8->^\markup { \italic "rit." } b8-. b8-. b8-. b8-> b8-. d8-. c'8-. | % 31
  c'8->\!\mp c'8-. c'8-. c'8-. c'8-> g8-. c'8-. c'8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Andante" 4 = 66 \mark \default g1--\p | % 1
  c'1-- | % 2
  a1-- \breathe | % 3
  bes1-- | % 4
  ees1-- | % 5
  c'1-- \breathe | % 6
  d1-- | % 7
  d1-- | % 8
  \break
  \mark \default g4-.\mp r4 d4-. r4 | % 9
  c'4-. r4 g4-. r4 | % 10
  a4-. r4 c'4-. r4 | % 11
  bes4-. r4 f4-. r4 | % 12
  ees4-.\< r4 bes4-. r4 | % 13
  c'4-. r4 g4-. r4 | % 14
  d4-. r4 a4-. r4 | % 15
  d4-.\! r4 a4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default g4--\mf bes4-- d4-- a4-- | % 17
  c'4-- g4-- g4-- c'4-- | % 18
  a4-- a4-- c'4-- bes4-- \breathe | % 19
  bes4-- f4-- f4-- c'4-- | % 20
  ees4--\< g4-- bes4-- f4-- | % 21
  c'4-- g4-- g4-- c'4-- \breathe | % 22
  d4-- fis4-- a4-- ees4-- | % 23
  d4--\! a4-- a4-- ees4-- | % 24
  \break
  \mark \default g2--\f \breathe d2-- | % 25
  c'2-- g2-- | % 26
  f2-- c'2-- \breathe | % 27
  bes2-- f2-- | % 28
  ees2--\> bes2-- | % 29
  c'2-- \breathe g2-- | % 30
  d2--^\markup { \italic "rit." } a2-- | % 31
  g2--\!\mp d2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \minor \tempo "Allegretto" 4 = 86 \mark \default b1--\mp | % 1
  g1-- | % 2
  g1-- \breathe | % 3
  fis1-- | % 4
  b1-- | % 5
  g1-- \breathe | % 6
  e1-- | % 7
  fis1-- | % 8
  \break
  \mark \default b4-. r4 fis4-. r4 | % 9
  g4-. r4 d4-. r4 | % 10
  g4-. r4 b4-. r4 | % 11
  fis4-. r4 cis'4-. r4 | % 12
  b4-.\< r4 fis4-. r4 | % 13
  g4-. r4 d4-. r4 | % 14
  e4-. r4 b4-. r4 | % 15
  fis4-.\! r4 cis'4-. r4 | % 16
  \break
  \mark \default b4--\mf d4-- fis4-- cis'4-- | % 17
  g4-- d4-- d4-- a4-- | % 18
  g4-- g4-- b4-- a4-- \breathe | % 19
  fis4-- cis'4-- cis'4-- g4-- | % 20
  b4--\< d4-- fis4-- cis'4-- | % 21
  g4-- d4-- d4-- a4-- \breathe | % 22
  e4-- g4-- b4-- fis4-- | % 23
  fis4--\! cis'4-- cis'4-- g4-- | % 24
  \break
  \mark \default b2--\f fis2-- \breathe | % 25
  g2-- d2-- | % 26
  g2-- b2-- | % 27
  fis2-- cis'2-- \breathe | % 28
  d2--\> fis2-- | % 29
  g2-- b2-- | % 30
  fis2--^\markup { \italic "rit." } cis'2-- \breathe | % 31
  b2--\!\mp fis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 106 \mark \default ees2--\mf bes2-- | % 1
  aes2-- ees2-- | % 2
  f2-- c'2-- | % 3
  bes2-- \breathe f2-- | % 4
  ees2-- bes2-- | % 5
  f2-- c'2-- | % 6
  bes2-- f2-- \breathe | % 7
  ees2-- bes2-- | % 8
  \break
  \key bes \major \mark \default f4-.\mp r4 c'4-. r4 | % 9
  ees4-. r4 bes4-. r4 | % 10
  ees4-. r4 bes4-. r4 | % 11
  bes4-. r4 f4-. r4 | % 12
  bes4-.\< r4 f4-. r4 | % 13
  ees4-. r4 bes4-. r4 | % 14
  ees4-. r4 bes4-. r4 | % 15
  bes4-.\! r4 f4-. r4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 114 \mark \default ees2--\mf bes2-- | % 17
  aes2-- ees2-- | % 18
  g2-- d2-- | % 19
  c'2-- g2-- \breathe | % 20
  aes2--\< ees2-- | % 21
  bes2-- f2-- | % 22
  f2-- c'2-- | % 23
  bes2--\! f2-- \breathe | % 24
  \break
  \mark \default bes4--\f d4-- f4-- c'4-- | % 25
  ees4-- bes4-- bes4-- f4-- | % 26
  aes4-- c'4-- ees4-- bes4-- | % 27
  aes4-- c'4-- c'4-- bes4-- \breathe | % 28
  aes4--\> c'4-- ees4-- bes4-- | % 29
  f4-- c'4-- c'4-- g4-- | % 30
  bes4--^\markup { \italic "rit." } d4-- f4-- c'4-- | % 31
  ees4--\!\mp bes4-- bes4-- f4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 91" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key e \minor \tempo "Alla marcia" 4 = 106 \mark \default e8-.\mf r8 b8-. r8 | % 1
  e8-. r8 b8-. r8 | % 2
  c'8-. r8 g8-. r8 | % 3
  a8-. r8 e8-. r8 | % 4
  b8-. r8 fis8-. r8 | % 5
  e8-. r8 b8-. r8 | % 6
  dis8-. r8 fis8-. r8 | % 7
  e8-. r8 b8-. r8 | % 8
  \break
  \key g \major \mark \default d8-.\f r8 a8-. r8 | % 9
  g8-. r8 d8-. r8 | % 10
  c'8-. r8 g8-. r8 | % 11
  c'8-. r8 g8-. r8 | % 12
  g8-.\< r8 d8-. r8 | % 13
  c'8-. r8 g8-. r8 | % 14
  g8-. r8 d8-. r8 | % 15
  g8-.\! r8 d8-. r8 | % 16
  \break
  \key e \minor \mark \default e8-. r8 b8-. r8 | % 17
  g8-. r8 d8-. r8 | % 18
  d8-. r8 a8-. r8 | % 19
  g8-. r8 d8-. r8 | % 20
  c'8-.\< r8 e8-. r8 | % 21
  e8-. r8 b8-. r8 | % 22
  a8-. r8 e8-. r8 | % 23
  b8-.\! r8 fis8-. r8 | % 24
  \break
  \mark \default a8-.\ff r8 e8-. r8 | % 25
  c'8-. r8 e8-. r8 | % 26
  b8-. r8 fis8-. r8 | % 27
  e8-. r8 b8-. r8 | % 28
  c'8-.\> r8 g8-. r8 | % 29
  c'8-. r8 e8-. r8 | % 30
  b8-.^\markup { \italic "rit." } r8 fis8-. r8 | % 31
  e8-.\!\mp r8 b8-. r8 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Vivace" 4 = 110 \mark \default a2--\mf e2-- | % 1
  e2-- b2-- | % 2
  f2-- c'2-- | % 3
  d2-- \breathe a2-- | % 4
  a2-- e2-- | % 5
  e2-- b2-- | % 6
  gis2-- b2-- \breathe | % 7
  a2-- e2-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default e4--\mp r2 | % 9
  e4-- r2 | % 10
  d4-- r2 | % 11
  d4-- r2 | % 12
  c'4--\< r2 | % 13
  c'4-- r2 | % 14
  d4-- r2 | % 15
  b4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default a2--\mf e2-- | % 17
  e2-- g2-- | % 18
  g2-- d2-- | % 19
  e2-- b2-- \breathe | % 20
  a2--\< e2-- | % 21
  f2-- c'2-- | % 22
  d2-- a2-- | % 23
  e2--\! b2-- \breathe | % 24
  \break
  \mark \default d4--\f f4-- a4-- e4-- | % 25
  d4-- a4-- a4-- e4-- | % 26
  a4-- c'4-- e4-- b4-- | % 27
  e4-- b4-- b4-- f4-- \breathe | % 28
  f4--\> a4-- c'4-- g4-- | % 29
  d4-- a4-- a4-- e4-- | % 30
  e4--^\markup { \italic "rit." } gis4-- b4-- f4-- | % 31
  c'4--\!\mp e4-- e4-- c'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Adagio" 4 = 62 \mark \default f1--\p | % 1
  bes1-- \breathe | % 2
  d1-- | % 3
  c'1-- \breathe | % 4
  f1-- | % 5
  bes1-- \breathe | % 6
  g1-- | % 7
  c'1-- \breathe | % 8
  \break
  \mark \default f4-.\mp r4 c'4-. r4 | % 9
  d4-. r4 f4-. r4 | % 10
  d4-. r4 a4-. r4 | % 11
  c'4-. r4 g4-. r4 | % 12
  f4-.\< r4 c'4-. r4 | % 13
  bes4-. r4 f4-. r4 | % 14
  bes4-. r4 d4-. r4 | % 15
  c'4-.\! r4 g4-. r4 | % 16
  \break
  \mark \default f4--\mf a4-- c'4-- g4-- | % 17
  d4-- f4-- f4-- e4-- \breathe | % 18
  d4-- f4-- a4-- e4-- | % 19
  c'4-- g4-- g4-- c'4-- \breathe | % 20
  f4--\< a4-- c'4-- g4-- | % 21
  bes4-- f4-- f4-- c'4-- \breathe | % 22
  bes4-- bes4-- d4-- c'4-- | % 23
  c'4--\! g4-- g4-- c'4-- \breathe | % 24
  \break
  \mark \default f2--\f c'2-- | % 25
  bes2-- f2-- \breathe | % 26
  d2-- a2-- | % 27
  c'2-- g2-- \breathe | % 28
  f2--\> c'2-- | % 29
  d2-- f2-- \breathe | % 30
  c'2--^\markup { \italic "rit." } g2-- | % 31
  f2--\!\mp c'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Allegro maestoso" 2 = 50 \mark \default d2.\f d4 | % 1
  a2 a2 | % 2
  b2. b4 | % 3
  b2 \breathe b2 | % 4
  d2. d4 | % 5
  a2 a2 | % 6
  a2. \breathe a4 | % 7
  d1 | % 8
  \break
  \key a \major \mark \default e2--\mp b2-- | % 9
  a2-- e2-- \breathe | % 10
  d2-- a2-- | % 11
  d2-- fis2-- | % 12
  e2--\< b2-- | % 13
  a2-- \breathe cis'2-- | % 14
  d2-- a2-- | % 15
  a2--\! e2-- | % 16
  \break
  \key d \major \tempo "Più mosso" 2 = 54 \mark \default d4--\f fis4-- a4-- e4-- \breathe | % 17
  a4-- e4-- e4-- b4-- | % 18
  a4-- cis'4-- e4-- b4-- | % 19
  a4-- e4-- e4-- b4-- | % 20
  d4--\< fis4-- a4-- e4-- \breathe | % 21
  d4-- fis4-- fis4-- e4-- | % 22
  e4-- g4-- b4-- fis4-- | % 23
  a4--\! e4-- e4-- b4-- | % 24
  \break
  \mark \default g4-.\ff r4 d4-. r4 | % 25
  g4-. r4 d4-. r4 | % 26
  fis4-. r4 a4-. r4 | % 27
  fis4-. r4 cis'4-. r4 | % 28
  g4-.\> r4 d4-. r4 | % 29
  e4-. r4 b4-. r4 | % 30
  a4-.^\markup { \italic "rit." } r4 e4-. r4 | % 31
  d4-.\!\mp r4 a4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Allegretto" 4 = 84 \mark \default e1--\mp | % 1
  c'1-- | % 2
  c'1-- \breathe | % 3
  b1-- | % 4
  e1-- | % 5
  c'1-- \breathe | % 6
  a1-- | % 7
  b1-- | % 8
  \break
  \mark \default e4-. r4 b4-. r4 | % 9
  c'4-. r4 g4-. r4 | % 10
  c'4-. r4 e4-. r4 | % 11
  b4-. r4 fis4-. r4 | % 12
  e4-.\< r4 b4-. r4 | % 13
  c'4-. r4 g4-. r4 | % 14
  a4-. r4 e4-. r4 | % 15
  b4-.\! r4 fis4-. r4 | % 16
  \break
  \mark \default e4--\mf g4-- b4-- fis4-- | % 17
  c'4-- g4-- g4-- c'4-- | % 18
  c'4-- c'4-- e4-- c'4-- \breathe | % 19
  b4-- fis4-- fis4-- c'4-- | % 20
  e4--\< g4-- b4-- fis4-- | % 21
  c'4-- g4-- g4-- c'4-- \breathe | % 22
  a4-- c'4-- e4-- b4-- | % 23
  b4--\! fis4-- fis4-- c'4-- | % 24
  \break
  \mark \default e2--\f b2-- \breathe | % 25
  c'2-- g2-- | % 26
  a2-- e2-- | % 27
  dis2-- fis2-- \breathe | % 28
  e2--\> b2-- | % 29
  a2-- e2-- | % 30
  dis2--^\markup { \italic "rit." } fis2-- \breathe | % 31
  e2--\!\mp b2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \minor \tempo "Andante" 4 = 70 \mark \default a1--\p | % 1
  f1-- | % 2
  a1-- \breathe | % 3
  a1-- | % 4
  d1-- | % 5
  a1-- \breathe | % 6
  gis1-- | % 7
  a1-- | % 8
  \break
  \mark \default f4-.\mp r4 c'4-. r4 | % 9
  d4-. r4 a4-. r4 | % 10
  g4-. r4 d4-. r4 | % 11
  c'4-. r4 g4-. r4 | % 12
  d4-.\< r4 a4-. r4 | % 13
  gis4-. r4 b4-. r4 | % 14
  a4-. r4 e4-. r4 | % 15
  e4-.\! r4 b4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default a4--\f c'4-- e4-- b4-- | % 17
  f4-- c'4-- c'4-- g4-- | % 18
  a4-- c'4-- e4-- b4-- \breathe | % 19
  a4-- e4-- e4-- b4-- | % 20
  d4--\< f4-- a4-- e4-- | % 21
  d4-- a4-- a4-- e4-- \breathe | % 22
  d4-- f4-- a4-- e4-- | % 23
  e4--\! b4-- b4-- f4-- | % 24
  \break
  \mark \default e2.\mf \breathe e4 | % 25
  e4 e4 e2 | % 26
  a2. a4 | % 27
  f4 f4 f2 \breathe | % 28
  d2.\> d4 | % 29
  d2. d4 | % 30
  e2.^\markup { \italic "rit." } \breathe e4 | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 97" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Bossa nova" 4 = 108 \mark \default f4.--\mf c'8-. f4.-- g8-. | % 1
  f4.-- c'8-. f4-- g4-- | % 2
  f4.-- c'8-. f4.-- g8-. | % 3
  c'4.-- g8-. c'4-- c'4-- \breathe | % 4
  f4.-- c'8-. f4.-- g8-. | % 5
  f4.-- c'8-. f4-- g4-- | % 6
  e4.-- g8-. e4.-- f8-. | % 7
  f4.-- c'8-. f4-- g4-- \breathe | % 8
  \break
  \key c \major \mark \default c'4.--\mp g8-. c'4.-- c'8-. | % 9
  a4.-- e8-. a4-- b4-- | % 10
  d4.-- a8-. d4.-- e8-. | % 11
  g4.-- d8-. g4-- a4-- \breathe | % 12
  c'4.--\< g8-. c'4.-- c'8-. | % 13
  d4.-- a8-. d4-- e4-- | % 14
  f4.-- c'8-. f4.-- g8-. | % 15
  c'4.--\! g8-. c'4-- c'4-- \breathe | % 16
  \break
  \key f \major \mark \default f4.--\mf c'8-. f4.-- g8-. | % 17
  f4.-- c'8-. f4-- g4-- | % 18
  f4.-- c'8-. f4.-- g8-. | % 19
  f4.-- c'8-. f4-- g4-- \breathe | % 20
  c'4.--\< e8-. c'4.-- c'8-. | % 21
  c'4.-- e8-. c'4-- c'4-- | % 22
  g4.-- d8-. g4.-- a8-. | % 23
  c'4.--\! g8-. c'4-- c'4-- \breathe | % 24
  \break
  \mark \default f4.--\f c'8-. f4.-- g8-. | % 25
  bes4.-- f8-. bes4-- c'4-- | % 26
  g4.-- d8-. g4.-- a8-. | % 27
  c'4.-- g8-. c'4-- c'4-- \breathe | % 28
  d4.--\> a8-. d4.-- e8-. | % 29
  g4.-- d8-. g4-- a4-- | % 30
  e4.--^\markup { \italic "rit." } g8-. e4.-- f8-. | % 31
  f4.--\!\mp c'8-. f4-- g4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \major \tempo "Moderato" 4 = 60 \mark \default d2.--\p | % 1
  a2.-- | % 2
  b2.-- \breathe | % 3
  fis2.-- | % 4
  g2.-- | % 5
  d2.-- \breathe | % 6
  g2.-- | % 7
  a2.-- | % 8
  \break
  \mark \default d4--\mp fis4-- a4-- \breathe | % 9
  a4-- e4-- e4-- | % 10
  b4-- d4-- fis4-- | % 11
  fis4-- cis'4-- cis'4-- \breathe | % 12
  b4--\< b4-- d4-- | % 13
  d4-- a4-- a4-- | % 14
  g4-- b4-- d4-- \breathe | % 15
  a4--\! e4-- e4-- | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default d4--\mf fis4-- a4-- | % 17
  a4-- e4-- e4-- \breathe | % 18
  b4-- d4-- fis4-- | % 19
  fis4-- cis'4-- cis'4-- | % 20
  b4--\< b4-- d4-- \breathe | % 21
  d4-- a4-- a4-- | % 22
  g4-- b4-- d4-- | % 23
  a4--\! e4-- e4-- \breathe | % 24
  \break
  \mark \default d4--\f fis4-- a4-- | % 25
  a4-- e4-- e4-- | % 26
  b4-- d4-- fis4-- \breathe | % 27
  a4-- cis'4-- cis'4-- | % 28
  g4--\> b4-- d4-- | % 29
  d4-- a4-- a4-- \breathe | % 30
  a4--^\markup { \italic "rit." } cis'4-- e4-- | % 31
  d4--\!\mp a4-- a4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { String Bass — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Moderato" 4 = 88 \mark \default e1--\mp | % 1
  c'1-- | % 2
  a1-- \breathe | % 3
  b1-- | % 4
  e1-- | % 5
  c'1-- \breathe | % 6
  a1-- | % 7
  b1-- | % 8
  \break
  \mark \default e4-. r4 b4-. r4 | % 9
  c'4-. r4 g4-. r4 | % 10
  a4-. r4 e4-. r4 | % 11
  b4-. r4 fis4-. r4 | % 12
  e4-.\< r4 b4-. r4 | % 13
  c'4-. r4 g4-. r4 | % 14
  a4-. r4 e4-. r4 | % 15
  b4-.\! r4 fis4-. r4 | % 16
  \break
  \mark \default e4--\mf g4-- b4-- fis4-- | % 17
  c'4-- g4-- g4-- c'4-- | % 18
  a4-- c'4-- e4-- b4-- \breathe | % 19
  b4-- fis4-- fis4-- c'4-- | % 20
  e4--\< g4-- b4-- fis4-- | % 21
  c'4-- g4-- g4-- c'4-- \breathe | % 22
  a4-- c'4-- e4-- b4-- | % 23
  b4--\! fis4-- fis4-- c'4-- | % 24
  \break
  \mark \default e2--\f b2-- \breathe | % 25
  c'2-- g2-- | % 26
  c'2-- e2-- | % 27
  b2-- fis2-- \breathe | % 28
  e2--\> b2-- | % 29
  a2-- e2-- | % 30
  b2--^\markup { \italic "rit." } fis2-- \breathe | % 31
  e2--\!\mp b2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key a \minor \tempo "Alla marcia" 4 = 116 \mark \default a8-.\mf r8 e8-. r8 | % 1
  a8-. r8 e8-. r8 | % 2
  d8-. r8 a8-. r8 | % 3
  d8-. r8 a8-. r8 | % 4
  a8-. r8 e8-. r8 | % 5
  a8-. r8 e8-. r8 | % 6
  gis8-. r8 b8-. r8 | % 7
  a8-. r8 e8-. r8 | % 8
  \break
  \key c \major \mark \default g8-.\f r8 d8-. r8 | % 9
  c'8-. r8 g8-. r8 | % 10
  f8-. r8 c'8-. r8 | % 11
  f8-. r8 c'8-. r8 | % 12
  c'8-.\< r8 g8-. r8 | % 13
  f8-. r8 c'8-. r8 | % 14
  f8-. r8 c'8-. r8 | % 15
  c'8-.\! r8 g8-. r8 | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 125 \mark \default a8-. r8 e8-. r8 | % 17
  a8-. r8 e8-. r8 | % 18
  e8-. r8 g8-. r8 | % 19
  c'8-. r8 g8-. r8 | % 20
  g8-.\< r8 d8-. r8 | % 21
  g8-. r8 d8-. r8 | % 22
  d8-. r8 a8-. r8 | % 23
  e8-.\! r8 b8-. r8 | % 24
  \break
  \mark \default g8-.\ff r8 d8-. r8 | % 25
  g8-. r8 d8-. r8 | % 26
  c'8-. r8 g8-. r8 | % 27
  a8-. r8 e8-. r8 | % 28
  f8-.\> r8 c'8-. r8 | % 29
  b8-. r8 d8-. r8 | % 30
  e8-.^\markup { \italic "rit." } r8 b8-. r8 | % 31
  a8-.\!\mp r8 e8-. r8 | % 32
 \bar "|." } }
 } }

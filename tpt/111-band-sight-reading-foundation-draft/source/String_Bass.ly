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

\bookpart { \header { title = "No. 1" instrument = \markup { String Bass — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 66 \mark \default bes1--\p | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Adagio" 4 = 58 \mark \default ees1--\p | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { String Bass — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default f1--\mp | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef bass \compressMMRests \time 2/2 \key bes \major \tempo "March" 2 = 54 \mark \default bes4-.\mf r4 f4-. r4 | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { String Bass — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default f1--\p | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Allegretto" 4 = 104 \mark \default ees2--\mf bes2-- | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { String Bass — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Lento" 4 = 54 \mark \default f1--\pp | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { String Bass — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef bass \compressMMRests \time 2/2 \key bes \major \tempo "Allegro" 2 = 58 \mark \default bes1--\mf | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default f4--\mf a4-- a4-- g4-- | % 1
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
 \bar "|." }
 } }

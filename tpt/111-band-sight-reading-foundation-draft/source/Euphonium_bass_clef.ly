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

\bookpart { \header { title = "No. 1" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a2--\mp f2-- | % 9
  ees1-- \breathe | % 10
  g2-- bes4 bes4 | % 11
  bes4 bes4 bes2-- \breathe | % 12
  bes1--\< | % 13
  bes2-- g4 g4 \breathe | % 14
  ees4 ees4 g2-- | % 15
  a2--\! a4 a4 \breathe | % 16
  \break
  \mark \default f2--\f f2-- | % 17
  g1-- \breathe | % 18
  f2-- a4 a4 | % 19
  bes4 bes4 g2-- \breathe | % 20
  g1--\< | % 21
  f2-- a4 a4 \breathe | % 22
  ees4 ees4 g2-- | % 23
  a2--\! a4 a4 \breathe | % 24
  \break
  \mark \default f2\mf f2 | % 25
  g1 \breathe | % 26
  g2 g2 | % 27
  a1 \breathe | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 \breathe | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes,4-.\mp r4 bes,4-. | % 9
  r4 bes,4-. r4 bes,4-. | % 10
  r4 c4-. r4 c4-. | % 11
  r4 bes,4-. r4 bes,4-. | % 12
  r4 c4-.\< r4 c4-. | % 13
  r4 bes,4-. r4 bes,4-. | % 14
  r4 aes,4-. r4 aes,4-. | % 15
  r4 f,4-.\! r4 f,4-. | % 16
  \break
  \mark \default ees4\mf d4 ees4 ees4 | % 17
  d4 ees4 c4 c4 \breathe | % 18
  c2 c4 d4 | % 19
  d4 ees4 d2 \breathe | % 20
  ees4\< f4 g2 | % 21
  g2 \breathe ees2 | % 22
  ees2 f2 \breathe | % 23
  f4\! g4 f2 | % 24
  \break
  \mark \default ees1\f \breathe | % 25
  d2 c2 | % 26
  c1 \breathe | % 27
  d1 | % 28
  ees1\> \breathe | % 29
  ees1 | % 30
  f2^\markup { \italic "rit." } \breathe ees2 | % 31
  ees1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f1\mp | % 9
  f1 | % 10
  f4 g4 f4 g4 \breathe | % 11
  g1 | % 12
  f1\< | % 13
  f1 \breathe | % 14
  f2 g4 e4 | % 15
  e2\! g2 | % 16
  \break
  \mark \default f1\mf \breathe | % 17
  f1 | % 18
  f4 g4 f4 g4 | % 19
  g1 \breathe | % 20
  f1\< | % 21
  f1 | % 22
  f2 \breathe g4 e4 | % 23
  e2\! g2 | % 24
  \break
  \mark \default f1\f \breathe | % 25
  f1 | % 26
  f4 g4 f4 g4 | % 27
  g1 \breathe | % 28
  f4\> g4 f2 | % 29
  f4 g4 a4 g4 | % 30
  g2^\markup { \italic "rit." } \breathe f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef bass \compressMMRests \time 2/2 \key bes \major \tempo "March" 2 = 54 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default f2--\f f2-- | % 9
  f1-- | % 10
  a2-- f4 f4 \breathe | % 11
  f4 f4 a2-- | % 12
  bes1--\< | % 13
  g2-- bes4 bes4 \breathe | % 14
  ees4 ees4 g2-- | % 15
  a2--\! a4 a4 | % 16
  \break
  \mark \default f2-- f2-- \breathe | % 17
  f1-- | % 18
  a2-- f4 f4 | % 19
  f4 f4 a2-- \breathe | % 20
  bes1--\< | % 21
  g2-- bes4 bes4 | % 22
  ees4 ees4 g2-- \breathe | % 23
  a2--\! a4 a4 | % 24
  \break
  \mark \default f4\ff f4 f4 f4 | % 25
  f4 f4 f2-- \breathe | % 26
  ees2-- ees4 ees4 | % 27
  g4 g4 g4 g4 | % 28
  bes1--\> \breathe | % 29
  g2-- g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 f4-.\mp r4 f4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \mark \default f2\f e4 c4 | % 17
  c4 c4 c2 \breathe | % 18
  d4 c4 c4 d4 | % 19
  c4 d4 f2 \breathe | % 20
  f2\< f2 | % 21
  f2 g2 \breathe | % 22
  f2 e2 | % 23
  e2\! f4 a4 \breathe | % 24
  \break
  \mark \default f2\mf e2 | % 25
  e2 f2 \breathe | % 26
  f2 g2 | % 27
  e1 \breathe | % 28
  f1\> | % 29
  f1 \breathe | % 30
  e2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Allegretto" 4 = 104 \mark \default bes,4--\mf bes,2-- bes,4-- | % 1
  c4-- c2-- c4-- | % 2
  c4-- c2-- \breathe c4-- | % 3
  bes,4-- bes,2-- bes,4-- | % 4
  bes,4-- bes,2-- bes,4-- | % 5
  bes,4-- bes,2-- \breathe bes,4-- | % 6
  bes,4-- bes,2-- bes,4-- | % 7
  bes,4-- bes,2-- bes,4-- | % 8
  \break
  \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \mark \default ees2-- ees2-- | % 17
  g1-- | % 18
  f2-- f4 f4 \breathe | % 19
  ees4 ees4 g2-- | % 20
  g1--\< | % 21
  ees2-- ees4 ees4 \breathe | % 22
  aes4 aes4 f2-- | % 23
  f2--\! f4 f4 | % 24
  \break
  \mark \default ees4\f ees4 g4 g4 \breathe | % 25
  ees4 ees4 ees2-- | % 26
  aes2-- f4 f4 | % 27
  f4 f4 f4 f4 \breathe | % 28
  ees1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Lento" 4 = 54 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 a,2--\p a,4-- | % 9
  r4 a,2-- a,4-- | % 10
  r4 bes,2-- bes,4-- | % 11
  r4 c2-- c4-- | % 12
  r4 c2--\< c4-- | % 13
  r4 bes,2-- bes,4-- | % 14
  r4 c2-- c4-- | % 15
  r4 c2--\! c4-- | % 16
  \break
  \mark \default r4 a,4-.\mp r4 a,4-. | % 17
  r4 a,4-. r4 a,4-. | % 18
  r4 a,4-. r4 a,4-. | % 19
  r4 a,4-. r4 a,4-. | % 20
  r4 bes,4-.\< r4 bes,4-. | % 21
  r4 bes,4-. r4 bes,4-. | % 22
  r4 bes,4-. r4 bes,4-. | % 23
  r4 c4-.\! r4 c4-. | % 24
  \break
  \mark \default R1*4/4 | % 25
  R1*4/4 | % 26
  R1*4/4 | % 27
  R1*4/4 | % 28
  R1*4/4 | % 29
  R1*4/4 | % 30
  R1*4/4 | % 31
  R1*4/4 | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Open with a big, proud brass sound, answer softly in the woodwinds, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests \time 2/2 \key ees \major \tempo "Maestoso" 2 = 50 \mark \default g4\f g4 g2 | % 1
  g1 | % 2
  aes4 aes4 aes2 \breathe | % 3
  bes1 | % 4
  bes2 bes2 | % 5
  bes1 \breathe | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
  \break
  \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \mark \default ees2-- g2-- | % 17
  bes4 bes4 bes2-- | % 18
  f2-- \breathe f4 f4 | % 19
  g4 g4 g4 g4 | % 20
  g1--\< \breathe | % 21
  aes4 aes4 aes4 aes4 | % 22
  aes4 aes4 f2-- | % 23
  f2--\! \breathe f4 f4 | % 24
  \break
  \mark \default ees4\ff ees4 ees4 ees4 | % 25
  g4 g4 g2-- \breathe | % 26
  aes2-- aes4 aes4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  ees1--\> \breathe | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp \breathe g4 g4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef bass \compressMMRests \time 2/2 \key bes \major \tempo "Allegro" 2 = 58 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default f1\mf | % 9
  f1 | % 10
  g2 f2 \breathe | % 11
  f1 | % 12
  f4\< ees4 f2 | % 13
  f2 ees2 \breathe | % 14
  ees2 d4 ees4 | % 15
  f2\! g2 | % 16
  \break
  \mark \default f1\f \breathe | % 17
  f1 | % 18
  g2 f2 | % 19
  f1 \breathe | % 20
  f4\< ees4 f2 | % 21
  f2 ees2 | % 22
  ees2 d4 ees4 \breathe | % 23
  f2\! g2 | % 24
  \break
  \mark \default f1\ff | % 25
  f1 \breathe | % 26
  g2 f2 | % 27
  f1 | % 28
  f2\> g4 a4 \breathe | % 29
  g4 f4 g4 a4 | % 30
  a2^\markup { \italic "rit." } bes4 bes4 | % 31
  bes1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default a1--\mf | % 1
  a1-- | % 2
  a1-- \breathe | % 3
  g1-- | % 4
  a1-- | % 5
  a1-- \breathe | % 6
  g1-- | % 7
  a1-- | % 8
  \break
  \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \mark \default a2--\f a2-- | % 17
  f4 f4 f2-- | % 18
  f2-- \breathe f4 f4 | % 19
  e4 e4 e4 e4 | % 20
  f1--\< \breathe | % 21
  f4 f4 f4 f4 | % 22
  bes4 bes4 g2-- | % 23
  e2--\! \breathe e4 e4 | % 24
  \break
  \mark \default a4\ff a4 f4 f4 | % 25
  a4 a4 a2-- \breathe | % 26
  a2-- a4 a4 | % 27
  a4 a4 a4 a4 | % 28
  bes1--\> \breathe | % 29
  g2-- bes4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp \breathe a4 a4 | % 32
 \bar "|." }
 } }

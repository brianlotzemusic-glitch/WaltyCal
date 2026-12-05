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

\bookpart { \header { title = "No. 1" instrument = \markup { Clarinet in B\flat 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 72 \mark \default r4 g4-.\mp r4 g4-. | % 1
  r4 g4-. r4 g4-. | % 2
  r4 a4-. r4 a4-. | % 3
  r4 a4-. r4 a4-. | % 4
  r4 b4-. r4 b4-. | % 5
  r4 g4-. r4 g4-. | % 6
  r4 g4-. r4 g4-. | % 7
  r4 g4-. r4 g4-. | % 8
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
  \mark \default b4--\f b2-- b4-- | % 17
  d'4-- d'2-- d'4-- \breathe | % 18
  d'4-- d'2-- d'4-- | % 19
  b4-- b2-- b4-- \breathe | % 20
  c'4-- c'2-- c'4-- | % 21
  c'4-- c'2-- c'4-- \breathe | % 22
  a4-- a2-- a4-- | % 23
  b4-- b2-- b4-- \breathe | % 24
  \break
  \mark \default g2 a2 | % 25
  b1 \breathe | % 26
  f2 g2 | % 27
  a1 \breathe | % 28
  a4\> a4 g2 | % 29
  f4 a4 d'2 \breathe | % 30
  g2^\markup { \italic "rit." } d'2 | % 31
  c'1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a4\mp g4 f2 | % 9
  a1 | % 10
  g4 f4 e2 \breathe | % 11
  g1 | % 12
  a4\< bes4 c'2 | % 13
  bes4 c'4 d'2 \breathe | % 14
  d'4 c'4 bes2 | % 15
  c'1\! | % 16
  \break
  \mark \default c'1--\f \breathe | % 17
  c'1-- | % 18
  c'1-- | % 19
  a1-- \breathe | % 20
  a1-- | % 21
  bes1-- | % 22
  bes1-- \breathe | % 23
  c'1-- | % 24
  \break
  \mark \default a2 bes2 | % 25
  c'1 \breathe | % 26
  g2 a2 | % 27
  bes1 | % 28
  d'4\> d'4 c'2 \breathe | % 29
  bes4 a4 g2 | % 30
  c'2^\markup { \italic "rit." } g2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Clarinet in B\flat 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Adagio" 4 = 60 \mark \default g4--\mp g2-- g4-- | % 1
  a4-- a2-- \breathe a4-- | % 2
  a4-- a2-- a4-- | % 3
  g4-- g2-- \breathe g4-- | % 4
  g4-- g2-- g4-- | % 5
  a4-- a2-- \breathe a4-- | % 6
  a4-- a2-- a4-- | % 7
  b4-- b2-- \breathe b4-- | % 8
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
  \mark \default g1--\f | % 17
  a1-- \breathe | % 18
  b1-- | % 19
  c'1-- \breathe | % 20
  c'1-- | % 21
  d'1-- \breathe | % 22
  c'1-- | % 23
  a1-- \breathe | % 24
  \break
  \mark \default g2 fis2 | % 25
  g1 \breathe | % 26
  fis2 e2 | % 27
  fis1 \breathe | % 28
  e4\> a4 d'2 | % 29
  c'4 b4 a2 \breathe | % 30
  d'2^\markup { \italic "rit." } a2 | % 31
  g1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the long notes full and connected and keep the half-note pulse steady. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 80 \mark \default g'1--\mp | % 1
  a'1-- \breathe | % 2
  a'1-- | % 3
  g'1-- \breathe | % 4
  g'1-- | % 5
  a'1-- \breathe | % 6
  g'1-- | % 7
  g'1-- | % 8
  \break
  \mark \default r4 c'2-- c'4-- | % 9
  r4 d'2-- d'4-- | % 10
  r4 b2-- b4-- | % 11
  r4 c'2-- c'4-- | % 12
  r4 c'2--\< c'4-- | % 13
  r4 a2-- a4-- | % 14
  r4 a2-- a4-- | % 15
  r4 b2--\! b4-- | % 16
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
  \mark \default e'1\f | % 25
  g'1 \breathe | % 26
  d'1 | % 27
  f'1 \breathe | % 28
  a'2\> g'2 | % 29
  f'2 d''2 \breathe | % 30
  g'2^\markup { \italic "rit." } d''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Clarinet in B\flat 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a4--\mp a2-- a4-- | % 9
  a4-- a2-- a4-- | % 10
  bes4-- bes2-- \breathe bes4-- | % 11
  bes4-- bes2-- bes4-- | % 12
  d'4--\< d'2-- d'4-- | % 13
  d'4-- d'2-- \breathe d'4-- | % 14
  c'4-- c'2-- c'4-- | % 15
  c'4--\! c'2-- c'4-- | % 16
  \break
  \mark \default a2\f \breathe a4 g4 | % 17
  f2 a2 | % 18
  c'2 c'4 bes4 \breathe | % 19
  a2 c'2 | % 20
  d'2 d'4 c'4 | % 21
  bes2 \breathe d'2 | % 22
  d'2 c'4 bes4 | % 23
  c'1 | % 24
  \break
  \mark \default r4 a2-- a4-- | % 25
  r4 a2-- a4-- | % 26
  r4 bes2-- bes4-- | % 27
  r4 c'2-- c'4-- | % 28
  r4 d'2--\> d'4-- | % 29
  r4 d'2-- d'4-- | % 30
  r4 c'2--^\markup { \italic "rit." } c'4-- | % 31
  r4 c'2--\!\mp c'4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 76 \mark \default b4\mp a4 g4 g4 | % 1
  b1 \breathe | % 2
  d'4 c'4 b4 b4 | % 3
  d'1 \breathe | % 4
  b2 g4 g4 | % 5
  b1 \breathe | % 6
  d'4 c'4 b4 a4 | % 7
  g1 | % 8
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
  \mark \default b4--\f b2-- b4-- | % 17
  b4-- b2-- b4-- \breathe | % 18
  b4-- b2-- b4-- | % 19
  b4-- b2-- b4-- \breathe | % 20
  c'4-- c'2-- c'4-- | % 21
  c'4-- c'2-- c'4-- \breathe | % 22
  c'4-- c'2-- c'4-- | % 23
  d'4-- d'2-- d'4-- \breathe | % 24
  \break
  \mark \default b2 a2 | % 25
  g2 g2 \breathe | % 26
  a2 g2 | % 27
  fis2 fis2 \breathe | % 28
  e4\> g4 b4 d'4 | % 29
  c'4 b4 b4 a4 \breathe | % 30
  d'2^\markup { \italic "rit." } a2 | % 31
  g1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Clarinet in B\flat 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Adagio" 4 = 66 \mark \default r4 g'4-.\mp r4 g'4-. | % 1
  r4 g'4-. r4 g'4-. | % 2
  r4 g'4-. r4 g'4-. | % 3
  r4 g'4-. r4 g'4-. | % 4
  r4 g'4-. r4 g'4-. | % 5
  r4 g'4-. r4 g'4-. | % 6
  r4 g'4-. r4 g'4-. | % 7
  r4 g'4-. r4 g'4-. | % 8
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
  \mark \default b4--\f b2-- b4-- | % 17
  g4-- g2-- \breathe g4-- | % 18
  g4-- g2-- g4-- | % 19
  g4-- g2-- \breathe g4-- | % 20
  g4-- g2-- g4-- | % 21
  a4-- a2-- \breathe a4-- | % 22
  d'4-- d'2-- d'4-- | % 23
  b4-- b2-- \breathe b4-- | % 24
  \break
  \mark \default g2 a2 | % 25
  b1 \breathe | % 26
  f2 g2 | % 27
  a1 \breathe | % 28
  a4\> a4 g2 | % 29
  f4 a4 d'2 \breathe | % 30
  g2^\markup { \italic "rit." } d'2 | % 31
  c'1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Moderato" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default b4\mp c'4 d'4 e'4 | % 9
  c'1 | % 10
  a4 b4 c'4 d'4 \breathe | % 11
  b1 | % 12
  b4\< a4 g4 fis4 | % 13
  c'4 b4 a4 g4 \breathe | % 14
  e4 g4 a4 c'4 | % 15
  d'1\! | % 16
  \break
  \mark \default g1--\f \breathe | % 17
  a1-- | % 18
  b1-- | % 19
  c'1-- \breathe | % 20
  c'1-- | % 21
  b1-- | % 22
  c'1-- \breathe | % 23
  a1-- | % 24
  \break
  \mark \default b2 a2 | % 25
  g2 \breathe fis2 | % 26
  a2 g2 | % 27
  fis2 e2 \breathe | % 28
  e4\> g4 b4 d'4 | % 29
  c'4 b4 b4 a4 | % 30
  d'2^\markup { \italic "rit." } \breathe a2 | % 31
  g1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Clarinet in B\flat 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 84 \mark \default c'4--\mp c'2-- c'4-- | % 1
  c'4-- c'2-- c'4-- | % 2
  d'4-- d'2-- \breathe d'4-- | % 3
  d'4-- d'2-- d'4-- | % 4
  c'4-- c'2-- c'4-- \breathe | % 5
  c'4-- c'2-- c'4-- | % 6
  c'4-- c'2-- c'4-- | % 7
  c'4-- c'2-- \breathe c'4-- | % 8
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
  \mark \default c'1--\f | % 17
  c'1-- | % 18
  c'1-- \breathe | % 19
  c'1-- | % 20
  d'1-- | % 21
  d'1-- \breathe | % 22
  g1-- | % 23
  g1-- | % 24
  \break
  \mark \default a2 \breathe bes2 | % 25
  c'1 | % 26
  g2 a2 \breathe | % 27
  bes1 | % 28
  d'4\> d'4 c'2 | % 29
  bes4 a4 g2 \breathe | % 30
  c'2^\markup { \italic "rit." } g2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Moderato" 4 = 96 \mark \default g1--\mp | % 1
  a1-- | % 2
  a1-- \breathe | % 3
  b1-- | % 4
  c'1-- | % 5
  a1-- \breathe | % 6
  g1-- | % 7
  g1-- | % 8
  \break
  \mark \default r4 b2-- b4-- | % 9
  r4 a2-- a4-- | % 10
  r4 a2-- a4-- | % 11
  r4 c'2-- c'4-- | % 12
  r4 c'2--\< c'4-- | % 13
  r4 a2-- a4-- | % 14
  r4 a2-- a4-- | % 15
  r4 b2--\! b4-- | % 16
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
  \mark \default g'2\f f'2 | % 25
  e'1 | % 26
  f'2 \breathe e'2 | % 27
  d'1 | % 28
  a'4\> a'4 g'2 \breathe | % 29
  f'4 a'4 d''2 | % 30
  g'2^\markup { \italic "rit." } d''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
 } }

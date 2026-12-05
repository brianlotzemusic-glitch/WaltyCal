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

\bookpart { \header { title = "No. 1" instrument = \markup { Trumpet in B\flat 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'1--\mp | % 9
  g'1-- \breathe | % 10
  a'1-- | % 11
  a'1-- \breathe | % 12
  b'1--\< | % 13
  c''1-- \breathe | % 14
  c''1-- | % 15
  b'1--\! \breathe | % 16
  \break
  \mark \default b'4--\f b'2-- b'4-- | % 17
  d''4-- d''2-- d''4-- \breathe | % 18
  d''4-- d''2-- d''4-- | % 19
  b'4-- b'2-- b'4-- \breathe | % 20
  c''4-- c''2-- c''4-- | % 21
  c''4-- c''2-- c''4-- \breathe | % 22
  a'4-- a'2-- a'4-- | % 23
  b'4-- b'2-- b'4-- \breathe | % 24
  \break
  \mark \default g'2 a'2 | % 25
  b'1 \breathe | % 26
  f'2 g'2 | % 27
  a'1 \breathe | % 28
  a'4\> a'4 g'2 | % 29
  f'4 a'4 d''2 \breathe | % 30
  g'2^\markup { \italic "rit." } d''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 88 \mark \default r4 a'2--\mp a'4-- | % 1
  r4 a'2-- a'4-- | % 2
  r4 bes'2-- bes'4-- | % 3
  r4 c''2-- c''4-- | % 4
  r4 c''2-- c''4-- | % 5
  r4 c''2-- c''4-- | % 6
  r4 c''2-- c''4-- | % 7
  r4 c''2-- c''4-- | % 8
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
  \mark \default c''1--\f | % 17
  c''1-- | % 18
  c''1-- \breathe | % 19
  a'1-- | % 20
  a'1-- | % 21
  bes'1-- \breathe | % 22
  bes'1-- | % 23
  c''1-- | % 24
  \break
  \mark \default a'2 \breathe bes'2 | % 25
  c''1 | % 26
  g'2 a'2 \breathe | % 27
  bes'1 | % 28
  d''4\> d''4 c''2 | % 29
  bes'4 a'4 g'2 \breathe | % 30
  c''2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Trumpet in B\flat 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'4\mp a'4 g'2 | % 9
  a'2 \breathe fis'4 e'4 | % 10
  fis'4 g'4 fis'2 \breathe | % 11
  g'2 e'4 d'4 | % 12
  g'4\< fis'4 g'2 \breathe | % 13
  a'4 g'4 a'2 | % 14
  b'4 c''4 c''2 \breathe | % 15
  a'1\! | % 16
  \break
  \mark \default g'1--\f \breathe | % 17
  a'1-- | % 18
  b'1-- \breathe | % 19
  c''1-- | % 20
  c''1-- \breathe | % 21
  d''1-- | % 22
  c''1-- \breathe | % 23
  a'1-- | % 24
  \break
  \mark \default g'2 \breathe fis'2 | % 25
  g'1 \breathe | % 26
  fis'2 e'2 | % 27
  fis'1 \breathe | % 28
  e'4\> a'4 d''2 | % 29
  c''4 b'4 a'2 \breathe | % 30
  d''2^\markup { \italic "rit." } a'2 | % 31
  g'1\!\mp | % 32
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
  \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \mark \default r4 g'4-.\f r4 g'4-. | % 17
  r4 a'4-. r4 a'4-. | % 18
  r4 g'4-. r4 g'4-. | % 19
  r4 c''4-. r4 c''4-. | % 20
  r4 a'4-. r4 a'4-. | % 21
  r4 g'4-. r4 g'4-. | % 22
  r4 a'4-. r4 a'4-. | % 23
  r4 b'4-. r4 b'4-. | % 24
  \break
  \mark \default e'1 | % 25
  g'1 \breathe | % 26
  d'1 | % 27
  f'1 \breathe | % 28
  a'2\> g'2 | % 29
  f'2 d''2 \breathe | % 30
  g'2^\markup { \italic "rit." } d''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Trumpet in B\flat 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default r4 c'4-.\mp r4 c'4-. | % 1
  r4 c'4-. r4 c'4-. | % 2
  r4 c'4-. r4 c'4-. | % 3
  r4 c'4-. r4 c'4-. | % 4
  r4 c'4-. r4 c'4-. | % 5
  r4 c'4-. r4 c'4-. | % 6
  r4 c'4-. r4 c'4-. | % 7
  r4 c'4-. r4 c'4-. | % 8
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
  \mark \default a'2\f a'4 g'4 | % 17
  f'2 a'2 | % 18
  c''2 \breathe c''4 bes'4 | % 19
  a'2 c''2 | % 20
  d''2 d''4 c''4 \breathe | % 21
  bes'2 d''2 | % 22
  d''2 c''4 bes'4 | % 23
  c''1 | % 24
  \break
  \mark \default r4 a'2-- a'4-- | % 25
  r4 a'2-- a'4-- | % 26
  r4 bes'2-- bes'4-- | % 27
  r4 c''2-- c''4-- | % 28
  r4 d''2--\> d''4-- | % 29
  r4 d''2-- d''4-- | % 30
  r4 c''2--^\markup { \italic "rit." } c''4-- | % 31
  r4 c''2--\!\mp c''4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default b'1--\mp | % 9
  b'1-- \breathe | % 10
  c''1-- | % 11
  d''1-- \breathe | % 12
  d''1--\< | % 13
  c''1-- \breathe | % 14
  c''1-- | % 15
  a'1--\! \breathe | % 16
  \break
  \mark \default b'4--\f b'2-- b'4-- | % 17
  b'4-- b'2-- b'4-- \breathe | % 18
  b'4-- b'2-- b'4-- | % 19
  b'4-- b'2-- b'4-- \breathe | % 20
  c''4-- c''2-- c''4-- | % 21
  c''4-- c''2-- c''4-- \breathe | % 22
  c''4-- c''2-- c''4-- | % 23
  d''4-- d''2-- d''4-- \breathe | % 24
  \break
  \mark \default b'2 a'2 | % 25
  g'2 g'2 \breathe | % 26
  a'2 g'2 | % 27
  fis'2 fis'2 \breathe | % 28
  e'4\> g'4 b'4 d''4 | % 29
  c''4 b'4 b'4 a'4 \breathe | % 30
  d''2^\markup { \italic "rit." } a'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Trumpet in B\flat 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Adagio" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'1--\mp | % 9
  g'1-- \breathe | % 10
  a'1-- | % 11
  a'1-- \breathe | % 12
  g'1--\< | % 13
  c''1-- \breathe | % 14
  a'1-- | % 15
  b'1--\! \breathe | % 16
  \break
  \mark \default b'4--\f b'2-- b'4-- | % 17
  g'4-- g'2-- \breathe g'4-- | % 18
  g'4-- g'2-- g'4-- | % 19
  g'4-- g'2-- \breathe g'4-- | % 20
  g'4-- g'2-- g'4-- | % 21
  a'4-- a'2-- \breathe a'4-- | % 22
  d''4-- d''2-- d''4-- | % 23
  b'4-- b'2-- \breathe b'4-- | % 24
  \break
  \mark \default g'2 a'2 | % 25
  b'1 \breathe | % 26
  f'2 g'2 | % 27
  a'1 \breathe | % 28
  a'4\> a'4 g'2 | % 29
  f'4 a'4 d''2 \breathe | % 30
  g'2^\markup { \italic "rit." } d''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Moderato" 4 = 84 \mark \default r4 b'2--\mp b'4-- | % 1
  r4 c''2-- c''4-- | % 2
  r4 a'2-- a'4-- | % 3
  r4 b'2-- b'4-- | % 4
  r4 b'2-- b'4-- | % 5
  r4 c''2-- c''4-- | % 6
  r4 d''2-- d''4-- | % 7
  r4 b'2-- b'4-- | % 8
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
  \mark \default g'1--\f | % 17
  a'1-- | % 18
  b'1-- \breathe | % 19
  c''1-- | % 20
  c''1-- | % 21
  b'1-- \breathe | % 22
  c''1-- | % 23
  a'1-- | % 24
  \break
  \mark \default b'2 \breathe a'2 | % 25
  g'2 fis'2 | % 26
  a'2 g'2 \breathe | % 27
  fis'2 e'2 | % 28
  e'4\> g'4 b'4 d''4 | % 29
  c''4 b'4 b'4 a'4 \breathe | % 30
  d''2^\markup { \italic "rit." } a'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Trumpet in B\flat 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a'4\mp g'4 f'2 | % 9
  f'1 | % 10
  g'4 f'4 e'2 \breathe | % 11
  e'1 | % 12
  a'4\< bes'4 c''2 | % 13
  bes'4 c''4 d''2 \breathe | % 14
  d''4 c''4 bes'2 | % 15
  c''1\! | % 16
  \break
  \mark \default c''1--\f \breathe | % 17
  c''1-- | % 18
  c''1-- | % 19
  c''1-- \breathe | % 20
  d''1-- | % 21
  d''1-- | % 22
  g'1-- \breathe | % 23
  g'1-- | % 24
  \break
  \mark \default a'2 bes'2 | % 25
  c''1 \breathe | % 26
  g'2 a'2 | % 27
  bes'1 | % 28
  d''4\> d''4 c''2 \breathe | % 29
  bes'4 a'4 g'2 | % 30
  c''2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Moderato" 4 = 96 \mark \default g'1--\mp | % 1
  a'1-- | % 2
  a'1-- \breathe | % 3
  b'1-- | % 4
  c''1-- | % 5
  a'1-- \breathe | % 6
  g'1-- | % 7
  g'1-- | % 8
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
  \mark \default r4 g'4-.\f r4 g'4-. | % 17
  r4 a'4-. r4 a'4-. | % 18
  r4 g'4-. r4 g'4-. | % 19
  r4 c''4-. r4 c''4-. | % 20
  r4 a'4-. r4 a'4-. | % 21
  r4 g'4-. r4 g'4-. | % 22
  r4 a'4-. r4 a'4-. | % 23
  r4 b'4-. r4 b'4-. | % 24
  \break
  \mark \default g'2 f'2 | % 25
  e'1 | % 26
  f'2 \breathe e'2 | % 27
  d'1 | % 28
  a'4\> a'4 g'2 \breathe | % 29
  f'4 a'4 d''2 | % 30
  g'2^\markup { \italic "rit." } d''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
 } }

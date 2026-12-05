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

\bookpart { \header { title = "No. 1" instrument = \markup { Clarinet in B\flat 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 72 \mark \default g'4\mp a'4 b'2 | % 1
  b'4 g'4 g'2 \breathe | % 2
  f'4 g'4 a'2 | % 3
  a'4 f'4 f'2 \breathe | % 4
  g'2 b'2 | % 5
  b'4 g'4 g'2 \breathe | % 6
  g'4 b'4 d''2 | % 7
  c''1 | % 8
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
  \mark \default g'4\f a'4 b'2 | % 17
  b'4 g'4 g'2 \breathe | % 18
  b'4 c''4 d''2 | % 19
  d''4 b'4 b'2 \breathe | % 20
  c''4 d''4 e''2 | % 21
  e''4 c''4 c''2 \breathe | % 22
  a'4 g'4 f'2 | % 23
  g'1 \breathe | % 24
  \break
  \mark \default e''2 e''2 | % 25
  g''1 \breathe | % 26
  f''2 f''2 | % 27
  d''1 \breathe | % 28
  f''4\> f''4 f''2 | % 29
  d''4 d''4 d''2 \breathe | % 30
  d''2^\markup { \italic "rit." } d''2 | % 31
  e''1\!\mp | % 32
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
  \mark \default r4 f''4-.\mp r4 f''4-. | % 9
  r4 f''4-. r4 f''4-. | % 10
  r4 e''4-. r4 e''4-. | % 11
  r4 e''4-. r4 e''4-. | % 12
  r4 f''4-.\< r4 f''4-. | % 13
  r4 d''4-. r4 d''4-. | % 14
  r4 d''4-. r4 d''4-. | % 15
  r4 e''4-.\! r4 e''4-. | % 16
  \break
  \mark \default a'4\f bes'4 c''2 | % 17
  a'1 \breathe | % 18
  c''4 d''4 e''2 | % 19
  c''1 | % 20
  d''4 e''4 f''2 \breathe | % 21
  d''1 | % 22
  d''4 c''4 bes'2 | % 23
  c''1 \breathe | % 24
  \break
  \mark \default a'4-- a'2-- a'4-- | % 25
  a'4-- a'2-- a'4-- | % 26
  g'4-- g'2-- \breathe g'4-- | % 27
  f'4-- f'2-- f'4-- | % 28
  f'4--\> f'2-- f'4-- \breathe | % 29
  g'4-- g'2-- g'4-- | % 30
  g'4--^\markup { \italic "rit." } g'2-- g'4-- | % 31
  a'4--\!\mp a'2-- \breathe a'4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Clarinet in B\flat 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Adagio" 4 = 60 \mark \default g'4\mp fis'4 g'2 | % 1
  fis'2 \breathe a'4 b'4 | % 2
  fis'4 e'4 fis'2 \breathe | % 3
  e'2 g'4 a'4 | % 4
  g'2 \breathe g'2 | % 5
  fis'2 a'4 b'4 \breathe | % 6
  d''4 c''4 a'2 | % 7
  g'1 | % 8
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
  \mark \default g'4\f fis'4 g'2 | % 17
  fis'2 \breathe a'4 b'4 | % 18
  b'4 a'4 b'2 \breathe | % 19
  a'2 c''4 d''4 | % 20
  c''4 b'4 c''2 \breathe | % 21
  b'2 d''4 e''4 | % 22
  e'4 a'4 c''2 \breathe | % 23
  d''1 | % 24
  \break
  \mark \default r4 d''4-. r4 d''4-. | % 25
  r4 e''4-. r4 e''4-. | % 26
  r4 d''4-. r4 d''4-. | % 27
  r4 d''4-. r4 d''4-. | % 28
  r4 e''4-.\> r4 e''4-. | % 29
  r4 e''4-. r4 e''4-. | % 30
  r4 d''4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  r4 d''4-.\!\mp r4 d''4-. | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the long notes full and connected and keep the half-note pulse steady. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 80 \mark \default e'2\mp g'2 | % 1
  f'4 d'4 e'2 \breathe | % 2
  f'2 a'2 | % 3
  g'4 e'4 f'2 \breathe | % 4
  e'4 e'4 g'2 | % 5
  f'4 d'4 e'2 \breathe | % 6
  g'2 d''2 | % 7
  c''1 \breathe | % 8
  \break
  \mark \default e''2 c''2 | % 9
  d''4 f''4 e''2 \breathe | % 10
  d''2 b'2 | % 11
  c''4 e''4 d''2 \breathe | % 12
  e'2\< g'2 | % 13
  f'2 a'2 \breathe | % 14
  a'2 f'2 | % 15
  g'1\! | % 16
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
  \mark \default e''1\f | % 25
  e''1 \breathe | % 26
  f''1 | % 27
  f''1 \breathe | % 28
  f''2\> f''2 | % 29
  d''2 d''2 \breathe | % 30
  d''2^\markup { \italic "rit." } d''2 | % 31
  e''1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Clarinet in B\flat 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a'2\mp a'4 bes'4 | % 9
  c''2 a'2 | % 10
  g'2 \breathe g'4 a'4 | % 11
  bes'2 g'2 | % 12
  a'2\< a'4 g'4 \breathe | % 13
  bes'2 bes'4 a'4 | % 14
  a'2 bes'4 bes'4 | % 15
  g'1\! \breathe | % 16
  \break
  \mark \default a'1--\f | % 17
  a'1-- | % 18
  g'1-- \breathe | % 19
  f'1-- | % 20
  d'1-- | % 21
  d'1-- \breathe | % 22
  d'1-- | % 23
  e'1-- | % 24
  \break
  \mark \default a'1 \breathe | % 25
  a'2 g'2 | % 26
  g'1 | % 27
  g'2 \breathe f'2 | % 28
  d''2\> d''4 c''4 | % 29
  bes'2 a'4 g'4 \breathe | % 30
  c''2^\markup { \italic "rit." } g'2 | % 31
  f'1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 76 \mark \default d''2--\mp d''2-- | % 1
  d''2-- d''2-- \breathe | % 2
  d''2-- d''2-- | % 3
  d''2-- d''2-- \breathe | % 4
  d''2-- d''2-- | % 5
  d''2-- d''2-- \breathe | % 6
  d''2-- d''2-- | % 7
  d''2-- d''2-- | % 8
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
  \mark \default b'4\f a'4 g'4 g'4 | % 17
  b'1 \breathe | % 18
  d''4 c''4 b'4 b'4 | % 19
  d''1 \breathe | % 20
  e''4 d''4 c''4 c''4 | % 21
  e''1 \breathe | % 22
  e'4 g'4 a'4 c''4 | % 23
  d''1 | % 24
  \break
  \mark \default r4 d''4-. r4 d''4-. | % 25
  r4 e''4-. r4 e''4-. | % 26
  r4 e''4-. r4 e''4-. | % 27
  r4 d''4-. r4 d''4-. | % 28
  r4 e''4-.\> r4 e''4-. | % 29
  r4 e''4-. r4 e''4-. | % 30
  r4 d''4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  r4 d''4-.\!\mp r4 d''4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Clarinet in B\flat 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Adagio" 4 = 66 \mark \default g'4\mp a'4 b'2 | % 1
  g'1 \breathe | % 2
  b'4 c''4 d''2 | % 3
  b'1 \breathe | % 4
  g'2 b'2 | % 5
  g'1 \breathe | % 6
  g'4 b'4 d''2 | % 7
  c''1 | % 8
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
  \mark \default g'4\f a'4 b'2 | % 17
  g'1 \breathe | % 18
  b'4 c''4 d''2 | % 19
  b'1 \breathe | % 20
  c''4 d''4 e''2 | % 21
  c''1 \breathe | % 22
  a'4 g'4 f'2 | % 23
  g'1 \breathe | % 24
  \break
  \mark \default e''2 e''2 | % 25
  g''1 \breathe | % 26
  f''2 f''2 | % 27
  d''1 \breathe | % 28
  f''4\> f''4 f''2 | % 29
  d''4 d''4 d''2 \breathe | % 30
  d''2^\markup { \italic "rit." } d''2 | % 31
  e''1\!\mp | % 32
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
  \mark \default r4 g'4-.\mp r4 g'4-. | % 9
  r4 e'4-. r4 e'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 fis'4-. r4 fis'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 a'4-. r4 a'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 a'4-.\! r4 a'4-. | % 16
  \break
  \mark \default b'4\f a'4 g'4 fis'4 | % 17
  a'1 \breathe | % 18
  d''4 c''4 b'4 a'4 | % 19
  c''1 | % 20
  e''4 d''4 c''4 b'4 \breathe | % 21
  d''1 | % 22
  e'4 g'4 a'4 c''4 | % 23
  d''1 \breathe | % 24
  \break
  \mark \default d''4-- d''2-- d''4-- | % 25
  e''4-- e''2-- e''4-- | % 26
  e''4-- e''2-- \breathe e''4-- | % 27
  d''4-- d''2-- d''4-- | % 28
  e''4--\> e''2-- e''4-- \breathe | % 29
  e''4-- e''2-- e''4-- | % 30
  d''4--^\markup { \italic "rit." } d''2-- d''4-- | % 31
  d''4--\!\mp d''2-- \breathe d''4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Clarinet in B\flat 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 84 \mark \default a'4\mp bes'4 c''2 | % 1
  c''1 | % 2
  g'4 a'4 bes'2 \breathe | % 3
  bes'1 | % 4
  a'2 c''2 | % 5
  c''1 \breathe | % 6
  c''4 bes'4 g'2 | % 7
  f'1 | % 8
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
  \mark \default a'4\f bes'4 c''2 | % 17
  c''1 | % 18
  c''4 d''4 e''2 \breathe | % 19
  e''1 | % 20
  d''4 e''4 f''2 | % 21
  f''1 \breathe | % 22
  d''4 c''4 bes'2 | % 23
  c''1 | % 24
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 25
  r4 a'4-. r4 a'4-. | % 26
  r4 g'4-. r4 g'4-. | % 27
  r4 f'4-. r4 f'4-. | % 28
  r4 f'4-.\> r4 f'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Moderato" 4 = 96 \mark \default g'4\mp f'4 e'2 | % 1
  f'2 a'4 g'4 | % 2
  a'4 g'4 f'2 \breathe | % 3
  g'2 b'4 a'4 | % 4
  g'2 e'2 | % 5
  f'2 \breathe a'4 g'4 | % 6
  g'4 b'4 d''2 | % 7
  c''1 \breathe | % 8
  \break
  \mark \default g'4 a'4 b'2 | % 9
  a'2 f'4 g'4 | % 10
  f'4 g'4 a'2 \breathe | % 11
  g'2 e'4 f'4 | % 12
  g'4\< f'4 e'2 | % 13
  a'4 g'4 f'2 \breathe | % 14
  a'4 g'4 f'2 | % 15
  g'1\! | % 16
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
  \mark \default e''2\f e''2 | % 25
  e''1 | % 26
  d''2 \breathe d''2 | % 27
  d''1 | % 28
  e''4\> e''4 e''2 \breathe | % 29
  d''4 d''4 d''2 | % 30
  d''2^\markup { \italic "rit." } d''2 | % 31
  e''1\!\mp | % 32
 \bar "|." }
 } }

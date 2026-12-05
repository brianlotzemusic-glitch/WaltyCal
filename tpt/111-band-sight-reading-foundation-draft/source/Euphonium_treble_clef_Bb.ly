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

\bookpart { \header { title = "No. 1" instrument = \markup { Euphonium (treble clef, B\flat) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'2--\mp g'2-- | % 9
  g'1-- \breathe | % 10
  a'2-- a'4 a'4 | % 11
  a'4 a'4 a'2-- \breathe | % 12
  b'1--\< | % 13
  c''2-- a'4 a'4 \breathe | % 14
  g'4 g'4 g'2-- | % 15
  b'2--\! b'4 b'4 \breathe | % 16
  \break
  \mark \default b'2--\f g'2-- | % 17
  g'1-- \breathe | % 18
  g'2-- b'4 b'4 | % 19
  b'4 g'4 g'2-- \breathe | % 20
  g'1-- | % 21
  c''2-- a'4 a'4 \breathe | % 22
  f'4 f'4 a'2-- | % 23
  b'2-- b'4 b'4 \breathe | % 24
  \break
  \mark \default g'2 g'2 | % 25
  g'1 \breathe | % 26
  a'2 a'2 | % 27
  a'1 \breathe | % 28
  a'4\> a'4 a'2 | % 29
  a'4 a'4 a'2 \breathe | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  g'1\!\mp | % 32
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
  \mark \default f'2--\f a'2-- | % 17
  c''4 c''4 c''2-- | % 18
  g'2-- \breathe g'4 g'4 | % 19
  a'4 a'4 a'4 a'4 | % 20
  a'1-- \breathe | % 21
  bes'4 bes'4 bes'4 bes'4 | % 22
  bes'4 bes'4 g'2-- | % 23
  g'2-- \breathe g'4 g'4 | % 24
  \break
  \mark \default f'4 f'4 f'4 f'4 | % 25
  a'4 a'4 a'2-- \breathe | % 26
  bes'2-- bes'4 bes'4 | % 27
  f'4 f'4 f'4 f'4 | % 28
  f'1--\> \breathe | % 29
  g'2-- bes'4 bes'4 | % 30
  g'4^\markup { \italic "rit." } g'4 g'2-- | % 31
  a'2--\!\mp \breathe a'4 a'4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Euphonium (treble clef, B\flat) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c''4\mp c''4 c''2 | % 9
  a'2 \breathe a'4 a'4 | % 10
  a'4 a'4 a'2 \breathe | % 11
  b'2 b'4 b'4 | % 12
  c''4\< c''4 c''2 \breathe | % 13
  a'4 a'4 a'2 | % 14
  g'4 g'4 g'2 \breathe | % 15
  a'1\! | % 16
  \break
  \mark \default b'2--\f \breathe b'2-- | % 17
  a'1-- \breathe | % 18
  g'2-- g'4 g'4 | % 19
  c''4 c''4 a'2-- \breathe | % 20
  g'1-- | % 21
  g'2-- \breathe b'4 b'4 | % 22
  c''4 c''4 a'2-- \breathe | % 23
  fis'2-- fis'4 fis'4 | % 24
  \break
  \mark \default b'4 b'4 g'4 g'4 \breathe | % 25
  b'4 b'4 b'2-- | % 26
  b'2-- \breathe b'4 b'4 | % 27
  b'4 b'4 b'4 b'4 \breathe | % 28
  c''1--\> | % 29
  a'2-- \breathe c''4 c''4 | % 30
  fis'4^\markup { \italic "rit." } fis'4 fis'2-- \breathe | % 31
  b'2--\!\mp b'4 b'4 | % 32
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
  \mark \default g'4\f g'4 g'4 g'4 | % 17
  a'1-- \breathe | % 18
  b'2-- g'4 g'4 | % 19
  c''4 a'4 a'2-- \breathe | % 20
  c''2-- a'4 a'4 | % 21
  g'2-- g'4 g'4 \breathe | % 22
  f'4 f'4 a'2-- | % 23
  b'2-- b'4 b'4 \breathe | % 24
  \break
  \mark \default g'4 g'4 g'4 g'4 | % 25
  g'4 g'4 g'2-- \breathe | % 26
  f'2-- f'4 f'4 | % 27
  a'4 a'4 a'4 a'4 \breathe | % 28
  c''2--\> a'4 a'4 | % 29
  a'4 a'4 a'4 a'4 \breathe | % 30
  b'4^\markup { \italic "rit." } b'4 b'2-- | % 31
  g'2--\!\mp g'4 g'4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Euphonium (treble clef, B\flat) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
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
  \mark \default f'2--\f f'2-- | % 17
  a'4 a'4 c''2-- | % 18
  g'2-- \breathe g'4 g'4 | % 19
  f'4 f'4 a'4 a'4 | % 20
  a'1-- \breathe | % 21
  f'4 f'4 f'4 f'4 | % 22
  bes'4 bes'4 bes'2-- | % 23
  g'2-- \breathe g'4 g'4 | % 24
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
\score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'2--\mp b'2-- | % 9
  g'4 g'4 g'2-- \breathe | % 10
  c''2-- a'4 a'4 | % 11
  fis'4 fis'4 fis'4 fis'4 \breathe | % 12
  g'1--\< | % 13
  a'2-- c''4 c''4 \breathe | % 14
  c''4 a'4 c''2-- | % 15
  fis'2--\! fis'4 fis'4 \breathe | % 16
  \break
  \mark \default g'2--\f b'2-- | % 17
  g'4 g'4 g'2-- \breathe | % 18
  b'2-- g'4 g'4 | % 19
  b'4 b'4 b'4 b'4 \breathe | % 20
  c''1-- | % 21
  c''4 c''4 c''4 c''4 \breathe | % 22
  c''4 a'4 c''2-- | % 23
  fis'2-- fis'4 fis'4 | % 24
  \break
  \mark \default r4 b'4-. r4 b'4-. | % 25
  r4 c''4-. r4 c''4-. | % 26
  r4 a'4-. r4 a'4-. | % 27
  r4 a'4-. r4 a'4-. | % 28
  r4 b'4-.\> r4 b'4-. | % 29
  r4 a'4-. r4 a'4-. | % 30
  r4 a'4-.^\markup { \italic "rit." } r4 a'4-. | % 31
  r4 b'4-.\!\mp r4 b'4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Euphonium (treble clef, B\flat) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Adagio" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'2--\mp g'2-- | % 9
  g'4 g'4 g'2-- \breathe | % 10
  a'2-- a'4 a'4 | % 11
  a'4 a'4 a'4 a'4 \breathe | % 12
  b'1--\< | % 13
  c''2-- a'4 a'4 \breathe | % 14
  f'4 f'4 a'2-- | % 15
  b'2--\! b'4 b'4 \breathe | % 16
  \break
  \mark \default b'2--\f g'2-- | % 17
  g'4 g'4 g'2-- \breathe | % 18
  g'2-- b'4 b'4 | % 19
  g'4 g'4 g'4 g'4 \breathe | % 20
  g'1-- | % 21
  a'4 a'4 a'4 a'4 \breathe | % 22
  f'4 f'4 a'2-- | % 23
  b'2-- b'4 b'4 \breathe | % 24
  \break
  \mark \default g'2 g'2 | % 25
  g'1 \breathe | % 26
  a'2 a'2 | % 27
  a'1 \breathe | % 28
  a'4\> a'4 a'2 | % 29
  a'4 a'4 a'2 \breathe | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Moderato" 4 = 84 \mark \default r4 b2--\mp b4-- | % 1
  r4 c'2-- c'4-- | % 2
  r4 a2-- a4-- | % 3
  r4 b2-- b4-- | % 4
  r4 b2-- b4-- | % 5
  r4 c'2-- c'4-- | % 6
  r4 d'2-- d'4-- | % 7
  r4 b2-- b4-- | % 8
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
  \mark \default g'2--\f b'2-- | % 17
  fis'4 fis'4 fis'2-- | % 18
  b'2-- \breathe g'4 g'4 | % 19
  g'4 g'4 g'4 g'4 | % 20
  g'1-- \breathe | % 21
  b'4 b'4 b'4 b'4 | % 22
  c''4 a'4 c''2-- | % 23
  fis'2-- \breathe fis'4 fis'4 | % 24
  \break
  \mark \default g'4 g'4 g'4 g'4 | % 25
  g'4 g'4 g'2-- \breathe | % 26
  c''2-- a'4 a'4 | % 27
  a'4 a'4 fis'4 fis'4 | % 28
  g'1--\> \breathe | % 29
  a'2-- a'4 c''4 | % 30
  fis'4^\markup { \italic "rit." } fis'4 fis'2-- | % 31
  b'2--\!\mp \breathe b'4 b'4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Euphonium (treble clef, B\flat) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a'4\mp a'4 a'2 | % 9
  bes'1 | % 10
  g'4 g'4 g'2 \breathe | % 11
  c''1 | % 12
  c''4\< c''4 c''2 | % 13
  bes'4 bes'4 bes'2 \breathe | % 14
  bes'4 bes'4 bes'2 | % 15
  c''1\! | % 16
  \break
  \mark \default f'2--\f \breathe a'2-- | % 17
  a'4 a'4 a'2-- | % 18
  a'2-- c''4 c''4 \breathe | % 19
  c''4 c''4 c''4 c''4 | % 20
  a'1-- | % 21
  bes'4 bes'4 bes'4 bes'4 \breathe | % 22
  bes'4 bes'4 g'2-- | % 23
  g'2-- g'4 g'4 | % 24
  \break
  \mark \default f'4 f'4 f'4 f'4 \breathe | % 25
  a'4 a'4 a'2-- | % 26
  bes'2-- bes'4 bes'4 | % 27
  f'4 f'4 f'4 f'4 \breathe | % 28
  f'1--\> | % 29
  g'2-- bes'4 bes'4 | % 30
  g'4^\markup { \italic "rit." } g'4 g'2-- \breathe | % 31
  a'2--\!\mp a'4 a'4 | % 32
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
  \mark \default g'2--\f g'2-- | % 17
  a'1-- | % 18
  g'2-- \breathe b'4 b'4 | % 19
  c''4 c''4 a'2-- | % 20
  a'1-- \breathe | % 21
  g'2-- b'4 b'4 | % 22
  f'4 f'4 a'2-- | % 23
  b'2-- \breathe b'4 b'4 | % 24
  \break
  \mark \default g'4 g'4 g'4 g'4 | % 25
  c''4 c''4 c''2-- \breathe | % 26
  a'2-- f'4 f'4 | % 27
  b'4 b'4 b'4 b'4 | % 28
  c''1--\> \breathe | % 29
  a'2-- a'4 a'4 | % 30
  b'4^\markup { \italic "rit." } b'4 b'2-- | % 31
  g'2--\!\mp \breathe g'4 g'4 | % 32
 \bar "|." }
 } }

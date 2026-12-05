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

\bookpart { \header { title = "No. 1" instrument = \markup { Tenor Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 72 \mark \default r4 g'4-.\mp r4 g'4-. | % 1
  r4 g'4-. r4 g'4-. | % 2
  r4 a'4-. r4 a'4-. | % 3
  r4 a'4-. r4 a'4-. | % 4
  r4 b'4-. r4 b'4-. | % 5
  r4 g'4-. r4 g'4-. | % 6
  r4 g'4-. r4 g'4-. | % 7
  r4 g'4-. r4 g'4-. | % 8
  \break
  \mark \default g'1-- | % 9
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
  \mark \default r4 c''4-. r4 c''4-. | % 9
  r4 c''4-. r4 c''4-. | % 10
  r4 c''4-. r4 c''4-. | % 11
  r4 c''4-. r4 c''4-. | % 12
  r4 c''4-.\< r4 c''4-. | % 13
  r4 bes'4-. r4 bes'4-. | % 14
  r4 bes'4-. r4 bes'4-. | % 15
  r4 c''4-.\! r4 c''4-. | % 16
  \break
  \mark \default c''1--\f | % 17
  c''1-- \breathe | % 18
  c''1-- | % 19
  a'1-- | % 20
  a'1-- \breathe | % 21
  bes'1-- | % 22
  bes'1-- | % 23
  c''1-- \breathe | % 24
  \break
  \mark \default c''4-- c''2-- c''4-- | % 25
  c''4-- c''2-- c''4-- | % 26
  d''4-- d''2-- \breathe d''4-- | % 27
  d''4-- d''2-- d''4-- | % 28
  d''4--\> d''2-- d''4-- \breathe | % 29
  d''4-- d''2-- d''4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  c''4--\!\mp c''2-- \breathe c''4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Tenor Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Adagio" 4 = 60 \mark \default g'4--\mp g'2-- g'4-- | % 1
  a'4-- a'2-- \breathe a'4-- | % 2
  a'4-- a'2-- a'4-- | % 3
  g'4-- g'2-- \breathe g'4-- | % 4
  g'4-- g'2-- g'4-- | % 5
  a'4-- a'2-- \breathe a'4-- | % 6
  a'4-- a'2-- a'4-- | % 7
  b'4-- b'2-- \breathe b'4-- | % 8
  \break
  \mark \default c''4 c''4 c''2 | % 9
  a'2 \breathe a'4 a'4 | % 10
  a'4 a'4 a'2 \breathe | % 11
  b'2 b'4 b'4 | % 12
  c''4\< c''4 c''2 \breathe | % 13
  a'4 a'4 a'2 | % 14
  g'4 g'4 g'2 \breathe | % 15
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
  \mark \default r4 b'4-. r4 b'4-. | % 25
  r4 b'4-. r4 b'4-. | % 26
  r4 b'4-. r4 b'4-. | % 27
  r4 b'4-. r4 b'4-. | % 28
  r4 g'4-.\> r4 g'4-. | % 29
  r4 a'4-. r4 a'4-. | % 30
  r4 a'4-.^\markup { \italic "rit." } r4 a'4-. | % 31
  r4 b'4-.\!\mp r4 b'4-. | % 32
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
  \mark \default r4 c''2-- c''4-- | % 9
  r4 d''2-- d''4-- | % 10
  r4 b'2-- b'4-- | % 11
  r4 c''2-- c''4-- | % 12
  r4 c''2--\< c''4-- | % 13
  r4 a'2-- a'4-- | % 14
  r4 a'2-- a'4-- | % 15
  r4 b'2--\! b'4-- | % 16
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
  \mark \default g'1 | % 25
  g'1 \breathe | % 26
  a'1 | % 27
  a'1 \breathe | % 28
  a'2\> a'2 | % 29
  a'2 a'2 \breathe | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Tenor Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default r4 c''4-.\mp r4 c''4-. | % 1
  r4 c''4-. r4 c''4-. | % 2
  r4 c''4-. r4 c''4-. | % 3
  r4 c''4-. r4 c''4-. | % 4
  r4 c''4-. r4 c''4-. | % 5
  r4 c''4-. r4 c''4-. | % 6
  r4 c''4-. r4 c''4-. | % 7
  r4 c''4-. r4 c''4-. | % 8
  \break
  \mark \default a'4-- a'2-- a'4-- | % 9
  a'4-- a'2-- a'4-- | % 10
  bes'4-- bes'2-- \breathe bes'4-- | % 11
  bes'4-- bes'2-- bes'4-- | % 12
  d''4--\< d''2-- d''4-- | % 13
  d''4-- d''2-- \breathe d''4-- | % 14
  c''4-- c''2-- c''4-- | % 15
  c''4--\! c''2-- c''4-- | % 16
  \break
  \mark \default c''1--\f \breathe | % 17
  c''1-- | % 18
  c''1-- | % 19
  c''1-- \breathe | % 20
  a'1-- | % 21
  bes'1-- | % 22
  bes'1-- \breathe | % 23
  c''1-- | % 24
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
\score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 76 \mark \default r4 b'2--\mp b'4-- | % 1
  r4 b'2-- b'4-- | % 2
  r4 b'2-- b'4-- | % 3
  r4 a'2-- a'4-- | % 4
  r4 g'2-- g'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 a'2-- a'4-- | % 7
  r4 b'2-- b'4-- | % 8
  \break
  \mark \default b'1-- | % 9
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
  d''4-- d''2-- d''4-- | % 24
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

\bookpart { \header { title = "No. 7" instrument = \markup { Tenor Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Adagio" 4 = 66 \mark \default r4 g'4-.\mp r4 g'4-. | % 1
  r4 g'4-. r4 g'4-. | % 2
  r4 g'4-. r4 g'4-. | % 3
  r4 g'4-. r4 g'4-. | % 4
  r4 g'4-. r4 g'4-. | % 5
  r4 g'4-. r4 g'4-. | % 6
  r4 g'4-. r4 g'4-. | % 7
  r4 g'4-. r4 g'4-. | % 8
  \break
  \mark \default g'1-- | % 9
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
\score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Moderato" 4 = 84 \mark \default r4 b'2--\mp b'4-- | % 1
  r4 c''2-- c''4-- | % 2
  r4 a'2-- a'4-- | % 3
  r4 b'2-- b'4-- | % 4
  r4 b'2-- b'4-- | % 5
  r4 c''2-- c''4-- | % 6
  r4 d''2-- d''4-- | % 7
  r4 b'2-- b'4-- | % 8
  \break
  \mark \default r4 d''4-. r4 d''4-. | % 9
  r4 c''4-. r4 c''4-. | % 10
  r4 c''4-. r4 c''4-. | % 11
  r4 d''4-. r4 d''4-. | % 12
  r4 b'4-.\< r4 b'4-. | % 13
  r4 a'4-. r4 a'4-. | % 14
  r4 c''4-. r4 c''4-. | % 15
  r4 d''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'1--\f | % 17
  a'1-- \breathe | % 18
  b'1-- | % 19
  c''1-- | % 20
  c''1-- \breathe | % 21
  b'1-- | % 22
  c''1-- | % 23
  a'1-- \breathe | % 24
  \break
  \mark \default b'4-- b'2-- b'4-- | % 25
  c''4-- c''2-- c''4-- | % 26
  a'4-- a'2-- \breathe a'4-- | % 27
  a'4-- a'2-- a'4-- | % 28
  b'4--\> b'2-- b'4-- \breathe | % 29
  a'4-- a'2-- a'4-- | % 30
  a'4--^\markup { \italic "rit." } a'2-- a'4-- | % 31
  b'4--\!\mp b'2-- \breathe b'4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Tenor Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 84 \mark \default c''4--\mp c''2-- c''4-- | % 1
  c''4-- c''2-- c''4-- | % 2
  d''4-- d''2-- \breathe d''4-- | % 3
  d''4-- d''2-- d''4-- | % 4
  c''4-- c''2-- c''4-- \breathe | % 5
  c''4-- c''2-- c''4-- | % 6
  c''4-- c''2-- c''4-- | % 7
  c''4-- c''2-- \breathe c''4-- | % 8
  \break
  \mark \default a'4 a'4 a'2 | % 9
  bes'1 \breathe | % 10
  g'4 g'4 g'2 | % 11
  c''1 | % 12
  c''4\< c''4 c''2 \breathe | % 13
  bes'4 bes'4 bes'2 | % 14
  bes'4 bes'4 bes'2 | % 15
  c''1\! \breathe | % 16
  \break
  \mark \default c''1--\f | % 17
  c''1-- | % 18
  c''1-- \breathe | % 19
  c''1-- | % 20
  d''1-- | % 21
  d''1-- \breathe | % 22
  g'1-- | % 23
  g'1-- | % 24
  \break
  \mark \default r4 c''4-. r4 c''4-. | % 25
  r4 c''4-. r4 c''4-. | % 26
  r4 d''4-. r4 d''4-. | % 27
  r4 d''4-. r4 d''4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 d''4-. r4 d''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 c''4-.\!\mp r4 c''4-. | % 32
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
  \mark \default r4 b'2-- b'4-- | % 9
  r4 a'2-- a'4-- | % 10
  r4 a'2-- a'4-- | % 11
  r4 c''2-- c''4-- | % 12
  r4 c''2--\< c''4-- | % 13
  r4 a'2-- a'4-- | % 14
  r4 a'2-- a'4-- | % 15
  r4 b'2--\! b'4-- | % 16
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
  \mark \default g'2 g'2 | % 25
  a'1 | % 26
  a'2 \breathe a'2 | % 27
  b'1 | % 28
  a'4\> a'4 a'2 \breathe | % 29
  a'4 a'4 a'2 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
 } }

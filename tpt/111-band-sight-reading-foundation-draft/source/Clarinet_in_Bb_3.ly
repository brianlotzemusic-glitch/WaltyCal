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
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 72 \mark \default g'4\mp g'4 g'2 | % 1
  g'4 g'4 g'2 \breathe | % 2
  a'4 a'4 a'2 | % 3
  a'4 a'4 a'2 \breathe | % 4
  b'2 b'2 | % 5
  g'4 g'4 g'2 \breathe | % 6
  g'4 g'4 g'2 | % 7
  g'1 \breathe | % 8
  \break
  \mark \default g'4 f'4 e'2 | % 9
  e'4 g'4 g'2 \breathe | % 10
  f'4 e'4 d'2 | % 11
  d'4 f'4 f'2 \breathe | % 12
  g'4\< a'4 b'2 | % 13
  a'4 b'4 c''2 \breathe | % 14
  e'4 f'4 f'2 | % 15
  g'1\! \breathe | % 16
  \break
  \mark \default b4\f b4 b2 | % 17
  d'4 d'4 d'2 \breathe | % 18
  d'4 d'4 d'2 | % 19
  b4 b4 b2 \breathe | % 20
  c'4 c'4 c'2 | % 21
  c'4 c'4 c'2 \breathe | % 22
  a4 a4 a2 | % 23
  b1 \breathe | % 24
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
\score { \header { piece = "No. 2" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 88 \mark \default a4\mp a4 a2 | % 1
  a1 | % 2
  bes4 bes4 bes2 \breathe | % 3
  c'1 | % 4
  c'2 c'2 | % 5
  c'1 \breathe | % 6
  c'4 c'4 c'2 | % 7
  c'1 | % 8
  \break
  \mark \default a4 g4 f2 \breathe | % 9
  a1 | % 10
  g4 f4 e2 | % 11
  g1 \breathe | % 12
  a4\< bes4 c'2 | % 13
  bes4 c'4 d'2 | % 14
  d'4 c'4 bes2 \breathe | % 15
  c'1\! | % 16
  \break
  \mark \default c'4\f c'4 c'2 | % 17
  c'1 \breathe | % 18
  c'4 c'4 c'2 | % 19
  a1 | % 20
  a4 a4 a2 \breathe | % 21
  bes1 | % 22
  bes4 bes4 bes2 | % 23
  c'1 \breathe | % 24
  \break
  \mark \default a2 bes2 | % 25
  c'1 | % 26
  g2 \breathe a2 | % 27
  bes1 | % 28
  d'4\> d'4 c'2 \breathe | % 29
  bes4 a4 g2 | % 30
  c'2^\markup { \italic "rit." } g2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Clarinet in B\flat 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Adagio" 4 = 60 \mark \default g4\mp g4 g2 | % 1
  a2 \breathe a4 a4 | % 2
  a4 a4 a2 \breathe | % 3
  g2 g4 g4 | % 4
  g2 \breathe g2 | % 5
  a2 a4 a4 \breathe | % 6
  a4 a4 a2 | % 7
  b1 \breathe | % 8
  \break
  \mark \default g'4 a'4 g'2 | % 9
  a'2 \breathe fis'4 e'4 | % 10
  fis'4 g'4 fis'2 \breathe | % 11
  g'2 e'4 d'4 | % 12
  g'4\< fis'4 g'2 \breathe | % 13
  a'4 g'4 a'2 | % 14
  b'4 c''4 c''2 \breathe | % 15
  a'1\! | % 16
  \break
  \mark \default g4\f g4 g2 \breathe | % 17
  a2 a4 a4 | % 18
  b4 b4 b2 \breathe | % 19
  c'2 c'4 c'4 | % 20
  c'4 c'4 c'2 \breathe | % 21
  d'2 d'4 d'4 | % 22
  c'4 c'4 c'2 \breathe | % 23
  a1 | % 24
  \break
  \mark \default g2 \breathe fis2 | % 25
  g1 \breathe | % 26
  fis2 e2 | % 27
  fis1 \breathe | % 28
  e4\> a4 d'2 | % 29
  c'4 b4 a2 \breathe | % 30
  d'2^\markup { \italic "rit." } a2 | % 31
  g1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the long notes full and connected and keep the half-note pulse steady. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 80 \mark \default g'2\mp g'2 | % 1
  a'4 a'4 a'2 \breathe | % 2
  a'2 a'2 | % 3
  g'4 g'4 g'2 \breathe | % 4
  g'4 g'4 g'2 | % 5
  a'4 a'4 a'2 \breathe | % 6
  g'2 g'2 | % 7
  g'1 \breathe | % 8
  \break
  \mark \default e'2 c'2 | % 9
  d'4 f'4 e'2 \breathe | % 10
  d'2 b2 | % 11
  c'4 e'4 d'2 \breathe | % 12
  e2\< g2 | % 13
  f2 a2 \breathe | % 14
  a2 f2 | % 15
  g1\! \breathe | % 16
  \break
  \mark \default g2\f g2 | % 17
  a4 a4 a2 \breathe | % 18
  g2 g2 | % 19
  c'4 c'4 c'2 \breathe | % 20
  a2 a2 | % 21
  g4 g4 g2 \breathe | % 22
  a2 a2 | % 23
  b1 \breathe | % 24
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

\bookpart { \header { title = "No. 5" instrument = \markup { Clarinet in B\flat 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default c'2\mp c'4 c'4 | % 1
  c'2 c'2 | % 2
  c'2 \breathe c'4 c'4 | % 3
  c'2 c'2 | % 4
  c'4 c'4 c'4 c'4 \breathe | % 5
  c'2 c'2 | % 6
  c'2 c'4 c'4 | % 7
  c'1 \breathe | % 8
  \break
  \mark \default a2 a4 bes4 | % 9
  c'2 a2 | % 10
  g2 \breathe g4 a4 | % 11
  bes2 g2 | % 12
  a2\< a4 g4 \breathe | % 13
  bes2 bes4 a4 | % 14
  a2 bes4 bes4 | % 15
  g1\! \breathe | % 16
  \break
  \mark \default c'2\f c'4 c'4 | % 17
  c'2 c'2 | % 18
  c'2 \breathe c'4 c'4 | % 19
  c'2 c'2 | % 20
  a2 a4 a4 \breathe | % 21
  bes2 bes2 | % 22
  bes2 bes4 bes4 | % 23
  c'1 \breathe | % 24
  \break
  \mark \default a1 | % 25
  a2 g2 | % 26
  g1 \breathe | % 27
  g2 f2 | % 28
  d'2\> d'4 c'4 | % 29
  bes2 \breathe a4 g4 | % 30
  c'2^\markup { \italic "rit." } g2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 76 \mark \default b4\mp b4 b2 | % 1
  b2 b2 \breathe | % 2
  a4 a4 a2 | % 3
  a2 a2 \breathe | % 4
  b2 b2 | % 5
  b2 b2 \breathe | % 6
  a4 a4 a2 | % 7
  b1 \breathe | % 8
  \break
  \mark \default b4 c'4 b2 | % 9
  d'2 b2 \breathe | % 10
  a4 b4 a2 | % 11
  c'2 a2 \breathe | % 12
  b4\< a4 b2 | % 13
  c'4 b4 c'2 \breathe | % 14
  b4 c'4 c'2 | % 15
  d'1\! \breathe | % 16
  \break
  \mark \default b4\f b4 b2 | % 17
  b2 b2 \breathe | % 18
  a4 a4 a2 | % 19
  g2 g2 \breathe | % 20
  g4 g4 g2 | % 21
  c'2 c'2 \breathe | % 22
  c'4 c'4 c'2 | % 23
  a1 \breathe | % 24
  \break
  \mark \default b2 a2 | % 25
  b1 \breathe | % 26
  a2 g2 | % 27
  a1 \breathe | % 28
  e4\> a4 d'2 | % 29
  c'4 b4 a2 \breathe | % 30
  d'2^\markup { \italic "rit." } a2 | % 31
  g1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Clarinet in B\flat 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Adagio" 4 = 66 \mark \default g'4\mp g'4 g'2 | % 1
  g'1 \breathe | % 2
  g'4 g'4 g'2 | % 3
  g'1 \breathe | % 4
  g'2 g'2 | % 5
  g'1 \breathe | % 6
  g'4 g'4 g'2 | % 7
  g'1 \breathe | % 8
  \break
  \mark \default g'4 f'4 e'2 | % 9
  g'1 \breathe | % 10
  f'4 e'4 d'2 | % 11
  f'1 \breathe | % 12
  g'4\< a'4 b'2 | % 13
  a'4 b'4 c''2 \breathe | % 14
  a'4 g'4 f'2 | % 15
  g'1\! \breathe | % 16
  \break
  \mark \default b4\f b4 b2 | % 17
  g1 \breathe | % 18
  g4 g4 g2 | % 19
  g1 \breathe | % 20
  g4 g4 g2 | % 21
  a1 \breathe | % 22
  d'4 d'4 d'2 | % 23
  b1 \breathe | % 24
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
\score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Moderato" 4 = 84 \mark \default b4\mp b4 b4 b4 | % 1
  c'1 | % 2
  a4 a4 a4 a4 \breathe | % 3
  b1 | % 4
  b2 b4 b4 | % 5
  c'1 \breathe | % 6
  d'4 d'4 d'4 d'4 | % 7
  b1 | % 8
  \break
  \mark \default b4 c'4 d'4 e'4 \breathe | % 9
  c'1 | % 10
  a4 b4 c'4 d'4 | % 11
  b1 \breathe | % 12
  b4\< a4 g4 fis4 | % 13
  c'4 b4 a4 g4 | % 14
  e4 g4 a4 c'4 \breathe | % 15
  d'1\! | % 16
  \break
  \mark \default g4\f g4 g4 g4 | % 17
  a1 \breathe | % 18
  b4 b4 b4 b4 | % 19
  c'1 | % 20
  c'4 c'4 c'4 c'4 \breathe | % 21
  b1 | % 22
  c'4 c'4 c'4 c'4 | % 23
  a1 \breathe | % 24
  \break
  \mark \default b2 a2 | % 25
  g2 fis2 | % 26
  a2 \breathe g2 | % 27
  fis2 e2 | % 28
  e4\> g4 b4 d'4 \breathe | % 29
  c'4 b4 b4 a4 | % 30
  d'2^\markup { \italic "rit." } a2 | % 31
  g1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Clarinet in B\flat 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 84 \mark \default c'4\mp c'4 c'2 | % 1
  c'1 | % 2
  d'4 d'4 d'2 \breathe | % 3
  d'1 | % 4
  c'2 c'2 | % 5
  c'1 \breathe | % 6
  c'4 c'4 c'2 | % 7
  c'1 | % 8
  \break
  \mark \default a4 g4 f2 \breathe | % 9
  f1 | % 10
  g4 f4 e2 | % 11
  e1 \breathe | % 12
  a4\< bes4 c'2 | % 13
  bes4 c'4 d'2 | % 14
  d'4 c'4 bes2 \breathe | % 15
  c'1\! | % 16
  \break
  \mark \default c'4\f c'4 c'2 | % 17
  c'1 \breathe | % 18
  c'4 c'4 c'2 | % 19
  c'1 | % 20
  d'4 d'4 d'2 \breathe | % 21
  d'1 | % 22
  g4 g4 g2 | % 23
  g1 \breathe | % 24
  \break
  \mark \default a2 bes2 | % 25
  c'1 | % 26
  g2 \breathe a2 | % 27
  bes1 | % 28
  d'4\> d'4 c'2 \breathe | % 29
  bes4 a4 g2 | % 30
  c'2^\markup { \italic "rit." } g2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Moderato" 4 = 96 \mark \default g4\mp g4 g2 | % 1
  a2 a4 a4 | % 2
  a4 a4 a2 \breathe | % 3
  b2 b4 b4 | % 4
  c'2 c'2 | % 5
  a2 \breathe a4 a4 | % 6
  g4 g4 g2 | % 7
  g1 \breathe | % 8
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
  \mark \default g4\f g4 g2 \breathe | % 17
  a2 a4 a4 | % 18
  g4 g4 g2 | % 19
  c'2 \breathe c'4 c'4 | % 20
  a4 a4 a2 | % 21
  g2 g4 g4 \breathe | % 22
  a4 a4 a2 | % 23
  b1 | % 24
  \break
  \mark \default g'2 \breathe f'2 | % 25
  e'1 | % 26
  f'2 e'2 \breathe | % 27
  d'1 | % 28
  a'4\> a'4 g'2 | % 29
  f'4 a'4 d''2 \breathe | % 30
  g'2^\markup { \italic "rit." } d''2 | % 31
  c''1\!\mp | % 32
 \bar "|." }
 } }

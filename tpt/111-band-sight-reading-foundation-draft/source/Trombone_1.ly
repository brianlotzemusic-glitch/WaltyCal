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

\bookpart { \header { title = "No. 1" instrument = \markup { Trombone 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default d4\mp d4 d2 | % 1
  f4 f4 f2 \breathe | % 2
  ees4 ees4 ees2 | % 3
  c4 c4 c2 \breathe | % 4
  c2 c2 | % 5
  c4 c4 c2 \breathe | % 6
  c4 c4 c2 | % 7
  d1 \breathe | % 8
  \break
  \mark \default d4 d4 d2 | % 9
  d4 d4 d2 \breathe | % 10
  c4 c4 c2 | % 11
  c4 c4 c2 \breathe | % 12
  d4\< d4 d2 | % 13
  ees4 ees4 ees2 \breathe | % 14
  f4 f4 f2 | % 15
  f1\! \breathe | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  f4 f4 f2 \breathe | % 18
  f4 f4 f2 | % 19
  f4 f4 f2 \breathe | % 20
  d4 d4 d2 | % 21
  d4 d4 d2 \breathe | % 22
  c4 c4 c2 | % 23
  c1 \breathe | % 24
  \break
  \mark \default d2 d2 | % 25
  f1 \breathe | % 26
  ees2 ees2 | % 27
  c1 \breathe | % 28
  ees4\> ees4 ees2 | % 29
  c4 c4 c2 \breathe | % 30
  c2^\markup { \italic "rit." } c2 | % 31
  d1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 88 \mark \default ees4\mp ees4 ees2 | % 1
  c1 | % 2
  c4 c4 c2 \breathe | % 3
  d1 | % 4
  ees2 ees2 | % 5
  ees1 \breathe | % 6
  f4 f4 f2 | % 7
  g1 | % 8
  \break
  \mark \default ees4 ees4 ees2 \breathe | % 9
  ees1 | % 10
  d4 d4 d2 | % 11
  d1 \breathe | % 12
  ees4\< ees4 ees2 | % 13
  c4 c4 c2 | % 14
  c4 c4 c2 \breathe | % 15
  d1\! | % 16
  \break
  \mark \default ees4\f ees4 ees2 | % 17
  ees1 \breathe | % 18
  d4 d4 d2 | % 19
  ees1 | % 20
  ees4 ees4 ees2 \breathe | % 21
  ees1 | % 22
  f4 f4 f2 | % 23
  d1 \breathe | % 24
  \break
  \mark \default g2 g2 | % 25
  g1 | % 26
  f2 \breathe f2 | % 27
  ees1 | % 28
  ees4\> ees4 ees2 \breathe | % 29
  f4 f4 f2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  g1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Trombone 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Adagio" 4 = 60 \mark \default c4\mp c4 c2 | % 1
  c2 \breathe c4 c4 | % 2
  c4 c4 c2 \breathe | % 3
  d2 d4 d4 | % 4
  d2 \breathe d2 | % 5
  c2 c4 c4 \breathe | % 6
  c4 c4 c2 | % 7
  c1 \breathe | % 8
  \break
  \mark \default d4 d4 d2 | % 9
  c2 \breathe c4 c4 | % 10
  c4 c4 c2 \breathe | % 11
  d2 d4 d4 | % 12
  d4\< d4 d2 \breathe | % 13
  c4 c4 c2 | % 14
  c4 c4 c2 \breathe | % 15
  c1\! | % 16
  \break
  \mark \default c4\f c4 c2 \breathe | % 17
  c2 c4 c4 | % 18
  c4 c4 c2 \breathe | % 19
  d2 d4 d4 | % 20
  d4 d4 d2 \breathe | % 21
  f2 f4 f4 | % 22
  d4 d4 d2 \breathe | % 23
  c1 | % 24
  \break
  \mark \default c2 \breathe c2 | % 25
  d1 \breathe | % 26
  c2 c2 | % 27
  c1 \breathe | % 28
  d4\> d4 d2 | % 29
  d4 d4 d2 \breathe | % 30
  c2^\markup { \italic "rit." } c2 | % 31
  c1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the long notes full and connected and keep the half-note pulse steady. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 80 \mark \default f2\mp f2 | % 1
  ees4 ees4 ees2 \breathe | % 2
  c2 c2 | % 3
  c4 c4 c2 \breathe | % 4
  d4 d4 d2 | % 5
  c4 c4 c2 \breathe | % 6
  c2 c2 | % 7
  d1 \breathe | % 8
  \break
  \mark \default g2 g2 | % 9
  g4 g4 g2 \breathe | % 10
  f2 f2 | % 11
  d4 d4 d2 \breathe | % 12
  f2\< f2 | % 13
  ees2 ees2 \breathe | % 14
  c2 c2 | % 15
  c1\! \breathe | % 16
  \break
  \mark \default d2\f d2 | % 17
  c4 c4 c2 \breathe | % 18
  c2 c2 | % 19
  d4 d4 d2 \breathe | % 20
  ees2 ees2 | % 21
  f4 f4 f2 \breathe | % 22
  c2 c2 | % 23
  c1 \breathe | % 24
  \break
  \mark \default d1 | % 25
  d1 \breathe | % 26
  ees1 | % 27
  ees1 \breathe | % 28
  ees2\> ees2 | % 29
  c2 c2 \breathe | % 30
  c2^\markup { \italic "rit." } c2 | % 31
  d1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Trombone 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 92 \mark \default g2\mp g4 g4 | % 1
  g2 g2 | % 2
  f2 \breathe f4 f4 | % 3
  g2 g2 | % 4
  g4 g4 g4 g4 \breathe | % 5
  g2 g2 | % 6
  f2 f4 f4 | % 7
  g1 \breathe | % 8
  \break
  \mark \default c2 c4 c4 | % 9
  d2 d2 | % 10
  f2 \breathe f4 f4 | % 11
  f2 f2 | % 12
  g2\< g4 g4 \breathe | % 13
  ees2 ees4 ees4 | % 14
  ees2 ees4 ees4 | % 15
  d1\! \breathe | % 16
  \break
  \mark \default g2\f g4 g4 | % 17
  g2 g2 | % 18
  f2 \breathe f4 f4 | % 19
  ees2 ees2 | % 20
  c2 c4 c4 \breathe | % 21
  c2 c2 | % 22
  c2 c4 c4 | % 23
  d1 \breathe | % 24
  \break
  \mark \default ees1 | % 25
  c2 c2 | % 26
  c1 \breathe | % 27
  d2 d2 | % 28
  g2\> g4 g4 | % 29
  f2 \breathe f4 f4 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  g1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default c4\mp c4 c2 | % 1
  d2 d2 \breathe | % 2
  d4 d4 d2 | % 3
  c2 c2 \breathe | % 4
  c2 c2 | % 5
  c2 c2 \breathe | % 6
  c4 c4 c2 | % 7
  c1 \breathe | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  c2 c2 \breathe | % 10
  d4 d4 d2 | % 11
  d2 d2 \breathe | % 12
  d4\< d4 d2 | % 13
  d4 d4 d2 \breathe | % 14
  c4 c4 c2 | % 15
  c1\! \breathe | % 16
  \break
  \mark \default c4\f c4 c2 | % 17
  c2 c2 \breathe | % 18
  c4 c4 c2 | % 19
  c2 c2 \breathe | % 20
  d4 d4 d2 | % 21
  d2 d2 \breathe | % 22
  d4 d4 d2 | % 23
  c1 \breathe | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 \breathe | % 26
  g2 g2 | % 27
  g1 \breathe | % 28
  f4\> f4 f2 | % 29
  g4 g4 g2 \breathe | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Trombone 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Adagio" 4 = 66 \mark \default d4\mp d4 d2 | % 1
  d1 \breathe | % 2
  c4 c4 c2 | % 3
  c1 \breathe | % 4
  c2 c2 | % 5
  d1 \breathe | % 6
  c4 c4 c2 | % 7
  d1 \breathe | % 8
  \break
  \mark \default d4 d4 d2 | % 9
  d1 \breathe | % 10
  c4 c4 c2 | % 11
  c1 \breathe | % 12
  c4\< c4 c2 | % 13
  d4 d4 d2 \breathe | % 14
  c4 c4 c2 | % 15
  c1\! \breathe | % 16
  \break
  \mark \default c4\f c4 c2 | % 17
  d1 \breathe | % 18
  c4 c4 c2 | % 19
  c1 \breathe | % 20
  d4 d4 d2 | % 21
  ees1 \breathe | % 22
  ees4 ees4 ees2 | % 23
  c1 \breathe | % 24
  \break
  \mark \default d2 d2 | % 25
  f1 \breathe | % 26
  ees2 ees2 | % 27
  c1 \breathe | % 28
  ees4\> ees4 ees2 | % 29
  c4 c4 c2 \breathe | % 30
  c2^\markup { \italic "rit." } c2 | % 31
  d1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default f4\mp f4 f4 f4 | % 1
  d1 | % 2
  c4 c4 c4 c4 \breathe | % 3
  f1 | % 4
  f2 f4 f4 | % 5
  g1 \breathe | % 6
  g4 g4 g4 g4 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f4 f4 \breathe | % 9
  d1 | % 10
  d4 d4 d4 d4 | % 11
  e1 \breathe | % 12
  f4\< f4 f4 f4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 g4 g4 \breathe | % 15
  g1\! | % 16
  \break
  \mark \default c4\f c4 c4 c4 | % 17
  c1 \breathe | % 18
  c4 c4 c4 c4 | % 19
  d1 | % 20
  d4 d4 d4 d4 \breathe | % 21
  f1 | % 22
  d4 d4 d4 d4 | % 23
  c1 \breathe | % 24
  \break
  \mark \default c2 c2 | % 25
  d2 d2 | % 26
  d2 \breathe d2 | % 27
  c2 c2 | % 28
  d4\> d4 d4 d4 \breathe | % 29
  d4 d4 d4 d4 | % 30
  c2^\markup { \italic "rit." } c2 | % 31
  c1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Trombone 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Andante" 4 = 84 \mark \default g4\mp g4 g2 | % 1
  g1 | % 2
  f4 f4 f2 \breathe | % 3
  ees1 | % 4
  ees2 ees2 | % 5
  g1 \breathe | % 6
  f4 f4 f2 | % 7
  g1 | % 8
  \break
  \mark \default c4 c4 c2 \breathe | % 9
  c1 | % 10
  f4 f4 f2 | % 11
  f1 \breathe | % 12
  ees4\< ees4 ees2 | % 13
  c4 c4 c2 | % 14
  c4 c4 c2 \breathe | % 15
  d1\! | % 16
  \break
  \mark \default g4\f g4 g2 | % 17
  g1 \breathe | % 18
  g4 g4 g2 | % 19
  g1 | % 20
  g4 g4 g2 \breathe | % 21
  ees1 | % 22
  f4 f4 f2 | % 23
  d1 \breathe | % 24
  \break
  \mark \default g2 g2 | % 25
  g1 | % 26
  f2 \breathe f2 | % 27
  ees1 | % 28
  ees4\> ees4 ees2 \breathe | % 29
  f4 f4 f2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  g1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Moderato" 4 = 96 \mark \default d4\mp d4 d2 | % 1
  ees2 ees4 ees4 | % 2
  c4 c4 c2 \breathe | % 3
  c2 c4 c4 | % 4
  d2 d2 | % 5
  c2 \breathe c4 c4 | % 6
  c4 c4 c2 | % 7
  d1 \breathe | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  ees2 ees4 ees4 | % 10
  ees4 ees4 ees2 \breathe | % 11
  d2 d4 d4 | % 12
  d4\< d4 d2 | % 13
  ees4 ees4 ees2 \breathe | % 14
  c4 c4 c2 | % 15
  c1\! | % 16
  \break
  \mark \default d4\f d4 d2 \breathe | % 17
  ees2 ees4 ees4 | % 18
  f4 f4 f2 | % 19
  d2 \breathe d4 d4 | % 20
  ees4 ees4 ees2 | % 21
  c2 c4 c4 \breathe | % 22
  c4 c4 c2 | % 23
  c1 | % 24
  \break
  \mark \default d2 \breathe d2 | % 25
  d1 | % 26
  c2 c2 \breathe | % 27
  c1 | % 28
  d4\> d4 d2 | % 29
  c4 c4 c2 \breathe | % 30
  c2^\markup { \italic "rit." } c2 | % 31
  d1\!\mp | % 32
 \bar "|." }
 } }

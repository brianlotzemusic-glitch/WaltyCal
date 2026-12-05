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

\bookpart { \header { title = "No. 1" instrument = \markup { Trombone 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default bes4\mp bes4 bes2 | % 1
  d4 d4 d2 \breathe | % 2
  ees4 ees4 ees2 | % 3
  ees4 ees4 ees2 \breathe | % 4
  f2 f2 | % 5
  f4 f4 f2 \breathe | % 6
  a4 a4 a2 | % 7
  bes1 \breathe | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  bes4 bes4 bes2 \breathe | % 10
  ees4 ees4 ees2 | % 11
  ees4 ees4 ees2 \breathe | % 12
  d4\< d4 d2 | % 13
  g4 g4 g2 \breathe | % 14
  bes4 bes4 bes2 | % 15
  f1\! \breathe | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  f4 f4 f2 \breathe | % 18
  f4 f4 f2 | % 19
  f4 f4 f2 \breathe | % 20
  bes4 bes4 bes2 | % 21
  g4 g4 g2 \breathe | % 22
  ees4 ees4 ees2 | % 23
  f1 \breathe | % 24
  \break
  \mark \default bes2 bes2 | % 25
  d1 \breathe | % 26
  ees2 ees2 | % 27
  ees1 \breathe | % 28
  ees4\> ees4 ees2 | % 29
  ees4 ees4 ees2 \breathe | % 30
  a2^\markup { \italic "rit." } a2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 88 \mark \default ees4\mp ees4 ees2 | % 1
  ees1 | % 2
  f4 f4 f2 \breathe | % 3
  bes1 | % 4
  ees2 ees2 | % 5
  ees1 \breathe | % 6
  d4 d4 d2 | % 7
  ees1 | % 8
  \break
  \mark \default ees4 ees4 ees2 \breathe | % 9
  ees1 | % 10
  bes4 bes4 bes2 | % 11
  bes1 \breathe | % 12
  ees4\< ees4 ees2 | % 13
  aes4 aes4 aes2 | % 14
  f4 f4 f2 \breathe | % 15
  bes1\! | % 16
  \break
  \mark \default ees4\f ees4 ees2 | % 17
  ees1 \breathe | % 18
  bes4 bes4 bes2 | % 19
  ees1 | % 20
  ees4 ees4 ees2 \breathe | % 21
  aes1 | % 22
  f4 f4 f2 | % 23
  bes1 \breathe | % 24
  \break
  \mark \default ees2 ees2 | % 25
  ees1 | % 26
  aes2 \breathe aes2 | % 27
  aes1 | % 28
  aes4\> aes4 aes2 \breathe | % 29
  f4 f4 f2 | % 30
  d2^\markup { \italic "rit." } d2 | % 31
  ees1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Trombone 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Adagio" 4 = 60 \mark \default a4\mp a4 a2 | % 1
  e2 \breathe e4 e4 | % 2
  e4 e4 e2 \breathe | % 3
  f2 f4 f4 | % 4
  bes2 \breathe bes2 | % 5
  e2 e4 e4 \breathe | % 6
  e4 e4 e2 | % 7
  f1 \breathe | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  e2 \breathe e4 e4 | % 10
  e4 e4 e2 \breathe | % 11
  d2 d4 d4 | % 12
  bes4\< bes4 bes2 \breathe | % 13
  e4 e4 e2 | % 14
  f4 f4 f2 \breathe | % 15
  e1\! | % 16
  \break
  \mark \default a4\f a4 a2 \breathe | % 17
  e2 e4 e4 | % 18
  f4 f4 f2 \breathe | % 19
  bes2 bes4 bes4 | % 20
  bes4 bes4 bes2 \breathe | % 21
  f2 f4 f4 | % 22
  g4 g4 g2 \breathe | % 23
  e1 | % 24
  \break
  \mark \default f2 \breathe f2 | % 25
  d1 \breathe | % 26
  a2 a2 | % 27
  a1 \breathe | % 28
  bes4\> bes4 bes2 | % 29
  g4 g4 g2 \breathe | % 30
  e2^\markup { \italic "rit." } e2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the long notes full and connected and keep the half-note pulse steady. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 80 \mark \default bes2\mp bes2 | % 1
  ees4 ees4 ees2 \breathe | % 2
  ees2 ees2 | % 3
  a4 a4 a2 \breathe | % 4
  bes4 bes4 bes2 | % 5
  ees4 ees4 ees2 \breathe | % 6
  a2 a2 | % 7
  bes1 \breathe | % 8
  \break
  \mark \default g2 g2 | % 9
  ees4 ees4 ees2 \breathe | % 10
  f2 f2 | % 11
  bes4 bes4 bes2 \breathe | % 12
  bes2\< bes2 | % 13
  ees2 ees2 \breathe | % 14
  ees2 ees2 | % 15
  f1\! \breathe | % 16
  \break
  \mark \default bes2\f bes2 | % 17
  ees4 ees4 ees2 \breathe | % 18
  a2 a2 | % 19
  g4 g4 g2 \breathe | % 20
  ees2 ees2 | % 21
  d4 d4 d2 \breathe | % 22
  ees2 ees2 | % 23
  f1 \breathe | % 24
  \break
  \mark \default bes1 | % 25
  bes1 \breathe | % 26
  ees1 | % 27
  ees1 \breathe | % 28
  ees2\> ees2 | % 29
  ees2 ees2 \breathe | % 30
  a2^\markup { \italic "rit." } a2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Trombone 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 92 \mark \default ees2\mp ees4 ees4 | % 1
  ees2 ees2 | % 2
  d2 \breathe d4 d4 | % 3
  ees2 ees2 | % 4
  ees4 ees4 ees4 ees4 \breathe | % 5
  ees2 ees2 | % 6
  d2 d4 d4 | % 7
  ees1 \breathe | % 8
  \break
  \mark \default ees2 ees4 ees4 | % 9
  g2 g2 | % 10
  f2 \breathe f4 f4 | % 11
  f2 f2 | % 12
  ees2\< ees4 ees4 \breathe | % 13
  aes2 aes4 aes4 | % 14
  ees2 ees4 ees4 | % 15
  bes1\! \breathe | % 16
  \break
  \mark \default ees2\f ees4 ees4 | % 17
  ees2 ees2 | % 18
  d2 \breathe d4 d4 | % 19
  ees2 ees2 | % 20
  ees2 ees4 ees4 \breathe | % 21
  aes2 aes2 | % 22
  f2 f4 f4 | % 23
  bes1 \breathe | % 24
  \break
  \mark \default ees1 | % 25
  ees2 ees2 | % 26
  f1 \breathe | % 27
  bes2 bes2 | % 28
  ees2\> ees4 ees4 | % 29
  f2 \breathe f4 f4 | % 30
  d2^\markup { \italic "rit." } d2 | % 31
  ees1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default f4\mp f4 f2 | % 1
  d2 d2 \breathe | % 2
  bes4 bes4 bes2 | % 3
  e2 e2 \breathe | % 4
  f2 f2 | % 5
  f2 f2 \breathe | % 6
  e4 e4 e2 | % 7
  f1 \breathe | % 8
  \break
  \mark \default d4 d4 d2 | % 9
  a2 a2 \breathe | % 10
  g4 g4 g2 | % 11
  g2 g2 \breathe | % 12
  d4\< d4 d2 | % 13
  bes4 bes4 bes2 \breathe | % 14
  f4 f4 f2 | % 15
  e1\! \breathe | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  f2 f2 \breathe | % 18
  e4 e4 e2 | % 19
  f2 f2 \breathe | % 20
  d4 d4 d2 | % 21
  bes2 bes2 \breathe | % 22
  g4 g4 g2 | % 23
  e1 \breathe | % 24
  \break
  \mark \default f2 f2 | % 25
  d1 \breathe | % 26
  g2 g2 | % 27
  e1 \breathe | % 28
  d4\> d4 d2 | % 29
  g4 g4 g2 \breathe | % 30
  e2^\markup { \italic "rit." } e2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Trombone 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Adagio" 4 = 66 \mark \default bes,4\mp bes,4 bes,2 | % 1
  bes,1 \breathe | % 2
  f,4 f,4 f,2 | % 3
  f,1 \breathe | % 4
  a,2 a,2 | % 5
  bes,1 \breathe | % 6
  a,4 a,4 a,2 | % 7
  bes,1 \breathe | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  bes1 \breathe | % 10
  ees4 ees4 ees2 | % 11
  ees1 \breathe | % 12
  a4\< a4 a2 | % 13
  g4 g4 g2 \breathe | % 14
  ees4 ees4 ees2 | % 15
  f1\! \breathe | % 16
  \break
  \mark \default f4\f f4 f2 | % 17
  bes1 \breathe | % 18
  f4 f4 f2 | % 19
  f1 \breathe | % 20
  bes4 bes4 bes2 | % 21
  ees1 \breathe | % 22
  ees4 ees4 ees2 | % 23
  f1 \breathe | % 24
  \break
  \mark \default bes2 bes2 | % 25
  d1 \breathe | % 26
  ees2 ees2 | % 27
  ees1 \breathe | % 28
  ees4\> ees4 ees2 | % 29
  ees4 ees4 ees2 \breathe | % 30
  a2^\markup { \italic "rit." } a2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default f4\mp f4 f4 f4 | % 1
  g1 | % 2
  e4 e4 e4 e4 \breathe | % 3
  f1 | % 4
  d2 d4 d4 | % 5
  g1 \breathe | % 6
  e4 e4 e4 e4 | % 7
  f1 | % 8
  \break
  \mark \default f4 f4 f4 f4 \breathe | % 9
  bes1 | % 10
  bes4 bes4 bes4 bes4 | % 11
  a1 \breathe | % 12
  d4\< d4 d4 d4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 g4 g4 \breathe | % 15
  e1\! | % 16
  \break
  \mark \default f4\f f4 f4 f4 | % 17
  e1 \breathe | % 18
  f4 f4 f4 f4 | % 19
  bes1 | % 20
  bes4 bes4 bes4 bes4 \breathe | % 21
  f1 | % 22
  g4 g4 g4 g4 | % 23
  e1 \breathe | % 24
  \break
  \mark \default f2 f2 | % 25
  bes2 bes2 | % 26
  bes2 \breathe bes2 | % 27
  e2 e2 | % 28
  f4\> f4 f4 f4 \breathe | % 29
  g4 g4 g4 g4 | % 30
  e2^\markup { \italic "rit." } e2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Trombone 3 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Andante" 4 = 84 \mark \default ees4\mp ees4 ees2 | % 1
  ees1 | % 2
  aes4 aes4 aes2 \breathe | % 3
  aes1 | % 4
  ees2 ees2 | % 5
  ees1 \breathe | % 6
  d4 d4 d2 | % 7
  ees1 | % 8
  \break
  \mark \default ees4 ees4 ees2 \breathe | % 9
  aes1 | % 10
  d4 d4 d2 | % 11
  bes1 \breathe | % 12
  ees4\< ees4 ees2 | % 13
  aes4 aes4 aes2 | % 14
  f4 f4 f2 \breathe | % 15
  bes1\! | % 16
  \break
  \mark \default ees4\f ees4 ees2 | % 17
  ees1 \breathe | % 18
  g4 g4 g2 | % 19
  g1 | % 20
  ees4 ees4 ees2 \breathe | % 21
  aes1 | % 22
  aes4 aes4 aes2 | % 23
  bes1 \breathe | % 24
  \break
  \mark \default ees2 ees2 | % 25
  ees1 | % 26
  aes2 \breathe aes2 | % 27
  aes1 | % 28
  aes4\> aes4 aes2 \breathe | % 29
  f4 f4 f2 | % 30
  d2^\markup { \italic "rit." } d2 | % 31
  ees1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Moderato" 4 = 96 \mark \default bes4\mp bes4 bes2 | % 1
  ees2 ees4 ees4 | % 2
  ees4 ees4 ees2 \breathe | % 3
  f2 f4 f4 | % 4
  bes2 bes2 | % 5
  ees2 \breathe ees4 ees4 | % 6
  a4 a4 a2 | % 7
  bes1 \breathe | % 8
  \break
  \mark \default d4 d4 d2 | % 9
  ees2 ees4 ees4 | % 10
  ees4 ees4 ees2 \breathe | % 11
  bes2 bes4 bes4 | % 12
  bes4\< bes4 bes2 | % 13
  ees4 ees4 ees2 \breathe | % 14
  ees4 ees4 ees2 | % 15
  f1\! | % 16
  \break
  \mark \default bes4\f bes4 bes2 \breathe | % 17
  ees2 ees4 ees4 | % 18
  d4 d4 d2 | % 19
  g2 \breathe g4 g4 | % 20
  ees4 ees4 ees2 | % 21
  f2 f4 f4 \breathe | % 22
  ees4 ees4 ees2 | % 23
  f1 | % 24
  \break
  \mark \default bes2 \breathe bes2 | % 25
  bes1 | % 26
  ees2 ees2 \breathe | % 27
  f1 | % 28
  bes4\> bes4 bes2 | % 29
  ees4 ees4 ees2 \breathe | % 30
  a2^\markup { \italic "rit." } a2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
 } }

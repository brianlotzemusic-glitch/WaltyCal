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

\bookpart { \header { title = "No. 1" instrument = \markup { Trombone 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f1--\mp | % 9
  f1-- \breathe | % 10
  g1-- | % 11
  g1-- \breathe | % 12
  a1--\< | % 13
  bes1-- \breathe | % 14
  bes1-- | % 15
  a1--\! \breathe | % 16
  \break
  \mark \default a,4--\f a,2-- a,4-- | % 17
  c4-- c2-- c4-- \breathe | % 18
  c4-- c2-- c4-- | % 19
  a,4-- a,2-- a,4-- \breathe | % 20
  bes,4-- bes,2-- bes,4-- | % 21
  bes,4-- bes,2-- bes,4-- \breathe | % 22
  g,4-- g,2-- g,4-- | % 23
  a,4-- a,2-- a,4-- \breathe | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 \breathe | % 26
  g2 g2 | % 27
  g1 \breathe | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 \breathe | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 88 \mark \default r4 g2--\mp g4-- | % 1
  r4 g2-- g4-- | % 2
  r4 aes2-- aes4-- | % 3
  r4 bes2-- bes4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 bes2-- bes4-- | % 8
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
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- \breathe | % 19
  g1-- | % 20
  g1-- | % 21
  aes1-- \breathe | % 22
  aes1-- | % 23
  bes1-- | % 24
  \break
  \mark \default bes,4-- bes,2-- \breathe bes,4-- | % 25
  bes,4-- bes,2-- bes,4-- | % 26
  c4-- c2-- c4-- \breathe | % 27
  c4-- c2-- c4-- | % 28
  c4--\> c2-- c4-- | % 29
  c4-- c2-- \breathe c4-- | % 30
  bes,4--^\markup { \italic "rit." } bes,2-- bes,4-- | % 31
  bes,4--\!\mp bes,2-- bes,4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Trombone 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes4\mp bes4 bes2 | % 9
  g2 \breathe g4 g4 | % 10
  g4 g4 g2 \breathe | % 11
  a2 a4 a4 | % 12
  bes4\< bes4 bes2 \breathe | % 13
  g4 g4 g2 | % 14
  f4 f4 f2 \breathe | % 15
  g1\! | % 16
  \break
  \mark \default f,1--\f \breathe | % 17
  g,1-- | % 18
  a,1-- \breathe | % 19
  bes,1-- | % 20
  bes,1-- \breathe | % 21
  c1-- | % 22
  bes,1-- \breathe | % 23
  g,1-- | % 24
  \break
  \mark \default r4 a4-. r4 a4-. | % 25
  r4 a4-. r4 a4-. | % 26
  r4 a4-. r4 a4-. | % 27
  r4 a4-. r4 a4-. | % 28
  r4 f4-.\> r4 f4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 a4-.\!\mp r4 a4-. | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the long notes full and connected and keep the half-note pulse steady. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 80 \mark \default f1--\mp | % 1
  g1-- \breathe | % 2
  g1-- | % 3
  f1-- \breathe | % 4
  f1-- | % 5
  g1-- \breathe | % 6
  f1-- | % 7
  f1-- | % 8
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
  \mark \default r4 f4-.\f r4 f4-. | % 17
  r4 g4-. r4 g4-. | % 18
  r4 f4-. r4 f4-. | % 19
  r4 bes4-. r4 bes4-. | % 20
  r4 g4-. r4 g4-. | % 21
  r4 f4-. r4 f4-. | % 22
  r4 g4-. r4 g4-. | % 23
  r4 a4-. r4 a4-. | % 24
  \break
  \mark \default f1 | % 25
  f1 \breathe | % 26
  g1 | % 27
  g1 \breathe | % 28
  g2\> g2 | % 29
  g2 g2 \breathe | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Trombone 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 92 \mark \default r4 bes,4-.\mp r4 bes,4-. | % 1
  r4 bes,4-. r4 bes,4-. | % 2
  r4 bes,4-. r4 bes,4-. | % 3
  r4 bes,4-. r4 bes,4-. | % 4
  r4 bes,4-. r4 bes,4-. | % 5
  r4 bes,4-. r4 bes,4-. | % 6
  r4 bes,4-. r4 bes,4-. | % 7
  r4 bes,4-. r4 bes,4-. | % 8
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
  \mark \default bes1--\f | % 17
  bes1-- | % 18
  bes1-- \breathe | % 19
  bes1-- | % 20
  g1-- | % 21
  aes1-- \breathe | % 22
  aes1-- | % 23
  bes1-- | % 24
  \break
  \mark \default r4 g,2-- g,4-- | % 25
  r4 g,2-- g,4-- | % 26
  r4 aes,2-- aes,4-- | % 27
  r4 bes,2-- bes,4-- | % 28
  r4 c2--\> c4-- | % 29
  r4 c2-- c4-- | % 30
  r4 bes,2--^\markup { \italic "rit." } bes,4-- | % 31
  r4 bes,2--\!\mp bes,4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a,1--\mp | % 9
  a,1-- \breathe | % 10
  bes,1-- | % 11
  c1-- \breathe | % 12
  c1--\< | % 13
  bes,1-- \breathe | % 14
  bes,1-- | % 15
  g,1--\! \breathe | % 16
  \break
  \mark \default a,4--\f a,2-- a,4-- | % 17
  a,4-- a,2-- a,4-- \breathe | % 18
  a,4-- a,2-- a,4-- | % 19
  a,4-- a,2-- a,4-- \breathe | % 20
  bes,4-- bes,2-- bes,4-- | % 21
  bes,4-- bes,2-- bes,4-- \breathe | % 22
  bes,4-- bes,2-- bes,4-- | % 23
  c4-- c2-- c4-- | % 24
  \break
  \mark \default r4 a4-. r4 a4-. | % 25
  r4 bes4-. r4 bes4-. | % 26
  r4 g4-. r4 g4-. | % 27
  r4 g4-. r4 g4-. | % 28
  r4 a4-.\> r4 a4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 a4-.\!\mp r4 a4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Trombone 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Adagio" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f1--\mp | % 9
  f1-- \breathe | % 10
  g1-- | % 11
  g1-- \breathe | % 12
  f1--\< | % 13
  bes1-- \breathe | % 14
  g1-- | % 15
  a1--\! \breathe | % 16
  \break
  \mark \default a,4--\f a,2-- a,4-- | % 17
  f,4-- f,2-- \breathe f,4-- | % 18
  f,4-- f,2-- f,4-- | % 19
  f,4-- f,2-- \breathe f,4-- | % 20
  f,4-- f,2-- f,4-- | % 21
  g,4-- g,2-- \breathe g,4-- | % 22
  c4-- c2-- c4-- | % 23
  a,4-- a,2-- \breathe a,4-- | % 24
  \break
  \mark \default f2 f2 | % 25
  f1 \breathe | % 26
  g2 g2 | % 27
  g1 \breathe | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 \breathe | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default r4 a,2--\mp a,4-- | % 1
  r4 bes,2-- bes,4-- | % 2
  r4 g,2-- g,4-- | % 3
  r4 a,2-- a,4-- | % 4
  r4 a,2-- a,4-- | % 5
  r4 bes,2-- bes,4-- | % 6
  r4 c2-- c4-- | % 7
  r4 a,2-- a,4-- | % 8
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
  \mark \default f1--\f | % 17
  g1-- | % 18
  a1-- \breathe | % 19
  bes1-- | % 20
  bes1-- | % 21
  a1-- \breathe | % 22
  bes1-- | % 23
  g1-- | % 24
  \break
  \mark \default a4-- a2-- \breathe a4-- | % 25
  bes4-- bes2-- bes4-- | % 26
  g4-- g2-- g4-- \breathe | % 27
  g4-- g2-- g4-- | % 28
  a4--\> a2-- a4-- | % 29
  g4-- g2-- \breathe g4-- | % 30
  g4--^\markup { \italic "rit." } g2-- g4-- | % 31
  a4--\!\mp a2-- a4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Trombone 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Andante" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g4\mp g4 g2 | % 9
  aes1 | % 10
  f4 f4 f2 \breathe | % 11
  bes1 | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 \breathe | % 14
  aes4 aes4 aes2 | % 15
  bes1\! | % 16
  \break
  \mark \default bes,1--\f \breathe | % 17
  bes,1-- | % 18
  bes,1-- | % 19
  bes,1-- \breathe | % 20
  c1-- | % 21
  c1-- | % 22
  f,1-- \breathe | % 23
  f,1-- | % 24
  \break
  \mark \default r4 bes,4-. r4 bes,4-. | % 25
  r4 bes,4-. r4 bes,4-. | % 26
  r4 c4-. r4 c4-. | % 27
  r4 c4-. r4 c4-. | % 28
  r4 c4-.\> r4 c4-. | % 29
  r4 c4-. r4 c4-. | % 30
  r4 bes,4-.^\markup { \italic "rit." } r4 bes,4-. | % 31
  r4 bes,4-.\!\mp r4 bes,4-. | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Moderato" 4 = 96 \mark \default f1--\mp | % 1
  g1-- | % 2
  g1-- \breathe | % 3
  a1-- | % 4
  bes1-- | % 5
  g1-- \breathe | % 6
  f1-- | % 7
  f1-- | % 8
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
  \mark \default r4 f4-.\f r4 f4-. | % 17
  r4 g4-. r4 g4-. | % 18
  r4 f4-. r4 f4-. | % 19
  r4 bes4-. r4 bes4-. | % 20
  r4 g4-. r4 g4-. | % 21
  r4 f4-. r4 f4-. | % 22
  r4 g4-. r4 g4-. | % 23
  r4 a4-. r4 a4-. | % 24
  \break
  \mark \default f2 f2 | % 25
  g1 | % 26
  g2 \breathe g2 | % 27
  a1 | % 28
  g4\> g4 g2 \breathe | % 29
  g4 g4 g2 | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 } }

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

\bookpart { \header { title = "No. 1" instrument = \markup { String Bass — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default bes4-.\mp r4 f4-. r4 | % 1
  d4-. r4 a4-. r4 | % 2
  ees4-. r4 bes4-. r4 | % 3
  ees4-. r4 g4-. r4 | % 4
  f4-. r4 a4-. r4 | % 5
  f4-. r4 a4-. r4 | % 6
  a4-. r4 a4-. r4 | % 7
  bes4-. r4 f4-. r4 | % 8
  \break
  \mark \default bes4-- d4-- f4-- bes4-- | % 9
  bes4-- f4-- f4-- bes4-- \breathe | % 10
  ees4-- ees4-- g4-- f4-- | % 11
  ees4-- g4-- g4-- f4-- \breathe | % 12
  d4--\< f4-- a4-- ees4-- | % 13
  g4-- bes4-- bes4-- a4-- \breathe | % 14
  bes4-- d4-- f4-- bes4-- | % 15
  f4--\! a4-- a4-- g4-- \breathe | % 16
  \break
  \mark \default f2--\f a2-- | % 17
  f2-- a2-- \breathe | % 18
  f2-- a2-- | % 19
  f2-- a2-- \breathe | % 20
  bes2-- f2-- | % 21
  g2-- d2-- \breathe | % 22
  ees2-- g2-- | % 23
  f2-- a2-- \breathe | % 24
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
\score { \header { piece = "No. 2" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 88 \mark \default ees1--\mp | % 1
  ees1-- | % 2
  f1-- \breathe | % 3
  bes1-- | % 4
  ees1-- | % 5
  ees1-- \breathe | % 6
  d1-- | % 7
  ees1-- | % 8
  \break
  \mark \default ees4-. r4 bes4-. r4 | % 9
  ees4-. r4 bes4-. r4 | % 10
  bes4-. r4 f4-. r4 | % 11
  bes4-. r4 f4-. r4 | % 12
  ees4-.\< r4 bes4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  f4-. r4 aes4-. r4 | % 15
  bes4-.\! r4 f4-. r4 | % 16
  \break
  \mark \default ees4--\f g4-- bes4-- f4-- | % 17
  ees4-- bes4-- bes4-- f4-- | % 18
  bes4-- d4-- f4-- bes4-- \breathe | % 19
  ees4-- bes4-- bes4-- f4-- | % 20
  ees4-- ees4-- g4-- f4-- | % 21
  aes4-- ees4-- ees4-- bes4-- \breathe | % 22
  f4-- aes4-- aes4-- g4-- | % 23
  bes4-- f4-- f4-- bes4-- | % 24
  \break
  \mark \default ees2-- \breathe bes2-- | % 25
  ees2-- bes2-- | % 26
  aes2-- aes2-- \breathe | % 27
  aes2-- ees2-- | % 28
  aes2--\> ees2-- | % 29
  f2-- \breathe aes2-- | % 30
  d2--^\markup { \italic "rit." } f2-- | % 31
  ees2--\!\mp bes2-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { String Bass — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Adagio" 4 = 60 \mark \default a2--\mp a2-- | % 1
  e2-- \breathe g2-- | % 2
  e2-- g2-- \breathe | % 3
  f2-- a2-- | % 4
  bes2-- \breathe f2-- | % 5
  e2-- g2-- \breathe | % 6
  e2-- g2-- | % 7
  f2-- \breathe a2-- | % 8
  \break
  \mark \default bes4 bes4 bes2 \breathe | % 9
  e2 e4 e4 | % 10
  e4 e4 e2 \breathe | % 11
  d2 d4 d4 | % 12
  bes4\< bes4 bes2 \breathe | % 13
  e4 e4 e2 | % 14
  f4 f4 f2 \breathe | % 15
  e1\! | % 16
  \break
  \mark \default a4--\f a4-- a4-- bes4-- \breathe | % 17
  e4-- g4-- g4-- f4-- | % 18
  f4-- a4-- a4-- g4-- \breathe | % 19
  bes4-- d4-- d4-- bes4-- | % 20
  bes4-- d4-- f4-- bes4-- \breathe | % 21
  f4-- a4-- a4-- g4-- | % 22
  g4-- bes4-- d4-- a4-- \breathe | % 23
  e4-- g4-- g4-- f4-- | % 24
  \break
  \mark \default f4-. r4 a4-. r4 | % 25
  d4-. r4 a4-. r4 | % 26
  a4-. r4 e4-. r4 | % 27
  a4-. r4 e4-. r4 | % 28
  bes4-.\> r4 f4-. r4 | % 29
  g4-. r4 d4-. r4 | % 30
  e4-.^\markup { \italic "rit." } r4 g4-. r4 | % 31
  f4-.\!\mp r4 a4-. r4 | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the long notes full and connected and keep the half-note pulse steady. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 80 \mark \default bes4--\mp d4-- f4-- bes4-- | % 1
  ees4-- bes4-- bes4-- f4-- \breathe | % 2
  ees4-- ees4-- g4-- f4-- | % 3
  a4-- a4-- a4-- bes4-- \breathe | % 4
  bes4-- d4-- f4-- bes4-- | % 5
  ees4-- g4-- g4-- f4-- \breathe | % 6
  a4-- a4-- a4-- bes4-- | % 7
  bes4-- f4-- f4-- bes4-- \breathe | % 8
  \break
  \mark \default g1-- | % 9
  ees1-- \breathe | % 10
  f1-- | % 11
  bes1-- \breathe | % 12
  bes1--\< | % 13
  ees1-- \breathe | % 14
  ees1-- | % 15
  f1--\! \breathe | % 16
  \break
  \mark \default bes4-.\f r4 f4-. r4 | % 17
  ees4-. r4 g4-. r4 | % 18
  a4-. r4 a4-. r4 | % 19
  g4-. r4 d4-. r4 | % 20
  ees4-. r4 bes4-. r4 | % 21
  d4-. r4 a4-. r4 | % 22
  ees4-. r4 g4-. r4 | % 23
  f4-. r4 a4-. r4 | % 24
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

\bookpart { \header { title = "No. 5" instrument = \markup { String Bass — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 92 \mark \default ees4-.\mp r4 bes4-. r4 | % 1
  ees4-. r4 bes4-. r4 | % 2
  d4-. r4 f4-. r4 | % 3
  ees4-. r4 bes4-. r4 | % 4
  ees4-. r4 bes4-. r4 | % 5
  ees4-. r4 bes4-. r4 | % 6
  d4-. r4 f4-. r4 | % 7
  ees4-. r4 bes4-. r4 | % 8
  \break
  \mark \default ees2-- g2-- | % 9
  g2-- d2-- | % 10
  f2-- \breathe aes2-- | % 11
  f2-- aes2-- | % 12
  ees2--\< g2-- \breathe | % 13
  aes2-- ees2-- | % 14
  ees2-- bes2-- | % 15
  bes2--\! \breathe f2-- | % 16
  \break
  \mark \default ees4--\f g4-- bes4-- f4-- | % 17
  ees4-- bes4-- bes4-- f4-- \breathe | % 18
  d4-- d4-- f4-- ees4-- | % 19
  ees4-- bes4-- bes4-- f4-- | % 20
  ees4-- ees4-- g4-- f4-- \breathe | % 21
  aes4-- ees4-- ees4-- bes4-- | % 22
  f4-- aes4-- aes4-- g4-- | % 23
  bes4-- f4-- f4-- bes4-- \breathe | % 24
  \break
  \mark \default ees1-- | % 25
  ees1-- | % 26
  f1-- \breathe | % 27
  bes1-- | % 28
  ees1--\> | % 29
  f1-- \breathe | % 30
  d1--^\markup { \italic "rit." } | % 31
  ees1--\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default f1--\mp | % 1
  f1-- \breathe | % 2
  f1-- | % 3
  e1-- \breathe | % 4
  f1-- | % 5
  f1-- \breathe | % 6
  e1-- | % 7
  f1-- \breathe | % 8
  \break
  \mark \default f4-- a4-- a4-- g4-- | % 9
  d4-- a4-- a4-- e4-- \breathe | % 10
  g4-- bes4-- d4-- a4-- | % 11
  e4-- g4-- g4-- f4-- \breathe | % 12
  f4--\< a4-- a4-- g4-- | % 13
  g4-- d4-- d4-- a4-- \breathe | % 14
  g4-- bes4-- d4-- a4-- | % 15
  e4--\! g4-- g4-- f4-- \breathe | % 16
  \break
  \mark \default f2--\f a2-- | % 17
  f2-- a2-- \breathe | % 18
  f2-- a2-- | % 19
  f2-- a2-- \breathe | % 20
  bes2-- f2-- | % 21
  bes2-- f2-- \breathe | % 22
  g2-- d2-- | % 23
  e2-- g2-- \breathe | % 24
  \break
  \mark \default f4-. r4 a4-. r4 | % 25
  bes4-. r4 f4-. r4 | % 26
  bes4-. r4 d4-. r4 | % 27
  e4-. r4 g4-. r4 | % 28
  f4-.\> r4 a4-. r4 | % 29
  g4-. r4 d4-. r4 | % 30
  e4-.^\markup { \italic "rit." } r4 g4-. r4 | % 31
  f4-.\!\mp r4 a4-. r4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { String Bass — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Adagio" 4 = 66 \mark \default bes4-.\mp r4 f4-. r4 | % 1
  bes4-. r4 f4-. r4 | % 2
  f4-. r4 a4-. r4 | % 3
  f4-. r4 a4-. r4 | % 4
  a4-. r4 a4-. r4 | % 5
  bes4-. r4 f4-. r4 | % 6
  a4-. r4 a4-. r4 | % 7
  bes4-. r4 f4-. r4 | % 8
  \break
  \mark \default bes4-- d4-- f4-- bes4-- | % 9
  bes4-- f4-- f4-- bes4-- \breathe | % 10
  ees4-- ees4-- g4-- f4-- | % 11
  ees4-- g4-- g4-- f4-- \breathe | % 12
  a4--\< a4-- a4-- bes4-- | % 13
  g4-- d4-- d4-- a4-- \breathe | % 14
  ees4-- ees4-- g4-- f4-- | % 15
  f4--\! a4-- a4-- g4-- \breathe | % 16
  \break
  \mark \default f2--\f a2-- | % 17
  bes2-- f2-- \breathe | % 18
  f2-- a2-- | % 19
  f2-- a2-- \breathe | % 20
  bes2-- f2-- | % 21
  ees2-- bes2-- \breathe | % 22
  ees2-- g2-- | % 23
  f2-- a2-- \breathe | % 24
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
\score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default f1--\mp | % 1
  g1-- | % 2
  e1-- \breathe | % 3
  f1-- | % 4
  d1-- | % 5
  g1-- \breathe | % 6
  e1-- | % 7
  f1-- | % 8
  \break
  \mark \default f4-. r4 a4-. r4 | % 9
  bes4-. r4 f4-. r4 | % 10
  bes4-. r4 d4-. r4 | % 11
  a4-. r4 e4-. r4 | % 12
  d4-.\< r4 a4-. r4 | % 13
  g4-. r4 d4-. r4 | % 14
  g4-. r4 d4-. r4 | % 15
  e4-.\! r4 g4-. r4 | % 16
  \break
  \mark \default f4--\f a4-- a4-- g4-- | % 17
  e4-- g4-- g4-- f4-- | % 18
  f4-- a4-- a4-- g4-- \breathe | % 19
  bes4-- f4-- f4-- bes4-- | % 20
  bes4-- d4-- f4-- bes4-- | % 21
  f4-- a4-- a4-- g4-- \breathe | % 22
  g4-- bes4-- d4-- a4-- | % 23
  e4-- g4-- g4-- f4-- | % 24
  \break
  \mark \default f2-- \breathe a2-- | % 25
  bes2-- f2-- | % 26
  bes2-- d2-- \breathe | % 27
  e2-- g2-- | % 28
  f2--\> a2-- | % 29
  g2-- \breathe d2-- | % 30
  e2--^\markup { \italic "rit." } g2-- | % 31
  f2--\!\mp a2-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { String Bass — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Andante" 4 = 84 \mark \default ees2--\mp bes2-- | % 1
  ees2-- bes2-- | % 2
  aes2-- \breathe aes2-- | % 3
  aes2-- ees2-- | % 4
  ees2-- bes2-- \breathe | % 5
  ees2-- bes2-- | % 6
  d2-- f2-- | % 7
  ees2-- \breathe bes2-- | % 8
  \break
  \mark \default ees4 ees4 ees2 | % 9
  aes1 \breathe | % 10
  d4 d4 d2 | % 11
  bes1 | % 12
  ees4\< ees4 ees2 \breathe | % 13
  aes4 aes4 aes2 | % 14
  f4 f4 f2 | % 15
  bes1\! \breathe | % 16
  \break
  \mark \default ees4--\f g4-- bes4-- f4-- | % 17
  ees4-- bes4-- bes4-- f4-- | % 18
  g4-- bes4-- d4-- aes4-- \breathe | % 19
  g4-- d4-- d4-- aes4-- | % 20
  ees4-- ees4-- g4-- f4-- | % 21
  aes4-- ees4-- ees4-- bes4-- \breathe | % 22
  aes4-- aes4-- aes4-- bes4-- | % 23
  bes4-- f4-- f4-- bes4-- | % 24
  \break
  \mark \default ees4-. r4 bes4-. r4 | % 25
  ees4-. r4 bes4-. r4 | % 26
  aes4-. r4 aes4-. r4 | % 27
  aes4-. r4 ees4-. r4 | % 28
  aes4-.\> r4 ees4-. r4 | % 29
  f4-. r4 aes4-. r4 | % 30
  d4-.^\markup { \italic "rit." } r4 f4-. r4 | % 31
  ees4-.\!\mp r4 bes4-. r4 | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Moderato" 4 = 96 \mark \default bes4--\mp d4-- f4-- bes4-- | % 1
  ees4-- bes4-- bes4-- f4-- | % 2
  ees4-- ees4-- g4-- f4-- \breathe | % 3
  f4-- a4-- a4-- g4-- | % 4
  bes4-- d4-- f4-- bes4-- | % 5
  ees4-- g4-- g4-- f4-- \breathe | % 6
  a4-- a4-- a4-- bes4-- | % 7
  bes4-- f4-- f4-- bes4-- | % 8
  \break
  \mark \default d1-- \breathe | % 9
  ees1-- | % 10
  ees1-- | % 11
  bes1-- \breathe | % 12
  bes1--\< | % 13
  ees1-- | % 14
  ees1-- \breathe | % 15
  f1--\! | % 16
  \break
  \mark \default bes4-.\f r4 f4-. r4 | % 17
  ees4-. r4 bes4-. r4 | % 18
  d4-. r4 a4-. r4 | % 19
  g4-. r4 d4-. r4 | % 20
  ees4-. r4 bes4-. r4 | % 21
  f4-. r4 a4-. r4 | % 22
  ees4-. r4 g4-. r4 | % 23
  f4-. r4 a4-. r4 | % 24
  \break
  \mark \default bes2 bes2 | % 25
  bes1 | % 26
  ees2 \breathe ees2 | % 27
  f1 | % 28
  bes4\> bes4 bes2 \breathe | % 29
  ees4 ees4 ees2 | % 30
  a2^\markup { \italic "rit." } a2 | % 31
  bes1\!\mp | % 32
 \bar "|." }
 } }

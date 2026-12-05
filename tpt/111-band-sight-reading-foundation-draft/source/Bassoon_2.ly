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

\bookpart { \header { title = "No. 1" instrument = \markup { Bassoon 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default bes,4-.\mp r4 f,4-. r4 | % 1
  d,4-. r4 a,4-. r4 | % 2
  ees,4-. r4 bes,4-. r4 | % 3
  ees,4-. r4 g,4-. r4 | % 4
  f,4-. r4 a,4-. r4 | % 5
  f,4-. r4 a,4-. r4 | % 6
  a,4-. r4 a,4-. r4 | % 7
  bes,4-. r4 f,4-. r4 | % 8
  \break
  \mark \default bes,4-- d,4-- f,4-- bes,4-- | % 9
  bes,4-- f,4-- f,4-- bes,4-- \breathe | % 10
  ees,4-- ees,4-- g,4-- f,4-- | % 11
  ees,4-- g,4-- g,4-- f,4-- \breathe | % 12
  d,4--\< f,4-- a,4-- ees,4-- | % 13
  g,4-- bes,4-- bes,4-- a,4-- \breathe | % 14
  bes,4-- d,4-- f,4-- bes,4-- | % 15
  f,4--\! a,4-- a,4-- g,4-- \breathe | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  f,2-- a,2-- \breathe | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- \breathe | % 20
  bes,2-- f,2-- | % 21
  g,2-- d,2-- \breathe | % 22
  ees,2-- g,2-- | % 23
  f,2-- a,2-- \breathe | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  d,1 \breathe | % 26
  ees,2 ees,2 | % 27
  ees,1 \breathe | % 28
  ees,4\> ees,4 ees,2 | % 29
  ees,4 ees,4 ees,2 \breathe | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 88 \mark \default ees,1--\mp | % 1
  ees,1-- | % 2
  f,1-- \breathe | % 3
  bes,1-- | % 4
  ees,1-- | % 5
  ees,1-- \breathe | % 6
  d,1-- | % 7
  ees,1-- | % 8
  \break
  \mark \default ees,4-. r4 bes,4-. r4 | % 9
  ees,4-. r4 bes,4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  f,4-. r4 aes,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  bes,4-- d,4-- f,4-- bes,4-- \breathe | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- \breathe | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,2-- \breathe bes,2-- | % 25
  ees,2-- bes,2-- | % 26
  aes,2-- aes,2-- \breathe | % 27
  aes,2-- ees,2-- | % 28
  aes,2--\> ees,2-- | % 29
  f,2-- \breathe aes,2-- | % 30
  d,2--^\markup { \italic "rit." } f,2-- | % 31
  ees,2--\!\mp bes,2-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Bassoon 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Adagio" 4 = 60 \mark \default a,2--\mp a,2-- | % 1
  e,2-- \breathe g,2-- | % 2
  e,2-- g,2-- \breathe | % 3
  f,2-- a,2-- | % 4
  bes,2-- \breathe f,2-- | % 5
  e,2-- g,2-- \breathe | % 6
  e,2-- g,2-- | % 7
  f,2-- \breathe a,2-- | % 8
  \break
  \mark \default bes,4 bes,4 bes,2 \breathe | % 9
  e,2 e,4 e,4 | % 10
  e,4 e,4 e,2 \breathe | % 11
  d,2 d,4 d,4 | % 12
  bes,4\< bes,4 bes,2 \breathe | % 13
  e,4 e,4 e,2 | % 14
  f,4 f,4 f,2 \breathe | % 15
  e,1\! | % 16
  \break
  \mark \default a,4--\f a,4-- a,4-- bes,4-- \breathe | % 17
  e,4-- g,4-- g,4-- f,4-- | % 18
  f,4-- a,4-- a,4-- g,4-- \breathe | % 19
  bes,4-- d,4-- d,4-- bes,4-- | % 20
  bes,4-- d,4-- f,4-- bes,4-- \breathe | % 21
  f,4-- a,4-- a,4-- g,4-- | % 22
  g,4-- bes,4-- d,4-- a,4-- \breathe | % 23
  e,4-- g,4-- g,4-- f,4-- | % 24
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 25
  d,4-. r4 a,4-. r4 | % 26
  a,4-. r4 e,4-. r4 | % 27
  a,4-. r4 e,4-. r4 | % 28
  bes,4-.\> r4 f,4-. r4 | % 29
  g,4-. r4 d,4-. r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  f,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the long notes full and connected and keep the half-note pulse steady. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 80 \mark \default bes,4--\mp d,4-- f,4-- bes,4-- | % 1
  ees,4-- bes,4-- bes,4-- f,4-- \breathe | % 2
  ees,4-- ees,4-- g,4-- f,4-- | % 3
  a,4-- a,4-- a,4-- bes,4-- \breathe | % 4
  bes,4-- d,4-- f,4-- bes,4-- | % 5
  ees,4-- g,4-- g,4-- f,4-- \breathe | % 6
  a,4-- a,4-- a,4-- bes,4-- | % 7
  bes,4-- f,4-- f,4-- bes,4-- \breathe | % 8
  \break
  \mark \default g,1-- | % 9
  ees,1-- \breathe | % 10
  f,1-- | % 11
  bes,1-- \breathe | % 12
  bes,1--\< | % 13
  ees,1-- \breathe | % 14
  ees,1-- | % 15
  f,1--\! \breathe | % 16
  \break
  \mark \default bes,4-.\f r4 f,4-. r4 | % 17
  ees,4-. r4 g,4-. r4 | % 18
  a,4-. r4 a,4-. r4 | % 19
  g,4-. r4 d,4-. r4 | % 20
  ees,4-. r4 bes,4-. r4 | % 21
  d,4-. r4 a,4-. r4 | % 22
  ees,4-. r4 g,4-. r4 | % 23
  f,4-. r4 a,4-. r4 | % 24
  \break
  \mark \default bes,1 | % 25
  bes,1 \breathe | % 26
  ees,1 | % 27
  ees,1 \breathe | % 28
  ees,2\> ees,2 | % 29
  ees,2 ees,2 \breathe | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Bassoon 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 92 \mark \default ees,4-.\mp r4 bes,4-. r4 | % 1
  ees,4-. r4 bes,4-. r4 | % 2
  d,4-. r4 f,4-. r4 | % 3
  ees,4-. r4 bes,4-. r4 | % 4
  ees,4-. r4 bes,4-. r4 | % 5
  ees,4-. r4 bes,4-. r4 | % 6
  d,4-. r4 f,4-. r4 | % 7
  ees,4-. r4 bes,4-. r4 | % 8
  \break
  \mark \default ees,2-- g,2-- | % 9
  g,2-- d,2-- | % 10
  f,2-- \breathe aes,2-- | % 11
  f,2-- aes,2-- | % 12
  ees,2--\< g,2-- \breathe | % 13
  aes,2-- ees,2-- | % 14
  ees,2-- bes,2-- | % 15
  bes,2--\! \breathe f,2-- | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- \breathe | % 18
  d,4-- d,4-- f,4-- ees,4-- | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- \breathe | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  f,4-- aes,4-- aes,4-- g,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- \breathe | % 24
  \break
  \mark \default ees,1-- | % 25
  ees,1-- | % 26
  f,1-- \breathe | % 27
  bes,1-- | % 28
  ees,1--\> | % 29
  f,1-- \breathe | % 30
  d,1--^\markup { \italic "rit." } | % 31
  ees,1--\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default f,1--\mp | % 1
  f,1-- \breathe | % 2
  f,1-- | % 3
  e,1-- \breathe | % 4
  f,1-- | % 5
  f,1-- \breathe | % 6
  e,1-- | % 7
  f,1-- \breathe | % 8
  \break
  \mark \default f,4-- a,4-- a,4-- g,4-- | % 9
  d,4-- a,4-- a,4-- e,4-- \breathe | % 10
  g,4-- bes,4-- d,4-- a,4-- | % 11
  e,4-- g,4-- g,4-- f,4-- \breathe | % 12
  f,4--\< a,4-- a,4-- g,4-- | % 13
  g,4-- d,4-- d,4-- a,4-- \breathe | % 14
  g,4-- bes,4-- d,4-- a,4-- | % 15
  e,4--\! g,4-- g,4-- f,4-- \breathe | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  f,2-- a,2-- \breathe | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- \breathe | % 20
  bes,2-- f,2-- | % 21
  bes,2-- f,2-- \breathe | % 22
  g,2-- d,2-- | % 23
  e,2-- g,2-- \breathe | % 24
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 25
  bes,4-. r4 f,4-. r4 | % 26
  bes,4-. r4 d,4-. r4 | % 27
  e,4-. r4 g,4-. r4 | % 28
  f,4-.\> r4 a,4-. r4 | % 29
  g,4-. r4 d,4-. r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  f,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Bassoon 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Adagio" 4 = 66 \mark \default bes,4-.\mp r4 f,4-. r4 | % 1
  bes,4-. r4 f,4-. r4 | % 2
  f,4-. r4 a,4-. r4 | % 3
  f,4-. r4 a,4-. r4 | % 4
  a,4-. r4 a,4-. r4 | % 5
  bes,4-. r4 f,4-. r4 | % 6
  a,4-. r4 a,4-. r4 | % 7
  bes,4-. r4 f,4-. r4 | % 8
  \break
  \mark \default bes,4-- d,4-- f,4-- bes,4-- | % 9
  bes,4-- f,4-- f,4-- bes,4-- \breathe | % 10
  ees,4-- ees,4-- g,4-- f,4-- | % 11
  ees,4-- g,4-- g,4-- f,4-- \breathe | % 12
  a,4--\< a,4-- a,4-- bes,4-- | % 13
  g,4-- d,4-- d,4-- a,4-- \breathe | % 14
  ees,4-- ees,4-- g,4-- f,4-- | % 15
  f,4--\! a,4-- a,4-- g,4-- \breathe | % 16
  \break
  \mark \default f,2--\f a,2-- | % 17
  bes,2-- f,2-- \breathe | % 18
  f,2-- a,2-- | % 19
  f,2-- a,2-- \breathe | % 20
  bes,2-- f,2-- | % 21
  ees,2-- bes,2-- \breathe | % 22
  ees,2-- g,2-- | % 23
  f,2-- a,2-- \breathe | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  d,1 \breathe | % 26
  ees,2 ees,2 | % 27
  ees,1 \breathe | % 28
  ees,4\> ees,4 ees,2 | % 29
  ees,4 ees,4 ees,2 \breathe | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default f,1--\mp | % 1
  g,1-- | % 2
  e,1-- \breathe | % 3
  f,1-- | % 4
  d,1-- | % 5
  g,1-- \breathe | % 6
  e,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,4-. r4 a,4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  bes,4-. r4 d,4-. r4 | % 11
  a,4-. r4 e,4-. r4 | % 12
  d,4-.\< r4 a,4-. r4 | % 13
  g,4-. r4 d,4-. r4 | % 14
  g,4-. r4 d,4-. r4 | % 15
  e,4-.\! r4 g,4-. r4 | % 16
  \break
  \mark \default f,4--\f a,4-- a,4-- g,4-- | % 17
  e,4-- g,4-- g,4-- f,4-- | % 18
  f,4-- a,4-- a,4-- g,4-- \breathe | % 19
  bes,4-- f,4-- f,4-- bes,4-- | % 20
  bes,4-- d,4-- f,4-- bes,4-- | % 21
  f,4-- a,4-- a,4-- g,4-- \breathe | % 22
  g,4-- bes,4-- d,4-- a,4-- | % 23
  e,4-- g,4-- g,4-- f,4-- | % 24
  \break
  \mark \default f,2-- \breathe a,2-- | % 25
  bes,2-- f,2-- | % 26
  bes,2-- d,2-- \breathe | % 27
  e,2-- g,2-- | % 28
  f,2--\> a,2-- | % 29
  g,2-- \breathe d,2-- | % 30
  e,2--^\markup { \italic "rit." } g,2-- | % 31
  f,2--\!\mp a,2-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Bassoon 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Andante" 4 = 84 \mark \default ees,2--\mp bes,2-- | % 1
  ees,2-- bes,2-- | % 2
  aes,2-- \breathe aes,2-- | % 3
  aes,2-- ees,2-- | % 4
  ees,2-- bes,2-- \breathe | % 5
  ees,2-- bes,2-- | % 6
  d,2-- f,2-- | % 7
  ees,2-- \breathe bes,2-- | % 8
  \break
  \mark \default ees,4 ees,4 ees,2 | % 9
  aes,1 \breathe | % 10
  d,4 d,4 d,2 | % 11
  bes,1 | % 12
  ees,4\< ees,4 ees,2 \breathe | % 13
  aes,4 aes,4 aes,2 | % 14
  f,4 f,4 f,2 | % 15
  bes,1\! \breathe | % 16
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  g,4-- bes,4-- d,4-- aes,4-- \breathe | % 19
  g,4-- d,4-- d,4-- aes,4-- | % 20
  ees,4-- ees,4-- g,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- \breathe | % 22
  aes,4-- aes,4-- aes,4-- bes,4-- | % 23
  bes,4-- f,4-- f,4-- bes,4-- | % 24
  \break
  \mark \default ees,4-. r4 bes,4-. r4 | % 25
  ees,4-. r4 bes,4-. r4 | % 26
  aes,4-. r4 aes,4-. r4 | % 27
  aes,4-. r4 ees,4-. r4 | % 28
  aes,4-.\> r4 ees,4-. r4 | % 29
  f,4-. r4 aes,4-. r4 | % 30
  d,4-.^\markup { \italic "rit." } r4 f,4-. r4 | % 31
  ees,4-.\!\mp r4 bes,4-. r4 | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Moderato" 4 = 96 \mark \default bes,4--\mp d,4-- f,4-- bes,4-- | % 1
  ees,4-- bes,4-- bes,4-- f,4-- | % 2
  ees,4-- ees,4-- g,4-- f,4-- \breathe | % 3
  f,4-- a,4-- a,4-- g,4-- | % 4
  bes,4-- d,4-- f,4-- bes,4-- | % 5
  ees,4-- g,4-- g,4-- f,4-- \breathe | % 6
  a,4-- a,4-- a,4-- bes,4-- | % 7
  bes,4-- f,4-- f,4-- bes,4-- | % 8
  \break
  \mark \default d,1-- \breathe | % 9
  ees,1-- | % 10
  ees,1-- | % 11
  bes,1-- \breathe | % 12
  bes,1--\< | % 13
  ees,1-- | % 14
  ees,1-- \breathe | % 15
  f,1--\! | % 16
  \break
  \mark \default bes,4-.\f r4 f,4-. r4 | % 17
  ees,4-. r4 bes,4-. r4 | % 18
  d,4-. r4 a,4-. r4 | % 19
  g,4-. r4 d,4-. r4 | % 20
  ees,4-. r4 bes,4-. r4 | % 21
  f,4-. r4 a,4-. r4 | % 22
  ees,4-. r4 g,4-. r4 | % 23
  f,4-. r4 a,4-. r4 | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  ees,2 \breathe ees,2 | % 27
  f,1 | % 28
  bes,4\> bes,4 bes,2 \breathe | % 29
  ees,4 ees,4 ees,2 | % 30
  a,2^\markup { \italic "rit." } a,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
 } }

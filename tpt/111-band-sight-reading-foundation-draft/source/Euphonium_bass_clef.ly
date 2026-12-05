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

\bookpart { \header { title = "No. 1" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f2--\mp f2-- | % 9
  f1-- \breathe | % 10
  g2-- g4 g4 | % 11
  g4 g4 g2-- \breathe | % 12
  a1--\< | % 13
  bes2-- g4 g4 \breathe | % 14
  f4 f4 f2-- | % 15
  a2--\! a4 a4 \breathe | % 16
  \break
  \mark \default a2--\f f2-- | % 17
  f1-- \breathe | % 18
  f2-- a4 a4 | % 19
  a4 f4 f2-- \breathe | % 20
  f1-- | % 21
  bes2-- g4 g4 \breathe | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 \breathe | % 24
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
\score { \header { piece = "No. 2" opus = "A short ground bass repeats four times and each time another layer joins in. Listen for it under everything and keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 g,4-.\mp r4 g,4-. | % 9
  r4 bes,4-. r4 bes,4-. | % 10
  r4 c4-. r4 c4-. | % 11
  r4 bes,4-. r4 bes,4-. | % 12
  r4 aes,4-.\< r4 aes,4-. | % 13
  r4 g,4-. r4 g,4-. | % 14
  r4 aes,4-. r4 aes,4-. | % 15
  r4 f,4-.\! r4 f,4-. | % 16
  \break
  \mark \default ees2\mf d2 | % 17
  d4 c4 c2 \breathe | % 18
  c4 c4 d2 | % 19
  d4 ees4 c2 | % 20
  c4\< ees4 f2 \breathe | % 21
  g4 f4 d2 | % 22
  ees2 g2 | % 23
  f2\! \breathe ees2 | % 24
  \break
  \mark \default ees1\f | % 25
  d1 \breathe | % 26
  ees1 | % 27
  d1 | % 28
  c2\> \breathe c2 | % 29
  ees2 c2 | % 30
  d2^\markup { \italic "rit." } f4 ees4 \breathe | % 31
  ees1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band to stay together." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c4\mp c4 e2 | % 9
  d2 \breathe e4 d4 | % 10
  d4 f4 e2 \breathe | % 11
  e1 | % 12
  c4\< c4 c2 \breathe | % 13
  d1 | % 14
  d4 e4 f4 e4 \breathe | % 15
  e4\! f4 e4 c4 | % 16
  \break
  \mark \default c4\mf c4 e2 \breathe | % 17
  d2 e4 d4 | % 18
  d4 f4 e2 \breathe | % 19
  e1 | % 20
  c4\< c4 c2 \breathe | % 21
  d1 | % 22
  d4 e4 f4 e4 \breathe | % 23
  e4\! f4 e4 c4 | % 24
  \break
  \mark \default c4\f c4 e2 \breathe | % 25
  d2 e4 d4 | % 26
  d4 f4 e2 \breathe | % 27
  e1 | % 28
  c2\> \breathe d2 | % 29
  d2 c2 \breathe | % 30
  c2^\markup { \italic "rit." } d4 f4 | % 31
  f1\!\mp | % 32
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
  \mark \default f4\f f4 f4 f4 | % 17
  g1-- \breathe | % 18
  a2-- f4 f4 | % 19
  bes4 g4 g2-- \breathe | % 20
  bes2-- g4 g4 | % 21
  f2-- f4 f4 \breathe | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 \breathe | % 24
  \break
  \mark \default f4 f4 f4 f4 | % 25
  f4 f4 f2-- \breathe | % 26
  ees2-- ees4 ees4 | % 27
  g4 g4 g4 g4 \breathe | % 28
  bes2--\> g4 g4 | % 29
  g4 g4 g4 g4 \breathe | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "A short ground bass repeats four times and each time another layer joins in. Listen for it under everything and keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 92 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes,4-.\mp r4 bes,4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 c4-. r4 c4-. | % 11
  r4 bes,4-. r4 bes,4-. | % 12
  r4 g,4-.\< r4 g,4-. | % 13
  r4 aes,4-. r4 aes,4-. | % 14
  r4 aes,4-. r4 aes,4-. | % 15
  r4 f,4-.\! r4 f,4-. | % 16
  \break
  \mark \default ees4\mf c4 c2 | % 17
  c4 c4 d4 ees4 | % 18
  ees4 g4 f2 \breathe | % 19
  f4 g4 aes4 bes4 | % 20
  bes2\< g4 aes4 | % 21
  aes4 bes4 bes2 \breathe | % 22
  aes2 g2 | % 23
  f2\! ees2 | % 24
  \break
  \mark \default ees2\f \breathe d2 | % 25
  c1 | % 26
  c2 d2 \breathe | % 27
  d2 ees2 | % 28
  ees2\> ees2 | % 29
  ees2 \breathe f2 | % 30
  f2^\markup { \italic "rit." } ees2 | % 31
  ees1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band to stay together." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f4\mp d4 c2 | % 9
  c4 d4 e4 f4 \breathe | % 10
  f4 g4 f4 d4 | % 11
  d1 \breathe | % 12
  c2\< e2 | % 13
  e2 d4 e4 \breathe | % 14
  f1 | % 15
  f4\! e4 f2 \breathe | % 16
  \break
  \mark \default f4\mf d4 c2 | % 17
  c4 d4 e4 f4 \breathe | % 18
  f4 g4 f4 d4 | % 19
  d1 \breathe | % 20
  c2\< e2 | % 21
  e2 d4 e4 \breathe | % 22
  f1 | % 23
  f4\! e4 f2 \breathe | % 24
  \break
  \mark \default f4\f d4 c2 | % 25
  c4 d4 e4 f4 \breathe | % 26
  f4 g4 f4 d4 | % 27
  d1 \breathe | % 28
  c4\> d4 d4 c4 | % 29
  d2 e2 \breathe | % 30
  e2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Adagio" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f2--\mp f2-- | % 9
  f4 f4 f2-- \breathe | % 10
  g2-- g4 g4 | % 11
  g4 g4 g4 g4 \breathe | % 12
  a1--\< | % 13
  bes2-- g4 g4 \breathe | % 14
  ees4 ees4 g2-- | % 15
  a2--\! a4 a4 \breathe | % 16
  \break
  \mark \default a2--\f f2-- | % 17
  f4 f4 f2-- \breathe | % 18
  f2-- a4 a4 | % 19
  f4 f4 f4 f4 \breathe | % 20
  f1-- | % 21
  g4 g4 g4 g4 \breathe | % 22
  ees4 ees4 g2-- | % 23
  a2-- a4 a4 \breathe | % 24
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
\score { \header { piece = "No. 8" opus = "A short ground bass repeats four times and each time another layer joins in. Listen for it under everything and keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 a4-.\mp r4 a4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \mark \default f2\mf g4 f4 | % 17
  f2 e2 \breathe | % 18
  d2 c2 | % 19
  c2 c4 c4 | % 20
  c2\< \breathe d2 | % 21
  d4 c4 c4 d4 | % 22
  d4 f4 d2 \breathe | % 23
  e4\! f4 g4 bes4 | % 24
  \break
  \mark \default c1\f | % 25
  d2 \breathe c2 | % 26
  d2 e4 c4 | % 27
  c1 \breathe | % 28
  c2\> c4 d4 | % 29
  d2 f2 | % 30
  e2^\markup { \italic "rit." } \breathe f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band to stay together." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Andante" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees2\mp d4 f4 | % 9
  f4 ees4 c4 c4 | % 10
  c4 d4 ees2 \breathe | % 11
  f2 g2 | % 12
  ees4\< c4 c4 c4 | % 13
  d2 \breathe ees4 ees4 | % 14
  ees2 f2 | % 15
  f1\! \breathe | % 16
  \break
  \mark \default ees2\mf d4 f4 | % 17
  f4 ees4 c4 c4 | % 18
  c4 d4 ees2 \breathe | % 19
  f2 g2 | % 20
  ees4\< c4 c4 c4 | % 21
  d2 \breathe ees4 ees4 | % 22
  ees2 f2 | % 23
  f1\! \breathe | % 24
  \break
  \mark \default ees2\f d4 f4 | % 25
  f4 ees4 c4 c4 | % 26
  c4 d4 ees2 \breathe | % 27
  f2 g2 | % 28
  g2\> aes2 | % 29
  aes1 \breathe | % 30
  bes2^\markup { \italic "rit." } g4 f4 | % 31
  ees1\!\mp | % 32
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
  \mark \default f2--\f f2-- | % 17
  g1-- | % 18
  f2-- \breathe a4 a4 | % 19
  bes4 bes4 g2-- | % 20
  g1-- \breathe | % 21
  f2-- a4 a4 | % 22
  ees4 ees4 g2-- | % 23
  a2-- \breathe a4 a4 | % 24
  \break
  \mark \default f4 f4 f4 f4 | % 25
  bes4 bes4 bes2-- \breathe | % 26
  g2-- ees4 ees4 | % 27
  a4 a4 a4 a4 | % 28
  bes1--\> \breathe | % 29
  g2-- g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp \breathe f4 f4 | % 32
 \bar "|." }
 } }

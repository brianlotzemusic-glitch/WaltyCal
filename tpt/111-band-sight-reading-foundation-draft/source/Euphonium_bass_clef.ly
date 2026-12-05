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
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default f4\mp f4 f2 | % 1
  f4 f4 f2 \breathe | % 2
  g4 g4 g2 | % 3
  g4 g4 g2 \breathe | % 4
  a2 a2 | % 5
  f4 f4 f2 \breathe | % 6
  f4 f4 f2 | % 7
  f1 \breathe | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f4 f4 f2 \breathe | % 10
  g4 g4 g2 | % 11
  g4 g4 g2 \breathe | % 12
  a4\< a4 a2 | % 13
  bes4 bes4 bes2 \breathe | % 14
  bes4 bes4 bes2 | % 15
  a1\! \breathe | % 16
  \break
  \mark \default a,4\f a,4 a,2 | % 17
  c4 c4 c2 \breathe | % 18
  c4 c4 c2 | % 19
  a,4 a,4 a,2 \breathe | % 20
  bes,4 bes,4 bes,2 | % 21
  bes,4 bes,4 bes,2 \breathe | % 22
  g,4 g,4 g,2 | % 23
  a,1 \breathe | % 24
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
\score { \header { piece = "No. 2" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 88 \mark \default g4\mp g4 g2 | % 1
  g1 | % 2
  aes4 aes4 aes2 \breathe | % 3
  bes1 | % 4
  bes2 bes2 | % 5
  bes1 \breathe | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
  \break
  \mark \default bes4 bes4 bes2 \breathe | % 9
  bes1 | % 10
  bes4 bes4 bes2 | % 11
  bes1 \breathe | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 \breathe | % 15
  bes1\! | % 16
  \break
  \mark \default bes4\f bes4 bes2 | % 17
  bes1 \breathe | % 18
  bes4 bes4 bes2 | % 19
  g1 | % 20
  g4 g4 g2 \breathe | % 21
  aes1 | % 22
  aes4 aes4 aes2 | % 23
  bes1 \breathe | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  c2 \breathe c2 | % 27
  c1 | % 28
  c4\> c4 c2 \breathe | % 29
  c4 c4 c2 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Adagio" 4 = 60 \mark \default f4\mp f4 f2 | % 1
  g2 \breathe g4 g4 | % 2
  g4 g4 g2 \breathe | % 3
  f2 f4 f4 | % 4
  f2 \breathe f2 | % 5
  g2 g4 g4 \breathe | % 6
  g4 g4 g2 | % 7
  a1 \breathe | % 8
  \break
  \mark \default bes4 bes4 bes2 | % 9
  g2 \breathe g4 g4 | % 10
  g4 g4 g2 \breathe | % 11
  a2 a4 a4 | % 12
  bes4\< bes4 bes2 \breathe | % 13
  g4 g4 g2 | % 14
  f4 f4 f2 \breathe | % 15
  g1\! | % 16
  \break
  \mark \default f,4\f f,4 f,2 \breathe | % 17
  g,2 g,4 g,4 | % 18
  a,4 a,4 a,2 \breathe | % 19
  bes,2 bes,4 bes,4 | % 20
  bes,4 bes,4 bes,2 \breathe | % 21
  c2 c4 c4 | % 22
  bes,4 bes,4 bes,2 \breathe | % 23
  g,1 | % 24
  \break
  \mark \default a2 \breathe a2 | % 25
  a1 \breathe | % 26
  a2 a2 | % 27
  a1 \breathe | % 28
  f4\> f4 f2 | % 29
  g4 g4 g2 \breathe | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the long notes full and connected and keep the half-note pulse steady. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 80 \mark \default f2\mp f2 | % 1
  g4 g4 g2 \breathe | % 2
  g2 g2 | % 3
  f4 f4 f2 \breathe | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 \breathe | % 6
  f2 f2 | % 7
  f1 \breathe | % 8
  \break
  \mark \default bes,2 bes,2 | % 9
  c4 c4 c2 \breathe | % 10
  a,2 a,2 | % 11
  bes,4 bes,4 bes,2 \breathe | % 12
  bes,2\< bes,2 | % 13
  g,2 g,2 \breathe | % 14
  g,2 g,2 | % 15
  a,1\! \breathe | % 16
  \break
  \mark \default f2\f f2 | % 17
  g4 g4 g2 \breathe | % 18
  f2 f2 | % 19
  bes4 bes4 bes2 \breathe | % 20
  g2 g2 | % 21
  f4 f4 f2 \breathe | % 22
  g2 g2 | % 23
  a1 \breathe | % 24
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

\bookpart { \header { title = "No. 5" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Moderato" 4 = 92 \mark \default bes,2\mp bes,4 bes,4 | % 1
  bes,2 bes,2 | % 2
  bes,2 \breathe bes,4 bes,4 | % 3
  bes,2 bes,2 | % 4
  bes,4 bes,4 bes,4 bes,4 \breathe | % 5
  bes,2 bes,2 | % 6
  bes,2 bes,4 bes,4 | % 7
  bes,1 \breathe | % 8
  \break
  \mark \default g,2 g,4 g,4 | % 9
  g,2 g,2 | % 10
  aes,2 \breathe aes,4 aes,4 | % 11
  aes,2 aes,2 | % 12
  c2\< c4 c4 \breathe | % 13
  c2 c4 c4 | % 14
  bes,2 bes,4 bes,4 | % 15
  bes,1\! \breathe | % 16
  \break
  \mark \default bes2\f bes4 bes4 | % 17
  bes2 bes2 | % 18
  bes2 \breathe bes4 bes4 | % 19
  bes2 bes2 | % 20
  g2 g4 g4 \breathe | % 21
  aes2 aes2 | % 22
  aes2 aes4 aes4 | % 23
  bes1 \breathe | % 24
  \break
  \mark \default g,1 | % 25
  g,2 g,2 | % 26
  aes,1 \breathe | % 27
  bes,2 bes,2 | % 28
  c2\> c4 c4 | % 29
  c2 \breathe c4 c4 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default a4\mp a4 a2 | % 1
  a2 a2 \breathe | % 2
  g4 g4 g2 | % 3
  g2 g2 \breathe | % 4
  a2 a2 | % 5
  a2 a2 \breathe | % 6
  g4 g4 g2 | % 7
  a1 \breathe | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  a2 a2 \breathe | % 10
  bes4 bes4 bes2 | % 11
  g2 g2 \breathe | % 12
  f4\< f4 f2 | % 13
  f4 f4 f2 \breathe | % 14
  f4 f4 f2 | % 15
  g1\! \breathe | % 16
  \break
  \mark \default a4\f a4 a2 | % 17
  a2 a2 \breathe | % 18
  g4 g4 g2 | % 19
  f2 f2 \breathe | % 20
  f4 f4 f2 | % 21
  bes2 bes2 \breathe | % 22
  bes4 bes4 bes2 | % 23
  g1 \breathe | % 24
  \break
  \mark \default a,2 a,2 | % 25
  a,1 \breathe | % 26
  bes,2 bes,2 | % 27
  c1 \breathe | % 28
  a,4\> a,4 a,2 | % 29
  g,4 g,4 g,2 \breathe | % 30
  g,2^\markup { \italic "rit." } g,2 | % 31
  a,1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Adagio" 4 = 66 \mark \default f4\mp f4 f2 | % 1
  f1 \breathe | % 2
  f4 f4 f2 | % 3
  f1 \breathe | % 4
  f2 f2 | % 5
  f1 \breathe | % 6
  f4 f4 f2 | % 7
  f1 \breathe | % 8
  \break
  \mark \default f4 f4 f2 | % 9
  f1 \breathe | % 10
  g4 g4 g2 | % 11
  g1 \breathe | % 12
  f4\< f4 f2 | % 13
  bes4 bes4 bes2 \breathe | % 14
  g4 g4 g2 | % 15
  a1\! \breathe | % 16
  \break
  \mark \default a,4\f a,4 a,2 | % 17
  f,1 \breathe | % 18
  f,4 f,4 f,2 | % 19
  f,1 \breathe | % 20
  f,4 f,4 f,2 | % 21
  g,1 \breathe | % 22
  c4 c4 c2 | % 23
  a,1 \breathe | % 24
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
\score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default a,4\mp a,4 a,4 a,4 | % 1
  bes,1 | % 2
  g,4 g,4 g,4 g,4 \breathe | % 3
  a,1 | % 4
  a,2 a,4 a,4 | % 5
  bes,1 \breathe | % 6
  c4 c4 c4 c4 | % 7
  a,1 | % 8
  \break
  \mark \default c4 c4 c4 c4 \breathe | % 9
  bes,1 | % 10
  bes,4 bes,4 bes,4 bes,4 | % 11
  c1 \breathe | % 12
  a,4\< a,4 a,4 a,4 | % 13
  g,4 g,4 g,4 g,4 | % 14
  bes,4 bes,4 bes,4 bes,4 \breathe | % 15
  c1\! | % 16
  \break
  \mark \default f4\f f4 f4 f4 | % 17
  g1 \breathe | % 18
  a4 a4 a4 a4 | % 19
  bes1 | % 20
  bes4 bes4 bes4 bes4 \breathe | % 21
  a1 | % 22
  bes4 bes4 bes4 bes4 | % 23
  g1 \breathe | % 24
  \break
  \mark \default a2 a2 | % 25
  bes2 bes2 | % 26
  g2 \breathe g2 | % 27
  g2 g2 | % 28
  a4\> a4 a4 a4 \breathe | % 29
  g4 g4 g4 g4 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Euphonium (bass clef) — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Andante" 4 = 84 \mark \default bes,4\mp bes,4 bes,2 | % 1
  bes,1 | % 2
  c4 c4 c2 \breathe | % 3
  c1 | % 4
  bes,2 bes,2 | % 5
  bes,1 \breathe | % 6
  bes,4 bes,4 bes,2 | % 7
  bes,1 | % 8
  \break
  \mark \default g4 g4 g2 \breathe | % 9
  aes1 | % 10
  f4 f4 f2 | % 11
  bes1 \breathe | % 12
  bes4\< bes4 bes2 | % 13
  aes4 aes4 aes2 | % 14
  aes4 aes4 aes2 \breathe | % 15
  bes1\! | % 16
  \break
  \mark \default bes,4\f bes,4 bes,2 | % 17
  bes,1 \breathe | % 18
  bes,4 bes,4 bes,2 | % 19
  bes,1 | % 20
  c4 c4 c2 \breathe | % 21
  c1 | % 22
  f,4 f,4 f,2 | % 23
  f,1 \breathe | % 24
  \break
  \mark \default bes,2 bes,2 | % 25
  bes,1 | % 26
  c2 \breathe c2 | % 27
  c1 | % 28
  c4\> c4 c2 \breathe | % 29
  c4 c4 c2 | % 30
  bes,2^\markup { \italic "rit." } bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Moderato" 4 = 96 \mark \default f4\mp f4 f2 | % 1
  g2 g4 g4 | % 2
  g4 g4 g2 \breathe | % 3
  a2 a4 a4 | % 4
  bes2 bes2 | % 5
  g2 \breathe g4 g4 | % 6
  f4 f4 f2 | % 7
  f1 \breathe | % 8
  \break
  \mark \default a4 a4 a2 | % 9
  g2 g4 g4 | % 10
  g4 g4 g2 \breathe | % 11
  bes2 bes4 bes4 | % 12
  bes4\< bes4 bes2 | % 13
  g4 g4 g2 \breathe | % 14
  g4 g4 g2 | % 15
  a1\! | % 16
  \break
  \mark \default f4\f f4 f2 \breathe | % 17
  g2 g4 g4 | % 18
  f4 f4 f2 | % 19
  bes2 \breathe bes4 bes4 | % 20
  g4 g4 g2 | % 21
  f2 f4 f4 \breathe | % 22
  g4 g4 g2 | % 23
  a1 | % 24
  \break
  \mark \default f2 \breathe f2 | % 25
  g1 | % 26
  g2 g2 \breathe | % 27
  a1 | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 \breathe | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." }
 } }

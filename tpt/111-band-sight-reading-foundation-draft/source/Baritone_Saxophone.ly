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

\bookpart { \header { title = "No. 1" instrument = \markup { Baritone Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 72 \mark \default g'4\mp g'4 g'2 | % 1
  b4 b4 b2 \breathe | % 2
  c'4 c'4 c'2 | % 3
  c'4 c'4 c'2 \breathe | % 4
  d'2 d'2 | % 5
  d'4 d'4 d'2 \breathe | % 6
  fis'4 fis'4 fis'2 | % 7
  g'1 \breathe | % 8
  \break
  \mark \default g'4 g'4 g'2 | % 9
  g'4 g'4 g'2 \breathe | % 10
  c'4 c'4 c'2 | % 11
  c'4 c'4 c'2 \breathe | % 12
  b4\< b4 b2 | % 13
  e'4 e'4 e'2 \breathe | % 14
  g'4 g'4 g'2 | % 15
  d'1\! \breathe | % 16
  \break
  \mark \default d'4\f d'4 d'2 | % 17
  d'4 d'4 d'2 \breathe | % 18
  d'4 d'4 d'2 | % 19
  d'4 d'4 d'2 \breathe | % 20
  g'4 g'4 g'2 | % 21
  e'4 e'4 e'2 \breathe | % 22
  c'4 c'4 c'2 | % 23
  d'1 \breathe | % 24
  \break
  \mark \default g'2 g'2 | % 25
  b1 \breathe | % 26
  c'2 c'2 | % 27
  c'1 \breathe | % 28
  c'4\> c'4 c'2 | % 29
  c'4 c'4 c'2 \breathe | % 30
  fis'2^\markup { \italic "rit." } fis'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Moderato" 4 = 88 \mark \default c'4\mp c'4 c'2 | % 1
  c'1 | % 2
  d'4 d'4 d'2 \breathe | % 3
  g'1 | % 4
  c'2 c'2 | % 5
  c'1 \breathe | % 6
  b4 b4 b2 | % 7
  c'1 | % 8
  \break
  \mark \default c'4 c'4 c'2 \breathe | % 9
  c'1 | % 10
  g'4 g'4 g'2 | % 11
  g'1 \breathe | % 12
  c'4\< c'4 c'2 | % 13
  f'4 f'4 f'2 | % 14
  d'4 d'4 d'2 \breathe | % 15
  g'1\! | % 16
  \break
  \mark \default c'4\f c'4 c'2 | % 17
  c'1 \breathe | % 18
  g'4 g'4 g'2 | % 19
  c'1 | % 20
  c'4 c'4 c'2 \breathe | % 21
  f'1 | % 22
  d'4 d'4 d'2 | % 23
  g'1 \breathe | % 24
  \break
  \mark \default c'2 c'2 | % 25
  c'1 | % 26
  f'2 \breathe f'2 | % 27
  f'1 | % 28
  f'4\> f'4 f'2 \breathe | % 29
  d'4 d'4 d'2 | % 30
  b2^\markup { \italic "rit." } b2 | % 31
  c'1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Baritone Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key d \major \tempo "Adagio" 4 = 60 \mark \default fis'4\mp fis'4 fis'2 | % 1
  cis'2 \breathe cis'4 cis'4 | % 2
  cis'4 cis'4 cis'2 \breathe | % 3
  d'2 d'4 d'4 | % 4
  g'2 \breathe g'2 | % 5
  cis'2 cis'4 cis'4 \breathe | % 6
  cis'4 cis'4 cis'2 | % 7
  d'1 \breathe | % 8
  \break
  \mark \default g'4 g'4 g'2 | % 9
  cis'2 \breathe cis'4 cis'4 | % 10
  cis'4 cis'4 cis'2 \breathe | % 11
  b2 b4 b4 | % 12
  g'4\< g'4 g'2 \breathe | % 13
  cis'4 cis'4 cis'2 | % 14
  d'4 d'4 d'2 \breathe | % 15
  cis'1\! | % 16
  \break
  \mark \default fis'4\f fis'4 fis'2 \breathe | % 17
  cis'2 cis'4 cis'4 | % 18
  d'4 d'4 d'2 \breathe | % 19
  g'2 g'4 g'4 | % 20
  g'4 g'4 g'2 \breathe | % 21
  d'2 d'4 d'4 | % 22
  e'4 e'4 e'2 \breathe | % 23
  cis'1 | % 24
  \break
  \mark \default d'2 \breathe d'2 | % 25
  b1 \breathe | % 26
  fis'2 fis'2 | % 27
  fis'1 \breathe | % 28
  g'4\> g'4 g'2 | % 29
  e'4 e'4 e'2 \breathe | % 30
  cis'2^\markup { \italic "rit." } cis'2 | % 31
  d'1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the long notes full and connected and keep the half-note pulse steady. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 80 \mark \default g'2\mp g'2 | % 1
  c'4 c'4 c'2 \breathe | % 2
  c'2 c'2 | % 3
  fis'4 fis'4 fis'2 \breathe | % 4
  g'4 g'4 g'2 | % 5
  c'4 c'4 c'2 \breathe | % 6
  fis'2 fis'2 | % 7
  g'1 \breathe | % 8
  \break
  \mark \default e'2 e'2 | % 9
  c'4 c'4 c'2 \breathe | % 10
  d'2 d'2 | % 11
  g'4 g'4 g'2 \breathe | % 12
  g'2\< g'2 | % 13
  c'2 c'2 \breathe | % 14
  c'2 c'2 | % 15
  d'1\! \breathe | % 16
  \break
  \mark \default g'2\f g'2 | % 17
  c'4 c'4 c'2 \breathe | % 18
  fis'2 fis'2 | % 19
  e'4 e'4 e'2 \breathe | % 20
  c'2 c'2 | % 21
  b4 b4 b2 \breathe | % 22
  c'2 c'2 | % 23
  d'1 \breathe | % 24
  \break
  \mark \default g'1 | % 25
  g'1 \breathe | % 26
  c'1 | % 27
  c'1 \breathe | % 28
  c'2\> c'2 | % 29
  c'2 c'2 \breathe | % 30
  fis'2^\markup { \italic "rit." } fis'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Baritone Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Moderato" 4 = 92 \mark \default c''2\mp c''4 c''4 | % 1
  c''2 c''2 | % 2
  b'2 \breathe b'4 b'4 | % 3
  c''2 c''2 | % 4
  c''4 c''4 c''4 c''4 \breathe | % 5
  c''2 c''2 | % 6
  b'2 b'4 b'4 | % 7
  c''1 \breathe | % 8
  \break
  \mark \default c'2 c'4 c'4 | % 9
  e'2 e'2 | % 10
  d'2 \breathe d'4 d'4 | % 11
  d'2 d'2 | % 12
  c'2\< c'4 c'4 \breathe | % 13
  f'2 f'4 f'4 | % 14
  c'2 c'4 c'4 | % 15
  g'1\! \breathe | % 16
  \break
  \mark \default c'2\f c'4 c'4 | % 17
  c'2 c'2 | % 18
  b2 \breathe b4 b4 | % 19
  c'2 c'2 | % 20
  c'2 c'4 c'4 \breathe | % 21
  f'2 f'2 | % 22
  d'2 d'4 d'4 | % 23
  g'1 \breathe | % 24
  \break
  \mark \default c'1 | % 25
  c'2 c'2 | % 26
  d'1 \breathe | % 27
  g'2 g'2 | % 28
  c'2\> c'4 c'4 | % 29
  d'2 \breathe d'4 d'4 | % 30
  b2^\markup { \italic "rit." } b2 | % 31
  c'1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key d \major \tempo "Andante" 4 = 76 \mark \default d'4\mp d'4 d'2 | % 1
  b2 b2 \breathe | % 2
  g'4 g'4 g'2 | % 3
  cis'2 cis'2 \breathe | % 4
  d'2 d'2 | % 5
  d'2 d'2 \breathe | % 6
  cis'4 cis'4 cis'2 | % 7
  d'1 \breathe | % 8
  \break
  \mark \default b4 b4 b2 | % 9
  fis'2 fis'2 \breathe | % 10
  e'4 e'4 e'2 | % 11
  e'2 e'2 \breathe | % 12
  b4\< b4 b2 | % 13
  g'4 g'4 g'2 \breathe | % 14
  d'4 d'4 d'2 | % 15
  cis'1\! \breathe | % 16
  \break
  \mark \default d'4\f d'4 d'2 | % 17
  d'2 d'2 \breathe | % 18
  cis'4 cis'4 cis'2 | % 19
  d'2 d'2 \breathe | % 20
  b4 b4 b2 | % 21
  g'2 g'2 \breathe | % 22
  e'4 e'4 e'2 | % 23
  cis'1 \breathe | % 24
  \break
  \mark \default d'2 d'2 | % 25
  b1 \breathe | % 26
  e'2 e'2 | % 27
  cis'1 \breathe | % 28
  b4\> b4 b2 | % 29
  e'4 e'4 e'2 \breathe | % 30
  cis'2^\markup { \italic "rit." } cis'2 | % 31
  d'1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Baritone Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Adagio" 4 = 66 \mark \default g'4\mp g'4 g'2 | % 1
  g'1 \breathe | % 2
  d'4 d'4 d'2 | % 3
  d'1 \breathe | % 4
  fis'2 fis'2 | % 5
  g'1 \breathe | % 6
  fis'4 fis'4 fis'2 | % 7
  g'1 \breathe | % 8
  \break
  \mark \default g'4 g'4 g'2 | % 9
  g'1 \breathe | % 10
  c'4 c'4 c'2 | % 11
  c'1 \breathe | % 12
  fis'4\< fis'4 fis'2 | % 13
  e'4 e'4 e'2 \breathe | % 14
  c'4 c'4 c'2 | % 15
  d'1\! \breathe | % 16
  \break
  \mark \default d'4\f d'4 d'2 | % 17
  g'1 \breathe | % 18
  d'4 d'4 d'2 | % 19
  d'1 \breathe | % 20
  g'4 g'4 g'2 | % 21
  c'1 \breathe | % 22
  c'4 c'4 c'2 | % 23
  d'1 \breathe | % 24
  \break
  \mark \default g'2 g'2 | % 25
  b1 \breathe | % 26
  c'2 c'2 | % 27
  c'1 \breathe | % 28
  c'4\> c'4 c'2 | % 29
  c'4 c'4 c'2 \breathe | % 30
  fis'2^\markup { \italic "rit." } fis'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef treble \compressMMRests \time 4/4 \key d \major \tempo "Moderato" 4 = 84 \mark \default d'4\mp d'4 d'4 d'4 | % 1
  e'1 | % 2
  cis'4 cis'4 cis'4 cis'4 \breathe | % 3
  d'1 | % 4
  b2 b4 b4 | % 5
  e'1 \breathe | % 6
  cis'4 cis'4 cis'4 cis'4 | % 7
  d'1 | % 8
  \break
  \mark \default d'4 d'4 d'4 d'4 \breathe | % 9
  g'1 | % 10
  g'4 g'4 g'4 g'4 | % 11
  fis'1 \breathe | % 12
  b4\< b4 b4 b4 | % 13
  e'4 e'4 e'4 e'4 | % 14
  e'4 e'4 e'4 e'4 \breathe | % 15
  cis'1\! | % 16
  \break
  \mark \default d'4\f d'4 d'4 d'4 | % 17
  cis'1 \breathe | % 18
  d'4 d'4 d'4 d'4 | % 19
  g'1 | % 20
  g'4 g'4 g'4 g'4 \breathe | % 21
  d'1 | % 22
  e'4 e'4 e'4 e'4 | % 23
  cis'1 \breathe | % 24
  \break
  \mark \default d'2 d'2 | % 25
  g'2 g'2 | % 26
  g'2 \breathe g'2 | % 27
  cis'2 cis'2 | % 28
  d'4\> d'4 d'4 d'4 \breathe | % 29
  e'4 e'4 e'4 e'4 | % 30
  cis'2^\markup { \italic "rit." } cis'2 | % 31
  d'1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Baritone Saxophone — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 84 \mark \default c'4\mp c'4 c'2 | % 1
  c'1 | % 2
  f'4 f'4 f'2 \breathe | % 3
  f'1 | % 4
  c'2 c'2 | % 5
  c'1 \breathe | % 6
  b4 b4 b2 | % 7
  c'1 | % 8
  \break
  \mark \default c'4 c'4 c'2 \breathe | % 9
  f'1 | % 10
  b4 b4 b2 | % 11
  g'1 \breathe | % 12
  c'4\< c'4 c'2 | % 13
  f'4 f'4 f'2 | % 14
  d'4 d'4 d'2 \breathe | % 15
  g'1\! | % 16
  \break
  \mark \default c'4\f c'4 c'2 | % 17
  c'1 \breathe | % 18
  e'4 e'4 e'2 | % 19
  e'1 | % 20
  c'4 c'4 c'2 \breathe | % 21
  f'1 | % 22
  f'4 f'4 f'2 | % 23
  g'1 \breathe | % 24
  \break
  \mark \default c'2 c'2 | % 25
  c'1 | % 26
  f'2 \breathe f'2 | % 27
  f'1 | % 28
  f'4\> f'4 f'2 \breathe | % 29
  d'4 d'4 d'2 | % 30
  b2^\markup { \italic "rit." } b2 | % 31
  c'1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Moderato" 4 = 96 \mark \default g'4\mp g'4 g'2 | % 1
  c'2 c'4 c'4 | % 2
  c'4 c'4 c'2 \breathe | % 3
  d'2 d'4 d'4 | % 4
  g'2 g'2 | % 5
  c'2 \breathe c'4 c'4 | % 6
  fis'4 fis'4 fis'2 | % 7
  g'1 \breathe | % 8
  \break
  \mark \default b4 b4 b2 | % 9
  c'2 c'4 c'4 | % 10
  c'4 c'4 c'2 \breathe | % 11
  g'2 g'4 g'4 | % 12
  g'4\< g'4 g'2 | % 13
  c'4 c'4 c'2 \breathe | % 14
  c'4 c'4 c'2 | % 15
  d'1\! | % 16
  \break
  \mark \default g'4\f g'4 g'2 \breathe | % 17
  c'2 c'4 c'4 | % 18
  b4 b4 b2 | % 19
  e'2 \breathe e'4 e'4 | % 20
  c'4 c'4 c'2 | % 21
  d'2 d'4 d'4 \breathe | % 22
  c'4 c'4 c'2 | % 23
  d'1 | % 24
  \break
  \mark \default g'2 \breathe g'2 | % 25
  g'1 | % 26
  c'2 c'2 \breathe | % 27
  d'1 | % 28
  g'4\> g'4 g'2 | % 29
  c'4 c'4 c'2 \breathe | % 30
  fis'2^\markup { \italic "rit." } fis'2 | % 31
  g'1\!\mp | % 32
 \bar "|." }
 } }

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

\bookpart { \header { title = "No. 1" instrument = \markup { Alto Saxophone 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 72 \mark \default d''4\mp d''4 d''2 | % 1
  d''4 d''4 d''2 \breathe | % 2
  e''4 e''4 e''2 | % 3
  e''4 e''4 e''2 \breathe | % 4
  fis''2 fis''2 | % 5
  d''4 d''4 d''2 \breathe | % 6
  d''4 d''4 d''2 | % 7
  d''1 \breathe | % 8
  \break
  \mark \default b'4 b'4 b'2 | % 9
  b'4 b'4 b'2 \breathe | % 10
  a'4 a'4 a'2 | % 11
  a'4 a'4 a'2 \breathe | % 12
  b'4\< b'4 b'2 | % 13
  c''4 c''4 c''2 \breathe | % 14
  d''4 d''4 d''2 | % 15
  d''1\! \breathe | % 16
  \break
  \mark \default fis'4\f fis'4 fis'2 | % 17
  a'4 a'4 a'2 \breathe | % 18
  a'4 a'4 a'2 | % 19
  fis'4 fis'4 fis'2 \breathe | % 20
  g'4 g'4 g'2 | % 21
  g'4 g'4 g'2 \breathe | % 22
  e'4 e'4 e'2 | % 23
  fis'1 \breathe | % 24
  \break
  \mark \default b'2 b'2 | % 25
  d''1 \breathe | % 26
  c''2 c''2 | % 27
  a'1 \breathe | % 28
  c''4\> c''4 c''2 | % 29
  a'4 a'4 a'2 \breathe | % 30
  a'2^\markup { \italic "rit." } a'2 | % 31
  b'1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Moderato" 4 = 88 \mark \default e'4\mp e'4 e'2 | % 1
  e'1 | % 2
  f'4 f'4 f'2 \breathe | % 3
  g'1 | % 4
  g'2 g'2 | % 5
  g'1 \breathe | % 6
  g'4 g'4 g'2 | % 7
  g'1 | % 8
  \break
  \mark \default c''4 c''4 c''2 \breathe | % 9
  c''1 | % 10
  b'4 b'4 b'2 | % 11
  b'1 \breathe | % 12
  c''4\< c''4 c''2 | % 13
  a'4 a'4 a'2 | % 14
  a'4 a'4 a'2 \breathe | % 15
  b'1\! | % 16
  \break
  \mark \default g'4\f g'4 g'2 | % 17
  g'1 \breathe | % 18
  g'4 g'4 g'2 | % 19
  e'1 | % 20
  e'4 e'4 e'2 \breathe | % 21
  f'1 | % 22
  f'4 f'4 f'2 | % 23
  g'1 \breathe | % 24
  \break
  \mark \default e''2 e''2 | % 25
  e''1 | % 26
  d''2 \breathe d''2 | % 27
  c''1 | % 28
  c''4\> c''4 c''2 \breathe | % 29
  d''4 d''4 d''2 | % 30
  d''2^\markup { \italic "rit." } d''2 | % 31
  e''1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Alto Saxophone 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key d \major \tempo "Adagio" 4 = 60 \mark \default d''4\mp d''4 d''2 | % 1
  e''2 \breathe e''4 e''4 | % 2
  e''4 e''4 e''2 \breathe | % 3
  d''2 d''4 d''4 | % 4
  d''2 \breathe d''2 | % 5
  e''2 e''4 e''4 \breathe | % 6
  e''4 e''4 e''2 | % 7
  fis''1 \breathe | % 8
  \break
  \mark \default b'4 b'4 b'2 | % 9
  a'2 \breathe a'4 a'4 | % 10
  a'4 a'4 a'2 \breathe | % 11
  b'2 b'4 b'4 | % 12
  b'4\< b'4 b'2 \breathe | % 13
  a'4 a'4 a'2 | % 14
  a'4 a'4 a'2 \breathe | % 15
  a'1\! | % 16
  \break
  \mark \default d'4\f d'4 d'2 \breathe | % 17
  e'2 e'4 e'4 | % 18
  fis'4 fis'4 fis'2 \breathe | % 19
  g'2 g'4 g'4 | % 20
  g'4 g'4 g'2 \breathe | % 21
  a'2 a'4 a'4 | % 22
  g'4 g'4 g'2 \breathe | % 23
  e'1 | % 24
  \break
  \mark \default a'2 \breathe a'2 | % 25
  b'1 \breathe | % 26
  a'2 a'2 | % 27
  a'1 \breathe | % 28
  b'4\> b'4 b'2 | % 29
  b'4 b'4 b'2 \breathe | % 30
  a'2^\markup { \italic "rit." } a'2 | % 31
  a'1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the long notes full and connected and keep the half-note pulse steady. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 80 \mark \default d''2\mp d''2 | % 1
  e''4 e''4 e''2 \breathe | % 2
  e''2 e''2 | % 3
  d''4 d''4 d''2 \breathe | % 4
  d''4 d''4 d''2 | % 5
  e''4 e''4 e''2 \breathe | % 6
  d''2 d''2 | % 7
  d''1 \breathe | % 8
  \break
  \mark \default e''2 e''2 | % 9
  e''4 e''4 e''2 \breathe | % 10
  d''2 d''2 | % 11
  b'4 b'4 b'2 \breathe | % 12
  d''2\< d''2 | % 13
  c''2 c''2 \breathe | % 14
  a'2 a'2 | % 15
  a'1\! \breathe | % 16
  \break
  \mark \default d''2\f d''2 | % 17
  e''4 e''4 e''2 \breathe | % 18
  d''2 d''2 | % 19
  g''4 g''4 g''2 \breathe | % 20
  e''2 e''2 | % 21
  d''4 d''4 d''2 \breathe | % 22
  e''2 e''2 | % 23
  fis''1 \breathe | % 24
  \break
  \mark \default b'1 | % 25
  b'1 \breathe | % 26
  c''1 | % 27
  c''1 \breathe | % 28
  c''2\> c''2 | % 29
  a'2 a'2 \breathe | % 30
  a'2^\markup { \italic "rit." } a'2 | % 31
  b'1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Alto Saxophone 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Moderato" 4 = 92 \mark \default g'2\mp g'4 g'4 | % 1
  g'2 g'2 | % 2
  g'2 \breathe g'4 g'4 | % 3
  g'2 g'2 | % 4
  g'4 g'4 g'4 g'4 \breathe | % 5
  g'2 g'2 | % 6
  g'2 g'4 g'4 | % 7
  g'1 \breathe | % 8
  \break
  \mark \default a'2 a'4 a'4 | % 9
  b'2 b'2 | % 10
  d''2 \breathe d''4 d''4 | % 11
  d''2 d''2 | % 12
  e''2\< e''4 e''4 \breathe | % 13
  c''2 c''4 c''4 | % 14
  c''2 c''4 c''4 | % 15
  b'1\! \breathe | % 16
  \break
  \mark \default g'2\f g'4 g'4 | % 17
  g'2 g'2 | % 18
  g'2 \breathe g'4 g'4 | % 19
  g'2 g'2 | % 20
  e'2 e'4 e'4 \breathe | % 21
  f'2 f'2 | % 22
  f'2 f'4 f'4 | % 23
  g'1 \breathe | % 24
  \break
  \mark \default c''1 | % 25
  a'2 a'2 | % 26
  a'1 \breathe | % 27
  b'2 b'2 | % 28
  e''2\> e''4 e''4 | % 29
  d''2 \breathe d''4 d''4 | % 30
  d''2^\markup { \italic "rit." } d''2 | % 31
  e''1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key d \major \tempo "Andante" 4 = 76 \mark \default fis'4\mp fis'4 fis'2 | % 1
  fis'2 fis'2 \breathe | % 2
  e'4 e'4 e'2 | % 3
  e'2 e'2 \breathe | % 4
  fis'2 fis'2 | % 5
  fis'2 fis'2 \breathe | % 6
  e'4 e'4 e'2 | % 7
  fis'1 \breathe | % 8
  \break
  \mark \default d''4 d''4 d''2 | % 9
  a'2 a'2 \breathe | % 10
  b'4 b'4 b'2 | % 11
  b'2 b'2 \breathe | % 12
  b'4\< b'4 b'2 | % 13
  b'4 b'4 b'2 \breathe | % 14
  a'4 a'4 a'2 | % 15
  a'1\! \breathe | % 16
  \break
  \mark \default fis''4\f fis''4 fis''2 | % 17
  fis''2 fis''2 \breathe | % 18
  e''4 e''4 e''2 | % 19
  d''2 d''2 \breathe | % 20
  d''4 d''4 d''2 | % 21
  g''2 g''2 \breathe | % 22
  g''4 g''4 g''2 | % 23
  e''1 \breathe | % 24
  \break
  \mark \default d''2 d''2 | % 25
  d''1 \breathe | % 26
  e''2 e''2 | % 27
  e''1 \breathe | % 28
  d''4\> d''4 d''2 | % 29
  e''4 e''4 e''2 \breathe | % 30
  e''2^\markup { \italic "rit." } e''2 | % 31
  d''1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Alto Saxophone 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Aim each short note at the long note it leads to, and let the long note sing. Notice how the tune turns upside down in the second phrase, then returns; keep your tone even through the change." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Adagio" 4 = 66 \mark \default d''4\mp d''4 d''2 | % 1
  d''1 \breathe | % 2
  d''4 d''4 d''2 | % 3
  d''1 \breathe | % 4
  d''2 d''2 | % 5
  d''1 \breathe | % 6
  d''4 d''4 d''2 | % 7
  d''1 \breathe | % 8
  \break
  \mark \default b'4 b'4 b'2 | % 9
  b'1 \breathe | % 10
  a'4 a'4 a'2 | % 11
  a'1 \breathe | % 12
  a'4\< a'4 a'2 | % 13
  b'4 b'4 b'2 \breathe | % 14
  a'4 a'4 a'2 | % 15
  a'1\! \breathe | % 16
  \break
  \mark \default fis'4\f fis'4 fis'2 | % 17
  d'1 \breathe | % 18
  d'4 d'4 d'2 | % 19
  d'1 \breathe | % 20
  d'4 d'4 d'2 | % 21
  e'1 \breathe | % 22
  a'4 a'4 a'2 | % 23
  fis'1 \breathe | % 24
  \break
  \mark \default b'2 b'2 | % 25
  d''1 \breathe | % 26
  c''2 c''2 | % 27
  a'1 \breathe | % 28
  c''4\> c''4 c''2 | % 29
  a'4 a'4 a'2 \breathe | % 30
  a'2^\markup { \italic "rit." } a'2 | % 31
  b'1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Aim each short note at the long note it leads to, and let the long note sing. The opening idea comes back in every phrase, so listen for it in the other parts and match its shape." } \new Staff { \clef treble \compressMMRests \time 4/4 \key d \major \tempo "Moderato" 4 = 84 \mark \default fis'4\mp fis'4 fis'4 fis'4 | % 1
  g'1 | % 2
  e'4 e'4 e'4 e'4 \breathe | % 3
  fis'1 | % 4
  fis'2 fis'4 fis'4 | % 5
  g'1 \breathe | % 6
  a'4 a'4 a'4 a'4 | % 7
  fis'1 | % 8
  \break
  \mark \default d''4 d''4 d''4 d''4 \breathe | % 9
  b'1 | % 10
  b'4 b'4 b'4 b'4 | % 11
  cis''1 \breathe | % 12
  d''4\< d''4 d''4 d''4 | % 13
  e''4 e''4 e''4 e''4 | % 14
  e''4 e''4 e''4 e''4 \breathe | % 15
  e''1\! | % 16
  \break
  \mark \default d'4\f d'4 d'4 d'4 | % 17
  e'1 \breathe | % 18
  fis'4 fis'4 fis'4 fis'4 | % 19
  g'1 | % 20
  g'4 g'4 g'4 g'4 \breathe | % 21
  fis'1 | % 22
  g'4 g'4 g'4 g'4 | % 23
  e'1 \breathe | % 24
  \break
  \mark \default a'2 a'2 | % 25
  b'2 b'2 | % 26
  b'2 \breathe b'2 | % 27
  a'2 a'2 | % 28
  b'4\> b'4 b'4 b'4 \breathe | % 29
  b'4 b'4 b'4 b'4 | % 30
  a'2^\markup { \italic "rit." } a'2 | % 31
  a'1\!\mp | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Alto Saxophone 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "Aim each short note at the long note it leads to, and let the long note sing. Hear the same little tune travel through the band, and shape each four-bar phrase with the dynamics." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 84 \mark \default g'4\mp g'4 g'2 | % 1
  g'1 | % 2
  a'4 a'4 a'2 \breathe | % 3
  a'1 | % 4
  g'2 g'2 | % 5
  g'1 \breathe | % 6
  g'4 g'4 g'2 | % 7
  g'1 | % 8
  \break
  \mark \default a'4 a'4 a'2 \breathe | % 9
  a'1 | % 10
  d''4 d''4 d''2 | % 11
  d''1 \breathe | % 12
  c''4\< c''4 c''2 | % 13
  a'4 a'4 a'2 | % 14
  a'4 a'4 a'2 \breathe | % 15
  b'1\! | % 16
  \break
  \mark \default g'4\f g'4 g'2 | % 17
  g'1 \breathe | % 18
  g'4 g'4 g'2 | % 19
  g'1 | % 20
  a'4 a'4 a'2 \breathe | % 21
  a'1 | % 22
  d'4 d'4 d'2 | % 23
  d'1 \breathe | % 24
  \break
  \mark \default e''2 e''2 | % 25
  e''1 | % 26
  d''2 \breathe d''2 | % 27
  c''1 | % 28
  c''4\> c''4 c''2 \breathe | % 29
  d''4 d''4 d''2 | % 30
  d''2^\markup { \italic "rit." } d''2 | % 31
  e''1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Aim each short note at the long note it leads to, and let the long note sing. The music grows to its loudest point in the third phrase and then settles into the ending: pace your volume." } \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Moderato" 4 = 96 \mark \default d''4\mp d''4 d''2 | % 1
  e''2 e''4 e''4 | % 2
  e''4 e''4 e''2 \breathe | % 3
  fis''2 fis''4 fis''4 | % 4
  g''2 g''2 | % 5
  e''2 \breathe e''4 e''4 | % 6
  d''4 d''4 d''2 | % 7
  d''1 \breathe | % 8
  \break
  \mark \default d''4 d''4 d''2 | % 9
  c''2 c''4 c''4 | % 10
  c''4 c''4 c''2 \breathe | % 11
  b'2 b'4 b'4 | % 12
  b'4\< b'4 b'2 | % 13
  c''4 c''4 c''2 \breathe | % 14
  a'4 a'4 a'2 | % 15
  a'1\! | % 16
  \break
  \mark \default d''4\f d''4 d''2 \breathe | % 17
  e''2 e''4 e''4 | % 18
  d''4 d''4 d''2 | % 19
  g''2 \breathe g''4 g''4 | % 20
  e''4 e''4 e''2 | % 21
  d''2 d''4 d''4 \breathe | % 22
  e''4 e''4 e''2 | % 23
  fis''1 | % 24
  \break
  \mark \default b'2 \breathe b'2 | % 25
  b'1 | % 26
  a'2 a'2 \breathe | % 27
  a'1 | % 28
  b'4\> b'4 b'2 | % 29
  a'4 a'4 a'2 \breathe | % 30
  a'2^\markup { \italic "rit." } a'2 | % 31
  b'1\!\mp | % 32
 \bar "|." }
 } }

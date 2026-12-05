\version "2.24.3"
#(set-global-staff-size 18)

\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.6\in right-margin = 0.6\in top-margin = 0.55\in bottom-margin = 0.6\in
  indent = 0 ragged-right = ##f ragged-bottom = ##f ragged-last-bottom = ##f page-breaking = #ly:minimal-breaking
  system-system-spacing = #'((basic-distance . 34) (minimum-distance . 24) (padding . 6) (stretchability . 400))
  scoreTitleMarkup = ##f
  bookTitleMarkup = \markup { \column { \fill-line { \fontsize #3 \bold \fromproperty #'header:title }
       \fill-line { \italic \fromproperty #'header:subtitle } \fill-line { \bold \fromproperty #'header:instrument \null } \vspace #0.3 } }
  oddFooterMarkup = \markup { \fill-line { \fontsize #-2 \fromproperty #'header:footer } }
  evenFooterMarkup = \markup { \fill-line { \fontsize #-2 \fromproperty #'header:footer } } }
\layout { \context { \Score \override BarNumber.break-visibility = #end-of-line-invisible barNumberVisibility = #all-bar-numbers-visible
    \override BarNumber.font-size = #-3 \override RehearsalMark.stencil = #(make-stencil-boxer 0.1 0.8 ly:text-interface::print)
    \override RehearsalMark.font-size = #1 \override MultiMeasureRest.expand-limit = #1 \override MetronomeMark.padding = #1.2
    \override RehearsalMark.padding = #0.8 }
  \context { \Staff \override TimeSignature.break-align-anchor-alignment = #CENTER } }

\header { tagline = ##f }

\bookpart { \header { title = "001  First Light" subtitle = "Year 1 · Chorale" instrument = \markup { Trumpet in B\flat } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'4\mf g'4 c''4 e''4 | % 9
  a'4 a'4 c''4 f''4 \breathe | % 10
  d''2 b'4 d''4 | % 11
  d''4 c''4 b'2 \breathe | % 12
  g'4 g'4 c''4 e''4 | % 13
  c''4 c''4 e''4 f''4 \breathe | % 14
  f''4 e''4 d''4 b'4 | % 15
  e''1 | % 16
  \break
  \key a \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key c \major \mark \default g'4\f g'4 c''4 e''4 | % 25
  a'4 a'4 c''4 f''4 \breathe | % 26
  d''2 b'4 d''4 | % 27
  d''4 c''4 b'2 \breathe | % 28
  e''2 c''4 e''4 | % 29
  f''2 c''2 \breathe | % 30
  f''4^\markup { \italic "rit." } e''4 d''4 b'4 | % 31
  c''1\mf | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "025  Harvest Waltz" subtitle = "Year 1 · Waltz, folk-song style" instrument = \markup { Trumpet in B\flat } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 3/4 \key g \major \tempo "Moderato waltz" 4 = 120 \mark \default b'4\mf d''4 b'4 | % 1
  d''2 b'4 | % 2
  a'4 c''4 a'4 | % 3
  b'2. \breathe | % 4
  c''4 e''4 c''4 | % 5
  e''4. c''8 a'4 | % 6
  d''4 a'4 c''4 | % 7
  g'2. \breathe | % 8
  \break
  \mark \default b'4\f d''8 e''8 d''4 | % 9
  d''4. b'8 g'4 | % 10
  a'4 c''4 d''4 | % 11
  b'2. \breathe | % 12
  c''4 e''8 c''8 e''4 | % 13
  e''4. c''8 a'4 | % 14
  d''4 c''8 a'8 d'4 | % 15
  b'2. | % 16
  \break
  \key c \major \tempo "Più calmo" 4 = 108 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \key g \major \tempo "A tempo" 4 = 120 \mark \default b'4\mf d''4 b'4 | % 25
  d''2 b'4 | % 26
  a'4 c''4 a'4 | % 27
  b'2. \breathe | % 28
  c''4\< e''4 c''4 | % 29
  e''4. c''8 a'4 | % 30
  d''4\! a'4 c''4 | % 31
  g'2.\f | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "050  Parade Ground" subtitle = "Year 1 · March" instrument = \markup { Trumpet in B\flat } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 2/4 \key f \major \tempo "March" 4 = 116 \mark \default f'8-.\f f'8-. a'8-. c''8-. | % 1
  f''4-> c''4-> | % 2
  c''8-. c''8-. e''8-. c''8-. | % 3
  c''2-> | % 4
  \mark \default a'8-.\mf c''8-. f''4-> | % 5
  c''8-. a'8-. f'4-> \breathe | % 6
  bes'8-. d''8-. f''4-> | % 7
  c''4 a'4 | % 8
  \break
  e''8-. c''8-. bes'8-. g'8-. | % 9
  a'4 f'4 | % 10
  e''8-. c''8-. bes'8-. g'8-. | % 11
  f'2-> \breathe | % 12
  \mark \default d''4\f c''4 | % 13
  bes'4 d''4 | % 14
  e''4 c''4 | % 15
  f''4 c''4 | % 16
  \break
  d''4 c''4 | % 17
  bes'4 d''4 \breathe | % 18
  e''8-. c''8-. bes'8-. g'8-. | % 19
  f'2-> | % 20
  \key bes \major \tempo "Trio" 4 = 108 \mark \default R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  R1*2/4 | % 25
  R1*2/4 | % 26
  R1*2/4 | % 27
  R1*2/4 | % 28
  \key f \major \tempo "Più mosso" 4 = 126 \mark \default c''8-.\ff^\markup { \italic "grandioso" } e''8-. c''8-. bes'8-. | % 29
  f''4-> c''4-> | % 30
  e''4-> c''4-> | % 31
  f''2-> | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "075  Blue Lantern" subtitle = "Year 1 · Medium swing" instrument = \markup { Trumpet in B\flat } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 4/4 \key d \minor \tempo "Medium swing" 4 = 108 \mark \default d'4\mf^\markup { \italic "swing eighths" } f'8 g'8 a'2 | % 1
  a'4 bes'8 a'8 f'2 | % 2
  g'4 bes'8 d''8 bes'4 g'4 \breathe | % 3
  f'2 a'4 r4 | % 4
  bes'4 d''8 f''8 d''2 | % 5
  e''4 d''8 cis''8 a'2 | % 6
  f'4 a'4 d''2 \breathe | % 7
  cis''4 a'4 e'2 | % 8
  \break
  \mark \default d'4 f'8 g'8 a'2 | % 9
  a'4 bes'8 a'8 f'2 \breathe | % 10
  g'4 bes'8 d''8 bes'4 g'4 | % 11
  f'2 a'4 r4 | % 12
  bes'4 d''8 f''8 d''2 | % 13
  e''4 d''8 cis''8 a'2 | % 14
  f'4 a'4 d''2 \breathe | % 15
  cis''4 a'4 e'2 | % 16
  \break
  \key f \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key d \minor \mark \default d'4\f f'8 g'8 a'2 | % 25
  a'4 bes'8 a'8 f'2 | % 26
  g'4 bes'8 d''8 bes'4 g'4 \breathe | % 27
  f'2 a'4 r4 | % 28
  bes'4 d''8 f''8 d''2 | % 29
  e''4 d''8 cis''8 a'2 | % 30
  cis''4^\markup { \italic "rit." } a'4 g'4 e'4 \breathe | % 31
  d'2\mf r2 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Harbor Lights" subtitle = "Year 1 · Jig, hymn and maestoso" instrument = \markup { Trumpet in B\flat } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 6/8 \key g \minor \tempo "Jig tempo" 4. = 84 \mark \default d''4.\mf^\markup { \italic "dancing" } bes'8 g'8 bes'8 | % 1
  d''8 ees''8 d''8 bes'4. | % 2
  c''4. ees''8 c''8 g'8 | % 3
  bes'4. g'4. | % 4
  a'4. fis'4. \breathe | % 5
  d'8 g'8 bes'8 d''4. | % 6
  d''4. a'4. | % 7
  g'4. r4. | % 8
  \break
  \key bes \major \tempo "Lyrical" 4. = 72 \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  R1*6/8 | % 16
  \break
  \time 2/2 \key f \major \tempo "Maestoso" 2 = 80 \mark \default f'2\f a'4 c''4 | % 17
  bes'2 d''4 f''4 | % 18
  c''2 e''4 c''4 | % 19
  f''1 \breathe | % 20
  f'4 a'4 c''4 a'4 | % 21
  bes'4 d''4 f''2 | % 22
  e''4 c''4 bes'4 g'4 | % 23
  c''2 a'2 \breathe | % 24
  \break
  \time 6/8 \key g \minor \tempo "Più mosso" 4. = 96 \mark \default d''4. bes'8 g'8 bes'8 | % 25
  d''8 ees''8 d''8 bes'4. | % 26
  c''4. ees''8 c''8 g'8 | % 27
  bes'4. g'4. | % 28
  a'4.\< fis'4. \breathe | % 29
  d'8 g'8 bes'8 d''4. | % 30
  d''8\! a'8 d'8 fis'8 a'8 d''8 | % 31
  g'2.\ff | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Crossroads" subtitle = "Year 4 · Odd meters and a key change" instrument = \markup { Trumpet in B\flat } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 2,2,3 7/8 \key d \minor \tempo "Driving" 4 = 96 \mark \default d'4\mf^\markup { \italic "2 + 2 + 3" } f'4 a'4. | % 1
  a'4 g'4 f'4. | % 2
  g'4 bes'4 d''4. | % 3
  a'4 f'4 d'4. | % 4
  bes'4 d''4 f''4. \breathe | % 5
  e''4 g''4 a''4. | % 6
  cis''4 a'4 e''4. | % 7
  d''2. r8 | % 8
  \break
  \time 3,2 5/4 \key a \minor \tempo "Lyrical" 4 = 72 \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \time 2,2,3 7/8 \key d \minor \tempo "Tempo I" 4 = 96 \mark \default d'4\f f'4 a'4. | % 17
  a'4 g'4 f'4. | % 18
  g'4 bes'4 d''4. | % 19
  a'4 f'4 d'4. | % 20
  bes'4 d''4 f''4. \breathe | % 21
  e''4 g''4 a''4. | % 22
  cis''4 a'4 e''4. | % 23
  d''2. r8 | % 24
  \break
  \time 4/4 \key cis \major \tempo "Maestoso" 4 = 76 \mark \default cis'4 cis'8 dis'8 eis'4 gis'4 | % 25
  ais'4 gis'4 fis'2 \breathe | % 26
  gis'4 bis'8 gis'8 dis'2 | % 27
  cis''1 | % 28
  eis'4\< gis'4 cis''4 eis''4 | % 29
  fis''4 eis''4 dis''4 cis''4 \breathe | % 30
  bis'4 gis'4 fis'4 dis'4 | % 31
  cis''2\!\ff cis'2 | % 32
 \bar "|." }
 } }

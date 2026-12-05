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

\bookpart { \header { title = "001  First Light" subtitle = "Year 1 · Chorale" instrument = \markup { Mallets (bells / xylophone) } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f'4\mf f'4 bes'4 d''4 | % 9
  g'4 g'4 bes'4 ees''4 | % 10
  c''2 a'4 c''4 | % 11
  c''4 bes'4 a'2 | % 12
  f'4 f'4 bes'4 d''4 | % 13
  bes'4 bes'4 d''4 ees''4 | % 14
  ees''4 d''4 c''4 a'4 | % 15
  d''1 | % 16
  \break
  \key g \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key bes \major \mark \default f'4\f f'4 bes'4 d''4 | % 25
  g'4 g'4 bes'4 ees''4 | % 26
  c''2 a'4 c''4 | % 27
  c''4 bes'4 a'2 | % 28
  d''2 bes'4 d''4 | % 29
  ees''2 bes'2 | % 30
  ees''4^\markup { \italic "rit." } d''4 c''4 a'4 | % 31
  bes'1\mf | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "025  Harvest Waltz" subtitle = "Year 1 · Waltz, folk-song style" instrument = \markup { Mallets (bells / xylophone) } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 3/4 \key f \major \tempo "Moderato waltz" 4 = 120 \mark \default a'4\mf c''4 a'4 | % 1
  c''2 a'4 | % 2
  g'4 bes'4 g'4 | % 3
  a'2. | % 4
  bes'4 d''4 bes'4 | % 5
  d''4. bes'8 g'4 | % 6
  c''4 g'4 bes'4 | % 7
  f'2. | % 8
  \break
  \mark \default a'4\f c''8 d''8 c''4 | % 9
  c''4. a'8 f'4 | % 10
  g'4 bes'4 c''4 | % 11
  a'2. | % 12
  bes'4 d''8 bes'8 d''4 | % 13
  d''4. bes'8 g'4 | % 14
  c''4 bes'8 g'8 c'4 | % 15
  a'2. | % 16
  \break
  \key bes \major \tempo "Più calmo" 4 = 108 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \key f \major \tempo "A tempo" 4 = 120 \mark \default a'4\mf c''4 a'4 | % 25
  c''2 a'4 | % 26
  g'4 bes'4 g'4 | % 27
  a'2. | % 28
  bes'4\< d''4 bes'4 | % 29
  d''4. bes'8 g'4 | % 30
  c''4\! g'4 bes'4 | % 31
  f'2.\f | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "050  Parade Ground" subtitle = "Year 1 · March" instrument = \markup { Mallets (bells / xylophone) } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 2/4 \key ees \major \tempo "March" 4 = 116 \mark \default ees'8-.\f ees'8-. g'8-. bes'8-. | % 1
  ees''4-> bes'4-> | % 2
  bes'8-. bes'8-. d''8-. bes'8-. | % 3
  bes'2-> | % 4
  \mark \default g'8-.\mf bes'8-. ees''4-> | % 5
  bes'8-. g'8-. ees'4-> | % 6
  aes'8-. c''8-. ees''4-> | % 7
  bes'4 g'4 | % 8
  \break
  d''8-. bes'8-. aes'8-. f'8-. | % 9
  g'4 ees'4 | % 10
  d''8-. bes'8-. aes'8-. f'8-. | % 11
  ees'2-> | % 12
  \mark \default c''4\f bes'4 | % 13
  aes'4 c''4 | % 14
  d''4 bes'4 | % 15
  ees''4 bes'4 | % 16
  \break
  c''4 bes'4 | % 17
  aes'4 c''4 | % 18
  d''8-. bes'8-. aes'8-. f'8-. | % 19
  ees'2-> | % 20
  \key aes \major \tempo "Trio" 4 = 108 \mark \default c''4(\p^\markup { \italic "legato" } ees''4) | % 21
  des''4( aes'4) | % 22
  ees''4.( c''8) | % 23
  bes'4( g'4) | % 24
  \break
  aes'4( c''4) | % 25
  bes'4( des''4) | % 26
  ees''8 des''8 bes'8 g'8 | % 27
  aes'2 | % 28
  \key ees \major \tempo "Più mosso" 4 = 126 \mark \default bes'8-.\ff^\markup { \italic "grandioso" } d''8-. bes'8-. aes'8-. | % 29
  ees''4-> bes'4-> | % 30
  d''4-> bes'4-> | % 31
  ees''2-> | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "075  Blue Lantern" subtitle = "Year 1 · Medium swing" instrument = \markup { Mallets (bells / xylophone) } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 4/4 \key c \minor \tempo "Medium swing" 4 = 108 \mark \default c'4\mf^\markup { \italic "swing eighths" } ees'8 f'8 g'2 | % 1
  g'4 aes'8 g'8 ees'2 | % 2
  f'4 aes'8 c''8 aes'4 f'4 | % 3
  ees'2 g'4 r4 | % 4
  aes'4 c''8 ees''8 c''2 | % 5
  d''4 c''8 b'8 g'2 | % 6
  ees'4 g'4 c''2 | % 7
  b'4 g'4 d'2 | % 8
  \break
  \mark \default c'4 ees'8 f'8 g'2 | % 9
  g'4 aes'8 g'8 ees'2 | % 10
  f'4 aes'8 c''8 aes'4 f'4 | % 11
  ees'2 g'4 r4 | % 12
  aes'4 c''8 ees''8 c''2 | % 13
  d''4 c''8 b'8 g'2 | % 14
  ees'4 g'4 c''2 | % 15
  b'4 g'4 d'2 | % 16
  \break
  \key ees \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key c \minor \mark \default c'4\f ees'8 f'8 g'2 | % 25
  g'4 aes'8 g'8 ees'2 | % 26
  f'4 aes'8 c''8 aes'4 f'4 | % 27
  ees'2 g'4 r4 | % 28
  aes'4 c''8 ees''8 c''2 | % 29
  d''4 c''8 b'8 g'2 | % 30
  b'4^\markup { \italic "rit." } g'4 f'4 d'4 | % 31
  c'2\mf r2 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Harbor Lights" subtitle = "Year 1 · Jig, hymn and maestoso" instrument = \markup { Mallets (bells / xylophone) } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 6/8 \key f \minor \tempo "Jig tempo" 4. = 84 \mark \default c''4.\mf^\markup { \italic "dancing" } aes'8 f'8 aes'8 | % 1
  c''8 des''8 c''8 aes'4. | % 2
  bes'4. des''8 bes'8 f'8 | % 3
  aes'4. f'4. | % 4
  g'4. e'4. | % 5
  c'8 f'8 aes'8 c''4. | % 6
  c''4. g'4. | % 7
  f'4. r4. | % 8
  \break
  \key aes \major \tempo "Lyrical" 4. = 72 \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  R1*6/8 | % 16
  \break
  \time 2/2 \key ees \major \tempo "Maestoso" 2 = 80 \mark \default ees'2\f g'4 bes'4 | % 17
  aes'2 c''4 ees''4 | % 18
  bes'2 d''4 bes'4 | % 19
  ees''1 | % 20
  ees'4 g'4 bes'4 g'4 | % 21
  aes'4 c''4 ees''2 | % 22
  d''4 bes'4 aes'4 f'4 | % 23
  bes'2 g'2 | % 24
  \break
  \time 6/8 \key f \minor \tempo "Più mosso" 4. = 96 \mark \default c''4. aes'8 f'8 aes'8 | % 25
  c''8 des''8 c''8 aes'4. | % 26
  bes'4. des''8 bes'8 f'8 | % 27
  aes'4. f'4. | % 28
  g'4.\< e'4. | % 29
  c'8 f'8 aes'8 c''4. | % 30
  c''8\! g'8 c'8 e'8 g'8 c''8 | % 31
  f'2.\ff | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Crossroads" subtitle = "Year 4 · Odd meters and a key change" instrument = \markup { Mallets (bells / xylophone) } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 2,2,3 7/8 \key c \minor \tempo "Driving" 4 = 96 \mark \default c'4\mf^\markup { \italic "2 + 2 + 3" } ees'4 g'4. | % 1
  g'4 f'4 ees'4. | % 2
  f'4 aes'4 c''4. | % 3
  g'4 ees'4 c'4. | % 4
  aes'4 c''4 ees''4. | % 5
  d''4 f''4 g''4. | % 6
  b'4 g'4 d''4. | % 7
  c''2. r8 | % 8
  \break
  \time 3,2 5/4 \key g \minor \tempo "Lyrical" 4 = 72 \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \tempo "Tempo I" 4 = 96 \mark \default c'4\f ees'4 g'4. | % 17
  g'4 f'4 ees'4. | % 18
  f'4 aes'4 c''4. | % 19
  g'4 ees'4 c'4. | % 20
  aes'4 c''4 ees''4. | % 21
  d''4 f''4 g''4. | % 22
  b'4 g'4 d''4. | % 23
  c''2. r8 | % 24
  \break
  \time 4/4 \key b \major \tempo "Maestoso" 4 = 76 \mark \default r4 dis''4-. r4 dis''4-. | % 25
  r4 e''4-. r4 e''4-. | % 26
  r4 e''4-. r4 e''4-. | % 27
  r4 dis''4-. r4 dis''4-. | % 28
  r4 fis''4-.\< r4 fis''4-. | % 29
  r4 e''4-. r4 e''4-. | % 30
  r4 e''4-. r4 e''4-. | % 31
  r4 dis''4-.\!\ff r4 dis''4-. | % 32
 \bar "|." }
 } }

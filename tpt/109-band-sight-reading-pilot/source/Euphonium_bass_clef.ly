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

\bookpart { \header { title = "001  First Light" subtitle = "Year 1 · Chorale" instrument = \markup { Euphonium (bass clef) } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default d4\mp d4 d2 | % 1
  ees4 ees4 ees2 \breathe | % 2
  ees2 f2 | % 3
  f4 f4 f2 \breathe | % 4
  f4 f4 f2 | % 5
  g4 g4 g2 \breathe | % 6
  g4 g4 a4 a4 | % 7
  bes1 \breathe | % 8
  \break
  \mark \default d4\mf d4 d4 d4 | % 9
  ees4 ees4 ees4 ees4 \breathe | % 10
  ees2 f4 f4 | % 11
  f4 f4 f2 \breathe | % 12
  d4 d4 d4 d4 | % 13
  d4 d4 d4 d4 \breathe | % 14
  ees4 ees4 f4 f4 | % 15
  f1 \breathe | % 16
  \break
  \key g \minor \mark \default d4\p^\markup { \italic "dolce" } d4 d2 | % 17
  ees4 ees4 ees4 ees4 \breathe | % 18
  ees2 ees2 | % 19
  d4 d4 d2 \breathe | % 20
  d4\< d4 d2 | % 21
  d2 d2 \breathe | % 22
  c4 c4 c2 | % 23
  c1\! \breathe | % 24
  \break
  \key bes \major \mark \default d4\f d4 d4 d4 | % 25
  ees4 ees4 ees4 ees4 \breathe | % 26
  ees2 f4 f4 | % 27
  f4 f4 f2 \breathe | % 28
  f2 f4 f4 | % 29
  g2 g2 \breathe | % 30
  g4^\markup { \italic "rit." } g4 a4 a4 | % 31
  bes1\mf | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "025  Harvest Waltz" subtitle = "Year 1 · Waltz, folk-song style" instrument = \markup { Euphonium (bass clef) } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 3/4 \key f \major \tempo "Moderato waltz" 4 = 120 \mark \default r4 f4-.\mf f4-. | % 1
  r4 f4-. f4-. | % 2
  r4 e4-. e4-. | % 3
  r4 f4-. f4-. | % 4
  r4 d4-. d4-. | % 5
  r4 d4-. d4-. | % 6
  r4 e4-. e4-. | % 7
  r4 f4-. f4-. | % 8
  \break
  \mark \default r4 f4-.\f f4-. | % 9
  r4 f4-. f4-. | % 10
  r4 e4-. e4-. | % 11
  r4 f4-. f4-. | % 12
  r4 d4-. d4-. | % 13
  r4 d4-. d4-. | % 14
  r4 e4-. e4-. | % 15
  r4 f4-. f4-. | % 16
  \break
  \key bes \major \tempo "Più calmo" 4 = 108 \mark \default f2\p^\markup { \italic "dolce" } f4 | % 17
  g2 g4 | % 18
  f2 f4 \breathe | % 19
  f2 f4 | % 20
  g2\< g4 | % 21
  g2 g4 | % 22
  f4\! f4 f4 \breathe | % 23
  f2. | % 24
  \break
  \key f \major \tempo "A tempo" 4 = 120 \mark \default r4 f4-.\mf f4-. | % 25
  r4 f4-. f4-. | % 26
  r4 e4-. e4-. | % 27
  r4 f4-. f4-. | % 28
  r4 d4-.\< d4-. | % 29
  r4 d4-. d4-. | % 30
  r4 e4-.\! e4-. | % 31
  r4 f4-.\f f4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "050  Parade Ground" subtitle = "Year 1 · March" instrument = \markup { Euphonium (bass clef) } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 2/4 \key ees \major \tempo "March" 4 = 116 \mark \default r8 g8-.\f r8 g8-. | % 1
  r8 g8-. r8 g8-. | % 2
  r8 aes8-. r8 aes8-. | % 3
  r8 aes8-. r8 aes8-. | % 4
  \mark \default r8 g8-.\mf r8 g8-. | % 5
  r8 g8-. r8 g8-. | % 6
  r8 aes8-. r8 aes8-. | % 7
  r8 g8-. r8 g8-. | % 8
  \break
  r8 aes8-. r8 aes8-. | % 9
  r8 g8-. r8 g8-. | % 10
  r8 aes8-. r8 aes8-. | % 11
  r8 g8-. r8 g8-. | % 12
  \mark \default r8 g8-.\f r8 g8-. | % 13
  r8 aes8-. r8 aes8-. | % 14
  r8 aes8-. r8 aes8-. | % 15
  r8 g8-. r8 g8-. | % 16
  \break
  r8 g8-. r8 g8-. | % 17
  r8 aes8-. r8 aes8-. | % 18
  r8 aes8-. r8 aes8-. | % 19
  r8 g8-. r8 g8-. \breathe | % 20
  \key aes \major \tempo "Trio" 4 = 108 \mark \default ees4\p^\markup { \italic "legato" } c4 | % 21
  des4 f4 | % 22
  aes2 | % 23
  g4 ees4 | % 24
  \break
  c4 ees4 | % 25
  bes,4 des4 \breathe | % 26
  ees4 g4 | % 27
  aes,2 | % 28
  \key ees \major \tempo "Più mosso" 4 = 126 \mark \default r8 aes8-.\ff^\markup { \italic "grandioso" } r8 aes8-. | % 29
  r8 g8-. r8 g8-. | % 30
  r8 aes8-. r8 aes8-. | % 31
  r8 g8-. r8 g8-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "075  Blue Lantern" subtitle = "Year 1 · Medium swing" instrument = \markup { Euphonium (bass clef) } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 4/4 \key c \minor \tempo "Medium swing" 4 = 108 \mark \default r4 g4-.\mf^\markup { \italic "swing eighths" } r4 g4-. | % 1
  g4.-- g8-. r2 | % 2
  r4 aes4-. r4 aes4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 aes4-. r4 aes4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 ees4-. r4 ees4-. | % 7
  f4.-- f8-. r2 | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  g4.-- g8-. r2 | % 10
  r4 aes4-. r4 aes4-. | % 11
  g4.-- g8-. r2 | % 12
  r4 aes4-. r4 aes4-. | % 13
  f4.-- f8-. r2 | % 14
  r4 ees4-. r4 ees4-. | % 15
  f4.-- f8-. r2 | % 16
  \break
  \key ees \major \mark \default r4 ees4-.\mp^\markup { \italic "bridge" } r4 ees4-. | % 17
  r4 ees4-. r4 ees4-. | % 18
  r4 ees4-. r4 ees4-. | % 19
  r4 d4-. r4 d4-. | % 20
  r4 c4-.\< r4 c4-. | % 21
  r4 d4-. r4 d4-. | % 22
  r4 ees4-. r4 ees4-. | % 23
  r4 f4-.\! r4 f4-. | % 24
  \break
  \key c \minor \mark \default r4 g4-.\f r4 g4-. | % 25
  g4.-- g8-. r2 | % 26
  r4 aes4-. r4 aes4-. | % 27
  g4.-- g8-. r2 | % 28
  r4 aes4-. r4 aes4-. | % 29
  f4.-- f8-. r2 | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  ees4.--\mf ees8-. r2 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Harbor Lights" subtitle = "Year 1 · Jig, hymn and maestoso" instrument = \markup { Euphonium (bass clef) } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 6/8 \key f \minor \tempo "Jig tempo" 4. = 84 \mark \default r8 aes8-.\mf^\markup { \italic "dancing" } aes8-. r8 aes8-. aes8-. | % 1
  r8 aes8-. aes8-. r8 aes8-. aes8-. | % 2
  r8 f8-. f8-. r8 f8-. f8-. | % 3
  r8 f8-. f8-. r8 f8-. f8-. | % 4
  r8 e8-. e8-. r8 e8-. e8-. | % 5
  r8 f8-. f8-. r8 f8-. f8-. | % 6
  r8 e8-. e8-. r8 e8-. e8-. | % 7
  r8 f8-. f8-. r8 f8-. f8-. \breathe | % 8
  \break
  \key aes \major \tempo "Lyrical" 4. = 72 \mark \default aes4.\p^\markup { \italic "legato" } aes4. | % 9
  aes4. aes4. | % 10
  aes4. aes4. | % 11
  g4. g4. \breathe | % 12
  aes4.\< aes4. | % 13
  aes4. aes4. | % 14
  f4. g4. | % 15
  aes2.\! | % 16
  \break
  \time 2/2 \key ees \major \tempo "Maestoso" 2 = 80 \mark \default r4 g4-.\f r4 g4-. | % 17
  r4 aes4-. r4 aes4-. | % 18
  r4 aes4-. r4 aes4-. | % 19
  r4 g4-. r4 g4-. | % 20
  r4 g4-. r4 g4-. | % 21
  r4 aes4-. r4 aes4-. | % 22
  r4 aes4-. r4 aes4-. | % 23
  r4 g4-. r4 g4-. | % 24
  \break
  \time 6/8 \key f \minor \tempo "Più mosso" 4. = 96 \mark \default r8 aes8-. aes8-. r8 aes8-. aes8-. | % 25
  r8 aes8-. aes8-. r8 aes8-. aes8-. | % 26
  r8 f8-. f8-. r8 f8-. f8-. | % 27
  r8 f8-. f8-. r8 f8-. f8-. | % 28
  r8 e8-.\< e8-. r8 e8-. e8-. | % 29
  r8 f8-. f8-. r8 f8-. f8-. | % 30
  r8 e8-.\! e8-. r8 e8-. e8-. | % 31
  r8 f8-.\ff f8-. r8 f8-. f8-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Crossroads" subtitle = "Year 4 · Odd meters and a key change" instrument = \markup { Euphonium (bass clef) } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 2,2,3 7/8 \key c \minor \tempo "Driving" 4 = 96 \mark \default g4->\mf^\markup { \italic "2 + 2 + 3" } g4-> g4.-> | % 1
  g4-> g4-> g4.-> | % 2
  aes4-> aes4-> aes4.-> | % 3
  c'4-> c'4-> c'4.-> | % 4
  c'4-> c'4-> c'4.-> \breathe | % 5
  b4-> b4-> b4.-> | % 6
  g4-> g4-> g4.-> | % 7
  g4-> g4-> g4.-> | % 8
  \break
  \time 3,2 5/4 \key g \minor \tempo "Lyrical" 4 = 72 \mark \default g2\p^\markup { \italic "legato" } g4 g2 \breathe | % 9
  fis2 fis4 fis2 | % 10
  g2 g4 g2 | % 11
  g2 g4 g2 \breathe | % 12
  bes2\< bes4 bes2 | % 13
  c'2 c'4 c'2 | % 14
  c'4 c'4 c'4 c'2 \breathe | % 15
  bes1~\! bes4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \tempo "Tempo I" 4 = 96 \mark \default g4->\f g4-> g4.-> | % 17
  g4-> g4-> g4.-> | % 18
  aes4-> aes4-> aes4.-> \breathe | % 19
  c'4-> c'4-> c'4.-> | % 20
  c'4-> c'4-> c'4.-> | % 21
  b4-> b4-> b4.-> | % 22
  g4-> g4-> g4.-> | % 23
  g4-> g4-> g4.-> | % 24
  \break
  \time 4/4 \key b \major \tempo "Maestoso" 4 = 76 \mark \default r4 b4-. r4 b4-. | % 25
  r4 b4-. r4 b4-. | % 26
  r4 ais4-. r4 ais4-. | % 27
  r4 b4-. r4 b4-. | % 28
  r4 b4-.\< r4 b4-. | % 29
  r4 gis4-. r4 gis4-. | % 30
  r4 fis4-. r4 fis4-. | % 31
  r4 fis4-.\!\ff r4 fis4-. | % 32
 \bar "|." }
 } }

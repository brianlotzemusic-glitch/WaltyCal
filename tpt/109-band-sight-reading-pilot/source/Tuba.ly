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

\bookpart { \header { title = "001  First Light" subtitle = "Year 1 · Chorale" instrument = \markup { Tuba } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes,4\mf bes,4 bes,4 bes,4 | % 9
  ees,4 ees,4 ees,4 ees,4 \breathe | % 10
  c2 f,4 f,4 | % 11
  f,4 f,4 f,2 \breathe | % 12
  bes,4 bes,4 bes,4 bes,4 | % 13
  g,4 g,4 g,4 g,4 \breathe | % 14
  c4 c4 f,4 f,4 | % 15
  bes,1 | % 16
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
  \key bes \major \mark \default bes,4\f bes,4 bes,4 bes,4 | % 25
  ees,4 ees,4 ees,4 ees,4 \breathe | % 26
  c2 f,4 f,4 | % 27
  f,4 f,4 f,2 \breathe | % 28
  bes,2 bes,4 bes,4 | % 29
  ees,2 ees,2 \breathe | % 30
  c4^\markup { \italic "rit." } c4 f,4 f,4 | % 31
  bes,1\mf | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "025  Harvest Waltz" subtitle = "Year 1 · Waltz, folk-song style" instrument = \markup { Tuba } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 3/4 \key f \major \tempo "Moderato waltz" 4 = 120 \mark \default f,4--\mf r2 | % 1
  c4-- r2 | % 2
  c4-- r2 | % 3
  c4-- r2 | % 4
  bes,4-- r2 | % 5
  d,4-- r2 | % 6
  c4-- r2 | % 7
  c4-- r2 | % 8
  \break
  \mark \default f,4--\f r2 | % 9
  c4-- r2 | % 10
  c4-- r2 | % 11
  c4-- r2 | % 12
  bes,4-- r2 | % 13
  d,4-- r2 | % 14
  c4-- r2 | % 15
  c4-- r2 | % 16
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
  \key f \major \tempo "A tempo" 4 = 120 \mark \default f,4--\mf r2 | % 25
  c4-- r2 | % 26
  c4-- r2 | % 27
  c4-- r2 | % 28
  bes,4--\< r2 | % 29
  d,4-- r2 | % 30
  c4--\! r2 | % 31
  c4--\f r2 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "050  Parade Ground" subtitle = "Year 1 · March" instrument = \markup { Tuba } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 2/4 \key ees \major \tempo "March" 4 = 116 \mark \default ees,8-.\f r8 bes,8-. r8 | % 1
  ees,8-. r8 bes,8-. r8 | % 2
  bes,8-. r8 f,8-. r8 | % 3
  bes,8-. r8 f,8-. r8 | % 4
  \mark \default ees,8-.\mf r8 bes,8-. r8 | % 5
  ees,8-. r8 bes,8-. r8 | % 6
  aes,8-. r8 ees,8-. r8 | % 7
  ees,8-. r8 bes,8-. r8 | % 8
  \break
  bes,8-. r8 f,8-. r8 | % 9
  ees,8-. r8 bes,8-. r8 | % 10
  bes,8-. r8 f,8-. r8 | % 11
  ees,8-. r8 bes,8-. r8 | % 12
  \mark \default c8-.\f r8 g,8-. r8 | % 13
  f,8-. r8 c8-. r8 | % 14
  bes,8-. r8 f,8-. r8 | % 15
  ees,8-. r8 bes,8-. r8 | % 16
  \break
  c8-. r8 g,8-. r8 | % 17
  f,8-. r8 c8-. r8 | % 18
  bes,8-. r8 f,8-. r8 | % 19
  ees,8-. r8 bes,8-. r8 | % 20
  \key aes \major \tempo "Trio" 4 = 108 \mark \default aes,8-.\p^\markup { \italic "legato" } r8 ees,8-. r8 | % 21
  des,8-. r8 aes,8-. r8 | % 22
  aes,8-. r8 ees,8-. r8 | % 23
  ees,8-. r8 bes,8-. r8 | % 24
  \break
  aes,8-. r8 ees,8-. r8 | % 25
  bes,8-. r8 f,8-. r8 | % 26
  ees,8-. r8 bes,8-. r8 | % 27
  aes,8-. r8 ees,8-. r8 | % 28
  \key ees \major \tempo "Più mosso" 4 = 126 \mark \default bes,8-.\ff^\markup { \italic "grandioso" } r8 f,8-. r8 | % 29
  ees,8-. r8 bes,8-. r8 | % 30
  bes,8-. r8 f,8-. r8 | % 31
  ees,8-. r8 bes,8-. r8 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "075  Blue Lantern" subtitle = "Year 1 · Medium swing" instrument = \markup { Tuba } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 4/4 \key c \minor \tempo "Medium swing" 4 = 108 \mark \default c4--\mf^\markup { \italic "swing eighths" } ees,4-- g,4-- c4-- | % 1
  c4-- g,4-- c4-- c4-- | % 2
  f,4-- aes,4-- c4-- g,4-- \breathe | % 3
  c4-- g,4-- c4-- c4-- | % 4
  aes,4-- c4-- ees,4-- bes,4-- | % 5
  g,4-- d,4-- g,4-- aes,4-- \breathe | % 6
  c4-- ees,4-- g,4-- c4-- | % 7
  g,4-- d,4-- g,4-- d,4-- | % 8
  \break
  \mark \default c4-- ees,4-- g,4-- c4-- \breathe | % 9
  c4-- g,4-- c4-- c4-- | % 10
  f,4-- aes,4-- c4-- g,4-- | % 11
  c4-- g,4-- c4-- c4-- \breathe | % 12
  aes,4-- c4-- ees,4-- bes,4-- | % 13
  g,4-- d,4-- g,4-- aes,4-- | % 14
  c4-- ees,4-- g,4-- c4-- \breathe | % 15
  g,4-- d,4-- g,4-- d,4-- | % 16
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
  \key c \minor \mark \default c4--\f ees,4-- g,4-- c4-- | % 25
  c4-- g,4-- c4-- c4-- | % 26
  f,4-- aes,4-- c4-- g,4-- \breathe | % 27
  c4-- g,4-- c4-- c4-- | % 28
  aes,4-- c4-- ees,4-- bes,4-- | % 29
  g,4-- d,4-- g,4-- aes,4-- \breathe | % 30
  g,4--^\markup { \italic "rit." } b,4-- d,4-- aes,4-- | % 31
  c4--\mf g,4-- c4-- g,4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Harbor Lights" subtitle = "Year 1 · Jig, hymn and maestoso" instrument = \markup { Tuba } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 6/8 \key f \minor \tempo "Jig tempo" 4. = 84 \mark \default f,4.--\mf^\markup { \italic "dancing" } c4.-- | % 1
  f,4.-- c4.-- | % 2
  bes,4.-- f,4.-- | % 3
  f,4.-- c4.-- | % 4
  c4.-- g,4.-- \breathe | % 5
  f,4.-- c4.-- | % 6
  c4.-- g,4.-- | % 7
  f,4.-- c4.-- | % 8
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
  \time 2/2 \key ees \major \tempo "Maestoso" 2 = 80 \mark \default ees,4-.\f r4 bes,4-. r4 | % 17
  aes,4-. r4 ees,4-. r4 | % 18
  bes,4-. r4 f,4-. r4 | % 19
  ees,4-. r4 bes,4-. r4 | % 20
  ees,4-. r4 bes,4-. r4 | % 21
  aes,4-. r4 ees,4-. r4 | % 22
  bes,4-. r4 f,4-. r4 | % 23
  ees,4-. r4 bes,4-. r4 | % 24
  \break
  \time 6/8 \key f \minor \tempo "Più mosso" 4. = 96 \mark \default f,4.-- c4.-- | % 25
  f,4.-- c4.-- | % 26
  bes,4.-- f,4.-- | % 27
  f,4.-- c4.-- | % 28
  c4.--\< g,4.-- \breathe | % 29
  f,4.-- c4.-- | % 30
  c4.--\! g,4.-- | % 31
  f,4.--\ff c4.-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Crossroads" subtitle = "Year 4 · Odd meters and a key change" instrument = \markup { Tuba } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 2,2,3 7/8 \key c \minor \tempo "Driving" 4 = 96 \mark \default c,8->\mf^\markup { \italic "2 + 2 + 3" } c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 1
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 2
  f,8-> f,8-. f,8-> f,8-. f,8-> f,8-. c,8-. | % 3
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 4
  aes,,8-> aes,,8-. aes,,8-> aes,,8-. aes,,8-> aes,,8-. ees,8-. \breathe | % 5
  g,,8-> g,,8-. g,,8-> g,,8-. g,,8-> g,,8-. d,8-. | % 6
  g,,8-> g,,8-. g,,8-> g,,8-. g,,8-> g,,8-. d,8-. | % 7
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 8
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
  \time 2,2,3 7/8 \key c \minor \tempo "Tempo I" 4 = 96 \mark \default c,8->\f c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 17
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 18
  f,8-> f,8-. f,8-> f,8-. f,8-> f,8-. c,8-. | % 19
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 20
  aes,,8-> aes,,8-. aes,,8-> aes,,8-. aes,,8-> aes,,8-. ees,8-. \breathe | % 21
  g,,8-> g,,8-. g,,8-> g,,8-. g,,8-> g,,8-. d,8-. | % 22
  g,,8-> g,,8-. g,,8-> g,,8-. g,,8-> g,,8-. d,8-. | % 23
  c,8-> c,8-. c,8-> c,8-. c,8-> c,8-. g,,8-. | % 24
  \break
  \time 4/4 \key b \major \tempo "Maestoso" 4 = 76 \mark \default b,,4-. r4 fis,,4-. r4 | % 25
  e,4-. r4 b,,4-. r4 | % 26
  fis,4-. r4 cis,4-. r4 | % 27
  b,,4-. r4 fis,,4-. r4 | % 28
  b,,4-.\< r4 fis,,4-. r4 | % 29
  e,4-. r4 b,,4-. r4 | % 30
  fis,4-. r4 cis,4-. r4 | % 31
  b,4-.\!\ff r4 fis,4-. r4 | % 32
 \bar "|." }
 } }

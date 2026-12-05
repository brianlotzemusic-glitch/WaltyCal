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

\bookpart { \header { title = "001  First Light" subtitle = "Year 1 · Chorale" instrument = \markup { Timpani } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Andante" 4 = 72 \mark \default bes,1--\mp | % 1
  R1*4/4 | % 2
  bes,2-- r2 | % 3
  R1*4/4 | % 4
  bes,1-- | % 5
  R1*4/4 | % 6
  bes,2-- r2 | % 7
  bes,1-- | % 8
  \break
  \mark \default bes,1--\mf | % 9
  R1*4/4 | % 10
  bes,2-- r2 | % 11
  R1*4/4 | % 12
  bes,1-- | % 13
  R1*4/4 | % 14
  bes,2-- r2 | % 15
  bes,1-- | % 16
  \break
  \mark \default g,1--\p^\markup { \italic "dolce" } | % 17
  R1*4/4 | % 18
  g,1-- | % 19
  R1*4/4 | % 20
  g,1--\< | % 21
  R1*4/4 | % 22
  g,1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default bes,1--\f | % 25
  R1*4/4 | % 26
  bes,2-- r2 | % 27
  R1*4/4 | % 28
  bes,1-- | % 29
  R1*4/4 | % 30
  bes,2--^\markup { \italic "rit." } r2 | % 31
  bes,1--\mf | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "025  Harvest Waltz" subtitle = "Year 1 · Waltz, folk-song style" instrument = \markup { Timpani } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 3/4 \tempo "Moderato waltz" 4 = 120 \mark \default f,4-.\mf r2 | % 1
  f,4-. r2 | % 2
  c4-. r2 | % 3
  f,4-. r2 | % 4
  f,4-. r2 | % 5
  f,4-. r2 | % 6
  c4-. r2 | % 7
  f,4-. r2 | % 8
  \break
  \mark \default f,4-.\f r2 | % 9
  f,4-. r2 | % 10
  c4-. r2 | % 11
  f,4-. r2 | % 12
  f,4-. r2 | % 13
  f,4-. r2 | % 14
  c4-. r2 | % 15
  f,4-. r2 | % 16
  \break
  \tempo "Più calmo" 4 = 108 \mark \default bes,2.--\p^\markup { \italic "dolce" } | % 17
  R1*3/4 | % 18
  bes,2.-- | % 19
  R1*3/4 | % 20
  bes,2.--\< | % 21
  R1*3/4 | % 22
  f,2.--\! | % 23
  bes,2.-- | % 24
  \break
  \tempo "A tempo" 4 = 120 \mark \default f,4-.\mf r2 | % 25
  f,4-. r2 | % 26
  c4-. r2 | % 27
  f,4-. r2 | % 28
  f,4-.\< r2 | % 29
  f,4-. r2 | % 30
  c4-.\! r2 | % 31
  f,4-.\f r2 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "050  Parade Ground" subtitle = "Year 1 · March" instrument = \markup { Timpani } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 2/4 \tempo "March" 4 = 116 \mark \default ees4-.\f ees4-. | % 1
  ees4-. ees4-. | % 2
  bes,4-. bes,4-. | % 3
  bes,4-. bes,4-. | % 4
  \mark \default ees4-.\mf ees4-. | % 5
  ees4-. ees4-. | % 6
  ees4-. ees4-. | % 7
  ees4-. ees4-. | % 8
  \break
  bes,4-. bes,4-. | % 9
  ees4-. ees4-. | % 10
  bes,4-. bes,4-. | % 11
  ees4-. ees4-. | % 12
  \mark \default ees4-.\f ees4-. | % 13
  ees4-. ees4-. | % 14
  bes,4-. bes,4-. | % 15
  ees4-. ees4-. | % 16
  \break
  ees4-. ees4-. | % 17
  ees4-. ees4-. | % 18
  bes,4-. bes,4-. | % 19
  ees4-. ees4-. | % 20
  \tempo "Trio" 4 = 108 \mark \default aes,4-.\p^\markup { \italic "legato" } aes,4-. | % 21
  aes,4-. aes,4-. | % 22
  aes,4-. aes,4-. | % 23
  ees4-. ees4-. | % 24
  \break
  aes,4-. aes,4-. | % 25
  aes,4-. aes,4-. | % 26
  ees4-. ees4-. | % 27
  aes,4-. aes,4-. | % 28
  \tempo "Più mosso" 4 = 126 \mark \default bes,4-.\ff^\markup { \italic "grandioso" } bes,4-. | % 29
  ees4-. ees4-. | % 30
  bes,4-. bes,4-. | % 31
  ees4-. ees4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "075  Blue Lantern" subtitle = "Year 1 · Medium swing" instrument = \markup { Timpani } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 4/4 \tempo "Medium swing" 4 = 108 \mark \default c4-.\mf^\markup { \italic "swing eighths" } r4 c4-. r4 | % 1
  c4-. r4 c4-. r4 | % 2
  c4-. r4 c4-. r4 | % 3
  c4-. r4 c4-. r4 | % 4
  c4-. r4 c4-. r4 | % 5
  g,4-. r4 g,4-. r4 | % 6
  c4-. r4 c4-. r4 | % 7
  g,4-. r4 g,4-. r4 | % 8
  \break
  \mark \default c4-. r4 c4-. r4 | % 9
  c4-. r4 c4-. r4 | % 10
  c4-. r4 c4-. r4 | % 11
  c4-. r4 c4-. r4 | % 12
  c4-. r4 c4-. r4 | % 13
  g,4-. r4 g,4-. r4 | % 14
  c4-. r4 c4-. r4 | % 15
  g,4-. r4 g,4-. r4 | % 16
  \break
  \mark \default ees4-.\mp^\markup { \italic "bridge" } r4 ees4-. r4 | % 17
  ees4-. r4 ees4-. r4 | % 18
  ees4-. r4 ees4-. r4 | % 19
  bes,4-. r4 bes,4-. r4 | % 20
  ees4-.\< r4 ees4-. r4 | % 21
  bes,4-. r4 bes,4-. r4 | % 22
  ees4-. r4 ees4-. r4 | % 23
  ees4-.\! r4 ees4-. r4 | % 24
  \break
  \mark \default c4-.\f r4 c4-. r4 | % 25
  c4-. r4 c4-. r4 | % 26
  c4-. r4 c4-. r4 | % 27
  c4-. r4 c4-. r4 | % 28
  c4-. r4 c4-. r4 | % 29
  g,4-. r4 g,4-. r4 | % 30
  g,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  c4-.\mf r4 c4-. r4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Harbor Lights" subtitle = "Year 1 · Jig, hymn and maestoso" instrument = \markup { Timpani } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 6/8 \tempo "Jig tempo" 4. = 84 \mark \default f,4.--\mf^\markup { \italic "dancing" } f,4.-- | % 1
  f,4.-- f,4.-- | % 2
  f,4.-- f,4.-- | % 3
  f,4.-- f,4.-- | % 4
  c4.-- c4.-- | % 5
  f,4.-- f,4.-- | % 6
  c4.-- c4.-- | % 7
  f,4.-- f,4.-- | % 8
  \break
  \tempo "Lyrical" 4. = 72 \mark \default aes,2.--\p^\markup { \italic "legato" } | % 9
  R1*6/8 | % 10
  aes,2.-- | % 11
  R1*6/8 | % 12
  aes,2.--\< | % 13
  R1*6/8 | % 14
  aes,4.-- r4. | % 15
  aes,2.--\! | % 16
  \break
  \time 2/2 \tempo "Maestoso" 2 = 80 \mark \default ees2-.\f ees2-. | % 17
  ees2-. ees2-. | % 18
  bes,2-. bes,2-. | % 19
  ees2-. ees2-. | % 20
  ees2-. ees2-. | % 21
  ees2-. ees2-. | % 22
  bes,2-. bes,2-. | % 23
  ees2-. ees2-. | % 24
  \break
  \time 6/8 \tempo "Più mosso" 4. = 96 \mark \default f,4.-- f,4.-- | % 25
  f,4.-- f,4.-- | % 26
  f,4.-- f,4.-- | % 27
  f,4.-- f,4.-- | % 28
  c4.--\< c4.-- | % 29
  f,4.-- f,4.-- | % 30
  c4.--\! c4.-- | % 31
  f,4.--\ff f,4.-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Crossroads" subtitle = "Year 4 · Odd meters and a key change" instrument = \markup { Timpani } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef bass \compressMMRests \time 2,2,3 7/8 \tempo "Driving" 4 = 96 \mark \default c4->\mf^\markup { \italic "2 + 2 + 3" } c4-> c4-> r8 | % 1
  c4-> c4-> c4-> r8 | % 2
  c4-> c4-> c4-> r8 | % 3
  c4-> c4-> c4-> r8 | % 4
  c4-> c4-> c4-> r8 | % 5
  g,4-> g,4-> g,4-> r8 | % 6
  g,4-> g,4-> g,4-> r8 | % 7
  c4-> c4-> c4-> r8 | % 8
  \break
  \time 3,2 5/4 \tempo "Lyrical" 4 = 72 \mark \default g,1--\p^\markup { \italic "legato" } r4 | % 9
  R1*5/4 | % 10
  g,1-- r4 | % 11
  R1*5/4 | % 12
  g,1--\< r4 | % 13
  R1*5/4 | % 14
  d,1-- r4 | % 15
  g,1--\! r4 | % 16
  \break
  \time 2,2,3 7/8 \tempo "Tempo I" 4 = 96 \mark \default c4->\f c4-> c4-> r8 | % 17
  c4-> c4-> c4-> r8 | % 18
  c4-> c4-> c4-> r8 | % 19
  c4-> c4-> c4-> r8 | % 20
  c4-> c4-> c4-> r8 | % 21
  g,4-> g,4-> g,4-> r8 | % 22
  g,4-> g,4-> g,4-> r8 | % 23
  c4-> c4-> c4-> r8 | % 24
  \break
  \time 4/4 \tempo "Maestoso" 4 = 76 \mark \default b,2-. b,2-. | % 25
  b,2-. b,2-. | % 26
  fis,2-. fis,2-. | % 27
  b,2-. b,2-. | % 28
  b,2-.\< b,2-. | % 29
  b,2-. b,2-. | % 30
  fis,2-. fis,2-. | % 31
  b,2-.\!\ff b,2-. | % 32
 \bar "|." }
 } }

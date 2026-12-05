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

\bookpart { \header { title = "001  First Light" subtitle = "Year 1 · Chorale" instrument = \markup { Alto Saxophone } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 72 \mark \default g'4\mp g'4 g'2 | % 1
  g'4 g'4 g'2 \breathe | % 2
  a'2 a'2 | % 3
  fis'4 fis'4 fis'2 \breathe | % 4
  b'4 b'4 b'2 | % 5
  b'4 b'4 b'2 \breathe | % 6
  a'4 a'4 a'4 a'4 | % 7
  b'1 \breathe | % 8
  \break
  \mark \default g'4\mf g'4 g'4 g'4 | % 9
  g'4 g'4 g'4 g'4 \breathe | % 10
  a'2 a'4 a'4 | % 11
  fis'4 fis'4 fis'2 \breathe | % 12
  g'4 g'4 g'4 g'4 | % 13
  g'4 g'4 g'4 g'4 \breathe | % 14
  a'4 a'4 fis'4 fis'4 | % 15
  g'1 \breathe | % 16
  \break
  \key e \minor \mark \default g''4\p^\markup { \italic "dolce" } g''4 g''2 | % 17
  e''4 e''4 e''4 e''4 \breathe | % 18
  e''2 e''2 | % 19
  dis''4 dis''4 dis''2 \breathe | % 20
  g''4\< g''4 g''2 | % 21
  g''2 g''2 \breathe | % 22
  e''4 e''4 e''2 | % 23
  d''1\! \breathe | % 24
  \break
  \key g \major \mark \default g'4\f g'4 g'4 g'4 | % 25
  g'4 g'4 g'4 g'4 \breathe | % 26
  a'2 a'4 a'4 | % 27
  fis'4 fis'4 fis'2 \breathe | % 28
  g'2 g'4 g'4 | % 29
  g'2 g'2 \breathe | % 30
  a'4^\markup { \italic "rit." } a'4 a'4 a'4 | % 31
  b'1\mf | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "025  Harvest Waltz" subtitle = "Year 1 · Waltz, folk-song style" instrument = \markup { Alto Saxophone } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 3/4 \key d \major \tempo "Moderato waltz" 4 = 120 \mark \default r4 fis'4-.\mf fis'4-. | % 1
  r4 fis'4-. fis'4-. | % 2
  r4 g'4-. g'4-. | % 3
  r4 a'4-. a'4-. | % 4
  r4 g'4-. g'4-. | % 5
  r4 g'4-. g'4-. | % 6
  r4 g'4-. g'4-. | % 7
  r4 fis'4-. fis'4-. | % 8
  \break
  \mark \default r4 fis'4-.\f fis'4-. | % 9
  r4 fis'4-. fis'4-. | % 10
  r4 g'4-. g'4-. | % 11
  r4 a'4-. a'4-. | % 12
  r4 g'4-. g'4-. | % 13
  r4 g'4-. g'4-. | % 14
  r4 g'4-. g'4-. | % 15
  r4 fis'4-. fis'4-. | % 16
  \break
  \key g \major \tempo "Più calmo" 4 = 108 \mark \default b'2\p^\markup { \italic "dolce" } b'4 | % 17
  c''2 c''4 | % 18
  b'2 b'4 \breathe | % 19
  c''2 c''4 | % 20
  b'2\< b'4 | % 21
  c''2 c''4 | % 22
  c''4\! c''4 c''4 \breathe | % 23
  b'2. | % 24
  \break
  \key d \major \tempo "A tempo" 4 = 120 \mark \default r4 fis'4-.\mf fis'4-. | % 25
  r4 fis'4-. fis'4-. | % 26
  r4 g'4-. g'4-. | % 27
  r4 a'4-. a'4-. | % 28
  r4 g'4-.\< g'4-. | % 29
  r4 g'4-. g'4-. | % 30
  r4 g'4-.\! g'4-. | % 31
  r4 fis'4-.\f fis'4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "050  Parade Ground" subtitle = "Year 1 · March" instrument = \markup { Alto Saxophone } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 2/4 \key c \major \tempo "March" 4 = 116 \mark \default r8 c''8-.\f r8 c''8-. | % 1
  r8 c''8-. r8 c''8-. | % 2
  r8 b'8-. r8 b'8-. | % 3
  r8 b'8-. r8 b'8-. | % 4
  \mark \default r8 g'8-.\mf r8 g'8-. | % 5
  r8 g'8-. r8 g'8-. | % 6
  r8 a'8-. r8 a'8-. | % 7
  r8 g'8-. r8 g'8-. | % 8
  \break
  r8 g'8-. r8 g'8-. | % 9
  r8 g'8-. r8 g'8-. | % 10
  r8 g'8-. r8 g'8-. | % 11
  r8 g'8-. r8 g'8-. | % 12
  \mark \default r8 c''8-.\f r8 c''8-. | % 13
  r8 d''8-. r8 d''8-. | % 14
  r8 d''8-. r8 d''8-. | % 15
  r8 c''8-. r8 c''8-. | % 16
  \break
  r8 c''8-. r8 c''8-. | % 17
  r8 d''8-. r8 d''8-. | % 18
  r8 d''8-. r8 d''8-. | % 19
  r8 c''8-. r8 c''8-. | % 20
  \key f \major \tempo "Trio" 4 = 108 \mark \default r8 f''8-.\p^\markup { \italic "legato" } r8 f''8-. | % 21
  r8 f''8-. r8 f''8-. | % 22
  r8 f''8-. r8 f''8-. | % 23
  r8 e''8-. r8 e''8-. | % 24
  \break
  r8 f''8-. r8 f''8-. | % 25
  r8 d''8-. r8 d''8-. | % 26
  r8 e''8-. r8 e''8-. | % 27
  r8 f''8-. r8 f''8-. | % 28
  \key c \major \tempo "Più mosso" 4 = 126 \mark \default r8 b'8-.\ff^\markup { \italic "grandioso" } r8 b'8-. | % 29
  r8 g'8-. r8 g'8-. | % 30
  r8 g'8-. r8 g'8-. | % 31
  r8 g'8-. r8 g'8-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "075  Blue Lantern" subtitle = "Year 1 · Medium swing" instrument = \markup { Alto Saxophone } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 4/4 \key a \minor \tempo "Medium swing" 4 = 108 \mark \default r4 c''4-.\mf^\markup { \italic "swing eighths" } r4 c''4-. | % 1
  c''4.-- c''8-. r2 | % 2
  r4 a'4-. r4 a'4-. | % 3
  a'4.-- a'8-. r2 | % 4
  r4 a'4-. r4 a'4-. | % 5
  gis'4.-- gis'8-. r2 | % 6
  r4 a'4-. r4 a'4-. | % 7
  b'4.-- b'8-. r2 | % 8
  \break
  \mark \default r4 c''4-. r4 c''4-. | % 9
  c''4.-- c''8-. r2 | % 10
  r4 a'4-. r4 a'4-. | % 11
  a'4.-- a'8-. r2 | % 12
  r4 a'4-. r4 a'4-. | % 13
  gis'4.-- gis'8-. r2 | % 14
  r4 a'4-. r4 a'4-. | % 15
  b'4.-- b'8-. r2 | % 16
  \break
  \key c \major \mark \default r4 g'4-.\mp^\markup { \italic "bridge" } r4 g'4-. | % 17
  r4 a'4-. r4 a'4-. | % 18
  r4 e'4-. r4 e'4-. | % 19
  r4 f'4-. r4 f'4-. | % 20
  r4 f'4-.\< r4 f'4-. | % 21
  r4 f'4-. r4 f'4-. | % 22
  r4 g'4-. r4 g'4-. | % 23
  r4 gis'4-.\! r4 gis'4-. | % 24
  \break
  \key a \minor \mark \default r4 c''4-.\f r4 c''4-. | % 25
  c''4.-- c''8-. r2 | % 26
  r4 a'4-. r4 a'4-. | % 27
  a'4.-- a'8-. r2 | % 28
  r4 a'4-. r4 a'4-. | % 29
  gis'4.-- gis'8-. r2 | % 30
  r4 b'4-.^\markup { \italic "rit." } r4 b'4-. | % 31
  c''4.--\mf c''8-. r2 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Harbor Lights" subtitle = "Year 1 · Jig, hymn and maestoso" instrument = \markup { Alto Saxophone } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 6/8 \key d \minor \tempo "Jig tempo" 4. = 84 \mark \default r8 a'8-.\mf^\markup { \italic "dancing" } a'8-. r8 a'8-. a'8-. | % 1
  r8 a'8-. a'8-. r8 a'8-. a'8-. | % 2
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. | % 3
  r8 a'8-. a'8-. r8 a'8-. a'8-. | % 4
  r8 a'8-. a'8-. r8 a'8-. a'8-. | % 5
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 6
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 7
  r8 f'8-. f'8-. r8 f'8-. f'8-. \breathe | % 8
  \break
  \key f \major \tempo "Lyrical" 4. = 72 \mark \default a'4.\p^\markup { \italic "legato" } a'4. | % 9
  a'4. a'4. | % 10
  bes'4. bes'4. | % 11
  g'4. g'4. \breathe | % 12
  a'4.\< a'4. | % 13
  a'4. a'4. | % 14
  g'4. g'4. | % 15
  a'2.\! | % 16
  \break
  \time 2/2 \key c \major \tempo "Maestoso" 2 = 80 \mark \default r4 g'4-.\f r4 g'4-. | % 17
  r4 a'4-. r4 a'4-. | % 18
  r4 b'4-. r4 b'4-. | % 19
  r4 c''4-. r4 c''4-. | % 20
  r4 c''4-. r4 c''4-. | % 21
  r4 a'4-. r4 a'4-. | % 22
  r4 g'4-. r4 g'4-. | % 23
  r4 g'4-. r4 g'4-. | % 24
  \break
  \time 6/8 \key d \minor \tempo "Più mosso" 4. = 96 \mark \default r8 a'8-. a'8-. r8 a'8-. a'8-. | % 25
  r8 a'8-. a'8-. r8 a'8-. a'8-. | % 26
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. | % 27
  r8 a'8-. a'8-. r8 a'8-. a'8-. | % 28
  r8 a'8-.\< a'8-. r8 a'8-. a'8-. | % 29
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 30
  r8 e'8-.\! e'8-. r8 e'8-. e'8-. | % 31
  r8 f'8-.\ff f'8-. r8 f'8-. f'8-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Crossroads" subtitle = "Year 4 · Odd meters and a key change" instrument = \markup { Alto Saxophone } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 2,2,3 7/8 \key a \minor \tempo "Driving" 4 = 96 \mark \default c''4->\mf^\markup { \italic "2 + 2 + 3" } c''4-> c''4.-> | % 1
  c''4-> c''4-> c''4.-> | % 2
  d''4-> d''4-> d''4.-> | % 3
  c''4-> c''4-> c''4.-> | % 4
  c''4-> c''4-> c''4.-> \breathe | % 5
  d''4-> d''4-> d''4.-> | % 6
  d''4-> d''4-> d''4.-> | % 7
  c''4-> c''4-> c''4.-> | % 8
  \break
  \time 3,2 5/4 \key e \minor \tempo "Lyrical" 4 = 72 \mark \default g'2\p^\markup { \italic "legato" } g'4 g'2 \breathe | % 9
  a'2 a'4 a'2 | % 10
  c''2 c''4 c''2 | % 11
  c''2 c''4 c''2 \breathe | % 12
  b'2\< b'4 b'2 | % 13
  c''2 c''4 c''2 | % 14
  dis''4 dis''4 dis''4 dis''2 \breathe | % 15
  e''1~\! e''4 | % 16
  \break
  \time 2,2,3 7/8 \key a \minor \tempo "Tempo I" 4 = 96 \mark \default c''4->\f c''4-> c''4.-> | % 17
  c''4-> c''4-> c''4.-> | % 18
  d''4-> d''4-> d''4.-> \breathe | % 19
  c''4-> c''4-> c''4.-> | % 20
  c''4-> c''4-> c''4.-> | % 21
  d''4-> d''4-> d''4.-> | % 22
  d''4-> d''4-> d''4.-> | % 23
  c''4-> c''4-> c''4.-> | % 24
  \break
  \time 4/4 \key aes \major \tempo "Maestoso" 4 = 76 \mark \default r4 c''4-. r4 c''4-. | % 25
  r4 des''4-. r4 des''4-. | % 26
  r4 des''4-. r4 des''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 ees''4-.\< r4 ees''4-. | % 29
  r4 des''4-. r4 des''4-. | % 30
  r4 des''4-. r4 des''4-. | % 31
  r4 c''4-.\!\ff r4 c''4-. | % 32
 \bar "|." }
 } }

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

\bookpart { \header { title = "001  First Light" subtitle = "Year 1 · Chorale" instrument = \markup { Baritone Saxophone } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 4/4 \key g \major \tempo "Andante" 4 = 72 \mark \default g'4\mp g'4 g'2 | % 1
  c'4 c'4 c'2 \breathe | % 2
  a'2 d'2 | % 3
  d'4 d'4 d'2 \breathe | % 4
  g'4 g'4 g'2 | % 5
  e'4 e'4 e'2 \breathe | % 6
  a'4 a'4 d'4 d'4 | % 7
  g'1 \breathe | % 8
  \break
  \mark \default g'4\mf g'4 g'4 g'4 | % 9
  c'4 c'4 c'4 c'4 \breathe | % 10
  a'2 d'4 d'4 | % 11
  d'4 d'4 d'2 \breathe | % 12
  g'4 g'4 g'4 g'4 | % 13
  e'4 e'4 e'4 e'4 \breathe | % 14
  a'4 a'4 d'4 d'4 | % 15
  g'1 \breathe | % 16
  \break
  \key e \minor \mark \default e'4\p^\markup { \italic "dolce" } e'4 e'2 | % 17
  c'4 c'4 c'4 c'4 \breathe | % 18
  a'2 a'2 | % 19
  b4 b4 b2 \breathe | % 20
  e'4\< e'4 e'2 | % 21
  g'2 g'2 \breathe | % 22
  c'4 c'4 c'2 | % 23
  d'1\! \breathe | % 24
  \break
  \key g \major \mark \default g'4\f g'4 g'4 g'4 | % 25
  c'4 c'4 c'4 c'4 \breathe | % 26
  a'2 d'4 d'4 | % 27
  d'4 d'4 d'2 \breathe | % 28
  g'2 g'4 g'4 | % 29
  c'2 c'2 \breathe | % 30
  a'4^\markup { \italic "rit." } a'4 d'4 d'4 | % 31
  g'1\mf | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "025  Harvest Waltz" subtitle = "Year 1 · Waltz, folk-song style" instrument = \markup { Baritone Saxophone } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 3/4 \key d \major \tempo "Moderato waltz" 4 = 120 \mark \default d'4--\mf r2 | % 1
  a'4-- r2 | % 2
  a'4-- r2 | % 3
  a'4-- r2 | % 4
  g'4-- r2 | % 5
  b4-- r2 | % 6
  a'4-- r2 | % 7
  a'4-- r2 | % 8
  \break
  \mark \default d'4--\f r2 | % 9
  a'4-- r2 | % 10
  a'4-- r2 | % 11
  a'4-- r2 | % 12
  g'4-- r2 | % 13
  b4-- r2 | % 14
  a'4-- r2 | % 15
  a'4-- r2 | % 16
  \break
  \key g \major \tempo "Più calmo" 4 = 108 \mark \default g'2\p^\markup { \italic "dolce" } g'4 | % 17
  c'2 c'4 | % 18
  g'2 g'4 | % 19
  d'2 \breathe d'4 | % 20
  g'2\< g'4 | % 21
  a'2 a'4 | % 22
  d'4\! d'4 d'4 | % 23
  g'2. \breathe | % 24
  \break
  \key d \major \tempo "A tempo" 4 = 120 \mark \default d'4--\mf r2 | % 25
  a'4-- r2 | % 26
  a'4-- r2 | % 27
  a'4-- r2 | % 28
  g'4--\< r2 | % 29
  b4-- r2 | % 30
  a'4--\! r2 | % 31
  a'4--\f r2 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "050  Parade Ground" subtitle = "Year 1 · March" instrument = \markup { Baritone Saxophone } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 2/4 \key c \major \tempo "March" 4 = 116 \mark \default c'8-.\f r8 g'8-. r8 | % 1
  c'8-. r8 g'8-. r8 | % 2
  g'8-. r8 d'8-. r8 | % 3
  g'8-. r8 d'8-. r8 | % 4
  \mark \default c'8-.\mf r8 g'8-. r8 | % 5
  c'8-. r8 g'8-. r8 | % 6
  f'8-. r8 c'8-. r8 | % 7
  c'8-. r8 g'8-. r8 | % 8
  \break
  g'8-. r8 d'8-. r8 | % 9
  c'8-. r8 g'8-. r8 | % 10
  g'8-. r8 d'8-. r8 | % 11
  c'8-. r8 g'8-. r8 | % 12
  \mark \default a'8-.\f r8 e'8-. r8 | % 13
  d'8-. r8 a'8-. r8 | % 14
  g'8-. r8 d'8-. r8 | % 15
  c'8-. r8 g'8-. r8 | % 16
  \break
  a'8-. r8 e'8-. r8 | % 17
  d'8-. r8 a'8-. r8 | % 18
  g'8-. r8 d'8-. r8 | % 19
  c'8-. r8 g'8-. r8 | % 20
  \key f \major \tempo "Trio" 4 = 108 \mark \default f'8-.\p^\markup { \italic "legato" } r8 c'8-. r8 | % 21
  bes8-. r8 f'8-. r8 | % 22
  f'8-. r8 c'8-. r8 | % 23
  c'8-. r8 g'8-. r8 | % 24
  \break
  f'8-. r8 c'8-. r8 | % 25
  g'8-. r8 d'8-. r8 | % 26
  c'8-. r8 g'8-. r8 | % 27
  f'8-. r8 c'8-. r8 | % 28
  \key c \major \tempo "Più mosso" 4 = 126 \mark \default g'8-.\ff^\markup { \italic "grandioso" } r8 d'8-. r8 | % 29
  c'8-. r8 g'8-. r8 | % 30
  g'8-. r8 d'8-. r8 | % 31
  c'8-. r8 g'8-. r8 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "075  Blue Lantern" subtitle = "Year 1 · Medium swing" instrument = \markup { Baritone Saxophone } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 4/4 \key a \minor \tempo "Medium swing" 4 = 108 \mark \default a'4--\mf^\markup { \italic "swing eighths" } c'4-- e'4-- a'4-- | % 1
  a'4-- e'4-- a'4-- a'4-- | % 2
  d'4-- f'4-- a'4-- e'4-- \breathe | % 3
  a'4-- e'4-- a'4-- a'4-- | % 4
  f'4-- a'4-- c'4-- g'4-- | % 5
  e'4-- b4-- e'4-- f'4-- \breathe | % 6
  a'4-- c'4-- e'4-- a'4-- | % 7
  e'4-- b4-- e'4-- b4-- | % 8
  \break
  \mark \default a'4-- c'4-- e'4-- a'4-- \breathe | % 9
  a'4-- e'4-- a'4-- a'4-- | % 10
  d'4-- f'4-- a'4-- e'4-- | % 11
  a'4-- e'4-- a'4-- a'4-- \breathe | % 12
  f'4-- a'4-- c'4-- g'4-- | % 13
  e'4-- b4-- e'4-- f'4-- | % 14
  a'4-- c'4-- e'4-- a'4-- \breathe | % 15
  e'4-- b4-- e'4-- b4-- | % 16
  \break
  \key c \major \mark \default c'4--\mp^\markup { \italic "bridge" } e'4-- g'4-- d'4-- | % 17
  f'4-- c'4-- f'4-- g'4-- \breathe | % 18
  c'4-- e'4-- g'4-- d'4-- | % 19
  g'4-- d'4-- g'4-- a'4-- | % 20
  d'4--\< f'4-- a'4-- e'4-- \breathe | % 21
  g'4-- d'4-- g'4-- a'4-- | % 22
  c'4-- e'4-- g'4-- d'4-- | % 23
  e'4--\! b4-- e'4-- b4-- \breathe | % 24
  \break
  \key a \minor \mark \default a'4--\f c'4-- e'4-- a'4-- | % 25
  a'4-- e'4-- a'4-- a'4-- | % 26
  d'4-- f'4-- a'4-- e'4-- \breathe | % 27
  a'4-- e'4-- a'4-- a'4-- | % 28
  f'4-- a'4-- c'4-- g'4-- | % 29
  e'4-- b4-- e'4-- f'4-- \breathe | % 30
  e'4--^\markup { \italic "rit." } gis'4-- b4-- f'4-- | % 31
  a'4--\mf e'4-- a'4-- e'4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Harbor Lights" subtitle = "Year 1 · Jig, hymn and maestoso" instrument = \markup { Baritone Saxophone } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 6/8 \key d \minor \tempo "Jig tempo" 4. = 84 \mark \default d'4.--\mf^\markup { \italic "dancing" } a'4.-- | % 1
  d'4.-- a'4.-- | % 2
  g'4.-- d'4.-- | % 3
  d'4.-- a'4.-- | % 4
  a'4.-- e'4.-- \breathe | % 5
  d'4.-- a'4.-- | % 6
  a'4.-- e'4.-- | % 7
  d'4.-- a'4.-- | % 8
  \break
  \key f \major \tempo "Lyrical" 4. = 72 \mark \default f'4.\p^\markup { \italic "legato" } f'4. | % 9
  d'4. d'4. \breathe | % 10
  d'4. d'4. | % 11
  c'4. c'4. | % 12
  f'4.\< f'4. | % 13
  d'4. d'4. \breathe | % 14
  g'4. c'4. | % 15
  f'2.\! | % 16
  \break
  \time 2/2 \key c \major \tempo "Maestoso" 2 = 80 \mark \default c'4-.\f r4 g'4-. r4 | % 17
  f'4-. r4 c'4-. r4 | % 18
  g'4-. r4 d'4-. r4 | % 19
  c'4-. r4 g'4-. r4 | % 20
  c'4-. r4 g'4-. r4 | % 21
  f'4-. r4 c'4-. r4 | % 22
  g'4-. r4 d'4-. r4 | % 23
  c'4-. r4 g'4-. r4 | % 24
  \break
  \time 6/8 \key d \minor \tempo "Più mosso" 4. = 96 \mark \default d'4.-- a'4.-- | % 25
  d'4.-- a'4.-- | % 26
  g'4.-- d'4.-- | % 27
  d'4.-- a'4.-- | % 28
  a'4.--\< e'4.-- \breathe | % 29
  d'4.-- a'4.-- | % 30
  a'4.--\! e'4.-- | % 31
  d'4.--\ff a'4.-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "100  Crossroads" subtitle = "Year 4 · Odd meters and a key change" instrument = \markup { Baritone Saxophone } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
 \score { \new Staff { \clef treble \compressMMRests \time 2,2,3 7/8 \key a \minor \tempo "Driving" 4 = 96 \mark \default a'8->\mf^\markup { \italic "2 + 2 + 3" } a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. | % 1
  a'8-> a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. | % 2
  d''8-> d''8-. d''8-> d''8-. d''8-> d''8-. a'8-. | % 3
  a'8-> a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. | % 4
  f'8-> f'8-. f'8-> f'8-. f'8-> f'8-. c''8-. \breathe | % 5
  e'8-> e'8-. e'8-> e'8-. e'8-> e'8-. b'8-. | % 6
  e'8-> e'8-. e'8-> e'8-. e'8-> e'8-. b'8-. | % 7
  a'8-> a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. | % 8
  \break
  \time 3,2 5/4 \key e \minor \tempo "Lyrical" 4 = 72 \mark \default e''2\p^\markup { \italic "legato" } e''4 e''2 \breathe | % 9
  b''2 b''4 b''2 | % 10
  c''2 c''4 c''2 | % 11
  a'2 a'4 a'2 \breathe | % 12
  e''2\< e''4 e''2 | % 13
  a'2 a'4 a'2 | % 14
  b'4 b'4 b'4 b'2 \breathe | % 15
  e''1~\! e''4 | % 16
  \break
  \time 2,2,3 7/8 \key a \minor \tempo "Tempo I" 4 = 96 \mark \default a'8->\f a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. | % 17
  a'8-> a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. | % 18
  d''8-> d''8-. d''8-> d''8-. d''8-> d''8-. a'8-. \breathe | % 19
  a'8-> a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. | % 20
  f'8-> f'8-. f'8-> f'8-. f'8-> f'8-. c''8-. | % 21
  e'8-> e'8-. e'8-> e'8-. e'8-> e'8-. b'8-. | % 22
  e'8-> e'8-. e'8-> e'8-. e'8-> e'8-. b'8-. | % 23
  a'8-> a'8-. a'8-> a'8-. a'8-> a'8-. e'8-. \breathe | % 24
  \break
  \time 4/4 \key aes \major \tempo "Maestoso" 4 = 76 \mark \default aes'4-. r4 ees'4-. r4 | % 25
  des''4-. r4 aes'4-. r4 | % 26
  ees''4-. r4 bes'4-. r4 | % 27
  aes'4-. r4 ees'4-. r4 | % 28
  aes'4-.\< r4 ees'4-. r4 | % 29
  des''4-. r4 aes'4-. r4 | % 30
  ees''4-. r4 bes'4-. r4 | % 31
  aes''4-.\!\ff r4 ees''4-. r4 | % 32
 \bar "|." }
 } }

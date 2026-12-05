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

\bookpart { \header { title = "No. 1" instrument = \markup { Bassoon 2 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Breathe together and keep every long note full and connected, with a steady half-note pulse. Listen across the band so the chords balance." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default bes,4\mp bes,4 bes,2 | % 1
  ees,4 ees,4 ees,2 \breathe | % 2
  ees,2 f,2 | % 3
  f,4 f,4 f,2 \breathe | % 4
  bes,4 bes,4 bes,2 | % 5
  g,4 g,4 g,2 \breathe | % 6
  ees,4 ees,4 f,4 f,4 | % 7
  bes,1 \breathe | % 8
  \break
  \mark \default bes,4\mf bes,4 bes,4 bes,4 | % 9
  ees,4 ees,4 ees,4 ees,4 \breathe | % 10
  ees,2 f,4 f,4 | % 11
  f,4 f,4 f,2 \breathe | % 12
  bes,4 bes,4 bes,4 bes,4 | % 13
  g,4 g,4 g,4 g,4 \breathe | % 14
  ees,4 ees,4 f,4 f,4 | % 15
  bes,1 \breathe | % 16
  \break
  \key g \minor \mark \default g,4\p^\markup { \italic "dolce" } g,4 g,2 | % 17
  ees,4 ees,4 ees,4 ees,4 \breathe | % 18
  ees,2 ees,2 | % 19
  d,4 d,4 d,2 \breathe | % 20
  g,4\< g,4 g,2 | % 21
  bes,2 bes,2 \breathe | % 22
  ees,4 ees,4 ees,2 | % 23
  f,1\! \breathe | % 24
  \break
  \key bes \major \mark \default bes,4\f bes,4 bes,4 bes,4 | % 25
  ees,4 ees,4 ees,4 ees,4 \breathe | % 26
  ees,2 f,4 f,4 | % 27
  f,4 f,4 f,2 \breathe | % 28
  bes,2 bes,4 bes,4 | % 29
  ees,2 ees,2 \breathe | % 30
  ees,4^\markup { \italic "rit." } ees,4 f,4 f,4 | % 31
  bes,1\mf | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 100" opus = "Lock your eighth notes to the rhythm section and keep the anticipations (the 'and' of 2 and 4) light and short. The last section turns to major, so let it shine." } \new Staff { \clef bass \compressMMRests \time 4/4 \key d \minor \tempo "Latin groove" 4 = 112 \mark \default d,4.--\mf^\markup { \italic "light and bouncy" } a,8-. d,4.-- e,8-. | % 1
  d,4.-- a,8-. d,4-- e,4-- | % 2
  g,4.-- d,8-. g,4.-- a,8-. | % 3
  a,4.-- e,8-. a,4-- bes,4-- \breathe | % 4
  d,4.-- a,8-. d,4.-- e,8-. | % 5
  bes,4.-- f,8-. bes,4-- c4-- | % 6
  g,4.-- d,8-. g,4.-- a,8-. | % 7
  a,4.-- e,8-. a,4-- bes,4-- \breathe | % 8
  \break
  \key f \major \mark \default f,4.--\mp^\markup { \italic "sing" } c,8-. f,4.-- g,8-. | % 9
  bes,4.-- f,8-. bes,4-- c4-- | % 10
  c,4.-- g,8-. c,4.-- d,8-. | % 11
  f,4.-- c,8-. f,4-- g,4-- \breathe | % 12
  d,4.--\< a,8-. d,4.-- e,8-. | % 13
  g,4.-- d,8-. g,4-- a,4-- | % 14
  c4.-- g,8-. c4.-- c8-. | % 15
  f,4.--\! c,8-. f,4-- g,4-- \breathe | % 16
  \break
  \key d \minor \mark \default d,4.--\f a,8-. d,4.-- e,8-. | % 17
  d,4.-- a,8-. d,4-- e,4-- | % 18
  g,4.-- d,8-. g,4.-- a,8-. | % 19
  a,4.-- e,8-. a,4-- bes,4-- \breathe | % 20
  d,4.-- a,8-. d,4.-- e,8-. | % 21
  bes,4.-- f,8-. bes,4-- c4-- | % 22
  g,4.-- d,8-. g,4.-- a,8-. | % 23
  a,4.-- e,8-. a,4-- bes,4-- \breathe | % 24
  \break
  \key d \major \mark \default d,4.--^\markup { \italic "brighter" } a,8-. d,4.-- e,8-. | % 25
  b,4.-- fis,8-. b,4-- cis4-- | % 26
  g,4.-- d,8-. g,4.-- a,8-. | % 27
  a,4.-- e,8-. a,4-- b,4-- \breathe | % 28
  d,4.-- a,8-. d,4.-- e,8-. | % 29
  e,4.-- b,8-. e,4-- fis,4-- | % 30
  a,4.-- e,8-. a,4.-- b,8-. | % 31
  d,4.--\ff a,8-. d,4-- e,4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 1" instrument = \markup { Bassoon 2 — Band Sight-Reading: Book 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Swing the eighth notes, long then short, over a relaxed, steady quarter-note pulse. Phrase the bridge softly and build into the last section." } \new Staff { \clef bass \compressMMRests \time 4/4 \key c \minor \tempo "Medium swing" 4 = 108 \mark \default c,4--\mf^\markup { \italic "swing eighths" } ees,4-- g,4-- d,4-- | % 1
  c,4-- g,4-- c4-- d,4-- | % 2
  f,4-- aes,4-- c,4-- g,4-- | % 3
  c4-- g,4-- c4-- c4-- \breathe | % 4
  aes,4-- c4-- ees,4-- bes,4-- | % 5
  g,4-- d,4-- g,4-- aes,4-- | % 6
  c4-- ees,4-- g,4-- c4-- | % 7
  g,4-- d,4-- g,4-- d,4-- \breathe | % 8
  \break
  \mark \default c,4-- ees,4-- g,4-- d,4-- | % 9
  c,4-- g,4-- c4-- d,4-- | % 10
  f,4-- aes,4-- c,4-- g,4-- | % 11
  c4-- g,4-- c4-- c4-- \breathe | % 12
  aes,4-- c4-- ees,4-- bes,4-- | % 13
  g,4-- d,4-- g,4-- aes,4-- | % 14
  c4-- ees,4-- g,4-- c4-- | % 15
  g,4-- d,4-- g,4-- d,4-- \breathe | % 16
  \break
  \key ees \major \mark \default ees,4--\mp^\markup { \italic "bridge" } g,4-- bes,4-- f,4-- | % 17
  aes,4-- ees,4-- aes,4-- bes,4-- | % 18
  ees,4-- g,4-- bes,4-- f,4-- | % 19
  bes,4-- f,4-- bes,4-- c4-- \breathe | % 20
  f,4--\< aes,4-- c,4-- g,4-- | % 21
  bes,4-- f,4-- bes,4-- c4-- | % 22
  ees,4-- g,4-- bes,4-- f,4-- | % 23
  g,4--\! d,4-- g,4-- d,4-- \breathe | % 24
  \break
  \key c \minor \mark \default c,4--\f ees,4-- g,4-- d,4-- | % 25
  c,4-- g,4-- c4-- d,4-- | % 26
  f,4-- aes,4-- c,4-- g,4-- | % 27
  c4-- g,4-- c4-- c4-- \breathe | % 28
  aes,4-- c4-- ees,4-- bes,4-- | % 29
  g,4-- d,4-- g,4-- aes,4-- | % 30
  g,4--^\markup { \italic "rit." } b,4-- d,4-- aes,4-- | % 31
  c4--\mf g,4-- c4-- g,4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 100" opus = "Count 7/8 as 2+2+3 and 5/4 as 3+2, keeping the eighth note constant. Read the new key signature at the finale before you play it." } \new Staff { \clef bass \compressMMRests \time 2,2,3 7/8 \key c \minor \tempo "Driving" 4 = 96 \mark \default c8->\mf^\markup { \italic "2 + 2 + 3" } c8-. c8-> c8-. c8-> c8-. g,8-. | % 1
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 2
  f8-> f8-. f8-> f8-. f8-> f8-. c8-. | % 3
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 4
  aes,8-> aes,8-. aes,8-> aes,8-. aes,8-> aes,8-. ees8-. \breathe | % 5
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 6
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 7
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 8
  \break
  \time 3,2 5/4 \key g \minor \tempo "Lyrical" 4 = 72 \mark \default g,2\p^\markup { \italic "legato" } g,4 g,2 \breathe | % 9
  d2 d4 d2 | % 10
  ees,2 ees,4 ees,2 | % 11
  c,2 c,4 c,2 \breathe | % 12
  g,2\< g,4 g,2 | % 13
  c,2 c,4 c,2 | % 14
  d,4 d,4 d,4 d,2 \breathe | % 15
  g,1~\! g,4 | % 16
  \break
  \time 2,2,3 7/8 \key c \minor \tempo "Tempo I" 4 = 96 \mark \default c8->\f c8-. c8-> c8-. c8-> c8-. g,8-. | % 17
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 18
  f8-> f8-. f8-> f8-. f8-> f8-. c8-. \breathe | % 19
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 20
  aes,8-> aes,8-. aes,8-> aes,8-. aes,8-> aes,8-. ees8-. | % 21
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 22
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 23
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. \breathe | % 24
  \break
  \time 4/4 \key b \major \tempo "Maestoso" 4 = 76 \mark \default b,4-. r4 fis,4-. r4 | % 25
  e4-. r4 b,4-. r4 | % 26
  fis4-. r4 cis4-. r4 | % 27
  b,4-. r4 fis,4-. r4 | % 28
  b,4-.\< r4 fis,4-. r4 | % 29
  e4-. r4 b,4-. r4 | % 30
  fis4-. r4 cis4-. r4 | % 31
  b4-.\!\ff r4 fis4-. r4 | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 50" instrument = \markup { Bassoon 2 — Band Sight-Reading: Book 2 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4. Play the accents sharply, make the chorus bigger than the verse, and let the key change lift the whole band." } \new Staff { \clef bass \compressMMRests \time 4/4 \key e \minor \tempo "Driving rock" 4 = 126 \mark \default e,8->\mf^\markup { \italic "straight eighths" } e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 1
  c,8-> c,8-. c,8-. c8-. c,8-> g,8-. c,8-. d,8-. | % 2
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 3
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 4
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. \breathe | % 5
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. d8-. | % 6
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 7
  b,8-> b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. c8-. | % 8
  \break
  \key g \major \mark \default g,8->\f^\markup { \italic "chorus: open up" } g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 9
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. \breathe | % 10
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 11
  c,8-> c,8-. c,8-. c8-. c,8-> g,8-. c,8-. d,8-. | % 12
  g,8->\< g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 13
  d8-> d8-. d8-. d8-. d8-> a,8-. d8-. d8-. | % 14
  c8-> c8-. c8-. c8-. c8-> c8-. g,8-. d8-. \breathe | % 15
  d,8->\! d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 16
  \break
  \key e \minor \mark \default e,8->\mp e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 17
  c,8-> c,8-. c,8-. c8-. c,8-> g,8-. c,8-. d,8-. | % 18
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 19
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. \breathe | % 20
  e,8->\< e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 21
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. d8-. | % 22
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 23
  e,8->\! e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 24
  \break
  \key a \major \mark \default a,8->\ff^\markup { \italic "key change: lift" } a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. \breathe | % 25
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 26
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. gis,8-. | % 27
  d,8-> d,8-. d,8-. d8-. d,8-> a,8-. d,8-. e,8-. | % 28
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 29
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. \breathe | % 30
  d8-> d8-. d8-. d8-. d8-> d8-. a,8-. d8-. | % 31
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. | % 32
 \bar "|." }
 } }

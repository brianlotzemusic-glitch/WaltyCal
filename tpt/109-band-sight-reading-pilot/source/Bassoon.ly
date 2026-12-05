\version "2.24.3"
#(set-global-staff-size 16)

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

\bookpart { \header { title = "No. 1" instrument = \markup { Bassoon — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Breathe together and keep every long note full and connected, with a steady half-note pulse. Listen across the band so the chords balance." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 72 \mark \default bes4\mp bes4 bes2 | % 1
  ees4 ees4 ees2 \breathe | % 2
  c'2 f2 | % 3
  f4 f4 f2 \breathe | % 4
  bes4 bes4 bes2 | % 5
  g4 g4 g2 \breathe | % 6
  c'4 c'4 f4 f4 | % 7
  bes1 \breathe | % 8
  \break
  \mark \default bes4\mf bes4 bes4 bes4 | % 9
  ees4 ees4 ees4 ees4 \breathe | % 10
  c'2 f4 f4 | % 11
  f4 f4 f2 \breathe | % 12
  bes4 bes4 bes4 bes4 | % 13
  g4 g4 g4 g4 \breathe | % 14
  c'4 c'4 f4 f4 | % 15
  bes1 \breathe | % 16
  \break
  \key g \minor \mark \default g4\p^\markup { \italic "dolce" } g4 g2 | % 17
  ees4 ees4 ees4 ees4 \breathe | % 18
  c'2 c'2 | % 19
  d4 d4 d2 \breathe | % 20
  g4\< g4 g2 | % 21
  bes2 bes2 \breathe | % 22
  ees4 ees4 ees2 | % 23
  f1\! \breathe | % 24
  \break
  \key bes \major \mark \default bes4\f bes4 bes4 bes4 | % 25
  ees4 ees4 ees4 ees4 \breathe | % 26
  c'2 f4 f4 | % 27
  f4 f4 f2 \breathe | % 28
  bes2 bes4 bes4 | % 29
  ees2 ees2 \breathe | % 30
  c'4^\markup { \italic "rit." } c'4 f4 f4 | % 31
  bes1\mf | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 25" opus = "Feel one beat to the bar: a gentle 'one', then two light pulses. Sing the slower middle section softly, then return to the first tempo." } \new Staff { \clef bass \compressMMRests \time 3/4 \key f \major \tempo "Moderato waltz" 4 = 120 \mark \default f,4--\mf r2 | % 1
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
  \key bes \major \tempo "Più calmo" 4 = 108 \mark \default bes2\p^\markup { \italic "dolce" } bes4 | % 17
  ees2 ees4 | % 18
  bes2 bes4 | % 19
  f2 \breathe f4 | % 20
  bes2\< bes4 | % 21
  c'2 c'4 | % 22
  f4\! f4 f4 | % 23
  bes2. \breathe | % 24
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

\bookpart { \header { title = "No. 50" instrument = \markup { Bassoon — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 50" opus = "Play the eighths short and the accents strong, and keep the march tempo steady. Make the trio smooth and legato, then drive into the finish." } \new Staff { \clef bass \compressMMRests \time 2/4 \key ees \major \tempo "March" 4 = 116 \mark \default ees8-.\f r8 bes8-. r8 | % 1
  ees8-. r8 bes8-. r8 | % 2
  bes8-. r8 f8-. r8 | % 3
  bes8-. r8 f8-. r8 | % 4
  \mark \default ees8-.\mf r8 bes8-. r8 | % 5
  ees8-. r8 bes8-. r8 | % 6
  aes8-. r8 ees8-. r8 | % 7
  ees8-. r8 bes8-. r8 | % 8
  \break
  bes8-. r8 f8-. r8 | % 9
  ees8-. r8 bes8-. r8 | % 10
  bes8-. r8 f8-. r8 | % 11
  ees8-. r8 bes8-. r8 | % 12
  \mark \default c8-.\f r8 g,8-. r8 | % 13
  f,8-. r8 c8-. r8 | % 14
  bes,8-. r8 f,8-. r8 | % 15
  ees,8-. r8 bes,8-. r8 | % 16
  \break
  c8-. r8 g,8-. r8 | % 17
  f,8-. r8 c8-. r8 | % 18
  bes,8-. r8 f,8-. r8 | % 19
  ees,8-. r8 bes,8-. r8 | % 20
  \key aes \major \tempo "Trio" 4 = 108 \mark \default aes8-.\p^\markup { \italic "legato" } r8 ees8-. r8 | % 21
  des8-. r8 aes8-. r8 | % 22
  aes8-. r8 ees8-. r8 | % 23
  ees8-. r8 bes8-. r8 | % 24
  \break
  aes8-. r8 ees8-. r8 | % 25
  bes8-. r8 f8-. r8 | % 26
  ees8-. r8 bes8-. r8 | % 27
  aes8-. r8 ees8-. r8 | % 28
  \key ees \major \tempo "Più mosso" 4 = 126 \mark \default bes8-.\ff^\markup { \italic "grandioso" } r8 f8-. r8 | % 29
  ees8-. r8 bes8-. r8 | % 30
  bes8-. r8 f8-. r8 | % 31
  ees8-. r8 bes8-. r8 | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 75" opus = "Swing the eighth notes, long then short, over a relaxed, steady quarter-note pulse. Phrase the bridge softly and build into the last section." } \new Staff { \clef bass \compressMMRests \time 4/4 \key c \minor \tempo "Medium swing" 4 = 108 \mark \default c4--\mf^\markup { \italic "swing eighths" } ees,4-- g,4-- c4-- | % 1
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
  \key ees \major \mark \default ees4--\mp^\markup { \italic "bridge" } g4-- bes4-- f4-- | % 17
  aes4-- ees4-- aes4-- bes4-- \breathe | % 18
  ees4-- g4-- bes4-- f4-- | % 19
  bes4-- f4-- bes4-- c'4-- | % 20
  f4--\< aes4-- c'4-- g4-- \breathe | % 21
  bes4-- f4-- bes4-- c'4-- | % 22
  ees4-- g4-- bes4-- f4-- | % 23
  g4--\! d4-- g4-- d4-- \breathe | % 24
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

\bookpart { \header { title = "No. 100" instrument = \markup { Bassoon — Year 1 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "The tempo and key change at nearly every rehearsal letter, so read each key signature and tempo mark before you play and keep the beat steady through every change." } \new Staff { \clef bass \compressMMRests \time 6/8 \key f \minor \tempo "Jig tempo" 4. = 84 \mark \default f,4.--\mf^\markup { \italic "dancing" } c4.-- | % 1
  f,4.-- c4.-- | % 2
  bes,4.-- f,4.-- | % 3
  f,4.-- c4.-- | % 4
  c4.-- g,4.-- \breathe | % 5
  f,4.-- c4.-- | % 6
  c4.-- g,4.-- | % 7
  f,4.-- c4.-- | % 8
  \break
  \key aes \major \tempo "Lyrical" 4. = 72 \mark \default aes4.\p^\markup { \italic "legato" } aes4. | % 9
  f4. f4. \breathe | % 10
  f4. f4. | % 11
  ees4. ees4. | % 12
  aes4.\< aes4. | % 13
  f4. f4. \breathe | % 14
  bes4. ees4. | % 15
  aes2.\! | % 16
  \break
  \time 2/2 \key ees \major \tempo "Maestoso" 2 = 80 \mark \default ees4-.\f r4 bes4-. r4 | % 17
  aes4-. r4 ees4-. r4 | % 18
  bes4-. r4 f4-. r4 | % 19
  ees4-. r4 bes4-. r4 | % 20
  ees4-. r4 bes4-. r4 | % 21
  aes4-. r4 ees4-. r4 | % 22
  bes4-. r4 f4-. r4 | % 23
  ees4-. r4 bes4-. r4 | % 24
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

\bookpart { \header { title = "No. 60" instrument = \markup { Bassoon — Year 2 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 60" opus = "Lock your eighth notes to the rhythm section and keep the anticipations (the 'and' of 2 and 4) light and short. The last section turns to major, so let it shine." } \new Staff { \clef bass \compressMMRests \time 4/4 \key d \minor \tempo "Latin groove" 4 = 112 \mark \default d4.--\mf^\markup { \italic "light and bouncy" } a8-. d4.-- e8-. | % 1
  d4.-- a8-. d4-- e4-- | % 2
  g4.-- d8-. g4.-- a8-. | % 3
  a4.-- e8-. a4-- bes4-- \breathe | % 4
  d4.-- a8-. d4.-- e8-. | % 5
  bes4.-- f8-. bes4-- c'4-- | % 6
  g4.-- d8-. g4.-- a8-. | % 7
  a4.-- e8-. a4-- bes4-- \breathe | % 8
  \break
  \key f \major \mark \default f4.--\mp^\markup { \italic "sing" } c8-. f4.-- g8-. | % 9
  bes4.-- f8-. bes4-- c'4-- | % 10
  c4.-- g8-. c4.-- d8-. | % 11
  f4.-- c8-. f4-- g4-- \breathe | % 12
  d4.--\< a8-. d4.-- e8-. | % 13
  g4.-- d8-. g4-- a4-- | % 14
  c'4.-- g8-. c'4.-- c'8-. | % 15
  f4.--\! c8-. f4-- g4-- \breathe | % 16
  \break
  \key d \minor \mark \default d4.--\f a8-. d4.-- e8-. | % 17
  d4.-- a8-. d4-- e4-- | % 18
  g4.-- d8-. g4.-- a8-. | % 19
  a4.-- e8-. a4-- bes4-- \breathe | % 20
  d4.-- a8-. d4.-- e8-. | % 21
  bes4.-- f8-. bes4-- c'4-- | % 22
  g4.-- d8-. g4.-- a8-. | % 23
  a4.-- e8-. a4-- bes4-- \breathe | % 24
  \break
  \key d \major \mark \default d4.--^\markup { \italic "brighter" } a8-. d4.-- e8-. | % 25
  b4.-- fis8-. b4-- cis'4-- | % 26
  g4.-- d8-. g4.-- a8-. | % 27
  a4.-- e8-. a4-- b4-- \breathe | % 28
  d4.-- a8-. d4.-- e8-. | % 29
  e4.-- b8-. e4-- fis4-- | % 30
  a4.-- e8-. a4.-- b8-. | % 31
  d4.--\ff a8-. d4-- e4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 80" instrument = \markup { Bassoon — Year 3 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 80" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4. Play the accents sharply, make the chorus bigger than the verse, and let the key change lift the whole band." } \new Staff { \clef bass \compressMMRests \time 4/4 \key e \minor \tempo "Driving rock" 4 = 126 \mark \default e8->\mf^\markup { \italic "straight eighths" } e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 1
  c8-> c8-. c8-. c'8-. c8-> g8-. c8-. d8-. | % 2
  g8-> g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 3
  d8-> d8-. d8-. d'8-. d8-> a8-. d8-. e8-. | % 4
  e8-> e8-. e8-. e8-. e8-> e8-. b8-. fis8-. \breathe | % 5
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. d'8-. | % 6
  a8-> a8-. a8-. a8-. a8-> a8-. e8-. b8-. | % 7
  b8-> b8-. b8-. b8-. b8-> fis8-. b8-. c'8-. | % 8
  \break
  \key g \major \mark \default g8->\f^\markup { \italic "chorus: open up" } g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 9
  d8-> d8-. d8-. d'8-. d8-> a8-. d8-. e8-. \breathe | % 10
  e8-> e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 11
  c8-> c8-. c8-. c'8-. c8-> g8-. c8-. d8-. | % 12
  g8->\< g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 13
  d'8-> d'8-. d'8-. d'8-. d'8-> a8-. d'8-. d'8-. | % 14
  c'8-> c'8-. c'8-. c'8-. c'8-> c'8-. g8-. d'8-. \breathe | % 15
  d8->\! d8-. d8-. d'8-. d8-> a8-. d8-. e8-. | % 16
  \break
  \key e \minor \mark \default e8->\mp e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 17
  c8-> c8-. c8-. c'8-. c8-> g8-. c8-. d8-. | % 18
  g8-> g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 19
  d8-> d8-. d8-. d'8-. d8-> a8-. d8-. e8-. \breathe | % 20
  e8->\< e8-. e8-. e8-. e8-> e8-. b8-. fis8-. | % 21
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. d'8-. | % 22
  a8-> a8-. a8-. a8-. a8-> a8-. e8-. b8-. | % 23
  e8->\! e8-. e8-. e8-. e8-> b8-. e8-. fis8-. | % 24
  \break
  \key a \major \mark \default a8->\ff^\markup { \italic "key change: lift" } a8-. a8-. a8-. a8-> a8-. e8-. b8-. \breathe | % 25
  e8-> e8-. e8-. e8-. e8-> b8-. e8-. fis8-. | % 26
  fis8-> fis8-. fis8-. fis8-. fis8-> fis8-. cis8-. gis8-. | % 27
  d8-> d8-. d8-. d'8-. d8-> a8-. d8-. e8-. | % 28
  a8-> a8-. a8-. a8-. a8-> a8-. e8-. b8-. | % 29
  e8-> e8-. e8-. e8-. e8-> b8-. e8-. fis8-. \breathe | % 30
  d'8-> d'8-. d'8-. d'8-. d'8-> d'8-. a8-. d'8-. | % 31
  e8-> e8-. e8-. e8-. e8-> b8-. e8-. fis8-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 100" instrument = \markup { Bassoon — Year 4 } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 100" opus = "Count 7/8 as 2+2+3 and 5/4 as 3+2, keeping the eighth note constant. Read the new key signature at the finale before you play it." } \new Staff { \clef bass \compressMMRests \time 2,2,3 7/8 \key c \minor \tempo "Driving" 4 = 96 \mark \default c8->\mf^\markup { \italic "2 + 2 + 3" } c8-. c8-> c8-. c8-> c8-. g,8-. | % 1
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 2
  f8-> f8-. f8-> f8-. f8-> f8-. c8-. | % 3
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 4
  aes,8-> aes,8-. aes,8-> aes,8-. aes,8-> aes,8-. ees8-. \breathe | % 5
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 6
  g,8-> g,8-. g,8-> g,8-. g,8-> g,8-. d8-. | % 7
  c8-> c8-. c8-> c8-. c8-> c8-. g,8-. | % 8
  \break
  \time 3,2 5/4 \key g \minor \tempo "Lyrical" 4 = 72 \mark \default g2\p^\markup { \italic "legato" } g4 g2 \breathe | % 9
  d'2 d'4 d'2 | % 10
  ees2 ees4 ees2 | % 11
  c2 c4 c2 \breathe | % 12
  g2\< g4 g2 | % 13
  c2 c4 c2 | % 14
  d4 d4 d4 d2 \breathe | % 15
  g1~\! g4 | % 16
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

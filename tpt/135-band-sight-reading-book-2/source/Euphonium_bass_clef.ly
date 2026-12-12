\version "2.24.3"
#(set-global-staff-size 14.5)

\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.55\in right-margin = 0.55\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 0 ragged-right = ##f ragged-bottom = ##t ragged-last-bottom = ##t page-breaking = #ly:minimal-breaking
  system-system-spacing = #'((basic-distance . 16) (minimum-distance . 11) (padding . 3) (stretchability . 3))
  score-system-spacing = #'((basic-distance . 12) (minimum-distance . 9) (padding . 2) (stretchability . 0))
  markup-system-spacing = #'((basic-distance . 6) (minimum-distance . 4) (padding . 1) (stretchability . 0))
  score-markup-spacing = #'((basic-distance . 9) (minimum-distance . 6) (padding . 1) (stretchability . 0))
  scoreTitleMarkup = \markup { \column { \vspace #1.6
       \line {
         \vcenter \override #'(font-name . "TeX Gyre Schola Bold") \fontsize #10 \fromproperty #'header:number
         \hspace #1.4 \vcenter \with-color #(x11-color 'grey55) \override #'(thickness . 1.6) \draw-line #'(0 . 5.2) \hspace #1.6
         \vcenter \column {
           \with-color #(x11-color 'grey35) \fontsize #-1 \bold "FOCUS"
           \vspace #0.2
           \override #'(line-width . 112) \fontsize #-0.5 \wordwrap-field #'header:opus } }
       \vspace #0.5 \with-color #(x11-color 'grey70) \draw-hline \vspace #0.4 } }
  bookTitleMarkup = ##f
  oddHeaderMarkup = \markup { \fill-line { \bold \fromproperty #'header:instrument \fromproperty #'page:page-number-string } }
  evenHeaderMarkup = \markup { \fill-line { \bold \fromproperty #'header:instrument \fromproperty #'page:page-number-string } }
  oddFooterMarkup = \markup { \fill-line { \fontsize #-3 \fromproperty #'header:footer } }
  evenFooterMarkup = \markup { \fill-line { \fontsize #-3 \fromproperty #'header:footer } } }
\layout { \context { \Score \override BarNumber.break-visibility = #end-of-line-invisible barNumberVisibility = #all-bar-numbers-visible
    \override BarNumber.font-size = #-3 \override BarNumber.padding = #1.4 \override RehearsalMark.stencil = #(make-stencil-boxer 0.1 0.8 ly:text-interface::print)
    \override RehearsalMark.font-size = #1 \override MultiMeasureRest.expand-limit = #2 \override MetronomeMark.padding = #1.8 \override MetronomeMark.outside-staff-padding = #1.2
    \override RehearsalMark.padding = #2.0 \override RehearsalMark.outside-staff-padding = #1.4 \override TextScript.padding = #1.4 \override TextScript.outside-staff-padding = #1.0
    \override Script.padding = #0.9
    \override StaffGrouper.staff-staff-spacing.basic-distance = #7 \override StaffGrouper.staff-staff-spacing.minimum-distance = #5 \override StaffGrouper.staff-staff-spacing.padding = #0.5 }
  \context { \Voice \override DynamicLineSpanner.staff-padding = #3.2 \override DynamicLineSpanner.outside-staff-padding = #1.0 }
  \context { \Staff \override TimeSignature.break-align-anchor-alignment = #CENTER } }

\header { tagline = ##f }

\bookpart {  \header { title = "No. 1" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \major \tempo "Easy swing" 4 = 126 \mark \default r4 a4-.\mf r4 a4-. | % 1
  fis4.-- fis8-. r2 | % 2
  r4 fis4-. r4 fis4-. | % 3
  e4.-- e8-. r2 | % 4
  r4 fis4-. r4 fis4-. | % 5
  fis4.-- fis8-. r2 | % 6
  r4 e4-. r4 e4-. | % 7
  e4.-- e8-. r2 | % 8
  \break
  \key d \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key a \major \mark \default e2--\f e2-- | % 17
  e1-- | % 18
  a2-- a4 a4 | % 19
  a4 a4 fis2-- \breathe | % 20
  e1--\< | % 21
  e2-- gis4 e4 | % 22
  a4 a4 fis2-- | % 23
  gis2--\! gis4 gis4 \breathe | % 24
  \break
  \mark \default a4\mf a4 a4 a4 | % 25
  a4 a4 a2-- | % 26
  gis2-- gis4 gis4 | % 27
  gis4 gis4 gis4 gis4 \breathe | % 28
  a1--\> | % 29
  fis2-- fis4 fis4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \major \tempo "Tempo di valse" 4 = 114 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default e4\mf e4 e4 | % 9
  g4 g4 g4 | % 10
  a4 a4 a4 | % 11
  f4 f4 f4 | % 12
  e4\< e4 e4 \breathe | % 13
  f4 f4 f4 | % 14
  g4 g4 g4 | % 15
  g4\! g4 g4 | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default e4\f e4 e4 | % 17
  a4 a4 a4 \breathe | % 18
  g4 g4 g4 | % 19
  e4 e4 g4 | % 20
  a4\< a4 a4 | % 21
  f4 f4 f4 | % 22
  f4 f4 a4 | % 23
  g4\! g4 g4 \breathe | % 24
  \break
  \mark \default e4\mf e4 e4 | % 25
  e4 e4 e4 | % 26
  f4 f4 f4 | % 27
  a4 a4 a4 | % 28
  f4\> f4 f4 | % 29
  a4 a4 a4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g4 | % 31
  e4\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default f2.--\mp | % 9
  g2.-- | % 10
  g2.-- \breathe | % 11
  f2.-- | % 12
  f2.--\< | % 13
  g2.-- \breathe | % 14
  e2.-- | % 15
  e2.--\! | % 16
  \break
  \mark \default f2.\mf \breathe | % 17
  g4 bes8 a4 g8 | % 18
  g4 bes4 a4 | % 19
  a4 g4. bes8 \breathe | % 20
  bes4\< a2 | % 21
  bes4 g4. a8 | % 22
  a8. bes16 cis'4 bes4 \breathe | % 23
  a8\! cis'8 d'4 d'4 | % 24
  \break
  \mark \default d2\f c4 | % 25
  d2. \breathe | % 26
  c2 a,4 | % 27
  a,2 c4 | % 28
  d2.\> \breathe | % 29
  d4 c4 d4 | % 30
  e2^\markup { \italic "rit." } d4 | % 31
  d2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \major \tempo "Allegro maestoso" 2 = 52 \mark \default d4\f d4 d4 d4 | % 1
  d2 d2 | % 2
  d4 d4 d2 | % 3
  d2 \breathe d2 | % 4
  e2. e4 | % 5
  e2 e2 | % 6
  e4. e4 e4. \breathe | % 7
  fis1 | % 8
  \break
  \key a \major \mark \default e4\mp e4 e4 a4 | % 9
  a1-- | % 10
  fis2-- \breathe fis4 fis4 | % 11
  gis4 gis4 gis2-- | % 12
  a2--\< a4 a4 | % 13
  a2-- a4 a4 \breathe | % 14
  a4 a4 a2-- | % 15
  a2--\! a4 a4 | % 16
  \break
  \key d \major \tempo "Più mosso" 2 = 56 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default a2--\ff fis2-- | % 25
  a1-- | % 26
  e2-- a4 a4 | % 27
  fis4 fis4 fis2-- \breathe | % 28
  g1--\> | % 29
  e2-- e4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \minor \tempo "Allegretto" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default d4.\mp cis8-. b,2 | % 9
  b,8-. g,16-. e,16-. fis,4-. g,2 | % 10
  g,2 b,8-. b,8-. a,4-. \breathe | % 11
  ais,4-. b,8.-. d16-. e2 | % 12
  fis,4.\< a,8-. a,4-. g,4-. | % 13
  g,4-. a,8-. g,16-. a,16-. g,2 \breathe | % 14
  g,2 fis,2 | % 15
  fis,8-.\! g,16-. b,16-. cis4-. d2 | % 16
  \break
  \mark \default d4.\mf cis8-. b,2 \breathe | % 17
  b,8-. g,16-. e,16-. fis,4-. g,2 | % 18
  g,2 b,8-. b,8-. a,4-. | % 19
  ais,4-. b,8.-. d16-. e2 \breathe | % 20
  fis,4.\< a,8-. a,4-. g,4-. | % 21
  g,4-. a,8-. g,16-. a,16-. g,2 | % 22
  g,2 fis,2 \breathe | % 23
  fis,8-.\! g,16-. b,16-. cis4-. d2 | % 24
  \break
  \mark \default d4.\f cis8-. b,2 | % 25
  b,8-. g,16-. e,16-. fis,4-. g,2 \breathe | % 26
  g,2 b,8-. b,8-. a,4-. | % 27
  ais,4-. b,8.-. d16-. e2 | % 28
  d8.-.\> fis16-. fis4-. e2 \breathe | % 29
  e8-. e8-. g8-. e8-. d2 | % 30
  cis8.-.^\markup { \italic "rit." } ais,16-. cis4-. b,2 | % 31
  b,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Latin groove" 4 = 106 \mark \default r8 a8-.\mf r8 a8-. r8 a8-. r8 a8-. | % 1
  r8 g8-. r8 g8-. r4 g4-. | % 2
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 3
  r8 a8-. r8 a8-. r4 a4-. | % 4
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 5
  r8 bes8-. r8 bes8-. r4 bes4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 a8-. r8 a8-. r4 a4-. | % 8
  \break
  \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default a2-- a2-- | % 17
  bes1-- | % 18
  g2-- g4 g4 | % 19
  e4 e4 e2-- \breathe | % 20
  a1--\< | % 21
  bes2-- bes4 bes4 | % 22
  bes4 bes4 bes2-- | % 23
  e2--\! e4 e4 \breathe | % 24
  \break
  \mark \default a2--\f a2-- | % 25
  bes1-- | % 26
  g2-- e4 g4 | % 27
  a4 a4 a2-- \breathe | % 28
  bes1--\> | % 29
  g2-- g4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \major \tempo "Rock" 4 = 118 \mark \default r4 d4->\mf r4 d4-> | % 1
  r4 d4-> r4 d4-> | % 2
  r4 d4-> r4 d4-> | % 3
  r4 d4-> r4 d8-> d8-> | % 4
  r4 d4-> r4 d4-> | % 5
  r4 d4-> r4 d4-> | % 6
  r4 d4-> r4 d4-> | % 7
  r4 b,4-> r4 b,8-> b,8-> | % 8
  \break
  \key c \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key g \major \mark \default a2--\f fis2-- | % 17
  a4 a4 fis2-- | % 18
  g2-- g4 g4 | % 19
  e4 e4 e4 g4 \breathe | % 20
  g1--\< | % 21
  g4 g4 g4 e4 | % 22
  e4 e4 e2-- | % 23
  fis2--\! fis4 fis4 \breathe | % 24
  \break
  \mark \default g2--\ff g2-- | % 25
  a1-- | % 26
  a2-- a4 a4 | % 27
  fis4 fis4 fis2-- \breathe | % 28
  g1--\> | % 29
  a2-- e4 e4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Moderato" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 e4-.\mp r4 e4-. | % 9
  r4 e4-. r4 e4-. | % 10
  r4 d4-. r4 d4-. | % 11
  r4 d4-. r4 d4-. | % 12
  r4 e4-.\< r4 e4-. | % 13
  r4 e4-. r4 e4-. | % 14
  r4 fis4-. r4 fis4-. | % 15
  r4 fis4-.\! r4 fis4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default e,4.\mf e,8 e,4 fis,4 | % 17
  a,8 c8 a,8 b,8 a,2 \breathe | % 18
  a,4 b,4 g,4 b,8 a,8 | % 19
  g,8 g,16 b,16 a,4 c2 | % 20
  c4\< a,8 c16 a,16 g,2 \breathe | % 21
  a,8 b,8 a,8 b,8 a,2 | % 22
  b,8 dis8 c8 e8 dis2 | % 23
  dis4\! c8 dis4 e4. \breathe | % 24
  \break
  \mark \default g,4\f fis,4 fis,4 g,4 | % 25
  a,2 c4 b,4 | % 26
  a,4 c4 b,2 \breathe | % 27
  b,2 c2 | % 28
  c4\> b,4 c2 | % 29
  c2 \breathe d4 fis4 | % 30
  fis2^\markup { \italic "rit." } e4 e4 | % 31
  e1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \minor \tempo "Moderato" 4 = 84 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default e,16-.\mp g,16-. b,8-. g,4-. f,2 | % 9
  f,2 g,4-. b,4-. | % 10
  b,2. \breathe a,4-. | % 11
  b,2 d8-. b,8-. c4-. | % 12
  c4.\< d8-. b,2 | % 13
  a,4-. c4-. e4. d8-. \breathe | % 14
  d2 c4-. a,4-. | % 15
  b,4-.\! gis,4-. a,8-. c16-. a,16-. f,4-. | % 16
  \break
  \mark \default e,16-.\mf g,16-. b,8-. g,4-. f,2 \breathe | % 17
  f,2 g,4-. b,4-. | % 18
  b,2. a,4-. | % 19
  b,2 d8-. b,8-. c4-. \breathe | % 20
  c4.\< d8-. b,2 | % 21
  a,4-. c4-. e4. d8-. | % 22
  d2 c4-. a,4-. \breathe | % 23
  b,4-.\! gis,4-. a,8-. c16-. a,16-. f,4-. | % 24
  \break
  \mark \default e,16-.\f g,16-. b,8-. g,4-. f,2 | % 25
  f,2 g,4-. b,4-. \breathe | % 26
  b,2. a,4-. | % 27
  b,2 d8-. b,8-. c4-. | % 28
  c4-.\> a,4-. c8.-. d16-. e4-. \breathe | % 29
  d16-. f16-. g8-. f4-. e2 | % 30
  e4.^\markup { \italic "rit." } c8-. a,2 | % 31
  a,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Allegro moderato" 4 = 106 \mark \default a4--\mf a2-- a4-- | % 1
  b4-- b2-- b4-- | % 2
  b4-- b2-- b4-- | % 3
  a4-- a2-- \breathe a4-- | % 4
  a4-- a2-- a4-- | % 5
  a4-- a2-- a4-- | % 6
  a4-- a2-- a4-- | % 7
  fis4-- fis2-- \breathe fis4-- | % 8
  \break
  \key a \major \mark \default e2--\mp e2-- | % 9
  fis1-- | % 10
  fis2-- fis4 fis4 | % 11
  gis4 gis4 gis4 gis4 \breathe | % 12
  gis1--\< | % 13
  a4 a4 a4 a4 | % 14
  a4 a4 a2-- | % 15
  a2--\! \breathe a4 a4 | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 114 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default a2--\f a2-- | % 25
  fis1-- | % 26
  g2-- g4 g4 | % 27
  a4 a4 a2-- \breathe | % 28
  g1--\> | % 29
  e2-- g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key fis \minor \tempo "Moderato" 2 = 48 \mark \default a2\f a4 a4 | % 1
  fis4 fis4 fis2 | % 2
  gis4 gis4 gis2 \breathe | % 3
  gis2 gis2 | % 4
  a2 a2 | % 5
  gis2 gis2 \breathe | % 6
  gis2. gis4 | % 7
  a1 | % 8
  \break
  \key a \major \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key fis \minor \mark \default a4 a4 a4 fis4 | % 17
  fis4 fis4 fis2-- | % 18
  e2-- gis4 gis4 \breathe | % 19
  a4 a4 a4 a4 | % 20
  fis2--\< a4 a4 | % 21
  fis4 fis4 fis4 fis4 \breathe | % 22
  fis4 fis4 fis2-- | % 23
  eis2--\! eis4 eis4 | % 24
  \break
  \mark \default a2--\ff fis2-- \breathe | % 25
  fis1-- | % 26
  e2-- e4 e4 | % 27
  fis4 fis4 fis4 fis4 \breathe | % 28
  fis2--\> fis4 a4 | % 29
  fis4 fis4 fis4 fis4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis2-- \breathe | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \major \tempo "Andante" 4 = 58 \mark \default r4 g2--\p g4-- | % 1
  r4 g2-- g4-- | % 2
  r4 g2-- g4-- | % 3
  r4 g2-- g4-- | % 4
  r4 g2-- g4-- | % 5
  r4 g2-- g4-- | % 6
  r4 g2-- g4-- | % 7
  r4 g2-- g4-- | % 8
  \break
  \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default g4\f g4 g4 g4 | % 17
  e1-- \breathe | % 18
  a2-- f4 f4 | % 19
  g4 g4 g2-- \breathe | % 20
  g2--\< g4 g4 | % 21
  e2-- e4 e4 \breathe | % 22
  f4 f4 f2-- | % 23
  g2--\! g4 g4 \breathe | % 24
  \break
  \mark \default e4\mf e4 e4 g4 | % 25
  g4 g4 g2-- \breathe | % 26
  e2-- e4 g4 | % 27
  g4 g4 g4 e4 \breathe | % 28
  f1--\> | % 29
  a2-- a4 a4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Andante" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 fis4-.\mp r4 fis4-. | % 9
  r4 e4-. r4 e4-. | % 10
  r4 fis4-. r4 fis4-. | % 11
  r4 fis4-. r4 fis4-. | % 12
  r4 d4-.\< r4 d4-. | % 13
  r4 d4-. r4 d4-. | % 14
  r4 d4-. r4 d4-. | % 15
  r4 e4-.\! r4 e4-. | % 16
  \break
  \mark \default d2\mf cis4. b,8 | % 17
  a,4 fis,4 g,2 \breathe | % 18
  fis,2. a,4 | % 19
  a,8 cis4 d4 e4 fis8 \breathe | % 20
  g8\< g4 a8 g2 | % 21
  fis4 d4 cis8. cis16 d4 \breathe | % 22
  d4. cis8 e4 cis4 | % 23
  cis2\! d4. e8 \breathe | % 24
  \break
  \mark \default a,4\f g,4 e,2 | % 25
  e,2 e,4 g,4 \breathe | % 26
  fis,2 g,4 b,4 | % 27
  a,2 g,2 \breathe | % 28
  g,1\> | % 29
  a,2 b,4 d4 \breathe | % 30
  e2^\markup { \italic "rit." } d2 | % 31
  d1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Straight eighths" 4 = 124 \mark \default r4 d4->\mf r4 d4-> | % 1
  r4 d4-> r4 d4-> | % 2
  r4 g4-> r4 g4-> | % 3
  r4 fis4-> r4 fis8-> fis8-> | % 4
  r4 d4-> r4 d4-> | % 5
  r4 e4-> r4 e4-> | % 6
  r4 cis4-> r4 cis4-> | % 7
  r4 d4-> r4 d8-> d8-> | % 8
  \break
  \key d \major \mark \default a4\mp a4 a4 a4 | % 9
  a1-- | % 10
  e2-- a4 e4 | % 11
  fis4 a4 fis2-- | % 12
  fis2--\< \breathe fis4 fis4 | % 13
  g2-- g4 g4 | % 14
  a4 a4 a2-- | % 15
  fis2--\! fis4 fis4 | % 16
  \break
  \key b \minor \tempo "Più mosso" 4 = 133 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default fis2--\ff fis2-- | % 25
  g1-- | % 26
  a2-- a4 a4 | % 27
  a4 a4 fis2-- | % 28
  g1--\> \breathe | % 29
  g2-- e4 e4 | % 30
  ais4^\markup { \italic "rit." } ais4 ais2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Moderato" 4 = 86 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default e4-.\mp e4-. \tuplet 3/2 { g8-. e8-. c8-. } e4-. | % 9
  e4-. fis8-. g8-. fis4-. a4-. | % 10
  a4-. fis4-. e8.-. g16-. fis4-. | % 11
  \tuplet 3/2 { fis4-. a8-. } g4-. fis2 \breathe | % 12
  g,4-.\< e,4-. fis,4-. a,4-. | % 13
  a,8.-. fis,16-. e,4-. e,2 | % 14
  fis,4-. e,4-. e,2 | % 15
  fis,8-.\! g,16-. b,16-. c4-. dis2 \breathe | % 16
  \break
  \mark \default e4-.\mf e4-. \tuplet 3/2 { g8-. e8-. c8-. } e4-. | % 17
  e4-. fis8-. g8-. fis4-. a4-. | % 18
  a4-. fis4-. e8.-. g16-. fis4-. | % 19
  \tuplet 3/2 { fis4-. a8-. } g4-. fis2 \breathe | % 20
  g,4-.\< e,4-. fis,4-. a,4-. | % 21
  a,8.-. fis,16-. e,4-. e,2 | % 22
  fis,4-. e,4-. e,2 | % 23
  fis,8-.\! g,16-. b,16-. c4-. dis2 \breathe | % 24
  \break
  \mark \default e4-.\f e4-. \tuplet 3/2 { g8-. e8-. c8-. } e4-. | % 25
  e4-. fis8-. g8-. fis4-. a4-. | % 26
  a4-. fis4-. e8.-. g16-. fis4-. | % 27
  \tuplet 3/2 { fis4-. a8-. } g4-. fis2 \breathe | % 28
  e2\> d4. e8-. | % 29
  \tuplet 3/2 { e4-. fis8-. } e4-. d2 | % 30
  dis16-.^\markup { \italic "rit." } e16-. dis8-. c4-. dis2 | % 31
  e1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key a \major \tempo "Alla marcia" 4 = 106 \mark \default R1*2/4 | % 1
  R1*2/4 | % 2
  R1*2/4 | % 3
  R1*2/4 | % 4
  R1*2/4 | % 5
  R1*2/4 | % 6
  R1*2/4 | % 7
  R1*2/4 | % 8
  \break
  \mark \default e4\f a4 | % 9
  e4 gis4 | % 10
  fis4 a4 | % 11
  e4 e4 | % 12
  e4\< a4 | % 13
  fis4 a4 | % 14
  fis4 fis4 | % 15
  gis4\! gis4 \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default gis4 gis4 | % 17
  fis4 fis4 | % 18
  e4 e4 | % 19
  e4 e4 | % 20
  fis4\< fis4 | % 21
  a4 fis4 | % 22
  fis4 fis4 | % 23
  gis4\! gis4 | % 24
  \break
  \mark \default e4\ff e4 \breathe | % 25
  e4 e4 | % 26
  fis4 fis4 | % 27
  fis4 fis4 | % 28
  a4\> a4 | % 29
  fis4 fis4 | % 30
  gis4^\markup { \italic "rit." } gis4 | % 31
  e4\!\mp e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Vivace" 4 = 110 \mark \default gis4--\mf gis2-- gis4-- | % 1
  a4-- a2-- a4-- | % 2
  a4-- a2-- a4-- | % 3
  b4-- b2-- b4-- | % 4
  b4-- b2-- \breathe b4-- | % 5
  a4-- a2-- a4-- | % 6
  b4-- b2-- b4-- | % 7
  b4-- b2-- b4-- | % 8
  \break
  \key a \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key e \major \mark \default gis2-- gis2-- | % 17
  a1-- | % 18
  dis2-- dis4 dis4 | % 19
  e4 e4 e2-- | % 20
  e1--\< \breathe | % 21
  a2-- a4 a4 | % 22
  a4 a4 fis2-- | % 23
  dis2--\! dis4 dis4 | % 24
  \break
  \mark \default gis2--\f gis2-- | % 25
  a1-- \breathe | % 26
  a2-- fis4 a4 | % 27
  fis4 dis4 fis2-- | % 28
  e1--\> | % 29
  fis2-- a4 a4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- \breathe | % 31
  gis2--\!\mp gis4 gis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key g \major \tempo "Adagio" 4 = 72 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default b2.--\mp | % 9
  a2.-- | % 10
  g2.-- | % 11
  fis2.-- \breathe | % 12
  e2.--\< | % 13
  d2.-- | % 14
  e2.-- | % 15
  fis2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default g4\mf e4 d4 | % 17
  d4 d4 e4 | % 18
  e4 e4 fis8 d8 | % 19
  d4. c8 e4 \breathe | % 20
  e4\< d4 e4 | % 21
  d2 e4 | % 22
  e2 fis8 fis8 | % 23
  fis4\! e8 fis8 a4 \breathe | % 24
  \break
  \mark \default b,4\f g,2 | % 25
  fis,2 a,4 | % 26
  b,2 d4 | % 27
  d4 b,2 \breathe | % 28
  c4\> b,2 | % 29
  b,4 d2 | % 30
  d4^\markup { \italic "rit." } fis2 | % 31
  g2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Allegro" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a,4-.\mp b,4-. a,2 | % 9
  a,4. g,8-. b,4-. c4-. | % 10
  b,2 a,8-. c8-. e4-. \breathe | % 11
  e2 d2 | % 12
  c4-.\< b,4-. b,4. a,8-. | % 13
  a,16-. g,16-. a,8-. c4-. d2 \breathe | % 14
  d8-. c8-. b,8-. b,8-. g,2 | % 15
  gis,2\! a,2 | % 16
  \break
  \mark \default a,4-.\mf b,4-. a,2 \breathe | % 17
  a,4. g,8-. b,4-. c4-. | % 18
  b,2 a,8-. c8-. e4-. | % 19
  e2 d2 \breathe | % 20
  c4-.\< b,4-. b,4. a,8-. | % 21
  a,16-. g,16-. a,8-. c4-. d2 | % 22
  d8-. c8-. b,8-. b,8-. g,2 \breathe | % 23
  gis,2\! a,2 | % 24
  \break
  \mark \default a,4-.\f b,4-. a,2 | % 25
  a,4. g,8-. b,4-. c4-. \breathe | % 26
  b,2 a,8-. c8-. e4-. | % 27
  e2 d2 | % 28
  \tuplet 3/2 { c4-.\> d8-. } e4-. f2 \breathe | % 29
  f2 \tuplet 3/2 { g4-. f8-. } g4-. | % 30
  gis2.^\markup { \italic "rit." } b4-. | % 31
  a1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \major \tempo "Tempo di valse" 4 = 108 \mark \default r4 e4-.\mp e4-. | % 1
  r4 e4-. e4-. | % 2
  r4 e4-. e4-. | % 3
  r4 cis4-. cis4-. | % 4
  r4 cis4-. cis4-. | % 5
  r4 d4-. d4-. | % 6
  r4 e4-. e4-. | % 7
  r4 cis4-. cis4-. | % 8
  \break
  \key e \major \mark \default gis4\mf gis4 gis4 | % 9
  fis4 dis4 dis4 | % 10
  dis4 dis4 dis4 | % 11
  gis4 e4 e4 | % 12
  e4\< e4 e4 \breathe | % 13
  dis4 fis4 fis4 | % 14
  e4 e4 e4 | % 15
  gis4\! gis4 gis4 | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 116 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default e4 e4 e4 | % 25
  e4 e4 e4 | % 26
  e4 e4 e4 | % 27
  e4 e4 e4 | % 28
  a4\> a4 a4 | % 29
  fis4 fis4 fis4 \breathe | % 30
  gis4^\markup { \italic "rit." } gis4 gis4 | % 31
  e4\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Driving rock" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key d \major \mark \default fis4\mp fis4 fis4 fis4 | % 9
  e1-- | % 10
  fis2-- fis4 fis4 | % 11
  g4 e4 g2-- | % 12
  fis2--\< \breathe fis4 fis4 | % 13
  fis2-- fis4 fis4 | % 14
  g4 g4 g2-- | % 15
  fis2--\! fis4 fis4 | % 16
  \break
  \key b \minor \mark \default fis2--\f fis2-- \breathe | % 17
  ais1-- | % 18
  ais2-- ais4 ais4 | % 19
  fis4 fis4 fis2-- | % 20
  g1--\< | % 21
  a2-- \breathe e4 a4 | % 22
  e4 e4 g2-- | % 23
  ais2--\! ais4 ais4 | % 24
  \break
  \mark \default fis2--\ff fis2-- | % 25
  e1-- \breathe | % 26
  e2-- e4 e4 | % 27
  fis4 fis4 ais2-- | % 28
  g1--\> | % 29
  a2-- a4 a4 | % 30
  ais4^\markup { \italic "rit." } ais4 ais2-- \breathe | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \major \tempo "Adagio" 4 = 54 \mark \default r4 e2--\pp | % 1
  r4 e2-- | % 2
  r4 fis2-- | % 3
  r4 fis2-- | % 4
  r4 gis2-- | % 5
  r4 gis2-- | % 6
  r4 a2-- | % 7
  r4 gis2-- | % 8
  \break
  \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \tempo "Più mosso" 4 = 58 \mark \default e4\mp e4 e4 | % 17
  a4 fis4 fis4 | % 18
  fis4 fis4 fis4 \breathe | % 19
  fis4 fis4 a4 | % 20
  gis4\< gis4 gis4 | % 21
  a4 a4 a4 \breathe | % 22
  a4 a4 fis4 | % 23
  dis4\! dis4 dis4 | % 24
  \break
  \mark \default gis4\p gis4 gis4 \breathe | % 25
  e4 a4 a4 | % 26
  fis4 fis4 fis4 | % 27
  fis4 dis4 dis4 \breathe | % 28
  e4\> gis4 gis4 | % 29
  fis4 fis4 a4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis4 \breathe | % 31
  gis4\!\mp gis4 gis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \major \tempo "Moderato" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default b2.--\mp | % 9
  ais2.-- | % 10
  gis2.-- | % 11
  fis2.-- \breathe | % 12
  gis2.--\< | % 13
  fis2.-- | % 14
  gis2.-- | % 15
  fis2.--\! \breathe | % 16
  \break
  \mark \default fis4\mf ais4 gis4 | % 17
  fis4 fis4 ais4 | % 18
  b4 ais2 | % 19
  ais4. fis8 gis4 \breathe | % 20
  gis4\< b4. cis'8 | % 21
  b4 gis8. ais16 b4 | % 22
  b4 gis8 ais16 cis'16 b4 | % 23
  ais2.\! \breathe | % 24
  \break
  \mark \default fis,4\f ais,4 gis,4 | % 25
  ais,4 fis,2 | % 26
  gis,2 b,4 | % 27
  ais,2. \breathe | % 28
  b,4\> cis2 | % 29
  dis4 b,4 cis4 | % 30
  cis2^\markup { \italic "rit." } b,4 | % 31
  b,2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Allegretto" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key a \major \mark \default e2--\mp e2-- | % 9
  fis4 fis4 a2-- | % 10
  fis2-- fis4 fis4 | % 11
  gis4 gis4 gis4 gis4 \breathe | % 12
  a1--\< | % 13
  gis4 gis4 gis4 gis4 | % 14
  a4 a4 a2-- | % 15
  a2--\! a4 a4 \breathe | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 103 \mark \default e2--\mf e2-- | % 17
  fis4 fis4 a2-- | % 18
  a2-- a4 a4 | % 19
  a4 fis4 fis2-- \breathe | % 20
  e1--\< | % 21
  fis4 fis4 fis4 fis4 | % 22
  g4 g4 e2-- | % 23
  e2--\! e4 e4 \breathe | % 24
  \break
  \mark \default fis2--\f a2-- | % 25
  g1-- | % 26
  a2-- e4 a4 | % 27
  a4 a4 g2-- \breathe | % 28
  fis1--\> | % 29
  e2-- g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \minor \tempo "Allegro" 4 = 82 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default e8-.\mp fis4-. d4-. b,4-. c8-. | % 9
  c4-. c8.-. b,16-. c2 | % 10
  \tuplet 3/2 { c8-. d8-. b,8-. } c4-. d2 | % 11
  dis4-. e4-. dis8-. e16-. fis16-. g4-. \breathe | % 12
  b,4-.\< c8.-. b,16-. g,2 | % 13
  \tuplet 3/2 { g,8-. b,8-. a,8-. } c4-. b,2 | % 14
  \tuplet 3/2 { a,8-. c8-. c8-. } e4-. fis2 | % 15
  fis2\! \breathe e2 | % 16
  \break
  \mark \default e8-.\mf fis4-. d4-. b,4-. c8-. | % 17
  c4-. c8.-. b,16-. c2 | % 18
  \tuplet 3/2 { c8-. d8-. b,8-. } c4-. d2 \breathe | % 19
  dis4-. e4-. dis8-. e16-. fis16-. g4-. | % 20
  b,4-.\< c8.-. b,16-. g,2 | % 21
  \tuplet 3/2 { g,8-. b,8-. a,8-. } c4-. b,2 | % 22
  \tuplet 3/2 { a,8-. c8-. c8-. } e4-. fis2 \breathe | % 23
  fis2\! e2 | % 24
  \break
  \mark \default e8-.\f fis4-. d4-. b,4-. c8-. | % 25
  c4-. c8.-. b,16-. c2 | % 26
  \tuplet 3/2 { c8-. d8-. b,8-. } c4-. d2 \breathe | % 27
  dis4-. e4-. dis8-. e16-. fis16-. g4-. | % 28
  g2\> fis8-. e8-. c4-. | % 29
  c4-. b,4-. c4-. b,4-. | % 30
  b,4-.^\markup { \italic "rit." } a,8-. b,16-. dis16-. e2 \breathe | % 31
  e1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 110 \mark \default r4 gis4-.\mf r4 gis4-. | % 1
  a4.-- a8-. r2 | % 2
  r4 a4-. r4 a4-. | % 3
  a4.-- a8-. r2 | % 4
  r4 gis4-. r4 gis4-. | % 5
  a4.-- a8-. r2 | % 6
  r4 a4-. r4 a4-. | % 7
  gis4.-- gis8-. r2 | % 8
  \break
  \mark \default dis2--\mp dis2-- | % 9
  fis1-- | % 10
  fis2-- a4 a4 | % 11
  e4 e4 e2-- | % 12
  dis1--\< \breathe | % 13
  e2-- e4 e4 | % 14
  a4 a4 fis2-- | % 15
  dis2--\! dis4 dis4 | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default gis2--\mf gis2-- | % 25
  a1-- | % 26
  a2-- a4 a4 | % 27
  fis4 a4 fis2-- | % 28
  e1--\> \breathe | % 29
  fis2-- a4 a4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- | % 31
  gis2--\!\mp gis4 gis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key cis \minor \tempo "Waltz" 4 = 110 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key e \major \mark \default e4\mf e4 e4 | % 9
  gis4 gis4 e4 | % 10
  a4 fis4 a4 | % 11
  fis4 fis4 fis4 | % 12
  e4\< e4 e4 | % 13
  dis4 dis4 fis4 \breathe | % 14
  e4 gis4 gis4 | % 15
  gis4\! gis4 gis4 | % 16
  \break
  \key cis \minor \mark \default e4\f e4 e4 | % 17
  a4 fis4 a4 | % 18
  fis4 fis4 fis4 | % 19
  gis4 gis4 gis4 \breathe | % 20
  a4\< a4 a4 | % 21
  a4 fis4 a4 | % 22
  fis4 fis4 fis4 | % 23
  dis4\! dis4 dis4 | % 24
  \break
  \mark \default dis4\mf fis4 fis4 | % 25
  e4 e4 e4 \breathe | % 26
  fis4 fis4 fis4 | % 27
  fis4 gis4 gis4 | % 28
  e4\> e4 e4 | % 29
  dis4 fis4 dis4 | % 30
  dis4^\markup { \italic "rit." } dis4 fis4 | % 31
  e4\!\mp e4 e4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \major \tempo "Andante" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 g4-.\mp r4 g4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 fis4-. r4 fis4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default b,4\mf d8. c16 d2 | % 17
  e4. d8 c2 | % 18
  c8 c8 d8 e8 fis2 \breathe | % 19
  fis8 d4 fis4 e4 fis8 | % 20
  g2\< g2 | % 21
  \tuplet 3/2 { g4 e8 } fis4 g2 \breathe | % 22
  g2 g2 | % 23
  fis2\! g8 a8 fis4 | % 24
  \break
  \mark \default b2\f a2 \breathe | % 25
  g1 | % 26
  g2 a2 | % 27
  a2 c'2 \breathe | % 28
  b4\> d'4 c'2 | % 29
  b1 | % 30
  a2^\markup { \italic "rit." } g2 \breathe | % 31
  g1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \major \tempo "Allegretto" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default a,4-.\mp fis,8.-. gis,16-. b,2 | % 9
  b,4-. cis4-. e4-. d4-. | % 10
  d4-. fis4-. gis4-. e8-. cis8-. | % 11
  b,4. d8-. cis2 \breathe | % 12
  cis4-.\< a,4-. gis,8-. fis,8-. gis,4-. | % 13
  gis,8-. a,16-. b,16-. b,4-. cis2 | % 14
  \tuplet 3/2 { d4-. e8-. } cis4-. b,2 | % 15
  \tuplet 3/2 { b,4-.\! d8-. } cis4-. a,2 \breathe | % 16
  \break
  \mark \default a,4-.\mf fis,8.-. gis,16-. b,2 | % 17
  b,4-. cis4-. e4-. d4-. | % 18
  d4-. fis4-. gis4-. e8-. cis8-. | % 19
  b,4. d8-. cis2 \breathe | % 20
  cis4-.\< a,4-. gis,8-. fis,8-. gis,4-. | % 21
  gis,8-. a,16-. b,16-. b,4-. cis2 | % 22
  \tuplet 3/2 { d4-. e8-. } cis4-. b,2 | % 23
  \tuplet 3/2 { b,4-.\! d8-. } cis4-. a,2 \breathe | % 24
  \break
  \mark \default a,4-.\f fis,8.-. gis,16-. b,2 | % 25
  b,4-. cis4-. e4-. d4-. | % 26
  d4-. fis4-. gis4-. e8-. cis8-. | % 27
  b,4. d8-. cis2 \breathe | % 28
  cis4-.\> b,4-. d2 | % 29
  d2 e8-. gis8-. b4-. | % 30
  b8-.^\markup { \italic "rit." } a4-. cis'4-. b4-. a8-. | % 31
  a1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Andante" 4 = 74 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key a \major \mark \default e4\mp e4 e4 e4 | % 9
  a1-- | % 10
  fis2-- fis4 fis4 \breathe | % 11
  gis4 gis4 gis2-- | % 12
  a2--\< a4 a4 | % 13
  e2-- gis4 gis4 \breathe | % 14
  a4 a4 a2-- | % 15
  a2--\! a4 a4 | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4 = 79 \mark \default gis4\f gis4 gis4 eis4 \breathe | % 17
  gis1-- | % 18
  a2-- a4 fis4 | % 19
  fis4 a4 fis2-- \breathe | % 20
  gis2--\< gis4 e4 | % 21
  e4 e4 e4 e4 | % 22
  fis4 fis4 fis2-- \breathe | % 23
  eis2--\! eis4 eis4 | % 24
  \break
  \mark \default a2--\mf a2-- | % 25
  gis1-- \breathe | % 26
  gis2-- eis4 gis4 | % 27
  fis4 fis4 a2-- | % 28
  fis2--\> fis4 fis4 \breathe | % 29
  gis4 gis4 gis4 e4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Allegro moderato" 4 = 100 \mark \default fis4--\mf fis2-- fis4-- | % 1
  e4-- e2-- e4-- | % 2
  e4-- e2-- e4-- | % 3
  d4-- d2-- d4-- \breathe | % 4
  e4-- e2-- e4-- | % 5
  e4-- e2-- e4-- | % 6
  e4-- e2-- e4-- | % 7
  d4-- d2-- d4-- \breathe | % 8
  \break
  \key d \major \mark \default a2--\mp a2-- | % 9
  e1-- | % 10
  e2-- e4 e4 | % 11
  fis4 fis4 fis2-- \breathe | % 12
  fis1--\< | % 13
  fis2-- a4 a4 | % 14
  g4 g4 g2-- | % 15
  fis2--\! fis4 fis4 | % 16
  \break
  \key b \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ais2--\f ais2-- | % 25
  g1-- | % 26
  fis2-- e4 e4 | % 27
  g4 g4 g2-- \breathe | % 28
  e2--\> e4 e4 | % 29
  e4 e4 e4 e4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "The dotted rhythms bounce: play the short note short and light." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key b \major \tempo "Allegretto" 4. = 38 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \mark \default dis4\mp dis4 dis4 fis4 fis4 dis4 | % 9
  ais4 ais4 ais4 fis4 fis4 fis4 \breathe | % 10
  fis4 fis4 fis4 e4 e4 fis4 | % 11
  gis4 gis4 gis4 dis4 dis4 gis4 \breathe | % 12
  ais4\< ais4 ais4 fis4 fis4 fis4 | % 13
  dis4 gis4 gis4 gis4 gis4 gis4 \breathe | % 14
  e4 e4 e4 gis4 gis4 gis4 | % 15
  ais4\! ais4 ais4 ais4 ais4 ais4 \breathe | % 16
  \break
  \tempo "Più mosso" 4. = 41 \mark \default fis4\f fis4 fis4 e4 e4 fis4 | % 17
  fis4 fis4 fis4 dis4 dis4 dis4 \breathe | % 18
  dis4 dis4 dis4 dis4 dis4 dis4 | % 19
  fis4 fis4 e4 e4 e4 e4 \breathe | % 20
  e4\< e4 fis4 fis4 fis4 ais4 | % 21
  dis4 dis4 fis4 fis4 fis4 fis4 \breathe | % 22
  e4 e4 e4 gis4 gis4 gis4 | % 23
  ais4\! ais4 ais4 ais4 ais4 ais4 \breathe | % 24
  \break
  \mark \default ais4\mf ais4 ais4 fis4 fis4 fis4 | % 25
  dis4 dis4 dis4 fis4 fis4 dis4 \breathe | % 26
  e4 e4 e4 gis4 gis4 gis4 | % 27
  ais4 ais4 ais4 ais4 ais4 ais4 \breathe | % 28
  dis4\> dis4 dis4 dis4 dis4 dis4 | % 29
  gis4 gis4 e4 gis4 gis4 gis4 \breathe | % 30
  ais4^\markup { \italic "rit." } ais4 ais4 ais4 ais4 ais4 | % 31
  dis4\!\mp dis4 dis4 dis4 dis4 dis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Adagio" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 b4-.\mp r4 b4-. | % 9
  r4 gis4-. r4 gis4-. | % 10
  r4 ais4-. r4 ais4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 gis4-.\< r4 gis4-. | % 13
  r4 gis4-. r4 gis4-. | % 14
  r4 fisis4-. r4 fisis4-. | % 15
  r4 fisis4-.\! r4 fisis4-. | % 16
  \break
  \mark \default gis,2\mf e,4. e,8 | % 17
  e,2 \tuplet 3/2 { gis,4 fis,8 } gis,4 | % 18
  fis,2 \breathe e,4 gis,4 | % 19
  fis,8. gis,16 fis,4 gis,2 | % 20
  gis,4\< ais,8 cis16 cis16 dis2 \breathe | % 21
  cis2. dis4 | % 22
  dis4 e4 dis8 dis16 b,16 ais,4 | % 23
  ais,16\! b,16 dis16 dis16 e4 dis2 \breathe | % 24
  \break
  \mark \default dis4\f dis4 cis4 dis4 | % 25
  cis1 | % 26
  cis2 \breathe ais,2 | % 27
  b,4 dis4 e4 gis4 | % 28
  gis2\> fis4 gis4 \breathe | % 29
  gis1 | % 30
  ais4^\markup { \italic "rit." } b4 gis2 | % 31
  gis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \minor \tempo "Moderato waltz" 4 = 124 \mark \default r4 cis4-.\mp cis4-. | % 1
  r4 cis4-. cis4-. | % 2
  r4 d4-. d4-. | % 3
  r4 b,4-. b,4-. | % 4
  r4 a,4-. a,4-. | % 5
  r4 a,4-. a,4-. | % 6
  r4 gis,4-. gis,4-. | % 7
  r4 a,4-. a,4-. | % 8
  \break
  \key a \major \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4 = 133 \mark \default fis4\f fis4 fis4 | % 17
  gis4 eis4 eis4 | % 18
  gis4 eis4 gis4 | % 19
  a4 a4 fis4 | % 20
  a4\< a4 a4 | % 21
  eis4 eis4 eis4 | % 22
  fis4 fis4 fis4 \breathe | % 23
  eis4\! eis4 eis4 | % 24
  \break
  \mark \default fis4\mf fis4 fis4 | % 25
  fis4 fis4 fis4 | % 26
  gis4 eis4 gis4 | % 27
  a4 a4 a4 | % 28
  fis4\> a4 a4 | % 29
  gis4 e4 e4 \breathe | % 30
  eis4^\markup { \italic "rit." } eis4 eis4 | % 31
  a4\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Allegretto" 4 = 86 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default e2\mp cis2 | % 9
  dis4-. cis16-. e16-. dis16-. e16-. fis4-. e4-. | % 10
  e4. dis8-. fis4-. e4-. | % 11
  fis4-. gis4-. fis4. e8-. \breathe | % 12
  e,4-.\< e,4-. fis,8.-. a,16-. gis,4-. | % 13
  fis,4-. gis,16-. a,16-. gis,16-. b,16-. cis4-. a,4-. | % 14
  a,4-. cis8.-. dis16-. e2 | % 15
  fis4-.\! e8-. dis8-. e4-. dis4-. \breathe | % 16
  \break
  \mark \default e2\mf cis2 | % 17
  dis4-. cis16-. e16-. dis16-. e16-. fis4-. e4-. | % 18
  e4. dis8-. fis4-. e4-. | % 19
  fis4-. gis4-. fis4. e8-. \breathe | % 20
  e,4-.\< e,4-. fis,8.-. a,16-. gis,4-. | % 21
  fis,4-. gis,16-. a,16-. gis,16-. b,16-. cis4-. a,4-. | % 22
  a,4-. cis8.-. dis16-. e2 | % 23
  fis4-.\! e8-. dis8-. e4-. dis4-. \breathe | % 24
  \break
  \mark \default e2\f cis2 | % 25
  dis4-. cis16-. e16-. dis16-. e16-. fis4-. e4-. | % 26
  e4. dis8-. fis4-. e4-. | % 27
  fis4-. gis4-. fis4. e8-. \breathe | % 28
  e2\> cis2 | % 29
  cis16-. e16-. cis8-. b,4-. dis2 | % 30
  dis4-.^\markup { \italic "rit." } e4-. \tuplet 3/2 { dis8-. e8-. gis8-. } e4-. | % 31
  e1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key cis \minor \tempo "Maestoso" 2 = 46 \mark \default e2\f e4 e4 | % 1
  fis4. fis4 fis4. | % 2
  gis2 gis4 gis4 | % 3
  gis4. gis4 gis4. \breathe | % 4
  gis2 gis2 | % 5
  gis4. gis4 gis4. | % 6
  fis4 fis4 fis2 | % 7
  e1 \breathe | % 8
  \break
  \mark \default dis2--\mp dis2-- | % 9
  e1-- | % 10
  a2-- fis4 fis4 | % 11
  gis4 fis4 fis2-- \breathe | % 12
  e1--\< | % 13
  fis2-- a4 fis4 | % 14
  fis4 fis4 a2-- | % 15
  fis2--\! \breathe fis4 fis4 | % 16
  \break
  \tempo "Più mosso" 2 = 49 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default e2--\ff gis2-- | % 25
  a1-- | % 26
  gis2-- gis4 fis4 | % 27
  e4 e4 a2-- \breathe | % 28
  fis1--\> | % 29
  dis2-- fis4 fis4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \major \tempo "Adagio" 4 = 70 \mark \default r4 fis2--\p fis4-- | % 1
  r4 g2-- g4-- | % 2
  r4 fis2-- fis4-- | % 3
  r4 g2-- g4-- | % 4
  r4 g2-- g4-- | % 5
  r4 fis2-- fis4-- | % 6
  r4 e2-- e4-- | % 7
  r4 fis2-- fis4-- | % 8
  \break
  \key g \major \mark \default g4\mp g4 g4 g4 | % 9
  g1-- \breathe | % 10
  e2-- e4 e4 | % 11
  g4 e4 g2-- | % 12
  g2--\< g4 g4 \breathe | % 13
  fis2-- fis4 fis4 | % 14
  g4 e4 e2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \key d \major \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default a4\mf a4 a4 a4 | % 25
  fis1-- | % 26
  e2-- e4 e4 \breathe | % 27
  fis4 fis4 fis2-- | % 28
  g1--\> | % 29
  e2-- g4 g4 \breathe | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key b \major \tempo "Moderato" 4 = 56 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default b,1~--\mp b,4 | % 9
  b,1~-- b,4 \breathe | % 10
  b,1~-- b,4 | % 11
  cis1~-- cis4 \breathe | % 12
  dis1~--\< dis4 | % 13
  e1~-- e4 \breathe | % 14
  e1~-- e4 | % 15
  cis1~--\! cis4 \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 60 \mark \default fis,4\mf ais,4 gis,4 fis,8 e,8 fis,4 | % 17
  e,2 fis,4 ais,2 \breathe | % 18
  gis,2. b,2 | % 19
  ais,4. cis8 ais,4 gis,2 \breathe | % 20
  fis,4\< gis,4 fis,4 gis,2 | % 21
  gis,4 ais,8 gis,8 fis,4 gis,2 \breathe | % 22
  gis,4 ais,8 fis,8 ais,4 b,2 | % 23
  ais,2\! b,4 cis8 dis8 fis4 \breathe | % 24
  \break
  \mark \default b4\f ais4 gis4 ais2 | % 25
  gis2 ais4 gis4 ais4 \breathe | % 26
  b2 cis'4 ais4 gis4 | % 27
  ais2 b2. \breathe | % 28
  b2\> ais4 fis2 | % 29
  e2 gis2. \breathe | % 30
  fis4^\markup { \italic "rit." } fis4 gis4 b2 | % 31
  b1~\!\mp b4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \major \tempo "Moderato" 4 = 94 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default fis8-.\mp eis8-. fis8-. eis8-. fis2 | % 9
  eis8.-. eis16-. dis4-. dis2 | % 10
  dis2 \tuplet 3/2 { eis4-. cis8-. } eis4-. | % 11
  eis8-. gis4-. eis8-. dis2 \breathe | % 12
  fis,2\< \tuplet 3/2 { eis,4-. eis,8-. } fis,4-. | % 13
  gis,2 ais,4. b,8-. | % 14
  b,4-. gis,4-. \tuplet 3/2 { fis,8-. gis,8-. ais,8-. } cis4-. | % 15
  cis4-.\! \tuplet 3/2 { dis4-. eis8-. } fis4-. gis4-. \breathe | % 16
  \break
  \mark \default fis8-.\mf eis8-. fis8-. eis8-. fis2 | % 17
  eis8.-. eis16-. dis4-. dis2 | % 18
  dis2 \tuplet 3/2 { eis4-. cis8-. } eis4-. | % 19
  eis8-. gis4-. eis8-. dis2 \breathe | % 20
  fis,2\< \tuplet 3/2 { eis,4-. eis,8-. } fis,4-. | % 21
  gis,2 ais,4. b,8-. | % 22
  b,4-. gis,4-. \tuplet 3/2 { fis,8-. gis,8-. ais,8-. } cis4-. | % 23
  cis4-.\! \tuplet 3/2 { dis4-. eis8-. } fis4-. gis4-. \breathe | % 24
  \break
  \mark \default fis8-.\f eis8-. fis8-. eis8-. fis2 | % 25
  eis8.-. eis16-. dis4-. dis2 | % 26
  dis2 \tuplet 3/2 { eis4-. cis8-. } eis4-. | % 27
  eis8-. gis4-. eis8-. dis2 \breathe | % 28
  cis4.\> eis8-. dis4-. b,4-. | % 29
  b,2 dis2 | % 30
  cis4-.^\markup { \italic "rit." } dis4-. fis2 | % 31
  fis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \major \tempo "Adagio" 4 = 56 \mark \default r4 e2--\pp | % 1
  r4 e2-- | % 2
  r4 e2-- | % 3
  r4 cis2-- | % 4
  r4 cis2-- | % 5
  r4 e2-- | % 6
  r4 d2-- | % 7
  r4 cis2-- | % 8
  \break
  \key e \major \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 60 \mark \default a4\mp a4 a4 | % 17
  fis4 fis4 fis4 | % 18
  e4 e4 e4 \breathe | % 19
  e4 e4 e4 | % 20
  e4\< e4 a4 | % 21
  fis4 fis4 fis4 \breathe | % 22
  fis4 fis4 fis4 | % 23
  gis4\! gis4 gis4 | % 24
  \break
  \mark \default e4\p e4 e4 \breathe | % 25
  gis4 e4 gis4 | % 26
  gis4 gis4 gis4 | % 27
  a4 a4 a4 \breathe | % 28
  a4\> a4 fis4 | % 29
  fis4 fis4 fis4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis4 \breathe | % 31
  e4\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \major \tempo "Tempo di valse" 4 = 112 \mark \default r4 dis4-.\mp dis4-. | % 1
  r4 fis4-. fis4-. | % 2
  r4 fis4-. fis4-. | % 3
  r4 e4-. e4-. | % 4
  r4 e4-. e4-. | % 5
  r4 fis4-. fis4-. | % 6
  r4 e4-. e4-. | % 7
  r4 dis4-. dis4-. | % 8
  \break
  \key e \major \mark \default e4\mf e4 e4 | % 9
  fis4 dis4 dis4 | % 10
  dis4 dis4 dis4 | % 11
  e4 gis4 e4 | % 12
  dis4\< dis4 dis4 \breathe | % 13
  fis4 dis4 dis4 | % 14
  e4 e4 e4 | % 15
  gis4\! gis4 gis4 | % 16
  \break
  \key b \major \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default dis4 fis4 fis4 | % 25
  e4 e4 e4 | % 26
  fis4 ais4 ais4 | % 27
  fis4 ais4 ais4 | % 28
  dis4\> dis4 dis4 | % 29
  gis4 gis4 gis4 \breathe | % 30
  ais4^\markup { \italic "rit." } ais4 ais4 | % 31
  dis4\!\mp dis4 dis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Allegretto" 4 = 100 \mark \default r4 gis4-.\mf r4 gis4-. | % 1
  r4 gis4-. r4 gis4-. | % 2
  r4 fis4-. r4 fis4-. | % 3
  r4 dis4-. r4 dis4-. | % 4
  r4 dis4-. r4 dis4-. | % 5
  r4 e4-. r4 e4-. | % 6
  r4 dis4-. r4 dis4-. | % 7
  r4 dis4-. r4 dis4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default gis4\mp gis4 gis4 | % 9
  ais4 ais4 ais4 | % 10
  fisis4 ais4 ais4 | % 11
  gis4 e4 e4 | % 12
  dis4\< dis4 dis4 \breathe | % 13
  e4 e4 e4 | % 14
  dis4 dis4 dis4 | % 15
  fisis4\! fisis4 fisis4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default dis4\f dis4 dis4 dis4 | % 25
  gis1-- | % 26
  gis2-- gis4 gis4 | % 27
  ais4 fisis4 ais2-- | % 28
  gis2--\> \breathe gis4 e4 | % 29
  ais4 ais4 ais4 fis4 | % 30
  fisis4^\markup { \italic "rit." } fisis4 fisis2-- | % 31
  dis2--\!\mp dis4 dis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \major \tempo "Andante" 4 = 74 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default e2.--\mp | % 9
  e2.-- | % 10
  cis2.-- | % 11
  e2.-- \breathe | % 12
  fis2.--\< | % 13
  e2.-- | % 14
  fis2.-- | % 15
  e2.--\! \breathe | % 16
  \break
  \mark \default e,2\mf fis,8 e,8 | % 17
  e,2. | % 18
  fis,8 e,4 e,4 gis,8 | % 19
  gis,4 a,8 b,16 cis16 d4 \breathe | % 20
  \tuplet 3/2 { d4\< fis8 } e4 d4 | % 21
  e2. | % 22
  d16 b,16 gis,16 e,16 fis,4 gis,4 | % 23
  gis,8\! fis,16 e,16 e,4 fis,4 \breathe | % 24
  \break
  \mark \default e4\f gis4 fis4 | % 25
  gis2 a4 | % 26
  a4 gis2 | % 27
  gis2. \breathe | % 28
  a2.\> | % 29
  a4 gis4 fis4 | % 30
  gis4^\markup { \italic "rit." } a4 b4 | % 31
  a2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key fis \major \tempo "Moderato" 4 = 64 \mark \default r4 fis2--\p fis2-- | % 1
  r4 eis2-- eis2-- | % 2
  r4 eis2-- eis2-- | % 3
  r4 fis2-- fis2-- | % 4
  r4 fis2-- fis2-- | % 5
  r4 gis2-- gis2-- | % 6
  r4 gis2-- gis2-- | % 7
  r4 ais2-- ais2-- | % 8
  \break
  \key cis \major \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \key fis \major \tempo "Più mosso" 4 = 69 \mark \default ais4\f ais4 ais4 ais4 ais4 | % 17
  gis4 eis4 eis4 eis4 gis4 | % 18
  fis4 fis4 fis4 fis4 fis4 \breathe | % 19
  eis4 eis4 eis4 eis4 eis4 | % 20
  gis4\< gis4 gis4 gis4 gis4 | % 21
  fis4 dis4 fis4 dis4 fis4 \breathe | % 22
  gis4 gis4 gis4 gis4 gis4 | % 23
  eis4\! eis4 eis4 eis4 eis4 | % 24
  \break
  \mark \default fis4\mf fis4 fis4 fis4 fis4 \breathe | % 25
  fis4 fis4 fis4 fis4 fis4 | % 26
  gis4 gis4 gis4 eis4 eis4 | % 27
  fis4 ais4 fis4 ais4 fis4 \breathe | % 28
  fis4\> fis4 dis4 dis4 dis4 | % 29
  dis4 dis4 gis4 dis4 dis4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis4 eis4 eis4 \breathe | % 31
  ais4\!\mp ais4 ais4 ais4 ais4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key cis \major \tempo "Moderato" 4 = 80 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default cis4-.\mp ais,8.-. cis16-. bis,2 | % 9
  cis2 dis2 | % 10
  dis16-. eis16-. fis8-. dis4-. cis2 \breathe | % 11
  cis4-. dis4-. fis2 | % 12
  gis,8-.\< gis,8-. fis,8-. eis,8-. fis,2 | % 13
  fis,4-. ais,4-. cis8.-. ais,16-. bis,4-. \breathe | % 14
  bis,2 dis8-. eis8-. dis4-. | % 15
  cis8-.\! bis,4-. gis,4-. ais,4-. cis8-. | % 16
  \break
  \mark \default cis4-.\mf ais,8.-. cis16-. bis,2 \breathe | % 17
  cis2 dis2 | % 18
  dis16-. eis16-. fis8-. dis4-. cis2 | % 19
  cis4-. dis4-. fis2 \breathe | % 20
  gis,8-.\< gis,8-. fis,8-. eis,8-. fis,2 | % 21
  fis,4-. ais,4-. cis8.-. ais,16-. bis,4-. | % 22
  bis,2 dis8-. eis8-. dis4-. \breathe | % 23
  cis8-.\! bis,4-. gis,4-. ais,4-. cis8-. | % 24
  \break
  \mark \default cis4-.\f ais,8.-. cis16-. bis,2 | % 25
  cis2 dis2 \breathe | % 26
  dis16-. eis16-. fis8-. dis4-. cis2 | % 27
  cis4-. dis4-. fis2 | % 28
  eis4-.\> dis8-. bis,8-. dis4-. eis4-. \breathe | % 29
  fis4-. gis4-. fis4. gis8-. | % 30
  gis8-.^\markup { \italic "rit." } fis16-. gis16-. eis4-. cis2 | % 31
  cis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Rock" 4 = 118 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default e2--\mp gis2-- | % 9
  e1-- | % 10
  e2-- gis4 gis4 | % 11
  dis4 dis4 dis2-- | % 12
  dis1--\< \breathe | % 13
  e2-- gis4 gis4 | % 14
  a4 a4 fis2-- | % 15
  dis2--\! dis4 dis4 | % 16
  \break
  \tempo "Più mosso" 4 = 127 \mark \default dis2--\f fis2-- | % 17
  dis1-- \breathe | % 18
  e2-- gis4 gis4 | % 19
  fis4 fis4 a2-- | % 20
  dis1--\< | % 21
  dis2-- fis4 fis4 | % 22
  e4 a4 e2-- \breathe | % 23
  dis2--\! dis4 dis4 | % 24
  \break
  \mark \default e2--\ff gis2-- | % 25
  gis4 gis4 gis2-- | % 26
  e2-- e4 e4 | % 27
  fis4 dis4 fis2-- \breathe | % 28
  e1--\> | % 29
  fis2-- a4 a4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- | % 31
  gis2--\!\mp gis4 gis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key fis \minor \tempo "Andante" 4. = 36 \mark \default r4 cis2--\pp cis2-- cis4-- | % 1
  r4 cis2-- cis2-- cis4-- | % 2
  r4 cis2-- cis2-- cis4-- | % 3
  r4 cis2-- cis2-- cis4-- | % 4
  r4 cis2-- cis2-- cis4-- | % 5
  r4 a,2-- a,2-- a,4-- | % 6
  r4 gis,2-- gis,2-- gis,4-- | % 7
  r4 a,2-- a,2-- a,4-- | % 8
  \break
  \key a \major \mark \default e4\p e4 e4 e4 e4 e4 \breathe | % 9
  gis4 gis4 gis4 gis4 gis4 gis4 | % 10
  a4 a4 a4 a4 a4 a4 \breathe | % 11
  gis4 gis4 gis4 gis4 gis4 gis4 | % 12
  a4\< a4 a4 e4 e4 e4 \breathe | % 13
  e4 e4 e4 e4 e4 e4 | % 14
  e4 e4 e4 e4 e4 e4 \breathe | % 15
  e4\! e4 e4 e4 e4 e4 | % 16
  \break
  \key fis \minor \mark \default R1*12/8 | % 17
  R1*12/8 | % 18
  R1*12/8 | % 19
  R1*12/8 | % 20
  R1*12/8 | % 21
  R1*12/8 | % 22
  R1*12/8 | % 23
  R1*12/8 | % 24
  \break
  \mark \default fis4 fis4 fis4 a4 a4 a4 | % 25
  a4 a4 fis4 fis4 fis4 fis4 \breathe | % 26
  e4 e4 e4 gis4 gis4 gis4 | % 27
  a4 a4 a4 a4 a4 a4 \breathe | % 28
  fis4\> fis4 fis4 a4 a4 a4 | % 29
  gis4 gis4 gis4 e4 e4 e4 \breathe | % 30
  eis4^\markup { \italic "rit." } eis4 eis4 eis4 eis4 eis4 | % 31
  a4\!\mp a4 a4 a4 a4 a4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \major \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ais,4-.\mp r4 ais,4-. | % 9
  r4 b,4-. r4 b,4-. | % 10
  r4 ais,4-. r4 ais,4-. | % 11
  r4 cis4-. r4 cis4-. | % 12
  r4 cis4-.\< r4 cis4-. | % 13
  r4 dis4-. r4 dis4-. | % 14
  r4 dis4-. r4 dis4-. | % 15
  r4 eis4-.\! r4 eis4-. | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default fis8\mf gis16 fis16 gis8 fis16 eis16 gis2 | % 17
  fis2 eis8 eis8 fis4 | % 18
  fis4. ais8 gis2 \breathe | % 19
  gis4 eis4 eis4 fis8 eis8 | % 20
  fis4\< ais16 gis16 eis16 fis16 eis4 fis4 | % 21
  fis8 eis4 eis4 fis4 eis8 \breathe | % 22
  gis4. eis8 eis2 | % 23
  eis4.\! eis8 eis2 | % 24
  \break
  \mark \default fis2\f \breathe dis4 dis4 | % 25
  dis1 | % 26
  dis4 dis4 eis2 \breathe | % 27
  eis4 dis4 eis4 fis4 | % 28
  fis2\> dis4 fis4 | % 29
  fis1 \breathe | % 30
  gis1^\markup { \italic "rit." } | % 31
  fis1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key dis \minor \tempo "Allegro" 4 = 82 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default fis8-.\mp eis16-. fis16-. gis8-. fis16-. gis16-. ais2 | % 9
  b4-. gis4-. gis2 | % 10
  gis4-. eis8-. fis4-. ais4. | % 11
  ais8-. fis8-. eis16-. fis16-. eis16-. cisis16-. b,2 \breathe | % 12
  fis2\< dis2 | % 13
  dis4-. cis4-. dis8-. cis8-. dis4-. | % 14
  eis4-. dis4-. cis4-. dis8-. cis8-. | % 15
  \tuplet 3/2 { cisis4-.\! dis8-. } fis4-. gis2 \breathe | % 16
  \break
  \mark \default fis8-.\mf eis16-. fis16-. gis8-. fis16-. gis16-. ais2 | % 17
  b4-. gis4-. gis2 | % 18
  gis4-. eis8-. fis4-. ais4. | % 19
  ais8-. fis8-. eis16-. fis16-. eis16-. cisis16-. b,2 \breathe | % 20
  fis2\< dis2 | % 21
  dis4-. cis4-. dis8-. cis8-. dis4-. | % 22
  eis4-. dis4-. cis4-. dis8-. cis8-. | % 23
  \tuplet 3/2 { cisis4-.\! dis8-. } fis4-. gis2 \breathe | % 24
  \break
  \mark \default fis8-.\f eis16-. fis16-. gis8-. fis16-. gis16-. ais2 | % 25
  b4-. gis4-. gis2 | % 26
  gis4-. eis8-. fis4-. ais4. | % 27
  ais8-. fis8-. eis16-. fis16-. eis16-. cisis16-. b,2 \breathe | % 28
  ais,2\> \tuplet 3/2 { b,4-. ais,8-. } b,4-. | % 29
  b,4-. gis,4-. b,8.-. gis,16-. b,4-. | % 30
  \tuplet 3/2 { cisis4-.^\markup { \italic "rit." } dis8-. } eis4-. dis2 | % 31
  dis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key cis \minor \tempo "Allegretto" 4. = 74 \mark \default r8 e8-.\mf e8-. r8 e8-. e8-. | % 1
  r8 e8-. e8-. r8 e8-. e8-. | % 2
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 3
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 4
  r8 e8-. e8-. r8 e8-. e8-. | % 5
  r8 e8-. e8-. r8 e8-. e8-. | % 6
  r8 dis8-. dis8-. r8 dis8-. dis8-. | % 7
  r8 e8-. e8-. r8 e8-. e8-. | % 8
  \break
  \key e \major \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  R1*6/8 | % 16
  \break
  \key cis \minor \tempo "Più mosso" 4. = 79 \mark \default e4\f e4 e4 | % 17
  fis4 fis4 a4 | % 18
  gis4 gis4 gis4 | % 19
  gis4 gis4 fis4 | % 20
  e4\< e4 e4 | % 21
  fis4 fis4 a4 \breathe | % 22
  fis4 fis4 a4 | % 23
  dis4\! dis4 dis4 | % 24
  \break
  \mark \default e4\mf e4 gis4 | % 25
  gis4 gis4 e4 | % 26
  fis4 fis4 a4 | % 27
  a4 a4 fis4 \breathe | % 28
  e4\> e4 e4 | % 29
  dis4 dis4 fis4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 | % 31
  e4\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \major \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key e \major \mark \default e4\mp e4 e4 e4 | % 9
  gis1-- | % 10
  a2-- \breathe fis4 fis4 | % 11
  fis4 fis4 dis4 dis4 | % 12
  e2--\< e4 e4 \breathe | % 13
  e4 e4 e4 a4 | % 14
  a4 a4 e2-- | % 15
  gis2--\! \breathe gis4 gis4 | % 16
  \break
  \key b \major \mark \default ais2--\f ais2-- | % 17
  ais1-- \breathe | % 18
  dis2-- fis4 fis4 | % 19
  e4 e4 gis2-- | % 20
  dis2--\< \breathe fis4 fis4 | % 21
  fis4 fis4 dis4 dis4 | % 22
  e4 gis4 gis2-- \breathe | % 23
  ais2--\! ais4 ais4 | % 24
  \break
  \mark \default fis4\mf fis4 fis4 fis4 | % 25
  dis1-- \breathe | % 26
  fis2-- ais4 ais4 | % 27
  e4 e4 gis2-- | % 28
  e1--\> \breathe | % 29
  gis2-- gis4 gis4 | % 30
  ais4^\markup { \italic "rit." } ais4 ais2-- | % 31
  dis2--\!\mp \breathe dis4 dis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Bossa nova" 4 = 112 \mark \default r8 gis8-.\mf r8 gis8-. r8 gis8-. r8 gis8-. | % 1
  r8 fisis8-. r8 fisis8-. r4 fisis4-. | % 2
  r8 gis8-. r8 gis8-. r8 gis8-. r8 gis8-. | % 3
  r8 gis8-. r8 gis8-. r4 gis4-. | % 4
  r8 gis8-. r8 gis8-. r8 gis8-. r8 gis8-. | % 5
  r8 gis8-. r8 gis8-. r4 gis4-. | % 6
  r8 fisis8-. r8 fisis8-. r8 fisis8-. r8 fisis8-. | % 7
  r8 b8-. r8 b8-. r4 b4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 112 \mark \default gis4\mp gis4 gis4 | % 9
  fisis4 ais4 fisis4 | % 10
  ais4 ais4 fisis4 | % 11
  gis4 e4 gis4 | % 12
  fisis4\< fisis4 fisis4 | % 13
  ais4 fisis4 ais4 \breathe | % 14
  gis4 gis4 gis4 | % 15
  fisis4\! fisis4 fisis4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 120 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default dis4\f dis4 dis4 dis4 | % 25
  fisis4 fisis4 fisis2-- | % 26
  fisis2-- fisis4 fisis4 | % 27
  dis4 dis4 dis4 dis4 | % 28
  gis2--\> \breathe e4 e4 | % 29
  ais4 ais4 fis4 fis4 | % 30
  fisis4^\markup { \italic "rit." } fisis4 fisis2-- | % 31
  dis2--\!\mp dis4 dis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key fis \minor \tempo "Moderato" 4 = 74 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default a1~--\mp a4 | % 9
  b1~-- b4 | % 10
  gis1~-- gis4 \breathe | % 11
  a1~-- a4 | % 12
  a1~--\< a4 | % 13
  b1~-- b4 \breathe | % 14
  gis1~-- gis4 | % 15
  gis1~--\! gis4 | % 16
  \break
  \mark \default fis2\mf \breathe e4 gis8 a8 b4 | % 17
  b4 gis8 a4 gis8 a2 | % 18
  b4 b4 a4 a2 \breathe | % 19
  a4. b8 a4 gis2 | % 20
  a2\< a4 cis'8 a8 fis4 | % 21
  fis4. gis8 fis4 gis2 \breathe | % 22
  gis2 b2. | % 23
  gis4\! b4 cis'4 b4 cis'4 | % 24
  \break
  \mark \default fis4\f gis4 gis4 e4 cis4 \breathe | % 25
  d2 fis2. | % 26
  gis2 e4 cis4 cis4 | % 27
  cis2 \breathe d4 d2 | % 28
  d2\> e4 fis4 fis4 | % 29
  fis4 gis4 gis4 fis4 a4 \breathe | % 30
  gis4^\markup { \italic "rit." } fis4 eis4 d4 fis4 | % 31
  fis1~\!\mp fis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Lento" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default ees4\p ees4 ees4 ees4 | % 9
  f4 f4 f2-- | % 10
  bes2-- \breathe bes4 g4 | % 11
  aes4 aes4 aes4 aes4 | % 12
  g2--\< g4 bes4 \breathe | % 13
  aes4 aes4 aes4 f4 | % 14
  aes4 aes4 aes2-- | % 15
  aes2--\! \breathe aes4 aes4 | % 16
  \break
  \key cis \major \tempo "Più mosso" 4 = 62 \mark \default dis2--\mp dis2-- | % 17
  fis4 fis4 fis2-- \breathe | % 18
  gis2-- gis4 gis4 | % 19
  ais4 ais4 ais4 ais4 | % 20
  ais1--\< \breathe | % 21
  fis4 fis4 fis4 gis4 | % 22
  eis4 eis4 eis2-- | % 23
  fis2--\! \breathe fis4 fis4 | % 24
  \break
  \mark \default eis4\p eis4 eis4 eis4 | % 25
  fis4 fis4 fis2-- \breathe | % 26
  gis2-- gis4 gis4 | % 27
  eis4 eis4 eis4 gis4 | % 28
  fis2--\> \breathe fis4 fis4 | % 29
  dis4 dis4 dis4 fis4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- \breathe | % 31
  eis2--\!\mp eis4 eis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegro" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default eis2.\mp gis4-. | % 9
  gis2 \tuplet 3/2 { ais4-. gis8-. } ais4-. | % 10
  \tuplet 3/2 { ais4-. bis8-. } gis4-. fis2 | % 11
  eis16-. fis16-. eis8-. cis4-. ais,2 \breathe | % 12
  eis4.\< dis8-. cis4-. dis4-. | % 13
  dis2. fis4-. | % 14
  fis4-. fis4-. dis8-. eis8-. fis4-. | % 15
  gisis4-.\! eis8.-. fis16-. eis2 \breathe | % 16
  \break
  \mark \default eis2.\mf gis4-. | % 17
  gis2 \tuplet 3/2 { ais4-. gis8-. } ais4-. | % 18
  \tuplet 3/2 { ais4-. bis8-. } gis4-. fis2 | % 19
  eis16-. fis16-. eis8-. cis4-. ais,2 \breathe | % 20
  eis4.\< dis8-. cis4-. dis4-. | % 21
  dis2. fis4-. | % 22
  fis4-. fis4-. dis8-. eis8-. fis4-. | % 23
  gisis4-.\! eis8.-. fis16-. eis2 \breathe | % 24
  \break
  \mark \default eis2.\f gis4-. | % 25
  gis2 \tuplet 3/2 { ais4-. gis8-. } ais4-. | % 26
  \tuplet 3/2 { ais4-. bis8-. } gis4-. fis2 | % 27
  eis16-. fis16-. eis8-. cis4-. ais,2 \breathe | % 28
  ais,4.\> gis,8-. fis,4-. ais,4-. | % 29
  ais,4-. cis8-. dis4-. bis,8-. cis4-. | % 30
  bis,4-.^\markup { \italic "rit." } cis4-. bis,4-. \tuplet 3/2 { dis8-. bis,8-. ais,8-. } | % 31
  ais,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key b \major \tempo "Vivace" 4 = 104 \mark \default fis4--\mf fis2-- fis4-- r4 | % 1
  gis4-- gis2-- gis4-- r4 | % 2
  gis4-- gis2-- gis4-- r4 | % 3
  fis4-- fis2-- fis4-- r4 | % 4
  e4-- e2-- e4-- r4 | % 5
  dis4-- dis2-- dis4-- r4 | % 6
  cis4-- cis2-- cis4-- r4 | % 7
  dis4-- dis2-- dis4-- r4 | % 8
  \break
  \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \tempo "Più mosso" 4 = 112 \mark \default ais4 ais4 ais4 ais4 ais4 | % 17
  ais4 ais4 ais4 ais4 ais4 | % 18
  fis4 fis4 fis4 fis4 dis4 | % 19
  dis4 dis4 dis4 dis4 dis4 \breathe | % 20
  e4\< e4 e4 e4 gis4 | % 21
  ais4 ais4 ais4 ais4 ais4 | % 22
  dis4 dis4 dis4 dis4 dis4 | % 23
  e4\! e4 e4 e4 e4 \breathe | % 24
  \break
  \mark \default dis4\f dis4 dis4 dis4 dis4 | % 25
  gis4 gis4 gis4 gis4 gis4 | % 26
  e4 e4 e4 e4 e4 | % 27
  fis4 fis4 fis4 fis4 fis4 \breathe | % 28
  dis4\> dis4 dis4 dis4 dis4 | % 29
  gis4 gis4 e4 e4 e4 | % 30
  ais4^\markup { \italic "rit." } ais4 ais4 ais4 ais4 | % 31
  dis4\!\mp dis4 dis4 dis4 dis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key fis \major \tempo "Jig tempo" 4. = 62 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key b \major \mark \default dis4\mp dis4 fis4 | % 9
  gis4 gis4 gis4 | % 10
  ais4 ais4 ais4 | % 11
  dis4 dis4 fis4 | % 12
  fis4\< fis4 ais4 \breathe | % 13
  dis4 dis4 fis4 | % 14
  fis4 fis4 fis4 | % 15
  dis4\! dis4 dis4 | % 16
  \break
  \key fis \major \mark \default dis4\f dis4 fis4 | % 17
  ais4 fis4 ais4 \breathe | % 18
  eis4 eis4 gis4 | % 19
  eis4 gis4 eis4 | % 20
  fis4\< fis4 dis4 | % 21
  eis4 eis4 eis4 | % 22
  dis4 dis4 dis4 \breathe | % 23
  eis4\! eis4 eis4 | % 24
  \break
  \mark \default fis4\mf fis4 fis4 | % 25
  fis4 fis4 fis4 | % 26
  eis4 eis4 eis4 | % 27
  eis4 eis4 gis4 \breathe | % 28
  fis4\> fis4 ais4 | % 29
  gis4 gis4 dis4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis4 | % 31
  ais4\!\mp ais4 ais4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key dis \minor \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default dis2.--\mp | % 9
  dis2.-- | % 10
  cis2.-- | % 11
  cis2.-- \breathe | % 12
  dis2.--\< | % 13
  dis2.-- | % 14
  cisis2.-- | % 15
  cisis2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default ais,4\mf b,8 ais,16 b,16 gis,4 | % 17
  \tuplet 3/2 { gis,4 b,8 } ais,4 b,4 | % 18
  cis4 ais,8 gis,16 ais,16 b,4 | % 19
  ais,4 gis,8 ais,16 b,16 gis,4 \breathe | % 20
  fis,16\< ais,16 b,16 cis16 dis4 b,4 | % 21
  b,4 cis2 | % 22
  cisis8 b,16 dis16 eis4 cisis4 | % 23
  cisis4\! ais,8. cisis16 ais,4 \breathe | % 24
  \break
  \mark \default ais,4\f ais,2 | % 25
  b,4 cis2 | % 26
  cis2. | % 27
  cis4 dis4 dis4 \breathe | % 28
  dis2.\> | % 29
  dis2 eis4 | % 30
  eis4^\markup { \italic "rit." } dis2 | % 31
  dis2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Allegretto" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default b4-.\mp a4-. gis8-. fis8-. e4-. | % 9
  e8-. dis16-. fis16-. gis4-. a2 | % 10
  a8-. cis'8-. b8-. a8-. gis2 | % 11
  fis4-. e4-. dis8-. dis8-. e4-. \breathe | % 12
  e8-.\< fis8-. gis4-. b2 | % 13
  cis'16-. b16-. cis'8-. dis'4-. cis'2 | % 14
  cis'4-. b8.-. cis'16-. b2 | % 15
  b4-.\! gis8.-. a16-. b2 \breathe | % 16
  \break
  \mark \default b4-.\mf a4-. gis8-. fis8-. e4-. | % 17
  e8-. dis16-. fis16-. gis4-. a2 | % 18
  a8-. cis'8-. b8-. a8-. gis2 | % 19
  fis4-. e4-. dis8-. dis8-. e4-. \breathe | % 20
  e8-.\< fis8-. gis4-. b2 | % 21
  cis'16-. b16-. cis'8-. dis'4-. cis'2 | % 22
  cis'4-. b8.-. cis'16-. b2 | % 23
  b4-.\! gis8.-. a16-. b2 \breathe | % 24
  \break
  \mark \default b4-.\f a4-. gis8-. fis8-. e4-. | % 25
  e8-. dis16-. fis16-. gis4-. a2 | % 26
  a8-. cis'8-. b8-. a8-. gis2 | % 27
  fis4-. e4-. dis8-. dis8-. e4-. \breathe | % 28
  e4-.\> dis4-. e8-. fis8-. e4-. | % 29
  e4-. dis16-. dis16-. fis16-. gis16-. a4-. b4-. | % 30
  b2^\markup { \italic "rit." } cis'4-. dis'4-. | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Allegretto" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default ees2--\mp ees2-- | % 9
  ees4 ees4 g2-- | % 10
  aes2-- f4 f4 | % 11
  f4 f4 f4 aes4 \breathe | % 12
  aes1--\< | % 13
  f4 f4 aes4 aes4 | % 14
  aes4 f4 f2-- | % 15
  ees2--\! ees4 ees4 \breathe | % 16
  \break
  \key cis \major \tempo "Più mosso" 4 = 103 \mark \default eis2--\mf eis2-- | % 17
  eis4 eis4 eis2-- | % 18
  fis2-- dis4 dis4 | % 19
  dis4 dis4 fis4 fis4 \breathe | % 20
  gis1--\< | % 21
  fis4 fis4 gis4 gis4 | % 22
  eis4 eis4 eis2-- | % 23
  fis2--\! fis4 fis4 \breathe | % 24
  \break
  \mark \default gis4\f gis4 gis4 gis4 | % 25
  ais1-- | % 26
  gis2-- fis4 fis4 | % 27
  dis4 dis4 dis2-- \breathe | % 28
  eis1--\> | % 29
  dis2-- dis4 fis4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- | % 31
  eis2--\!\mp eis4 eis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key dis \minor \tempo "Adagio" 4 = 58 \mark \default r4 fis2--\pp | % 1
  r4 fis2-- | % 2
  r4 eis2-- | % 3
  r4 ais2-- | % 4
  r4 gis2-- | % 5
  r4 fis2-- | % 6
  r4 eis2-- | % 7
  r4 fis2-- | % 8
  \break
  \key fis \major \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \key dis \minor \mark \default fis4\mp ais4 ais4 | % 17
  gis4 gis4 gis4 | % 18
  ais4 ais4 ais4 \breathe | % 19
  gis4 ais4 gis4 | % 20
  ais4\< ais4 fis4 | % 21
  dis4 dis4 dis4 \breathe | % 22
  dis4 dis4 dis4 | % 23
  eis4\! eis4 eis4 | % 24
  \break
  \mark \default eis4\p eis4 eis4 \breathe | % 25
  fis4 fis4 fis4 | % 26
  eis4 eis4 gis4 | % 27
  ais4 ais4 ais4 \breathe | % 28
  dis4\> fis4 fis4 | % 29
  eis4 gis4 gis4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis4 \breathe | % 31
  fis4\!\mp fis4 fis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Tempo di marcia" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 106 \mark \default e4\f e4 gis4 | % 9
  a4 a4 a4 | % 10
  dis4 dis4 fis4 | % 11
  gis4 gis4 gis4 | % 12
  e4\< e4 gis4 | % 13
  e4 a4 a4 \breathe | % 14
  a4 a4 fis4 | % 15
  dis4\! dis4 dis4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 114 \mark \default fis2-- dis2-- | % 17
  gis1-- | % 18
  gis2-- e4 e4 \breathe | % 19
  a4 a4 a2-- | % 20
  fis1--\< | % 21
  gis2-- e4 e4 | % 22
  a4 a4 fis2-- | % 23
  dis2--\! \breathe dis4 dis4 | % 24
  \break
  \mark \default e2--\ff e2-- | % 25
  a1-- | % 26
  a2-- fis4 fis4 | % 27
  gis4 gis4 e2-- \breathe | % 28
  e2--\> a4 a4 | % 29
  fis4 fis4 a4 a4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- | % 31
  gis2--\!\mp gis4 gis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Adagio" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 eis4-.\mp r4 eis4-. | % 9
  r4 fis4-. r4 fis4-. | % 10
  r4 eis4-. r4 eis4-. | % 11
  r4 gis4-. r4 gis4-. | % 12
  r4 gis4-.\< r4 gis4-. | % 13
  r4 ais4-. r4 ais4-. | % 14
  r4 ais4-. r4 ais4-. | % 15
  r4 bis4-.\! r4 bis4-. | % 16
  \break
  \mark \default eis2\mf dis4 eis4 | % 17
  fis4 eis4 dis4 eis8 eis8 | % 18
  eis2. \breathe dis4 | % 19
  dis2 dis2 | % 20
  eis8\< gis16 fis16 dis8 dis16 eis16 fis2 | % 21
  fis2 ais8 cis'8 bis4 \breathe | % 22
  ais8 fis8 gis8 bis8 dis'2 | % 23
  dis'8\! fis'16 eis'16 dis'8 eis'16 cis'16 dis'2 | % 24
  \break
  \mark \default gis,2\f fis,2 \breathe | % 25
  fis,4 gis,4 ais,2 | % 26
  ais,1 | % 27
  gis,1 \breathe | % 28
  gis,2\> ais,4 bis,4 | % 29
  cis4 ais,4 bis,4 cis4 | % 30
  bis,2^\markup { \italic "rit." } ais,4 bis,4 \breathe | % 31
  cis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ais \minor \tempo "Allegro" 4. = 70 \mark \default r8 cis8-.\mf cis8-. r8 cis8-. cis8-. | % 1
  r8 dis8-. dis8-. r8 dis8-. dis8-. | % 2
  r8 eis8-. eis8-. r8 eis8-. eis8-. | % 3
  r8 dis8-. dis8-. r8 dis8-. dis8-. | % 4
  r8 cis8-. cis8-. r8 cis8-. cis8-. | % 5
  r8 dis8-. dis8-. r8 dis8-. dis8-. | % 6
  r8 dis8-. dis8-. r8 dis8-. dis8-. | % 7
  r8 cis8-. cis8-. r8 cis8-. cis8-. \breathe | % 8
  \break
  \key cis \major \mark \default gis4\mp gis4 eis4 | % 9
  dis4 dis4 fis4 | % 10
  ais4 ais4 fis4 | % 11
  eis4 eis4 gis4 | % 12
  gis4\< gis4 eis4 | % 13
  eis4 eis4 gis4 | % 14
  gis4 gis4 gis4 \breathe | % 15
  eis4\! eis4 eis4 | % 16
  \break
  \key ais \minor \tempo "Più mosso" 4. = 75 \mark \default R1*6/8 | % 17
  R1*6/8 | % 18
  R1*6/8 | % 19
  R1*6/8 | % 20
  R1*6/8 | % 21
  R1*6/8 | % 22
  R1*6/8 | % 23
  R1*6/8 | % 24
  \break
  \mark \default gisis4\mf gisis4 gisis4 | % 25
  eis4 eis4 eis4 | % 26
  dis4 dis4 dis4 | % 27
  eis4 eis4 eis4 | % 28
  ais4\> ais4 fis4 | % 29
  gis4 gis4 gis4 | % 30
  gisis4^\markup { \italic "rit." } gisis4 gisis4 \breathe | % 31
  eis4\!\mp eis4 eis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key cis \minor \tempo "Allegretto" 4 = 90 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default cis8-.\mp dis8-. cis16-. b,16-. b,16-. cis16-. b,2 | % 9
  a,4. b,8-. cis2 | % 10
  cis2 e2 | % 11
  dis2 bis,2 \breathe | % 12
  gis,2\< a,2 | % 13
  a,4-. \tuplet 3/2 { b,4-. cis8-. } b,4-. cis4-. | % 14
  cis4-. \tuplet 3/2 { b,4-. a,8-. } gis,4-. b,4-. | % 15
  bis,4.\! cis8-. cis4-. dis4-. \breathe | % 16
  \break
  \mark \default cis8-.\mf dis8-. cis16-. b,16-. b,16-. cis16-. b,2 | % 17
  a,4. b,8-. cis2 | % 18
  cis2 e2 | % 19
  dis2 bis,2 \breathe | % 20
  gis,2\< a,2 | % 21
  a,4-. \tuplet 3/2 { b,4-. cis8-. } b,4-. cis4-. | % 22
  cis4-. \tuplet 3/2 { b,4-. a,8-. } gis,4-. b,4-. | % 23
  bis,4.\! cis8-. cis4-. dis4-. \breathe | % 24
  \break
  \mark \default cis8-.\f dis8-. cis16-. b,16-. b,16-. cis16-. b,2 | % 25
  a,4. b,8-. cis2 | % 26
  cis2 e2 | % 27
  dis2 bis,2 \breathe | % 28
  cis4-.\> dis8-. dis4-. cis8-. dis4-. | % 29
  cis2 dis4-. e4-. | % 30
  dis16-.^\markup { \italic "rit." } bis,16-. gis,8-. a,4-. cis2 | % 31
  cis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \major \tempo "Waltz" 4 = 112 \mark \default r4 fis4-.\mp fis4-. | % 1
  r4 fis4-. fis4-. | % 2
  r4 gis4-. gis4-. | % 3
  r4 gis4-. gis4-. | % 4
  r4 ais4-. ais4-. | % 5
  r4 cis'4-. cis'4-. | % 6
  r4 b4-. b4-. | % 7
  r4 ais4-. ais4-. | % 8
  \break
  \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \tempo "Più mosso" 4 = 120 \mark \default ais4\f ais4 fis4 | % 17
  gis4 gis4 gis4 | % 18
  fis4 gis4 gis4 | % 19
  gis4 gis4 gis4 | % 20
  fis4\< ais4 ais4 | % 21
  dis4 dis4 dis4 | % 22
  dis4 dis4 dis4 \breathe | % 23
  eis4\! eis4 eis4 | % 24
  \break
  \mark \default eis4\mf eis4 gis4 | % 25
  fis4 dis4 fis4 | % 26
  gis4 eis4 eis4 | % 27
  ais4 ais4 ais4 | % 28
  fis4\> dis4 dis4 | % 29
  dis4 gis4 dis4 \breathe | % 30
  eis4^\markup { \italic "rit." } eis4 eis4 | % 31
  ais4\!\mp ais4 ais4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key b \major \tempo "Andante" 4 = 88 \mark \default r4 dis4-.\mf | % 1
  r4 dis4-. | % 2
  r4 cis4-. | % 3
  r4 cis4-. | % 4
  r4 dis4-. | % 5
  r4 dis4-. | % 6
  r4 e4-. | % 7
  r4 dis4-. | % 8
  \break
  \key e \major \mark \default R1*2/4 | % 9
  R1*2/4 | % 10
  R1*2/4 | % 11
  R1*2/4 | % 12
  R1*2/4 | % 13
  R1*2/4 | % 14
  R1*2/4 | % 15
  R1*2/4 | % 16
  \break
  \key b \major \mark \default gis4 e4 | % 17
  e4 gis4 | % 18
  ais4 ais4 | % 19
  fis4 e4 | % 20
  dis4\< gis4 | % 21
  gis4 gis4 | % 22
  e4 gis4 | % 23
  ais4\! ais4 \breathe | % 24
  \break
  \mark \default dis4\f fis4 | % 25
  fis4 dis4 | % 26
  fis4 dis4 | % 27
  e4 e4 | % 28
  dis4\> dis4 | % 29
  gis4 gis4 | % 30
  ais4^\markup { \italic "rit." } ais4 | % 31
  dis4\!\mp dis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Moderato" 4 = 66 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default gis1~--\mp gis4 | % 9
  gis1~-- gis4 | % 10
  gis1~-- gis4 \breathe | % 11
  fisis1~-- fisis4 | % 12
  gis1~--\< gis4 | % 13
  gis1~-- gis4 \breathe | % 14
  gis1~-- gis4 | % 15
  fisis1~--\! fisis4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default gis4.\mf fis8 gis4 gis4 fis4 \breathe | % 17
  e2. fis2 | % 18
  e8 fis8 e4 dis4 dis2 | % 19
  dis2. \breathe dis2 | % 20
  dis4\< dis8 dis4 fis8 gis2 | % 21
  gis4 e8 dis8 dis4 dis2 | % 22
  e4 dis8 dis16 dis16 dis4 fis2 \breathe | % 23
  fisis8\! gis4 ais8 gis4 fisis2 | % 24
  \break
  \mark \default b,2.\f cis2 | % 25
  b,4 gis,4 ais,4 b,2 \breathe | % 26
  cis2 dis2. | % 27
  dis4 e4 dis4 fisis2 | % 28
  gis2\> fis2. \breathe | % 29
  gis2 fis4 ais4 ais4 | % 30
  ais2^\markup { \italic "rit." } b4 gis2 | % 31
  gis1~\!\mp gis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \major \tempo "Moderato" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default \tuplet 3/2 { fis8-.\mp e8-. dis8-. } e4-. fis2 | % 9
  fis8-. e8-. gis4-. e2 | % 10
  e2 fis4-. e4-. | % 11
  fis4-. dis4-. cis8-. dis8-. e4-. | % 12
  dis,4-.\< \tuplet 3/2 { dis,4-. dis,8-. } dis,4-. e,4-. \breathe | % 13
  fis,2 \tuplet 3/2 { dis,4-. fis,8-. } ais,4-. | % 14
  b,4-. cis8.-. dis16-. cis2 | % 15
  cis8-.\! b,16-. cis16-. dis4-. e2 | % 16
  \break
  \mark \default \tuplet 3/2 { fis8-.\mf e8-. dis8-. } e4-. fis2 | % 17
  fis8-. e8-. gis4-. e2 \breathe | % 18
  e2 fis4-. e4-. | % 19
  fis4-. dis4-. cis8-. dis8-. e4-. | % 20
  dis,4-.\< \tuplet 3/2 { dis,4-. dis,8-. } dis,4-. e,4-. | % 21
  fis,2 \tuplet 3/2 { dis,4-. fis,8-. } ais,4-. | % 22
  b,4-. cis8.-. dis16-. cis2 \breathe | % 23
  cis8-.\! b,16-. cis16-. dis4-. e2 | % 24
  \break
  \mark \default \tuplet 3/2 { fis8-.\f e8-. dis8-. } e4-. fis2 | % 25
  fis8-. e8-. gis4-. e2 | % 26
  e2 fis4-. e4-. | % 27
  fis4-. dis4-. cis8-. dis8-. e4-. \breathe | % 28
  dis4-.\> cis4-. cis8-. dis8-. cis4-. | % 29
  b,4-. cis8-. dis16-. e16-. cis2 | % 30
  cis4-.^\markup { \italic "rit." } ais,4-. gis,8-. fis,16-. gis,16-. ais,4-. | % 31
  b,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \major \tempo "Bossa nova" 4 = 102 \mark \default r8 ais,8-.\mf r8 ais,8-. r8 ais,8-. r8 ais,8-. | % 1
  r8 ais,8-. r8 ais,8-. r4 ais,4-. | % 2
  r8 b,8-. r8 b,8-. r8 b,8-. r8 b,8-. | % 3
  r8 cis8-. r8 cis8-. r4 cis4-. | % 4
  r8 ais,8-. r8 ais,8-. r8 ais,8-. r8 ais,8-. | % 5
  r8 ais,8-. r8 ais,8-. r4 ais,4-. | % 6
  r8 b,8-. r8 b,8-. r8 b,8-. r8 b,8-. | % 7
  r8 ais,8-. r8 ais,8-. r4 ais,4-. | % 8
  \break
  \key cis \major \mark \default eis2--\mp eis2-- | % 9
  fis1-- | % 10
  fis2-- fis4 fis4 | % 11
  gis4 gis4 gis2-- | % 12
  eis1--\< \breathe | % 13
  dis2-- dis4 gis4 | % 14
  gis4 gis4 gis2-- | % 15
  eis2--\! eis4 eis4 | % 16
  \break
  \key fis \major \tempo "Più mosso" 4 = 110 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default fis2--\f fis2-- | % 25
  ais1-- | % 26
  eis2-- eis4 eis4 | % 27
  gis4 gis4 gis4 gis4 | % 28
  fis2--\> ais4 ais4 \breathe | % 29
  gis4 gis4 dis4 dis4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis2-- | % 31
  ais2--\!\mp ais4 ais4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key a \major \tempo "Allegretto" 4. = 74 \mark \default r8 cis8-.\mf cis8-. r8 cis8-. cis8-. | % 1
  r8 cis8-. cis8-. r8 cis8-. cis8-. | % 2
  r8 d8-. d8-. r8 d8-. d8-. | % 3
  r8 d8-. d8-. r8 d8-. d8-. | % 4
  r8 cis8-. cis8-. r8 cis8-. cis8-. | % 5
  r8 cis8-. cis8-. r8 cis8-. cis8-. | % 6
  r8 d8-. d8-. r8 d8-. d8-. | % 7
  r8 cis8-. cis8-. r8 cis8-. cis8-. | % 8
  \break
  \key d \major \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  R1*6/8 | % 16
  \break
  \key a \major \mark \default a4\f a4 fis4 | % 17
  a4 a4 fis4 | % 18
  e4 e4 e4 | % 19
  e4 e4 e4 | % 20
  a4\< a4 a4 | % 21
  gis4 gis4 gis4 | % 22
  fis4 fis4 fis4 \breathe | % 23
  gis4\! gis4 gis4 | % 24
  \break
  \mark \default e4\mf e4 a4 | % 25
  a4 a4 a4 | % 26
  a4 a4 fis4 | % 27
  gis4 gis4 gis4 | % 28
  a4\> a4 fis4 | % 29
  fis4 fis4 fis4 \breathe | % 30
  gis4^\markup { \italic "rit." } gis4 gis4 | % 31
  e4\!\mp e4 e4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Medium swing" 4 = 120 \mark \default r4 fis4-.\mf r4 fis4-. | % 1
  fis4.-- fis8-. r2 | % 2
  r4 g4-. r4 g4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 fis4-. r4 fis4-. | % 5
  fis4.-- fis8-. r2 | % 6
  r4 e4-. r4 e4-. | % 7
  fis4.-- fis8-. r2 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 120 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 129 \mark \default e2--\f e2-- | % 17
  g1-- | % 18
  a2-- fis4 fis4 | % 19
  g4 g4 g2-- | % 20
  a1--\< | % 21
  g4 g4 g4 g4 \breathe | % 22
  g4 g4 g2-- | % 23
  e2--\! e4 e4 | % 24
  \break
  \mark \default fis2--\mf fis2-- | % 25
  g1-- | % 26
  e2-- e4 g4 | % 27
  fis4 fis4 a2-- \breathe | % 28
  g1--\> | % 29
  e2-- g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \major \tempo "Andante" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default fis2.--\mp | % 9
  gis2.-- | % 10
  gis2.-- | % 11
  ais2.-- \breathe | % 12
  b2.--\< | % 13
  b2.-- | % 14
  b2.-- | % 15
  cis'2.--\! \breathe | % 16
  \break
  \mark \default dis8.\mf e16 dis4 dis4 | % 17
  dis4 dis8 dis8 dis4 | % 18
  e4 dis8 dis16 dis16 e4 | % 19
  fis8. ais16 gis4 fis4 \breathe | % 20
  fis8.\< gis16 ais4 b4 | % 21
  b8 dis'16 e'16 fis'4 e'4 | % 22
  e'4 cis'8 dis'16 b16 dis'4 | % 23
  cis'2\! \breathe dis'8 b8 | % 24
  \break
  \mark \default b2.\f | % 25
  b2 gis4 | % 26
  gis4 ais4 gis4 | % 27
  fis2. \breathe | % 28
  fis4\> ais2 | % 29
  b2. | % 30
  cis'4^\markup { \italic "rit." } b2 | % 31
  b2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key e \major \tempo "Moderato" 4 = 90 \mark \default r4 gis4-.\mf r4 gis4-. r4 | % 1
  r4 a4-. r4 a4-. r4 | % 2
  r4 b4-. r4 b4-. r4 | % 3
  r4 gis4-. r4 gis4-. r4 | % 4
  r4 gis4-. r4 gis4-. r4 | % 5
  r4 a4-. r4 a4-. r4 | % 6
  r4 b4-. r4 b4-. r4 | % 7
  r4 b4-. r4 b4-. r4 | % 8
  \break
  \key b \major \mark \default fis4\mp fis4 fis4 fis4 fis4 | % 9
  gis4 gis4 e4 gis4 gis4 | % 10
  ais4 ais4 ais4 ais4 ais4 | % 11
  fis4 fis4 dis4 fis4 fis4 \breathe | % 12
  gis4\< gis4 gis4 gis4 gis4 | % 13
  gis4 gis4 e4 e4 e4 | % 14
  e4 e4 e4 gis4 gis4 | % 15
  dis4\! dis4 dis4 dis4 dis4 | % 16
  \break
  \key e \major \tempo "Più mosso" 4 = 97 \mark \default R1*5/4 | % 17
  R1*5/4 | % 18
  R1*5/4 | % 19
  R1*5/4 | % 20
  R1*5/4 | % 21
  R1*5/4 | % 22
  R1*5/4 | % 23
  R1*5/4 | % 24
  \break
  \mark \default e4\f e4 e4 e4 e4 | % 25
  e4 e4 fis4 a4 a4 | % 26
  dis4 dis4 dis4 dis4 dis4 | % 27
  gis4 gis4 gis4 gis4 gis4 \breathe | % 28
  a4\> a4 a4 a4 a4 | % 29
  fis4 fis4 fis4 a4 a4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis4 dis4 dis4 | % 31
  gis4\!\mp gis4 gis4 gis4 gis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Moderato" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default fis8-.\mp e4-. e4-. fis4-. fis8-. | % 9
  fis8-. e4-. gis8-. fis2 | % 10
  fis16-. a16-. fis8-. gis4-. fis2 | % 11
  gis4-. b4-. \tuplet 3/2 { cis'8-. eis'8-. fis'8-. } eis'4-. \breathe | % 12
  fis4-.\< e4-. fis8-. gis8-. a4-. | % 13
  a4-. cis'8-. a4-. gis8-. e4-. | % 14
  fis4-. gis8-. gis4-. fis4. | % 15
  gis2\! \breathe a4. gis8-. | % 16
  \break
  \mark \default fis8-.\mf e4-. e4-. fis4-. fis8-. | % 17
  fis8-. e4-. gis8-. fis2 | % 18
  fis16-. a16-. fis8-. gis4-. fis2 \breathe | % 19
  gis4-. b4-. \tuplet 3/2 { cis'8-. eis'8-. fis'8-. } eis'4-. | % 20
  fis4-.\< e4-. fis8-. gis8-. a4-. | % 21
  a4-. cis'8-. a4-. gis8-. e4-. | % 22
  fis4-. gis8-. gis4-. fis4. \breathe | % 23
  gis2\! a4. gis8-. | % 24
  \break
  \mark \default fis,8-.\f e,4-. e,4-. fis,4-. fis,8-. | % 25
  fis,8-. e,4-. gis,8-. fis,2 | % 26
  fis,16-. a,16-. fis,8-. gis,4-. fis,2 \breathe | % 27
  gis,4-. b,4-. \tuplet 3/2 { cis8-. eis8-. fis8-. } eis4-. | % 28
  fis16-.\> d16-. cis8-. b,4-. d2 | % 29
  d4. e8-. fis2 | % 30
  eis4-.^\markup { \italic "rit." } fis8-. d4-. fis8-. gis4-. \breathe | % 31
  fis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key fis \major \tempo "Adagio" 4 = 70 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default fis4\mp fis4 ais4 ais4 | % 9
  eis4 eis4 gis2-- | % 10
  fis2-- ais4 ais4 | % 11
  dis4 dis4 dis4 fis4 \breathe | % 12
  fis2--\< fis4 ais4 | % 13
  ais4 ais4 ais4 ais4 | % 14
  gis4 gis4 gis2-- | % 15
  eis2--\! \breathe eis4 eis4 | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default fis4\f fis4 dis4 dis4 | % 17
  dis4 dis4 dis2-- | % 18
  gis2-- eis4 eis4 \breathe | % 19
  ais4 ais4 ais4 ais4 | % 20
  ais2--\< ais4 ais4 | % 21
  fis4 fis4 fis4 fis4 | % 22
  gis4 gis4 gis2-- \breathe | % 23
  eis2--\! eis4 eis4 | % 24
  \break
  \mark \default fis4\mf fis4 ais4 ais4 | % 25
  gis1-- | % 26
  eis2-- \breathe gis4 gis4 | % 27
  fis4 fis4 fis2-- | % 28
  fis2--\> dis4 dis4 | % 29
  dis4 dis4 dis4 dis4 \breathe | % 30
  eis4^\markup { \italic "rit." } eis4 eis2-- | % 31
  ais2--\!\mp ais4 ais4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key dis \minor \tempo "Rhumba" 4 = 114 \mark \default r8 ais8-.\mf r8 ais8-. r8 ais8-. r8 ais8-. | % 1
  r8 ais8-. r8 ais8-. r4 ais4-. | % 2
  r8 gis8-. r8 gis8-. r8 gis8-. r8 gis8-. | % 3
  r8 ais8-. r8 ais8-. r4 ais4-. | % 4
  r8 ais8-. r8 ais8-. r8 ais8-. r8 ais8-. | % 5
  r8 ais8-. r8 ais8-. r4 ais4-. | % 6
  r8 gis8-. r8 gis8-. r8 gis8-. r8 gis8-. | % 7
  r8 fis8-. r8 fis8-. r4 fis4-. | % 8
  \break
  \key fis \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key dis \minor \mark \default eis2-- gis2-- | % 17
  fis4 fis4 fis2-- | % 18
  gis2-- gis4 gis4 | % 19
  ais4 ais4 ais2-- | % 20
  ais1--\< \breathe | % 21
  ais4 ais4 fis4 fis4 | % 22
  gis4 gis4 gis2-- | % 23
  eis2--\! eis4 eis4 | % 24
  \break
  \mark \default dis2--\f fis2-- | % 25
  fis4 fis4 fis2-- \breathe | % 26
  gis2-- eis4 eis4 | % 27
  eis4 eis4 eis4 eis4 | % 28
  dis1--\> | % 29
  eis2-- eis4 gis4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- \breathe | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 gis,4-.\mp r4 gis,4-. | % 9
  r4 a,4-. r4 a,4-. | % 10
  r4 b,4-. r4 b,4-. | % 11
  r4 b,4-. r4 b,4-. | % 12
  r4 cis4-.\< r4 cis4-. | % 13
  r4 cis4-. r4 cis4-. | % 14
  r4 dis4-. r4 dis4-. | % 15
  r4 dis4-.\! r4 dis4-. | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default e,4\mf gis,8. gis,16 a,2 | % 17
  a,4 gis,8. b,16 cis2 | % 18
  \tuplet 3/2 { dis4 dis8 } fis4 gis2 \breathe | % 19
  gis8 e8 dis4 b,2 | % 20
  cis2\< a,2 | % 21
  a,8 b,16 b,16 cis4 dis2 \breathe | % 22
  dis4 cis4 cis2 | % 23
  dis8\! e4 dis4 fis4 gis8 | % 24
  \break
  \mark \default cis1\f \breathe | % 25
  cis2 dis4 e4 | % 26
  dis1 | % 27
  e2 cis4 e4 \breathe | % 28
  e4\> fis4 e4 fis4 | % 29
  fis2 e2 | % 30
  dis2^\markup { \italic "rit." } bis,4 dis4 \breathe | % 31
  cis1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Allegro" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default eis16-.\mp fis16-. eis16-. dis16-. eis4-. dis2 | % 9
  dis4-. eis4-. gis4. gis8-. | % 10
  fis4-. dis8.-. dis16-. bis,2 | % 11
  bis,4-. ais,4-. gis,4-. \tuplet 3/2 { ais,8-. bis,8-. cis8-. \breathe } | % 12
  gis,2\< eis,4-. dis,4-. | % 13
  dis,8-. dis,4-. eis,8-. dis,2 | % 14
  fis,2 gis,2 | % 15
  gis,4-.\! ais,8-. bis,4-. cis8-. eis4-. \breathe | % 16
  \break
  \mark \default eis16-.\mf fis16-. eis16-. dis16-. eis4-. dis2 | % 17
  dis4-. eis4-. gis4. gis8-. | % 18
  fis4-. dis8.-. dis16-. bis,2 | % 19
  bis,4-. ais,4-. gis,4-. \tuplet 3/2 { ais,8-. bis,8-. cis8-. \breathe } | % 20
  gis,2\< eis,4-. dis,4-. | % 21
  dis,8-. dis,4-. eis,8-. dis,2 | % 22
  fis,2 gis,2 | % 23
  gis,4-.\! ais,8-. bis,4-. cis8-. eis4-. \breathe | % 24
  \break
  \mark \default eis16-.\f fis16-. eis16-. dis16-. eis4-. dis2 | % 25
  dis4-. eis4-. gis4. gis8-. | % 26
  fis4-. dis8.-. dis16-. bis,2 | % 27
  bis,4-. ais,4-. gis,4-. \tuplet 3/2 { ais,8-. bis,8-. cis8-. \breathe } | % 28
  cis4-.\> bis,4-. cis8.-. bis,16-. cis4-. | % 29
  cis16-. eis16-. gis8-. fis4-. eis2 | % 30
  dis4-.^\markup { \italic "rit." } eis8-. cis8-. dis4-. cis4-. | % 31
  cis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Tempo di marcia" 4 = 108 \mark \default r4 dis4-.\mf r4 dis4-. | % 1
  r4 dis4-. r4 dis4-. | % 2
  r4 e4-. r4 e4-. | % 3
  r4 dis4-. r4 dis4-. | % 4
  r4 dis4-. r4 dis4-. | % 5
  r4 dis4-. r4 dis4-. | % 6
  r4 dis4-. r4 dis4-. | % 7
  r4 dis4-. r4 dis4-. | % 8
  \break
  \key b \major \mark \default fis2--\f dis2-- | % 9
  fis1-- | % 10
  ais2-- fis4 ais4 | % 11
  ais4 ais4 ais2-- | % 12
  fis1--\< \breathe | % 13
  gis2-- e4 gis4 | % 14
  e4 e4 e2-- | % 15
  dis2--\! dis4 dis4 | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4 = 116 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default dis2--\ff dis2-- | % 25
  dis1-- | % 26
  e2-- gis4 gis4 | % 27
  ais4 fisis4 fisis2-- | % 28
  gis2--\> gis4 e4 | % 29
  ais4 ais4 ais4 fis4 \breathe | % 30
  fisis4^\markup { \italic "rit." } fisis4 fisis2-- | % 31
  dis2--\!\mp dis4 dis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Allegretto" 4 = 86 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key e \major \mark \default gis4\mp gis4 gis4 gis4 | % 9
  a1-- | % 10
  gis2-- gis4 gis4 | % 11
  fis4 dis4 dis2-- \breathe | % 12
  gis2--\< gis4 gis4 | % 13
  a2-- fis4 fis4 | % 14
  e4 e4 e2-- | % 15
  gis2--\! gis4 gis4 \breathe | % 16
  \break
  \key cis \minor \mark \default dis4\mf dis4 dis4 dis4 | % 17
  e1-- | % 18
  a2-- a4 a4 | % 19
  gis4 gis4 dis2-- \breathe | % 20
  fis1--\< | % 21
  e2-- e4 e4 | % 22
  fis4 fis4 a2-- | % 23
  dis2--\! dis4 dis4 \breathe | % 24
  \break
  \mark \default e4\f e4 e4 e4 | % 25
  dis1-- | % 26
  e2-- e4 e4 | % 27
  dis4 dis4 dis2-- \breathe | % 28
  e2--\> e4 e4 | % 29
  dis4 dis4 fis4 fis4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Allegro maestoso" 2 = 48 \mark \default eis2\f eis2 | % 1
  fis8 fis4. fis2 | % 2
  eis2 eis2 | % 3
  fis8 fis4. fis2 | % 4
  eis2 \breathe eis2 | % 5
  fis8 fis4. fis2 | % 6
  fis2 fis2 | % 7
  eis1 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 48 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 2 = 51 \mark \default dis4 dis4 dis4 dis4 | % 17
  dis4 dis4 dis2-- | % 18
  dis2-- dis4 dis4 | % 19
  fis4 fis4 gis2-- | % 20
  eis2--\< \breathe eis4 eis4 | % 21
  gis2-- gis4 gis4 | % 22
  fis4 fis4 dis2-- | % 23
  dis2--\! dis4 dis4 | % 24
  \break
  \mark \default eis4\ff eis4 eis4 eis4 \breathe | % 25
  fis1-- | % 26
  eis2-- eis4 eis4 | % 27
  dis4 dis4 dis2-- | % 28
  eis2--\> eis4 eis4 | % 29
  dis4 dis4 fis4 fis4 \breathe | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- | % 31
  eis2--\!\mp eis4 eis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key dis \minor \tempo "Moderato" 4 = 74 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default fis1~--\mp fis4 | % 9
  gis1~-- gis4 | % 10
  eis1~-- eis4 \breathe | % 11
  fis1~-- fis4 | % 12
  fis1~--\< fis4 | % 13
  gis1~-- gis4 \breathe | % 14
  eis1~-- eis4 | % 15
  eis1~--\! eis4 | % 16
  \break
  \mark \default dis8\mf eis4 fis8 gis4 gis2 \breathe | % 17
  gis4 eis4 fis4 eis2 | % 18
  eis2 fis4 dis8 fis8 fis4 | % 19
  fis4 eis4 eis4 gis2 \breathe | % 20
  fis4\< gis4 fis4 ais4 ais4 | % 21
  b8 cis'4 ais8 gis4 eis2 | % 22
  eis8 dis4 dis8 eis4 dis2 \breathe | % 23
  eis2\! dis2. | % 24
  \break
  \mark \default ais,2\f b,4 cis2 | % 25
  b,2 gis,2. \breathe | % 26
  gis,2 b,2. | % 27
  cis4 eis4 cis4 eis2 | % 28
  fis2.\> \breathe fis2 | % 29
  gis4 fis4 ais4 gis4 fis4 | % 30
  eis2^\markup { \italic "rit." } gis4 fis4 eis4 | % 31
  dis1~\!\mp dis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \major \tempo "Latin groove" 4 = 110 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key e \major \mark \default e4\mp e4 e4 e4 | % 9
  gis1-- | % 10
  fis2-- fis4 fis4 | % 11
  fis4 dis4 dis2-- | % 12
  gis2--\< gis4 e4 \breathe | % 13
  a4 a4 a4 fis4 | % 14
  e4 e4 e2-- | % 15
  gis2--\! gis4 gis4 | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 118 \mark \default e2--\mf e2-- | % 17
  e4 e4 e2-- \breathe | % 18
  fis2-- fis4 fis4 | % 19
  fis4 fis4 fis4 fis4 | % 20
  e1--\< | % 21
  e4 e4 e4 a4 | % 22
  fis4 fis4 fis2-- | % 23
  gis2--\! \breathe gis4 gis4 | % 24
  \break
  \mark \default e4\f e4 e4 e4 | % 25
  fis1-- | % 26
  e2-- e4 a4 | % 27
  a4 a4 a2-- | % 28
  a2--\> fis4 fis4 \breathe | % 29
  fis4 fis4 fis4 fis4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key fis \major \tempo "Allegro" 4 = 100 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default cis2\mp eis2 | % 9
  eis4-. eis8-. fis8-. eis4-. dis4-. | % 10
  dis4-. eis4-. dis16-. cis16-. dis8-. fis4-. | % 11
  fis16-. gis16-. fis8-. gis4-. fis2 | % 12
  ais,4-.\< b,4-. ais,4-. \tuplet 3/2 { gis,8-. fis,8-. dis,8-. \breathe } | % 13
  eis,4-. gis,4-. fis,4-. ais,8-. cis8-. | % 14
  dis4-. b,4-. b,4. cis8-. | % 15
  dis4.\! eis8-. cis4-. b,4-. | % 16
  \break
  \mark \default cis2\mf eis2 | % 17
  eis4-. eis8-. fis8-. eis4-. dis4-. \breathe | % 18
  dis4-. eis4-. dis16-. cis16-. dis8-. fis4-. | % 19
  fis16-. gis16-. fis8-. gis4-. fis2 | % 20
  ais,4-.\< b,4-. ais,4-. \tuplet 3/2 { gis,8-. fis,8-. dis,8-. } | % 21
  eis,4-. gis,4-. fis,4-. ais,8-. cis8-. | % 22
  dis4-. b,4-. b,4. cis8-. \breathe | % 23
  dis4.\! eis8-. cis4-. b,4-. | % 24
  \break
  \mark \default cis2\f eis2 | % 25
  eis4-. eis8-. fis8-. eis4-. dis4-. | % 26
  dis4-. eis4-. dis16-. cis16-. dis8-. fis4-. | % 27
  fis16-. gis16-. fis8-. gis4-. fis2 \breathe | % 28
  fis2.\> fis4-. | % 29
  fis4-. eis4-. gis4-. ais4-. | % 30
  gis2^\markup { \italic "rit." } \tuplet 3/2 { ais4-. gis8-. } eis4-. | % 31
  fis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key ais \minor \tempo "Andante" 4. = 36 \mark \default r4 cis2--\pp cis2-- cis4-- | % 1
  r4 cis2-- cis2-- cis4-- | % 2
  r4 eis2-- eis2-- eis4-- | % 3
  r4 dis2-- dis2-- dis4-- | % 4
  r4 cis2-- cis2-- cis4-- | % 5
  r4 cis2-- cis2-- cis4-- | % 6
  r4 bis,2-- bis,2-- bis,4-- | % 7
  r4 cis2-- cis2-- cis4-- | % 8
  \break
  \mark \default eis4\p eis4 eis4 gis4 gis4 gis4 \breathe | % 9
  dis4 dis4 dis4 dis4 dis4 dis4 | % 10
  dis4 dis4 dis4 dis4 dis4 dis4 \breathe | % 11
  dis4 dis4 dis4 fis4 ais4 ais4 | % 12
  ais4\< ais4 ais4 eis4 eis4 eis4 \breathe | % 13
  eis4 eis4 eis4 dis4 dis4 dis4 | % 14
  eis4 eis4 eis4 eis4 eis4 eis4 \breathe | % 15
  gisis4\! gisis4 gisis4 gisis4 gisis4 gisis4 | % 16
  \break
  \tempo "Più mosso" 4. = 38 \mark \default R1*12/8 | % 17
  R1*12/8 | % 18
  R1*12/8 | % 19
  R1*12/8 | % 20
  R1*12/8 | % 21
  R1*12/8 | % 22
  R1*12/8 | % 23
  R1*12/8 | % 24
  \break
  \mark \default eis4 eis4 eis4 eis4 eis4 eis4 | % 25
  dis4 dis4 dis4 dis4 dis4 dis4 \breathe | % 26
  eis4 eis4 eis4 eis4 eis4 eis4 | % 27
  fis4 fis4 ais4 ais4 ais4 fis4 \breathe | % 28
  ais4\> ais4 ais4 ais4 ais4 fis4 | % 29
  gis4 gis4 gis4 gis4 gis4 gis4 \breathe | % 30
  gisis4^\markup { \italic "rit." } gisis4 gisis4 gisis4 gisis4 gisis4 | % 31
  eis4\!\mp eis4 eis4 eis4 eis4 eis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \major \tempo "March" 4 = 106 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \key a \major \mark \default e4\f a4 a4 a4 | % 9
  fis1-- | % 10
  gis2-- gis4 gis4 | % 11
  a4 a4 a2-- | % 12
  a2--\< fis4 fis4 \breathe | % 13
  fis4 fis4 fis4 fis4 | % 14
  a4 a4 fis2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \key e \major \mark \default gis4 gis4 gis4 gis4 | % 17
  e1-- \breathe | % 18
  a2-- fis4 fis4 | % 19
  dis4 dis4 dis2-- | % 20
  fis2--\< fis4 fis4 | % 21
  e2-- e4 e4 | % 22
  a4 a4 fis2-- \breathe | % 23
  dis2--\! dis4 dis4 | % 24
  \break
  \mark \default e4\ff e4 e4 e4 | % 25
  fis1-- | % 26
  dis2-- fis4 fis4 | % 27
  e4 e4 e2-- \breathe | % 28
  e2--\> a4 a4 | % 29
  fis4 fis4 a4 a4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- | % 31
  gis2--\!\mp gis4 gis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \minor \tempo "Andante" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default cis2.--\mp | % 9
  d2.-- | % 10
  e2.-- | % 11
  e2.-- \breathe | % 12
  fis2.--\< | % 13
  fis2.-- | % 14
  eis2.-- | % 15
  eis2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default cis4\mf d8 cis4 d8 | % 17
  d16 e16 cis16 d16 cis4 d4 | % 18
  e4 fis8 e16 cis16 d4 | % 19
  e2 \breathe fis8 e8 | % 20
  fis2.\< | % 21
  fis4 d4. e8 | % 22
  eis4 gis2 | % 23
  gis8\! fis4 eis4 fis8 \breathe | % 24
  \break
  \mark \default cis4\f b,2 | % 25
  b,4 a,4 gis,4 | % 26
  gis,2. | % 27
  a,2 \breathe cis4 | % 28
  d2.\> | % 29
  d2. | % 30
  eis2^\markup { \italic "rit." } fis4 | % 31
  fis2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \major \tempo "Allegretto" 4 = 84 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default b,8-.\mp ais,16-. b,16-. ais,4-. gis,2 | % 9
  gis,4-. b,8-. cis8-. e4-. fis4-. | % 10
  e2 fis4-. ais4-. | % 11
  ais4-. gis4-. ais2 \breathe | % 12
  fis,16-.\< gis,16-. e,16-. gis,16-. gis,4-. b,2 | % 13
  \tuplet 3/2 { b,4-. dis8-. } e4-. cis2 | % 14
  b,4-. cis8-. dis16-. b,16-. cis2 | % 15
  cis4-.\! b,4-. gis,4-. ais,4-. \breathe | % 16
  \break
  \mark \default b,8-.\mf ais,16-. b,16-. ais,4-. gis,2 | % 17
  gis,4-. b,8-. cis8-. e4-. fis4-. | % 18
  e2 fis4-. ais4-. | % 19
  ais4-. gis4-. ais2 \breathe | % 20
  fis,16-.\< gis,16-. e,16-. gis,16-. gis,4-. b,2 | % 21
  \tuplet 3/2 { b,4-. dis8-. } e4-. cis2 | % 22
  b,4-. cis8-. dis16-. b,16-. cis2 | % 23
  cis4-.\! b,4-. gis,4-. ais,4-. \breathe | % 24
  \break
  \mark \default b,8-.\f ais,16-. b,16-. ais,4-. gis,2 | % 25
  gis,4-. b,8-. cis8-. e4-. fis4-. | % 26
  e2 fis4-. ais4-. | % 27
  ais4-. gis4-. ais2 \breathe | % 28
  b4.\> gis8-. gis4-. fis4-. | % 29
  e8-. dis4-. b,4-. b,4-. ais,8-. | % 30
  ais,4.^\markup { \italic "rit." } b,8-. b,2 | % 31
  b,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Medium swing" 4 = 104 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key b \major \mark \default ais2--\mp fis2-- | % 9
  fis4 fis4 fis2-- | % 10
  fis2-- e4 fis4 | % 11
  fis4 fis4 fis4 fis4 | % 12
  dis1--\< \breathe | % 13
  e2-- gis4 e4 | % 14
  e4 e4 e2-- | % 15
  dis2--\! dis4 dis4 | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4 = 112 \mark \default dis2--\f fisis2-- | % 17
  dis4 dis4 dis2-- \breathe | % 18
  fisis2-- ais4 fisis4 | % 19
  gis4 gis4 gis4 gis4 | % 20
  ais1--\< | % 21
  dis4 dis4 dis4 dis4 | % 22
  gis4 gis4 e2-- \breathe | % 23
  fisis2--\! fisis4 fisis4 | % 24
  \break
  \mark \default dis2--\mf dis2-- | % 25
  dis1-- | % 26
  dis2-- dis4 dis4 | % 27
  gis4 e4 e2-- \breathe | % 28
  gis1--\> | % 29
  ais2-- ais4 fis4 | % 30
  fisis4^\markup { \italic "rit." } fisis4 fisis2-- | % 31
  dis2--\!\mp dis4 dis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Bossa nova" 4 = 108 \mark \default r8 eis8-.\mf r8 eis8-. r8 eis8-. r8 eis8-. | % 1
  r8 eis8-. r8 eis8-. r4 eis4-. | % 2
  r8 eis8-. r8 eis8-. r8 eis8-. r8 eis8-. | % 3
  r8 fis8-. r8 fis8-. r4 fis4-. | % 4
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 5
  r8 fis8-. r8 fis8-. r4 fis4-. | % 6
  r8 gis8-. r8 gis8-. r8 gis8-. r8 gis8-. | % 7
  r8 eis8-. r8 eis8-. r4 eis4-. | % 8
  \break
  \key fis \major \mark \default eis2--\mp gis2-- | % 9
  fis1-- | % 10
  fis2-- ais4 ais4 | % 11
  dis4 dis4 fis4 fis4 | % 12
  dis1--\< \breathe | % 13
  dis2-- dis4 dis4 | % 14
  fis4 dis4 dis2-- | % 15
  ais2--\! ais4 ais4 | % 16
  \break
  \key cis \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default dis2--\f dis2-- | % 25
  gis1-- | % 26
  eis2-- eis4 eis4 | % 27
  ais4 ais4 fis4 fis4 | % 28
  fis1--\> \breathe | % 29
  dis2-- fis4 fis4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- | % 31
  eis2--\!\mp eis4 eis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Straight eighths" 4 = 110 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default gis4\mp gis4 gis4 | % 9
  gis4 gis4 gis4 | % 10
  fis4 fis4 a4 | % 11
  a4 a4 fis4 | % 12
  dis4\< dis4 dis4 | % 13
  e4 e4 e4 | % 14
  a4 a4 fis4 \breathe | % 15
  dis4\! dis4 dis4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default fis2--\f dis2-- | % 17
  e1-- | % 18
  e2-- e4 e4 | % 19
  fis4 fis4 dis2-- | % 20
  dis1--\< \breathe | % 21
  gis2-- gis4 gis4 | % 22
  a4 a4 fis2-- | % 23
  dis2--\! dis4 dis4 | % 24
  \break
  \mark \default dis2--\ff dis2-- | % 25
  e4 e4 e2-- | % 26
  fis2-- \breathe dis4 fis4 | % 27
  gis4 gis4 gis4 gis4 | % 28
  a1--\> | % 29
  fis2-- a4 a4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- | % 31
  gis2--\!\mp gis4 gis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Adagio" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 gis4-.\mp r4 gis4-. | % 9
  r4 gis4-. r4 gis4-. | % 10
  r4 gis4-. r4 gis4-. | % 11
  r4 ais4-. r4 ais4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 b4-. r4 b4-. | % 14
  r4 cis'4-. r4 cis'4-. | % 15
  r4 ais4-.\! r4 ais4-. | % 16
  \break
  \mark \default dis'4\mf b4 ais2 | % 17
  gis2 \tuplet 3/2 { gis4 fis8 } gis4 | % 18
  gis4 fis16 e16 dis16 e16 dis4 e4 \breathe | % 19
  fisis4. gis8 b2 | % 20
  b2.\< ais4 | % 21
  b4 ais8 b16 cis'16 b2 | % 22
  cis'8. e'16 dis'4 b2 \breathe | % 23
  ais4\! \tuplet 3/2 { cis'4 cis'8 } cis'4 dis'4 | % 24
  \break
  \mark \default b,2\f b,4 b,4 | % 25
  b,4 gis,4 ais,4 cis4 | % 26
  cis4 dis4 dis2 \breathe | % 27
  dis2 fisis4 e4 | % 28
  dis4\> cis4 b,2 | % 29
  b,4 dis4 e4 fis4 | % 30
  fisis4^\markup { \italic "rit." } gis4 fisis2 \breathe | % 31
  gis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key b \minor \tempo "Alla marcia" 4 = 102 \mark \default r8 d8-.\mf r8 d8-. | % 1
  r8 d8-. r8 d8-. | % 2
  r8 cis8-. r8 cis8-. | % 3
  r8 e8-. r8 e8-. | % 4
  r8 d8-. r8 d8-. | % 5
  r8 d8-. r8 d8-. | % 6
  r8 cis8-. r8 cis8-. | % 7
  r8 d8-. r8 d8-. | % 8
  \break
  \key d \major \mark \default R1*2/4 | % 9
  R1*2/4 | % 10
  R1*2/4 | % 11
  R1*2/4 | % 12
  R1*2/4 | % 13
  R1*2/4 | % 14
  R1*2/4 | % 15
  R1*2/4 | % 16
  \break
  \key b \minor \tempo "Più mosso" 4 = 110 \mark \default e4\f fis4 | % 17
  fis4 e4 | % 18
  fis4 fis4 | % 19
  g4 g4 | % 20
  fis4\< ais4 | % 21
  ais4 ais4 | % 22
  g4 g4 | % 23
  ais4\! ais4 | % 24
  \break
  \mark \default ais4\ff fis4 | % 25
  fis4 fis4 \breathe | % 26
  fis4 ais4 | % 27
  fis4 fis4 | % 28
  g4\> g4 | % 29
  a4 a4 | % 30
  ais4^\markup { \italic "rit." } ais4 | % 31
  fis4\!\mp fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \major \tempo "Allegretto" 4 = 100 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default dis8.-.\mp b,16-. cis4-. b,2 | % 9
  b,2 b,4. cis8-. | % 10
  cis2 e2 | % 11
  e8-. cis4-. dis4-. fis4-. e8-. | % 12
  \tuplet 3/2 { fis,4-.\< dis,8-. } dis,4-. e,2 \breathe | % 13
  e,8-. dis,8-. fis,16-. ais,16-. cis16-. dis16-. b,2 | % 14
  cis2 dis2 | % 15
  e8.-.\! cis16-. dis4-. cis2 | % 16
  \break
  \mark \default dis8.-.\mf b,16-. cis4-. b,2 | % 17
  b,2 \breathe b,4. cis8-. | % 18
  cis2 e2 | % 19
  e8-. cis4-. dis4-. fis4-. e8-. | % 20
  \tuplet 3/2 { fis,4-.\< dis,8-. } dis,4-. e,2 | % 21
  e,8-. dis,8-. fis,16-. ais,16-. cis16-. dis16-. b,2 \breathe | % 22
  cis2 dis2 | % 23
  e8.-.\! cis16-. dis4-. cis2 | % 24
  \break
  \mark \default dis8.-.\f b,16-. cis4-. b,2 | % 25
  b,2 b,4. cis8-. | % 26
  cis2 \breathe e2 | % 27
  e8-. cis4-. dis4-. fis4-. e8-. | % 28
  dis4-.\> b,8-. ais,16-. b,16-. e2 | % 29
  e2 cis2 | % 30
  cis8-.^\markup { \italic "rit." } b,8-. gis,4-. b,2 \breathe | % 31
  b,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key dis \minor \tempo "Jig tempo" 4. = 46 \mark \default r8 ais8-.\mf ais8-. r8 ais8-. ais8-. r2. | % 1
  r8 b8-. b8-. r8 b8-. b8-. r2. | % 2
  r8 gis8-. gis8-. r8 gis8-. gis8-. r2. | % 3
  r8 gis8-. gis8-. r8 gis8-. gis8-. r2. | % 4
  r8 fis8-. fis8-. r8 fis8-. fis8-. r2. | % 5
  r8 fis8-. fis8-. r8 fis8-. fis8-. r2. | % 6
  r8 eis8-. eis8-. r8 eis8-. eis8-. r2. | % 7
  r8 fis8-. fis8-. r8 fis8-. fis8-. r2. | % 8
  \break
  \mark \default fis4\mp fis4 fis4 ais4 ais4 ais4 | % 9
  gis4 eis4 eis4 eis4 eis4 eis4 | % 10
  dis4 dis4 dis4 dis4 dis4 dis4 \breathe | % 11
  dis4 dis4 dis4 dis4 dis4 dis4 | % 12
  fis4\< fis4 fis4 dis4 dis4 dis4 | % 13
  dis4 dis4 dis4 dis4 dis4 dis4 \breathe | % 14
  dis4 dis4 dis4 dis4 dis4 dis4 | % 15
  eis4\! eis4 eis4 eis4 eis4 eis4 | % 16
  \break
  \tempo "Più mosso" 4. = 49 \mark \default R1*12/8 | % 17
  R1*12/8 | % 18
  R1*12/8 | % 19
  R1*12/8 | % 20
  R1*12/8 | % 21
  R1*12/8 | % 22
  R1*12/8 | % 23
  R1*12/8 | % 24
  \break
  \mark \default eis4\mf eis4 eis4 eis4 eis4 eis4 | % 25
  dis4 dis4 dis4 dis4 dis4 fis4 | % 26
  gis4 gis4 gis4 gis4 gis4 gis4 \breathe | % 27
  eis4 eis4 eis4 eis4 eis4 gis4 | % 28
  dis4\> dis4 dis4 fis4 fis4 fis4 | % 29
  eis4 eis4 eis4 gis4 gis4 gis4 \breathe | % 30
  gis4^\markup { \italic "rit." } gis4 gis4 gis4 gis4 gis4 | % 31
  fis4\!\mp fis4 fis4 fis4 fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Easy swing" 4 = 112 \mark \default r4 a,4-.\mf r4 a,4-. | % 1
  gis,4.-- gis,8-. r2 | % 2
  r4 a,4-. r4 a,4-. | % 3
  b,4.-- b,8-. r2 | % 4
  r4 cis4-. r4 cis4-. | % 5
  cis4.-- cis8-. r2 | % 6
  r4 b,4-. r4 b,4-. | % 7
  a,4.-- a,8-. r2 | % 8
  \break
  \key a \major \mark \default e2--\mp e2-- | % 9
  a1-- | % 10
  a2-- e4 e4 | % 11
  fis4 fis4 fis2-- | % 12
  a1--\< \breathe | % 13
  e2-- e4 e4 | % 14
  a4 fis4 fis2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \key fis \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default a2--\mf a2-- | % 25
  gis1-- | % 26
  a2-- a4 a4 | % 27
  fis4 fis4 fis2-- | % 28
  fis1--\> \breathe | % 29
  gis2-- e4 e4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key fis \major \tempo "Moderato" 4 = 66 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default ais1~--\mp ais4 | % 9
  ais1~-- ais4 | % 10
  b1~-- b4 \breathe | % 11
  gis1~-- gis4 | % 12
  ais1~--\< ais4 | % 13
  ais1~-- ais4 \breathe | % 14
  b1~-- b4 | % 15
  gis1~--\! gis4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default fis,2\mf \breathe ais,2. | % 17
  ais,2. b,2 | % 18
  b,2 cis4 dis8 eis8 cis4 \breathe | % 19
  cis4. dis8 dis4 cis4 dis4 | % 20
  cis4\< dis4 fis4 eis2 | % 21
  fis4 eis4 fis4 fis2 \breathe | % 22
  fis4 eis8 fis4 dis8 b,2 | % 23
  cis2\! ais,2. | % 24
  \break
  \mark \default cis2.\f \breathe ais,2 | % 25
  ais,2 gis,4 b,4 ais,4 | % 26
  b,2. ais,2 | % 27
  gis,4 ais,4 ais,4 b,2 \breathe | % 28
  ais,2\> b,4 dis4 fis4 | % 29
  fis4 gis4 gis4 fis2 | % 30
  eis2^\markup { \italic "rit." } gis4 fis4 eis4 \breathe | % 31
  fis1~\!\mp fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ais \minor \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ais,4-.\mp ais,8.-. gis,16-. ais,2 | % 9
  \tuplet 3/2 { ais,4-. gis,8-. } bis,4-. ais,2 | % 10
  bis,4-. ais,4-. gis,4-. bis,4-. | % 11
  bis,4-. cis8-. dis4-. eis4. \breathe | % 12
  eis,8-.\< dis,4-. fis,8-. gis,2 | % 13
  fis,16-. gis,16-. ais,8-. bis,4-. gis,2 | % 14
  gis,4-. bis,8-. dis16-. bis,16-. dis2 | % 15
  bis,4-.\! ais,4-. gisis,4-. ais,4-. \breathe | % 16
  \break
  \mark \default ais,4-.\mf ais,8.-. gis,16-. ais,2 | % 17
  \tuplet 3/2 { ais,4-. gis,8-. } bis,4-. ais,2 | % 18
  bis,4-. ais,4-. gis,4-. bis,4-. | % 19
  bis,4-. cis8-. dis4-. eis4. \breathe | % 20
  eis,8-.\< dis,4-. fis,8-. gis,2 | % 21
  fis,16-. gis,16-. ais,8-. bis,4-. gis,2 | % 22
  gis,4-. bis,8-. dis16-. bis,16-. dis2 | % 23
  bis,4-.\! ais,4-. gisis,4-. ais,4-. \breathe | % 24
  \break
  \mark \default ais,4-.\f ais,8.-. gis,16-. ais,2 | % 25
  \tuplet 3/2 { ais,4-. gis,8-. } bis,4-. ais,2 | % 26
  bis,4-. ais,4-. gis,4-. bis,4-. | % 27
  bis,4-. cis8-. dis4-. eis4. \breathe | % 28
  eis2\> dis4-. eis4-. | % 29
  fis4-. eis8.-. fis16-. gis2 | % 30
  gisis4-.^\markup { \italic "rit." } eis4-. gisis2 | % 31
  ais1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Allegro maestoso" 2 = 50 \mark \default e2\f e2 | % 1
  dis4 dis4 dis2 | % 2
  fis2 fis2 | % 3
  gis4 gis4 gis2 | % 4
  a2 \breathe a2 | % 5
  a4 a4 a2 | % 6
  gis4 gis4 gis2 | % 7
  gis1 | % 8
  \break
  \key e \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key cis \minor \tempo "Più mosso" 2 = 54 \mark \default e2-- e2-- | % 17
  e1-- | % 18
  fis2-- dis4 fis4 | % 19
  a4 fis4 a2-- | % 20
  gis1--\< \breathe | % 21
  a2-- a4 a4 | % 22
  fis4 fis4 a2-- | % 23
  dis2--\! dis4 dis4 | % 24
  \break
  \mark \default e2--\ff e2-- | % 25
  dis1-- \breathe | % 26
  dis2-- dis4 dis4 | % 27
  e4 e4 e2-- | % 28
  fis1--\> | % 29
  dis2-- fis4 fis4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- \breathe | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

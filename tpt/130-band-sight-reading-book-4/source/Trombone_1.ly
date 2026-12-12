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

\bookpart {  \header { title = "No. 1" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Easy swing" 4 = 102 \mark \default r4 ees4-.\mf r4 ees4-. | % 1
  ees4.-- ees8-. r2 | % 2
  r4 ees4-. r4 ees4-. | % 3
  d4.-- d8-. r2 | % 4
  r4 d4-. r4 d4-. | % 5
  ees4.-- ees8-. r2 | % 6
  r4 d4-. r4 d4-. | % 7
  ees4.-- ees8-. r2 | % 8
  \break
  \key aes \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key ees \major \mark \default bes2--\f g2-- | % 17
  aes4 aes4 f2-- | % 18
  ees2-- ees4 aes4 | % 19
  bes4 bes4 g4 g4 \breathe | % 20
  g1--\< | % 21
  g4 g4 ees4 ees4 | % 22
  aes4 aes4 f2-- | % 23
  f2--\! \breathe f4 f4 | % 24
  \break
  \mark \default ees2--\mf g2-- | % 25
  bes1-- | % 26
  bes2-- g4 bes4 \breathe | % 27
  g4 bes4 bes2-- | % 28
  aes1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \major \tempo "Tempo di valse" 4 = 134 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key a \minor \mark \default e4\mf e4 e4 | % 9
  a4 a4 a4 | % 10
  a4 a4 a4 | % 11
  gis4 gis4 e4 | % 12
  e4\< e4 e4 | % 13
  a4 f4 f4 \breathe | % 14
  e4 e4 e4 | % 15
  e4\! e4 e4 | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 144 \mark \default g4\f g4 g4 | % 17
  e4 e4 a4 | % 18
  a4 a4 f4 | % 19
  g4 g4 g4 \breathe | % 20
  g4\< g4 g4 | % 21
  e4 e4 e4 | % 22
  f4 f4 a4 | % 23
  g4\! g4 g4 | % 24
  \break
  \mark \default e4\mf g4 g4 | % 25
  a4 a4 a4 \breathe | % 26
  f4 a4 a4 | % 27
  e4 e4 e4 | % 28
  f4\> f4 f4 | % 29
  a4 a4 a4 | % 30
  g4^\markup { \italic "rit." } g4 g4 | % 31
  e4\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \minor \tempo "Adagio" 4 = 70 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default g2.--\mp | % 9
  a2.-- | % 10
  a2.-- \breathe | % 11
  b2.-- | % 12
  c'2.--\< | % 13
  c'2.-- \breathe | % 14
  dis'2.-- | % 15
  dis'2.--\! | % 16
  \break
  \mark \default e8\mf e8 e4 e4 \breathe | % 17
  e2 g8 a8 | % 18
  a2. | % 19
  g2 fis8 e8 \breathe | % 20
  e8.\< fis16 e4 e4 | % 21
  e4 e2 | % 22
  fis2. \breathe | % 23
  fis4\! g4 b4 | % 24
  \break
  \mark \default b,4\f c2 | % 25
  c2. \breathe | % 26
  d2. | % 27
  d2. | % 28
  c2.\> \breathe | % 29
  c4 c2 | % 30
  dis4^\markup { \italic "rit." } dis4 e4 | % 31
  e2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro maestoso" 2 = 48 \mark \default d2\f d2 | % 1
  ees4 ees4 ees2 | % 2
  ees2 ees2 \breathe | % 3
  f4 f4 f2 | % 4
  ees2 ees2 | % 5
  d4 d4 d2 \breathe | % 6
  c4 c2. | % 7
  d1 | % 8
  \break
  \key d \major \mark \default a4\mp fis4 fis4 fis4 \breathe | % 9
  a1-- | % 10
  a2-- a4 a4 | % 11
  a4 a4 a2-- \breathe | % 12
  a2--\< fis4 fis4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 g2-- \breathe | % 15
  fis2--\! fis4 fis4 | % 16
  \break
  \key bes \major \tempo "Più mosso" 2 = 51 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default f4\ff f4 f4 f4 | % 25
  bes1-- | % 26
  g2-- bes4 bes4 | % 27
  g4 g4 ees2-- \breathe | % 28
  ees2--\> ees4 ees4 | % 29
  g4 g4 g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp \breathe f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \minor \tempo "Allegretto" 4 = 88 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default d8-.\mp bes,8-. a,4-. c2 | % 9
  c8.-. bes,16-. c4-. ees2 | % 10
  ees4-. d4-. c4-. d4-. \breathe | % 11
  d2 bes,8-. d8-. d4-. | % 12
  bes,4-.\< d8-. c16-. d16-. bes,2 | % 13
  a,8-. c4-. a,8-. c2 \breathe | % 14
  bes,4-. c8.-. ees16-. f2 | % 15
  fis4-.\! g8-. fis4-. d8-. fis4-. | % 16
  \break
  \mark \default d8-.\mf bes,8-. a,4-. c2 \breathe | % 17
  c8.-. bes,16-. c4-. ees2 | % 18
  ees4-. d4-. c4-. d4-. | % 19
  d2 bes,8-. d8-. d4-. \breathe | % 20
  bes,4-.\< d8-. c16-. d16-. bes,2 | % 21
  a,8-. c4-. a,8-. c2 | % 22
  bes,4-. c8.-. ees16-. f2 \breathe | % 23
  fis4-.\! g8-. fis4-. d8-. fis4-. | % 24
  \break
  \mark \default d8-.\f bes,8-. a,4-. c2 | % 25
  c8.-. bes,16-. c4-. ees2 \breathe | % 26
  ees4-. d4-. c4-. d4-. | % 27
  d2 bes,8-. d8-. d4-. | % 28
  d16-.\> bes,16-. d8-. ees4-. f2 \breathe | % 29
  ees8-. ees8-. d4-. ees2 | % 30
  fis4-.^\markup { \italic "rit." } ees8-. g8-. fis4-. g4-. | % 31
  g1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Latin groove" 4 = 102 \mark \default r8 c'8-.\mf r8 c'8-. r8 c'8-. r8 c'8-. | % 1
  r8 a8-. r8 a8-. r4 a4-. | % 2
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 3
  r8 a8-. r8 a8-. r4 a4-. | % 4
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 5
  r8 c'8-. r8 c'8-. r4 c'4-. | % 6
  r8 b8-. r8 b8-. r8 b8-. r8 b8-. | % 7
  r8 c'8-. r8 c'8-. r4 c'4-. | % 8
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
  \tempo "Più mosso" 4 = 110 \mark \default e2-- e2-- | % 17
  e1-- | % 18
  e2-- e4 e4 | % 19
  f4 f4 a2-- \breathe | % 20
  a1--\< | % 21
  a2-- a4 a4 | % 22
  a4 a4 f2-- | % 23
  gis2--\! \breathe gis4 gis4 | % 24
  \break
  \mark \default e2--\f a2-- | % 25
  gis1-- | % 26
  gis2-- e4 e4 \breathe | % 27
  a4 a4 a2-- | % 28
  a1--\> | % 29
  a2-- a4 a4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- \breathe | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Rock" 4 = 116 \mark \default r4 c'4->\mf r4 c'4-> | % 1
  r4 c'4-> r4 c'4-> | % 2
  r4 c'4-> r4 c'4-> | % 3
  r4 c'4-> r4 c'8-> c'8-> | % 4
  r4 d'4-> r4 d'4-> | % 5
  r4 c'4-> r4 c'4-> | % 6
  r4 c'4-> r4 c'4-> | % 7
  r4 c'4-> r4 c'8-> c'8-> | % 8
  \break
  \key d \minor \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key f \major \mark \default f2--\f f2-- | % 17
  e1-- | % 18
  f2-- f4 f4 | % 19
  g4 g4 e2-- \breathe | % 20
  f1--\< | % 21
  e2-- e4 e4 | % 22
  bes4 bes4 g2-- | % 23
  e2--\! e4 e4 \breathe | % 24
  \break
  \mark \default f2--\ff f2-- | % 25
  a1-- | % 26
  f2-- f4 f4 | % 27
  f4 f4 a2-- \breathe | % 28
  bes1--\> | % 29
  g2-- bes4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Moderato" 4 = 74 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 d'4-.\mp r4 d'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 cis'4-. r4 cis'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 cis'4-.\! r4 cis'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 79 \mark \default f4.\mf e8 f4 e4 | % 17
  f2. a4 | % 18
  g8 bes4 a4 f4 g8 \breathe | % 19
  a16 g16 a8 bes4 g2 | % 20
  f4\< g8 a4 bes8 c'4 | % 21
  bes4 c'4 a2 \breathe | % 22
  g2 e4. f8 | % 23
  e16\! f16 e8 f4 e2 | % 24
  \break
  \mark \default d1\f \breathe | % 25
  d2 bes,2 | % 26
  bes,1 | % 27
  cis4 bes,4 g,4 a,4 \breathe | % 28
  a,2\> c4 d4 | % 29
  d4 c4 d4 d4 | % 30
  cis4^\markup { \italic "rit." } e4 d2 \breathe | % 31
  d1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \major \tempo "Moderato" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default b2.\mp a4-. | % 9
  b4-. a8-. a4-. g4. | % 10
  g8-. b8-. c'4-. a2 | % 11
  a8-. fis8-. g8-. a8-. fis2 \breathe | % 12
  g4-.\< e8.-. fis16-. g2 | % 13
  g2 a8-. b8-. g4-. | % 14
  g4. b8-. a2 | % 15
  a4-.\! b4-. a8-. b8-. b4-. \breathe | % 16
  \break
  \mark \default b2.\mf a4-. | % 17
  b4-. a8-. a4-. g4. | % 18
  g8-. b8-. c'4-. a2 | % 19
  a8-. fis8-. g8-. a8-. fis2 \breathe | % 20
  g4-.\< e8.-. fis16-. g2 | % 21
  g2 a8-. b8-. g4-. | % 22
  g4. b8-. a2 | % 23
  a4-.\! b4-. a8-. b8-. b4-. \breathe | % 24
  \break
  \mark \default b2.\f a4-. | % 25
  b4-. a8-. a4-. g4. | % 26
  g8-. b8-. c'4-. a2 | % 27
  a8-. fis8-. g8-. a8-. fis2 \breathe | % 28
  g4-.\> e4-. c8.-. d16-. e4-. | % 29
  e8-. fis4-. g4-. a4-. fis8-. | % 30
  fis2.^\markup { \italic "rit." } g4-. | % 31
  g1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Allegro moderato" 4 = 114 \mark \default d'4--\mf d'2-- d'4-- | % 1
  d'4-- d'2-- d'4-- | % 2
  d'4-- d'2-- d'4-- | % 3
  cis'4-- cis'2-- \breathe cis'4-- | % 4
  cis'4-- cis'2-- cis'4-- | % 5
  d'4-- d'2-- d'4-- | % 6
  cis'4-- cis'2-- cis'4-- | % 7
  d'4-- d'2-- \breathe d'4-- | % 8
  \break
  \key a \major \mark \default e2--\mp e2-- | % 9
  e1-- | % 10
  gis2-- e4 e4 | % 11
  gis4 gis4 e2-- \breathe | % 12
  fis1--\< | % 13
  e2-- e4 e4 | % 14
  a4 fis4 fis2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 123 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default a2--\f fis2-- | % 25
  a1-- | % 26
  a2-- fis4 a4 | % 27
  fis4 a4 a2-- \breathe | % 28
  g1--\> | % 29
  e2-- g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \minor \tempo "Moderato" 2 = 52 \mark \default f2\f f2 | % 1
  f4. f4 f4. | % 2
  f2 f2 | % 3
  g4. g4 g4. \breathe | % 4
  f2 f2 | % 5
  f4. f4 f4. | % 6
  g2. g4 | % 7
  aes1 | % 8
  \break
  \key c \minor \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key f \minor \mark \default f4 f4 f4 f4 | % 17
  g1-- | % 18
  aes2-- aes4 aes4 | % 19
  bes4 bes4 bes2-- \breathe | % 20
  aes2--\< aes4 aes4 | % 21
  e2-- e4 e4 | % 22
  f4 f4 aes2-- | % 23
  e2--\! \breathe e4 e4 | % 24
  \break
  \mark \default f4\ff f4 f4 f4 | % 25
  f1-- | % 26
  g2-- g4 g4 \breathe | % 27
  aes4 aes4 aes2-- | % 28
  f1--\> | % 29
  f2-- f4 f4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- \breathe | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \minor \tempo "Andante" 4 = 74 \mark \default bes2--\p bes2-- | % 1
  bes2-- bes2-- | % 2
  c'2-- \breathe c'2-- | % 3
  a2-- a2-- | % 4
  bes2-- bes2-- \breathe | % 5
  bes2-- bes2-- | % 6
  a2-- a2-- | % 7
  bes2-- \breathe bes2-- | % 8
  \break
  \key c \minor \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key g \minor \tempo "Più mosso" 4 = 79 \mark \default ees2--\f g2-- | % 17
  f1-- | % 18
  g2-- \breathe bes4 bes4 | % 19
  g4 g4 g2-- | % 20
  bes1--\< \breathe | % 21
  g2-- bes4 bes4 | % 22
  g4 ees4 ees2-- | % 23
  fis2--\! \breathe fis4 fis4 | % 24
  \break
  \mark \default g2--\mf g2-- | % 25
  g4 g4 g2-- \breathe | % 26
  g2-- g4 g4 | % 27
  g4 g4 g4 g4 | % 28
  g1--\> \breathe | % 29
  g2-- g4 g4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  bes2--\!\mp \breathe bes4 bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Andante" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes4-.\mp r4 bes4-. | % 9
  r4 c'4-. r4 c'4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 ees'4-.\< r4 ees'4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \mark \default g,2\mf f,8 aes,8 c4 | % 17
  c2 d4 bes,4 \breathe | % 18
  c4 d4 d4. c8 | % 19
  d2 \tuplet 3/2 { c4 c8 } ees4 \breathe | % 20
  ees4\< d8 f4 ees8 f4 | % 21
  ees4 ees4 c4 bes,8 aes,8 \breathe | % 22
  aes,2 g,8 f,8 f,4 | % 23
  f,4\! aes,8. f,16 g,2 \breathe | % 24
  \break
  \mark \default ees2\f d4 c4 | % 25
  c1 \breathe | % 26
  c1 | % 27
  d2 d2 \breathe | % 28
  ees2\> f4 ees4 | % 29
  ees2 f2 \breathe | % 30
  f2^\markup { \italic "rit." } ees2 | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Straight eighths" 4 = 112 \mark \default r4 g4->\mf r4 g4-> | % 1
  r4 g4-> r4 g4-> | % 2
  r4 aes4-> r4 aes4-> | % 3
  r4 aes4-> r4 aes8-> aes8-> | % 4
  r4 g4-> r4 g4-> | % 5
  r4 g4-> r4 g4-> | % 6
  r4 b4-> r4 b4-> | % 7
  r4 c'4-> r4 c'8-> c'8-> | % 8
  \break
  \key aes \major \mark \default ees2--\mp ees2-- | % 9
  f1-- | % 10
  ees2-- ees4 ees4 | % 11
  aes4 f4 aes2-- \breathe | % 12
  aes1--\< | % 13
  aes2-- aes4 aes4 | % 14
  aes4 f4 f2-- | % 15
  ees2--\! ees4 ees4 | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 120 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default g4\ff g4 ees4 ees4 | % 25
  f1-- | % 26
  f2-- f4 bes4 | % 27
  f4 f4 aes2-- | % 28
  ees1--\> \breathe | % 29
  f2-- f4 f4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Moderato" 4 = 92 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default d'4-.\mp \tuplet 3/2 { cis'4-. a8-. } fis4-. g4-. | % 9
  g8-. e4-. fis4-. g4-. a8-. | % 10
  a8-. b8-. cis'4-. d'2 | % 11
  d'2 \breathe d'8-. e'8-. d'4-. | % 12
  a2\< fis2 | % 13
  g4-. fis8.-. g16-. a2 | % 14
  a8-. fis8-. a8-. b8-. cis'2 \breathe | % 15
  b4-.\! cis'8-. d'4-. e'4. | % 16
  \break
  \mark \default d'4-.\mf \tuplet 3/2 { cis'4-. a8-. } fis4-. g4-. | % 17
  g8-. e4-. fis4-. g4-. a8-. | % 18
  a8-. b8-. cis'4-. d'2 \breathe | % 19
  d'2 d'8-. e'8-. d'4-. | % 20
  a2\< fis2 | % 21
  g4-. fis8.-. g16-. a2 | % 22
  a8-. fis8-. a8-. b8-. cis'2 \breathe | % 23
  b4-.\! cis'8-. d'4-. e'4. | % 24
  \break
  \mark \default d4-.\f \tuplet 3/2 { cis4-. a,8-. } fis,4-. g,4-. | % 25
  g,8-. e,4-. fis,4-. g,4-. a,8-. | % 26
  a,8-. b,8-. cis4-. d2 \breathe | % 27
  d2 d8-. e8-. d4-. | % 28
  d2\> e4. e8-. | % 29
  d2 e4-. d4-. | % 30
  cis16-.^\markup { \italic "rit." } d16-. fis8-. e4-. d2 \breathe | % 31
  d1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key a \major \tempo "Alla marcia" 4 = 104 \mark \default R1*2/4 | % 1
  R1*2/4 | % 2
  R1*2/4 | % 3
  R1*2/4 | % 4
  R1*2/4 | % 5
  R1*2/4 | % 6
  R1*2/4 | % 7
  R1*2/4 | % 8
  \break
  \key d \major \mark \default a4\f fis4 | % 9
  fis4 fis4 | % 10
  g4 g4 | % 11
  e4 g4 | % 12
  a4\< fis4 | % 13
  g4 g4 | % 14
  a4 a4 | % 15
  fis4\! fis4 \breathe | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 112 \mark \default gis4 e4 | % 17
  e4 e4 | % 18
  a4 a4 | % 19
  fis4 fis4 | % 20
  gis4\< e4 | % 21
  e4 e4 | % 22
  fis4 fis4 | % 23
  gis4\! gis4 | % 24
  \break
  \mark \default e4\ff e4 \breathe | % 25
  fis4 fis4 | % 26
  fis4 fis4 | % 27
  fis4 fis4 | % 28
  a4\> fis4 | % 29
  fis4 fis4 | % 30
  gis4^\markup { \italic "rit." } gis4 | % 31
  e4\!\mp e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Vivace" 4 = 96 \mark \default c4--\mf c2-- c4-- | % 1
  d4-- d2-- d4-- | % 2
  f4-- f2-- f4-- | % 3
  f4-- f2-- \breathe f4-- | % 4
  f4-- f2-- f4-- | % 5
  g4-- g2-- g4-- | % 6
  e4-- e2-- e4-- | % 7
  f4-- f2-- \breathe f4-- | % 8
  \break
  \key d \minor \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key f \major \mark \default a2-- a2-- | % 17
  bes1-- | % 18
  bes2-- bes4 bes4 | % 19
  e4 e4 e2-- \breathe | % 20
  a1--\< | % 21
  bes2-- bes4 bes4 | % 22
  bes4 bes4 g2-- | % 23
  e2--\! e4 e4 \breathe | % 24
  \break
  \mark \default a2--\f a2-- | % 25
  f1-- | % 26
  a2-- a4 a4 | % 27
  a4 a4 a2-- \breathe | % 28
  bes1--\> | % 29
  g2-- bes4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default d2.--\mp | % 9
  c2.-- | % 10
  d2.-- | % 11
  d2.-- \breathe | % 12
  ees2.--\< | % 13
  d2.-- | % 14
  ees2.-- | % 15
  f2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default d'2.\mf | % 17
  c'4 bes8. a16 bes4 | % 18
  bes4 g8 f8 f4 | % 19
  f4 f8 f8 g4 \breathe | % 20
  g2.\< | % 21
  f2 f4 | % 22
  g8 a16 bes16 d'4 bes4 | % 23
  c'4\! d'4 d'8 ees'8 \breathe | % 24
  \break
  \mark \default f2\f f4 | % 25
  f4 f2 | % 26
  g4 f4 g4 | % 27
  f2 \breathe f4 | % 28
  g2.\> | % 29
  f4 a4 c'4 | % 30
  c'2^\markup { \italic "rit." } bes4 | % 31
  bes2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Allegro" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default fis8.-.\mp g16-. e4-. e2 | % 9
  e8-. fis8-. g8-. fis8-. a2 | % 10
  g8-. g4-. a8-. cis'2 | % 11
  cis'8-. d'8-. e'4-. d'2 \breathe | % 12
  fis8-.\< e4-. e4-. e4-. e8-. | % 13
  e8-. fis16-. a16-. g4-. b2 | % 14
  b4-. d'4-. cis'8-. b8-. a4-. | % 15
  ais2\! ais4-. g4-. \breathe | % 16
  \break
  \mark \default fis8.-.\mf g16-. e4-. e2 | % 17
  e8-. fis8-. g8-. fis8-. a2 | % 18
  g8-. g4-. a8-. cis'2 | % 19
  cis'8-. d'8-. e'4-. d'2 \breathe | % 20
  fis8-.\< e4-. e4-. e4-. e8-. | % 21
  e8-. fis16-. a16-. g4-. b2 | % 22
  b4-. d'4-. cis'8-. b8-. a4-. | % 23
  ais2\! ais4-. g4-. \breathe | % 24
  \break
  \mark \default fis8.-.\f g16-. e4-. e2 | % 25
  e8-. fis8-. g8-. fis8-. a2 | % 26
  g8-. g4-. a8-. cis'2 | % 27
  cis'8-. d'8-. e'4-. d'2 \breathe | % 28
  d'8-.\> b16-. cis'16-. b4-. d'2 | % 29
  e'8.-. d'16-. b4-. a2 | % 30
  ais2^\markup { \italic "rit." } b2 | % 31
  b1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Tempo di valse" 4 = 126 \mark \default r4 aes4-.\mp aes4-. | % 1
  r4 aes4-. aes4-. | % 2
  r4 f4-. f4-. | % 3
  r4 f4-. f4-. | % 4
  r4 aes4-. aes4-. | % 5
  r4 aes4-. aes4-. | % 6
  r4 g4-. g4-. | % 7
  r4 aes4-. aes4-. | % 8
  \break
  \key ees \major \mark \default g4\mf g4 g4 | % 9
  g4 ees4 ees4 | % 10
  bes4 bes4 g4 | % 11
  aes4 aes4 aes4 | % 12
  g4\< g4 g4 | % 13
  ees4 aes4 aes4 \breathe | % 14
  bes4 bes4 bes4 | % 15
  g4\! g4 g4 | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 136 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default ees4 ees4 ees4 | % 25
  f4 f4 aes4 | % 26
  f4 f4 f4 | % 27
  ees4 ees4 aes4 | % 28
  aes4\> aes4 aes4 | % 29
  bes4 bes4 bes4 | % 30
  g4^\markup { \italic "rit." } g4 g4 \breathe | % 31
  ees4\!\mp ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. The last section moves up a step: read the new key signature before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Driving rock" 4 = 124 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default dis2--\mp dis2-- | % 9
  gis1-- | % 10
  fis2-- fis4 fis4 | % 11
  fis4 fis4 fis2-- | % 12
  e1--\< \breathe | % 13
  dis2-- dis4 dis4 | % 14
  e4 e4 e2-- | % 15
  dis2--\! dis4 dis4 | % 16
  \break
  \mark \default fis2--\f fis2-- | % 17
  gis4 gis4 e2-- \breathe | % 18
  gis2-- gis4 gis4 | % 19
  a4 a4 fis4 fis4 | % 20
  dis1--\< | % 21
  e4 e4 e4 e4 | % 22
  a4 a4 a2-- \breathe | % 23
  dis2--\! dis4 dis4 | % 24
  \break
  \key ges \major \mark \default f2--\ff aes2-- | % 25
  f4 f4 f2-- | % 26
  ges2-- ges4 ges4 | % 27
  aes4 aes4 aes2-- \breathe | % 28
  ges1--\> | % 29
  aes2-- aes4 ees4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \major \tempo "Adagio" 4 = 58 \mark \default f2--\pp f4-- | % 1
  e2-- e4-- | % 2
  f2-- f4-- \breathe | % 3
  e2-- e4-- | % 4
  f2-- f4-- | % 5
  f2-- f4-- \breathe | % 6
  e2-- e4-- | % 7
  f2-- f4-- | % 8
  \break
  \key d \minor \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 62 \mark \default g4\mp bes4 g4 | % 17
  a4 a4 a4 | % 18
  a4 a4 a4 | % 19
  bes4 g4 bes4 \breathe | % 20
  e4\< e4 e4 | % 21
  g4 bes4 g4 | % 22
  f4 f4 f4 | % 23
  e4\! e4 e4 \breathe | % 24
  \break
  \mark \default f4\p f4 f4 | % 25
  f4 f4 g4 | % 26
  e4 e4 e4 | % 27
  g4 g4 g4 \breathe | % 28
  f4\> f4 a4 | % 29
  g4 g4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e4 | % 31
  a4\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Moderato" 4 = 56 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default bes2.--\mp | % 9
  bes2.-- | % 10
  bes2.-- \breathe | % 11
  a2.-- | % 12
  bes2.--\< | % 13
  bes2.-- \breathe | % 14
  g2.-- | % 15
  f2.--\! | % 16
  \break
  \mark \default f,8.\mf f,16 g,4 f,4 \breathe | % 17
  g,2 f,8 g,8 | % 18
  g,4 f,8. g,16 bes,4 | % 19
  a,8. c16 a,4 f,4 \breathe | % 20
  f,4\< a,4 bes,4 | % 21
  bes,8. c16 d4 d4 | % 22
  ees4 f4. d8 \breathe | % 23
  c4\! bes,2 | % 24
  \break
  \mark \default bes4\f c'4 bes4 | % 25
  bes2. \breathe | % 26
  bes2 d'4 | % 27
  c'2. | % 28
  bes2.\> \breathe | % 29
  bes2. | % 30
  c'2.^\markup { \italic "rit." } | % 31
  bes2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 118 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key g \major \mark \default g2--\mp g2-- | % 9
  fis1-- | % 10
  g2-- g4 g4 | % 11
  a4 a4 fis2-- | % 12
  g1--\< \breathe | % 13
  fis2-- fis4 fis4 | % 14
  g4 e4 e2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 127 \mark \default g2--\mf g2-- | % 17
  f1-- \breathe | % 18
  f2-- f4 f4 | % 19
  f4 f4 f2-- | % 20
  g1--\< | % 21
  g2-- g4 g4 | % 22
  aes4 aes4 f2-- \breathe | % 23
  f2--\! f4 f4 | % 24
  \break
  \mark \default f2--\f f2-- | % 25
  ees1-- | % 26
  f2-- f4 f4 | % 27
  aes4 bes4 aes2-- \breathe | % 28
  g1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key cis \minor \tempo "Allegro" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default gis4.\mp e8-. cis4-. dis4-. | % 9
  e4-. fis8.-. e16-. gis2 | % 10
  a4-. fis2. | % 11
  gis4-. fis4-. \tuplet 3/2 { e8-. cis8-. bis,8-. } a,4-. \breathe | % 12
  gis,4-.\< a,8-. fis,4-. e,8-. gis,4-. | % 13
  a,2 fis,8-. a,8-. b,4-. | % 14
  a,8-. gis,4-. b,4-. cis4-. b,8-. | % 15
  bis,2\! \breathe \tuplet 3/2 { dis4-. e8-. } fis4-. | % 16
  \break
  \mark \default gis4.\mf e8-. cis4-. dis4-. | % 17
  e4-. fis8.-. e16-. gis2 | % 18
  a4-. fis2. \breathe | % 19
  gis4-. fis4-. \tuplet 3/2 { e8-. cis8-. bis,8-. } a,4-. | % 20
  gis,4-.\< a,8-. fis,4-. e,8-. gis,4-. | % 21
  a,2 fis,8-. a,8-. b,4-. | % 22
  a,8-. gis,4-. b,4-. cis4-. b,8-. \breathe | % 23
  bis,2\! \tuplet 3/2 { dis4-. e8-. } fis4-. | % 24
  \break
  \mark \default gis4.\f e8-. cis4-. dis4-. | % 25
  e4-. fis8.-. e16-. gis2 | % 26
  a4-. fis2. \breathe | % 27
  gis4-. fis4-. \tuplet 3/2 { e8-. cis8-. bis,8-. } a,4-. | % 28
  gis,2\> \tuplet 3/2 { fis,4-. e,8-. } fis,4-. | % 29
  fis,8-. a,8-. cis8-. e8-. dis2 | % 30
  dis16-.^\markup { \italic "rit." } cis16-. bis,8-. dis4-. cis2 \breathe | % 31
  cis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 106 \mark \default r4 des'4-.\mf r4 des'4-. | % 1
  des'4.-- des'8-. r2 | % 2
  r4 des'4-. r4 des'4-. | % 3
  des'4.-- des'8-. r2 | % 4
  r4 des'4-. r4 des'4-. | % 5
  bes4.-- bes8-. r2 | % 6
  r4 c'4-. r4 c'4-. | % 7
  des'4.-- des'8-. r2 | % 8
  \break
  \key ges \major \mark \default bes2--\mp ges2-- | % 9
  bes1-- | % 10
  ges2-- ees4 ees4 | % 11
  ees4 ees4 ees2-- \breathe | % 12
  aes1--\< | % 13
  aes2-- f4 f4 | % 14
  ges4 ges4 bes2-- | % 15
  bes2--\! bes4 bes4 | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 114 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default f2--\mf aes2-- | % 25
  bes4 bes4 bes2-- | % 26
  bes2-- bes4 bes4 | % 27
  ges4 ges4 ges4 ges4 | % 28
  f1--\> \breathe | % 29
  ees2-- ges4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \minor \tempo "Waltz" 4 = 114 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key ees \minor \mark \default ges4\mf ges4 bes4 | % 9
  aes4 aes4 aes4 | % 10
  bes4 bes4 aes4 | % 11
  ees4 ees4 ges4 | % 12
  ges4\< ges4 bes4 | % 13
  ees4 ees4 ees4 \breathe | % 14
  ees4 ees4 ees4 | % 15
  ges4\! ges4 ges4 | % 16
  \break
  \key bes \minor \mark \default f4\f f4 f4 | % 17
  ges4 ees4 ges4 | % 18
  f4 f4 f4 | % 19
  bes4 bes4 bes4 \breathe | % 20
  a4\< a4 a4 | % 21
  bes4 bes4 bes4 | % 22
  bes4 bes4 ges4 | % 23
  a4\! a4 a4 | % 24
  \break
  \mark \default f4\mf f4 f4 | % 25
  a4 a4 a4 \breathe | % 26
  bes4 bes4 ges4 | % 27
  ges4 ges4 ges4 | % 28
  bes4\> bes4 bes4 | % 29
  aes4 aes4 aes4 | % 30
  a4^\markup { \italic "rit." } a4 a4 | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ees4-.\mp r4 ees4-. | % 9
  r4 f4-. r4 f4-. | % 10
  r4 f4-. r4 f4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 aes4-.\< r4 aes4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \tempo "Più mosso" 4 = 82 \mark \default c8\mf bes,4 aes,8 bes,2 | % 17
  aes,2. g,4 | % 18
  f,4 f,4 g,8. f,16 f,4 \breathe | % 19
  \tuplet 3/2 { g,4 bes,8 } g,4 f,2 | % 20
  aes,2\< c4. ees8 | % 21
  f4. f8 ees2 | % 22
  d4 ees8 c8 d4 b,4 \breathe | % 23
  b,4\! d8 c4 b,4. | % 24
  \break
  \mark \default c'1\f | % 25
  c'2 d'2 | % 26
  d'2 \breathe c'4 d'4 | % 27
  ees'4 c'4 bes2 | % 28
  c'2\> d'2 | % 29
  c'1 \breathe | % 30
  d'4^\markup { \italic "rit." } b4 c'4 c'4 | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key aes \major \tempo "Allegretto" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default ees4-.\mp des4-. ees8-. ees16-. des16-. f4-. | % 9
  f2. ees4-. | % 10
  ees4-. f8-. ees4-. c8-. bes,4-. | % 11
  aes,4. f,8-. f,2 \breathe | % 12
  c4-.\< bes,4-. g,8-. f,8-. f,4-. | % 13
  f,2 f,4. f,8-. | % 14
  g,4-. aes,4-. g,8.-. bes,16-. des4-. | % 15
  \tuplet 3/2 { des8-.\! c8-. des8-. } f4-. ees2 \breathe | % 16
  \break
  \mark \default ees4-.\mf des4-. ees8-. ees16-. des16-. f4-. | % 17
  f2. ees4-. | % 18
  ees4-. f8-. ees4-. c8-. bes,4-. | % 19
  aes,4. f,8-. f,2 \breathe | % 20
  c4-.\< bes,4-. g,8-. f,8-. f,4-. | % 21
  f,2 f,4. f,8-. | % 22
  g,4-. aes,4-. g,8.-. bes,16-. des4-. | % 23
  \tuplet 3/2 { des8-.\! c8-. des8-. } f4-. ees2 \breathe | % 24
  \break
  \mark \default ees4-.\f des4-. ees8-. ees16-. des16-. f4-. | % 25
  f2. ees4-. | % 26
  ees4-. f8-. ees4-. c8-. bes,4-. | % 27
  aes,4. f,8-. f,2 \breathe | % 28
  \tuplet 3/2 { aes,4-.\> bes,8-. } c4-. ees2 | % 29
  des4-. des8.-. f16-. ees2 | % 30
  ees4-.^\markup { \italic "rit." } f4-. g4-. aes4-. | % 31
  aes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default ees4\mp ees4 ees4 ees4 | % 9
  f1-- | % 10
  bes2-- g4 g4 \breathe | % 11
  ees4 ees4 ees2-- | % 12
  aes2--\< aes4 f4 | % 13
  ees2-- g4 g4 \breathe | % 14
  aes4 aes4 aes2-- | % 15
  aes2--\! aes4 aes4 | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 77 \mark \default g2--\f g2-- \breathe | % 17
  e4 e4 g2-- | % 18
  aes2-- aes4 aes4 | % 19
  aes4 aes4 f4 f4 \breathe | % 20
  ees1--\< | % 21
  ees2-- g4 g4 | % 22
  f4 f4 f2-- \breathe | % 23
  e2--\! e4 e4 | % 24
  \break
  \mark \default aes4\mf aes4 f4 f4 | % 25
  e1-- \breathe | % 26
  f2-- f4 f4 | % 27
  f4 aes4 aes2-- | % 28
  f2--\> aes4 aes4 \breathe | % 29
  g4 g4 bes4 bes4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes2-- | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Allegro moderato" 4 = 116 \mark \default b,4--\mf b,2-- b,4-- | % 1
  b,4-- b,2-- b,4-- | % 2
  dis4-- dis2-- dis4-- | % 3
  cis4-- cis2-- cis4-- | % 4
  dis4-- dis2-- \breathe dis4-- | % 5
  e4-- e2-- e4-- | % 6
  fisis4-- fisis2-- fisis4-- | % 7
  gis4-- gis2-- gis4-- | % 8
  \break
  \mark \default fisis2--\mp ais2-- | % 9
  ais4 ais4 fisis2-- \breathe | % 10
  gis2-- gis4 gis4 | % 11
  e4 e4 gis4 gis4 | % 12
  fisis1--\< | % 13
  e4 e4 gis4 gis4 | % 14
  gis4 e4 e2-- \breathe | % 15
  fisis2--\! fisis4 fisis4 | % 16
  \break
  \key aes \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ees2--\f ees2-- | % 25
  aes1-- | % 26
  g2-- g4 g4 | % 27
  g4 g4 bes2-- | % 28
  aes1--\> \breathe | % 29
  bes2-- ges4 ges4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key ges \major \tempo "Allegretto" 4. = 38 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \mark \default ees4\mp ees4 ges4 ees4 ees4 ees4 | % 9
  bes4 bes4 bes4 ges4 ges4 ges4 \breathe | % 10
  f4 f4 aes4 f4 f4 f4 | % 11
  ges4 ges4 ges4 ees4 ees4 ees4 \breathe | % 12
  ges4\< ges4 bes4 bes4 bes4 bes4 | % 13
  aes4 aes4 aes4 f4 f4 f4 \breathe | % 14
  ges4 ges4 ges4 ges4 ges4 ges4 | % 15
  f4\! f4 f4 f4 f4 f4 \breathe | % 16
  \break
  \key fis \major \tempo "Più mosso" 4. = 41 \mark \default ais4\f ais4 ais4 ais4 ais4 fis4 | % 17
  fis4 fis4 fis4 ais4 ais4 ais4 \breathe | % 18
  fis4 fis4 dis4 fis4 fis4 dis4 | % 19
  dis4 dis4 dis4 dis4 dis4 dis4 \breathe | % 20
  eis4\< eis4 gis4 eis4 eis4 eis4 | % 21
  fis4 fis4 fis4 ais4 ais4 ais4 \breathe | % 22
  gis4 gis4 gis4 gis4 gis4 gis4 | % 23
  eis4\! eis4 eis4 eis4 eis4 eis4 \breathe | % 24
  \break
  \mark \default fis4\mf fis4 fis4 fis4 fis4 ais4 | % 25
  ais4 ais4 ais4 eis4 eis4 eis4 \breathe | % 26
  gis4 gis4 eis4 gis4 gis4 eis4 | % 27
  ais4 ais4 fis4 fis4 fis4 fis4 \breathe | % 28
  fis4\> fis4 fis4 dis4 dis4 dis4 | % 29
  dis4 dis4 gis4 gis4 gis4 dis4 \breathe | % 30
  eis4^\markup { \italic "rit." } eis4 eis4 eis4 eis4 eis4 | % 31
  ais4\!\mp ais4 ais4 ais4 ais4 ais4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes4-.\mp r4 bes4-. | % 9
  r4 ces'4-. r4 ces'4-. | % 10
  r4 ces'4-. r4 ces'4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 ces'4-. r4 ces'4-. | % 14
  r4 ces'4-. r4 ces'4-. | % 15
  r4 bes4-.\! r4 bes4-. | % 16
  \break
  \mark \default ees4\mf ees8 f8 ges4 f4 | % 17
  ees8 ces4 ces4 des4 des8 | % 18
  ces4. bes,8 des2 \breathe | % 19
  d2 ces4 d4 | % 20
  ees2\< f4 aes4 | % 21
  ges8. f16 f4 ees2 \breathe | % 22
  ees4 f4 des4 \tuplet 3/2 { bes,8 aes,8 bes,8 } | % 23
  bes,4\! aes,8 bes,4 d4. | % 24
  \break
  \mark \default ges1\f \breathe | % 25
  ges2 f4 f4 | % 26
  aes2 ces'2 | % 27
  d'2 ces'2 \breathe | % 28
  bes2\> des'4 des'4 | % 29
  ces'1 | % 30
  d'1^\markup { \italic "rit." } \breathe | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \minor \tempo "Moderato waltz" 4 = 122 \mark \default r4 fis4-.\mp fis4-. | % 1
  r4 eis4-. eis4-. | % 2
  r4 eis4-. eis4-. | % 3
  r4 fis4-. fis4-. | % 4
  r4 eis4-. eis4-. | % 5
  r4 eis4-. eis4-. | % 6
  r4 eis4-. eis4-. | % 7
  r4 fis4-. fis4-. | % 8
  \break
  \key d \major \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4 = 131 \mark \default gis4\f eis4 eis4 | % 17
  eis4 eis4 eis4 | % 18
  a4 a4 a4 | % 19
  fis4 fis4 fis4 | % 20
  fis4\< fis4 fis4 | % 21
  a4 a4 a4 | % 22
  fis4 fis4 fis4 \breathe | % 23
  eis4\! eis4 eis4 | % 24
  \break
  \mark \default fis4\mf fis4 a4 | % 25
  fis4 fis4 fis4 | % 26
  eis4 eis4 gis4 | % 27
  a4 a4 a4 | % 28
  fis4\> fis4 a4 | % 29
  gis4 gis4 e4 \breathe | % 30
  eis4^\markup { \italic "rit." } eis4 eis4 | % 31
  a4\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default \tuplet 3/2 { des8-.\mp c8-. bes,8-. } c4-. des2 | % 9
  des4-. ees4-. f4-. ees8-. c8-. | % 10
  c4-. aes,4-. bes,16-. c16-. des8-. f4-. | % 11
  ges4-. ees4-. \tuplet 3/2 { des8-. c8-. des8-. } f4-. \breathe | % 12
  des4-.\< c4-. des4-. c8-. des8-. | % 13
  des2. c4-. | % 14
  c16-. ees16-. des16-. bes,16-. c4-. bes,2 | % 15
  bes,8-.\! des4-. ees8-. c2 \breathe | % 16
  \break
  \mark \default \tuplet 3/2 { des8-.\mf c8-. bes,8-. } c4-. des2 | % 17
  des4-. ees4-. f4-. ees8-. c8-. | % 18
  c4-. aes,4-. bes,16-. c16-. des8-. f4-. | % 19
  ges4-. ees4-. \tuplet 3/2 { des8-. c8-. des8-. } f4-. \breathe | % 20
  des4-.\< c4-. des4-. c8-. des8-. | % 21
  des2. c4-. | % 22
  c16-. ees16-. des16-. bes,16-. c4-. bes,2 | % 23
  bes,8-.\! des4-. ees8-. c2 \breathe | % 24
  \break
  \mark \default \tuplet 3/2 { des8-.\f c8-. bes,8-. } c4-. des2 | % 25
  des4-. ees4-. f4-. ees8-. c8-. | % 26
  c4-. aes,4-. bes,16-. c16-. des8-. f4-. | % 27
  ges4-. ees4-. \tuplet 3/2 { des8-. c8-. des8-. } f4-. \breathe | % 28
  f16-.\> ees16-. f16-. ees16-. f4-. ees2 | % 29
  des8.-. f16-. ges4-. aes2 | % 30
  aes4-.^\markup { \italic "rit." } ges8.-. ees16-. c2 | % 31
  des1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \minor \tempo "Maestoso" 2 = 46 \mark \default des'4\f des'4 des'2 | % 1
  ees'4. ees'4 ees'4. | % 2
  ees'4 ees'4 ees'4 ees'4 | % 3
  des'4. des'4 des'4. \breathe | % 4
  des'4 des'4 des'2 | % 5
  bes4. bes4 bes4. | % 6
  a4. a4 a4. | % 7
  des'1 \breathe | % 8
  \break
  \mark \default a2--\mp a2-- | % 9
  bes1-- | % 10
  bes2-- bes4 ges4 | % 11
  ges4 ees4 ges2-- \breathe | % 12
  a1--\< | % 13
  bes2-- bes4 bes4 | % 14
  bes4 bes4 bes2-- | % 15
  a2--\! \breathe a4 a4 | % 16
  \break
  \key ais \minor \tempo "Più mosso" 2 = 49 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default eis2--\ff eis2-- | % 25
  fis1-- | % 26
  eis2-- dis4 eis4 | % 27
  ais4 ais4 fis2-- \breathe | % 28
  dis1--\> | % 29
  dis2-- dis4 dis4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- | % 31
  eis2--\!\mp eis4 eis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \major \tempo "Adagio" 4 = 62 \mark \default b2--\p b2-- | % 1
  b2-- b2-- | % 2
  cis'2-- \breathe cis'2-- | % 3
  ais2-- ais2-- | % 4
  ais2-- ais2-- \breathe | % 5
  b2-- b2-- | % 6
  ais2-- ais2-- | % 7
  b2-- \breathe b2-- | % 8
  \break
  \mark \default ais4\mp ais4 ais4 ais4 | % 9
  ais1-- \breathe | % 10
  dis2-- dis4 dis4 | % 11
  dis4 fis4 fis2-- | % 12
  fis2--\< \breathe fis4 fis4 | % 13
  dis2-- gis4 dis4 | % 14
  e4 e4 gis2-- \breathe | % 15
  ais2--\! ais4 ais4 | % 16
  \break
  \key ces \major \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default ees4\mf ees4 ees4 ees4 | % 25
  aes1-- | % 26
  ges2-- \breathe ges4 ges4 | % 27
  ees4 ees4 aes2-- | % 28
  fes2--\> fes4 fes4 \breathe | % 29
  aes4 aes4 aes4 aes4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes2-- | % 31
  ees2--\!\mp \breathe ees4 ees4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key e \major \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default e1~--\mp e4 | % 9
  dis1~-- dis4 | % 10
  e1~-- e4 \breathe | % 11
  dis1~-- dis4 | % 12
  cis1~--\< cis4 | % 13
  e1~-- e4 \breathe | % 14
  e1~-- e4 | % 15
  dis1~--\! dis4 | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default gis4\mf gis8 a8 fis4 e2 \breathe | % 17
  fis2 gis4 a4 fis4 | % 18
  e8 fis8 e4 e4 gis2 | % 19
  gis2 \breathe a4 cis'4 dis'4 | % 20
  cis'4\< a4 b4 cis'4 dis'4 | % 21
  e'4 dis'8 b16 a16 b4 a2 \breathe | % 22
  a4. b8 cis'4 dis'4 b4 | % 23
  b2\! a4 fis2 | % 24
  \break
  \mark \default b,2\f \breathe cis2. | % 25
  dis2 e2. | % 26
  e4 dis4 dis4 e4 dis4 \breathe | % 27
  dis2 fis2. | % 28
  e2\> gis2. | % 29
  gis2 \breathe e4 dis2 | % 30
  dis4^\markup { \italic "rit." } e4 fis4 dis2 | % 31
  e1~\!\mp e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c4-.\mp bes,4-. aes,8.-. g,16-. bes,4-. | % 9
  bes,16-. des16-. f16-. g16-. f4-. f2 | % 10
  f4-. ees8-. des4-. ees4. | % 11
  ees2 \breathe c2 | % 12
  aes,4.\< bes,8-. c2 | % 13
  bes,8-. aes,16-. aes,16-. bes,8-. aes,16-. g,16-. g,2 | % 14
  aes,16-. c16-. aes,8-. g,4-. bes,2 \breathe | % 15
  bes,4-.\! \tuplet 3/2 { aes,4-. c8-. } bes,4-. des4-. | % 16
  \break
  \mark \default c4-.\mf bes,4-. aes,8.-. g,16-. bes,4-. | % 17
  bes,16-. des16-. f16-. g16-. f4-. f2 | % 18
  f4-. ees8-. des4-. ees4. \breathe | % 19
  ees2 c2 | % 20
  aes,4.\< bes,8-. c2 | % 21
  bes,8-. aes,16-. aes,16-. bes,8-. aes,16-. g,16-. g,2 | % 22
  aes,16-. c16-. aes,8-. g,4-. bes,2 \breathe | % 23
  bes,4-.\! \tuplet 3/2 { aes,4-. c8-. } bes,4-. des4-. | % 24
  \break
  \mark \default c4-.\f bes,4-. aes,8.-. g,16-. bes,4-. | % 25
  bes,16-. des16-. f16-. g16-. f4-. f2 | % 26
  f4-. ees8-. des4-. ees4. \breathe | % 27
  ees2 c2 | % 28
  c4-.\> c8-. c8-. des4-. f4-. | % 29
  f4-. des4-. c16-. ees16-. f8-. g4-. | % 30
  g2.^\markup { \italic "rit." } \breathe aes4-. | % 31
  aes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Adagio" 4 = 60 \mark \default ees2--\pp ees4-- | % 1
  ees2-- ees4-- | % 2
  ees2-- ees4-- \breathe | % 3
  ees2-- ees4-- | % 4
  d2-- d4-- | % 5
  ees2-- ees4-- \breathe | % 6
  d2-- d4-- | % 7
  ees2-- ees4-- | % 8
  \break
  \key bes \major \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 64 \mark \default ees4\mp ees4 ees4 | % 17
  ees4 ees4 ees4 | % 18
  f4 f4 f4 | % 19
  aes4 bes4 bes4 \breathe | % 20
  g4\< g4 g4 | % 21
  ees4 g4 g4 | % 22
  aes4 aes4 f4 | % 23
  f4\! f4 f4 \breathe | % 24
  \break
  \mark \default ees4\p ees4 ees4 | % 25
  g4 bes4 bes4 | % 26
  bes4 aes4 aes4 | % 27
  g4 g4 g4 \breathe | % 28
  aes4\> aes4 aes4 | % 29
  f4 f4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f4 | % 31
  g4\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ges \major \tempo "Tempo di valse" 4 = 128 \mark \default r4 ges4-.\mp ges4-. | % 1
  r4 f4-. f4-. | % 2
  r4 f4-. f4-. | % 3
  r4 ges4-. ges4-. | % 4
  r4 ges4-. ges4-. | % 5
  r4 aes4-. aes4-. | % 6
  r4 f4-. f4-. | % 7
  r4 ges4-. ges4-. | % 8
  \break
  \mark \default ges4\mf ges4 ees4 | % 9
  ees4 ees4 ees4 | % 10
  aes4 aes4 f4 | % 11
  ges4 bes4 bes4 | % 12
  f4\< f4 f4 | % 13
  aes4 f4 f4 \breathe | % 14
  ges4 ges4 ges4 | % 15
  f4\! f4 f4 | % 16
  \break
  \key fis \major \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default fis4 ais4 ais4 | % 25
  gis4 gis4 eis4 | % 26
  gis4 gis4 eis4 | % 27
  fis4 ais4 ais4 | % 28
  fis4\> dis4 dis4 | % 29
  dis4 gis4 dis4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis4 \breathe | % 31
  ais4\!\mp ais4 ais4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Allegretto" 4 = 90 \mark \default r4 ees4-.\mf r4 ees4-. | % 1
  r4 ees4-. r4 ees4-. | % 2
  r4 d4-. r4 d4-. | % 3
  r4 d4-. r4 d4-. | % 4
  r4 ees4-. r4 ees4-. | % 5
  r4 ees4-. r4 ees4-. | % 6
  r4 d4-. r4 d4-. | % 7
  r4 ees4-. r4 ees4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 90 \mark \default ees4\mp ees4 ges4 | % 9
  ees4 ees4 ees4 | % 10
  f4 f4 f4 | % 11
  aes4 aes4 bes4 | % 12
  bes4\< bes4 ges4 \breathe | % 13
  ees4 aes4 aes4 | % 14
  aes4 aes4 ees4 | % 15
  f4\! f4 f4 | % 16
  \break
  \time 4/4 \key dis \minor \tempo "Più mosso" 4 = 97 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default dis2--\f fis2-- | % 25
  dis1-- | % 26
  eis2-- eis4 eis4 | % 27
  fis4 fis4 fis2-- \breathe | % 28
  dis2--\> fis4 fis4 | % 29
  eis4 eis4 gis4 gis4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \major \tempo "Andante" 4 = 70 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default gis2.--\mp | % 9
  fis2.-- | % 10
  e2.-- | % 11
  b,2.-- \breathe | % 12
  a,2.--\< | % 13
  gis,2.-- | % 14
  cis2.-- | % 15
  b,2.--\! \breathe | % 16
  \break
  \mark \default e4\mf dis4 b,4 | % 17
  b,4 \tuplet 3/2 { gis,8 e,8 fis,8 } gis,4 | % 18
  gis,4 a,4 fis,4 | % 19
  gis,4 e,2 \breathe | % 20
  e,4.\< gis,8 e,4 | % 21
  e,16 e,16 e,16 e,16 e,4 gis,4 | % 22
  a,8 b,8 cis4 dis4 | % 23
  dis4\! fis4 gis4 \breathe | % 24
  \break
  \mark \default gis,2\f a,4 | % 25
  b,2. | % 26
  cis4 dis2 | % 27
  dis4 fis4 e4 \breathe | % 28
  e4\> fis4 dis4 | % 29
  e4 e4 fis4 | % 30
  fis4^\markup { \italic "rit." } e2 | % 31
  e2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key bes \major \tempo "Moderato" 4 = 60 \mark \default bes2--\p bes2-- bes4-- | % 1
  bes2-- bes2-- \breathe bes4-- | % 2
  bes2-- bes2-- bes4-- | % 3
  a2-- a2-- \breathe a4-- | % 4
  bes2-- bes2-- bes4-- | % 5
  bes2-- bes2-- \breathe bes4-- | % 6
  a2-- a2-- a4-- | % 7
  bes2-- bes2-- \breathe bes4-- | % 8
  \break
  \key d \major \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 64 \mark \default f4\f f4 f4 a4 a4 | % 17
  bes4 bes4 bes4 g4 bes4 \breathe | % 18
  a4 a4 a4 a4 a4 | % 19
  f4 f4 ees4 f4 f4 \breathe | % 20
  bes4\< bes4 bes4 bes4 bes4 | % 21
  g4 g4 g4 bes4 g4 \breathe | % 22
  ees4 ees4 ees4 g4 g4 | % 23
  a4\! a4 a4 a4 a4 \breathe | % 24
  \break
  \mark \default f4\mf f4 f4 bes4 bes4 | % 25
  bes4 bes4 bes4 bes4 bes4 \breathe | % 26
  bes4 bes4 g4 g4 g4 | % 27
  a4 a4 a4 f4 a4 \breathe | % 28
  bes4\> bes4 bes4 g4 g4 | % 29
  g4 g4 g4 g4 g4 \breathe | % 30
  a4^\markup { \italic "rit." } a4 a4 a4 a4 | % 31
  f4\!\mp f4 f4 f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \major \tempo "Moderato" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default dis2.\mp cis4-. | % 9
  \tuplet 3/2 { cis8-. dis8-. cis8-. } e4-. e2 | % 10
  e4-. dis8.-. b,16-. ais,2 | % 11
  ais,4-. gis,4-. fis,4-. e,8-. gis,8-. \breathe | % 12
  dis2\< cis2 | % 13
  cis4-. ais,8-. cis4-. e4. | % 14
  e8.-. fis16-. e4-. cis2 | % 15
  cis8-.\! dis8-. fis8-. e8-. dis2 \breathe | % 16
  \break
  \mark \default dis2.\mf cis4-. | % 17
  \tuplet 3/2 { cis8-. dis8-. cis8-. } e4-. e2 | % 18
  e4-. dis8.-. b,16-. ais,2 | % 19
  ais,4-. gis,4-. fis,4-. e,8-. gis,8-. \breathe | % 20
  dis2\< cis2 | % 21
  cis4-. ais,8-. cis4-. e4. | % 22
  e8.-. fis16-. e4-. cis2 | % 23
  cis8-.\! dis8-. fis8-. e8-. dis2 \breathe | % 24
  \break
  \mark \default dis'2.\f cis'4-. | % 25
  \tuplet 3/2 { cis'8-. dis'8-. cis'8-. } e'4-. e'2 | % 26
  e'4-. dis'8.-. b16-. ais2 | % 27
  ais4-. gis4-. fis4-. e8-. gis8-. \breathe | % 28
  fis4-.\> gis4-. ais8.-. ais16-. gis4-. | % 29
  gis2 ais2 | % 30
  ais4-.^\markup { \italic "rit." } b8-. dis'8-. cis'4-. b4-. | % 31
  b1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Rock" 4 = 118 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key des \major \mark \default f2--\mp f2-- | % 9
  ees1-- | % 10
  f2-- f4 bes4 | % 11
  bes4 bes4 ges2-- | % 12
  f1--\< \breathe | % 13
  bes2-- ges4 ges4 | % 14
  ges4 ges4 bes2-- | % 15
  f2--\! f4 f4 | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 127 \mark \default g2--\f g2-- | % 17
  bes1-- \breathe | % 18
  aes2-- aes4 aes4 | % 19
  ees4 ees4 ees2-- | % 20
  ees2--\< ees4 ees4 | % 21
  aes2-- aes4 f4 | % 22
  f4 f4 f2-- \breathe | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default ees4\ff ees4 ees4 ees4 | % 25
  f4 f4 f2-- | % 26
  bes2-- bes4 g4 | % 27
  ees4 ees4 ees4 ees4 \breathe | % 28
  aes1--\> | % 29
  bes2-- bes4 bes4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key cis \minor \tempo "Andante" 4. = 36 \mark \default e2--\pp e2-- e2-- | % 1
  e2-- e2-- \breathe e2-- | % 2
  dis2-- dis2-- dis2-- | % 3
  dis2-- \breathe dis2-- dis2-- | % 4
  e2-- e2-- e2-- \breathe | % 5
  bis,2-- bis,2-- bis,2-- | % 6
  bis,2-- bis,2-- \breathe bis,2-- | % 7
  cis2-- cis2-- cis2-- | % 8
  \break
  \mark \default dis4\p dis4 dis4 dis4 dis4 dis4 \breathe | % 9
  e4 e4 e4 e4 e4 e4 | % 10
  dis4 dis4 dis4 dis4 dis4 fis4 \breathe | % 11
  dis4 dis4 dis4 dis4 dis4 dis4 | % 12
  e4\< e4 e4 gis4 gis4 gis4 \breathe | % 13
  fis4 fis4 fis4 a4 a4 a4 | % 14
  gis4 gis4 gis4 gis4 gis4 gis4 \breathe | % 15
  gis4\! gis4 gis4 gis4 gis4 gis4 | % 16
  \break
  \mark \default R1*12/8 | % 17
  R1*12/8 | % 18
  R1*12/8 | % 19
  R1*12/8 | % 20
  R1*12/8 | % 21
  R1*12/8 | % 22
  R1*12/8 | % 23
  R1*12/8 | % 24
  \break
  \key ees \minor \mark \default f4 f4 f4 f4 f4 f4 | % 25
  ees4 ees4 ees4 ees4 ees4 ees4 \breathe | % 26
  ees4 ees4 aes4 ees4 ees4 ees4 | % 27
  ees4 ees4 ees4 ees4 ees4 ees4 \breathe | % 28
  ees4\> ees4 ees4 aes4 aes4 aes4 | % 29
  f4 f4 f4 f4 f4 aes4 \breathe | % 30
  aes4^\markup { \italic "rit." } aes4 aes4 aes4 aes4 aes4 | % 31
  ges4\!\mp ges4 ges4 ges4 ges4 ges4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 des'4-.\mp r4 des'4-. | % 9
  r4 des'4-. r4 des'4-. | % 10
  r4 des'4-. r4 des'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 des'4-.\< r4 des'4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default f4\mf aes8. f16 f2 | % 17
  ges4. aes8 c'4 bes4 | % 18
  bes16 c'16 des'8 c'4 bes2 \breathe | % 19
  aes2 \tuplet 3/2 { c'4 des'8 } c'4 | % 20
  des'4.\< ees'8 f'4 ees'4 | % 21
  des'2 \breathe \tuplet 3/2 { bes4 ges8 } f4 | % 22
  ges4 aes4 ges4 aes8 bes8 | % 23
  c'8\! bes8 aes4 ges2 \breathe | % 24
  \break
  \mark \default f1\f | % 25
  ges4 f4 f2 | % 26
  f2 \breathe f2 | % 27
  aes1 | % 28
  aes1\> \breathe | % 29
  bes4 des'4 c'4 bes4 | % 30
  c'2^\markup { \italic "rit." } des'2 | % 31
  des'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key gis \minor \tempo "Allegro" 4 = 96 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default dis'4-.\mp dis'4-. cis'8.-. dis'16-. dis'4-. | % 9
  e'4-. cis'4-. ais2 | % 10
  gis8.-. fis16-. gis4-. fis2 | % 11
  fisis2 gis4-. fisis4-. \breathe | % 12
  gis4.\< b8-. gis2 | % 13
  gis4. fis8-. gis4-. gis4-. | % 14
  gis8.-. ais16-. b4-. dis'2 | % 15
  dis'8.-.\! e'16-. e'4-. dis'2 \breathe | % 16
  \break
  \mark \default dis'4-.\mf dis'4-. cis'8.-. dis'16-. dis'4-. | % 17
  e'4-. cis'4-. ais2 | % 18
  gis8.-. fis16-. gis4-. fis2 | % 19
  fisis2 gis4-. fisis4-. \breathe | % 20
  gis4.\< b8-. gis2 | % 21
  gis4. fis8-. gis4-. gis4-. | % 22
  gis8.-. ais16-. b4-. dis'2 | % 23
  dis'8.-.\! e'16-. e'4-. dis'2 \breathe | % 24
  \break
  \mark \default dis4-.\f dis4-. cis8.-. dis16-. dis4-. | % 25
  e4-. cis4-. ais,2 | % 26
  gis,8.-. fis,16-. gis,4-. fis,2 | % 27
  fisis,2 gis,4-. fisis,4-. \breathe | % 28
  gis,8-.\> gis,8-. ais,16-. b,16-. dis16-. e16-. fis2 | % 29
  gis4-. ais4-. fis4. fis8-. | % 30
  fisis4-.^\markup { \italic "rit." } gis4-. e4. gis8-. | % 31
  gis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key fis \minor \tempo "Allegretto" 4. = 70 \mark \default r8 cis8-.\mf cis8-. r8 cis8-. cis8-. | % 1
  r8 d8-. d8-. r8 d8-. d8-. | % 2
  r8 d8-. d8-. r8 d8-. d8-. | % 3
  r8 cis8-. cis8-. r8 cis8-. cis8-. | % 4
  r8 cis8-. cis8-. r8 cis8-. cis8-. | % 5
  r8 d8-. d8-. r8 d8-. d8-. | % 6
  r8 eis8-. eis8-. r8 eis8-. eis8-. | % 7
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 8
  \break
  \key a \major \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  R1*6/8 | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4. = 75 \mark \default gis4\f gis4 eis4 | % 17
  eis4 eis4 gis4 | % 18
  fis4 a4 a4 | % 19
  fis4 fis4 fis4 | % 20
  gis4\< gis4 e4 | % 21
  e4 e4 gis4 \breathe | % 22
  fis4 fis4 fis4 | % 23
  eis4\! eis4 eis4 | % 24
  \break
  \mark \default fis4\mf fis4 a4 | % 25
  a4 a4 e4 | % 26
  e4 e4 gis4 | % 27
  gis4 gis4 eis4 \breathe | % 28
  fis4\> fis4 a4 | % 29
  gis4 gis4 e4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis4 | % 31
  a4\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Andante" 4 = 70 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ges2--\mp ges2-- | % 9
  ees1-- | % 10
  f2-- f4 f4 \breathe | % 11
  bes4 bes4 bes2-- | % 12
  bes1--\< | % 13
  bes2-- bes4 bes4 \breathe | % 14
  aes4 aes4 aes2-- | % 15
  f2--\! f4 f4 | % 16
  \break
  \key fis \major \mark \default fis2--\f fis2-- \breathe | % 17
  eis1-- | % 18
  ais2-- ais4 ais4 | % 19
  gis4 gis4 gis2-- \breathe | % 20
  fis2--\< fis4 fis4 | % 21
  eis2-- eis4 eis4 | % 22
  dis4 dis4 dis2-- \breathe | % 23
  eis2--\! eis4 eis4 | % 24
  \break
  \mark \default fis4\mf fis4 fis4 fis4 | % 25
  fis4 fis4 fis2-- \breathe | % 26
  dis2-- gis4 gis4 | % 27
  eis4 eis4 eis4 eis4 | % 28
  fis1--\> \breathe | % 29
  gis2-- dis4 dis4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis2-- | % 31
  ais2--\!\mp ais4 ais4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short. The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \major \tempo "Bossa nova" 4 = 104 \mark \default r8 b8-.\mf r8 b8-. r8 b8-. r8 b8-. | % 1
  r8 b8-. r8 b8-. r4 b4-. | % 2
  r8 b8-. r8 b8-. r8 b8-. r8 b8-. | % 3
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 4
  r8 cis'8-. r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 5
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 6
  r8 ais8-. r8 ais8-. r8 ais8-. r8 ais8-. | % 7
  r8 b8-. r8 b8-. r4 b4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 104 \mark \default dis4\mp dis4 dis4 | % 9
  dis4 dis4 fis4 | % 10
  fis4 e4 fis4 | % 11
  fis4 fis4 e4 | % 12
  dis4\< dis4 dis4 \breathe | % 13
  dis4 dis4 fis4 | % 14
  fis4 fis4 fis4 | % 15
  ais4\! ais4 ais4 | % 16
  \break
  \time 4/4 \key ces \major \tempo "Più mosso" 4 = 112 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ees2--\f ges2-- | % 25
  bes4 bes4 bes2-- | % 26
  ees2-- ees4 ees4 | % 27
  fes4 fes4 fes4 fes4 | % 28
  fes1--\> \breathe | % 29
  aes2-- fes4 fes4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes2-- | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key fis \minor \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default cis1~--\mp cis4 | % 9
  e1~-- e4 | % 10
  fis1~-- fis4 \breathe | % 11
  eis1~-- eis4 | % 12
  fis1~--\< fis4 | % 13
  d1~-- d4 \breathe | % 14
  d1~-- d4 | % 15
  cis1~--\! cis4 | % 16
  \break
  \mark \default a4.\mf gis8 a4 b2 \breathe | % 17
  b4 a4 gis4 a8 gis8 gis4 | % 18
  fis2 gis2. | % 19
  gis2 \breathe fis8 gis16 fis16 eis4 gis4 | % 20
  fis8\< e8 e4 gis4 e2 | % 21
  fis8 gis8 fis4 e4 e2 \breathe | % 22
  fis4 gis4 fis4 gis8 b8 cis'4 | % 23
  cis'8\! b8 cis'4 cis'4 d'2 | % 24
  \break
  \mark \default a,2\f \breathe b,2. | % 25
  b,2. cis2 | % 26
  d2. \breathe cis2 | % 27
  cis4 b,4 d4 b,2 | % 28
  cis2.\> cis2 \breathe | % 29
  d4 e4 d4 e2 | % 30
  eis2^\markup { \italic "rit." } gis4 eis2 | % 31
  fis1~\!\mp fis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Lento" 4 = 52 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default eis2--\p eis2-- | % 9
  gis4 gis4 gis2-- \breathe | % 10
  ais2-- ais4 ais4 | % 11
  fis4 fis4 fis4 dis4 \breathe | % 12
  gis1--\< | % 13
  ais4 ais4 ais4 ais4 \breathe | % 14
  fis4 fis4 dis2-- | % 15
  dis2--\! dis4 dis4 \breathe | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 56 \mark \default ees4\mp ees4 ees4 ges4 | % 17
  f4 f4 f2-- | % 18
  ges2-- \breathe ges4 ees4 | % 19
  f4 f4 f4 aes4 | % 20
  aes2--\< aes4 ges4 \breathe | % 21
  f4 f4 f4 f4 | % 22
  ges4 ges4 ees2-- | % 23
  ees2--\! \breathe ees4 ees4 | % 24
  \break
  \mark \default aes4\p aes4 aes4 f4 | % 25
  ees1-- \breathe | % 26
  f2-- f4 aes4 | % 27
  ges4 bes4 bes2-- | % 28
  ges1--\> \breathe | % 29
  ees2-- ges4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees2-- | % 31
  f2--\!\mp \breathe f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegro" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default eis8-.\mp cis4-. dis4-. eis4-. fis8-. | % 9
  fis4-. gis4-. gis2 | % 10
  gis4-. fis4-. eis4-. cis4-. | % 11
  \tuplet 3/2 { eis4-. fis8-. } gisis4-. eis2 \breathe | % 12
  cis4-.\< ais,4-. cis8-. dis16-. cis16-. bis,4-. | % 13
  ais,2 \tuplet 3/2 { bis,4-. cis8-. } bis,4-. | % 14
  bis,4-. dis8-. cis16-. dis16-. eis2 | % 15
  eis2\! \breathe eis4-. fis4-. | % 16
  \break
  \mark \default eis8-.\mf cis4-. dis4-. eis4-. fis8-. | % 17
  fis4-. gis4-. gis2 | % 18
  gis4-. fis4-. eis4-. cis4-. \breathe | % 19
  \tuplet 3/2 { eis4-. fis8-. } gisis4-. eis2 | % 20
  cis4-.\< ais,4-. cis8-. dis16-. cis16-. bis,4-. | % 21
  ais,2 \tuplet 3/2 { bis,4-. cis8-. } bis,4-. | % 22
  bis,4-. dis8-. cis16-. dis16-. eis2 \breathe | % 23
  eis2\! eis4-. fis4-. | % 24
  \break
  \mark \default eis8-.\f cis4-. dis4-. eis4-. fis8-. | % 25
  fis4-. gis4-. gis2 | % 26
  gis4-. fis4-. eis4-. cis4-. \breathe | % 27
  \tuplet 3/2 { eis4-. fis8-. } gisis4-. eis2 | % 28
  eis16-.\> cis16-. eis8-. dis4-. dis2 | % 29
  dis8-. eis4-. fis8-. dis2 | % 30
  eis2^\markup { \italic "rit." } \breathe \tuplet 3/2 { cis4-. dis8-. } bis,4-. | % 31
  ais,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Vivace" 4 = 108 \mark \default gis4--\mf gis2-- gis4-- r4 | % 1
  fisis4-- fisis2-- fisis4-- r4 | % 2
  fisis4-- fisis2-- fisis4-- r4 | % 3
  gis4-- gis2-- gis4-- r4 | % 4
  ais4-- ais2-- ais4-- r4 | % 5
  b4-- b2-- b4-- r4 | % 6
  ais4-- ais2-- ais4-- r4 | % 7
  b4-- b2-- b4-- r4 | % 8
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
  \key aes \minor \tempo "Più mosso" 4 = 116 \mark \default aes4 aes4 aes4 aes4 aes4 | % 17
  aes4 aes4 fes4 fes4 fes4 | % 18
  ees4 ees4 ees4 ees4 ees4 | % 19
  ees4 ees4 ees4 ees4 ees4 \breathe | % 20
  aes4\< aes4 aes4 aes4 aes4 | % 21
  aes4 aes4 fes4 fes4 fes4 | % 22
  aes4 aes4 aes4 aes4 aes4 | % 23
  g4\! g4 g4 g4 g4 \breathe | % 24
  \break
  \mark \default ees4\f ees4 aes4 aes4 aes4 | % 25
  g4 g4 bes4 g4 g4 | % 26
  bes4 bes4 g4 g4 g4 | % 27
  aes4 aes4 aes4 ees4 ees4 \breathe | % 28
  aes4\> aes4 fes4 fes4 fes4 | % 29
  bes4 bes4 ges4 ges4 ges4 | % 30
  g4^\markup { \italic "rit." } g4 g4 g4 g4 | % 31
  ees4\!\mp ees4 ees4 ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "The dotted rhythms bounce: play the short note short and light.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key fis \major \tempo "Jig tempo" 4. = 78 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \mark \default fis4\mp fis4 ais4 | % 9
  fis4 ais4 ais4 | % 10
  eis4 eis4 gis4 | % 11
  eis4 gis4 gis4 | % 12
  fis4\< fis4 ais4 | % 13
  dis4 dis4 fis4 \breathe | % 14
  fis4 fis4 fis4 | % 15
  eis4\! eis4 eis4 | % 16
  \break
  \key ges \major \mark \default ges4\f ges4 ees4 | % 17
  ees4 ees4 ees4 | % 18
  f4 f4 aes4 | % 19
  bes4 ges4 ges4 \breathe | % 20
  ges4\< ges4 ees4 | % 21
  ges4 ees4 ees4 | % 22
  ees4 ees4 ees4 | % 23
  f4\! f4 f4 | % 24
  \break
  \mark \default ges4\mf ges4 ges4 | % 25
  bes4 bes4 ges4 \breathe | % 26
  f4 f4 f4 | % 27
  aes4 aes4 f4 | % 28
  ges4\> ges4 bes4 | % 29
  aes4 aes4 ees4 | % 30
  f4^\markup { \italic "rit." } f4 f4 | % 31
  bes4\!\mp bes4 bes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \minor \tempo "Andante" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ges2.--\mp | % 9
  aes2.-- | % 10
  aes2.-- | % 11
  bes2.-- \breathe | % 12
  ces'2.--\< | % 13
  ces'2.-- | % 14
  bes2.-- | % 15
  bes2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default ees2\mf ees4 | % 17
  ees16 ges16 bes16 aes16 ges4 f4 | % 18
  f2. | % 19
  ges8 aes4 bes4 ges8 \breathe | % 20
  ges16\< aes16 bes16 aes16 ces'4 bes4 | % 21
  ces'4 bes8. aes16 ges4 | % 22
  f4 ees8. ees16 f4 | % 23
  f8\! ges8 ees4 f4 \breathe | % 24
  \break
  \mark \default ees4\f ees2 | % 25
  ees2 ges4 | % 26
  aes4 ces'4 des'4 | % 27
  des'2 \breathe des'4 | % 28
  ees'2.\> | % 29
  ees'2 f'4 | % 30
  f'2.^\markup { \italic "rit." } | % 31
  ees'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 100 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f,4-.\mp ees,16-. ees,16-. ees,16-. ges,16-. aes,4-. bes,4-. | % 9
  bes,2 aes,4. f,8-. | % 10
  ges,2. aes,4-. | % 11
  \tuplet 3/2 { aes,4-. c8-. } ees4-. ges2 \breathe | % 12
  aes,4-.\< f,4-. aes,16-. ges,16-. aes,8-. bes,4-. | % 13
  bes,4-. des4-. c4-. bes,8-. c8-. | % 14
  bes,8-. c4-. des4-. bes,4-. aes,8-. | % 15
  aes,4-.\! ges,8-. ees,16-. f,16-. ees,2 \breathe | % 16
  \break
  \mark \default f,4-.\mf ees,16-. ees,16-. ees,16-. ges,16-. aes,4-. bes,4-. | % 17
  bes,2 aes,4. f,8-. | % 18
  ges,2. aes,4-. | % 19
  \tuplet 3/2 { aes,4-. c8-. } ees4-. ges2 \breathe | % 20
  aes,4-.\< f,4-. aes,16-. ges,16-. aes,8-. bes,4-. | % 21
  bes,4-. des4-. c4-. bes,8-. c8-. | % 22
  bes,8-. c4-. des4-. bes,4-. aes,8-. | % 23
  aes,4-.\! ges,8-. ees,16-. f,16-. ees,2 \breathe | % 24
  \break
  \mark \default f,4-.\f ees,16-. ees,16-. ees,16-. ges,16-. aes,4-. bes,4-. | % 25
  bes,2 aes,4. f,8-. | % 26
  ges,2. aes,4-. | % 27
  \tuplet 3/2 { aes,4-. c8-. } ees4-. ges2 \breathe | % 28
  f4-.\> aes8-. ges4-. aes8-. aes4-. | % 29
  bes4-. ges4-. ges16-. aes16-. f8-. ges4-. | % 30
  aes8.-.^\markup { \italic "rit." } ges16-. f4-. des2 | % 31
  des1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \minor \tempo "Allegretto" 4 = 92 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default aes4\mp aes4 fes4 fes4 | % 9
  ees1-- | % 10
  g2-- bes4 bes4 | % 11
  aes4 aes4 fes2-- \breathe | % 12
  fes2--\< fes4 fes4 | % 13
  ges2-- ees4 ees4 | % 14
  aes4 fes4 fes2-- | % 15
  g2--\! \breathe g4 g4 | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4 = 99 \mark \default gis4\mf gis4 gis4 gis4 | % 17
  gis4 gis4 gis2-- | % 18
  e2-- gis4 gis4 | % 19
  e4 e4 gis4 gis4 \breathe | % 20
  dis1--\< | % 21
  gis4 gis4 gis4 gis4 | % 22
  gis4 e4 e2-- | % 23
  fisis2--\! fisis4 fisis4 \breathe | % 24
  \break
  \mark \default dis4\f dis4 dis4 dis4 | % 25
  dis1-- | % 26
  dis2-- dis4 dis4 | % 27
  fisis4 ais4 ais2-- \breathe | % 28
  gis1--\> | % 29
  ais2-- fis4 fis4 | % 30
  fisis4^\markup { \italic "rit." } fisis4 fisis2-- | % 31
  dis2--\!\mp dis4 dis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key dis \minor \tempo "Adagio" 4 = 52 \mark \default ais2--\pp ais4-- | % 1
  b2-- b4-- | % 2
  b2-- \breathe b4-- | % 3
  cisis'2-- cisis'4-- | % 4
  dis'2-- dis'4-- | % 5
  dis'2-- \breathe dis'4-- | % 6
  cisis'2-- cisis'4-- | % 7
  dis'2-- dis'4-- | % 8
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
  \key ees \minor \mark \default f4\mp f4 f4 | % 17
  ees4 ees4 ges4 | % 18
  f4 f4 f4 \breathe | % 19
  ges4 ges4 bes4 | % 20
  aes4\< aes4 f4 | % 21
  bes4 bes4 ges4 \breathe | % 22
  aes4 aes4 ees4 | % 23
  f4\! f4 f4 | % 24
  \break
  \mark \default ges4\p ges4 ges4 \breathe | % 25
  ees4 ees4 ees4 | % 26
  ees4 ees4 ees4 | % 27
  f4 f4 aes4 \breathe | % 28
  ees4\> ges4 ges4 | % 29
  f4 f4 aes4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes4 \breathe | % 31
  ges4\!\mp ges4 ges4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ais \minor \tempo "Tempo di marcia" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \key ees \minor \tempo "Tempo" 4 = 106 \mark \default ges4\f ges4 ges4 | % 9
  f4 f4 f4 | % 10
  f4 aes4 aes4 | % 11
  ees4 ees4 ees4 | % 12
  ges4\< ges4 ges4 | % 13
  ges4 ges4 ees4 \breathe | % 14
  ees4 ees4 ees4 | % 15
  ges4\! ges4 ges4 | % 16
  \break
  \time 4/4 \key bes \minor \tempo "Più mosso" 4 = 114 \mark \default a2-- a2-- | % 17
  a1-- | % 18
  bes2-- bes4 bes4 \breathe | % 19
  aes4 f4 aes2-- | % 20
  ges1--\< | % 21
  f2-- f4 f4 | % 22
  ees4 ges4 ges2-- | % 23
  a2--\! \breathe a4 a4 | % 24
  \break
  \mark \default f2--\ff f2-- | % 25
  bes4 bes4 bes2-- | % 26
  a2-- f4 f4 | % 27
  ees4 ees4 ees4 ees4 \breathe | % 28
  bes1--\> | % 29
  aes2-- aes4 aes4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 cis'4-.\mp r4 cis'4-. | % 9
  r4 bis4-. r4 bis4-. | % 10
  r4 cis'4-. r4 cis'4-. | % 11
  r4 gis4-. r4 gis4-. | % 12
  r4 ais4-.\< r4 ais4-. | % 13
  r4 gis4-. r4 gis4-. | % 14
  r4 ais4-. r4 ais4-. | % 15
  r4 gis4-.\! r4 gis4-. | % 16
  \break
  \mark \default eis2.\mf fis4 | % 17
  gis4 fis16 eis16 dis16 dis16 eis4 gis4 | % 18
  ais2 gis4. ais8 | % 19
  gis4 gis8 ais4 bis4. \breathe | % 20
  cis'2.\< cis'4 | % 21
  cis'16 bis16 ais8 gis4 bis2 | % 22
  ais4 gis4 ais4 bis8 cis'8 | % 23
  dis'4\! bis8. gis16 gis2 \breathe | % 24
  \break
  \mark \default eis1\f | % 25
  dis1 | % 26
  eis2 eis4 dis4 | % 27
  eis2 \breathe eis4 gis4 | % 28
  ais4\> cis'4 cis'4 ais4 | % 29
  gis2 bis4 gis4 | % 30
  gis2^\markup { \italic "rit." } ais4 cis'4 \breathe | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ges \major \tempo "Allegro" 4. = 72 \mark \default r8 bes8-.\mf bes8-. r8 bes8-. bes8-. | % 1
  r8 des'8-. des'8-. r8 des'8-. des'8-. | % 2
  r8 ces'8-. ces'8-. r8 ces'8-. ces'8-. | % 3
  r8 ces'8-. ces'8-. r8 ces'8-. ces'8-. | % 4
  r8 ces'8-. ces'8-. r8 ces'8-. ces'8-. | % 5
  r8 des'8-. des'8-. r8 des'8-. des'8-. | % 6
  r8 des'8-. des'8-. r8 des'8-. des'8-. | % 7
  r8 bes8-. bes8-. r8 bes8-. bes8-. \breathe | % 8
  \break
  \key bes \major \mark \default f4\mp f4 f4 | % 9
  f4 f4 f4 | % 10
  f4 f4 a4 | % 11
  bes4 g4 bes4 | % 12
  a4\< a4 a4 | % 13
  bes4 bes4 g4 | % 14
  bes4 bes4 g4 \breathe | % 15
  f4\! f4 f4 | % 16
  \break
  \key fis \major \tempo "Più mosso" 4. = 77 \mark \default R1*6/8 | % 17
  R1*6/8 | % 18
  R1*6/8 | % 19
  R1*6/8 | % 20
  R1*6/8 | % 21
  R1*6/8 | % 22
  R1*6/8 | % 23
  R1*6/8 | % 24
  \break
  \mark \default eis4\mf eis4 gis4 | % 25
  fis4 fis4 fis4 | % 26
  gis4 gis4 gis4 | % 27
  eis4 eis4 eis4 | % 28
  fis4\> fis4 ais4 | % 29
  gis4 gis4 dis4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis4 \breathe | % 31
  ais4\!\mp ais4 ais4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key aes \minor \tempo "Allegretto" 4 = 96 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default ees'4-.\mp des'8-. bes8-. ges4-. fes4-. | % 9
  fes16-. ges16-. bes8-. des'4-. ees'2 | % 10
  des'4-. ees'4-. fes'16-. des'16-. ces'8-. bes4-. | % 11
  bes8-. g4-. aes8-. ces'2 | % 12
  ees4-.\< fes4-. aes4. ces'8-. \breathe | % 13
  ces'2 ces'2 | % 14
  des'4. bes8-. ces'4-. des'4-. | % 15
  ees'8-.\! fes'4-. ees'8-. fes'2 | % 16
  \break
  \mark \default ees'4-.\mf des'8-. bes8-. ges4-. fes4-. | % 17
  fes16-. ges16-. bes8-. des'4-. ees'2 \breathe | % 18
  des'4-. ees'4-. fes'16-. des'16-. ces'8-. bes4-. | % 19
  bes8-. g4-. aes8-. ces'2 | % 20
  ees4-.\< fes4-. aes4. ces'8-. | % 21
  ces'2 ces'2 | % 22
  des'4. bes8-. ces'4-. des'4-. \breathe | % 23
  ees'8-.\! fes'4-. ees'8-. fes'2 | % 24
  \break
  \mark \default ees4-.\f des8-. bes,8-. ges,4-. fes,4-. | % 25
  fes,16-. ges,16-. bes,8-. des4-. ees2 | % 26
  des4-. ees4-. fes16-. des16-. ces8-. bes,4-. | % 27
  bes,8-. g,4-. aes,8-. ces2 \breathe | % 28
  ces8-.\> bes,4-. ces4-. ees4-. des8-. | % 29
  des4-. ces8.-. ees16-. des2 | % 30
  ees8-.^\markup { \italic "rit." } g8-. bes8-. ces'8-. aes2 | % 31
  aes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key des \major \tempo "Waltz" 4 = 132 \mark \default r4 des'4-.\mp des'4-. | % 1
  r4 c'4-. c'4-. | % 2
  r4 des'4-. des'4-. | % 3
  r4 c'4-. c'4-. | % 4
  r4 des'4-. des'4-. | % 5
  r4 c'4-. c'4-. | % 6
  r4 c'4-. c'4-. | % 7
  r4 des'4-. des'4-. | % 8
  \break
  \key ges \major \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \key cis \major \tempo "Più mosso" 4 = 142 \mark \default eis4\f eis4 ais4 | % 17
  fis4 ais4 ais4 | % 18
  eis4 eis4 ais4 | % 19
  ais4 ais4 ais4 | % 20
  eis4\< gis4 gis4 | % 21
  fis4 fis4 fis4 | % 22
  fis4 fis4 dis4 | % 23
  dis4\! dis4 dis4 | % 24
  \break
  \mark \default gis4\mf gis4 gis4 \breathe | % 25
  fis4 dis4 dis4 | % 26
  gis4 gis4 gis4 | % 27
  gis4 gis4 fis4 | % 28
  eis4\> eis4 eis4 | % 29
  dis4 dis4 fis4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis4 | % 31
  eis4\!\mp eis4 eis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key fis \major \tempo "Andante" 4 = 90 \mark \default r4 fis4-.\mf | % 1
  r4 eis4-. | % 2
  r4 fis4-. | % 3
  r4 ais4-. | % 4
  r4 gis4-. | % 5
  r4 fis4-. | % 6
  r4 gis4-. | % 7
  r4 fis4-. | % 8
  \break
  \mark \default R1*2/4 | % 9
  R1*2/4 | % 10
  R1*2/4 | % 11
  R1*2/4 | % 12
  R1*2/4 | % 13
  R1*2/4 | % 14
  R1*2/4 | % 15
  R1*2/4 | % 16
  \break
  \key ges \major \mark \default aes4 f4 | % 17
  ges4 ges4 | % 18
  ees4 ges4 | % 19
  aes4 aes4 | % 20
  f4\< f4 | % 21
  bes4 bes4 | % 22
  aes4 aes4 | % 23
  f4\! f4 \breathe | % 24
  \break
  \mark \default ges4\f bes4 | % 25
  ees4 ees4 | % 26
  aes4 f4 | % 27
  ges4 ges4 | % 28
  ges4\> ees4 | % 29
  ees4 ees4 | % 30
  f4^\markup { \italic "rit." } f4 | % 31
  bes4\!\mp bes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Moderato" 4 = 74 \mark \default R1*5/4 | % 1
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
  ais1~-- ais4 | % 12
  gis1~--\< gis4 | % 13
  gis1~-- gis4 \breathe | % 14
  gis1~-- gis4 | % 15
  fisis1~--\! fisis4 | % 16
  \break
  \tempo "Più mosso" 4 = 79 \mark \default gis2.\mf gis2 \breathe | % 17
  gis2. ais2 | % 18
  gis2 gis4 e2 | % 19
  dis4 dis8 dis8 fisis4 gis2 \breathe | % 20
  gis2\< ais8 gis16 ais16 b4 ais4 | % 21
  gis4. fis8 e4 dis4 dis4 | % 22
  e4 fis8 ais16 gis16 ais4 cis'2 \breathe | % 23
  dis'4.\! cis'8 b4 ais2 | % 24
  \break
  \mark \default dis2.\f e2 | % 25
  e4 cis4 dis4 cis2 \breathe | % 26
  cis4 e4 fis4 gis2 | % 27
  ais2 fisis4 gis4 ais4 | % 28
  gis2\> ais4 b2 \breathe | % 29
  b2 ais4 ais4 ais4 | % 30
  ais2.^\markup { \italic "rit." } gis2 | % 31
  gis1~\!\mp gis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \minor \tempo "Moderato" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default bes4-.\mp c'4-. bes4-. c'4-. | % 9
  c'2 ees'4. des'8-. | % 10
  des'4-. c'2. | % 11
  c'2 a2 | % 12
  f4-.\< \tuplet 3/2 { ees4-. f8-. } ees4-. f4-. \breathe | % 13
  aes4-. c'8.-. ees'16-. f'2 | % 14
  ges'4-. f'2. | % 15
  f'2\! \tuplet 3/2 { des'4-. bes8-. } c'4-. | % 16
  \break
  \mark \default bes4-.\mf c'4-. bes4-. c'4-. | % 17
  c'2 \breathe ees'4. des'8-. | % 18
  des'4-. c'2. | % 19
  c'2 a2 | % 20
  f4-.\< \tuplet 3/2 { ees4-. f8-. } ees4-. f4-. | % 21
  aes4-. c'8.-. ees'16-. f'2 \breathe | % 22
  ges'4-. f'2. | % 23
  f'2\! \tuplet 3/2 { des'4-. bes8-. } c'4-. | % 24
  \break
  \mark \default bes,4-.\f c4-. bes,4-. c4-. | % 25
  c2 ees4. des8-. | % 26
  des4-. c2. \breathe | % 27
  c2 a,2 | % 28
  bes,4-.\> c4-. bes,16-. c16-. ees8-. des4-. | % 29
  ees4. c8-. c4-. ees4-. | % 30
  f2^\markup { \italic "rit." } bes2 | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ces \major \tempo "Bossa nova" 4 = 114 \mark \default r8 ees8-.\mf r8 ees8-. r8 ees8-. r8 ees8-. | % 1
  r8 fes8-. r8 fes8-. r4 fes4-. | % 2
  r8 fes8-. r8 fes8-. r8 fes8-. r8 fes8-. | % 3
  r8 ges8-. r8 ges8-. r4 ges4-. | % 4
  r8 fes8-. r8 fes8-. r8 fes8-. r8 fes8-. | % 5
  r8 ees8-. r8 ees8-. r4 ees4-. | % 6
  r8 fes8-. r8 fes8-. r8 fes8-. r8 fes8-. | % 7
  r8 ees8-. r8 ees8-. r4 ees4-. | % 8
  \break
  \key ges \major \mark \default f2--\mp f2-- | % 9
  bes4 bes4 bes2-- | % 10
  ges2-- ges4 ees4 | % 11
  aes4 aes4 aes4 f4 | % 12
  f1--\< \breathe | % 13
  bes4 bes4 bes4 ges4 | % 14
  ges4 ges4 ges2-- | % 15
  bes2--\! bes4 bes4 | % 16
  \break
  \key b \major \tempo "Più mosso" 4 = 123 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default dis2--\f dis2-- | % 25
  e1-- | % 26
  fis2-- fis4 e4 | % 27
  dis4 dis4 fis2-- | % 28
  e1--\> | % 29
  gis2-- \breathe e4 e4 | % 30
  ais4^\markup { \italic "rit." } ais4 ais2-- | % 31
  dis2--\!\mp dis4 dis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ees \minor \tempo "Allegretto" 4. = 72 \mark \default r8 ees8-.\mf ees8-. r8 ees8-. ees8-. | % 1
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 2
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 3
  r8 d8-. d8-. r8 d8-. d8-. | % 4
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 5
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 6
  r8 d8-. d8-. r8 d8-. d8-. | % 7
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 8
  \break
  \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  R1*6/8 | % 16
  \break
  \key dis \minor \mark \default dis4\f dis4 fis4 | % 17
  gis4 gis4 gis4 | % 18
  fis4 fis4 dis4 | % 19
  dis4 dis4 fis4 | % 20
  gis4\< gis4 gis4 | % 21
  fis4 dis4 dis4 | % 22
  dis4 gis4 dis4 \breathe | % 23
  eis4\! eis4 eis4 | % 24
  \break
  \mark \default dis4\mf fis4 fis4 | % 25
  eis4 eis4 eis4 | % 26
  dis4 dis4 dis4 | % 27
  dis4 gis4 dis4 | % 28
  dis4\> fis4 fis4 | % 29
  eis4 eis4 gis4 \breathe | % 30
  gis4^\markup { \italic "rit." } gis4 gis4 | % 31
  fis4\!\mp fis4 fis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The key changes in the second phrase and the last section moves up a step: read each key signature." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Medium swing" 4 = 104 \mark \default r4 aes4-.\mf r4 aes4-. | % 1
  aes4.-- aes8-. r2 | % 2
  r4 g4-. r4 g4-. | % 3
  aes4.-- aes8-. r2 | % 4
  r4 aes4-. r4 aes4-. | % 5
  g4.-- g8-. r2 | % 6
  r4 g4-. r4 g4-. | % 7
  aes4.-- aes8-. r2 | % 8
  \break
  \time 3/4 \key f \minor \tempo "Tempo" 4 = 104 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \key aes \major \tempo "Più mosso" 4 = 112 \mark \default ees2--\f ees2-- | % 17
  ees1-- | % 18
  ees2-- ees4 ees4 | % 19
  aes4 aes4 aes2-- | % 20
  aes1--\< \breathe | % 21
  bes2-- bes4 bes4 | % 22
  aes4 aes4 f2-- | % 23
  g2--\! g4 g4 | % 24
  \break
  \key bes \major \mark \default f2--\mf f2-- | % 25
  bes4 bes4 bes2-- \breathe | % 26
  a2-- a4 a4 | % 27
  bes4 bes4 bes4 bes4 | % 28
  bes1--\> | % 29
  g2-- ees4 ees4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- \breathe | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \major \tempo "Andante" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default cis2.--\mp | % 9
  dis2.-- | % 10
  dis2.-- | % 11
  cis2.-- \breathe | % 12
  cis2.--\< | % 13
  dis2.-- | % 14
  dis2.-- | % 15
  eis2.--\! \breathe | % 16
  \break
  \mark \default fis2\mf dis8 eis8 | % 17
  dis4 eis2 | % 18
  dis16 dis16 dis16 dis16 dis4 fis4 | % 19
  eis2 fis4 \breathe | % 20
  fis16\< eis16 gis16 fis16 gis4 b4 | % 21
  b4 cis'4. ais8 | % 22
  gis4 ais8 b8 ais4 | % 23
  gis4\! b8 ais16 ais16 cis'4 \breathe | % 24
  \break
  \mark \default fis2.\f | % 25
  fis2 ais4 | % 26
  ais4 cis'2 | % 27
  cis'4 dis'4 b4 \breathe | % 28
  cis'4\> eis'2 | % 29
  fis'2 eis'4 | % 30
  eis'2^\markup { \italic "rit." } fis'4 | % 31
  fis'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key dis \minor \tempo "Moderato" 4 = 94 \mark \default r4 fis4-.\mf r4 fis4-. r4 | % 1
  r4 fis4-. r4 fis4-. r4 | % 2
  r4 gis4-. r4 gis4-. r4 | % 3
  r4 eis4-. r4 eis4-. r4 | % 4
  r4 cisis4-. r4 cisis4-. r4 | % 5
  r4 dis4-. r4 dis4-. r4 | % 6
  r4 cisis4-. r4 cisis4-. r4 | % 7
  r4 dis4-. r4 dis4-. r4 | % 8
  \break
  \key b \major \mark \default ais4\mp ais4 ais4 ais4 ais4 | % 9
  dis4 dis4 fis4 dis4 dis4 | % 10
  gis4 gis4 e4 gis4 gis4 | % 11
  fis4 fis4 fis4 fis4 fis4 \breathe | % 12
  dis4\< dis4 dis4 dis4 dis4 | % 13
  dis4 dis4 gis4 dis4 dis4 | % 14
  e4 e4 e4 e4 gis4 | % 15
  dis4\! dis4 dis4 dis4 dis4 | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4 = 101 \mark \default R1*5/4 | % 17
  R1*5/4 | % 18
  R1*5/4 | % 19
  R1*5/4 | % 20
  R1*5/4 | % 21
  R1*5/4 | % 22
  R1*5/4 | % 23
  R1*5/4 | % 24
  \break
  \mark \default f4\f f4 aes4 aes4 aes4 | % 25
  ges4 ges4 ges4 bes4 bes4 | % 26
  aes4 aes4 aes4 aes4 aes4 | % 27
  bes4 bes4 bes4 aes4 bes4 \breathe | % 28
  ees4\> ees4 ees4 ges4 ges4 | % 29
  f4 f4 aes4 f4 aes4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes4 aes4 aes4 | % 31
  ges4\!\mp ges4 ges4 ges4 ges4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Moderato" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default b4-.\mp a4-. cis'4-. dis'4-. | % 9
  cis'4. b8-. gis4-. a4-. | % 10
  a4-. gis4-. e8.-. fis16-. a4-. | % 11
  b2 dis'4. e'8-. \breathe | % 12
  b8-.\< cis'8-. dis'4-. e'2 | % 13
  e'2. fis'4-. | % 14
  e'2 dis'4. cis'8-. | % 15
  b2\! a4. cis'8-. \breathe | % 16
  \break
  \mark \default b4-.\mf a4-. cis'4-. dis'4-. | % 17
  cis'4. b8-. gis4-. a4-. | % 18
  a4-. gis4-. e8.-. fis16-. a4-. | % 19
  b2 dis'4. e'8-. \breathe | % 20
  b8-.\< cis'8-. dis'4-. e'2 | % 21
  e'2. fis'4-. | % 22
  e'2 dis'4. cis'8-. | % 23
  b2\! a4. cis'8-. \breathe | % 24
  \break
  \mark \default b4-.\f a4-. cis'4-. dis'4-. | % 25
  cis'4. b8-. gis4-. a4-. | % 26
  a4-. gis4-. e8.-. fis16-. a4-. | % 27
  b2 dis'4. e'8-. \breathe | % 28
  e'8-.\> dis'8-. dis'4-. e'2 | % 29
  e'2. dis'4-. | % 30
  dis'8.-.^\markup { \italic "rit." } fis'16-. e'4-. fis'2 | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ges \major \tempo "Adagio" 4 = 58 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \key b \major \mark \default dis4\mp dis4 dis4 dis4 | % 9
  e1-- | % 10
  gis2-- e4 e4 \breathe | % 11
  gis4 gis4 gis2-- | % 12
  fis2--\< fis4 dis4 | % 13
  fis2-- fis4 fis4 \breathe | % 14
  gis4 gis4 gis2-- | % 15
  dis2--\! dis4 dis4 | % 16
  \break
  \key fis \major \tempo "Più mosso" 4 = 62 \mark \default gis4\f gis4 gis4 gis4 \breathe | % 17
  gis4 gis4 gis2-- | % 18
  ais2-- ais4 ais4 | % 19
  gis4 gis4 gis4 gis4 \breathe | % 20
  fis2--\< fis4 fis4 | % 21
  eis4 eis4 eis4 eis4 | % 22
  dis4 dis4 dis2-- \breathe | % 23
  eis2--\! eis4 eis4 | % 24
  \break
  \mark \default ais4\mf ais4 ais4 ais4 | % 25
  gis4 eis4 eis2-- \breathe | % 26
  fis2-- fis4 fis4 | % 27
  dis4 fis4 fis4 fis4 | % 28
  fis2--\> fis4 dis4 \breathe | % 29
  dis4 dis4 dis4 dis4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis2-- | % 31
  ais2--\!\mp ais4 ais4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Rhumba" 4 = 104 \mark \default r8 gis8-.\mf r8 gis8-. r8 gis8-. r8 gis8-. | % 1
  r8 fisis8-. r8 fisis8-. r4 fisis4-. | % 2
  r8 gis8-. r8 gis8-. r8 gis8-. r8 gis8-. | % 3
  r8 gis8-. r8 gis8-. r4 gis4-. | % 4
  r8 fisis8-. r8 fisis8-. r8 fisis8-. r8 fisis8-. | % 5
  r8 gis8-. r8 gis8-. r4 gis4-. | % 6
  r8 fisis8-. r8 fisis8-. r8 fisis8-. r8 fisis8-. | % 7
  r8 gis8-. r8 gis8-. r4 gis4-. | % 8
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
  \key aes \minor \mark \default ees2-- ees2-- | % 17
  aes4 aes4 aes2-- | % 18
  bes2-- bes4 bes4 | % 19
  g4 g4 bes4 bes4 | % 20
  aes1--\< \breathe | % 21
  aes4 aes4 aes4 aes4 | % 22
  aes4 fes4 fes2-- | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default aes2--\f aes2-- | % 25
  bes4 bes4 ges2-- \breathe | % 26
  g2-- g4 g4 | % 27
  aes4 aes4 ees4 ees4 | % 28
  aes1--\> | % 29
  bes2-- bes4 ges4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- \breathe | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \minor \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ees4-.\mp r4 ees4-. | % 9
  r4 fes4-. r4 fes4-. | % 10
  r4 ges4-. r4 ges4-. | % 11
  r4 ges4-. r4 ges4-. | % 12
  r4 fes4-.\< r4 fes4-. | % 13
  r4 fes4-. r4 fes4-. | % 14
  r4 ees4-. r4 ees4-. | % 15
  r4 ees4-.\! r4 ees4-. | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default \tuplet 3/2 { aes4\mf bes8 } aes4 ces'2 | % 17
  des'8 bes4 aes8 fes2 | % 18
  ges2 ees4 fes4 \breathe | % 19
  ges4 ges8 ees4 fes8 ges4 | % 20
  aes4\< fes4 ees8 ees16 ges16 ges4 | % 21
  aes2 bes8 des'8 ces'4 \breathe | % 22
  bes8 ces'4 ees'8 fes'2 | % 23
  ees'4.\! des'8 ees'4 fes'4 | % 24
  \break
  \mark \default aes1\f \breathe | % 25
  aes2 bes4 ges4 | % 26
  ges4 bes4 bes4 ces'4 | % 27
  ces'1 \breathe | % 28
  ces'4\> ces'4 aes2 | % 29
  aes2 bes4 ces'4 | % 30
  bes4^\markup { \italic "rit." } g4 g4 aes4 \breathe | % 31
  aes1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \major \tempo "Allegro" 4 = 98 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default dis4-.\mp dis4-. fis4-. e8-. fis8-. | % 9
  e2. fis4-. | % 10
  fis2 gis8-. fis8-. e4-. | % 11
  e8-. fis16-. e16-. dis4-. b,2 | % 12
  b,8-.\< dis8-. b,8-. ais,8-. gis,2 \breathe | % 13
  gis,2. fis,4-. | % 14
  fis,4-. gis,8.-. gis,16-. b,2 | % 15
  b,4-.\! ais,4-. \tuplet 3/2 { cis8-. dis8-. e8-. } e4-. | % 16
  \break
  \mark \default dis4-.\mf dis4-. fis4-. e8-. fis8-. | % 17
  e2. \breathe fis4-. | % 18
  fis2 gis8-. fis8-. e4-. | % 19
  e8-. fis16-. e16-. dis4-. b,2 | % 20
  b,8-.\< dis8-. b,8-. ais,8-. gis,2 | % 21
  gis,2. fis,4-. | % 22
  fis,4-. gis,8.-. gis,16-. b,2 \breathe | % 23
  b,4-.\! ais,4-. \tuplet 3/2 { cis8-. dis8-. e8-. } e4-. | % 24
  \break
  \mark \default dis4-.\f dis4-. fis4-. e8-. fis8-. | % 25
  e2. fis4-. | % 26
  fis2 gis8-. fis8-. e4-. | % 27
  e8-. fis16-. e16-. dis4-. b,2 \breathe | % 28
  b,4-.\> ais,4-. gis,8-. fis,16-. fis,16-. e,4-. | % 29
  e,2 dis,8-. dis,8-. dis,4-. | % 30
  fis,2^\markup { \italic "rit." } \tuplet 3/2 { ais,4-. cis8-. } b,4-. | % 31
  b,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Tempo di marcia" 4 = 110 \mark \default r4 des'4-.\mf r4 des'4-. | % 1
  r4 des'4-. r4 des'4-. | % 2
  r4 ees'4-. r4 ees'4-. | % 3
  r4 c'4-. r4 c'4-. | % 4
  r4 des'4-. r4 des'4-. | % 5
  r4 des'4-. r4 des'4-. | % 6
  r4 c'4-. r4 c'4-. | % 7
  r4 des'4-. r4 des'4-. | % 8
  \break
  \key aes \major \mark \default ees2--\f ees2-- | % 9
  g1-- | % 10
  aes2-- aes4 aes4 | % 11
  f4 f4 f2-- | % 12
  ees1--\< \breathe | % 13
  aes2-- f4 f4 | % 14
  ees4 ees4 ees2-- | % 15
  ees2--\! ees4 ees4 | % 16
  \break
  \key cis \major \tempo "Più mosso" 4 = 118 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default gis2--\ff eis2-- | % 25
  dis4 dis4 dis2-- | % 26
  dis2-- dis4 dis4 | % 27
  eis4 eis4 eis4 eis4 | % 28
  fis1--\> | % 29
  dis2-- \breathe fis4 fis4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- | % 31
  eis2--\!\mp eis4 eis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Allegretto" 4 = 98 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ges2--\mp bes2-- | % 9
  f1-- | % 10
  bes2-- bes4 bes4 | % 11
  aes4 f4 aes2-- | % 12
  ges1--\< \breathe | % 13
  ges2-- ges4 ees4 | % 14
  ees4 ees4 ees2-- | % 15
  f2--\! f4 f4 | % 16
  \break
  \key fis \major \mark \default fis2--\mf dis2-- | % 17
  ais1-- \breathe | % 18
  ais2-- ais4 ais4 | % 19
  fis4 dis4 dis2-- | % 20
  eis1--\< | % 21
  gis2-- eis4 eis4 | % 22
  fis4 dis4 dis2-- \breathe | % 23
  eis2--\! eis4 eis4 | % 24
  \break
  \mark \default eis2--\f gis2-- | % 25
  ais1-- | % 26
  ais2-- ais4 ais4 | % 27
  fis4 dis4 dis2-- \breathe | % 28
  fis1--\> | % 29
  gis2-- dis4 dis4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis2-- | % 31
  ais2--\!\mp ais4 ais4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Allegro maestoso" 2 = 52 \mark \default eis'2\f eis'2 | % 1
  dis'4 dis'4 dis'2 | % 2
  bis2 bis2 | % 3
  cis'4 cis'4 cis'2 | % 4
  cis'2 cis'2 \breathe | % 5
  ais4 ais4 ais2 | % 6
  bis4 bis4 bis2 | % 7
  cis'1 | % 8
  \break
  \time 3/4 \key bes \minor \tempo "Tempo" 4 = 52 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \key des \major \tempo "Più mosso" 2 = 56 \mark \default ees2-- ees2-- | % 17
  ees4 ees4 ees2-- | % 18
  f2-- f4 f4 | % 19
  bes4 bes4 ges4 ges4 | % 20
  f1--\< \breathe | % 21
  f4 f4 aes4 aes4 | % 22
  ges4 ges4 ees2-- | % 23
  ees2--\! ees4 ees4 | % 24
  \break
  \mark \default aes2--\ff f2-- | % 25
  ges1-- \breathe | % 26
  ges2-- ees4 ees4 | % 27
  f4 f4 aes2-- | % 28
  ges1--\> | % 29
  ees2-- ges4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees2-- \breathe | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key ais \minor \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default cis1~--\mp cis4 | % 9
  dis1~-- dis4 | % 10
  fis1~-- fis4 \breathe | % 11
  eis1~-- eis4 | % 12
  eis1~--\< eis4 | % 13
  fis1~-- fis4 \breathe | % 14
  fis1~-- fis4 | % 15
  gisis1~--\! gisis4 | % 16
  \break
  \mark \default eis2.\mf \breathe fis2 | % 17
  gis4 fis8 gis8 eis4 fis2 | % 18
  fis4 fis4 dis4 dis2 | % 19
  eis4 dis4 fis4 gisis2 \breathe | % 20
  ais4\< fis4 eis4 gis2 | % 21
  ais2. gis2 | % 22
  ais4 bis4 ais4 cis'8 bis8 bis4 \breathe | % 23
  bis4\! dis'4 eis'4 fis'8 eis'8 fis'4 | % 24
  \break
  \mark \default eis4\f cis4 bis,4 cis4 bis,4 | % 25
  bis,2. \breathe dis2 | % 26
  cis2 cis4 dis4 gis4 | % 27
  gisis2 eis4 dis4 cis4 | % 28
  cis4\> eis4 dis4 bis,4 ais,4 \breathe | % 29
  ais,4 gis,4 ais,4 bis,4 dis4 | % 30
  eis2^\markup { \italic "rit." } fis4 ais2 | % 31
  ais1~\!\mp ais4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Latin groove" 4 = 102 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key e \major \mark \default e2--\mp e2-- | % 9
  e1-- | % 10
  e2-- fis4 fis4 | % 11
  e4 e4 e2-- | % 12
  e1--\< \breathe | % 13
  fis2-- fis4 dis4 | % 14
  e4 e4 e2-- | % 15
  gis2--\! gis4 gis4 | % 16
  \break
  \key aes \minor \tempo "Più mosso" 4 = 110 \mark \default ees2--\mf ees2-- | % 17
  aes1-- \breathe | % 18
  fes2-- fes4 fes4 | % 19
  ees4 ees4 ees2-- | % 20
  g1--\< | % 21
  ees2-- ees4 ees4 | % 22
  aes4 fes4 fes2-- \breathe | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default ees2--\f aes2-- | % 25
  fes1-- | % 26
  ees2-- ees4 g4 | % 27
  aes4 aes4 aes2-- \breathe | % 28
  aes1--\> | % 29
  bes2-- ges4 ges4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ces \major \tempo "Allegro" 4 = 88 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default ees2\mp ees4-. fes4-. | % 9
  fes16-. aes16-. bes8-. ces'4-. ees'2 | % 10
  des'4. ces'8-. bes4-. ces'4-. | % 11
  ces'4-. ees'8-. fes'16-. ees'16-. ces'2 \breathe | % 12
  ges16-.\< bes16-. ges8-. aes4-. bes2 | % 13
  ces'4-. bes4-. des'16-. ees'16-. des'8-. ees'4-. | % 14
  des'4-. ces'4-. aes4-. \tuplet 3/2 { bes8-. aes8-. fes8-. } | % 15
  fes4.\! ees8-. fes4-. ees4-. \breathe | % 16
  \break
  \mark \default ees2\mf ees4-. fes4-. | % 17
  fes16-. aes16-. bes8-. ces'4-. ees'2 | % 18
  des'4. ces'8-. bes4-. ces'4-. | % 19
  ces'4-. ees'8-. fes'16-. ees'16-. ces'2 \breathe | % 20
  ges16-.\< bes16-. ges8-. aes4-. bes2 | % 21
  ces'4-. bes4-. des'16-. ees'16-. des'8-. ees'4-. | % 22
  des'4-. ces'4-. aes4-. \tuplet 3/2 { bes8-. aes8-. fes8-. } | % 23
  fes4.\! ees8-. fes4-. ees4-. \breathe | % 24
  \break
  \mark \default ees2\f ees4-. fes4-. | % 25
  fes16-. aes16-. bes8-. ces'4-. ees'2 | % 26
  des'4. ces'8-. bes4-. ces'4-. | % 27
  ces'4-. ees'8-. fes'16-. ees'16-. ces'2 \breathe | % 28
  ces'2\> des'2 | % 29
  ces'4-. \tuplet 3/2 { bes4-. des'8-. } ees'4-. ces'4-. | % 30
  bes4-.^\markup { \italic "rit." } ges8-. bes4-. ces'4. | % 31
  ces'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Listen so no one sticks out: the tune should float and everyone else should support." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key fis \major \tempo "Andante" 4. = 36 \mark \default fis2--\pp fis2-- fis2-- | % 1
  fis2-- fis2-- \breathe fis2-- | % 2
  fis2-- fis2-- fis2-- | % 3
  gis2-- \breathe gis2-- gis2-- | % 4
  eis2-- eis2-- eis2-- \breathe | % 5
  fis2-- fis2-- fis2-- | % 6
  eis2-- eis2-- \breathe eis2-- | % 7
  fis2-- fis2-- fis2-- | % 8
  \break
  \key b \major \mark \default ais4\p ais4 ais4 ais4 ais4 ais4 \breathe | % 9
  fis4 fis4 fis4 dis4 dis4 dis4 | % 10
  gis4 gis4 e4 gis4 gis4 gis4 \breathe | % 11
  gis4 gis4 e4 gis4 gis4 gis4 | % 12
  ais4\< ais4 ais4 ais4 ais4 ais4 \breathe | % 13
  gis4 gis4 gis4 e4 e4 e4 | % 14
  fis4 fis4 fis4 fis4 fis4 fis4 \breathe | % 15
  dis4\! dis4 dis4 dis4 dis4 dis4 | % 16
  \break
  \key ges \major \tempo "Più mosso" 4. = 38 \mark \default R1*12/8 | % 17
  R1*12/8 | % 18
  R1*12/8 | % 19
  R1*12/8 | % 20
  R1*12/8 | % 21
  R1*12/8 | % 22
  R1*12/8 | % 23
  R1*12/8 | % 24
  \break
  \mark \default ges4 ges4 ges4 bes4 bes4 ges4 | % 25
  ges4 ges4 ees4 ges4 ees4 ees4 \breathe | % 26
  ees4 ees4 ees4 ees4 ees4 ees4 | % 27
  aes4 aes4 f4 f4 f4 f4 \breathe | % 28
  ges4\> ges4 ges4 bes4 bes4 bes4 | % 29
  aes4 aes4 aes4 aes4 aes4 ees4 \breathe | % 30
  f4^\markup { \italic "rit." } f4 f4 f4 f4 f4 | % 31
  bes4\!\mp bes4 bes4 bes4 bes4 bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key dis \minor \tempo "March" 4 = 108 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default eis2--\f eis2-- | % 9
  fis1-- | % 10
  eis2-- eis4 eis4 | % 11
  eis4 eis4 gis2-- | % 12
  dis1--\< \breathe | % 13
  fis2-- ais4 ais4 | % 14
  gis4 gis4 dis2-- | % 15
  gis2--\! gis4 gis4 | % 16
  \break
  \key ees \minor \mark \default ees2-- ees2-- | % 17
  ees4 ees4 ees2-- \breathe | % 18
  ees2-- ees4 ees4 | % 19
  f4 f4 f4 f4 | % 20
  ges1--\< | % 21
  ges4 ges4 ges4 ees4 | % 22
  ees4 aes4 ees2-- \breathe | % 23
  f2--\! f4 f4 | % 24
  \break
  \mark \default ees2--\ff ees2-- | % 25
  f1-- | % 26
  aes2-- aes4 aes4 | % 27
  ges4 ges4 ees2-- \breathe | % 28
  ees1--\> | % 29
  f2-- aes4 aes4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes2-- | % 31
  ges2--\!\mp ges4 ges4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \major \tempo "Andante" 4 = 72 \mark \default R1*3/4 | % 1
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
  e2.-- | % 11
  cis2.-- | % 12
  dis2.--\< \breathe | % 13
  dis2.-- | % 14
  e2.-- | % 15
  fis2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default dis4\mf dis8 e8 gis4 | % 17
  gis2. \breathe | % 18
  gis4 fis4. gis8 | % 19
  ais8 ais4 ais4 gis8 | % 20
  fis2\< gis8 fis8 | % 21
  gis2 b4 | % 22
  \tuplet 3/2 { b4 dis'8 } dis'4 e'4 \breathe | % 23
  fis'2.\! | % 24
  \break
  \mark \default b4\f gis4 b4 | % 25
  b2. | % 26
  b2 dis'4 | % 27
  cis'4 b2 \breathe | % 28
  b2.\> | % 29
  b2. | % 30
  cis'4^\markup { \italic "rit." } dis'4 b4 | % 31
  b2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key des \major \tempo "Allegretto" 4 = 88 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default f'4-.\mp ees'8.-. c'16-. des'2 | % 9
  ees'2. des'4-. | % 10
  des'8-. ees'4-. ges'8-. ees'2 | % 11
  des'4-. ees'8-. f'4-. des'4. \breathe | % 12
  aes8-.\< ges8-. f16-. ges16-. bes16-. c'16-. des'2 | % 13
  ees'2 ges'4. f'8-. | % 14
  f'4. des'8-. f'2 | % 15
  ges'2.\! f'4-. \breathe | % 16
  \break
  \mark \default f'4-.\mf ees'8.-. c'16-. des'2 | % 17
  ees'2. des'4-. | % 18
  des'8-. ees'4-. ges'8-. ees'2 | % 19
  des'4-. ees'8-. f'4-. des'4. \breathe | % 20
  aes8-.\< ges8-. f16-. ges16-. bes16-. c'16-. des'2 | % 21
  ees'2 ges'4. f'8-. | % 22
  f'4. des'8-. f'2 | % 23
  ges'2.\! f'4-. \breathe | % 24
  \break
  \mark \default f'4-.\f ees'8.-. c'16-. des'2 | % 25
  ees'2. des'4-. | % 26
  des'8-. ees'4-. ges'8-. ees'2 | % 27
  des'4-. ees'8-. f'4-. des'4. \breathe | % 28
  des'4-.\> des'4-. bes8-. bes8-. c'4-. | % 29
  \tuplet 3/2 { bes4-. des'8-. } ees'4-. des'2 | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  des'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Medium swing" 4 = 108 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key des \major \mark \default aes2--\mp f2-- | % 9
  ges1-- | % 10
  ges2-- ees4 ees4 | % 11
  f4 aes4 aes2-- | % 12
  bes1--\< \breathe | % 13
  aes2-- ges4 ges4 | % 14
  aes4 aes4 aes2-- | % 15
  f2--\! f4 f4 | % 16
  \break
  \key ais \minor \tempo "Più mosso" 4 = 116 \mark \default eis2--\f eis2-- | % 17
  dis1-- \breathe | % 18
  dis2-- fis4 fis4 | % 19
  eis4 ais4 ais2-- | % 20
  gis1--\< | % 21
  gis2-- gis4 gis4 | % 22
  ais4 fis4 fis2-- | % 23
  gisis2--\! \breathe gisis4 gisis4 | % 24
  \break
  \mark \default eis2--\mf eis2-- | % 25
  fis4 fis4 fis2-- | % 26
  gis2-- dis4 dis4 | % 27
  eis4 eis4 eis4 eis4 | % 28
  ais1--\> \breathe | % 29
  gis2-- gis4 gis4 | % 30
  gisis4^\markup { \italic "rit." } gisis4 gisis2-- | % 31
  eis2--\!\mp eis4 eis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \major \tempo "Bossa nova" 4 = 112 \mark \default r8 fis8-.\mf r8 fis8-. r8 fis8-. r8 fis8-. | % 1
  r8 eis8-. r8 eis8-. r4 eis4-. | % 2
  r8 eis8-. r8 eis8-. r8 eis8-. r8 eis8-. | % 3
  r8 fis8-. r8 fis8-. r4 fis4-. | % 4
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 5
  r8 dis8-. r8 dis8-. r4 dis4-. | % 6
  r8 eis8-. r8 eis8-. r8 eis8-. r8 eis8-. | % 7
  r8 fis8-. r8 fis8-. r4 fis4-. | % 8
  \break
  \mark \default fis2--\mp ais2-- | % 9
  eis1-- | % 10
  gis2-- eis4 eis4 | % 11
  fis4 fis4 ais2-- | % 12
  ais1--\< \breathe | % 13
  gis4 gis4 eis4 eis4 | % 14
  fis4 fis4 fis2-- | % 15
  eis2--\! eis4 eis4 | % 16
  \break
  \key ges \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ges2--\f bes2-- | % 25
  f1-- | % 26
  aes2-- f4 f4 | % 27
  ges4 ges4 bes2-- | % 28
  ges2--\> ees4 ees4 \breathe | % 29
  ees4 ees4 ees4 ees4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Straight eighths" 4 = 128 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \key bes \minor \tempo "Tempo" 4 = 128 \mark \default f4\mp f4 f4 | % 9
  f4 a4 a4 | % 10
  bes4 bes4 bes4 | % 11
  a4 a4 a4 | % 12
  bes4\< f4 f4 | % 13
  ees4 f4 ees4 | % 14
  bes4 ges4 ges4 | % 15
  f4\! f4 f4 \breathe | % 16
  \break
  \time 4/4 \key des \major \tempo "Più mosso" 4 = 138 \mark \default f2--\f f2-- | % 17
  ees1-- | % 18
  f2-- f4 f4 | % 19
  f4 f4 f2-- | % 20
  ges1--\< | % 21
  ees2-- ees4 ees4 | % 22
  f4 f4 f2-- \breathe | % 23
  ges2--\! ges4 ges4 | % 24
  \break
  \mark \default aes2--\ff f2-- | % 25
  f1-- | % 26
  ees2-- ges4 ges4 | % 27
  aes4 ges4 ees2-- | % 28
  f1--\> | % 29
  ees2-- \breathe ees4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \minor \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ees4-.\mp r4 ees4-. | % 9
  r4 ges4-. r4 ges4-. | % 10
  r4 aes4-. r4 aes4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 aes4-.\< r4 aes4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \mark \default ces'4\mf ces'8. bes16 ges2 | % 17
  ges8 aes4 fes8 ees2 | % 18
  fes4 ees4 ees4 ees8 fes8 | % 19
  ees4 \tuplet 3/2 { fes4 fes8 } fes4 ees4 \breathe | % 20
  ees2\< ees2 | % 21
  fes2 aes2 | % 22
  aes8 fes8 aes4 bes2 | % 23
  bes8\! des'16 ces'16 des'8 bes16 g16 fes2 \breathe | % 24
  \break
  \mark \default aes2\f bes2 | % 25
  bes1 | % 26
  aes4 ges4 ees2 | % 27
  ees2 \breathe fes4 g4 | % 28
  aes4\> bes4 ces'4 bes4 | % 29
  aes4 fes4 aes4 aes4 | % 30
  bes4^\markup { \italic "rit." } bes4 g2 \breathe | % 31
  aes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key b \major \tempo "Alla marcia" 4 = 100 \mark \default r8 dis'8-.\mf r8 dis'8-. | % 1
  r8 e'8-. r8 e'8-. | % 2
  r8 b8-. r8 b8-. | % 3
  r8 ais8-. r8 ais8-. | % 4
  r8 dis'8-. r8 dis'8-. | % 5
  r8 cis'8-. r8 cis'8-. | % 6
  r8 ais8-. r8 ais8-. | % 7
  r8 b8-. r8 b8-. | % 8
  \break
  \key ees \major \mark \default R1*2/4 | % 9
  R1*2/4 | % 10
  R1*2/4 | % 11
  R1*2/4 | % 12
  R1*2/4 | % 13
  R1*2/4 | % 14
  R1*2/4 | % 15
  R1*2/4 | % 16
  \break
  \key ces \major \tempo "Più mosso" 4 = 108 \mark \default ges4\f fes4 | % 17
  ees4 ees4 | % 18
  ees4 ees4 | % 19
  bes4 bes4 | % 20
  ges4\< ges4 | % 21
  ges4 ges4 | % 22
  fes4 aes4 | % 23
  bes4\! bes4 | % 24
  \break
  \mark \default ees4\ff ees4 | % 25
  ges4 bes4 \breathe | % 26
  ges4 ges4 | % 27
  fes4 ges4 | % 28
  ees4\> ees4 | % 29
  aes4 aes4 | % 30
  bes4^\markup { \italic "rit." } bes4 | % 31
  ees4\!\mp ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f4.\mp ges8-. f2 | % 9
  f4. aes8-. c'4-. aes4-. | % 10
  bes4-. c'8.-. bes16-. aes2 | % 11
  \tuplet 3/2 { aes4-. c'8-. } ees'4-. des'2 \breathe | % 12
  des'4-.\< bes8-. c'8-. aes4-. bes4-. | % 13
  bes2 des'2 | % 14
  des'4. f'8-. ees'4-. c'4-. | % 15
  c'4-.\! aes8-. ges4-. ges8-. ges4-. \breathe | % 16
  \break
  \mark \default f4.\mf ges8-. f2 | % 17
  f4. aes8-. c'4-. aes4-. | % 18
  bes4-. c'8.-. bes16-. aes2 | % 19
  \tuplet 3/2 { aes4-. c'8-. } ees'4-. des'2 \breathe | % 20
  des'4-.\< bes8-. c'8-. aes4-. bes4-. | % 21
  bes2 des'2 | % 22
  des'4. f'8-. ees'4-. c'4-. | % 23
  c'4-.\! aes8-. ges4-. ges8-. ges4-. \breathe | % 24
  \break
  \mark \default f4.\f ges8-. f2 | % 25
  f4. aes8-. c'4-. aes4-. | % 26
  bes4-. c'8.-. bes16-. aes2 | % 27
  \tuplet 3/2 { aes4-. c'8-. } ees'4-. des'2 \breathe | % 28
  des'4-.\> \tuplet 3/2 { ees'4-. des'8-. } ees'4-. des'4-. | % 29
  des'4. ees'8-. f'4-. f'4-. | % 30
  ees'4-.^\markup { \italic "rit." } des'8.-. c'16-. des'2 | % 31
  des'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key dis \minor \tempo "Jig tempo" 4. = 44 \mark \default r8 dis8-.\mf dis8-. r8 dis8-. dis8-. r2. | % 1
  r8 cisis8-. cisis8-. r8 cisis8-. cisis8-. r2. | % 2
  r8 dis8-. dis8-. r8 dis8-. dis8-. r2. | % 3
  r8 dis8-. dis8-. r8 dis8-. dis8-. r2. | % 4
  r8 cisis8-. cisis8-. r8 cisis8-. cisis8-. r2. | % 5
  r8 dis8-. dis8-. r8 dis8-. dis8-. r2. | % 6
  r8 cisis8-. cisis8-. r8 cisis8-. cisis8-. r2. | % 7
  r8 dis8-. dis8-. r8 dis8-. dis8-. r2. | % 8
  \break
  \key bes \minor \mark \default f4\mp f4 f4 f4 f4 f4 | % 9
  a4 a4 a4 a4 a4 a4 \breathe | % 10
  bes4 bes4 bes4 bes4 bes4 bes4 | % 11
  f4 f4 f4 f4 f4 f4 \breathe | % 12
  f4\< f4 f4 f4 f4 ees4 | % 13
  f4 f4 f4 f4 f4 f4 \breathe | % 14
  ees4 ees4 ees4 ges4 ges4 ges4 | % 15
  f4\! f4 f4 f4 f4 f4 | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4. = 47 \mark \default R1*12/8 | % 17
  R1*12/8 | % 18
  R1*12/8 | % 19
  R1*12/8 | % 20
  R1*12/8 | % 21
  R1*12/8 | % 22
  R1*12/8 | % 23
  R1*12/8 | % 24
  \break
  \mark \default ges4\mf ges4 ees4 ges4 ges4 ges4 | % 25
  f4 f4 f4 aes4 f4 f4 | % 26
  ees4 ees4 ees4 ees4 ees4 ges4 \breathe | % 27
  ees4 ees4 ees4 aes4 aes4 aes4 | % 28
  ees4\> ees4 ees4 ges4 ges4 ges4 | % 29
  f4 f4 f4 aes4 aes4 aes4 \breathe | % 30
  aes4^\markup { \italic "rit." } aes4 aes4 aes4 aes4 aes4 | % 31
  ges4\!\mp ges4 ges4 ges4 ges4 ges4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ces \major \tempo "Easy swing" 4 = 108 \mark \default r4 ges4-.\mf r4 ges4-. | % 1
  ges4.-- ges8-. r2 | % 2
  r4 ges4-. r4 ges4-. | % 3
  ges4.-- ges8-. r2 | % 4
  r4 ges4-. r4 ges4-. | % 5
  ges4.-- ges8-. r2 | % 6
  r4 fes4-. r4 fes4-. | % 7
  ees4.-- ees8-. r2 | % 8
  \break
  \mark \default ges2--\mp ees2-- | % 9
  fes1-- | % 10
  fes2-- ges4 fes4 | % 11
  ees4 ees4 ees2-- | % 12
  ees1--\< \breathe | % 13
  aes2-- aes4 aes4 | % 14
  fes4 aes4 aes2-- | % 15
  bes2--\! bes4 bes4 | % 16
  \break
  \key b \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default fis2--\mf dis2-- | % 25
  fis1-- | % 26
  fis2-- e4 e4 | % 27
  dis4 dis4 fis2-- | % 28
  e1--\> \breathe | % 29
  gis2-- gis4 gis4 | % 30
  ais4^\markup { \italic "rit." } ais4 ais2-- | % 31
  dis2--\!\mp dis4 dis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key ges \major \tempo "Moderato" 4 = 66 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default bes1~--\mp bes4 | % 9
  bes1~-- bes4 | % 10
  ces'1~-- ces'4 \breathe | % 11
  aes1~-- aes4 | % 12
  ges1~--\< ges4 | % 13
  ges1~-- ges4 \breathe | % 14
  ees1~-- ees4 | % 15
  des1~--\! des4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default des4\mf ees8 f16 ees16 ces4 ees2 \breathe | % 17
  ees4 ees4 ces4 des8 ees8 des4 | % 18
  ees4. des8 ees4 des2 | % 19
  des2 ces2. \breathe | % 20
  bes,2\< aes,4 bes,4 des4 | % 21
  ees2 f4 ees8 ces8 bes,4 | % 22
  ces8 ees4 f8 ges4 aes2 \breathe | % 23
  aes2\! f2. | % 24
  \break
  \mark \default bes,2.\f des2 | % 25
  ees2 f2. \breathe | % 26
  ees2 f4 ees4 des4 | % 27
  des2 ees4 ees4 des4 | % 28
  des2\> f4 des2 \breathe | % 29
  ees4 f4 ees4 des2 | % 30
  des4^\markup { \italic "rit." } f4 ees4 ees4 f4 | % 31
  ges1~\!\mp ges4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Trombone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Moderato" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ges4.\mp f8-. ees2 | % 9
  ees2 f2 | % 10
  f4-. aes8-. f4-. ees8-. des4-. | % 11
  d2 bes,4. bes,8-. \breathe | % 12
  ees,4-.\< ees,8-. f,4-. ees,4. | % 13
  ees,8-. ges,4-. f,8-. ges,2 | % 14
  aes,4-. ges,8-. aes,4-. bes,8-. aes,4-. | % 15
  bes,4-.\! d4-. ees8.-. ges16-. f4-. \breathe | % 16
  \break
  \mark \default ges4.\mf f8-. ees2 | % 17
  ees2 f2 | % 18
  f4-. aes8-. f4-. ees8-. des4-. | % 19
  d2 bes,4. bes,8-. \breathe | % 20
  ees,4-.\< ees,8-. f,4-. ees,4. | % 21
  ees,8-. ges,4-. f,8-. ges,2 | % 22
  aes,4-. ges,8-. aes,4-. bes,8-. aes,4-. | % 23
  bes,4-.\! d4-. ees8.-. ges16-. f4-. \breathe | % 24
  \break
  \mark \default ges4.\f f8-. ees2 | % 25
  ees2 f2 | % 26
  f4-. aes8-. f4-. ees8-. des4-. | % 27
  d2 bes,4. bes,8-. \breathe | % 28
  bes,8-.\> ces8-. ees4-. f2 | % 29
  \tuplet 3/2 { ees4-. f8-. } ees4-. ges2 | % 30
  f4-.^\markup { \italic "rit." } f4-. ees4-. d8-. ees8-. | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegro maestoso" 2 = 54 \mark \default cis'4\f cis'4 cis'2 | % 1
  dis'4 dis'4 dis'2 | % 2
  cis'4 cis'4 cis'2 | % 3
  dis'4. dis'4 dis'4. | % 4
  cis'2 cis'2 \breathe | % 5
  bis4 bis4 bis2 | % 6
  gisis4 gisis2 gisis4 | % 7
  ais1 | % 8
  \break
  \key des \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key bes \minor \tempo "Più mosso" 2 = 58 \mark \default ees2-- ges2-- | % 17
  f1-- | % 18
  ges2-- ees4 ees4 | % 19
  f4 bes4 bes2-- | % 20
  bes1--\< | % 21
  f2-- \breathe a4 a4 | % 22
  bes4 bes4 ges2-- | % 23
  a2--\! a4 a4 | % 24
  \break
  \mark \default f4\ff f4 bes4 bes4 | % 25
  ges4 ges4 ges2-- | % 26
  aes2-- aes4 aes4 \breathe | % 27
  f4 f4 f4 f4 | % 28
  bes1--\> | % 29
  aes2-- aes4 aes4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

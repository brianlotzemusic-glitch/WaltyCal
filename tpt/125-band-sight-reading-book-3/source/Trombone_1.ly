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

\bookpart {  \header { title = "No. 1" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Easy swing" 4 = 124 \mark \default r4 b4-.\mf r4 b4-. | % 1
  c'4.-- c'8-. r2 | % 2
  r4 c'4-. r4 c'4-. | % 3
  b4.-- b8-. r2 | % 4
  r4 b4-. r4 b4-. | % 5
  b4.-- b8-. r2 | % 6
  r4 b4-. r4 b4-. | % 7
  b4.-- b8-. r2 | % 8
  \break
  \key g \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key e \minor \mark \default g2--\f e2-- | % 17
  e4 e4 e2-- | % 18
  e2-- e4 e4 | % 19
  dis4 dis4 fis4 fis4 \breathe | % 20
  fis2--\< dis4 dis4 | % 21
  e4 e4 e4 e4 | % 22
  e4 a4 e2-- | % 23
  dis2--\! dis4 dis4 \breathe | % 24
  \break
  \mark \default e4\mf e4 e4 e4 | % 25
  e4 e4 e2-- | % 26
  fis2-- fis4 fis4 | % 27
  g4 g4 g4 g4 \breathe | % 28
  e1--\> | % 29
  fis2-- a4 a4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \dorian \tempo "Tempo di valse" 4 = 122 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default g4\mf g4 g4 | % 9
  fis4 fis4 fis4 | % 10
  e4 e4 e4 | % 11
  fis4 fis4 fis4 | % 12
  e4\< e4 e4 | % 13
  g4 g4 g4 \breathe | % 14
  a4 a4 fis4 | % 15
  fis4\! fis4 fis4 | % 16
  \break
  \tempo "Più mosso" 4 = 131 \mark \default g4\f g4 e4 | % 17
  g4 g4 g4 | % 18
  g4 g4 g4 | % 19
  a4 fis4 fis4 \breathe | % 20
  a4\< a4 a4 | % 21
  e4 e4 e4 | % 22
  a4 a4 fis4 | % 23
  fis4\! fis4 fis4 | % 24
  \break
  \mark \default e4\mf e4 e4 | % 25
  g4 g4 g4 \breathe | % 26
  e4 e4 a4 | % 27
  fis4 fis4 a4 | % 28
  a4\> a4 a4 | % 29
  fis4 fis4 a4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 | % 31
  g4\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \minor \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default b2.--\mp | % 9
  cis'2.-- | % 10
  b2.-- \breathe | % 11
  ais2.-- | % 12
  b2.--\< | % 13
  b2.-- \breathe | % 14
  b2.-- | % 15
  fis2.--\! | % 16
  \break
  \mark \default fis4\mf e4 e8 e8 \breathe | % 17
  e2 fis8 g8 | % 18
  g4 g4. b8 | % 19
  ais2. \breathe | % 20
  b4\< a8 b4 a8 | % 21
  g4 e8 fis16 e16 fis4 | % 22
  g8 g4 a4 b8 \breathe | % 23
  cis'4\! b4 cis'8 b8 | % 24
  \break
  \mark \default fis2\f fis4 | % 25
  e4 fis4 g4 \breathe | % 26
  g2 a4 | % 27
  ais2 ais4 | % 28
  b4\> d'4 cis'4 \breathe | % 29
  b2 cis'4 | % 30
  cis'4^\markup { \italic "rit." } b2 | % 31
  b2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \minor \tempo "Allegro maestoso" 2 = 46 \mark \default d8\f d4. d2 | % 1
  d8 d4. d2 | % 2
  c8 c4. c2 \breathe | % 3
  d4 d4 d2 | % 4
  cis8 cis4. cis2 | % 5
  d2 d2 \breathe | % 6
  cis2 cis4 cis4 | % 7
  f1 | % 8
  \break
  \key f \major \mark \default f2--\mp a2-- \breathe | % 9
  f1-- | % 10
  bes2-- g4 g4 | % 11
  e4 g4 e2-- \breathe | % 12
  f1--\< | % 13
  g2-- bes4 bes4 | % 14
  f4 f4 f2-- \breathe | % 15
  a2--\! a4 a4 | % 16
  \break
  \key d \minor \tempo "Più mosso" 2 = 49 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default a2--\ff a2-- | % 25
  bes1-- | % 26
  e2-- g4 g4 | % 27
  e4 e4 e4 e4 \breathe | % 28
  f1--\> | % 29
  bes2-- g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  f2--\!\mp \breathe f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \dorian \tempo "Allegretto" 4 = 90 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default a,8-.\mp g,8-. a,8-. b,8-. c2 | % 9
  b,2 d2 | % 10
  d4. e8-. d2 \breathe | % 11
  e4. e8-. c2 | % 12
  f,4-.\< e,4-. e,8-. e,8-. g,4-. | % 13
  g,2 a,8-. b,8-. g,4-. \breathe | % 14
  g,4-. f,4-. g,2 | % 15
  g,8-.\! a,4-. a,8-. b,2 | % 16
  \break
  \mark \default a,8-.\mf g,8-. a,8-. b,8-. c2 \breathe | % 17
  b,2 d2 | % 18
  d4. e8-. d2 | % 19
  e4. e8-. c2 \breathe | % 20
  f,4-.\< e,4-. e,8-. e,8-. g,4-. | % 21
  g,2 a,8-. b,8-. g,4-. | % 22
  g,4-. f,4-. g,2 \breathe | % 23
  g,8-.\! a,4-. a,8-. b,2 | % 24
  \break
  \mark \default a,8-.\f g,8-. a,8-. b,8-. c2 | % 25
  b,2 d2 \breathe | % 26
  d4. e8-. d2 | % 27
  e4. e8-. c2 | % 28
  d4-.\> c8-. c4-. d8-. d4-. \breathe | % 29
  d2. b,4-. | % 30
  c8-.^\markup { \italic "rit." } d8-. e4-. d2 | % 31
  d1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \mixolydian \tempo "Latin groove" 4 = 110 \mark \default r8 d'8-.\mf r8 d'8-. r8 d'8-. r8 d'8-. | % 1
  r8 d'8-. r8 d'8-. r4 d'4-. | % 2
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 3
  r8 d'8-. r8 d'8-. r4 d'4-. | % 4
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 5
  r8 d'8-. r8 d'8-. r4 d'4-. | % 6
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 7
  r8 d'8-. r8 d'8-. r4 d'4-. | % 8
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
  \tempo "Più mosso" 4 = 118 \mark \default e4 e4 e4 a4 | % 17
  a4 a4 a2-- | % 18
  a2-- a4 a4 | % 19
  a4 a4 a4 a4 \breathe | % 20
  a2--\< a4 a4 | % 21
  a4 a4 a4 a4 | % 22
  g4 g4 g2-- | % 23
  e2--\! e4 e4 \breathe | % 24
  \break
  \mark \default a4\f a4 a4 fis4 | % 25
  fis4 fis4 fis2-- | % 26
  e2-- e4 e4 | % 27
  a4 a4 a4 fis4 \breathe | % 28
  g1--\> | % 29
  e2-- g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Rock" 4 = 112 \mark \default r4 c4->\mf r4 c4-> | % 1
  r4 d4-> r4 d4-> | % 2
  r4 c4-> r4 c4-> | % 3
  r4 d4-> r4 d8-> d8-> | % 4
  r4 e4-> r4 e4-> | % 5
  r4 f4-> r4 f4-> | % 6
  r4 e4-> r4 e4-> | % 7
  r4 e4-> r4 e8-> e8-> | % 8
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
  \key a \minor \mark \default gis2--\f e2-- | % 17
  gis1-- | % 18
  a2-- a4 a4 | % 19
  a4 f4 a2-- \breathe | % 20
  a1--\< | % 21
  g2-- g4 g4 | % 22
  a4 a4 a2-- | % 23
  gis2--\! gis4 gis4 \breathe | % 24
  \break
  \mark \default e2--\ff e2-- | % 25
  g1-- | % 26
  g2-- g4 g4 | % 27
  g4 g4 g2-- \breathe | % 28
  a2--\> f4 f4 | % 29
  g4 g4 g4 g4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 72 \mark \default R1*4/4 | % 1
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
  r4 a4-. r4 a4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default bes2.\mf a4 | % 17
  g4 g8 a16 f16 f2 | % 18
  f4 g8. g16 a2 \breathe | % 19
  bes4 g4 a4 c'4 | % 20
  bes2.\< c'4 | % 21
  c'8. a16 c'4 d'2 \breathe | % 22
  d'4. c'8 a4 fis4 | % 23
  fis4.\! a8 g4 a4 | % 24
  \break
  \mark \default d4\f c4 ees2 \breathe | % 25
  ees4 g4 f2 | % 26
  f4 g4 f4 f4 | % 27
  f4 a4 f4 f4 \breathe | % 28
  ees4\> g4 f2 | % 29
  ees2 f2 | % 30
  fis2^\markup { \italic "rit." } \breathe g2 | % 31
  g1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \mixolydian \tempo "Moderato" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default b,8-.\mp d8-. e8-. c8-. d2 | % 9
  d2. c4-. | % 10
  c4-. e4-. f8-. e8-. d4-. | % 11
  c2. \breathe a,4-. | % 12
  b,4-.\< a,8-. g,4-. a,8-. g,4-. | % 13
  a,2 g,2 | % 14
  g,2. a,4-. \breathe | % 15
  a,16-.\! b,16-. b,8-. d4-. b,2 | % 16
  \break
  \mark \default b,8-.\mf d8-. e8-. c8-. d2 | % 17
  d2. c4-. | % 18
  c4-. e4-. f8-. e8-. d4-. \breathe | % 19
  c2. a,4-. | % 20
  b,4-.\< a,8-. g,4-. a,8-. g,4-. | % 21
  a,2 g,2 | % 22
  g,2. \breathe a,4-. | % 23
  a,16-.\! b,16-. b,8-. d4-. b,2 | % 24
  \break
  \mark \default b,8-.\f d8-. e8-. c8-. d2 | % 25
  d2. c4-. \breathe | % 26
  c4-. e4-. f8-. e8-. d4-. | % 27
  c2. a,4-. | % 28
  g,4-.\> a,8-. g,4-. g,4. | % 29
  g,2 \breathe a,8-. b,8-. b,4-. | % 30
  c8-.^\markup { \italic "rit." } e8-. e4-. g2 | % 31
  g1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro moderato" 4 = 102 \mark \default c'4--\mf c'2-- c'4-- | % 1
  b4-- b2-- b4-- | % 2
  b4-- b2-- b4-- | % 3
  c'4-- c'2-- \breathe c'4-- | % 4
  c'4-- c'2-- c'4-- | % 5
  d'4-- d'2-- d'4-- | % 6
  d'4-- d'2-- d'4-- \breathe | % 7
  ees'4-- ees'2-- ees'4-- | % 8
  \break
  \key ees \major \mark \default ees4\mp ees4 g4 g4 | % 9
  ees4 ees4 g2-- | % 10
  f2-- \breathe aes4 aes4 | % 11
  ees4 ees4 g4 g4 | % 12
  f2--\< f4 f4 | % 13
  ees4 ees4 g4 g4 \breathe | % 14
  aes4 aes4 ees2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 110 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default g4\f g4 g4 ees4 | % 25
  ees4 ees4 ees2-- | % 26
  f2-- f4 bes4 | % 27
  g4 g4 g4 g4 \breathe | % 28
  ees1--\> | % 29
  f2-- f4 f4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  g2--\!\mp \breathe g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \dorian \tempo "Moderato" 2 = 52 \mark \default bes2.\f bes4 | % 1
  bes2 bes4 bes4 | % 2
  c'2. c'4 | % 3
  c'2 \breathe c'4 c'4 | % 4
  d'2. d'4 | % 5
  d'4 d'4 d'4 d'4 | % 6
  d'2 d'2 \breathe | % 7
  d'1 | % 8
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
  \mark \default g4 g4 e4 e4 | % 17
  e4 e4 e2-- | % 18
  a2-- f4 f4 | % 19
  bes4 bes4 bes4 g4 \breathe | % 20
  f2--\< f4 a4 | % 21
  g4 g4 bes4 bes4 | % 22
  a4 a4 a2-- | % 23
  a2--\! \breathe a4 a4 | % 24
  \break
  \mark \default bes4\ff bes4 bes4 bes4 | % 25
  bes4 bes4 bes2-- | % 26
  e2-- e4 e4 \breathe | % 27
  e4 e4 e4 e4 | % 28
  g2--\> e4 e4 | % 29
  e4 e4 e4 e4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \mixolydian \tempo "Andante" 4 = 58 \mark \default f2--\p f2-- | % 1
  f2-- f2-- \breathe | % 2
  f2-- f2-- | % 3
  g2-- g2-- \breathe | % 4
  g2-- g2-- | % 5
  a2-- a2-- \breathe | % 6
  g2-- g2-- | % 7
  a2-- a2-- | % 8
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
  \tempo "Più mosso" 4 = 62 \mark \default ees4\f ees4 ees4 g4 | % 17
  f1-- \breathe | % 18
  f2-- f4 f4 | % 19
  bes4 bes4 bes2-- \breathe | % 20
  g2--\< g4 g4 | % 21
  f2-- f4 a4 \breathe | % 22
  bes4 bes4 bes2-- | % 23
  g2--\! g4 g4 \breathe | % 24
  \break
  \mark \default f4\mf f4 f4 a4 | % 25
  f1-- \breathe | % 26
  ees2-- g4 g4 | % 27
  f4 a4 f2-- \breathe | % 28
  f2--\> f4 bes4 | % 29
  g4 g4 g4 bes4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 b4-.\mp r4 b4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 ais4-. r4 ais4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 b4-. r4 b4-. | % 14
  r4 b4-. r4 b4-. | % 15
  r4 cis'4-.\! r4 cis'4-. | % 16
  \break
  \mark \default fis2\mf e8 e8 fis4 | % 17
  g8 g4 b4 a4 b8 | % 18
  b2 \breathe cis'8 b8 a4 | % 19
  ais4 ais4 cis'2 | % 20
  b4\< a4 b4. g8 \breathe | % 21
  g2. a4 | % 22
  b8 a16 b16 d'4 d'2 | % 23
  cis'2.\! \breathe ais4 | % 24
  \break
  \mark \default d1\f | % 25
  d4 b,4 cis4 d4 | % 26
  e4 e4 cis4 d4 \breathe | % 27
  cis2 d2 | % 28
  d4\> cis4 d2 | % 29
  d2 \breathe e2 | % 30
  fis2^\markup { \italic "rit." } d4 b,4 | % 31
  b,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Straight eighths" 4 = 124 \mark \default r4 c'4->\mf r4 c'4-> | % 1
  r4 c'4-> r4 c'4-> | % 2
  r4 ees'4-> r4 ees'4-> | % 3
  r4 ees'4-> r4 ees'8-> ees'8-> | % 4
  r4 c'4-> r4 c'4-> | % 5
  r4 c'4-> r4 c'4-> | % 6
  r4 b4-> r4 b4-> | % 7
  r4 ees'4-> r4 ees'8-> ees'8-> | % 8
  \break
  \key ees \major \mark \default ees2--\mp ees2-- | % 9
  ees4 ees4 ees2-- | % 10
  f2-- f4 bes4 | % 11
  f4 f4 f2-- | % 12
  ees1--\< \breathe | % 13
  f4 f4 f4 f4 | % 14
  ees4 g4 g2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 133 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default g2--\ff g2-- | % 25
  aes4 aes4 f2-- | % 26
  ees2-- g4 ees4 | % 27
  g4 g4 g2-- | % 28
  ees1--\> \breathe | % 29
  aes2-- aes4 f4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \mixolydian \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default e4-.\mp d4-. e4-. d8-. d8-. | % 9
  d2 e4-. f4-. | % 10
  f4-. d8-. e4-. c4. | % 11
  d8-. f8-. d8-. e8-. f2 \breathe | % 12
  c8-.\< a,16-. bes,16-. c4-. bes,2 | % 13
  bes,4-. a,4-. bes,8-. c8-. d4-. | % 14
  c2 d4. f8-. | % 15
  f4-.\! g8-. f4-. e8-. d4-. \breathe | % 16
  \break
  \mark \default e4-.\mf d4-. e4-. d8-. d8-. | % 17
  d2 e4-. f4-. | % 18
  f4-. d8-. e4-. c4. | % 19
  d8-. f8-. d8-. e8-. f2 \breathe | % 20
  c8-.\< a,16-. bes,16-. c4-. bes,2 | % 21
  bes,4-. a,4-. bes,8-. c8-. d4-. | % 22
  c2 d4. f8-. | % 23
  f4-.\! g8-. f4-. e8-. d4-. \breathe | % 24
  \break
  \mark \default e4-.\f d4-. e4-. d8-. d8-. | % 25
  d2 e4-. f4-. | % 26
  f4-. d8-. e4-. c4. | % 27
  d8-. f8-. d8-. e8-. f2 \breathe | % 28
  e8-.\> d4-. e8-. f2 | % 29
  f8-. a4-. f8-. d2 | % 30
  d4.^\markup { \italic "rit." } bes,8-. c2 | % 31
  c1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key d \minor \tempo "Alla marcia" 4 = 110 \mark \default R1*2/4 | % 1
  R1*2/4 | % 2
  R1*2/4 | % 3
  R1*2/4 | % 4
  R1*2/4 | % 5
  R1*2/4 | % 6
  R1*2/4 | % 7
  R1*2/4 | % 8
  \break
  \mark \default a4\f a4 | % 9
  bes4 bes4 | % 10
  g4 e4 | % 11
  a4 a4 | % 12
  bes4\< bes4 | % 13
  bes4 bes4 | % 14
  a4 a4 | % 15
  e4\! e4 | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default f4 f4 \breathe | % 17
  a4 f4 | % 18
  f4 f4 | % 19
  e4 e4 | % 20
  f4\< f4 | % 21
  e4 e4 | % 22
  f4 f4 | % 23
  e4\! e4 | % 24
  \break
  \mark \default a4\ff a4 | % 25
  e4 e4 \breathe | % 26
  f4 f4 | % 27
  e4 e4 | % 28
  f4\> f4 | % 29
  bes4 bes4 | % 30
  a4^\markup { \italic "rit." } a4 | % 31
  a4\!\mp a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Vivace" 4 = 96 \mark \default c'4--\mf c'2-- c'4-- | % 1
  c'4-- c'2-- c'4-- | % 2
  a4-- a2-- a4-- | % 3
  a4-- a2-- \breathe a4-- | % 4
  a4-- a2-- a4-- | % 5
  gis4-- gis2-- gis4-- | % 6
  gis4-- gis2-- gis4-- | % 7
  a4-- a2-- \breathe a4-- | % 8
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
  \key a \minor \mark \default f2-- a2-- | % 17
  a1-- | % 18
  g2-- g4 g4 | % 19
  g4 g4 g2-- \breathe | % 20
  a1--\< | % 21
  a2-- a4 e4 | % 22
  a4 a4 a2-- | % 23
  gis2--\! gis4 gis4 \breathe | % 24
  \break
  \mark \default e2--\f e2-- | % 25
  g4 g4 e2-- | % 26
  a2-- a4 a4 | % 27
  a4 a4 a4 a4 \breathe | % 28
  a1--\> | % 29
  a2-- a4 a4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \dorian \tempo "Adagio" 4 = 68 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default e2.--\mp | % 9
  fis2.-- | % 10
  g2.-- | % 11
  a2.-- \breathe | % 12
  a2.--\< | % 13
  fis2.-- | % 14
  fis2.-- | % 15
  g2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 73 \mark \default e4\mf fis4 g4 | % 17
  a8 g4 b4 a8 | % 18
  g4 g2 | % 19
  a4 a8. b16 c'4 \breathe | % 20
  \tuplet 3/2 { c'4\< b8 } c'4 b4 | % 21
  b4 c'2 | % 22
  d'8 e'4 d'4 b8 | % 23
  \tuplet 3/2 { b4\! d'8 } b4 d'4 \breathe | % 24
  \break
  \mark \default e2\f fis4 | % 25
  fis4 a2 | % 26
  g4 a4 c'4 | % 27
  c'4 e'4 e'4 \breathe | % 28
  e'4\> e'2 | % 29
  d'4 c'2 | % 30
  b2^\markup { \italic "rit." } a4 | % 31
  a2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Allegro" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a,4-.\mp cis8.-. cis16-. b,2 | % 9
  a,4-. cis4-. d4. cis8-. | % 10
  b,4-. cis4-. d8-. fis16-. d16-. cis4-. \breathe | % 11
  cis2 b,8-. a,8-. gis,4-. | % 12
  cis4-.\< b,4-. d4-. b,8-. a,8-. | % 13
  a,8-. gis,8-. b,4-. b,2 \breathe | % 14
  b,16-. a,16-. b,8-. cis4-. d2 | % 15
  eis8-.\! cis4-. b,4-. a,4-. b,8-. | % 16
  \break
  \mark \default a,4-.\mf cis8.-. cis16-. b,2 \breathe | % 17
  a,4-. cis4-. d4. cis8-. | % 18
  b,4-. cis4-. d8-. fis16-. d16-. cis4-. | % 19
  cis2 b,8-. a,8-. gis,4-. \breathe | % 20
  cis4-.\< b,4-. d4-. b,8-. a,8-. | % 21
  a,8-. gis,8-. b,4-. b,2 | % 22
  b,16-. a,16-. b,8-. cis4-. d2 \breathe | % 23
  eis8-.\! cis4-. b,4-. a,4-. b,8-. | % 24
  \break
  \mark \default a,4-.\f cis8.-. cis16-. b,2 | % 25
  a,4-. cis4-. d4. cis8-. \breathe | % 26
  b,4-. cis4-. d8-. fis16-. d16-. cis4-. | % 27
  cis2 b,8-. a,8-. gis,4-. | % 28
  fis,2\> \tuplet 3/2 { gis,4-. fis,8-. } gis,4-. \breathe | % 29
  fis,4-. \tuplet 3/2 { gis,4-. b,8-. } cis4-. d4-. | % 30
  eis4-.^\markup { \italic "rit." } d4-. \tuplet 3/2 { d8-. d8-. eis8-. } fis4-. | % 31
  fis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \minor \tempo "Tempo di valse" 4 = 116 \mark \default r4 c'4-.\mp c'4-. | % 1
  r4 des'4-. des'4-. | % 2
  r4 c'4-. c'4-. | % 3
  r4 aes4-. aes4-. | % 4
  r4 aes4-. aes4-. | % 5
  r4 f4-. f4-. | % 6
  r4 e4-. e4-. | % 7
  r4 aes4-. aes4-. | % 8
  \break
  \key aes \major \mark \default ees4\mf ees4 ees4 | % 9
  aes4 aes4 f4 | % 10
  f4 f4 bes4 | % 11
  g4 g4 bes4 | % 12
  g4\< g4 g4 | % 13
  aes4 aes4 aes4 \breathe | % 14
  aes4 f4 f4 | % 15
  ees4\! ees4 ees4 | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 125 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default f4 f4 f4 | % 25
  f4 f4 f4 | % 26
  f4 f4 f4 | % 27
  aes4 aes4 f4 | % 28
  f4\> aes4 aes4 | % 29
  f4 f4 f4 | % 30
  e4^\markup { \italic "rit." } e4 e4 \breathe | % 31
  aes4\!\mp aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Driving rock" 4 = 118 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g4\mp g4 g4 bes4 | % 9
  bes1-- | % 10
  g2-- g4 g4 | % 11
  aes4 aes4 aes2-- | % 12
  f2--\< \breathe f4 f4 | % 13
  f4 f4 f4 f4 | % 14
  ees4 ees4 ees2-- | % 15
  aes2--\! aes4 aes4 | % 16
  \break
  \mark \default f4\f f4 f4 f4 \breathe | % 17
  ees1-- | % 18
  ees2-- ees4 g4 | % 19
  g4 g4 g2-- | % 20
  f2--\< f4 f4 | % 21
  ees4 ees4 ees4 ees4 \breathe | % 22
  ees4 ees4 ees2-- | % 23
  aes2--\! aes4 aes4 | % 24
  \break
  \mark \default f2--\ff f2-- | % 25
  f1-- | % 26
  g2-- \breathe g4 g4 | % 27
  g4 ees4 g2-- | % 28
  bes2--\> bes4 g4 | % 29
  g4 g4 g4 g4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes2-- \breathe | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \minor \tempo "Adagio" 4 = 60 \mark \default c'2--\pp c'4-- | % 1
  c'2-- c'4-- | % 2
  d'2-- d'4-- \breathe | % 3
  d'2-- d'4-- | % 4
  c'2-- c'4-- | % 5
  c'2-- c'4-- \breathe | % 6
  b2-- b4-- | % 7
  c'2-- c'4-- | % 8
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
  \tempo "Più mosso" 4 = 64 \mark \default e4\mp e4 e4 | % 17
  e4 e4 gis4 | % 18
  a4 a4 a4 | % 19
  f4 f4 a4 \breathe | % 20
  a4\< a4 a4 | % 21
  e4 e4 g4 | % 22
  a4 f4 f4 | % 23
  gis4\! gis4 gis4 \breathe | % 24
  \break
  \mark \default e4\p a4 a4 | % 25
  a4 a4 a4 | % 26
  gis4 gis4 gis4 | % 27
  a4 a4 a4 \breathe | % 28
  a4\> a4 f4 | % 29
  g4 g4 g4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis4 | % 31
  e4\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Moderato" 4 = 70 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default d2.--\mp | % 9
  e2.-- | % 10
  d2.-- | % 11
  e2.-- \breathe | % 12
  f2.--\< | % 13
  d2.-- | % 14
  d2.-- | % 15
  cis2.--\! \breathe | % 16
  \break
  \mark \default f,2\mf a,8 bes,8 | % 17
  c4 d8 d4 d8 | % 18
  d4 f4. e8 | % 19
  e2 \breathe f4 | % 20
  f2\< d8 c8 | % 21
  bes,2. | % 22
  bes,4 d8 e16 f16 e4 | % 23
  e8\! d4 d4 bes,8 \breathe | % 24
  \break
  \mark \default f2\f g4 | % 25
  g2 bes4 | % 26
  bes2. | % 27
  cis'2 \breathe d'4 | % 28
  d'4\> bes2 | % 29
  bes2. | % 30
  cis'4^\markup { \italic "rit." } d'2 | % 31
  d'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \dorian \tempo "Allegretto" 4 = 120 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees2--\mp ees2-- | % 9
  aes1-- | % 10
  g2-- bes4 bes4 | % 11
  g4 bes4 g2-- | % 12
  aes1--\< \breathe | % 13
  bes2-- bes4 bes4 | % 14
  bes4 bes4 bes2-- | % 15
  ees2--\! ees4 ees4 | % 16
  \break
  \tempo "Più mosso" 4 = 129 \mark \default f2--\mf f2-- | % 17
  f1-- \breathe | % 18
  g2-- bes4 g4 | % 19
  g4 bes4 bes2-- | % 20
  aes2--\< f4 f4 | % 21
  ees2-- ees4 ees4 | % 22
  bes4 bes4 bes2-- \breathe | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default ees2--\f g2-- | % 25
  aes1-- | % 26
  g2-- ees4 ees4 | % 27
  ees4 ees4 ees2-- \breathe | % 28
  f1--\> | % 29
  g2-- g4 bes4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \minor \tempo "Allegro" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default b,4-.\mp c4-. b,4. d8-. | % 9
  e4-. fis4-. \tuplet 3/2 { e8-. d8-. e8-. } c4-. | % 10
  c4. b,8-. a,4-. b,4-. | % 11
  b,4-. dis2. \breathe | % 12
  g,4-.\< \tuplet 3/2 { e,4-. fis,8-. } e,4-. e,4-. | % 13
  e,4. e,8-. e,2 | % 14
  e,8-. g,8-. a,8-. c8-. b,2 | % 15
  b,2\! \breathe a,2 | % 16
  \break
  \mark \default b,4-.\mf c4-. b,4. d8-. | % 17
  e4-. fis4-. \tuplet 3/2 { e8-. d8-. e8-. } c4-. | % 18
  c4. b,8-. a,4-. b,4-. \breathe | % 19
  b,4-. dis2. | % 20
  g,4-.\< \tuplet 3/2 { e,4-. fis,8-. } e,4-. e,4-. | % 21
  e,4. e,8-. e,2 | % 22
  e,8-. g,8-. a,8-. c8-. b,2 \breathe | % 23
  b,2\! a,2 | % 24
  \break
  \mark \default b,4-.\f c4-. b,4. d8-. | % 25
  e4-. fis4-. \tuplet 3/2 { e8-. d8-. e8-. } c4-. | % 26
  c4. b,8-. a,4-. b,4-. \breathe | % 27
  b,4-. dis2. | % 28
  e4-.\> d4-. e8-. fis8-. e4-. | % 29
  e4. c8-. e4-. e4-. | % 30
  fis4-.^\markup { \italic "rit." } \tuplet 3/2 { fis4-. g8-. } fis4-. e4-. \breathe | % 31
  e1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 124 \mark \default r4 bes4-.\mf r4 bes4-. | % 1
  bes4.-- bes8-. r2 | % 2
  r4 a4-. r4 a4-. | % 3
  d'4.-- d'8-. r2 | % 4
  r4 c'4-. r4 c'4-. | % 5
  bes4.-- bes8-. r2 | % 6
  r4 c'4-. r4 c'4-. | % 7
  bes4.-- bes8-. r2 | % 8
  \break
  \mark \default bes2--\mp g2-- | % 9
  f1-- | % 10
  a2-- f4 f4 | % 11
  a4 f4 a2-- | % 12
  bes1--\< \breathe | % 13
  g2-- bes4 bes4 | % 14
  g4 ees4 ees2-- | % 15
  fis2--\! fis4 fis4 | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default fis2--\mf a2-- | % 25
  bes1-- | % 26
  a2-- fis4 fis4 | % 27
  a4 fis4 a2-- | % 28
  g1--\> \breathe | % 29
  a2-- a4 f4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \dorian \tempo "Waltz" 4 = 136 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default g4\mf g4 bes4 | % 9
  g4 g4 g4 | % 10
  f4 f4 a4 | % 11
  bes4 bes4 bes4 | % 12
  g4\< g4 ees4 | % 13
  a4 a4 a4 | % 14
  f4 f4 a4 \breathe | % 15
  bes4\! bes4 bes4 | % 16
  \break
  \mark \default a4\f a4 a4 | % 17
  a4 a4 a4 | % 18
  bes4 bes4 bes4 | % 19
  ees4 ees4 ees4 | % 20
  f4\< f4 f4 | % 21
  f4 f4 f4 \breathe | % 22
  f4 f4 a4 | % 23
  bes4\! bes4 bes4 | % 24
  \break
  \mark \default ees4\mf ees4 g4 | % 25
  g4 g4 ees4 | % 26
  f4 f4 a4 | % 27
  a4 a4 a4 | % 28
  f4\> f4 f4 \breathe | % 29
  a4 a4 a4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes4 | % 31
  g4\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \mixolydian \tempo "Andante" 4 = 70 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ees4-.\mp r4 ees4-. | % 9
  r4 ees4-. r4 ees4-. | % 10
  r4 f4-. r4 f4-. | % 11
  r4 ees4-. r4 ees4-. | % 12
  r4 ees4-.\< r4 ees4-. | % 13
  r4 des4-. r4 des4-. | % 14
  r4 ees4-. r4 ees4-. | % 15
  r4 f4-.\! r4 f4-. | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default g,4\mf f,4 f,4 \tuplet 3/2 { f,8 g,8 f,8 } | % 17
  aes,4 bes,4 \tuplet 3/2 { aes,8 bes,8 aes,8 } g,4 | % 18
  f,4 aes,8 g,16 bes,16 des2 \breathe | % 19
  ees2 des2 | % 20
  ees4\< \tuplet 3/2 { f4 des8 } c4 ees4 | % 21
  f8 ees4 des8 des2 \breathe | % 22
  ees4 des8 bes,4 aes,4. | % 23
  aes,4\! f,4 g,8. f,16 f,4 | % 24
  \break
  \mark \default bes,4\f aes,4 bes,2 \breathe | % 25
  c2 bes,4 c4 | % 26
  des2 ees4 des4 | % 27
  ees4 des4 ees2 \breathe | % 28
  ees2\> ees4 f4 | % 29
  f2 ees4 c4 | % 30
  des4^\markup { \italic "rit." } f4 ees2 \breathe | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Allegretto" 4 = 94 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default \tuplet 3/2 { g,4-.\mp bes,8-. } aes,4-. bes,2 | % 9
  c2. aes,4-. | % 10
  aes,4-. bes,4-. d2 | % 11
  d4-. f4-. ees4-. \tuplet 3/2 { f8-. d8-. b,8-. \breathe } | % 12
  g,4-.\< bes,4-. aes,8.-. c16-. bes,4-. | % 13
  c4-. aes,4-. bes,4-. d4-. | % 14
  c2 \tuplet 3/2 { aes,4-. g,8-. } aes,4-. | % 15
  g,4-.\! b,8-. d8-. b,4-. g,4-. \breathe | % 16
  \break
  \mark \default \tuplet 3/2 { g,4-.\mf bes,8-. } aes,4-. bes,2 | % 17
  c2. aes,4-. | % 18
  aes,4-. bes,4-. d2 | % 19
  d4-. f4-. ees4-. \tuplet 3/2 { f8-. d8-. b,8-. \breathe } | % 20
  g,4-.\< bes,4-. aes,8.-. c16-. bes,4-. | % 21
  c4-. aes,4-. bes,4-. d4-. | % 22
  c2 \tuplet 3/2 { aes,4-. g,8-. } aes,4-. | % 23
  g,4-.\! b,8-. d8-. b,4-. g,4-. \breathe | % 24
  \break
  \mark \default \tuplet 3/2 { g,4-.\f bes,8-. } aes,4-. bes,2 | % 25
  c2. aes,4-. | % 26
  aes,4-. bes,4-. d2 | % 27
  d4-. f4-. ees4-. \tuplet 3/2 { f8-. d8-. b,8-. \breathe } | % 28
  g,2\> bes,8-. aes,8-. aes,4-. | % 29
  aes,2 bes,4-. c4-. | % 30
  d2^\markup { \italic "rit." } c2 | % 31
  c1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Andante" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key des \major \mark \default f2--\mp aes2-- | % 9
  f1-- | % 10
  ges2-- \breathe ees4 ges4 | % 11
  ees4 ees4 ees2-- | % 12
  f1--\< \breathe | % 13
  ges2-- ges4 ees4 | % 14
  aes4 aes4 aes2-- | % 15
  f2--\! \breathe f4 f4 | % 16
  \break
  \key bes \minor \tempo "Più mosso" 4 = 64 \mark \default ges4\f ges4 ees4 ees4 | % 17
  ges1-- \breathe | % 18
  a2-- f4 f4 | % 19
  ees4 ees4 f2-- | % 20
  bes2--\< \breathe ges4 ges4 | % 21
  f4 f4 f4 f4 | % 22
  ees4 ees4 ges2-- \breathe | % 23
  a2--\! a4 a4 | % 24
  \break
  \mark \default a4\mf a4 a4 a4 | % 25
  bes4 bes4 bes2-- \breathe | % 26
  bes2-- bes4 bes4 | % 27
  a4 a4 a4 a4 | % 28
  bes1--\> \breathe | % 29
  aes2-- aes4 aes4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp \breathe f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Allegro moderato" 4 = 100 \mark \default c'4--\mf c'2-- c'4-- | % 1
  des'4-- des'2-- des'4-- | % 2
  des'4-- des'2-- des'4-- | % 3
  bes4-- bes2-- bes4-- \breathe | % 4
  aes4-- aes2-- aes4-- | % 5
  aes4-- aes2-- aes4-- | % 6
  bes4-- bes2-- bes4-- | % 7
  aes4-- aes2-- aes4-- \breathe | % 8
  \break
  \key aes \major \mark \default ees2--\mp ees2-- | % 9
  ees1-- | % 10
  f2-- f4 f4 | % 11
  aes4 aes4 f2-- \breathe | % 12
  ees1--\< | % 13
  ees2-- ees4 g4 | % 14
  aes4 aes4 aes2-- | % 15
  aes2--\! aes4 aes4 | % 16
  \break
  \key f \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default f2--\f f2-- | % 25
  f1-- | % 26
  f2-- f4 f4 | % 27
  g4 g4 e2-- \breathe | % 28
  f1--\> | % 29
  g2-- g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key cis \minor \tempo "Allegretto" 4. = 48 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \mark \default e4\mp e4 e4 e4 e4 gis4 | % 9
  fis4 fis4 fis4 a4 a4 a4 \breathe | % 10
  gis4 gis4 gis4 gis4 gis4 fis4 | % 11
  e4 e4 e4 gis4 gis4 gis4 \breathe | % 12
  e4\< e4 e4 e4 e4 gis4 | % 13
  fis4 fis4 fis4 fis4 fis4 a4 \breathe | % 14
  fis4 fis4 fis4 fis4 fis4 a4 | % 15
  dis4\! dis4 dis4 dis4 dis4 dis4 \breathe | % 16
  \break
  \tempo "Più mosso" 4. = 51 \mark \default e4\f e4 e4 e4 e4 e4 | % 17
  dis4 dis4 dis4 dis4 dis4 dis4 \breathe | % 18
  fis4 fis4 gis4 fis4 fis4 gis4 | % 19
  gis4 gis4 e4 gis4 gis4 e4 \breathe | % 20
  e4\< e4 e4 e4 e4 e4 | % 21
  fis4 fis4 gis4 gis4 gis4 gis4 \breathe | % 22
  e4 e4 e4 e4 e4 e4 | % 23
  dis4\! dis4 dis4 dis4 dis4 dis4 \breathe | % 24
  \break
  \mark \default dis4\mf dis4 dis4 dis4 dis4 dis4 | % 25
  e4 e4 e4 e4 e4 gis4 \breathe | % 26
  fis4 fis4 fis4 fis4 fis4 fis4 | % 27
  dis4 dis4 dis4 dis4 dis4 fis4 \breathe | % 28
  e4\> e4 e4 e4 e4 e4 | % 29
  dis4 dis4 dis4 dis4 dis4 fis4 \breathe | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 fis4 fis4 fis4 | % 31
  e4\!\mp e4 e4 e4 e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \dorian \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 b,4-.\mp r4 b,4-. | % 9
  r4 cis4-. r4 cis4-. | % 10
  r4 d4-. r4 d4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 fis4-. r4 fis4-. | % 14
  r4 e4-. r4 e4-. | % 15
  r4 fis4-.\! r4 fis4-. | % 16
  \break
  \mark \default e,8\mf e,4 fis,8 e,2 | % 17
  e,2 fis,4. e,8 \breathe | % 18
  fis,4 e,4 e,4. fis,8 | % 19
  e,4 e,8 g,8 a,4 g,4 | % 20
  g,4.\< b,8 d2 \breathe | % 21
  cis16 d16 fis16 e16 cis4 d2 | % 22
  e4 d8 b,4 cis4. | % 23
  a,4\! b,4 d4 e8 fis8 \breathe | % 24
  \break
  \mark \default e1\f | % 25
  e4 d4 e2 | % 26
  fis2 \breathe d4 fis4 | % 27
  g4 a4 g2 | % 28
  g2\> a4 fis4 \breathe | % 29
  fis2 fis4 d4 | % 30
  d2^\markup { \italic "rit." } e2 | % 31
  e1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \mixolydian \tempo "Moderato waltz" 4 = 112 \mark \default r4 b4-.\mp b4-. | % 1
  r4 cis'4-. cis'4-. | % 2
  r4 cis'4-. cis'4-. | % 3
  r4 cis'4-. cis'4-. | % 4
  r4 cis'4-. cis'4-. | % 5
  r4 d'4-. d'4-. | % 6
  r4 d'4-. d'4-. | % 7
  r4 e'4-. e'4-. | % 8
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
  \tempo "Più mosso" 4 = 120 \mark \default gis4\f gis4 gis4 | % 17
  e4 e4 e4 | % 18
  e4 a4 a4 | % 19
  fis4 fis4 fis4 | % 20
  e4\< e4 e4 | % 21
  a4 a4 a4 \breathe | % 22
  a4 e4 e4 | % 23
  fis4\! fis4 fis4 | % 24
  \break
  \mark \default gis4\mf gis4 gis4 | % 25
  fis4 fis4 fis4 | % 26
  fis4 fis4 fis4 | % 27
  a4 fis4 fis4 \breathe | % 28
  e4\> a4 a4 | % 29
  fis4 a4 a4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 | % 31
  gis4\!\mp gis4 gis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Allegretto" 4 = 86 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ges,4-.\mp aes,4-. bes,4-. aes,4-. | % 9
  aes,4-. aes,8-. ges,4-. aes,4. | % 10
  aes,16-. ces16-. ees8-. des4-. ees2 | % 11
  f4-. d4-. ees8-. d16-. ces16-. aes,4-. \breathe | % 12
  ges,2\< \tuplet 3/2 { aes,4-. bes,8-. } ces4-. | % 13
  ces4-. ees8-. f4-. ees8-. des4-. | % 14
  des16-. ces16-. ees8-. ces4-. bes,2 | % 15
  bes,4-.\! ges,8-. ges,8-. f,4-. ges,4-. \breathe | % 16
  \break
  \mark \default ges,4-.\mf aes,4-. bes,4-. aes,4-. | % 17
  aes,4-. aes,8-. ges,4-. aes,4. | % 18
  aes,16-. ces16-. ees8-. des4-. ees2 | % 19
  f4-. d4-. ees8-. d16-. ces16-. aes,4-. \breathe | % 20
  ges,2\< \tuplet 3/2 { aes,4-. bes,8-. } ces4-. | % 21
  ces4-. ees8-. f4-. ees8-. des4-. | % 22
  des16-. ces16-. ees8-. ces4-. bes,2 | % 23
  bes,4-.\! ges,8-. ges,8-. f,4-. ges,4-. \breathe | % 24
  \break
  \mark \default ges,4-.\f aes,4-. bes,4-. aes,4-. | % 25
  aes,4-. aes,8-. ges,4-. aes,4. | % 26
  aes,16-. ces16-. ees8-. des4-. ees2 | % 27
  f4-. d4-. ees8-. d16-. ces16-. aes,4-. \breathe | % 28
  ges,8-.\> aes,4-. ges,4-. bes,4-. ces8-. | % 29
  ces4-. aes,4-. f,8-. ges,16-. bes,16-. des4-. | % 30
  d4-.^\markup { \italic "rit." } ces8-. d16-. ces16-. ees2 | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \minor \tempo "Maestoso" 2 = 48 \mark \default b8\f b4 b4 b4. | % 1
  b4 b4 b2 | % 2
  b8 b4 b4 b4. | % 3
  ais4 ais4 ais2 \breathe | % 4
  b8 b4 b4 b4. | % 5
  b4 b4 b4 b4 | % 6
  ais8 ais4 ais4 ais4. | % 7
  b1 \breathe | % 8
  \break
  \mark \default g2--\mp g2-- | % 9
  fis1-- | % 10
  e2-- fis4 ais4 | % 11
  g4 g4 g2-- \breathe | % 12
  fis1--\< | % 13
  fis2-- fis4 e4 | % 14
  g4 g4 g2-- | % 15
  ais2--\! ais4 ais4 | % 16
  \break
  \tempo "Più mosso" 2 = 51 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default fis2--\ff fis2-- | % 25
  fis1-- | % 26
  g2-- g4 e4 | % 27
  e4 fis4 fis2-- \breathe | % 28
  g1--\> | % 29
  a2-- a4 a4 | % 30
  ais4^\markup { \italic "rit." } ais4 ais2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \mixolydian \tempo "Adagio" 4 = 64 \mark \default a2--\p a2-- | % 1
  b2-- b2-- | % 2
  b2-- \breathe b2-- | % 3
  a2-- a2-- | % 4
  fis2-- fis2-- \breathe | % 5
  fis2-- fis2-- | % 6
  g2-- g2-- | % 7
  a2-- \breathe a2-- | % 8
  \break
  \mark \default e2--\mp e2-- | % 9
  fis4 fis4 fis2-- \breathe | % 10
  g2-- g4 g4 | % 11
  a4 a4 a4 a4 | % 12
  a1--\< \breathe | % 13
  fis2-- fis4 fis4 | % 14
  a4 fis4 fis2-- | % 15
  g2--\! \breathe g4 g4 | % 16
  \break
  \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default e4\mf e4 e4 e4 | % 25
  a4 a4 a2-- | % 26
  g2-- \breathe e4 e4 | % 27
  fis4 fis4 fis4 fis4 | % 28
  a1--\> \breathe | % 29
  fis2-- fis4 fis4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  e2--\!\mp \breathe e4 e4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key g \minor \tempo "Moderato" 4 = 74 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default bes,1~--\mp bes,4 | % 9
  a,1~-- a,4 | % 10
  bes,1~-- bes,4 \breathe | % 11
  a,1~-- a,4 | % 12
  bes,1~--\< bes,4 | % 13
  ees1~-- ees4 \breathe | % 14
  ees1~-- ees4 | % 15
  fis1~--\! fis4 | % 16
  \break
  \tempo "Più mosso" 4 = 79 \mark \default bes,2\mf \breathe c2. | % 17
  c2 d4 ees2 | % 18
  ees8 c8 bes,4 c4 bes,2 \breathe | % 19
  a,4 c4 d4 ees4 g4 | % 20
  g4.\< ees8 c4 bes,2 | % 21
  c4 ees4 d4 ees2 \breathe | % 22
  ees2 c2. | % 23
  d4\! fis8 d16 fis16 g4 fis2 | % 24
  \break
  \mark \default bes,4\f a,4 bes,4 g,4 bes,4 \breathe | % 25
  a,2 f,4 a,4 g,4 | % 26
  g,2. f,2 | % 27
  fis,2 \breathe a,4 fis,2 | % 28
  g,4\> bes,4 c4 a,2 | % 29
  g,4 bes,4 c4 d2 \breathe | % 30
  d2^\markup { \italic "rit." } g2. | % 31
  g1~\!\mp g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Moderato" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default cis'2\mp b2 | % 9
  b4-. a4-. \tuplet 3/2 { cis'8-. a8-. cis'8-. } a4-. | % 10
  b4-. cis'4-. e'4-. cis'8-. b8-. \breathe | % 11
  cis'16-. b16-. a16-. fis16-. eis4-. eis2 | % 12
  cis'4-.\< b8-. gis4-. fis4. | % 13
  fis4-. \tuplet 3/2 { e4-. gis8-. } a4-. fis4-. \breathe | % 14
  e4-. gis16-. a16-. gis16-. fis16-. gis4-. b4-. | % 15
  cis'2\! eis'4-. d'4-. | % 16
  \break
  \mark \default cis'2\mf b2 \breathe | % 17
  b4-. a4-. \tuplet 3/2 { cis'8-. a8-. cis'8-. } a4-. | % 18
  b4-. cis'4-. e'4-. cis'8-. b8-. | % 19
  cis'16-. b16-. a16-. fis16-. eis4-. eis2 \breathe | % 20
  cis'4-.\< b8-. gis4-. fis4. | % 21
  fis4-. \tuplet 3/2 { e4-. gis8-. } a4-. fis4-. | % 22
  e4-. gis16-. a16-. gis16-. fis16-. gis4-. b4-. \breathe | % 23
  cis'2\! eis'4-. d'4-. | % 24
  \break
  \mark \default cis2\f b,2 | % 25
  b,4-. a,4-. \tuplet 3/2 { cis8-. a,8-. cis8-. } a,4-. \breathe | % 26
  b,4-. cis4-. e4-. cis8-. b,8-. | % 27
  cis16-. b,16-. a,16-. fis,16-. eis,4-. eis,2 | % 28
  fis,8-.\> a,4-. gis,4-. fis,4-. gis,8-. \breathe | % 29
  fis,16-. a,16-. cis8-. cis4-. cis2 | % 30
  cis8-.^\markup { \italic "rit." } b,8-. a,16-. a,16-. b,16-. d16-. fis2 | % 31
  fis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \dorian \tempo "Adagio" 4 = 48 \mark \default fis2--\pp fis4-- | % 1
  fis2-- fis4-- | % 2
  fis2-- \breathe fis4-- | % 3
  fis2-- fis4-- | % 4
  fis2-- fis4-- | % 5
  fis2-- \breathe fis4-- | % 6
  a2-- a4-- | % 7
  b2-- b4-- | % 8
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
  \tempo "Più mosso" 4 = 51 \mark \default fis4\mp fis4 fis4 | % 17
  e4 gis4 gis4 | % 18
  a4 a4 a4 \breathe | % 19
  fis4 fis4 fis4 | % 20
  fis4\< a4 fis4 | % 21
  gis4 gis4 gis4 \breathe | % 22
  e4 gis4 gis4 | % 23
  a4\! a4 a4 | % 24
  \break
  \mark \default fis4\p fis4 fis4 \breathe | % 25
  a4 fis4 a4 | % 26
  fis4 fis4 fis4 | % 27
  fis4 a4 fis4 \breathe | % 28
  e4\> e4 e4 | % 29
  gis4 gis4 gis4 | % 30
  a4^\markup { \italic "rit." } a4 a4 \breathe | % 31
  fis4\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \minor \tempo "Tempo di valse" 4 = 126 \mark \default r4 c'4-.\mp c'4-. | % 1
  r4 des'4-. des'4-. | % 2
  r4 des'4-. des'4-. | % 3
  r4 bes4-. bes4-. | % 4
  r4 c'4-. c'4-. | % 5
  r4 des'4-. des'4-. | % 6
  r4 e'4-. e'4-. | % 7
  r4 f'4-. f'4-. | % 8
  \break
  \key aes \major \mark \default ees4\mf ees4 ees4 | % 9
  ees4 ees4 ees4 | % 10
  f4 bes4 bes4 | % 11
  bes4 bes4 bes4 | % 12
  aes4\< aes4 aes4 | % 13
  bes4 bes4 bes4 \breathe | % 14
  aes4 aes4 aes4 | % 15
  aes4\! aes4 aes4 | % 16
  \break
  \key f \minor \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default f4 f4 f4 | % 25
  aes4 aes4 aes4 | % 26
  f4 f4 f4 | % 27
  e4 g4 e4 | % 28
  f4\> f4 aes4 | % 29
  g4 g4 bes4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes4 \breathe | % 31
  aes4\!\mp aes4 aes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Allegretto" 4 = 102 \mark \default r4 cis'4-.\mf r4 cis'4-. | % 1
  r4 cis'4-. r4 cis'4-. | % 2
  r4 b4-. r4 b4-. | % 3
  r4 a4-. r4 a4-. | % 4
  r4 cis'4-. r4 cis'4-. | % 5
  r4 cis'4-. r4 cis'4-. | % 6
  r4 bis4-. r4 bis4-. | % 7
  r4 cis'4-. r4 cis'4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 102 \mark \default e4\mp e4 e4 | % 9
  gis4 gis4 e4 | % 10
  a4 a4 fis4 | % 11
  a4 a4 fis4 | % 12
  gis4\< gis4 gis4 \breathe | % 13
  fis4 fis4 dis4 | % 14
  e4 e4 e4 | % 15
  dis4\! dis4 dis4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 110 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default e4\f e4 e4 e4 | % 25
  fis1-- | % 26
  gis2-- gis4 gis4 | % 27
  a4 a4 a2-- | % 28
  fis2--\> \breathe fis4 fis4 | % 29
  dis4 dis4 dis4 fis4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \mixolydian \tempo "Andante" 4 = 74 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ees2.--\mp | % 9
  f2.-- | % 10
  ges2.-- | % 11
  ees2.-- \breathe | % 12
  ees2.--\< | % 13
  ges2.-- | % 14
  f2.-- | % 15
  ges2.--\! \breathe | % 16
  \break
  \mark \default \tuplet 3/2 { c'4\mf aes8 } f4 des4 | % 17
  des4 c8 des4 ees8 | % 18
  des4 des8 ees16 ges16 aes4 | % 19
  aes4 f8. ges16 aes4 \breathe | % 20
  aes4\< bes8. c'16 bes4 | % 21
  bes2 aes8 aes8 | % 22
  aes4 bes8. c'16 bes4 | % 23
  bes4\! des'2 \breathe | % 24
  \break
  \mark \default aes2.\f | % 25
  aes2 ges4 | % 26
  ges2 aes4 | % 27
  aes2. \breathe | % 28
  aes2.\> | % 29
  ges4 aes2 | % 30
  bes4^\markup { \italic "rit." } ges2 | % 31
  aes2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key d \phrygian \tempo "Moderato" 4 = 62 \mark \default d'2--\p d'2-- d'4-- | % 1
  d'2-- d'2-- d'4-- \breathe | % 2
  d'2-- d'2-- d'4-- | % 3
  a2-- a2-- a4-- \breathe | % 4
  g2-- g2-- g4-- | % 5
  a2-- a2-- a4-- \breathe | % 6
  a2-- a2-- a4-- | % 7
  a2-- a2-- a4-- | % 8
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
  \tempo "Più mosso" 4 = 66 \mark \default f4\f f4 a4 a4 a4 | % 17
  a4 a4 a4 a4 a4 \breathe | % 18
  a4 a4 a4 a4 a4 | % 19
  a4 a4 a4 a4 a4 \breathe | % 20
  g4\< g4 bes4 g4 g4 | % 21
  f4 f4 a4 a4 a4 \breathe | % 22
  g4 g4 g4 bes4 bes4 | % 23
  f4\! f4 f4 f4 f4 \breathe | % 24
  \break
  \mark \default f4\mf f4 f4 a4 a4 | % 25
  f4 f4 f4 f4 f4 \breathe | % 26
  f4 f4 f4 f4 f4 | % 27
  a4 a4 a4 a4 a4 \breathe | % 28
  f4\> f4 f4 f4 f4 | % 29
  e4 e4 e4 g4 g4 \breathe | % 30
  f4^\markup { \italic "rit." } f4 f4 f4 f4 | % 31
  f4\!\mp f4 f4 f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key gis \minor \tempo "Moderato" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default gis,4-.\mp fis,8-. ais,8-. b,4-. cis4-. | % 9
  cis4-. b,4-. ais,2 | % 10
  ais,4-. fis,8-. ais,8-. b,4-. cis4-. | % 11
  dis2 \breathe \tuplet 3/2 { e4-. dis8-. } e4-. | % 12
  gis,8-.\< b,8-. dis4-. cis2 | % 13
  cis16-. b,16-. cis16-. dis16-. fis4-. e2 | % 14
  fis16-. gis16-. e16-. gis16-. fis4-. e2 \breathe | % 15
  dis4-.\! cis8.-. b,16-. gis,2 | % 16
  \break
  \mark \default gis,4-.\mf fis,8-. ais,8-. b,4-. cis4-. | % 17
  cis4-. b,4-. ais,2 | % 18
  ais,4-. fis,8-. ais,8-. b,4-. cis4-. \breathe | % 19
  dis2 \tuplet 3/2 { e4-. dis8-. } e4-. | % 20
  gis,8-.\< b,8-. dis4-. cis2 | % 21
  cis16-. b,16-. cis16-. dis16-. fis4-. e2 | % 22
  fis16-. gis16-. e16-. gis16-. fis4-. e2 \breathe | % 23
  dis4-.\! cis8.-. b,16-. gis,2 | % 24
  \break
  \mark \default gis,4-.\f fis,8-. ais,8-. b,4-. cis4-. | % 25
  cis4-. b,4-. ais,2 | % 26
  ais,4-. fis,8-. ais,8-. b,4-. cis4-. \breathe | % 27
  dis2 \tuplet 3/2 { e4-. dis8-. } e4-. | % 28
  dis8-.\> dis4-. fis8-. dis2 | % 29
  cis8-. b,8-. ais,16-. ais,16-. b,16-. cis16-. e2 | % 30
  fisis4-.^\markup { \italic "rit." } gis4-. gis2 \breathe | % 31
  gis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \dorian \tempo "Rock" 4 = 116 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees2--\mp ees2-- | % 9
  f1-- | % 10
  f2-- f4 a4 | % 11
  g4 g4 g2-- | % 12
  f1--\< \breathe | % 13
  f2-- f4 f4 | % 14
  g4 ees4 g2-- | % 15
  bes2--\! bes4 bes4 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default f2--\f f2-- | % 17
  bes1-- \breathe | % 18
  g2-- ees4 ees4 | % 19
  g4 g4 g2-- | % 20
  g2--\< ees4 ees4 | % 21
  a2-- a4 a4 | % 22
  f4 f4 f2-- \breathe | % 23
  bes2--\! bes4 bes4 | % 24
  \break
  \mark \default ees2--\ff ees2-- | % 25
  f1-- | % 26
  f2-- f4 f4 | % 27
  ees4 ees4 ees2-- \breathe | % 28
  f1--\> | % 29
  a2-- a4 a4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one. Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key e \phrygian \tempo "Andante" 4. = 38 \mark \default e2--\pp e2-- e2-- | % 1
  e2-- e2-- \breathe e2-- | % 2
  e2-- e2-- e2-- | % 3
  e2-- \breathe e2-- e2-- | % 4
  e2-- e2-- e2-- \breathe | % 5
  e2-- e2-- e2-- | % 6
  g2-- g2-- \breathe g2-- | % 7
  g2-- g2-- g2-- | % 8
  \break
  \mark \default e4\p e4 e4 e4 e4 e4 \breathe | % 9
  g4 g4 e4 e4 e4 e4 | % 10
  a4 a4 a4 a4 a4 a4 \breathe | % 11
  g4 g4 g4 g4 g4 g4 | % 12
  g4\< g4 g4 g4 g4 g4 \breathe | % 13
  a4 a4 f4 a4 a4 f4 | % 14
  e4 e4 e4 e4 e4 e4 \breathe | % 15
  g4\! g4 g4 g4 g4 g4 | % 16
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
  \mark \default e4 e4 e4 e4 e4 e4 | % 25
  e4 e4 e4 e4 e4 e4 \breathe | % 26
  g4 g4 g4 g4 g4 g4 | % 27
  e4 e4 g4 e4 e4 g4 \breathe | % 28
  e4\> e4 g4 g4 g4 g4 | % 29
  fis4 fis4 fis4 a4 a4 a4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g4 g4 g4 g4 | % 31
  g4\!\mp g4 g4 g4 g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Adagio" 4 = 66 \mark \default R1*4/4 | % 1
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
  r4 bes4-. r4 bes4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 des'4-.\< r4 des'4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default f2\mf \tuplet 3/2 { ges4 bes8 } c'4 | % 17
  c'8 bes16 aes16 ges4 aes2 | % 18
  ges2 \breathe \tuplet 3/2 { f4 ges8 } f4 | % 19
  \tuplet 3/2 { f8 ges8 a8 } f4 ges2 | % 20
  f4\< ges4 ges4 aes8 aes8 | % 21
  bes8 aes4 f4 f4 ges8 \breathe | % 22
  ges4 aes4 bes16 aes16 c'8 bes4 | % 23
  c'4\! a4 bes4 des'4 | % 24
  \break
  \mark \default bes2\f aes4 c'4 \breathe | % 25
  c'2 des'2 | % 26
  des'1 | % 27
  c'1 \breathe | % 28
  des'2\> ees'4 f'4 | % 29
  ees'4 ees'4 c'2 | % 30
  c'4^\markup { \italic "rit." } des'4 bes2 \breathe | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \dorian \tempo "Allegro" 4 = 94 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default f8-.\mp g8-. aes8-. g8-. bes2 | % 9
  bes4-. des'16-. ees'16-. des'16-. f'16-. ees'4-. c'4-. | % 10
  c'8-. c'8-. aes16-. g16-. f16-. g16-. bes2 | % 11
  bes4-. c'4-. des'8-. c'16-. des'16-. c'4-. \breathe | % 12
  bes4-.\< c'4-. bes4-. aes4-. | % 13
  g2 \tuplet 3/2 { f4-. f8-. } aes4-. | % 14
  aes4-. \tuplet 3/2 { g4-. bes8-. } des'4-. bes4-. | % 15
  bes4-.\! g8-. f4-. f8-. f4-. \breathe | % 16
  \break
  \mark \default f8-.\mf g8-. aes8-. g8-. bes2 | % 17
  bes4-. des'16-. ees'16-. des'16-. f'16-. ees'4-. c'4-. | % 18
  c'8-. c'8-. aes16-. g16-. f16-. g16-. bes2 | % 19
  bes4-. c'4-. des'8-. c'16-. des'16-. c'4-. \breathe | % 20
  bes4-.\< c'4-. bes4-. aes4-. | % 21
  g2 \tuplet 3/2 { f4-. f8-. } aes4-. | % 22
  aes4-. \tuplet 3/2 { g4-. bes8-. } des'4-. bes4-. | % 23
  bes4-.\! g8-. f4-. f8-. f4-. \breathe | % 24
  \break
  \mark \default f,8-.\f g,8-. aes,8-. g,8-. bes,2 | % 25
  bes,4-. des16-. ees16-. des16-. f16-. ees4-. c4-. | % 26
  c8-. c8-. aes,16-. g,16-. f,16-. g,16-. bes,2 | % 27
  bes,4-. c4-. des8-. c16-. des16-. c4-. \breathe | % 28
  des4-.\> c4-. ees4-. \tuplet 3/2 { des8-. ees8-. f8-. } | % 29
  g8.-. f16-. g4-. aes2 | % 30
  aes4-.^\markup { \italic "rit." } bes8-. aes4-. aes8-. bes4-. | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key d \mixolydian \tempo "Allegretto" 4. = 64 \mark \default r8 a8-.\mf a8-. r8 a8-. a8-. | % 1
  r8 b8-. b8-. r8 b8-. b8-. | % 2
  r8 b8-. b8-. r8 b8-. b8-. | % 3
  r8 a8-. a8-. r8 a8-. a8-. | % 4
  r8 a8-. a8-. r8 a8-. a8-. | % 5
  r8 b8-. b8-. r8 b8-. b8-. | % 6
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 7
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 8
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
  \tempo "Più mosso" 4. = 69 \mark \default e4\f e4 e4 | % 17
  g4 g4 g4 | % 18
  g4 g4 g4 | % 19
  fis4 fis4 fis4 | % 20
  e4\< e4 e4 | % 21
  g4 g4 g4 \breathe | % 22
  g4 g4 g4 | % 23
  e4\! e4 e4 | % 24
  \break
  \mark \default fis4\mf fis4 fis4 | % 25
  g4 g4 g4 | % 26
  e4 e4 e4 | % 27
  fis4 fis4 fis4 \breathe | % 28
  g4\> g4 g4 | % 29
  e4 e4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e4 | % 31
  fis4\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Andante" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default ees2--\mp ees2-- | % 9
  f1-- | % 10
  bes2-- \breathe bes4 bes4 | % 11
  aes4 aes4 aes4 aes4 | % 12
  aes1--\< \breathe | % 13
  g2-- g4 g4 | % 14
  aes4 aes4 f2-- | % 15
  ees2--\! \breathe ees4 ees4 | % 16
  \break
  \key f \minor \mark \default aes4\f aes4 aes4 f4 | % 17
  e1-- \breathe | % 18
  f2-- f4 aes4 | % 19
  g4 g4 g2-- | % 20
  aes2--\< \breathe f4 f4 | % 21
  ees2-- ees4 ees4 | % 22
  f4 f4 f2-- \breathe | % 23
  e2--\! e4 e4 | % 24
  \break
  \mark \default aes4\mf aes4 aes4 f4 | % 25
  ees1-- \breathe | % 26
  f2-- f4 f4 | % 27
  f4 f4 f2-- | % 28
  f2--\> \breathe aes4 aes4 | % 29
  g4 g4 bes4 bes4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes2-- \breathe | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \dorian \tempo "Bossa nova" 4 = 110 \mark \default r8 bes,8-.\mf r8 bes,8-. r8 bes,8-. r8 bes,8-. | % 1
  r8 bes,8-. r8 bes,8-. r4 bes,4-. | % 2
  r8 c8-. r8 c8-. r8 c8-. r8 c8-. | % 3
  r8 d8-. r8 d8-. r4 d4-. | % 4
  r8 d8-. r8 d8-. r8 d8-. r8 d8-. | % 5
  r8 d8-. r8 d8-. r4 d4-. | % 6
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 7
  r8 g8-. r8 g8-. r4 g4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default e4\mp e4 e4 | % 9
  e4 e4 e4 | % 10
  a4 a4 a4 | % 11
  bes4 bes4 bes4 | % 12
  e4\< e4 e4 | % 13
  f4 f4 f4 \breathe | % 14
  g4 g4 g4 | % 15
  f4\! f4 f4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default bes2--\f bes2-- | % 25
  bes4 bes4 bes2-- | % 26
  bes2-- bes4 bes4 | % 27
  g4 g4 e4 e4 | % 28
  e1--\> \breathe | % 29
  e2-- e4 e4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key a \phrygian \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default a1~--\mp a4 | % 9
  b1~-- b4 \breathe | % 10
  a1~-- a4 | % 11
  b1~-- b4 \breathe | % 12
  c'1~--\< c'4 | % 13
  bes1~-- bes4 \breathe | % 14
  b1~-- b4 | % 15
  bes1~--\! bes4 \breathe | % 16
  \break
  \mark \default c4.\mf d8 e4 d2 | % 17
  d4. bes,8 bes,4 d4 c4 \breathe | % 18
  c4 bes,4 d4 c8 e8 f4 | % 19
  g2 f8 g16 f16 a4 a4 \breathe | % 20
  a4\< bes4 a4 g8 e8 f4 | % 21
  f4 d8 c4 d8 e2 \breathe | % 22
  d8 f8 e4 e4 e2 | % 23
  d4.\! e8 c4 c4 e4 \breathe | % 24
  \break
  \mark \default e2\f e2. | % 25
  d2. e2 \breathe | % 26
  f2. e2 | % 27
  d2. c2 \breathe | % 28
  c2.\> d2 | % 29
  d2 c4 e2 \breathe | % 30
  f2^\markup { \italic "rit." } g4 a2 | % 31
  a1~\!\mp a4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Lento" 4 = 56 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key ees \major \mark \default f2--\p f2-- | % 9
  g1-- | % 10
  f2-- \breathe aes4 f4 | % 11
  f4 aes4 f2-- | % 12
  g1--\< \breathe | % 13
  aes2-- aes4 aes4 | % 14
  aes4 aes4 aes2-- | % 15
  g2--\! \breathe g4 g4 | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 60 \mark \default aes2--\mp aes2-- | % 17
  ees1-- \breathe | % 18
  f2-- f4 f4 | % 19
  ees4 ees4 ees2-- | % 20
  aes2--\< \breathe aes4 aes4 | % 21
  ees2-- ees4 ees4 | % 22
  f4 f4 f2-- \breathe | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default f4\p f4 g4 g4 | % 25
  g4 g4 g2-- \breathe | % 26
  aes2-- f4 f4 | % 27
  g4 g4 g4 g4 | % 28
  ees1--\> \breathe | % 29
  f2-- f4 f4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  ees2--\!\mp \breathe ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \dorian \tempo "Allegro" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f4.\mp ees8-. d4-. c4-. | % 9
  d4-. ees8-. d16-. f16-. g2 | % 10
  g4-. f8-. ees4-. d4. \breathe | % 11
  d4. c8-. ees2 | % 12
  f,2.\< g,4-. | % 13
  f,4-. ees,4-. ees,8.-. f,16-. g,4-. \breathe | % 14
  g,8-. aes,4-. c8-. aes,2 | % 15
  bes,4-.\! \tuplet 3/2 { c4-. ees8-. } f4-. ees4-. | % 16
  \break
  \mark \default f4.\mf ees8-. d4-. c4-. \breathe | % 17
  d4-. ees8-. d16-. f16-. g2 | % 18
  g4-. f8-. ees4-. d4. | % 19
  d4. c8-. ees2 \breathe | % 20
  f,2.\< g,4-. | % 21
  f,4-. ees,4-. ees,8.-. f,16-. g,4-. | % 22
  g,8-. aes,4-. c8-. aes,2 \breathe | % 23
  bes,4-.\! \tuplet 3/2 { c4-. ees8-. } f4-. ees4-. | % 24
  \break
  \mark \default f4.\f ees8-. d4-. c4-. | % 25
  d4-. ees8-. d16-. f16-. g2 \breathe | % 26
  g4-. f8-. ees4-. d4. | % 27
  d4. c8-. ees2 | % 28
  f4-.\> d4-. f2 \breathe | % 29
  f2 g4. ees8-. | % 30
  ees4-.^\markup { \italic "rit." } \tuplet 3/2 { f4-. aes8-. } g4-. f4-. | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key f \mixolydian \tempo "Vivace" 4 = 108 \mark \default a4--\mf a2-- a4-- r4 | % 1
  a4-- a2-- a4-- r4 | % 2
  g4-- g2-- g4-- r4 | % 3
  g4-- g2-- g4-- r4 | % 4
  f4-- f2-- f4-- r4 | % 5
  f4-- f2-- f4-- r4 | % 6
  ees4-- ees2-- ees4-- r4 | % 7
  f4-- f2-- f4-- r4 | % 8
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
  \tempo "Più mosso" 4 = 116 \mark \default f4 f4 f4 f4 f4 | % 17
  f4 f4 f4 a4 a4 | % 18
  bes4 bes4 bes4 bes4 bes4 | % 19
  a4 a4 a4 f4 f4 \breathe | % 20
  a4\< a4 f4 f4 f4 | % 21
  f4 f4 f4 a4 a4 | % 22
  bes4 bes4 bes4 f4 f4 | % 23
  ees4\! ees4 ees4 ees4 ees4 \breathe | % 24
  \break
  \mark \default f4\f f4 f4 a4 a4 | % 25
  a4 f4 f4 a4 a4 | % 26
  bes4 bes4 bes4 g4 g4 | % 27
  g4 bes4 bes4 g4 g4 \breathe | % 28
  f4\> f4 bes4 bes4 bes4 | % 29
  g4 g4 g4 bes4 bes4 | % 30
  g4^\markup { \italic "rit." } g4 g4 g4 ees4 | % 31
  a4\!\mp a4 a4 a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ees \minor \tempo "Jig tempo" 4. = 60 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key ges \major \mark \default ges4\mp ges4 bes4 | % 9
  bes4 bes4 f4 | % 10
  f4 f4 f4 | % 11
  f4 aes4 f4 | % 12
  ges4\< ges4 bes4 \breathe | % 13
  ees4 ges4 ees4 | % 14
  ges4 ges4 ges4 | % 15
  bes4\! bes4 bes4 | % 16
  \break
  \key ees \minor \mark \default f4\f f4 f4 | % 17
  aes4 bes4 aes4 \breathe | % 18
  ees4 ees4 ges4 | % 19
  ees4 ges4 ees4 | % 20
  f4\< f4 aes4 | % 21
  f4 aes4 f4 | % 22
  ees4 ees4 ees4 \breathe | % 23
  f4\! f4 f4 | % 24
  \break
  \mark \default ees4\mf ees4 ges4 | % 25
  bes4 ges4 bes4 | % 26
  ees4 ges4 ges4 | % 27
  aes4 ees4 ees4 \breathe | % 28
  ees4\> ees4 ges4 | % 29
  f4 f4 aes4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes4 | % 31
  ges4\!\mp ges4 ges4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key g \minor \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default d2.--\mp | % 9
  ees2.-- | % 10
  ees2.-- | % 11
  d2.-- \breathe | % 12
  d2.--\< | % 13
  ees2.-- | % 14
  ees2.-- | % 15
  d2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default g2.\mf | % 17
  g8 a16 bes16 bes4 g4 | % 18
  g4 f4 f4 | % 19
  fis4. g8 fis4 \breathe | % 20
  g4.\< a8 bes4 | % 21
  bes8 d'4 c'4 bes8 | % 22
  c'4 ees'8. d'16 ees'4 | % 23
  d'4\! ees'8 d'4 c'8 \breathe | % 24
  \break
  \mark \default d4\f f4 g4 | % 25
  g2 ees4 | % 26
  ees4 f4 d4 | % 27
  d4 d4 fis4 \breathe | % 28
  g4\> f2 | % 29
  g2. | % 30
  a2^\markup { \italic "rit." } fis4 | % 31
  g2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Allegretto" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f4-.\mp ees4-. \tuplet 3/2 { g8-. aes8-. g8-. } ees4-. | % 9
  f8-. aes4-. bes4-. aes4-. g8-. | % 10
  g8-. bes8-. g16-. aes16-. f16-. d16-. c2 | % 11
  \tuplet 3/2 { c4-. bes,8-. } aes,4-. aes,2 \breathe | % 12
  \tuplet 3/2 { bes,4-.\< aes,8-. } bes,4-. aes,2 | % 13
  aes,4. c8-. bes,4-. d4-. | % 14
  ees8.-. c16-. d4-. f2 | % 15
  ees8-.\! d8-. ees4-. f2 \breathe | % 16
  \break
  \mark \default f4-.\mf ees4-. \tuplet 3/2 { g8-. aes8-. g8-. } ees4-. | % 17
  f8-. aes4-. bes4-. aes4-. g8-. | % 18
  g8-. bes8-. g16-. aes16-. f16-. d16-. c2 | % 19
  \tuplet 3/2 { c4-. bes,8-. } aes,4-. aes,2 \breathe | % 20
  \tuplet 3/2 { bes,4-.\< aes,8-. } bes,4-. aes,2 | % 21
  aes,4. c8-. bes,4-. d4-. | % 22
  ees8.-. c16-. d4-. f2 | % 23
  ees8-.\! d8-. ees4-. f2 \breathe | % 24
  \break
  \mark \default f4-.\f ees4-. \tuplet 3/2 { g8-. aes8-. g8-. } ees4-. | % 25
  f8-. aes4-. bes4-. aes4-. g8-. | % 26
  g8-. bes8-. g16-. aes16-. f16-. d16-. c2 | % 27
  \tuplet 3/2 { c4-. bes,8-. } aes,4-. aes,2 \breathe | % 28
  bes,4-.\> bes,4-. c2 | % 29
  bes,4. d8-. c4-. d4-. | % 30
  ees4-.^\markup { \italic "rit." } d4-. c16-. ees16-. d8-. bes,4-. | % 31
  bes,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \lydian \tempo "Allegretto" 4 = 92 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default e2--\mp e2-- | % 9
  f1-- | % 10
  e2-- e4 e4 | % 11
  a4 a4 a2-- \breathe | % 12
  e1--\< | % 13
  f2-- f4 f4 | % 14
  f4 f4 f2-- | % 15
  e2--\! \breathe e4 e4 | % 16
  \break
  \tempo "Più mosso" 4 = 99 \mark \default a2--\mf a2-- | % 17
  g1-- | % 18
  g2-- g4 g4 | % 19
  a4 a4 a2-- \breathe | % 20
  a2--\< a4 a4 | % 21
  g2-- g4 g4 | % 22
  g4 g4 g2-- | % 23
  e2--\! e4 e4 \breathe | % 24
  \break
  \mark \default f2--\f f2-- | % 25
  g1-- | % 26
  g2-- g4 g4 | % 27
  f4 f4 f2-- \breathe | % 28
  f2--\> f4 a4 | % 29
  g4 g4 g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \dorian \tempo "Adagio" 4 = 50 \mark \default a2--\pp a4-- | % 1
  b2-- b4-- | % 2
  b2-- \breathe b4-- | % 3
  cis'2-- cis'4-- | % 4
  cis'2-- cis'4-- | % 5
  cis'2-- \breathe cis'4-- | % 6
  cis'2-- cis'4-- | % 7
  cis'2-- cis'4-- | % 8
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
  \mark \default dis4\mp dis4 dis4 | % 17
  e4 e4 e4 | % 18
  e4 gis4 gis4 \breathe | % 19
  a4 a4 fis4 | % 20
  fis4\< dis4 dis4 | % 21
  dis4 dis4 dis4 \breathe | % 22
  fis4 fis4 dis4 | % 23
  e4\! e4 e4 | % 24
  \break
  \mark \default fis4\p fis4 a4 \breathe | % 25
  fis4 dis4 fis4 | % 26
  gis4 gis4 gis4 | % 27
  a4 a4 a4 \breathe | % 28
  fis4\> fis4 dis4 | % 29
  dis4 dis4 dis4 | % 30
  e4^\markup { \italic "rit." } e4 e4 \breathe | % 31
  a4\!\mp a4 a4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \lydian \tempo "Tempo di marcia" 4 = 108 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 108 \mark \default fis4\f fis4 fis4 | % 9
  a4 a4 a4 | % 10
  a4 a4 a4 | % 11
  e4 e4 e4 | % 12
  fis4\< fis4 fis4 | % 13
  a4 a4 a4 \breathe | % 14
  a4 a4 a4 | % 15
  e4\! e4 e4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 116 \mark \default a2-- a2-- | % 17
  a1-- | % 18
  fis2-- fis4 fis4 \breathe | % 19
  fis4 fis4 fis2-- | % 20
  a2--\< a4 a4 | % 21
  a2-- fis4 fis4 | % 22
  fis4 fis4 fis2-- | % 23
  e2--\! \breathe e4 e4 | % 24
  \break
  \mark \default fis2--\ff fis2-- | % 25
  fis1-- | % 26
  gis2-- gis4 gis4 | % 27
  gis4 gis4 e2-- \breathe | % 28
  gis2--\> gis4 gis4 | % 29
  e4 e4 e4 gis4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Adagio" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 gis4-.\mp r4 gis4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 cis'4-. r4 cis'4-. | % 11
  r4 bis4-. r4 bis4-. | % 12
  r4 cis'4-.\< r4 cis'4-. | % 13
  r4 cis'4-. r4 cis'4-. | % 14
  r4 cis'4-. r4 cis'4-. | % 15
  r4 bis4-.\! r4 bis4-. | % 16
  \break
  \mark \default cis'4\mf a4 fis2 | % 17
  fis8 gis16 fis16 gis4 fis2 | % 18
  e4 \tuplet 3/2 { fis4 a8 } b4 cis'4 \breathe | % 19
  bis2 cis'8 bis8 cis'4 | % 20
  cis'2\< cis'8 b8 gis4 | % 21
  a4 b16 dis'16 e'16 fis'16 dis'4 cis'4 \breathe | % 22
  cis'4 cis'4 a16 b16 gis8 gis4 | % 23
  gis4\! a8 cis'4 e'4. | % 24
  \break
  \mark \default gis1\f \breathe | % 25
  fis2 gis4 fis4 | % 26
  a2 cis'2 | % 27
  dis'2 bis2 \breathe | % 28
  cis'1\> | % 29
  cis'2 b4 a4 | % 30
  bis4^\markup { \italic "rit." } cis'4 dis'4 cis'4 \breathe | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key b \minor \tempo "Allegro" 4. = 68 \mark \default r8 b8-.\mf b8-. r8 b8-. b8-. | % 1
  r8 b8-. b8-. r8 b8-. b8-. | % 2
  r8 ais8-. ais8-. r8 ais8-. ais8-. | % 3
  r8 ais8-. ais8-. r8 ais8-. ais8-. | % 4
  r8 b8-. b8-. r8 b8-. b8-. | % 5
  r8 b8-. b8-. r8 b8-. b8-. | % 6
  r8 ais8-. ais8-. r8 ais8-. ais8-. | % 7
  r8 b8-. b8-. r8 b8-. b8-. \breathe | % 8
  \break
  \key d \major \mark \default a4\mp a4 fis4 | % 9
  fis4 fis4 fis4 | % 10
  g4 g4 g4 | % 11
  e4 e4 e4 | % 12
  e4\< e4 a4 | % 13
  fis4 fis4 fis4 \breathe | % 14
  g4 g4 g4 | % 15
  fis4\! fis4 fis4 | % 16
  \break
  \key b \minor \tempo "Più mosso" 4. = 73 \mark \default R1*6/8 | % 17
  R1*6/8 | % 18
  R1*6/8 | % 19
  R1*6/8 | % 20
  R1*6/8 | % 21
  R1*6/8 | % 22
  R1*6/8 | % 23
  R1*6/8 | % 24
  \break
  \mark \default fis4\mf fis4 fis4 | % 25
  g4 g4 g4 | % 26
  ais4 ais4 fis4 | % 27
  fis4 fis4 fis4 | % 28
  g4\> g4 g4 | % 29
  a4 a4 a4 | % 30
  ais4^\markup { \italic "rit." } ais4 ais4 \breathe | % 31
  fis4\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \mixolydian \tempo "Allegretto" 4 = 94 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default e16-.\mp d16-. cis8-. b,4-. d2 | % 9
  d2 \tuplet 3/2 { b,4-. a,8-. } b,4-. | % 10
  a,4-. cis4-. d8-. e16-. fis16-. e4-. | % 11
  e16-. fis16-. d8-. e4-. g2 | % 12
  e,4-.\< fis,4-. e,4-. g,4-. \breathe | % 13
  g,2 e,4-. e,4-. | % 14
  fis,4-. e,4-. e,4-. g,8-. b,8-. | % 15
  cis4-.\! b,4-. d4-. \tuplet 3/2 { e8-. fis8-. fis8-. } | % 16
  \break
  \mark \default e16-.\mf d16-. cis8-. b,4-. d2 | % 17
  d2 \breathe \tuplet 3/2 { b,4-. a,8-. } b,4-. | % 18
  a,4-. cis4-. d8-. e16-. fis16-. e4-. | % 19
  e16-. fis16-. d8-. e4-. g2 | % 20
  e,4-.\< fis,4-. e,4-. g,4-. | % 21
  g,2 e,4-. e,4-. \breathe | % 22
  fis,4-. e,4-. e,4-. g,8-. b,8-. | % 23
  cis4-.\! b,4-. d4-. \tuplet 3/2 { e8-. fis8-. fis8-. } | % 24
  \break
  \mark \default e16-.\f d16-. cis8-. b,4-. d2 | % 25
  d2 \tuplet 3/2 { b,4-. a,8-. } b,4-. | % 26
  a,4-. cis4-. d8-. e16-. fis16-. e4-. \breathe | % 27
  e16-. fis16-. d8-. e4-. g2 | % 28
  a4-.\> g8-. e4-. e8-. d4-. | % 29
  d4. fis8-. fis2 | % 30
  g8-.^\markup { \italic "rit." } fis16-. a16-. b4-. a2 | % 31
  a1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Keep the accompaniment short and soft so the tune floats on top.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \lydian \tempo "Waltz" 4 = 126 \mark \default r4 b4-.\mp b4-. | % 1
  r4 b4-. b4-. | % 2
  r4 cis'4-. cis'4-. | % 3
  r4 cis'4-. cis'4-. | % 4
  r4 e'4-. e'4-. | % 5
  r4 dis'4-. dis'4-. | % 6
  r4 dis'4-. dis'4-. | % 7
  r4 e'4-. e'4-. | % 8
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
  \tempo "Più mosso" 4 = 136 \mark \default fis4\f fis4 fis4 | % 17
  fis4 fis4 fis4 | % 18
  gis4 gis4 gis4 | % 19
  gis4 e4 e4 | % 20
  dis4\< dis4 dis4 | % 21
  dis4 dis4 dis4 | % 22
  e4 e4 e4 | % 23
  dis4\! dis4 dis4 \breathe | % 24
  \break
  \mark \default gis4\mf gis4 gis4 | % 25
  fis4 fis4 fis4 | % 26
  fis4 fis4 fis4 | % 27
  e4 e4 e4 | % 28
  e4\> gis4 gis4 | % 29
  fis4 ais4 ais4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis4 | % 31
  gis4\!\mp gis4 gis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key gis \minor \tempo "Andante" 4 = 86 \mark \default r4 b4-.\mf | % 1
  r4 b4-. | % 2
  r4 ais4-. | % 3
  r4 b4-. | % 4
  r4 fisis4-. | % 5
  r4 gis4-. | % 6
  r4 fisis4-. | % 7
  r4 gis4-. | % 8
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
  \mark \default dis4 dis4 | % 17
  fisis4 fisis4 | % 18
  gis4 gis4 | % 19
  gis4 gis4 | % 20
  ais4\< fisis4 | % 21
  ais4 fisis4 | % 22
  gis4 gis4 | % 23
  fisis4\! fisis4 \breathe | % 24
  \break
  \mark \default fisis4\f ais4 | % 25
  dis4 dis4 | % 26
  dis4 dis4 | % 27
  dis4 gis4 | % 28
  gis4\> gis4 | % 29
  ais4 ais4 | % 30
  fisis4^\markup { \italic "rit." } fisis4 | % 31
  dis4\!\mp dis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key cis \dorian \tempo "Moderato" 4 = 68 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default gis1~--\mp gis4 | % 9
  b1~-- b4 | % 10
  ais1~-- ais4 \breathe | % 11
  cis'1~-- cis'4 | % 12
  cis'1~--\< cis'4 | % 13
  dis'1~-- dis'4 \breathe | % 14
  cis'1~-- cis'4 | % 15
  dis'1~--\! dis'4 | % 16
  \break
  \tempo "Più mosso" 4 = 73 \mark \default e8\mf e8 fis4 gis4 gis2 \breathe | % 17
  fis8 fis4 ais8 b4 cis'2 | % 18
  cis'2 dis'2. | % 19
  e'4 cis'4 cis'4 cis'4 e'4 \breathe | % 20
  e'4.\< dis'8 e'4 dis'4 fis'4 | % 21
  fis'8 e'8 dis'4 fis'4 e'2 | % 22
  fis'2 dis'4 e'2 \breathe | % 23
  dis'2\! e'2. | % 24
  \break
  \mark \default e4\f fis4 e4 e4 dis4 | % 25
  dis4 dis4 e4 fis2 \breathe | % 26
  fis4 e4 dis4 e2 | % 27
  e2 e4 fis2 | % 28
  e2\> fis2. \breathe | % 29
  fis2. gis2 | % 30
  fis2^\markup { \italic "rit." } ais4 b2 | % 31
  cis'1~\!\mp cis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \phrygian \tempo "Moderato" 4 = 82 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default c'2\mp bes4-. c'4-. | % 9
  des'4-. bes8-. c'4-. bes4. | % 10
  bes2 des'8-. c'8-. des'4-. | % 11
  des'4-. ees'2. \breathe | % 12
  \tuplet 3/2 { f8-.\< aes8-. c'8-. } bes4-. c'2 | % 13
  des'4-. c'4-. des'4-. \tuplet 3/2 { f'8-. ees'8-. des'8-. } | % 14
  des'4-. ees'8-. ees'8-. des'4-. des'4-. | % 15
  des'4-.\! c'4-. ees'4-. c'4-. \breathe | % 16
  \break
  \mark \default c'2\mf bes4-. c'4-. | % 17
  des'4-. bes8-. c'4-. bes4. | % 18
  bes2 des'8-. c'8-. des'4-. | % 19
  des'4-. ees'2. \breathe | % 20
  \tuplet 3/2 { f8-.\< aes8-. c'8-. } bes4-. c'2 | % 21
  des'4-. c'4-. des'4-. \tuplet 3/2 { f'8-. ees'8-. des'8-. } | % 22
  des'4-. ees'8-. ees'8-. des'4-. des'4-. | % 23
  des'4-.\! c'4-. ees'4-. c'4-. \breathe | % 24
  \break
  \mark \default c2\f bes,4-. c4-. | % 25
  des4-. bes,8-. c4-. bes,4. | % 26
  bes,2 des8-. c8-. des4-. | % 27
  des4-. ees2. \breathe | % 28
  f2\> \tuplet 3/2 { ges4-. aes8-. } ges4-. | % 29
  f4-. aes8-. ges8-. f4-. ges4-. | % 30
  ges8-.^\markup { \italic "rit." } bes16-. ges16-. aes8-. ges16-. f16-. f2 | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Bossa nova" 4 = 106 \mark \default r8 fis8-.\mf r8 fis8-. r8 fis8-. r8 fis8-. | % 1
  r8 fis8-. r8 fis8-. r4 fis4-. | % 2
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 3
  r8 eis8-. r8 eis8-. r4 eis4-. | % 4
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 5
  r8 fis8-. r8 fis8-. r4 fis4-. | % 6
  r8 eis8-. r8 eis8-. r8 eis8-. r8 eis8-. | % 7
  r8 fis8-. r8 fis8-. r4 fis4-. | % 8
  \break
  \key a \major \mark \default e2--\mp e2-- | % 9
  a1-- | % 10
  gis2-- gis4 gis4 | % 11
  gis4 gis4 gis2-- | % 12
  a1--\< \breathe | % 13
  fis2-- a4 fis4 | % 14
  a4 a4 fis2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4 = 114 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default fis4\f fis4 fis4 fis4 | % 25
  fis4 fis4 fis2-- | % 26
  a2-- fis4 fis4 | % 27
  eis4 gis4 eis2-- | % 28
  fis2--\> a4 a4 \breathe | % 29
  gis4 gis4 e4 e4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key e \mixolydian \tempo "Allegretto" 4. = 74 \mark \default r8 e8-.\mf e8-. r8 e8-. e8-. | % 1
  r8 e8-. e8-. r8 e8-. e8-. | % 2
  r8 e8-. e8-. r8 e8-. e8-. | % 3
  r8 e8-. e8-. r8 e8-. e8-. | % 4
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 5
  r8 e8-. e8-. r8 e8-. e8-. | % 6
  r8 d8-. d8-. r8 d8-. d8-. | % 7
  r8 e8-. e8-. r8 e8-. e8-. | % 8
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
  \mark \default fis4\f fis4 fis4 | % 17
  fis4 fis4 fis4 | % 18
  gis4 gis4 gis4 | % 19
  gis4 gis4 gis4 | % 20
  fis4\< fis4 fis4 | % 21
  a4 a4 a4 | % 22
  a4 a4 e4 \breathe | % 23
  fis4\! fis4 fis4 | % 24
  \break
  \mark \default gis4\mf gis4 gis4 | % 25
  fis4 fis4 fis4 | % 26
  e4 e4 e4 | % 27
  gis4 gis4 gis4 | % 28
  a4\> a4 a4 | % 29
  fis4 fis4 a4 \breathe | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 | % 31
  gis4\!\mp gis4 gis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \lydian \tempo "Medium swing" 4 = 122 \mark \default r4 e4-.\mf r4 e4-. | % 1
  e4.-- e8-. r2 | % 2
  r4 g4-. r4 g4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 g4-. r4 g4-. | % 5
  c'4.-- c'8-. r2 | % 6
  r4 b4-. r4 b4-. | % 7
  c'4.-- c'8-. r2 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 122 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 131 \mark \default e4\f e4 g4 g4 | % 17
  a1-- | % 18
  fis2-- fis4 fis4 | % 19
  e4 e4 g4 g4 | % 20
  g2--\< g4 g4 | % 21
  e4 e4 g4 g4 \breathe | % 22
  fis4 fis4 a2-- | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default e4\mf e4 g4 g4 | % 25
  e1-- | % 26
  g2-- g4 g4 | % 27
  e4 e4 e2-- \breathe | % 28
  e1--\> | % 29
  a2-- fis4 fis4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Andante" 4 = 56 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default d'2.--\mp | % 9
  d'2.-- | % 10
  d'2.-- | % 11
  cis'2.-- \breathe | % 12
  d'2.--\< | % 13
  d'2.-- | % 14
  d'2.-- | % 15
  cis'2.--\! \breathe | % 16
  \break
  \mark \default d'4\mf c'8 bes4 a8 | % 17
  bes4 bes2 | % 18
  bes4 g4 e4 | % 19
  e4 g8 bes16 cis'16 a4 \breathe | % 20
  a8\< a4 f4 e8 | % 21
  \tuplet 3/2 { f4 a8 } c'4 d'4 | % 22
  d'4 e'2 | % 23
  e'4\! d'4 e'4 \breathe | % 24
  \break
  \mark \default a4\f bes2 | % 25
  bes4 a4 c'4 | % 26
  d'4 c'4 d'4 | % 27
  e'2 \breathe d'4 | % 28
  d'2\> e'4 | % 29
  d'2. | % 30
  e'4^\markup { \italic "rit." } d'2 \breathe | % 31
  d'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key d \dorian \tempo "Moderato" 4 = 88 \mark \default r4 d'4-.\mf r4 d'4-. r4 | % 1
  r4 d'4-. r4 d'4-. r4 | % 2
  r4 b4-. r4 b4-. r4 | % 3
  r4 c'4-. r4 c'4-. r4 | % 4
  r4 d'4-. r4 d'4-. r4 | % 5
  r4 d'4-. r4 d'4-. r4 | % 6
  r4 c'4-. r4 c'4-. r4 | % 7
  r4 f'4-. r4 f'4-. r4 | % 8
  \break
  \mark \default g4\mp g4 g4 g4 g4 | % 9
  e4 e4 e4 g4 g4 | % 10
  a4 a4 a4 a4 a4 | % 11
  f4 f4 f4 a4 a4 \breathe | % 12
  a4\< a4 a4 e4 e4 | % 13
  a4 f4 a4 f4 f4 | % 14
  a4 a4 a4 a4 a4 | % 15
  a4\! a4 a4 a4 a4 | % 16
  \break
  \tempo "Più mosso" 4 = 95 \mark \default R1*5/4 | % 17
  R1*5/4 | % 18
  R1*5/4 | % 19
  R1*5/4 | % 20
  R1*5/4 | % 21
  R1*5/4 | % 22
  R1*5/4 | % 23
  R1*5/4 | % 24
  \break
  \mark \default a4\f f4 f4 f4 f4 | % 25
  a4 a4 f4 f4 f4 | % 26
  g4 g4 g4 g4 g4 | % 27
  g4 g4 e4 e4 e4 \breathe | % 28
  g4\> g4 g4 g4 g4 | % 29
  e4 e4 e4 e4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e4 e4 e4 | % 31
  f4\!\mp f4 f4 f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \phrygian \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default b4-.\mp \tuplet 3/2 { c'4-. b8-. } a4-. a4-. | % 9
  a8-. g8-. b4-. a2 | % 10
  a4-. b4-. d'4-. c'4-. | % 11
  b4-. a4-. b8-. a16-. f16-. e4-. \breathe | % 12
  g8.-.\< f16-. g4-. b2 | % 13
  c'4-. b4-. c'16-. d'16-. c'8-. b4-. | % 14
  d'4-. c'8-. d'4-. e'4. | % 15
  e'4-.\! d'8-. f'4-. d'4. \breathe | % 16
  \break
  \mark \default b4-.\mf \tuplet 3/2 { c'4-. b8-. } a4-. a4-. | % 17
  a8-. g8-. b4-. a2 | % 18
  a4-. b4-. d'4-. c'4-. | % 19
  b4-. a4-. b8-. a16-. f16-. e4-. \breathe | % 20
  g8.-.\< f16-. g4-. b2 | % 21
  c'4-. b4-. c'16-. d'16-. c'8-. b4-. | % 22
  d'4-. c'8-. d'4-. e'4. | % 23
  e'4-.\! d'8-. f'4-. d'4. \breathe | % 24
  \break
  \mark \default b4-.\f \tuplet 3/2 { c'4-. b8-. } a4-. a4-. | % 25
  a8-. g8-. b4-. a2 | % 26
  a4-. b4-. d'4-. c'4-. | % 27
  b4-. a4-. b8-. a16-. f16-. e4-. \breathe | % 28
  e4-.\> e8-. e8-. e4-. e4-. | % 29
  e4-. e4-. e16-. g16-. f8-. g4-. | % 30
  f4-.^\markup { \italic "rit." } a4-. b4-. d'4-. | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Adagio" 4 = 58 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default g2--\mp g2-- | % 9
  ees1-- | % 10
  ees2-- ees4 aes4 \breathe | % 11
  bes4 bes4 bes2-- | % 12
  f1--\< | % 13
  ees4 ees4 g4 g4 \breathe | % 14
  aes4 aes4 aes2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default g2--\f g2-- \breathe | % 17
  g1-- | % 18
  g2-- g4 ees4 | % 19
  f4 f4 aes2-- \breathe | % 20
  f1--\< | % 21
  g4 g4 bes4 bes4 | % 22
  f4 f4 aes2-- \breathe | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default f2--\mf g2-- | % 25
  ees1-- \breathe | % 26
  f2-- aes4 aes4 | % 27
  g4 g4 g4 f4 | % 28
  ees1--\> \breathe | % 29
  f2-- f4 f4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \dorian \tempo "Rhumba" 4 = 104 \mark \default r8 bes,8-.\mf r8 bes,8-. r8 bes,8-. r8 bes,8-. | % 1
  r8 bes,8-. r8 bes,8-. r4 bes,4-. | % 2
  r8 c8-. r8 c8-. r8 c8-. r8 c8-. | % 3
  r8 d8-. r8 d8-. r4 d4-. | % 4
  r8 d8-. r8 d8-. r8 d8-. r8 d8-. | % 5
  r8 d8-. r8 d8-. r4 d4-. | % 6
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 7
  r8 g8-. r8 g8-. r4 g4-. | % 8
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
  \mark \default g2-- g2-- | % 17
  e4 e4 e2-- | % 18
  a2-- a4 a4 | % 19
  g4 g4 g4 bes4 | % 20
  bes1--\< \breathe | % 21
  e4 e4 e4 g4 | % 22
  a4 a4 a2-- | % 23
  a2--\! a4 a4 | % 24
  \break
  \mark \default bes2--\f bes2-- | % 25
  bes4 bes4 bes2-- \breathe | % 26
  bes2-- bes4 bes4 | % 27
  g4 g4 e4 e4 | % 28
  e1--\> | % 29
  e2-- e4 e4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \mixolydian \tempo "Adagio" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 dis'4-.\mp r4 dis'4-. | % 9
  r4 cis'4-. r4 cis'4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 cis'4-. r4 cis'4-. | % 14
  r4 e'4-. r4 e'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default \tuplet 3/2 { fis4\mf dis8 } e4 gis2 | % 17
  a4. fis8 gis2 | % 18
  gis8 fis16 a16 a4 gis2 \breathe | % 19
  fis4 gis4 b4 gis4 | % 20
  fis4\< a4 b4 a8 gis8 | % 21
  \tuplet 3/2 { a8 gis8 e8 } dis4 cis2 | % 22
  b,4 \tuplet 3/2 { gis,4 b,8 } a,4 b,4 \breathe | % 23
  a,2\! cis8 dis8 dis4 | % 24
  \break
  \mark \default b4\f b4 a2 | % 25
  a1 | % 26
  b4 cis'4 a4 b4 \breathe | % 27
  b4 a4 b2 | % 28
  b1\> | % 29
  a4 gis4 fis4 gis4 | % 30
  a4^\markup { \italic "rit." } b4 dis'4 b4 \breathe | % 31
  b1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default d'4-.\mp c'4-. bes4. d'8-. | % 9
  ees'8.-. ees'16-. d'4-. c'2 | % 10
  c'2. a4-. | % 11
  a2. g4-. \breathe | % 12
  \tuplet 3/2 { d'4-.\< c'8-. } bes4-. g2 | % 13
  g4. a8-. g4-. a4-. | % 14
  g8-. a16-. bes16-. c'4-. d'2 | % 15
  d'8-.\! d'4-. c'4-. ees'4-. d'8-. \breathe | % 16
  \break
  \mark \default d'4-.\mf c'4-. bes4. d'8-. | % 17
  ees'8.-. ees'16-. d'4-. c'2 | % 18
  c'2. a4-. | % 19
  a2. g4-. \breathe | % 20
  \tuplet 3/2 { d'4-.\< c'8-. } bes4-. g2 | % 21
  g4. a8-. g4-. a4-. | % 22
  g8-. a16-. bes16-. c'4-. d'2 | % 23
  d'8-.\! d'4-. c'4-. ees'4-. d'8-. \breathe | % 24
  \break
  \mark \default d4-.\f c4-. bes,4. d8-. | % 25
  ees8.-. ees16-. d4-. c2 | % 26
  c2. a,4-. | % 27
  a,2. g,4-. \breathe | % 28
  \tuplet 3/2 { g,8-.\> a,8-. bes,8-. } d4-. c2 | % 29
  c4-. ees8-. c4-. d4. | % 30
  \tuplet 3/2 { d8-.^\markup { \italic "rit." } c8-. d8-. } ees4-. g2 | % 31
  g1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Tempo di marcia" 4 = 102 \mark \default r4 a4-.\mf r4 a4-. | % 1
  r4 a4-. r4 a4-. | % 2
  r4 a4-. r4 a4-. | % 3
  r4 g4-. r4 g4-. | % 4
  r4 g4-. r4 g4-. | % 5
  r4 a4-. r4 a4-. | % 6
  r4 gis4-. r4 gis4-. | % 7
  r4 a4-. r4 a4-. | % 8
  \break
  \key c \major \mark \default e2--\f g2-- | % 9
  a1-- | % 10
  f2-- f4 f4 | % 11
  f4 f4 f2-- | % 12
  g1--\< \breathe | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 g2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 110 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default e2--\ff e2-- | % 25
  f1-- | % 26
  g2-- g4 g4 | % 27
  e4 e4 gis4 gis4 | % 28
  a1--\> \breathe | % 29
  g2-- g4 g4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \phrygian \tempo "Allegretto" 4 = 94 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default fis4\mp fis4 fis4 fis4 | % 9
  fis1-- | % 10
  e2-- e4 g4 | % 11
  g4 e4 e2-- | % 12
  fis2--\< \breathe fis4 fis4 | % 13
  fis4 fis4 fis4 fis4 | % 14
  g4 g4 g2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \mark \default fis4\mf fis4 fis4 fis4 \breathe | % 17
  fis4 fis4 fis2-- | % 18
  fis2-- fis4 fis4 | % 19
  fis4 fis4 fis4 fis4 | % 20
  fis2--\< fis4 fis4 | % 21
  fis4 fis4 fis4 fis4 \breathe | % 22
  e4 e4 e2-- | % 23
  fis2--\! fis4 fis4 | % 24
  \break
  \mark \default fis2--\f fis2-- | % 25
  g1-- | % 26
  e2-- \breathe e4 g4 | % 27
  fis4 fis4 fis2-- | % 28
  g2--\> g4 g4 | % 29
  a4 a4 a4 a4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- \breathe | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Allegro maestoso" 2 = 54 \mark \default b2.\f b4 | % 1
  b4 b2 b4 | % 2
  ais2. ais4 | % 3
  b4 b2 b4 | % 4
  fisis2. \breathe fisis4 | % 5
  gis4 gis2 gis4 | % 6
  fisis2 fisis2 | % 7
  gis1 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 54 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 2 = 58 \mark \default e4 e4 gis4 gis4 | % 17
  ais4 ais4 fisis2-- | % 18
  fisis2-- fisis4 ais4 | % 19
  gis4 gis4 gis4 gis4 | % 20
  gis2--\< e4 e4 | % 21
  gis4 gis4 gis4 gis4 \breathe | % 22
  gis4 gis4 gis2-- | % 23
  fisis2--\! fisis4 fisis4 | % 24
  \break
  \mark \default fisis4\ff fisis4 fisis4 ais4 | % 25
  dis1-- | % 26
  dis2-- dis4 fisis4 | % 27
  gis4 gis4 gis2-- \breathe | % 28
  gis2--\> e4 e4 | % 29
  ais4 ais4 fis4 fis4 | % 30
  fisis4^\markup { \italic "rit." } fisis4 fisis2-- | % 31
  dis2--\!\mp dis4 dis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key b \dorian \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default d'1~--\mp d'4 | % 9
  cis'1~-- cis'4 | % 10
  d'1~-- d'4 \breathe | % 11
  cis'1~-- cis'4 | % 12
  b1~--\< b4 | % 13
  b1~-- b4 \breathe | % 14
  cis'1~-- cis'4 | % 15
  cis'1~--\! cis'4 | % 16
  \break
  \mark \default fis,2\mf \breathe e,8 e,16 fis,16 gis,4 e,4 | % 17
  e,2 gis,4 a,2 | % 18
  a,2 cis4 e4 fis4 \breathe | % 19
  e8 fis4 gis8 fis4 gis2 | % 20
  fis4\< e4 cis4 d8 e8 d4 | % 21
  b,4 b,8 cis8 d4 d2 \breathe | % 22
  e4. d8 b,4 a,2 | % 23
  a,4\! gis,8 fis,4 gis,8 fis,2 | % 24
  \break
  \mark \default fis4\f e4 e4 gis4 a4 \breathe | % 25
  a2 fis2. | % 26
  fis4 e4 fis4 gis4 a4 | % 27
  a2. \breathe b2 | % 28
  b4\> gis4 e4 e4 fis4 | % 29
  e4 gis4 a4 a2 \breathe | % 30
  a4^\markup { \italic "rit." } gis4 a4 a4 b4 | % 31
  b1~\!\mp b4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Latin groove" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default aes4\mp aes4 aes4 f4 | % 9
  f1-- | % 10
  ees2-- ees4 g4 | % 11
  aes4 aes4 aes2-- | % 12
  bes2--\< bes4 bes4 \breathe | % 13
  bes4 bes4 bes4 bes4 | % 14
  bes4 bes4 bes2-- | % 15
  aes2--\! aes4 aes4 | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default f4\mf f4 f4 f4 | % 17
  g4 g4 g2-- \breathe | % 18
  g2-- g4 bes4 | % 19
  bes4 bes4 f4 f4 | % 20
  bes2--\< bes4 g4 | % 21
  f4 f4 f4 f4 | % 22
  ees4 ees4 ees2-- \breathe | % 23
  aes2--\! aes4 aes4 | % 24
  \break
  \mark \default f2--\f f2-- | % 25
  g1-- | % 26
  ees2-- ees4 g4 | % 27
  bes4 g4 bes2-- \breathe | % 28
  bes2--\> bes4 g4 | % 29
  g4 g4 g4 g4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ees \minor \tempo "Allegro" 4 = 88 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default ges8-.\mp aes8-. bes8-. des'8-. bes2 | % 9
  ces'8-. des'16-. ees'16-. des'4-. f'2 | % 10
  ees'4-. ces'4-. des'16-. ces'16-. bes8-. ges4-. | % 11
  f4-. ees8.-. f16-. ees2 \breathe | % 12
  ges8-.\< aes8-. ces'8-. des'8-. ees'2 | % 13
  ees'8-. f'4-. ees'4-. des'4-. ces'8-. | % 14
  ces'2 des'4-. bes4-. | % 15
  bes2\! ges2 \breathe | % 16
  \break
  \mark \default ges8-.\mf aes8-. bes8-. des'8-. bes2 | % 17
  ces'8-. des'16-. ees'16-. des'4-. f'2 | % 18
  ees'4-. ces'4-. des'16-. ces'16-. bes8-. ges4-. | % 19
  f4-. ees8.-. f16-. ees2 \breathe | % 20
  ges8-.\< aes8-. ces'8-. des'8-. ees'2 | % 21
  ees'8-. f'4-. ees'4-. des'4-. ces'8-. | % 22
  ces'2 des'4-. bes4-. | % 23
  bes2\! ges2 \breathe | % 24
  \break
  \mark \default ges8-.\f aes8-. bes8-. des'8-. bes2 | % 25
  ces'8-. des'16-. ees'16-. des'4-. f'2 | % 26
  ees'4-. ces'4-. des'16-. ces'16-. bes8-. ges4-. | % 27
  f4-. ees8.-. f16-. ees2 \breathe | % 28
  ees8.-.\> ees16-. ges4-. aes2 | % 29
  aes16-. ces'16-. aes16-. aes16-. bes4-. des'2 | % 30
  d'2^\markup { \italic "rit." } ces'4-. ees'4-. | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key f \minor \tempo "Andante" 4. = 36 \mark \default c2--\pp c2-- c2-- | % 1
  c2-- c2-- \breathe c2-- | % 2
  e2-- e2-- e2-- | % 3
  f2-- \breathe f2-- f2-- | % 4
  e2-- e2-- e2-- \breathe | % 5
  f2-- f2-- f2-- | % 6
  e2-- e2-- \breathe e2-- | % 7
  f2-- f2-- f2-- | % 8
  \break
  \mark \default f4\p f4 f4 f4 f4 f4 \breathe | % 9
  e4 e4 e4 e4 e4 e4 | % 10
  g4 g4 g4 e4 e4 e4 \breathe | % 11
  f4 f4 f4 f4 f4 f4 | % 12
  aes4\< aes4 aes4 f4 f4 f4 \breathe | % 13
  ees4 ees4 ees4 ees4 ees4 ees4 | % 14
  f4 f4 f4 f4 f4 f4 \breathe | % 15
  e4\! e4 e4 e4 e4 e4 | % 16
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
  \mark \default f4 f4 f4 f4 f4 f4 | % 25
  e4 e4 e4 e4 e4 e4 \breathe | % 26
  g4 g4 g4 e4 e4 e4 | % 27
  f4 f4 f4 f4 f4 f4 \breathe | % 28
  f4\> f4 f4 bes4 bes4 bes4 | % 29
  g4 g4 g4 bes4 bes4 bes4 \breathe | % 30
  bes4^\markup { \italic "rit." } bes4 bes4 bes4 bes4 bes4 | % 31
  aes4\!\mp aes4 aes4 aes4 aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key fis \mixolydian \tempo "March" 4 = 112 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default e4\f e4 e4 gis4 | % 9
  ais1-- | % 10
  gis2-- gis4 e4 | % 11
  gis4 e4 gis2-- | % 12
  ais2--\< ais4 ais4 \breathe | % 13
  gis2-- gis4 gis4 | % 14
  fis4 dis4 dis2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \mark \default gis4 gis4 gis4 e4 | % 17
  ais4 ais4 ais2-- \breathe | % 18
  e2-- e4 e4 | % 19
  ais4 ais4 ais4 ais4 | % 20
  gis2--\< gis4 e4 | % 21
  dis4 dis4 dis4 dis4 | % 22
  fis4 dis4 dis2-- \breathe | % 23
  e2--\! e4 e4 | % 24
  \break
  \mark \default ais4\ff ais4 ais4 ais4 | % 25
  ais1-- | % 26
  dis2-- dis4 fis4 | % 27
  gis4 gis4 gis2-- \breathe | % 28
  fis1--\> | % 29
  gis2-- dis4 dis4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  ais2--\!\mp ais4 ais4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \lydian \tempo "Andante" 4 = 72 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default cis'2.--\mp | % 9
  b2.-- | % 10
  b2.-- | % 11
  cis'2.-- | % 12
  cis'2.--\< \breathe | % 13
  cis'2.-- | % 14
  dis'2.-- | % 15
  e'2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default e4\mf fis8 e16 fis16 e4 | % 17
  e4 \tuplet 3/2 { gis8 fis8 gis8 } a4 \breathe | % 18
  b8 cis'4 b4 a8 | % 19
  a2 cis'4 | % 20
  cis'8\< b4 dis'4 cis'8 | % 21
  cis'4 b2 | % 22
  b4 cis'8 dis'8 fis'4 \breathe | % 23
  e'4\! cis'8 b16 dis'16 e'4 | % 24
  \break
  \mark \default e2\f gis4 | % 25
  gis2 a4 | % 26
  b2 cis'4 | % 27
  cis'2. \breathe | % 28
  cis'2.\> | % 29
  cis'2 b4 | % 30
  b2^\markup { \italic "rit." } a4 | % 31
  a2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \minor \tempo "Allegretto" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default bes8-.\mp c'4-. bes8-. bes2 | % 9
  bes4-. des'8-. ees'4-. f'8-. ees'4-. | % 10
  ees'4-. c'4-. ees'8-. des'16-. c'16-. des'4-. | % 11
  c'8-. ees'4-. des'8-. c'2 \breathe | % 12
  f8-.\< ees4-. f4-. f4-. aes8-. | % 13
  bes4-. c'4-. des'2 | % 14
  ees'4-. f'4-. des'4. c'8-. | % 15
  c'4-.\! des'4-. c'4-. \tuplet 3/2 { a8-. bes8-. c'8-. \breathe } | % 16
  \break
  \mark \default bes8-.\mf c'4-. bes8-. bes2 | % 17
  bes4-. des'8-. ees'4-. f'8-. ees'4-. | % 18
  ees'4-. c'4-. ees'8-. des'16-. c'16-. des'4-. | % 19
  c'8-. ees'4-. des'8-. c'2 \breathe | % 20
  f8-.\< ees4-. f4-. f4-. aes8-. | % 21
  bes4-. c'4-. des'2 | % 22
  ees'4-. f'4-. des'4. c'8-. | % 23
  c'4-.\! des'4-. c'4-. \tuplet 3/2 { a8-. bes8-. c'8-. \breathe } | % 24
  \break
  \mark \default bes,8-.\f c4-. bes,8-. bes,2 | % 25
  bes,4-. des8-. ees4-. f8-. ees4-. | % 26
  ees4-. c4-. ees8-. des16-. c16-. des4-. | % 27
  c8-. ees4-. des8-. c2 \breathe | % 28
  des4.\> f8-. ges4-. aes4-. | % 29
  ges4-. bes4-. bes4. c'8-. | % 30
  c'2.^\markup { \italic "rit." } bes4-. | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \dorian \tempo "Medium swing" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default fis2--\mp fis2-- | % 9
  g1-- | % 10
  a2-- a4 a4 | % 11
  fis4 fis4 fis2-- | % 12
  fis1--\< \breathe | % 13
  g4 g4 g4 g4 | % 14
  a4 a4 fis2-- | % 15
  fis2--\! fis4 fis4 | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default g2--\f g2-- | % 17
  a1-- \breathe | % 18
  a2-- a4 a4 | % 19
  fis4 fis4 fis2-- | % 20
  g1--\< | % 21
  a2-- a4 a4 | % 22
  a4 a4 fis2-- \breathe | % 23
  fis2--\! fis4 fis4 | % 24
  \break
  \mark \default g2--\mf g2-- | % 25
  g4 g4 g2-- | % 26
  e2-- e4 e4 | % 27
  a4 a4 fis4 fis4 \breathe | % 28
  e1--\> | % 29
  fis2-- a4 a4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Bossa nova" 4 = 100 \mark \default r8 d'8-.\mf r8 d'8-. r8 d'8-. r8 d'8-. | % 1
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 2
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 3
  r8 d'8-. r8 d'8-. r4 d'4-. | % 4
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 5
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 6
  r8 cis'8-. r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 7
  r8 d'8-. r8 d'8-. r4 d'4-. | % 8
  \break
  \key f \major \mark \default a2--\mp f2-- | % 9
  e1-- | % 10
  g2-- e4 e4 | % 11
  f4 f4 f2-- | % 12
  f1--\< \breathe | % 13
  e2-- e4 e4 | % 14
  f4 f4 f2-- | % 15
  a2--\! a4 a4 | % 16
  \break
  \key d \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default f2--\f a2-- | % 25
  a1-- | % 26
  g2-- bes4 bes4 | % 27
  bes4 bes4 f2-- | % 28
  g2--\> \breathe g4 g4 | % 29
  e4 e4 e4 g4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Straight eighths" 4 = 128 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 128 \mark \default e4\mp e4 e4 | % 9
  fis4 fis4 fis4 | % 10
  fis4 fis4 fis4 | % 11
  eis4 eis4 eis4 | % 12
  fis4\< a4 a4 | % 13
  fis4 fis4 fis4 | % 14
  fis4 fis4 fis4 | % 15
  eis4\! eis4 eis4 \breathe | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 138 \mark \default eis4\f eis4 gis4 gis4 | % 17
  fis1-- | % 18
  fis2-- fis4 a4 | % 19
  fis4 fis4 fis2-- | % 20
  gis2--\< gis4 gis4 | % 21
  a2-- a4 a4 | % 22
  fis4 fis4 fis2-- \breathe | % 23
  eis2--\! eis4 eis4 | % 24
  \break
  \mark \default fis2--\ff a2-- | % 25
  a1-- | % 26
  fis2-- fis4 fis4 | % 27
  fis4 fis4 fis2-- | % 28
  fis1--\> | % 29
  gis2-- \breathe e4 e4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \dorian \tempo "Adagio" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 g4-.\mp r4 g4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 fis4-.\! r4 fis4-. | % 16
  \break
  \mark \default e2.\mf g4 | % 17
  \tuplet 3/2 { a4 a8 } b4 a2 | % 18
  a4 a4 b4 \tuplet 3/2 { cis'8 b8 a8 \breathe } | % 19
  g8 a16 cis'16 d'4 b2 | % 20
  b16\< cis'16 b8 a4 cis'2 | % 21
  cis'4. a8 a2 | % 22
  a4 g8 fis8 g4 a4 \breathe | % 23
  a4\! g8 fis4 e4. | % 24
  \break
  \mark \default e4\f g4 b4 cis'4 | % 25
  cis'1 | % 26
  d'4 cis'4 b4 b4 \breathe | % 27
  b1 | % 28
  b2\> cis'2 | % 29
  cis'1 | % 30
  d'2^\markup { \italic "rit." } \breathe fis'4 fis'4 | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key f \lydian \tempo "Alla marcia" 4 = 104 \mark \default r8 c'8-.\mf r8 c'8-. | % 1
  r8 c'8-. r8 c'8-. | % 2
  r8 b8-. r8 b8-. | % 3
  r8 b8-. r8 b8-. | % 4
  r8 c'8-. r8 c'8-. | % 5
  r8 c'8-. r8 c'8-. | % 6
  r8 c'8-. r8 c'8-. | % 7
  r8 a8-. r8 a8-. | % 8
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
  \tempo "Più mosso" 4 = 112 \mark \default g4\f g4 | % 17
  a4 a4 | % 18
  a4 a4 | % 19
  g4 g4 | % 20
  g4\< g4 | % 21
  a4 a4 | % 22
  g4 g4 | % 23
  e4\! e4 | % 24
  \break
  \mark \default f4\ff f4 | % 25
  e4 e4 \breathe | % 26
  g4 g4 | % 27
  g4 g4 | % 28
  g4\> g4 | % 29
  g4 g4 | % 30
  g4^\markup { \italic "rit." } g4 | % 31
  a4\!\mp a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c8-.\mp bes,8-. c4-. c2 | % 9
  c4-. aes,4-. bes,8.-. c16-. aes,4-. | % 10
  aes,4-. bes,4-. c4. d8-. | % 11
  d4-. ees16-. f16-. ees16-. d16-. b,4-. b,4-. \breathe | % 12
  ees4.\< c8-. d4-. c4-. | % 13
  c4-. \tuplet 3/2 { d4-. c8-. } ees4-. f4-. | % 14
  f4-. aes8-. g8-. f4-. d4-. | % 15
  d4-.\! c4-. b,8-. d8-. b,4-. \breathe | % 16
  \break
  \mark \default c8-.\mf bes,8-. c4-. c2 | % 17
  c4-. aes,4-. bes,8.-. c16-. aes,4-. | % 18
  aes,4-. bes,4-. c4. d8-. | % 19
  d4-. ees16-. f16-. ees16-. d16-. b,4-. b,4-. \breathe | % 20
  ees4.\< c8-. d4-. c4-. | % 21
  c4-. \tuplet 3/2 { d4-. c8-. } ees4-. f4-. | % 22
  f4-. aes8-. g8-. f4-. d4-. | % 23
  d4-.\! c4-. b,8-. d8-. b,4-. \breathe | % 24
  \break
  \mark \default c'8-.\f bes8-. c'4-. c'2 | % 25
  c'4-. aes4-. bes8.-. c'16-. aes4-. | % 26
  aes4-. bes4-. c'4. d'8-. | % 27
  d'4-. ees'16-. f'16-. ees'16-. d'16-. b4-. b4-. \breathe | % 28
  c'2\> d'8-. c'8-. d'4-. | % 29
  c'4-. aes8-. c'8-. ees'4-. g'4-. | % 30
  g'4-.^\markup { \italic "rit." } \tuplet 3/2 { g'4-. f'8-. } ees'4-. c'4-. | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key gis \minor \tempo "Jig tempo" 4. = 44 \mark \default r8 gis8-.\mf gis8-. r8 gis8-. gis8-. r2. | % 1
  r8 gis8-. gis8-. r8 gis8-. gis8-. r2. | % 2
  r8 fisis8-. fisis8-. r8 fisis8-. fisis8-. r2. | % 3
  r8 gis8-. gis8-. r8 gis8-. gis8-. r2. | % 4
  r8 gis8-. gis8-. r8 gis8-. gis8-. r2. | % 5
  r8 gis8-. gis8-. r8 gis8-. gis8-. r2. | % 6
  r8 fisis8-. fisis8-. r8 fisis8-. fisis8-. r2. | % 7
  r8 gis8-. gis8-. r8 gis8-. gis8-. r2. | % 8
  \break
  \mark \default dis4\mp gis4 gis4 gis4 gis4 gis4 | % 9
  gis4 gis4 gis4 gis4 gis4 gis4 \breathe | % 10
  fisis4 fisis4 fisis4 fisis4 ais4 ais4 | % 11
  gis4 gis4 gis4 gis4 gis4 gis4 \breathe | % 12
  e4\< e4 e4 e4 e4 gis4 | % 13
  gis4 gis4 gis4 e4 e4 e4 \breathe | % 14
  gis4 gis4 gis4 gis4 gis4 gis4 | % 15
  fisis4\! fisis4 fisis4 fisis4 fisis4 fisis4 | % 16
  \break
  \tempo "Più mosso" 4. = 47 \mark \default R1*12/8 | % 17
  R1*12/8 | % 18
  R1*12/8 | % 19
  R1*12/8 | % 20
  R1*12/8 | % 21
  R1*12/8 | % 22
  R1*12/8 | % 23
  R1*12/8 | % 24
  \break
  \mark \default dis4\mf gis4 gis4 gis4 gis4 gis4 | % 25
  gis4 gis4 gis4 gis4 gis4 gis4 | % 26
  fisis4 ais4 fisis4 fisis4 fisis4 ais4 \breathe | % 27
  dis4 dis4 dis4 dis4 dis4 dis4 | % 28
  gis4\> gis4 gis4 e4 e4 e4 | % 29
  ais4 ais4 ais4 fis4 fis4 fis4 \breathe | % 30
  fisis4^\markup { \italic "rit." } fisis4 fisis4 fisis4 fisis4 fisis4 | % 31
  dis4\!\mp dis4 dis4 dis4 dis4 dis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Play the off-beats lightly so the groove bounces.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \phrygian \tempo "Easy swing" 4 = 116 \mark \default r4 f4-.\mf r4 f4-. | % 1
  f4.-- f8-. r2 | % 2
  r4 ees4-. r4 ees4-. | % 3
  ees4.-- ees8-. r2 | % 4
  r4 f4-. r4 f4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 f4-. r4 f4-. | % 7
  f4.-- f8-. r2 | % 8
  \break
  \mark \default f4\mp f4 f4 a4 | % 9
  f1-- | % 10
  g2-- g4 bes4 | % 11
  bes4 g4 g2-- | % 12
  f2--\< f4 a4 | % 13
  f4 f4 a4 a4 \breathe | % 14
  f4 f4 f2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default f2--\mf a2-- | % 25
  bes1-- | % 26
  g2-- g4 bes4 | % 27
  a4 f4 f2-- | % 28
  f2--\> f4 f4 | % 29
  e4 e4 e4 g4 \breathe | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key g \minor \tempo "Moderato" 4 = 68 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default d1~--\mp d4 | % 9
  ees1~-- ees4 | % 10
  f1~-- f4 \breathe | % 11
  f1~-- f4 | % 12
  g1~--\< g4 | % 13
  g1~-- g4 \breathe | % 14
  fis1~-- fis4 | % 15
  a1~--\! a4 | % 16
  \break
  \tempo "Più mosso" 4 = 73 \mark \default bes2\mf g8 ees16 ees16 ees4 ees4 \breathe | % 17
  ees4. f8 g4 f2 | % 18
  f2. g2 | % 19
  f4 ees8 ees16 ees16 ees4 ees2 \breathe | % 20
  ees4\< g4 a4 f2 | % 21
  g2 f4 g8 f8 ees4 | % 22
  fis2 a2. \breathe | % 23
  a4\! bes4 bes4 c'8 bes8 c'4 | % 24
  \break
  \mark \default d2.\f c2 | % 25
  c2 a,2. \breathe | % 26
  a,2 bes,4 c2 | % 27
  d2 f4 d2 | % 28
  ees4\> f4 ees4 f4 ees4 \breathe | % 29
  ees2 f2. | % 30
  fis2.^\markup { \italic "rit." } g2 | % 31
  g1~\!\mp g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Trombone 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Moderato" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default e'8-.\mp dis'8-. cis'8-. b8-. a2 | % 9
  a4. cis'8-. dis'4-. e'4-. | % 10
  dis'4. e'8-. dis'2 | % 11
  dis'4-. e'8-. fis'4-. e'4. | % 12
  e2\< \breathe fis4-. a4-. | % 13
  a2 cis'2 | % 14
  b8-. dis'16-. e'16-. dis'4-. e'2 | % 15
  dis'4-.\! dis'4-. e'2 | % 16
  \break
  \mark \default e'8-.\mf dis'8-. cis'8-. b8-. a2 \breathe | % 17
  a4. cis'8-. dis'4-. e'4-. | % 18
  dis'4. e'8-. dis'2 | % 19
  dis'4-. e'8-. fis'4-. e'4. | % 20
  e2\< fis4-. a4-. | % 21
  a2 \breathe cis'2 | % 22
  b8-. dis'16-. e'16-. dis'4-. e'2 | % 23
  dis'4-.\! dis'4-. e'2 | % 24
  \break
  \mark \default e8-.\f dis8-. cis8-. b,8-. a,2 | % 25
  a,4. cis8-. dis4-. e4-. \breathe | % 26
  dis4. e8-. dis2 | % 27
  dis4-. e8-. fis4-. e4. | % 28
  e4-.\> dis4-. dis16-. dis16-. e8-. fis4-. | % 29
  fis8-. gis16-. e16-. cis4-. cis2 | % 30
  \tuplet 3/2 { dis4-.^\markup { \italic "rit." } cis8-. } e4-. cis2 \breathe | % 31
  cis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Allegro maestoso" 2 = 52 \mark \default bes2\f bes2 | % 1
  aes2 aes2 | % 2
  bes2 bes2 | % 3
  aes2 aes2 | % 4
  aes2 aes2 \breathe | % 5
  aes2 aes2 | % 6
  aes4 aes4 aes2 | % 7
  bes1 | % 8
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
  \tempo "Più mosso" 2 = 56 \mark \default f4 f4 f4 f4 | % 17
  g1-- | % 18
  f2-- f4 f4 | % 19
  ees4 aes4 ees2-- | % 20
  ees1--\< \breathe | % 21
  f2-- bes4 bes4 | % 22
  bes4 g4 g2-- | % 23
  aes2--\! aes4 aes4 | % 24
  \break
  \mark \default f4\ff f4 f4 f4 | % 25
  ees1-- \breathe | % 26
  f2-- f4 f4 | % 27
  f4 f4 f2-- | % 28
  ees1--\> | % 29
  g2-- g4 g4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes2-- \breathe | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

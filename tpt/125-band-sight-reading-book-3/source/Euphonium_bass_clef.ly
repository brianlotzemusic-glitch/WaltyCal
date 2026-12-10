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

\bookpart {  \header { title = "No. 1" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Easy swing" 4 = 120 \mark \default r4 e4-.\mf r4 e4-. | % 1
  e4.-- e8-. r2 | % 2
  r4 e4-. r4 e4-. | % 3
  fis4.-- fis8-. r2 | % 4
  r4 g4-. r4 g4-. | % 5
  e4.-- e8-. r2 | % 6
  r4 fis4-. r4 fis4-. | % 7
  g4.-- g8-. r2 | % 8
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
  \key e \minor \mark \default dis2--\f fis2-- | % 17
  e1-- | % 18
  fis2-- dis4 dis4 | % 19
  g4 e4 g2-- \breathe | % 20
  g1--\< | % 21
  a2-- a4 fis4 | % 22
  e4 a4 e2-- | % 23
  dis2--\! dis4 dis4 \breathe | % 24
  \break
  \mark \default g4\mf g4 e4 e4 | % 25
  g4 g4 g2-- | % 26
  e2-- a4 a4 | % 27
  e4 e4 e4 e4 \breathe | % 28
  e1--\> | % 29
  fis2-- a4 a4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Keep the accompaniment short and soft so the tune floats on top.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \dorian \tempo "Tempo di valse" 4 = 122 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default e4\mf g4 g4 | % 9
  g4 g4 g4 | % 10
  a4 fis4 fis4 | % 11
  e4 a4 a4 | % 12
  e4\< g4 g4 | % 13
  e4 e4 e4 \breathe | % 14
  a4 fis4 fis4 | % 15
  fis4\! fis4 fis4 | % 16
  \break
  \tempo "Più mosso" 4 = 131 \mark \default e4\f g4 g4 | % 17
  a4 fis4 a4 | % 18
  fis4 fis4 fis4 | % 19
  g4 g4 g4 \breathe | % 20
  a4\< a4 a4 | % 21
  a4 a4 a4 | % 22
  a4 e4 e4 | % 23
  fis4\! fis4 fis4 | % 24
  \break
  \mark \default fis4\mf fis4 fis4 | % 25
  g4 e4 g4 \breathe | % 26
  g4 g4 g4 | % 27
  a4 fis4 a4 | % 28
  a4\> a4 a4 | % 29
  fis4 a4 a4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 | % 31
  g4\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \minor \tempo "Adagio" 4 = 66 \mark \default R1*3/4 | % 1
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
  d2.-- \breathe | % 11
  fis2.-- | % 12
  fis2.--\< | % 13
  g2.-- \breathe | % 14
  g2.-- | % 15
  ais2.--\! | % 16
  \break
  \mark \default b,4\mf cis4 a,4 \breathe | % 17
  a,4 g,8 e,16 g,16 a,4 | % 18
  g,4 a,4. cis8 | % 19
  cis8. d16 fis4 fis4 \breathe | % 20
  fis4\< e4. cis8 | % 21
  b,4 g,2 | % 22
  g,4 e,8 fis,16 e,16 fis,4 \breathe | % 23
  fis,8.\! e,16 e,4 e,4 | % 24
  \break
  \mark \default b,4\f a,2 | % 25
  a,2. \breathe | % 26
  g,2 a,4 | % 27
  ais,4 ais,4 b,4 | % 28
  b,2.\> \breathe | % 29
  b,2. | % 30
  cis2^\markup { \italic "rit." } b,4 | % 31
  b,2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \minor \tempo "Allegro maestoso" 2 = 50 \mark \default a4\f a2. | % 1
  a4 a2 a4 | % 2
  bes4 bes2. | % 3
  bes4 bes2 \breathe bes4 | % 4
  a4 a2. | % 5
  a4 a2 a4 | % 6
  a4 a2. \breathe | % 7
  a1 | % 8
  \break
  \key f \major \mark \default f4\mp f4 f4 f4 | % 9
  f1-- | % 10
  bes2-- \breathe g4 g4 | % 11
  e4 e4 e2-- | % 12
  f2--\< f4 f4 | % 13
  f4 bes4 bes4 bes4 \breathe | % 14
  bes4 f4 f2-- | % 15
  a2--\! a4 a4 | % 16
  \break
  \key d \minor \tempo "Più mosso" 2 = 54 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default e4\ff e4 e4 e4 | % 25
  e1-- | % 26
  a2-- a4 a4 | % 27
  a4 f4 a2-- \breathe | % 28
  f2--\> f4 f4 | % 29
  bes4 g4 g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  f2--\!\mp \breathe f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \dorian \tempo "Allegretto" 4 = 90 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default d2\mp c4. d8-. | % 9
  d4-. e2. | % 10
  e4-. d8-. e4-. e4. \breathe | % 11
  d8.-. b,16-. d4-. c2 | % 12
  a,4-.\< g,4-. g,8.-. a,16-. c4-. | % 13
  b,4-. a,4-. g,8.-. e,16-. g,4-. \breathe | % 14
  g,8-. a,4-. b,8-. a,2 | % 15
  b,4.\! c8-. d2 | % 16
  \break
  \mark \default d2\mf c4. d8-. \breathe | % 17
  d4-. e2. | % 18
  e4-. d8-. e4-. e4. | % 19
  d8.-. b,16-. d4-. c2 \breathe | % 20
  a,4-.\< g,4-. g,8.-. a,16-. c4-. | % 21
  b,4-. a,4-. g,8.-. e,16-. g,4-. | % 22
  g,8-. a,4-. b,8-. a,2 \breathe | % 23
  b,4.\! c8-. d2 | % 24
  \break
  \mark \default d2\f c4. d8-. | % 25
  d4-. e2. \breathe | % 26
  e4-. d8-. e4-. e4. | % 27
  d8.-. b,16-. d4-. c2 | % 28
  d2\> d2 \breathe | % 29
  d4-. c8-. d4-. e4. | % 30
  e4-.^\markup { \italic "rit." } c4-. d2 | % 31
  d1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \mixolydian \tempo "Latin groove" 4 = 106 \mark \default r8 a8-.\mf r8 a8-. r8 a8-. r8 a8-. | % 1
  r8 a8-. r8 a8-. r4 a4-. | % 2
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 3
  r8 a8-. r8 a8-. r4 a4-. | % 4
  r8 b8-. r8 b8-. r8 b8-. r8 b8-. | % 5
  r8 a8-. r8 a8-. r4 a4-. | % 6
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 7
  r8 fis8-. r8 fis8-. r4 fis4-. | % 8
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
  \tempo "Più mosso" 4 = 114 \mark \default a4 a4 a4 fis4 | % 17
  fis1-- | % 18
  e2-- e4 e4 | % 19
  a4 fis4 fis2-- \breathe | % 20
  g2--\< g4 g4 | % 21
  e2-- g4 g4 | % 22
  g4 g4 g2-- | % 23
  e2--\! e4 e4 \breathe | % 24
  \break
  \mark \default e4\f e4 e4 e4 | % 25
  e1-- | % 26
  a2-- a4 fis4 | % 27
  fis4 a4 a2-- \breathe | % 28
  g2--\> g4 g4 | % 29
  e4 e4 e4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Rock" 4 = 126 \mark \default r4 e4->\mf r4 e4-> | % 1
  r4 e4-> r4 e4-> | % 2
  r4 d4-> r4 d4-> | % 3
  r4 e4-> r4 e8-> e8-> | % 4
  r4 e4-> r4 e4-> | % 5
  r4 e4-> r4 e4-> | % 6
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
  e1-- | % 18
  g2-- g4 g4 | % 19
  e4 e4 e2-- \breathe | % 20
  g1--\< | % 21
  g2-- g4 g4 | % 22
  a4 f4 f2-- | % 23
  gis2--\! gis4 gis4 \breathe | % 24
  \break
  \mark \default e2--\ff e2-- | % 25
  e4 e4 e2-- | % 26
  g2-- g4 g4 | % 27
  a4 a4 a4 a4 \breathe | % 28
  a1--\> | % 29
  g2-- g4 g4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 66 \mark \default R1*4/4 | % 1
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
  r4 bes4-. r4 bes4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 fis4-.\! r4 fis4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default g4\mf g8 a8 g4 f4 | % 17
  f2 f2 \breathe | % 18
  g16 a16 g8 f4 f2 | % 19
  fis8 fis16 fis16 fis4 fis2 | % 20
  g2\< \breathe bes8 bes8 d'4 | % 21
  c'4 bes8. a16 bes2 | % 22
  bes4 a4 bes2 \breathe | % 23
  a4\! c'8 bes4 g8 fis4 | % 24
  \break
  \mark \default g,2\f g,2 | % 25
  f,4 f,4 f,4 a,4 \breathe | % 26
  bes,4 a,4 g,4 f,4 | % 27
  fis,2 fis,4 fis,4 | % 28
  g,2\> \breathe bes,4 c4 | % 29
  c2 ees4 f4 | % 30
  fis1^\markup { \italic "rit." } \breathe | % 31
  g1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \mixolydian \tempo "Moderato" 4 = 84 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default g,4.\mp f,8-. a,2 | % 9
  a,8-. c8-. e8-. d8-. e2 | % 10
  e4-. c8.-. a,16-. g,2 \breathe | % 11
  g,2. f,4-. | % 12
  b,8-.\< b,8-. g,8-. f,8-. e,2 | % 13
  f,8-. g,16-. f,16-. e,4-. g,2 \breathe | % 14
  g,2 a,4-. c4-. | % 15
  d4-.\! c4-. d8-. c8-. a,4-. | % 16
  \break
  \mark \default g,4.\mf f,8-. a,2 \breathe | % 17
  a,8-. c8-. e8-. d8-. e2 | % 18
  e4-. c8.-. a,16-. g,2 | % 19
  g,2. \breathe f,4-. | % 20
  b,8-.\< b,8-. g,8-. f,8-. e,2 | % 21
  f,8-. g,16-. f,16-. e,4-. g,2 | % 22
  g,2 \breathe a,4-. c4-. | % 23
  d4-.\! c4-. d8-. c8-. a,4-. | % 24
  \break
  \mark \default g,4.\f f,8-. a,2 | % 25
  a,8-. c8-. e8-. d8-. e2 \breathe | % 26
  e4-. c8.-. a,16-. g,2 | % 27
  g,2. f,4-. | % 28
  g,2.\> \breathe f,4-. | % 29
  g,4-. b,4-. d4. f8-. | % 30
  f8-.^\markup { \italic "rit." } g4-. f8-. g2 | % 31
  g1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro moderato" 4 = 112 \mark \default ees4--\mf ees2-- ees4-- | % 1
  ees4-- ees2-- ees4-- | % 2
  f4-- f2-- f4-- | % 3
  g4-- g2-- \breathe g4-- | % 4
  g4-- g2-- g4-- | % 5
  g4-- g2-- g4-- | % 6
  g4-- g2-- g4-- | % 7
  g4-- g2-- \breathe g4-- | % 8
  \break
  \key ees \major \mark \default g2--\mp g2-- | % 9
  bes1-- | % 10
  ees2-- ees4 ees4 | % 11
  aes4 aes4 f2-- \breathe | % 12
  f1--\< | % 13
  ees2-- ees4 ees4 | % 14
  ees4 aes4 ees2-- | % 15
  g2--\! g4 g4 | % 16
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
  \mark \default ees2--\f ees2-- | % 25
  ees4 ees4 ees2-- | % 26
  aes2-- aes4 aes4 | % 27
  aes4 aes4 aes4 aes4 \breathe | % 28
  ees1--\> | % 29
  f2-- f4 f4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \dorian \tempo "Moderato" 2 = 48 \mark \default bes2\f bes2 | % 1
  bes4 bes4 bes4 bes4 | % 2
  a2 a2 \breathe | % 3
  a4 a4 a4 a4 | % 4
  bes2 bes4 bes4 | % 5
  bes4 bes4 bes4 bes4 \breathe | % 6
  a2 a2 | % 7
  bes1 | % 8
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
  \mark \default g2-- bes2-- | % 17
  bes1-- | % 18
  bes2-- f4 f4 \breathe | % 19
  g4 g4 bes2-- | % 20
  bes1--\< | % 21
  bes2-- bes4 bes4 \breathe | % 22
  a4 a4 a2-- | % 23
  a2--\! a4 a4 | % 24
  \break
  \mark \default g4\ff g4 bes4 bes4 \breathe | % 25
  e4 e4 e2-- | % 26
  f2-- a4 a4 | % 27
  bes4 bes4 bes4 bes4 \breathe | % 28
  g1--\> | % 29
  a2-- e4 e4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \mixolydian \tempo "Andante" 4 = 64 \mark \default r4 a,2--\p a,4-- | % 1
  r4 a,2-- a,4-- | % 2
  r4 bes,2-- bes,4-- | % 3
  r4 bes,2-- bes,4-- | % 4
  r4 a,2-- a,4-- | % 5
  r4 a,2-- a,4-- | % 6
  r4 c2-- c4-- | % 7
  r4 c2-- c4-- | % 8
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
  \tempo "Più mosso" 4 = 69 \mark \default a4\f a4 a4 a4 | % 17
  a1-- | % 18
  f2-- \breathe f4 f4 | % 19
  f4 a4 a2-- | % 20
  f2--\< f4 bes4 \breathe | % 21
  g2-- bes4 bes4 | % 22
  bes4 bes4 bes2-- | % 23
  g2--\! \breathe g4 g4 | % 24
  \break
  \mark \default g4\mf g4 g4 g4 | % 25
  g1-- \breathe | % 26
  a2-- a4 a4 | % 27
  a4 f4 f2-- | % 28
  f2--\> \breathe f4 bes4 | % 29
  g4 g4 g4 bes4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- \breathe | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Andante" 4 = 74 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 fis4-.\mp r4 fis4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 fis4-. r4 fis4-. | % 12
  r4 fis4-.\< r4 fis4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 fis4-.\! r4 fis4-. | % 16
  \break
  \mark \default d4\mf e8. d16 b,2 | % 17
  b,2 b,4. d8 | % 18
  e4. d8 e2 \breathe | % 19
  fis4 \tuplet 3/2 { d4 cis8 } d4 d4 | % 20
  d2\< b,4. a,8 | % 21
  b,4 d4 e4 \tuplet 3/2 { g8 fis8 e8 \breathe } | % 22
  e4 g4 \tuplet 3/2 { fis8 d8 b,8 } a,4 | % 23
  ais,4\! cis8 e8 d4 b,4 | % 24
  \break
  \mark \default fis,2\f \breathe e,4 g,4 | % 25
  g,4 b,4 d2 | % 26
  e1 \breathe | % 27
  fis2 e4 cis4 | % 28
  d2\> cis2 | % 29
  b,4 cis4 a,2 \breathe | % 30
  ais,2^\markup { \italic "rit." } b,4 ais,4 | % 31
  b,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Straight eighths" 4 = 120 \mark \default r4 ees4->\mf r4 ees4-> | % 1
  r4 ees4-> r4 ees4-> | % 2
  r4 d4-> r4 d4-> | % 3
  r4 ees4-> r4 ees8-> ees8-> | % 4
  r4 d4-> r4 d4-> | % 5
  r4 ees4-> r4 ees4-> | % 6
  r4 d4-> r4 d4-> | % 7
  r4 ees4-> r4 ees8-> ees8-> | % 8
  \break
  \key ees \major \mark \default f2--\mp f2-- | % 9
  g4 g4 g2-- | % 10
  ees2-- ees4 ees4 | % 11
  ees4 ees4 ees4 ees4 | % 12
  g1--\< \breathe | % 13
  g2-- g4 g4 | % 14
  aes4 aes4 aes2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 129 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default aes2--\ff aes2-- | % 25
  aes4 aes4 aes2-- | % 26
  g2-- g4 g4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  ees1--\> \breathe | % 29
  aes2-- aes4 aes4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \mixolydian \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g16-.\mp e16-. g8-. f4-. a2 | % 9
  g2 e8-. g8-. f4-. | % 10
  f2 a8-. g8-. bes4-. | % 11
  bes16-. d'16-. e'8-. c'4-. e'2 \breathe | % 12
  e4-.\< e4-. f2 | % 13
  g4-. a4-. c'4. d'8-. | % 14
  c'8-. e'4-. d'8-. bes2 | % 15
  bes4-.\! g4-. a2 \breathe | % 16
  \break
  \mark \default g16-.\mf e16-. g8-. f4-. a2 | % 17
  g2 e8-. g8-. f4-. | % 18
  f2 a8-. g8-. bes4-. | % 19
  bes16-. d'16-. e'8-. c'4-. e'2 \breathe | % 20
  e4-.\< e4-. f2 | % 21
  g4-. a4-. c'4. d'8-. | % 22
  c'8-. e'4-. d'8-. bes2 | % 23
  bes4-.\! g4-. a2 \breathe | % 24
  \break
  \mark \default g,16-.\f e,16-. g,8-. f,4-. a,2 | % 25
  g,2 e,8-. g,8-. f,4-. | % 26
  f,2 a,8-. g,8-. bes,4-. | % 27
  bes,16-. d16-. e8-. c4-. e2 \breathe | % 28
  e4-.\> c8-. d16-. e16-. d2 | % 29
  c2 bes,4. d8-. | % 30
  d4-.^\markup { \italic "rit." } f8-. d16-. e16-. c2 | % 31
  c1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key d \minor \tempo "Alla marcia" 4 = 106 \mark \default R1*2/4 | % 1
  R1*2/4 | % 2
  R1*2/4 | % 3
  R1*2/4 | % 4
  R1*2/4 | % 5
  R1*2/4 | % 6
  R1*2/4 | % 7
  R1*2/4 | % 8
  \break
  \mark \default f4\f f4 | % 9
  f4 f4 | % 10
  bes4 bes4 | % 11
  e4 e4 | % 12
  f4\< f4 | % 13
  g4 g4 | % 14
  a4 a4 | % 15
  e4\! e4 \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default f4 f4 | % 17
  e4 e4 | % 18
  a4 a4 | % 19
  g4 g4 | % 20
  f4\< f4 | % 21
  a4 a4 | % 22
  g4 bes4 | % 23
  e4\! e4 | % 24
  \break
  \mark \default e4\ff e4 \breathe | % 25
  a4 a4 | % 26
  f4 f4 | % 27
  bes4 bes4 | % 28
  f4\> f4 | % 29
  e4 g4 | % 30
  a4^\markup { \italic "rit." } a4 | % 31
  a4\!\mp a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Vivace" 4 = 108 \mark \default e4--\mf e2-- e4-- | % 1
  e4-- e2-- e4-- | % 2
  d4-- d2-- d4-- | % 3
  d4-- d2-- d4-- | % 4
  c4-- c2-- \breathe c4-- | % 5
  b,4-- b,2-- b,4-- | % 6
  b,4-- b,2-- b,4-- | % 7
  c4-- c2-- c4-- | % 8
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
  \key a \minor \mark \default e2-- e2-- | % 17
  g4 g4 g2-- | % 18
  e2-- g4 e4 | % 19
  g4 g4 g4 g4 | % 20
  f1--\< \breathe | % 21
  e4 e4 e4 e4 | % 22
  a4 a4 a2-- | % 23
  gis2--\! gis4 gis4 | % 24
  \break
  \mark \default e4\f e4 e4 e4 | % 25
  e4 e4 e2-- \breathe | % 26
  f2-- f4 a4 | % 27
  g4 g4 g4 g4 | % 28
  a1--\> | % 29
  a2-- a4 a4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- \breathe | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \dorian \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c2.--\mp | % 9
  d2.-- | % 10
  b,2.-- | % 11
  c2.-- \breathe | % 12
  c2.--\< | % 13
  d2.-- | % 14
  d2.-- | % 15
  d2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default e4\mf e4 e8 g8 | % 17
  a2. | % 18
  g8 a4 g4 fis8 | % 19
  e4 g8 e16 e16 e4 \breathe | % 20
  e4\< fis8. g16 a4 | % 21
  b4 a4. g8 | % 22
  a4 b8 d'8 e'4 | % 23
  d'4\! \tuplet 3/2 { b8 g8 b8 } c'4 \breathe | % 24
  \break
  \mark \default c2\f d4 | % 25
  d4 e4 d4 | % 26
  d4 e4 d4 | % 27
  e4 g2 \breathe | % 28
  a4\> c'2 | % 29
  b4 b4 g4 | % 30
  g4^\markup { \italic "rit." } a2 | % 31
  a2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Allegro" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default fis4-.\mp e4-. cis4. b,8-. | % 9
  b,2 cis4. e8-. | % 10
  e8-. fis16-. gis16-. fis4-. e2 \breathe | % 11
  eis4-. d4-. \tuplet 3/2 { b,8-. a,8-. cis8-. } eis4-. | % 12
  cis2\< a,8-. gis,8-. a,4-. | % 13
  b,2 \tuplet 3/2 { a,4-. gis,8-. } fis,4-. \breathe | % 14
  gis,4-. b,4-. cis4-. b,4-. | % 15
  cis4.\! d8-. eis2 | % 16
  \break
  \mark \default fis4-.\mf e4-. cis4. b,8-. \breathe | % 17
  b,2 cis4. e8-. | % 18
  e8-. fis16-. gis16-. fis4-. e2 | % 19
  eis4-. d4-. \tuplet 3/2 { b,8-. a,8-. cis8-. } eis4-. \breathe | % 20
  cis2\< a,8-. gis,8-. a,4-. | % 21
  b,2 \tuplet 3/2 { a,4-. gis,8-. } fis,4-. | % 22
  gis,4-. b,4-. cis4-. b,4-. \breathe | % 23
  cis4.\! d8-. eis2 | % 24
  \break
  \mark \default fis4-.\f e4-. cis4. b,8-. | % 25
  b,2 cis4. e8-. \breathe | % 26
  e8-. fis16-. gis16-. fis4-. e2 | % 27
  eis4-. d4-. \tuplet 3/2 { b,8-. a,8-. cis8-. } eis4-. | % 28
  fis16-.\> gis16-. b8-. cis'4-. b2 \breathe | % 29
  b8-. cis'16-. d'16-. b4-. a2 | % 30
  gis4-.^\markup { \italic "rit." } fis4-. gis4. fis8-. | % 31
  fis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \minor \tempo "Tempo di valse" 4 = 108 \mark \default r4 aes4-.\mp aes4-. | % 1
  r4 aes4-. aes4-. | % 2
  r4 g4-. g4-. | % 3
  r4 g4-. g4-. | % 4
  r4 aes4-. aes4-. | % 5
  r4 aes4-. aes4-. | % 6
  r4 g4-. g4-. | % 7
  r4 aes4-. aes4-. | % 8
  \break
  \key aes \major \mark \default ees4\mf ees4 aes4 | % 9
  f4 f4 f4 | % 10
  f4 bes4 bes4 | % 11
  bes4 bes4 bes4 | % 12
  aes4\< aes4 aes4 \breathe | % 13
  f4 aes4 f4 | % 14
  ees4 ees4 ees4 | % 15
  ees4\! ees4 ees4 | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 116 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default e4 e4 e4 | % 25
  g4 g4 g4 | % 26
  ees4 ees4 aes4 | % 27
  aes4 aes4 aes4 | % 28
  f4\> aes4 aes4 | % 29
  f4 f4 f4 \breathe | % 30
  e4^\markup { \italic "rit." } e4 e4 | % 31
  aes4\!\mp aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Driving rock" 4 = 120 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default aes2--\mp f2-- | % 9
  f1-- | % 10
  g2-- ees4 g4 | % 11
  aes4 aes4 aes2-- | % 12
  bes1--\< \breathe | % 13
  ees2-- g4 ees4 | % 14
  ees4 ees4 g2-- | % 15
  aes2--\! aes4 aes4 | % 16
  \break
  \mark \default f2--\f f2-- | % 17
  f1-- \breathe | % 18
  f2-- aes4 f4 | % 19
  aes4 aes4 f2-- | % 20
  f1--\< | % 21
  bes2-- g4 g4 | % 22
  bes4 bes4 g2-- \breathe | % 23
  aes2--\! aes4 aes4 | % 24
  \break
  \mark \default g2--\ff g2-- | % 25
  bes1-- | % 26
  bes2-- bes4 bes4 | % 27
  f4 f4 aes2-- \breathe | % 28
  bes1--\> | % 29
  g2-- ees4 ees4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \minor \tempo "Adagio" 4 = 50 \mark \default r4 e2--\pp | % 1
  r4 e2-- | % 2
  r4 e2-- | % 3
  r4 c2-- | % 4
  r4 c2-- | % 5
  r4 b,2-- | % 6
  r4 d2-- | % 7
  r4 c2-- | % 8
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
  \tempo "Più mosso" 4 = 54 \mark \default e4\mp e4 e4 | % 17
  g4 g4 g4 | % 18
  e4 e4 e4 \breathe | % 19
  g4 g4 g4 | % 20
  gis4\< gis4 gis4 | % 21
  gis4 gis4 gis4 \breathe | % 22
  a4 f4 f4 | % 23
  gis4\! gis4 gis4 | % 24
  \break
  \mark \default e4\p gis4 e4 \breathe | % 25
  a4 a4 a4 | % 26
  a4 a4 e4 | % 27
  e4 e4 gis4 \breathe | % 28
  a4\> a4 f4 | % 29
  g4 g4 g4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis4 \breathe | % 31
  e4\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Moderato" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default a2.--\mp | % 9
  bes2.-- | % 10
  bes2.-- | % 11
  a2.-- \breathe | % 12
  a2.--\< | % 13
  bes2.-- | % 14
  bes2.-- | % 15
  a2.--\! \breathe | % 16
  \break
  \mark \default d8\mf bes,4 a,4 c8 | % 17
  d2. | % 18
  \tuplet 3/2 { d4 e8 } d4 bes,4 | % 19
  a,4 \tuplet 3/2 { bes,8 a,8 bes,8 } g,4 \breathe | % 20
  f,4\< a,2 | % 21
  bes,4 d8 e4 d8 | % 22
  d8 f8 f4 e4 | % 23
  e4\! d8 bes,4 a,8 \breathe | % 24
  \break
  \mark \default a,4\f g,4 f,4 | % 25
  f,4 e,2 | % 26
  g,4 a,4 a,4 | % 27
  a,2 \breathe cis4 | % 28
  d2.\> | % 29
  d4 e2 | % 30
  e2^\markup { \italic "rit." } d4 \breathe | % 31
  d2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Short notes, bright sound: do not let the tempo drag.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \dorian \tempo "Allegretto" 4 = 116 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees4\mp ees4 ees4 ees4 | % 9
  f1-- | % 10
  bes2-- bes4 g4 | % 11
  ees4 ees4 ees2-- | % 12
  f2--\< \breathe f4 f4 | % 13
  f4 f4 f4 bes4 | % 14
  bes4 bes4 bes2-- | % 15
  ees2--\! ees4 ees4 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default f4\mf f4 f4 f4 \breathe | % 17
  ees1-- | % 18
  ees2-- ees4 ees4 | % 19
  aes4 aes4 aes2-- | % 20
  bes2--\< bes4 g4 | % 21
  f2-- f4 f4 \breathe | % 22
  bes4 bes4 bes2-- | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default ees4\f ees4 ees4 ees4 | % 25
  ees1-- | % 26
  f2-- f4 f4 \breathe | % 27
  ees4 ees4 ees2-- | % 28
  f2--\> f4 bes4 | % 29
  g4 g4 g4 bes4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \minor \tempo "Allegro" 4 = 84 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default g8-.\mp g4-. e8-. c2 | % 9
  c4-. c8-. d4-. c8-. b,4-. | % 10
  a,2. b,4-. | % 11
  b,4-. c4-. e8-. fis8-. a4-. \breathe | % 12
  e2\< \tuplet 3/2 { fis4-. e8-. } e4-. | % 13
  e8-. fis4-. g8-. e2 | % 14
  e4-. fis4-. g4. fis8-. | % 15
  fis2\! \breathe \tuplet 3/2 { g4-. a8-. } g4-. | % 16
  \break
  \mark \default g8-.\mf g4-. e8-. c2 | % 17
  c4-. c8-. d4-. c8-. b,4-. | % 18
  a,2. \breathe b,4-. | % 19
  b,4-. c4-. e8-. fis8-. a4-. | % 20
  e2\< \tuplet 3/2 { fis4-. e8-. } e4-. | % 21
  e8-. fis4-. g8-. e2 \breathe | % 22
  e4-. fis4-. g4. fis8-. | % 23
  fis2\! \tuplet 3/2 { g4-. a8-. } g4-. | % 24
  \break
  \mark \default g8-.\f g4-. e8-. c2 | % 25
  c4-. c8-. d4-. c8-. b,4-. \breathe | % 26
  a,2. b,4-. | % 27
  b,4-. c4-. e8-. fis8-. a4-. | % 28
  b2\> c'4. b8-. | % 29
  c'4. d'8-. e'4-. d'4-. \breathe | % 30
  dis'8-.^\markup { \italic "rit." } c'16-. b16-. a4-. fis2 | % 31
  e1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 100 \mark \default r4 d4-.\mf r4 d4-. | % 1
  d4.-- d8-. r2 | % 2
  r4 d4-. r4 d4-. | % 3
  d4.-- d8-. r2 | % 4
  r4 d4-. r4 d4-. | % 5
  d4.-- d8-. r2 | % 6
  r4 c4-. r4 c4-. | % 7
  bes,4.-- bes,8-. r2 | % 8
  \break
  \mark \default g4\mp g4 g4 g4 | % 9
  g1-- | % 10
  f2-- f4 f4 | % 11
  f4 f4 f2-- \breathe | % 12
  g2--\< g4 g4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 g2-- | % 15
  fis2--\! fis4 fis4 | % 16
  \break
  \tempo "Più mosso" 4 = 108 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default g4\mf g4 g4 g4 | % 25
  g4 g4 g2-- | % 26
  fis2-- fis4 fis4 | % 27
  fis4 fis4 fis4 fis4 | % 28
  g2--\> \breathe bes4 bes4 | % 29
  a4 a4 f4 f4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \dorian \tempo "Waltz" 4 = 104 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default a4\mf a4 a4 | % 9
  g4 g4 g4 | % 10
  g4 g4 g4 | % 11
  g4 g4 g4 | % 12
  g4\< ees4 g4 | % 13
  bes4 g4 g4 \breathe | % 14
  g4 g4 g4 | % 15
  bes4\! bes4 bes4 | % 16
  \break
  \mark \default ees4\f ees4 g4 | % 17
  a4 a4 a4 | % 18
  g4 g4 bes4 | % 19
  g4 g4 g4 \breathe | % 20
  bes4\< bes4 g4 | % 21
  ees4 ees4 ees4 | % 22
  f4 f4 a4 | % 23
  bes4\! bes4 bes4 | % 24
  \break
  \mark \default g4\mf g4 g4 | % 25
  g4 g4 g4 \breathe | % 26
  g4 ees4 g4 | % 27
  a4 a4 a4 | % 28
  f4\> f4 f4 | % 29
  a4 f4 f4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes4 | % 31
  g4\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \mixolydian \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 g4-.\mp r4 g4-. | % 9
  r4 aes4-. r4 aes4-. | % 10
  r4 aes4-. r4 aes4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 aes4-.\! r4 aes4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default bes,2\mf aes,4. g,8 | % 17
  aes,4 aes,8 f,16 f,16 f,2 | % 18
  aes,8 g,4 aes,4 bes,4 g,8 \breathe | % 19
  g,4 f,4 f,2 | % 20
  g,4\< f,4 f,4 \tuplet 3/2 { f,8 g,8 aes,8 } | % 21
  aes,2 f,8 f,8 g,4 \breathe | % 22
  aes,4. bes,8 c4 ees4 | % 23
  f8\! aes8 g8 ees8 des2 | % 24
  \break
  \mark \default g1\f \breathe | % 25
  aes2 f2 | % 26
  aes1 | % 27
  g2 aes2 \breathe | % 28
  g4\> aes4 aes4 g4 | % 29
  f4 g4 f4 g4 | % 30
  aes2^\markup { \italic "rit." } c'4 ees'4 \breathe | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Allegretto" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default g8-.\mp g4-. f4-. ees4-. d8-. | % 9
  \tuplet 3/2 { d4-. f8-. } g4-. aes2 | % 10
  aes4-. \tuplet 3/2 { g4-. aes8-. } g4-. aes4-. | % 11
  g4-. f2. \breathe | % 12
  g,4.\< f,8-. aes,4-. f,4-. | % 13
  f,4-. g,4-. f,8-. g,16-. aes,16-. bes,4-. | % 14
  c8-. d4-. bes,8-. d2 | % 15
  d4-.\! ees4-. g4. g8-. \breathe | % 16
  \break
  \mark \default g8-.\mf g4-. f4-. ees4-. d8-. | % 17
  \tuplet 3/2 { d4-. f8-. } g4-. aes2 | % 18
  aes4-. \tuplet 3/2 { g4-. aes8-. } g4-. aes4-. | % 19
  g4-. f2. \breathe | % 20
  g,4.\< f,8-. aes,4-. f,4-. | % 21
  f,4-. g,4-. f,8-. g,16-. aes,16-. bes,4-. | % 22
  c8-. d4-. bes,8-. d2 | % 23
  d4-.\! ees4-. g4. g8-. \breathe | % 24
  \break
  \mark \default g8-.\f g4-. f4-. ees4-. d8-. | % 25
  \tuplet 3/2 { d4-. f8-. } g4-. aes2 | % 26
  aes4-. \tuplet 3/2 { g4-. aes8-. } g4-. aes4-. | % 27
  g4-. f2. \breathe | % 28
  \tuplet 3/2 { ees4-.\> d8-. } bes,4-. d2 | % 29
  c4. d8-. f4-. ees4-. | % 30
  d2^\markup { \italic "rit." } d2 | % 31
  c1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key des \major \mark \default ees2--\mp ees2-- | % 9
  f4 f4 f2-- | % 10
  ees2-- ges4 ges4 \breathe | % 11
  ees4 ees4 ees4 ees4 | % 12
  f1--\< | % 13
  ges2-- bes4 bes4 \breathe | % 14
  ges4 bes4 bes2-- | % 15
  f2--\! f4 f4 | % 16
  \break
  \key bes \minor \tempo "Più mosso" 4 = 82 \mark \default f2--\f f2-- \breathe | % 17
  f4 f4 f2-- | % 18
  f2-- a4 a4 | % 19
  f4 f4 f4 f4 | % 20
  ges1--\< \breathe | % 21
  f4 f4 f4 f4 | % 22
  ees4 ges4 ges2-- | % 23
  a2--\! a4 a4 | % 24
  \break
  \mark \default a4\mf a4 a4 a4 \breathe | % 25
  bes4 bes4 bes2-- | % 26
  bes2-- bes4 bes4 | % 27
  a4 a4 a4 a4 | % 28
  bes1--\> \breathe | % 29
  aes2-- aes4 aes4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Allegro moderato" 4 = 112 \mark \default c4--\mf c2-- c4-- | % 1
  c4-- c2-- c4-- | % 2
  c4-- c2-- c4-- | % 3
  bes,4-- bes,2-- bes,4-- | % 4
  aes,4-- aes,2-- \breathe aes,4-- | % 5
  aes,4-- aes,2-- aes,4-- | % 6
  bes,4-- bes,2-- bes,4-- | % 7
  aes,4-- aes,2-- aes,4-- | % 8
  \break
  \key aes \major \mark \default ees2--\mp ees2-- \breathe | % 9
  ees4 ees4 ees2-- | % 10
  g2-- bes4 bes4 | % 11
  g4 g4 g4 bes4 | % 12
  aes1--\< | % 13
  f2-- \breathe aes4 aes4 | % 14
  aes4 f4 f2-- | % 15
  ees2--\! ees4 ees4 | % 16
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
  aes4 aes4 aes2-- | % 26
  e2-- e4 e4 | % 27
  g4 g4 g4 g4 | % 28
  f1--\> \breathe | % 29
  g2-- bes4 bes4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes2-- | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key cis \minor \tempo "Allegretto" 4. = 40 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \mark \default e4\mp e4 e4 gis4 gis4 gis4 | % 9
  gis4 gis4 gis4 e4 e4 e4 \breathe | % 10
  a4 a4 a4 fis4 fis4 fis4 | % 11
  fis4 fis4 fis4 a4 a4 a4 \breathe | % 12
  e4\< e4 e4 gis4 gis4 e4 | % 13
  fis4 fis4 fis4 a4 a4 fis4 \breathe | % 14
  fis4 fis4 fis4 fis4 fis4 a4 | % 15
  dis4\! dis4 dis4 dis4 dis4 dis4 \breathe | % 16
  \break
  \tempo "Più mosso" 4. = 43 \mark \default e4\f e4 e4 gis4 gis4 e4 | % 17
  gis4 gis4 gis4 e4 e4 e4 \breathe | % 18
  gis4 gis4 gis4 e4 e4 e4 | % 19
  e4 e4 e4 gis4 gis4 gis4 \breathe | % 20
  fis4\< fis4 fis4 dis4 dis4 fis4 | % 21
  gis4 gis4 gis4 fis4 fis4 fis4 \breathe | % 22
  e4 e4 e4 e4 e4 e4 | % 23
  dis4\! dis4 dis4 dis4 dis4 dis4 \breathe | % 24
  \break
  \mark \default dis4\mf dis4 dis4 fis4 fis4 gis4 | % 25
  fis4 fis4 fis4 dis4 dis4 dis4 \breathe | % 26
  e4 e4 e4 gis4 gis4 e4 | % 27
  gis4 gis4 gis4 e4 e4 e4 \breathe | % 28
  e4\> e4 e4 e4 e4 e4 | % 29
  dis4 dis4 dis4 dis4 dis4 fis4 \breathe | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 fis4 fis4 fis4 | % 31
  e4\!\mp e4 e4 e4 e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \dorian \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 g4-.\mp r4 g4-. | % 9
  r4 fis4-. r4 fis4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 fis4-. r4 fis4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \mark \default \tuplet 3/2 { e,4\mf e,8 } e,4 fis,2 | % 17
  fis,4 g,4 a,8 fis,16 e,16 fis,4 | % 18
  g,4 b,8 a,8 g,4 fis,4 \breathe | % 19
  fis,4. g,8 b,2 | % 20
  b,4\< d4 e8 d8 cis4 | % 21
  cis4 \tuplet 3/2 { cis4 e8 } d4 fis4 \breathe | % 22
  fis4 d8 b,16 a,16 b,2 | % 23
  a,2\! \tuplet 3/2 { g,4 g,8 } a,4 | % 24
  \break
  \mark \default b,2\f a,2 \breathe | % 25
  a,2 b,4 cis4 | % 26
  d2 e2 | % 27
  d4 e4 fis4 g4 \breathe | % 28
  g4\> e4 e2 | % 29
  e1 | % 30
  fis1^\markup { \italic "rit." } \breathe | % 31
  e1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \mixolydian \tempo "Moderato waltz" 4 = 132 \mark \default r4 e4-.\mp e4-. | % 1
  r4 e4-. e4-. | % 2
  r4 a4-. a4-. | % 3
  r4 a4-. a4-. | % 4
  r4 b4-. b4-. | % 5
  r4 b4-. b4-. | % 6
  r4 b4-. b4-. | % 7
  r4 gis4-. gis4-. | % 8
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
  \tempo "Più mosso" 4 = 142 \mark \default gis4\f gis4 gis4 | % 17
  e4 e4 e4 | % 18
  fis4 fis4 fis4 | % 19
  gis4 gis4 gis4 | % 20
  a4\< a4 a4 | % 21
  a4 a4 a4 | % 22
  a4 a4 a4 | % 23
  fis4\! fis4 fis4 \breathe | % 24
  \break
  \mark \default e4\mf a4 a4 | % 25
  a4 a4 a4 | % 26
  fis4 fis4 fis4 | % 27
  e4 e4 e4 | % 28
  e4\> a4 a4 | % 29
  fis4 fis4 fis4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 | % 31
  gis4\!\mp gis4 gis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Allegretto" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees4-.\mp ees8.-. des16-. f2 | % 9
  \tuplet 3/2 { ges8-. aes8-. ges8-. } f4-. aes2 | % 10
  aes2 ges4-. ees4-. | % 11
  d4. ces8-. bes,4-. ges,4-. \breathe | % 12
  ges,8-.\< f,16-. aes,16-. bes,4-. ges,2 | % 13
  ges,2 bes,4. ces8-. | % 14
  \tuplet 3/2 { ces4-. bes,8-. } des4-. ces2 | % 15
  d2\! \tuplet 3/2 { ces4-. bes,8-. } d4-. \breathe | % 16
  \break
  \mark \default ees4-.\mf ees8.-. des16-. f2 | % 17
  \tuplet 3/2 { ges8-. aes8-. ges8-. } f4-. aes2 | % 18
  aes2 ges4-. ees4-. | % 19
  d4. ces8-. bes,4-. ges,4-. \breathe | % 20
  ges,8-.\< f,16-. aes,16-. bes,4-. ges,2 | % 21
  ges,2 bes,4. ces8-. | % 22
  \tuplet 3/2 { ces4-. bes,8-. } des4-. ces2 | % 23
  d2\! \tuplet 3/2 { ces4-. bes,8-. } d4-. \breathe | % 24
  \break
  \mark \default ees4-.\f ees8.-. des16-. f2 | % 25
  \tuplet 3/2 { ges8-. aes8-. ges8-. } f4-. aes2 | % 26
  aes2 ges4-. ees4-. | % 27
  d4. ces8-. bes,4-. ges,4-. \breathe | % 28
  ges,4-.\> aes,8.-. ges,16-. bes,2 | % 29
  ces4-. bes,4-. ces4-. bes,8-. des8-. | % 30
  d2^\markup { \italic "rit." } f4. ees8-. | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \minor \tempo "Maestoso" 2 = 50 \mark \default d2\f d4 d4 | % 1
  cis4 cis4 cis2 | % 2
  e2 e4 e4 | % 3
  g4 g4 g2 \breathe | % 4
  g2 g2 | % 5
  fis4 fis4 fis2 | % 6
  e2 e4 e4 | % 7
  d1 \breathe | % 8
  \break
  \mark \default g2--\mp g2-- | % 9
  a1-- | % 10
  fis2-- fis4 fis4 | % 11
  fis4 fis4 fis2-- \breathe | % 12
  g1--\< | % 13
  ais2-- ais4 ais4 | % 14
  fis4 fis4 fis2-- | % 15
  ais2--\! ais4 ais4 | % 16
  \break
  \tempo "Più mosso" 2 = 54 \mark \default R1*2/2 | % 17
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
  fis2-- fis4 fis4 | % 27
  ais4 ais4 ais2-- | % 28
  g1--\> \breathe | % 29
  a2-- a4 a4 | % 30
  ais4^\markup { \italic "rit." } ais4 ais2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \mixolydian \tempo "Adagio" 4 = 60 \mark \default r4 cis2--\p cis4-- | % 1
  r4 cis2-- cis4-- | % 2
  r4 d2-- d4-- | % 3
  r4 d2-- d4-- | % 4
  r4 cis2-- cis4-- | % 5
  r4 cis2-- cis4-- | % 6
  r4 b,2-- b,4-- | % 7
  r4 cis2-- cis4-- | % 8
  \break
  \mark \default a2--\mp a2-- | % 9
  e1-- \breathe | % 10
  fis2-- fis4 fis4 | % 11
  e4 e4 e2-- | % 12
  e1--\< \breathe | % 13
  g2-- g4 g4 | % 14
  a4 a4 a2-- | % 15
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
  fis2-- \breathe fis4 fis4 | % 27
  fis4 fis4 fis4 fis4 | % 28
  a1--\> \breathe | % 29
  fis2-- fis4 fis4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  e2--\!\mp \breathe e4 e4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key g \minor \tempo "Moderato" 4 = 58 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default bes1~--\mp bes4 | % 9
  c'1~-- c'4 \breathe | % 10
  a1~-- a4 | % 11
  bes1~-- bes4 \breathe | % 12
  g1~--\< g4 | % 13
  g1~-- g4 \breathe | % 14
  fis1~-- fis4 | % 15
  fis1~--\! fis4 \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default bes,2\mf c4 a,8 f,8 g,4 | % 17
  g,4 f,4 f,4 g,8 bes,8 c4 \breathe | % 18
  c4 bes,4 c4 bes,4 a,4 | % 19
  bes,8 bes,8 a,4 f,4 g,2 \breathe | % 20
  g,2\< f,4 f,2 | % 21
  g,4. a,8 bes,4 c4 d4 \breathe | % 22
  d2 ees4 g4 fis4 | % 23
  fis2\! ees4 ees4 g4 \breathe | % 24
  \break
  \mark \default bes,2\f g,2. | % 25
  g,4 a,4 bes,4 a,2 \breathe | % 26
  a,2 bes,2. | % 27
  bes,4 g,4 g,4 a,4 f,4 \breathe | % 28
  g,4\> f,4 a,4 bes,2 | % 29
  c2 ees4 f2 \breathe | % 30
  fis2.^\markup { \italic "rit." } g2 | % 31
  g1~\!\mp g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Moderato" 4 = 94 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default cis8-.\mp b,8-. a,4-. fis,2 | % 9
  fis,8-. gis,8-. a,16-. cis16-. d16-. e16-. d2 | % 10
  d2 e2 | % 11
  \tuplet 3/2 { eis8-. gis8-. eis8-. } gis4-. fis2 \breathe | % 12
  a,4-.\< a,8-. gis,8-. a,4-. b,4-. | % 13
  \tuplet 3/2 { a,8-. a,8-. b,8-. } d4-. cis2 | % 14
  d2. cis4-. | % 15
  cis4.\! eis8-. d2 \breathe | % 16
  \break
  \mark \default cis8-.\mf b,8-. a,4-. fis,2 | % 17
  fis,8-. gis,8-. a,16-. cis16-. d16-. e16-. d2 | % 18
  d2 e2 | % 19
  \tuplet 3/2 { eis8-. gis8-. eis8-. } gis4-. fis2 \breathe | % 20
  a,4-.\< a,8-. gis,8-. a,4-. b,4-. | % 21
  \tuplet 3/2 { a,8-. a,8-. b,8-. } d4-. cis2 | % 22
  d2. cis4-. | % 23
  cis4.\! eis8-. d2 \breathe | % 24
  \break
  \mark \default cis8-.\f b,8-. a,4-. fis,2 | % 25
  fis,8-. gis,8-. a,16-. cis16-. d16-. e16-. d2 | % 26
  d2 e2 | % 27
  \tuplet 3/2 { eis8-. gis8-. eis8-. } gis4-. fis2 \breathe | % 28
  fis2\> \tuplet 3/2 { e4-. fis8-. } e4-. | % 29
  d2. fis4-. | % 30
  gis8.-.^\markup { \italic "rit." } a16-. gis4-. fis2 | % 31
  fis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \dorian \tempo "Adagio" 4 = 52 \mark \default r4 d2--\pp | % 1
  r4 e2-- | % 2
  r4 e2-- | % 3
  r4 cis2-- | % 4
  r4 d2-- | % 5
  r4 cis2-- | % 6
  r4 cis2-- | % 7
  r4 d2-- | % 8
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
  \tempo "Più mosso" 4 = 56 \mark \default fis4\mp fis4 fis4 | % 17
  gis4 gis4 gis4 | % 18
  fis4 fis4 fis4 \breathe | % 19
  e4 e4 e4 | % 20
  a4\< a4 fis4 | % 21
  fis4 fis4 fis4 \breathe | % 22
  e4 e4 gis4 | % 23
  a4\! a4 a4 | % 24
  \break
  \mark \default e4\p e4 e4 \breathe | % 25
  fis4 fis4 fis4 | % 26
  a4 a4 a4 | % 27
  gis4 gis4 gis4 \breathe | % 28
  e4\> e4 e4 | % 29
  gis4 gis4 gis4 | % 30
  a4^\markup { \italic "rit." } a4 a4 \breathe | % 31
  fis4\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \minor \tempo "Tempo di valse" 4 = 120 \mark \default r4 aes4-.\mp aes4-. | % 1
  r4 aes4-. aes4-. | % 2
  r4 bes4-. bes4-. | % 3
  r4 bes4-. bes4-. | % 4
  r4 aes4-. aes4-. | % 5
  r4 aes4-. aes4-. | % 6
  r4 bes4-. bes4-. | % 7
  r4 aes4-. aes4-. | % 8
  \break
  \key aes \major \mark \default ees4\mf ees4 ees4 | % 9
  ees4 ees4 ees4 | % 10
  f4 f4 bes4 | % 11
  bes4 g4 bes4 | % 12
  aes4\< aes4 aes4 | % 13
  f4 f4 aes4 \breathe | % 14
  aes4 f4 f4 | % 15
  ees4\! ees4 ees4 | % 16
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
  \mark \default e4 e4 e4 | % 25
  g4 e4 g4 | % 26
  f4 f4 f4 | % 27
  aes4 f4 aes4 | % 28
  f4\> aes4 aes4 | % 29
  g4 g4 bes4 \breathe | % 30
  bes4^\markup { \italic "rit." } bes4 bes4 | % 31
  aes4\!\mp aes4 aes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Allegretto" 4 = 88 \mark \default r4 e4-.\mf r4 e4-. | % 1
  r4 e4-. r4 e4-. | % 2
  r4 fis4-. r4 fis4-. | % 3
  r4 gis4-. r4 gis4-. | % 4
  r4 fis4-. r4 fis4-. | % 5
  r4 e4-. r4 e4-. | % 6
  r4 dis4-. r4 dis4-. | % 7
  r4 e4-. r4 e4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 88 \mark \default e4\mp e4 gis4 | % 9
  gis4 gis4 dis4 | % 10
  dis4 dis4 fis4 | % 11
  e4 gis4 gis4 | % 12
  fis4\< fis4 gis4 \breathe | % 13
  e4 e4 e4 | % 14
  gis4 e4 e4 | % 15
  dis4\! dis4 dis4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 95 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default e2--\f e2-- | % 25
  dis4 dis4 dis2-- | % 26
  dis2-- dis4 dis4 | % 27
  e4 e4 e4 e4 \breathe | % 28
  fis1--\> | % 29
  dis2-- fis4 fis4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \mixolydian \tempo "Andante" 4 = 76 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c2.--\mp | % 9
  des2.-- | % 10
  des2.-- | % 11
  c2.-- \breathe | % 12
  c2.--\< | % 13
  des2.-- | % 14
  des2.-- | % 15
  bes,2.--\! \breathe | % 16
  \break
  \mark \default aes16\mf f16 ges16 aes16 aes4 ges4 | % 17
  ges4. bes8 ges4 | % 18
  \tuplet 3/2 { f4 ges8 } aes4 c'4 | % 19
  c'4. bes8 ges4 \breathe | % 20
  aes4\< f8 f16 f16 f4 | % 21
  ges4 aes4. f8 | % 22
  f4 aes8 ges4 aes8 | % 23
  bes8\! c'16 bes16 des'4 c'4 \breathe | % 24
  \break
  \mark \default aes,2\f bes,4 | % 25
  bes,4 c4 bes,4 | % 26
  aes,2 bes,4 | % 27
  c2 des4 \breathe | % 28
  c2\> des4 | % 29
  des4 f4 aes4 | % 30
  bes2.^\markup { \italic "rit." } | % 31
  aes2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key d \phrygian \tempo "Moderato" 4 = 72 \mark \default r4 a2--\p a2-- | % 1
  r4 a2-- a2-- | % 2
  r4 g2-- g2-- | % 3
  r4 g2-- g2-- | % 4
  r4 a2-- a2-- | % 5
  r4 a2-- a2-- | % 6
  r4 a2-- a2-- | % 7
  r4 a2-- a2-- | % 8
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
  \tempo "Più mosso" 4 = 77 \mark \default f4\f f4 f4 f4 f4 | % 17
  a4 a4 f4 f4 f4 | % 18
  e4 e4 e4 g4 g4 \breathe | % 19
  f4 f4 a4 a4 a4 | % 20
  g4\< g4 g4 bes4 bes4 | % 21
  a4 a4 a4 a4 a4 \breathe | % 22
  g4 g4 g4 bes4 bes4 | % 23
  f4\! f4 f4 f4 f4 | % 24
  \break
  \mark \default ees4\mf ees4 ees4 ees4 ees4 \breathe | % 25
  g4 g4 bes4 bes4 bes4 | % 26
  f4 f4 f4 f4 f4 | % 27
  a4 a4 f4 f4 f4 \breathe | % 28
  f4\> f4 f4 f4 f4 | % 29
  e4 e4 e4 g4 g4 | % 30
  f4^\markup { \italic "rit." } f4 f4 f4 f4 \breathe | % 31
  f4\!\mp f4 f4 f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key gis \minor \tempo "Moderato" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default gis2\mp fis8-. e8-. fis4-. | % 9
  gis4-. ais8-. gis4-. ais4. | % 10
  gis4-. fis2. | % 11
  fisis4. gis8-. fisis4-. gis4-. \breathe | % 12
  b,8.-.\< cis16-. ais,4-. b,2 | % 13
  b,2. cis4-. | % 14
  \tuplet 3/2 { cis4-. b,8-. } ais,4-. cis2 | % 15
  dis4-.\! b,4-. b,8-. cis16-. e16-. fisis4-. \breathe | % 16
  \break
  \mark \default gis2\mf fis8-. e8-. fis4-. | % 17
  gis4-. ais8-. gis4-. ais4. | % 18
  gis4-. fis2. | % 19
  fisis4. gis8-. fisis4-. gis4-. \breathe | % 20
  b,8.-.\< cis16-. ais,4-. b,2 | % 21
  b,2. cis4-. | % 22
  \tuplet 3/2 { cis4-. b,8-. } ais,4-. cis2 | % 23
  dis4-.\! b,4-. b,8-. cis16-. e16-. fisis4-. \breathe | % 24
  \break
  \mark \default gis2\f fis8-. e8-. fis4-. | % 25
  gis4-. ais8-. gis4-. ais4. | % 26
  gis4-. fis2. | % 27
  fisis4. gis8-. fisis4-. gis4-. \breathe | % 28
  gis4-.\> gis4-. \tuplet 3/2 { e8-. dis8-. e8-. } gis4-. | % 29
  gis4-. e4-. fis16-. gis16-. fis8-. gis4-. | % 30
  ais2.^\markup { \italic "rit." } gis4-. | % 31
  gis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \dorian \tempo "Rock" 4 = 118 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes4\mp bes4 bes4 g4 | % 9
  g1-- | % 10
  a2-- a4 a4 | % 11
  bes4 bes4 bes2-- | % 12
  ees2--\< \breathe ees4 ees4 | % 13
  f4 f4 f4 f4 | % 14
  g4 g4 g2-- | % 15
  bes2--\! bes4 bes4 | % 16
  \break
  \tempo "Più mosso" 4 = 127 \mark \default ees4\f ees4 ees4 ees4 \breathe | % 17
  g1-- | % 18
  g2-- g4 g4 | % 19
  bes4 bes4 g2-- | % 20
  g2--\< g4 ees4 | % 21
  g2-- g4 g4 \breathe | % 22
  f4 f4 f2-- | % 23
  bes2--\! bes4 bes4 | % 24
  \break
  \mark \default a4\ff a4 a4 a4 | % 25
  f1-- | % 26
  ees2-- ees4 ees4 \breathe | % 27
  g4 g4 bes2-- | % 28
  f2--\> f4 f4 | % 29
  a4 a4 a4 a4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key e \phrygian \tempo "Andante" 4. = 36 \mark \default r4 g2--\pp g2-- g4-- | % 1
  r4 g2-- g2-- g4-- | % 2
  r4 fis2-- fis2-- fis4-- | % 3
  r4 g2-- g2-- g4-- | % 4
  r4 g2-- g2-- g4-- | % 5
  r4 f2-- f2-- f4-- | % 6
  r4 g2-- g2-- g4-- | % 7
  r4 g2-- g2-- g4-- | % 8
  \break
  \mark \default g4\p g4 e4 e4 e4 e4 \breathe | % 9
  e4 e4 e4 e4 e4 a4 | % 10
  e4 e4 e4 e4 e4 e4 \breathe | % 11
  e4 e4 e4 e4 e4 e4 | % 12
  g4\< g4 e4 g4 g4 g4 \breathe | % 13
  a4 a4 f4 a4 a4 a4 | % 14
  a4 a4 a4 e4 e4 e4 \breathe | % 15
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
  \mark \default fis4 fis4 a4 fis4 fis4 fis4 | % 25
  g4 g4 g4 g4 g4 g4 \breathe | % 26
  g4 g4 e4 g4 g4 g4 | % 27
  e4 e4 e4 e4 e4 g4 \breathe | % 28
  e4\> e4 g4 g4 g4 g4 | % 29
  fis4 fis4 fis4 a4 a4 a4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g4 g4 g4 g4 | % 31
  g4\!\mp g4 g4 g4 g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes,4-.\mp r4 bes,4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 bes,4-. r4 bes,4-. | % 11
  r4 c4-. r4 c4-. | % 12
  r4 bes,4-.\< r4 bes,4-. | % 13
  r4 bes,4-. r4 bes,4-. | % 14
  r4 bes,4-. r4 bes,4-. | % 15
  r4 c4-.\! r4 c4-. | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default f8\mf ges4 aes8 f2 | % 17
  ees16 c16 bes,16 c16 bes,4 ges,2 | % 18
  ges,4 f,4 ges,16 aes,16 f,8 f,4 \breathe | % 19
  f,8 f,4 ges,8 f,2 | % 20
  f,4\< ges,4 f,4. f,8 | % 21
  ges,4. f,8 f,2 \breathe | % 22
  ges,8 bes,16 bes,16 ges,4 aes,2 | % 23
  a,8.\! c16 ees4 des2 | % 24
  \break
  \mark \default f2\f \breathe ees4 f4 | % 25
  ees4 ges4 ees2 | % 26
  des1 \breathe | % 27
  c2 des2 | % 28
  des4\> c4 ees2 | % 29
  ees1 \breathe | % 30
  f2^\markup { \italic "rit." } a2 | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \dorian \tempo "Allegro" 4 = 100 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default f4-.\mp des8-. c4-. bes,8-. g,4-. | % 9
  g,4-. bes,4-. des8-. des16-. c16-. des4-. | % 10
  c4-. des4-. ees2 | % 11
  ees8-. c8-. ees8-. f8-. g2 \breathe | % 12
  f2\< ees4-. des4-. | % 13
  ees4. des8-. ees2 | % 14
  ees4-. f4-. g2 | % 15
  g2.\! \breathe f4-. | % 16
  \break
  \mark \default f4-.\mf des8-. c4-. bes,8-. g,4-. | % 17
  g,4-. bes,4-. des8-. des16-. c16-. des4-. | % 18
  c4-. des4-. ees2 | % 19
  ees8-. c8-. ees8-. f8-. g2 \breathe | % 20
  f2\< ees4-. des4-. | % 21
  ees4. des8-. ees2 | % 22
  ees4-. f4-. g2 | % 23
  g2.\! \breathe f4-. | % 24
  \break
  \mark \default f4-.\f des8-. c4-. bes,8-. g,4-. | % 25
  g,4-. bes,4-. des8-. des16-. c16-. des4-. | % 26
  c4-. des4-. ees2 | % 27
  ees8-. c8-. ees8-. f8-. g2 \breathe | % 28
  f8-.\> f16-. aes16-. c'8-. des'16-. c'16-. des'2 | % 29
  ees'4. c'8-. aes4-. c'4-. | % 30
  c'8-.^\markup { \italic "rit." } ees'8-. c'8-. aes8-. bes2 | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "The dotted rhythms bounce: play the short note short and light.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key d \mixolydian \tempo "Allegretto" 4. = 66 \mark \default r8 fis8-.\mf fis8-. r8 fis8-. fis8-. | % 1
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 2
  r8 e8-. e8-. r8 e8-. e8-. | % 3
  r8 e8-. e8-. r8 e8-. e8-. | % 4
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 5
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 6
  r8 e8-. e8-. r8 e8-. e8-. | % 7
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 8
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
  \tempo "Più mosso" 4. = 71 \mark \default fis4\f a4 fis4 | % 17
  a4 a4 fis4 | % 18
  e4 e4 e4 | % 19
  fis4 fis4 a4 | % 20
  g4\< g4 g4 | % 21
  fis4 fis4 fis4 \breathe | % 22
  g4 g4 g4 | % 23
  e4\! e4 e4 | % 24
  \break
  \mark \default e4\mf g4 e4 | % 25
  g4 g4 e4 | % 26
  fis4 a4 fis4 | % 27
  a4 a4 fis4 \breathe | % 28
  g4\> g4 g4 | % 29
  e4 e4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e4 | % 31
  fis4\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Andante" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default ees4\mp ees4 ees4 ees4 | % 9
  ees1-- | % 10
  ees2-- \breathe ees4 g4 | % 11
  aes4 aes4 aes2-- | % 12
  g2--\< g4 bes4 \breathe | % 13
  aes4 aes4 aes4 f4 | % 14
  aes4 aes4 aes2-- | % 15
  aes2--\! \breathe aes4 aes4 | % 16
  \break
  \key f \minor \mark \default aes4\f aes4 aes4 f4 | % 17
  f1-- \breathe | % 18
  g2-- g4 e4 | % 19
  aes4 aes4 f2-- | % 20
  e2--\< \breathe e4 g4 | % 21
  f2-- f4 f4 | % 22
  f4 f4 f2-- \breathe | % 23
  e2--\! e4 e4 | % 24
  \break
  \mark \default g4\mf g4 g4 e4 | % 25
  e1-- \breathe | % 26
  aes2-- aes4 f4 | % 27
  f4 f4 aes2-- | % 28
  bes2--\> \breathe bes4 bes4 | % 29
  g4 g4 g4 bes4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes2-- \breathe | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \dorian \tempo "Bossa nova" 4 = 116 \mark \default r8 bes8-.\mf r8 bes8-. r8 bes8-. r8 bes8-. | % 1
  r8 bes8-. r8 bes8-. r4 bes4-. | % 2
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 3
  r8 a8-. r8 a8-. r4 a4-. | % 4
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 5
  r8 bes8-. r8 bes8-. r4 bes4-. | % 6
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 7
  r8 bes8-. r8 bes8-. r4 bes4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 116 \mark \default f4\mp f4 f4 | % 9
  bes4 bes4 bes4 | % 10
  e4 e4 e4 | % 11
  a4 a4 a4 | % 12
  g4\< g4 g4 | % 13
  a4 a4 a4 \breathe | % 14
  g4 g4 g4 | % 15
  f4\! f4 f4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 125 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default f4\f f4 f4 f4 | % 25
  a4 a4 a2-- | % 26
  g2-- g4 g4 | % 27
  bes4 bes4 bes4 g4 | % 28
  g2--\> g4 e4 \breathe | % 29
  e4 e4 e4 e4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key a \phrygian \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default c1~--\mp c4 | % 9
  d1~-- d4 | % 10
  d1~-- d4 \breathe | % 11
  e1~-- e4 | % 12
  e1~--\< e4 | % 13
  d1~-- d4 \breathe | % 14
  d1~-- d4 | % 15
  d1~--\! d4 | % 16
  \break
  \mark \default c4\mf e4 c4 d2 \breathe | % 17
  d4. d8 d4 c2 | % 18
  d4 c8 bes,8 c4 a,2 | % 19
  a,4 bes,4 c4 bes,4 a,4 \breathe | % 20
  a,2\< g,4 bes,2 | % 21
  bes,2 c2. | % 22
  d4 e4 f4 e8 f8 f4 \breathe | % 23
  f4\! e8 g4 f8 a2 | % 24
  \break
  \mark \default c2\f bes,4 a,4 bes,4 | % 25
  bes,2 \breathe d4 c4 e4 | % 26
  d2 bes,2. | % 27
  a,2. \breathe bes,2 | % 28
  a,2\> c2. | % 29
  bes,2. bes,2 \breathe | % 30
  bes,4^\markup { \italic "rit." } c4 d4 f4 a4 | % 31
  a1~\!\mp a4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Lento" 4 = 50 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key ees \major \mark \default g4\p g4 g4 bes4 | % 9
  f1-- \breathe | % 10
  f2-- f4 aes4 | % 11
  bes4 bes4 g2-- \breathe | % 12
  g2--\< g4 bes4 | % 13
  aes4 aes4 aes4 aes4 \breathe | % 14
  bes4 bes4 bes2-- | % 15
  g2--\! g4 g4 \breathe | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 54 \mark \default ees4\mp ees4 ees4 g4 | % 17
  f1-- | % 18
  g2-- \breathe g4 g4 | % 19
  g4 g4 g2-- | % 20
  aes2--\< aes4 aes4 \breathe | % 21
  f2-- g4 g4 | % 22
  ees4 ees4 ees2-- | % 23
  g2--\! \breathe g4 g4 | % 24
  \break
  \mark \default g4\p g4 g4 f4 | % 25
  ees1-- \breathe | % 26
  f2-- f4 g4 | % 27
  ees4 ees4 ees2-- | % 28
  f2--\> \breathe f4 f4 | % 29
  f4 f4 f4 f4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \dorian \tempo "Allegro" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f8.-.\mp d16-. c4-. d2 | % 9
  d8-. c8-. d4-. c2 | % 10
  bes,2 c2 | % 11
  ees8-. g4-. f8-. ees2 \breathe | % 12
  f,4-.\< \tuplet 3/2 { f,4-. ees,8-. } g,4-. f,4-. | % 13
  g,2 \tuplet 3/2 { aes,4-. c8-. } bes,4-. | % 14
  bes,4-. aes,4-. \tuplet 3/2 { c8-. d8-. c8-. } ees4-. | % 15
  ees2\! \breathe f2 | % 16
  \break
  \mark \default f8.-.\mf d16-. c4-. d2 | % 17
  d8-. c8-. d4-. c2 | % 18
  bes,2 c2 \breathe | % 19
  ees8-. g4-. f8-. ees2 | % 20
  f,4-.\< \tuplet 3/2 { f,4-. ees,8-. } g,4-. f,4-. | % 21
  g,2 \tuplet 3/2 { aes,4-. c8-. } bes,4-. | % 22
  bes,4-. aes,4-. \tuplet 3/2 { c8-. d8-. c8-. } ees4-. \breathe | % 23
  ees2\! f2 | % 24
  \break
  \mark \default f8.-.\f d16-. c4-. d2 | % 25
  d8-. c8-. d4-. c2 | % 26
  bes,2 \breathe c2 | % 27
  ees8-. g4-. f8-. ees2 | % 28
  f2\> ees2 | % 29
  d16-. ees16-. g8-. f4-. f2 \breathe | % 30
  g2^\markup { \italic "rit." } g4-. f4-. | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key f \mixolydian \tempo "Vivace" 4 = 98 \mark \default a4--\mf a2-- a4-- r4 | % 1
  a4-- a2-- a4-- r4 | % 2
  bes4-- bes2-- bes4-- r4 | % 3
  bes4-- bes2-- bes4-- r4 | % 4
  a4-- a2-- a4-- r4 | % 5
  a4-- a2-- a4-- r4 | % 6
  c'4-- c'2-- c'4-- r4 | % 7
  a4-- a2-- a4-- r4 | % 8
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
  \tempo "Più mosso" 4 = 105 \mark \default f4 f4 f4 a4 a4 | % 17
  a4 f4 a4 a4 a4 | % 18
  g4 g4 g4 g4 ees4 | % 19
  f4 a4 a4 a4 a4 \breathe | % 20
  bes4\< bes4 bes4 f4 f4 | % 21
  g4 bes4 g4 g4 g4 | % 22
  f4 f4 bes4 bes4 f4 | % 23
  ees4\! ees4 ees4 ees4 ees4 \breathe | % 24
  \break
  \mark \default ees4\f ees4 ees4 g4 ees4 | % 25
  g4 ees4 g4 g4 g4 | % 26
  f4 f4 f4 a4 a4 | % 27
  a4 f4 a4 a4 a4 \breathe | % 28
  bes4\> bes4 bes4 bes4 bes4 | % 29
  g4 g4 g4 g4 bes4 | % 30
  g4^\markup { \italic "rit." } g4 g4 g4 ees4 | % 31
  a4\!\mp a4 a4 a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ees \minor \tempo "Jig tempo" 4. = 76 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key ges \major \mark \default ges4\mp ges4 bes4 | % 9
  ges4 ges4 ges4 | % 10
  ees4 ees4 ees4 | % 11
  f4 f4 f4 | % 12
  ges4\< ges4 bes4 | % 13
  aes4 aes4 ees4 \breathe | % 14
  ges4 ges4 ees4 | % 15
  bes4\! bes4 bes4 | % 16
  \break
  \key ees \minor \mark \default ees4\f ees4 ges4 | % 17
  ees4 ees4 ees4 | % 18
  ges4 ges4 ees4 | % 19
  ges4 ges4 ges4 \breathe | % 20
  aes4\< aes4 ees4 | % 21
  ees4 ees4 ees4 | % 22
  ees4 ees4 aes4 | % 23
  f4\! f4 f4 | % 24
  \break
  \mark \default f4\mf f4 f4 | % 25
  aes4 aes4 aes4 \breathe | % 26
  bes4 bes4 bes4 | % 27
  ees4 ees4 ees4 | % 28
  ees4\> ees4 aes4 | % 29
  f4 f4 f4 | % 30
  f4^\markup { \italic "rit." } f4 aes4 | % 31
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
  \mark \default bes2.--\mp | % 9
  a2.-- | % 10
  g2.-- | % 11
  a2.-- \breathe | % 12
  bes2.--\< | % 13
  g2.-- | % 14
  g2.-- | % 15
  a2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default g4\mf g4. f8 | % 17
  f4 ees4 d4 | % 18
  ees4 f8. g16 f4 | % 19
  fis2 \breathe d4 | % 20
  \tuplet 3/2 { d4\< ees8 } f4 g4 | % 21
  g8. a16 g4 g4 | % 22
  g4. ees8 c4 \breathe | % 23
  d2.\! | % 24
  \break
  \mark \default bes,2\f c4 | % 25
  c2 ees4 | % 26
  ees4 ees4 f4 \breathe | % 27
  fis2 g4 | % 28
  g4\> bes4 g4 | % 29
  g2 a4 | % 30
  a2^\markup { \italic "rit." } \breathe g4 | % 31
  g2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Allegretto" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f4-.\mp ees4-. d8.-. f16-. f4-. | % 9
  f8.-. ees16-. f4-. ees2 | % 10
  ees4-. ees4-. g4-. ees4-. \breathe | % 11
  ees8-. f8-. ees4-. g2 | % 12
  bes,4.\< d8-. c2 | % 13
  c8-. ees4-. d8-. bes,2 \breathe | % 14
  bes,2. c4-. | % 15
  c4-.\! bes,4-. d4-. f8-. g8-. | % 16
  \break
  \mark \default f4-.\mf ees4-. d8.-. f16-. f4-. \breathe | % 17
  f8.-. ees16-. f4-. ees2 | % 18
  ees4-. ees4-. g4-. ees4-. | % 19
  ees8-. f8-. ees4-. g2 \breathe | % 20
  bes,4.\< d8-. c2 | % 21
  c8-. ees4-. d8-. bes,2 | % 22
  bes,2. c4-. \breathe | % 23
  c4-.\! bes,4-. d4-. f8-. g8-. | % 24
  \break
  \mark \default f4-.\f ees4-. d8.-. f16-. f4-. | % 25
  f8.-. ees16-. f4-. ees2 \breathe | % 26
  ees4-. ees4-. g4-. ees4-. | % 27
  ees8-. f8-. ees4-. g2 | % 28
  f16-.\> d16-. c16-. c16-. d4-. bes,2 \breathe | % 29
  bes,4-. aes,4-. bes,8.-. c16-. bes,4-. | % 30
  aes,4-.^\markup { \italic "rit." } bes,8.-. g,16-. bes,2 | % 31
  bes,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \lydian \tempo "Allegretto" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default e4\mp e4 e4 e4 | % 9
  f1-- | % 10
  g2-- g4 g4 | % 11
  g4 g4 g2-- \breathe | % 12
  f2--\< f4 f4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 g2-- | % 15
  g2--\! \breathe g4 g4 | % 16
  \break
  \tempo "Più mosso" 4 = 95 \mark \default f4\mf f4 f4 f4 | % 17
  e1-- | % 18
  e2-- e4 e4 | % 19
  a4 a4 a2-- \breathe | % 20
  a2--\< a4 f4 | % 21
  f2-- f4 f4 | % 22
  f4 f4 f2-- | % 23
  e2--\! e4 e4 \breathe | % 24
  \break
  \mark \default e4\f e4 e4 e4 | % 25
  e1-- | % 26
  f2-- f4 f4 | % 27
  e4 e4 e2-- \breathe | % 28
  f2--\> f4 a4 | % 29
  g4 g4 g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \dorian \tempo "Adagio" 4 = 56 \mark \default r4 a2--\pp | % 1
  r4 a2-- | % 2
  r4 b2-- | % 3
  r4 b2-- | % 4
  r4 a2-- | % 5
  r4 a2-- | % 6
  r4 gis2-- | % 7
  r4 a2-- | % 8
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
  \mark \default fis4\mp fis4 fis4 | % 17
  e4 e4 e4 | % 18
  a4 fis4 fis4 \breathe | % 19
  e4 e4 e4 | % 20
  e4\< e4 e4 | % 21
  dis4 dis4 dis4 \breathe | % 22
  fis4 dis4 dis4 | % 23
  e4\! e4 e4 | % 24
  \break
  \mark \default dis4\p dis4 dis4 \breathe | % 25
  gis4 gis4 e4 | % 26
  fis4 fis4 fis4 | % 27
  e4 e4 e4 \breathe | % 28
  fis4\> dis4 dis4 | % 29
  dis4 dis4 dis4 | % 30
  e4^\markup { \italic "rit." } e4 e4 \breathe | % 31
  a4\!\mp a4 a4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \lydian \tempo "Tempo di marcia" 4 = 102 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 102 \mark \default a4\f a4 a4 | % 9
  a4 fis4 a4 | % 10
  gis4 gis4 gis4 | % 11
  gis4 gis4 gis4 | % 12
  a4\< a4 a4 | % 13
  e4 e4 e4 \breathe | % 14
  a4 a4 a4 | % 15
  gis4\! gis4 gis4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 110 \mark \default a4 a4 a4 fis4 | % 17
  fis1-- | % 18
  e2-- e4 e4 \breathe | % 19
  fis4 a4 fis2-- | % 20
  gis2--\< gis4 e4 | % 21
  gis2-- gis4 gis4 | % 22
  gis4 gis4 gis2-- | % 23
  e2--\! \breathe e4 e4 | % 24
  \break
  \mark \default e4\ff e4 e4 e4 | % 25
  e1-- | % 26
  a2-- a4 fis4 | % 27
  fis4 fis4 fis2-- \breathe | % 28
  gis2--\> gis4 gis4 | % 29
  e4 e4 e4 gis4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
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
  r4 fis4-. r4 fis4-. | % 11
  r4 dis4-. r4 dis4-. | % 12
  r4 e4-.\< r4 e4-. | % 13
  r4 e4-. r4 e4-. | % 14
  r4 fis4-. r4 fis4-. | % 15
  r4 dis4-.\! r4 dis4-. | % 16
  \break
  \mark \default gis2\mf b8 a8 fis4 | % 17
  e8 dis16 dis16 dis4 e2 | % 18
  fis4 dis8 dis16 dis16 dis2 \breathe | % 19
  dis8. e16 gis4 e2 | % 20
  e4\< dis8 e8 fis4 gis4 | % 21
  a4 \tuplet 3/2 { cis'4 b8 } a4 gis4 \breathe | % 22
  fis2 gis4. b8 | % 23
  \tuplet 3/2 { bis8\! a8 gis8 } fis4 gis2 | % 24
  \break
  \mark \default gis,4\f a,4 gis,2 \breathe | % 25
  a,4 cis4 dis2 | % 26
  cis4 b,4 gis,4 b,4 | % 27
  bis,1 \breathe | % 28
  cis1\> | % 29
  cis2 dis4 cis4 | % 30
  bis,4^\markup { \italic "rit." } dis4 fis4 dis4 \breathe | % 31
  cis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key b \minor \tempo "Allegro" 4. = 64 \mark \default r8 fis8-.\mf fis8-. r8 fis8-. fis8-. | % 1
  r8 g8-. g8-. r8 g8-. g8-. | % 2
  r8 e8-. e8-. r8 e8-. e8-. | % 3
  r8 g8-. g8-. r8 g8-. g8-. | % 4
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 5
  r8 g8-. g8-. r8 g8-. g8-. | % 6
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 7
  r8 fis8-. fis8-. r8 fis8-. fis8-. \breathe | % 8
  \break
  \key d \major \mark \default a4\mp fis4 a4 | % 9
  e4 e4 e4 | % 10
  g4 a4 g4 | % 11
  g4 g4 g4 | % 12
  a4\< fis4 a4 | % 13
  g4 g4 g4 \breathe | % 14
  g4 g4 g4 | % 15
  fis4\! fis4 fis4 | % 16
  \break
  \key b \minor \tempo "Più mosso" 4. = 69 \mark \default R1*6/8 | % 17
  R1*6/8 | % 18
  R1*6/8 | % 19
  R1*6/8 | % 20
  R1*6/8 | % 21
  R1*6/8 | % 22
  R1*6/8 | % 23
  R1*6/8 | % 24
  \break
  \mark \default e4\mf e4 e4 | % 25
  fis4 fis4 fis4 | % 26
  fis4 fis4 fis4 | % 27
  g4 e4 e4 | % 28
  g4\> g4 g4 | % 29
  a4 a4 a4 | % 30
  ais4^\markup { \italic "rit." } ais4 ais4 \breathe | % 31
  fis4\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \mixolydian \tempo "Allegretto" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default a4-.\mp fis4-. g2 | % 9
  g4-. a4-. g4-. \tuplet 3/2 { a8-. b8-. a8-. } | % 10
  a2 b4-. a4-. | % 11
  a4-. b2. | % 12
  a,2\< \breathe b,4. a,8-. | % 13
  \tuplet 3/2 { b,8-. a,8-. fis,8-. } a,4-. cis2 | % 14
  d4-. e8-. cis16-. e16-. fis2 | % 15
  e8-.\! g16-. e16-. fis4-. g2 | % 16
  \break
  \mark \default a4-.\mf fis4-. g2 \breathe | % 17
  g4-. a4-. g4-. \tuplet 3/2 { a8-. b8-. a8-. } | % 18
  a2 b4-. a4-. | % 19
  a4-. b2. | % 20
  a,2\< b,4. a,8-. | % 21
  \tuplet 3/2 { b,8-. a,8-. fis,8-. } a,4-. cis2 \breathe | % 22
  d4-. e8-. cis16-. e16-. fis2 | % 23
  e8-.\! g16-. e16-. fis4-. g2 | % 24
  \break
  \mark \default a4-.\f fis4-. g2 | % 25
  g4-. a4-. g4-. \tuplet 3/2 { a8-. b8-. a8-. } | % 26
  a2 \breathe b4-. a4-. | % 27
  a4-. b2. | % 28
  a4-.\> g4-. a4-. cis'4-. | % 29
  d'4-. cis'8.-. b16-. cis'2 | % 30
  d'4-.^\markup { \italic "rit." } b4-. a2 \breathe | % 31
  a1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Keep the accompaniment short and soft so the tune floats on top.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \lydian \tempo "Waltz" 4 = 134 \mark \default r4 e4-.\mp e4-. | % 1
  r4 e4-. e4-. | % 2
  r4 fis4-. fis4-. | % 3
  r4 gis4-. gis4-. | % 4
  r4 gis4-. gis4-. | % 5
  r4 gis4-. gis4-. | % 6
  r4 fis4-. fis4-. | % 7
  r4 gis4-. gis4-. | % 8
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
  \tempo "Più mosso" 4 = 144 \mark \default gis4\f gis4 e4 | % 17
  e4 e4 gis4 | % 18
  fis4 fis4 dis4 | % 19
  gis4 gis4 e4 | % 20
  ais4\< ais4 fis4 | % 21
  e4 e4 e4 | % 22
  e4 e4 e4 | % 23
  dis4\! dis4 dis4 | % 24
  \break
  \mark \default fis4\mf fis4 ais4 \breathe | % 25
  gis4 gis4 gis4 | % 26
  gis4 gis4 gis4 | % 27
  ais4 ais4 ais4 | % 28
  ais4\> ais4 ais4 | % 29
  fis4 fis4 ais4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis4 | % 31
  gis4\!\mp gis4 gis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key gis \minor \tempo "Andante" 4 = 84 \mark \default r4 dis4-.\mf | % 1
  r4 e4-. | % 2
  r4 dis4-. | % 3
  r4 cis4-. | % 4
  r4 b,4-. | % 5
  r4 cis4-. | % 6
  r4 cis4-. | % 7
  r4 b,4-. | % 8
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
  e4 e4 | % 18
  dis4 dis4 | % 19
  gis4 gis4 | % 20
  gis4\< gis4 | % 21
  ais4 ais4 | % 22
  gis4 e4 | % 23
  fisis4\! fisis4 \breathe | % 24
  \break
  \mark \default fisis4\f ais4 | % 25
  ais4 ais4 | % 26
  gis4 dis4 | % 27
  e4 e4 | % 28
  gis4\> gis4 | % 29
  ais4 ais4 | % 30
  fisis4^\markup { \italic "rit." } fisis4 | % 31
  dis4\!\mp dis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key cis \dorian \tempo "Moderato" 4 = 64 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default e1~--\mp e4 | % 9
  fis1~-- fis4 | % 10
  gis1~-- gis4 \breathe | % 11
  dis1~-- dis4 | % 12
  cis1~--\< cis4 | % 13
  cis1~-- cis4 \breathe | % 14
  dis1~-- dis4 | % 15
  dis1~--\! dis4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default cis'4\mf b4 ais4 b4 ais4 \breathe | % 17
  b2 ais8 gis16 ais16 fis4 ais4 | % 18
  gis2 b4 cis'4 b4 | % 19
  b2 ais2. \breathe | % 20
  gis8\< b8 gis4 fis4 e2 | % 21
  fis2 e2. | % 22
  fis2 gis4 b2 \breathe | % 23
  b4\! cis'8 dis'4 b8 ais2 | % 24
  \break
  \mark \default gis,4\f ais,4 gis,4 gis,4 fis,4 | % 25
  fis,4 e,4 fis,4 gis,2 \breathe | % 26
  gis,4 ais,4 b,4 cis4 b,4 | % 27
  b,2. cis2 | % 28
  cis2.\> \breathe dis2 | % 29
  cis2 b,2. | % 30
  b,2^\markup { \italic "rit." } b,4 cis2 | % 31
  cis1~\!\mp cis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \phrygian \tempo "Moderato" 4 = 100 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default aes,4-.\mp ges,4-. \tuplet 3/2 { bes,8-. des8-. bes,8-. } des4-. | % 9
  des4-. f4-. ees2 | % 10
  \tuplet 3/2 { ees4-. c8-. } bes,4-. c2 | % 11
  c4-. des4-. ees8.-. f16-. ges4-. | % 12
  aes,16-.\< bes,16-. c8-. ees4-. des2 \breathe | % 13
  des4-. bes,4-. c16-. des16-. ees8-. f4-. | % 14
  ees8-. c4-. bes,8-. aes,2 | % 15
  aes,4-.\! f,8-. ges,4-. aes,4. | % 16
  \break
  \mark \default aes,4-.\mf ges,4-. \tuplet 3/2 { bes,8-. des8-. bes,8-. } des4-. | % 17
  des4-. f4-. ees2 \breathe | % 18
  \tuplet 3/2 { ees4-. c8-. } bes,4-. c2 | % 19
  c4-. des4-. ees8.-. f16-. ges4-. | % 20
  aes,16-.\< bes,16-. c8-. ees4-. des2 | % 21
  des4-. bes,4-. c16-. des16-. ees8-. f4-. | % 22
  ees8-. c4-. bes,8-. aes,2 \breathe | % 23
  aes,4-.\! f,8-. ges,4-. aes,4. | % 24
  \break
  \mark \default aes,4-.\f ges,4-. \tuplet 3/2 { bes,8-. des8-. bes,8-. } des4-. | % 25
  des4-. f4-. ees2 | % 26
  \tuplet 3/2 { ees4-. c8-. } bes,4-. c2 | % 27
  c4-. des4-. ees8.-. f16-. ges4-. \breathe | % 28
  f16-.\> ees16-. des16-. ees16-. des4-. c2 | % 29
  des8-. f8-. ees16-. f16-. ges16-. aes16-. bes2 | % 30
  bes4-.^\markup { \italic "rit." } aes4-. ges4. f8-. | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Bossa nova" 4 = 106 \mark \default r8 cis8-.\mf r8 cis8-. r8 cis8-. r8 cis8-. | % 1
  r8 cis8-. r8 cis8-. r4 cis4-. | % 2
  r8 b,8-. r8 b,8-. r8 b,8-. r8 b,8-. | % 3
  r8 a,8-. r8 a,8-. r4 a,4-. | % 4
  r8 a,8-. r8 a,8-. r8 a,8-. r8 a,8-. | % 5
  r8 cis8-. r8 cis8-. r4 cis4-. | % 6
  r8 b,8-. r8 b,8-. r8 b,8-. r8 b,8-. | % 7
  r8 a,8-. r8 a,8-. r4 a,4-. | % 8
  \break
  \key a \major \mark \default e2--\mp e2-- | % 9
  e1-- | % 10
  gis2-- e4 gis4 | % 11
  a4 fis4 a2-- | % 12
  gis1--\< \breathe | % 13
  fis2-- a4 fis4 | % 14
  a4 fis4 fis2-- | % 15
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
  \mark \default eis2--\f gis2-- | % 25
  a1-- | % 26
  fis2-- a4 fis4 | % 27
  eis4 gis4 eis2-- | % 28
  fis1--\> \breathe | % 29
  gis2-- gis4 e4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "The dotted rhythms bounce: play the short note short and light.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key e \mixolydian \tempo "Allegretto" 4. = 62 \mark \default r8 gis8-.\mf gis8-. r8 gis8-. gis8-. | % 1
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 2
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 3
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 4
  r8 gis8-. gis8-. r8 gis8-. gis8-. | % 5
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 6
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 7
  r8 gis8-. gis8-. r8 gis8-. gis8-. | % 8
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
  \mark \default gis4\f gis4 gis4 | % 17
  fis4 fis4 fis4 | % 18
  fis4 fis4 fis4 | % 19
  fis4 fis4 fis4 | % 20
  e4\< e4 e4 | % 21
  e4 e4 gis4 \breathe | % 22
  a4 a4 e4 | % 23
  fis4\! fis4 fis4 | % 24
  \break
  \mark \default fis4\mf a4 fis4 | % 25
  a4 a4 fis4 | % 26
  gis4 gis4 gis4 | % 27
  fis4 fis4 fis4 \breathe | % 28
  e4\> a4 a4 | % 29
  fis4 fis4 a4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 | % 31
  gis4\!\mp gis4 gis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \lydian \tempo "Medium swing" 4 = 122 \mark \default r4 g4-.\mf r4 g4-. | % 1
  g4.-- g8-. r2 | % 2
  r4 fis4-. r4 fis4-. | % 3
  fis4.-- fis8-. r2 | % 4
  r4 g4-. r4 g4-. | % 5
  g4.-- g8-. r2 | % 6
  r4 g4-. r4 g4-. | % 7
  e4.-- e8-. r2 | % 8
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
  \time 4/4 \tempo "Più mosso" 4 = 131 \mark \default e2--\f e2-- | % 17
  g4 g4 g2-- | % 18
  g2-- g4 g4 | % 19
  g4 g4 g4 g4 | % 20
  e1--\< | % 21
  e4 e4 e4 e4 \breathe | % 22
  fis4 fis4 a2-- | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default e2--\mf e2-- | % 25
  e4 e4 e2-- | % 26
  a2-- a4 a4 | % 27
  a4 a4 a4 a4 \breathe | % 28
  fis1--\> | % 29
  a2-- fis4 fis4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default d2.--\mp | % 9
  d2.-- | % 10
  d2.-- | % 11
  e2.-- \breathe | % 12
  f2.--\< | % 13
  d2.-- | % 14
  d2.-- | % 15
  cis2.--\! \breathe | % 16
  \break
  \mark \default a8\mf f16 g16 f4 f4 | % 17
  f4 a8 f8 g4 | % 18
  g4 f4 a4 | % 19
  a8 bes16 a16 g4 bes4 \breathe | % 20
  a2\< g4 | % 21
  f4 e8 e16 f16 e4 | % 22
  g4. e8 e4 | % 23
  e2.\! \breathe | % 24
  \break
  \mark \default d2\f e4 | % 25
  d2. | % 26
  d2 e4 | % 27
  e4 g4 f4 \breathe | % 28
  f2.\> | % 29
  f2. | % 30
  e4^\markup { \italic "rit." } d2 | % 31
  d2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key d \dorian \tempo "Moderato" 4 = 100 \mark \default r4 f4-.\mf r4 f4-. r4 | % 1
  r4 g4-. r4 g4-. r4 | % 2
  r4 a4-. r4 a4-. r4 | % 3
  r4 g4-. r4 g4-. r4 | % 4
  r4 a4-. r4 a4-. r4 | % 5
  r4 b4-. r4 b4-. r4 | % 6
  r4 c'4-. r4 c'4-. r4 | % 7
  r4 d'4-. r4 d'4-. r4 | % 8
  \break
  \mark \default f4\mp f4 f4 a4 a4 | % 9
  g4 g4 g4 g4 g4 | % 10
  e4 e4 e4 g4 g4 | % 11
  e4 e4 e4 e4 e4 \breathe | % 12
  f4\< f4 f4 a4 a4 | % 13
  g4 g4 g4 g4 g4 | % 14
  g4 g4 g4 e4 e4 | % 15
  e4\! e4 e4 e4 e4 | % 16
  \break
  \tempo "Più mosso" 4 = 108 \mark \default R1*5/4 | % 17
  R1*5/4 | % 18
  R1*5/4 | % 19
  R1*5/4 | % 20
  R1*5/4 | % 21
  R1*5/4 | % 22
  R1*5/4 | % 23
  R1*5/4 | % 24
  \break
  \mark \default e4\f e4 e4 g4 g4 | % 25
  a4 a4 a4 a4 a4 | % 26
  f4 f4 f4 a4 a4 | % 27
  e4 e4 e4 e4 e4 \breathe | % 28
  g4\> g4 g4 g4 g4 | % 29
  e4 e4 e4 g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e4 e4 e4 | % 31
  f4\!\mp f4 f4 f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \phrygian \tempo "Moderato" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g4-.\mp e4-. d4-. c4-. | % 9
  c2 d4-. e4-. | % 10
  e4-. d8-. f4-. f4. | % 11
  f4-. e16-. f16-. g16-. a16-. g4-. f4-. \breathe | % 12
  g,4-.\< f,4-. e,4-. f,8-. a,8-. | % 13
  a,4-. b,4-. g,4-. a,4-. | % 14
  a,2 \tuplet 3/2 { b,4-. c8-. } e4-. | % 15
  f2\! \tuplet 3/2 { f4-. e8-. } f4-. \breathe | % 16
  \break
  \mark \default g4-.\mf e4-. d4-. c4-. | % 17
  c2 d4-. e4-. | % 18
  e4-. d8-. f4-. f4. | % 19
  f4-. e16-. f16-. g16-. a16-. g4-. f4-. \breathe | % 20
  g,4-.\< f,4-. e,4-. f,8-. a,8-. | % 21
  a,4-. b,4-. g,4-. a,4-. | % 22
  a,2 \tuplet 3/2 { b,4-. c8-. } e4-. | % 23
  f2\! \tuplet 3/2 { f4-. e8-. } f4-. \breathe | % 24
  \break
  \mark \default g4-.\f e4-. d4-. c4-. | % 25
  c2 d4-. e4-. | % 26
  e4-. d8-. f4-. f4. | % 27
  f4-. e16-. f16-. g16-. a16-. g4-. f4-. \breathe | % 28
  e8.-.\> c16-. e4-. d2 | % 29
  e4-. e8-. f4-. e4. | % 30
  \tuplet 3/2 { f4-.^\markup { \italic "rit." } g8-. } f4-. e2 | % 31
  e1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Adagio" 4 = 64 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default aes4\mp aes4 aes4 f4 | % 9
  g1-- | % 10
  g2-- g4 f4 \breathe | % 11
  g4 g4 g2-- | % 12
  aes2--\< aes4 aes4 | % 13
  f4 f4 f4 g4 \breathe | % 14
  g4 g4 g2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default ees4\f ees4 ees4 g4 \breathe | % 17
  f1-- | % 18
  g2-- g4 ees4 | % 19
  g4 g4 g2-- | % 20
  g2--\< \breathe g4 f4 | % 21
  ees2-- g4 g4 | % 22
  f4 f4 f2-- | % 23
  g2--\! g4 g4 \breathe | % 24
  \break
  \mark \default g4\mf g4 g4 g4 | % 25
  g1-- | % 26
  g2-- g4 g4 | % 27
  f4 f4 g2-- \breathe | % 28
  ees2--\> ees4 ees4 | % 29
  f4 f4 f4 f4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  ees2--\!\mp \breathe ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \dorian \tempo "Rhumba" 4 = 110 \mark \default r8 bes8-.\mf r8 bes8-. r8 bes8-. r8 bes8-. | % 1
  r8 bes8-. r8 bes8-. r4 bes4-. | % 2
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 3
  r8 a8-. r8 a8-. r4 a4-. | % 4
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 5
  r8 bes8-. r8 bes8-. r4 bes4-. | % 6
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 7
  r8 bes8-. r8 bes8-. r4 bes4-. | % 8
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
  \mark \default bes4 bes4 bes4 bes4 | % 17
  bes1-- | % 18
  bes2-- bes4 bes4 | % 19
  a4 f4 a2-- | % 20
  bes2--\< bes4 g4 \breathe | % 21
  bes2-- bes4 bes4 | % 22
  a4 a4 a2-- | % 23
  a2--\! a4 a4 | % 24
  \break
  \mark \default e4\f e4 e4 g4 | % 25
  a1-- \breathe | % 26
  a2-- a4 a4 | % 27
  bes4 bes4 bes2-- | % 28
  g2--\> g4 e4 | % 29
  e4 e4 e4 e4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \mixolydian \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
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
  r4 e4-. r4 e4-. | % 11
  r4 e4-. r4 e4-. | % 12
  r4 dis4-.\< r4 dis4-. | % 13
  r4 dis4-. r4 dis4-. | % 14
  r4 e4-. r4 e4-. | % 15
  r4 e4-.\! r4 e4-. | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default b,4\mf \tuplet 3/2 { gis,4 gis,8 } fis,4 a,4 | % 17
  a,2 gis,8 fis,8 a,4 | % 18
  b,4 cis8 b,16 cis16 b,2 \breathe | % 19
  a,4 cis4 \tuplet 3/2 { dis8 cis8 b,8 } dis4 | % 20
  dis4\< \tuplet 3/2 { e4 cis8 } dis4 fis4 | % 21
  gis4 fis4 \tuplet 3/2 { gis8 gis8 gis8 } e4 \breathe | % 22
  e8 dis4 b,8 gis,2 | % 23
  a,4\! gis,8 b,4 cis4. | % 24
  \break
  \mark \default dis4\f dis4 e4 fis4 \breathe | % 25
  e2 fis2 | % 26
  gis1 | % 27
  a1 \breathe | % 28
  b2\> cis'4 dis'4 | % 29
  dis'2 dis'2 | % 30
  e'4^\markup { \italic "rit." } cis'4 b2 \breathe | % 31
  b1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default d'4-.\mp c'4-. c'16-. d'16-. c'8-. bes4-. | % 9
  c'4-. d'4-. c'8.-. d'16-. bes4-. | % 10
  bes2 c'8-. ees'8-. d'4-. | % 11
  d'2. c'4-. \breathe | % 12
  bes8.-.\< c'16-. bes4-. g2 | % 13
  f4-. ees4-. ees8.-. ees16-. ees4-. | % 14
  \tuplet 3/2 { ees8-. f8-. a8-. } g4-. a2 | % 15
  \tuplet 3/2 { a4-.\! bes8-. } c'4-. d'2 \breathe | % 16
  \break
  \mark \default d'4-.\mf c'4-. c'16-. d'16-. c'8-. bes4-. | % 17
  c'4-. d'4-. c'8.-. d'16-. bes4-. | % 18
  bes2 c'8-. ees'8-. d'4-. | % 19
  d'2. c'4-. \breathe | % 20
  bes8.-.\< c'16-. bes4-. g2 | % 21
  f4-. ees4-. ees8.-. ees16-. ees4-. | % 22
  \tuplet 3/2 { ees8-. f8-. a8-. } g4-. a2 | % 23
  \tuplet 3/2 { a4-.\! bes8-. } c'4-. d'2 \breathe | % 24
  \break
  \mark \default d4-.\f c4-. c16-. d16-. c8-. bes,4-. | % 25
  c4-. d4-. c8.-. d16-. bes,4-. | % 26
  bes,2 c8-. ees8-. d4-. | % 27
  d2. c4-. \breathe | % 28
  d8-.\> c4-. bes,8-. d2 | % 29
  ees4-. \tuplet 3/2 { f4-. ees8-. } g4-. f4-. | % 30
  fis4-.^\markup { \italic "rit." } g4-. fis4-. fis4-. | % 31
  g1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Tempo di marcia" 4 = 112 \mark \default r4 e4-.\mf r4 e4-. | % 1
  r4 e4-. r4 e4-. | % 2
  r4 d4-. r4 d4-. | % 3
  r4 f4-. r4 f4-. | % 4
  r4 e4-. r4 e4-. | % 5
  r4 e4-. r4 e4-. | % 6
  r4 d4-. r4 d4-. | % 7
  r4 c4-. r4 c4-. | % 8
  \break
  \key c \major \mark \default g2--\f g2-- | % 9
  e1-- | % 10
  f2-- f4 f4 | % 11
  f4 g4 f2-- | % 12
  g1--\< \breathe | % 13
  g2-- g4 g4 | % 14
  g4 g4 g2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 120 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default e4\ff e4 e4 e4 | % 25
  a4 a4 a2-- | % 26
  gis2-- gis4 gis4 | % 27
  gis4 gis4 gis4 gis4 | % 28
  a1--\> | % 29
  g2-- \breathe g4 g4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \phrygian \tempo "Allegretto" 4 = 94 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default fis2--\mp fis2-- | % 9
  fis4 fis4 fis2-- | % 10
  g2-- g4 g4 | % 11
  g4 g4 g4 g4 | % 12
  fis1--\< \breathe | % 13
  g2-- g4 g4 | % 14
  g4 g4 g2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \mark \default fis2--\mf fis2-- | % 17
  fis4 fis4 fis2-- \breathe | % 18
  fis2-- fis4 fis4 | % 19
  fis4 fis4 fis4 fis4 | % 20
  e1--\< | % 21
  e4 e4 e4 e4 | % 22
  e4 g4 e2-- \breathe | % 23
  fis2--\! fis4 fis4 | % 24
  \break
  \mark \default g2--\f e2-- | % 25
  g4 g4 g2-- | % 26
  fis2-- fis4 fis4 | % 27
  fis4 fis4 fis4 fis4 \breathe | % 28
  g1--\> | % 29
  a2-- a4 a4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Allegro maestoso" 2 = 48 \mark \default b,4.\f b,4. b,4 | % 1
  b,4 b,4 b,2 | % 2
  cis4. cis4. cis4 | % 3
  b,4 b,4 b,2 | % 4
  b,4. b,4. b,4 \breathe | % 5
  b,4 b,4 b,2 | % 6
  cis4. cis4. cis4 | % 7
  b,1 | % 8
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
  \time 4/4 \tempo "Più mosso" 2 = 51 \mark \default dis2-- gis2-- | % 17
  e1-- | % 18
  fisis2-- ais4 ais4 | % 19
  gis4 gis4 gis2-- | % 20
  gis1--\< \breathe | % 21
  gis2-- gis4 gis4 | % 22
  gis4 e4 e2-- | % 23
  fisis2--\! fisis4 fisis4 | % 24
  \break
  \mark \default fisis2--\ff fisis2-- | % 25
  ais1-- \breathe | % 26
  gis2-- gis4 gis4 | % 27
  e4 e4 gis2-- | % 28
  gis1--\> | % 29
  ais2-- ais4 fis4 | % 30
  fisis4^\markup { \italic "rit." } fisis4 fisis2-- \breathe | % 31
  dis2--\!\mp dis4 dis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key b \dorian \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default d1~--\mp d4 | % 9
  e1~-- e4 | % 10
  fis1~-- fis4 \breathe | % 11
  e1~-- e4 | % 12
  fis1~--\< fis4 | % 13
  gis1~-- gis4 \breathe | % 14
  a1~-- a4 | % 15
  a1~--\! a4 | % 16
  \break
  \mark \default b,4.\mf a,8 b,4 cis2 \breathe | % 17
  cis8 a,8 b,4 a,4 a,2 | % 18
  a,4 cis4 b,4 cis4 b,4 | % 19
  a,2 \breathe gis,4 b,2 | % 20
  b,2\< gis,4 b,4 b,4 | % 21
  b,8 cis4 b,8 cis4 b,2 \breathe | % 22
  cis2. e2 | % 23
  e2.\! fis2 | % 24
  \break
  \mark \default b2\f \breathe a4 gis2 | % 25
  e2 fis4 e2 | % 26
  fis4 gis4 a4 fis4 e4 \breathe | % 27
  e2 e4 fis4 e4 | % 28
  fis4\> a4 cis'4 b2 | % 29
  b2. \breathe a2 | % 30
  a2.^\markup { \italic "rit." } a2 | % 31
  b1~\!\mp b4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Latin groove" 4 = 110 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default aes2--\mp aes2-- | % 9
  bes4 bes4 bes2-- | % 10
  g2-- g4 g4 | % 11
  aes4 aes4 aes4 aes4 | % 12
  bes1--\< \breathe | % 13
  ees2-- ees4 ees4 | % 14
  ees4 g4 g2-- | % 15
  aes2--\! aes4 aes4 | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default f2--\mf f2-- | % 17
  f4 f4 f2-- \breathe | % 18
  f2-- f4 f4 | % 19
  f4 f4 f4 f4 | % 20
  ees1--\< | % 21
  ees4 ees4 ees4 ees4 | % 22
  ees4 g4 g2-- | % 23
  aes2--\! \breathe aes4 aes4 | % 24
  \break
  \mark \default g2--\f bes2-- | % 25
  g4 g4 g2-- | % 26
  aes2-- f4 f4 | % 27
  f4 f4 f4 f4 | % 28
  ees1--\> \breathe | % 29
  g2-- ees4 ees4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ees \minor \tempo "Allegro" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default ees8-.\mp des16-. des16-. bes,4-. ces2 | % 9
  des16-. ees16-. des16-. ees16-. ges4-. f2 | % 10
  ees2. des4-. | % 11
  d4-. bes,4-. ges,2 | % 12
  ees8-.\< des8-. ces16-. aes,16-. aes,16-. bes,16-. ces2 \breathe | % 13
  des2. ees4-. | % 14
  ees2 f2 | % 15
  f8-.\! ges4-. ees8-. f2 | % 16
  \break
  \mark \default ees8-.\mf des16-. des16-. bes,4-. ces2 | % 17
  des16-. ees16-. des16-. ees16-. ges4-. f2 \breathe | % 18
  ees2. des4-. | % 19
  d4-. bes,4-. ges,2 | % 20
  ees8-.\< des8-. ces16-. aes,16-. aes,16-. bes,16-. ces2 | % 21
  des2. ees4-. | % 22
  ees2 \breathe f2 | % 23
  f8-.\! ges4-. ees8-. f2 | % 24
  \break
  \mark \default ees8-.\f des16-. des16-. bes,4-. ces2 | % 25
  des16-. ees16-. des16-. ees16-. ges4-. f2 | % 26
  ees2. \breathe des4-. | % 27
  d4-. bes,4-. ges,2 | % 28
  ges,2\> bes,4. aes,8-. | % 29
  aes,8-. ges,8-. ees,16-. f,16-. aes,16-. bes,16-. des2 | % 30
  d2^\markup { \italic "rit." } ees2 \breathe | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key f \minor \tempo "Andante" 4. = 38 \mark \default r4 c2--\pp c2-- c4-- | % 1
  r4 c2-- c2-- c4-- | % 2
  r4 bes,2-- bes,2-- bes,4-- | % 3
  r4 bes,2-- bes,2-- bes,4-- | % 4
  r4 c2-- c2-- c4-- | % 5
  r4 c2-- c2-- c4-- | % 6
  r4 bes,2-- bes,2-- bes,4-- | % 7
  r4 aes,2-- aes,2-- aes,4-- | % 8
  \break
  \mark \default f4\p f4 f4 aes4 aes4 aes4 \breathe | % 9
  bes4 bes4 bes4 bes4 bes4 bes4 | % 10
  e4 e4 e4 g4 g4 g4 \breathe | % 11
  e4 e4 e4 g4 e4 e4 | % 12
  f4\< f4 f4 aes4 aes4 aes4 \breathe | % 13
  f4 f4 bes4 bes4 bes4 bes4 | % 14
  f4 f4 f4 f4 f4 f4 \breathe | % 15
  e4\! e4 e4 e4 e4 e4 | % 16
  \break
  \tempo "Più mosso" 4. = 41 \mark \default R1*12/8 | % 17
  R1*12/8 | % 18
  R1*12/8 | % 19
  R1*12/8 | % 20
  R1*12/8 | % 21
  R1*12/8 | % 22
  R1*12/8 | % 23
  R1*12/8 | % 24
  \break
  \mark \default e4 e4 e4 g4 g4 g4 | % 25
  f4 aes4 f4 f4 f4 f4 \breathe | % 26
  f4 f4 f4 aes4 aes4 aes4 | % 27
  aes4 aes4 aes4 aes4 ees4 ees4 \breathe | % 28
  f4\> f4 aes4 aes4 aes4 aes4 | % 29
  g4 g4 g4 bes4 bes4 bes4 \breathe | % 30
  bes4^\markup { \italic "rit." } bes4 bes4 bes4 bes4 bes4 | % 31
  aes4\!\mp aes4 aes4 aes4 aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key fis \mixolydian \tempo "March" 4 = 104 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default fis4\f dis4 dis4 dis4 | % 9
  ais1-- | % 10
  dis2-- gis4 gis4 | % 11
  gis4 gis4 e2-- | % 12
  fis2--\< fis4 fis4 \breathe | % 13
  gis4 gis4 gis4 gis4 | % 14
  fis4 dis4 dis2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \mark \default fis4 fis4 fis4 fis4 | % 17
  dis1-- \breathe | % 18
  e2-- gis4 gis4 | % 19
  fis4 fis4 ais2-- | % 20
  fis2--\< dis4 dis4 | % 21
  dis2-- dis4 dis4 | % 22
  fis4 dis4 dis2-- \breathe | % 23
  e2--\! e4 e4 | % 24
  \break
  \mark \default e4\ff e4 e4 e4 | % 25
  gis1-- | % 26
  fis2-- fis4 fis4 | % 27
  dis4 dis4 fis2-- \breathe | % 28
  fis2--\> dis4 dis4 | % 29
  dis4 dis4 dis4 dis4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  ais2--\!\mp ais4 ais4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \lydian \tempo "Andante" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default e2.--\mp | % 9
  dis2.-- | % 10
  e2.-- | % 11
  e2.-- \breathe | % 12
  e2.--\< | % 13
  e2.-- | % 14
  fis2.-- | % 15
  gis2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default cis8.\mf a,16 cis4 b,4 | % 17
  b,8 dis16 b,16 a,4 a,4 | % 18
  gis,4. fis,8 gis,4 | % 19
  a,4 b,8. cis16 cis4 | % 20
  cis8\< dis8 cis4 e4 \breathe | % 21
  e16 fis16 e16 dis16 e4 dis4 | % 22
  \tuplet 3/2 { dis4 e8 } fis4 e4 | % 23
  e8\! fis16 gis16 gis4 a4 | % 24
  \break
  \mark \default e2.\f | % 25
  dis2 \breathe dis4 | % 26
  e2 fis4 | % 27
  e2 fis4 | % 28
  e4\> gis2 | % 29
  gis4 a2 \breathe | % 30
  gis4^\markup { \italic "rit." } b4 a4 | % 31
  a2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \minor \tempo "Allegretto" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default f2\mp ees8-. c8-. aes,4-. | % 9
  bes,4-. c4-. aes,8-. aes,8-. ges,4-. | % 10
  ges,4-. aes,8.-. ges,16-. aes,2 | % 11
  a,4-. c4-. ees16-. ges16-. f8-. ges4-. \breathe | % 12
  bes,4-.\< c8.-. des16-. bes,2 | % 13
  bes,2 aes,4. c8-. | % 14
  bes,4-. c4-. des8-. c16-. ees16-. f4-. | % 15
  f2\! \tuplet 3/2 { ees4-. f8-. } ges4-. \breathe | % 16
  \break
  \mark \default f2\mf ees8-. c8-. aes,4-. | % 17
  bes,4-. c4-. aes,8-. aes,8-. ges,4-. | % 18
  ges,4-. aes,8.-. ges,16-. aes,2 | % 19
  a,4-. c4-. ees16-. ges16-. f8-. ges4-. \breathe | % 20
  bes,4-.\< c8.-. des16-. bes,2 | % 21
  bes,2 aes,4. c8-. | % 22
  bes,4-. c4-. des8-. c16-. ees16-. f4-. | % 23
  f2\! \tuplet 3/2 { ees4-. f8-. } ges4-. \breathe | % 24
  \break
  \mark \default f2\f ees8-. c8-. aes,4-. | % 25
  bes,4-. c4-. aes,8-. aes,8-. ges,4-. | % 26
  ges,4-. aes,8.-. ges,16-. aes,2 | % 27
  a,4-. c4-. ees16-. ges16-. f8-. ges4-. \breathe | % 28
  f2\> ges2 | % 29
  ges2 aes8-. bes8-. aes4-. | % 30
  a8-.^\markup { \italic "rit." } a16-. bes16-. c'4-. bes2 | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Play the off-beats lightly so the groove bounces.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \dorian \tempo "Medium swing" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g4\mp g4 g4 g4 | % 9
  fis1-- | % 10
  fis2-- a4 a4 | % 11
  e4 e4 e2-- | % 12
  g2--\< g4 g4 \breathe | % 13
  a4 a4 a4 a4 | % 14
  e4 e4 e2-- | % 15
  fis2--\! fis4 fis4 | % 16
  \break
  \tempo "Più mosso" 4 = 120 \mark \default g4\f g4 g4 g4 | % 17
  a1-- | % 18
  fis2-- \breathe fis4 fis4 | % 19
  g4 g4 e2-- | % 20
  a2--\< fis4 fis4 | % 21
  e2-- e4 e4 | % 22
  a4 a4 fis2-- | % 23
  fis2--\! fis4 fis4 \breathe | % 24
  \break
  \mark \default g4\mf g4 g4 g4 | % 25
  g4 g4 g2-- | % 26
  e2-- e4 e4 | % 27
  a4 a4 a4 a4 | % 28
  a2--\> a4 a4 | % 29
  fis4 fis4 a4 a4 \breathe | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Bossa nova" 4 = 106 \mark \default r8 f8-.\mf r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 g8-. r8 g8-. r4 g4-. | % 2
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 3
  r8 f8-. r8 f8-. r4 f4-. | % 4
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 5
  r8 e8-. r8 e8-. r4 e4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 f8-. r8 f8-. r4 f4-. | % 8
  \break
  \key f \major \mark \default a4\mp a4 a4 a4 | % 9
  bes1-- | % 10
  g2-- g4 g4 | % 11
  e4 e4 g2-- | % 12
  a2--\< \breathe a4 a4 | % 13
  bes4 bes4 bes4 bes4 | % 14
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
  \mark \default e4\f e4 e4 g4 | % 25
  f4 f4 f2-- | % 26
  bes2-- bes4 bes4 | % 27
  a4 a4 a4 a4 | % 28
  f2--\> f4 f4 \breathe | % 29
  e4 e4 g4 g4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Straight eighths" 4 = 122 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 122 \mark \default fis4\mp a4 fis4 | % 9
  a4 fis4 a4 | % 10
  e4 gis4 e4 | % 11
  gis4 eis4 gis4 | % 12
  fis4\< a4 fis4 | % 13
  gis4 eis4 gis4 | % 14
  fis4 fis4 fis4 | % 15
  eis4\! eis4 eis4 \breathe | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 131 \mark \default fis2--\f fis2-- | % 17
  eis1-- | % 18
  a2-- a4 a4 | % 19
  gis4 gis4 gis2-- | % 20
  a1--\< | % 21
  e2-- e4 e4 \breathe | % 22
  fis4 fis4 fis2-- | % 23
  eis2--\! eis4 eis4 | % 24
  \break
  \mark \default eis2--\ff eis2-- | % 25
  gis1-- | % 26
  fis2-- fis4 fis4 | % 27
  a4 fis4 a2-- \breathe | % 28
  fis1--\> | % 29
  gis2-- e4 e4 | % 30
  eis4^\markup { \italic "rit." } eis4 eis2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \dorian \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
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
  r4 fis4-. r4 fis4-. | % 14
  r4 e4-. r4 e4-. | % 15
  r4 fis4-.\! r4 fis4-. | % 16
  \break
  \mark \default g4\mf fis4 e8 fis16 e16 e4 | % 17
  fis2 e2 | % 18
  e4 e8. e16 e2 \breathe | % 19
  e2 fis4. g8 | % 20
  g2\< a2 | % 21
  a8 b8 cis'16 e'16 d'16 e'16 fis'2 \breathe | % 22
  e'2 g'4. fis'8 | % 23
  fis'8\! d'4 cis'4 d'4 fis'8 | % 24
  \break
  \mark \default g2\f a4 g4 \breathe | % 25
  a4 g4 fis4 e4 | % 26
  e2 fis2 | % 27
  g4 fis4 e2 \breathe | % 28
  e2\> g2 | % 29
  a4 a4 b4 d'4 | % 30
  d'2^\markup { \italic "rit." } cis'4 d'4 \breathe | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key f \lydian \tempo "Alla marcia" 4 = 108 \mark \default r8 f8-.\mf r8 f8-. | % 1
  r8 f8-. r8 f8-. | % 2
  r8 d8-. r8 d8-. | % 3
  r8 d8-. r8 d8-. | % 4
  r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. | % 6
  r8 g8-. r8 g8-. | % 7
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
  \tempo "Più mosso" 4 = 116 \mark \default f4\f a4 | % 17
  f4 a4 | % 18
  e4 g4 | % 19
  a4 f4 | % 20
  f4\< a4 | % 21
  g4 g4 | % 22
  g4 g4 | % 23
  e4\! e4 | % 24
  \break
  \mark \default g4\ff g4 | % 25
  g4 g4 | % 26
  f4 a4 \breathe | % 27
  f4 a4 | % 28
  g4\> g4 | % 29
  g4 g4 | % 30
  g4^\markup { \italic "rit." } g4 | % 31
  a4\!\mp a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c4-.\mp bes,4-. g,4-. aes,8-. g,8-. | % 9
  aes,8-. c16-. d16-. ees4-. f2 | % 10
  f4-. g4-. f8.-. ees16-. g4-. | % 11
  g2. \breathe f4-. | % 12
  ees4-.\< c8-. ees4-. d8-. c4-. | % 13
  c4-. d8.-. ees16-. f2 | % 14
  f8-. ees4-. d8-. c2 | % 15
  b,2.\! \breathe c4-. | % 16
  \break
  \mark \default c4-.\mf bes,4-. g,4-. aes,8-. g,8-. | % 17
  aes,8-. c16-. d16-. ees4-. f2 | % 18
  f4-. g4-. f8.-. ees16-. g4-. | % 19
  g2. \breathe f4-. | % 20
  ees4-.\< c8-. ees4-. d8-. c4-. | % 21
  c4-. d8.-. ees16-. f2 | % 22
  f8-. ees4-. d8-. c2 | % 23
  b,2.\! \breathe c4-. | % 24
  \break
  \mark \default c4-.\f bes,4-. g,4-. aes,8-. g,8-. | % 25
  aes,8-. c16-. d16-. ees4-. f2 | % 26
  f4-. g4-. f8.-. ees16-. g4-. | % 27
  g2. \breathe f4-. | % 28
  g4-.\> f4-. d8-. d16-. f16-. ees4-. | % 29
  f4-. f8-. aes8-. g4-. ees4-. | % 30
  d4-.^\markup { \italic "rit." } b,4-. aes,8.-. c16-. c4-. | % 31
  c1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key gis \minor \tempo "Jig tempo" 4. = 44 \mark \default r8 dis8-.\mf dis8-. r8 dis8-. dis8-. r2. | % 1
  r8 dis8-. dis8-. r8 dis8-. dis8-. r2. | % 2
  r8 e8-. e8-. r8 e8-. e8-. r2. | % 3
  r8 e8-. e8-. r8 e8-. e8-. r2. | % 4
  r8 dis8-. dis8-. r8 dis8-. dis8-. r2. | % 5
  r8 b,8-. b,8-. r8 b,8-. b,8-. r2. | % 6
  r8 ais,8-. ais,8-. r8 ais,8-. ais,8-. r2. | % 7
  r8 b,8-. b,8-. r8 b,8-. b,8-. r2. | % 8
  \break
  \mark \default gis4\mp gis4 gis4 e4 e4 gis4 | % 9
  dis4 dis4 dis4 dis4 dis4 dis4 \breathe | % 10
  fisis4 fisis4 fisis4 ais4 ais4 fisis4 | % 11
  ais4 ais4 ais4 fisis4 fisis4 fisis4 \breathe | % 12
  gis4\< gis4 gis4 gis4 gis4 gis4 | % 13
  gis4 gis4 gis4 gis4 gis4 gis4 \breathe | % 14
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
  \mark \default fisis4\mf fisis4 fisis4 ais4 ais4 fisis4 | % 25
  ais4 ais4 ais4 fisis4 fisis4 fisis4 | % 26
  gis4 gis4 gis4 gis4 gis4 gis4 \breathe | % 27
  gis4 gis4 gis4 gis4 gis4 gis4 | % 28
  gis4\> gis4 gis4 e4 e4 e4 | % 29
  ais4 ais4 ais4 ais4 ais4 fis4 \breathe | % 30
  fisis4^\markup { \italic "rit." } fisis4 fisis4 fisis4 fisis4 fisis4 | % 31
  dis4\!\mp dis4 dis4 dis4 dis4 dis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \phrygian \tempo "Easy swing" 4 = 114 \mark \default r4 f4-.\mf r4 f4-. | % 1
  f4.-- f8-. r2 | % 2
  r4 f4-. r4 f4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 f4-. r4 f4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 f4-. r4 f4-. | % 7
  f4.-- f8-. r2 | % 8
  \break
  \mark \default f2--\mp f2-- | % 9
  a4 a4 a2-- | % 10
  bes2-- bes4 bes4 | % 11
  g4 g4 g4 bes4 | % 12
  f1--\< \breathe | % 13
  f2-- f4 f4 | % 14
  f4 f4 f2-- | % 15
  f2--\! f4 f4 | % 16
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
  \mark \default f4\mf f4 f4 f4 | % 25
  f4 f4 f2-- | % 26
  ees2-- ees4 ees4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  f1--\> \breathe | % 29
  e2-- e4 e4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key g \minor \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default bes1~--\mp bes4 | % 9
  a1~-- a4 | % 10
  bes1~-- bes4 \breathe | % 11
  a1~-- a4 | % 12
  bes1~--\< bes4 | % 13
  g1~-- g4 \breathe | % 14
  g1~-- g4 | % 15
  fis1~--\! fis4 | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default g4\mf a4 f4 g2 \breathe | % 17
  f4 ees4 ees4 f8 ees8 ees4 | % 18
  ees4 g4 ees4 f4 ees4 | % 19
  fis4 a4 a4 g2 \breathe | % 20
  g2\< ees4 f2 | % 21
  ees4 f8 f8 a4 bes2 | % 22
  bes4 d'4 f'4 d'4 ees'4 \breathe | % 23
  fis'4\! g'8 fis'4 d'8 bes2 | % 24
  \break
  \mark \default g,2.\f f,2 | % 25
  f,4 ees,4 f,4 g,2 \breathe | % 26
  g,2 a,4 a,2 | % 27
  a,4 bes,4 a,4 c4 bes,4 | % 28
  bes,4\> c4 c4 bes,4 d4 \breathe | % 29
  ees4 f4 d4 d4 f4 | % 30
  fis2^\markup { \italic "rit." } g2. | % 31
  g1~\!\mp g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Moderato" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default cis'2.\mp a4-. | % 9
  a4-. fis4-. e2 | % 10
  dis4-. fis4-. a8.-. b16-. cis'4-. | % 11
  dis'2 cis'4. bis8-. \breathe | % 12
  e4-.\< dis8-. dis8-. fis4-. gis4-. | % 13
  \tuplet 3/2 { a8-. fis8-. e8-. } dis4-. dis2 | % 14
  dis4-. fis4-. fis4. gis8-. | % 15
  \tuplet 3/2 { gis4-.\! bis8-. } cis'4-. bis2 \breathe | % 16
  \break
  \mark \default cis'2.\mf a4-. | % 17
  a4-. fis4-. e2 | % 18
  dis4-. fis4-. a8.-. b16-. cis'4-. | % 19
  dis'2 cis'4. bis8-. \breathe | % 20
  e4-.\< dis8-. dis8-. fis4-. gis4-. | % 21
  \tuplet 3/2 { a8-. fis8-. e8-. } dis4-. dis2 | % 22
  dis4-. fis4-. fis4. gis8-. | % 23
  \tuplet 3/2 { gis4-.\! bis8-. } cis'4-. bis2 \breathe | % 24
  \break
  \mark \default cis2.\f a,4-. | % 25
  a,4-. fis,4-. e,2 | % 26
  dis,4-. fis,4-. a,8.-. b,16-. cis4-. | % 27
  dis2 cis4. bis,8-. \breathe | % 28
  cis4-.\> b,8-. dis4-. e8-. fis4-. | % 29
  fis4-. e4-. dis4-. fis4-. | % 30
  gis4-.^\markup { \italic "rit." } fis4-. gis4-. \tuplet 3/2 { e8-. cis8-. cis8-. } | % 31
  cis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Allegro maestoso" 2 = 54 \mark \default d2.\f d4 | % 1
  d4. d4 d4. | % 2
  d2. d4 | % 3
  f4. f4 f4. | % 4
  f4 f2 \breathe f4 | % 5
  f4. f4 f4. | % 6
  f2. f4 | % 7
  d1 | % 8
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
  \tempo "Più mosso" 2 = 58 \mark \default f2-- f2-- | % 17
  f1-- | % 18
  aes2-- aes4 f4 | % 19
  f4 f4 f2-- | % 20
  ees1--\< | % 21
  bes2-- \breathe bes4 g4 | % 22
  bes4 bes4 g2-- | % 23
  aes2--\! aes4 aes4 | % 24
  \break
  \mark \default f4\ff f4 f4 f4 | % 25
  f1-- | % 26
  ees2-- ees4 ees4 \breathe | % 27
  ees4 ees4 g2-- | % 28
  bes1--\> | % 29
  g2-- ees4 ees4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

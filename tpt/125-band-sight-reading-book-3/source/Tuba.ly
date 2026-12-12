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

\bookpart {  \header { title = "No. 1" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Easy swing" 4 = 124 \mark \default e,4--\mf g,4-- b,4-- fis,4-- | % 1
  c4-- g,4-- c4-- c4-- | % 2
  a,4-- c4-- e,4-- b,4-- | % 3
  e,4-- b,4-- e,4-- fis,4-- \breathe | % 4
  b,4-- dis,4-- fis,4-- c4-- | % 5
  e,4-- b,4-- e,4-- fis,4-- | % 6
  dis,4-- dis,4-- fis,4-- e,4-- | % 7
  e,4-- b,4-- e,4-- b,4-- | % 8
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
  \key e \minor \mark \default e,4--\f g,4-- b,4-- fis,4-- | % 17
  a,4-- e,4-- a,4-- b,4-- | % 18
  a,4-- c4-- e,4-- b,4-- | % 19
  b,4-- fis,4-- b,4-- c4-- \breathe | % 20
  b,4--\< dis,4-- fis,4-- c4-- | % 21
  c4-- g,4-- c4-- c4-- | % 22
  a,4-- c4-- e,4-- b,4-- | % 23
  b,4--\! fis,4-- b,4-- fis,4-- \breathe | % 24
  \break
  \mark \default e,4--\mf g,4-- b,4-- fis,4-- | % 25
  c4-- g,4-- c4-- c4-- | % 26
  d,4-- fis,4-- a,4-- e,4-- | % 27
  b,4-- d,4-- b,4-- c4-- \breathe | % 28
  c4--\> e,4-- g,4-- c4-- | % 29
  d,4-- a,4-- d,4-- e,4-- | % 30
  dis,4--^\markup { \italic "rit." } dis,4-- fis,4-- e,4-- | % 31
  e,4--\!\mp b,4-- e,4-- b,4-- | % 32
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
  \mark \default g,4--\mf r2 | % 9
  fis,4-- r2 | % 10
  e,4-- r2 | % 11
  a,4-- r2 | % 12
  e,4--\< r2 | % 13
  d,4-- r2 | % 14
  fis,4-- r2 | % 15
  fis,4--\! r2 | % 16
  \break
  \tempo "Più mosso" 4 = 131 \mark \default e,4--\f r2 | % 17
  d,4-- r2 | % 18
  g,4-- r2 | % 19
  cis4-- r2 | % 20
  a,4--\< r2 | % 21
  e,4-- r2 | % 22
  fis,4-- r2 | % 23
  fis,4--\! r2 | % 24
  \break
  \mark \default e,2.\mf | % 25
  g,4 g,2 | % 26
  a,4 a,4 a,4 | % 27
  fis,2 fis,4 | % 28
  a,2\> a,4 | % 29
  fis,2 \breathe fis,4 | % 30
  b,2^\markup { \italic "rit." } b,4 | % 31
  g,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \minor \tempo "Adagio" 4 = 64 \mark \default b,2.--\p | % 1
  a,2.-- | % 2
  g,2.-- \breathe | % 3
  fis,2.-- | % 4
  b,2.-- | % 5
  e,2.-- \breathe | % 6
  g,2.-- | % 7
  fis,2.-- | % 8
  \break
  \mark \default d,4--\mp d,4-- fis,4-- \breathe | % 9
  a,4-- e,4-- e,4-- | % 10
  b,4-- b,4-- d,4-- | % 11
  fis,4-- cis4-- cis4-- \breathe | % 12
  b,4--\< d,4-- fis,4-- | % 13
  g,4-- b,4-- b,4-- | % 14
  g,4-- b,4-- d,4-- \breathe | % 15
  fis,4--\! cis4-- cis4-- | % 16
  \break
  \mark \default d,4--\mf d,4-- fis,4-- | % 17
  a,4-- e,4-- e,4-- \breathe | % 18
  b,4-- b,4-- d,4-- | % 19
  fis,4-- cis4-- cis4-- | % 20
  b,4--\< d,4-- fis,4-- \breathe | % 21
  g,4-- b,4-- b,4-- | % 22
  g,4-- b,4-- d,4-- | % 23
  fis,4--\! cis4-- cis4-- \breathe | % 24
  \break
  \mark \default b,4--\f d,4-- fis,4-- | % 25
  a,4-- e,4-- e,4-- | % 26
  g,4-- b,4-- d,4-- \breathe | % 27
  fis,4-- cis4-- cis4-- | % 28
  b,4--\> d,4-- fis,4-- | % 29
  e,4-- b,4-- b,4-- \breathe | % 30
  fis,4--^\markup { \italic "rit." } ais,4-- cis4-- | % 31
  b,4--\!\mp fis,4-- fis,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \minor \tempo "Allegro maestoso" 2 = 46 \mark \default d,8\f d,4. d,2 | % 1
  bes,8 bes,4. bes,2 | % 2
  e,8 e,4. e,2 \breathe | % 3
  d,4 d,4 d,2 | % 4
  a,8 a,4. a,2 | % 5
  d,2 d,2 \breathe | % 6
  a,2 a,4 a,4 | % 7
  d,1 | % 8
  \break
  \key f \major \mark \default f,2--\mp c2-- \breathe | % 9
  d,2-- a,2-- | % 10
  g,2-- d,2-- | % 11
  c2-- g,2-- \breathe | % 12
  f,2--\< c2-- | % 13
  g,2-- d,2-- | % 14
  f,2-- a,2-- \breathe | % 15
  f,2--\! c2-- | % 16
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
  \mark \default d,4-.\ff r4 a,4-. r4 | % 25
  bes,4-. r4 f,4-. r4 | % 26
  e,4-. r4 g,4-. r4 | % 27
  c4-. r4 g,4-. r4 | % 28
  bes,4-.\> r4 f,4-. r4 | % 29
  bes,4-. r4 d,4-. r4 | % 30
  a,4-.^\markup { \italic "rit." } r4 e,4-. r4 | % 31
  d,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \dorian \tempo "Allegretto" 4 = 90 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default d,4-.\mp r4 a,4-. r4 | % 9
  e,4-. r4 b,4-. r4 | % 10
  g,4-. r4 d,4-. r4 | % 11
  c4-. r4 g,4-. r4 | % 12
  d,4-.\< r4 a,4-. r4 | % 13
  g,4-. r4 b,4-. r4 | % 14
  g,4-. r4 d,4-. r4 | % 15
  c4-.\! r4 g,4-. r4 | % 16
  \break
  \mark \default d,4--\mf f,4-- a,4-- e,4-- | % 17
  e,4-- b,4-- b,4-- f,4-- | % 18
  g,4-- b,4-- d,4-- a,4-- \breathe | % 19
  c4-- g,4-- g,4-- c4-- | % 20
  d,4--\< f,4-- a,4-- e,4-- | % 21
  g,4-- b,4-- b,4-- a,4-- \breathe | % 22
  g,4-- b,4-- d,4-- a,4-- | % 23
  c4--\! g,4-- g,4-- c4-- | % 24
  \break
  \mark \default d,2--\f a,2-- \breathe | % 25
  e,2-- b,2-- | % 26
  g,2-- d,2-- | % 27
  c2-- g,2-- \breathe | % 28
  d,2--\> a,2-- | % 29
  g,2-- d,2-- | % 30
  c2--^\markup { \italic "rit." } g,2-- \breathe | % 31
  d,2--\!\mp a,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \mixolydian \tempo "Latin groove" 4 = 110 \mark \default d,4.--\mf a,8-. d,4.-- e,8-. | % 1
  b,4.-- fis,8-. b,4-- c4-- | % 2
  e,4.-- g,8-. e,4.-- fis,8-. | % 3
  d,4.-- a,8-. d,4-- e,4-- \breathe | % 4
  a,4.-- e,8-. a,4.-- b,8-. | % 5
  d,4.-- a,8-. d,4-- e,4-- | % 6
  a,4.-- e,8-. a,4.-- b,8-. | % 7
  d,4.-- a,8-. d,4-- e,4-- | % 8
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
  \tempo "Più mosso" 4 = 118 \mark \default a,4.-- e,8-. a,4.-- b,8-. | % 17
  a,4.-- e,8-. a,4-- b,4-- | % 18
  a,4.-- e,8-. a,4.-- b,8-. | % 19
  a,4.-- e,8-. a,4-- b,4-- \breathe | % 20
  a,4.--\< e,8-. a,4.-- b,8-. | % 21
  a,4.-- e,8-. a,4-- b,4-- | % 22
  g,4.-- d,8-. g,4.-- a,8-. | % 23
  a,4.--\! e,8-. a,4-- b,4-- \breathe | % 24
  \break
  \mark \default d,4.--\f a,8-. d,4.-- e,8-. | % 25
  b,4.-- fis,8-. b,4-- c4-- | % 26
  e,4.-- g,8-. e,4.-- fis,8-. | % 27
  d,4.-- a,8-. d,4-- e,4-- \breathe | % 28
  g,4.--\> d,8-. g,4.-- a,8-. | % 29
  e,4.-- b,8-. e,4-- fis,4-- | % 30
  a,4.--^\markup { \italic "rit." } e,8-. a,4.-- b,8-. | % 31
  d,4.--\!\mp a,8-. d,4-- e,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Rock" 4 = 112 \mark \default a,8->\mf a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 1
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 2
  f,8-> f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 3
  b,8-> b,8-. b,8-. b,8-. b,8-> d,8-. b,8-. c8-. \breathe | % 4
  c8-> c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 5
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 6
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. f,8-. | % 7
  c8-> c8-. c8-. c8-. c8-> e,8-. c8-. c8-. | % 8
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
  \key a \minor \mark \default e,8->\f e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. f,8-. | % 17
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. f,8-. | % 18
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 19
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. \breathe | % 20
  d,8->\< d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 21
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. | % 22
  d,8-> d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 23
  e,8->\! e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. f,8-. \breathe | % 24
  \break
  \mark \default a,8->\ff a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 25
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 26
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 27
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. \breathe | % 28
  f,8->\> f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 29
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. | % 30
  gis,8->^\markup { \italic "rit." } gis,8-. gis,8-. gis,8-. gis,8-> gis,8-. b,8-. a,8-. | % 31
  a,8->\!\mp a,8-. a,8-. a,8-. a,8-> e,8-. a,8-. b,8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 72 \mark \default g,1--\p | % 1
  c1-- | % 2
  a,1-- \breathe | % 3
  bes,1-- | % 4
  ees,1-- | % 5
  c1-- \breathe | % 6
  d,1-- | % 7
  d,1-- | % 8
  \break
  \mark \default g,4-.\mp r4 d,4-. r4 | % 9
  c4-. r4 g,4-. r4 | % 10
  f,4-. r4 c4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  c4-. r4 g,4-. r4 | % 14
  d,4-. r4 a,4-. r4 | % 15
  d,4-.\! r4 a,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default g,4--\mf bes,4-- d,4-- a,4-- | % 17
  c4-- g,4-- g,4-- c4-- | % 18
  f,4-- a,4-- c4-- g,4-- \breathe | % 19
  bes,4-- f,4-- f,4-- c4-- | % 20
  ees,4--\< g,4-- bes,4-- f,4-- | % 21
  c4-- g,4-- g,4-- c4-- \breathe | % 22
  d,4-- fis,4-- a,4-- ees,4-- | % 23
  d,4--\! a,4-- a,4-- ees,4-- | % 24
  \break
  \mark \default g,2--\f \breathe d,2-- | % 25
  c2-- g,2-- | % 26
  a,2-- c2-- \breathe | % 27
  bes,2-- f,2-- | % 28
  ees,2--\> bes,2-- | % 29
  c2-- \breathe g,2-- | % 30
  d,2--^\markup { \italic "rit." } a,2-- | % 31
  g,2--\!\mp d,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \mixolydian \tempo "Moderato" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default g,4-.\mp r4 d,4-. r4 | % 9
  d,4-. r4 a,4-. r4 | % 10
  c4-. r4 g,4-. r4 | % 11
  f,4-. r4 c4-. r4 | % 12
  g,4-.\< r4 d,4-. r4 | % 13
  d,4-. r4 a,4-. r4 | % 14
  c4-. r4 g,4-. r4 | % 15
  f,4-.\! r4 c4-. r4 | % 16
  \break
  \mark \default g,4--\mf b,4-- d,4-- a,4-- | % 17
  d,4-- a,4-- a,4-- e,4-- | % 18
  c4-- e,4-- g,4-- c4-- | % 19
  f,4-- c4-- c4-- g,4-- \breathe | % 20
  g,4--\< b,4-- d,4-- a,4-- | % 21
  d,4-- a,4-- a,4-- e,4-- | % 22
  c4-- e,4-- g,4-- c4-- | % 23
  f,4--\! c4-- c4-- g,4-- \breathe | % 24
  \break
  \mark \default g,2--\f d,2-- | % 25
  d,2-- a,2-- | % 26
  c2-- g,2-- | % 27
  f,2-- \breathe c2-- | % 28
  g,2--\> d,2-- | % 29
  c2-- g,2-- | % 30
  f,2--^\markup { \italic "rit." } c2-- \breathe | % 31
  g,2--\!\mp d,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro moderato" 4 = 102 \mark \default c2--\mf g,2-- | % 1
  g,2-- d,2-- | % 2
  g,2-- d,2-- | % 3
  c2-- \breathe g,2-- | % 4
  aes,2-- ees,2-- | % 5
  b,2-- d,2-- | % 6
  b,2-- d,2-- \breathe | % 7
  c2-- g,2-- | % 8
  \break
  \key ees \major \mark \default ees,4-.\mp r4 bes,4-. r4 | % 9
  c4-. r4 g,4-. r4 | % 10
  f,4-. r4 c4-. r4 | % 11
  ees,4-. r4 g,4-. r4 | % 12
  bes,4-.\< r4 f,4-. r4 | % 13
  ees,4-. r4 bes,4-. r4 | % 14
  aes,4-. r4 ees,4-. r4 | % 15
  ees,4-.\! r4 bes,4-. r4 | % 16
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
  \mark \default c4--\f ees,4-- g,4-- c4-- | % 25
  aes,4-- ees,4-- ees,4-- bes,4-- | % 26
  bes,4-- d,4-- f,4-- c4-- | % 27
  g,4-- bes,4-- bes,4-- aes,4-- \breathe | % 28
  aes,4--\> c4-- ees,4-- bes,4-- | % 29
  bes,4-- f,4-- f,4-- c4-- | % 30
  b,4--^\markup { \italic "rit." } b,4-- d,4-- c4-- | % 31
  c4--\!\mp g,4-- g,4-- c4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \dorian \tempo "Moderato" 2 = 52 \mark \default g,2.\f g,4 | % 1
  bes,2 bes,4 bes,4 | % 2
  a,2. a,4 | % 3
  c2 \breathe c4 c4 | % 4
  g,2. g,4 | % 5
  bes,4 bes,4 bes,4 bes,4 | % 6
  d,2 d,2 \breathe | % 7
  g,1 | % 8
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
  \mark \default c4-- e,4-- g,4-- c4-- | % 17
  a,4-- e,4-- e,4-- bes,4-- | % 18
  d,4-- f,4-- a,4-- e,4-- | % 19
  g,4-- d,4-- d,4-- a,4-- \breathe | % 20
  d,4--\< f,4-- a,4-- e,4-- | % 21
  g,4-- d,4-- d,4-- a,4-- | % 22
  a,4-- c4-- e,4-- bes,4-- | % 23
  d,4--\! a,4-- a,4-- e,4-- \breathe | % 24
  \break
  \mark \default bes,4-.\ff r4 d,4-. r4 | % 25
  bes,4-. r4 f,4-. r4 | % 26
  c4-. r4 g,4-. r4 | % 27
  a,4-. r4 e,4-. r4 | % 28
  c4-.\> r4 g,4-. r4 | % 29
  a,4-. r4 e,4-. r4 | % 30
  d,4-.^\markup { \italic "rit." } r4 a,4-. r4 | % 31
  g,4-.\!\mp r4 d,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \mixolydian \tempo "Andante" 4 = 58 \mark \default f,1--\p | % 1
  f,1-- \breathe | % 2
  bes,1-- | % 3
  g,1-- \breathe | % 4
  c1-- | % 5
  f,1-- \breathe | % 6
  ees,1-- | % 7
  f,1-- | % 8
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
  \tempo "Più mosso" 4 = 62 \mark \default c4--\f ees,4-- g,4-- c4-- | % 17
  f,4-- c4-- c4-- g,4-- \breathe | % 18
  bes,4-- d,4-- f,4-- c4-- | % 19
  g,4-- d,4-- d,4-- a,4-- \breathe | % 20
  ees,4--\< ees,4-- g,4-- f,4-- | % 21
  f,4-- c4-- c4-- g,4-- \breathe | % 22
  bes,4-- d,4-- f,4-- c4-- | % 23
  c4--\! g,4-- g,4-- c4-- \breathe | % 24
  \break
  \mark \default f,2.\mf f,4 | % 25
  d,4 d,2 d,4 \breathe | % 26
  c2 c2 | % 27
  d,4 d,2 d,4 \breathe | % 28
  bes,2.\> bes,4 | % 29
  g,2. g,4 \breathe | % 30
  ees,2.^\markup { \italic "rit." } ees,4 | % 31
  f,1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Andante" 4 = 76 \mark \default b,1--\p | % 1
  g,1-- | % 2
  e,1-- \breathe | % 3
  fis,1-- | % 4
  b,1-- | % 5
  g,1-- \breathe | % 6
  e,1-- | % 7
  fis,1-- | % 8
  \break
  \mark \default b,4-.\mp r4 fis,4-. r4 | % 9
  g,4-. r4 d,4-. r4 | % 10
  e,4-. r4 b,4-. r4 | % 11
  fis,4-. r4 cis4-. r4 | % 12
  b,4-.\< r4 fis,4-. r4 | % 13
  g,4-. r4 d,4-. r4 | % 14
  g,4-. r4 b,4-. r4 | % 15
  fis,4-.\! r4 cis4-. r4 | % 16
  \break
  \mark \default b,4--\mf d,4-- fis,4-- cis4-- | % 17
  g,4-- d,4-- d,4-- a,4-- | % 18
  e,4-- g,4-- b,4-- fis,4-- \breathe | % 19
  fis,4-- cis4-- cis4-- g,4-- | % 20
  b,4--\< d,4-- fis,4-- cis4-- | % 21
  g,4-- d,4-- d,4-- a,4-- \breathe | % 22
  g,4-- g,4-- b,4-- a,4-- | % 23
  fis,4--\! cis4-- cis4-- g,4-- | % 24
  \break
  \mark \default b,2--\f \breathe fis,2-- | % 25
  g,2-- d,2-- | % 26
  g,2-- b,2-- \breathe | % 27
  fis,2-- cis2-- | % 28
  b,2--\> fis,2-- | % 29
  g,2-- \breathe d,2-- | % 30
  fis,2--^\markup { \italic "rit." } cis2-- | % 31
  b,2--\!\mp fis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Straight eighths" 4 = 124 \mark \default c,8->\mf c,8-. c8-. c,8-. c,8-> c,8-. g,,8-. d,8-. | % 1
  f,8-> f,8-. f,8-. f,8-. f,8-> c,8-. f,8-. g,8-. | % 2
  c,8-> c,8-. c8-. c,8-. c,8-> c,8-. g,,8-. d,8-. | % 3
  ees,8-> ees,8-. ees,8-. ees8-. ees,8-> bes,,8-. ees,8-. f,8-. | % 4
  aes,,8-> aes,,8-. aes,8-. aes,,8-. aes,,8-> aes,,8-. ees,8-. bes,,8-. \breathe | % 5
  f,8-> f,8-. f,8-. f,8-. f,8-> c,8-. f,8-. g,8-. | % 6
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. aes,8-. | % 7
  c,8-> c,8-. c,8-. c8-. c,8-> g,,8-. c,8-. d,8-. | % 8
  \break
  \key ees \major \mark \default ees,8->\mp ees,8-. ees8-. ees,8-. ees,8-> ees,8-. bes,,8-. f,8-. | % 9
  aes,8-> aes,8-. aes,8-. aes,8-. aes,8-> ees,8-. aes,8-. bes,8-. \breathe | % 10
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 11
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> f,8-. bes,8-. c8-. | % 12
  ees8->\< ees8-. ees8-. ees8-. ees8-> ees8-. bes,8-. ees8-. | % 13
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> f,8-. bes,8-. c8-. | % 14
  ees8-> ees8-. ees8-. ees8-. ees8-> ees8-. bes,8-. ees8-. \breathe | % 15
  ees8->\! ees8-. ees8-. ees8-. ees8-> bes,8-. ees8-. ees8-. | % 16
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
  \mark \default c,8->\ff c,8-. c8-. c,8-. c,8-> c,8-. g,,8-. d,8-. | % 25
  f,8-> f,8-. f,8-. f,8-. f,8-> c,8-. f,8-. g,8-. | % 26
  c,8-> c,8-. c8-. c,8-. c,8-> c,8-. g,,8-. d,8-. | % 27
  ees,8-> ees,8-. ees,8-. ees8-. ees,8-> bes,,8-. ees,8-. f,8-. | % 28
  aes,8->\> aes,8-. aes,8-. aes,8-. aes,8-> aes,8-. ees,8-. bes,8-. \breathe | % 29
  f,8-> f,8-. f,8-. f,8-. f,8-> c,8-. f,8-. g,8-. | % 30
  g,8->^\markup { \italic "rit." } g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. aes,8-. | % 31
  c,8->\!\mp c,8-. c,8-. c8-. c,8-> g,,8-. c,8-. d,8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \mixolydian \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c4-.\mp r4 g,4-. r4 | % 9
  g,4-. r4 d,4-. r4 | % 10
  f,4-. r4 c,4-. r4 | % 11
  bes,,4-. r4 f,4-. r4 | % 12
  c,4-.\< r4 g,,4-. r4 | % 13
  g,,4-. r4 d,4-. r4 | % 14
  f,4-. r4 c,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default c4--\mf e4-- g,4-- d4-- | % 17
  g,4-- d,4-- d,4-- a,4-- | % 18
  f,4-- a,4-- c,4-- g,4-- | % 19
  bes,,4-- f,4-- f,4-- c,4-- \breathe | % 20
  c,4--\< e,4-- g,,4-- d,4-- | % 21
  g,,4-- d,4-- d,4-- a,,4-- | % 22
  f,4-- a,4-- c,4-- g,4-- | % 23
  bes,4--\! f,4-- f,4-- c4-- \breathe | % 24
  \break
  \mark \default c2--\f g,2-- | % 25
  g,2-- d,2-- | % 26
  f,2-- c,2-- | % 27
  bes,,2-- \breathe f,2-- | % 28
  c,2--\> g,,2-- | % 29
  f,2-- c,2-- | % 30
  bes,2--^\markup { \italic "rit." } f,2-- \breathe | % 31
  c2--\!\mp g,2-- | % 32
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
  \mark \default d,8-.\f r8 a,,8-. r8 | % 9
  bes,,8-. r8 f,8-. r8 | % 10
  c,8-. r8 g,,8-. r8 | % 11
  f,8-. r8 c,8-. r8 | % 12
  bes,,8-.\< r8 f,8-. r8 | % 13
  g,,8-. r8 d,8-. r8 | % 14
  d,8-. r8 a,,8-. r8 | % 15
  a,,8-.\! r8 e,8-. r8 | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default d,8-. r8 a,,8-. r8 | % 17
  d,8-. r8 a,,8-. r8 | % 18
  bes,,8-. r8 f,8-. r8 | % 19
  a,8-. r8 e,8-. r8 | % 20
  d8-.\< r8 a,8-. r8 | % 21
  a,8-. r8 e,8-. r8 | % 22
  bes,,8-. r8 f,8-. r8 | % 23
  a,8-.\! r8 e,8-. r8 | % 24
  \break
  \mark \default d8-.\ff r8 a,8-. r8 | % 25
  a,8-. r8 e,8-. r8 | % 26
  d8-. r8 a,8-. r8 | % 27
  a,8-. r8 e,8-. r8 | % 28
  bes,,8-.\> r8 f,8-. r8 | % 29
  g,8-. r8 d,8-. r8 | % 30
  a,8-.^\markup { \italic "rit." } r8 e,8-. r8 | % 31
  d8-.\!\mp r8 a,8-. r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Vivace" 4 = 96 \mark \default a,2--\mf e,2-- | % 1
  c2-- g,2-- | % 2
  d2-- a,2-- | % 3
  d2-- a,2-- \breathe | % 4
  a,2-- e,2-- | % 5
  e,2-- b,,2-- | % 6
  e,2-- b,,2-- | % 7
  a,2-- e,2-- | % 8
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
  \key a \minor \mark \default f,2-- c,2-- | % 17
  f,2-- c,2-- | % 18
  g,2-- d,2-- | % 19
  g,2-- d,2-- \breathe | % 20
  a,,2--\< e,2-- | % 21
  a,,2-- e,2-- | % 22
  f,2-- c,2-- | % 23
  e,2--\! b,,2-- \breathe | % 24
  \break
  \mark \default a,,4--\f c,4-- e,4-- b,,4-- | % 25
  c,4-- g,,4-- g,,4-- d,4-- | % 26
  d,4-- f,4-- a,,4-- e,4-- | % 27
  d,4-- a,,4-- a,,4-- e,4-- \breathe | % 28
  f,4--\> a,4-- c,4-- g,4-- | % 29
  d,4-- a,,4-- a,,4-- e,4-- | % 30
  gis,,4--^\markup { \italic "rit." } gis,,4-- b,,4-- a,,4-- | % 31
  a,,4--\!\mp e,4-- e,4-- b,,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \dorian \tempo "Adagio" 4 = 68 \mark \default a,,2.--\p | % 1
  d,2.-- | % 2
  g,2.-- | % 3
  a,,2.-- \breathe | % 4
  a,,2.-- | % 5
  b,,2.-- | % 6
  d,2.-- | % 7
  g,2.-- \breathe | % 8
  \break
  \mark \default a,,4--\mp c,4-- e,4-- | % 9
  d,4-- a,,4-- a,,4-- | % 10
  g,4-- b,4-- d,4-- | % 11
  a,,4-- e,4-- e,4-- \breathe | % 12
  a,,4--\< c,4-- e,4-- | % 13
  b,,4-- fis,4-- fis,4-- | % 14
  d,4-- fis,4-- a,,4-- | % 15
  g,,4--\! d,4-- d,4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 73 \mark \default a,,4--\mf c,4-- e,4-- | % 17
  d,4-- a,,4-- a,,4-- | % 18
  g,4-- b,4-- d,4-- | % 19
  a,,4-- e,4-- e,4-- \breathe | % 20
  a,,4--\< c,4-- e,4-- | % 21
  b,,4-- fis,4-- fis,4-- | % 22
  d,4-- fis,4-- a,,4-- | % 23
  g,,4--\! d,4-- d,4-- \breathe | % 24
  \break
  \mark \default a,,4--\f c,4-- e,4-- | % 25
  d,4-- a,,4-- a,,4-- | % 26
  g,4-- b,4-- d,4-- | % 27
  a,,4-- e,4-- e,4-- \breathe | % 28
  a,4--\> c4-- e,4-- | % 29
  b,,4-- fis,4-- fis,4-- | % 30
  g,4--^\markup { \italic "rit." } b,4-- d,4-- | % 31
  a,,4--\!\mp e,4-- e,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Allegro" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default fis,4-.\mp r4 cis,4-. r4 | % 9
  d4-. r4 a,4-. r4 | % 10
  b,4-. r4 fis,4-. r4 | % 11
  cis,4-. r4 gis,,4-. r4 | % 12
  fis,4-.\< r4 cis,4-. r4 | % 13
  d4-. r4 a,4-. r4 | % 14
  b,4-. r4 fis,4-. r4 | % 15
  cis,4-.\! r4 gis,,4-. r4 | % 16
  \break
  \mark \default fis,4--\mf a,4-- cis,4-- gis,4-- | % 17
  d4-- a,4-- a,4-- e4-- | % 18
  b,4-- d4-- fis,4-- cis4-- \breathe | % 19
  cis,4-- gis,,4-- gis,,4-- d,4-- | % 20
  fis,4--\< a,4-- cis,4-- gis,4-- | % 21
  d4-- a,4-- a,4-- e4-- \breathe | % 22
  b,4-- d4-- fis,4-- cis4-- | % 23
  cis,4--\! gis,,4-- gis,,4-- d,4-- | % 24
  \break
  \mark \default fis,2--\f cis,2-- \breathe | % 25
  d2-- a,2-- | % 26
  b,2-- fis,2-- | % 27
  cis,2-- gis,,2-- \breathe | % 28
  fis,2--\> cis,2-- | % 29
  b,,2-- fis,2-- | % 30
  cis,2--^\markup { \italic "rit." } gis,,2-- \breathe | % 31
  fis,2--\!\mp cis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \minor \tempo "Tempo di valse" 4 = 116 \mark \default f,4--\mp r2 | % 1
  f,4-- r2 | % 2
  c4-- r2 | % 3
  aes,4-- r2 | % 4
  aes,4-- r2 | % 5
  f,4-- r2 | % 6
  c,4-- r2 | % 7
  c,4-- r2 | % 8
  \break
  \key aes \major \mark \default aes,4--\mf r2 | % 9
  aes,4-- r2 | % 10
  bes,4-- r2 | % 11
  bes,4-- r2 | % 12
  ees4--\< r2 | % 13
  c,4-- r2 | % 14
  des,4-- r2 | % 15
  ees,4--\! r2 | % 16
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
  \mark \default f,2. | % 25
  des,2. | % 26
  bes,,2 bes,,4 | % 27
  aes,,4 aes,,4 aes,,4 | % 28
  des,4\> des,4 des,4 | % 29
  des,4 des,4 des,4 | % 30
  c,2^\markup { \italic "rit." } \breathe c,4 | % 31
  f,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Driving rock" 4 = 118 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees,8->\mp ees,8-. ees8-. ees,8-. ees,8-> ees,8-. bes,,8-. f,8-. | % 9
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> f,8-. bes,8-. c8-. | % 10
  c8-> c8-. c8-. c8-. c8-> c8-. g,8-. d8-. | % 11
  aes,8-> aes,8-. aes,8-. aes,8-. aes,8-> ees,8-. aes,8-. bes,8-. | % 12
  bes,8->\< bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. \breathe | % 13
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> f,8-. bes,8-. c8-. | % 14
  ees,8-> ees,8-. ees8-. ees,8-. ees,8-> ees,8-. bes,,8-. f,8-. | % 15
  f,8->\! f,8-. f,8-. f,8-. f,8-> c,8-. f,8-. g,8-. | % 16
  \break
  \mark \default bes,,8->\f bes,,8-. bes,8-. bes,,8-. bes,,8-> bes,,8-. f,8-. c,8-. | % 17
  c,8-> c,8-. c,8-. c8-. c,8-> g,,8-. c,8-. d,8-. \breathe | % 18
  ees,8-> ees,8-. ees8-. ees,8-. ees,8-> ees,8-. bes,,8-. f,8-. | % 19
  g,,8-> g,,8-. g,,8-. g,8-. g,,8-> d,8-. g,,8-. aes,,8-. | % 20
  bes,,8->\< bes,,8-. bes,8-. bes,,8-. bes,,8-> bes,,8-. f,8-. c,8-. | % 21
  c,8-> c,8-. c,8-. c8-. c,8-> g,,8-. c,8-. d,8-. | % 22
  ees,8-> ees,8-. ees8-. ees,8-. ees,8-> ees,8-. bes,,8-. f,8-. \breathe | % 23
  f,8->\! f,8-. f,8-. f,8-. f,8-> c,8-. f,8-. g,8-. | % 24
  \break
  \mark \default bes,,8->\ff bes,,8-. bes,8-. bes,,8-. bes,,8-> bes,,8-. f,8-. c,8-. | % 25
  bes,,8-> bes,,8-. bes,,8-. bes,8-. bes,,8-> f,8-. bes,,8-. c,8-. | % 26
  ees,8-> ees,8-. ees8-. ees,8-. ees,8-> ees,8-. bes,,8-. f,8-. | % 27
  c,8-> c,8-. c,8-. c8-. c,8-> g,,8-. c,8-. d,8-. \breathe | % 28
  ees,8->\> ees,8-. ees8-. ees,8-. ees,8-> ees,8-. bes,,8-. f,8-. | % 29
  c,8-> c,8-. c,8-. c8-. c,8-> g,,8-. c,8-. d,8-. | % 30
  f,8->^\markup { \italic "rit." } f,8-. f,8-. f,8-. f,8-> f,8-. c,8-. g,8-. | % 31
  bes,,8->\!\mp bes,,8-. bes,,8-. bes,8-. bes,,8-> f,8-. bes,,8-. c,8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \minor \tempo "Adagio" 4 = 60 \mark \default a,,2.--\pp | % 1
  a,,2.-- | % 2
  d,2.-- \breathe | % 3
  d,2.-- | % 4
  a,,2.-- | % 5
  a,,2.-- \breathe | % 6
  gis,,2.-- | % 7
  a,,2.-- | % 8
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
  \tempo "Più mosso" 4 = 64 \mark \default a,4-.\mp r4 e,4-. | % 17
  e,4-. r4 b,,4-. | % 18
  f,4-. r4 c,4-. | % 19
  d,4-. r4 a,,4-. | % 20
  a,4-.\< r4 e,4-. | % 21
  c,4-. r4 g,,4-. | % 22
  d,4-. r4 a,,4-. | % 23
  e,4-.\! r4 b,,4-. | % 24
  \break
  \mark \default a,2.--\p | % 25
  a,2.-- | % 26
  e,2.-- \breathe | % 27
  f,2.-- | % 28
  d,2.--\> | % 29
  g,2.-- | % 30
  e,2.--^\markup { \italic "rit." } \breathe | % 31
  a,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Moderato" 4 = 70 \mark \default d,2.--\p | % 1
  c,2.-- | % 2
  bes,,2.-- | % 3
  a,,2.-- \breathe | % 4
  d,2.-- | % 5
  g,,2.-- | % 6
  bes,,2.-- | % 7
  a,2.-- \breathe | % 8
  \break
  \mark \default d,4--\mp f,4-- a,,4-- | % 9
  c4-- g,4-- g,4-- | % 10
  bes,4-- d4-- f,4-- | % 11
  a,4-- e,4-- e,4-- \breathe | % 12
  d,4--\< f,4-- a,,4-- | % 13
  g,,4-- d,4-- d,4-- | % 14
  bes,,4-- d,4-- f,4-- | % 15
  a,4--\! e,4-- e,4-- \breathe | % 16
  \break
  \mark \default d,4--\mf f,4-- a,,4-- | % 17
  c4-- g,4-- g,4-- | % 18
  bes,4-- d4-- f,4-- | % 19
  a,4-- e,4-- e,4-- \breathe | % 20
  d,4--\< f,4-- a,,4-- | % 21
  g,,4-- d,4-- d,4-- | % 22
  bes,,4-- d,4-- f,4-- | % 23
  a,4--\! e,4-- e,4-- \breathe | % 24
  \break
  \mark \default d,4--\f f,4-- a,,4-- | % 25
  c,4-- g,,4-- g,,4-- | % 26
  bes,4-- d4-- f,4-- | % 27
  a,4-- e,4-- e,4-- \breathe | % 28
  d,4--\> f,4-- a,,4-- | % 29
  g,4-- d,4-- d,4-- | % 30
  a,,4--^\markup { \italic "rit." } cis,4-- e,4-- | % 31
  d,4--\!\mp a,,4-- a,,4-- | % 32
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
  \mark \default aes,4-.\mp r4 ees,4-. r4 | % 9
  f,4-. r4 c,4-. r4 | % 10
  g,,4-. r4 d,4-. r4 | % 11
  g,,4-. r4 d,4-. r4 | % 12
  aes,,4-.\< r4 ees,4-. r4 | % 13
  bes,,4-. r4 f,4-. r4 | % 14
  g,,4-. r4 d,4-. r4 | % 15
  c,4-.\! r4 g,,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 129 \mark \default bes,2--\mf f,2-- | % 17
  f,2-- c,2-- | % 18
  ees,2-- bes,,2-- | % 19
  ees,2-- bes,,2-- | % 20
  f,2--\< c,2-- \breathe | % 21
  aes,2-- ees,2-- | % 22
  g,2-- d,2-- | % 23
  c2--\! g,2-- | % 24
  \break
  \mark \default c,4--\f ees,4-- g,,4-- d,4-- | % 25
  f,4-- c,4-- c,4-- g,4-- \breathe | % 26
  c,4-- ees,4-- g,,4-- d,4-- | % 27
  aes,,4-- ees,4-- ees,4-- bes,,4-- | % 28
  bes,,4--\> d,4-- f,4-- c,4-- | % 29
  g,,4-- d,4-- d,4-- aes,,4-- | % 30
  c,4--^\markup { \italic "rit." } ees,4-- g,,4-- d,4-- \breathe | % 31
  f,4--\!\mp c,4-- c,4-- g,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \minor \tempo "Allegro" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default e,4-.\mp r4 b,,4-. r4 | % 9
  c,4-. r4 g,,4-. r4 | % 10
  a,,4-. r4 e,4-. r4 | % 11
  b,,4-. r4 fis,4-. r4 | % 12
  e,4-.\< r4 b,,4-. r4 | % 13
  c,4-. r4 g,,4-. r4 | % 14
  a,,4-. r4 e,4-. r4 | % 15
  b,,4-.\! r4 fis,4-. r4 | % 16
  \break
  \mark \default e,4--\mf g,4-- b,,4-- fis,4-- | % 17
  c,4-- g,,4-- g,,4-- d,4-- | % 18
  a,,4-- c,4-- e,4-- b,,4-- | % 19
  b,,4-- fis,4-- fis,4-- c,4-- \breathe | % 20
  e,4--\< g,4-- b,,4-- fis,4-- | % 21
  c,4-- g,,4-- g,,4-- d,4-- | % 22
  a,,4-- c,4-- e,4-- b,,4-- | % 23
  b,,4--\! fis,4-- fis,4-- c,4-- \breathe | % 24
  \break
  \mark \default e2--\f b,2-- | % 25
  c2-- g,2-- | % 26
  a,2-- e,2-- | % 27
  b,2-- \breathe fis,2-- | % 28
  g,2--\> b,2-- | % 29
  a,2-- e,2-- | % 30
  b,,2--^\markup { \italic "rit." } fis,2-- \breathe | % 31
  e,2--\!\mp b,,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 124 \mark \default g,4--\mf bes,4-- d,4-- a,4-- | % 1
  bes,4-- f,4-- bes,4-- c4-- | % 2
  f,4-- a,4-- c,4-- g,4-- | % 3
  bes,,4-- f,4-- bes,4-- c,4-- | % 4
  d,4-- fis,4-- a,,4-- ees,4-- \breathe | % 5
  g,4-- d,4-- g,4-- a,4-- | % 6
  d,4-- fis,4-- a,,4-- ees,4-- | % 7
  g,4-- d,4-- g,4-- d,4-- | % 8
  \break
  \mark \default g,4--\mp bes,4-- d,4-- a,4-- | % 9
  bes,4-- f,4-- bes,4-- c4-- \breathe | % 10
  f,4-- a,4-- c,4-- g,4-- | % 11
  f,4-- c,4-- f,4-- g,4-- | % 12
  bes,4--\< d4-- f,4-- c4-- | % 13
  ees4-- bes,4-- ees4-- ees4-- | % 14
  c4-- ees4-- g,4-- d4-- \breathe | % 15
  d4--\! a,4-- d4-- a,4-- | % 16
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
  \mark \default d,4--\mf fis,4-- a,,4-- ees,4-- | % 25
  g,4-- d,4-- g,4-- a,4-- | % 26
  d,4-- fis,4-- a,,4-- ees,4-- | % 27
  d,4-- a,,4-- d4-- ees,4-- | % 28
  ees,4--\> g,4-- bes,,4-- f,4-- \breathe | % 29
  f,4-- c,4-- f,4-- g,4-- | % 30
  d,4--^\markup { \italic "rit." } fis,4-- a,,4-- ees,4-- | % 31
  g,4--\!\mp d,4-- g,4-- d,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \dorian \tempo "Waltz" 4 = 136 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ees4--\mf r2 | % 9
  g,4-- r2 | % 10
  d,4-- r2 | % 11
  d,4-- r2 | % 12
  c,4--\< r2 | % 13
  c,4-- r2 | % 14
  d,4-- r2 | % 15
  d,4--\! r2 | % 16
  \break
  \mark \default f,4--\f r2 | % 17
  a,,4-- r2 | % 18
  g,,4-- r2 | % 19
  g,,4-- r2 | % 20
  d,4--\< r2 | % 21
  c,4-- r2 | % 22
  d,4-- r2 | % 23
  d,4--\! r2 | % 24
  \break
  \mark \default c,4\mf c,4 c,4 | % 25
  c,4 c,4 c,4 | % 26
  d,4 d,4 d,4 | % 27
  d,4 d,4 d,4 | % 28
  f,4\> f,4 f,4 | % 29
  d,4 d,4 d,4 | % 30
  g,2^\markup { \italic "rit." } g,4 \breathe | % 31
  c,2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \mixolydian \tempo "Andante" 4 = 70 \mark \default ees,,1--\p | % 1
  aes,,1-- | % 2
  des,1-- \breathe | % 3
  ees,1-- | % 4
  ees,1-- | % 5
  bes,,1-- \breathe | % 6
  aes,,1-- | % 7
  des,1-- | % 8
  \break
  \mark \default ees4-.\mp r4 bes,4-. r4 | % 9
  c4-. r4 ees4-. r4 | % 10
  des4-. r4 aes,4-. r4 | % 11
  ees,4-. r4 bes,,4-. r4 | % 12
  ees,4-.\< r4 bes,,4-. r4 | % 13
  bes,,4-. r4 f,4-. r4 | % 14
  aes,,4-. r4 ees,4-. r4 | % 15
  des,4-.\! r4 aes,,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default ees4--\mf g,4-- bes,4-- ees4-- | % 17
  c4-- ees4-- ees4-- des4-- | % 18
  des4-- f,4-- aes,4-- ees4-- \breathe | % 19
  ees,4-- bes,,4-- bes,,4-- f,4-- | % 20
  ees,4--\< g,4-- bes,,4-- f,4-- | % 21
  bes,,4-- f,4-- f,4-- c,4-- \breathe | % 22
  aes,,4-- c,4-- ees,4-- bes,,4-- | % 23
  des,4--\! aes,,4-- aes,,4-- ees,4-- | % 24
  \break
  \mark \default ees,2--\f bes,,2-- \breathe | % 25
  aes,2-- ees,2-- | % 26
  des2-- aes,2-- | % 27
  ees,2-- bes,,2-- \breathe | % 28
  ees,2--\> bes,,2-- | % 29
  bes,,2-- f,2-- | % 30
  f,2--^\markup { \italic "rit." } aes,2-- \breathe | % 31
  ees,2--\!\mp bes,,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Allegretto" 4 = 94 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default c4-.\mp r4 g,4-. r4 | % 9
  aes,4-. r4 ees,4-. r4 | % 10
  f,4-. r4 c,4-. r4 | % 11
  g,4-. r4 d,4-. r4 | % 12
  c4-.\< r4 g,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  f,4-. r4 c,4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default c4--\mf ees4-- g,4-- d4-- | % 17
  aes,4-- ees,4-- ees,4-- bes,4-- | % 18
  f,4-- aes,4-- c,4-- g,4-- | % 19
  g,4-- d,4-- d,4-- aes,4-- \breathe | % 20
  c4--\< ees4-- g,4-- d4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  f,4-- aes,4-- c,4-- g,4-- | % 23
  g,4--\! d,4-- d,4-- aes,4-- \breathe | % 24
  \break
  \mark \default c2--\f g,2-- | % 25
  aes,2-- ees,2-- | % 26
  f,2-- c,2-- | % 27
  g,2-- d,2-- \breathe | % 28
  c,2--\> g,,2-- | % 29
  f,2-- c,2-- | % 30
  g,2--^\markup { \italic "rit." } d,2-- | % 31
  c2--\!\mp g,2-- | % 32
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
  \key des \major \mark \default des4-.\mp r4 aes,4-. r4 | % 9
  des4-. r4 aes,4-. r4 | % 10
  ees,4-. r4 bes,,4-. r4 | % 11
  aes,4-. r4 ees,4-. r4 | % 12
  des4-.\< r4 aes,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  des4-. r4 aes,4-. r4 | % 15
  des4-.\! r4 aes,4-. r4 | % 16
  \break
  \key bes \minor \tempo "Più mosso" 4 = 64 \mark \default ees,4--\f ges,4-- bes,,4-- f,4-- | % 17
  ees,4-- bes,,4-- bes,,4-- f,4-- | % 18
  f,4-- a,4-- c,4-- ges,4-- \breathe | % 19
  f,4-- c,4-- c,4-- ges,4-- | % 20
  ges,4--\< bes,4-- des,4-- aes,4-- | % 21
  des,4-- aes,,4-- aes,,4-- ees,4-- \breathe | % 22
  ees,4-- ges,4-- bes,,4-- f,4-- | % 23
  f,4--\! c,4-- c,4-- ges,4-- | % 24
  \break
  \mark \default f,1\mf \breathe | % 25
  bes,,2 bes,,2 | % 26
  ees,1 | % 27
  f,2 \breathe f,2 | % 28
  ges,2\> ges,4 ges,4 | % 29
  aes,2 aes,4 aes,4 \breathe | % 30
  f,2.^\markup { \italic "rit." } f,4 | % 31
  bes,,1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Allegro moderato" 4 = 100 \mark \default f,2--\mf c,2-- | % 1
  des2-- aes,2-- | % 2
  bes,2-- f,2-- | % 3
  c,2-- g,,2-- \breathe | % 4
  f,2-- c,2-- | % 5
  des,2-- aes,,2-- | % 6
  c,2-- g,,2-- | % 7
  f,2-- c,2-- \breathe | % 8
  \break
  \key aes \major \mark \default aes,4-.\mp r4 ees,4-. r4 | % 9
  c4-. r4 g,4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  des4-. r4 aes,4-. r4 | % 12
  aes,4-.\< r4 ees,4-. r4 | % 13
  ees,4-. r4 bes,,4-. r4 | % 14
  aes,4-. r4 ees,4-. r4 | % 15
  aes,4-.\! r4 ees,4-. r4 | % 16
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
  \mark \default f,4--\f aes,4-- c,4-- g,4-- | % 25
  des4-- aes,4-- aes,4-- ees4-- | % 26
  bes,4-- des4-- f,4-- c4-- | % 27
  c,4-- g,,4-- g,,4-- des,4-- \breathe | % 28
  des,4--\> f,4-- aes,,4-- ees,4-- | % 29
  ees,4-- bes,,4-- bes,,4-- f,4-- | % 30
  c,4--^\markup { \italic "rit." } e,4-- g,,4-- des,4-- | % 31
  f,4--\!\mp c,4-- c,4-- g,4-- | % 32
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
  \mark \default e,4.\mp e,4. e,4. e,4. | % 9
  fis,4. fis,4. fis,4. fis,4. \breathe | % 10
  gis,4. gis,4. gis,4. gis,4. | % 11
  cis,4. cis,4. cis,4. cis,4. \breathe | % 12
  cis,4.\< cis,4. cis,4. cis,4. | % 13
  fis,4. fis,4. fis,4. fis,4. \breathe | % 14
  fis,2. fis,4. fis,4. | % 15
  gis,1.\! \breathe | % 16
  \break
  \tempo "Più mosso" 4. = 51 \mark \default cis,4.--\f gis,,4.-- r2. | % 17
  gis,,4.-- dis,4.-- r2. | % 18
  gis,,4.-- dis,4.-- r2. | % 19
  cis,4.-- gis,,4.-- r2. | % 20
  a,,4.--\< e,4.-- r2. | % 21
  gis,4.-- dis,4.-- r2. | % 22
  a,,4.-- e,4.-- r2. | % 23
  gis,4.--\! dis,4.-- r2. | % 24
  \break
  \mark \default gis,,4.--\mf dis,4.-- r2. | % 25
  cis,4.-- gis,,4.-- r2. | % 26
  fis,4.-- cis,4.-- r2. | % 27
  gis,4.-- dis,4.-- r2. | % 28
  a,4.--\> e,4.-- r2. | % 29
  b,4.-- fis,4.-- r2. | % 30
  gis,4.--^\markup { \italic "rit." } dis,4.-- r2. | % 31
  cis,4.--\!\mp gis,,4.-- r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \dorian \tempo "Adagio" 4 = 60 \mark \default e,1--\p | % 1
  cis,1-- | % 2
  d,1-- \breathe | % 3
  e,1-- | % 4
  e,1-- | % 5
  fis,1-- \breathe | % 6
  a,1-- | % 7
  d1-- | % 8
  \break
  \mark \default e,4-.\mp r4 b,,4-. r4 | % 9
  a,,4-. r4 e,4-. r4 | % 10
  d,4-. r4 a,,4-. r4 | % 11
  e,4-. r4 b,,4-. r4 | % 12
  e,4-.\< r4 b,,4-. r4 | % 13
  fis,4-. r4 cis,4-. r4 | % 14
  a,4-. r4 e,4-. r4 | % 15
  d4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default e,4--\mf g,4-- b,,4-- fis,4-- | % 17
  a,,4-- e,4-- e,4-- b,,4-- | % 18
  d,4-- fis,4-- a,,4-- e,4-- \breathe | % 19
  e,4-- b,,4-- b,,4-- fis,4-- | % 20
  e,4--\< g,4-- b,,4-- fis,4-- | % 21
  fis,4-- cis,4-- cis,4-- g,4-- \breathe | % 22
  a,4-- cis4-- e,4-- b,4-- | % 23
  d4--\! a,4-- a,4-- e4-- | % 24
  \break
  \mark \default e2--\f \breathe b,2-- | % 25
  a,2-- e,2-- | % 26
  d2-- a,2-- \breathe | % 27
  e2-- b,2-- | % 28
  e2--\> b,2-- | % 29
  fis,2-- \breathe cis,2-- | % 30
  d,2--^\markup { \italic "rit." } a,,2-- | % 31
  e,2--\!\mp b,,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \mixolydian \tempo "Moderato waltz" 4 = 112 \mark \default e,4--\mp r2 | % 1
  gis,,4-- r2 | % 2
  a,,4-- r2 | % 3
  cis,4-- r2 | % 4
  fis,4-- r2 | % 5
  fis,4-- r2 | % 6
  b,4-- r2 | % 7
  b,,4-- r2 | % 8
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
  \tempo "Più mosso" 4 = 120 \mark \default e,4--\f r2 | % 17
  gis,4-- r2 | % 18
  a,4-- r2 | % 19
  cis,4-- r2 | % 20
  a,,4--\< r2 | % 21
  cis,4-- r2 | % 22
  a,4-- r2 | % 23
  fis,4--\! r2 | % 24
  \break
  \mark \default e2.\mf | % 25
  b,2 b,4 | % 26
  b,2 b,4 | % 27
  fis,4 fis,2 | % 28
  a,4\> a,2 | % 29
  fis,4 fis,2 \breathe | % 30
  b,2^\markup { \italic "rit." } b,4 | % 31
  e,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Allegretto" 4 = 86 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees,4-.\mp r4 bes,,4-. r4 | % 9
  aes,,4-. r4 ees,4-. r4 | % 10
  des,4-. r4 aes,,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees,4-.\< r4 bes,,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  des4-. r4 aes,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees,4--\mf ges,4-- bes,,4-- f,4-- | % 17
  aes,,4-- ees,4-- ees,4-- bes,,4-- | % 18
  des,4-- f,4-- aes,,4-- ees,4-- | % 19
  bes,4-- f,4-- f,4-- ces4-- \breathe | % 20
  ees,4--\< ges,4-- bes,,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  des4-- f,4-- aes,4-- ees4-- | % 23
  bes,4--\! f,4-- f,4-- ces4-- \breathe | % 24
  \break
  \mark \default ees,2--\f bes,,2-- | % 25
  aes,,2-- ees,2-- | % 26
  des,2-- aes,,2-- | % 27
  bes,2-- \breathe f,2-- | % 28
  ees,2--\> bes,,2-- | % 29
  aes,2-- ees,2-- | % 30
  bes,,2--^\markup { \italic "rit." } f,2-- \breathe | % 31
  ees,2--\!\mp bes,,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \minor \tempo "Maestoso" 2 = 48 \mark \default b,,8\f b,,4 b,,4 b,,4. | % 1
  b,,4 b,,4 b,,2 | % 2
  e,8 e,4 e,4 e,4. | % 3
  fis,4 fis,4 fis,2 \breathe | % 4
  b,8 b,4 b,4 b,4. | % 5
  b,4 b,4 b,4 b,4 | % 6
  fis,8 fis,4 fis,4 fis,4. | % 7
  b,,1 \breathe | % 8
  \break
  \mark \default g,,2--\mp d,2-- | % 9
  fis,2-- cis,2-- | % 10
  fis,2-- cis,2-- | % 11
  g,2-- d,2-- \breathe | % 12
  b,2--\< fis,2-- | % 13
  fis,2-- cis,2-- | % 14
  g,2-- d,2-- | % 15
  fis,2--\! cis,2-- | % 16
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
  \mark \default b,,4-.\ff r4 fis,4-. r4 | % 25
  b,,4-. r4 fis,4-. r4 | % 26
  e,4-. r4 b,,4-. r4 | % 27
  fis,4-. r4 cis,4-. r4 | % 28
  g,4-.\> r4 d,4-. r4 | % 29
  a,4-. r4 e,4-. r4 | % 30
  fis,4-.^\markup { \italic "rit." } r4 cis,4-. r4 | % 31
  b,,4-.\!\mp r4 fis,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \mixolydian \tempo "Adagio" 4 = 64 \mark \default a,1--\p | % 1
  g,1-- | % 2
  g,1-- \breathe | % 3
  a,1-- | % 4
  b,,1-- | % 5
  d,1-- \breathe | % 6
  e,1-- | % 7
  a,1-- | % 8
  \break
  \mark \default a,4-.\mp r4 e,4-. r4 | % 9
  b,4-. r4 fis,4-. r4 | % 10
  g,4-. r4 d,4-. r4 | % 11
  a,4-. r4 e,4-. r4 | % 12
  fis,4-.\< r4 cis,4-. r4 | % 13
  b,,4-. r4 fis,4-. r4 | % 14
  d,4-. r4 a,,4-. r4 | % 15
  e,4-.\! r4 b,,4-. r4 | % 16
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
  \mark \default a,,2\mf a,,2 | % 25
  fis,,1 | % 26
  e,2 \breathe e,2 | % 27
  b,,1 | % 28
  d,4\> d,4 d,2 \breathe | % 29
  b,,4 b,,4 b,,2 | % 30
  e,,2.^\markup { \italic "rit." } e,,4 | % 31
  a,,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key g \minor \tempo "Moderato" 4 = 74 \mark \default g,1~--\p g,4 | % 1
  f,1~-- f,4 | % 2
  ees,1~-- ees,4 \breathe | % 3
  d,1~-- d,4 | % 4
  g,,1~-- g,,4 | % 5
  c,1~-- c,4 \breathe | % 6
  ees,1~-- ees,4 | % 7
  d,1~-- d,4 | % 8
  \break
  \mark \default g,4--\mp bes,4-- d,4-- a,4-- a,4-- \breathe | % 9
  f,4-- c,4-- c,4-- g,4-- g,4-- | % 10
  ees,4-- g,4-- bes,,4-- f,4-- f,4-- | % 11
  d4-- a,4-- a,4-- ees4-- ees4-- \breathe | % 12
  g,4--\< bes,4-- d,4-- a,4-- a,4-- | % 13
  c4-- g,4-- g,4-- d4-- d4-- | % 14
  ees,4-- g,4-- bes,,4-- f,4-- f,4-- \breathe | % 15
  d4--\! a,4-- a,4-- ees4-- ees4-- | % 16
  \break
  \tempo "Più mosso" 4 = 79 \mark \default g,4--\mf bes,4-- d,4-- a,4-- a,4-- | % 17
  f,4-- c,4-- c,4-- g,4-- g,4-- \breathe | % 18
  ees,4-- g,4-- bes,,4-- f,4-- f,4-- | % 19
  d4-- a,4-- a,4-- ees4-- ees4-- | % 20
  g,4--\< bes,4-- d,4-- a,4-- a,4-- \breathe | % 21
  c4-- g,4-- g,4-- d4-- d4-- | % 22
  ees,4-- g,4-- bes,,4-- f,4-- f,4-- | % 23
  d4--\! a,4-- a,4-- ees4-- ees4-- \breathe | % 24
  \break
  \mark \default g,4--\f bes,4-- d,4-- a,4-- a,4-- | % 25
  f,4-- c,4-- c,4-- g,4-- g,4-- | % 26
  ees,4-- g,4-- bes,,4-- f,4-- f,4-- \breathe | % 27
  d4-- a,4-- a,4-- ees4-- ees4-- | % 28
  g,4--\> bes,4-- d,4-- a,4-- a,4-- | % 29
  c4-- g,4-- g,4-- d4-- d4-- \breathe | % 30
  d,4--^\markup { \italic "rit." } fis,4-- a,,4-- ees,4-- ees,4-- | % 31
  g,4--\!\mp d,4-- d,4-- a,4-- a,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Moderato" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default fis,4-.\mp r4 cis,4-. r4 | % 9
  b,4-. r4 fis,4-. r4 | % 10
  e,4-. r4 b,,4-. r4 | % 11
  cis,4-. r4 gis,,4-. r4 | % 12
  fis,4-.\< r4 cis,4-. r4 | % 13
  b,4-. r4 fis,4-. r4 | % 14
  e4-. r4 b,4-. r4 | % 15
  cis4-.\! r4 gis,4-. r4 | % 16
  \break
  \mark \default fis,4--\mf a,4-- cis,4-- gis,4-- | % 17
  b,4-- fis,4-- fis,4-- cis4-- | % 18
  e,4-- gis,4-- b,,4-- fis,4-- \breathe | % 19
  cis,4-- gis,,4-- gis,,4-- d,4-- | % 20
  fis,4--\< a,4-- cis,4-- gis,4-- | % 21
  b,4-- fis,4-- fis,4-- cis4-- \breathe | % 22
  e4-- gis,4-- b,4-- e4-- | % 23
  cis4--\! gis,4-- gis,4-- d4-- | % 24
  \break
  \mark \default fis,2--\f cis,2-- \breathe | % 25
  b,2-- fis,2-- | % 26
  e,2-- b,,2-- | % 27
  cis,2-- gis,,2-- \breathe | % 28
  fis,2--\> cis,2-- | % 29
  b,2-- fis,2-- | % 30
  cis2--^\markup { \italic "rit." } gis,2-- \breathe | % 31
  fis,2--\!\mp cis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \dorian \tempo "Adagio" 4 = 48 \mark \default b,,2.--\pp | % 1
  d,2.-- | % 2
  d,2.-- \breathe | % 3
  fis,2.-- | % 4
  b,,2.-- | % 5
  d,2.-- \breathe | % 6
  fis,2.-- | % 7
  b,,2.-- | % 8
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
  \tempo "Più mosso" 4 = 51 \mark \default b,4-.\mp r4 fis,4-. | % 17
  cis,4-. r4 gis,,4-. | % 18
  a,4-. r4 e,4-. | % 19
  b,,4-. r4 fis,4-. | % 20
  d,4-.\< r4 a,,4-. | % 21
  cis,4-. r4 gis,,4-. | % 22
  e,4-. r4 b,,4-. | % 23
  fis,4-.\! r4 cis,4-. | % 24
  \break
  \mark \default b,,2.--\p | % 25
  d,2.-- | % 26
  d,2.-- \breathe | % 27
  d,2.-- | % 28
  e,2.--\> | % 29
  cis,2.-- \breathe | % 30
  fis,2.--^\markup { \italic "rit." } | % 31
  b,,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \minor \tempo "Tempo di valse" 4 = 126 \mark \default f,4--\mp r2 | % 1
  aes,,4-- r2 | % 2
  bes,,4-- r2 | % 3
  g,,4-- r2 | % 4
  f,4-- r2 | % 5
  aes,,4-- r2 | % 6
  c,4-- r2 | % 7
  c,4-- r2 | % 8
  \break
  \key aes \major \mark \default aes,,4--\mf r2 | % 9
  ees,4-- r2 | % 10
  bes,,4-- r2 | % 11
  bes,,4-- r2 | % 12
  aes,4--\< r2 | % 13
  bes,,4-- r2 | % 14
  aes,4-- r2 | % 15
  ees,4--\! r2 | % 16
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
  \mark \default f,2 f,4 | % 25
  des,4 des,4 des,4 | % 26
  bes,,4 bes,,2 | % 27
  c,2 c,4 | % 28
  des,2\> des,4 | % 29
  ees,2 ees,4 | % 30
  c,2^\markup { \italic "rit." } \breathe c,4 | % 31
  f,2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Allegretto" 4 = 102 \mark \default cis,4-.\mf r4 gis,,4-. r4 | % 1
  fis,4-. r4 cis,4-. r4 | % 2
  e4-. r4 b,4-. r4 | % 3
  fis,4-. r4 cis,4-. r4 | % 4
  cis4-. r4 gis,4-. r4 | % 5
  fis,4-. r4 cis,4-. r4 | % 6
  gis,4-. r4 dis,4-. r4 | % 7
  cis,4-. r4 gis,,4-. r4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 102 \mark \default a,,4--\mp r2 | % 9
  gis,,4-- r2 | % 10
  fis,4-- r2 | % 11
  cis,4-- r2 | % 12
  gis,4--\< r2 | % 13
  dis,4-- r2 | % 14
  a,4-- r2 | % 15
  dis,4--\! r2 | % 16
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
  \mark \default cis,1--\f | % 25
  fis,1-- | % 26
  e,1-- | % 27
  a,1-- | % 28
  fis,1--\> \breathe | % 29
  b,1-- | % 30
  gis,1--^\markup { \italic "rit." } | % 31
  cis,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \mixolydian \tempo "Andante" 4 = 74 \mark \default aes,,2.--\p | % 1
  des,2.-- | % 2
  ges,2.-- | % 3
  aes,2.-- \breathe | % 4
  aes,2.-- | % 5
  ees,2.-- | % 6
  des,2.-- | % 7
  ges,2.-- \breathe | % 8
  \break
  \mark \default aes,,4--\mp c,4-- ees,4-- | % 9
  des,4-- aes,,4-- aes,,4-- | % 10
  ges,4-- bes,4-- des,4-- | % 11
  aes,4-- ees,4-- ees,4-- \breathe | % 12
  aes,4--\< c4-- ees,4-- | % 13
  ees,4-- bes,,4-- bes,,4-- | % 14
  des,4-- f,4-- aes,,4-- | % 15
  ges,4--\! des,4-- des,4-- \breathe | % 16
  \break
  \mark \default aes,,4--\mf c,4-- ees,4-- | % 17
  des,4-- aes,,4-- aes,,4-- | % 18
  ges,4-- bes,4-- des,4-- | % 19
  aes,4-- ees,4-- ees,4-- \breathe | % 20
  aes,4--\< c4-- ees,4-- | % 21
  ees,4-- bes,,4-- bes,,4-- | % 22
  des,4-- f,4-- aes,,4-- | % 23
  ges,4--\! des,4-- des,4-- \breathe | % 24
  \break
  \mark \default aes,,4--\f c,4-- ees,4-- | % 25
  des,4-- aes,,4-- aes,,4-- | % 26
  ges,4-- bes,4-- des,4-- | % 27
  aes,4-- ees,4-- ees,4-- \breathe | % 28
  aes,4--\> c4-- ees,4-- | % 29
  ges,4-- bes,4-- bes,4-- | % 30
  ges,4--^\markup { \italic "rit." } bes,4-- des,4-- | % 31
  aes,,4--\!\mp ees,4-- ees,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key d \phrygian \tempo "Moderato" 4 = 62 \mark \default d1~--\p d4 | % 1
  bes,1~-- bes,4 \breathe | % 2
  bes,1~-- bes,4 | % 3
  f,1~-- f,4 \breathe | % 4
  c1~-- c4 | % 5
  d,1~-- d,4 \breathe | % 6
  d,1~-- d,4 | % 7
  d,1~-- d,4 | % 8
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
  \tempo "Più mosso" 4 = 66 \mark \default d,4--\f f,4-- a,,4-- ees,4-- ees,4-- | % 17
  d,4-- a,,4-- a,,4-- ees,4-- ees,4-- \breathe | % 18
  d,4-- f,4-- a,,4-- ees,4-- ees,4-- | % 19
  d,4-- a,,4-- a,,4-- ees,4-- ees,4-- \breathe | % 20
  ees,4--\< g,4-- bes,,4-- f,4-- f,4-- | % 21
  d4-- a,4-- a,4-- ees4-- ees4-- \breathe | % 22
  g,4-- bes,4-- d,4-- a,4-- a,4-- | % 23
  d,4--\! a,,4-- a,,4-- ees,4-- ees,4-- \breathe | % 24
  \break
  \mark \default d2.\mf d2 | % 25
  bes,2 bes,2. \breathe | % 26
  bes,2 bes,2. | % 27
  a,2 a,2. \breathe | % 28
  bes,2.\> bes,2 | % 29
  c2. c2 \breathe | % 30
  d,1^\markup { \italic "rit." } d,4 | % 31
  d,1\!\mp d,4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key gis \minor \tempo "Moderato" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default gis,4-.\mp r4 dis,4-. r4 | % 9
  e,4-. r4 gis,4-. r4 | % 10
  fis,4-. r4 cis,4-. r4 | % 11
  fisis,4-. r4 ais,4-. r4 | % 12
  gis,4-.\< r4 dis,4-. r4 | % 13
  cis,4-. r4 gis,,4-. r4 | % 14
  fis,4-. r4 cis,4-. r4 | % 15
  dis,4-.\! r4 ais,,4-. r4 | % 16
  \break
  \mark \default gis,4--\mf b,4-- dis,4-- ais,4-- | % 17
  e,4-- gis,4-- gis,4-- fis,4-- | % 18
  fis,4-- ais,4-- cis,4-- gis,4-- | % 19
  fisis,4-- ais,4-- ais,4-- gis,4-- \breathe | % 20
  gis,4--\< b,4-- dis,4-- ais,4-- | % 21
  cis,4-- gis,,4-- gis,,4-- dis,4-- | % 22
  fis,4-- ais,4-- cis,4-- gis,4-- | % 23
  dis,4--\! ais,,4-- ais,,4-- e,4-- \breathe | % 24
  \break
  \mark \default gis,2--\f dis,2-- | % 25
  e,2-- gis,2-- | % 26
  fis,2-- cis,2-- | % 27
  fisis,2-- \breathe ais,2-- | % 28
  gis,2--\> dis,2-- | % 29
  cis,2-- gis,,2-- | % 30
  dis,2--^\markup { \italic "rit." } ais,,2-- \breathe | % 31
  gis,2--\!\mp dis,2-- | % 32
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
  \mark \default ees,8->\mp ees,8-. ees8-. ees,8-. ees,8-> ees,8-. bes,,8-. f,8-. | % 9
  d,8-> d,8-. d,8-. d8-. d,8-> a,,8-. d,8-. ees,8-. | % 10
  f,8-> f,8-. f,8-. f,8-. f,8-> f,8-. c,8-. g,8-. | % 11
  c,8-> c,8-. c,8-. c8-. c,8-> g,,8-. c,8-. d,8-. | % 12
  bes,,8->\< bes,,8-. bes,8-. bes,,8-. bes,,8-> bes,,8-. f,8-. c,8-. \breathe | % 13
  bes,,8-> bes,,8-. bes,,8-. bes,8-. bes,,8-> f,8-. bes,,8-. c,8-. | % 14
  c,8-> c,8-. c8-. c,8-. c,8-> c,8-. g,,8-. d,8-. | % 15
  g,,8->\! g,,8-. g,,8-. g,8-. g,,8-> d,8-. g,,8-. a,,8-. | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default d,8->\f d,8-. d8-. d,8-. d,8-> d,8-. a,,8-. ees,8-. | % 17
  g,,8-> g,,8-. g,,8-. g,8-. g,,8-> d,8-. g,,8-. a,,8-. \breathe | % 18
  c,8-> c,8-. c8-. c,8-. c,8-> c,8-. g,,8-. d,8-. | % 19
  ees,8-> ees,8-. ees,8-. ees8-. ees,8-> bes,,8-. ees,8-. f,8-. | % 20
  c8->\< c8-. c8-. c8-. c8-> c8-. g,8-. d8-. | % 21
  f,8-> f,8-. f,8-. f,8-. f,8-> c,8-. f,8-. g,8-. | % 22
  d8-> d8-. d8-. d8-. d8-> d8-. a,8-. ees8-. \breathe | % 23
  g,8->\! g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. | % 24
  \break
  \mark \default c,8->\ff c,8-. c8-. c,8-. c,8-> c,8-. g,,8-. d,8-. | % 25
  d,8-> d,8-. d,8-. d8-. d,8-> a,,8-. d,8-. ees,8-. | % 26
  bes,,8-> bes,,8-. bes,8-. bes,,8-. bes,,8-> bes,,8-. f,8-. c,8-. | % 27
  c,8-> c,8-. c,8-. c8-. c,8-> g,,8-. c,8-. d,8-. \breathe | % 28
  f,8->\> f,8-. f,8-. f,8-. f,8-> f,8-. c,8-. g,8-. | % 29
  d,8-> d,8-. d,8-. d8-. d,8-> a,,8-. d,8-. ees,8-. | % 30
  g,8->^\markup { \italic "rit." } g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 31
  c,8->\!\mp c,8-. c,8-. c8-. c,8-> g,,8-. c,8-. d,8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one. Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key e \phrygian \tempo "Andante" 4. = 38 \mark \default e,1.--\pp | % 1
  a,,1.-- \breathe | % 2
  g,,1.-- | % 3
  c,1.-- \breathe | % 4
  e,1.-- | % 5
  a,1.-- \breathe | % 6
  e,1.-- | % 7
  e,1.-- \breathe | % 8
  \break
  \mark \default e1.--\p | % 9
  e1.-- \breathe | % 10
  f,1.-- | % 11
  g,1.-- \breathe | % 12
  e,1.--\< | % 13
  f,1.-- \breathe | % 14
  e,1.-- | % 15
  e,1.--\! | % 16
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
  \mark \default e,1.-- | % 25
  a,1.-- \breathe | % 26
  e,1.-- | % 27
  c1.-- \breathe | % 28
  c1.--\> | % 29
  d1.-- \breathe | % 30
  e,1.--^\markup { \italic "rit." } | % 31
  e,1.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Adagio" 4 = 66 \mark \default bes,1--\p | % 1
  aes,1-- | % 2
  ges,1-- \breathe | % 3
  f,1-- | % 4
  bes,,1-- | % 5
  ees,1-- \breathe | % 6
  ges,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default bes,,4-.\mp r4 f,4-. r4 | % 9
  aes,,4-. r4 ees,4-. r4 | % 10
  ges,4-. r4 des,4-. r4 | % 11
  f,4-. r4 c,4-. r4 | % 12
  bes,4-.\< r4 f,4-. r4 | % 13
  ees,4-. r4 bes,,4-. r4 | % 14
  bes,,4-. r4 des,4-. r4 | % 15
  f,4-.\! r4 c,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default bes,,4--\mf des,4-- f,4-- c,4-- | % 17
  aes,,4-- ees,4-- ees,4-- bes,,4-- | % 18
  ges,4-- bes,4-- des,4-- aes,4-- \breathe | % 19
  f,4-- c,4-- c,4-- ges,4-- | % 20
  bes,4--\< des4-- f,4-- c4-- | % 21
  ees,4-- bes,,4-- bes,,4-- f,4-- \breathe | % 22
  bes,,4-- bes,,4-- des,4-- c,4-- | % 23
  f,4--\! c,4-- c,4-- ges,4-- | % 24
  \break
  \mark \default bes,2--\f f,2-- \breathe | % 25
  aes,2-- ees,2-- | % 26
  ges,2-- des,2-- | % 27
  f,2-- c,2-- \breathe | % 28
  des2--\> f,2-- | % 29
  ees2-- bes,2-- | % 30
  f,2--^\markup { \italic "rit." } c,2-- \breathe | % 31
  bes,2--\!\mp f,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \dorian \tempo "Allegro" 4 = 94 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default bes,,4-.\mp r4 f,4-. r4 | % 9
  ees,4-. r4 bes,,4-. r4 | % 10
  aes,4-. r4 ees,4-. r4 | % 11
  ees,4-. r4 bes,,4-. r4 | % 12
  bes,4-.\< r4 f,4-. r4 | % 13
  ees,4-. r4 bes,,4-. r4 | % 14
  aes,4-. r4 ees,4-. r4 | % 15
  ees,4-.\! r4 bes,,4-. r4 | % 16
  \break
  \mark \default bes,,4--\mf des,4-- f,4-- c,4-- | % 17
  ees,4-- bes,,4-- bes,,4-- f,4-- | % 18
  aes,4-- c4-- ees,4-- bes,4-- | % 19
  ees,4-- bes,,4-- bes,,4-- f,4-- \breathe | % 20
  bes,4--\< des4-- f,4-- c4-- | % 21
  ees,4-- bes,,4-- bes,,4-- f,4-- | % 22
  aes,4-- c4-- ees,4-- bes,4-- | % 23
  ees,4--\! bes,,4-- bes,,4-- f,4-- \breathe | % 24
  \break
  \mark \default bes,,2--\f f,2-- | % 25
  ees,2-- bes,,2-- | % 26
  aes,2-- ees,2-- | % 27
  ees,2-- bes,,2-- \breathe | % 28
  bes,,2--\> f,2-- | % 29
  ees,2-- bes,,2-- | % 30
  aes,2--^\markup { \italic "rit." } ees,2-- | % 31
  bes,,2--\!\mp f,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key d \mixolydian \tempo "Allegretto" 4. = 64 \mark \default d,4.--\mf a,,4.-- | % 1
  g,,4.-- d,4.-- | % 2
  e,4.-- b,,4.-- | % 3
  a,4.-- e,4.-- | % 4
  d4.-- a,4.-- \breathe | % 5
  g,4.-- d,4.-- | % 6
  a,4.-- e,4.-- | % 7
  d,4.-- a,,4.-- | % 8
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
  \tempo "Più mosso" 4. = 69 \mark \default a,4.--\f e,4.-- | % 17
  e,4.-- b,,4.-- | % 18
  g,4.-- d,4.-- | % 19
  d,4.-- a,,4.-- | % 20
  a,4.--\< e,4.-- | % 21
  e,4.-- b,,4.-- \breathe | % 22
  g,4.-- d,4.-- | % 23
  a,4.--\! e,4.-- | % 24
  \break
  \mark \default d,4.--\mf a,,4.-- | % 25
  e,4.-- b,,4.-- | % 26
  c,4.-- g,,4.-- | % 27
  d,4.-- a,,4.-- \breathe | % 28
  g,4.--\> d,4.-- | % 29
  e,4.-- b,,4.-- | % 30
  a,4.--^\markup { \italic "rit." } e,4.-- | % 31
  d,4.--\!\mp a,,4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Andante" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default aes,,4-.\mp r4 ees,4-. r4 | % 9
  bes,,4-. r4 f,4-. r4 | % 10
  ees,4-. r4 bes,,4-. r4 | % 11
  aes,4-. r4 ees,4-. r4 | % 12
  f,4-.\< r4 c,4-. r4 | % 13
  c4-. r4 g,4-. r4 | % 14
  des,4-. r4 aes,,4-. r4 | % 15
  aes,,4-.\! r4 ees,4-. r4 | % 16
  \break
  \key f \minor \mark \default f,4--\f aes,4-- c,4-- g,4-- | % 17
  c4-- g,4-- g,4-- des4-- | % 18
  f,4-- aes,4-- c,4-- g,4-- \breathe | % 19
  c,4-- g,,4-- g,,4-- des,4-- | % 20
  f,4--\< aes,4-- c,4-- g,4-- | % 21
  ees,4-- bes,,4-- bes,,4-- f,4-- \breathe | % 22
  bes,,4-- des,4-- f,4-- c,4-- | % 23
  c,4--\! g,,4-- g,,4-- des,4-- | % 24
  \break
  \mark \default f,2.\mf \breathe f,4 | % 25
  ees,4 ees,4 ees,2 | % 26
  bes,,2 bes,,2 | % 27
  f,4 f,4 f,2 \breathe | % 28
  des,2\> des,2 | % 29
  ees,2 ees,2 | % 30
  c,2.^\markup { \italic "rit." } \breathe c,4 | % 31
  f,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \dorian \tempo "Bossa nova" 4 = 110 \mark \default g,4.--\mf d,8-. g,4.-- a,8-. | % 1
  bes,,4.-- f,8-. bes,4-- c,4-- | % 2
  a,4.-- e,8-. a,4.-- bes,8-. | % 3
  d,4.-- a,,8-. d4-- e,4-- | % 4
  g,4.-- d,8-. g,4.-- a,8-. \breathe | % 5
  bes,4.-- f,8-. bes,4-- c4-- | % 6
  d,4.-- a,,8-. d,4.-- e,8-. | % 7
  g,4.-- d,8-. g,4-- a,4-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default c,4--\mp r2 | % 9
  e,4-- r2 | % 10
  d,4-- r2 | % 11
  d,4-- r2 | % 12
  c4--\< r2 | % 13
  a,,4-- r2 | % 14
  g,4-- r2 | % 15
  a,,4--\! r2 | % 16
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
  \mark \default g,4.--\f d,8-. g,4.-- a,8-. | % 25
  bes,4.-- f,8-. bes,4-- c4-- | % 26
  bes,4.-- f,8-. bes,4.-- c8-. | % 27
  c,4.-- g,,8-. c4-- d,4-- | % 28
  a,,4.--\> e,8-. a,,4.-- bes,,8-. \breathe | % 29
  a,,4.-- e,8-. a,4-- bes,,4-- | % 30
  d,4.--^\markup { \italic "rit." } a,,8-. d,4.-- e,8-. | % 31
  g,4.--\!\mp d,8-. g,4-- a,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key a \phrygian \tempo "Moderato" 4 = 60 \mark \default a,1~--\p a,4 | % 1
  g,1~-- g,4 \breathe | % 2
  f,1~-- f,4 | % 3
  g,1~-- g,4 \breathe | % 4
  a,1~-- a,4 | % 5
  bes,,1~-- bes,,4 \breathe | % 6
  g,,1~-- g,,4 | % 7
  bes,,1~-- bes,,4 \breathe | % 8
  \break
  \mark \default a,,4--\mp c,4-- e,4-- bes,,4-- bes,,4-- | % 9
  g,4-- d,4-- d,4-- a,4-- a,4-- \breathe | % 10
  f,4-- a,4-- c,4-- g,4-- g,4-- | % 11
  b,,4-- d,4-- d,4-- c,4-- c,4-- \breathe | % 12
  a,,4--\< c,4-- e,4-- bes,,4-- bes,,4-- | % 13
  bes,,4-- f,4-- f,4-- c,4-- c,4-- \breathe | % 14
  g,4-- b,4-- d,4-- a,4-- a,4-- | % 15
  bes,4--\! f,4-- f,4-- c4-- c4-- \breathe | % 16
  \break
  \mark \default a,,4--\mf c,4-- e,4-- bes,,4-- bes,,4-- | % 17
  g,4-- d,4-- d,4-- a,4-- a,4-- \breathe | % 18
  f,4-- a,4-- c,4-- g,4-- g,4-- | % 19
  b,,4-- d,4-- d,4-- c,4-- c,4-- \breathe | % 20
  a,,4--\< c,4-- e,4-- bes,,4-- bes,,4-- | % 21
  bes,,4-- f,4-- f,4-- c,4-- c,4-- \breathe | % 22
  g,4-- b,4-- d,4-- a,4-- a,4-- | % 23
  bes,4--\! f,4-- f,4-- c4-- c4-- \breathe | % 24
  \break
  \mark \default a,,4--\f c,4-- e,4-- bes,,4-- bes,,4-- | % 25
  g,4-- d,4-- d,4-- a,4-- a,4-- \breathe | % 26
  a,4-- a,4-- c4-- bes,4-- bes,4-- | % 27
  g,4-- d,4-- d,4-- a,4-- a,4-- \breathe | % 28
  a,4--\> c4-- e,4-- bes,4-- bes,4-- | % 29
  bes,4-- f,4-- f,4-- c4-- c4-- \breathe | % 30
  bes,4--^\markup { \italic "rit." } d4-- f,4-- c4-- c4-- | % 31
  a,4--\!\mp e,4-- e,4-- bes,4-- bes,4-- | % 32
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
  \key ees \major \mark \default bes,,1--\p | % 9
  ees,1-- | % 10
  f,1-- \breathe | % 11
  bes,1-- | % 12
  ees1--\< | % 13
  f,1-- \breathe | % 14
  aes,1-- | % 15
  ees,1--\! | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 60 \mark \default f,4-.\mp r4 c,4-. r4 | % 17
  c,4-. r4 g,,4-. r4 | % 18
  g,4-. r4 d,4-. r4 | % 19
  aes,4-. r4 ees,4-. r4 | % 20
  f,4-.\< r4 c,4-. r4 | % 21
  c,4-. r4 g,,4-. r4 | % 22
  f,4-. r4 c,4-. r4 | % 23
  g,4-.\! r4 d,4-. r4 | % 24
  \break
  \mark \default g,1--\p | % 25
  c,1-- | % 26
  f,1-- \breathe | % 27
  g,1-- | % 28
  aes,1--\> | % 29
  bes,1-- \breathe | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \dorian \tempo "Allegro" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f,4-.\mp r4 c,4-. r4 | % 9
  bes,,4-. r4 f,4-. r4 | % 10
  ees,4-. r4 bes,,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  f,4-.\< r4 c,4-. r4 | % 13
  bes,,4-. r4 f,4-. r4 | % 14
  ees,4-. r4 bes,,4-. r4 | % 15
  bes,,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default f,4--\mf aes,4-- c,4-- g,4-- | % 17
  bes,,4-- f,4-- f,4-- c,4-- | % 18
  ees,4-- g,4-- bes,,4-- f,4-- \breathe | % 19
  bes,4-- f,4-- f,4-- c4-- | % 20
  f,4--\< aes,4-- c,4-- g,4-- | % 21
  bes,,4-- f,4-- f,4-- c,4-- \breathe | % 22
  ees,4-- g,4-- bes,,4-- f,4-- | % 23
  bes,,4--\! f,4-- f,4-- c,4-- | % 24
  \break
  \mark \default f,2--\f c,2-- \breathe | % 25
  bes,2-- f,2-- | % 26
  ees2-- bes,2-- | % 27
  bes,2-- f,2-- \breathe | % 28
  f,2--\> c,2-- | % 29
  bes,2-- f,2-- | % 30
  ees2--^\markup { \italic "rit." } bes,2-- \breathe | % 31
  f,2--\!\mp c,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key f \mixolydian \tempo "Vivace" 4 = 108 \mark \default f,2--\mf c,2-- c,4-- | % 1
  f,2-- c,2-- c,4-- | % 2
  g,2-- d,2-- d,4-- | % 3
  ees,2-- \breathe bes,,2-- bes,,4-- | % 4
  f,2-- c,2-- c,4-- | % 5
  f,2-- c,2-- c,4-- | % 6
  c,2-- g,,2-- \breathe g,,4-- | % 7
  f,2-- c,2-- c,4-- | % 8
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
  \tempo "Più mosso" 4 = 116 \mark \default bes,,2-- f,2-- f,4-- | % 17
  d,2-- a,,2-- a,,4-- | % 18
  bes,,2-- f,2-- f,4-- | % 19
  d,2-- a,,2-- \breathe a,,4-- | % 20
  f,2--\< c,2-- c,4-- | % 21
  d2-- a,2-- a,4-- | % 22
  bes,2-- f,2-- f,4-- | % 23
  c2--\! \breathe g,2-- g,4-- | % 24
  \break
  \mark \default f,4--\f a,4-- c,4-- g,4-- g,4-- | % 25
  f,4-- c,4-- c,4-- g,4-- g,4-- | % 26
  g,4-- bes,4-- d,4-- a,4-- a,4-- \breathe | % 27
  g,4-- d,4-- d,4-- a,4-- a,4-- | % 28
  bes,4--\> d4-- f,4-- c4-- c4-- | % 29
  g,4-- d,4-- d,4-- a,4-- a,4-- | % 30
  c,4--^\markup { \italic "rit." } ees,4-- g,,4-- d,4-- d,4-- \breathe | % 31
  f,4--\!\mp c,4-- c,4-- g,4-- g,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ees \minor \tempo "Jig tempo" 4. = 60 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key ges \major \mark \default ges,4.\mp ges,4. | % 9
  bes,4. bes,4. | % 10
  bes,4. bes,4. | % 11
  f,4. f,4. | % 12
  ges,4.\< ges,4. \breathe | % 13
  ces4. ces4. | % 14
  ges,4. ges,4. | % 15
  ges,2.\! | % 16
  \break
  \key ees \minor \mark \default bes,,4.--\f f,4.-- | % 17
  bes,,4.-- f,4.-- \breathe | % 18
  ces,4.-- ges,4.-- | % 19
  ces,4.-- ges,4.-- | % 20
  des,4.--\< aes,,4.-- | % 21
  des,4.-- aes,,4.-- | % 22
  aes,,4.-- ees,4.-- \breathe | % 23
  bes,,4.--\! f,4.-- | % 24
  \break
  \mark \default ees,4.--\mf bes,,4.-- | % 25
  ges,4.-- des,4.-- | % 26
  ces4.-- ges,4.-- | % 27
  aes,4.-- ees,4.-- \breathe | % 28
  ces4.--\> ges,4.-- | % 29
  des4.-- aes,4.-- | % 30
  bes,4.--^\markup { \italic "rit." } f,4.-- | % 31
  ees,4.--\!\mp bes,,4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key g \minor \tempo "Andante" 4 = 62 \mark \default g,2.--\p | % 1
  ees,2.-- | % 2
  c,2.-- | % 3
  d,2.-- \breathe | % 4
  g,2.-- | % 5
  ees,2.-- | % 6
  c,2.-- | % 7
  d,2.-- \breathe | % 8
  \break
  \mark \default g,4--\mp bes,4-- d,4-- | % 9
  ees,4-- bes,,4-- bes,,4-- | % 10
  c,4-- ees,4-- g,,4-- | % 11
  d,4-- a,,4-- a,,4-- \breathe | % 12
  g,4--\< bes,4-- d,4-- | % 13
  ees,4-- bes,,4-- bes,,4-- | % 14
  c4-- ees4-- g,4-- | % 15
  d,4--\! a,,4-- a,,4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default g,4--\mf bes,4-- d,4-- | % 17
  ees,4-- bes,,4-- bes,,4-- | % 18
  c,4-- ees,4-- g,,4-- | % 19
  d,4-- a,,4-- a,,4-- \breathe | % 20
  g,4--\< bes,4-- d,4-- | % 21
  ees,4-- bes,,4-- bes,,4-- | % 22
  c4-- ees4-- g,4-- | % 23
  d,4--\! a,,4-- a,,4-- \breathe | % 24
  \break
  \mark \default g,4--\f bes,4-- d,4-- | % 25
  ees,4-- bes,,4-- bes,,4-- | % 26
  c,4-- ees,4-- g,,4-- | % 27
  d,4-- a,,4-- a,,4-- \breathe | % 28
  g,4--\> bes,4-- d,4-- | % 29
  ees,4-- bes,,4-- bes,,4-- | % 30
  fis,4--^\markup { \italic "rit." } fis,4-- a,4-- | % 31
  g,4--\!\mp d,4-- d,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Allegretto" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes,4-.\mp r4 f,4-. r4 | % 9
  f,4-. r4 c,4-. r4 | % 10
  ees,4-. r4 bes,,4-. r4 | % 11
  aes,4-. r4 ees,4-. r4 | % 12
  bes,,4-.\< r4 f,4-. r4 | % 13
  f,4-. r4 c,4-. r4 | % 14
  ees,4-. r4 bes,,4-. r4 | % 15
  aes,4-.\! r4 ees,4-. r4 | % 16
  \break
  \mark \default bes,4--\mf d4-- f,4-- c4-- | % 17
  f,4-- c,4-- c,4-- g,4-- | % 18
  ees,4-- g,4-- bes,,4-- f,4-- | % 19
  aes,4-- ees,4-- ees,4-- bes,4-- \breathe | % 20
  bes,,4--\< d,4-- f,4-- c,4-- | % 21
  f,4-- c,4-- c,4-- g,4-- | % 22
  ees,4-- g,4-- bes,,4-- f,4-- | % 23
  aes,4--\! ees,4-- ees,4-- bes,4-- \breathe | % 24
  \break
  \mark \default bes,2--\f f,2-- | % 25
  f,2-- c,2-- | % 26
  ees,2-- bes,,2-- | % 27
  aes,2-- \breathe ees,2-- | % 28
  bes,2--\> f,2-- | % 29
  g,2-- bes,2-- | % 30
  aes,2--^\markup { \italic "rit." } ees,2-- \breathe | % 31
  bes,2--\!\mp f,2-- | % 32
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
  \mark \default a,2--\mp e,2-- | % 9
  f,2-- c,2-- | % 10
  a,2-- e,2-- | % 11
  f,2-- \breathe c,2-- | % 12
  c,2--\< g,,2-- | % 13
  f,2-- c,2-- | % 14
  d,2-- a,,2-- \breathe | % 15
  c2--\! g,2-- | % 16
  \break
  \tempo "Più mosso" 4 = 99 \mark \default f,4--\mf a,4-- c,4-- g,4-- | % 17
  g,,4-- d,4-- d,4-- a,,4-- | % 18
  g,,4-- b,,4-- d,4-- a,,4-- \breathe | % 19
  f,4-- c,4-- c,4-- g,4-- | % 20
  a,4--\< c4-- e,4-- b,4-- | % 21
  g,4-- d,4-- d,4-- a,4-- | % 22
  g,4-- b,4-- d,4-- a,4-- \breathe | % 23
  c4--\! g,4-- g,4-- d4-- | % 24
  \break
  \mark \default f,1--\f | % 25
  g,1-- | % 26
  g,1-- \breathe | % 27
  f,1-- | % 28
  d,1--\> | % 29
  g,,1-- | % 30
  c,1--^\markup { \italic "rit." } \breathe | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \dorian \tempo "Adagio" 4 = 50 \mark \default fis,2.--\pp | % 1
  b,2.-- | % 2
  gis,2.-- \breathe | % 3
  a,2.-- | % 4
  cis2.-- | % 5
  fis,2.-- \breathe | % 6
  e,2.-- | % 7
  fis,2.-- | % 8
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
  \mark \default gis,4-.\mp r4 dis,4-. | % 17
  a,4-. r4 e,4-. | % 18
  cis4-. r4 gis,4-. | % 19
  fis,4-. r4 cis,4-. | % 20
  b,4-.\< r4 fis,4-. | % 21
  gis,4-. r4 dis,4-. | % 22
  b,4-. r4 fis,4-. | % 23
  cis4-.\! r4 gis,4-. | % 24
  \break
  \mark \default fis,2.--\p | % 25
  b,,2.-- | % 26
  gis,,2.-- \breathe | % 27
  a,,2.-- | % 28
  b,,2.--\> | % 29
  gis,,2.-- \breathe | % 30
  cis,2.--^\markup { \italic "rit." } | % 31
  fis,2.--\!\mp | % 32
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
  \time 3/4 \tempo "Tempo" 4 = 108 \mark \default b,4--\f r2 | % 9
  cis,4-- r2 | % 10
  d,4-- r2 | % 11
  e,4-- r2 | % 12
  d,4--\< r2 | % 13
  cis,4-- r2 | % 14
  d,4-- r2 | % 15
  e,4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 116 \mark \default fis,4-. r4 cis,4-. r4 | % 17
  a,4-. r4 e,4-. r4 | % 18
  d4-. r4 a,4-. r4 | % 19
  b,4-. r4 fis,4-. r4 | % 20
  fis,4-.\< r4 cis,4-. r4 | % 21
  fis,4-. r4 cis,4-. r4 | % 22
  b,,4-. r4 fis,4-. r4 | % 23
  a,4-.\! r4 e,4-. r4 | % 24
  \break
  \mark \default d,4-.\ff r4 a,,4-. r4 | % 25
  fis,4-. r4 cis,4-. r4 | % 26
  e,4-. r4 b,,4-. r4 | % 27
  e,4-. r4 b,,4-. r4 | % 28
  e,4-.\> r4 b,,4-. r4 | % 29
  e,4-. r4 b,,4-. r4 | % 30
  a,4-.^\markup { \italic "rit." } r4 e,4-. r4 | % 31
  d,4-.\!\mp r4 a,,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Adagio" 4 = 64 \mark \default cis,1--\p | % 1
  b,,1-- | % 2
  a,,1-- \breathe | % 3
  gis,,1-- | % 4
  cis,1-- | % 5
  fis,1-- \breathe | % 6
  a,1-- | % 7
  gis,1-- | % 8
  \break
  \mark \default cis,4-.\mp r4 gis,,4-. r4 | % 9
  b,,4-. r4 fis,,4-. r4 | % 10
  a,,4-. r4 e,4-. r4 | % 11
  gis,,4-. r4 dis,4-. r4 | % 12
  cis,4-.\< r4 gis,,4-. r4 | % 13
  fis,,4-. r4 cis,4-. r4 | % 14
  a,,4-. r4 e,4-. r4 | % 15
  gis,4-.\! r4 dis,4-. r4 | % 16
  \break
  \mark \default cis,4--\mf e,4-- gis,,4-- dis,4-- | % 17
  b,,4-- fis,,4-- fis,,4-- cis,4-- | % 18
  a,,4-- cis,4-- e,4-- b,,4-- \breathe | % 19
  gis,,4-- dis,4-- dis,4-- a,,4-- | % 20
  cis,4--\< e,4-- gis,,4-- dis,4-- | % 21
  fis,,4-- cis,4-- cis,4-- gis,,4-- \breathe | % 22
  a,,4-- cis,4-- e,4-- b,,4-- | % 23
  gis,4--\! dis,4-- dis,4-- a,4-- | % 24
  \break
  \mark \default cis,2--\f gis,,2-- \breathe | % 25
  b,,2-- fis,,2-- | % 26
  a,,2-- e,2-- | % 27
  gis,2-- dis,2-- \breathe | % 28
  cis,2--\> gis,,2-- | % 29
  fis,2-- cis,2-- | % 30
  gis,2--^\markup { \italic "rit." } dis,2-- \breathe | % 31
  cis,2--\!\mp gis,,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key b \minor \tempo "Allegro" 4. = 68 \mark \default b,,4.--\mf fis,,4.-- | % 1
  g,,4.-- d,4.-- | % 2
  fis,,4.-- cis,4.-- | % 3
  fis,,4.-- cis,4.-- | % 4
  b,,4.-- fis,,4.-- | % 5
  g,,4.-- d,4.-- \breathe | % 6
  fis,4.-- cis,4.-- | % 7
  b,,4.-- fis,,4.-- | % 8
  \break
  \key d \major \mark \default d4.\mp d4. | % 9
  b,2. | % 10
  g,4. g,4. | % 11
  e,2. \breathe | % 12
  a,,4.\< a,,4. | % 13
  d,2. | % 14
  g,4. g,4. | % 15
  d,2.\! | % 16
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
  \mark \default b,,4.--\mf fis,,4.-- | % 25
  g,4.-- d,4.-- | % 26
  fis,4.-- cis,4.-- | % 27
  b,4.-- fis,4.-- | % 28
  g,4.--\> d,4.-- | % 29
  a,4.-- e,4.-- | % 30
  fis,4.--^\markup { \italic "rit." } cis,4.-- \breathe | % 31
  b,,4.--\!\mp fis,,4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \mixolydian \tempo "Allegretto" 4 = 94 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default a,4-.\mp r4 e,4-. r4 | % 9
  g,4-. r4 d,4-. r4 | % 10
  d,4-. r4 a,,4-. r4 | % 11
  a,,4-. r4 e,4-. r4 | % 12
  a,,4-.\< r4 e,4-. r4 | % 13
  b,,4-. r4 d,4-. r4 | % 14
  d,4-. r4 a,,4-. r4 | % 15
  a,,4-.\! r4 e,4-. r4 | % 16
  \break
  \mark \default a,4--\mf cis4-- e,4-- b,4-- | % 17
  g,4-- d,4-- d,4-- a,4-- | % 18
  d,4-- fis,4-- a,,4-- e,4-- | % 19
  a,,4-- e,4-- e,4-- b,,4-- | % 20
  a,,4--\< cis,4-- e,4-- b,,4-- \breathe | % 21
  b,,4-- d,4-- d,4-- cis,4-- | % 22
  d,4-- fis,4-- a,,4-- e,4-- | % 23
  a,,4--\! e,4-- e,4-- b,,4-- | % 24
  \break
  \mark \default a,2--\f e,2-- | % 25
  g,2-- \breathe d,2-- | % 26
  d,2-- a,,2-- | % 27
  a,2-- e,2-- | % 28
  a,2--\> e,2-- | % 29
  fis,2-- a,2-- \breathe | % 30
  g,2--^\markup { \italic "rit." } d,2-- | % 31
  a,,2--\!\mp e,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Keep the accompaniment short and soft so the tune floats on top.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \lydian \tempo "Waltz" 4 = 126 \mark \default e,4--\mp r2 | % 1
  dis,4-- r2 | % 2
  fis,4-- r2 | % 3
  cis,4-- r2 | % 4
  e,4-- r2 | % 5
  dis,4-- r2 | % 6
  b,4-- r2 | % 7
  b,,4-- r2 | % 8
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
  \tempo "Più mosso" 4 = 136 \mark \default b,,4--\f r2 | % 17
  fis,,4-- r2 | % 18
  e,4-- r2 | % 19
  gis,4-- r2 | % 20
  gis,4--\< r2 | % 21
  dis,4-- r2 | % 22
  cis,4-- r2 | % 23
  fis,4--\! r2 | % 24
  \break
  \mark \default e,8\mf e,4 e,4. | % 25
  fis,4 fis,4 fis,4 | % 26
  fis,4 fis,4 fis,4 | % 27
  e,4 e,4 e,4 | % 28
  cis,4\> cis,2 | % 29
  fis,4 fis,2 | % 30
  b,2^\markup { \italic "rit." } b,4 | % 31
  e,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key gis \minor \tempo "Andante" 4 = 86 \mark \default gis,,4-.\mf r4 | % 1
  gis,,4-. r4 | % 2
  fis,4-. r4 | % 3
  b,,4-. r4 | % 4
  dis,4-. r4 | % 5
  gis,,4-. r4 | % 6
  dis,4-. r4 | % 7
  gis,4-. r4 | % 8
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
  \mark \default gis,4-- b,4-- | % 17
  dis4-- ais,4-- | % 18
  e,4-- gis,4-- | % 19
  cis4-- gis,4-- | % 20
  dis,4--\< fisis,4-- | % 21
  dis,4-- ais,,4-- | % 22
  e,4-- gis,4-- | % 23
  dis4--\! ais,4-- \breathe | % 24
  \break
  \mark \default dis2--\f | % 25
  gis,2-- | % 26
  dis,2-- | % 27
  gis,2-- | % 28
  e,2--\> | % 29
  fis,2-- | % 30
  dis2--^\markup { \italic "rit." } | % 31
  gis,2--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key cis \dorian \tempo "Moderato" 4 = 68 \mark \default cis1~--\p cis4 | % 1
  b,1~-- b,4 | % 2
  fis,1~-- fis,4 \breathe | % 3
  cis,1~-- cis,4 | % 4
  cis,1~-- cis,4 | % 5
  b,,1~-- b,,4 \breathe | % 6
  fis,,1~-- fis,,4 | % 7
  b,,1~-- b,,4 | % 8
  \break
  \mark \default cis4--\mp e4-- gis,4-- dis4-- dis4-- \breathe | % 9
  b,4-- fis,4-- fis,4-- cis4-- cis4-- | % 10
  fis,4-- ais,4-- cis,4-- gis,4-- gis,4-- | % 11
  cis,4-- gis,,4-- gis,,4-- dis,4-- dis,4-- \breathe | % 12
  cis,4--\< e,4-- gis,,4-- dis,4-- dis,4-- | % 13
  b,,4-- fis,,4-- fis,,4-- cis,4-- cis,4-- | % 14
  fis,,4-- ais,,4-- cis,4-- gis,,4-- gis,,4-- \breathe | % 15
  b,,4--\! fis,,4-- fis,,4-- cis,4-- cis,4-- | % 16
  \break
  \tempo "Più mosso" 4 = 73 \mark \default cis4--\mf e4-- gis,4-- dis4-- dis4-- | % 17
  b,4-- fis,4-- fis,4-- cis4-- cis4-- \breathe | % 18
  fis,4-- ais,4-- cis,4-- gis,4-- gis,4-- | % 19
  cis,4-- gis,,4-- gis,,4-- dis,4-- dis,4-- | % 20
  cis,4--\< e,4-- gis,,4-- dis,4-- dis,4-- \breathe | % 21
  b,,4-- fis,,4-- fis,,4-- cis,4-- cis,4-- | % 22
  fis,,4-- ais,,4-- cis,4-- gis,,4-- gis,,4-- | % 23
  b,,4--\! fis,,4-- fis,,4-- cis,4-- cis,4-- \breathe | % 24
  \break
  \mark \default cis4--\f e4-- gis,4-- dis4-- dis4-- | % 25
  b,4-- fis,4-- fis,4-- cis4-- cis4-- | % 26
  fis,4-- ais,4-- cis,4-- gis,4-- gis,4-- \breathe | % 27
  cis4-- gis,4-- gis,4-- dis4-- dis4-- | % 28
  cis4--\> e4-- gis,4-- dis4-- dis4-- | % 29
  b,4-- fis,4-- fis,4-- cis4-- cis4-- \breathe | % 30
  b,4--^\markup { \italic "rit." } dis4-- fis,4-- cis4-- cis4-- | % 31
  cis,4--\!\mp gis,,4-- gis,,4-- dis,4-- dis,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \phrygian \tempo "Moderato" 4 = 82 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default f,4-.\mp r4 c4-. r4 | % 9
  ges,4-. r4 des4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  ges,4-. r4 des4-. r4 | % 12
  f4-.\< r4 c4-. r4 | % 13
  ges,4-. r4 des4-. r4 | % 14
  bes,4-. r4 f,4-. r4 | % 15
  ges,4-.\! r4 des4-. r4 | % 16
  \break
  \mark \default f,,4--\mf aes,,4-- c,4-- ges,,4-- | % 17
  ges,,4-- des,4-- des,4-- aes,,4-- | % 18
  bes,,4-- des,4-- f,,4-- c,4-- | % 19
  ges,,4-- des,4-- des,4-- aes,,4-- \breathe | % 20
  f,4--\< aes,4-- c,4-- ges,4-- | % 21
  ges,,4-- des,4-- des,4-- aes,,4-- | % 22
  bes,,4-- des,4-- f,,4-- c,4-- | % 23
  ges,,4--\! des,4-- des,4-- aes,,4-- \breathe | % 24
  \break
  \mark \default f,2--\f c2-- | % 25
  ges,2-- des2-- | % 26
  bes,2-- f,2-- | % 27
  ges,2-- des2-- \breathe | % 28
  f,2--\> c2-- | % 29
  bes,2-- f,2-- | % 30
  ges,2--^\markup { \italic "rit." } des2-- | % 31
  f2--\!\mp c2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Bossa nova" 4 = 106 \mark \default fis,4.--\mf cis,8-. fis,4.-- gis,8-. | % 1
  fis,4.-- cis,8-. fis,4-- gis,4-- | % 2
  fis,4.-- cis,8-. fis,4.-- gis,8-. | % 3
  cis,4.-- gis,,8-. cis4-- d,4-- | % 4
  fis,4.-- cis,8-. fis,4.-- gis,8-. \breathe | % 5
  fis,4.-- cis,8-. fis,4-- gis,4-- | % 6
  cis,4.-- gis,,8-. cis,4.-- d,8-. | % 7
  fis,4.-- cis,8-. fis,4-- gis,4-- | % 8
  \break
  \key a \major \mark \default a,4.--\mp e,8-. a,4.-- b,8-. | % 9
  fis,4.-- cis,8-. fis,4-- gis,4-- \breathe | % 10
  cis,4.-- gis,,8-. cis,4.-- d,8-. | % 11
  e,4.-- b,,8-. e4-- fis,4-- | % 12
  a,4.--\< e,8-. a,4.-- b,8-. | % 13
  d4.-- a,8-. d4-- e4-- | % 14
  d4.-- a,8-. d4.-- e8-. \breathe | % 15
  a,4.--\! e,8-. a,4-- b,4-- | % 16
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
  \mark \default fis,4.--\f cis,8-. fis,4.-- gis,8-. | % 25
  fis,4.-- cis,8-. fis,4-- gis,4-- | % 26
  fis,4.-- cis,8-. fis,4.-- gis,8-. | % 27
  cis4.-- gis,8-. cis4-- d4-- | % 28
  d,4.--\> a,,8-. d,4.-- e,8-. \breathe | % 29
  e,4.-- b,,8-. e4-- fis,4-- | % 30
  cis,4.--^\markup { \italic "rit." } gis,,8-. cis,4.-- d,8-. | % 31
  fis,4.--\!\mp cis,8-. fis,4-- gis,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key e \mixolydian \tempo "Allegretto" 4. = 74 \mark \default e,4.--\mf b,,4.-- | % 1
  e,4.-- b,,4.-- | % 2
  a,4.-- e,4.-- | % 3
  e,4.-- b,,4.-- | % 4
  d4.-- a,4.-- | % 5
  e,4.-- b,,4.-- | % 6
  b,4.-- fis,4.-- \breathe | % 7
  e,4.-- b,,4.-- | % 8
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
  \mark \default b,,4.--\f fis,,4.-- | % 17
  b,,4.-- fis,,4.-- | % 18
  e,4.-- b,,4.-- | % 19
  cis,4.-- gis,,4.-- | % 20
  b,,4.--\< fis,,4.-- | % 21
  fis,,4.-- cis,4.-- | % 22
  a,,4.-- e,4.-- \breathe | % 23
  b,,4.--\! fis,,4.-- | % 24
  \break
  \mark \default e,4.--\mf b,,4.-- | % 25
  b,,4.-- fis,,4.-- | % 26
  a,4.-- e,4.-- | % 27
  cis4.-- gis,4.-- | % 28
  a,4.--\> e,4.-- | % 29
  fis,4.-- cis,4.-- \breathe | % 30
  b,4.--^\markup { \italic "rit." } fis,4.-- | % 31
  e,4.--\!\mp b,,4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \lydian \tempo "Medium swing" 4 = 122 \mark \default c,4--\mf e,4-- g,,4-- d,4-- | % 1
  a,,4-- e,4-- a,4-- b,,4-- | % 2
  g,,4-- b,,4-- d,4-- a,,4-- | % 3
  c,4-- g,,4-- c4-- d,4-- | % 4
  e,4-- g,4-- b,,4-- fis,4-- | % 5
  a,,4-- e,4-- a,4-- b,,4-- \breathe | % 6
  g,4-- b,4-- d,4-- a,4-- | % 7
  c,4-- g,,4-- c4-- g,,4-- | % 8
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
  \time 4/4 \tempo "Più mosso" 4 = 131 \mark \default c,4--\f e,4-- g,,4-- d,4-- | % 17
  a,,4-- e,4-- a,4-- b,,4-- | % 18
  d,4-- fis,4-- a,,4-- e,4-- | % 19
  c4-- g,4-- c4-- d4-- | % 20
  g,4--\< b,4-- d,4-- a,4-- | % 21
  c,4-- g,,4-- c4-- d,4-- \breathe | % 22
  d,4-- fis,4-- a,,4-- e,4-- | % 23
  g,4--\! d,4-- g,4-- d,4-- | % 24
  \break
  \mark \default e,4--\mf g,4-- b,,4-- fis,4-- | % 25
  a,,4-- e,4-- a,4-- b,,4-- | % 26
  g,,4-- b,,4-- d,4-- a,,4-- | % 27
  c,4-- g,,4-- c4-- d,4-- \breathe | % 28
  a,4--\> c4-- e,4-- b,4-- | % 29
  d,4-- a,,4-- d4-- e,4-- | % 30
  g,4--^\markup { \italic "rit." } b,4-- d,4-- a,4-- | % 31
  c,4--\!\mp g,,4-- c4-- g,,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Andante" 4 = 56 \mark \default d,2.--\p | % 1
  bes,,2.-- | % 2
  g,,2.-- | % 3
  a,,2.-- \breathe | % 4
  d,2.-- | % 5
  bes,,2.-- | % 6
  g,,2.-- | % 7
  a,,2.-- \breathe | % 8
  \break
  \mark \default d4--\mp f,4-- a,4-- | % 9
  bes,4-- f,4-- f,4-- | % 10
  g,4-- bes,4-- d,4-- | % 11
  a,,4-- e,4-- e,4-- \breathe | % 12
  d,4--\< f,4-- a,,4-- | % 13
  bes,,4-- f,,4-- f,,4-- | % 14
  g,,4-- bes,,4-- d,4-- | % 15
  a,,4--\! e,4-- e,4-- \breathe | % 16
  \break
  \mark \default d4--\mf f,4-- a,4-- | % 17
  bes,4-- f,4-- f,4-- | % 18
  g,4-- bes,4-- d,4-- | % 19
  a,,4-- e,4-- e,4-- \breathe | % 20
  d,4--\< f,4-- a,,4-- | % 21
  bes,,4-- f,,4-- f,,4-- | % 22
  g,,4-- bes,,4-- d,4-- | % 23
  a,,4--\! e,4-- e,4-- \breathe | % 24
  \break
  \mark \default d,4--\f f,4-- a,,4-- | % 25
  bes,4-- f,4-- f,4-- | % 26
  g,4-- bes,4-- d,4-- | % 27
  a,,4-- e,4-- e,4-- \breathe | % 28
  d,4--\> f,4-- a,,4-- | % 29
  bes,,4-- f,,4-- f,,4-- | % 30
  a,4--^\markup { \italic "rit." } cis4-- e,4-- | % 31
  d4--\!\mp a,4-- a,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key d \dorian \tempo "Moderato" 4 = 88 \mark \default d,4-.\mf r4 a,,4-. r4 a,,4-. | % 1
  d,4-. r4 a,,4-. r4 a,,4-. | % 2
  e,4-. r4 b,,4-. r4 b,,4-. | % 3
  a,4-. r4 e,4-. r4 e,4-. | % 4
  d4-. r4 a,4-. r4 a,4-. | % 5
  d4-. r4 a,4-. r4 a,4-. | % 6
  a,4-. r4 e,4-. r4 e,4-. | % 7
  d,4-. r4 a,,4-. r4 a,,4-. | % 8
  \break
  \mark \default g,2--\mp d,2-- d,4-- | % 9
  e,2-- b,,2-- b,,4-- | % 10
  a,2-- e,2-- e,4-- \breathe | % 11
  d2-- a,2-- a,4-- | % 12
  a,2--\< e,2-- e,4-- | % 13
  d2-- a,2-- a,4-- | % 14
  d2-- \breathe a,2-- a,4-- | % 15
  a,2--\! e,2-- e,4-- | % 16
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
  \mark \default d,1~--\f d,4 | % 25
  d,1~-- d,4 | % 26
  g,,1~-- g,,4 | % 27
  e,1~-- e,4 \breathe | % 28
  g,1~--\> g,4 | % 29
  e,1~-- e,4 | % 30
  a,1~--^\markup { \italic "rit." } a,4 | % 31
  d,1~--\!\mp d,4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \phrygian \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default e,4-.\mp r4 b,,4-. r4 | % 9
  f,4-. r4 c,4-. r4 | % 10
  d4-. r4 a,4-. r4 | % 11
  e,4-. r4 b,,4-. r4 | % 12
  e,4-.\< r4 b,,4-. r4 | % 13
  f,4-. r4 c,4-. r4 | % 14
  d4-. r4 a,4-. r4 | % 15
  e,4-.\! r4 b,,4-. r4 | % 16
  \break
  \mark \default e,4--\mf g,4-- b,,4-- f,4-- | % 17
  f,4-- c,4-- c,4-- g,4-- | % 18
  d4-- fis,4-- a,4-- e4-- | % 19
  e,4-- b,,4-- b,,4-- f,4-- \breathe | % 20
  e,4--\< g,4-- b,,4-- f,4-- | % 21
  f,4-- c,4-- c,4-- g,4-- | % 22
  d4-- fis,4-- a,4-- e4-- | % 23
  e,4--\! b,,4-- b,,4-- f,4-- \breathe | % 24
  \break
  \mark \default e,2--\f b,,2-- | % 25
  f,2-- c,2-- | % 26
  d2-- a,2-- | % 27
  e,2-- b,,2-- \breathe | % 28
  e,2--\> b,,2-- | % 29
  a,2-- e,2-- | % 30
  f,2--^\markup { \italic "rit." } c,2-- | % 31
  e,2--\!\mp b,,2-- | % 32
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
  \mark \default g,,4-.\mp r4 d,4-. r4 | % 9
  c,4-. r4 g,,4-. r4 | % 10
  aes,,4-. r4 ees,4-. r4 | % 11
  bes,,4-. r4 f,,4-. r4 | % 12
  g,,4-.\< r4 d,4-. r4 | % 13
  c,4-. r4 g,,4-. r4 | % 14
  aes,,4-. r4 ees,4-. r4 | % 15
  g,,4-.\! r4 d,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default g,,4--\f b,,4-- d,4-- aes,,4-- | % 17
  g,,4-- d,4-- d,4-- aes,,4-- | % 18
  c,4-- ees,4-- g,,4-- d,4-- \breathe | % 19
  f,,4-- c,4-- c,4-- g,,4-- | % 20
  bes,,4--\< d,4-- f,,4-- c,4-- | % 21
  ees,4-- bes,,4-- bes,,4-- f,4-- \breathe | % 22
  f,4-- aes,4-- c,4-- g,4-- | % 23
  g,4--\! d,4-- d,4-- aes,4-- | % 24
  \break
  \mark \default g,,2\mf g,,4 g,,4 \breathe | % 25
  c,4 c,2 c,4 | % 26
  f,4 f,4 f,2 | % 27
  g,,2. \breathe g,,4 | % 28
  aes,,4\> aes,,4 aes,,2 | % 29
  bes,,4 bes,,4 bes,,2 | % 30
  g,2.^\markup { \italic "rit." } \breathe g,4 | % 31
  c,1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \dorian \tempo "Rhumba" 4 = 104 \mark \default g,4.--\mf d,8-. g,4.-- a,8-. | % 1
  bes,,4.-- f,,8-. bes,4-- c,4-- | % 2
  a,4.-- e,8-. a,4.-- bes,8-. | % 3
  d,4.-- a,,8-. d4-- e,4-- | % 4
  g,4.-- d,8-. g,4.-- a,8-. \breathe | % 5
  bes,4.-- f,8-. bes,4-- c4-- | % 6
  d,4.-- a,,8-. d,4.-- e,8-. | % 7
  g,4.-- d,8-. g,4-- a,4-- | % 8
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
  \mark \default g,4.-- d,8-. g,4.-- a,8-. | % 17
  a,4.-- e,8-. a,4-- bes,4-- | % 18
  f,4.-- c,8-. f,4.-- g,8-. | % 19
  g,4.-- d,8-. g,4-- a,4-- | % 20
  bes,4.--\< f,8-. bes,4.-- c8-. \breathe | % 21
  c,4.-- g,,8-. c4-- d,4-- | % 22
  a,,4.-- e,8-. a,,4.-- bes,,8-. | % 23
  d,4.--\! a,,8-. d4-- e,4-- | % 24
  \break
  \mark \default g,4.--\f d,8-. g,4.-- a,8-. | % 25
  bes,4.-- f,8-. bes,4-- c4-- \breathe | % 26
  bes,4.-- f,8-. bes,4.-- c8-. | % 27
  c,4.-- g,,8-. c4-- d,4-- | % 28
  a,,4.--\> e,8-. a,,4.-- bes,,8-. | % 29
  a,,4.-- e,8-. a,4-- bes,,4-- | % 30
  d,4.--^\markup { \italic "rit." } a,,8-. d,4.-- e,8-. \breathe | % 31
  g,4.--\!\mp d,8-. g,4-- a,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \mixolydian \tempo "Adagio" 4 = 64 \mark \default b,1--\p | % 1
  a,1-- | % 2
  e,1-- \breathe | % 3
  b,,1-- | % 4
  b,,1-- | % 5
  a,,1-- \breathe | % 6
  e,1-- | % 7
  a,1-- | % 8
  \break
  \mark \default b,,4-.\mp r4 fis,,4-. r4 | % 9
  a,4-. r4 e,4-. r4 | % 10
  e4-. r4 b,4-. r4 | % 11
  b,4-. r4 fis,4-. r4 | % 12
  b,4-.\< r4 fis,4-. r4 | % 13
  a,4-. r4 e,4-. r4 | % 14
  e,4-. r4 b,,4-. r4 | % 15
  a,4-.\! r4 e,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default b,,4--\mf dis,4-- fis,,4-- cis,4-- | % 17
  a,4-- e,4-- e,4-- b,4-- | % 18
  e4-- gis,4-- b,4-- e4-- | % 19
  b,4-- fis,4-- fis,4-- cis4-- \breathe | % 20
  b,4--\< dis4-- fis,4-- cis4-- | % 21
  a,4-- e,4-- e,4-- b,4-- | % 22
  e,4-- gis,4-- b,,4-- fis,4-- | % 23
  a,4--\! e,4-- e,4-- b,4-- \breathe | % 24
  \break
  \mark \default b,,2--\f fis,,2-- | % 25
  a,2-- e,2-- | % 26
  e,2-- b,,2-- | % 27
  b,,2-- \breathe fis,,2-- | % 28
  b,,2--\> fis,,2-- | % 29
  a,2-- e,2-- | % 30
  a,2--^\markup { \italic "rit." } e,2-- \breathe | % 31
  b,,2--\!\mp fis,,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g,4-.\mp r4 d,4-. r4 | % 9
  ees,4-. r4 bes,,4-. r4 | % 10
  c,4-. r4 g,,4-. r4 | % 11
  d,4-. r4 a,,4-. r4 | % 12
  g,4-.\< r4 d,4-. r4 | % 13
  ees,4-. r4 bes,,4-. r4 | % 14
  c4-. r4 g,4-. r4 | % 15
  d4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default g,4--\mf bes,4-- d,4-- a,4-- | % 17
  ees,4-- bes,,4-- bes,,4-- f,4-- | % 18
  c,4-- ees,4-- g,,4-- d,4-- | % 19
  d,4-- a,,4-- a,,4-- ees,4-- \breathe | % 20
  g,4--\< bes,4-- d,4-- a,4-- | % 21
  ees,4-- bes,,4-- bes,,4-- f,4-- | % 22
  c4-- ees4-- g,4-- d4-- | % 23
  d4--\! a,4-- a,4-- ees4-- \breathe | % 24
  \break
  \mark \default g,2--\f d,2-- | % 25
  ees,2-- bes,,2-- | % 26
  c,2-- g,,2-- | % 27
  d,2-- a,,2-- \breathe | % 28
  bes,2--\> d2-- | % 29
  c2-- g,2-- | % 30
  d,2--^\markup { \italic "rit." } a,,2-- | % 31
  g,,2--\!\mp d,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Tempo di marcia" 4 = 102 \mark \default a,4-.\mf r4 e,4-. r4 | % 1
  f,4-. r4 c,4-. r4 | % 2
  d,4-. r4 a,,4-. r4 | % 3
  g,4-. r4 d,4-. r4 | % 4
  c4-. r4 g,4-. r4 | % 5
  a,4-. r4 e,4-. r4 | % 6
  e,4-. r4 b,,4-. r4 | % 7
  a,4-. r4 e,4-. r4 | % 8
  \break
  \key c \major \mark \default c4-.\f r4 g,4-. r4 | % 9
  a,4-. r4 e,4-. r4 | % 10
  f,4-. r4 c,4-. r4 | % 11
  d,4-. r4 a,,4-. r4 | % 12
  g,4-.\< r4 d,4-. r4 | % 13
  c4-. r4 g,4-. r4 | % 14
  c4-. r4 g,4-. r4 | % 15
  c4-.\! r4 g,4-. r4 | % 16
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
  \mark \default a,4-.\ff r4 e,4-. r4 | % 25
  f,4-. r4 c,4-. r4 | % 26
  g,4-. r4 d,4-. r4 | % 27
  e,4-. r4 b,,4-. r4 | % 28
  f,4-.\> r4 c,4-. r4 | % 29
  g,4-. r4 d,4-. r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 b,,4-. r4 | % 31
  a,4-.\!\mp r4 e,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \phrygian \tempo "Allegretto" 4 = 94 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default b,2--\mp fis,2-- | % 9
  b,2-- fis,2-- | % 10
  c,2-- g,,2-- | % 11
  c,2-- g,,2-- | % 12
  b,2--\< \breathe fis,2-- | % 13
  b,2-- fis,2-- | % 14
  g,2-- d,2-- | % 15
  c,2--\! g,,2-- | % 16
  \break
  \mark \default b,,4--\mf d,4-- fis,,4-- c,4-- \breathe | % 17
  b,,4-- fis,,4-- fis,,4-- c,4-- | % 18
  b,,4-- d,4-- fis,,4-- c,4-- | % 19
  b,,4-- fis,,4-- fis,,4-- c,4-- | % 20
  b,,4--\< d,4-- fis,,4-- c,4-- | % 21
  b,,4-- fis,,4-- fis,,4-- c,4-- \breathe | % 22
  e,4-- g,4-- b,,4-- fis,4-- | % 23
  b,,4--\! fis,,4-- fis,,4-- c,4-- | % 24
  \break
  \mark \default b,,1--\f | % 25
  c,1-- | % 26
  c,1-- \breathe | % 27
  b,1-- | % 28
  g,1--\> | % 29
  a,1-- | % 30
  b,1--^\markup { \italic "rit." } | % 31
  b,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Allegro maestoso" 2 = 54 \mark \default gis,2.\f gis,4 | % 1
  e,4 e,2 e,4 | % 2
  fis,2. fis,4 | % 3
  b,,4 b,,2 b,,4 | % 4
  dis,2. \breathe dis,4 | % 5
  gis,,4 gis,,2 gis,,4 | % 6
  dis,2 dis,2 | % 7
  gis,1 | % 8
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
  \time 4/4 \tempo "Più mosso" 2 = 58 \mark \default e,4-- gis,4-- b,,4-- fis,4-- | % 17
  dis,4-- ais,,4-- ais,,4-- e,4-- | % 18
  dis,4-- fisis,4-- ais,,4-- e,4-- | % 19
  gis,4-- dis,4-- dis,4-- ais,4-- | % 20
  e,4--\< gis,4-- b,,4-- fis,4-- | % 21
  cis,4-- gis,,4-- gis,,4-- dis,4-- \breathe | % 22
  cis,4-- e,4-- gis,,4-- dis,4-- | % 23
  dis,4--\! ais,,4-- ais,,4-- e,4-- | % 24
  \break
  \mark \default dis4-.\ff r4 ais,4-. r4 | % 25
  gis,4-. r4 dis,4-. r4 | % 26
  dis,4-. r4 ais,,4-. r4 | % 27
  gis,4-. r4 dis,4-. r4 | % 28
  e,4-.\> r4 b,,4-. r4 | % 29
  fis,4-. r4 cis,4-. r4 | % 30
  dis,4-.^\markup { \italic "rit." } r4 ais,,4-. r4 | % 31
  gis,4-.\!\mp r4 dis,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 83" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key b \dorian \tempo "Moderato" 4 = 60 \mark \default b,,1~--\p b,,4 | % 1
  a,,1~-- a,,4 | % 2
  d,1~-- d,4 \breathe | % 3
  a,,1~-- a,,4 | % 4
  b,,1~-- b,,4 | % 5
  e,1~-- e,4 \breathe | % 6
  a,1~-- a,4 | % 7
  a,1~-- a,4 | % 8
  \break
  \mark \default b,,4--\mp d,4-- fis,,4-- cis,4-- cis,4-- \breathe | % 9
  a,4-- e,4-- e,4-- b,4-- b,4-- | % 10
  d,4-- fis,4-- a,,4-- e,4-- e,4-- | % 11
  a,,4-- e,4-- e,4-- b,,4-- b,,4-- \breathe | % 12
  b,,4--\< d,4-- fis,,4-- cis,4-- cis,4-- | % 13
  e,4-- b,,4-- b,,4-- fis,4-- fis,4-- | % 14
  a,4-- cis4-- e,4-- b,4-- b,4-- \breathe | % 15
  a,4--\! e,4-- e,4-- b,4-- b,4-- | % 16
  \break
  \mark \default b,,4--\mf d,4-- fis,,4-- cis,4-- cis,4-- | % 17
  a,4-- e,4-- e,4-- b,4-- b,4-- \breathe | % 18
  d,4-- fis,4-- a,,4-- e,4-- e,4-- | % 19
  a,,4-- e,4-- e,4-- b,,4-- b,,4-- | % 20
  b,,4--\< d,4-- fis,,4-- cis,4-- cis,4-- \breathe | % 21
  e,4-- b,,4-- b,,4-- fis,4-- fis,4-- | % 22
  a,4-- cis4-- e,4-- b,4-- b,4-- | % 23
  a,4--\! e,4-- e,4-- b,4-- b,4-- \breathe | % 24
  \break
  \mark \default b,4--\f d4-- fis,4-- cis4-- cis4-- | % 25
  a,4-- e,4-- e,4-- b,4-- b,4-- | % 26
  d4-- fis,4-- a,4-- e4-- e4-- \breathe | % 27
  a,4-- e,4-- e,4-- b,4-- b,4-- | % 28
  b,4--\> d4-- fis,4-- cis4-- cis4-- | % 29
  e4-- b,4-- b,4-- e4-- e4-- \breathe | % 30
  a,4--^\markup { \italic "rit." } cis4-- e,4-- b,4-- b,4-- | % 31
  b,,4--\!\mp fis,,4-- fis,,4-- cis,4-- cis,4-- | % 32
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
  \mark \default f,4.--\mp c,8-. f,4.-- g,8-. | % 9
  bes,4.-- f,8-. bes,4-- c4-- | % 10
  c,4.-- g,,8-. c,4.-- d,8-. | % 11
  aes,4.-- ees,8-. aes,4-- bes,4-- | % 12
  bes,,4.--\< f,,8-. bes,,4.-- c,8-. \breathe | % 13
  bes,,4.-- f,,8-. bes,4-- c,4-- | % 14
  ees,4.-- bes,,8-. ees,4.-- f,8-. | % 15
  f,4.--\! c,8-. f,4-- g,4-- | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default bes,4.--\mf f,8-. bes,4.-- c8-. | % 17
  g,4.-- d,8-. g,4-- aes,4-- \breathe | % 18
  ees,4.-- bes,,8-. ees,4.-- f,8-. | % 19
  bes,,4.-- f,,8-. bes,4-- c,4-- | % 20
  g,,4.--\< d,8-. g,,4.-- aes,,8-. | % 21
  bes,,4.-- f,,8-. bes,4-- c,4-- | % 22
  ees,4.-- bes,,8-. ees,4.-- f,8-. \breathe | % 23
  f,4.--\! c,8-. f,4-- g,4-- | % 24
  \break
  \mark \default bes,,4.--\f f,,8-. bes,,4.-- c,8-. | % 25
  ees,4.-- bes,,8-. ees4-- f,4-- | % 26
  c,4.-- g,,8-. c,4.-- d,8-. | % 27
  g,4.-- d,8-. g,4-- aes,4-- \breathe | % 28
  ees,4.--\> bes,,8-. ees,4.-- f,8-. | % 29
  c,4.-- g,,8-. c4-- d,4-- | % 30
  f,4.--^\markup { \italic "rit." } c,8-. f,4.-- g,8-. | % 31
  bes,,4.--\!\mp f,,8-. bes,4-- c,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ees \minor \tempo "Allegro" 4 = 88 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default ees,4-.\mp r4 bes,,4-. r4 | % 9
  ces,4-. r4 ges,,4-. r4 | % 10
  aes,,4-. r4 ees,4-. r4 | % 11
  bes,,4-. r4 f,,4-. r4 | % 12
  ees,4-.\< r4 bes,,4-. r4 | % 13
  ces,4-. r4 ges,,4-. r4 | % 14
  aes,,4-. r4 ees,4-. r4 | % 15
  bes,,4-.\! r4 f,,4-. r4 | % 16
  \break
  \mark \default ees,4--\mf ges,4-- bes,,4-- f,4-- | % 17
  ces,4-- ges,,4-- ges,,4-- des,4-- | % 18
  aes,,4-- ces,4-- ees,4-- bes,,4-- | % 19
  bes,,4-- f,,4-- f,,4-- ces,4-- \breathe | % 20
  ees,4--\< ges,4-- bes,,4-- f,4-- | % 21
  ces,4-- ges,,4-- ges,,4-- des,4-- | % 22
  aes,,4-- ces,4-- ees,4-- bes,,4-- | % 23
  bes,,4--\! f,,4-- f,,4-- ces,4-- \breathe | % 24
  \break
  \mark \default ees,2--\f bes,,2-- | % 25
  ces,2-- ges,,2-- | % 26
  aes,,2-- ees,2-- | % 27
  bes,,2-- f,,2-- \breathe | % 28
  ees,2--\> bes,,2-- | % 29
  aes,,2-- ees,2-- | % 30
  bes,,2--^\markup { \italic "rit." } f,,2-- | % 31
  ees,2--\!\mp bes,,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key f \minor \tempo "Andante" 4. = 36 \mark \default f,1.--\pp | % 1
  c,1.-- \breathe | % 2
  c,1.-- | % 3
  f,1.-- \breathe | % 4
  c,1.-- | % 5
  des,1.-- \breathe | % 6
  c,1.-- | % 7
  f,1.-- \breathe | % 8
  \break
  \mark \default des1.--\p | % 9
  c1.-- \breathe | % 10
  c1.-- | % 11
  des,1.-- \breathe | % 12
  f,1.--\< | % 13
  aes,,1.-- \breathe | % 14
  bes,,1.-- | % 15
  c,1.--\! | % 16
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
  \mark \default f,1.-- | % 25
  c,1.-- \breathe | % 26
  c,1.-- | % 27
  des,1.-- \breathe | % 28
  bes,,1.--\> | % 29
  ees,1.-- \breathe | % 30
  c,1.--^\markup { \italic "rit." } | % 31
  f,1.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key fis \mixolydian \tempo "March" 4 = 112 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default cis,4-.\f r4 gis,,4-. r4 | % 9
  fis,4-. r4 cis,4-. r4 | % 10
  cis,4-. r4 gis,,4-. r4 | % 11
  cis,4-. r4 gis,,4-. r4 | % 12
  fis,4-.\< r4 cis,4-. r4 | % 13
  gis,,4-. r4 dis,4-. r4 | % 14
  b,,4-. r4 fis,,4-. r4 | % 15
  cis,4-.\! r4 gis,,4-. r4 | % 16
  \break
  \mark \default cis,4-. r4 gis,,4-. r4 | % 17
  fis,4-. r4 cis,4-. r4 | % 18
  cis,4-. r4 gis,,4-. r4 | % 19
  fis,4-. r4 cis,4-. r4 | % 20
  cis,4-.\< r4 gis,,4-. r4 | % 21
  gis,,4-. r4 dis,4-. r4 | % 22
  b,,4-. r4 fis,,4-. r4 | % 23
  cis,4-.\! r4 gis,,4-. r4 | % 24
  \break
  \mark \default fis,,4-.\ff r4 cis,4-. r4 | % 25
  fis,,4-. r4 cis,4-. r4 | % 26
  b,,4-. r4 fis,,4-. r4 | % 27
  gis,,4-. r4 dis,4-. r4 | % 28
  b,,4-.\> r4 fis,,4-. r4 | % 29
  gis,,4-. r4 dis,4-. r4 | % 30
  cis,4-.^\markup { \italic "rit." } r4 gis,,4-. r4 | % 31
  fis,4-.\!\mp r4 cis,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \lydian \tempo "Andante" 4 = 72 \mark \default a,2.--\p | % 1
  e,2.-- | % 2
  b,,2.-- | % 3
  a,,2.-- | % 4
  a,,2.-- \breathe | % 5
  fis,,2.-- | % 6
  b,,2.-- | % 7
  e,2.-- | % 8
  \break
  \mark \default a,4--\mp cis4-- e,4-- | % 9
  e,4-- b,,4-- b,,4-- \breathe | % 10
  b,4-- dis4-- fis,4-- | % 11
  a,4-- e,4-- e,4-- | % 12
  a,4--\< cis4-- e,4-- | % 13
  fis,4-- cis,4-- cis,4-- | % 14
  b,,4-- dis,4-- fis,,4-- \breathe | % 15
  e,4--\! b,,4-- b,,4-- | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default a,4--\mf cis4-- e,4-- | % 17
  e,4-- b,,4-- b,,4-- | % 18
  b,4-- dis4-- fis,4-- | % 19
  a,4-- e,4-- e,4-- \breathe | % 20
  a,4--\< cis4-- e,4-- | % 21
  fis,4-- cis,4-- cis,4-- | % 22
  b,,4-- dis,4-- fis,,4-- | % 23
  e,4--\! b,,4-- b,,4-- | % 24
  \break
  \mark \default a,4--\f cis4-- e,4-- \breathe | % 25
  e,4-- b,,4-- b,,4-- | % 26
  b,,4-- dis,4-- fis,,4-- | % 27
  a,4-- e,4-- e,4-- | % 28
  a,4--\> cis4-- e,4-- | % 29
  fis,4-- cis,4-- cis,4-- \breathe | % 30
  e4--^\markup { \italic "rit." } gis,4-- b,4-- | % 31
  a,4--\!\mp e,4-- e,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \minor \tempo "Allegretto" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default bes,4-.\mp r4 f,4-. r4 | % 9
  ees,4-. r4 bes,,4-. r4 | % 10
  aes,,4-. r4 ees,4-. r4 | % 11
  f,4-. r4 c,4-. r4 | % 12
  bes,,4-.\< r4 f,,4-. r4 | % 13
  ees,4-. r4 bes,,4-. r4 | % 14
  aes,,4-. r4 ees,4-. r4 | % 15
  f,4-.\! r4 c,4-. r4 | % 16
  \break
  \mark \default bes,4--\mf des4-- f,4-- c4-- | % 17
  ees,4-- bes,,4-- bes,,4-- f,4-- | % 18
  aes,,4-- c,4-- ees,4-- bes,,4-- | % 19
  f,4-- c,4-- c,4-- ges,4-- \breathe | % 20
  bes,,4--\< des,4-- f,,4-- c,4-- | % 21
  ees,4-- bes,,4-- bes,,4-- f,4-- | % 22
  aes,,4-- c,4-- ees,4-- bes,,4-- | % 23
  f,4--\! c,4-- c,4-- ges,4-- \breathe | % 24
  \break
  \mark \default bes,2--\f f,2-- | % 25
  ees,2-- bes,,2-- | % 26
  aes,,2-- ees,2-- | % 27
  f,2-- c,2-- \breathe | % 28
  bes,2--\> f,2-- | % 29
  ees2-- bes,2-- | % 30
  f,2--^\markup { \italic "rit." } c,2-- | % 31
  bes,2--\!\mp f,2-- | % 32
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
  \mark \default b,,4--\mp d,4-- fis,,4-- cis,4-- | % 9
  e,4-- b,,4-- e4-- fis,4-- | % 10
  a,4-- cis4-- e,4-- b,4-- | % 11
  fis,4-- cis,4-- fis,4-- g,4-- | % 12
  b,4--\< d4-- fis,4-- cis4-- \breathe | % 13
  e4-- b,4-- e4-- e4-- | % 14
  fis,4-- a,4-- cis,4-- g,4-- | % 15
  b,4--\! fis,4-- b,4-- fis,4-- | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default e,4--\f g,4-- b,,4-- fis,4-- | % 17
  a,,4-- e,4-- a,4-- b,,4-- \breathe | % 18
  fis,,4-- a,,4-- cis,4-- g,,4-- | % 19
  b,,4-- fis,,4-- b,4-- cis,4-- | % 20
  e,4--\< g,4-- b,,4-- fis,4-- | % 21
  a,,4-- e,4-- a,4-- b,,4-- | % 22
  fis,4-- a,4-- cis,4-- g,4-- \breathe | % 23
  b,4--\! fis,4-- b,4-- fis,4-- | % 24
  \break
  \mark \default e4--\mf g,4-- b,4-- e4-- | % 25
  g,4-- d,4-- g,4-- a,4-- | % 26
  a,4-- cis4-- e,4-- b,4-- | % 27
  fis,4-- cis,4-- fis,4-- g,4-- \breathe | % 28
  a,4--\> cis4-- e,4-- b,4-- | % 29
  fis,4-- cis,4-- fis,4-- g,4-- | % 30
  b,4--^\markup { \italic "rit." } d4-- fis,4-- cis4-- | % 31
  e,4--\!\mp b,,4-- e4-- b,,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Bossa nova" 4 = 100 \mark \default d,4.--\mf a,,8-. d,4.-- e,8-. | % 1
  a,4.-- e,8-. a,4-- bes,4-- | % 2
  g,4.-- d,8-. g,4.-- a,8-. | % 3
  bes,4.-- f,8-. bes,4-- c4-- | % 4
  d,4.-- a,,8-. d,4.-- e,8-. \breathe | % 5
  a,4.-- e,8-. a,4-- bes,4-- | % 6
  a,4.-- e,8-. a,4.-- bes,8-. | % 7
  d,4.-- a,,8-. d4-- e,4-- | % 8
  \break
  \key f \major \mark \default f,,4.--\mp c,8-. f,,4.-- g,,8-. | % 9
  c,4.-- g,,8-. c4-- d,4-- \breathe | % 10
  c,4.-- g,,8-. c,4.-- d,8-. | % 11
  bes,,4.-- f,,8-. bes,4-- c,4-- | % 12
  f,,4.--\< c,8-. f,,4.-- g,,8-. | % 13
  a,,4.-- e,8-. a,4-- bes,,4-- | % 14
  bes,,4.-- f,,8-. bes,,4.-- c,8-. \breathe | % 15
  f,,4.--\! c,8-. f,4-- g,,4-- | % 16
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
  \mark \default d,4.--\f a,,8-. d,4.-- e,8-. | % 25
  a,4.-- e,8-. a,4-- bes,4-- | % 26
  g,4.-- d,8-. g,4.-- a,8-. | % 27
  bes,4.-- f,8-. bes,4-- c4-- | % 28
  g,4.--\> d,8-. g,4.-- a,8-. \breathe | % 29
  c4.-- g,8-. c4-- d4-- | % 30
  a,4.--^\markup { \italic "rit." } e,8-. a,4.-- bes,8-. | % 31
  d,4.--\!\mp a,,8-. d4-- e,4-- | % 32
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
  \time 3/4 \tempo "Tempo" 4 = 128 \mark \default a,,4--\mp r2 | % 9
  cis,4-- r2 | % 10
  b,,4-- r2 | % 11
  gis,,4-- r2 | % 12
  fis,4--\< r2 | % 13
  cis,4-- r2 | % 14
  d,4-- r2 | % 15
  gis,4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 138 \mark \default cis,8->\f cis,8-. cis8-. cis,8-. cis,8-> cis,8-. gis,,8-. d,8-. | % 17
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> cis,8-. fis,8-. gis,8-. | % 18
  d,8-> d,8-. d8-. d,8-. d,8-> d,8-. a,,8-. e,8-. | % 19
  b,8-> b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. cis8-. | % 20
  e,8->\< e,8-. e8-. e,8-. e,8-> e,8-. b,,8-. fis,8-. | % 21
  a,8-> a,8-. a,8-. a,8-. a,8-> e,8-. a,8-. b,8-. | % 22
  b,,8-> b,,8-. b,8-. b,,8-. b,,8-> b,,8-. fis,,8-. cis,8-. \breathe | % 23
  cis,8->\! cis,8-. cis,8-. cis8-. cis,8-> gis,,8-. cis,8-. d,8-. | % 24
  \break
  \mark \default fis,8->\ff fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. gis,8-. | % 25
  a,8-> a,8-. a,8-. a,8-. a,8-> e,8-. a,8-. b,8-. | % 26
  b,8-> b,8-. b,8-. b,8-. b,8-> b,8-. fis,8-. cis8-. | % 27
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> cis,8-. fis,8-. gis,8-. | % 28
  d,8->\> d,8-. d8-. d,8-. d,8-> d,8-. a,,8-. e,8-. | % 29
  e,8-> e,8-. e,8-. e8-. e,8-> b,,8-. e,8-. fis,8-. \breathe | % 30
  cis,8->^\markup { \italic "rit." } cis,8-. cis8-. cis,8-. cis,8-> cis,8-. gis,,8-. d,8-. | % 31
  fis,8->\!\mp fis,8-. fis,8-. fis,8-. fis,8-> cis,8-. fis,8-. gis,8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \dorian \tempo "Adagio" 4 = 72 \mark \default e,1--\p | % 1
  cis,1-- | % 2
  d,1-- | % 3
  e,1-- \breathe | % 4
  e,1-- | % 5
  fis,1-- | % 6
  a,1-- | % 7
  d1-- \breathe | % 8
  \break
  \mark \default e,4-.\mp r4 b,,4-. r4 | % 9
  a,,4-. r4 e,4-. r4 | % 10
  d,4-. r4 a,,4-. r4 | % 11
  e,4-. r4 b,,4-. r4 | % 12
  e,4-.\< r4 b,,4-. r4 | % 13
  fis,4-. r4 cis,4-. r4 | % 14
  a,4-. r4 e,4-. r4 | % 15
  d4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default e,4--\mf g,4-- b,,4-- fis,4-- | % 17
  a,,4-- e,4-- e,4-- b,,4-- | % 18
  d,4-- fis,4-- a,,4-- e,4-- | % 19
  e,4-- b,,4-- b,,4-- fis,4-- \breathe | % 20
  e,4--\< g,4-- b,,4-- fis,4-- | % 21
  fis,4-- cis,4-- cis,4-- g,4-- | % 22
  a,4-- cis4-- e,4-- b,4-- | % 23
  d4--\! a,4-- a,4-- e4-- \breathe | % 24
  \break
  \mark \default e,2--\f b,,2-- | % 25
  a,2-- e,2-- | % 26
  d2-- a,2-- | % 27
  e,2-- \breathe b,,2-- | % 28
  e,2--\> b,,2-- | % 29
  fis,2-- cis,2-- | % 30
  d2--^\markup { \italic "rit." } a,2-- \breathe | % 31
  e,2--\!\mp b,,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key f \lydian \tempo "Alla marcia" 4 = 104 \mark \default f,8-.\mf r8 c,8-. r8 | % 1
  a,8-. r8 e,8-. r8 | % 2
  g,8-. r8 d,8-. r8 | % 3
  g,8-. r8 d,8-. r8 | % 4
  f,8-. r8 c,8-. r8 | % 5
  a,8-. r8 e,8-. r8 | % 6
  c,8-. r8 g,,8-. r8 | % 7
  f,,8-. r8 c,8-. r8 | % 8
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
  \tempo "Più mosso" 4 = 112 \mark \default g,,8-.\f r8 d,8-. r8 | % 17
  f,,8-. r8 c,8-. r8 | % 18
  a,,8-. r8 e,8-. r8 | % 19
  g,,8-. r8 d,8-. r8 | % 20
  g,,8-.\< r8 d,8-. r8 | % 21
  f,,8-. r8 c,8-. r8 | % 22
  g,,8-. r8 d,8-. r8 | % 23
  c,8-.\! r8 g,,8-. r8 | % 24
  \break
  \mark \default f,,8-.\ff r8 c,8-. r8 | % 25
  a,,8-. r8 e,8-. r8 | % 26
  g,,8-. r8 d,8-. r8 | % 27
  g,,8-. r8 d,8-. r8 | % 28
  g,,8-.\> r8 d,8-. r8 | % 29
  g,,8-. r8 d,8-. r8 | % 30
  g,,8-.^\markup { \italic "rit." } r8 d,8-. r8 | % 31
  f,,8-.\!\mp r8 c,8-. r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c,4-.\mp r4 g,,4-. r4 | % 9
  aes,,4-. r4 ees,4-. r4 | % 10
  f,,4-. r4 c,4-. r4 | % 11
  g,,4-. r4 d,4-. r4 | % 12
  c,4-.\< r4 g,,4-. r4 | % 13
  aes,,4-. r4 ees,4-. r4 | % 14
  f,,4-. r4 c,4-. r4 | % 15
  g,,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default c,4--\mf ees,4-- g,,4-- d,4-- | % 17
  aes,,4-- ees,4-- ees,4-- bes,,4-- | % 18
  f,,4-- aes,,4-- c,4-- g,,4-- | % 19
  g,,4-- d,4-- d,4-- aes,,4-- \breathe | % 20
  c,4--\< ees,4-- g,,4-- d,4-- | % 21
  aes,,4-- ees,4-- ees,4-- bes,,4-- | % 22
  f,,4-- aes,,4-- c,4-- g,,4-- | % 23
  g,,4--\! d,4-- d,4-- aes,,4-- \breathe | % 24
  \break
  \mark \default c2--\f g,2-- | % 25
  aes,2-- ees,2-- | % 26
  f,2-- c,2-- | % 27
  g,2-- \breathe d,2-- | % 28
  ees,2--\> g,2-- | % 29
  f,2-- c,2-- | % 30
  g,2--^\markup { \italic "rit." } d,2-- \breathe | % 31
  c2--\!\mp g,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key gis \minor \tempo "Jig tempo" 4. = 44 \mark \default gis,,4.--\mf dis,4.-- r2. | % 1
  cis,4.-- gis,,4.-- r2. | % 2
  dis,4.-- ais,,4.-- r2. | % 3
  gis,,4.-- dis,4.-- r2. | % 4
  gis,,4.-- dis,4.-- r2. | % 5
  cis,4.-- gis,,4.-- r2. | % 6
  dis,4.-- ais,,4.-- r2. | % 7
  gis,4.-- dis,4.-- r2. | % 8
  \break
  \mark \default gis,8\mp gis,4 gis,4 gis,4. gis,2 | % 9
  cis4. cis4. cis4. cis4. \breathe | % 10
  dis8 dis4 dis4 dis4. dis2 | % 11
  gis,4. gis,4. gis,4. gis,4. \breathe | % 12
  e,4\< e,4 e,4 e,4. e,4. | % 13
  cis,4. cis,4. cis,4. cis,4. \breathe | % 14
  cis,2. cis,2. | % 15
  dis,1.\! | % 16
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
  \mark \default gis,,4.--\mf dis,4.-- r2. | % 25
  cis,4.-- gis,,4.-- r2. | % 26
  dis,4.-- ais,,4.-- r2. | % 27
  gis,,4.-- dis,4.-- r2. | % 28
  e,4.--\> b,,4.-- r2. | % 29
  fis,4.-- cis,4.-- r2. | % 30
  dis,4.--^\markup { \italic "rit." } ais,,4.-- r2. | % 31
  gis,4.--\!\mp dis,4.-- r2. | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 97" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Play the off-beats lightly so the groove bounces.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \phrygian \tempo "Easy swing" 4 = 116 \mark \default d4--\mf f,4-- a,4-- ees4-- | % 1
  d4-- a,4-- d4-- ees4-- | % 2
  ees,4-- g,4-- bes,,4-- f,4-- | % 3
  ees,4-- bes,,4-- ees4-- f,4-- | % 4
  d,4-- f,4-- a,,4-- ees,4-- | % 5
  d,4-- a,,4-- d4-- ees,4-- \breathe | % 6
  d,4-- f,4-- a,,4-- ees,4-- | % 7
  d,4-- a,,4-- d4-- a,,4-- | % 8
  \break
  \mark \default d4--\mp f,4-- a,4-- ees4-- | % 9
  d4-- a,4-- d4-- ees4-- | % 10
  ees,4-- g,4-- bes,,4-- f,4-- | % 11
  ees,4-- bes,,4-- ees4-- f,4-- \breathe | % 12
  d4--\< f,4-- a,4-- ees4-- | % 13
  d4-- a,4-- d4-- ees4-- | % 14
  bes,4-- d4-- f,4-- c4-- | % 15
  ees,4--\! bes,,4-- ees4-- bes,,4-- | % 16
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
  \mark \default d,4--\mf f,4-- a,,4-- ees,4-- | % 25
  ees,4-- bes,,4-- ees4-- f,4-- | % 26
  ees,4-- g,4-- bes,,4-- f,4-- | % 27
  d4-- a,4-- d4-- ees4-- | % 28
  bes,4--\> d4-- f,4-- c4-- | % 29
  c4-- g,4-- c4-- d4-- \breathe | % 30
  d,4--^\markup { \italic "rit." } f,4-- a,,4-- ees,4-- | % 31
  d,4--\!\mp a,,4-- d4-- a,,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key g \minor \tempo "Moderato" 4 = 68 \mark \default g,,1~--\p g,,4 | % 1
  c,1~-- c,4 | % 2
  a,,1~-- a,,4 \breathe | % 3
  bes,,1~-- bes,,4 | % 4
  ees,1~-- ees,4 | % 5
  c,1~-- c,4 \breathe | % 6
  d,1~-- d,4 | % 7
  d,1~-- d,4 | % 8
  \break
  \mark \default g,,4--\mp bes,,4-- d,4-- a,,4-- a,,4-- \breathe | % 9
  c,4-- g,,4-- g,,4-- d,4-- d,4-- | % 10
  f,4-- a,4-- c,4-- g,4-- g,4-- | % 11
  bes,4-- f,4-- f,4-- c4-- c4-- \breathe | % 12
  ees4--\< g,4-- bes,4-- ees4-- ees4-- | % 13
  c4-- g,4-- g,4-- d4-- d4-- | % 14
  d4-- fis,4-- a,4-- ees4-- ees4-- \breathe | % 15
  d4--\! a,4-- a,4-- ees4-- ees4-- | % 16
  \break
  \tempo "Più mosso" 4 = 73 \mark \default g,,4--\mf bes,,4-- d,4-- a,,4-- a,,4-- | % 17
  c,4-- g,,4-- g,,4-- d,4-- d,4-- \breathe | % 18
  f,4-- a,4-- c,4-- g,4-- g,4-- | % 19
  bes,4-- f,4-- f,4-- c4-- c4-- | % 20
  ees4--\< g,4-- bes,4-- ees4-- ees4-- \breathe | % 21
  c4-- g,4-- g,4-- d4-- d4-- | % 22
  d4-- fis,4-- a,4-- ees4-- ees4-- | % 23
  d4--\! a,4-- a,4-- ees4-- ees4-- \breathe | % 24
  \break
  \mark \default g,,4--\f bes,,4-- d,4-- a,,4-- a,,4-- | % 25
  c,4-- g,,4-- g,,4-- d,4-- d,4-- | % 26
  f,4-- a,4-- c,4-- g,4-- g,4-- \breathe | % 27
  bes,4-- f,4-- f,4-- c4-- c4-- | % 28
  ees,4--\> g,4-- bes,,4-- f,4-- f,4-- | % 29
  c4-- g,4-- g,4-- d4-- d4-- \breathe | % 30
  d,4--^\markup { \italic "rit." } fis,4-- a,,4-- ees,4-- ees,4-- | % 31
  g,4--\!\mp d,4-- d,4-- a,4-- a,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Tuba — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Moderato" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default cis,4-.\mp r4 gis,,4-. r4 | % 9
  fis,,4-. r4 cis,4-. r4 | % 10
  b,,4-. r4 fis,,4-. r4 | % 11
  gis,,4-. r4 dis,4-. r4 | % 12
  cis,4-.\< r4 gis,,4-. r4 | % 13
  fis,4-. r4 cis,4-. r4 | % 14
  b,4-. r4 fis,4-. r4 | % 15
  gis,4-.\! r4 dis,4-. r4 | % 16
  \break
  \mark \default cis,4--\mf e,4-- gis,,4-- dis,4-- | % 17
  fis,,4-- cis,4-- cis,4-- gis,,4-- | % 18
  b,,4-- dis,4-- fis,,4-- cis,4-- | % 19
  gis,,4-- dis,4-- dis,4-- a,,4-- | % 20
  cis,4--\< e,4-- gis,,4-- dis,4-- \breathe | % 21
  fis,4-- cis,4-- cis,4-- gis,4-- | % 22
  b,4-- dis4-- fis,4-- cis4-- | % 23
  gis,4--\! dis,4-- dis,4-- a,4-- | % 24
  \break
  \mark \default cis,2--\f gis,,2-- | % 25
  fis,,2-- \breathe cis,2-- | % 26
  b,,2-- fis,,2-- | % 27
  gis,,2-- dis,2-- | % 28
  cis,2--\> gis,,2-- | % 29
  fis,2-- cis,2-- \breathe | % 30
  gis,2--^\markup { \italic "rit." } dis,2-- | % 31
  cis2--\!\mp gis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Allegro maestoso" 2 = 52 \mark \default bes,2\f bes,2 | % 1
  f,2 f,2 | % 2
  bes,2 bes,2 | % 3
  f,2 f,2 | % 4
  f,2 f,2 \breathe | % 5
  f,2 f,2 | % 6
  f,4 f,4 f,2 | % 7
  bes,1 | % 8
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
  \tempo "Più mosso" 2 = 56 \mark \default f,4-- aes,4-- c,4-- g,4-- | % 17
  ees,4-- bes,,4-- bes,,4-- f,4-- | % 18
  bes,,4-- d,4-- f,,4-- c,4-- | % 19
  aes,,4-- ees,4-- ees,4-- bes,,4-- | % 20
  aes,,4--\< c,4-- ees,4-- bes,,4-- \breathe | % 21
  bes,,4-- f,,4-- f,,4-- c,4-- | % 22
  ees,4-- g,4-- bes,,4-- f,4-- | % 23
  f,4--\! c,4-- c,4-- g,4-- | % 24
  \break
  \mark \default bes,4-.\ff r4 f,4-. r4 | % 25
  c,4-. r4 g,,4-. r4 | % 26
  f,4-. r4 c,4-. r4 | % 27
  bes,4-. r4 f,4-. r4 | % 28
  c,4-.\> r4 g,,4-. r4 | % 29
  c,4-. r4 g,,4-. r4 | % 30
  f,4-.^\markup { \italic "rit." } r4 c,4-. r4 | % 31
  bes,4-.\!\mp r4 f,4-. r4 | % 32
 \bar "|." } }
 } }

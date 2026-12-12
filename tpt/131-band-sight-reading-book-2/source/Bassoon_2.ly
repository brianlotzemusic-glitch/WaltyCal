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

\bookpart {  \header { title = "No. 1" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \major \tempo "Easy swing" 4 = 126 \mark \default a,4--\mf cis4-- e,4-- b,4-- | % 1
  b,4-- fis,4-- b,4-- cis4-- | % 2
  d,4-- fis,4-- a,4-- e,4-- | % 3
  a,4-- e,4-- a,4-- b,4-- \breathe | % 4
  a,4-- a,4-- cis4-- b,4-- | % 5
  b,4-- fis,4-- b,4-- cis4-- | % 6
  gis,4-- gis,4-- b,4-- a,4-- | % 7
  a,4-- e,4-- a,4-- e,4-- \breathe | % 8
  \break
  \key d \major \mark \default d,4--\mp fis,4-- a,4-- e,4-- | % 9
  g,4-- b,4-- g,4-- a,4-- | % 10
  g,4-- b,4-- d,4-- a,4-- | % 11
  d,4-- a,4-- d,4-- e,4-- \breathe | % 12
  e,4--\< g,4-- b,4-- fis,4-- | % 13
  g,4-- d,4-- g,4-- a,4-- | % 14
  d,4-- fis,4-- a,4-- e,4-- | % 15
  d,4--\! a,4-- d,4-- a,4-- \breathe | % 16
  \break
  \key a \major \mark \default a,4--\f cis4-- e,4-- b,4-- | % 17
  e,4-- b,4-- e,4-- fis,4-- | % 18
  fis,4-- a,4-- cis4-- gis,4-- | % 19
  d,4-- a,4-- d,4-- e,4-- \breathe | % 20
  a,4--\< cis4-- e,4-- b,4-- | % 21
  e,4-- b,4-- e,4-- fis,4-- | % 22
  a,4-- a,4-- cis4-- b,4-- | % 23
  e,4--\! b,4-- e,4-- b,4-- \breathe | % 24
  \break
  \mark \default fis,4--\mf a,4-- cis4-- gis,4-- | % 25
  a,4-- e,4-- a,4-- b,4-- | % 26
  e,4-- gis,4-- b,4-- fis,4-- | % 27
  e,4-- b,4-- e,4-- fis,4-- \breathe | % 28
  fis,4--\> a,4-- cis4-- gis,4-- | % 29
  b,4-- fis,4-- b,4-- cis4-- | % 30
  gis,4--^\markup { \italic "rit." } gis,4-- b,4-- a,4-- | % 31
  a,4--\!\mp e,4-- a,4-- e,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \major \tempo "Tempo di valse" 4 = 114 \mark \default c4--\mp r2 | % 1
  c4-- r2 | % 2
  c4-- r2 | % 3
  c4-- r2 | % 4
  c4-- r2 | % 5
  d,4-- r2 | % 6
  b,4-- r2 | % 7
  g,4-- r2 | % 8
  \break
  \mark \default c4--\mf r2 | % 9
  b,4-- r2 | % 10
  f,4-- r2 | % 11
  c4-- r2 | % 12
  c4--\< r2 | % 13
  c4-- r2 | % 14
  c4-- r2 | % 15
  d,4--\! r2 | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default c4--\f r2 | % 17
  a,4-- r2 | % 18
  g,4-- r2 | % 19
  g,4-- r2 | % 20
  a,4--\< r2 | % 21
  c4-- r2 | % 22
  d,4-- r2 | % 23
  d,4--\! r2 | % 24
  \break
  \mark \default e,4\mf e,2 | % 25
  a,2. | % 26
  f,2 f,4 | % 27
  d,2. | % 28
  f,2\> f,4 | % 29
  d,2 \breathe d,4 | % 30
  g,2^\markup { \italic "rit." } g,4 | % 31
  e,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Adagio" 4 = 64 \mark \default d,2.--\p | % 1
  g,2.-- | % 2
  e,2.-- \breathe | % 3
  f,2.-- | % 4
  bes,2.-- | % 5
  g,2.-- \breathe | % 6
  a,2.-- | % 7
  a,2.-- | % 8
  \break
  \mark \default d,4--\mp f,4-- a,4-- \breathe | % 9
  g,4-- d,4-- d,4-- | % 10
  c4-- e,4-- g,4-- | % 11
  a,4-- c4-- c4-- \breathe | % 12
  bes,4--\< d,4-- f,4-- | % 13
  g,4-- d,4-- d,4-- | % 14
  a,4-- cis4-- e,4-- \breathe | % 15
  a,4--\! e,4-- e,4-- | % 16
  \break
  \mark \default d,4--\mf f,4-- a,4-- | % 17
  g,4-- d,4-- d,4-- \breathe | % 18
  c4-- e,4-- g,4-- | % 19
  a,4-- c4-- c4-- | % 20
  bes,4--\< d,4-- f,4-- \breathe | % 21
  g,4-- d,4-- d,4-- | % 22
  a,4-- cis4-- e,4-- | % 23
  a,4--\! e,4-- e,4-- \breathe | % 24
  \break
  \mark \default d,4--\f f,4-- a,4-- | % 25
  g,4-- d,4-- d,4-- | % 26
  c4-- e,4-- g,4-- \breathe | % 27
  f,4-- c4-- c4-- | % 28
  bes,4--\> d,4-- f,4-- | % 29
  g,4-- d,4-- d,4-- \breathe | % 30
  a,4--^\markup { \italic "rit." } cis4-- e,4-- | % 31
  d,4--\!\mp a,4-- a,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \major \tempo "Allegro maestoso" 2 = 52 \mark \default d,4\f d,4 d,4 d,4 | % 1
  b,2 b,2 | % 2
  g,4 g,4 g,2 | % 3
  g,2 \breathe g,2 | % 4
  e,2. e,4 | % 5
  g,2 g,2 | % 6
  a,4. a,4 a,4. \breathe | % 7
  d,1 | % 8
  \break
  \key a \major \mark \default a,2--\mp e,2-- | % 9
  a,2-- e,2-- | % 10
  b,2-- \breathe fis,2-- | % 11
  e,2-- b,2-- | % 12
  a,2--\< e,2-- | % 13
  a,2-- e,2-- \breathe | % 14
  a,2-- e,2-- | % 15
  a,2--\! e,2-- | % 16
  \break
  \key d \major \tempo "Più mosso" 2 = 56 \mark \default b,4--\f d,4-- fis,4-- cis4-- | % 17
  g,4-- d,4-- d,4-- a,4-- \breathe | % 18
  a,4-- cis4-- e,4-- b,4-- | % 19
  d,4-- a,4-- a,4-- e,4-- | % 20
  b,4--\< d,4-- fis,4-- cis4-- | % 21
  g,4-- d,4-- d,4-- a,4-- \breathe | % 22
  e,4-- g,4-- b,4-- fis,4-- | % 23
  a,4--\! e,4-- e,4-- b,4-- | % 24
  \break
  \mark \default d,4-.\ff r4 a,4-. r4 | % 25
  d,4-. r4 a,4-. r4 | % 26
  a,4-. r4 e,4-. r4 | % 27
  d,4-. r4 a,4-. r4 | % 28
  g,4-.\> r4 d,4-. r4 | % 29
  e,4-. r4 b,4-. r4 | % 30
  a,4-.^\markup { \italic "rit." } r4 e,4-. r4 | % 31
  d,4-.\!\mp r4 a,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \minor \tempo "Allegretto" 4 = 86 \mark \default b,1--\mp | % 1
  g,1-- | % 2
  e,1-- \breathe | % 3
  fis,1-- | % 4
  b,1-- | % 5
  g,1-- \breathe | % 6
  e,1-- | % 7
  fis,1-- | % 8
  \break
  \mark \default b,4-. r4 fis,4-. r4 | % 9
  g,4-. r4 d,4-. r4 | % 10
  e,4-. r4 b,4-. r4 | % 11
  fis,4-. r4 cis4-. r4 | % 12
  b,4-.\< r4 fis,4-. r4 | % 13
  g,4-. r4 d,4-. r4 | % 14
  e,4-. r4 b,4-. r4 | % 15
  fis,4-.\! r4 cis4-. r4 | % 16
  \break
  \mark \default b,4--\mf d,4-- fis,4-- cis4-- | % 17
  g,4-- d,4-- d,4-- a,4-- | % 18
  e,4-- g,4-- b,4-- fis,4-- \breathe | % 19
  fis,4-- cis4-- cis4-- g,4-- | % 20
  b,4--\< d,4-- fis,4-- cis4-- | % 21
  g,4-- d,4-- d,4-- a,4-- \breathe | % 22
  e,4-- g,4-- b,4-- fis,4-- | % 23
  fis,4--\! cis4-- cis4-- g,4-- | % 24
  \break
  \mark \default b,2--\f fis,2-- \breathe | % 25
  g,2-- d,2-- | % 26
  e,2-- b,2-- | % 27
  fis,2-- cis2-- \breathe | % 28
  b,2--\> fis,2-- | % 29
  e,2-- b,2-- | % 30
  fis,2--^\markup { \italic "rit." } cis2-- \breathe | % 31
  b,2--\!\mp fis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Latin groove" 4 = 106 \mark \default f,4.--\mf c8-. f,4.-- g,8-. | % 1
  bes,4.-- d,8-. bes,4-- c4-- | % 2
  c4.-- g,8-. c4.-- c8-. | % 3
  f,4.-- c8-. f,4-- g,4-- \breathe | % 4
  d,4.-- a,8-. d,4.-- e,8-. | % 5
  g,4.-- d,8-. g,4-- a,4-- | % 6
  e,4.-- g,8-. e,4.-- f,8-. | % 7
  f,4.-- c8-. f,4-- g,4-- \breathe | % 8
  \break
  \mark \default d,4.--\mp a,8-. d,4.-- e,8-. | % 9
  a,4.-- e,8-. a,4-- bes,4-- | % 10
  a,4.-- e,8-. a,4.-- bes,8-. | % 11
  bes,4.-- f,8-. bes,4-- c4-- \breathe | % 12
  f,4.--\< c8-. f,4.-- g,8-. | % 13
  c4.-- g,8-. c4-- c4-- | % 14
  f,4.-- c8-. f,4.-- g,8-. | % 15
  c4.--\! g,8-. c4-- c4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default f,4.--\mf c8-. f,4.-- g,8-. | % 17
  bes,4.-- f,8-. bes,4-- c4-- | % 18
  g,4.-- d,8-. g,4.-- a,8-. | % 19
  c4.-- g,8-. c4-- c4-- \breathe | % 20
  f,4.--\< c8-. f,4.-- g,8-. | % 21
  bes,4.-- f,8-. bes,4-- c4-- | % 22
  g,4.-- d,8-. g,4.-- a,8-. | % 23
  c4.--\! g,8-. c4-- c4-- \breathe | % 24
  \break
  \mark \default f,4.--\f c8-. f,4.-- g,8-. | % 25
  bes,4.-- d,8-. bes,4-- c4-- | % 26
  c4.-- g,8-. c4.-- c8-. | % 27
  f,4.-- c8-. f,4-- g,4-- \breathe | % 28
  bes,4.--\> f,8-. bes,4.-- c8-. | % 29
  g,4.-- d,8-. g,4-- a,4-- | % 30
  e,4.--^\markup { \italic "rit." } g,8-. e,4.-- f,8-. | % 31
  f,4.--\!\mp c8-. f,4-- g,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \major \tempo "Rock" 4 = 118 \mark \default g,8->\mf g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 1
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 2
  d,8-> d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 3
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> a,8-. fis,8-. g,8-. \breathe | % 4
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 5
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 6
  d,8-> d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 7
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. \breathe | % 8
  \break
  \key c \major \mark \default g,8->\mp g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 9
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 10
  f,8-> f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 11
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. \breathe | % 12
  g,8->\< g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 13
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. | % 14
  c8-> c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 15
  c8->\! c8-. c8-. c8-. c8-> g,8-. c8-. c8-. \breathe | % 16
  \break
  \key g \major \mark \default d,8->\f d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 17
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 18
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 19
  e,8-> e,8-. e,8-. e,8-. e,8-> b,8-. e,8-. fis,8-. \breathe | % 20
  c8->\< c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 21
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 22
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 23
  d,8->\! d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. \breathe | % 24
  \break
  \mark \default g,8->\ff g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 25
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 26
  d,8-> d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 27
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. \breathe | % 28
  e,8->\> e,8-. e,8-. e,8-. e,8-> e,8-. b,8-. fis,8-. | % 29
  a,8-> a,8-. a,8-. a,8-. a,8-> e,8-. a,8-. b,8-. | % 30
  d,8->^\markup { \italic "rit." } d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 31
  g,8->\!\mp g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Moderato" 4 = 66 \mark \default e,1--\p | % 1
  a,1-- | % 2
  fis,1-- \breathe | % 3
  g,1-- | % 4
  c1-- | % 5
  a,1-- \breathe | % 6
  b,1-- | % 7
  b,1-- | % 8
  \break
  \mark \default e,4-.\mp r4 b,4-. r4 | % 9
  a,4-. r4 e,4-. r4 | % 10
  d,4-. r4 a,4-. r4 | % 11
  b,4-. r4 d,4-. r4 | % 12
  c4-.\< r4 g,4-. r4 | % 13
  c4-. r4 e,4-. r4 | % 14
  b,4-. r4 fis,4-. r4 | % 15
  b,4-.\! r4 fis,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default e,4--\mf g,4-- b,4-- fis,4-- | % 17
  a,4-- e,4-- e,4-- b,4-- | % 18
  d,4-- fis,4-- a,4-- e,4-- \breathe | % 19
  b,4-- d,4-- d,4-- c4-- | % 20
  c4--\< e,4-- g,4-- c4-- | % 21
  c4-- e,4-- e,4-- c4-- \breathe | % 22
  b,4-- dis,4-- fis,4-- c4-- | % 23
  b,4--\! fis,4-- fis,4-- c4-- | % 24
  \break
  \mark \default e,2--\f \breathe b,2-- | % 25
  a,2-- e,2-- | % 26
  d,2-- a,2-- \breathe | % 27
  g,2-- d,2-- | % 28
  c2--\> g,2-- | % 29
  a,2-- \breathe e,2-- | % 30
  b,2--^\markup { \italic "rit." } fis,2-- | % 31
  e,2--\!\mp b,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \minor \tempo "Moderato" 4 = 84 \mark \default a,1--\mp | % 1
  d,1-- | % 2
  b,1-- \breathe | % 3
  e,1-- | % 4
  a,1-- | % 5
  d,1-- \breathe | % 6
  g,1-- | % 7
  e,1-- | % 8
  \break
  \mark \default a,4-. r4 e,4-. r4 | % 9
  d,4-. r4 a,4-. r4 | % 10
  b,4-. r4 d,4-. r4 | % 11
  e,4-. r4 b,4-. r4 | % 12
  a,4-.\< r4 e,4-. r4 | % 13
  d,4-. r4 a,4-. r4 | % 14
  g,4-. r4 d,4-. r4 | % 15
  e,4-.\! r4 b,4-. r4 | % 16
  \break
  \mark \default a,4--\mf c4-- e,4-- b,4-- | % 17
  d,4-- a,4-- a,4-- e,4-- | % 18
  b,4-- b,4-- d,4-- c4-- \breathe | % 19
  e,4-- b,4-- b,4-- f,4-- | % 20
  a,4--\< c4-- e,4-- b,4-- | % 21
  d,4-- a,4-- a,4-- e,4-- \breathe | % 22
  g,4-- b,4-- d,4-- a,4-- | % 23
  e,4--\! b,4-- b,4-- f,4-- | % 24
  \break
  \mark \default a,2--\f e,2-- \breathe | % 25
  d,2-- a,2-- | % 26
  b,2-- d,2-- | % 27
  e,2-- b,2-- \breathe | % 28
  a,2--\> e,2-- | % 29
  d,2-- a,2-- | % 30
  gis,2--^\markup { \italic "rit." } b,2-- \breathe | % 31
  a,2--\!\mp e,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Allegro moderato" 4 = 106 \mark \default d,2--\mf a,2-- | % 1
  b,2-- fis,2-- | % 2
  g,2-- d,2-- | % 3
  d,2-- \breathe a,2-- | % 4
  a,2-- e,2-- | % 5
  d,2-- a,2-- | % 6
  a,2-- e,2-- \breathe | % 7
  d,2-- a,2-- | % 8
  \break
  \key a \major \mark \default a,4-.\mp r4 e,4-. r4 | % 9
  d,4-. r4 a,4-. r4 | % 10
  b,4-. r4 fis,4-. r4 | % 11
  e,4-. r4 b,4-. r4 | % 12
  e,4-.\< r4 b,4-. r4 | % 13
  a,4-. r4 e,4-. r4 | % 14
  a,4-. r4 e,4-. r4 | % 15
  a,4-.\! r4 e,4-. r4 | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 114 \mark \default b,2--\mf fis,2-- | % 17
  b,2-- d,2-- | % 18
  fis,2-- cis2-- | % 19
  fis,2-- cis2-- \breathe | % 20
  b,2--\< fis,2-- | % 21
  g,2-- d,2-- | % 22
  g,2-- b,2-- | % 23
  a,2--\! e,2-- \breathe | % 24
  \break
  \mark \default d,4--\f fis,4-- a,4-- e,4-- | % 25
  b,4-- fis,4-- fis,4-- cis4-- | % 26
  g,4-- b,4-- d,4-- a,4-- | % 27
  d,4-- a,4-- a,4-- e,4-- \breathe | % 28
  g,4--\> b,4-- d,4-- a,4-- | % 29
  e,4-- b,4-- b,4-- fis,4-- | % 30
  a,4--^\markup { \italic "rit." } cis4-- e,4-- b,4-- | % 31
  d,4--\!\mp a,4-- a,4-- e,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key fis \minor \tempo "Moderato" 2 = 48 \mark \default fis,2\f fis,4 fis,4 | % 1
  d,4 d,4 d,2 | % 2
  e,4 e,4 e,2 \breathe | % 3
  e,2 e,2 | % 4
  a,2 a,2 | % 5
  e,2 e,2 \breathe | % 6
  eis,2. eis,4 | % 7
  fis,1 | % 8
  \break
  \key a \major \mark \default a,2--\mp e,2-- \breathe | % 9
  fis,2-- cis2-- | % 10
  b,2-- fis,2-- | % 11
  e,2-- b,2-- \breathe | % 12
  a,2--\< e,2-- | % 13
  d,2-- a,2-- | % 14
  a,2-- e,2-- \breathe | % 15
  a,2--\! e,2-- | % 16
  \break
  \key fis \minor \mark \default fis,4--\f a,4-- cis4-- gis,4-- | % 17
  b,4-- fis,4-- fis,4-- cis4-- \breathe | % 18
  e,4-- gis,4-- b,4-- fis,4-- | % 19
  a,4-- e,4-- e,4-- b,4-- | % 20
  d,4--\< fis,4-- a,4-- e,4-- \breathe | % 21
  b,4-- fis,4-- fis,4-- cis4-- | % 22
  b,4-- d,4-- fis,4-- cis4-- | % 23
  cis4--\! gis,4-- gis,4-- cis4-- \breathe | % 24
  \break
  \mark \default d,4-.\ff r4 a,4-. r4 | % 25
  d,4-. r4 a,4-. r4 | % 26
  e,4-. r4 b,4-. r4 | % 27
  b,4-. r4 fis,4-. r4 | % 28
  d,4-.\> r4 a,4-. r4 | % 29
  b,4-. r4 fis,4-. r4 | % 30
  eis,4-.^\markup { \italic "rit." } r4 gis,4-. r4 | % 31
  fis,4-.\!\mp r4 cis4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \major \tempo "Andante" 4 = 58 \mark \default c1--\p | % 1
  b,1-- \breathe | % 2
  c1-- | % 3
  g,1-- \breathe | % 4
  g,1-- | % 5
  c1-- \breathe | % 6
  b,1-- | % 7
  c1-- \breathe | % 8
  \break
  \mark \default c4-.\mp r4 g,4-. r4 | % 9
  f,4-. r4 c4-. r4 | % 10
  d,4-. r4 a,4-. r4 | % 11
  g,4-. r4 d,4-. r4 | % 12
  c4-.\< r4 g,4-. r4 | % 13
  f,4-. r4 c4-. r4 | % 14
  c4-. r4 g,4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default g,4--\f b,4-- d,4-- a,4-- | % 17
  c4-- g,4-- g,4-- c4-- \breathe | % 18
  f,4-- a,4-- c4-- g,4-- | % 19
  g,4-- d,4-- d,4-- a,4-- \breathe | % 20
  g,4--\< b,4-- d,4-- a,4-- | % 21
  c4-- g,4-- g,4-- c4-- \breathe | % 22
  d,4-- f,4-- a,4-- e,4-- | % 23
  g,4--\! d,4-- d,4-- a,4-- \breathe | % 24
  \break
  \mark \default c2.\mf c4 | % 25
  b,2. b,4 \breathe | % 26
  c2. c4 | % 27
  e,2. e,4 \breathe | % 28
  f,2\> f,4 f,4 | % 29
  d,2 d,4 d,4 \breathe | % 30
  b,2.^\markup { \italic "rit." } b,4 | % 31
  c1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Andante" 4 = 58 \mark \default d,1--\p | % 1
  a,1-- \breathe | % 2
  b,1-- | % 3
  fis,1-- \breathe | % 4
  g,1-- | % 5
  d,1-- \breathe | % 6
  g,1-- | % 7
  a,1-- \breathe | % 8
  \break
  \mark \default d,4-.\mp r4 a,4-. r4 | % 9
  a,4-. r4 e,4-. r4 | % 10
  d,4-. r4 fis,4-. r4 | % 11
  fis,4-. r4 cis4-. r4 | % 12
  g,4-.\< r4 d,4-. r4 | % 13
  d,4-. r4 a,4-. r4 | % 14
  b,4-. r4 d,4-. r4 | % 15
  a,4-.\! r4 e,4-. r4 | % 16
  \break
  \mark \default d,4--\mf fis,4-- a,4-- e,4-- | % 17
  a,4-- e,4-- e,4-- b,4-- \breathe | % 18
  d,4-- d,4-- fis,4-- e,4-- | % 19
  fis,4-- cis4-- cis4-- g,4-- \breathe | % 20
  g,4--\< b,4-- d,4-- a,4-- | % 21
  d,4-- a,4-- a,4-- e,4-- \breathe | % 22
  b,4-- b,4-- d,4-- cis4-- | % 23
  a,4--\! e,4-- e,4-- b,4-- \breathe | % 24
  \break
  \mark \default d,2--\f a,2-- | % 25
  a,2-- e,2-- \breathe | % 26
  b,2-- fis,2-- | % 27
  a,2-- cis2-- \breathe | % 28
  g,2--\> d,2-- | % 29
  d,2-- a,2-- \breathe | % 30
  a,2--^\markup { \italic "rit." } e,2-- | % 31
  d,2--\!\mp a,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Straight eighths" 4 = 124 \mark \default b,8->\mf b,8-. b,8-. b,8-. b,8-> b,8-. fis,8-. cis8-. | % 1
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. | % 2
  e8-> e8-. e8-. e8-. e8-> e8-. b,8-. e8-. | % 3
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> cis,8-. fis,8-. g,8-. | % 4
  b,,8-> b,,8-. b,8-. b,,8-. b,,8-> b,,8-. fis,8-. cis,8-. \breathe | % 5
  e,8-> e,8-. e,8-. e8-. e,8-> b,,8-. e,8-. fis,8-. | % 6
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. g,8-. | % 7
  b,,8-> b,,8-. b,,8-. b,8-. b,,8-> fis,8-. b,,8-. cis,8-. | % 8
  \break
  \key d \major \mark \default d8->\mp d8-. d'8-. d8-. d8-> d8-. a,8-. e8-. | % 9
  d8-> d8-. d8-. d'8-. d8-> a,8-. d8-. e8-. \breathe | % 10
  a,8-> a,8-. a8-. a,8-. a,8-> a,8-. e8-. b,8-. | % 11
  d8-> d8-. d8-. d'8-. d8-> a,8-. d8-. e8-. | % 12
  b8->\< b8-. b8-. b8-. b8-> b8-. fis8-. cis'8-. | % 13
  g8-> g8-. g8-. g8-. g8-> d8-. g8-. a8-. | % 14
  d8-> d8-. d'8-. d8-. d8-> d8-. a,8-. e8-. \breathe | % 15
  d8->\! d8-. d8-. d'8-. d8-> a,8-. d8-. e8-. | % 16
  \break
  \key b \minor \tempo "Più mosso" 4 = 133 \mark \default fis,8->\f fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. g,8-. | % 17
  b,8-> b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. cis8-. | % 18
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 19
  e,8-> e,8-. e,8-. e8-. e,8-> b,,8-. e,8-. fis,8-. \breathe | % 20
  a,8->\< a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 21
  d8-> d8-. d8-. d8-. d8-> a,8-. d8-. e8-. | % 22
  e,8-> e,8-. e8-. e,8-. e,8-> e,8-. b,,8-. fis,8-. | % 23
  fis,8->\! fis,8-. fis,8-. fis,8-. fis,8-> cis,8-. fis,8-. g,8-. | % 24
  \break
  \mark \default b,8->\ff b,8-. b8-. b,8-. b,8-> b,8-. fis8-. cis8-. \breathe | % 25
  g,8-> g,8-. g,8-. g8-. g,8-> d8-. g,8-. a,8-. | % 26
  a,8-> a,8-. a8-. a,8-. a,8-> a,8-. e8-. b,8-. | % 27
  d8-> d8-. d8-. d'8-. d8-> a,8-. d8-. e8-. | % 28
  g8->\> g8-. g8-. g8-. g8-> g8-. d8-. a8-. | % 29
  e8-> e8-. e8-. e'8-. e8-> b,8-. e8-. fis8-. \breathe | % 30
  fis8->^\markup { \italic "rit." } fis8-. fis8-. fis8-. fis8-> fis8-. cis8-. g8-. | % 31
  b,8->\!\mp b,8-. b,8-. b8-. b,8-> fis8-. b,8-. cis8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Moderato" 4 = 86 \mark \default e1--\mp | % 1
  a,1-- | % 2
  d1-- | % 3
  b,1-- \breathe | % 4
  e1-- | % 5
  a1-- | % 6
  d1-- | % 7
  b1-- \breathe | % 8
  \break
  \mark \default e4-. r4 b,4-. r4 | % 9
  a,4-. r4 e4-. r4 | % 10
  d4-. r4 a,4-. r4 | % 11
  b,4-. r4 fis4-. r4 | % 12
  e4-.\< r4 b,4-. r4 | % 13
  a4-. r4 e4-. r4 | % 14
  d4-. r4 a,4-. r4 | % 15
  b4-.\! r4 fis4-. r4 | % 16
  \break
  \mark \default e4--\mf g4-- b,4-- fis4-- | % 17
  a,4-- e4-- e4-- b,4-- | % 18
  d4-- fis4-- a,4-- e4-- | % 19
  b,4-- fis4-- fis4-- c4-- \breathe | % 20
  e4--\< g4-- b,4-- fis4-- | % 21
  a4-- e4-- e4-- b4-- | % 22
  d4-- fis4-- a,4-- e4-- | % 23
  b4--\! fis4-- fis4-- c'4-- \breathe | % 24
  \break
  \mark \default e2--\f b,2-- | % 25
  a,2-- e2-- | % 26
  d2-- a,2-- | % 27
  b,2-- \breathe fis2-- | % 28
  e2--\> b,2-- | % 29
  a2-- e2-- | % 30
  b2--^\markup { \italic "rit." } fis2-- \breathe | % 31
  e'2--\!\mp b2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key a \major \tempo "Alla marcia" 4 = 106 \mark \default a8-.\mf r8 e8-. r8 | % 1
  cis8-. r8 gis,8-. r8 | % 2
  d8-. r8 a,8-. r8 | % 3
  d8-. r8 a,8-. r8 | % 4
  a,8-. r8 e8-. r8 | % 5
  e8-. r8 b,8-. r8 | % 6
  e8-. r8 b,8-. r8 | % 7
  a8-. r8 e8-. r8 | % 8
  \break
  \mark \default a8-.\f r8 e8-. r8 | % 9
  e8-. r8 b,8-. r8 | % 10
  d8-. r8 a,8-. r8 | % 11
  a8-. r8 e8-. r8 | % 12
  a8-.\< r8 e8-. r8 | % 13
  fis8-. r8 cis8-. r8 | % 14
  b8-. r8 fis8-. r8 | % 15
  e'8-.\! r8 b8-. r8 | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default e8-. r8 b,8-. r8 | % 17
  d8-. r8 a,8-. r8 | % 18
  a,8-. r8 e8-. r8 | % 19
  a,8-. r8 e8-. r8 | % 20
  d8-.\< r8 a,8-. r8 | % 21
  d8-. r8 a,8-. r8 | % 22
  b,8-. r8 fis8-. r8 | % 23
  e8-.\! r8 b,8-. r8 | % 24
  \break
  \mark \default a8-.\ff r8 e8-. r8 | % 25
  cis8-. r8 gis,8-. r8 | % 26
  d8-. r8 a,8-. r8 | % 27
  b,8-. r8 fis8-. r8 | % 28
  fis8-.\> r8 cis8-. r8 | % 29
  b,8-. r8 fis8-. r8 | % 30
  e8-.^\markup { \italic "rit." } r8 b,8-. r8 | % 31
  a8-.\!\mp r8 e8-. r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Vivace" 4 = 110 \mark \default e,2--\mf b,,2-- | % 1
  a,2-- e,2-- | % 2
  fis,2-- cis,2-- | % 3
  b,2-- fis,2-- | % 4
  e2-- \breathe b,2-- | % 5
  fis,2-- cis,2-- | % 6
  dis,2-- fis,2-- | % 7
  e,2-- b,,2-- | % 8
  \break
  \key a \major \mark \default a,4-.\mp r4 e4-. r4 | % 9
  d4-. r4 a,4-. r4 | % 10
  d4-. r4 a,4-. r4 | % 11
  a,4-. r4 e4-. r4 | % 12
  a,4-.\< r4 e4-. r4 | % 13
  d4-. r4 a,4-. r4 | % 14
  d4-. r4 a,4-. r4 | % 15
  a,4-.\! r4 e4-. r4 | % 16
  \break
  \key e \major \mark \default e2--\mf b,2-- | % 17
  fis,2-- cis,2-- | % 18
  b,,2-- fis,2-- | % 19
  e,2-- b,,2-- | % 20
  a,2--\< \breathe e,2-- | % 21
  fis,2-- cis,2-- | % 22
  fis,2-- cis,2-- | % 23
  b,2--\! fis,2-- | % 24
  \break
  \mark \default e4--\f gis4-- b,4-- fis4-- \breathe | % 25
  a4-- e4-- e4-- b4-- | % 26
  fis4-- a4-- cis4-- gis4-- | % 27
  b4-- fis4-- fis4-- cis'4-- | % 28
  cis4--\> e4-- gis,4-- dis4-- | % 29
  fis4-- cis4-- cis4-- gis4-- \breathe | % 30
  b4--^\markup { \italic "rit." } dis'4-- fis4-- cis'4-- | % 31
  e4--\!\mp b,4-- b,4-- fis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key g \major \tempo "Adagio" 4 = 72 \mark \default g2.--\p | % 1
  d2.-- | % 2
  e2.-- | % 3
  b,2.-- \breathe | % 4
  c2.-- | % 5
  g,2.-- | % 6
  c2.-- | % 7
  d2.-- \breathe | % 8
  \break
  \mark \default g4--\mp b4-- d4-- | % 9
  d'4-- a4-- a4-- | % 10
  e4-- g4-- b,4-- | % 11
  b,4-- fis4-- fis4-- \breathe | % 12
  c4--\< e4-- g,4-- | % 13
  g4-- d4-- d4-- | % 14
  c'4-- e'4-- g4-- | % 15
  d4--\! a,4-- a,4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default g4--\mf b4-- d4-- | % 17
  d'4-- a4-- a4-- | % 18
  e4-- g4-- b,4-- | % 19
  b,4-- fis4-- fis4-- \breathe | % 20
  c4--\< e4-- g,4-- | % 21
  g4-- d4-- d4-- | % 22
  c'4-- e'4-- g4-- | % 23
  d4--\! a,4-- a,4-- \breathe | % 24
  \break
  \mark \default g4--\f b4-- d4-- | % 25
  d'4-- a4-- a4-- | % 26
  e4-- g4-- b,4-- | % 27
  b4-- fis4-- fis4-- \breathe | % 28
  c4--\> e4-- g,4-- | % 29
  g,4-- d4-- d4-- | % 30
  d4--^\markup { \italic "rit." } fis4-- a,4-- | % 31
  g4--\!\mp d4-- d4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Allegro" 4 = 80 \mark \default a1--\mp | % 1
  d'1-- | % 2
  g1-- \breathe | % 3
  e1-- | % 4
  a,1-- | % 5
  d1-- \breathe | % 6
  g1-- | % 7
  e1-- | % 8
  \break
  \mark \default a4-. r4 e4-. r4 | % 9
  d'4-. r4 a4-. r4 | % 10
  g4-. r4 d4-. r4 | % 11
  e4-. r4 b,4-. r4 | % 12
  a,4-.\< r4 e4-. r4 | % 13
  d4-. r4 a,4-. r4 | % 14
  g4-. r4 d4-. r4 | % 15
  e4-.\! r4 b,4-. r4 | % 16
  \break
  \mark \default a4--\mf c'4-- e4-- b4-- | % 17
  d'4-- a4-- a4-- e'4-- | % 18
  g4-- b4-- d4-- a4-- \breathe | % 19
  e4-- b,4-- b,4-- f4-- | % 20
  a,4--\< c4-- e4-- b,4-- | % 21
  d4-- a,4-- a,4-- e4-- \breathe | % 22
  g4-- b4-- d4-- a4-- | % 23
  e4--\! b,4-- b,4-- f4-- | % 24
  \break
  \mark \default a,2--\f e,2-- \breathe | % 25
  d2-- a,2-- | % 26
  g,2-- d,2-- | % 27
  e,2-- b,,2-- \breathe | % 28
  a,2--\> e,2-- | % 29
  d2-- a,2-- | % 30
  e,2--^\markup { \italic "rit." } b,,2-- \breathe | % 31
  a,2--\!\mp e,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \major \tempo "Tempo di valse" 4 = 108 \mark \default a,4--\mp r2 | % 1
  b,,4-- r2 | % 2
  e,4-- r2 | % 3
  e,4-- r2 | % 4
  fis,4-- r2 | % 5
  fis,4-- r2 | % 6
  e,4-- r2 | % 7
  e,4-- r2 | % 8
  \break
  \key e \major \mark \default e4--\mf r2 | % 9
  fis4-- r2 | % 10
  b,4-- r2 | % 11
  b,4-- r2 | % 12
  e4--\< r2 | % 13
  fis4-- r2 | % 14
  e4-- r2 | % 15
  b,4--\! r2 | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 116 \mark \default e,4--\f r2 | % 17
  gis,4-- r2 | % 18
  d,4-- r2 | % 19
  fis,4-- r2 | % 20
  b,4--\< r2 | % 21
  b,,4-- r2 | % 22
  fis,4-- r2 | % 23
  b,,4--\! r2 | % 24
  \break
  \mark \default a2.\mf | % 25
  a4 a2 | % 26
  e4 e4 e4 | % 27
  a,4 a,2 | % 28
  d2.\> | % 29
  b,2. \breathe | % 30
  e2^\markup { \italic "rit." } e4 | % 31
  a2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Driving rock" 4 = 112 \mark \default b,8->\mf b,8-. b8-. b,8-. b,8-> b,8-. fis8-. cis8-. | % 1
  e8-> e8-. e8-. e'8-. e8-> b,8-. e8-. fis8-. | % 2
  e8-> e8-. e'8-. e8-. e8-> e8-. b,8-. fis8-. | % 3
  fis8-> fis8-. fis8-. fis8-. fis8-> cis8-. fis8-. g8-. | % 4
  b,8-> b,8-. b8-. b,8-. b,8-> b,8-. fis8-. cis8-. \breathe | % 5
  e8-> e8-. e8-. e'8-. e8-> b,8-. e8-. fis8-. | % 6
  fis8-> fis8-. fis8-. fis8-. fis8-> fis8-. cis8-. g8-. | % 7
  b,8-> b,8-. b,8-. b8-. b,8-> fis8-. b,8-. cis8-. | % 8
  \break
  \key d \major \mark \default d8->\mp d8-. d'8-. d8-. d8-> d8-. a,8-. e8-. | % 9
  a,8-> a,8-. a,8-. a8-. a,8-> e8-. a,8-. b,8-. \breathe | % 10
  b,8-> b,8-. b8-. b,8-. b,8-> b,8-. fis8-. cis8-. | % 11
  a8-> a8-. a8-. a8-. a8-> e8-. a8-. b8-. | % 12
  d8->\< d8-. d'8-. d8-. d8-> d8-. a,8-. e8-. | % 13
  d8-> d8-. d8-. d'8-. d8-> a,8-. d8-. e8-. | % 14
  g8-> g8-. g8-. g8-. g8-> g8-. d8-. a8-. \breathe | % 15
  d8->\! d8-. d8-. d'8-. d8-> a,8-. d8-. e8-. | % 16
  \break
  \key b \minor \mark \default b,8->\f b,8-. b,8-. b,8-. b,8-> b,8-. fis,8-. cis8-. | % 17
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> cis,8-. fis,8-. g,8-. | % 18
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. g,8-. | % 19
  b,8-> b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. cis8-. \breathe | % 20
  g,8->\< g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 21
  a,8-> a,8-. a,8-. a,8-. a,8-> e,8-. a,8-. b,8-. | % 22
  e,8-> e,8-. e8-. e,8-. e,8-> e,8-. b,,8-. fis,8-. | % 23
  fis,8->\! fis,8-. fis,8-. fis,8-. fis,8-> cis,8-. fis,8-. g,8-. | % 24
  \break
  \mark \default b,,8->\ff b,,8-. b,8-. b,,8-. b,,8-> b,,8-. fis,8-. cis,8-. \breathe | % 25
  e,8-> e,8-. e,8-. e8-. e,8-> b,,8-. e,8-. fis,8-. | % 26
  e,8-> e,8-. e8-. e,8-. e,8-> e,8-. b,,8-. fis,8-. | % 27
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> cis,8-. fis,8-. g,8-. | % 28
  g,8->\> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 29
  a,8-> a,8-. a,8-. a,8-. a,8-> e,8-. a,8-. b,8-. \breathe | % 30
  fis,8->^\markup { \italic "rit." } fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. g,8-. | % 31
  b,,8->\!\mp b,,8-. b,,8-. b,8-. b,,8-> fis,8-. b,,8-. cis,8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \major \tempo "Adagio" 4 = 54 \mark \default e,2.--\pp | % 1
  cis,2.-- | % 2
  fis,2.-- \breathe | % 3
  b,2.-- | % 4
  e2.-- | % 5
  cis2.-- \breathe | % 6
  b,2.-- | % 7
  e,2.-- | % 8
  \break
  \mark \default a,4--\p r2 | % 9
  cis,4-- r2 | % 10
  b,4-- r2 | % 11
  b,4-- r2 | % 12
  fis,4--\< r2 | % 13
  fis,4-- r2 | % 14
  e4-- r2 | % 15
  fis,4--\! r2 | % 16
  \break
  \tempo "Più mosso" 4 = 58 \mark \default cis4-.\mp r4 gis,4-. | % 17
  fis4-. r4 cis4-. | % 18
  b,4-. r4 fis4-. | % 19
  b,4-. r4 fis4-. | % 20
  e4-.\< r4 b,4-. | % 21
  a,4-. r4 e4-. | % 22
  fis4-. r4 cis4-. | % 23
  b4-.\! r4 fis4-. | % 24
  \break
  \mark \default e,2.--\p | % 25
  a,2.-- | % 26
  fis,2.-- \breathe | % 27
  b,,2.-- | % 28
  cis,2.--\> | % 29
  fis,2.-- \breathe | % 30
  b,2.--^\markup { \italic "rit." } | % 31
  e,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \major \tempo "Moderato" 4 = 66 \mark \default b,2.--\p | % 1
  fis,2.-- | % 2
  gis,2.-- | % 3
  dis,2.-- \breathe | % 4
  e,2.-- | % 5
  b,,2.-- | % 6
  e,2.-- | % 7
  fis,2.-- \breathe | % 8
  \break
  \mark \default b,4--\mp dis4-- fis,4-- | % 9
  fis,4-- cis,4-- cis,4-- | % 10
  b,4-- b,4-- dis4-- | % 11
  dis4-- ais,4-- ais,4-- \breathe | % 12
  e,4--\< gis,4-- b,,4-- | % 13
  b,,4-- fis,4-- fis,4-- | % 14
  e,4-- gis,4-- b,,4-- | % 15
  fis,4--\! cis,4-- cis,4-- \breathe | % 16
  \break
  \mark \default b,4--\mf dis4-- fis,4-- | % 17
  fis,4-- cis,4-- cis,4-- | % 18
  b,4-- b,4-- dis4-- | % 19
  dis4-- ais,4-- ais,4-- \breathe | % 20
  e,4--\< gis,4-- b,,4-- | % 21
  b,,4-- fis,4-- fis,4-- | % 22
  e,4-- gis,4-- b,,4-- | % 23
  fis,4--\! cis,4-- cis,4-- \breathe | % 24
  \break
  \mark \default b4--\f dis'4-- fis4-- | % 25
  fis4-- cis4-- cis4-- | % 26
  gis,4-- b,4-- dis4-- | % 27
  dis4-- ais,4-- ais,4-- \breathe | % 28
  gis4--\> gis4-- b4-- | % 29
  b4-- fis4-- fis4-- | % 30
  fis4--^\markup { \italic "rit." } ais4-- cis4-- | % 31
  b,4--\!\mp fis4-- fis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Allegretto" 4 = 96 \mark \default d2--\mf a,2-- | % 1
  b2-- fis2-- | % 2
  g2-- d2-- | % 3
  e2-- b,2-- \breathe | % 4
  a,2-- e2-- | % 5
  d2-- a,2-- | % 6
  a2-- e2-- | % 7
  d2-- a,2-- \breathe | % 8
  \break
  \key a \major \mark \default a,4-.\mp r4 e4-. r4 | % 9
  d4-. r4 a,4-. r4 | % 10
  b,4-. r4 fis4-. r4 | % 11
  e4-. r4 b,4-. r4 | % 12
  a4-.\< r4 e4-. r4 | % 13
  e4-. r4 b,4-. r4 | % 14
  a4-. r4 e4-. r4 | % 15
  a4-.\! r4 e4-. r4 | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 103 \mark \default a,2--\mf e2-- | % 17
  d2-- a,2-- | % 18
  a,2-- e2-- | % 19
  d2-- a,2-- \breathe | % 20
  a,2--\< e2-- | % 21
  d2-- a,2-- | % 22
  e2-- b,2-- | % 23
  a2--\! e2-- \breathe | % 24
  \break
  \mark \default d4--\f fis4-- a,4-- e4-- | % 25
  e4-- b,4-- b,4-- fis4-- | % 26
  a,4-- cis4-- e4-- b,4-- | % 27
  a,4-- e4-- e4-- b,4-- \breathe | % 28
  b,4--\> d4-- fis4-- cis4-- | % 29
  e4-- b,4-- b,4-- fis4-- | % 30
  a4--^\markup { \italic "rit." } cis'4-- e4-- b4-- | % 31
  d4--\!\mp a,4-- a,4-- e4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \minor \tempo "Allegro" 4 = 82 \mark \default e,1--\mp | % 1
  c1-- | % 2
  a,1-- | % 3
  b,1-- \breathe | % 4
  g,1-- | % 5
  c1-- | % 6
  a,1-- | % 7
  b,,1-- \breathe | % 8
  \break
  \mark \default e,4-. r4 b,,4-. r4 | % 9
  c4-. r4 g,4-. r4 | % 10
  a,4-. r4 e,4-. r4 | % 11
  b,4-. r4 fis,4-. r4 | % 12
  g,4-.\< r4 b,4-. r4 | % 13
  c4-. r4 g,4-. r4 | % 14
  a,4-. r4 e,4-. r4 | % 15
  b,,4-.\! r4 fis,4-. r4 | % 16
  \break
  \mark \default e,4--\mf g,4-- b,,4-- fis,4-- | % 17
  c4-- g,4-- g,4-- d4-- | % 18
  a,4-- c4-- e,4-- b,4-- | % 19
  b,4-- fis,4-- fis,4-- c4-- \breathe | % 20
  g,4--\< g,4-- b,4-- a,4-- | % 21
  c4-- g,4-- g,4-- d4-- | % 22
  a,4-- c4-- e,4-- b,4-- | % 23
  b,,4--\! fis,4-- fis,4-- c,4-- \breathe | % 24
  \break
  \mark \default e,2--\f b,,2-- | % 25
  c2-- g,2-- | % 26
  a,2-- e,2-- | % 27
  b,2-- \breathe fis,2-- | % 28
  e,2--\> b,,2-- | % 29
  a,2-- e,2-- | % 30
  b,2--^\markup { \italic "rit." } fis,2-- \breathe | % 31
  e,2--\!\mp b,,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 110 \mark \default e,4--\mf gis,4-- b,,4-- fis,4-- | % 1
  a,4-- e,4-- a,4-- b,4-- | % 2
  fis,4-- a,4-- cis,4-- gis,4-- | % 3
  b,4-- fis,4-- b,4-- cis4-- | % 4
  e4-- gis,4-- b,4-- e4-- \breathe | % 5
  fis,4-- cis,4-- fis,4-- gis,4-- | % 6
  b,4-- dis4-- fis,4-- cis4-- | % 7
  e,4-- b,,4-- e4-- b,,4-- | % 8
  \break
  \mark \default b4--\mp dis'4-- fis4-- cis'4-- | % 9
  b4-- fis4-- b4-- cis'4-- \breathe | % 10
  b4-- dis'4-- fis4-- cis'4-- | % 11
  e'4-- b4-- e'4-- e'4-- | % 12
  b4--\< dis'4-- fis4-- cis'4-- | % 13
  cis4-- gis,4-- cis'4-- dis4-- | % 14
  fis4-- a4-- cis4-- gis4-- \breathe | % 15
  b4--\! fis4-- b4-- fis4-- | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default e'4--\f gis4-- b4-- e'4-- | % 17
  fis4-- cis4-- fis4-- gis4-- | % 18
  b,4-- dis4-- fis4-- cis4-- | % 19
  e4-- b,4-- e'4-- fis4-- \breathe | % 20
  cis4--\< e4-- gis,4-- dis4-- | % 21
  a4-- e4-- a4-- b4-- | % 22
  fis4-- a4-- cis4-- gis4-- | % 23
  b4--\! fis4-- b4-- fis4-- | % 24
  \break
  \mark \default e4--\mf gis4-- b,4-- fis4-- \breathe | % 25
  a4-- e4-- a4-- b4-- | % 26
  fis4-- a4-- cis4-- gis4-- | % 27
  b,4-- fis4-- b4-- cis4-- | % 28
  cis4--\> e4-- gis,4-- dis4-- | % 29
  fis4-- cis4-- fis4-- gis4-- \breathe | % 30
  b4--^\markup { \italic "rit." } dis'4-- fis4-- cis'4-- | % 31
  e4--\!\mp b,4-- e'4-- b,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key cis \minor \tempo "Waltz" 4 = 110 \mark \default cis'4--\mp r2 | % 1
  e4-- r2 | % 2
  fis4-- r2 | % 3
  dis4-- r2 | % 4
  gis4-- r2 | % 5
  gis4-- r2 | % 6
  gis4-- r2 | % 7
  gis,4-- r2 | % 8
  \break
  \key e \major \mark \default e4--\mf r2 | % 9
  gis,4-- r2 | % 10
  fis4-- r2 | % 11
  fis4-- r2 | % 12
  e'4--\< r2 | % 13
  fis4-- r2 | % 14
  cis4-- r2 | % 15
  b,4--\! r2 | % 16
  \break
  \key cis \minor \mark \default cis4--\f r2 | % 17
  cis4-- r2 | % 18
  b,4-- r2 | % 19
  b,4-- r2 | % 20
  a4--\< r2 | % 21
  cis4-- r2 | % 22
  fis4-- r2 | % 23
  dis4--\! r2 | % 24
  \break
  \mark \default gis,4\mf gis,2 | % 25
  cis,4 cis,2 | % 26
  fis,2 fis,4 | % 27
  gis,4 gis,2 | % 28
  a,4.\> a,4. | % 29
  b,4. b,4. \breathe | % 30
  gis,2^\markup { \italic "rit." } gis,4 | % 31
  cis,2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \major \tempo "Andante" 4 = 64 \mark \default g1--\p | % 1
  e1-- | % 2
  c1-- \breathe | % 3
  d1-- | % 4
  g1-- | % 5
  e1-- \breathe | % 6
  c1-- | % 7
  d1-- | % 8
  \break
  \mark \default g4-.\mp r4 d4-. r4 | % 9
  e4-. r4 b,4-. r4 | % 10
  c4-. r4 g,4-. r4 | % 11
  d4-. r4 a,4-. r4 | % 12
  g4-.\< r4 d4-. r4 | % 13
  e4-. r4 b,4-. r4 | % 14
  c'4-. r4 g4-. r4 | % 15
  d4-.\! r4 a,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default g4--\mf b4-- d4-- a4-- | % 17
  e4-- b,4-- b,4-- fis4-- | % 18
  c4-- e4-- g,4-- d4-- \breathe | % 19
  d4-- a,4-- a,4-- e4-- | % 20
  g4--\< b4-- d4-- a4-- | % 21
  e4-- b,4-- b,4-- fis4-- \breathe | % 22
  c'4-- e'4-- g4-- d'4-- | % 23
  d4--\! a,4-- a,4-- e4-- | % 24
  \break
  \mark \default g2--\f d2-- \breathe | % 25
  e2-- b,2-- | % 26
  c2-- g,2-- | % 27
  d2-- a,2-- \breathe | % 28
  g2--\> d2-- | % 29
  e2-- b,2-- | % 30
  d'2--^\markup { \italic "rit." } a2-- \breathe | % 31
  g2--\!\mp d2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \major \tempo "Allegretto" 4 = 98 \mark \default a1--\mp | % 1
  e1-- | % 2
  d1-- | % 3
  e1-- \breathe | % 4
  cis1-- | % 5
  e1-- | % 6
  d1-- | % 7
  e1-- \breathe | % 8
  \break
  \mark \default a4-. r4 e4-. r4 | % 9
  e4-. r4 b,4-. r4 | % 10
  d4-. r4 a,4-. r4 | % 11
  e4-. r4 b,4-. r4 | % 12
  cis4-.\< r4 e4-. r4 | % 13
  e4-. r4 b,4-. r4 | % 14
  d4-. r4 a,4-. r4 | % 15
  e4-.\! r4 b,4-. r4 | % 16
  \break
  \mark \default a4--\mf cis'4-- e4-- b4-- | % 17
  e4-- b,4-- b,4-- fis4-- | % 18
  d4-- fis4-- a,4-- e4-- | % 19
  e4-- b,4-- b,4-- fis4-- \breathe | % 20
  cis4--\< cis4-- e4-- d4-- | % 21
  e4-- b,4-- b,4-- fis4-- | % 22
  d4-- fis4-- a,4-- e4-- | % 23
  e4--\! b,4-- b,4-- fis4-- \breathe | % 24
  \break
  \mark \default a2--\f e2-- | % 25
  e2-- b,2-- | % 26
  d2-- a,2-- | % 27
  e2-- b,2-- \breathe | % 28
  a,2--\> e2-- | % 29
  d2-- a,2-- | % 30
  e2--^\markup { \italic "rit." } b,2-- | % 31
  a2--\!\mp e2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Andante" 4 = 74 \mark \default fis1--\p | % 1
  a,1-- | % 2
  b,1-- \breathe | % 3
  b,1-- | % 4
  fis1-- | % 5
  cis1-- \breathe | % 6
  cis1-- | % 7
  fis1-- | % 8
  \break
  \key a \major \mark \default a,4-.\mp r4 e4-. r4 | % 9
  d4-. r4 a,4-. r4 | % 10
  b,4-. r4 fis4-. r4 | % 11
  e4-. r4 b,4-. r4 | % 12
  a4-.\< r4 e4-. r4 | % 13
  e4-. r4 b,4-. r4 | % 14
  a4-. r4 e4-. r4 | % 15
  a4-.\! r4 e4-. r4 | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4 = 79 \mark \default cis4--\f eis4-- gis,4-- d4-- | % 17
  cis4-- gis,4-- gis,4-- d4-- | % 18
  fis4-- a4-- cis4-- gis4-- \breathe | % 19
  d'4-- a4-- a4-- e'4-- | % 20
  e4--\< gis4-- b,4-- fis4-- | % 21
  a4-- e4-- e4-- b4-- \breathe | % 22
  b4-- d'4-- fis4-- cis'4-- | % 23
  cis'4--\! gis4-- gis4-- d'4-- | % 24
  \break
  \mark \default fis4\mf fis4 fis2 \breathe | % 25
  cis4 cis4 cis4 cis4 | % 26
  cis2 cis4 cis4 | % 27
  d2. d4 \breathe | % 28
  b,2.\> b,4 | % 29
  e2. e4 | % 30
  cis2.^\markup { \italic "rit." } cis4 \breathe | % 31
  fis1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Allegro moderato" 4 = 100 \mark \default b,2--\mf fis2-- | % 1
  e2-- b,2-- | % 2
  fis2-- cis2-- | % 3
  g,2-- d2-- \breathe | % 4
  fis2-- cis2-- | % 5
  fis2-- cis2-- | % 6
  fis2-- cis2-- | % 7
  b,2-- fis2-- \breathe | % 8
  \break
  \key d \major \mark \default d4-.\mp r4 a,4-. r4 | % 9
  e4-. r4 b,4-. r4 | % 10
  a4-. r4 e4-. r4 | % 11
  b,4-. r4 fis4-. r4 | % 12
  b,4-.\< r4 fis4-. r4 | % 13
  fis4-. r4 cis4-. r4 | % 14
  g,4-. r4 d4-. r4 | % 15
  d4-.\! r4 a,4-. r4 | % 16
  \break
  \key b \minor \mark \default g,2--\mf d2-- | % 17
  fis2-- cis2-- | % 18
  fis2-- cis2-- | % 19
  b2-- fis2-- \breathe | % 20
  g2--\< d2-- | % 21
  a2-- e2-- | % 22
  e2-- b,2-- | % 23
  fis2--\! cis2-- \breathe | % 24
  \break
  \mark \default fis4--\f ais4-- cis4-- g4-- | % 25
  g,4-- d4-- d4-- a,4-- | % 26
  fis4-- ais4-- cis4-- g4-- | % 27
  g4-- d4-- d4-- a4-- \breathe | % 28
  e4--\> g4-- b,4-- fis4-- | % 29
  a4-- e4-- e4-- b4-- | % 30
  fis4--^\markup { \italic "rit." } ais4-- cis4-- g4-- | % 31
  b,4--\!\mp fis4-- fis4-- cis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "The dotted rhythms bounce: play the short note short and light." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key b \major \tempo "Allegretto" 4. = 38 \mark \default b4.--\mf fis4.-- r2. | % 1
  gis4.-- dis4.-- r2. | % 2
  e4.-- b,4.-- r2. | % 3
  cis4.-- gis,4.-- r2. | % 4
  fis4.-- cis4.-- r2. | % 5
  b,4.-- fis4.-- r2. | % 6
  fis4.-- cis4.-- r2. | % 7
  b,4.-- fis4.-- r2. | % 8
  \break
  \mark \default b,4.\mp b,4. b,4. b,4. | % 9
  fis2. \breathe fis4. fis4. | % 10
  fis4. fis4. fis4. fis4. \breathe | % 11
  gis2. gis4. gis4. | % 12
  fis4.\< fis4. fis4. fis4. \breathe | % 13
  gis,4. gis,4. gis,4. gis,4. | % 14
  cis8 cis4 cis4 cis4. cis2 \breathe | % 15
  fis1.\! | % 16
  \break
  \tempo "Più mosso" 4. = 41 \mark \default fis4.--\f cis4.-- r2. | % 17
  b4.-- fis4.-- r2. | % 18
  gis4.-- dis4.-- r2. | % 19
  fis4.-- cis4.-- r2. | % 20
  fis4.--\< cis4.-- r2. | % 21
  b,4.-- fis4.-- r2. | % 22
  cis4.-- gis,4.-- r2. | % 23
  fis4.--\! cis4.-- r2. | % 24
  \break
  \mark \default fis4.--\mf cis4.-- r2. | % 25
  b,4.-- fis4.-- r2. | % 26
  cis'4.-- gis4.-- r2. | % 27
  fis4.-- cis4.-- r2. | % 28
  gis4.--\> dis4.-- r2. | % 29
  cis4.-- gis,4.-- r2. | % 30
  fis4.--^\markup { \italic "rit." } cis4.-- r2. | % 31
  b,4.--\!\mp fis4.-- r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Adagio" 4 = 64 \mark \default gis,1--\p | % 1
  cis1-- | % 2
  ais,1-- \breathe | % 3
  b,1-- | % 4
  e1-- | % 5
  cis1-- \breathe | % 6
  dis1-- | % 7
  dis1-- | % 8
  \break
  \mark \default gis,4-.\mp r4 dis4-. r4 | % 9
  cis4-. r4 gis,4-. r4 | % 10
  fis4-. r4 cis4-. r4 | % 11
  b,4-. r4 fis4-. r4 | % 12
  e4-.\< r4 b,4-. r4 | % 13
  cis'4-. r4 gis4-. r4 | % 14
  dis4-. r4 ais,4-. r4 | % 15
  dis4-.\! r4 ais,4-. r4 | % 16
  \break
  \mark \default gis,4--\mf b,4-- dis4-- ais,4-- | % 17
  cis4-- gis,4-- gis,4-- dis4-- | % 18
  fis4-- ais4-- cis4-- gis4-- \breathe | % 19
  b,4-- fis4-- fis4-- cis4-- | % 20
  e4--\< gis4-- b,4-- fis4-- | % 21
  cis'4-- gis4-- gis4-- dis'4-- \breathe | % 22
  dis4-- fisis4-- ais,4-- e4-- | % 23
  dis4--\! ais,4-- ais,4-- e4-- | % 24
  \break
  \mark \default gis,2--\f \breathe dis2-- | % 25
  cis2-- gis,2-- | % 26
  fis2-- cis2-- \breathe | % 27
  b,2-- fis2-- | % 28
  e2--\> b,2-- | % 29
  cis2-- \breathe gis,2-- | % 30
  dis2--^\markup { \italic "rit." } ais,2-- | % 31
  gis2--\!\mp dis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \minor \tempo "Moderato waltz" 4 = 124 \mark \default fis4--\mp r2 | % 1
  cis4-- r2 | % 2
  b,4-- r2 | % 3
  gis,4-- r2 | % 4
  fis4-- r2 | % 5
  cis4-- r2 | % 6
  cis4-- r2 | % 7
  cis4-- r2 | % 8
  \break
  \key a \major \mark \default a,4--\mf r2 | % 9
  fis,4-- r2 | % 10
  e,4-- r2 | % 11
  cis,4-- r2 | % 12
  e4--\< r2 | % 13
  e,4-- r2 | % 14
  d4-- r2 | % 15
  e,4--\! r2 | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4 = 133 \mark \default d4--\f r2 | % 17
  gis,4-- r2 | % 18
  cis4-- r2 | % 19
  cis4-- r2 | % 20
  d4--\< r2 | % 21
  gis,4-- r2 | % 22
  d4-- r2 | % 23
  gis4--\! r2 | % 24
  \break
  \mark \default fis4\mf fis4 fis4 | % 25
  b,4 b,2 | % 26
  cis4 cis4 cis4 | % 27
  fis4 fis2 | % 28
  d4\> d2 | % 29
  e4 e2 | % 30
  cis2^\markup { \italic "rit." } \breathe cis4 | % 31
  fis2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Allegretto" 4 = 86 \mark \default e1--\mp | % 1
  b,1-- | % 2
  a,1-- | % 3
  b,1-- \breathe | % 4
  e1-- | % 5
  b,1-- | % 6
  a1-- | % 7
  b,1-- \breathe | % 8
  \break
  \mark \default e4-. r4 b,4-. r4 | % 9
  b,4-. r4 fis4-. r4 | % 10
  a,4-. r4 e4-. r4 | % 11
  b,4-. r4 fis4-. r4 | % 12
  e4-.\< r4 b,4-. r4 | % 13
  b,4-. r4 fis4-. r4 | % 14
  a4-. r4 e4-. r4 | % 15
  b,4-.\! r4 fis4-. r4 | % 16
  \break
  \mark \default e4--\mf gis4-- b,4-- fis4-- | % 17
  b,4-- fis4-- fis4-- cis4-- | % 18
  a,4-- cis4-- e4-- b,4-- | % 19
  b,4-- fis4-- fis4-- cis4-- \breathe | % 20
  e4--\< gis4-- b,4-- fis4-- | % 21
  b,4-- fis4-- fis4-- cis4-- | % 22
  a4-- cis'4-- e4-- b4-- | % 23
  b,4--\! fis4-- fis4-- cis4-- \breathe | % 24
  \break
  \mark \default e2--\f b,2-- | % 25
  b,2-- fis2-- | % 26
  a,2-- e2-- | % 27
  b,2-- \breathe fis2-- | % 28
  e2--\> b,2-- | % 29
  a2-- e2-- | % 30
  b,2--^\markup { \italic "rit." } fis2-- \breathe | % 31
  e2--\!\mp b,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key cis \minor \tempo "Maestoso" 2 = 46 \mark \default cis,2\f cis,4 cis,4 | % 1
  b,,4. b,,4 b,,4. | % 2
  e,2 e,4 e,4 | % 3
  gis,4. gis,4 gis,4. \breathe | % 4
  e,2 e,2 | % 5
  gis,4. gis,4 gis,4. | % 6
  gis,4 gis,4 gis,2 | % 7
  cis,1 \breathe | % 8
  \break
  \mark \default gis2--\mp dis2-- | % 9
  cis2-- gis,2-- | % 10
  fis2-- cis2-- | % 11
  gis2-- \breathe dis2-- | % 12
  cis2--\< gis,2-- | % 13
  fis2-- cis2-- | % 14
  fis2-- cis2-- \breathe | % 15
  gis2--\! dis2-- | % 16
  \break
  \tempo "Più mosso" 2 = 49 \mark \default a,4--\f cis4-- e4-- b,4-- | % 17
  gis4-- dis4-- dis4-- a4-- | % 18
  cis'4-- e'4-- gis4-- dis'4-- \breathe | % 19
  e'4-- b4-- b4-- e'4-- | % 20
  fis4--\< a4-- cis4-- gis4-- | % 21
  cis'4-- gis4-- gis4-- dis'4-- | % 22
  fis4-- a4-- cis4-- gis4-- \breathe | % 23
  gis4--\! dis4-- dis4-- a4-- | % 24
  \break
  \mark \default cis4-.\ff r4 gis,4-. r4 | % 25
  fis4-. r4 cis4-. r4 | % 26
  gis4-. r4 dis4-. r4 | % 27
  a4-. r4 e4-. r4 | % 28
  fis4-.\> r4 cis4-. r4 | % 29
  b4-. r4 fis4-. r4 | % 30
  gis4-.^\markup { \italic "rit." } r4 dis4-. r4 | % 31
  cis4-.\!\mp r4 gis,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \major \tempo "Adagio" 4 = 70 \mark \default d1--\p | % 1
  a,1-- | % 2
  b,,1-- \breathe | % 3
  a,1-- | % 4
  a,1-- | % 5
  d1-- \breathe | % 6
  a,1-- | % 7
  d,1-- | % 8
  \break
  \key g \major \mark \default g,4-.\mp r4 d4-. r4 | % 9
  g,4-. r4 d4-. r4 | % 10
  c4-. r4 g,4-. r4 | % 11
  c4-. r4 g,4-. r4 | % 12
  g4-.\< r4 d4-. r4 | % 13
  b,4-. r4 fis4-. r4 | % 14
  c4-. r4 g,4-. r4 | % 15
  g,4-.\! r4 d4-. r4 | % 16
  \break
  \key d \major \mark \default a,4--\f cis4-- e,4-- b,4-- | % 17
  d4-- a,4-- a,4-- e4-- | % 18
  a,4-- cis4-- e,4-- b,4-- \breathe | % 19
  a,4-- e,4-- e,4-- b,4-- | % 20
  b,4--\< d4-- fis,4-- cis4-- | % 21
  fis,4-- cis,4-- cis,4-- g,4-- \breathe | % 22
  e,4-- g,4-- b,,4-- fis,4-- | % 23
  a,4--\! e,4-- e,4-- b,4-- | % 24
  \break
  \mark \default d2\mf d2 \breathe | % 25
  d4 d4 d2 | % 26
  a,2 a,2 | % 27
  b,4 b,4 b,2 \breathe | % 28
  g,4\> g,4 g,2 | % 29
  e,4 e,4 e,2 | % 30
  a,2.^\markup { \italic "rit." } \breathe a,4 | % 31
  d,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key b \major \tempo "Moderato" 4 = 56 \mark \default b,1~--\p b,4 | % 1
  e1~-- e4 \breathe | % 2
  gis1~-- gis4 | % 3
  fis1~-- fis4 \breathe | % 4
  b,1~-- b,4 | % 5
  e1~-- e4 \breathe | % 6
  cis1~-- cis4 | % 7
  fis1~-- fis4 \breathe | % 8
  \break
  \mark \default b,4--\mp dis4-- fis4-- cis4-- cis4-- | % 9
  e4-- b,4-- b,4-- fis4-- fis4-- \breathe | % 10
  gis,4-- b,4-- dis4-- ais,4-- ais,4-- | % 11
  fis4-- cis4-- cis4-- gis4-- gis4-- \breathe | % 12
  b,4--\< dis4-- fis4-- cis4-- cis4-- | % 13
  e4-- b,4-- b,4-- fis4-- fis4-- \breathe | % 14
  cis4-- e4-- gis,4-- dis4-- dis4-- | % 15
  fis4--\! cis4-- cis4-- gis4-- gis4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 60 \mark \default b,4--\mf dis4-- fis4-- cis4-- cis4-- | % 17
  e4-- b,4-- b,4-- fis4-- fis4-- \breathe | % 18
  gis,4-- b,4-- dis4-- ais,4-- ais,4-- | % 19
  fis4-- cis4-- cis4-- gis4-- gis4-- \breathe | % 20
  b,4--\< dis4-- fis4-- cis4-- cis4-- | % 21
  e4-- b,4-- b,4-- fis4-- fis4-- \breathe | % 22
  cis4-- e4-- gis,4-- dis4-- dis4-- | % 23
  fis4--\! cis4-- cis4-- gis4-- gis4-- \breathe | % 24
  \break
  \mark \default b,4--\f dis4-- fis4-- cis4-- cis4-- | % 25
  e4-- b,4-- b,4-- fis4-- fis4-- \breathe | % 26
  gis,4-- b,4-- dis4-- ais,4-- ais,4-- | % 27
  fis4-- cis4-- cis4-- gis4-- gis4-- \breathe | % 28
  b4--\> dis'4-- fis4-- cis'4-- cis'4-- | % 29
  e'4-- b4-- b4-- e'4-- e'4-- \breathe | % 30
  fis4--^\markup { \italic "rit." } ais4-- cis4-- gis4-- gis4-- | % 31
  b,4--\!\mp fis4-- fis4-- cis4-- cis4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \major \tempo "Moderato" 4 = 94 \mark \default fis1--\mp | % 1
  cis'1-- | % 2
  b1-- | % 3
  cis1-- \breathe | % 4
  ais,1-- | % 5
  cis1-- | % 6
  b,1-- | % 7
  cis1-- \breathe | % 8
  \break
  \mark \default fis4-. r4 cis4-. r4 | % 9
  cis'4-. r4 gis4-. r4 | % 10
  b4-. r4 fis4-. r4 | % 11
  cis4-. r4 gis,4-. r4 | % 12
  ais,4-.\< r4 cis4-. r4 | % 13
  cis4-. r4 gis,4-. r4 | % 14
  b,4-. r4 fis4-. r4 | % 15
  cis4-.\! r4 gis,4-. r4 | % 16
  \break
  \mark \default fis4--\mf ais4-- cis4-- gis4-- | % 17
  cis'4-- gis4-- gis4-- dis'4-- | % 18
  b4-- dis'4-- fis4-- cis'4-- | % 19
  cis4-- gis,4-- gis,4-- dis4-- \breathe | % 20
  ais,4--\< ais,4-- cis4-- b,4-- | % 21
  cis4-- gis,4-- gis,4-- dis4-- | % 22
  b,4-- dis4-- fis4-- cis4-- | % 23
  cis4--\! gis,4-- gis,4-- dis4-- \breathe | % 24
  \break
  \mark \default fis2--\f cis2-- | % 25
  cis'2-- gis2-- | % 26
  b2-- fis2-- | % 27
  cis2-- gis,2-- \breathe | % 28
  fis2--\> cis2-- | % 29
  dis'2-- fis2-- | % 30
  cis'2--^\markup { \italic "rit." } gis2-- | % 31
  fis2--\!\mp cis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \major \tempo "Adagio" 4 = 56 \mark \default a,2.--\pp | % 1
  e,2.-- | % 2
  e,2.-- \breathe | % 3
  a,2.-- | % 4
  a,2.-- | % 5
  e,2.-- \breathe | % 6
  e,2.-- | % 7
  a,2.-- | % 8
  \break
  \key e \major \mark \default e4--\p r2 | % 9
  b,4-- r2 | % 10
  a4-- r2 | % 11
  b,4-- r2 | % 12
  b,4--\< r2 | % 13
  b,4-- r2 | % 14
  a4-- r2 | % 15
  b,4--\! r2 | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 60 \mark \default fis4-.\mp r4 cis4-. | % 17
  b,4-. r4 fis4-. | % 18
  e4-. r4 b,4-. | % 19
  e4-. r4 b,4-. | % 20
  a,4-.\< r4 e4-. | % 21
  d4-. r4 a,4-. | % 22
  b4-. r4 fis4-. | % 23
  e'4-.\! r4 b4-. | % 24
  \break
  \mark \default a,2.--\p | % 25
  e,2.-- | % 26
  e,2.-- \breathe | % 27
  cis,2.-- | % 28
  d,2.--\> | % 29
  b,,2.-- \breathe | % 30
  e,2.--^\markup { \italic "rit." } | % 31
  a,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \major \tempo "Tempo di valse" 4 = 112 \mark \default b4--\mp r2 | % 1
  cis4-- r2 | % 2
  b,4-- r2 | % 3
  gis,4-- r2 | % 4
  cis4-- r2 | % 5
  cis4-- r2 | % 6
  fis4-- r2 | % 7
  fis4-- r2 | % 8
  \break
  \key e \major \mark \default e4--\mf r2 | % 9
  fis4-- r2 | % 10
  b,4-- r2 | % 11
  gis,4-- r2 | % 12
  gis,4--\< r2 | % 13
  fis4-- r2 | % 14
  e4-- r2 | % 15
  b,4--\! r2 | % 16
  \break
  \key b \major \mark \default fis4--\f r2 | % 17
  fis4-- r2 | % 18
  cis4-- r2 | % 19
  cis4-- r2 | % 20
  gis4--\< r2 | % 21
  gis,4-- r2 | % 22
  cis4-- r2 | % 23
  cis4--\! r2 | % 24
  \break
  \mark \default b,4\mf b,2 | % 25
  cis,2 cis,4 | % 26
  fis,4 fis,2 | % 27
  fis,4 fis,2 | % 28
  gis,4\> gis,2 | % 29
  cis,4 cis,2 \breathe | % 30
  fis,2^\markup { \italic "rit." } fis,4 | % 31
  b,,2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Allegretto" 4 = 100 \mark \default gis,4-.\mf r4 dis,4-. r4 | % 1
  e,4-. r4 b,,4-. r4 | % 2
  fis,4-. r4 cis,4-. r4 | % 3
  b,4-. r4 fis,4-. r4 | % 4
  gis,4-. r4 dis,4-. r4 | % 5
  cis4-. r4 gis,4-. r4 | % 6
  dis,4-. r4 ais,,4-. r4 | % 7
  gis,4-. r4 dis,4-. r4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default e4--\mp r2 | % 9
  ais,4-- r2 | % 10
  dis4-- r2 | % 11
  b,4-- r2 | % 12
  gis4--\< r2 | % 13
  gis4-- r2 | % 14
  gis4-- r2 | % 15
  ais,4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default e4--\mf gis4-- b,4-- fis4-- | % 17
  dis4-- ais,4-- ais,4-- e4-- | % 18
  dis4-- fisis4-- ais,4-- e4-- | % 19
  gis,4-- dis4-- dis4-- ais,4-- | % 20
  cis4--\< e4-- gis,4-- dis4-- \breathe | % 21
  dis4-- ais,4-- ais,4-- e4-- | % 22
  e4-- gis4-- b,4-- fis4-- | % 23
  dis'4--\! ais4-- ais4-- e'4-- | % 24
  \break
  \mark \default gis,1--\f | % 25
  e,1-- \breathe | % 26
  e,1-- | % 27
  dis,1-- | % 28
  e,1--\> | % 29
  fis,1-- | % 30
  dis,1--^\markup { \italic "rit." } \breathe | % 31
  gis,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \major \tempo "Andante" 4 = 74 \mark \default a2.--\p | % 1
  e2.-- | % 2
  fis2.-- | % 3
  cis2.-- \breathe | % 4
  d2.-- | % 5
  a,2.-- | % 6
  d2.-- | % 7
  e2.-- \breathe | % 8
  \break
  \mark \default a4--\mp cis'4-- e4-- | % 9
  e4-- b,4-- b,4-- | % 10
  fis4-- a4-- cis4-- | % 11
  cis'4-- gis4-- gis4-- \breathe | % 12
  d4--\< fis4-- a,4-- | % 13
  a,4-- e4-- e4-- | % 14
  d4-- fis4-- a,4-- | % 15
  e4--\! b,4-- b,4-- \breathe | % 16
  \break
  \mark \default a4--\mf cis'4-- e4-- | % 17
  e4-- b,4-- b,4-- | % 18
  fis4-- a4-- cis4-- | % 19
  cis'4-- gis4-- gis4-- \breathe | % 20
  d4--\< fis4-- a,4-- | % 21
  a,4-- e4-- e4-- | % 22
  d4-- fis4-- a,4-- | % 23
  e4--\! b,4-- b,4-- \breathe | % 24
  \break
  \mark \default a4--\f cis'4-- e4-- | % 25
  e4-- b,4-- b,4-- | % 26
  fis4-- a4-- cis4-- | % 27
  cis'4-- gis4-- gis4-- \breathe | % 28
  d4--\> fis4-- a,4-- | % 29
  a,4-- e4-- e4-- | % 30
  e4--^\markup { \italic "rit." } gis4-- b,4-- | % 31
  a4--\!\mp e4-- e4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key fis \major \tempo "Moderato" 4 = 64 \mark \default fis1~--\p fis4 | % 1
  cis1~-- cis4 \breathe | % 2
  cis1~-- cis4 | % 3
  fis1~-- fis4 \breathe | % 4
  dis1~-- dis4 | % 5
  b,1~-- b,4 \breathe | % 6
  cis1~-- cis4 | % 7
  fis1~-- fis4 \breathe | % 8
  \break
  \key cis \major \mark \default cis4-.\mp r4 gis,4-. r4 gis,4-. | % 9
  gis,4-. r4 dis4-. r4 dis4-. | % 10
  gis,4-. r4 dis4-. r4 dis4-. | % 11
  cis4-. r4 gis,4-. r4 gis,4-. | % 12
  cis4-.\< r4 gis,4-. r4 gis,4-. | % 13
  fis4-. r4 cis4-. r4 cis4-. | % 14
  fis4-. r4 cis4-. r4 cis4-. | % 15
  cis4-.\! r4 gis,4-. r4 gis,4-. | % 16
  \break
  \key fis \major \tempo "Più mosso" 4 = 69 \mark \default fis4--\f ais4-- cis4-- gis4-- gis4-- | % 17
  cis4-- gis,4-- gis,4-- dis4-- dis4-- \breathe | % 18
  dis4-- fis4-- ais,4-- eis4-- eis4-- | % 19
  ais4-- eis4-- eis4-- b4-- b4-- | % 20
  cis4--\< eis4-- gis,4-- dis4-- dis4-- \breathe | % 21
  dis4-- ais,4-- ais,4-- eis4-- eis4-- | % 22
  gis4-- b4-- dis4-- ais4-- ais4-- | % 23
  cis'4--\! gis4-- gis4-- dis'4-- dis'4-- \breathe | % 24
  \break
  \mark \default fis2\mf fis4 fis2 | % 25
  gis4 gis4 gis2 gis4 | % 26
  cis2. \breathe cis2 | % 27
  fis4 fis4 fis4 fis4 fis4 | % 28
  b,2\> b,4 b,2 \breathe | % 29
  gis,2 gis,4 gis,2 | % 30
  cis1^\markup { \italic "rit." } cis4 | % 31
  fis1\!\mp \breathe fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key cis \major \tempo "Moderato" 4 = 80 \mark \default cis1--\mp | % 1
  fis1-- | % 2
  gis1-- \breathe | % 3
  fis1-- | % 4
  cis1-- | % 5
  fis1-- \breathe | % 6
  gis,1-- | % 7
  fis1-- | % 8
  \break
  \mark \default cis4-. r4 gis,4-. r4 | % 9
  fis4-. r4 cis4-. r4 | % 10
  gis4-. r4 dis4-. r4 | % 11
  fis4-. r4 cis4-. r4 | % 12
  cis4-.\< r4 gis,4-. r4 | % 13
  fis4-. r4 cis4-. r4 | % 14
  gis,4-. r4 dis4-. r4 | % 15
  fis4-.\! r4 cis4-. r4 | % 16
  \break
  \mark \default cis4--\mf eis4-- gis,4-- dis4-- | % 17
  fis4-- cis4-- cis4-- gis4-- | % 18
  gis4-- bis4-- dis4-- ais4-- \breathe | % 19
  fis4-- cis4-- cis4-- gis4-- | % 20
  cis4--\< eis4-- gis,4-- dis4-- | % 21
  fis4-- cis4-- cis4-- gis4-- \breathe | % 22
  gis,4-- bis,4-- dis4-- ais,4-- | % 23
  fis4--\! cis4-- cis4-- gis4-- | % 24
  \break
  \mark \default cis2--\f gis,2-- \breathe | % 25
  fis2-- cis2-- | % 26
  gis2-- dis2-- | % 27
  fis2-- cis2-- \breathe | % 28
  cis2--\> gis,2-- | % 29
  fis2-- cis2-- | % 30
  gis,2--^\markup { \italic "rit." } dis2-- \breathe | % 31
  cis2--\!\mp gis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Rock" 4 = 118 \mark \default e8->\mf e8-. e'8-. e8-. e8-> e8-. b,8-. fis8-. | % 1
  cis8-> cis8-. cis8-. cis'8-. cis8-> gis,8-. cis8-. dis8-. | % 2
  fis8-> fis8-. fis8-. fis8-. fis8-> fis8-. cis8-. gis8-. | % 3
  b8-> b8-. b8-. b8-. b8-> fis8-. b8-. cis'8-. | % 4
  e'8-> e'8-. e'8-. e'8-. e'8-> e'8-. b8-. e'8-. \breathe | % 5
  cis'8-> cis'8-. cis'8-. cis'8-. cis'8-> gis8-. cis'8-. dis'8-. | % 6
  b8-> b8-. b8-. b8-. b8-> b8-. fis8-. cis'8-. | % 7
  e8-> e8-. e8-. e'8-. e8-> b,8-. e8-. fis8-. | % 8
  \break
  \mark \default e,8->\mp e,8-. e8-. e,8-. e,8-> e,8-. b,,8-. fis,8-. | % 9
  e,8-> e,8-. e,8-. e8-. e,8-> b,,8-. e,8-. fis,8-. \breathe | % 10
  e,8-> e,8-. e8-. e,8-. e,8-> e,8-. b,,8-. fis,8-. | % 11
  b,,8-> b,,8-. b,,8-. b,8-. b,,8-> fis,8-. b,,8-. cis,8-. | % 12
  b,,8->\< b,,8-. b,8-. b,,8-. b,,8-> b,,8-. fis,8-. cis,8-. | % 13
  e,8-> e,8-. e,8-. e8-. e,8-> b,,8-. e,8-. fis,8-. | % 14
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. gis,8-. \breathe | % 15
  b,8->\! b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. cis8-. | % 16
  \break
  \tempo "Più mosso" 4 = 127 \mark \default b8->\f b8-. b8-. b8-. b8-> b8-. fis8-. cis'8-. | % 17
  b8-> b8-. b8-. b8-. b8-> fis8-. b8-. cis'8-. | % 18
  cis8-> cis8-. cis'8-. cis8-. cis8-> cis8-. gis,8-. dis8-. | % 19
  fis8-> fis8-. fis8-. fis8-. fis8-> cis8-. fis8-. gis8-. \breathe | % 20
  b8->\< b8-. b8-. b8-. b8-> b8-. fis8-. cis'8-. | % 21
  b8-> b8-. b8-. b8-. b8-> fis8-. b8-. cis'8-. | % 22
  a8-> a8-. a8-. a8-. a8-> a8-. e8-. b8-. | % 23
  b8->\! b8-. b8-. b8-. b8-> fis8-. b8-. cis'8-. | % 24
  \break
  \mark \default e,8->\ff e,8-. e8-. e,8-. e,8-> e,8-. b,,8-. fis,8-. \breathe | % 25
  gis,8-> gis,8-. gis,8-. gis,8-. gis,8-> dis,8-. gis,8-. a,8-. | % 26
  a,8-> a,8-. a,8-. a,8-. a,8-> a,8-. e,8-. b,8-. | % 27
  b,8-> b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. cis8-. | % 28
  cis8->\> cis8-. cis8-. cis8-. cis8-> cis8-. gis,8-. dis8-. | % 29
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> cis,8-. fis,8-. gis,8-. \breathe | % 30
  b,8->^\markup { \italic "rit." } b,8-. b,8-. b,8-. b,8-> b,8-. fis,8-. cis8-. | % 31
  e,8->\!\mp e,8-. e,8-. e8-. e,8-> b,,8-. e,8-. fis,8-. | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 47" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key fis \minor \tempo "Andante" 4. = 36 \mark \default fis1.--\pp | % 1
  cis1.-- \breathe | % 2
  cis1.-- | % 3
  fis1.-- \breathe | % 4
  cis1.-- | % 5
  fis1.-- \breathe | % 6
  cis1.-- | % 7
  fis1.-- \breathe | % 8
  \break
  \key a \major \mark \default a1.--\p | % 9
  e1.-- \breathe | % 10
  a,1.-- | % 11
  e1.-- \breathe | % 12
  a1.--\< | % 13
  a1.-- \breathe | % 14
  a1.-- | % 15
  a1.--\! \breathe | % 16
  \break
  \key fis \minor \mark \default cis'4-.\mp r4 gis4-. r4 gis4-. r4 | % 17
  d'4-. r4 a4-. r4 a4-. r4 | % 18
  b4-. r4 fis4-. r4 fis4-. r4 | % 19
  cis4-. r4 gis,4-. r4 gis,4-. r4 | % 20
  cis4-.\< r4 gis,4-. r4 gis,4-. r4 | % 21
  fis4-. r4 cis4-. r4 cis4-. r4 | % 22
  b4-. r4 fis4-. r4 fis4-. r4 | % 23
  cis'4-.\! r4 gis4-. r4 gis4-. r4 | % 24
  \break
  \mark \default fis1.--\p | % 25
  d1.-- \breathe | % 26
  e1.-- | % 27
  cis1.-- \breathe | % 28
  d1.--\> | % 29
  e1.-- \breathe | % 30
  cis1.--^\markup { \italic "rit." } | % 31
  fis1.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \major \tempo "Adagio" 4 = 60 \mark \default fis,1--\p | % 1
  b,,1-- | % 2
  dis,1-- \breathe | % 3
  cis,1-- | % 4
  fis,1-- | % 5
  b,1-- \breathe | % 6
  gis,1-- | % 7
  cis1-- | % 8
  \break
  \mark \default fis4-.\mp r4 cis4-. r4 | % 9
  b,4-. r4 fis4-. r4 | % 10
  dis4-. r4 ais,4-. r4 | % 11
  cis4-. r4 gis,4-. r4 | % 12
  fis4-.\< r4 cis4-. r4 | % 13
  b4-. r4 fis4-. r4 | % 14
  gis4-. r4 dis4-. r4 | % 15
  cis'4-.\! r4 gis4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default fis4--\mf ais4-- cis4-- gis4-- | % 17
  b,4-- fis4-- fis4-- cis4-- | % 18
  dis4-- fis4-- ais,4-- eis4-- \breathe | % 19
  cis4-- gis,4-- gis,4-- dis4-- | % 20
  fis4--\< ais4-- cis4-- gis4-- | % 21
  b4-- fis4-- fis4-- cis'4-- \breathe | % 22
  gis4-- b4-- dis4-- ais4-- | % 23
  cis'4--\! gis4-- gis4-- dis'4-- | % 24
  \break
  \mark \default fis2--\f \breathe cis2-- | % 25
  b,2-- fis2-- | % 26
  dis2-- ais,2-- \breathe | % 27
  cis'2-- gis2-- | % 28
  fis2--\> cis2-- | % 29
  b2-- \breathe fis2-- | % 30
  cis2--^\markup { \italic "rit." } gis,2-- | % 31
  fis2--\!\mp cis2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key dis \minor \tempo "Allegro" 4 = 82 \mark \default dis1--\mp | % 1
  gis,1-- | % 2
  cis1-- | % 3
  ais,1-- \breathe | % 4
  dis1-- | % 5
  gis1-- | % 6
  cis'1-- | % 7
  ais1-- \breathe | % 8
  \break
  \mark \default dis4-. r4 ais,4-. r4 | % 9
  gis,4-. r4 dis4-. r4 | % 10
  cis4-. r4 gis,4-. r4 | % 11
  ais,4-. r4 eis4-. r4 | % 12
  dis4-.\< r4 ais,4-. r4 | % 13
  gis4-. r4 dis4-. r4 | % 14
  cis'4-. r4 gis4-. r4 | % 15
  ais4-.\! r4 eis4-. r4 | % 16
  \break
  \mark \default dis4--\mf fis4-- ais,4-- eis4-- | % 17
  gis,4-- dis4-- dis4-- ais,4-- | % 18
  cis4-- eis4-- gis,4-- dis4-- | % 19
  ais,4-- eis4-- eis4-- b,4-- \breathe | % 20
  dis4--\< fis4-- ais,4-- eis4-- | % 21
  gis4-- dis4-- dis4-- ais4-- | % 22
  cis'4-- eis4-- gis4-- dis'4-- | % 23
  ais4--\! eis4-- eis4-- b4-- \breathe | % 24
  \break
  \mark \default dis2--\f ais,2-- | % 25
  gis,2-- dis2-- | % 26
  cis2-- gis,2-- | % 27
  ais,2-- \breathe eis2-- | % 28
  dis2--\> ais,2-- | % 29
  gis2-- dis2-- | % 30
  ais,2--^\markup { \italic "rit." } eis2-- \breathe | % 31
  dis2--\!\mp ais,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key cis \minor \tempo "Allegretto" 4. = 74 \mark \default cis4.--\mf gis,4.-- | % 1
  cis4.-- gis,4.-- | % 2
  fis4.-- cis4.-- | % 3
  fis4.-- cis4.-- | % 4
  cis4.-- gis,4.-- | % 5
  cis4.-- gis,4.-- \breathe | % 6
  gis4.-- dis4.-- | % 7
  cis4.-- gis,4.-- | % 8
  \break
  \key e \major \mark \default b,4.\mp b,4. | % 9
  b,4. b,4. | % 10
  b,4. b,4. | % 11
  a,4. a,4. \breathe | % 12
  e,4.\< e,4. | % 13
  a,4. a,4. | % 14
  a,4. a,4. | % 15
  e,2.\! | % 16
  \break
  \key cis \minor \tempo "Più mosso" 4. = 79 \mark \default a,4.--\f e,4.-- | % 17
  fis,4.-- cis,4.-- \breathe | % 18
  gis,4.-- dis,4.-- | % 19
  gis,4.-- dis,4.-- | % 20
  a,4.--\< e,4.-- | % 21
  fis,4.-- cis,4.-- | % 22
  fis,4.-- cis,4.-- | % 23
  gis,4.--\! dis,4.-- \breathe | % 24
  \break
  \mark \default cis4.--\mf gis,4.-- | % 25
  cis4.-- gis,4.-- | % 26
  fis4.-- cis4.-- | % 27
  fis4.-- cis4.-- | % 28
  a,4.--\> e4.-- | % 29
  b,4.-- fis4.-- \breathe | % 30
  gis4.--^\markup { \italic "rit." } dis4.-- | % 31
  cis4.--\!\mp gis,4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \major \tempo "Andante" 4 = 66 \mark \default b,1--\p | % 1
  b,1-- | % 2
  e1-- \breathe | % 3
  e1-- | % 4
  b,1-- | % 5
  b,1-- \breathe | % 6
  fis,1-- | % 7
  b,,1-- | % 8
  \break
  \key e \major \mark \default e4-.\mp r4 b,4-. r4 | % 9
  cis4-. r4 gis,4-. r4 | % 10
  fis4-. r4 cis4-. r4 | % 11
  b,4-. r4 fis4-. r4 | % 12
  e4-.\< r4 b,4-. r4 | % 13
  a4-. r4 e4-. r4 | % 14
  a4-. r4 e4-. r4 | % 15
  e4-.\! r4 b,4-. r4 | % 16
  \break
  \key b \major \mark \default fis,4--\f ais,4-- cis,4-- gis,4-- | % 17
  fis,4-- cis,4-- cis,4-- gis,4-- | % 18
  b,4-- dis4-- fis,4-- cis4-- \breathe | % 19
  e4-- b,4-- b,4-- e4-- | % 20
  b,4--\< dis4-- fis,4-- cis4-- | % 21
  dis,4-- ais,,4-- ais,,4-- e,4-- \breathe | % 22
  e,4-- gis,4-- b,,4-- fis,4-- | % 23
  fis,4--\! cis,4-- cis,4-- gis,4-- | % 24
  \break
  \mark \default b,2.\mf \breathe b,4 | % 25
  b,2 b,4 b,4 | % 26
  fis,2 fis,2 | % 27
  e,4 e,4 e,2 \breathe | % 28
  e,4\> e,4 e,2 | % 29
  cis,4 cis,4 cis,2 | % 30
  fis,2.^\markup { \italic "rit." } \breathe fis,4 | % 31
  b,,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Bossa nova" 4 = 112 \mark \default gis,4.--\mf dis,8-. gis,4.-- ais,8-. | % 1
  dis,4.-- ais,,8-. dis4-- e,4-- | % 2
  gis,4.-- dis,8-. gis,4.-- ais,8-. | % 3
  cis4.-- gis,8-. cis4-- dis4-- | % 4
  gis,4.-- dis,8-. gis,4.-- ais,8-. \breathe | % 5
  cis4.-- gis,8-. cis4-- dis4-- | % 6
  dis,4.-- ais,,8-. dis,4.-- e,8-. | % 7
  gis,4.-- dis,8-. gis,4-- ais,4-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 112 \mark \default e,4--\mp r2 | % 9
  ais,,4-- r2 | % 10
  dis,4-- r2 | % 11
  b,,4-- r2 | % 12
  dis4--\< r2 | % 13
  ais,4-- r2 | % 14
  gis,4-- r2 | % 15
  ais,,4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 120 \mark \default e4.--\mf b,8-. e4.-- fis8-. | % 17
  dis4.-- ais,8-. dis'4-- e4-- | % 18
  dis4.-- ais,8-. dis4.-- e8-. | % 19
  gis4.-- dis8-. gis4-- ais4-- | % 20
  e4.--\< b,8-. e4.-- fis8-. \breathe | % 21
  fis4.-- cis8-. fis4-- gis4-- | % 22
  cis4.-- gis,8-. cis4.-- dis8-. | % 23
  dis4.--\! ais,8-. dis'4-- e4-- | % 24
  \break
  \mark \default gis,4.--\f dis,8-. gis,4.-- ais,8-. | % 25
  dis,4.-- ais,,8-. dis4-- e,4-- \breathe | % 26
  dis,4.-- ais,,8-. dis,4.-- e,8-. | % 27
  gis,4.-- dis,8-. gis,4-- ais,4-- | % 28
  e,4.--\> b,,8-. e,4.-- fis,8-. | % 29
  fis,4.-- cis,8-. fis,4-- gis,4-- | % 30
  dis,4.--^\markup { \italic "rit." } ais,,8-. dis,4.-- e,8-. \breathe | % 31
  gis,4.--\!\mp dis,8-. gis,4-- ais,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key fis \minor \tempo "Moderato" 4 = 74 \mark \default fis,1~--\p fis,4 | % 1
  b,1~-- b,4 | % 2
  gis,1~-- gis,4 \breathe | % 3
  a,1~-- a,4 | % 4
  d1~-- d4 | % 5
  b,1~-- b,4 \breathe | % 6
  cis1~-- cis4 | % 7
  cis1~-- cis4 | % 8
  \break
  \mark \default fis,4--\mp a,4-- cis,4-- gis,4-- gis,4-- \breathe | % 9
  b,,4-- fis,4-- fis,4-- cis,4-- cis,4-- | % 10
  e,4-- gis,4-- b,,4-- fis,4-- fis,4-- | % 11
  a,4-- e,4-- e,4-- b,4-- b,4-- \breathe | % 12
  d4--\< fis,4-- a,4-- e4-- e4-- | % 13
  b,4-- fis,4-- fis,4-- cis4-- cis4-- | % 14
  cis4-- eis,4-- gis,4-- d4-- d4-- \breathe | % 15
  cis4--\! gis,4-- gis,4-- d4-- d4-- | % 16
  \break
  \mark \default fis,4--\mf a,4-- cis,4-- gis,4-- gis,4-- | % 17
  b,,4-- fis,4-- fis,4-- cis,4-- cis,4-- \breathe | % 18
  e,4-- gis,4-- b,,4-- fis,4-- fis,4-- | % 19
  a,4-- e,4-- e,4-- b,4-- b,4-- | % 20
  d4--\< fis,4-- a,4-- e4-- e4-- \breathe | % 21
  b,4-- fis,4-- fis,4-- cis4-- cis4-- | % 22
  cis4-- eis,4-- gis,4-- d4-- d4-- | % 23
  cis4--\! gis,4-- gis,4-- d4-- d4-- \breathe | % 24
  \break
  \mark \default fis4--\f a4-- cis4-- gis4-- gis4-- | % 25
  b,4-- fis4-- fis4-- cis4-- cis4-- | % 26
  e4-- gis4-- b,4-- fis4-- fis4-- \breathe | % 27
  a,4-- e4-- e4-- b,4-- b,4-- | % 28
  d4--\> fis4-- a,4-- e4-- e4-- | % 29
  b,4-- fis4-- fis4-- cis4-- cis4-- \breathe | % 30
  cis4--^\markup { \italic "rit." } eis4-- gis,4-- d4-- d4-- | % 31
  fis4--\!\mp cis4-- cis4-- gis4-- gis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Lento" 4 = 58 \mark \default cis'1--\pp | % 1
  dis1-- | % 2
  gis,1-- \breathe | % 3
  cis1-- | % 4
  gis1-- | % 5
  ais,1-- \breathe | % 6
  gis1-- | % 7
  cis1-- | % 8
  \break
  \key aes \major \mark \default aes,1--\p \breathe | % 9
  bes,1-- | % 10
  ees1-- | % 11
  aes1-- \breathe | % 12
  ees'1--\< | % 13
  f1-- | % 14
  des1-- \breathe | % 15
  aes,1--\! | % 16
  \break
  \key cis \major \tempo "Più mosso" 4 = 62 \mark \default gis,4-.\mp r4 dis4-. r4 | % 17
  gis,4-. r4 dis4-. r4 | % 18
  cis4-. r4 gis,4-. r4 | % 19
  fis4-. r4 cis4-. r4 | % 20
  dis4-.\< r4 ais,4-. r4 | % 21
  gis,4-. r4 dis4-. r4 | % 22
  ais,4-. r4 eis4-. r4 | % 23
  gis4-.\! r4 dis4-. r4 | % 24
  \break
  \mark \default cis'1--\p | % 25
  dis1-- | % 26
  gis,1-- \breathe | % 27
  cis1-- | % 28
  fis1--\> | % 29
  dis1-- \breathe | % 30
  gis1--^\markup { \italic "rit." } | % 31
  cis1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegro" 4 = 96 \mark \default ais,,1--\mp | % 1
  gis,1-- | % 2
  fis,1-- | % 3
  eis,1-- \breathe | % 4
  ais,1-- | % 5
  gis,1-- | % 6
  fis,1-- | % 7
  eis,1-- \breathe | % 8
  \break
  \mark \default ais,,4-. r4 eis,4-. r4 | % 9
  gis,4-. r4 dis,4-. r4 | % 10
  fis,4-. r4 cis,4-. r4 | % 11
  eis,4-. r4 bis,,4-. r4 | % 12
  ais,4-.\< r4 eis,4-. r4 | % 13
  gis,4-. r4 dis,4-. r4 | % 14
  fis,4-. r4 cis,4-. r4 | % 15
  eis,4-.\! r4 bis,,4-. r4 | % 16
  \break
  \mark \default ais,,4--\mf cis,4-- eis,4-- bis,,4-- | % 17
  gis,4-- dis,4-- dis,4-- ais,4-- | % 18
  fis,4-- ais,4-- cis,4-- gis,4-- | % 19
  eis,4-- bis,,4-- bis,,4-- fis,4-- \breathe | % 20
  ais,4--\< cis4-- eis,4-- bis,4-- | % 21
  gis,4-- dis,4-- dis,4-- ais,4-- | % 22
  fis,4-- ais,4-- cis,4-- gis,4-- | % 23
  eis,4--\! bis,,4-- bis,,4-- fis,4-- \breathe | % 24
  \break
  \mark \default ais,,2--\f eis,2-- | % 25
  gis,2-- dis,2-- | % 26
  fis,2-- cis,2-- | % 27
  eis,2-- bis,,2-- \breathe | % 28
  ais,2--\> eis,2-- | % 29
  dis2-- ais,2-- | % 30
  eis,2--^\markup { \italic "rit." } bis,,2-- | % 31
  ais,2--\!\mp eis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key b \major \tempo "Vivace" 4 = 104 \mark \default b,2--\mf fis,2-- fis,4-- | % 1
  e,2-- b,,2-- b,,4-- | % 2
  cis2-- gis,2-- gis,4-- | % 3
  fis,2-- \breathe cis,2-- cis,4-- | % 4
  fis,2-- cis,2-- cis,4-- | % 5
  b,,2-- fis,2-- fis,4-- | % 6
  fis,2-- cis,2-- \breathe cis,4-- | % 7
  b,,2-- fis,2-- fis,4-- | % 8
  \break
  \mark \default fis4-.\mp r4 cis4-. r4 cis4-. | % 9
  b,4-. r4 fis4-. r4 fis4-. | % 10
  e4-. r4 b,4-. r4 b,4-. | % 11
  cis4-. r4 gis,4-. r4 gis,4-. | % 12
  fis4-.\< r4 cis4-. r4 cis4-. | % 13
  b4-. r4 dis'4-. r4 dis'4-. | % 14
  cis'4-. r4 gis4-. r4 gis4-. | % 15
  fis4-.\! r4 cis4-. r4 cis4-. | % 16
  \break
  \tempo "Più mosso" 4 = 112 \mark \default fis2--\mf cis2-- cis4-- | % 17
  fis2-- cis2-- cis4-- | % 18
  b,2-- fis2-- fis4-- | % 19
  gis,2-- \breathe dis2-- dis4-- | % 20
  cis2--\< gis,2-- gis,4-- | % 21
  fis2-- cis2-- cis4-- | % 22
  gis,2-- dis2-- \breathe dis4-- | % 23
  fis2--\! cis2-- cis4-- | % 24
  \break
  \mark \default b,4--\f dis4-- fis4-- cis4-- cis4-- | % 25
  gis,4-- b,4-- b,4-- ais,4-- ais,4-- | % 26
  cis4-- e4-- gis,4-- dis4-- dis4-- \breathe | % 27
  fis4-- cis4-- cis4-- gis4-- gis4-- | % 28
  gis4--\> b4-- dis4-- ais4-- ais4-- | % 29
  cis4-- gis,4-- gis,4-- dis4-- dis4-- | % 30
  fis4--^\markup { \italic "rit." } ais4-- cis4-- gis4-- gis4-- \breathe | % 31
  b,4--\!\mp fis4-- fis4-- cis4-- cis4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key fis \major \tempo "Jig tempo" 4. = 62 \mark \default fis4.--\mf cis4.-- | % 1
  cis4.-- gis,4.-- | % 2
  cis4.-- gis,4.-- | % 3
  dis4.-- ais,4.-- | % 4
  fis4.-- cis4.-- \breathe | % 5
  cis4.-- gis,4.-- | % 6
  cis4.-- gis,4.-- | % 7
  fis4.-- cis4.-- | % 8
  \break
  \key b \major \mark \default b,4.\mp b,4. | % 9
  gis,4. gis,4. \breathe | % 10
  fis,4. fis,4. | % 11
  b,4. b,4. | % 12
  fis,4.\< fis,4. | % 13
  b,4. b,4. | % 14
  b,4. b,4. \breathe | % 15
  b,2.\! | % 16
  \break
  \key fis \major \mark \default b,4.--\f fis,4.-- | % 17
  fis,4.-- cis,4.-- | % 18
  cis4.-- gis,4.-- | % 19
  cis4.-- gis,4.-- \breathe | % 20
  dis4.--\< ais,4.-- | % 21
  ais,4.-- eis,4.-- | % 22
  gis,4.-- dis,4.-- | % 23
  cis4.--\! gis,4.-- | % 24
  \break
  \mark \default fis4.--\mf cis4.-- \breathe | % 25
  dis4.-- ais,4.-- | % 26
  ais4.-- eis4.-- | % 27
  cis'4.-- gis4.-- | % 28
  dis4.--\> ais,4.-- | % 29
  gis,4.-- dis4.-- \breathe | % 30
  cis4.--^\markup { \italic "rit." } gis,4.-- | % 31
  fis4.--\!\mp cis4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key dis \minor \tempo "Andante" 4 = 62 \mark \default dis,2.--\p | % 1
  gis,2.-- | % 2
  eis,2.-- | % 3
  fis,2.-- \breathe | % 4
  b,2.-- | % 5
  gis,2.-- | % 6
  ais,2.-- | % 7
  ais,2.-- \breathe | % 8
  \break
  \mark \default dis4--\mp fis4-- ais,4-- | % 9
  gis,4-- dis4-- dis4-- | % 10
  cis4-- eis4-- gis,4-- | % 11
  fis4-- cis4-- cis4-- \breathe | % 12
  b4--\< dis'4-- fis4-- | % 13
  gis4-- dis4-- dis4-- | % 14
  ais,4-- cisis4-- eis4-- | % 15
  ais,4--\! eis4-- eis4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default dis4--\mf fis4-- ais,4-- | % 17
  gis,4-- dis4-- dis4-- | % 18
  cis4-- eis4-- gis,4-- | % 19
  fis4-- cis4-- cis4-- \breathe | % 20
  b4--\< dis'4-- fis4-- | % 21
  gis4-- dis4-- dis4-- | % 22
  ais,4-- cisis4-- eis4-- | % 23
  ais,4--\! eis4-- eis4-- \breathe | % 24
  \break
  \mark \default dis4--\f fis4-- ais,4-- | % 25
  gis,4-- dis4-- dis4-- | % 26
  cis4-- eis4-- gis,4-- | % 27
  fis4-- cis4-- cis4-- \breathe | % 28
  b4--\> dis'4-- fis4-- | % 29
  gis4-- dis4-- dis4-- | % 30
  ais4--^\markup { \italic "rit." } cisis'4-- eis4-- | % 31
  dis'4--\!\mp ais4-- ais4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Allegretto" 4 = 90 \mark \default e1--\mp | % 1
  cis1-- | % 2
  a,1-- | % 3
  b,1-- \breathe | % 4
  e1-- | % 5
  cis1-- | % 6
  a,1-- | % 7
  b,1-- \breathe | % 8
  \break
  \mark \default e4-. r4 b,4-. r4 | % 9
  cis4-. r4 gis,4-. r4 | % 10
  a,4-. r4 e4-. r4 | % 11
  b,4-. r4 fis4-. r4 | % 12
  e4-.\< r4 b,4-. r4 | % 13
  cis4-. r4 gis,4-. r4 | % 14
  a,4-. r4 e4-. r4 | % 15
  b,4-.\! r4 fis4-. r4 | % 16
  \break
  \mark \default e4--\mf gis4-- b,4-- fis4-- | % 17
  cis4-- gis,4-- gis,4-- dis4-- | % 18
  a,4-- cis4-- e4-- b,4-- | % 19
  b,4-- fis4-- fis4-- cis4-- \breathe | % 20
  e4--\< gis4-- b,4-- fis4-- | % 21
  cis4-- gis,4-- gis,4-- dis4-- | % 22
  a,4-- cis4-- e4-- b,4-- | % 23
  b,4--\! fis4-- fis4-- cis4-- \breathe | % 24
  \break
  \mark \default e2--\f b,2-- | % 25
  cis2-- gis,2-- | % 26
  a,2-- e2-- | % 27
  b,2-- \breathe fis2-- | % 28
  e2--\> b,2-- | % 29
  a2-- e2-- | % 30
  b2--^\markup { \italic "rit." } fis2-- \breathe | % 31
  e2--\!\mp b,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Allegretto" 4 = 96 \mark \default cis4-.\mf r4 gis,4-. r4 | % 1
  ais,4-. r4 eis4-. r4 | % 2
  gis,4-. r4 dis4-. r4 | % 3
  gis,4-. r4 dis4-. r4 | % 4
  cis4-. r4 gis,4-. r4 | % 5
  ais4-. r4 eis4-. r4 | % 6
  gis4-. r4 dis4-. r4 | % 7
  cis4-. r4 gis,4-. r4 | % 8
  \break
  \key aes \major \mark \default aes2--\mp ees2-- | % 9
  ees2-- bes,2-- | % 10
  f2-- c2-- | % 11
  f2-- aes2-- \breathe | % 12
  aes2--\< ees2-- | % 13
  f2-- c2-- | % 14
  des2-- aes,2-- | % 15
  aes,2--\! ees2-- \breathe | % 16
  \break
  \key cis \major \tempo "Più mosso" 4 = 103 \mark \default cis4--\mf eis4-- gis,4-- dis4-- | % 17
  ais,4-- eis4-- eis4-- bis,4-- | % 18
  dis4-- fis4-- ais,4-- eis4-- | % 19
  dis4-- ais,4-- ais,4-- eis4-- \breathe | % 20
  gis,4--\< bis,4-- dis4-- ais,4-- | % 21
  gis,4-- dis4-- dis4-- ais,4-- | % 22
  ais,4-- cis4-- eis4-- bis,4-- | % 23
  gis4--\! dis4-- dis4-- ais4-- \breathe | % 24
  \break
  \mark \default cis1--\f | % 25
  ais,1-- | % 26
  gis,1-- | % 27
  gis,1-- \breathe | % 28
  ais,1--\> | % 29
  dis1-- | % 30
  gis1--^\markup { \italic "rit." } | % 31
  cis1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key dis \minor \tempo "Adagio" 4 = 58 \mark \default dis,2.--\pp | % 1
  fis,2.-- | % 2
  cis,2.-- \breathe | % 3
  fis,2.-- | % 4
  ais,2.-- | % 5
  dis2.-- \breathe | % 6
  ais,2.-- | % 7
  dis,2.-- | % 8
  \break
  \key fis \major \mark \default cis4--\p r2 | % 9
  cis4-- r2 | % 10
  gis4-- r2 | % 11
  gis,4-- r2 | % 12
  fis4--\< r2 | % 13
  fis4-- r2 | % 14
  b4-- r2 | % 15
  cis4--\! r2 | % 16
  \break
  \key dis \minor \mark \default dis4-.\mp r4 ais,4-. | % 17
  gis4-. r4 dis4-. | % 18
  ais,4-. r4 eis4-. | % 19
  ais,4-. r4 eis4-. | % 20
  dis4-.\< r4 ais,4-. | % 21
  b,4-. r4 fis4-. | % 22
  gis,4-. r4 dis4-. | % 23
  ais,4-.\! r4 eis4-. | % 24
  \break
  \mark \default ais,,2.--\p | % 25
  dis,2.-- | % 26
  cis,2.-- \breathe | % 27
  fis,2.-- | % 28
  b,2.--\> | % 29
  cis2.-- \breathe | % 30
  ais,2.--^\markup { \italic "rit." } | % 31
  dis,2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Tempo di marcia" 4 = 106 \mark \default e4-.\mf r4 b,4-. r4 | % 1
  a4-. r4 e4-. r4 | % 2
  fis4-. r4 cis4-. r4 | % 3
  b,4-. r4 fis4-. r4 | % 4
  e4-. r4 b,4-. r4 | % 5
  fis4-. r4 cis4-. r4 | % 6
  b4-. r4 fis4-. r4 | % 7
  e4-. r4 b,4-. r4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 106 \mark \default cis4--\f r2 | % 9
  cis4-- r2 | % 10
  b,4-- r2 | % 11
  b,4-- r2 | % 12
  e4--\< r2 | % 13
  e4-- r2 | % 14
  fis4-- r2 | % 15
  fis4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 114 \mark \default b,4-. r4 fis4-. r4 | % 17
  e4-. r4 b,4-. r4 | % 18
  cis4-. r4 gis,4-. r4 | % 19
  fis4-. r4 cis4-. r4 | % 20
  b,4-.\< r4 fis4-. r4 | % 21
  e4-. r4 b,4-. r4 | % 22
  fis4-. r4 cis4-. r4 | % 23
  b4-.\! r4 fis4-. r4 | % 24
  \break
  \mark \default e,4-.\ff r4 b,,4-. r4 | % 25
  fis,4-. r4 cis,4-. r4 | % 26
  b,4-. r4 fis,4-. r4 | % 27
  e,4-. r4 b,,4-. r4 | % 28
  a,4-.\> r4 e,4-. r4 | % 29
  fis,4-. r4 cis,4-. r4 | % 30
  b,4-.^\markup { \italic "rit." } r4 fis,4-. r4 | % 31
  e,4-.\!\mp r4 b,,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Adagio" 4 = 64 \mark \default cis1--\p | % 1
  fis,1-- | % 2
  ais,1-- \breathe | % 3
  gis,1-- | % 4
  cis1-- | % 5
  fis1-- \breathe | % 6
  dis1-- | % 7
  gis1-- | % 8
  \break
  \mark \default cis4-.\mp r4 gis,4-. r4 | % 9
  fis4-. r4 cis4-. r4 | % 10
  ais4-. r4 eis4-. r4 | % 11
  gis4-. r4 dis4-. r4 | % 12
  eis4-.\< r4 gis4-. r4 | % 13
  fis4-. r4 cis4-. r4 | % 14
  dis4-. r4 ais,4-. r4 | % 15
  gis4-.\! r4 dis4-. r4 | % 16
  \break
  \mark \default cis4--\mf eis4-- gis,4-- dis4-- | % 17
  fis4-- cis4-- cis4-- gis4-- | % 18
  ais4-- cis'4-- eis4-- bis4-- \breathe | % 19
  gis4-- dis4-- dis4-- ais4-- | % 20
  eis4--\< eis4-- gis4-- fis4-- | % 21
  fis4-- cis4-- cis4-- gis4-- \breathe | % 22
  dis4-- fis4-- ais,4-- eis4-- | % 23
  gis4--\! dis4-- dis4-- ais4-- | % 24
  \break
  \mark \default cis2--\f gis,2-- \breathe | % 25
  fis,2-- cis2-- | % 26
  ais,2-- eis,2-- | % 27
  gis,2-- dis2-- \breathe | % 28
  eis,2--\> gis,2-- | % 29
  fis,2-- cis2-- | % 30
  gis,2--^\markup { \italic "rit." } dis2-- \breathe | % 31
  cis2--\!\mp gis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ais \minor \tempo "Allegro" 4. = 70 \mark \default ais,4.--\mf eis,4.-- | % 1
  gis4.-- dis4.-- | % 2
  cis4.-- gis,4.-- | % 3
  dis4.-- ais,4.-- | % 4
  ais,4.-- eis,4.-- | % 5
  gis4.-- dis4.-- | % 6
  eis4.-- bis,4.-- \breathe | % 7
  ais,4.-- eis,4.-- | % 8
  \break
  \key cis \major \mark \default cis4.\mp cis4. | % 9
  dis4. dis4. | % 10
  fis4. fis4. | % 11
  cis4. cis4. | % 12
  cis4.\< cis4. | % 13
  cis4. cis4. \breathe | % 14
  cis2 cis4 | % 15
  cis2.\! | % 16
  \break
  \key ais \minor \tempo "Più mosso" 4. = 75 \mark \default eis,4.--\f bis,4.-- | % 17
  fis,4.-- cis4.-- | % 18
  eis,4.-- bis,4.-- | % 19
  ais,4.-- eis,4.-- | % 20
  eis,4.--\< bis,4.-- \breathe | % 21
  eis,4.-- bis,4.-- | % 22
  fis,4.-- cis4.-- | % 23
  eis4.--\! bis,4.-- | % 24
  \break
  \mark \default eis4.--\mf bis,4.-- | % 25
  ais,4.-- eis,4.-- | % 26
  dis4.-- ais,4.-- | % 27
  ais4.-- eis4.-- \breathe | % 28
  fis4.--\> cis4.-- | % 29
  gis4.-- dis4.-- | % 30
  eis4.--^\markup { \italic "rit." } bis,4.-- | % 31
  ais,4.--\!\mp eis,4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key cis \minor \tempo "Allegretto" 4 = 90 \mark \default cis1--\mp | % 1
  a,1-- | % 2
  fis,1-- | % 3
  gis,1-- \breathe | % 4
  cis1-- | % 5
  a1-- | % 6
  fis1-- | % 7
  gis,1-- \breathe | % 8
  \break
  \mark \default cis4-. r4 gis,4-. r4 | % 9
  a,4-. r4 e4-. r4 | % 10
  fis,4-. r4 cis4-. r4 | % 11
  gis,4-. r4 dis4-. r4 | % 12
  cis4-.\< r4 gis,4-. r4 | % 13
  a4-. r4 e4-. r4 | % 14
  fis4-. r4 cis4-. r4 | % 15
  gis,4-.\! r4 dis4-. r4 | % 16
  \break
  \mark \default cis4--\mf e4-- gis,4-- dis4-- | % 17
  a,4-- e4-- e4-- b,4-- | % 18
  fis,4-- a,4-- cis4-- gis,4-- | % 19
  gis,4-- dis4-- dis4-- a,4-- \breathe | % 20
  cis4--\< e4-- gis,4-- dis4-- | % 21
  a4-- e4-- e4-- b4-- | % 22
  fis4-- a4-- cis4-- gis4-- | % 23
  gis,4--\! dis4-- dis4-- a,4-- \breathe | % 24
  \break
  \mark \default cis2--\f gis,2-- | % 25
  a,2-- e2-- | % 26
  fis,2-- cis2-- | % 27
  gis,2-- dis2-- \breathe | % 28
  cis2--\> gis,2-- | % 29
  fis2-- cis2-- | % 30
  gis,2--^\markup { \italic "rit." } dis2-- | % 31
  cis2--\!\mp gis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \major \tempo "Waltz" 4 = 112 \mark \default fis4--\mp r2 | % 1
  ais,4-- r2 | % 2
  gis,4-- r2 | % 3
  gis,4-- r2 | % 4
  fis4-- r2 | % 5
  gis,4-- r2 | % 6
  cis4-- r2 | % 7
  cis4-- r2 | % 8
  \break
  \mark \default cis4--\mf r2 | % 9
  ais,4-- r2 | % 10
  gis,4-- r2 | % 11
  gis,4-- r2 | % 12
  fis4--\< r2 | % 13
  fis4-- r2 | % 14
  fis4-- r2 | % 15
  gis,4--\! r2 | % 16
  \break
  \tempo "Più mosso" 4 = 120 \mark \default fis,4--\f r2 | % 17
  dis4-- r2 | % 18
  gis,4-- r2 | % 19
  gis,4-- r2 | % 20
  fis,4--\< r2 | % 21
  fis,4-- r2 | % 22
  gis4-- r2 | % 23
  gis4--\! r2 | % 24
  \break
  \mark \default cis4\mf cis4 cis4 | % 25
  dis2 dis4 | % 26
  cis4 cis4 cis4 | % 27
  fis2 fis4 | % 28
  b,4\> b,4 b,4 | % 29
  gis,4 gis,4 gis,4 | % 30
  cis2^\markup { \italic "rit." } cis4 \breathe | % 31
  fis2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key b \major \tempo "Andante" 4 = 88 \mark \default b,4-.\mf r4 | % 1
  gis,4-. r4 | % 2
  cis4-. r4 | % 3
  fis4-. r4 | % 4
  b4-. r4 | % 5
  gis4-. r4 | % 6
  fis4-. r4 | % 7
  b,4-. r4 | % 8
  \break
  \key e \major \mark \default a,,2--\mp | % 9
  fis,2-- | % 10
  b,2-- | % 11
  e2-- | % 12
  cis2--\< | % 13
  b,2-- | % 14
  e2-- | % 15
  e2--\! \breathe | % 16
  \break
  \key b \major \mark \default e4--\mf gis4-- | % 17
  cis4-- gis,4-- | % 18
  fis,4-- ais,4-- | % 19
  fis,4-- cis4-- | % 20
  gis,4--\< b,4-- | % 21
  gis,4-- dis4-- | % 22
  cis4-- e4-- | % 23
  fis4--\! cis4-- \breathe | % 24
  \break
  \mark \default b,2--\f | % 25
  b,2-- | % 26
  b,2-- | % 27
  fis,2-- | % 28
  gis,2--\> | % 29
  cis2-- | % 30
  fis2--^\markup { \italic "rit." } | % 31
  b2--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Moderato" 4 = 66 \mark \default gis,1~--\p gis,4 | % 1
  e,1~-- e,4 | % 2
  cis,1~-- cis,4 \breathe | % 3
  dis,1~-- dis,4 | % 4
  gis,1~-- gis,4 | % 5
  e,1~-- e,4 \breathe | % 6
  cis,1~-- cis,4 | % 7
  dis,1~-- dis,4 | % 8
  \break
  \mark \default gis4--\mp b4-- dis4-- ais4-- ais4-- \breathe | % 9
  e4-- b,4-- b,4-- fis4-- fis4-- | % 10
  cis4-- e4-- gis,4-- dis4-- dis4-- | % 11
  dis4-- ais,4-- ais,4-- e4-- e4-- \breathe | % 12
  gis4--\< b4-- dis4-- ais4-- ais4-- | % 13
  e'4-- b4-- b4-- e'4-- e'4-- | % 14
  cis'4-- e'4-- gis4-- dis'4-- dis'4-- \breathe | % 15
  dis4--\! ais,4-- ais,4-- e4-- e4-- | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default gis4--\mf b4-- dis4-- ais4-- ais4-- | % 17
  e4-- b,4-- b,4-- fis4-- fis4-- \breathe | % 18
  cis4-- e4-- gis,4-- dis4-- dis4-- | % 19
  dis4-- ais,4-- ais,4-- e4-- e4-- | % 20
  gis4--\< b4-- dis4-- ais4-- ais4-- \breathe | % 21
  e'4-- b4-- b4-- e'4-- e'4-- | % 22
  cis'4-- e'4-- gis4-- dis'4-- dis'4-- | % 23
  dis4--\! ais,4-- ais,4-- e4-- e4-- \breathe | % 24
  \break
  \mark \default gis4--\f b4-- dis4-- ais4-- ais4-- | % 25
  e4-- b,4-- b,4-- fis4-- fis4-- | % 26
  cis4-- e4-- gis,4-- dis4-- dis4-- \breathe | % 27
  dis4-- ais,4-- ais,4-- e4-- e4-- | % 28
  gis4--\> b4-- dis4-- ais4-- ais4-- | % 29
  e4-- b,4-- b,4-- fis4-- fis4-- \breathe | % 30
  dis'4--^\markup { \italic "rit." } fisis4-- ais4-- e'4-- e'4-- | % 31
  gis4--\!\mp dis4-- dis4-- ais4-- ais4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \major \tempo "Moderato" 4 = 92 \mark \default b1--\mp | % 1
  fis1-- | % 2
  e1-- | % 3
  fis,1-- | % 4
  dis1-- \breathe | % 5
  fis1-- | % 6
  e'1-- | % 7
  fis1-- | % 8
  \break
  \mark \default b4-. r4 fis4-. r4 | % 9
  fis4-. r4 cis4-. r4 | % 10
  e4-. r4 b,4-. r4 | % 11
  fis,4-. r4 cis4-. r4 | % 12
  dis4-.\< r4 fis4-. r4 | % 13
  fis4-. r4 cis4-. r4 | % 14
  e'4-. r4 b4-. r4 | % 15
  fis4-.\! r4 cis4-. r4 | % 16
  \break
  \mark \default b4--\mf dis'4-- fis4-- cis'4-- | % 17
  fis4-- cis4-- cis4-- gis4-- | % 18
  e4-- gis4-- b,4-- fis4-- | % 19
  fis,4-- cis4-- cis4-- gis,4-- | % 20
  dis4--\< dis4-- fis4-- e4-- \breathe | % 21
  fis4-- cis4-- cis4-- gis4-- | % 22
  e'4-- gis4-- b4-- e'4-- | % 23
  fis4--\! cis4-- cis4-- gis4-- | % 24
  \break
  \mark \default b2--\f fis2-- | % 25
  fis2-- \breathe cis2-- | % 26
  e2-- b,2-- | % 27
  fis,2-- cis2-- | % 28
  b,2--\> fis,2-- | % 29
  e2-- b,2-- \breathe | % 30
  fis,2--^\markup { \italic "rit." } cis2-- | % 31
  b,2--\!\mp fis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \major \tempo "Bossa nova" 4 = 102 \mark \default fis,4.--\mf cis8-. fis,4.-- gis,8-. | % 1
  dis4.-- ais,8-. dis'4-- eis4-- | % 2
  gis,4.-- dis8-. gis,4.-- ais,8-. | % 3
  cis4.-- gis,8-. cis'4-- dis4-- | % 4
  fis,4.-- cis8-. fis,4.-- gis,8-. \breathe | % 5
  dis4.-- ais,8-. dis'4-- eis4-- | % 6
  cis4.-- gis,8-. cis4.-- dis8-. | % 7
  fis4.-- cis8-. fis4-- gis4-- | % 8
  \break
  \key cis \major \mark \default cis4.--\mp gis,8-. cis4.-- dis8-. | % 9
  fis4.-- cis8-. fis4-- gis4-- \breathe | % 10
  dis4.-- ais,8-. dis4.-- eis8-. | % 11
  gis4.-- dis8-. gis4-- ais4-- | % 12
  cis'4.--\< gis8-. cis'4.-- dis'8-. | % 13
  gis4.-- dis8-. gis4-- ais4-- | % 14
  cis'4.-- gis8-. cis'4.-- dis'8-. \breathe | % 15
  cis'4.--\! gis8-. cis'4-- dis'4-- | % 16
  \break
  \key fis \major \tempo "Più mosso" 4 = 110 \mark \default gis4.--\mf dis8-. gis4.-- ais8-. | % 17
  b,4.-- fis,8-. b4-- cis4-- | % 18
  fis4.-- cis8-. fis4.-- gis8-. | % 19
  ais,4.-- eis,8-. ais4-- b,4-- \breathe | % 20
  gis4.--\< dis8-. gis4.-- ais8-. | % 21
  dis4.-- ais,8-. dis'4-- eis4-- | % 22
  gis4.-- dis8-. gis4.-- ais8-. | % 23
  cis'4.--\! gis8-. cis'4-- dis'4-- | % 24
  \break
  \mark \default dis4.--\f ais,8-. dis4.-- eis8-. \breathe | % 25
  fis,4.-- cis8-. fis4-- gis,4-- | % 26
  cis4.-- gis,8-. cis4.-- dis8-. | % 27
  cis4.-- gis,8-. cis'4-- dis4-- | % 28
  dis4.--\> ais,8-. dis4.-- eis8-. | % 29
  gis,4.-- dis8-. gis4-- ais,4-- \breathe | % 30
  cis4.--^\markup { \italic "rit." } gis,8-. cis4.-- dis8-. | % 31
  fis4.--\!\mp cis8-. fis4-- gis4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key a \major \tempo "Allegretto" 4. = 74 \mark \default a,4.--\mf e4.-- | % 1
  a,4.-- e4.-- | % 2
  b,4.-- fis,4.-- | % 3
  e4.-- b,4.-- | % 4
  a4.-- e4.-- | % 5
  fis4.-- cis4.-- | % 6
  e4.-- b,4.-- \breathe | % 7
  a4.-- e4.-- | % 8
  \break
  \key d \major \mark \default d4.\mp d4. | % 9
  e2. | % 10
  g,4. g,4. | % 11
  d,2. | % 12
  d,4.\< d,4. | % 13
  d,2. \breathe | % 14
  d,4. d,4. | % 15
  d,2.\! | % 16
  \break
  \key a \major \mark \default fis4.--\f cis4.-- | % 17
  d4.-- a,4.-- | % 18
  a,4.-- e4.-- | % 19
  a,4.-- e4.-- | % 20
  fis,4.--\< cis4.-- \breathe | % 21
  cis4.-- gis,4.-- | % 22
  b,4.-- fis,4.-- | % 23
  e4.--\! b,4.-- | % 24
  \break
  \mark \default a,4.--\mf e4.-- | % 25
  a,4.-- e4.-- | % 26
  b,4.-- fis,4.-- | % 27
  e4.-- b,4.-- \breathe | % 28
  fis4.--\> cis4.-- | % 29
  b,4.-- fis,4.-- | % 30
  e4.--^\markup { \italic "rit." } b,4.-- | % 31
  a4.--\!\mp e4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Medium swing" 4 = 120 \mark \default d4--\mf fis,4-- a,4-- e4-- | % 1
  d4-- a,4-- d4-- e4-- | % 2
  e,4-- g,4-- b,,4-- fis,4-- | % 3
  a,4-- e,4-- a,4-- b,4-- | % 4
  d4-- fis,4-- a,4-- e4-- | % 5
  d4-- a,4-- d4-- e4-- \breathe | % 6
  a,4-- cis4-- e,4-- b,4-- | % 7
  d,4-- a,,4-- d4-- a,,4-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 120 \mark \default d4--\mp r2 | % 9
  b,4-- r2 | % 10
  g4-- r2 | % 11
  cis4-- r2 | % 12
  d4--\< r2 | % 13
  fis4-- r2 | % 14
  e4-- r2 | % 15
  e4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 129 \mark \default a,4--\f cis4-- e4-- b,4-- | % 17
  a,4-- e4-- a4-- b,4-- | % 18
  d4-- fis4-- a,4-- e4-- | % 19
  g4-- d4-- g4-- a4-- | % 20
  a,4--\< cis4-- e4-- b,4-- | % 21
  a,4-- e4-- a4-- b,4-- \breathe | % 22
  g,4-- b,4-- d4-- a,4-- | % 23
  a,4--\! e4-- a4-- e4-- | % 24
  \break
  \mark \default d,4--\mf fis,4-- a,,4-- e,4-- | % 25
  e,4-- b,,4-- e4-- fis,4-- | % 26
  a,,4-- cis,4-- e,4-- b,,4-- | % 27
  d,4-- a,,4-- d4-- e,4-- \breathe | % 28
  g,4--\> b,4-- d,4-- a,4-- | % 29
  e,4-- b,,4-- e4-- fis,4-- | % 30
  a,4--^\markup { \italic "rit." } cis4-- e,4-- b,4-- | % 31
  d,4--\!\mp a,,4-- d4-- a,,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \major \tempo "Andante" 4 = 60 \mark \default b,2.--\p | % 1
  gis,2.-- | % 2
  e,2.-- | % 3
  fis,2.-- \breathe | % 4
  b,2.-- | % 5
  gis,2.-- | % 6
  e,2.-- | % 7
  fis,2.-- \breathe | % 8
  \break
  \mark \default b4--\mp dis'4-- fis4-- | % 9
  gis4-- dis4-- dis4-- | % 10
  e4-- gis4-- b,4-- | % 11
  fis,4-- cis4-- cis4-- \breathe | % 12
  b,4--\< dis4-- fis,4-- | % 13
  gis4-- dis4-- dis4-- | % 14
  e4-- gis4-- b,4-- | % 15
  fis,4--\! cis4-- cis4-- \breathe | % 16
  \break
  \mark \default b4--\mf dis'4-- fis4-- | % 17
  gis4-- dis4-- dis4-- | % 18
  e4-- gis4-- b,4-- | % 19
  fis,4-- cis4-- cis4-- \breathe | % 20
  b,4--\< dis4-- fis,4-- | % 21
  gis4-- dis4-- dis4-- | % 22
  e4-- gis4-- b,4-- | % 23
  fis,4--\! cis4-- cis4-- \breathe | % 24
  \break
  \mark \default b4--\f dis'4-- fis4-- | % 25
  gis4-- dis4-- dis4-- | % 26
  e4-- gis4-- b,4-- | % 27
  fis,4-- cis4-- cis4-- \breathe | % 28
  b,4--\> dis4-- fis,4-- | % 29
  gis,4-- dis4-- dis4-- | % 30
  fis4--^\markup { \italic "rit." } ais4-- cis4-- | % 31
  b,4--\!\mp fis,4-- fis,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key e \major \tempo "Moderato" 4 = 90 \mark \default e4-.\mf r4 b,4-. r4 b,4-. | % 1
  fis4-. r4 cis4-. r4 cis4-. | % 2
  b,4-. r4 fis,4-. r4 fis,4-. | % 3
  e4-. r4 b,4-. r4 b,4-. | % 4
  cis4-. r4 gis,4-. r4 gis,4-. | % 5
  fis4-. r4 cis4-. r4 cis4-. | % 6
  dis4-. r4 fis4-. r4 fis4-. | % 7
  e4-. r4 b,4-. r4 b,4-. | % 8
  \break
  \key b \major \mark \default b,2--\mp fis,2-- fis,4-- | % 9
  cis2-- gis,2-- gis,4-- | % 10
  fis2-- cis2-- cis4-- \breathe | % 11
  b2-- fis2-- fis4-- | % 12
  gis2--\< dis2-- dis4-- | % 13
  e2-- b,2-- b,4-- | % 14
  e2-- \breathe b,2-- b,4-- | % 15
  b,2--\! fis,2-- fis,4-- | % 16
  \break
  \key e \major \tempo "Più mosso" 4 = 97 \mark \default cis4--\mf e4-- gis,4-- dis4-- dis4-- | % 17
  b4-- fis4-- fis4-- cis'4-- cis'4-- \breathe | % 18
  e4-- gis4-- b,4-- fis4-- fis4-- | % 19
  b,4-- fis,4-- fis,4-- cis4-- cis4-- | % 20
  e4--\< gis4-- b,4-- fis4-- fis4-- | % 21
  b,4-- fis,4-- fis,4-- cis4-- cis4-- \breathe | % 22
  cis4-- e4-- gis,4-- dis4-- dis4-- | % 23
  b4--\! fis4-- fis4-- cis'4-- cis'4-- | % 24
  \break
  \mark \default e,1~--\f e,4 | % 25
  fis,1~-- fis,4 \breathe | % 26
  b,1~-- b,4 | % 27
  gis,1~-- gis,4 | % 28
  a,1~--\> a,4 | % 29
  fis,1~-- fis,4 \breathe | % 30
  b,1~--^\markup { \italic "rit." } b,4 | % 31
  e,1~--\!\mp e,4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Moderato" 4 = 80 \mark \default fis,1--\mp | % 1
  d,1-- | % 2
  b,1-- | % 3
  cis,1-- \breathe | % 4
  fis,1-- | % 5
  d1-- | % 6
  b,1-- | % 7
  cis,1-- \breathe | % 8
  \break
  \mark \default fis4-. r4 cis4-. r4 | % 9
  d4-. r4 a,4-. r4 | % 10
  b4-. r4 fis4-. r4 | % 11
  cis4-. r4 gis,4-. r4 | % 12
  fis4-.\< r4 cis4-. r4 | % 13
  d'4-. r4 a4-. r4 | % 14
  b4-. r4 fis4-. r4 | % 15
  cis4-.\! r4 gis,4-. r4 | % 16
  \break
  \mark \default fis4--\mf a4-- cis4-- gis4-- | % 17
  d4-- a,4-- a,4-- e4-- | % 18
  b4-- d'4-- fis4-- cis'4-- | % 19
  cis4-- gis,4-- gis,4-- d4-- \breathe | % 20
  fis4--\< a4-- cis4-- gis4-- | % 21
  d'4-- a4-- a4-- e'4-- | % 22
  b4-- d'4-- fis4-- cis'4-- | % 23
  cis4--\! gis,4-- gis,4-- d4-- \breathe | % 24
  \break
  \mark \default fis2--\f cis2-- | % 25
  d2-- a,2-- | % 26
  b2-- fis2-- | % 27
  cis2-- \breathe gis,2-- | % 28
  fis,2--\> cis2-- | % 29
  b,2-- fis,2-- | % 30
  cis2--^\markup { \italic "rit." } gis,2-- \breathe | % 31
  fis2--\!\mp cis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key fis \major \tempo "Adagio" 4 = 70 \mark \default fis1--\p | % 1
  cis1-- | % 2
  fis,1-- | % 3
  b,1-- \breathe | % 4
  fis,1-- | % 5
  gis,1-- | % 6
  cis1-- | % 7
  fis1-- \breathe | % 8
  \break
  \mark \default fis4-.\mp r4 cis4-. r4 | % 9
  cis4-. r4 gis,4-. r4 | % 10
  fis4-. r4 cis4-. r4 | % 11
  b4-. r4 fis4-. r4 | % 12
  fis4-.\< r4 cis4-. r4 | % 13
  ais4-. r4 eis4-. r4 | % 14
  gis4-. r4 dis4-. r4 | % 15
  cis'4-.\! r4 gis4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default dis4--\f fis4-- ais,4-- eis4-- | % 17
  gis,4-- dis4-- dis4-- ais,4-- | % 18
  cis4-- eis4-- gis,4-- dis4-- | % 19
  fis4-- cis4-- cis4-- gis4-- \breathe | % 20
  dis4--\< fis4-- ais,4-- eis4-- | % 21
  b,4-- fis,4-- fis,4-- cis4-- | % 22
  gis,4-- b,4-- dis4-- ais,4-- | % 23
  cis4--\! gis,4-- gis,4-- dis4-- \breathe | % 24
  \break
  \mark \default fis2\mf fis2 | % 25
  gis4 gis2 gis4 | % 26
  cis'2 cis'2 | % 27
  dis4 dis2 \breathe dis4 | % 28
  b,2\> b,2 | % 29
  gis,2 gis,2 | % 30
  cis2.^\markup { \italic "rit." } cis4 | % 31
  fis1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key dis \minor \tempo "Rhumba" 4 = 114 \mark \default dis4.--\mf ais,8-. dis4.-- dis8-. | % 1
  ais,4.-- eis,8-. ais,4-- b,4-- | % 2
  ais,4.-- eis,8-. ais,4.-- b,8-. | % 3
  dis4.-- ais,8-. dis4-- dis4-- | % 4
  dis4.-- ais,8-. dis4.-- dis8-. \breathe | % 5
  ais,4.-- eis,8-. ais,4-- b,4-- | % 6
  ais,4.-- eis,8-. ais,4.-- b,8-. | % 7
  dis,4.-- ais,,8-. dis4-- eis,4-- | % 8
  \break
  \key fis \major \mark \default fis,4.--\mp cis8-. fis,4.-- gis,8-. | % 9
  gis,4.-- dis8-. gis4-- ais,4-- \breathe | % 10
  cis4.-- gis,8-. cis4.-- dis8-. | % 11
  fis4.-- cis8-. fis4-- gis4-- | % 12
  fis4.--\< cis8-. fis4.-- gis8-. | % 13
  b4.-- fis8-. b4-- cis'4-- | % 14
  fis4.-- cis8-. fis4.-- gis8-. \breathe | % 15
  fis4.--\! cis8-. fis4-- gis4-- | % 16
  \break
  \key dis \minor \mark \default ais,4.--\mf eis,8-. ais,4.-- b,8-. | % 17
  dis4.-- ais,8-. dis'4-- eis4-- | % 18
  gis,4.-- dis8-. gis,4.-- ais,8-. | % 19
  ais,4.-- eis,8-. ais4-- b,4-- \breathe | % 20
  ais,4.--\< eis,8-. ais,4.-- b,8-. | % 21
  dis4.-- ais,8-. dis'4-- eis4-- | % 22
  gis4.-- dis8-. gis4.-- ais8-. | % 23
  ais4.--\! eis8-. ais4-- b4-- | % 24
  \break
  \mark \default dis,4.--\f ais,,8-. dis,4.-- eis,8-. \breathe | % 25
  fis,4.-- cis,8-. fis,4-- gis,4-- | % 26
  cis4.-- gis,8-. cis4.-- dis8-. | % 27
  ais,4.-- eis,8-. ais,4-- b,4-- | % 28
  b,4.--\> fis,8-. b,4.-- cis8-. | % 29
  cis4.-- gis,8-. cis4-- dis4-- \breathe | % 30
  ais,4.--^\markup { \italic "rit." } eis,8-. ais,4.-- b,8-. | % 31
  dis,4.--\!\mp ais,,8-. dis4-- eis,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Adagio" 4 = 58 \mark \default cis,1--\p | % 1
  fis,1-- | % 2
  dis,1-- \breathe | % 3
  e,1-- | % 4
  a,1-- | % 5
  fis,1-- \breathe | % 6
  gis,1-- | % 7
  gis,1-- | % 8
  \break
  \mark \default cis4-.\mp r4 gis,4-. r4 | % 9
  fis4-. r4 cis4-. r4 | % 10
  b,4-. r4 fis,4-. r4 | % 11
  e4-. r4 b,4-. r4 | % 12
  a4-.\< r4 e4-. r4 | % 13
  fis4-. r4 cis4-. r4 | % 14
  gis,4-. r4 dis4-. r4 | % 15
  gis,4-.\! r4 dis4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default cis4--\mf e4-- gis,4-- dis4-- | % 17
  fis4-- cis4-- cis4-- gis4-- | % 18
  b,4-- dis4-- fis,4-- cis4-- \breathe | % 19
  e4-- b,4-- b,4-- fis4-- | % 20
  a4--\< cis'4-- e4-- b4-- | % 21
  fis4-- cis4-- cis4-- gis4-- \breathe | % 22
  gis,4-- bis,4-- dis4-- a,4-- | % 23
  gis,4--\! dis4-- dis4-- a,4-- | % 24
  \break
  \mark \default cis2--\f gis,2-- \breathe | % 25
  fis2-- cis2-- | % 26
  dis2-- fis2-- | % 27
  e2-- b,2-- \breathe | % 28
  a2--\> e2-- | % 29
  fis2-- cis2-- | % 30
  gis,2--^\markup { \italic "rit." } dis2-- \breathe | % 31
  cis2--\!\mp gis,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Allegro" 4 = 90 \mark \default cis1--\mp | % 1
  gis1-- | % 2
  fis1-- | % 3
  gis,1-- \breathe | % 4
  cis1-- | % 5
  gis,1-- | % 6
  fis,1-- | % 7
  gis,1-- \breathe | % 8
  \break
  \mark \default cis4-. r4 gis,4-. r4 | % 9
  gis4-. r4 dis4-. r4 | % 10
  fis4-. r4 cis4-. r4 | % 11
  gis,4-. r4 dis4-. r4 | % 12
  cis4-.\< r4 gis,4-. r4 | % 13
  gis,4-. r4 dis4-. r4 | % 14
  fis,4-. r4 cis4-. r4 | % 15
  gis,4-.\! r4 dis4-. r4 | % 16
  \break
  \mark \default cis4--\mf eis4-- gis,4-- dis4-- | % 17
  gis4-- dis4-- dis4-- ais4-- | % 18
  fis4-- ais4-- cis4-- gis4-- | % 19
  gis,4-- dis4-- dis4-- ais,4-- \breathe | % 20
  cis4--\< eis4-- gis,4-- dis4-- | % 21
  gis,4-- dis4-- dis4-- ais,4-- | % 22
  fis,4-- ais,4-- cis4-- gis,4-- | % 23
  gis,4--\! dis4-- dis4-- ais,4-- \breathe | % 24
  \break
  \mark \default cis2--\f gis,2-- | % 25
  gis2-- dis2-- | % 26
  fis2-- cis2-- | % 27
  gis,2-- dis2-- \breathe | % 28
  eis2--\> gis2-- | % 29
  fis2-- cis2-- | % 30
  gis,2--^\markup { \italic "rit." } dis2-- | % 31
  cis2--\!\mp gis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Tempo di marcia" 4 = 108 \mark \default gis,4-.\mf r4 dis4-. r4 | % 1
  gis,4-. r4 dis4-. r4 | % 2
  cis4-. r4 gis,4-. r4 | % 3
  dis4-. r4 ais,4-. r4 | % 4
  gis4-. r4 dis4-. r4 | % 5
  gis4-. r4 dis4-. r4 | % 6
  dis4-. r4 ais,4-. r4 | % 7
  gis4-. r4 dis4-. r4 | % 8
  \break
  \key b \major \mark \default b,4-.\f r4 fis,4-. r4 | % 9
  b,4-. r4 fis,4-. r4 | % 10
  fis,4-. r4 cis4-. r4 | % 11
  fis,4-. r4 cis4-. r4 | % 12
  b,4-.\< r4 fis,4-. r4 | % 13
  e4-. r4 b,4-. r4 | % 14
  e4-. r4 b,4-. r4 | % 15
  b,4-.\! r4 fis,4-. r4 | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4 = 116 \mark \default e'4-. r4 b4-. r4 | % 17
  cis'4-. r4 gis4-. r4 | % 18
  dis4-. r4 ais,4-. r4 | % 19
  dis4-. r4 ais,4-. r4 | % 20
  gis4-.\< r4 dis4-. r4 | % 21
  e4-. r4 b,4-. r4 | % 22
  cis4-. r4 gis,4-. r4 | % 23
  dis4-.\! r4 ais,4-. r4 | % 24
  \break
  \mark \default gis,4-.\ff r4 dis4-. r4 | % 25
  gis,4-. r4 dis4-. r4 | % 26
  cis4-. r4 gis,4-. r4 | % 27
  dis4-. r4 ais,4-. r4 | % 28
  e4-.\> r4 b,4-. r4 | % 29
  fis4-. r4 cis4-. r4 | % 30
  dis4-.^\markup { \italic "rit." } r4 ais,4-. r4 | % 31
  gis4-.\!\mp r4 dis4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Allegretto" 4 = 86 \mark \default cis'4-.\mf r4 gis4-. r4 | % 1
  gis4-. r4 dis4-. r4 | % 2
  a,4-. r4 e4-. r4 | % 3
  gis,4-. r4 dis4-. r4 | % 4
  cis4-. r4 gis,4-. r4 | % 5
  gis4-. r4 dis4-. r4 | % 6
  gis4-. r4 dis4-. r4 | % 7
  cis4-. r4 gis,4-. r4 | % 8
  \break
  \key e \major \mark \default e'2--\mp b2-- | % 9
  b2-- fis2-- | % 10
  cis2-- gis,2-- | % 11
  b,2-- fis,2-- \breathe | % 12
  e2--\< b,2-- | % 13
  b2-- fis2-- | % 14
  a2-- e2-- | % 15
  e2--\! b,2-- \breathe | % 16
  \break
  \key cis \minor \mark \default gis,4--\mf bis,4-- dis4-- a,4-- | % 17
  cis4-- gis,4-- gis,4-- dis4-- | % 18
  fis4-- a4-- cis4-- gis4-- | % 19
  gis,4-- dis4-- dis4-- a,4-- \breathe | % 20
  gis4--\< bis4-- dis4-- a4-- | % 21
  a,4-- e4-- e4-- b,4-- | % 22
  fis,4-- a,4-- cis4-- gis,4-- | % 23
  gis,4--\! dis4-- dis4-- a,4-- \breathe | % 24
  \break
  \mark \default cis'1--\f | % 25
  gis1-- | % 26
  a,1-- | % 27
  gis,1-- \breathe | % 28
  a,1--\> | % 29
  b,1-- | % 30
  gis1--^\markup { \italic "rit." } | % 31
  cis1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Allegro maestoso" 2 = 48 \mark \default cis'2\f cis'2 | % 1
  gis8 gis4. gis2 | % 2
  ais,2 ais,2 | % 3
  gis,8 gis,4. gis,2 | % 4
  cis2 \breathe cis2 | % 5
  gis8 gis4. gis2 | % 6
  gis2 gis2 | % 7
  cis1 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 48 \mark \default gis4--\mp r2 | % 9
  dis4-- r2 | % 10
  ais,4-- r2 | % 11
  dis4-- r2 | % 12
  cis4--\< r2 | % 13
  dis4-- r2 | % 14
  fis,4-- r2 | % 15
  dis4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 2 = 51 \mark \default gis,4--\f bis,4-- dis4-- ais,4-- | % 17
  gis,4-- dis4-- dis4-- ais,4-- | % 18
  gis,4-- bis,4-- dis4-- ais,4-- | % 19
  gis,4-- dis4-- dis4-- ais,4-- | % 20
  cis4--\< eis4-- gis,4-- dis4-- \breathe | % 21
  eis4-- bis,4-- bis,4-- fis4-- | % 22
  dis'4-- fis4-- ais4-- dis'4-- | % 23
  gis4--\! dis4-- dis4-- ais4-- | % 24
  \break
  \mark \default cis'4-.\ff r4 gis4-. r4 | % 25
  gis4-. r4 dis4-. r4 | % 26
  ais,4-. r4 eis,4-. r4 | % 27
  gis,4-. r4 dis4-. r4 | % 28
  ais,4-.\> r4 eis,4-. r4 | % 29
  dis4-. r4 ais,4-. r4 | % 30
  gis4-.^\markup { \italic "rit." } r4 dis4-. r4 | % 31
  cis4-.\!\mp r4 gis,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key dis \minor \tempo "Moderato" 4 = 74 \mark \default dis,1~--\p dis,4 | % 1
  gis,1~-- gis,4 | % 2
  eis,1~-- eis,4 \breathe | % 3
  fis,1~-- fis,4 | % 4
  b,1~-- b,4 | % 5
  gis,1~-- gis,4 \breathe | % 6
  ais,1~-- ais,4 | % 7
  ais,1~-- ais,4 | % 8
  \break
  \mark \default dis4--\mp fis4-- ais,4-- eis4-- eis4-- \breathe | % 9
  gis4-- dis4-- dis4-- ais4-- ais4-- | % 10
  cis4-- eis4-- gis,4-- dis4-- dis4-- | % 11
  fis4-- cis4-- cis4-- gis4-- gis4-- \breathe | % 12
  b4--\< dis'4-- fis4-- cis'4-- cis'4-- | % 13
  gis4-- dis4-- dis4-- ais4-- ais4-- | % 14
  ais4-- cisis'4-- eis4-- b4-- b4-- \breathe | % 15
  ais4--\! eis4-- eis4-- b4-- b4-- | % 16
  \break
  \mark \default dis4--\mf fis4-- ais,4-- eis4-- eis4-- | % 17
  gis4-- dis4-- dis4-- ais4-- ais4-- \breathe | % 18
  cis4-- eis4-- gis,4-- dis4-- dis4-- | % 19
  fis4-- cis4-- cis4-- gis4-- gis4-- | % 20
  b4--\< dis'4-- fis4-- cis'4-- cis'4-- \breathe | % 21
  gis4-- dis4-- dis4-- ais4-- ais4-- | % 22
  ais4-- cisis'4-- eis4-- b4-- b4-- | % 23
  ais4--\! eis4-- eis4-- b4-- b4-- \breathe | % 24
  \break
  \mark \default dis4--\f fis4-- ais,4-- eis4-- eis4-- | % 25
  gis,4-- dis4-- dis4-- ais,4-- ais,4-- | % 26
  cis4-- eis4-- gis,4-- dis4-- dis4-- \breathe | % 27
  fis,4-- cis4-- cis4-- gis,4-- gis,4-- | % 28
  b,4--\> dis4-- fis,4-- cis4-- cis4-- | % 29
  gis4-- dis4-- dis4-- ais4-- ais4-- \breathe | % 30
  ais,4--^\markup { \italic "rit." } cisis4-- eis,4-- b,4-- b,4-- | % 31
  dis4--\!\mp ais,4-- ais,4-- eis4-- eis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \major \tempo "Latin groove" 4 = 110 \mark \default a,4.--\mf e8-. a,4.-- b,8-. | % 1
  b,4.-- fis,8-. b4-- cis4-- | % 2
  a,4.-- e8-. a,4.-- b,8-. | % 3
  fis,4.-- cis8-. fis4-- gis,4-- | % 4
  d4.-- a,8-. d4.-- e8-. \breathe | % 5
  b,4.-- fis,8-. b4-- cis4-- | % 6
  e4.-- b,8-. e4.-- fis8-. | % 7
  a4.-- e8-. a4-- b4-- | % 8
  \break
  \key e \major \mark \default a4.--\mp e8-. a4.-- b8-. | % 9
  e4.-- b,8-. e'4-- fis4-- \breathe | % 10
  b,4.-- fis,8-. b,4.-- cis8-. | % 11
  b,4.-- fis,8-. b4-- cis4-- | % 12
  e4.--\< b,8-. e4.-- fis8-. | % 13
  fis,4.-- cis8-. fis4-- gis,4-- | % 14
  a,4.-- e8-. a,4.-- b,8-. \breathe | % 15
  e4.--\! b,8-. e'4-- fis4-- | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 118 \mark \default e4.--\mf b,8-. e4.-- fis8-. | % 17
  a,4.-- e8-. a4-- b,4-- | % 18
  fis,4.-- cis8-. fis,4.-- gis,8-. | % 19
  b,4.-- fis,8-. b4-- cis4-- | % 20
  e4.--\< b,8-. e4.-- fis8-. \breathe | % 21
  a4.-- e8-. a4-- b4-- | % 22
  b,4.-- fis,8-. b,4.-- cis8-. | % 23
  e4.--\! b,8-. e'4-- fis4-- | % 24
  \break
  \mark \default a4.--\f e8-. a4.-- b8-. | % 25
  b4.-- fis8-. b4-- cis'4-- | % 26
  a4.-- e8-. a4.-- b8-. \breathe | % 27
  fis4.-- cis8-. fis4-- gis4-- | % 28
  d4.--\> a,8-. d4.-- e8-. | % 29
  b,4.-- fis,8-. b4-- cis4-- | % 30
  e4.--^\markup { \italic "rit." } b,8-. e4.-- fis8-. | % 31
  a4.--\!\mp e8-. a4-- b4-- | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 85" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key fis \major \tempo "Allegro" 4 = 100 \mark \default fis1--\mp | % 1
  cis1-- | % 2
  dis1-- | % 3
  b,1-- | % 4
  fis,1-- \breathe | % 5
  cis1-- | % 6
  dis1-- | % 7
  b,1-- | % 8
  \break
  \mark \default fis4-. r4 cis4-. r4 | % 9
  cis4-. r4 gis,4-. r4 | % 10
  dis4-. r4 ais,4-. r4 | % 11
  b,4-. r4 fis,4-. r4 | % 12
  fis,4-.\< r4 cis4-. r4 | % 13
  cis4-. r4 gis,4-. r4 | % 14
  dis4-. r4 ais,4-. r4 | % 15
  b,4-.\! r4 fis,4-. r4 | % 16
  \break
  \mark \default fis4--\mf ais4-- cis4-- gis4-- | % 17
  cis4-- gis,4-- gis,4-- dis4-- | % 18
  dis4-- fis4-- ais,4-- eis4-- | % 19
  b,4-- fis,4-- fis,4-- cis4-- | % 20
  fis,4--\< ais,4-- cis4-- gis,4-- \breathe | % 21
  cis4-- gis,4-- gis,4-- dis4-- | % 22
  dis4-- fis4-- ais,4-- eis4-- | % 23
  b,4--\! fis,4-- fis,4-- cis4-- | % 24
  \break
  \mark \default fis2--\f cis2-- | % 25
  cis2-- \breathe gis,2-- | % 26
  dis2-- ais,2-- | % 27
  b,2-- fis,2-- | % 28
  fis2--\> cis2-- | % 29
  b2-- fis2-- \breathe | % 30
  cis2--^\markup { \italic "rit." } gis,2-- | % 31
  fis2--\!\mp cis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key ais \minor \tempo "Andante" 4. = 36 \mark \default ais,1.--\pp | % 1
  fis,1.-- \breathe | % 2
  eis1.-- | % 3
  eis1.-- \breathe | % 4
  fis1.-- | % 5
  ais1.-- \breathe | % 6
  eis1.-- | % 7
  ais,1.-- \breathe | % 8
  \break
  \mark \default cis'1.--\p | % 9
  gis1.-- \breathe | % 10
  gis1.-- | % 11
  dis1.-- \breathe | % 12
  ais,1.--\< | % 13
  eis,1.-- \breathe | % 14
  ais,1.-- | % 15
  eis,1.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4. = 38 \mark \default dis4-.\mp r4 ais,4-. r4 ais,4-. r4 | % 17
  eis4-. r4 bis,4-. r4 bis,4-. r4 | % 18
  eis4-. r4 bis,4-. r4 bis,4-. r4 | % 19
  fis4-. r4 cis4-. r4 cis4-. r4 | % 20
  dis4-.\< r4 ais,4-. r4 ais,4-. r4 | % 21
  eis,4-. r4 bis,4-. r4 bis,4-. r4 | % 22
  fis,4-. r4 cis4-. r4 cis4-. r4 | % 23
  eis4-.\! r4 bis,4-. r4 bis,4-. r4 | % 24
  \break
  \mark \default ais,1.--\p | % 25
  dis1.-- \breathe | % 26
  ais,1.-- | % 27
  dis1.-- \breathe | % 28
  fis1.--\> | % 29
  gis1.-- \breathe | % 30
  eis1.--^\markup { \italic "rit." } | % 31
  ais,1.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \major \tempo "March" 4 = 106 \mark \default e4-.\mf r4 b,4-. r4 | % 1
  fis4-. r4 cis4-. r4 | % 2
  b,4-. r4 fis,4-. r4 | % 3
  e4-. r4 b,4-. r4 | % 4
  cis4-. r4 gis,4-. r4 | % 5
  fis4-. r4 cis4-. r4 | % 6
  b,4-. r4 fis,4-. r4 | % 7
  e4-. r4 b,4-. r4 | % 8
  \break
  \key a \major \mark \default a,4-.\f r4 e4-. r4 | % 9
  b,4-. r4 fis,4-. r4 | % 10
  e4-. r4 b,4-. r4 | % 11
  a4-. r4 e4-. r4 | % 12
  fis4-.\< r4 cis4-. r4 | % 13
  d4-. r4 a,4-. r4 | % 14
  d4-. r4 a,4-. r4 | % 15
  a,4-.\! r4 e4-. r4 | % 16
  \break
  \key e \major \mark \default e4-. r4 b,4-. r4 | % 17
  a,4-. r4 e4-. r4 | % 18
  fis,4-. r4 cis4-. r4 | % 19
  b,4-. r4 fis,4-. r4 | % 20
  b,4-.\< r4 fis,4-. r4 | % 21
  cis4-. r4 gis,4-. r4 | % 22
  fis4-. r4 cis4-. r4 | % 23
  b4-.\! r4 fis4-. r4 | % 24
  \break
  \mark \default e4-.\ff r4 b,4-. r4 | % 25
  fis4-. r4 cis4-. r4 | % 26
  b,4-. r4 fis,4-. r4 | % 27
  e4-. r4 b,4-. r4 | % 28
  a4-.\> r4 e4-. r4 | % 29
  fis4-. r4 cis4-. r4 | % 30
  b4-.^\markup { \italic "rit." } r4 fis4-. r4 | % 31
  e4-.\!\mp r4 b,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \minor \tempo "Andante" 4 = 58 \mark \default fis,2.--\p | % 1
  b,2.-- | % 2
  gis,2.-- | % 3
  a,2.-- \breathe | % 4
  d2.-- | % 5
  b,2.-- | % 6
  cis2.-- | % 7
  cis2.-- \breathe | % 8
  \break
  \mark \default fis,4--\mp a,4-- cis4-- | % 9
  b,4-- fis,4-- fis,4-- | % 10
  e4-- gis4-- b,4-- | % 11
  a,4-- e4-- e4-- \breathe | % 12
  d4--\< fis4-- a,4-- | % 13
  b4-- fis4-- fis4-- | % 14
  cis4-- eis4-- gis,4-- | % 15
  cis4--\! gis,4-- gis,4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default fis,4--\mf a,4-- cis4-- | % 17
  b,4-- fis,4-- fis,4-- | % 18
  e4-- gis4-- b,4-- | % 19
  a,4-- e4-- e4-- \breathe | % 20
  d4--\< fis4-- a,4-- | % 21
  b4-- fis4-- fis4-- | % 22
  cis4-- eis4-- gis,4-- | % 23
  cis4--\! gis,4-- gis,4-- \breathe | % 24
  \break
  \mark \default fis,4--\f a,4-- cis4-- | % 25
  b,4-- fis,4-- fis,4-- | % 26
  e4-- gis4-- b,4-- | % 27
  a4-- e4-- e4-- \breathe | % 28
  d'4--\> fis4-- a4-- | % 29
  b4-- fis4-- fis4-- | % 30
  cis4--^\markup { \italic "rit." } eis4-- gis,4-- | % 31
  fis4--\!\mp cis4-- cis4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \major \tempo "Allegretto" 4 = 84 \mark \default b1--\mp | % 1
  gis1-- | % 2
  e1-- | % 3
  fis,1-- \breathe | % 4
  b,1-- | % 5
  gis1-- | % 6
  e1-- | % 7
  fis1-- \breathe | % 8
  \break
  \mark \default b4-. r4 fis4-. r4 | % 9
  gis4-. r4 dis4-. r4 | % 10
  e4-. r4 b,4-. r4 | % 11
  fis,4-. r4 cis4-. r4 | % 12
  b,4-.\< r4 fis,4-. r4 | % 13
  gis4-. r4 dis4-. r4 | % 14
  e4-. r4 b,4-. r4 | % 15
  fis4-.\! r4 cis4-. r4 | % 16
  \break
  \mark \default b4--\mf dis'4-- fis4-- cis'4-- | % 17
  gis4-- dis4-- dis4-- ais4-- | % 18
  e4-- gis4-- b,4-- fis4-- | % 19
  fis,4-- cis4-- cis4-- gis,4-- \breathe | % 20
  b,4--\< dis4-- fis,4-- cis4-- | % 21
  gis4-- dis4-- dis4-- ais4-- | % 22
  e4-- gis4-- b,4-- fis4-- | % 23
  fis4--\! cis4-- cis4-- gis4-- \breathe | % 24
  \break
  \mark \default b2--\f fis2-- | % 25
  gis2-- dis2-- | % 26
  e2-- b,2-- | % 27
  fis,2-- cis2-- \breathe | % 28
  b,2--\> fis,2-- | % 29
  e2-- b,2-- | % 30
  fis2--^\markup { \italic "rit." } cis2-- | % 31
  b2--\!\mp fis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Medium swing" 4 = 104 \mark \default gis,4--\mf b,4-- dis,4-- ais,4-- | % 1
  dis,4-- ais,,4-- dis4-- e,4-- | % 2
  gis,4-- b,4-- dis,4-- ais,4-- | % 3
  cis4-- gis,4-- cis4-- dis4-- | % 4
  gis,4-- b,4-- dis,4-- ais,4-- \breathe | % 5
  dis,4-- ais,,4-- dis4-- e,4-- | % 6
  dis,4-- fisis,4-- ais,,4-- e,4-- | % 7
  gis,4-- dis,4-- gis,4-- dis,4-- | % 8
  \break
  \key b \major \mark \default fis,4--\mp ais,4-- cis4-- gis,4-- | % 9
  fis,4-- cis4-- fis4-- gis,4-- \breathe | % 10
  fis,4-- ais,4-- cis4-- gis,4-- | % 11
  b,4-- fis,4-- b4-- cis4-- | % 12
  b,4--\< dis4-- fis,4-- cis4-- | % 13
  e4-- b,4-- e'4-- fis4-- | % 14
  e4-- gis4-- b,4-- fis4-- \breathe | % 15
  b,4--\! fis,4-- b4-- fis,4-- | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4 = 112 \mark \default dis,4--\f fisis,4-- ais,,4-- e,4-- | % 17
  gis,4-- dis,4-- gis,4-- ais,4-- | % 18
  dis,4-- fisis,4-- ais,,4-- e,4-- | % 19
  gis,4-- dis,4-- gis,4-- ais,4-- \breathe | % 20
  dis,4--\< fisis,4-- ais,,4-- e,4-- | % 21
  gis,4-- dis,4-- gis,4-- ais,4-- | % 22
  cis4-- e4-- gis,4-- dis4-- | % 23
  dis4--\! ais,4-- dis4-- ais,4-- | % 24
  \break
  \mark \default gis4--\mf b4-- dis4-- ais4-- \breathe | % 25
  dis4-- ais,4-- dis'4-- e4-- | % 26
  gis,4-- b,4-- dis4-- ais,4-- | % 27
  cis4-- gis,4-- cis'4-- dis4-- | % 28
  e4--\> gis4-- b,4-- fis4-- | % 29
  fis4-- cis4-- fis4-- gis4-- \breathe | % 30
  dis4--^\markup { \italic "rit." } fisis4-- ais,4-- e4-- | % 31
  gis4--\!\mp dis4-- gis4-- dis4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Bossa nova" 4 = 108 \mark \default cis4.--\mf gis,8-. cis4.-- dis8-. | % 1
  cis4.-- gis,8-. cis'4-- dis4-- | % 2
  ais,4.-- eis,8-. ais,4.-- bis,8-. | % 3
  fis4.-- cis8-. fis4-- gis4-- | % 4
  fis4.-- cis8-. fis4.-- gis8-. \breathe | % 5
  dis'4.-- ais8-. dis'4-- dis'4-- | % 6
  gis4.-- dis8-. gis4.-- ais8-. | % 7
  cis4.-- gis,8-. cis'4-- dis4-- | % 8
  \break
  \key fis \major \mark \default cis4.--\mp gis,8-. cis4.-- dis8-. | % 9
  fis4.-- cis8-. fis4-- gis4-- \breathe | % 10
  dis4.-- ais,8-. dis4.-- eis8-. | % 11
  b4.-- fis8-. b4-- cis'4-- | % 12
  b,4.--\< fis,8-. b,4.-- cis8-. | % 13
  gis4.-- dis8-. gis4-- ais4-- | % 14
  b4.-- fis8-. b4.-- cis'8-. \breathe | % 15
  fis4.--\! cis8-. fis4-- gis4-- | % 16
  \break
  \key cis \major \mark \default cis4.--\mf gis,8-. cis4.-- dis8-. | % 17
  gis4.-- dis8-. gis4-- ais4-- | % 18
  gis4.-- dis8-. gis4.-- ais8-. | % 19
  ais4.-- eis8-. ais4-- bis4-- \breathe | % 20
  eis4.--\< bis,8-. eis4.-- fis8-. | % 21
  eis4.-- bis,8-. eis4-- fis4-- | % 22
  dis'4.-- ais8-. dis'4.-- dis'8-. | % 23
  gis4.--\! dis8-. gis4-- ais4-- | % 24
  \break
  \mark \default gis,4.--\f dis8-. gis,4.-- ais,8-. \breathe | % 25
  cis4.-- gis,8-. cis'4-- dis4-- | % 26
  ais,4.-- eis,8-. ais,4.-- bis,8-. | % 27
  fis4.-- cis8-. fis4-- gis4-- | % 28
  fis4.--\> cis8-. fis4.-- gis8-. | % 29
  dis4.-- ais,8-. dis'4-- eis4-- \breathe | % 30
  gis4.--^\markup { \italic "rit." } dis8-. gis4.-- ais8-. | % 31
  cis4.--\!\mp gis,8-. cis'4-- dis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Straight eighths" 4 = 110 \mark \default e,8->\mf e,8-. e8-. e,8-. e,8-> e,8-. b,,8-. fis,8-. | % 1
  cis8-> cis8-. cis8-. cis8-. cis8-> gis,8-. cis8-. dis8-. | % 2
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. gis,8-. | % 3
  b,8-> b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. cis8-. | % 4
  e8-> e8-. e8-. e8-. e8-> e8-. b,8-. e8-. \breathe | % 5
  cis8-> cis8-. cis8-. cis8-. cis8-> gis,8-. cis8-. dis8-. | % 6
  b,8-> b,8-. b,8-. b,8-. b,8-> b,8-. fis,8-. cis8-. | % 7
  e,8-> e,8-. e,8-. e8-. e,8-> b,,8-. e,8-. fis,8-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default e'4--\mp r2 | % 9
  dis4-- r2 | % 10
  fis4-- r2 | % 11
  cis4-- r2 | % 12
  b4--\< r2 | % 13
  gis,4-- r2 | % 14
  fis4-- r2 | % 15
  fis4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default b,8->\f b,8-. b8-. b,8-. b,8-> b,8-. fis,8-. cis8-. | % 17
  e8-> e8-. e8-. e'8-. e8-> b,8-. e8-. fis8-. | % 18
  a8-> a8-. a8-. a8-. a8-> a8-. e8-. b8-. | % 19
  b8-> b8-. b8-. b8-. b8-> fis8-. b8-. cis'8-. | % 20
  b8->\< b8-. b8-. b8-. b8-> b8-. fis8-. cis'8-. | % 21
  e'8-> e'8-. e'8-. e'8-. e'8-> b8-. e'8-. e'8-. \breathe | % 22
  fis8-> fis8-. fis8-. fis8-. fis8-> fis8-. cis8-. gis8-. | % 23
  b8->\! b8-. b8-. b8-. b8-> fis8-. b8-. cis'8-. | % 24
  \break
  \mark \default b,8->\ff b,8-. b8-. b,8-. b,8-> b,8-. fis,8-. cis8-. | % 25
  e8-> e8-. e8-. e'8-. e8-> b,8-. e8-. fis8-. | % 26
  b,8-> b,8-. b8-. b,8-. b,8-> b,8-. fis,8-. cis8-. | % 27
  e8-> e8-. e8-. e'8-. e8-> b,8-. e8-. fis8-. \breathe | % 28
  a8->\> a8-. a8-. a8-. a8-> a8-. e8-. b8-. | % 29
  fis8-> fis8-. fis8-. fis8-. fis8-> cis8-. fis8-. gis8-. | % 30
  b8->^\markup { \italic "rit." } b8-. b8-. b8-. b8-> b8-. fis8-. cis'8-. | % 31
  e8->\!\mp e8-. e8-. e'8-. e8-> b,8-. e8-. fis8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Adagio" 4 = 72 \mark \default gis,1--\p | % 1
  e,1-- | % 2
  cis,1-- | % 3
  dis,1-- \breathe | % 4
  gis,1-- | % 5
  e,1-- | % 6
  cis,1-- | % 7
  dis,1-- \breathe | % 8
  \break
  \mark \default gis4-.\mp r4 dis4-. r4 | % 9
  e'4-. r4 b4-. r4 | % 10
  cis'4-. r4 gis4-. r4 | % 11
  dis4-. r4 ais,4-. r4 | % 12
  gis4-.\< r4 dis4-. r4 | % 13
  e4-. r4 b,4-. r4 | % 14
  cis4-. r4 gis,4-. r4 | % 15
  dis4-.\! r4 ais,4-. r4 | % 16
  \break
  \mark \default gis4--\mf b4-- dis4-- ais4-- | % 17
  e'4-- b4-- b4-- e'4-- | % 18
  cis'4-- e'4-- gis4-- dis'4-- | % 19
  dis4-- ais,4-- ais,4-- e4-- \breathe | % 20
  gis4--\< b4-- dis4-- ais4-- | % 21
  e4-- b,4-- b,4-- fis4-- | % 22
  cis4-- e4-- gis,4-- dis4-- | % 23
  dis4--\! ais,4-- ais,4-- e4-- \breathe | % 24
  \break
  \mark \default gis2--\f dis2-- | % 25
  e2-- b,2-- | % 26
  cis2-- gis,2-- | % 27
  dis2-- \breathe ais,2-- | % 28
  gis2--\> dis2-- | % 29
  e2-- b,2-- | % 30
  fisis2--^\markup { \italic "rit." } ais2-- \breathe | % 31
  gis2--\!\mp dis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key b \minor \tempo "Alla marcia" 4 = 102 \mark \default b,8-.\mf r8 fis,8-. r8 | % 1
  b,8-. r8 fis,8-. r8 | % 2
  fis,8-. r8 cis8-. r8 | % 3
  fis,8-. r8 cis8-. r8 | % 4
  b,8-. r8 fis,8-. r8 | % 5
  g,8-. r8 d8-. r8 | % 6
  fis8-. r8 cis8-. r8 | % 7
  b,8-. r8 fis,8-. r8 | % 8
  \break
  \key d \major \mark \default d'8-.\f r8 a8-. r8 | % 9
  fis8-. r8 cis8-. r8 | % 10
  g8-. r8 d8-. r8 | % 11
  e8-. r8 b,8-. r8 | % 12
  a8-.\< r8 e8-. r8 | % 13
  b,8-. r8 fis,8-. r8 | % 14
  d8-. r8 a,8-. r8 | % 15
  d8-.\! r8 a,8-. r8 | % 16
  \break
  \key b \minor \tempo "Più mosso" 4 = 110 \mark \default fis,8-. r8 cis8-. r8 | % 17
  fis,8-. r8 cis8-. r8 | % 18
  b,8-. r8 fis,8-. r8 | % 19
  g,8-. r8 d8-. r8 | % 20
  fis,8-.\< r8 cis8-. r8 | % 21
  fis,8-. r8 cis8-. r8 | % 22
  g,8-. r8 d8-. r8 | % 23
  fis8-.\! r8 cis8-. r8 | % 24
  \break
  \mark \default fis,8-.\ff r8 cis8-. r8 | % 25
  b,8-. r8 fis,8-. r8 | % 26
  fis,8-. r8 cis8-. r8 | % 27
  b,8-. r8 fis,8-. r8 | % 28
  g,8-.\> r8 d8-. r8 | % 29
  a,8-. r8 e8-. r8 | % 30
  fis8-.^\markup { \italic "rit." } r8 cis8-. r8 | % 31
  b8-.\!\mp r8 fis8-. r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \major \tempo "Allegretto" 4 = 100 \mark \default b,,1--\mp | % 1
  e,1-- | % 2
  fis,1-- | % 3
  e,1-- | % 4
  b,1-- \breathe | % 5
  e1-- | % 6
  fis,1-- | % 7
  e,1-- | % 8
  \break
  \mark \default b,4-. r4 fis,4-. r4 | % 9
  e4-. r4 b,4-. r4 | % 10
  fis4-. r4 cis4-. r4 | % 11
  e4-. r4 b,4-. r4 | % 12
  b4-.\< r4 fis4-. r4 | % 13
  e'4-. r4 b4-. r4 | % 14
  fis4-. r4 cis4-. r4 | % 15
  e4-.\! r4 b,4-. r4 | % 16
  \break
  \mark \default b,4--\mf dis4-- fis,4-- cis4-- | % 17
  e4-- b,4-- b,4-- fis4-- | % 18
  fis4-- ais4-- cis4-- gis4-- | % 19
  e4-- b,4-- b,4-- fis4-- | % 20
  b4--\< dis'4-- fis4-- cis'4-- \breathe | % 21
  e'4-- b4-- b4-- e'4-- | % 22
  fis4-- ais4-- cis4-- gis4-- | % 23
  e4--\! b,4-- b,4-- fis4-- | % 24
  \break
  \mark \default b,2--\f fis,2-- | % 25
  e2-- \breathe b,2-- | % 26
  fis2-- cis2-- | % 27
  e2-- b,2-- | % 28
  b,2--\> fis,2-- | % 29
  e2-- b,2-- \breathe | % 30
  fis2--^\markup { \italic "rit." } cis2-- | % 31
  b2--\!\mp fis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key dis \minor \tempo "Jig tempo" 4. = 46 \mark \default dis4.--\mf ais,4.-- r2. | % 1
  b,4.-- fis,4.-- r2. | % 2
  cis4.-- gis,4.-- r2. | % 3
  ais,4.-- eis,4.-- r2. | % 4
  dis4.-- ais,4.-- r2. | % 5
  dis4.-- ais,4.-- r2. | % 6
  ais,4.-- eis,4.-- r2. | % 7
  dis,4.-- ais,,4.-- r2. | % 8
  \break
  \mark \default fis2.\mp fis2. | % 9
  cis4. cis4. cis4. cis4. | % 10
  gis,2. \breathe gis,2. | % 11
  gis,4. gis,4. gis,4. gis,4. | % 12
  dis2.\< dis2. \breathe | % 13
  gis2. gis2. | % 14
  gis2. gis2. | % 15
  ais1.\! \breathe | % 16
  \break
  \tempo "Più mosso" 4. = 49 \mark \default dis,4.--\f ais,,4.-- r2. | % 17
  gis,4.-- dis,4.-- r2. | % 18
  ais,4.-- eis,4.-- r2. | % 19
  ais,4.-- eis,4.-- r2. | % 20
  dis4.--\< ais,4.-- r2. | % 21
  b,4.-- fis,4.-- r2. | % 22
  gis,4.-- dis,4.-- r2. | % 23
  ais,4.--\! eis,4.-- r2. | % 24
  \break
  \mark \default ais,4.--\mf eis,4.-- r2. | % 25
  dis4.-- ais,4.-- r2. | % 26
  gis4.-- dis4.-- r2. | % 27
  ais4.-- eis4.-- r2. | % 28
  b4.--\> fis4.-- r2. | % 29
  cis'4.-- gis4.-- r2. | % 30
  ais4.--^\markup { \italic "rit." } eis4.-- r2. | % 31
  dis4.--\!\mp ais,4.-- r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Easy swing" 4 = 112 \mark \default fis4--\mf a4-- cis4-- gis4-- | % 1
  cis4-- gis,4-- cis'4-- d4-- | % 2
  fis4-- a4-- cis4-- gis4-- | % 3
  b4-- fis4-- b4-- cis'4-- | % 4
  fis4-- a4-- cis4-- gis4-- \breathe | % 5
  cis4-- gis,4-- cis'4-- d4-- | % 6
  cis4-- eis4-- gis,4-- d4-- | % 7
  fis4-- cis4-- fis4-- cis4-- | % 8
  \break
  \key a \major \mark \default a,4--\mp cis4-- e,4-- b,4-- | % 9
  b,4-- fis,4-- b,4-- cis4-- \breathe | % 10
  a,4-- cis4-- e,4-- b,4-- | % 11
  d4-- a,4-- d4-- e4-- | % 12
  fis,4--\< a,4-- cis,4-- gis,4-- | % 13
  cis4-- gis,4-- cis4-- d4-- | % 14
  fis,4-- a,4-- cis,4-- gis,4-- \breathe | % 15
  a,,4--\! e,4-- a,4-- e,4-- | % 16
  \break
  \key fis \minor \mark \default fis4--\f a4-- cis4-- gis4-- | % 17
  cis4-- gis,4-- cis'4-- d4-- | % 18
  fis4-- a4-- cis4-- gis4-- | % 19
  cis4-- gis,4-- cis'4-- d4-- \breathe | % 20
  fis4--\< a4-- cis4-- gis4-- | % 21
  a4-- e4-- a4-- b4-- | % 22
  b4-- d'4-- fis4-- cis'4-- | % 23
  cis'4--\! gis4-- cis'4-- gis4-- | % 24
  \break
  \mark \default fis4--\mf a4-- cis4-- gis4-- \breathe | % 25
  cis4-- gis,4-- cis'4-- d4-- | % 26
  fis4-- a4-- cis4-- gis4-- | % 27
  d4-- a,4-- d'4-- e4-- | % 28
  b,4--\> d4-- fis,4-- cis4-- | % 29
  e4-- b,4-- e'4-- fis4-- \breathe | % 30
  cis4--^\markup { \italic "rit." } eis4-- gis,4-- d4-- | % 31
  fis4--\!\mp cis4-- fis4-- cis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key fis \major \tempo "Moderato" 4 = 66 \mark \default fis1~--\p fis4 | % 1
  dis1~-- dis4 | % 2
  b,1~-- b,4 \breathe | % 3
  cis1~-- cis4 | % 4
  fis1~-- fis4 | % 5
  dis1~-- dis4 \breathe | % 6
  b,1~-- b,4 | % 7
  cis1~-- cis4 | % 8
  \break
  \mark \default fis4--\mp ais4-- cis4-- gis4-- gis4-- \breathe | % 9
  dis4-- ais,4-- ais,4-- eis4-- eis4-- | % 10
  dis4-- dis4-- fis4-- eis4-- eis4-- | % 11
  cis4-- gis,4-- gis,4-- dis4-- dis4-- \breathe | % 12
  fis4--\< ais4-- cis4-- gis4-- gis4-- | % 13
  dis4-- ais,4-- ais,4-- eis4-- eis4-- | % 14
  dis4-- dis4-- fis4-- eis4-- eis4-- \breathe | % 15
  cis4--\! gis,4-- gis,4-- dis4-- dis4-- | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default fis4--\mf ais4-- cis4-- gis4-- gis4-- | % 17
  dis4-- ais,4-- ais,4-- eis4-- eis4-- \breathe | % 18
  dis4-- dis4-- fis4-- eis4-- eis4-- | % 19
  cis4-- gis,4-- gis,4-- dis4-- dis4-- | % 20
  fis4--\< ais4-- cis4-- gis4-- gis4-- \breathe | % 21
  dis4-- ais,4-- ais,4-- eis4-- eis4-- | % 22
  dis4-- dis4-- fis4-- eis4-- eis4-- | % 23
  cis4--\! gis,4-- gis,4-- dis4-- dis4-- \breathe | % 24
  \break
  \mark \default fis4--\f ais4-- cis4-- gis4-- gis4-- | % 25
  dis4-- ais,4-- ais,4-- eis4-- eis4-- | % 26
  b,4-- dis4-- fis,4-- cis4-- cis4-- \breathe | % 27
  cis4-- gis,4-- gis,4-- dis4-- dis4-- | % 28
  fis4--\> ais4-- cis4-- gis4-- gis4-- | % 29
  dis4-- ais,4-- ais,4-- eis4-- eis4-- \breathe | % 30
  cis4--^\markup { \italic "rit." } eis4-- gis,4-- dis4-- dis4-- | % 31
  fis4--\!\mp cis4-- cis4-- gis4-- gis4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Bassoon 2 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ais \minor \tempo "Moderato" 4 = 82 \mark \default ais,1--\mp | % 1
  dis1-- | % 2
  gis,1-- | % 3
  gisis,1-- \breathe | % 4
  ais,1-- | % 5
  dis1-- | % 6
  gis1-- | % 7
  eis1-- \breathe | % 8
  \break
  \mark \default ais,4-. r4 eis,4-. r4 | % 9
  dis4-. r4 ais,4-. r4 | % 10
  gis,4-. r4 dis4-. r4 | % 11
  gisis,4-. r4 bis,4-. r4 | % 12
  ais,4-.\< r4 eis,4-. r4 | % 13
  dis4-. r4 ais,4-. r4 | % 14
  gis4-. r4 dis4-. r4 | % 15
  eis4-.\! r4 bis,4-. r4 | % 16
  \break
  \mark \default ais,4--\mf cis4-- eis,4-- bis,4-- | % 17
  dis4-- ais,4-- ais,4-- eis4-- | % 18
  gis,4-- bis,4-- dis4-- ais,4-- | % 19
  gisis,4-- bis,4-- bis,4-- ais,4-- \breathe | % 20
  ais,4--\< cis4-- eis,4-- bis,4-- | % 21
  dis4-- ais,4-- ais,4-- eis4-- | % 22
  gis4-- bis4-- dis4-- ais4-- | % 23
  eis4--\! bis,4-- bis,4-- fis4-- \breathe | % 24
  \break
  \mark \default ais,2--\f eis,2-- | % 25
  dis2-- ais,2-- | % 26
  gis2-- dis2-- | % 27
  eis2-- bis,2-- \breathe | % 28
  ais,2--\> eis,2-- | % 29
  dis2-- ais,2-- | % 30
  eis,2--^\markup { \italic "rit." } bis,2-- | % 31
  ais,2--\!\mp eis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Allegro maestoso" 2 = 50 \mark \default cis2\f cis2 | % 1
  gis,4 gis,4 gis,2 | % 2
  gis,2 gis,2 | % 3
  cis4 cis4 cis2 | % 4
  a,2 \breathe a,2 | % 5
  fis,4 fis,4 fis,2 | % 6
  gis,4 gis,4 gis,2 | % 7
  cis,1 | % 8
  \break
  \key e \major \mark \default b,2--\mp fis,2-- \breathe | % 9
  e2-- b,2-- | % 10
  fis2-- cis2-- | % 11
  b2-- fis2-- | % 12
  e2--\< b,2-- | % 13
  cis2-- \breathe gis,2-- | % 14
  a,2-- e2-- | % 15
  e2--\! b,2-- | % 16
  \break
  \key cis \minor \tempo "Più mosso" 2 = 54 \mark \default cis'4--\f e'4-- gis4-- dis'4-- | % 17
  a4-- e4-- e4-- b4-- | % 18
  b,4-- dis4-- fis,4-- cis4-- \breathe | % 19
  fis,4-- cis4-- cis4-- gis,4-- | % 20
  cis4--\< e4-- gis,4-- dis4-- | % 21
  a,4-- e4-- e4-- b,4-- | % 22
  fis,4-- a,4-- cis4-- gis,4-- | % 23
  gis,4--\! dis4-- dis4-- a,4-- \breathe | % 24
  \break
  \mark \default cis'4-.\ff r4 gis4-. r4 | % 25
  gis4-. r4 dis4-. r4 | % 26
  gis4-. r4 dis4-. r4 | % 27
  a4-. r4 e4-. r4 | % 28
  fis4-.\> r4 cis4-. r4 | % 29
  b4-. r4 fis4-. r4 | % 30
  gis4-.^\markup { \italic "rit." } r4 dis4-. r4 | % 31
  cis4-.\!\mp r4 gis,4-. r4 | % 32
 \bar "|." } }
 } }

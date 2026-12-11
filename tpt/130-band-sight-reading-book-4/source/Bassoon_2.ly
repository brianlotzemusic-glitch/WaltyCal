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

\bookpart {  \header { title = "No. 1" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Easy swing" 4 = 120 \mark \default ees,4--\mf g,4-- bes,4-- f,4-- | % 1
  ees,4-- bes,4-- ees,4-- f,4-- | % 2
  f,4-- aes,4-- c4-- g,4-- | % 3
  f,4-- c4-- f,4-- g,4-- \breathe | % 4
  g,4-- bes,4-- d,4-- aes,4-- | % 5
  ees,4-- bes,4-- ees,4-- f,4-- | % 6
  bes,4-- d,4-- f,4-- c4-- | % 7
  ees,4-- bes,4-- ees,4-- bes,4-- \breathe | % 8
  \break
  \key aes \major \mark \default aes,4--\mp c4-- ees,4-- bes,4-- | % 9
  f,4-- c4-- f,4-- g,4-- | % 10
  bes,4-- des4-- f,4-- c4-- | % 11
  ees,4-- bes,4-- ees,4-- f,4-- \breathe | % 12
  aes,4--\< c4-- ees,4-- bes,4-- | % 13
  des4-- aes,4-- des4-- des4-- | % 14
  aes,4-- c4-- ees,4-- bes,4-- | % 15
  aes,4--\! ees,4-- aes,4-- ees,4-- \breathe | % 16
  \break
  \key ees \major \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  ees,4-- bes,4-- ees,4-- f,4-- | % 18
  ees,4-- g,4-- bes,4-- f,4-- | % 19
  bes,4-- f,4-- bes,4-- c4-- \breathe | % 20
  bes,4--\< d,4-- f,4-- c4-- | % 21
  bes,4-- f,4-- bes,4-- c4-- | % 22
  ees,4-- ees,4-- g,4-- f,4-- | % 23
  bes,4--\! f,4-- bes,4-- f,4-- \breathe | % 24
  \break
  \mark \default f,4--\mf aes,4-- c4-- g,4-- | % 25
  f,4-- c4-- f,4-- g,4-- | % 26
  c4-- ees,4-- g,4-- c4-- | % 27
  g,4-- d,4-- g,4-- aes,4-- \breathe | % 28
  aes,4--\> c4-- ees,4-- bes,4-- | % 29
  f,4-- c4-- f,4-- g,4-- | % 30
  bes,4--^\markup { \italic "rit." } d,4-- f,4-- c4-- | % 31
  ees,4--\!\mp bes,4-- ees,4-- bes,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \major \tempo "Tempo di valse" 4 = 122 \mark \default c4--\mp r2 | % 1
  c4-- r2 | % 2
  d,4-- r2 | % 3
  d,4-- r2 | % 4
  c4-- r2 | % 5
  a,4-- r2 | % 6
  b,4-- r2 | % 7
  g,4-- r2 | % 8
  \break
  \key a \minor \mark \default a,4--\mf r2 | % 9
  g,4-- r2 | % 10
  g,4-- r2 | % 11
  a,4-- r2 | % 12
  a,4--\< r2 | % 13
  a,4-- r2 | % 14
  a,4-- r2 | % 15
  e,4--\! r2 | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 131 \mark \default c4--\f r2 | % 17
  a,4-- r2 | % 18
  b,4-- r2 | % 19
  g,4-- r2 | % 20
  f,4--\< r2 | % 21
  a,4-- r2 | % 22
  d,4-- r2 | % 23
  d,4--\! r2 | % 24
  \break
  \mark \default g,4\mf g,2 | % 25
  e,4 e,2 | % 26
  c4 c2 | % 27
  a,4 a,2 | % 28
  f,4\> f,2 | % 29
  d,4 d,2 \breathe | % 30
  b,2^\markup { \italic "rit." } b,4 | % 31
  c2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \minor \tempo "Adagio" 4 = 66 \mark \default e,2.--\p | % 1
  d,2.-- | % 2
  c2.-- \breathe | % 3
  b,2.-- | % 4
  g,2.-- | % 5
  a,2.-- \breathe | % 6
  c2.-- | % 7
  b,2.-- | % 8
  \break
  \mark \default e,4--\mp g,4-- b,4-- \breathe | % 9
  d,4-- a,4-- a,4-- | % 10
  c4-- e,4-- g,4-- | % 11
  dis,4-- fis,4-- fis,4-- \breathe | % 12
  e,4--\< g,4-- b,4-- | % 13
  a,4-- e,4-- e,4-- | % 14
  c4-- e,4-- g,4-- \breathe | % 15
  b,4--\! fis,4-- fis,4-- | % 16
  \break
  \mark \default e,4--\mf g,4-- b,4-- | % 17
  d,4-- a,4-- a,4-- \breathe | % 18
  c4-- e,4-- g,4-- | % 19
  dis,4-- fis,4-- fis,4-- | % 20
  e,4--\< g,4-- b,4-- \breathe | % 21
  a,4-- e,4-- e,4-- | % 22
  c4-- e,4-- g,4-- | % 23
  b,4--\! fis,4-- fis,4-- \breathe | % 24
  \break
  \mark \default e,4--\f g,4-- b,4-- | % 25
  d,4-- a,4-- a,4-- | % 26
  c4-- e,4-- g,4-- \breathe | % 27
  b,4-- fis,4-- fis,4-- | % 28
  e,4--\> g,4-- b,4-- | % 29
  a,4-- e,4-- e,4-- \breathe | % 30
  dis,4--^\markup { \italic "rit." } dis,4-- fis,4-- | % 31
  e,4--\!\mp b,4-- b,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro maestoso" 2 = 50 \mark \default bes,4\f bes,4 bes,2 | % 1
  ees,4. ees,4. ees,4 | % 2
  c4 c4 c2 | % 3
  f,4. f,4. f,4 \breathe | % 4
  bes,2 bes,2 | % 5
  ees,4. ees,4. ees,4 | % 6
  f,4 f,4 f,2 | % 7
  d,1 \breathe | % 8
  \break
  \key d \major \mark \default d,2--\mp a,2-- | % 9
  g,2-- d,2-- | % 10
  g,2-- d,2-- | % 11
  d,2-- \breathe a,2-- | % 12
  d,2--\< a,2-- | % 13
  b,2-- fis,2-- | % 14
  g,2-- d,2-- \breathe | % 15
  d,2--\! a,2-- | % 16
  \break
  \key bes \major \tempo "Più mosso" 2 = 54 \mark \default bes,4--\f d,4-- f,4-- c4-- | % 17
  ees,4-- g,4-- g,4-- f,4-- | % 18
  f,4-- a,4-- c4-- g,4-- \breathe | % 19
  bes,4-- f,4-- f,4-- c4-- | % 20
  ees,4--\< g,4-- bes,4-- f,4-- | % 21
  c4-- g,4-- g,4-- c4-- | % 22
  c4-- ees,4-- g,4-- c4-- \breathe | % 23
  f,4--\! c4-- c4-- g,4-- | % 24
  \break
  \mark \default bes,4-.\ff r4 f,4-. r4 | % 25
  bes,4-. r4 f,4-. r4 | % 26
  ees,4-. r4 bes,4-. r4 | % 27
  c4-. r4 g,4-. r4 | % 28
  ees,4-.\> r4 bes,4-. r4 | % 29
  c4-. r4 g,4-. r4 | % 30
  a,4-.^\markup { \italic "rit." } r4 c4-. r4 | % 31
  bes,4-.\!\mp r4 f,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \minor \tempo "Allegretto" 4 = 90 \mark \default g,1--\mp | % 1
  c1-- | % 2
  f,1-- \breathe | % 3
  d,1-- | % 4
  g,1-- | % 5
  c1-- \breathe | % 6
  f,1-- | % 7
  d,1-- | % 8
  \break
  \mark \default g,4-. r4 d,4-. r4 | % 9
  c4-. r4 g,4-. r4 | % 10
  f,4-. r4 c4-. r4 | % 11
  d,4-. r4 a,4-. r4 | % 12
  g,4-.\< r4 d,4-. r4 | % 13
  c4-. r4 g,4-. r4 | % 14
  f,4-. r4 c4-. r4 | % 15
  d,4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default g,4--\mf bes,4-- d,4-- a,4-- | % 17
  c4-- g,4-- g,4-- c4-- | % 18
  f,4-- a,4-- c4-- g,4-- \breathe | % 19
  d,4-- a,4-- a,4-- ees,4-- | % 20
  g,4--\< bes,4-- d,4-- a,4-- | % 21
  c4-- g,4-- g,4-- c4-- \breathe | % 22
  f,4-- a,4-- c4-- g,4-- | % 23
  d,4--\! a,4-- a,4-- ees,4-- | % 24
  \break
  \mark \default g,2--\f d,2-- \breathe | % 25
  c2-- g,2-- | % 26
  f,2-- c2-- | % 27
  d,2-- a,2-- \breathe | % 28
  bes,2--\> d,2-- | % 29
  c2-- g,2-- | % 30
  fis,2--^\markup { \italic "rit." } a,2-- \breathe | % 31
  g,2--\!\mp d,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Latin groove" 4 = 106 \mark \default a,4.--\mf e,8-. a,4.-- b,8-. | % 1
  c4.-- g,8-. c4-- c4-- | % 2
  g,4.-- d,8-. g,4.-- a,8-. | % 3
  c4.-- g,8-. c4-- c4-- \breathe | % 4
  gis,4.-- b,8-. gis,4.-- a,8-. | % 5
  a,4.-- e,8-. a,4-- b,4-- | % 6
  gis,4.-- b,8-. gis,4.-- a,8-. | % 7
  a,4.-- e,8-. a,4-- b,4-- \breathe | % 8
  \break
  \mark \default a,4.--\mp e,8-. a,4.-- b,8-. | % 9
  c4.-- g,8-. c4-- c4-- | % 10
  g,4.-- d,8-. g,4.-- a,8-. | % 11
  g,4.-- d,8-. g,4-- a,4-- \breathe | % 12
  c4.--\< g,8-. c4.-- c8-. | % 13
  f,4.-- c8-. f,4-- g,4-- | % 14
  d,4.-- a,8-. d,4.-- e,8-. | % 15
  e,4.--\! b,8-. e,4-- f,4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default e,4.--\mf b,8-. e,4.-- f,8-. | % 17
  a,4.-- e,8-. a,4-- b,4-- | % 18
  g,4.-- d,8-. g,4.-- a,8-. | % 19
  c4.-- g,8-. c4-- c4-- \breathe | % 20
  g,4.--\< d,8-. g,4.-- a,8-. | % 21
  g,4.-- d,8-. g,4-- a,4-- | % 22
  d,4.-- a,8-. d,4.-- e,8-. | % 23
  e,4.--\! b,8-. e,4-- f,4-- \breathe | % 24
  \break
  \mark \default a,4.--\f e,8-. a,4.-- b,8-. | % 25
  e,4.-- g,8-. e,4-- f,4-- | % 26
  g,4.-- d,8-. g,4.-- a,8-. | % 27
  f,4.-- c8-. f,4-- g,4-- \breathe | % 28
  d,4.--\> a,8-. d,4.-- e,8-. | % 29
  g,4.-- d,8-. g,4-- a,4-- | % 30
  gis,4.--^\markup { \italic "rit." } b,8-. gis,4.-- a,8-. | % 31
  a,4.--\!\mp e,8-. a,4-- b,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Rock" 4 = 126 \mark \default f,8->\mf f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 1
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. | % 2
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. g,8-. f,8-. | % 3
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. \breathe | % 4
  f,8-> f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 5
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. | % 6
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. g,8-. f,8-. | % 7
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. \breathe | % 8
  \break
  \key d \minor \mark \default d,8->\mp d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 9
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 10
  c8-> c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 11
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. \breathe | % 12
  a,8->\< a,8-. a,8-. a,8-. a,8-> a,8-. c8-. bes,8-. | % 13
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. | % 14
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 15
  d,8->\! d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. \breathe | % 16
  \break
  \key f \major \mark \default f,8->\f f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 17
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. | % 18
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. g,8-. f,8-. | % 19
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. \breathe | % 20
  d,8->\< d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 21
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> f,8-. bes,8-. c8-. | % 22
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 23
  c8->\! c8-. c8-. c8-. c8-> g,8-. c8-. c8-. \breathe | % 24
  \break
  \mark \default c8->\ff c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 25
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 26
  f,8-> f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 27
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. \breathe | % 28
  bes,8->\> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 29
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. | % 30
  e,8->^\markup { \italic "rit." } e,8-. e,8-. e,8-. e,8-> e,8-. g,8-. f,8-. | % 31
  f,8->\!\mp f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Moderato" 4 = 66 \mark \default d,1--\p | % 1
  g,1-- | % 2
  e,1-- \breathe | % 3
  f,1-- | % 4
  bes,1-- | % 5
  g,1-- \breathe | % 6
  a,1-- | % 7
  a,1-- | % 8
  \break
  \mark \default d,4-.\mp r4 a,4-. r4 | % 9
  g,4-. r4 d,4-. r4 | % 10
  c4-. r4 g,4-. r4 | % 11
  f,4-. r4 c4-. r4 | % 12
  bes,4-.\< r4 f,4-. r4 | % 13
  g,4-. r4 d,4-. r4 | % 14
  a,4-. r4 e,4-. r4 | % 15
  a,4-.\! r4 e,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default d,4--\mf f,4-- a,4-- e,4-- | % 17
  g,4-- d,4-- d,4-- a,4-- | % 18
  c4-- e,4-- g,4-- c4-- \breathe | % 19
  f,4-- c4-- c4-- g,4-- | % 20
  bes,4--\< d,4-- f,4-- c4-- | % 21
  g,4-- d,4-- d,4-- a,4-- \breathe | % 22
  a,4-- cis4-- e,4-- bes,4-- | % 23
  a,4--\! e,4-- e,4-- bes,4-- | % 24
  \break
  \mark \default d,2--\f \breathe a,2-- | % 25
  g,2-- d,2-- | % 26
  c2-- g,2-- \breathe | % 27
  f,2-- c2-- | % 28
  bes,2--\> f,2-- | % 29
  g,2-- \breathe d,2-- | % 30
  a,2--^\markup { \italic "rit." } e,2-- | % 31
  d,2--\!\mp a,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \major \tempo "Moderato" 4 = 84 \mark \default g,1--\mp | % 1
  e,1-- | % 2
  c1-- \breathe | % 3
  d,1-- | % 4
  g,1-- | % 5
  e,1-- \breathe | % 6
  e,1-- | % 7
  d,1-- | % 8
  \break
  \mark \default g,4-. r4 d,4-. r4 | % 9
  e,4-. r4 b,4-. r4 | % 10
  c4-. r4 g,4-. r4 | % 11
  d,4-. r4 a,4-. r4 | % 12
  g,4-.\< r4 d,4-. r4 | % 13
  e,4-. r4 b,4-. r4 | % 14
  e,4-. r4 g,4-. r4 | % 15
  d,4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default g,4--\mf b,4-- d,4-- a,4-- | % 17
  e,4-- b,4-- b,4-- fis,4-- | % 18
  c4-- e,4-- g,4-- c4-- \breathe | % 19
  d,4-- a,4-- a,4-- e,4-- | % 20
  g,4--\< b,4-- d,4-- a,4-- | % 21
  e,4-- b,4-- b,4-- fis,4-- \breathe | % 22
  e,4-- e,4-- g,4-- fis,4-- | % 23
  d,4--\! a,4-- a,4-- e,4-- | % 24
  \break
  \mark \default g,2--\f d,2-- \breathe | % 25
  e,2-- b,2-- | % 26
  c2-- g,2-- | % 27
  d,2-- a,2-- \breathe | % 28
  g,2--\> d,2-- | % 29
  c2-- g,2-- | % 30
  d,2--^\markup { \italic "rit." } a,2-- \breathe | % 31
  g,2--\!\mp d,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Allegro moderato" 4 = 112 \mark \default d,2--\mf a,2-- | % 1
  d,2-- a,2-- | % 2
  g,2-- d,2-- | % 3
  e,2-- b,2-- \breathe | % 4
  a,2-- e,2-- | % 5
  d,2-- a,2-- | % 6
  a,2-- e,2-- | % 7
  d,2-- a,2-- \breathe | % 8
  \break
  \key a \major \mark \default a,4-.\mp r4 e,4-. r4 | % 9
  e,4-. r4 gis,4-. r4 | % 10
  d,4-. r4 a,4-. r4 | % 11
  d,4-. r4 a,4-. r4 | % 12
  a,4-.\< r4 e,4-. r4 | % 13
  d,4-. r4 a,4-. r4 | % 14
  d,4-. r4 a,4-. r4 | % 15
  a,4-.\! r4 e,4-. r4 | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 120 \mark \default d,2--\mf a,2-- | % 17
  d,2-- a,2-- | % 18
  a,2-- e,2-- | % 19
  a,2-- e,2-- \breathe | % 20
  d,2--\< a,2-- | % 21
  g,2-- d,2-- | % 22
  e,2-- b,2-- | % 23
  a,2--\! e,2-- \breathe | % 24
  \break
  \mark \default g,4--\f b,4-- d,4-- a,4-- | % 25
  g,4-- b,4-- b,4-- a,4-- | % 26
  a,4-- cis4-- e,4-- b,4-- | % 27
  d,4-- a,4-- a,4-- e,4-- \breathe | % 28
  g,4--\> b,4-- d,4-- a,4-- | % 29
  e,4-- b,4-- b,4-- fis,4-- | % 30
  a,4--^\markup { \italic "rit." } cis4-- e,4-- b,4-- | % 31
  d,4--\!\mp a,4-- a,4-- e,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \minor \tempo "Moderato" 2 = 48 \mark \default f,2\f f,2 | % 1
  des4 des4 des4 des4 | % 2
  c2 c2 \breathe | % 3
  c4 c4 c4 c4 | % 4
  f,2 f,4 f,4 | % 5
  des4 des4 des4 des4 \breathe | % 6
  e,2 e,2 | % 7
  f,1 | % 8
  \break
  \key c \minor \mark \default c2--\mp g,2-- \breathe | % 9
  ees,2-- bes,2-- | % 10
  bes,2-- f,2-- | % 11
  bes,2-- f,2-- \breathe | % 12
  c2--\< g,2-- | % 13
  bes,2-- f,2-- | % 14
  ees,2-- bes,2-- \breathe | % 15
  c2--\! g,2-- | % 16
  \break
  \key f \minor \mark \default f,4--\f aes,4-- c4-- g,4-- | % 17
  des4-- aes,4-- aes,4-- des4-- \breathe | % 18
  f,4-- aes,4-- c4-- g,4-- | % 19
  f,4-- c4-- c4-- g,4-- | % 20
  aes,4--\< c4-- ees,4-- bes,4-- \breathe | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- | % 22
  bes,4-- des4-- f,4-- c4-- | % 23
  c4--\! g,4-- g,4-- des4-- \breathe | % 24
  \break
  \mark \default f,4-.\ff r4 c4-. r4 | % 25
  des4-. r4 aes,4-. r4 | % 26
  ees,4-. r4 bes,4-. r4 | % 27
  aes,4-. r4 ees,4-. r4 | % 28
  des4-.\> r4 aes,4-. r4 | % 29
  ees,4-. r4 bes,4-. r4 | % 30
  e,4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  f,4-.\!\mp r4 c4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \minor \tempo "Andante" 4 = 64 \mark \default g,1--\p | % 1
  ees,1-- \breathe | % 2
  f,1-- | % 3
  f,1-- \breathe | % 4
  g,1-- | % 5
  ees,1-- \breathe | % 6
  fis,1-- | % 7
  g,1-- \breathe | % 8
  \break
  \key c \minor \mark \default c4-.\mp r4 g,4-. r4 | % 9
  aes,4-. r4 ees,4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  ees,4-. r4 bes,4-. r4 | % 12
  f,4-.\< r4 c4-. r4 | % 13
  b,4-. r4 d,4-. r4 | % 14
  c4-. r4 g,4-. r4 | % 15
  c4-.\! r4 g,4-. r4 | % 16
  \break
  \key g \minor \tempo "Più mosso" 4 = 69 \mark \default g,4--\f bes,4-- d,4-- a,4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  g,4-- bes,4-- d,4-- a,4-- \breathe | % 19
  g,4-- d,4-- d,4-- a,4-- | % 20
  c4--\< ees,4-- g,4-- c4-- | % 21
  c4-- g,4-- g,4-- c4-- \breathe | % 22
  c4-- ees,4-- g,4-- c4-- | % 23
  d,4--\! a,4-- a,4-- ees,4-- | % 24
  \break
  \mark \default d,2.\mf \breathe d,4 | % 25
  d,2 d,2 | % 26
  g,2. g,4 \breathe | % 27
  ees,2 ees,2 | % 28
  c2.\> c4 | % 29
  c2. \breathe c4 | % 30
  d,2.^\markup { \italic "rit." } d,4 | % 31
  g,1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Andante" 4 = 74 \mark \default ees,1--\p | % 1
  c1-- | % 2
  aes,1-- \breathe | % 3
  bes,1-- | % 4
  g,1-- | % 5
  c1-- \breathe | % 6
  aes,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default ees,4-.\mp r4 bes,4-. r4 | % 9
  c4-. r4 g,4-. r4 | % 10
  c4-. r4 ees,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  c4-. r4 g,4-. r4 | % 14
  aes,4-. r4 ees,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees,4--\mf g,4-- bes,4-- f,4-- | % 17
  c4-- g,4-- g,4-- c4-- | % 18
  c4-- c4-- ees,4-- c4-- \breathe | % 19
  bes,4-- f,4-- f,4-- c4-- | % 20
  ees,4--\< g,4-- bes,4-- f,4-- | % 21
  c4-- g,4-- g,4-- c4-- \breathe | % 22
  aes,4-- c4-- ees,4-- bes,4-- | % 23
  bes,4--\! f,4-- f,4-- c4-- | % 24
  \break
  \mark \default ees,2--\f \breathe bes,2-- | % 25
  c2-- g,2-- | % 26
  aes,2-- ees,2-- \breathe | % 27
  bes,2-- f,2-- | % 28
  ees,2--\> bes,2-- | % 29
  c2-- \breathe g,2-- | % 30
  bes,2--^\markup { \italic "rit." } f,2-- | % 31
  ees,2--\!\mp bes,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Straight eighths" 4 = 120 \mark \default c8->\mf c8-. c'8-. c8-. c8-> c8-. g,8-. d8-. | % 1
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. | % 2
  bes,8-> bes,8-. bes8-. bes,8-. bes,8-> bes,8-. f8-. c8-. | % 3
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. | % 4
  g8-> g8-. g8-. g8-. g8-> g8-. d8-. aes8-. \breathe | % 5
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. d'8-. | % 6
  g8-> g8-. g8-. g8-. g8-> g8-. d8-. aes8-. | % 7
  c8-> c8-. c8-. c'8-. c8-> g,8-. c8-. d8-. | % 8
  \break
  \key aes \major \mark \default ees8->\mp ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 9
  aes8-> aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. \breathe | % 10
  des'8-> des'8-. des'8-. des'8-. des'8-> des'8-. aes8-. ees'8-. | % 11
  des'8-> des'8-. des'8-. des'8-. des'8-> aes8-. des'8-. ees'8-. | % 12
  aes8->\< aes8-. aes8-. aes8-. aes8-> aes8-. ees8-. bes8-. | % 13
  f8-> f8-. f8-. f8-. f8-> c8-. f8-. g8-. | % 14
  des8-> des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. \breathe | % 15
  aes,8->\! aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 129 \mark \default c'8->\f c'8-. c'8-. c'8-. c'8-> c'8-. g8-. d'8-. | % 17
  ees'8-> ees'8-. ees'8-. ees'8-. ees'8-> bes8-. ees'8-. ees'8-. | % 18
  bes8-> bes8-. bes8-. bes8-. bes8-> bes8-. f8-. c'8-. | % 19
  ees'8-> ees'8-. ees'8-. ees'8-. ees'8-> bes8-. ees'8-. ees'8-. \breathe | % 20
  f8->\< f8-. f8-. f8-. f8-> f8-. c8-. g8-. | % 21
  c8-> c8-. c8-. c'8-. c8-> g,8-. c8-. d8-. | % 22
  f8-> f8-. f8-. f8-. f8-> f8-. c8-. g8-. | % 23
  g8->\! g8-. g8-. g8-. g8-> d8-. g8-. aes8-. | % 24
  \break
  \mark \default f8->\ff f8-. f8-. f8-. f8-> f8-. c8-. g8-. \breathe | % 25
  f8-> f8-. f8-. f8-. f8-> c8-. f8-. g8-. | % 26
  g,8-> g,8-. g8-. g,8-. g,8-> g,8-. d8-. aes,8-. | % 27
  c8-> c8-. c8-. c'8-. c8-> g,8-. c8-. d8-. | % 28
  aes,8->\> aes,8-. aes8-. aes,8-. aes,8-> aes,8-. ees8-. bes,8-. | % 29
  f8-> f8-. f8-. f8-. f8-> c8-. f8-. g8-. \breathe | % 30
  g8->^\markup { \italic "rit." } g8-. g8-. g8-. g8-> g8-. d8-. aes8-. | % 31
  c8->\!\mp c8-. c8-. c'8-. c8-> g,8-. c8-. d8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Moderato" 4 = 82 \mark \default d1--\mp | % 1
  a,1-- | % 2
  g,1-- | % 3
  a,1-- \breathe | % 4
  d1-- | % 5
  a,1-- | % 6
  g,1-- | % 7
  a,1-- \breathe | % 8
  \break
  \mark \default d4-. r4 a,4-. r4 | % 9
  a,4-. r4 e4-. r4 | % 10
  g,4-. r4 d4-. r4 | % 11
  a,4-. r4 e4-. r4 | % 12
  d4-.\< r4 a,4-. r4 | % 13
  a,4-. r4 e4-. r4 | % 14
  g,4-. r4 d4-. r4 | % 15
  a,4-.\! r4 e4-. r4 | % 16
  \break
  \mark \default d4--\mf fis4-- a,4-- e4-- | % 17
  a,4-- e4-- e4-- b,4-- | % 18
  g,4-- b,4-- d4-- a,4-- | % 19
  a,4-- e4-- e4-- b,4-- \breathe | % 20
  d4--\< fis4-- a,4-- e4-- | % 21
  a,4-- e4-- e4-- b,4-- | % 22
  g,4-- b,4-- d4-- a,4-- | % 23
  a,4--\! e4-- e4-- b,4-- \breathe | % 24
  \break
  \mark \default d2--\f a,2-- | % 25
  a,2-- e2-- | % 26
  g,2-- d2-- | % 27
  a,2-- \breathe e2-- | % 28
  d2--\> a,2-- | % 29
  g2-- d2-- | % 30
  a,2--^\markup { \italic "rit." } e2-- \breathe | % 31
  d2--\!\mp a,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key a \major \tempo "Alla marcia" 4 = 106 \mark \default a,8-.\mf r8 e8-. r8 | % 1
  d8-. r8 a,8-. r8 | % 2
  b,8-. r8 fis8-. r8 | % 3
  e8-. r8 b,8-. r8 | % 4
  a,8-. r8 e8-. r8 | % 5
  b,8-. r8 fis8-. r8 | % 6
  e8-. r8 b,8-. r8 | % 7
  a8-. r8 e8-. r8 | % 8
  \break
  \key d \major \mark \default d8-.\f r8 a,8-. r8 | % 9
  e8-. r8 b,8-. r8 | % 10
  a8-. r8 e8-. r8 | % 11
  d'8-. r8 a8-. r8 | % 12
  b8-.\< r8 fis8-. r8 | % 13
  g8-. r8 d8-. r8 | % 14
  d8-. r8 a,8-. r8 | % 15
  d8-.\! r8 a,8-. r8 | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 114 \mark \default a8-. r8 e8-. r8 | % 17
  d'8-. r8 a8-. r8 | % 18
  a8-. r8 e8-. r8 | % 19
  fis8-. r8 cis8-. r8 | % 20
  d8-.\< r8 a,8-. r8 | % 21
  cis8-. r8 gis,8-. r8 | % 22
  d8-. r8 a,8-. r8 | % 23
  e8-.\! r8 b,8-. r8 | % 24
  \break
  \mark \default e8-.\ff r8 b,8-. r8 | % 25
  a8-. r8 e8-. r8 | % 26
  fis8-. r8 cis8-. r8 | % 27
  d8-. r8 a,8-. r8 | % 28
  b,8-.\> r8 fis8-. r8 | % 29
  b,8-. r8 fis8-. r8 | % 30
  e8-.^\markup { \italic "rit." } r8 b,8-. r8 | % 31
  a8-.\!\mp r8 e8-. r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Vivace" 4 = 108 \mark \default f2--\mf c2-- | % 1
  a,2-- e2-- | % 2
  g,2-- d2-- | % 3
  bes,2-- f2-- | % 4
  f2-- \breathe c2-- | % 5
  c2-- g,2-- | % 6
  c2-- g,2-- | % 7
  f2-- c2-- | % 8
  \break
  \key d \minor \mark \default a,4-.\mp r4 e4-. r4 | % 9
  d4-. r4 a,4-. r4 | % 10
  g4-. r4 d4-. r4 | % 11
  a4-. r4 e4-. r4 | % 12
  d4-.\< r4 a,4-. r4 | % 13
  g4-. r4 d4-. r4 | % 14
  d4-. r4 a,4-. r4 | % 15
  d4-.\! r4 a,4-. r4 | % 16
  \break
  \key f \major \mark \default f2--\mf c2-- | % 17
  c2-- g,2-- | % 18
  c2-- g,2-- | % 19
  c2-- g,2-- | % 20
  d2--\< \breathe a,2-- | % 21
  d2-- a,2-- | % 22
  g2-- d2-- | % 23
  c'2--\! g2-- | % 24
  \break
  \mark \default f4--\f a4-- c4-- g4-- \breathe | % 25
  f4-- c4-- c4-- g4-- | % 26
  bes,4-- d4-- f4-- c4-- | % 27
  g4-- d4-- d4-- a4-- | % 28
  bes4--\> d'4-- f4-- c'4-- | % 29
  g4-- d4-- d4-- a4-- \breathe | % 30
  c4--^\markup { \italic "rit." } e4-- g,4-- d4-- | % 31
  f4--\!\mp c4-- c4-- g4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 64 \mark \default bes,2.--\p | % 1
  g,2.-- | % 2
  ees,2.-- | % 3
  f,2.-- \breathe | % 4
  bes,2.-- | % 5
  g,2.-- | % 6
  ees,2.-- | % 7
  f,2.-- \breathe | % 8
  \break
  \mark \default bes,4--\mp d4-- f,4-- | % 9
  g,4-- d,4-- d,4-- | % 10
  ees4-- g,4-- bes,4-- | % 11
  f,4-- c,4-- c,4-- \breathe | % 12
  bes,4--\< d4-- f,4-- | % 13
  g,4-- d,4-- d,4-- | % 14
  ees,4-- g,4-- bes,,4-- | % 15
  f,4--\! c,4-- c,4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default bes,4--\mf d4-- f,4-- | % 17
  g,4-- d,4-- d,4-- | % 18
  ees4-- g,4-- bes,4-- | % 19
  f,4-- c,4-- c,4-- \breathe | % 20
  bes,4--\< d4-- f,4-- | % 21
  g,4-- d,4-- d,4-- | % 22
  ees,4-- g,4-- bes,,4-- | % 23
  f,4--\! c,4-- c,4-- \breathe | % 24
  \break
  \mark \default bes4--\f d'4-- f4-- | % 25
  g4-- d4-- d4-- | % 26
  ees4-- g4-- bes,4-- | % 27
  f4-- c4-- c4-- \breathe | % 28
  bes,4--\> d4-- f4-- | % 29
  g,4-- d4-- d4-- | % 30
  f4--^\markup { \italic "rit." } a4-- c4-- | % 31
  bes,4--\!\mp f4-- f4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Allegro" 4 = 80 \mark \default b,,1--\mp | % 1
  e,1-- | % 2
  a,1-- \breathe | % 3
  fis,1-- | % 4
  b,,1-- | % 5
  e,1-- \breathe | % 6
  a,1-- | % 7
  fis,1-- | % 8
  \break
  \mark \default b,4-. r4 fis4-. r4 | % 9
  e4-. r4 b,4-. r4 | % 10
  a4-. r4 e4-. r4 | % 11
  fis4-. r4 cis4-. r4 | % 12
  b,4-.\< r4 fis4-. r4 | % 13
  e4-. r4 b,4-. r4 | % 14
  a4-. r4 e4-. r4 | % 15
  fis4-.\! r4 cis4-. r4 | % 16
  \break
  \mark \default b,,4--\mf d,4-- fis,4-- cis,4-- | % 17
  e,4-- b,,4-- b,,4-- fis,4-- | % 18
  a,4-- cis4-- e,4-- b,4-- \breathe | % 19
  fis,4-- cis,4-- cis,4-- g,4-- | % 20
  b,,4--\< d,4-- fis,4-- cis,4-- | % 21
  e,4-- b,,4-- b,,4-- fis,4-- \breathe | % 22
  a,4-- cis4-- e,4-- b,4-- | % 23
  fis,4--\! cis,4-- cis,4-- g,4-- | % 24
  \break
  \mark \default b,2--\f fis2-- \breathe | % 25
  e2-- b,2-- | % 26
  a2-- e2-- | % 27
  fis2-- cis2-- \breathe | % 28
  b,2--\> fis2-- | % 29
  e2-- b,2-- | % 30
  fis2--^\markup { \italic "rit." } cis2-- \breathe | % 31
  b2--\!\mp fis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Tempo di valse" 4 = 108 \mark \default aes4--\mp r2 | % 1
  aes4-- r2 | % 2
  bes4-- r2 | % 3
  bes,4-- r2 | % 4
  aes,4-- r2 | % 5
  f4-- r2 | % 6
  ees4-- r2 | % 7
  ees4-- r2 | % 8
  \break
  \key ees \major \mark \default ees4--\mf r2 | % 9
  d4-- r2 | % 10
  f4-- r2 | % 11
  ees4-- r2 | % 12
  ees4--\< r2 | % 13
  ees4-- r2 | % 14
  ees4-- r2 | % 15
  bes,4--\! r2 | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 116 \mark \default aes,4--\f r2 | % 17
  f,4-- r2 | % 18
  ees4-- r2 | % 19
  ees,4-- r2 | % 20
  ees,4--\< r2 | % 21
  ees,4-- r2 | % 22
  bes,4-- r2 | % 23
  bes,4--\! r2 | % 24
  \break
  \mark \default ees2\mf ees4 | % 25
  c4 c2 | % 26
  f2 f4 | % 27
  des4 des2 | % 28
  des2\> des4 | % 29
  bes,2 bes,4 \breathe | % 30
  ees2^\markup { \italic "rit." } ees4 | % 31
  aes2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. The last section moves up a step: read the new key signature before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Driving rock" 4 = 120 \mark \default e8->\mf e8-. e8-. e8-. e8-> e8-. b,8-. e8-. | % 1
  b,8-> b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. cis8-. | % 2
  b,8-> b,8-. b,8-. b,8-. b,8-> b,8-. fis,8-. cis8-. | % 3
  b,8-> b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. cis8-. | % 4
  e8-> e8-. e8-. e8-. e8-> e8-. b,8-. e8-. \breathe | % 5
  b,8-> b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. cis8-. | % 6
  b,8-> b,8-. b,8-. b,8-. b,8-> b,8-. fis,8-. cis8-. | % 7
  e,8-> e,8-. e,8-. e8-. e,8-> b,,8-. e,8-. fis,8-. | % 8
  \break
  \mark \default b,,8->\mp b,,8-. b,8-. b,,8-. b,,8-> b,,8-. fis,8-. cis,8-. | % 9
  e,8-> e,8-. e,8-. e8-. e,8-> b,,8-. e,8-. fis,8-. \breathe | % 10
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. gis,8-. | % 11
  b,8-> b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. cis8-. | % 12
  e,8->\< e,8-. e8-. e,8-. e,8-> e,8-. b,,8-. fis,8-. | % 13
  a,8-> a,8-. a,8-. a,8-. a,8-> e,8-. a,8-. b,8-. | % 14
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. gis,8-. \breathe | % 15
  b,8->\! b,8-. b,8-. b,8-. b,8-> fis,8-. b,8-. cis8-. | % 16
  \break
  \mark \default e8->\f e8-. e'8-. e8-. e8-> e8-. b,8-. fis8-. | % 17
  b,8-> b,8-. b,8-. b8-. b,8-> fis8-. b,8-. cis8-. | % 18
  b,8-> b,8-. b8-. b,8-. b,8-> b,8-. fis8-. cis8-. | % 19
  b,8-> b,8-. b,8-. b8-. b,8-> fis8-. b,8-. cis8-. \breathe | % 20
  e8->\< e8-. e'8-. e8-. e8-> e8-. b,8-. fis8-. | % 21
  cis8-> cis8-. cis8-. cis'8-. cis8-> gis,8-. cis8-. dis8-. | % 22
  fis8-> fis8-. fis8-. fis8-. fis8-> fis8-. cis8-. gis8-. | % 23
  b8->\! b8-. b8-. b8-. b8-> fis8-. b8-. cis'8-. | % 24
  \break
  \key ges \major \mark \default ces8->\ff ces8-. ces'8-. ces8-. ces8-> ces8-. ges8-. des8-. \breathe | % 25
  aes,8-> aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. | % 26
  des8-> des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. | % 27
  des8-> des8-. des8-. des'8-. des8-> aes,8-. des8-. ees8-. | % 28
  ees8->\> ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 29
  aes8-> aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. \breathe | % 30
  des'8->^\markup { \italic "rit." } des'8-. des'8-. des'8-. des'8-> des'8-. aes8-. ees'8-. | % 31
  ges8->\!\mp ges8-. ges8-. ges8-. ges8-> des8-. ges8-. aes8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \major \tempo "Adagio" 4 = 50 \mark \default f2.--\pp | % 1
  c2.-- | % 2
  c2.-- \breathe | % 3
  c2.-- | % 4
  f2.-- | % 5
  c2.-- \breathe | % 6
  c2.-- | % 7
  f2.-- | % 8
  \break
  \key d \minor \mark \default a,4--\p r2 | % 9
  a,4-- r2 | % 10
  g4-- r2 | % 11
  e4-- r2 | % 12
  d4--\< r2 | % 13
  f4-- r2 | % 14
  g,4-- r2 | % 15
  a,4--\! r2 | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 54 \mark \default f4-.\mp r4 c4-. | % 17
  c4-. r4 g,4-. | % 18
  c4-. r4 g,4-. | % 19
  c4-. r4 g,4-. | % 20
  f4-.\< r4 c4-. | % 21
  d4-. r4 a,4-. | % 22
  g4-. r4 d4-. | % 23
  c'4-.\! r4 g4-. | % 24
  \break
  \mark \default c'2.--\p | % 25
  d'2.-- | % 26
  a2.-- \breathe | % 27
  c2.-- | % 28
  d2.--\> | % 29
  g,2.-- \breathe | % 30
  c2.--^\markup { \italic "rit." } | % 31
  f2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Moderato" 4 = 66 \mark \default bes,2.--\p | % 1
  g,2.-- | % 2
  ees,2.-- | % 3
  f,2.-- \breathe | % 4
  bes,2.-- | % 5
  g,2.-- | % 6
  ees,2.-- | % 7
  f,2.-- \breathe | % 8
  \break
  \mark \default bes,4--\mp d4-- f4-- | % 9
  g4-- d4-- d4-- | % 10
  ees4-- g4-- bes,4-- | % 11
  f4-- c4-- c4-- \breathe | % 12
  bes,4--\< d4-- f4-- | % 13
  g4-- d4-- d4-- | % 14
  ees'4-- g4-- bes4-- | % 15
  f4--\! c4-- c4-- \breathe | % 16
  \break
  \mark \default bes,4--\mf d4-- f4-- | % 17
  g4-- d4-- d4-- | % 18
  ees4-- g4-- bes,4-- | % 19
  f4-- c4-- c4-- \breathe | % 20
  bes,4--\< d4-- f4-- | % 21
  g4-- d4-- d4-- | % 22
  ees'4-- g4-- bes4-- | % 23
  f4--\! c4-- c4-- \breathe | % 24
  \break
  \mark \default bes,4--\f d4-- f,4-- | % 25
  g,4-- d,4-- d,4-- | % 26
  ees4-- g,4-- bes,4-- | % 27
  f,4-- c,4-- c,4-- \breathe | % 28
  bes,,4--\> d,4-- f,4-- | % 29
  g,4-- d,4-- d,4-- | % 30
  f,4--^\markup { \italic "rit." } a,4-- c,4-- | % 31
  bes,4--\!\mp f,4-- f,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 116 \mark \default ees2--\mf bes,2-- | % 1
  aes2-- ees2-- | % 2
  f2-- c2-- | % 3
  bes,2-- f2-- | % 4
  ees2-- \breathe bes,2-- | % 5
  f2-- c2-- | % 6
  bes2-- f2-- | % 7
  ees2-- bes,2-- | % 8
  \break
  \key g \major \mark \default g4-.\mp r4 d4-. r4 | % 9
  a,4-. r4 e4-. r4 | % 10
  d4-. r4 a,4-. r4 | % 11
  g4-. r4 d4-. r4 | % 12
  d'4-.\< r4 a4-. r4 | % 13
  e4-. r4 b,4-. r4 | % 14
  c4-. r4 g,4-. r4 | % 15
  g,4-.\! r4 d4-. r4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 125 \mark \default ees,2--\mf bes,,2-- | % 17
  f,2-- c,2-- | % 18
  bes,2-- f,2-- | % 19
  c2-- g,2-- | % 20
  bes,2--\< f,2-- \breathe | % 21
  ees2-- bes,2-- | % 22
  f,2-- c,2-- | % 23
  bes,2--\! f,2-- | % 24
  \break
  \mark \default bes,,4--\f d,4-- f,4-- c,4-- | % 25
  ees,4-- bes,,4-- bes,,4-- f,4-- \breathe | % 26
  ees,4-- g,4-- bes,,4-- f,4-- | % 27
  aes,4-- ees,4-- ees,4-- bes,4-- | % 28
  aes,4--\> c4-- ees,4-- bes,4-- | % 29
  f,4-- c,4-- c,4-- g,4-- | % 30
  bes,4--^\markup { \italic "rit." } d4-- f,4-- c4-- \breathe | % 31
  ees,4--\!\mp bes,,4-- bes,,4-- f,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key cis \minor \tempo "Allegro" 4 = 84 \mark \default cis'1--\mp | % 1
  a1-- | % 2
  fis1-- | % 3
  gis,1-- \breathe | % 4
  cis1-- | % 5
  a1-- | % 6
  fis1-- | % 7
  gis,1-- \breathe | % 8
  \break
  \mark \default cis'4-. r4 gis4-. r4 | % 9
  a4-. r4 e4-. r4 | % 10
  fis4-. r4 cis4-. r4 | % 11
  gis,4-. r4 dis4-. r4 | % 12
  cis4-.\< r4 gis,4-. r4 | % 13
  a4-. r4 e4-. r4 | % 14
  fis4-. r4 cis4-. r4 | % 15
  gis,4-.\! r4 dis4-. r4 | % 16
  \break
  \mark \default cis'4--\mf e'4-- gis4-- dis'4-- | % 17
  a4-- e4-- e4-- b4-- | % 18
  fis4-- a4-- cis4-- gis4-- | % 19
  gis,4-- dis4-- dis4-- a,4-- \breathe | % 20
  cis4--\< e4-- gis,4-- dis4-- | % 21
  a4-- e4-- e4-- b4-- | % 22
  fis4-- a4-- cis4-- gis4-- | % 23
  gis,4--\! dis4-- dis4-- a,4-- \breathe | % 24
  \break
  \mark \default cis'2--\f gis2-- | % 25
  a2-- e2-- | % 26
  fis2-- cis2-- | % 27
  gis,2-- \breathe dis2-- | % 28
  cis2--\> gis,2-- | % 29
  fis2-- cis2-- | % 30
  gis2--^\markup { \italic "rit." } dis2-- \breathe | % 31
  cis'2--\!\mp gis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 100 \mark \default des4--\mf f4-- aes,4-- ees4-- | % 1
  des4-- aes,4-- des'4-- ees4-- | % 2
  ees4-- ges4-- bes,4-- f4-- | % 3
  aes4-- ees4-- aes4-- bes4-- \breathe | % 4
  des'4-- f4-- aes4-- ees'4-- | % 5
  des'4-- aes4-- des'4-- ees'4-- | % 6
  aes4-- c'4-- ees4-- bes4-- | % 7
  des4-- aes,4-- des'4-- aes,4-- \breathe | % 8
  \break
  \key ges \major \mark \default ges4--\mp bes4-- des4-- aes4-- | % 9
  ees4-- bes,4-- ees'4-- f4-- | % 10
  aes,4-- ces4-- ees4-- bes,4-- | % 11
  des4-- aes,4-- des'4-- ees4-- \breathe | % 12
  ges4--\< bes4-- des4-- aes4-- | % 13
  des4-- aes,4-- des'4-- ees4-- | % 14
  ges4-- bes4-- des4-- aes4-- | % 15
  ges4--\! des4-- ges4-- des4-- \breathe | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 108 \mark \default des4--\f f,4-- aes,4-- ees4-- | % 17
  des4-- aes,4-- des4-- ees4-- | % 18
  aes,4-- c4-- ees,4-- bes,4-- | % 19
  aes,4-- ees,4-- aes,4-- bes,4-- | % 20
  bes,4--\< des4-- f,4-- c4-- \breathe | % 21
  ges,4-- des,4-- ges,4-- aes,4-- | % 22
  ees4-- ges,4-- bes,4-- ees4-- | % 23
  aes,4--\! ees,4-- aes,4-- ees,4-- | % 24
  \break
  \mark \default des4--\mf f4-- aes,4-- ees4-- | % 25
  bes,4-- f4-- bes4-- c4-- \breathe | % 26
  ees4-- ges4-- bes,4-- f4-- | % 27
  aes,4-- ees4-- aes4-- bes,4-- | % 28
  bes,4--\> des4-- f4-- c4-- | % 29
  ees4-- bes,4-- ees'4-- f4-- | % 30
  aes4--^\markup { \italic "rit." } c'4-- ees4-- bes4-- \breathe | % 31
  des4--\!\mp aes,4-- des'4-- aes,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \minor \tempo "Waltz" 4 = 104 \mark \default bes,4--\mp r2 | % 1
  f,4-- r2 | % 2
  ges,4-- r2 | % 3
  bes,,4-- r2 | % 4
  f,4-- r2 | % 5
  f,4-- r2 | % 6
  f,4-- r2 | % 7
  f,4-- r2 | % 8
  \break
  \key ees \minor \mark \default ees4--\mf r2 | % 9
  des4-- r2 | % 10
  des4-- r2 | % 11
  aes,4-- r2 | % 12
  ges4--\< r2 | % 13
  ees4-- r2 | % 14
  ees4-- r2 | % 15
  bes,4--\! r2 | % 16
  \break
  \key bes \minor \mark \default f,4--\f r2 | % 17
  f,4-- r2 | % 18
  aes,4-- r2 | % 19
  aes,4-- r2 | % 20
  aes,4--\< r2 | % 21
  c,4-- r2 | % 22
  ges,4-- r2 | % 23
  c,4--\! r2 | % 24
  \break
  \mark \default ees,2\mf ees,4 | % 25
  aes,2. | % 26
  f,2 f,4 | % 27
  bes,2. | % 28
  ges,2\> ges,4 | % 29
  aes,2 \breathe aes,4 | % 30
  f,2^\markup { \italic "rit." } f,4 | % 31
  bes,,2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Andante" 4 = 66 \mark \default c,1--\p | % 1
  f,1-- | % 2
  d,1-- \breathe | % 3
  ees,1-- | % 4
  aes,1-- | % 5
  f,1-- \breathe | % 6
  g,1-- | % 7
  g,1-- | % 8
  \break
  \mark \default c4-.\mp r4 g,4-. r4 | % 9
  f4-. r4 c4-. r4 | % 10
  bes,4-. r4 f4-. r4 | % 11
  ees4-. r4 bes,4-. r4 | % 12
  aes,4-.\< r4 ees4-. r4 | % 13
  f4-. r4 c4-. r4 | % 14
  g4-. r4 d4-. r4 | % 15
  g4-.\! r4 d4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default c4--\mf ees4-- g,4-- d4-- | % 17
  f4-- c4-- c4-- g4-- | % 18
  bes,4-- d4-- f4-- c4-- \breathe | % 19
  ees4-- bes,4-- bes,4-- f4-- | % 20
  aes,4--\< c4-- ees4-- bes,4-- | % 21
  f4-- c4-- c4-- g4-- \breathe | % 22
  g4-- b4-- d4-- aes4-- | % 23
  g4--\! d4-- d4-- aes4-- | % 24
  \break
  \mark \default c2--\f g,2-- \breathe | % 25
  f2-- c2-- | % 26
  bes,2-- f2-- | % 27
  ees2-- bes,2-- \breathe | % 28
  aes2--\> ees2-- | % 29
  f2-- c2-- | % 30
  g2--^\markup { \italic "rit." } d2-- \breathe | % 31
  c2--\!\mp g,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key aes \major \tempo "Allegretto" 4 = 92 \mark \default aes,1--\mp | % 1
  f1-- | % 2
  f1-- | % 3
  ees1-- \breathe | % 4
  c1-- | % 5
  f1-- | % 6
  des'1-- | % 7
  ees'1-- \breathe | % 8
  \break
  \mark \default aes,4-. r4 ees4-. r4 | % 9
  f4-. r4 c4-. r4 | % 10
  f4-. r4 aes4-. r4 | % 11
  ees4-. r4 bes,4-. r4 | % 12
  c4-.\< r4 ees4-. r4 | % 13
  f4-. r4 c4-. r4 | % 14
  des'4-. r4 aes4-. r4 | % 15
  ees'4-.\! r4 bes4-. r4 | % 16
  \break
  \mark \default aes,4--\mf c4-- ees4-- bes,4-- | % 17
  f4-- c4-- c4-- g4-- | % 18
  f4-- f4-- aes4-- g4-- | % 19
  ees4-- bes,4-- bes,4-- f4-- \breathe | % 20
  c4--\< c4-- ees4-- des4-- | % 21
  f4-- c4-- c4-- g4-- | % 22
  des'4-- f4-- aes4-- ees'4-- | % 23
  ees'4--\! bes4-- bes4-- ees'4-- \breathe | % 24
  \break
  \mark \default aes,2--\f ees2-- | % 25
  f2-- c2-- | % 26
  f2-- aes2-- | % 27
  ees2-- \breathe bes,2-- | % 28
  aes,2--\> ees2-- | % 29
  des2-- aes,2-- | % 30
  ees2--^\markup { \italic "rit." } bes,2-- \breathe | % 31
  aes2--\!\mp ees2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Andante" 4 = 76 \mark \default f1--\p | % 1
  des1-- | % 2
  c1-- \breathe | % 3
  f1-- | % 4
  des1-- | % 5
  f1-- \breathe | % 6
  c1-- | % 7
  f1-- | % 8
  \break
  \key aes \major \mark \default aes,4-.\mp r4 ees4-. r4 | % 9
  aes,4-. r4 ees4-. r4 | % 10
  bes,4-. r4 f4-. r4 | % 11
  ees4-. r4 bes,4-. r4 | % 12
  aes4-.\< r4 ees4-. r4 | % 13
  des'4-. r4 aes4-. r4 | % 14
  des'4-. r4 aes4-. r4 | % 15
  aes4-.\! r4 ees4-. r4 | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 82 \mark \default f4--\f aes4-- c4-- g4-- | % 17
  des4-- aes,4-- aes,4-- ees4-- | % 18
  c4-- e4-- g,4-- des4-- | % 19
  f4-- c4-- c4-- g4-- \breathe | % 20
  c4--\< e4-- g,4-- des4-- | % 21
  f4-- c4-- c4-- g4-- | % 22
  bes4-- des'4-- f4-- c'4-- | % 23
  c'4--\! g4-- g4-- des'4-- \breathe | % 24
  \break
  \mark \default c2.\mf c4 | % 25
  c4 c4 c2 | % 26
  f2. f4 | % 27
  des4 des4 des2 \breathe | % 28
  bes,2.\> bes,4 | % 29
  ees2. ees4 | % 30
  c2.^\markup { \italic "rit." } c4 | % 31
  f1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Allegro moderato" 4 = 112 \mark \default gis2--\mf dis2-- | % 1
  e2-- b,2-- | % 2
  dis2-- ais,2-- | % 3
  dis2-- ais,2-- | % 4
  gis2-- \breathe dis2-- | % 5
  e2-- b,2-- | % 6
  dis2-- ais,2-- | % 7
  gis2-- dis2-- | % 8
  \break
  \mark \default e4-.\mp r4 b,4-. r4 | % 9
  b,4-. r4 fis4-. r4 | % 10
  fis4-. r4 cis4-. r4 | % 11
  cis4-. r4 gis,4-. r4 | % 12
  gis,4-.\< r4 dis4-. r4 | % 13
  dis4-. r4 ais,4-. r4 | % 14
  e4-. r4 b,4-. r4 | % 15
  dis4-.\! r4 ais,4-. r4 | % 16
  \break
  \key aes \minor \mark \default aes,2--\mf ees2-- | % 17
  fes2-- ces2-- | % 18
  ees2-- bes,2-- | % 19
  aes2-- ees2-- | % 20
  fes2--\< \breathe ces2-- | % 21
  ees2-- bes,2-- | % 22
  fes2-- ces2-- | % 23
  ees2--\! bes,2-- | % 24
  \break
  \mark \default ees4--\f g4-- bes,4-- fes4-- \breathe | % 25
  ees4-- bes,4-- bes,4-- fes4-- | % 26
  aes4-- ces'4-- ees4-- bes4-- | % 27
  fes4-- ces4-- ces4-- ges4-- | % 28
  fes4--\> aes4-- ces4-- ges4-- | % 29
  ges4-- des4-- des4-- aes4-- \breathe | % 30
  ees4--^\markup { \italic "rit." } g4-- bes,4-- fes4-- | % 31
  aes4--\!\mp ees4-- ees4-- bes4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "The dotted rhythms bounce: play the short note short and light.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key ges \major \tempo "Allegretto" 4. = 40 \mark \default ges4.--\mf des4.-- r2. | % 1
  ges4.-- des4.-- r2. | % 2
  aes4.-- ees4.-- r2. | % 3
  des4.-- aes,4.-- r2. | % 4
  ges4.-- des4.-- r2. | % 5
  des4.-- aes,4.-- r2. | % 6
  des4.-- aes,4.-- r2. | % 7
  ges4.-- des4.-- r2. | % 8
  \break
  \mark \default des,4.\mp des,4. des,2. | % 9
  ges,4. ges,4. ges,2. \breathe | % 10
  aes,4. aes,4. aes,2. | % 11
  des,4. des,4. des,2. \breathe | % 12
  ges,4.\< ges,4. ges,2. | % 13
  ces4. ces4. ces2. \breathe | % 14
  ges,4. ges,4. ges,2. | % 15
  des,1.\! \breathe | % 16
  \break
  \key fis \major \tempo "Più mosso" 4. = 43 \mark \default fis4.--\f cis4.-- r2. | % 17
  fis4.-- cis4.-- r2. | % 18
  cis4.-- gis,4.-- r2. | % 19
  cis4.-- gis,4.-- r2. | % 20
  dis4.--\< ais,4.-- r2. | % 21
  b,4.-- fis4.-- r2. | % 22
  gis,4.-- dis4.-- r2. | % 23
  cis4.--\! gis,4.-- r2. | % 24
  \break
  \mark \default cis4.--\mf gis,4.-- r2. | % 25
  cis4.-- gis,4.-- r2. | % 26
  fis4.-- cis4.-- r2. | % 27
  cis'4.-- gis4.-- r2. | % 28
  dis4.--\> ais,4.-- r2. | % 29
  gis,4.-- dis4.-- r2. | % 30
  cis4.--^\markup { \italic "rit." } gis,4.-- r2. | % 31
  fis4.--\!\mp cis4.-- r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Adagio" 4 = 76 \mark \default ees,1--\p | % 1
  aes,1-- | % 2
  f,1-- \breathe | % 3
  ges,1-- | % 4
  ces1-- | % 5
  aes,1-- \breathe | % 6
  bes,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default ees4-.\mp r4 bes,4-. r4 | % 9
  aes,4-. r4 ees4-. r4 | % 10
  des4-. r4 aes,4-. r4 | % 11
  ges4-. r4 des4-. r4 | % 12
  ces4-.\< r4 ges4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  bes,4-. r4 f4-. r4 | % 15
  bes,4-.\! r4 f4-. r4 | % 16
  \break
  \mark \default ees4--\mf ges4-- bes,4-- f4-- | % 17
  aes,4-- ees4-- ees4-- bes,4-- | % 18
  des4-- f4-- aes,4-- ees4-- \breathe | % 19
  ges4-- des4-- des4-- aes4-- | % 20
  ces4--\< ees4-- ges4-- des4-- | % 21
  aes4-- ees4-- ees4-- bes4-- \breathe | % 22
  bes,4-- d4-- f4-- ces4-- | % 23
  bes,4--\! f4-- f4-- ces4-- | % 24
  \break
  \mark \default ees2--\f bes,2-- \breathe | % 25
  aes,2-- ees2-- | % 26
  des2-- aes,2-- | % 27
  ges2-- des2-- \breathe | % 28
  ces2--\> ges2-- | % 29
  aes2-- ees2-- | % 30
  bes,2--^\markup { \italic "rit." } f2-- \breathe | % 31
  ees2--\!\mp bes,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \minor \tempo "Moderato waltz" 4 = 132 \mark \default fis4--\mp r2 | % 1
  a,4-- r2 | % 2
  b,4-- r2 | % 3
  gis,4-- r2 | % 4
  fis4-- r2 | % 5
  a,4-- r2 | % 6
  cis4-- r2 | % 7
  cis4-- r2 | % 8
  \break
  \key d \major \mark \default d4--\mf r2 | % 9
  fis4-- r2 | % 10
  e4-- r2 | % 11
  e4-- r2 | % 12
  d4--\< r2 | % 13
  d4-- r2 | % 14
  g4-- r2 | % 15
  a,4--\! r2 | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4 = 142 \mark \default fis4--\f r2 | % 17
  a,4-- r2 | % 18
  cis4-- r2 | % 19
  cis4-- r2 | % 20
  d4--\< r2 | % 21
  fis4-- r2 | % 22
  b,4-- r2 | % 23
  gis,4--\! r2 | % 24
  \break
  \mark \default cis2.\mf | % 25
  cis4 cis2 | % 26
  fis2. | % 27
  d4 d2 | % 28
  b,2.\> | % 29
  e2. | % 30
  cis2^\markup { \italic "rit." } cis4 | % 31
  fis2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 96 \mark \default des1--\mp | % 1
  aes,1-- | % 2
  bes,,1-- | % 3
  ges,1-- \breathe | % 4
  des,1-- | % 5
  aes,1-- | % 6
  bes,,1-- | % 7
  ges,1-- \breathe | % 8
  \break
  \mark \default des'4-. r4 aes4-. r4 | % 9
  aes4-. r4 ees4-. r4 | % 10
  bes,4-. r4 f4-. r4 | % 11
  ges4-. r4 des4-. r4 | % 12
  des4-.\< r4 aes,4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  bes,4-. r4 f4-. r4 | % 15
  ges4-.\! r4 des4-. r4 | % 16
  \break
  \mark \default des'4--\mf f4-- aes4-- ees'4-- | % 17
  aes4-- ees4-- ees4-- bes4-- | % 18
  bes,4-- des4-- f4-- c4-- | % 19
  ges4-- des4-- des4-- aes4-- \breathe | % 20
  des4--\< f4-- aes,4-- ees4-- | % 21
  aes4-- ees4-- ees4-- bes4-- | % 22
  bes,4-- des4-- f4-- c4-- | % 23
  ges4--\! des4-- des4-- aes4-- \breathe | % 24
  \break
  \mark \default des'2--\f aes2-- | % 25
  aes2-- ees2-- | % 26
  bes,2-- f2-- | % 27
  ges2-- des2-- \breathe | % 28
  des2--\> aes,2-- | % 29
  ges2-- des2-- | % 30
  aes,2--^\markup { \italic "rit." } ees2-- | % 31
  des2--\!\mp aes,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \minor \tempo "Maestoso" 2 = 50 \mark \default bes,2.\f bes,4 | % 1
  ees4 ees2. | % 2
  ees2. ees4 | % 3
  f,4 f,2. \breathe | % 4
  bes,,4 bes,,2 bes,,4 | % 5
  ees,4 ees,2. | % 6
  f,2. f,4 | % 7
  bes,,1 \breathe | % 8
  \break
  \mark \default bes,2--\mp des2-- | % 9
  f,2-- c,2-- | % 10
  f,2-- c,2-- | % 11
  bes,2-- f,2-- \breathe | % 12
  bes,2--\< f,2-- | % 13
  ees2-- bes,2-- | % 14
  bes,2-- f,2-- | % 15
  f,2--\! c,2-- \breathe | % 16
  \break
  \key ais \minor \tempo "Più mosso" 2 = 54 \mark \default ais,4--\f cis4-- eis4-- bis,4-- | % 17
  gis,4-- dis4-- dis4-- ais,4-- | % 18
  cis4-- eis4-- gis,4-- dis4-- | % 19
  fis4-- cis4-- cis4-- gis4-- | % 20
  dis4--\< fis4-- ais,4-- eis4-- \breathe | % 21
  eis4-- bis,4-- bis,4-- fis4-- | % 22
  ais4-- ais4-- cis'4-- bis4-- | % 23
  eis4--\! bis,4-- bis,4-- fis4-- | % 24
  \break
  \mark \default ais,4-.\ff r4 eis4-. r4 | % 25
  ais,4-. r4 eis4-. r4 | % 26
  eis4-. r4 bis,4-. r4 | % 27
  eis4-. r4 bis,4-. r4 | % 28
  fis4-.\> r4 cis4-. r4 | % 29
  gis4-. r4 dis4-. r4 | % 30
  eis4-.^\markup { \italic "rit." } r4 bis,4-. r4 | % 31
  ais,4-.\!\mp r4 eis4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \major \tempo "Adagio" 4 = 60 \mark \default b,1--\p | % 1
  b,1-- | % 2
  e1-- \breathe | % 3
  e1-- | % 4
  b,1-- | % 5
  b,1-- \breathe | % 6
  fis,1-- | % 7
  b,,1-- | % 8
  \break
  \mark \default b,4-.\mp r4 fis4-. r4 | % 9
  gis,4-. r4 dis4-. r4 | % 10
  cis4-. r4 gis,4-. r4 | % 11
  fis4-. r4 cis4-. r4 | % 12
  b4-.\< r4 fis4-. r4 | % 13
  fis4-. r4 cis4-. r4 | % 14
  b4-. r4 fis4-. r4 | % 15
  fis4-.\! r4 cis4-. r4 | % 16
  \break
  \key ces \major \mark \default ces4--\f ees4-- ges,4-- des4-- | % 17
  ces4-- ges,4-- ges,4-- des4-- | % 18
  ces4-- ees4-- ges,4-- des4-- \breathe | % 19
  ges,4-- des,4-- des,4-- aes,4-- | % 20
  ges,4--\< bes,4-- des,4-- aes,4-- | % 21
  ges,4-- des,4-- des,4-- aes,4-- \breathe | % 22
  fes,4-- aes,4-- ces,4-- ges,4-- | % 23
  ges,4--\! des,4-- des,4-- aes,4-- | % 24
  \break
  \mark \default ces2\mf \breathe ces2 | % 25
  ces1 | % 26
  ges,2 ges,2 \breathe | % 27
  ges,1 | % 28
  aes,4\> aes,4 aes,2 | % 29
  des,4 des,4 des,2 \breathe | % 30
  ges,2.^\markup { \italic "rit." } ges,4 | % 31
  ces,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key e \major \tempo "Moderato" 4 = 58 \mark \default e1~--\p e4 | % 1
  a,1~-- a,4 \breathe | % 2
  cis1~-- cis4 | % 3
  b,1~-- b,4 \breathe | % 4
  e1~-- e4 | % 5
  a1~-- a4 \breathe | % 6
  fis1~-- fis4 | % 7
  b1~-- b4 \breathe | % 8
  \break
  \mark \default e4--\mp gis4-- b,4-- fis4-- fis4-- | % 9
  a,4-- e4-- e4-- b,4-- b,4-- \breathe | % 10
  cis4-- e4-- gis,4-- dis4-- dis4-- | % 11
  b4-- fis4-- fis4-- cis'4-- cis'4-- \breathe | % 12
  e4--\< gis4-- b,4-- fis4-- fis4-- | % 13
  a,4-- e4-- e4-- b,4-- b,4-- \breathe | % 14
  fis4-- a4-- cis4-- gis4-- gis4-- | % 15
  b4--\! fis4-- fis4-- cis'4-- cis'4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default e4--\mf gis4-- b,4-- fis4-- fis4-- | % 17
  a,4-- e4-- e4-- b,4-- b,4-- \breathe | % 18
  cis4-- e4-- gis,4-- dis4-- dis4-- | % 19
  b4-- fis4-- fis4-- cis'4-- cis'4-- \breathe | % 20
  e4--\< gis4-- b,4-- fis4-- fis4-- | % 21
  a,4-- e4-- e4-- b,4-- b,4-- \breathe | % 22
  fis4-- a4-- cis4-- gis4-- gis4-- | % 23
  b4--\! fis4-- fis4-- cis'4-- cis'4-- \breathe | % 24
  \break
  \mark \default e4--\f gis4-- b,4-- fis4-- fis4-- | % 25
  cis4-- e4-- e4-- dis4-- dis4-- \breathe | % 26
  cis4-- e4-- gis,4-- dis4-- dis4-- | % 27
  b,4-- fis4-- fis4-- cis4-- cis4-- \breathe | % 28
  e4--\> gis4-- b,4-- fis4-- fis4-- | % 29
  a4-- e4-- e4-- b4-- b4-- \breathe | % 30
  b,4--^\markup { \italic "rit." } dis4-- fis4-- cis4-- cis4-- | % 31
  e4--\!\mp b,4-- b,4-- fis4-- fis4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Moderato" 4 = 94 \mark \default aes,1--\mp | % 1
  ees,1-- | % 2
  des1-- | % 3
  ees,1-- \breathe | % 4
  aes,1-- | % 5
  ees,1-- | % 6
  des1-- | % 7
  ees1-- \breathe | % 8
  \break
  \mark \default aes,4-. r4 ees,4-. r4 | % 9
  ees,4-. r4 bes,,4-. r4 | % 10
  des4-. r4 aes,4-. r4 | % 11
  ees,4-. r4 bes,,4-. r4 | % 12
  aes,4-.\< r4 ees,4-. r4 | % 13
  ees,4-. r4 bes,,4-. r4 | % 14
  des4-. r4 aes,4-. r4 | % 15
  ees4-.\! r4 bes,4-. r4 | % 16
  \break
  \mark \default aes,4--\mf c4-- ees,4-- bes,4-- | % 17
  ees,4-- bes,,4-- bes,,4-- f,4-- | % 18
  des4-- f,4-- aes,4-- ees4-- | % 19
  ees,4-- bes,,4-- bes,,4-- f,4-- \breathe | % 20
  aes,4--\< c4-- ees,4-- bes,4-- | % 21
  ees,4-- bes,,4-- bes,,4-- f,4-- | % 22
  des4-- f,4-- aes,4-- ees4-- | % 23
  ees4--\! bes,4-- bes,4-- ees4-- \breathe | % 24
  \break
  \mark \default aes2--\f ees2-- | % 25
  ees2-- bes,2-- | % 26
  des'2-- aes2-- | % 27
  ees2-- bes,2-- \breathe | % 28
  aes,2--\> ees2-- | % 29
  des2-- aes,2-- | % 30
  ees2--^\markup { \italic "rit." } bes,2-- | % 31
  aes2--\!\mp ees2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Adagio" 4 = 52 \mark \default ees2.--\pp | % 1
  f2.-- | % 2
  bes,2.-- \breathe | % 3
  ees2.-- | % 4
  ees2.-- | % 5
  f2.-- \breathe | % 6
  bes2.-- | % 7
  ees2.-- | % 8
  \break
  \key bes \major \mark \default bes,4--\p r2 | % 9
  bes,4-- r2 | % 10
  c4-- r2 | % 11
  c4-- r2 | % 12
  bes4--\< r2 | % 13
  bes4-- r2 | % 14
  bes4-- r2 | % 15
  f4--\! r2 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 56 \mark \default ees4-.\mp r4 bes,4-. | % 17
  f4-. r4 c4-. | % 18
  bes,4-. r4 f4-. | % 19
  c4-. r4 g,4-. | % 20
  c4-.\< r4 ees4-. | % 21
  g,4-. r4 d4-. | % 22
  f4-. r4 c4-. | % 23
  bes4-.\! r4 f4-. | % 24
  \break
  \mark \default bes,,2.--\p | % 25
  ees,2.-- | % 26
  bes,2.-- \breathe | % 27
  bes,2.-- | % 28
  c,2.--\> | % 29
  f,2.-- \breathe | % 30
  bes,2.--^\markup { \italic "rit." } | % 31
  ees,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ges \major \tempo "Tempo di valse" 4 = 120 \mark \default ges4--\mp r2 | % 1
  bes,4-- r2 | % 2
  aes,4-- r2 | % 3
  aes,4-- r2 | % 4
  ges4-- r2 | % 5
  des4-- r2 | % 6
  des4-- r2 | % 7
  des4-- r2 | % 8
  \break
  \mark \default ges4--\mf r2 | % 9
  des4-- r2 | % 10
  aes4-- r2 | % 11
  aes,4-- r2 | % 12
  ges4--\< r2 | % 13
  ges4-- r2 | % 14
  aes4-- r2 | % 15
  aes4--\! r2 | % 16
  \break
  \key fis \major \mark \default fis4--\f r2 | % 17
  cis4-- r2 | % 18
  cis4-- r2 | % 19
  cis4-- r2 | % 20
  cis4--\< r2 | % 21
  cis4-- r2 | % 22
  gis,4-- r2 | % 23
  gis,4--\! r2 | % 24
  \break
  \mark \default cis4\mf cis4 cis4 | % 25
  cis4 cis4 cis4 | % 26
  fis4 fis4 fis4 | % 27
  fis4 fis4 fis4 | % 28
  b,4\> b,4 b,4 | % 29
  gis,4 gis,4 gis,4 \breathe | % 30
  cis2^\markup { \italic "rit." } cis4 | % 31
  fis2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Allegretto" 4 = 88 \mark \default ees,4-.\mf r4 bes,,4-. r4 | % 1
  bes,,4-. r4 f,4-. r4 | % 2
  ces,4-. r4 ges,4-. r4 | % 3
  bes,4-. r4 f,4-. r4 | % 4
  ees4-. r4 bes,4-. r4 | % 5
  ces4-. r4 ees4-. r4 | % 6
  bes,4-. r4 f,4-. r4 | % 7
  ees,4-. r4 bes,,4-. r4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 88 \mark \default bes,4--\mp r2 | % 9
  ges,4-- r2 | % 10
  aes,4-- r2 | % 11
  f,4-- r2 | % 12
  ees,4--\< r2 | % 13
  ees,4-- r2 | % 14
  ees,4-- r2 | % 15
  f,4--\! r2 | % 16
  \break
  \time 4/4 \key dis \minor \tempo "Più mosso" 4 = 95 \mark \default dis,4--\mf fis,4-- ais,,4-- eis,4-- | % 17
  cis4-- gis,4-- gis,4-- dis4-- | % 18
  fis,4-- ais,4-- cis,4-- gis,4-- | % 19
  gis,4-- dis,4-- dis,4-- ais,4-- \breathe | % 20
  dis,4--\< fis,4-- ais,,4-- eis,4-- | % 21
  fis,4-- cis,4-- cis,4-- gis,4-- | % 22
  gis,4-- b,4-- dis,4-- ais,4-- | % 23
  ais,4--\! eis,4-- eis,4-- b,4-- \breathe | % 24
  \break
  \mark \default ais,1--\f | % 25
  dis1-- | % 26
  ais,1-- | % 27
  ais,1-- \breathe | % 28
  b,1--\> | % 29
  cis1-- | % 30
  ais,1--^\markup { \italic "rit." } | % 31
  dis,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \major \tempo "Andante" 4 = 76 \mark \default e2.--\p | % 1
  b,2.-- | % 2
  cis2.-- | % 3
  gis,2.-- \breathe | % 4
  a,2.-- | % 5
  e,2.-- | % 6
  a,2.-- | % 7
  b,2.-- \breathe | % 8
  \break
  \mark \default e4--\mp gis,4-- b,4-- | % 9
  b,4-- fis,4-- fis,4-- | % 10
  cis4-- e4-- gis,4-- | % 11
  gis,4-- dis,4-- dis,4-- \breathe | % 12
  a,4--\< cis4-- e,4-- | % 13
  e,4-- b,,4-- b,,4-- | % 14
  a,4-- cis4-- e,4-- | % 15
  b,4--\! fis,4-- fis,4-- \breathe | % 16
  \break
  \mark \default e4--\mf gis,4-- b,4-- | % 17
  b,4-- fis,4-- fis,4-- | % 18
  cis4-- e4-- gis,4-- | % 19
  gis,4-- dis,4-- dis,4-- \breathe | % 20
  a,4--\< cis4-- e,4-- | % 21
  e,4-- b,,4-- b,,4-- | % 22
  a,4-- cis4-- e,4-- | % 23
  b,4--\! fis,4-- fis,4-- \breathe | % 24
  \break
  \mark \default e'4--\f gis4-- b4-- | % 25
  b4-- fis4-- fis4-- | % 26
  cis4-- e4-- gis,4-- | % 27
  gis4-- dis4-- dis4-- \breathe | % 28
  a,4--\> cis4-- e4-- | % 29
  e4-- b,4-- b,4-- | % 30
  b,4--^\markup { \italic "rit." } dis4-- fis4-- | % 31
  e4--\!\mp b,4-- b,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key bes \major \tempo "Moderato" 4 = 72 \mark \default bes,1~--\p bes,4 | % 1
  ees1~-- ees4 | % 2
  c1~-- c4 \breathe | % 3
  f1~-- f4 | % 4
  bes,1~-- bes,4 | % 5
  ees1~-- ees4 \breathe | % 6
  f1~-- f4 | % 7
  bes,1~-- bes,4 | % 8
  \break
  \key d \major \mark \default d4-.\mp r4 a,4-. r4 a,4-. | % 9
  e4-. r4 b,4-. r4 b,4-. | % 10
  a4-. r4 e4-. r4 e4-. | % 11
  d'4-. r4 a4-. r4 a4-. | % 12
  a4-.\< r4 e4-. r4 e4-. | % 13
  b,4-. r4 fis4-. r4 fis4-. | % 14
  g,4-. r4 d4-. r4 d4-. | % 15
  d4-.\! r4 a,4-. r4 a,4-. | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 77 \mark \default bes,4--\f d4-- f4-- c4-- c4-- | % 17
  ees4-- bes,4-- bes,4-- f4-- f4-- | % 18
  f4-- a4-- c4-- g4-- g4-- \breathe | % 19
  bes4-- f4-- f4-- c'4-- c'4-- | % 20
  f4--\< a4-- c4-- g4-- g4-- | % 21
  bes,4-- f4-- f4-- c4-- c4-- \breathe | % 22
  c4-- ees4-- g,4-- d4-- d4-- | % 23
  f4--\! c4-- c4-- g4-- g4-- | % 24
  \break
  \mark \default f2\mf \breathe f4 f4 f4 | % 25
  f4 f4 f2 f4 | % 26
  bes2 bes4 bes4 bes4 \breathe | % 27
  g4 g4 g2 g4 | % 28
  ees2\> ees4 ees4 ees4 | % 29
  c2 \breathe c4 c4 c4 | % 30
  a,1^\markup { \italic "rit." } a,4 | % 31
  bes,1\!\mp \breathe bes,4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \major \tempo "Moderato" 4 = 98 \mark \default b1--\mp | % 1
  fis1-- | % 2
  gis,1-- | % 3
  e1-- \breathe | % 4
  b,1-- | % 5
  fis1-- | % 6
  gis,1-- | % 7
  e1-- \breathe | % 8
  \break
  \mark \default b4-. r4 fis4-. r4 | % 9
  fis4-. r4 cis4-. r4 | % 10
  gis,4-. r4 dis4-. r4 | % 11
  e4-. r4 b,4-. r4 | % 12
  b,4-.\< r4 fis4-. r4 | % 13
  fis4-. r4 cis4-. r4 | % 14
  gis,4-. r4 dis4-. r4 | % 15
  e4-.\! r4 b,4-. r4 | % 16
  \break
  \mark \default b4--\mf dis'4-- fis4-- cis'4-- | % 17
  fis4-- cis4-- cis4-- gis4-- | % 18
  gis,4-- b,4-- dis4-- ais,4-- | % 19
  e4-- b,4-- b,4-- fis4-- \breathe | % 20
  b,4--\< dis4-- fis4-- cis4-- | % 21
  fis4-- cis4-- cis4-- gis4-- | % 22
  gis,4-- b,4-- dis4-- ais,4-- | % 23
  e4--\! b,4-- b,4-- fis4-- \breathe | % 24
  \break
  \mark \default b2--\f fis2-- | % 25
  fis2-- cis2-- | % 26
  gis,2-- dis2-- | % 27
  e2-- b,2-- \breathe | % 28
  b2--\> fis2-- | % 29
  e'2-- b2-- | % 30
  fis2--^\markup { \italic "rit." } cis2-- | % 31
  b2--\!\mp fis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Rock" 4 = 118 \mark \default aes,8->\mf aes,8-. aes,8-. aes,8-. aes,8-> aes,8-. ees,8-. bes,8-. | % 1
  ees,8-> ees,8-. ees,8-. ees8-. ees,8-> bes,,8-. ees,8-. f,8-. | % 2
  ees,8-> ees,8-. ees8-. ees,8-. ees,8-> ees,8-. bes,,8-. f,8-. | % 3
  aes,8-> aes,8-. aes,8-. aes,8-. aes,8-> ees,8-. aes,8-. bes,8-. | % 4
  f,8-> f,8-. f,8-. f,8-. f,8-> f,8-. c,8-. g,8-. \breathe | % 5
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> f,8-. bes,8-. c8-. | % 6
  ees,8-> ees,8-. ees8-. ees,8-. ees,8-> ees,8-. bes,,8-. f,8-. | % 7
  aes,8-> aes,8-. aes,8-. aes,8-. aes,8-> ees,8-. aes,8-. bes,8-. | % 8
  \break
  \key des \major \mark \default des8->\mp des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. | % 9
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. \breathe | % 10
  aes8-> aes8-. aes8-. aes8-. aes8-> aes8-. ees8-. bes8-. | % 11
  des'8-> des'8-. des'8-. des'8-. des'8-> aes8-. des'8-. ees'8-. | % 12
  des'8->\< des'8-. des'8-. des'8-. des'8-> des'8-. aes8-. ees'8-. | % 13
  aes8-> aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. | % 14
  des'8-> des'8-. des'8-. des'8-. des'8-> des'8-. aes8-. ees'8-. \breathe | % 15
  des'8->\! des'8-. des'8-. des'8-. des'8-> aes8-. des'8-. ees'8-. | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 127 \mark \default aes8->\f aes8-. aes8-. aes8-. aes8-> aes8-. ees8-. bes8-. | % 17
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. | % 18
  aes,8-> aes,8-. aes8-. aes,8-. aes,8-> aes,8-. ees8-. bes,8-. | % 19
  des8-> des8-. des8-. des'8-. des8-> aes,8-. des8-. ees8-. \breathe | % 20
  des8->\< des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. | % 21
  aes,8-> aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. | % 22
  bes,8-> bes,8-. bes8-. bes,8-. bes,8-> bes,8-. f8-. c8-. | % 23
  ees8->\! ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. | % 24
  \break
  \mark \default aes,8->\ff aes,8-. aes8-. aes,8-. aes,8-> aes,8-. ees8-. bes,8-. \breathe | % 25
  des8-> des8-. des8-. des'8-. des8-> aes,8-. des8-. ees8-. | % 26
  bes,8-> bes,8-. bes8-. bes,8-. bes,8-> bes,8-. f8-. c8-. | % 27
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. | % 28
  f8->\> f8-. f8-. f8-. f8-> f8-. c8-. g8-. | % 29
  bes,8-> bes,8-. bes,8-. bes8-. bes,8-> f8-. bes,8-. c8-. \breathe | % 30
  ees8->^\markup { \italic "rit." } ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 31
  aes8->\!\mp aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 47" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key cis \minor \tempo "Andante" 4. = 36 \mark \default cis1.--\pp | % 1
  e1.-- \breathe | % 2
  b,1.-- | % 3
  fis,1.-- \breathe | % 4
  cis,1.-- | % 5
  gis,1.-- \breathe | % 6
  gis,1.-- | % 7
  cis,1.-- \breathe | % 8
  \break
  \mark \default a,1.--\p | % 9
  b,1.-- \breathe | % 10
  gis,1.-- | % 11
  cis1.-- \breathe | % 12
  a,1.--\< | % 13
  gis,1.-- \breathe | % 14
  cis1.-- | % 15
  gis,1.--\! \breathe | % 16
  \break
  \mark \default cis'4-.\mp r4 gis4-. r4 gis4-. r4 | % 17
  gis4-. r4 dis4-. r4 dis4-. r4 | % 18
  cis'4-. r4 gis4-. r4 gis4-. r4 | % 19
  b4-. r4 fis4-. r4 fis4-. r4 | % 20
  fis4-.\< r4 cis4-. r4 cis4-. r4 | % 21
  cis4-. r4 gis,4-. r4 gis,4-. r4 | % 22
  fis4-. r4 cis4-. r4 cis4-. r4 | % 23
  gis4-.\! r4 dis4-. r4 dis4-. r4 | % 24
  \break
  \key ees \minor \mark \default bes,1.--\p | % 25
  aes,1.-- \breathe | % 26
  ees,1.-- | % 27
  bes,1.-- \breathe | % 28
  ces1.--\> | % 29
  des1.-- \breathe | % 30
  bes,1.--^\markup { \italic "rit." } | % 31
  ees,1.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Adagio" 4 = 62 \mark \default des1--\p | % 1
  bes,1-- | % 2
  ges,1-- \breathe | % 3
  aes,1-- | % 4
  des1-- | % 5
  bes,1-- \breathe | % 6
  ges,1-- | % 7
  aes,1-- | % 8
  \break
  \mark \default des'4-.\mp r4 aes4-. r4 | % 9
  bes4-. r4 f4-. r4 | % 10
  ges4-. r4 des4-. r4 | % 11
  aes,4-. r4 ees4-. r4 | % 12
  des4-.\< r4 aes,4-. r4 | % 13
  bes,4-. r4 f4-. r4 | % 14
  bes,4-. r4 des4-. r4 | % 15
  aes,4-.\! r4 ees4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default des'4--\mf f4-- aes4-- ees'4-- | % 17
  bes4-- f4-- f4-- c'4-- | % 18
  ges4-- bes4-- des4-- aes4-- \breathe | % 19
  aes,4-- ees4-- ees4-- bes,4-- | % 20
  des4--\< f4-- aes,4-- ees4-- | % 21
  bes,4-- f4-- f4-- c4-- \breathe | % 22
  bes,4-- bes,4-- des4-- c4-- | % 23
  aes,4--\! ees4-- ees4-- bes,4-- | % 24
  \break
  \mark \default des2--\f \breathe aes,2-- | % 25
  bes,2-- f2-- | % 26
  ges2-- des2-- \breathe | % 27
  aes2-- ees2-- | % 28
  des2--\> aes,2-- | % 29
  bes2-- \breathe f2-- | % 30
  aes2--^\markup { \italic "rit." } ees2-- | % 31
  des'2--\!\mp aes2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key gis \minor \tempo "Allegro" 4 = 100 \mark \default gis,1--\mp | % 1
  cis1-- | % 2
  fis1-- | % 3
  dis1-- \breathe | % 4
  gis,1-- | % 5
  cis1-- | % 6
  fis1-- | % 7
  dis1-- \breathe | % 8
  \break
  \mark \default gis,4-. r4 dis4-. r4 | % 9
  cis4-. r4 gis,4-. r4 | % 10
  fis4-. r4 cis4-. r4 | % 11
  dis4-. r4 ais,4-. r4 | % 12
  gis,4-.\< r4 dis4-. r4 | % 13
  cis4-. r4 gis,4-. r4 | % 14
  fis4-. r4 cis4-. r4 | % 15
  dis4-.\! r4 ais,4-. r4 | % 16
  \break
  \mark \default gis,4--\mf b,4-- dis4-- ais,4-- | % 17
  cis4-- gis,4-- gis,4-- dis4-- | % 18
  fis4-- ais4-- cis4-- gis4-- | % 19
  dis4-- ais,4-- ais,4-- e4-- \breathe | % 20
  gis,4--\< b,4-- dis4-- ais,4-- | % 21
  cis4-- gis,4-- gis,4-- dis4-- | % 22
  fis4-- ais4-- cis4-- gis4-- | % 23
  dis4--\! ais,4-- ais,4-- e4-- \breathe | % 24
  \break
  \mark \default gis,2--\f dis2-- | % 25
  cis2-- gis,2-- | % 26
  fis2-- cis2-- | % 27
  dis2-- ais,2-- \breathe | % 28
  gis2--\> dis2-- | % 29
  cis'2-- gis2-- | % 30
  dis2--^\markup { \italic "rit." } ais,2-- | % 31
  gis2--\!\mp dis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key fis \minor \tempo "Allegretto" 4. = 66 \mark \default fis4.--\mf cis4.-- | % 1
  cis'4.-- gis4.-- | % 2
  fis4.-- cis4.-- | % 3
  cis4.-- gis,4.-- | % 4
  fis4.-- cis4.-- \breathe | % 5
  cis4.-- gis,4.-- | % 6
  cis4.-- gis,4.-- | % 7
  fis4.-- cis4.-- | % 8
  \break
  \key a \major \mark \default a,4.\mp a,4. | % 9
  b,4. b,4. \breathe | % 10
  e4. e4. | % 11
  a,4. a,4. | % 12
  fis4.\< fis4. | % 13
  e4. e4. | % 14
  a4. a4. \breathe | % 15
  a2.\! | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4. = 71 \mark \default fis,4.--\f cis,4.-- | % 17
  cis4.-- gis,4.-- | % 18
  fis,4.-- cis,4.-- | % 19
  b,4.-- fis,4.-- | % 20
  b,4.--\< fis,4.-- \breathe | % 21
  fis,4.-- cis,4.-- | % 22
  b,4.-- fis,4.-- | % 23
  cis4.--\! gis,4.-- | % 24
  \break
  \mark \default cis4.--\mf gis,4.-- | % 25
  fis4.-- cis4.-- | % 26
  d4.-- a,4.-- \breathe | % 27
  cis'4.-- gis4.-- | % 28
  d'4.--\> a4.-- | % 29
  e4.-- b,4.-- | % 30
  cis4.--^\markup { \italic "rit." } gis,4.-- | % 31
  fis4.--\!\mp cis4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Andante" 4 = 58 \mark \default ges1--\p | % 1
  ees1-- | % 2
  des1-- \breathe | % 3
  des1-- | % 4
  ges1-- | % 5
  ees1-- \breathe | % 6
  des1-- | % 7
  ges1-- | % 8
  \break
  \mark \default ces4-.\mp r4 ges4-. r4 | % 9
  aes4-. r4 ees4-. r4 | % 10
  des4-. r4 aes,4-. r4 | % 11
  ges4-. r4 des4-. r4 | % 12
  aes4-.\< r4 ees4-. r4 | % 13
  des4-. r4 aes,4-. r4 | % 14
  ees4-. r4 bes,4-. r4 | % 15
  des'4-.\! r4 aes4-. r4 | % 16
  \break
  \key fis \major \mark \default fis4--\f ais4-- cis4-- gis4-- | % 17
  dis4-- ais,4-- ais,4-- eis4-- | % 18
  cis4-- cis4-- eis4-- dis4-- \breathe | % 19
  cis4-- gis,4-- gis,4-- dis4-- | % 20
  fis4--\< ais4-- cis4-- gis4-- | % 21
  ais,4-- eis4-- eis4-- b,4-- \breathe | % 22
  gis4-- b4-- dis4-- ais4-- | % 23
  cis'4--\! gis4-- gis4-- dis'4-- | % 24
  \break
  \mark \default cis2.\mf \breathe cis4 | % 25
  cis1 | % 26
  fis2. fis4 \breathe | % 27
  dis1 | % 28
  b,2.\> b,4 | % 29
  gis,2. \breathe gis,4 | % 30
  cis2.^\markup { \italic "rit." } cis4 | % 31
  fis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short. The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \major \tempo "Bossa nova" 4 = 116 \mark \default b,,4.--\mf fis,8-. b,,4.-- cis,8-. | % 1
  fis,4.-- cis,8-. fis,4-- gis,4-- | % 2
  fis,4.-- cis,8-. fis,4.-- gis,8-. | % 3
  fis,4.-- cis,8-. fis,4-- gis,4-- | % 4
  b,,4.-- fis,8-. b,,4.-- cis,8-. \breathe | % 5
  fis,4.-- cis,8-. fis,4-- gis,4-- | % 6
  fis,4.-- cis,8-. fis,4.-- gis,8-. | % 7
  b,,4.-- fis,8-. b,4-- cis,4-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 116 \mark \default fis4--\mp r2 | % 9
  fis4-- r2 | % 10
  cis4-- r2 | % 11
  cis4-- r2 | % 12
  b,4--\< r2 | % 13
  b,4-- r2 | % 14
  b,4-- r2 | % 15
  cis4--\! r2 | % 16
  \break
  \time 4/4 \key ces \major \tempo "Più mosso" 4 = 125 \mark \default ces4.--\mf ges8-. ces4.-- des8-. | % 17
  ges4.-- des8-. ges4-- aes4-- | % 18
  ges4.-- des8-. ges4.-- aes8-. | % 19
  ges4.-- des8-. ges4-- aes4-- | % 20
  aes4.--\< ees8-. aes4.-- bes8-. \breathe | % 21
  ces'4.-- ges8-. ces'4-- des'4-- | % 22
  des4.-- aes,8-. des4.-- ees8-. | % 23
  ges4.--\! des8-. ges4-- aes4-- | % 24
  \break
  \mark \default ces4.--\f ges8-. ces4.-- des8-. | % 25
  aes4.-- ees8-. aes4-- bes4-- \breathe | % 26
  des4.-- aes,8-. des4.-- ees8-. | % 27
  ges4.-- des8-. ges4-- aes4-- | % 28
  aes4.--\> ees8-. aes4.-- bes8-. | % 29
  des4.-- aes,8-. des'4-- ees4-- | % 30
  ges4.--^\markup { \italic "rit." } des8-. ges4.-- aes8-. \breathe | % 31
  ces4.--\!\mp ges8-. ces'4-- des4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key fis \minor \tempo "Moderato" 4 = 72 \mark \default fis,1~--\p fis,4 | % 1
  b,1~-- b,4 | % 2
  gis,1~-- gis,4 \breathe | % 3
  a,1~-- a,4 | % 4
  d1~-- d4 | % 5
  b,1~-- b,4 \breathe | % 6
  cis1~-- cis4 | % 7
  cis1~-- cis4 | % 8
  \break
  \mark \default fis4--\mp a4-- cis4-- gis4-- gis4-- \breathe | % 9
  b,4-- fis4-- fis4-- cis4-- cis4-- | % 10
  e4-- gis4-- b,4-- fis4-- fis4-- | % 11
  a4-- e4-- e4-- b4-- b4-- \breathe | % 12
  d'4--\< fis4-- a4-- e'4-- e'4-- | % 13
  b4-- fis4-- fis4-- cis'4-- cis'4-- | % 14
  cis4-- eis4-- gis,4-- d4-- d4-- \breathe | % 15
  cis4--\! gis,4-- gis,4-- d4-- d4-- | % 16
  \break
  \mark \default fis4--\mf a4-- cis4-- gis4-- gis4-- | % 17
  b,4-- fis4-- fis4-- cis4-- cis4-- \breathe | % 18
  e4-- gis4-- b,4-- fis4-- fis4-- | % 19
  a4-- e4-- e4-- b4-- b4-- | % 20
  d'4--\< fis4-- a4-- e'4-- e'4-- \breathe | % 21
  b4-- fis4-- fis4-- cis'4-- cis'4-- | % 22
  cis4-- eis4-- gis,4-- d4-- d4-- | % 23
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
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Lento" 4 = 50 \mark \default cis1--\pp | % 1
  gis,1-- \breathe | % 2
  gis,1-- | % 3
  ais,1-- \breathe | % 4
  ais,1-- | % 5
  eis,1-- \breathe | % 6
  gis,1-- | % 7
  cis,1-- \breathe | % 8
  \break
  \mark \default ais,1--\p | % 9
  fis1-- \breathe | % 10
  dis1-- | % 11
  gis,1-- \breathe | % 12
  cis1--\< | % 13
  fis1-- \breathe | % 14
  dis1-- | % 15
  gis1--\! \breathe | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 54 \mark \default des4-.\mp r4 aes,4-. r4 | % 17
  aes,4-. r4 ees,4-. r4 | % 18
  des4-. r4 aes,4-. r4 | % 19
  f,4-. r4 c,4-. r4 | % 20
  f,4-.\< r4 c,4-. r4 | % 21
  ees,4-. r4 bes,,4-. r4 | % 22
  ees,4-. r4 bes,,4-. r4 | % 23
  aes,4-.\! r4 ees,4-. r4 | % 24
  \break
  \mark \default des1--\p | % 25
  bes,1-- | % 26
  ees1-- \breathe | % 27
  aes,1-- | % 28
  bes,1--\> | % 29
  ees1-- \breathe | % 30
  aes1--^\markup { \italic "rit." } | % 31
  des1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegro" 4 = 82 \mark \default ais,1--\mp | % 1
  gis,1-- | % 2
  fis,1-- | % 3
  eis,1-- \breathe | % 4
  ais,1-- | % 5
  bis,1-- | % 6
  fis,1-- | % 7
  eis,1-- \breathe | % 8
  \break
  \mark \default ais,4-. r4 eis,4-. r4 | % 9
  gis,4-. r4 dis,4-. r4 | % 10
  fis,4-. r4 cis,4-. r4 | % 11
  eis,4-. r4 bis,,4-. r4 | % 12
  ais,4-.\< r4 eis,4-. r4 | % 13
  bis,4-. r4 dis4-. r4 | % 14
  fis,4-. r4 cis,4-. r4 | % 15
  eis,4-.\! r4 bis,,4-. r4 | % 16
  \break
  \mark \default ais,4--\mf cis4-- eis,4-- bis,4-- | % 17
  gis,4-- dis,4-- dis,4-- ais,4-- | % 18
  fis,4-- ais,4-- cis,4-- gis,4-- | % 19
  eis,4-- bis,,4-- bis,,4-- fis,4-- \breathe | % 20
  ais,4--\< cis4-- eis,4-- bis,4-- | % 21
  bis,4-- dis4-- dis4-- cis4-- | % 22
  fis,4-- ais,4-- cis,4-- gis,4-- | % 23
  eis,4--\! bis,,4-- bis,,4-- fis,4-- \breathe | % 24
  \break
  \mark \default ais2--\f eis2-- | % 25
  gis2-- dis2-- | % 26
  fis2-- cis2-- | % 27
  eis2-- \breathe bis,2-- | % 28
  ais,2--\> eis2-- | % 29
  dis2-- ais,2-- | % 30
  eis2--^\markup { \italic "rit." } bis,2-- \breathe | % 31
  ais2--\!\mp eis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Vivace" 4 = 98 \mark \default gis2--\mf dis2-- dis4-- | % 1
  e2-- b,2-- b,4-- | % 2
  cis2-- gis,2-- gis,4-- \breathe | % 3
  dis2-- ais,2-- ais,4-- | % 4
  gis2-- dis2-- dis4-- | % 5
  e2-- b,2-- b,4-- \breathe | % 6
  dis2-- ais,2-- ais,4-- | % 7
  gis2-- dis2-- dis4-- | % 8
  \break
  \mark \default e'4-.\mp r4 b4-. r4 b4-. | % 9
  b4-. r4 fis4-. r4 fis4-. | % 10
  fis4-. r4 cis4-. r4 cis4-. | % 11
  cis4-. r4 gis,4-. r4 gis,4-. | % 12
  gis,4-.\< r4 dis4-. r4 dis4-. | % 13
  dis4-. r4 ais,4-. r4 ais,4-. | % 14
  gis4-. r4 dis4-. r4 dis4-. | % 15
  dis4-.\! r4 ais,4-. r4 ais,4-. | % 16
  \break
  \key aes \minor \tempo "Più mosso" 4 = 105 \mark \default aes2--\mf ees2-- ees4-- | % 17
  fes2-- ces2-- ces4-- | % 18
  ees2-- bes,2-- bes,4-- \breathe | % 19
  aes,2-- ees2-- ees4-- | % 20
  des2--\< aes,2-- aes,4-- | % 21
  ees2-- bes,2-- bes,4-- | % 22
  fes2-- \breathe ces2-- ces4-- | % 23
  ees'2--\! bes2-- bes4-- | % 24
  \break
  \mark \default ees4--\f g4-- bes,4-- fes4-- fes4-- | % 25
  ees4-- bes,4-- bes,4-- fes4-- fes4-- \breathe | % 26
  aes4-- ces'4-- ees4-- bes4-- bes4-- | % 27
  fes4-- ces4-- ces4-- ges4-- ges4-- | % 28
  des4--\> fes4-- aes,4-- ees4-- ees4-- | % 29
  ges4-- des4-- des4-- aes4-- aes4-- \breathe | % 30
  ees4--^\markup { \italic "rit." } g4-- bes,4-- fes4-- fes4-- | % 31
  aes4--\!\mp ees4-- ees4-- bes4-- bes4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key fis \major \tempo "Jig tempo" 4. = 76 \mark \default fis4.--\mf cis4.-- | % 1
  cis4.-- gis,4.-- | % 2
  fis4.-- cis4.-- | % 3
  cis4.-- gis,4.-- | % 4
  dis4.-- ais,4.-- | % 5
  ais,4.-- eis4.-- \breathe | % 6
  cis4.-- gis,4.-- | % 7
  fis4.-- cis4.-- | % 8
  \break
  \mark \default ais,4.\mp ais,4. | % 9
  b,2. | % 10
  gis,4. gis,4. | % 11
  cis2. \breathe | % 12
  dis4.\< dis4. | % 13
  cis4. cis4. | % 14
  fis4. fis4. | % 15
  cis2.\! | % 16
  \break
  \key ges \major \mark \default ees4.--\f bes,4.-- | % 17
  des4.-- aes,4.-- \breathe | % 18
  ges4.-- des4.-- | % 19
  bes,4.-- f4.-- | % 20
  aes4.--\< ees4.-- | % 21
  ces4.-- ges4.-- | % 22
  aes4.-- ees4.-- | % 23
  des'4.--\! aes4.-- \breathe | % 24
  \break
  \mark \default des'4.--\mf aes4.-- | % 25
  des'4.-- aes4.-- | % 26
  ees'4.-- bes4.-- | % 27
  des'4.-- aes4.-- | % 28
  ees4.--\> bes,4.-- | % 29
  aes,4.-- ees4.-- \breathe | % 30
  des4.--^\markup { \italic "rit." } aes,4.-- | % 31
  ges4.--\!\mp des4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \minor \tempo "Andante" 4 = 62 \mark \default ees2.--\p | % 1
  des2.-- | % 2
  ces2.-- | % 3
  bes,2.-- \breathe | % 4
  ees2.-- | % 5
  aes,2.-- | % 6
  ces2.-- | % 7
  bes2.-- \breathe | % 8
  \break
  \mark \default ees4--\mp ges4-- bes,4-- | % 9
  des'4-- aes4-- aes4-- | % 10
  ces'4-- ees'4-- ges4-- | % 11
  bes4-- f4-- f4-- \breathe | % 12
  ees4--\< ges4-- bes,4-- | % 13
  aes,4-- ees4-- ees4-- | % 14
  ces4-- ees4-- ges4-- | % 15
  bes4--\! f4-- f4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default ees4--\mf ges4-- bes,4-- | % 17
  des'4-- aes4-- aes4-- | % 18
  ces'4-- ees'4-- ges4-- | % 19
  bes4-- f4-- f4-- \breathe | % 20
  ees4--\< ges4-- bes,4-- | % 21
  aes,4-- ees4-- ees4-- | % 22
  ces4-- ees4-- ges4-- | % 23
  bes4--\! f4-- f4-- \breathe | % 24
  \break
  \mark \default ees4--\f ges4-- bes,4-- | % 25
  des4-- aes,4-- aes,4-- | % 26
  ces4-- ees4-- ges4-- | % 27
  bes4-- f4-- f4-- \breathe | % 28
  ees4--\> ges4-- bes,4-- | % 29
  aes4-- ees4-- ees4-- | % 30
  bes4--^\markup { \italic "rit." } d'4-- f4-- | % 31
  ees4--\!\mp bes,4-- bes,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 80 \mark \default des1--\mp | % 1
  aes,1-- | % 2
  bes,,1-- \breathe | % 3
  bes,,1-- | % 4
  des,1-- | % 5
  aes,1-- \breathe | % 6
  bes,1-- | % 7
  ges,1-- | % 8
  \break
  \mark \default des'4-. r4 aes4-. r4 | % 9
  aes4-. r4 ees4-. r4 | % 10
  bes,4-. r4 f4-. r4 | % 11
  bes,4-. r4 des4-. r4 | % 12
  des4-.\< r4 aes,4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  bes4-. r4 f4-. r4 | % 15
  ges4-.\! r4 des4-. r4 | % 16
  \break
  \mark \default des'4--\mf f4-- aes4-- ees'4-- | % 17
  aes4-- ees4-- ees4-- bes4-- | % 18
  bes,4-- des4-- f4-- c4-- \breathe | % 19
  bes,4-- des4-- des4-- c4-- | % 20
  des4--\< f4-- aes,4-- ees4-- | % 21
  aes4-- ees4-- ees4-- bes4-- \breathe | % 22
  bes4-- des'4-- f4-- c'4-- | % 23
  ges4--\! des4-- des4-- aes4-- | % 24
  \break
  \mark \default des'2--\f aes2-- \breathe | % 25
  aes2-- ees2-- | % 26
  bes,2-- f2-- | % 27
  ges2-- des2-- \breathe | % 28
  des2--\> aes,2-- | % 29
  ges2-- des2-- | % 30
  aes2--^\markup { \italic "rit." } ees2-- \breathe | % 31
  des'2--\!\mp aes2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \minor \tempo "Allegretto" 4 = 88 \mark \default aes4-.\mf r4 ees4-. r4 | % 1
  ces'4-. r4 ges4-. r4 | % 2
  des4-. r4 aes,4-. r4 | % 3
  ges4-. r4 des4-. r4 | % 4
  ees4-. r4 bes,4-. r4 | % 5
  aes4-. r4 ees4-. r4 | % 6
  ees4-. r4 bes,4-. r4 | % 7
  aes4-. r4 ees4-. r4 | % 8
  \break
  \mark \default aes2--\mp ees2-- | % 9
  ces2-- ges2-- | % 10
  des2-- aes,2-- | % 11
  des2-- \breathe aes,2-- | % 12
  aes,2--\< ees2-- | % 13
  des2-- aes,2-- | % 14
  aes,2-- ees2-- \breathe | % 15
  ees2--\! bes,2-- | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4 = 95 \mark \default dis,4--\mf fisis,4-- ais,,4-- e,4-- | % 17
  gis,4-- dis,4-- dis,4-- ais,4-- | % 18
  dis,4-- fisis,4-- ais,,4-- e,4-- \breathe | % 19
  dis,4-- ais,,4-- ais,,4-- e,4-- | % 20
  gis,4--\< b,4-- dis,4-- ais,4-- | % 21
  e4-- b,4-- b,4-- e4-- | % 22
  cis4-- e4-- gis,4-- dis4-- \breathe | % 23
  dis4--\! ais,4-- ais,4-- e4-- | % 24
  \break
  \mark \default dis1--\f | % 25
  dis1-- | % 26
  gis,1-- \breathe | % 27
  b,1-- | % 28
  e,1--\> | % 29
  fis,1-- | % 30
  dis,1--^\markup { \italic "rit." } \breathe | % 31
  gis,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key dis \minor \tempo "Adagio" 4 = 56 \mark \default dis2.--\pp | % 1
  ais,2.-- | % 2
  dis2.-- \breathe | % 3
  ais,2.-- | % 4
  dis2.-- | % 5
  dis2.-- \breathe | % 6
  ais,2.-- | % 7
  dis,2.-- | % 8
  \break
  \mark \default b,4--\p r2 | % 9
  ais,4-- r2 | % 10
  ais,4-- r2 | % 11
  eis4-- r2 | % 12
  dis4--\< r2 | % 13
  eis4-- r2 | % 14
  dis4-- r2 | % 15
  eis4--\! r2 | % 16
  \break
  \key ees \minor \mark \default ees4-.\mp r4 bes,4-. | % 17
  bes,4-. r4 f4-. | % 18
  ees4-. r4 bes,4-. | % 19
  des4-. r4 aes,4-. | % 20
  ges4-.\< r4 des4-. | % 21
  bes,4-. r4 f4-. | % 22
  ces4-. r4 ges4-. | % 23
  bes4-.\! r4 f4-. | % 24
  \break
  \mark \default bes,2.--\p | % 25
  bes,2.-- | % 26
  ees2.-- \breathe | % 27
  bes,2.-- | % 28
  ces,2.--\> | % 29
  des,2.-- \breathe | % 30
  bes,2.--^\markup { \italic "rit." } | % 31
  ees,2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ais \minor \tempo "Tempo di marcia" 4 = 102 \mark \default ais4-.\mf r4 eis4-. r4 | % 1
  eis4-. r4 bis,4-. r4 | % 2
  fis4-. r4 cis4-. r4 | % 3
  dis4-. r4 ais,4-. r4 | % 4
  ais4-. r4 eis4-. r4 | % 5
  eis4-. r4 bis,4-. r4 | % 6
  eis4-. r4 bis,4-. r4 | % 7
  ais,4-. r4 eis4-. r4 | % 8
  \break
  \time 3/4 \key ees \minor \tempo "Tempo" 4 = 102 \mark \default bes,4--\f r2 | % 9
  bes,4-- r2 | % 10
  aes4-- r2 | % 11
  f4-- r2 | % 12
  ees4--\< r2 | % 13
  ges4-- r2 | % 14
  aes,4-- r2 | % 15
  bes,4--\! r2 | % 16
  \break
  \time 4/4 \key bes \minor \tempo "Più mosso" 4 = 110 \mark \default bes4-. r4 f4-. r4 | % 17
  des4-. r4 aes,4-. r4 | % 18
  aes4-. r4 ees4-. r4 | % 19
  f4-. r4 c4-. r4 | % 20
  f4-.\< r4 c4-. r4 | % 21
  f4-. r4 c4-. r4 | % 22
  ges4-. r4 des4-. r4 | % 23
  f4-.\! r4 c4-. r4 | % 24
  \break
  \mark \default f4-.\ff r4 c4-. r4 | % 25
  ees4-. r4 bes,4-. r4 | % 26
  bes,4-. r4 f4-. r4 | % 27
  f4-. r4 c4-. r4 | % 28
  ges4-.\> r4 des4-. r4 | % 29
  aes4-. r4 ees4-. r4 | % 30
  f4-.^\markup { \italic "rit." } r4 c4-. r4 | % 31
  bes,4-.\!\mp r4 f4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Adagio" 4 = 60 \mark \default cis1--\p | % 1
  ais,1-- | % 2
  fis,1-- \breathe | % 3
  gis,1-- | % 4
  cis1-- | % 5
  ais,1-- \breathe | % 6
  fis,1-- | % 7
  gis,1-- | % 8
  \break
  \mark \default cis4-.\mp r4 gis,4-. r4 | % 9
  ais4-. r4 eis4-. r4 | % 10
  fis4-. r4 cis4-. r4 | % 11
  gis4-. r4 dis4-. r4 | % 12
  cis'4-.\< r4 gis4-. r4 | % 13
  ais4-. r4 eis4-. r4 | % 14
  fis4-. r4 cis4-. r4 | % 15
  gis4-.\! r4 dis4-. r4 | % 16
  \break
  \mark \default cis4--\mf eis4-- gis,4-- dis4-- | % 17
  ais4-- eis4-- eis4-- bis4-- | % 18
  fis4-- ais4-- cis4-- gis4-- \breathe | % 19
  gis4-- dis4-- dis4-- ais4-- | % 20
  cis'4--\< eis4-- gis4-- dis'4-- | % 21
  ais4-- eis4-- eis4-- bis4-- \breathe | % 22
  fis4-- ais4-- cis4-- gis4-- | % 23
  gis4--\! dis4-- dis4-- ais4-- | % 24
  \break
  \mark \default cis2--\f gis,2-- \breathe | % 25
  ais,2-- eis,2-- | % 26
  fis2-- cis2-- | % 27
  gis2-- dis2-- \breathe | % 28
  cis'2--\> gis2-- | % 29
  ais2-- eis2-- | % 30
  gis2--^\markup { \italic "rit." } dis2-- \breathe | % 31
  cis2--\!\mp gis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ges \major \tempo "Allegro" 4. = 64 \mark \default ges,4.--\mf des4.-- | % 1
  ges,4.-- des4.-- | % 2
  aes,4.-- ees4.-- | % 3
  des4.-- aes,4.-- | % 4
  ges4.-- des4.-- | % 5
  des4.-- aes,4.-- \breathe | % 6
  des4.-- aes,4.-- | % 7
  ges4.-- des4.-- | % 8
  \break
  \key bes \major \mark \default bes,,4.\mp bes,,4. | % 9
  c,4. c,4. | % 10
  f,4. f,4. | % 11
  f,4. f,4. \breathe | % 12
  bes,4.\< bes,4. | % 13
  ees4. ees4. | % 14
  bes,4. bes,4. | % 15
  bes,2.\! | % 16
  \break
  \key fis \major \tempo "Più mosso" 4. = 69 \mark \default fis4.--\f cis4.-- | % 17
  fis4.-- cis4.-- \breathe | % 18
  cis4.-- gis,4.-- | % 19
  cis4.-- gis,4.-- | % 20
  dis4.--\< ais,4.-- | % 21
  b,4.-- fis,4.-- | % 22
  gis4.-- dis4.-- | % 23
  cis'4.--\! gis4.-- | % 24
  \break
  \mark \default cis4.--\mf gis,4.-- \breathe | % 25
  cis4.-- gis,4.-- | % 26
  fis4.-- cis4.-- | % 27
  cis'4.-- gis4.-- | % 28
  dis4.--\> ais,4.-- | % 29
  gis,4.-- dis4.-- | % 30
  cis4.--^\markup { \italic "rit." } gis,4.-- | % 31
  fis4.--\!\mp cis4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key aes \minor \tempo "Allegretto" 4 = 98 \mark \default aes,1--\mp | % 1
  ges,1-- | % 2
  fes1-- | % 3
  ees1-- | % 4
  aes,1-- \breathe | % 5
  ges1-- | % 6
  fes'1-- | % 7
  ees'1-- | % 8
  \break
  \mark \default aes,4-. r4 ees4-. r4 | % 9
  ges,4-. r4 des4-. r4 | % 10
  fes4-. r4 ces4-. r4 | % 11
  ees4-. r4 bes,4-. r4 | % 12
  aes,4-.\< r4 ees4-. r4 | % 13
  ges4-. r4 des4-. r4 | % 14
  fes'4-. r4 ces'4-. r4 | % 15
  ees'4-.\! r4 bes4-. r4 | % 16
  \break
  \mark \default aes,4--\mf ces4-- ees4-- bes,4-- | % 17
  ges,4-- des4-- des4-- aes,4-- | % 18
  fes4-- aes4-- ces4-- ges4-- | % 19
  ees4-- bes,4-- bes,4-- fes4-- | % 20
  aes,4--\< ces4-- ees4-- bes,4-- \breathe | % 21
  ges4-- des4-- des4-- aes4-- | % 22
  fes'4-- aes4-- ces'4-- fes'4-- | % 23
  ees'4--\! bes4-- bes4-- fes'4-- | % 24
  \break
  \mark \default aes,2--\f ees2-- | % 25
  ges,2-- \breathe des2-- | % 26
  fes2-- ces2-- | % 27
  ees2-- bes,2-- | % 28
  aes2--\> ees2-- | % 29
  des'2-- aes2-- \breathe | % 30
  ees2--^\markup { \italic "rit." } bes,2-- | % 31
  aes2--\!\mp ees2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Keep the accompaniment short and soft so the tune floats on top.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key des \major \tempo "Waltz" 4 = 134 \mark \default des4--\mp r2 | % 1
  f4-- r2 | % 2
  ees4-- r2 | % 3
  ees4-- r2 | % 4
  des4-- r2 | % 5
  aes,4-- r2 | % 6
  aes4-- r2 | % 7
  aes,4-- r2 | % 8
  \break
  \key ges \major \mark \default ges4--\mf r2 | % 9
  f,4-- r2 | % 10
  ces4-- r2 | % 11
  ges,4-- r2 | % 12
  ges,4--\< r2 | % 13
  ges,4-- r2 | % 14
  ces4-- r2 | % 15
  des4--\! r2 | % 16
  \break
  \key cis \major \tempo "Più mosso" 4 = 144 \mark \default cis4--\f r2 | % 17
  gis,4-- r2 | % 18
  gis,4-- r2 | % 19
  gis,4-- r2 | % 20
  ais,4--\< r2 | % 21
  cis,4-- r2 | % 22
  dis,4-- r2 | % 23
  dis,4--\! r2 | % 24
  \break
  \mark \default gis,2\mf gis,4 | % 25
  gis,4 gis,4 gis,4 | % 26
  cis,2 cis,4 | % 27
  cis,4 cis,4 cis,4 | % 28
  fis,2\> fis,4 | % 29
  dis,2 dis,4 | % 30
  gis,2^\markup { \italic "rit." } gis,4 | % 31
  cis,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key fis \major \tempo "Andante" 4 = 84 \mark \default fis,4-.\mf r4 | % 1
  gis,4-. r4 | % 2
  cis4-. r4 | % 3
  cis4-. r4 | % 4
  fis,4-. r4 | % 5
  gis,4-. r4 | % 6
  cis4-. r4 | % 7
  fis4-. r4 | % 8
  \break
  \mark \default fis,2--\mp | % 9
  fis,2-- | % 10
  gis,2-- | % 11
  cis2-- | % 12
  fis2--\< | % 13
  cis2-- | % 14
  fis2-- | % 15
  cis2--\! \breathe | % 16
  \break
  \key ges \major \mark \default ges,4--\mf bes,4-- | % 17
  ces4-- ges,4-- | % 18
  ges,4-- bes,4-- | % 19
  ees4-- bes,4-- | % 20
  des4--\< f4-- | % 21
  ges4-- des4-- | % 22
  aes,4-- ces4-- | % 23
  des4--\! aes,4-- \breathe | % 24
  \break
  \mark \default des2--\f | % 25
  des2-- | % 26
  ges2-- | % 27
  ees2-- | % 28
  ces2--\> | % 29
  aes,2-- | % 30
  des2--^\markup { \italic "rit." } | % 31
  ges2--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Moderato" 4 = 64 \mark \default gis,1~--\p gis,4 | % 1
  cis1~-- cis4 | % 2
  ais,1~-- ais,4 \breathe | % 3
  b,1~-- b,4 | % 4
  e1~-- e4 | % 5
  cis1~-- cis4 \breathe | % 6
  dis1~-- dis4 | % 7
  dis1~-- dis4 | % 8
  \break
  \mark \default gis,4--\mp b,4-- dis4-- ais,4-- ais,4-- \breathe | % 9
  cis4-- gis,4-- gis,4-- dis4-- dis4-- | % 10
  fis4-- ais4-- cis4-- gis4-- gis4-- | % 11
  b4-- fis4-- fis4-- cis'4-- cis'4-- \breathe | % 12
  e'4--\< gis4-- b4-- e'4-- e'4-- | % 13
  cis'4-- gis4-- gis4-- dis'4-- dis'4-- | % 14
  dis4-- fisis4-- ais,4-- e4-- e4-- \breathe | % 15
  dis4--\! ais,4-- ais,4-- e4-- e4-- | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default gis,4--\mf b,4-- dis4-- ais,4-- ais,4-- | % 17
  cis4-- gis,4-- gis,4-- dis4-- dis4-- \breathe | % 18
  fis4-- ais4-- cis4-- gis4-- gis4-- | % 19
  b4-- fis4-- fis4-- cis'4-- cis'4-- | % 20
  e'4--\< gis4-- b4-- e'4-- e'4-- \breathe | % 21
  cis'4-- gis4-- gis4-- dis'4-- dis'4-- | % 22
  dis4-- fisis4-- ais,4-- e4-- e4-- | % 23
  dis4--\! ais,4-- ais,4-- e4-- e4-- \breathe | % 24
  \break
  \mark \default gis,4--\f b,4-- dis4-- ais,4-- ais,4-- | % 25
  cis4-- gis,4-- gis,4-- dis4-- dis4-- | % 26
  fis4-- ais4-- cis4-- gis4-- gis4-- \breathe | % 27
  b,4-- fis,4-- fis,4-- cis4-- cis4-- | % 28
  e4--\> gis4-- b,4-- fis4-- fis4-- | % 29
  cis'4-- gis4-- gis4-- dis'4-- dis'4-- \breathe | % 30
  dis4--^\markup { \italic "rit." } fisis4-- ais,4-- e4-- e4-- | % 31
  gis4--\!\mp dis4-- dis4-- ais4-- ais4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \minor \tempo "Moderato" 4 = 100 \mark \default bes,1--\mp | % 1
  aes,1-- | % 2
  ges1-- | % 3
  f1-- | % 4
  bes,1-- \breathe | % 5
  aes1-- | % 6
  ges1-- | % 7
  f1-- | % 8
  \break
  \mark \default bes,4-. r4 f,4-. r4 | % 9
  aes,4-. r4 ees4-. r4 | % 10
  ges4-. r4 des4-. r4 | % 11
  f4-. r4 c4-. r4 | % 12
  bes,4-.\< r4 f,4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  ges4-. r4 des4-. r4 | % 15
  f4-.\! r4 c4-. r4 | % 16
  \break
  \mark \default bes,4--\mf des4-- f,4-- c4-- | % 17
  aes,4-- ees4-- ees4-- bes,4-- | % 18
  ges4-- bes4-- des4-- aes4-- | % 19
  f4-- c4-- c4-- ges4-- | % 20
  bes,4--\< des4-- f,4-- c4-- \breathe | % 21
  aes4-- ees4-- ees4-- bes4-- | % 22
  ges4-- bes4-- des4-- aes4-- | % 23
  f4--\! c4-- c4-- ges4-- | % 24
  \break
  \mark \default bes,2--\f f,2-- | % 25
  aes,2-- \breathe ees2-- | % 26
  ges2-- des2-- | % 27
  f2-- c2-- | % 28
  bes2--\> f2-- | % 29
  ees'2-- bes2-- \breathe | % 30
  f2--^\markup { \italic "rit." } c2-- | % 31
  bes2--\!\mp f2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ces \major \tempo "Bossa nova" 4 = 106 \mark \default ces'4.--\mf ges8-. ces'4.-- des'8-. | % 1
  ges4.-- des8-. ges4-- aes4-- | % 2
  ges4.-- des8-. ges4.-- aes8-. | % 3
  aes4.-- ees8-. aes4-- bes4-- | % 4
  ces'4.-- ges8-. ces'4.-- des'8-. \breathe | % 5
  ges4.-- des8-. ges4-- aes4-- | % 6
  ges4.-- des8-. ges4.-- aes8-. | % 7
  ces4.-- ges,8-. ces'4-- des4-- | % 8
  \break
  \key ges \major \mark \default ges,4.--\mp des8-. ges,4.-- aes,8-. | % 9
  aes,4.-- ees8-. aes4-- bes,4-- \breathe | % 10
  des4.-- aes,8-. des4.-- ees8-. | % 11
  ges,4.-- des8-. ges4-- aes,4-- | % 12
  ees4.--\< bes,8-. ees4.-- f8-. | % 13
  des4.-- aes,8-. des'4-- ees4-- | % 14
  ges4.-- des8-. ges4.-- aes8-. \breathe | % 15
  ges4.--\! des8-. ges4-- aes4-- | % 16
  \break
  \key b \major \tempo "Più mosso" 4 = 114 \mark \default b4.--\mf fis8-. b4.-- cis'8-. | % 17
  fis4.-- cis8-. fis4-- gis4-- | % 18
  b4.-- fis8-. b4.-- cis'8-. | % 19
  cis'4.-- gis8-. cis'4-- dis'4-- \breathe | % 20
  dis'4.--\< ais8-. dis'4.-- e'8-. | % 21
  e4.-- b,8-. e'4-- fis4-- | % 22
  cis4.-- gis,8-. cis4.-- dis8-. | % 23
  fis4.--\! cis8-. fis4-- gis4-- | % 24
  \break
  \mark \default fis4.--\f cis8-. fis4.-- gis8-. \breathe | % 25
  gis4.-- dis8-. gis4-- ais4-- | % 26
  dis4.-- ais,8-. dis4.-- e8-. | % 27
  fis4.-- cis8-. fis4-- gis4-- | % 28
  gis,4.--\> dis8-. gis,4.-- ais,8-. | % 29
  cis4.-- gis,8-. cis'4-- dis4-- \breathe | % 30
  fis4.--^\markup { \italic "rit." } cis8-. fis4.-- gis8-. | % 31
  b,4.--\!\mp fis,8-. b4-- cis4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ees \minor \tempo "Allegretto" 4. = 62 \mark \default ees4.--\mf bes,4.-- | % 1
  bes,4.-- f,4.-- | % 2
  bes,4.-- f,4.-- | % 3
  bes,4.-- f,4.-- | % 4
  ees4.-- bes,4.-- | % 5
  bes,4.-- f,4.-- \breathe | % 6
  bes,4.-- f,4.-- | % 7
  ees,4.-- bes,,4.-- | % 8
  \break
  \mark \default bes,2.\mp | % 9
  ees2. | % 10
  ces2. | % 11
  bes,2. \breathe | % 12
  ees2.\< | % 13
  aes2. | % 14
  ees2. | % 15
  bes,2.\! | % 16
  \break
  \key dis \minor \mark \default dis'4.--\f ais4.-- | % 17
  dis'4.-- ais4.-- \breathe | % 18
  fis4.-- cis4.-- | % 19
  cis4.-- gis,4.-- | % 20
  ais,4.--\< eis,4.-- | % 21
  ais,4.-- eis,4.-- | % 22
  b,4.-- fis,4.-- | % 23
  ais4.--\! eis4.-- \breathe | % 24
  \break
  \mark \default ais4.--\mf eis4.-- | % 25
  ais4.-- eis4.-- | % 26
  dis'4.-- ais4.-- | % 27
  ais4.-- eis4.-- | % 28
  b,4.--\> fis,4.-- | % 29
  cis4.-- gis,4.-- \breathe | % 30
  ais4.--^\markup { \italic "rit." } eis4.-- | % 31
  dis4.--\!\mp ais,4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The key changes in the second phrase and the last section moves up a step: read each key signature." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Medium swing" 4 = 122 \mark \default aes,4--\mf c4-- ees4-- bes,4-- | % 1
  des4-- aes,4-- des'4-- ees4-- | % 2
  c4-- ees4-- g,4-- des4-- | % 3
  des4-- aes,4-- des'4-- ees4-- | % 4
  aes,4-- c4-- ees4-- bes,4-- | % 5
  bes,4-- f,4-- bes4-- c4-- \breathe | % 6
  ees4-- g4-- bes,4-- f4-- | % 7
  aes4-- ees4-- aes4-- ees4-- | % 8
  \break
  \time 3/4 \key f \minor \tempo "Tempo" 4 = 122 \mark \default f4--\mp r2 | % 9
  g,4-- r2 | % 10
  c4-- r2 | % 11
  aes,4-- r2 | % 12
  f4--\< r2 | % 13
  f4-- r2 | % 14
  bes4-- r2 | % 15
  c4--\! r2 | % 16
  \break
  \time 4/4 \key aes \major \tempo "Più mosso" 4 = 131 \mark \default aes,4--\f c4-- ees4-- bes,4-- | % 17
  bes,4-- f,4-- bes4-- c4-- | % 18
  ees4-- g4-- bes,4-- f4-- | % 19
  f4-- c4-- f4-- g4-- | % 20
  des4--\< f4-- aes,4-- ees4-- | % 21
  ees4-- bes,4-- ees'4-- f4-- \breathe | % 22
  des4-- f4-- aes,4-- ees4-- | % 23
  ees4--\! bes,4-- ees'4-- bes,4-- | % 24
  \break
  \key bes \major \mark \default bes,4--\mf d4-- f,4-- c4-- | % 25
  bes,4-- f,4-- bes4-- c4-- | % 26
  f4-- a4-- c4-- g4-- | % 27
  f4-- c4-- f4-- g4-- \breathe | % 28
  g4--\> bes4-- d4-- a4-- | % 29
  c4-- g,4-- c'4-- d4-- | % 30
  f4--^\markup { \italic "rit." } a4-- c4-- g4-- | % 31
  bes4--\!\mp f4-- bes4-- f4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \major \tempo "Andante" 4 = 62 \mark \default fis2.--\p | % 1
  dis2.-- | % 2
  b,2.-- | % 3
  cis2.-- \breathe | % 4
  fis2.-- | % 5
  dis2.-- | % 6
  b,2.-- | % 7
  cis2.-- \breathe | % 8
  \break
  \mark \default fis4--\mp ais4-- cis4-- | % 9
  dis4-- ais,4-- ais,4-- | % 10
  b4-- dis'4-- fis4-- | % 11
  cis4-- gis,4-- gis,4-- \breathe | % 12
  fis4--\< ais4-- cis4-- | % 13
  dis4-- ais,4-- ais,4-- | % 14
  b4-- dis'4-- fis4-- | % 15
  cis4--\! gis,4-- gis,4-- \breathe | % 16
  \break
  \mark \default fis4--\mf ais4-- cis4-- | % 17
  dis4-- ais,4-- ais,4-- | % 18
  b4-- dis'4-- fis4-- | % 19
  cis4-- gis,4-- gis,4-- \breathe | % 20
  fis4--\< ais4-- cis4-- | % 21
  dis4-- ais,4-- ais,4-- | % 22
  b4-- dis'4-- fis4-- | % 23
  cis4--\! gis,4-- gis,4-- \breathe | % 24
  \break
  \mark \default fis4--\f ais4-- cis4-- | % 25
  dis4-- ais,4-- ais,4-- | % 26
  dis4-- dis4-- fis4-- | % 27
  cis4-- gis,4-- gis,4-- \breathe | % 28
  fis4--\> ais4-- cis4-- | % 29
  dis4-- ais,4-- ais,4-- | % 30
  cis4--^\markup { \italic "rit." } eis4-- gis,4-- | % 31
  fis4--\!\mp cis4-- cis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key dis \minor \tempo "Moderato" 4 = 100 \mark \default dis4-.\mf r4 ais,4-. r4 ais,4-. | % 1
  ais,4-. r4 eis,4-. r4 eis,4-. | % 2
  dis4-. r4 ais,4-. r4 ais,4-. | % 3
  gis4-. r4 dis4-. r4 dis4-. | % 4
  dis4-. r4 ais,4-. r4 ais,4-. | % 5
  ais4-. r4 eis4-. r4 eis4-. | % 6
  ais4-. r4 eis4-. r4 eis4-. | % 7
  dis4-. r4 ais,4-. r4 ais,4-. | % 8
  \break
  \key b \major \mark \default b,2--\mp fis,2-- fis,4-- | % 9
  cis2-- gis,2-- gis,4-- | % 10
  fis2-- cis2-- cis4-- | % 11
  b2-- \breathe fis2-- fis4-- | % 12
  gis2--\< dis2-- dis4-- | % 13
  e2-- b,2-- b,4-- | % 14
  e2-- b,2-- b,4-- \breathe | % 15
  b,2--\! fis,2-- fis,4-- | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4 = 108 \mark \default ees4--\mf ges4-- bes,4-- f4-- f4-- | % 17
  bes,4-- f,4-- f,4-- ces4-- ces4-- | % 18
  ees4-- ges4-- bes,4-- f4-- f4-- \breathe | % 19
  ces4-- ges,4-- ges,4-- des4-- des4-- | % 20
  aes,4--\< ces4-- ees4-- bes,4-- bes,4-- | % 21
  ges,4-- des4-- des4-- aes,4-- aes,4-- | % 22
  aes,4-- ces4-- ees4-- bes,4-- bes,4-- \breathe | % 23
  bes,4--\! f,4-- f,4-- ces4-- ces4-- | % 24
  \break
  \mark \default bes,1~--\f bes,4 | % 25
  ees1~-- ees4 | % 26
  ces1~-- ces4 \breathe | % 27
  bes,1~-- bes,4 | % 28
  ces1~--\> ces4 | % 29
  des1~-- des4 | % 30
  bes,1~--^\markup { \italic "rit." } bes,4 \breathe | % 31
  ees,1~--\!\mp ees,4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Moderato" 4 = 88 \mark \default e1--\mp | % 1
  b,1-- | % 2
  a,1-- | % 3
  b,,1-- \breathe | % 4
  e,1-- | % 5
  b,1-- | % 6
  a,1-- | % 7
  b,,1-- \breathe | % 8
  \break
  \mark \default e'4-. r4 b4-. r4 | % 9
  b4-. r4 fis4-. r4 | % 10
  a4-. r4 e4-. r4 | % 11
  b,4-. r4 fis,4-. r4 | % 12
  e4-.\< r4 b,4-. r4 | % 13
  b4-. r4 fis4-. r4 | % 14
  a4-. r4 e4-. r4 | % 15
  b,4-.\! r4 fis,4-. r4 | % 16
  \break
  \mark \default e'4--\mf gis4-- b4-- e'4-- | % 17
  b4-- fis4-- fis4-- cis'4-- | % 18
  a4-- cis'4-- e4-- b4-- | % 19
  b,4-- fis,4-- fis,4-- cis4-- \breathe | % 20
  e4--\< gis4-- b,4-- fis4-- | % 21
  b4-- fis4-- fis4-- cis'4-- | % 22
  a4-- cis'4-- e4-- b4-- | % 23
  b,4--\! fis,4-- fis,4-- cis4-- \breathe | % 24
  \break
  \mark \default e'2--\f b2-- | % 25
  b2-- fis2-- | % 26
  a2-- e2-- | % 27
  b,2-- fis,2-- \breathe | % 28
  e2--\> b,2-- | % 29
  a2-- e2-- | % 30
  b,2--^\markup { \italic "rit." } fis,2-- | % 31
  e2--\!\mp b,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ges \major \tempo "Adagio" 4 = 64 \mark \default ges,1--\p | % 1
  aes,1-- | % 2
  des1-- \breathe | % 3
  ges1-- | % 4
  ees1-- | % 5
  aes,1-- \breathe | % 6
  des1-- | % 7
  ges1-- | % 8
  \break
  \key b \major \mark \default b,4-.\mp r4 fis,4-. r4 | % 9
  b,4-. r4 fis,4-. r4 | % 10
  cis4-. r4 gis,4-. r4 | % 11
  fis4-. r4 cis4-. r4 | % 12
  b4-.\< r4 fis4-. r4 | % 13
  e'4-. r4 b4-. r4 | % 14
  e'4-. r4 b4-. r4 | % 15
  b4-.\! r4 fis4-. r4 | % 16
  \break
  \key fis \major \tempo "Più mosso" 4 = 69 \mark \default fis,4--\f ais,4-- cis4-- gis,4-- | % 17
  gis,4-- dis4-- dis4-- ais,4-- | % 18
  cis4-- eis4-- gis,4-- dis4-- | % 19
  fis4-- cis4-- cis4-- gis4-- \breathe | % 20
  dis4--\< fis4-- ais,4-- eis4-- | % 21
  b4-- fis4-- fis4-- cis'4-- | % 22
  gis4-- b4-- dis4-- ais4-- | % 23
  cis'4--\! gis4-- gis4-- dis'4-- \breathe | % 24
  \break
  \mark \default cis4\mf cis2. | % 25
  cis2. cis4 | % 26
  fis4 fis2. | % 27
  dis2. \breathe dis4 | % 28
  b,4\> b,2. | % 29
  gis,4 gis,2. | % 30
  cis2.^\markup { \italic "rit." } cis4 \breathe | % 31
  fis1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Rhumba" 4 = 110 \mark \default gis,4.--\mf dis8-. gis,4.-- ais,8-. | % 1
  b,4.-- fis,8-. b4-- cis4-- | % 2
  fis,4.-- cis8-. fis,4.-- gis,8-. | % 3
  b,4.-- fis,8-. b4-- cis4-- | % 4
  dis4.-- ais,8-. dis4.-- e8-. \breathe | % 5
  gis4.-- dis8-. gis4-- ais4-- | % 6
  dis4.-- ais,8-. dis4.-- e8-. | % 7
  gis4.-- dis8-. gis4-- ais4-- | % 8
  \break
  \mark \default dis4.--\mp ais,8-. dis4.-- e8-. | % 9
  gis,4.-- dis8-. gis4-- ais,4-- \breathe | % 10
  cis4.-- gis,8-. cis4.-- dis8-. | % 11
  dis4.-- ais,8-. dis'4-- e4-- | % 12
  gis4.--\< dis8-. gis4.-- ais8-. | % 13
  cis'4.-- gis8-. cis'4-- dis'4-- | % 14
  gis4.-- dis8-. gis4.-- ais8-. \breathe | % 15
  dis4.--\! ais,8-. dis'4-- e4-- | % 16
  \break
  \key aes \minor \mark \default ees4.--\mf bes,8-. ees4.-- fes8-. | % 17
  aes4.-- ees8-. aes4-- bes4-- | % 18
  ees4.-- bes,8-. ees4.-- fes8-. | % 19
  ees4.-- bes,8-. ees'4-- fes4-- \breathe | % 20
  aes4.--\< ees8-. aes4.-- bes8-. | % 21
  fes4.-- ces8-. fes'4-- ges4-- | % 22
  des4.-- aes,8-. des4.-- ees8-. | % 23
  ees4.--\! bes,8-. ees'4-- fes4-- | % 24
  \break
  \mark \default ees,4.--\f bes,,8-. ees,4.-- fes,8-. \breathe | % 25
  ees,4.-- bes,,8-. ees4-- fes,4-- | % 26
  aes,4.-- ees,8-. aes,4.-- bes,8-. | % 27
  ees4.-- bes,8-. ees4-- fes4-- | % 28
  fes,4.--\> ces,8-. fes,4.-- ges,8-. | % 29
  ges,4.-- des,8-. ges,4-- aes,4-- \breathe | % 30
  ees,4.--^\markup { \italic "rit." } bes,,8-. ees,4.-- fes,8-. | % 31
  aes,4.--\!\mp ees,8-. aes,4-- bes,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \minor \tempo "Adagio" 4 = 58 \mark \default aes,1--\p | % 1
  des1-- | % 2
  bes,1-- \breathe | % 3
  ces1-- | % 4
  fes1-- | % 5
  des1-- \breathe | % 6
  ees1-- | % 7
  ees1-- | % 8
  \break
  \mark \default aes,4-.\mp r4 ees4-. r4 | % 9
  des4-. r4 aes,4-. r4 | % 10
  ges,4-. r4 des4-. r4 | % 11
  ces4-. r4 ges,4-. r4 | % 12
  fes4-.\< r4 ces4-. r4 | % 13
  des'4-. r4 aes4-. r4 | % 14
  ees4-. r4 bes,4-. r4 | % 15
  ees4-.\! r4 bes,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default aes,4--\mf ces4-- ees4-- bes,4-- | % 17
  des4-- aes,4-- aes,4-- ees4-- | % 18
  ges,4-- bes,4-- des4-- aes,4-- \breathe | % 19
  ces4-- ges,4-- ges,4-- des4-- | % 20
  fes4--\< aes4-- ces4-- ges4-- | % 21
  des'4-- aes4-- aes4-- ees'4-- \breathe | % 22
  ees4-- g4-- bes,4-- fes4-- | % 23
  ees4--\! bes,4-- bes,4-- fes4-- | % 24
  \break
  \mark \default aes,2--\f ees2-- \breathe | % 25
  des2-- aes,2-- | % 26
  ges,2-- des2-- | % 27
  ces2-- ges,2-- \breathe | % 28
  fes2--\> ces2-- | % 29
  des2-- aes,2-- | % 30
  ees2--^\markup { \italic "rit." } bes,2-- \breathe | % 31
  aes2--\!\mp ees2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \major \tempo "Allegro" 4 = 90 \mark \default b1--\mp | % 1
  fis1-- | % 2
  gis1-- | % 3
  e1-- \breathe | % 4
  b,1-- | % 5
  fis1-- | % 6
  gis,1-- | % 7
  e1-- \breathe | % 8
  \break
  \mark \default b4-. r4 fis4-. r4 | % 9
  fis4-. r4 cis4-. r4 | % 10
  gis4-. r4 dis4-. r4 | % 11
  e4-. r4 b,4-. r4 | % 12
  b,4-.\< r4 fis,4-. r4 | % 13
  fis4-. r4 cis4-. r4 | % 14
  gis,4-. r4 dis4-. r4 | % 15
  e4-.\! r4 b,4-. r4 | % 16
  \break
  \mark \default b4--\mf dis'4-- fis4-- cis'4-- | % 17
  fis4-- cis4-- cis4-- gis4-- | % 18
  gis4-- b4-- dis4-- ais4-- | % 19
  e4-- b,4-- b,4-- fis4-- \breathe | % 20
  b,4--\< dis4-- fis,4-- cis4-- | % 21
  fis4-- cis4-- cis4-- gis4-- | % 22
  gis,4-- b,4-- dis4-- ais,4-- | % 23
  e4--\! b,4-- b,4-- fis4-- \breathe | % 24
  \break
  \mark \default b,2--\f fis,2-- | % 25
  fis,2-- cis,2-- | % 26
  gis,2-- dis,2-- | % 27
  e,2-- b,,2-- \breathe | % 28
  b,2--\> fis,2-- | % 29
  e,2-- b,,2-- | % 30
  fis,2--^\markup { \italic "rit." } cis,2-- | % 31
  b,2--\!\mp fis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Tempo di marcia" 4 = 112 \mark \default des4-.\mf r4 aes,4-. r4 | % 1
  ees4-. r4 bes,4-. r4 | % 2
  aes,4-. r4 ees4-. r4 | % 3
  des4-. r4 aes,4-. r4 | % 4
  des4-. r4 aes,4-. r4 | % 5
  ees4-. r4 bes,4-. r4 | % 6
  aes4-. r4 ees4-. r4 | % 7
  des4-. r4 aes,4-. r4 | % 8
  \break
  \key aes \major \mark \default aes4-.\f r4 ees4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  ees4-. r4 bes,4-. r4 | % 11
  aes4-. r4 ees4-. r4 | % 12
  ees'4-.\< r4 bes4-. r4 | % 13
  f4-. r4 c4-. r4 | % 14
  des4-. r4 aes,4-. r4 | % 15
  aes,4-.\! r4 ees4-. r4 | % 16
  \break
  \key cis \major \tempo "Più mosso" 4 = 120 \mark \default cis4-. r4 gis,4-. r4 | % 17
  dis4-. r4 ais,4-. r4 | % 18
  gis4-. r4 dis4-. r4 | % 19
  ais4-. r4 eis4-. r4 | % 20
  dis4-.\< r4 ais,4-. r4 | % 21
  gis4-. r4 dis4-. r4 | % 22
  dis4-. r4 ais,4-. r4 | % 23
  gis4-.\! r4 dis4-. r4 | % 24
  \break
  \mark \default gis,4-.\ff r4 dis4-. r4 | % 25
  cis4-. r4 gis,4-. r4 | % 26
  gis,4-. r4 dis4-. r4 | % 27
  gis,4-. r4 dis4-. r4 | % 28
  ais,4-.\> r4 eis,4-. r4 | % 29
  dis4-. r4 ais,4-. r4 | % 30
  gis4-.^\markup { \italic "rit." } r4 dis4-. r4 | % 31
  cis4-.\!\mp r4 gis,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Allegretto" 4 = 94 \mark \default ges4-.\mf r4 des4-. r4 | % 1
  des4-. r4 aes,4-. r4 | % 2
  bes,4-. r4 des4-. r4 | % 3
  des4-. r4 aes,4-. r4 | % 4
  ges4-. r4 des4-. r4 | % 5
  des4-. r4 aes,4-. r4 | % 6
  des4-. r4 aes,4-. r4 | % 7
  ges4-. r4 des4-. r4 | % 8
  \break
  \mark \default ees2--\mp bes,2-- | % 9
  ces2-- ges,2-- | % 10
  ces2-- ees2-- | % 11
  bes,2-- f,2-- | % 12
  ees2--\< \breathe bes,2-- | % 13
  ces2-- ges,2-- | % 14
  aes,2-- ees2-- | % 15
  des2--\! aes,2-- | % 16
  \break
  \key fis \major \mark \default fis4--\mf ais4-- cis4-- gis4-- \breathe | % 17
  cis4-- gis,4-- gis,4-- dis4-- | % 18
  fis,4-- ais,4-- cis4-- gis,4-- | % 19
  cis4-- gis,4-- gis,4-- dis4-- | % 20
  cis4--\< eis4-- gis,4-- dis4-- | % 21
  dis4-- ais,4-- ais,4-- eis4-- \breathe | % 22
  gis4-- b4-- dis4-- ais4-- | % 23
  cis'4--\! gis4-- gis4-- dis'4-- | % 24
  \break
  \mark \default fis1--\f | % 25
  dis1-- | % 26
  gis,1-- \breathe | % 27
  cis1-- | % 28
  dis1--\> | % 29
  gis,1-- | % 30
  cis1--^\markup { \italic "rit." } | % 31
  fis1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Allegro maestoso" 2 = 48 \mark \default cis2\f cis4 cis4 | % 1
  cis2 cis2 | % 2
  gis,2 gis,4 gis,4 | % 3
  gis,2 gis,2 | % 4
  cis4 cis4 cis4 cis4 \breathe | % 5
  cis2 cis2 | % 6
  gis,2 gis,4 gis,4 | % 7
  cis,1 | % 8
  \break
  \time 3/4 \key bes \minor \tempo "Tempo" 4 = 48 \mark \default f4--\mp r2 | % 9
  aes,4-- r2 | % 10
  ees4-- r2 | % 11
  bes,4-- r2 | % 12
  bes,4--\< r2 | % 13
  bes,4-- r2 | % 14
  ees4-- r2 | % 15
  f,4--\! r2 | % 16
  \break
  \time 4/4 \key des \major \tempo "Più mosso" 2 = 51 \mark \default des4--\f f,4-- aes,4-- ees4-- | % 17
  des4-- aes,4-- aes,4-- ees4-- | % 18
  aes,4-- c4-- ees,4-- bes,4-- | % 19
  aes,4-- ees,4-- ees,4-- bes,4-- | % 20
  bes,4--\< des4-- f,4-- c4-- \breathe | % 21
  ges,4-- des,4-- des,4-- aes,4-- | % 22
  ees,4-- ges,4-- bes,,4-- f,4-- | % 23
  aes,4--\! ees,4-- ees,4-- bes,4-- | % 24
  \break
  \mark \default des4-.\ff r4 aes,4-. r4 | % 25
  bes4-. r4 f4-. r4 | % 26
  ees4-. r4 bes,4-. r4 | % 27
  aes,4-. r4 ees4-. r4 | % 28
  bes,4-.\> r4 f,4-. r4 | % 29
  ees4-. r4 bes,4-. r4 | % 30
  aes4-.^\markup { \italic "rit." } r4 ees4-. r4 | % 31
  des4-.\!\mp r4 aes,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key ais \minor \tempo "Moderato" 4 = 60 \mark \default ais,1~--\p ais,4 | % 1
  dis1~-- dis4 | % 2
  bis,1~-- bis,4 \breathe | % 3
  cis1~-- cis4 | % 4
  fis1~-- fis4 | % 5
  dis1~-- dis4 \breathe | % 6
  eis1~-- eis4 | % 7
  eis1~-- eis4 | % 8
  \break
  \mark \default ais,4--\mp cis4-- eis,4-- bis,4-- bis,4-- \breathe | % 9
  dis4-- ais,4-- ais,4-- eis4-- eis4-- | % 10
  gis,4-- bis,4-- dis4-- ais,4-- ais,4-- | % 11
  cis4-- gis,4-- gis,4-- dis4-- dis4-- \breathe | % 12
  fis4--\< ais4-- cis4-- gis4-- gis4-- | % 13
  dis4-- ais,4-- ais,4-- eis4-- eis4-- | % 14
  eis4-- gisis4-- bis,4-- fis4-- fis4-- \breathe | % 15
  eis4--\! bis,4-- bis,4-- fis4-- fis4-- | % 16
  \break
  \mark \default ais,4--\mf cis4-- eis,4-- bis,4-- bis,4-- | % 17
  dis4-- ais,4-- ais,4-- eis4-- eis4-- \breathe | % 18
  gis,4-- bis,4-- dis4-- ais,4-- ais,4-- | % 19
  cis4-- gis,4-- gis,4-- dis4-- dis4-- | % 20
  fis4--\< ais4-- cis4-- gis4-- gis4-- \breathe | % 21
  dis4-- ais,4-- ais,4-- eis4-- eis4-- | % 22
  eis4-- gisis4-- bis,4-- fis4-- fis4-- | % 23
  eis4--\! bis,4-- bis,4-- fis4-- fis4-- \breathe | % 24
  \break
  \mark \default ais4--\f cis'4-- eis4-- bis4-- bis4-- | % 25
  dis'4-- ais4-- ais4-- dis'4-- dis'4-- | % 26
  bis4-- bis4-- dis'4-- cis'4-- cis'4-- \breathe | % 27
  cis'4-- gis4-- gis4-- dis'4-- dis'4-- | % 28
  fis4--\> ais4-- cis4-- gis4-- gis4-- | % 29
  dis4-- ais,4-- ais,4-- eis4-- eis4-- \breathe | % 30
  eis,4--^\markup { \italic "rit." } gisis,4-- bis,4-- fis,4-- fis,4-- | % 31
  ais,4--\!\mp eis,4-- eis,4-- bis,4-- bis,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Latin groove" 4 = 110 \mark \default gis,4.--\mf dis,8-. gis,4.-- ais,8-. | % 1
  e,4.-- b,,8-. e4-- fis,4-- | % 2
  dis,4.-- ais,,8-. dis,4.-- e,8-. | % 3
  gis,4.-- dis,8-. gis,4-- ais,4-- | % 4
  e,4.-- b,,8-. e,4.-- fis,8-. \breathe | % 5
  gis,4.-- dis,8-. gis,4-- ais,4-- | % 6
  dis,4.-- ais,,8-. dis,4.-- e,8-. | % 7
  gis,4.-- dis,8-. gis,4-- ais,4-- | % 8
  \break
  \key e \major \mark \default e4.--\mp b,8-. e4.-- fis8-. | % 9
  e4.-- b,8-. e'4-- fis4-- \breathe | % 10
  fis4.-- cis8-. fis4.-- gis8-. | % 11
  b,4.-- fis,8-. b4-- cis4-- | % 12
  e4.--\< b,8-. e4.-- fis8-. | % 13
  a4.-- e8-. a4-- b4-- | % 14
  a4.-- e8-. a4.-- b8-. \breathe | % 15
  e4.--\! b,8-. e'4-- fis4-- | % 16
  \break
  \key aes \minor \tempo "Più mosso" 4 = 118 \mark \default aes,4.--\mf ees,8-. aes,4.-- bes,8-. | % 17
  fes,4.-- ces,8-. fes4-- ges,4-- | % 18
  ees,4.-- bes,,8-. ees,4.-- fes,8-. | % 19
  aes,4.-- ees,8-. aes,4-- bes,4-- | % 20
  fes,4.--\< ces,8-. fes,4.-- ges,8-. \breathe | % 21
  des4.-- aes,8-. des4-- ees4-- | % 22
  des4.-- aes,8-. des4.-- ees8-. | % 23
  ees4.--\! bes,8-. ees4-- fes4-- | % 24
  \break
  \mark \default ees4.--\f bes,8-. ees4.-- fes8-. | % 25
  ees4.-- bes,8-. ees'4-- fes4-- | % 26
  aes4.-- ees8-. aes4.-- bes8-. \breathe | % 27
  fes4.-- ces8-. fes'4-- ges4-- | % 28
  des4.--\> aes,8-. des4.-- ees8-. | % 29
  ges4.-- des8-. ges4-- aes4-- | % 30
  ees4.--^\markup { \italic "rit." } bes,8-. ees4.-- fes8-. | % 31
  aes4.--\!\mp ees8-. aes4-- bes4-- | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 85" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ces \major \tempo "Allegro" 4 = 92 \mark \default ces'1--\mp | % 1
  ges1-- | % 2
  aes,1-- | % 3
  fes1-- | % 4
  ces1-- \breathe | % 5
  ges1-- | % 6
  aes,1-- | % 7
  fes1-- | % 8
  \break
  \mark \default ces'4-. r4 ges4-. r4 | % 9
  ges4-. r4 des4-. r4 | % 10
  aes,4-. r4 ees4-. r4 | % 11
  fes4-. r4 ces4-. r4 | % 12
  ces4-.\< r4 ges,4-. r4 | % 13
  ges4-. r4 des4-. r4 | % 14
  aes,4-. r4 ees4-. r4 | % 15
  fes4-.\! r4 ces4-. r4 | % 16
  \break
  \mark \default ces'4--\mf ees'4-- ges4-- des'4-- | % 17
  ges4-- des4-- des4-- aes4-- | % 18
  aes,4-- ces4-- ees4-- bes,4-- | % 19
  fes4-- ces4-- ces4-- ges4-- | % 20
  ces4--\< ees4-- ges,4-- des4-- \breathe | % 21
  ges4-- des4-- des4-- aes4-- | % 22
  aes,4-- ces4-- ees4-- bes,4-- | % 23
  fes4--\! ces4-- ces4-- ges4-- | % 24
  \break
  \mark \default ces'2--\f ges2-- | % 25
  ges2-- \breathe des2-- | % 26
  aes,2-- ees2-- | % 27
  fes2-- ces2-- | % 28
  ces2--\> ges,2-- | % 29
  fes2-- ces2-- \breathe | % 30
  ges,2--^\markup { \italic "rit." } des2-- | % 31
  ces2--\!\mp ges,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Listen so no one sticks out: the tune should float and everyone else should support." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key fis \major \tempo "Andante" 4. = 38 \mark \default fis,1.--\pp | % 1
  cis,1.-- \breathe | % 2
  cis,1.-- | % 3
  dis,1.-- \breathe | % 4
  ais,1.-- | % 5
  ais,1.-- \breathe | % 6
  eis,1.-- | % 7
  fis,1.-- \breathe | % 8
  \break
  \key b \major \mark \default b,,1.--\p | % 9
  e,1.-- \breathe | % 10
  fis,1.-- | % 11
  fis,1.-- \breathe | % 12
  b,1.--\< | % 13
  e1.-- \breathe | % 14
  b,1.-- | % 15
  b,1.--\! \breathe | % 16
  \break
  \key ges \major \tempo "Più mosso" 4. = 41 \mark \default ges4-.\mp r4 des4-. r4 des4-. r4 | % 17
  des4-. r4 aes,4-. r4 aes,4-. r4 | % 18
  des4-. r4 aes,4-. r4 aes,4-. r4 | % 19
  des4-. r4 aes,4-. r4 aes,4-. r4 | % 20
  ees4-.\< r4 bes,4-. r4 bes,4-. r4 | % 21
  ees4-. r4 bes,4-. r4 bes,4-. r4 | % 22
  aes4-. r4 ees4-. r4 ees4-. r4 | % 23
  des'4-.\! r4 aes4-. r4 aes4-. r4 | % 24
  \break
  \mark \default des1.--\p | % 25
  ees1.-- \breathe | % 26
  bes1.-- | % 27
  des'1.-- \breathe | % 28
  ees1.--\> | % 29
  aes,1.-- \breathe | % 30
  des1.--^\markup { \italic "rit." } | % 31
  ges1.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key dis \minor \tempo "March" 4 = 104 \mark \default dis4-.\mf r4 ais,4-. r4 | % 1
  ais,4-. r4 eis,4-. r4 | % 2
  b,4-. r4 fis,4-. r4 | % 3
  gis,4-. r4 dis,4-. r4 | % 4
  dis4-. r4 ais,4-. r4 | % 5
  ais,4-. r4 eis,4-. r4 | % 6
  ais,4-. r4 eis,4-. r4 | % 7
  dis,4-. r4 ais,,4-. r4 | % 8
  \break
  \mark \default ais,4-.\f r4 eis,4-. r4 | % 9
  dis4-. r4 ais,4-. r4 | % 10
  cis4-. r4 gis,4-. r4 | % 11
  ais4-. r4 eis4-. r4 | % 12
  dis4-.\< r4 ais,4-. r4 | % 13
  b,4-. r4 fis,4-. r4 | % 14
  gis,4-. r4 dis4-. r4 | % 15
  ais,4-.\! r4 eis,4-. r4 | % 16
  \break
  \key ees \minor \mark \default ees'4-. r4 bes4-. r4 | % 17
  ges4-. r4 des4-. r4 | % 18
  des4-. r4 aes,4-. r4 | % 19
  des4-. r4 aes,4-. r4 | % 20
  des4-.\< r4 aes,4-. r4 | % 21
  bes,4-. r4 f,4-. r4 | % 22
  ces4-. r4 ges,4-. r4 | % 23
  bes4-.\! r4 f4-. r4 | % 24
  \break
  \mark \default ees'4-.\ff r4 bes4-. r4 | % 25
  bes4-. r4 f4-. r4 | % 26
  bes4-. r4 f4-. r4 | % 27
  aes4-. r4 ees4-. r4 | % 28
  ces4-.\> r4 ges,4-. r4 | % 29
  aes4-. r4 ees4-. r4 | % 30
  bes4-.^\markup { \italic "rit." } r4 f4-. r4 | % 31
  ees4-.\!\mp r4 bes,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \major \tempo "Andante" 4 = 66 \mark \default b,2.--\p | % 1
  e2.-- | % 2
  gis2.-- | % 3
  fis2.-- \breathe | % 4
  b,2.-- | % 5
  e2.-- | % 6
  cis2.-- | % 7
  fis2.-- \breathe | % 8
  \break
  \mark \default b,4--\mp dis4-- fis,4-- | % 9
  e4-- b,4-- b,4-- | % 10
  gis,4-- b,4-- dis4-- | % 11
  fis4-- cis4-- cis4-- \breathe | % 12
  b,4--\< dis4-- fis,4-- | % 13
  e4-- b,4-- b,4-- | % 14
  cis4-- e4-- gis,4-- | % 15
  fis4--\! cis4-- cis4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default b,4--\mf dis4-- fis,4-- | % 17
  e4-- b,4-- b,4-- | % 18
  gis,4-- b,4-- dis4-- | % 19
  fis4-- cis4-- cis4-- | % 20
  b,4--\< dis4-- fis,4-- \breathe | % 21
  e4-- b,4-- b,4-- | % 22
  cis4-- e4-- gis,4-- | % 23
  fis4--\! cis4-- cis4-- | % 24
  \break
  \mark \default b,4--\f dis4-- fis,4-- | % 25
  gis,4-- b,4-- b,4-- \breathe | % 26
  gis,4-- b,4-- dis4-- | % 27
  fis4-- cis4-- cis4-- | % 28
  b4--\> dis'4-- fis4-- | % 29
  e'4-- b4-- b4-- | % 30
  fis4--^\markup { \italic "rit." } ais4-- cis4-- \breathe | % 31
  b,4--\!\mp fis,4-- fis,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key des \major \tempo "Allegretto" 4 = 86 \mark \default des1--\mp | % 1
  aes,1-- | % 2
  ges,1-- | % 3
  aes,1-- \breathe | % 4
  des1-- | % 5
  aes1-- | % 6
  ges1-- | % 7
  aes1-- \breathe | % 8
  \break
  \mark \default des4-. r4 aes,4-. r4 | % 9
  aes,4-. r4 ees4-. r4 | % 10
  ges,4-. r4 des4-. r4 | % 11
  aes,4-. r4 ees4-. r4 | % 12
  des4-.\< r4 aes,4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  ges4-. r4 des4-. r4 | % 15
  aes4-.\! r4 ees4-. r4 | % 16
  \break
  \mark \default des4--\mf f4-- aes,4-- ees4-- | % 17
  aes,4-- ees4-- ees4-- bes,4-- | % 18
  ges,4-- bes,4-- des4-- aes,4-- | % 19
  aes,4-- ees4-- ees4-- bes,4-- \breathe | % 20
  des4--\< f4-- aes,4-- ees4-- | % 21
  aes4-- ees4-- ees4-- bes4-- | % 22
  ges4-- bes4-- des4-- aes4-- | % 23
  aes4--\! ees4-- ees4-- bes4-- \breathe | % 24
  \break
  \mark \default des2--\f aes,2-- | % 25
  aes,2-- ees2-- | % 26
  ges2-- des2-- | % 27
  aes,2-- ees2-- \breathe | % 28
  des2--\> aes,2-- | % 29
  ges2-- des2-- | % 30
  aes,2--^\markup { \italic "rit." } ees2-- | % 31
  des2--\!\mp aes,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Medium swing" 4 = 112 \mark \default bes,4--\mf des4-- f,4-- c4-- | % 1
  f,4-- c4-- f4-- ges,4-- | % 2
  f,4-- a,4-- c4-- ges,4-- | % 3
  ges,4-- des4-- ges4-- aes,4-- | % 4
  f4-- a4-- c4-- ges4-- \breathe | % 5
  f4-- c4-- f4-- ges4-- | % 6
  f4-- a4-- c4-- ges4-- | % 7
  bes4-- f4-- bes4-- f4-- | % 8
  \break
  \key des \major \mark \default des4--\mp f4-- aes,4-- ees4-- | % 9
  ges4-- des4-- ges4-- aes4-- \breathe | % 10
  ees4-- ges4-- bes,4-- f4-- | % 11
  aes,4-- ees4-- aes4-- bes,4-- | % 12
  des4--\< f4-- aes,4-- ees4-- | % 13
  ges4-- des4-- ges4-- aes4-- | % 14
  des4-- f4-- aes,4-- ees4-- \breathe | % 15
  des4--\! aes,4-- des'4-- aes,4-- | % 16
  \break
  \key ais \minor \tempo "Più mosso" 4 = 120 \mark \default ais,4--\f cis4-- eis,4-- bis,4-- | % 17
  eis,4-- bis,4-- eis4-- fis,4-- | % 18
  eis,4-- gisis,4-- bis,4-- fis,4-- | % 19
  fis,4-- cis4-- fis4-- gis,4-- | % 20
  eis4--\< gisis4-- bis,4-- fis4-- \breathe | % 21
  ais,4-- eis,4-- ais4-- bis,4-- | % 22
  dis4-- fis4-- ais,4-- eis4-- | % 23
  eis4--\! bis,4-- eis4-- bis,4-- | % 24
  \break
  \mark \default eis,4--\mf gisis,4-- bis,4-- fis,4-- | % 25
  ais,4-- eis,4-- ais4-- bis,4-- | % 26
  dis4-- fis4-- ais,4-- eis4-- \breathe | % 27
  eis4-- bis,4-- eis4-- fis4-- | % 28
  fis4--\> ais4-- cis4-- gis4-- | % 29
  gis4-- dis4-- gis4-- ais4-- | % 30
  eis4--^\markup { \italic "rit." } gisis4-- bis,4-- fis4-- | % 31
  ais4--\!\mp eis4-- ais4-- eis4-- | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 91" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \major \tempo "Bossa nova" 4 = 106 \mark \default fis4.--\mf cis8-. fis4.-- gis8-. | % 1
  gis,4.-- dis8-. gis4-- ais,4-- | % 2
  cis4.-- gis,8-. cis4.-- dis8-. | % 3
  fis4.-- cis8-. fis4-- gis4-- | % 4
  fis4.-- cis8-. fis4.-- gis8-. \breathe | % 5
  gis,4.-- dis8-. gis4-- ais,4-- | % 6
  cis4.-- gis,8-. cis4.-- dis8-. | % 7
  fis4.-- cis8-. fis4-- gis4-- | % 8
  \break
  \mark \default cis4.--\mp gis,8-. cis4.-- dis8-. | % 9
  cis4.-- gis,8-. cis'4-- dis4-- \breathe | % 10
  cis4.-- gis,8-. cis4.-- dis8-. | % 11
  fis4.-- cis8-. fis4-- gis4-- | % 12
  cis'4.--\< gis8-. cis'4.-- dis'8-. | % 13
  dis4.-- ais,8-. dis'4-- eis4-- | % 14
  gis4.-- dis8-. gis4.-- ais8-. \breathe | % 15
  cis'4.--\! gis8-. cis'4-- dis'4-- | % 16
  \break
  \key ges \major \mark \default ges4.--\mf des8-. ges4.-- aes8-. | % 17
  aes,4.-- ees8-. aes4-- bes,4-- | % 18
  des4.-- aes,8-. des4.-- ees8-. | % 19
  ges4.-- des8-. ges4-- aes4-- \breathe | % 20
  ces'4.--\< ges8-. ces'4.-- des'8-. | % 21
  aes4.-- ees8-. aes4-- bes4-- | % 22
  aes4.-- ees8-. aes4.-- bes8-. | % 23
  des'4.--\! aes8-. des'4-- ees'4-- | % 24
  \break
  \mark \default des4.--\f aes,8-. des4.-- ees8-. \breathe | % 25
  ges,4.-- des8-. ges4-- aes,4-- | % 26
  aes,4.-- ees8-. aes,4.-- bes,8-. | % 27
  des4.-- aes,8-. des'4-- ees4-- | % 28
  ees4.--\> bes,8-. ees4.-- f8-. | % 29
  aes,4.-- ees8-. aes4-- bes,4-- \breathe | % 30
  des4.--^\markup { \italic "rit." } aes,8-. des4.-- ees8-. | % 31
  ges4.--\!\mp des8-. ges4-- aes4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Straight eighths" 4 = 122 \mark \default cis'8->\mf cis'8-. cis'8-. cis'8-. cis'8-> cis'8-. gis8-. dis'8-. | % 1
  eis8-> eis8-. eis8-. eis8-. eis8-> bis,8-. eis8-. fis8-. | % 2
  fis,8-> fis,8-. fis8-. fis,8-. fis,8-> fis,8-. cis8-. gis,8-. | % 3
  fis,8-> fis,8-. fis,8-. fis8-. fis,8-> cis8-. fis,8-. gis,8-. | % 4
  cis8-> cis8-. cis'8-. cis8-. cis8-> cis8-. gis,8-. dis8-. | % 5
  gis8-> gis8-. gis8-. gis8-. gis8-> dis8-. gis8-. ais8-. \breathe | % 6
  gis8-> gis8-. gis8-. gis8-. gis8-> gis8-. dis8-. ais8-. | % 7
  cis8-> cis8-. cis8-. cis'8-. cis8-> gis,8-. cis8-. dis8-. | % 8
  \break
  \time 3/4 \key bes \minor \tempo "Tempo" 4 = 122 \mark \default f,4--\mp r2 | % 9
  f,4-- r2 | % 10
  ees4-- r2 | % 11
  c4-- r2 | % 12
  bes,4--\< r2 | % 13
  bes,4-- r2 | % 14
  ees4-- r2 | % 15
  f,4--\! r2 | % 16
  \break
  \time 4/4 \key des \major \tempo "Più mosso" 4 = 131 \mark \default des8->\f des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. | % 17
  aes,8-> aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. | % 18
  aes,8-> aes,8-. aes8-. aes,8-. aes,8-> aes,8-. ees8-. bes,8-. | % 19
  aes,8-> aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. | % 20
  aes,8->\< aes,8-. aes8-. aes,8-. aes,8-> aes,8-. ees8-. bes,8-. | % 21
  aes,8-> aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. \breathe | % 22
  bes,8-> bes,8-. bes8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 23
  aes8->\! aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. | % 24
  \break
  \mark \default des8->\ff des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. | % 25
  des8-> des8-. des8-. des'8-. des8-> aes,8-. des8-. ees8-. | % 26
  ees8-> ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 27
  aes,8-> aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. \breathe | % 28
  bes,8->\> bes,8-. bes8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 29
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. | % 30
  aes8->^\markup { \italic "rit." } aes8-. aes8-. aes8-. aes8-> aes8-. ees8-. bes8-. | % 31
  des8->\!\mp des8-. des8-. des'8-. des8-> aes,8-. des8-. ees8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \minor \tempo "Adagio" 4 = 62 \mark \default aes,1--\p | % 1
  des1-- | % 2
  bes,1-- \breathe | % 3
  ces1-- | % 4
  fes1-- | % 5
  des1-- \breathe | % 6
  ees1-- | % 7
  ees1-- | % 8
  \break
  \mark \default aes,4-.\mp r4 ees4-. r4 | % 9
  des4-. r4 aes,4-. r4 | % 10
  ges4-. r4 des4-. r4 | % 11
  ces'4-. r4 ges4-. r4 | % 12
  fes'4-.\< r4 ces'4-. r4 | % 13
  des'4-. r4 aes4-. r4 | % 14
  ees4-. r4 bes,4-. r4 | % 15
  ees4-.\! r4 bes,4-. r4 | % 16
  \break
  \mark \default aes,4--\mf ces4-- ees4-- bes,4-- | % 17
  des4-- aes,4-- aes,4-- ees4-- | % 18
  ges4-- bes4-- des4-- aes4-- \breathe | % 19
  ces'4-- ges4-- ges4-- des'4-- | % 20
  fes'4--\< aes4-- ces'4-- fes'4-- | % 21
  des'4-- aes4-- aes4-- ees'4-- \breathe | % 22
  ees4-- g4-- bes,4-- fes4-- | % 23
  ees4--\! bes,4-- bes,4-- fes4-- | % 24
  \break
  \mark \default aes,2--\f ees2-- \breathe | % 25
  des2-- aes,2-- | % 26
  ges2-- des2-- | % 27
  ces'2-- ges2-- \breathe | % 28
  fes'2--\> ces'2-- | % 29
  des'2-- aes2-- | % 30
  ees2--^\markup { \italic "rit." } bes,2-- \breathe | % 31
  aes2--\!\mp ees2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key b \major \tempo "Alla marcia" 4 = 108 \mark \default b8-.\mf r8 fis8-. r8 | % 1
  cis8-. r8 gis,8-. r8 | % 2
  fis,8-. r8 cis8-. r8 | % 3
  b,8-. r8 fis,8-. r8 | % 4
  fis8-. r8 cis8-. r8 | % 5
  gis,8-. r8 dis8-. r8 | % 6
  fis8-. r8 cis8-. r8 | % 7
  b,8-. r8 fis,8-. r8 | % 8
  \break
  \key ees \major \mark \default ees8-.\f r8 bes,8-. r8 | % 9
  f8-. r8 c8-. r8 | % 10
  bes,8-. r8 f,8-. r8 | % 11
  ees8-. r8 bes,8-. r8 | % 12
  g8-.\< r8 d8-. r8 | % 13
  aes8-. r8 ees8-. r8 | % 14
  ees8-. r8 bes,8-. r8 | % 15
  ees8-.\! r8 bes,8-. r8 | % 16
  \break
  \key ces \major \tempo "Più mosso" 4 = 116 \mark \default ges8-. r8 des8-. r8 | % 17
  aes,8-. r8 ees8-. r8 | % 18
  ges,8-. r8 des8-. r8 | % 19
  ces8-. r8 ges,8-. r8 | % 20
  ges,8-.\< r8 des8-. r8 | % 21
  ces8-. r8 ges,8-. r8 | % 22
  fes8-. r8 ces8-. r8 | % 23
  ges8-.\! r8 des8-. r8 | % 24
  \break
  \mark \default fes8-.\ff r8 ces8-. r8 | % 25
  ces8-. r8 ges,8-. r8 | % 26
  ges8-. r8 des8-. r8 | % 27
  aes,8-. r8 ees8-. r8 | % 28
  fes8-.\> r8 ces8-. r8 | % 29
  des8-. r8 aes,8-. r8 | % 30
  ges8-.^\markup { \italic "rit." } r8 des8-. r8 | % 31
  ces'8-.\!\mp r8 ges8-. r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 84 \mark \default des'1--\mp | % 1
  aes1-- | % 2
  ges1-- | % 3
  aes,1-- \breathe | % 4
  des1-- | % 5
  aes,1-- | % 6
  ges,1-- | % 7
  aes,1-- \breathe | % 8
  \break
  \mark \default des'4-. r4 aes4-. r4 | % 9
  aes4-. r4 ees4-. r4 | % 10
  ges4-. r4 des4-. r4 | % 11
  aes,4-. r4 ees4-. r4 | % 12
  des4-.\< r4 aes,4-. r4 | % 13
  aes,4-. r4 ees4-. r4 | % 14
  ges,4-. r4 des4-. r4 | % 15
  aes,4-.\! r4 ees4-. r4 | % 16
  \break
  \mark \default des'4--\mf f4-- aes4-- ees'4-- | % 17
  aes4-- ees4-- ees4-- bes4-- | % 18
  ges4-- bes4-- des4-- aes4-- | % 19
  aes,4-- ees4-- ees4-- bes,4-- \breathe | % 20
  des4--\< f4-- aes,4-- ees4-- | % 21
  aes,4-- ees4-- ees4-- bes,4-- | % 22
  ges,4-- bes,4-- des4-- aes,4-- | % 23
  aes,4--\! ees4-- ees4-- bes,4-- \breathe | % 24
  \break
  \mark \default des'2--\f aes2-- | % 25
  aes2-- ees2-- | % 26
  ges2-- des2-- | % 27
  aes,2-- ees2-- \breathe | % 28
  f,2--\> aes,2-- | % 29
  ges,2-- des2-- | % 30
  aes,2--^\markup { \italic "rit." } ees2-- | % 31
  des2--\!\mp aes,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key dis \minor \tempo "Jig tempo" 4. = 44 \mark \default dis4.--\mf ais,4.-- r2. | % 1
  gis4.-- dis4.-- r2. | % 2
  ais,4.-- eis,4.-- r2. | % 3
  dis4.-- ais,4.-- r2. | % 4
  ais4.-- eis4.-- r2. | % 5
  b,4.-- fis,4.-- r2. | % 6
  ais4.-- eis4.-- r2. | % 7
  dis4.-- ais,4.-- r2. | % 8
  \break
  \key bes \minor \mark \default bes,2.\mp bes,4. bes,4. | % 9
  ees4. ees4. ees4. ees4. \breathe | % 10
  f2. f4. f4. | % 11
  bes4. bes4. bes4. bes4. \breathe | % 12
  f2.\< f4. f4. | % 13
  ges,2. ges,4. ges,4. \breathe | % 14
  ees2. ees4. ees4. | % 15
  bes,1.\! \breathe | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4. = 47 \mark \default bes4.--\f f4.-- r2. | % 17
  ces4.-- ges,4.-- r2. | % 18
  bes4.-- f4.-- r2. | % 19
  ees4.-- bes,4.-- r2. | % 20
  bes,4.--\< f,4.-- r2. | % 21
  ees4.-- bes,4.-- r2. | % 22
  aes4.-- ees4.-- r2. | % 23
  bes4.--\! f4.-- r2. | % 24
  \break
  \mark \default aes4.--\mf ees4.-- r2. | % 25
  bes,4.-- f,4.-- r2. | % 26
  bes4.-- f4.-- r2. | % 27
  ces4.-- ges,4.-- r2. | % 28
  aes,4.--\> ees4.-- r2. | % 29
  des4.-- aes,4.-- r2. | % 30
  bes4.--^\markup { \italic "rit." } f4.-- r2. | % 31
  ees4.--\!\mp bes,4.-- r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ces \major \tempo "Easy swing" 4 = 114 \mark \default ces4--\mf ees4-- ges,4-- des4-- | % 1
  ges,4-- des4-- ges4-- aes,4-- | % 2
  ges,4-- bes,4-- des4-- aes,4-- | % 3
  ces4-- ges,4-- ces'4-- des4-- | % 4
  des4-- fes4-- aes,4-- ees4-- \breathe | % 5
  ges4-- des4-- ges4-- aes4-- | % 6
  ges4-- bes4-- des4-- aes4-- | % 7
  ces4-- ges,4-- ces'4-- ges,4-- | % 8
  \break
  \mark \default des4--\mp fes4-- aes,4-- ees4-- | % 9
  ges,4-- des4-- ges4-- aes,4-- \breathe | % 10
  ges,4-- bes,4-- des4-- aes,4-- | % 11
  aes,4-- ees4-- aes4-- bes,4-- | % 12
  des4--\< fes4-- aes,4-- ees4-- | % 13
  ges,4-- des4-- ges4-- aes,4-- | % 14
  ces4-- ees4-- ges,4-- des4-- \breathe | % 15
  ges,4--\! des4-- ges4-- des4-- | % 16
  \break
  \key b \major \mark \default b4--\f dis'4-- fis4-- cis'4-- | % 17
  fis4-- cis4-- fis4-- gis4-- | % 18
  b4-- dis'4-- fis4-- cis'4-- | % 19
  fis4-- cis4-- fis4-- gis4-- \breathe | % 20
  b,4--\< dis4-- fis,4-- cis4-- | % 21
  e4-- b,4-- e'4-- fis4-- | % 22
  cis4-- e4-- gis,4-- dis4-- | % 23
  fis4--\! cis4-- fis4-- cis4-- | % 24
  \break
  \mark \default b,4--\mf dis4-- fis,4-- cis4-- \breathe | % 25
  e4-- b,4-- e'4-- fis4-- | % 26
  fis4-- ais4-- cis4-- gis4-- | % 27
  fis4-- cis4-- fis4-- gis4-- | % 28
  gis4--\> b4-- dis4-- ais4-- | % 29
  cis4-- gis,4-- cis'4-- dis4-- \breathe | % 30
  fis4--^\markup { \italic "rit." } ais4-- cis4-- gis4-- | % 31
  b,4--\!\mp fis,4-- b4-- fis,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key ges \major \tempo "Moderato" 4 = 60 \mark \default ges1~--\p ges4 | % 1
  des1~-- des4 | % 2
  ees1~-- ees4 \breathe | % 3
  bes,1~-- bes,4 | % 4
  ces1~-- ces4 | % 5
  ges,1~-- ges,4 \breathe | % 6
  ces1~-- ces4 | % 7
  des1~-- des4 | % 8
  \break
  \mark \default ges4--\mp bes4-- des4-- aes4-- aes4-- \breathe | % 9
  des4-- aes,4-- aes,4-- ees4-- ees4-- | % 10
  ees4-- ges4-- bes,4-- f4-- f4-- | % 11
  bes,4-- f,4-- f,4-- ces4-- ces4-- \breathe | % 12
  ees4--\< ees4-- ges4-- f4-- f4-- | % 13
  ges4-- des4-- des4-- aes4-- aes4-- | % 14
  ees4-- ees4-- ges4-- f4-- f4-- \breathe | % 15
  des4--\! aes,4-- aes,4-- ees4-- ees4-- | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default ges4--\mf bes4-- des4-- aes4-- aes4-- | % 17
  des4-- aes,4-- aes,4-- ees4-- ees4-- \breathe | % 18
  ees4-- ges4-- bes,4-- f4-- f4-- | % 19
  bes,4-- f,4-- f,4-- ces4-- ces4-- | % 20
  ees4--\< ees4-- ges4-- f4-- f4-- \breathe | % 21
  ges4-- des4-- des4-- aes4-- aes4-- | % 22
  ees4-- ees4-- ges4-- f4-- f4-- | % 23
  des4--\! aes,4-- aes,4-- ees4-- ees4-- \breathe | % 24
  \break
  \mark \default ges4--\f bes4-- des4-- aes4-- aes4-- | % 25
  des4-- aes,4-- aes,4-- ees4-- ees4-- | % 26
  ees4-- ges4-- bes,4-- f4-- f4-- \breathe | % 27
  bes4-- f4-- f4-- ces'4-- ces'4-- | % 28
  ces4--\> ees4-- ges,4-- des4-- des4-- | % 29
  ges,4-- des4-- des4-- aes,4-- aes,4-- \breathe | % 30
  des4--^\markup { \italic "rit." } f4-- aes,4-- ees4-- ees4-- | % 31
  ges,4--\!\mp des4-- des4-- aes,4-- aes,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Moderato" 4 = 88 \mark \default ees1--\mp | % 1
  aes,1-- | % 2
  des,1-- | % 3
  bes,,1-- \breathe | % 4
  ees,1-- | % 5
  aes,1-- | % 6
  des1-- | % 7
  bes,1-- \breathe | % 8
  \break
  \mark \default ees'4-. r4 bes4-. r4 | % 9
  aes4-. r4 ees4-. r4 | % 10
  des4-. r4 aes,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees4-.\< r4 bes,4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  des'4-. r4 aes4-. r4 | % 15
  bes4-.\! r4 f4-. r4 | % 16
  \break
  \mark \default ees'4--\mf ges4-- bes4-- ees'4-- | % 17
  aes4-- ees4-- ees4-- bes4-- | % 18
  des4-- f4-- aes,4-- ees4-- | % 19
  bes,4-- f,4-- f,4-- ces4-- \breathe | % 20
  ees4--\< ges4-- bes,4-- f4-- | % 21
  aes4-- ees4-- ees4-- bes4-- | % 22
  des'4-- f4-- aes4-- ees'4-- | % 23
  bes4--\! f4-- f4-- ces'4-- \breathe | % 24
  \break
  \mark \default ees'2--\f bes2-- | % 25
  aes2-- ees2-- | % 26
  des2-- aes,2-- | % 27
  bes,2-- f,2-- \breathe | % 28
  ees2--\> bes,2-- | % 29
  aes2-- ees2-- | % 30
  bes2--^\markup { \italic "rit." } f2-- | % 31
  ees'2--\!\mp bes2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegro maestoso" 2 = 54 \mark \default ais,4\f ais,2 ais,4 | % 1
  gis,4 gis,4 gis,2 | % 2
  eis4 eis2 eis4 | % 3
  ais4 ais4 ais2 | % 4
  fis2. \breathe fis4 | % 5
  gis,4 gis,4 gis,2 | % 6
  eis,4 eis,2 eis,4 | % 7
  ais,1 | % 8
  \break
  \key des \major \mark \default des2--\mp aes,2-- | % 9
  ees2-- \breathe bes,2-- | % 10
  aes2-- ees2-- | % 11
  des'2-- aes2-- | % 12
  bes2--\< f2-- | % 13
  aes2-- ees2-- | % 14
  des'2-- \breathe aes2-- | % 15
  des'2--\! aes2-- | % 16
  \break
  \key bes \minor \tempo "Più mosso" 2 = 58 \mark \default bes,4--\f des4-- f,4-- c4-- | % 17
  f,4-- c,4-- c,4-- ges,4-- | % 18
  bes,4-- des4-- f,4-- c4-- | % 19
  ees4-- bes,4-- bes,4-- ees4-- \breathe | % 20
  f,4--\< a,4-- c,4-- ges,4-- | % 21
  ges,4-- des,4-- des,4-- aes,4-- | % 22
  ees,4-- ges,4-- bes,,4-- f,4-- | % 23
  f,4--\! c,4-- c,4-- ges,4-- | % 24
  \break
  \mark \default bes,4-.\ff r4 f,4-. r4 | % 25
  ges,4-. r4 des4-. r4 | % 26
  f,4-. r4 c4-. r4 | % 27
  f,4-. r4 c4-. r4 | % 28
  ges,4-.\> r4 des4-. r4 | % 29
  aes,4-. r4 ees4-. r4 | % 30
  f,4-.^\markup { \italic "rit." } r4 c4-. r4 | % 31
  bes,4-.\!\mp r4 f,4-. r4 | % 32
 \bar "|." } }
 } }

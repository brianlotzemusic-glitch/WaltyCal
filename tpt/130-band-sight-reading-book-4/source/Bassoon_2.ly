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
\score { \header { piece = "No. 1" number = "1" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Easy swing" 4 = 102 \mark \default ees,4--\mf g,4-- bes,4-- f,4-- | % 1
  ees,4-- bes,4-- ees,4-- f,4-- | % 2
  ees,4-- g,4-- bes,4-- f,4-- | % 3
  bes,4-- f,4-- bes,4-- c4-- \breathe | % 4
  bes,4-- d,4-- f,4-- c4-- | % 5
  ees,4-- bes,4-- ees,4-- f,4-- | % 6
  bes,4-- d,4-- f,4-- c4-- | % 7
  ees,4-- bes,4-- ees,4-- bes,4-- \breathe | % 8
  \break
  \key aes \major \mark \default aes,4--\mp c4-- ees,4-- bes,4-- | % 9
  aes,4-- ees,4-- aes,4-- bes,4-- | % 10
  c4-- ees,4-- g,4-- des4-- | % 11
  c4-- g,4-- c4-- des4-- \breathe | % 12
  des4--\< f,4-- aes,4-- des4-- | % 13
  aes,4-- ees,4-- aes,4-- bes,4-- | % 14
  des4-- f,4-- aes,4-- des4-- | % 15
  aes,4--\! ees,4-- aes,4-- ees,4-- \breathe | % 16
  \break
  \key ees \major \mark \default g,4--\f bes,4-- d,4-- aes,4-- | % 17
  f,4-- c4-- f,4-- g,4-- | % 18
  aes,4-- c4-- ees,4-- bes,4-- | % 19
  ees,4-- bes,4-- ees,4-- f,4-- \breathe | % 20
  c4--\< ees,4-- g,4-- c4-- | % 21
  c4-- g,4-- c4-- c4-- | % 22
  f,4-- aes,4-- c4-- g,4-- | % 23
  bes,4--\! f,4-- bes,4-- f,4-- \breathe | % 24
  \break
  \mark \default ees,4--\mf g,4-- bes,4-- f,4-- | % 25
  ees,4-- bes,4-- ees,4-- f,4-- | % 26
  ees,4-- g,4-- bes,4-- f,4-- | % 27
  g,4-- d,4-- g,4-- aes,4-- \breathe | % 28
  aes,4--\> c4-- ees,4-- bes,4-- | % 29
  f,4-- c4-- f,4-- g,4-- | % 30
  bes,4--^\markup { \italic "rit." } d,4-- f,4-- c4-- | % 31
  ees,4--\!\mp bes,4-- ees,4-- bes,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \major \tempo "Tempo di valse" 4 = 134 \mark \default c4--\mp r2 | % 1
  c4-- r2 | % 2
  f,4-- r2 | % 3
  g,4-- r2 | % 4
  f,4-- r2 | % 5
  g,4-- r2 | % 6
  g,4-- r2 | % 7
  g,4-- r2 | % 8
  \break
  \key a \minor \mark \default a,4--\mf r2 | % 9
  c4-- r2 | % 10
  d,4-- r2 | % 11
  b,4-- r2 | % 12
  a,4--\< r2 | % 13
  a,4-- r2 | % 14
  a,4-- r2 | % 15
  e,4--\! r2 | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 144 \mark \default g,4--\f r2 | % 17
  e,4-- r2 | % 18
  f,4-- r2 | % 19
  d,4-- r2 | % 20
  g,4--\< r2 | % 21
  g,4-- r2 | % 22
  d,4-- r2 | % 23
  d,4--\! r2 | % 24
  \break
  \mark \default c4\mf c2 | % 25
  f,2 f,4 | % 26
  f,4 f,2 | % 27
  c2 c4 | % 28
  f,2\> f,4 | % 29
  d,2 d,4 \breathe | % 30
  b,2^\markup { \italic "rit." } b,4 | % 31
  c2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \minor \tempo "Adagio" 4 = 70 \mark \default e,2.--\p | % 1
  a,2.-- | % 2
  fis,2.-- \breathe | % 3
  g,2.-- | % 4
  c2.-- | % 5
  a,2.-- \breathe | % 6
  b,2.-- | % 7
  b,2.-- | % 8
  \break
  \mark \default e,4--\mp g,4-- b,4-- \breathe | % 9
  a,4-- e,4-- e,4-- | % 10
  d,4-- fis,4-- a,4-- | % 11
  g,4-- d,4-- d,4-- \breathe | % 12
  c4--\< e,4-- g,4-- | % 13
  c4-- e,4-- e,4-- | % 14
  b,4-- dis,4-- fis,4-- \breathe | % 15
  b,4--\! fis,4-- fis,4-- | % 16
  \break
  \mark \default e,4--\mf g,4-- b,4-- | % 17
  a,4-- e,4-- e,4-- \breathe | % 18
  d,4-- fis,4-- a,4-- | % 19
  g,4-- d,4-- d,4-- | % 20
  c4--\< e,4-- g,4-- \breathe | % 21
  c4-- e,4-- e,4-- | % 22
  b,4-- dis,4-- fis,4-- | % 23
  b,4--\! fis,4-- fis,4-- \breathe | % 24
  \break
  \mark \default e,4--\f g,4-- b,4-- | % 25
  a,4-- e,4-- e,4-- | % 26
  fis,4-- fis,4-- a,4-- \breathe | % 27
  g,4-- d,4-- d,4-- | % 28
  c4--\> e,4-- g,4-- | % 29
  a,4-- e,4-- e,4-- \breathe | % 30
  b,4--^\markup { \italic "rit." } dis,4-- fis,4-- | % 31
  e,4--\!\mp b,4-- b,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro maestoso" 2 = 48 \mark \default bes,2\f bes,2 | % 1
  ees,4 ees,4 ees,2 | % 2
  c2 c2 \breathe | % 3
  d,4 d,4 d,2 | % 4
  ees,2 ees,2 | % 5
  bes,4 bes,4 bes,2 \breathe | % 6
  a,4 a,2. | % 7
  bes,1 | % 8
  \break
  \key d \major \mark \default d,2--\mp a,2-- \breathe | % 9
  d,2-- a,2-- | % 10
  a,2-- e,2-- | % 11
  a,2-- e,2-- \breathe | % 12
  d,2--\< a,2-- | % 13
  g,2-- d,2-- | % 14
  g,2-- d,2-- \breathe | % 15
  d,2--\! a,2-- | % 16
  \break
  \key bes \major \tempo "Più mosso" 2 = 51 \mark \default g,4--\f bes,4-- d,4-- a,4-- | % 17
  c4-- g,4-- g,4-- c4-- | % 18
  f,4-- a,4-- c4-- g,4-- \breathe | % 19
  g,4-- d,4-- d,4-- a,4-- | % 20
  d,4--\< f,4-- a,4-- ees,4-- | % 21
  ees,4-- bes,4-- bes,4-- f,4-- | % 22
  c4-- ees,4-- g,4-- c4-- \breathe | % 23
  f,4--\! c4-- c4-- g,4-- | % 24
  \break
  \mark \default bes,4-.\ff r4 f,4-. r4 | % 25
  g,4-. r4 d,4-. r4 | % 26
  ees,4-. r4 bes,4-. r4 | % 27
  c4-. r4 g,4-. r4 | % 28
  ees,4-.\> r4 bes,4-. r4 | % 29
  c4-. r4 g,4-. r4 | % 30
  f,4-.^\markup { \italic "rit." } r4 c4-. r4 | % 31
  d,4-.\!\mp r4 f,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \minor \tempo "Allegretto" 4 = 88 \mark \default g,1--\mp | % 1
  f,1-- | % 2
  ees,1-- \breathe | % 3
  d,1-- | % 4
  g,1-- | % 5
  a,1-- \breathe | % 6
  g,1-- | % 7
  d,1-- | % 8
  \break
  \mark \default g,4-. r4 d,4-. r4 | % 9
  f,4-. r4 c4-. r4 | % 10
  ees,4-. r4 bes,4-. r4 | % 11
  d,4-. r4 a,4-. r4 | % 12
  g,4-.\< r4 d,4-. r4 | % 13
  a,4-. r4 c4-. r4 | % 14
  g,4-. r4 bes,4-. r4 | % 15
  d,4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default g,4--\mf bes,4-- d,4-- a,4-- | % 17
  f,4-- c4-- c4-- g,4-- | % 18
  ees,4-- g,4-- bes,4-- f,4-- \breathe | % 19
  d,4-- a,4-- a,4-- ees,4-- | % 20
  g,4--\< bes,4-- d,4-- a,4-- | % 21
  a,4-- c4-- c4-- bes,4-- \breathe | % 22
  g,4-- g,4-- bes,4-- a,4-- | % 23
  d,4--\! a,4-- a,4-- ees,4-- | % 24
  \break
  \mark \default g,2--\f d,2-- \breathe | % 25
  f,2-- c2-- | % 26
  ees,2-- bes,2-- | % 27
  d,2-- a,2-- \breathe | % 28
  g,2--\> d,2-- | % 29
  c2-- g,2-- | % 30
  d,2--^\markup { \italic "rit." } a,2-- \breathe | % 31
  g,2--\!\mp d,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Latin groove" 4 = 102 \mark \default a,4.--\mf e,8-. a,4.-- b,8-. | % 1
  f,4.-- c8-. f,4-- g,4-- | % 2
  d,4.-- a,8-. d,4.-- e,8-. | % 3
  a,4.-- e,8-. a,4-- b,4-- \breathe | % 4
  f,4.-- c8-. f,4.-- g,8-. | % 5
  a,4.-- e,8-. a,4-- b,4-- | % 6
  gis,4.-- b,8-. gis,4.-- a,8-. | % 7
  a,4.-- e,8-. a,4-- b,4-- \breathe | % 8
  \break
  \mark \default f,4.--\mp c8-. f,4.-- g,8-. | % 9
  d,4.-- a,8-. d,4-- e,4-- | % 10
  e,4.-- b,8-. e,4.-- f,8-. | % 11
  a,4.-- e,8-. a,4-- b,4-- \breathe | % 12
  f,4.--\< c8-. f,4.-- g,8-. | % 13
  g,4.-- d,8-. g,4-- a,4-- | % 14
  d,4.-- a,8-. d,4.-- e,8-. | % 15
  e,4.--\! b,8-. e,4-- f,4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 110 \mark \default e,4.--\mf b,8-. e,4.-- f,8-. | % 17
  e,4.-- b,8-. e,4-- f,4-- | % 18
  a,4.-- e,8-. a,4.-- b,8-. | % 19
  f,4.-- c8-. f,4-- g,4-- \breathe | % 20
  d,4.--\< a,8-. d,4.-- e,8-. | % 21
  d,4.-- a,8-. d,4-- e,4-- | % 22
  d,4.-- a,8-. d,4.-- e,8-. | % 23
  e,4.--\! b,8-. e,4-- f,4-- \breathe | % 24
  \break
  \mark \default a,4.--\f e,8-. a,4.-- b,8-. | % 25
  e,4.-- b,8-. e,4-- f,4-- | % 26
  e,4.-- b,8-. e,4.-- f,8-. | % 27
  f,4.-- c8-. f,4-- g,4-- \breathe | % 28
  d,4.--\> a,8-. d,4.-- e,8-. | % 29
  d,4.-- a,8-. d,4-- e,4-- | % 30
  e,4.--^\markup { \italic "rit." } b,8-. e,4.-- f,8-. | % 31
  c4.--\!\mp e,8-. c4-- c4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Rock" 4 = 116 \mark \default f,8->\mf f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 1
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. | % 2
  c8-> c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 3
  a,8-> a,8-. a,8-. a,8-. a,8-> c8-. a,8-. bes,8-. \breathe | % 4
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 5
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. | % 6
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. g,8-. f,8-. | % 7
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. \breathe | % 8
  \break
  \key d \minor \mark \default d,8->\mp d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 9
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 10
  c8-> c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 11
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. \breathe | % 12
  d,8->\< d,8-. d,8-. d,8-. d,8-> d,8-. f,8-. e,8-. | % 13
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 14
  f,8-> f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 15
  d,8->\! d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. \breathe | % 16
  \break
  \key f \major \mark \default d,8->\f d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 17
  a,8-> a,8-. a,8-. a,8-. a,8-> e,8-. a,8-. bes,8-. | % 18
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 19
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. \breathe | % 20
  d,8->\< d,8-. d,8-. d,8-. d,8-> d,8-. a,8-. e,8-. | % 21
  a,8-> a,8-. a,8-. a,8-. a,8-> e,8-. a,8-. bes,8-. | % 22
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 23
  c8->\! c8-. c8-. c8-. c8-> g,8-. c8-. c8-. \breathe | % 24
  \break
  \mark \default f,8->\ff f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 25
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 26
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 27
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. \breathe | % 28
  bes,8->\> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 29
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. | % 30
  e,8->^\markup { \italic "rit." } e,8-. e,8-. e,8-. e,8-> e,8-. g,8-. f,8-. | % 31
  f,8->\!\mp f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Moderato" 4 = 74 \mark \default d,1--\p | % 1
  bes,1-- | % 2
  g,1-- \breathe | % 3
  a,1-- | % 4
  f,1-- | % 5
  bes,1-- \breathe | % 6
  g,1-- | % 7
  a,1-- | % 8
  \break
  \mark \default d,4-.\mp r4 a,4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  bes,4-. r4 d,4-. r4 | % 11
  a,4-. r4 e,4-. r4 | % 12
  d,4-.\< r4 a,4-. r4 | % 13
  bes,4-. r4 f,4-. r4 | % 14
  bes,4-. r4 d,4-. r4 | % 15
  a,4-.\! r4 e,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 79 \mark \default d,4--\mf f,4-- a,4-- e,4-- | % 17
  bes,4-- f,4-- f,4-- c4-- | % 18
  bes,4-- bes,4-- d,4-- c4-- \breathe | % 19
  a,4-- e,4-- e,4-- bes,4-- | % 20
  d,4--\< f,4-- a,4-- e,4-- | % 21
  bes,4-- f,4-- f,4-- c4-- \breathe | % 22
  bes,4-- bes,4-- d,4-- c4-- | % 23
  a,4--\! e,4-- e,4-- bes,4-- | % 24
  \break
  \mark \default d,2--\f \breathe a,2-- | % 25
  bes,2-- f,2-- | % 26
  bes,2-- d,2-- \breathe | % 27
  a,2-- e,2-- | % 28
  d,2--\> a,2-- | % 29
  bes,2-- \breathe f,2-- | % 30
  a,2--^\markup { \italic "rit." } e,2-- | % 31
  d,2--\!\mp a,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \major \tempo "Moderato" 4 = 98 \mark \default g,1--\mp | % 1
  e,1-- | % 2
  c1-- | % 3
  d,1-- \breathe | % 4
  g,1-- | % 5
  e,1-- | % 6
  c1-- | % 7
  d,1-- \breathe | % 8
  \break
  \mark \default g,4-. r4 d,4-. r4 | % 9
  e,4-. r4 b,4-. r4 | % 10
  c4-. r4 g,4-. r4 | % 11
  d,4-. r4 a,4-. r4 | % 12
  g,4-.\< r4 d,4-. r4 | % 13
  e,4-. r4 b,4-. r4 | % 14
  c4-. r4 g,4-. r4 | % 15
  d,4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default g,4--\mf b,4-- d,4-- a,4-- | % 17
  e,4-- b,4-- b,4-- fis,4-- | % 18
  c4-- e,4-- g,4-- c4-- | % 19
  d,4-- a,4-- a,4-- e,4-- \breathe | % 20
  g,4--\< b,4-- d,4-- a,4-- | % 21
  e,4-- b,4-- b,4-- fis,4-- | % 22
  c4-- e,4-- g,4-- c4-- | % 23
  d,4--\! a,4-- a,4-- e,4-- \breathe | % 24
  \break
  \mark \default g,2--\f d,2-- | % 25
  e,2-- b,2-- | % 26
  e,2-- g,2-- | % 27
  d,2-- \breathe a,2-- | % 28
  g,2--\> d,2-- | % 29
  c2-- g,2-- | % 30
  d,2--^\markup { \italic "rit." } a,2-- \breathe | % 31
  g,2--\!\mp d,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Allegro moderato" 4 = 114 \mark \default d,2--\mf a,2-- | % 1
  d,2-- a,2-- | % 2
  d,2-- a,2-- | % 3
  a,2-- e,2-- \breathe | % 4
  a,2-- e,2-- | % 5
  d,2-- a,2-- | % 6
  a,2-- e,2-- | % 7
  d,2-- a,2-- \breathe | % 8
  \break
  \key a \major \mark \default a,4-.\mp r4 e,4-. r4 | % 9
  a,4-. r4 e,4-. r4 | % 10
  cis4-. r4 gis,4-. r4 | % 11
  cis4-. r4 gis,4-. r4 | % 12
  d,4-.\< r4 a,4-. r4 | % 13
  a,4-. r4 e,4-. r4 | % 14
  d,4-. r4 a,4-. r4 | % 15
  a,4-.\! r4 e,4-. r4 | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 123 \mark \default fis,2--\mf cis2-- | % 17
  e,2-- b,2-- | % 18
  g,2-- d,2-- | % 19
  d,2-- a,2-- \breathe | % 20
  b,2--\< fis,2-- | % 21
  b,2-- fis,2-- | % 22
  e,2-- b,2-- | % 23
  a,2--\! e,2-- \breathe | % 24
  \break
  \mark \default d,4--\f fis,4-- a,4-- e,4-- | % 25
  d,4-- a,4-- a,4-- e,4-- | % 26
  d,4-- fis,4-- a,4-- e,4-- | % 27
  fis,4-- cis4-- cis4-- g,4-- \breathe | % 28
  g,4--\> b,4-- d,4-- a,4-- | % 29
  e,4-- b,4-- b,4-- fis,4-- | % 30
  a,4--^\markup { \italic "rit." } cis4-- e,4-- b,4-- | % 31
  d,4--\!\mp a,4-- a,4-- e,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \minor \tempo "Moderato" 2 = 52 \mark \default f,2\f f,2 | % 1
  bes,4. bes,4 bes,4. | % 2
  bes,2 bes,2 | % 3
  e,4. e,4 e,4. \breathe | % 4
  f,2 f,2 | % 5
  bes,4. bes,4 bes,4. | % 6
  e,2. e,4 | % 7
  f,1 \breathe | % 8
  \break
  \key c \minor \mark \default c2--\mp g,2-- | % 9
  g,2-- d,2-- | % 10
  c2-- g,2-- | % 11
  f,2-- \breathe c2-- | % 12
  c2--\< g,2-- | % 13
  g,2-- d,2-- | % 14
  c2-- g,2-- \breathe | % 15
  c2--\! g,2-- | % 16
  \break
  \key f \minor \mark \default des4--\f f,4-- aes,4-- des4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- | % 18
  c4-- c4-- ees,4-- des4-- \breathe | % 19
  bes,4-- f,4-- f,4-- c4-- | % 20
  f,4--\< aes,4-- c4-- g,4-- | % 21
  c4-- g,4-- g,4-- des4-- | % 22
  f,4-- f,4-- aes,4-- g,4-- \breathe | % 23
  c4--\! g,4-- g,4-- des4-- | % 24
  \break
  \mark \default f,4-.\ff r4 c4-. r4 | % 25
  bes,4-. r4 f,4-. r4 | % 26
  ees,4-. r4 bes,4-. r4 | % 27
  aes,4-. r4 ees,4-. r4 | % 28
  des4-.\> r4 aes,4-. r4 | % 29
  des4-. r4 f,4-. r4 | % 30
  c4-.^\markup { \italic "rit." } r4 g,4-. r4 | % 31
  aes,4-.\!\mp r4 c4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \minor \tempo "Andante" 4 = 74 \mark \default g,1--\p | % 1
  g,1-- | % 2
  c1-- \breathe | % 3
  f,1-- | % 4
  bes,1-- | % 5
  g,1-- \breathe | % 6
  fis,1-- | % 7
  g,1-- | % 8
  \break
  \key c \minor \mark \default c4-.\mp r4 g,4-. r4 | % 9
  aes,4-. r4 ees,4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  g,4-. r4 d,4-. r4 | % 12
  c4-.\< r4 g,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  f,4-. r4 c4-. r4 | % 15
  c4-.\! r4 g,4-. r4 | % 16
  \break
  \key g \minor \tempo "Più mosso" 4 = 79 \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 17
  f,4-- c4-- c4-- g,4-- | % 18
  g,4-- bes,4-- d,4-- a,4-- \breathe | % 19
  c4-- g,4-- g,4-- c4-- | % 20
  g,4--\< bes,4-- d,4-- a,4-- | % 21
  ees,4-- bes,4-- bes,4-- f,4-- \breathe | % 22
  c4-- ees,4-- g,4-- c4-- | % 23
  d,4--\! a,4-- a,4-- ees,4-- | % 24
  \break
  \mark \default g,4\mf g,4 g,4 g,4 \breathe | % 25
  ees,1 | % 26
  c4 c4 c2 | % 27
  c1 \breathe | % 28
  g,4\> g,4 g,4 g,4 | % 29
  c4 c4 c4 c4 | % 30
  d,2.^\markup { \italic "rit." } \breathe d,4 | % 31
  g,1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Andante" 4 = 60 \mark \default ees,1--\p | % 1
  aes,1-- \breathe | % 2
  c1-- | % 3
  bes,1-- \breathe | % 4
  ees,1-- | % 5
  aes,1-- \breathe | % 6
  f,1-- | % 7
  bes,1-- \breathe | % 8
  \break
  \mark \default ees,4-.\mp r4 bes,4-. r4 | % 9
  aes,4-. r4 ees,4-. r4 | % 10
  ees,4-. r4 g,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  aes,4-. r4 c4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees,4--\mf g,4-- bes,4-- f,4-- | % 17
  aes,4-- ees,4-- ees,4-- bes,4-- \breathe | % 18
  ees,4-- ees,4-- g,4-- f,4-- | % 19
  bes,4-- f,4-- f,4-- c4-- \breathe | % 20
  ees,4--\< g,4-- bes,4-- f,4-- | % 21
  aes,4-- ees,4-- ees,4-- bes,4-- \breathe | % 22
  aes,4-- aes,4-- c4-- bes,4-- | % 23
  bes,4--\! f,4-- f,4-- c4-- \breathe | % 24
  \break
  \mark \default ees,2--\f bes,2-- | % 25
  aes,2-- ees,2-- \breathe | % 26
  c2-- g,2-- | % 27
  bes,2-- f,2-- \breathe | % 28
  ees,2--\> bes,2-- | % 29
  c2-- ees,2-- \breathe | % 30
  bes,2--^\markup { \italic "rit." } f,2-- | % 31
  ees,2--\!\mp bes,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Straight eighths" 4 = 112 \mark \default c8->\mf c8-. c'8-. c8-. c8-> c8-. g,8-. d8-. | % 1
  c8-> c8-. c8-. c'8-. c8-> g,8-. c8-. d8-. | % 2
  f8-> f8-. f8-. f8-. f8-> f8-. c8-. g8-. | % 3
  f8-> f8-. f8-. f8-. f8-> c8-. f8-. g8-. | % 4
  ees8-> ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. \breathe | % 5
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. d'8-. | % 6
  g8-> g8-. g8-. g8-. g8-> g8-. d8-. aes8-. | % 7
  c8-> c8-. c8-. c'8-. c8-> g,8-. c8-. d8-. | % 8
  \break
  \key aes \major \mark \default aes,8->\mp aes,8-. aes8-. aes,8-. aes,8-> aes,8-. ees8-. bes,8-. | % 9
  des8-> des8-. des8-. des'8-. des8-> aes,8-. des8-. ees8-. \breathe | % 10
  aes,8-> aes,8-. aes8-. aes,8-. aes,8-> aes,8-. ees8-. bes,8-. | % 11
  des8-> des8-. des8-. des'8-. des8-> aes,8-. des8-. ees8-. | % 12
  aes,8->\< aes,8-. aes8-. aes,8-. aes,8-> aes,8-. ees8-. bes,8-. | % 13
  aes,8-> aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. | % 14
  des8-> des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. \breathe | % 15
  aes,8->\! aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 120 \mark \default aes8->\f aes8-. aes8-. aes8-. aes8-> aes8-. ees8-. bes8-. | % 17
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. d'8-. | % 18
  aes8-> aes8-. aes8-. aes8-. aes8-> aes8-. ees8-. bes8-. | % 19
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. \breathe | % 20
  f8->\< f8-. f8-. f8-. f8-> f8-. c8-. g8-. | % 21
  c8-> c8-. c8-. c'8-. c8-> g,8-. c8-. d8-. | % 22
  f8-> f8-. f8-. f8-. f8-> f8-. c8-. g8-. | % 23
  g8->\! g8-. g8-. g8-. g8-> d8-. g8-. aes8-. | % 24
  \break
  \mark \default c'8->\ff c'8-. c'8-. c'8-. c'8-> c'8-. g8-. d'8-. \breathe | % 25
  bes8-> bes8-. bes8-. bes8-. bes8-> f8-. bes8-. c'8-. | % 26
  bes8-> bes8-. bes8-. bes8-. bes8-> bes8-. f8-. c'8-. | % 27
  f8-> f8-. f8-. f8-. f8-> c8-. f8-. g8-. | % 28
  aes8->\> aes8-. aes8-. aes8-. aes8-> aes8-. ees8-. bes8-. | % 29
  bes8-> bes8-. bes8-. bes8-. bes8-> f8-. bes8-. c'8-. \breathe | % 30
  g8->^\markup { \italic "rit." } g8-. g8-. g8-. g8-> g8-. d8-. aes8-. | % 31
  c8->\!\mp c8-. c8-. c'8-. c8-> g,8-. c8-. d8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Moderato" 4 = 92 \mark \default d1--\mp | % 1
  g1-- | % 2
  a,1-- | % 3
  g,1-- \breathe | % 4
  d1-- | % 5
  g1-- | % 6
  a,1-- | % 7
  g,1-- \breathe | % 8
  \break
  \mark \default d4-. r4 a,4-. r4 | % 9
  g4-. r4 d4-. r4 | % 10
  a,4-. r4 e4-. r4 | % 11
  g,4-. r4 d4-. r4 | % 12
  d4-.\< r4 a,4-. r4 | % 13
  g4-. r4 d4-. r4 | % 14
  a,4-. r4 e4-. r4 | % 15
  g,4-.\! r4 d4-. r4 | % 16
  \break
  \mark \default d4--\mf fis4-- a,4-- e4-- | % 17
  g4-- d4-- d4-- a4-- | % 18
  a,4-- cis4-- e4-- b,4-- | % 19
  g,4-- d4-- d4-- a,4-- \breathe | % 20
  d4--\< fis4-- a,4-- e4-- | % 21
  g4-- d4-- d4-- a4-- | % 22
  a,4-- cis4-- e4-- b,4-- | % 23
  g,4--\! d4-- d4-- a,4-- \breathe | % 24
  \break
  \mark \default d2--\f a,2-- | % 25
  g2-- d2-- | % 26
  a,2-- e2-- | % 27
  g,2-- \breathe d2-- | % 28
  d2--\> a,2-- | % 29
  g2-- d2-- | % 30
  a2--^\markup { \italic "rit." } e2-- \breathe | % 31
  d'2--\!\mp a2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key a \major \tempo "Alla marcia" 4 = 104 \mark \default a,8-.\mf r8 e,8-. r8 | % 1
  fis,8-. r8 cis,8-. r8 | % 2
  b,,8-. r8 fis,8-. r8 | % 3
  e,8-. r8 b,,8-. r8 | % 4
  a,8-. r8 e,8-. r8 | % 5
  a,8-. r8 e,8-. r8 | % 6
  e,8-. r8 b,,8-. r8 | % 7
  a,8-. r8 e,8-. r8 | % 8
  \break
  \key d \major \mark \default d8-.\f r8 a,8-. r8 | % 9
  d8-. r8 a,8-. r8 | % 10
  e8-. r8 b,8-. r8 | % 11
  e8-. r8 b,8-. r8 | % 12
  fis8-.\< r8 cis8-. r8 | % 13
  g,8-. r8 d8-. r8 | % 14
  d8-. r8 a,8-. r8 | % 15
  d8-.\! r8 a,8-. r8 | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 112 \mark \default e8-. r8 b,8-. r8 | % 17
  a,8-. r8 e8-. r8 | % 18
  d8-. r8 a,8-. r8 | % 19
  b,8-. r8 fis8-. r8 | % 20
  e8-.\< r8 b,8-. r8 | % 21
  a8-. r8 e8-. r8 | % 22
  b8-. r8 fis8-. r8 | % 23
  e'8-.\! r8 b8-. r8 | % 24
  \break
  \mark \default a8-.\ff r8 e8-. r8 | % 25
  fis8-. r8 cis8-. r8 | % 26
  d8-. r8 a,8-. r8 | % 27
  b8-. r8 fis8-. r8 | % 28
  d'8-.\> r8 a8-. r8 | % 29
  b8-. r8 fis8-. r8 | % 30
  e8-.^\markup { \italic "rit." } r8 b,8-. r8 | % 31
  a8-.\!\mp r8 e8-. r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Vivace" 4 = 96 \mark \default f2--\mf c2-- | % 1
  bes2-- f2-- | % 2
  f2-- c2-- | % 3
  bes2-- f2-- \breathe | % 4
  f2-- c2-- | % 5
  c2-- g,2-- | % 6
  c2-- g,2-- | % 7
  f2-- c2-- \breathe | % 8
  \break
  \key d \minor \mark \default a,4-.\mp r4 e4-. r4 | % 9
  d4-. r4 a,4-. r4 | % 10
  g,4-. r4 d4-. r4 | % 11
  c4-. r4 g,4-. r4 | % 12
  f4-.\< r4 c4-. r4 | % 13
  bes4-. r4 f4-. r4 | % 14
  g4-. r4 d4-. r4 | % 15
  d4-.\! r4 a,4-. r4 | % 16
  \break
  \key f \major \mark \default f,2--\mf c,2-- | % 17
  bes,2-- f,2-- | % 18
  g,2-- d,2-- | % 19
  e,2-- g,2-- \breathe | % 20
  f,2--\< c,2-- | % 21
  bes,2-- f,2-- | % 22
  g,2-- d,2-- | % 23
  c2--\! g,2-- \breathe | % 24
  \break
  \mark \default f4--\f a4-- c4-- g4-- | % 25
  bes4-- f4-- f4-- c'4-- | % 26
  f4-- a4-- c4-- g4-- | % 27
  d4-- a,4-- a,4-- e4-- \breathe | % 28
  bes,4--\> d4-- f4-- c4-- | % 29
  g,4-- d4-- d4-- a,4-- | % 30
  c4--^\markup { \italic "rit." } e4-- g,4-- d4-- | % 31
  f4--\!\mp c4-- c4-- g4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 64 \mark \default bes,2.--\p | % 1
  f,2.-- | % 2
  g,2.-- | % 3
  d,2.-- \breathe | % 4
  ees,2.-- | % 5
  bes,,2.-- | % 6
  ees,2.-- | % 7
  f,2.-- \breathe | % 8
  \break
  \mark \default bes4--\mp d'4-- f4-- | % 9
  f4-- c4-- c4-- | % 10
  g,4-- bes,4-- d4-- | % 11
  d4-- a,4-- a,4-- \breathe | % 12
  g4--\< g4-- bes4-- | % 13
  bes4-- f4-- f4-- | % 14
  ees'4-- g4-- bes4-- | % 15
  f4--\! c4-- c4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default bes4--\mf d'4-- f4-- | % 17
  f4-- c4-- c4-- | % 18
  g,4-- bes,4-- d4-- | % 19
  d4-- a,4-- a,4-- \breathe | % 20
  g4--\< g4-- bes4-- | % 21
  bes4-- f4-- f4-- | % 22
  ees'4-- g4-- bes4-- | % 23
  f4--\! c4-- c4-- \breathe | % 24
  \break
  \mark \default bes4--\f d'4-- f4-- | % 25
  f4-- c4-- c4-- | % 26
  g,4-- bes,4-- d4-- | % 27
  d'4-- a4-- a4-- \breathe | % 28
  ees4--\> g4-- bes,4-- | % 29
  bes,4-- f4-- f4-- | % 30
  f4--^\markup { \italic "rit." } a4-- c4-- | % 31
  bes4--\!\mp f4-- f4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Allegro" 4 = 96 \mark \default b,,1--\mp | % 1
  a,1-- | % 2
  g,1-- | % 3
  fis,1-- \breathe | % 4
  b,,1-- | % 5
  a,1-- | % 6
  g,1-- | % 7
  fis,1-- \breathe | % 8
  \break
  \mark \default b,,4-. r4 fis,4-. r4 | % 9
  a,4-. r4 e,4-. r4 | % 10
  g,4-. r4 d,4-. r4 | % 11
  fis,4-. r4 cis,4-. r4 | % 12
  b,,4-.\< r4 fis,4-. r4 | % 13
  a,4-. r4 e,4-. r4 | % 14
  g,4-. r4 d,4-. r4 | % 15
  fis,4-.\! r4 cis,4-. r4 | % 16
  \break
  \mark \default b,,4--\mf d,4-- fis,4-- cis,4-- | % 17
  a,4-- e,4-- e,4-- b,4-- | % 18
  g,4-- b,4-- d,4-- a,4-- | % 19
  fis,4-- cis,4-- cis,4-- g,4-- \breathe | % 20
  b,,4--\< d,4-- fis,4-- cis,4-- | % 21
  a,4-- e,4-- e,4-- b,4-- | % 22
  g,4-- b,4-- d,4-- a,4-- | % 23
  fis,4--\! cis,4-- cis,4-- g,4-- \breathe | % 24
  \break
  \mark \default b,,2--\f fis,2-- | % 25
  a,2-- e,2-- | % 26
  g,2-- d,2-- | % 27
  fis,2-- cis,2-- \breathe | % 28
  b,2--\> fis,2-- | % 29
  e2-- b,2-- | % 30
  fis,2--^\markup { \italic "rit." } cis,2-- | % 31
  b,2--\!\mp fis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Tempo di valse" 4 = 126 \mark \default aes4--\mp r2 | % 1
  c4-- r2 | % 2
  bes4-- r2 | % 3
  aes,4-- r2 | % 4
  aes4-- r2 | % 5
  ees4-- r2 | % 6
  ees4-- r2 | % 7
  ees4-- r2 | % 8
  \break
  \key ees \major \mark \default ees4--\mf r2 | % 9
  g,4-- r2 | % 10
  g,4-- r2 | % 11
  ees,4-- r2 | % 12
  ees,4--\< r2 | % 13
  ees,4-- r2 | % 14
  ees,4-- r2 | % 15
  bes,,4--\! r2 | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 136 \mark \default ees4--\f r2 | % 17
  bes,4-- r2 | % 18
  aes4-- r2 | % 19
  c4-- r2 | % 20
  des4--\< r2 | % 21
  aes,4-- r2 | % 22
  bes,4-- r2 | % 23
  bes,4--\! r2 | % 24
  \break
  \mark \default aes,4\mf aes,2 | % 25
  des4 des4 des4 | % 26
  des2 des4 | % 27
  aes,2 aes,4 | % 28
  des4\> des2 | % 29
  bes,4 bes,2 | % 30
  ees2^\markup { \italic "rit." } ees4 \breathe | % 31
  aes2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. The last section moves up a step: read the new key signature before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Driving rock" 4 = 124 \mark \default e,8->\mf e,8-. e8-. e,8-. e,8-> e,8-. b,,8-. fis,8-. | % 1
  a,8-> a,8-. a,8-. a,8-. a,8-> e,8-. a,8-. b,8-. | % 2
  fis,8-> fis,8-. fis,8-. fis,8-. fis,8-> fis,8-. cis,8-. gis,8-. | % 3
  b,,8-> b,,8-. b,,8-. b,8-. b,,8-> fis,8-. b,,8-. cis,8-. | % 4
  b,,8-> b,,8-. b,8-. b,,8-. b,,8-> b,,8-. fis,8-. cis,8-. \breathe | % 5
  e,8-> e,8-. e,8-. e8-. e,8-> b,,8-. e,8-. fis,8-. | % 6
  b,8-> b,8-. b,8-. b,8-. b,8-> b,8-. fis,8-. cis8-. | % 7
  e,8-> e,8-. e,8-. e8-. e,8-> b,,8-. e,8-. fis,8-. | % 8
  \break
  \mark \default b,8->\mp b,8-. b8-. b,8-. b,8-> b,8-. fis8-. cis8-. | % 9
  e8-> e8-. e8-. e'8-. e8-> b,8-. e8-. fis8-. \breathe | % 10
  b,8-> b,8-. b8-. b,8-. b,8-> b,8-. fis8-. cis8-. | % 11
  b,8-> b,8-. b,8-. b8-. b,8-> fis8-. b,8-. cis8-. | % 12
  cis8->\< cis8-. cis'8-. cis8-. cis8-> cis8-. gis,8-. dis8-. | % 13
  b8-> b8-. b8-. b8-. b8-> fis8-. b8-. cis'8-. | % 14
  e'8-> e'8-. e'8-. e'8-. e'8-> e'8-. b8-. e'8-. \breathe | % 15
  b8->\! b8-. b8-. b8-. b8-> fis8-. b8-. cis'8-. | % 16
  \break
  \mark \default b,8->\f b,8-. b8-. b,8-. b,8-> b,8-. fis8-. cis8-. | % 17
  e8-> e8-. e8-. e'8-. e8-> b,8-. e8-. fis8-. | % 18
  cis8-> cis8-. cis'8-. cis8-. cis8-> cis8-. gis,8-. dis8-. | % 19
  fis8-> fis8-. fis8-. fis8-. fis8-> cis8-. fis8-. gis8-. \breathe | % 20
  b,8->\< b,8-. b8-. b,8-. b,8-> b,8-. fis8-. cis8-. | % 21
  e8-> e8-. e8-. e'8-. e8-> b,8-. e8-. fis8-. | % 22
  fis8-> fis8-. fis8-. fis8-. fis8-> fis8-. cis8-. gis8-. | % 23
  b8->\! b8-. b8-. b8-. b8-> fis8-. b8-. cis'8-. | % 24
  \break
  \key ges \major \mark \default des8->\ff des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. \breathe | % 25
  des8-> des8-. des8-. des'8-. des8-> aes,8-. des8-. ees8-. | % 26
  ees8-> ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 27
  des8-> des8-. des8-. des'8-. des8-> aes,8-. des8-. ees8-. | % 28
  ees8->\> ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 29
  aes8-> aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. \breathe | % 30
  des'8->^\markup { \italic "rit." } des'8-. des'8-. des'8-. des'8-> des'8-. aes8-. ees'8-. | % 31
  ges8->\!\mp ges8-. ges8-. ges8-. ges8-> des8-. ges8-. aes8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \major \tempo "Adagio" 4 = 58 \mark \default f2.--\pp | % 1
  c2.-- | % 2
  a,2.-- \breathe | % 3
  c2.-- | % 4
  f2.-- | % 5
  g2.-- \breathe | % 6
  c2.-- | % 7
  f2.-- | % 8
  \break
  \key d \minor \mark \default d'4--\p r2 | % 9
  f4-- r2 | % 10
  g4-- r2 | % 11
  e4-- r2 | % 12
  d'4--\< r2 | % 13
  f4-- r2 | % 14
  g4-- r2 | % 15
  a,4--\! r2 | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 62 \mark \default c4-.\mp r4 g,4-. | % 17
  a,4-. r4 e4-. | % 18
  a,4-. r4 e4-. | % 19
  g,4-. r4 d4-. | % 20
  c4-.\< r4 g,4-. | % 21
  c4-. r4 g,4-. | % 22
  d4-. r4 a,4-. | % 23
  c'4-.\! r4 g4-. | % 24
  \break
  \mark \default f2.--\p | % 25
  g2.-- | % 26
  c2.-- \breathe | % 27
  c2.-- | % 28
  d2.--\> | % 29
  g,2.-- | % 30
  c2.--^\markup { \italic "rit." } \breathe | % 31
  f2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Moderato" 4 = 56 \mark \default bes,2.--\p | % 1
  g,2.-- | % 2
  ees,2.-- \breathe | % 3
  f,2.-- | % 4
  bes,2.-- | % 5
  g,2.-- \breathe | % 6
  ees,2.-- | % 7
  f,2.-- | % 8
  \break
  \mark \default bes4--\mp d'4-- f4-- \breathe | % 9
  g4-- d4-- d4-- | % 10
  ees4-- g4-- bes,4-- | % 11
  f4-- c4-- c4-- \breathe | % 12
  bes,4--\< d4-- f4-- | % 13
  g4-- d4-- d4-- | % 14
  ees4-- g4-- bes,4-- \breathe | % 15
  f4--\! c4-- c4-- | % 16
  \break
  \mark \default bes4--\mf d'4-- f4-- | % 17
  g4-- d4-- d4-- \breathe | % 18
  ees4-- g4-- bes,4-- | % 19
  f4-- c4-- c4-- | % 20
  bes,4--\< d4-- f4-- \breathe | % 21
  g4-- d4-- d4-- | % 22
  ees4-- g4-- bes,4-- | % 23
  f4--\! c4-- c4-- \breathe | % 24
  \break
  \mark \default bes4--\f d'4-- f4-- | % 25
  g4-- d4-- d4-- | % 26
  ees4-- g4-- bes,4-- \breathe | % 27
  f4-- c4-- c4-- | % 28
  bes,4--\> d4-- f4-- | % 29
  g,4-- d4-- d4-- \breathe | % 30
  f4--^\markup { \italic "rit." } a4-- c4-- | % 31
  bes,4--\!\mp f4-- f4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 118 \mark \default ees'2--\mf bes2-- | % 1
  bes2-- f2-- | % 2
  c2-- g,2-- | % 3
  bes,2-- f2-- | % 4
  ees2-- \breathe bes,2-- | % 5
  bes2-- f2-- | % 6
  bes2-- f2-- | % 7
  ees2-- bes,2-- | % 8
  \break
  \key g \major \mark \default g4-.\mp r4 d4-. r4 | % 9
  d'4-. r4 a4-. r4 | % 10
  e4-. r4 b,4-. r4 | % 11
  d4-. r4 a,4-. r4 | % 12
  g4-.\< r4 d4-. r4 | % 13
  b4-. r4 fis4-. r4 | % 14
  c4-. r4 g,4-. r4 | % 15
  g,4-.\! r4 d4-. r4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 127 \mark \default ees2--\mf bes,2-- | % 17
  f2-- c2-- | % 18
  bes,2-- f2-- | % 19
  bes,2-- f2-- | % 20
  ees2--\< bes,2-- \breathe | % 21
  c2-- g,2-- | % 22
  f2-- c2-- | % 23
  bes2--\! f2-- | % 24
  \break
  \mark \default bes,,4--\f d,4-- f,4-- c,4-- | % 25
  ees,4-- bes,,4-- bes,,4-- f,4-- \breathe | % 26
  f,4-- aes,4-- c,4-- g,4-- | % 27
  bes,4-- f,4-- f,4-- c4-- | % 28
  c4--\> ees4-- g,4-- d4-- | % 29
  f,4-- c,4-- c,4-- g,4-- | % 30
  bes,4--^\markup { \italic "rit." } d4-- f,4-- c4-- \breathe | % 31
  ees,4--\!\mp bes,,4-- bes,,4-- f,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key cis \minor \tempo "Allegro" 4 = 92 \mark \default cis'1--\mp | % 1
  a1-- | % 2
  fis1-- | % 3
  gis,1-- \breathe | % 4
  cis1-- | % 5
  a1-- | % 6
  fis1-- | % 7
  gis1-- \breathe | % 8
  \break
  \mark \default cis'4-. r4 gis4-. r4 | % 9
  a4-. r4 e4-. r4 | % 10
  fis4-. r4 cis4-. r4 | % 11
  gis,4-. r4 dis4-. r4 | % 12
  cis4-.\< r4 gis,4-. r4 | % 13
  a4-. r4 e4-. r4 | % 14
  fis4-. r4 cis4-. r4 | % 15
  gis4-.\! r4 dis4-. r4 | % 16
  \break
  \mark \default cis'4--\mf e'4-- gis4-- dis'4-- | % 17
  a4-- e4-- e4-- b4-- | % 18
  fis4-- a4-- cis4-- gis4-- | % 19
  gis,4-- dis4-- dis4-- a,4-- \breathe | % 20
  cis4--\< e4-- gis,4-- dis4-- | % 21
  a4-- e4-- e4-- b4-- | % 22
  fis4-- a4-- cis4-- gis4-- | % 23
  gis4--\! dis4-- dis4-- a4-- \breathe | % 24
  \break
  \mark \default cis2--\f gis,2-- | % 25
  a2-- e2-- | % 26
  fis2-- cis2-- | % 27
  gis,2-- \breathe dis2-- | % 28
  cis2--\> gis,2-- | % 29
  fis2-- cis2-- | % 30
  gis2--^\markup { \italic "rit." } dis2-- \breathe | % 31
  cis'2--\!\mp gis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 106 \mark \default des4--\mf f4-- aes,4-- ees4-- | % 1
  ges4-- des4-- ges4-- aes4-- | % 2
  des4-- f4-- aes,4-- ees4-- | % 3
  ges4-- des4-- ges4-- aes4-- \breathe | % 4
  des'4-- f4-- aes4-- ees'4-- | % 5
  ees'4-- bes4-- ees'4-- ees'4-- | % 6
  aes4-- c'4-- ees4-- bes4-- | % 7
  des4-- aes,4-- des'4-- aes,4-- \breathe | % 8
  \break
  \key ges \major \mark \default ges4--\mp bes4-- des4-- aes4-- | % 9
  ges4-- des4-- ges4-- aes4-- | % 10
  ces4-- ees4-- ges4-- des4-- | % 11
  aes,4-- ees4-- aes4-- bes,4-- \breathe | % 12
  des4--\< f4-- aes,4-- ees4-- | % 13
  des4-- aes,4-- des'4-- ees4-- | % 14
  ees4-- ges4-- bes,4-- f4-- | % 15
  ges4--\! des4-- ges4-- des4-- \breathe | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 114 \mark \default bes4--\f des'4-- f4-- c'4-- | % 17
  ges4-- des4-- ges4-- aes4-- | % 18
  aes,4-- c4-- ees4-- bes,4-- | % 19
  aes,4-- ees4-- aes4-- bes,4-- | % 20
  bes,4--\< des4-- f4-- c4-- \breathe | % 21
  ges4-- des4-- ges4-- aes4-- | % 22
  ees'4-- ges4-- bes4-- ees'4-- | % 23
  aes4--\! ees4-- aes4-- ees4-- | % 24
  \break
  \mark \default des4--\mf f4-- aes,4-- ees4-- | % 25
  bes4-- f4-- bes4-- c'4-- \breathe | % 26
  ees4-- ges4-- bes,4-- f4-- | % 27
  aes,4-- ees4-- aes4-- bes,4-- | % 28
  bes,4--\> des4-- f4-- c4-- | % 29
  ees4-- bes,4-- ees'4-- f4-- | % 30
  aes4--^\markup { \italic "rit." } c'4-- ees4-- bes4-- \breathe | % 31
  des4--\!\mp aes,4-- des'4-- aes,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \minor \tempo "Waltz" 4 = 114 \mark \default bes4--\mp r2 | % 1
  aes,4-- r2 | % 2
  aes4-- r2 | % 3
  c4-- r2 | % 4
  bes4-- r2 | % 5
  c4-- r2 | % 6
  f4-- r2 | % 7
  f4-- r2 | % 8
  \break
  \key ees \minor \mark \default ees4--\mf r2 | % 9
  ees4-- r2 | % 10
  bes,4-- r2 | % 11
  ges4-- r2 | % 12
  ges4--\< r2 | % 13
  ees4-- r2 | % 14
  aes4-- r2 | % 15
  bes,4--\! r2 | % 16
  \break
  \key bes \minor \mark \default bes,4--\f r2 | % 17
  bes,4-- r2 | % 18
  bes,4-- r2 | % 19
  des,4-- r2 | % 20
  f,4--\< r2 | % 21
  f,4-- r2 | % 22
  ees,4-- r2 | % 23
  c,4--\! r2 | % 24
  \break
  \mark \default bes,2\mf bes,4 | % 25
  a,4 a,4 a,4 | % 26
  ges,2. | % 27
  ees,2. | % 28
  ges,2.\> | % 29
  aes,2. \breathe | % 30
  f,2^\markup { \italic "rit." } f,4 | % 31
  bes,,2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Andante" 4 = 76 \mark \default c,1--\p | % 1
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
  aes4-.\< r4 ees4-. r4 | % 13
  f4-. r4 c4-. r4 | % 14
  g,4-. r4 d4-. r4 | % 15
  g,4-.\! r4 d4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 82 \mark \default c4--\mf ees4-- g,4-- d4-- | % 17
  f4-- c4-- c4-- g4-- | % 18
  bes,4-- d4-- f4-- c4-- | % 19
  ees4-- bes,4-- bes,4-- f4-- \breathe | % 20
  aes4--\< c'4-- ees4-- bes4-- | % 21
  f4-- c4-- c4-- g4-- | % 22
  g,4-- b,4-- d4-- aes,4-- | % 23
  g,4--\! d4-- d4-- aes,4-- \breathe | % 24
  \break
  \mark \default c2--\f g,2-- | % 25
  f2-- c2-- | % 26
  bes,2-- f2-- | % 27
  ees2-- \breathe bes,2-- | % 28
  aes2--\> ees2-- | % 29
  f2-- c2-- | % 30
  g2--^\markup { \italic "rit." } d2-- \breathe | % 31
  c'2--\!\mp g2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key aes \major \tempo "Allegretto" 4 = 86 \mark \default aes,1--\mp | % 1
  des1-- | % 2
  ees1-- | % 3
  des1-- \breathe | % 4
  aes,1-- | % 5
  des1-- | % 6
  ees1-- | % 7
  des1-- \breathe | % 8
  \break
  \mark \default aes,4-. r4 ees4-. r4 | % 9
  des4-. r4 aes,4-. r4 | % 10
  ees4-. r4 bes,4-. r4 | % 11
  des4-. r4 aes,4-. r4 | % 12
  aes,4-.\< r4 ees4-. r4 | % 13
  des4-. r4 aes,4-. r4 | % 14
  ees4-. r4 bes,4-. r4 | % 15
  des4-.\! r4 aes,4-. r4 | % 16
  \break
  \mark \default aes,4--\mf c4-- ees4-- bes,4-- | % 17
  des4-- aes,4-- aes,4-- ees4-- | % 18
  ees4-- g4-- bes,4-- f4-- | % 19
  des4-- aes,4-- aes,4-- ees4-- \breathe | % 20
  aes,4--\< c4-- ees4-- bes,4-- | % 21
  des4-- aes,4-- aes,4-- ees4-- | % 22
  ees4-- g4-- bes,4-- f4-- | % 23
  des4--\! aes,4-- aes,4-- ees4-- \breathe | % 24
  \break
  \mark \default aes2--\f ees2-- | % 25
  des'2-- aes2-- | % 26
  ees2-- bes,2-- | % 27
  des'2-- \breathe aes2-- | % 28
  c'2--\> ees'2-- | % 29
  des'2-- aes2-- | % 30
  ees2--^\markup { \italic "rit." } bes,2-- \breathe | % 31
  aes,2--\!\mp ees2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Andante" 4 = 72 \mark \default f,1--\p | % 1
  c1-- | % 2
  des1-- \breathe | % 3
  f,1-- | % 4
  aes,1-- | % 5
  ees,1-- \breathe | % 6
  c,1-- | % 7
  f,1-- | % 8
  \break
  \key aes \major \mark \default aes,4-.\mp r4 ees4-. r4 | % 9
  bes,4-. r4 f4-. r4 | % 10
  ees4-. r4 bes,4-. r4 | % 11
  aes4-. r4 ees4-. r4 | % 12
  f4-.\< r4 c4-. r4 | % 13
  ees4-. r4 bes,4-. r4 | % 14
  aes4-. r4 ees4-. r4 | % 15
  aes4-.\! r4 ees4-. r4 | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 77 \mark \default c4--\f e4-- g,4-- des4-- | % 17
  c4-- g,4-- g,4-- des4-- | % 18
  f4-- aes4-- c4-- g4-- \breathe | % 19
  des4-- aes,4-- aes,4-- ees4-- | % 20
  aes,4--\< c4-- ees4-- bes,4-- | % 21
  ees4-- bes,4-- bes,4-- f4-- \breathe | % 22
  bes,4-- des4-- f4-- c4-- | % 23
  c4--\! g,4-- g,4-- des4-- | % 24
  \break
  \mark \default f,2\mf f,2 \breathe | % 25
  c4 c4 c2 | % 26
  des2. des4 | % 27
  f,4 f,4 f,2 \breathe | % 28
  des,2\> des,2 | % 29
  ees,2 ees,2 | % 30
  c,2.^\markup { \italic "rit." } c,4 \breathe | % 31
  f,1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Allegro moderato" 4 = 116 \mark \default gis,2--\mf dis,2-- | % 1
  e,2-- b,,2-- | % 2
  dis2-- ais,2-- | % 3
  dis2-- ais,2-- | % 4
  gis,2-- \breathe dis,2-- | % 5
  e,2-- b,,2-- | % 6
  dis,2-- ais,,2-- | % 7
  gis,2-- dis,2-- | % 8
  \break
  \mark \default dis4-.\mp r4 ais,4-. r4 | % 9
  dis4-. r4 ais,4-. r4 | % 10
  e4-. r4 b,4-. r4 | % 11
  cis4-. r4 gis,4-. r4 | % 12
  dis4-.\< r4 ais,4-. r4 | % 13
  e4-. r4 b,4-. r4 | % 14
  cis4-. r4 gis,4-. r4 | % 15
  dis4-.\! r4 ais,4-. r4 | % 16
  \break
  \key aes \minor \mark \default ees2--\mf bes,2-- | % 17
  ees2-- bes,2-- | % 18
  aes2-- ees2-- | % 19
  fes2-- ces2-- | % 20
  ges2--\< \breathe des2-- | % 21
  ges2-- des2-- | % 22
  des2-- aes,2-- | % 23
  ees2--\! bes,2-- | % 24
  \break
  \mark \default aes,4--\f ces4-- ees,4-- bes,4-- \breathe | % 25
  fes,4-- ces,4-- ces,4-- ges,4-- | % 26
  ees4-- g,4-- bes,4-- fes4-- | % 27
  ees4-- bes,4-- bes,4-- fes4-- | % 28
  fes4--\> aes,4-- ces4-- fes4-- | % 29
  ges,4-- des,4-- des,4-- aes,4-- \breathe | % 30
  ees,4--^\markup { \italic "rit." } g,4-- bes,,4-- fes,4-- | % 31
  aes,4--\!\mp ees,4-- ees,4-- bes,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key ges \major \tempo "Allegretto" 4. = 38 \mark \default ges4.--\mf des4.-- r2. | % 1
  ees4.-- bes,4.-- r2. | % 2
  aes,4.-- ees4.-- r2. | % 3
  des4.-- aes,4.-- r2. | % 4
  ges4.-- des4.-- r2. | % 5
  ees4.-- bes,4.-- r2. | % 6
  des4.-- aes,4.-- r2. | % 7
  ges4.-- des4.-- r2. | % 8
  \break
  \mark \default ces4.\mp ces4. ces4. ces4. | % 9
  ges,2. \breathe ges,2. | % 10
  des4. des4. des4. des4. \breathe | % 11
  ces2. ces2. | % 12
  ees4.\< ees4. ees4. ees4. \breathe | % 13
  des2. des2. | % 14
  ges,4. ges,4. ges,4. ges,4. \breathe | % 15
  des,1.\! | % 16
  \break
  \key fis \major \tempo "Più mosso" 4. = 41 \mark \default fis4.--\f cis4.-- r2. | % 17
  fis4.-- cis4.-- r2. | % 18
  b4.-- fis4.-- r2. | % 19
  gis4.-- dis4.-- r2. | % 20
  cis4.--\< gis,4.-- r2. | % 21
  fis4.-- cis4.-- r2. | % 22
  gis4.-- dis4.-- r2. | % 23
  cis'4.--\! gis4.-- r2. | % 24
  \break
  \mark \default fis4.--\mf cis4.-- r2. | % 25
  ais4.-- eis4.-- r2. | % 26
  cis'4.-- gis4.-- r2. | % 27
  fis4.-- cis4.-- r2. | % 28
  b4.--\> fis4.-- r2. | % 29
  gis4.-- dis4.-- r2. | % 30
  cis4.--^\markup { \italic "rit." } gis,4.-- r2. | % 31
  fis4.--\!\mp cis4.-- r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Adagio" 4 = 76 \mark \default ees1--\p | % 1
  ces1-- | % 2
  aes,1-- \breathe | % 3
  bes,1-- | % 4
  ees1-- | % 5
  ces1-- \breathe | % 6
  aes,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default ees4-.\mp r4 bes,4-. r4 | % 9
  ces4-. r4 ges,4-. r4 | % 10
  aes,4-. r4 ees,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees4-.\< r4 bes,4-. r4 | % 13
  ces4-. r4 ges,4-. r4 | % 14
  aes,4-. r4 ees,4-. r4 | % 15
  bes,,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees4--\mf ges,4-- bes,4-- ees4-- | % 17
  ces4-- ges,4-- ges,4-- des4-- | % 18
  aes,4-- ces4-- ees,4-- bes,4-- \breathe | % 19
  bes,4-- f,4-- f,4-- ces4-- | % 20
  ees4--\< ges,4-- bes,4-- ees4-- | % 21
  ces4-- ges,4-- ges,4-- des4-- \breathe | % 22
  aes,4-- ces4-- ees,4-- bes,4-- | % 23
  bes,,4--\! f,4-- f,4-- ces,4-- | % 24
  \break
  \mark \default ees2--\f bes,2-- \breathe | % 25
  ces2-- ges2-- | % 26
  aes,2-- ees2-- | % 27
  bes,2-- f2-- \breathe | % 28
  ees2--\> bes,2-- | % 29
  ces2-- ges2-- | % 30
  bes2--^\markup { \italic "rit." } f2-- \breathe | % 31
  ees'2--\!\mp bes2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \minor \tempo "Moderato waltz" 4 = 122 \mark \default fis4--\mp r2 | % 1
  gis,4-- r2 | % 2
  cis4-- r2 | % 3
  a,4-- r2 | % 4
  cis4-- r2 | % 5
  gis,4-- r2 | % 6
  cis4-- r2 | % 7
  cis4-- r2 | % 8
  \break
  \key d \major \mark \default d,4--\mf r2 | % 9
  fis,4-- r2 | % 10
  e,4-- r2 | % 11
  e,4-- r2 | % 12
  d4--\< r2 | % 13
  e,4-- r2 | % 14
  d4-- r2 | % 15
  a,4--\! r2 | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4 = 131 \mark \default cis4--\f r2 | % 17
  gis,4-- r2 | % 18
  fis4-- r2 | % 19
  a,4-- r2 | % 20
  b,4--\< r2 | % 21
  cis4-- r2 | % 22
  b4-- r2 | % 23
  gis4--\! r2 | % 24
  \break
  \mark \default fis4\mf fis4 fis4 | % 25
  d2. | % 26
  cis4 cis4 cis4 | % 27
  fis2. | % 28
  d2\> d4 | % 29
  e2 e4 | % 30
  cis2^\markup { \italic "rit." } \breathe cis4 | % 31
  fis2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 88 \mark \default des,1--\mp | % 1
  ges,1-- | % 2
  aes,1-- | % 3
  ges,1-- \breathe | % 4
  des,1-- | % 5
  ges,1-- | % 6
  aes,1-- | % 7
  ges,1-- \breathe | % 8
  \break
  \mark \default des4-. r4 aes,4-. r4 | % 9
  ges4-. r4 des4-. r4 | % 10
  aes4-. r4 ees4-. r4 | % 11
  ges4-. r4 des4-. r4 | % 12
  des4-.\< r4 aes,4-. r4 | % 13
  ges4-. r4 des4-. r4 | % 14
  aes4-. r4 ees4-. r4 | % 15
  ges4-.\! r4 des4-. r4 | % 16
  \break
  \mark \default des4--\mf f4-- aes,4-- ees4-- | % 17
  ges4-- des4-- des4-- aes4-- | % 18
  aes4-- c'4-- ees4-- bes4-- | % 19
  ges4-- des4-- des4-- aes4-- \breathe | % 20
  des4--\< f4-- aes,4-- ees4-- | % 21
  ges4-- des4-- des4-- aes4-- | % 22
  aes4-- c'4-- ees4-- bes4-- | % 23
  ges4--\! des4-- des4-- aes4-- \breathe | % 24
  \break
  \mark \default des2--\f aes,2-- | % 25
  ges2-- des2-- | % 26
  aes2-- ees2-- | % 27
  ges2-- \breathe des2-- | % 28
  des2--\> aes,2-- | % 29
  ges2-- des2-- | % 30
  aes2--^\markup { \italic "rit." } ees2-- \breathe | % 31
  des'2--\!\mp aes2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \minor \tempo "Maestoso" 2 = 46 \mark \default bes,,4\f bes,,4 bes,,2 | % 1
  ees,4. ees,4 ees,4. | % 2
  f,4 f,4 f,4 f,4 | % 3
  ges,4. ges,4 ges,4. \breathe | % 4
  des4 des4 des2 | % 5
  ees4. ees4 ees4. | % 6
  f,4. f,4 f,4. | % 7
  bes,,1 \breathe | % 8
  \break
  \mark \default f,2--\mp c,2-- | % 9
  bes,2-- f,2-- | % 10
  ges,2-- des,2-- | % 11
  ges,2-- \breathe bes,2-- | % 12
  f,2--\< c,2-- | % 13
  bes,2-- f,2-- | % 14
  ges,2-- des,2-- \breathe | % 15
  a,2--\! c2-- | % 16
  \break
  \key ais \minor \tempo "Più mosso" 2 = 49 \mark \default ais4--\f cis'4-- eis4-- bis4-- | % 17
  eis4-- bis,4-- bis,4-- fis4-- | % 18
  ais,4-- cis4-- eis4-- bis,4-- \breathe | % 19
  gisis,4-- bis,4-- bis,4-- ais,4-- | % 20
  ais,4--\< cis4-- eis4-- bis,4-- | % 21
  dis4-- ais,4-- ais,4-- eis4-- | % 22
  dis4-- fis4-- ais,4-- eis4-- \breathe | % 23
  eis4--\! bis,4-- bis,4-- fis4-- | % 24
  \break
  \mark \default ais,4-.\ff r4 eis4-. r4 | % 25
  dis4-. r4 ais,4-. r4 | % 26
  eis4-. r4 bis,4-. r4 | % 27
  fis4-. r4 cis4-. r4 | % 28
  dis4-.\> r4 ais,4-. r4 | % 29
  gis4-. r4 dis4-. r4 | % 30
  eis4-.^\markup { \italic "rit." } r4 bis,4-. r4 | % 31
  ais,4-.\!\mp r4 eis4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \major \tempo "Adagio" 4 = 62 \mark \default b,1--\p | % 1
  gis,1-- | % 2
  cis1-- \breathe | % 3
  fis,1-- | % 4
  fis,1-- | % 5
  b,1-- \breathe | % 6
  fis,1-- | % 7
  b,,1-- | % 8
  \break
  \mark \default fis4-.\mp r4 cis4-. r4 | % 9
  fis4-. r4 cis4-. r4 | % 10
  gis4-. r4 dis4-. r4 | % 11
  dis4-. r4 ais,4-. r4 | % 12
  fis4-.\< r4 cis4-. r4 | % 13
  gis4-. r4 dis4-. r4 | % 14
  cis4-. r4 gis,4-. r4 | % 15
  fis4-.\! r4 cis4-. r4 | % 16
  \break
  \key ces \major \mark \default ges,4--\f bes,4-- des,4-- aes,4-- | % 17
  ges,4-- des,4-- des,4-- aes,4-- | % 18
  ges,4-- bes,4-- des,4-- aes,4-- \breathe | % 19
  fes,4-- ces,4-- ces,4-- ges,4-- | % 20
  fes,4--\< aes,4-- ces,4-- ges,4-- | % 21
  des4-- aes,4-- aes,4-- ees4-- \breathe | % 22
  des4-- fes4-- aes,4-- ees4-- | % 23
  ges,4--\! des,4-- des,4-- aes,4-- | % 24
  \break
  \mark \default ces2.\mf \breathe ces4 | % 25
  des8 des4 des4 des4. | % 26
  ges2 ges2 | % 27
  aes8 aes4 aes4 aes4. \breathe | % 28
  fes2\> fes2 | % 29
  des2 des2 | % 30
  ges2.^\markup { \italic "rit." } \breathe ges4 | % 31
  ces1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key e \major \tempo "Moderato" 4 = 72 \mark \default e1~--\p e4 | % 1
  b,1~-- b,4 | % 2
  cis1~-- cis4 \breathe | % 3
  gis,1~-- gis,4 | % 4
  a,1~-- a,4 | % 5
  e,1~-- e,4 \breathe | % 6
  a,1~-- a,4 | % 7
  b,1~-- b,4 | % 8
  \break
  \mark \default e4--\mp gis4-- b,4-- fis4-- fis4-- \breathe | % 9
  b4-- fis4-- fis4-- cis'4-- cis'4-- | % 10
  cis'4-- e'4-- gis4-- dis'4-- dis'4-- | % 11
  gis4-- dis4-- dis4-- a4-- a4-- \breathe | % 12
  a,4--\< cis4-- e4-- b,4-- b,4-- | % 13
  e4-- b,4-- b,4-- fis4-- fis4-- | % 14
  a4-- cis'4-- e4-- b4-- b4-- \breathe | % 15
  b4--\! fis4-- fis4-- cis'4-- cis'4-- | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default e4--\mf gis4-- b,4-- fis4-- fis4-- | % 17
  b4-- fis4-- fis4-- cis'4-- cis'4-- \breathe | % 18
  cis'4-- e'4-- gis4-- dis'4-- dis'4-- | % 19
  gis4-- dis4-- dis4-- a4-- a4-- | % 20
  a,4--\< cis4-- e4-- b,4-- b,4-- \breathe | % 21
  e4-- b,4-- b,4-- fis4-- fis4-- | % 22
  a4-- cis'4-- e4-- b4-- b4-- | % 23
  b4--\! fis4-- fis4-- cis'4-- cis'4-- \breathe | % 24
  \break
  \mark \default e4--\f gis4-- b,4-- fis4-- fis4-- | % 25
  b4-- fis4-- fis4-- cis'4-- cis'4-- | % 26
  cis4-- e4-- gis,4-- dis4-- dis4-- \breathe | % 27
  gis4-- dis4-- dis4-- a4-- a4-- | % 28
  a,4--\> cis4-- e4-- b,4-- b,4-- | % 29
  e4-- b,4-- b,4-- fis4-- fis4-- \breathe | % 30
  b,4--^\markup { \italic "rit." } dis4-- fis4-- cis4-- cis4-- | % 31
  e4--\!\mp b,4-- b,4-- fis4-- fis4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Moderato" 4 = 82 \mark \default aes,1--\mp | % 1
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
  \mark \default aes,2--\f ees,2-- | % 25
  ees,2-- bes,,2-- | % 26
  des2-- aes,2-- | % 27
  ees,2-- \breathe bes,,2-- | % 28
  aes,2--\> ees,2-- | % 29
  des2-- aes,2-- | % 30
  ees,2--^\markup { \italic "rit." } bes,,2-- \breathe | % 31
  aes,2--\!\mp ees,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Adagio" 4 = 60 \mark \default ees2.--\pp | % 1
  ees2.-- | % 2
  aes2.-- \breathe | % 3
  ees2.-- | % 4
  bes,2.-- | % 5
  ees2.-- \breathe | % 6
  bes2.-- | % 7
  ees2.-- | % 8
  \break
  \key bes \major \mark \default bes,,4--\p r2 | % 9
  d,4-- r2 | % 10
  c,4-- r2 | % 11
  c,4-- r2 | % 12
  bes,4--\< r2 | % 13
  bes,4-- r2 | % 14
  ees4-- r2 | % 15
  f,4--\! r2 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 64 \mark \default c'4-.\mp r4 g4-. | % 17
  aes4-. r4 ees4-. | % 18
  bes,4-. r4 f4-. | % 19
  bes,4-. r4 f4-. | % 20
  ees4-.\< r4 bes,4-. | % 21
  c4-. r4 g,4-. | % 22
  f4-. r4 c4-. | % 23
  bes4-.\! r4 f4-. | % 24
  \break
  \mark \default ees2.--\p | % 25
  ees2.-- | % 26
  bes,2.-- \breathe | % 27
  c2.-- | % 28
  aes,2.--\> | % 29
  f,2.-- | % 30
  bes,2.--^\markup { \italic "rit." } \breathe | % 31
  ees,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ges \major \tempo "Tempo di valse" 4 = 128 \mark \default ges4--\mp r2 | % 1
  aes,4-- r2 | % 2
  des4-- r2 | % 3
  bes,4-- r2 | % 4
  ees4-- r2 | % 5
  ees4-- r2 | % 6
  des4-- r2 | % 7
  des4-- r2 | % 8
  \break
  \mark \default ees4--\mf r2 | % 9
  ees4-- r2 | % 10
  des4-- r2 | % 11
  des4-- r2 | % 12
  des4--\< r2 | % 13
  aes,4-- r2 | % 14
  ges4-- r2 | % 15
  aes,4--\! r2 | % 16
  \break
  \key fis \major \mark \default dis4--\f r2 | % 17
  dis4-- r2 | % 18
  cis4-- r2 | % 19
  cis4-- r2 | % 20
  dis4--\< r2 | % 21
  fis4-- r2 | % 22
  gis,4-- r2 | % 23
  gis,4--\! r2 | % 24
  \break
  \mark \default fis4\mf fis4 fis4 | % 25
  cis4 cis4 cis4 | % 26
  cis2 cis4 | % 27
  fis4 fis2 | % 28
  b,4\> b,4 b,4 | % 29
  gis,4 gis,4 gis,4 | % 30
  cis2^\markup { \italic "rit." } \breathe cis4 | % 31
  fis2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Allegretto" 4 = 90 \mark \default ees4-.\mf r4 bes,4-. r4 | % 1
  ces4-. r4 ges4-. r4 | % 2
  bes,4-. r4 f4-. r4 | % 3
  bes,4-. r4 f4-. r4 | % 4
  ees4-. r4 bes,4-. r4 | % 5
  ces4-. r4 ges4-. r4 | % 6
  bes4-. r4 f4-. r4 | % 7
  ees4-. r4 bes,4-. r4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 90 \mark \default ces4--\mp r2 | % 9
  bes,4-- r2 | % 10
  bes,4-- r2 | % 11
  f4-- r2 | % 12
  ees4--\< r2 | % 13
  ees4-- r2 | % 14
  aes4-- r2 | % 15
  f4--\! r2 | % 16
  \break
  \time 4/4 \key dis \minor \tempo "Più mosso" 4 = 97 \mark \default ais,,4--\mf cisis,4-- eis,4-- b,,4-- | % 17
  dis,4-- ais,,4-- ais,,4-- eis,4-- | % 18
  dis,4-- fis,4-- ais,,4-- eis,4-- | % 19
  gis,4-- dis,4-- dis,4-- ais,4-- \breathe | % 20
  b,4--\< dis4-- fis,4-- cis4-- | % 21
  fis,4-- cis,4-- cis,4-- gis,4-- | % 22
  gis,4-- b,4-- dis,4-- ais,4-- | % 23
  ais,4--\! eis,4-- eis,4-- b,4-- \breathe | % 24
  \break
  \mark \default dis,1--\f | % 25
  b,1-- | % 26
  ais,1-- | % 27
  dis1-- \breathe | % 28
  b,1--\> | % 29
  cis1-- | % 30
  ais,1--^\markup { \italic "rit." } | % 31
  dis,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \major \tempo "Andante" 4 = 70 \mark \default e2.--\p | % 1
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
  b,,4--\! fis,4-- fis,4-- \breathe | % 16
  \break
  \mark \default e4--\mf gis,4-- b,4-- | % 17
  b,4-- fis,4-- fis,4-- | % 18
  cis4-- e4-- gis,4-- | % 19
  gis,4-- dis,4-- dis,4-- \breathe | % 20
  a,4--\< cis4-- e,4-- | % 21
  e,4-- b,,4-- b,,4-- | % 22
  a,4-- cis4-- e,4-- | % 23
  b,,4--\! fis,4-- fis,4-- \breathe | % 24
  \break
  \mark \default e4--\f gis,4-- b,4-- | % 25
  b,4-- fis,4-- fis,4-- | % 26
  cis4-- e4-- gis,4-- | % 27
  gis,4-- dis,4-- dis,4-- \breathe | % 28
  a,4--\> cis4-- e,4-- | % 29
  e,4-- b,,4-- b,,4-- | % 30
  b,,4--^\markup { \italic "rit." } dis,4-- fis,4-- | % 31
  e,4--\!\mp b,,4-- b,,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key bes \major \tempo "Moderato" 4 = 60 \mark \default bes,1~--\p bes,4 | % 1
  bes,1~-- bes,4 \breathe | % 2
  g,1~-- g,4 | % 3
  f,1~-- f,4 \breathe | % 4
  bes,1~-- bes,4 | % 5
  bes,1~-- bes,4 \breathe | % 6
  f,1~-- f,4 | % 7
  bes,,1~-- bes,,4 \breathe | % 8
  \break
  \key d \major \mark \default d4-.\mp r4 a,4-. r4 a,4-. | % 9
  e4-. r4 b,4-. r4 b,4-. | % 10
  a,4-. r4 e4-. r4 e4-. | % 11
  d4-. r4 a,4-. r4 a,4-. | % 12
  b,4-.\< r4 fis4-. r4 fis4-. | % 13
  fis4-. r4 cis4-. r4 cis4-. | % 14
  g,4-. r4 d4-. r4 d4-. | % 15
  d4-.\! r4 a,4-. r4 a,4-. | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 64 \mark \default f4--\f a4-- c4-- g4-- g4-- | % 17
  g4-- d4-- d4-- a4-- a4-- \breathe | % 18
  d4-- f4-- a,4-- ees4-- ees4-- | % 19
  f4-- c4-- c4-- g4-- g4-- \breathe | % 20
  g4--\< bes4-- d4-- a4-- a4-- | % 21
  ees4-- bes,4-- bes,4-- f4-- f4-- \breathe | % 22
  c'4-- ees'4-- g4-- d'4-- d'4-- | % 23
  f4--\! c4-- c4-- g4-- g4-- \breathe | % 24
  \break
  \mark \default bes,2.\mf bes,2 | % 25
  bes,2 bes,4 bes,4 bes,4 \breathe | % 26
  g,2 g,2. | % 27
  f,2 f,4 f,4 f,4 \breathe | % 28
  g,2.\> g,2 | % 29
  c,2. c,2 \breathe | % 30
  f,1^\markup { \italic "rit." } f,4 | % 31
  bes,,1\!\mp bes,,4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \major \tempo "Moderato" 4 = 86 \mark \default b,1--\mp | % 1
  fis,1-- | % 2
  e,1-- | % 3
  fis,1-- \breathe | % 4
  b,1-- | % 5
  fis,1-- | % 6
  e,1-- | % 7
  fis,1-- \breathe | % 8
  \break
  \mark \default b,4-. r4 fis,4-. r4 | % 9
  fis,4-. r4 cis,4-. r4 | % 10
  e,4-. r4 b,,4-. r4 | % 11
  fis,4-. r4 cis,4-. r4 | % 12
  b,4-.\< r4 fis,4-. r4 | % 13
  fis,4-. r4 cis,4-. r4 | % 14
  e,4-. r4 b,,4-. r4 | % 15
  fis,4-.\! r4 cis,4-. r4 | % 16
  \break
  \mark \default b,4--\mf dis4-- fis,4-- cis4-- | % 17
  fis,4-- cis,4-- cis,4-- gis,4-- | % 18
  e,4-- gis,4-- b,,4-- fis,4-- | % 19
  fis,4-- cis,4-- cis,4-- gis,4-- \breathe | % 20
  b,4--\< dis4-- fis,4-- cis4-- | % 21
  fis,4-- cis,4-- cis,4-- gis,4-- | % 22
  e,4-- gis,4-- b,,4-- fis,4-- | % 23
  fis,4--\! cis,4-- cis,4-- gis,4-- \breathe | % 24
  \break
  \mark \default b,2--\f fis,2-- | % 25
  fis,2-- cis,2-- | % 26
  e,2-- b,,2-- | % 27
  fis,2-- \breathe cis,2-- | % 28
  b,2--\> fis,2-- | % 29
  e,2-- b,,2-- | % 30
  fis,2--^\markup { \italic "rit." } cis,2-- \breathe | % 31
  b,2--\!\mp fis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Rock" 4 = 118 \mark \default aes,8->\mf aes,8-. aes,8-. aes,8-. aes,8-> aes,8-. ees,8-. bes,8-. | % 1
  ees8-> ees8-. ees8-. ees8-. ees8-> bes,8-. ees8-. ees8-. | % 2
  f,8-> f,8-. f,8-. f,8-. f,8-> f,8-. c,8-. g,8-. | % 3
  des8-> des8-. des8-. des8-. des8-> aes,8-. des8-. ees8-. | % 4
  aes,8-> aes,8-. aes,8-. aes,8-. aes,8-> aes,8-. ees,8-. bes,8-. \breathe | % 5
  ees,8-> ees,8-. ees,8-. ees8-. ees,8-> bes,,8-. ees,8-. f,8-. | % 6
  ees,8-> ees,8-. ees8-. ees,8-. ees,8-> ees,8-. bes,,8-. f,8-. | % 7
  aes,8-> aes,8-. aes,8-. aes,8-. aes,8-> ees,8-. aes,8-. bes,8-. | % 8
  \break
  \key des \major \mark \default des'8->\mp des'8-. des'8-. des'8-. des'8-> des'8-. aes8-. ees'8-. | % 9
  aes8-> aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. \breathe | % 10
  bes8-> bes8-. bes8-. bes8-. bes8-> bes8-. f8-. c'8-. | % 11
  ges8-> ges8-. ges8-. ges8-. ges8-> des8-. ges8-. aes8-. | % 12
  des'8->\< des'8-. des'8-. des'8-. des'8-> des'8-. aes8-. ees'8-. | % 13
  ges8-> ges8-. ges8-. ges8-. ges8-> des8-. ges8-. aes8-. | % 14
  ges8-> ges8-. ges8-. ges8-. ges8-> ges8-. des8-. aes8-. \breathe | % 15
  des8->\! des8-. des8-. des'8-. des8-> aes,8-. des8-. ees8-. | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 127 \mark \default ees8->\f ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 17
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. | % 18
  aes,8-> aes,8-. aes8-. aes,8-. aes,8-> aes,8-. ees8-. bes,8-. | % 19
  aes,8-> aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. \breathe | % 20
  aes,8->\< aes,8-. aes8-. aes,8-. aes,8-> aes,8-. ees8-. bes,8-. | % 21
  f8-> f8-. f8-. f8-. f8-> c8-. f8-. g8-. | % 22
  bes8-> bes8-. bes8-. bes8-. bes8-> bes8-. f8-. c'8-. | % 23
  ees'8->\! ees'8-. ees'8-. ees'8-. ees'8-> bes8-. ees'8-. ees'8-. | % 24
  \break
  \mark \default aes,8->\ff aes,8-. aes8-. aes,8-. aes,8-> aes,8-. ees8-. bes,8-. \breathe | % 25
  bes,8-> bes,8-. bes,8-. bes8-. bes,8-> f8-. bes,8-. c8-. | % 26
  ees8-> ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 27
  aes,8-> aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. | % 28
  f8->\> f8-. f8-. f8-. f8-> f8-. c8-. g8-. | % 29
  bes,8-> bes,8-. bes,8-. bes8-. bes,8-> f8-. bes,8-. c8-. \breathe | % 30
  ees8->^\markup { \italic "rit." } ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 31
  aes8->\!\mp aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 47" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key cis \minor \tempo "Andante" 4. = 36 \mark \default cis1.--\pp | % 1
  cis1.-- \breathe | % 2
  gis,1.-- | % 3
  gis,1.-- \breathe | % 4
  cis1.-- | % 5
  gis,1.-- \breathe | % 6
  gis,1.-- | % 7
  cis,1.-- \breathe | % 8
  \break
  \mark \default gis,1.--\p | % 9
  cis1.-- \breathe | % 10
  gis,1.-- | % 11
  gis,1.-- \breathe | % 12
  cis1.--\< | % 13
  fis1.-- \breathe | % 14
  cis1.-- | % 15
  gis,1.--\! \breathe | % 16
  \break
  \mark \default gis,4-.\mp r4 dis4-. r4 dis4-. r4 | % 17
  gis,4-. r4 dis4-. r4 dis4-. r4 | % 18
  gis,4-. r4 dis4-. r4 dis4-. r4 | % 19
  gis,4-. r4 dis4-. r4 dis4-. r4 | % 20
  gis,4-.\< r4 dis4-. r4 dis4-. r4 | % 21
  gis,4-. r4 dis4-. r4 dis4-. r4 | % 22
  a,4-. r4 e4-. r4 e4-. r4 | % 23
  gis4-.\! r4 dis4-. r4 dis4-. r4 | % 24
  \break
  \key ees \minor \mark \default bes,,1.--\p | % 25
  ees,1.-- \breathe | % 26
  aes,1.-- | % 27
  ces1.-- \breathe | % 28
  aes,1.--\> | % 29
  des1.-- \breathe | % 30
  bes,1.--^\markup { \italic "rit." } | % 31
  ees,1.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Adagio" 4 = 60 \mark \default des,1--\p | % 1
  ges,1-- | % 2
  bes,1-- \breathe | % 3
  aes,1-- | % 4
  des,1-- | % 5
  ges,1-- \breathe | % 6
  ees,1-- | % 7
  aes,1-- | % 8
  \break
  \mark \default des4-.\mp r4 aes,4-. r4 | % 9
  ges4-. r4 des4-. r4 | % 10
  bes,4-. r4 f4-. r4 | % 11
  aes4-. r4 ees4-. r4 | % 12
  des'4-.\< r4 aes4-. r4 | % 13
  ges4-. r4 des4-. r4 | % 14
  ees4-. r4 bes,4-. r4 | % 15
  aes4-.\! r4 ees4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default des4--\mf f4-- aes,4-- ees4-- | % 17
  ges4-- des4-- des4-- aes4-- | % 18
  bes,4-- des4-- f4-- c4-- \breathe | % 19
  aes4-- ees4-- ees4-- bes4-- | % 20
  des'4--\< f4-- aes4-- ees'4-- | % 21
  ges4-- des4-- des4-- aes4-- \breathe | % 22
  ees4-- ges4-- bes,4-- f4-- | % 23
  aes4--\! ees4-- ees4-- bes4-- | % 24
  \break
  \mark \default des2--\f \breathe aes,2-- | % 25
  ges2-- des2-- | % 26
  bes2-- f2-- \breathe | % 27
  aes2-- ees2-- | % 28
  des2--\> aes,2-- | % 29
  ges2-- \breathe des2-- | % 30
  aes,2--^\markup { \italic "rit." } ees2-- | % 31
  des2--\!\mp aes,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key gis \minor \tempo "Allegro" 4 = 96 \mark \default gis,1--\mp | % 1
  e,1-- | % 2
  cis,1-- | % 3
  dis,1-- \breathe | % 4
  gis,1-- | % 5
  e,1-- | % 6
  cis,1-- | % 7
  dis,1-- \breathe | % 8
  \break
  \mark \default gis4-. r4 dis4-. r4 | % 9
  e4-. r4 b,4-. r4 | % 10
  cis4-. r4 gis,4-. r4 | % 11
  dis4-. r4 ais,4-. r4 | % 12
  gis4-.\< r4 dis4-. r4 | % 13
  e4-. r4 b,4-. r4 | % 14
  cis4-. r4 gis,4-. r4 | % 15
  dis4-.\! r4 ais,4-. r4 | % 16
  \break
  \mark \default gis4--\mf b4-- dis4-- ais4-- | % 17
  e4-- b,4-- b,4-- fis4-- | % 18
  cis4-- e4-- gis,4-- dis4-- | % 19
  dis4-- ais,4-- ais,4-- e4-- \breathe | % 20
  gis4--\< b4-- dis4-- ais4-- | % 21
  e4-- b,4-- b,4-- fis4-- | % 22
  cis4-- e4-- gis,4-- dis4-- | % 23
  dis4--\! ais,4-- ais,4-- e4-- \breathe | % 24
  \break
  \mark \default gis2--\f dis2-- | % 25
  e2-- b,2-- | % 26
  cis2-- gis,2-- | % 27
  dis2-- ais,2-- \breathe | % 28
  gis2--\> dis2-- | % 29
  cis2-- gis,2-- | % 30
  dis2--^\markup { \italic "rit." } ais,2-- | % 31
  gis2--\!\mp dis2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key fis \minor \tempo "Allegretto" 4. = 70 \mark \default fis4.--\mf cis4.-- | % 1
  d4.-- a,4.-- | % 2
  b,4.-- fis4.-- | % 3
  cis4.-- gis,4.-- | % 4
  fis4.-- cis4.-- | % 5
  d4.-- a,4.-- \breathe | % 6
  cis4.-- gis,4.-- | % 7
  fis4.-- cis4.-- | % 8
  \break
  \key a \major \mark \default a,4.\mp a,4. | % 9
  fis,4. fis,4. | % 10
  cis,4. cis,4. | % 11
  e,2. \breathe | % 12
  e,2.\< | % 13
  a,4. a,4. | % 14
  a,4. a,4. | % 15
  a,2.\! | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4. = 75 \mark \default cis4.--\f gis,4.-- | % 17
  cis4.-- gis,4.-- \breathe | % 18
  d4.-- a,4.-- | % 19
  b,4.-- fis4.-- | % 20
  e4.--\< b,4.-- | % 21
  e4.-- b,4.-- | % 22
  b,4.-- fis4.-- | % 23
  cis4.--\! gis,4.-- \breathe | % 24
  \break
  \mark \default fis4.--\mf cis4.-- | % 25
  a4.-- e4.-- | % 26
  e4.-- b,4.-- | % 27
  cis4.-- gis,4.-- | % 28
  d4.--\> a,4.-- | % 29
  e4.-- b,4.-- \breathe | % 30
  cis4.--^\markup { \italic "rit." } gis,4.-- | % 31
  fis4.--\!\mp cis4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Andante" 4 = 70 \mark \default ges,1--\p | % 1
  des,1-- | % 2
  des,1-- \breathe | % 3
  ees,1-- | % 4
  ees,1-- | % 5
  aes,1-- \breathe | % 6
  f,1-- | % 7
  ges,1-- | % 8
  \break
  \mark \default ees4-.\mp r4 bes,4-. r4 | % 9
  aes4-. r4 ees4-. r4 | % 10
  f4-. r4 aes4-. r4 | % 11
  ges4-. r4 des4-. r4 | % 12
  ees4-.\< r4 bes,4-. r4 | % 13
  bes,4-. r4 f4-. r4 | % 14
  aes,4-. r4 ees4-. r4 | % 15
  des4-.\! r4 aes,4-. r4 | % 16
  \break
  \key fis \major \mark \default dis4--\f fis4-- ais,4-- eis4-- | % 17
  cis'4-- gis4-- gis4-- dis'4-- | % 18
  fis4-- ais4-- cis4-- gis4-- \breathe | % 19
  cis4-- gis,4-- gis,4-- dis4-- | % 20
  dis4--\< fis4-- ais,4-- eis4-- | % 21
  ais,4-- eis4-- eis4-- b,4-- \breathe | % 22
  gis,4-- b,4-- dis4-- ais,4-- | % 23
  cis4--\! gis,4-- gis,4-- dis4-- | % 24
  \break
  \mark \default fis2\mf fis2 \breathe | % 25
  dis1 | % 26
  gis,2 gis,2 | % 27
  cis1 \breathe | % 28
  dis4\> dis4 dis2 | % 29
  gis,4 gis,4 gis,2 | % 30
  cis2.^\markup { \italic "rit." } \breathe cis4 | % 31
  fis1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short. The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \major \tempo "Bossa nova" 4 = 104 \mark \default b,4.--\mf fis8-. b,4.-- cis8-. | % 1
  b,4.-- fis8-. b4-- cis4-- | % 2
  e4.-- b,8-. e4.-- fis8-. | % 3
  cis4.-- gis,8-. cis'4-- dis4-- \breathe | % 4
  fis4.-- cis8-. fis4.-- gis8-. | % 5
  fis4.-- cis8-. fis4-- gis4-- | % 6
  fis4.-- cis8-. fis4.-- gis8-. | % 7
  b,4.-- fis8-. b4-- cis4-- \breathe | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 104 \mark \default gis,4--\mp r2 | % 9
  fis,4-- r2 | % 10
  fis,4-- r2 | % 11
  cis,4-- r2 | % 12
  gis,4--\< r2 | % 13
  fis,4-- r2 | % 14
  b,4-- r2 | % 15
  cis,4--\! r2 | % 16
  \break
  \time 4/4 \key ces \major \tempo "Più mosso" 4 = 112 \mark \default ges4.--\mf des8-. ges4.-- aes8-. | % 17
  ces4.-- ges8-. ces'4-- des4-- | % 18
  aes4.-- ees8-. aes4.-- bes8-. | % 19
  des4.-- aes,8-. des'4-- ees4-- | % 20
  ges4.--\< des8-. ges4.-- aes8-. \breathe | % 21
  ces4.-- ges8-. ces'4-- des4-- | % 22
  fes4.-- ces8-. fes4.-- ges8-. | % 23
  ges4.--\! des8-. ges4-- aes4-- | % 24
  \break
  \mark \default ces'4.--\f ges8-. ces'4.-- des'8-. | % 25
  ges4.-- des8-. ges4-- aes4-- \breathe | % 26
  aes,4.-- ees8-. aes,4.-- bes,8-. | % 27
  fes4.-- ces8-. fes'4-- ges4-- | % 28
  fes4.--\> ces8-. fes4.-- ges8-. | % 29
  des4.-- aes,8-. des'4-- ees4-- | % 30
  ges4.--^\markup { \italic "rit." } des8-. ges4.-- aes8-. \breathe | % 31
  ces4.--\!\mp ges8-. ces'4-- des4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key fis \minor \tempo "Moderato" 4 = 72 \mark \default fis1~--\p fis4 | % 1
  e1~-- e4 | % 2
  d1~-- d4 \breathe | % 3
  cis1~-- cis4 | % 4
  a,1~-- a,4 | % 5
  b,1~-- b,4 \breathe | % 6
  d1~-- d4 | % 7
  cis1~-- cis4 | % 8
  \break
  \mark \default fis,4--\mp a,4-- cis,4-- gis,4-- gis,4-- \breathe | % 9
  e,4-- b,,4-- b,,4-- fis,4-- fis,4-- | % 10
  d,4-- fis,4-- a,,4-- e,4-- e,4-- | % 11
  cis4-- gis,4-- gis,4-- d4-- d4-- \breathe | % 12
  fis,4--\< a,4-- cis,4-- gis,4-- gis,4-- | % 13
  b,4-- fis,4-- fis,4-- cis4-- cis4-- | % 14
  d,4-- fis,4-- a,,4-- e,4-- e,4-- \breathe | % 15
  cis4--\! gis,4-- gis,4-- d4-- d4-- | % 16
  \break
  \mark \default fis,4--\mf a,4-- cis,4-- gis,4-- gis,4-- | % 17
  e,4-- b,,4-- b,,4-- fis,4-- fis,4-- \breathe | % 18
  d,4-- fis,4-- a,,4-- e,4-- e,4-- | % 19
  cis4-- gis,4-- gis,4-- d4-- d4-- | % 20
  fis,4--\< a,4-- cis,4-- gis,4-- gis,4-- \breathe | % 21
  b,4-- fis,4-- fis,4-- cis4-- cis4-- | % 22
  d,4-- fis,4-- a,,4-- e,4-- e,4-- | % 23
  cis4--\! gis,4-- gis,4-- d4-- d4-- \breathe | % 24
  \break
  \mark \default fis4--\f a4-- cis4-- gis4-- gis4-- | % 25
  e4-- b,4-- b,4-- fis4-- fis4-- | % 26
  d4-- fis4-- a,4-- e4-- e4-- \breathe | % 27
  cis4-- gis,4-- gis,4-- d4-- d4-- | % 28
  fis4--\> a4-- cis4-- gis4-- gis4-- | % 29
  b4-- fis4-- fis4-- cis'4-- cis'4-- \breathe | % 30
  cis4--^\markup { \italic "rit." } eis4-- gis,4-- d4-- d4-- | % 31
  fis4--\!\mp cis4-- cis4-- gis4-- gis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Lento" 4 = 52 \mark \default cis,1--\pp | % 1
  ais,,1-- \breathe | % 2
  dis,1-- | % 3
  gis,1-- \breathe | % 4
  cis1-- | % 5
  cis1-- \breathe | % 6
  gis,1-- | % 7
  cis,1-- \breathe | % 8
  \break
  \mark \default ais,1--\p | % 9
  eis,1-- \breathe | % 10
  dis,1-- | % 11
  gis,1-- \breathe | % 12
  cis1--\< | % 13
  ais,1-- \breathe | % 14
  dis,1-- | % 15
  gis,1--\! \breathe | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 56 \mark \default aes,4-.\mp r4 ees4-. r4 | % 17
  des4-. r4 aes,4-. r4 | % 18
  aes,4-. r4 ees4-. r4 | % 19
  des4-. r4 aes,4-. r4 | % 20
  aes,4-.\< r4 ees4-. r4 | % 21
  bes,4-. r4 f4-. r4 | % 22
  ees4-. r4 bes,4-. r4 | % 23
  aes4-.\! r4 ees4-. r4 | % 24
  \break
  \mark \default des1--\p | % 25
  aes,1-- | % 26
  des1-- \breathe | % 27
  ges1-- | % 28
  ges1--\> | % 29
  ees1-- \breathe | % 30
  aes1--^\markup { \italic "rit." } | % 31
  des1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegro" 4 = 84 \mark \default ais,1--\mp | % 1
  dis1-- | % 2
  gis1-- | % 3
  eis1-- \breathe | % 4
  ais,1-- | % 5
  dis1-- | % 6
  gis,1-- | % 7
  eis1-- \breathe | % 8
  \break
  \mark \default ais,4-. r4 eis4-. r4 | % 9
  dis4-. r4 ais,4-. r4 | % 10
  gis4-. r4 dis4-. r4 | % 11
  eis4-. r4 bis,4-. r4 | % 12
  ais,4-.\< r4 eis4-. r4 | % 13
  dis4-. r4 ais,4-. r4 | % 14
  gis,4-. r4 dis4-. r4 | % 15
  eis4-.\! r4 bis,4-. r4 | % 16
  \break
  \mark \default ais,4--\mf cis4-- eis4-- bis,4-- | % 17
  dis4-- ais,4-- ais,4-- eis4-- | % 18
  gis4-- bis4-- dis4-- ais4-- | % 19
  eis4-- bis,4-- bis,4-- fis4-- \breathe | % 20
  ais,4--\< cis4-- eis4-- bis,4-- | % 21
  dis4-- ais,4-- ais,4-- eis4-- | % 22
  gis,4-- bis,4-- dis4-- ais,4-- | % 23
  eis4--\! bis,4-- bis,4-- fis4-- \breathe | % 24
  \break
  \mark \default ais,,2--\f eis,2-- | % 25
  dis,2-- ais,,2-- | % 26
  gis,2-- dis,2-- | % 27
  eis,2-- \breathe bis,,2-- | % 28
  ais,2--\> eis,2-- | % 29
  dis2-- ais,2-- | % 30
  eis,2--^\markup { \italic "rit." } bis,,2-- \breathe | % 31
  ais,2--\!\mp eis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Vivace" 4 = 108 \mark \default gis2--\mf dis2-- dis4-- | % 1
  dis2-- ais,2-- ais,4-- | % 2
  dis2-- ais,2-- ais,4-- | % 3
  gis2-- \breathe dis2-- dis4-- | % 4
  dis2-- ais,2-- ais,4-- | % 5
  gis2-- dis2-- dis4-- | % 6
  fisis2-- ais2-- \breathe ais4-- | % 7
  gis2-- dis2-- dis4-- | % 8
  \break
  \mark \default e4-.\mp r4 b,4-. r4 b,4-. | % 9
  gis4-. r4 dis4-. r4 dis4-. | % 10
  dis4-. r4 ais,4-. r4 ais,4-. | % 11
  dis4-. r4 ais,4-. r4 ais,4-. | % 12
  gis4-.\< r4 dis4-. r4 dis4-. | % 13
  dis4-. r4 ais,4-. r4 ais,4-. | % 14
  e4-. r4 b,4-. r4 b,4-. | % 15
  dis'4-.\! r4 ais4-. r4 ais4-. | % 16
  \break
  \key aes \minor \tempo "Più mosso" 4 = 116 \mark \default fes'2--\mf ces'2-- ces'4-- | % 17
  des'2-- aes2-- aes4-- | % 18
  ees2-- bes,2-- bes,4-- | % 19
  aes2-- \breathe ees2-- ees4-- | % 20
  fes2--\< ces2-- ces4-- | % 21
  des2-- aes,2-- aes,4-- | % 22
  des2-- aes,2-- aes,4-- \breathe | % 23
  ees2--\! bes,2-- bes,4-- | % 24
  \break
  \mark \default aes,4--\f ces4-- ees4-- bes,4-- bes,4-- | % 25
  ees4-- bes,4-- bes,4-- fes4-- fes4-- | % 26
  ees4-- g4-- bes,4-- fes4-- fes4-- \breathe | % 27
  aes4-- ees4-- ees4-- bes4-- bes4-- | % 28
  fes4--\> aes4-- ces4-- ges4-- ges4-- | % 29
  ges4-- des4-- des4-- aes4-- aes4-- | % 30
  ees4--^\markup { \italic "rit." } g4-- bes,4-- fes4-- fes4-- \breathe | % 31
  aes4--\!\mp ees4-- ees4-- bes4-- bes4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "The dotted rhythms bounce: play the short note short and light.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key fis \major \tempo "Jig tempo" 4. = 78 \mark \default fis4.--\mf cis4.-- | % 1
  dis4.-- ais,4.-- | % 2
  gis,4.-- dis4.-- | % 3
  cis4.-- gis,4.-- | % 4
  fis4.-- cis4.-- | % 5
  dis4.-- ais,4.-- \breathe | % 6
  cis4.-- gis,4.-- | % 7
  fis4.-- cis4.-- | % 8
  \break
  \mark \default fis,4.\mp fis,4. | % 9
  fis,2. | % 10
  cis,4. cis,4. | % 11
  cis,2. \breathe | % 12
  fis,4.\< fis,4. | % 13
  b,4. b,4. | % 14
  fis,4. fis,4. | % 15
  cis,2.\! | % 16
  \break
  \key ges \major \mark \default ees4.--\f bes,4.-- | % 17
  aes,4.-- ees4.-- \breathe | % 18
  des4.-- aes,4.-- | % 19
  ges4.-- des4.-- | % 20
  ees4.--\< bes,4.-- | % 21
  ces4.-- ges4.-- | % 22
  aes,4.-- ees4.-- | % 23
  des4.--\! aes,4.-- \breathe | % 24
  \break
  \mark \default ges4.--\mf des4.-- | % 25
  ges4.-- des4.-- | % 26
  des4.-- aes,4.-- | % 27
  des4.-- aes,4.-- | % 28
  ees4.--\> bes,4.-- | % 29
  aes,4.-- ees4.-- \breathe | % 30
  des4.--^\markup { \italic "rit." } aes,4.-- | % 31
  ges4.--\!\mp des4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \minor \tempo "Andante" 4 = 66 \mark \default ees,2.--\p | % 1
  aes,2.-- | % 2
  f,2.-- | % 3
  ges,2.-- \breathe | % 4
  ces2.-- | % 5
  aes,2.-- | % 6
  bes,2.-- | % 7
  bes,2.-- \breathe | % 8
  \break
  \mark \default ees4--\mp ges4-- bes,4-- | % 9
  aes,4-- ees4-- ees4-- | % 10
  des4-- f4-- aes,4-- | % 11
  ges4-- des4-- des4-- \breathe | % 12
  ces'4--\< ees'4-- ges4-- | % 13
  aes4-- ees4-- ees4-- | % 14
  bes,4-- d4-- f4-- | % 15
  bes,4--\! f4-- f4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default ees4--\mf ges4-- bes,4-- | % 17
  aes,4-- ees4-- ees4-- | % 18
  des4-- f4-- aes,4-- | % 19
  ges4-- des4-- des4-- \breathe | % 20
  ces'4--\< ees'4-- ges4-- | % 21
  aes4-- ees4-- ees4-- | % 22
  bes,4-- d4-- f4-- | % 23
  bes,4--\! f4-- f4-- \breathe | % 24
  \break
  \mark \default ees,4--\f ges,4-- bes,,4-- | % 25
  aes,4-- ees,4-- ees,4-- | % 26
  f,4-- f,4-- aes,4-- | % 27
  ges,4-- des,4-- des,4-- \breathe | % 28
  ces4--\> ees4-- ges,4-- | % 29
  aes,4-- ees,4-- ees,4-- | % 30
  bes,,4--^\markup { \italic "rit." } d,4-- f,4-- | % 31
  ees,4--\!\mp bes,,4-- bes,,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 100 \mark \default des'1--\mp | % 1
  bes1-- | % 2
  ges1-- | % 3
  aes,1-- \breathe | % 4
  des1-- | % 5
  bes,1-- | % 6
  ges1-- | % 7
  aes,1-- \breathe | % 8
  \break
  \mark \default des'4-. r4 aes4-. r4 | % 9
  bes4-. r4 f4-. r4 | % 10
  ges4-. r4 des4-. r4 | % 11
  aes,4-. r4 ees4-. r4 | % 12
  des4-.\< r4 aes,4-. r4 | % 13
  bes,4-. r4 f4-. r4 | % 14
  ges4-. r4 des4-. r4 | % 15
  aes,4-.\! r4 ees4-. r4 | % 16
  \break
  \mark \default des'4--\mf f4-- aes4-- ees'4-- | % 17
  bes4-- f4-- f4-- c'4-- | % 18
  ges4-- bes4-- des4-- aes4-- | % 19
  aes,4-- ees4-- ees4-- bes,4-- \breathe | % 20
  des4--\< f4-- aes,4-- ees4-- | % 21
  bes,4-- f4-- f4-- c4-- | % 22
  ges4-- bes4-- des4-- aes4-- | % 23
  aes,4--\! ees4-- ees4-- bes,4-- \breathe | % 24
  \break
  \mark \default des'2--\f aes2-- | % 25
  bes2-- f2-- | % 26
  ges2-- des2-- | % 27
  aes,2-- ees2-- \breathe | % 28
  des2--\> aes,2-- | % 29
  ges2-- des2-- | % 30
  aes2--^\markup { \italic "rit." } ees2-- | % 31
  des'2--\!\mp aes2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \minor \tempo "Allegretto" 4 = 92 \mark \default aes4-.\mf r4 ees4-. r4 | % 1
  ees4-. r4 bes,4-. r4 | % 2
  ees4-. r4 bes,4-. r4 | % 3
  ees4-. r4 bes,4-. r4 | % 4
  aes4-. r4 ees4-. r4 | % 5
  ees4-. r4 bes,4-. r4 | % 6
  ees4-. r4 bes,4-. r4 | % 7
  aes4-. r4 ees4-. r4 | % 8
  \break
  \mark \default fes2--\mp ces2-- | % 9
  ees2-- bes,2-- | % 10
  ees2-- bes,2-- | % 11
  fes2-- \breathe ces2-- | % 12
  des2--\< aes,2-- | % 13
  ces2-- ges2-- | % 14
  des2-- aes,2-- \breathe | % 15
  ees2--\! bes,2-- | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4 = 99 \mark \default cis4--\mf e4-- gis,4-- dis4-- | % 17
  cis4-- gis,4-- gis,4-- dis4-- | % 18
  e4-- gis4-- b,4-- fis4-- \breathe | % 19
  cis4-- gis,4-- gis,4-- dis4-- | % 20
  b4--\< dis'4-- fis4-- cis'4-- | % 21
  cis'4-- gis4-- gis4-- dis'4-- | % 22
  cis'4-- e'4-- gis4-- dis'4-- \breathe | % 23
  dis'4--\! ais4-- ais4-- e'4-- | % 24
  \break
  \mark \default gis1--\f | % 25
  dis1-- | % 26
  gis,1-- \breathe | % 27
  dis1-- | % 28
  e1--\> | % 29
  fis1-- | % 30
  dis1--^\markup { \italic "rit." } \breathe | % 31
  gis1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key dis \minor \tempo "Adagio" 4 = 52 \mark \default dis,2.--\pp | % 1
  gis,2.-- | % 2
  gis,2.-- \breathe | % 3
  ais,2.-- | % 4
  dis2.-- | % 5
  b,2.-- \breathe | % 6
  ais,2.-- | % 7
  dis,2.-- | % 8
  \break
  \mark \default ais4--\p r2 | % 9
  fis4-- r2 | % 10
  ais,4-- r2 | % 11
  ais,4-- r2 | % 12
  ais4--\< r2 | % 13
  fis4-- r2 | % 14
  gis,4-- r2 | % 15
  eis4--\! r2 | % 16
  \break
  \key ees \minor \mark \default bes,4-.\mp r4 f4-. | % 17
  ees4-. r4 bes,4-. | % 18
  bes,4-. r4 f4-. | % 19
  ees4-. r4 bes,4-. | % 20
  des4-.\< r4 aes,4-. | % 21
  ges4-. r4 des4-. | % 22
  aes4-. r4 ees4-. | % 23
  bes4-.\! r4 f4-. | % 24
  \break
  \mark \default ees,2.--\p | % 25
  aes,2.-- | % 26
  aes,2.-- \breathe | % 27
  bes,2.-- | % 28
  ces,2.--\> | % 29
  des,2.-- \breathe | % 30
  bes,2.--^\markup { \italic "rit." } | % 31
  ees,2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ais \minor \tempo "Tempo di marcia" 4 = 106 \mark \default ais4-.\mf r4 eis4-. r4 | % 1
  gis4-. r4 dis4-. r4 | % 2
  dis4-. r4 ais,4-. r4 | % 3
  ais,4-. r4 eis4-. r4 | % 4
  eis4-. r4 bis,4-. r4 | % 5
  ais,4-. r4 eis4-. r4 | % 6
  eis4-. r4 bis,4-. r4 | % 7
  ais,4-. r4 eis4-. r4 | % 8
  \break
  \time 3/4 \key ees \minor \tempo "Tempo" 4 = 106 \mark \default ees4--\f r2 | % 9
  f,4-- r2 | % 10
  bes,4-- r2 | % 11
  ges,4-- r2 | % 12
  ees4--\< r2 | % 13
  ges,4-- r2 | % 14
  aes,4-- r2 | % 15
  bes,,4--\! r2 | % 16
  \break
  \time 4/4 \key bes \minor \tempo "Più mosso" 4 = 114 \mark \default f4-. r4 c4-. r4 | % 17
  f4-. r4 c4-. r4 | % 18
  ges4-. r4 des4-. r4 | % 19
  des4-. r4 aes,4-. r4 | % 20
  ees4-.\< r4 bes,4-. r4 | % 21
  bes,4-. r4 f4-. r4 | % 22
  ees4-. r4 bes,4-. r4 | % 23
  f4-.\! r4 c4-. r4 | % 24
  \break
  \mark \default bes4-.\ff r4 f4-. r4 | % 25
  ges4-. r4 des4-. r4 | % 26
  f4-. r4 c4-. r4 | % 27
  f4-. r4 c4-. r4 | % 28
  ges4-.\> r4 des4-. r4 | % 29
  aes4-. r4 ees4-. r4 | % 30
  f4-.^\markup { \italic "rit." } r4 c4-. r4 | % 31
  bes,4-.\!\mp r4 f4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Adagio" 4 = 76 \mark \default cis1--\p | % 1
  gis,1-- | % 2
  ais,1-- | % 3
  eis,1-- \breathe | % 4
  fis,1-- | % 5
  cis,1-- | % 6
  fis,1-- | % 7
  gis,1-- \breathe | % 8
  \break
  \mark \default cis'4-.\mp r4 gis4-. r4 | % 9
  gis4-. r4 dis4-. r4 | % 10
  ais,4-. r4 eis,4-. r4 | % 11
  eis4-. r4 bis,4-. r4 | % 12
  fis4-.\< r4 cis4-. r4 | % 13
  eis4-. r4 gis4-. r4 | % 14
  fis4-. r4 cis4-. r4 | % 15
  gis,4-.\! r4 dis4-. r4 | % 16
  \break
  \mark \default cis'4--\mf eis4-- gis4-- dis'4-- | % 17
  gis4-- dis4-- dis4-- ais4-- | % 18
  ais,4-- cis4-- eis,4-- bis,4-- | % 19
  eis4-- bis,4-- bis,4-- fis4-- \breathe | % 20
  fis4--\< ais4-- cis4-- gis4-- | % 21
  eis4-- gis4-- gis4-- fis4-- | % 22
  fis4-- ais4-- cis4-- gis4-- | % 23
  gis,4--\! dis4-- dis4-- ais,4-- \breathe | % 24
  \break
  \mark \default cis'2--\f gis2-- | % 25
  gis2-- dis2-- | % 26
  ais2-- eis2-- | % 27
  eis2-- \breathe bis,2-- | % 28
  fis,2--\> cis2-- | % 29
  cis2-- gis,2-- | % 30
  gis2--^\markup { \italic "rit." } dis2-- \breathe | % 31
  cis2--\!\mp gis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ges \major \tempo "Allegro" 4. = 72 \mark \default ges,4.--\mf des4.-- | % 1
  ges,4.-- des4.-- | % 2
  ces4.-- ges,4.-- | % 3
  aes4.-- ees4.-- | % 4
  des4.-- aes,4.-- | % 5
  ges4.-- des4.-- | % 6
  des4.-- aes,4.-- \breathe | % 7
  ges4.-- des4.-- | % 8
  \break
  \key bes \major \mark \default bes4.\mp bes4. | % 9
  f4. f4. | % 10
  f4. f4. | % 11
  ees2 ees4 | % 12
  f4.\< f4. | % 13
  g,4. g,4. \breathe | % 14
  ees4. ees4. | % 15
  bes,2.\! | % 16
  \break
  \key fis \major \tempo "Più mosso" 4. = 77 \mark \default cis4.--\f gis,4.-- | % 17
  dis4.-- ais,4.-- | % 18
  b,4.-- fis,4.-- | % 19
  cis4.-- gis,4.-- | % 20
  cis4.--\< gis,4.-- \breathe | % 21
  fis4.-- cis4.-- | % 22
  gis,4.-- dis4.-- | % 23
  cis4.--\! gis,4.-- | % 24
  \break
  \mark \default cis4.--\mf gis,4.-- | % 25
  fis,4.-- cis4.-- | % 26
  gis,4.-- dis4.-- | % 27
  cis4.-- gis,4.-- \breathe | % 28
  dis4.--\> ais,4.-- | % 29
  gis,4.-- dis4.-- | % 30
  cis4.--^\markup { \italic "rit." } gis,4.-- | % 31
  fis4.--\!\mp cis4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key aes \minor \tempo "Allegretto" 4 = 96 \mark \default aes,1--\mp | % 1
  fes,1-- | % 2
  des1-- | % 3
  ees,1-- | % 4
  aes,1-- \breathe | % 5
  fes,1-- | % 6
  des,1-- | % 7
  ees,1-- | % 8
  \break
  \mark \default aes4-. r4 ees4-. r4 | % 9
  fes4-. r4 ces4-. r4 | % 10
  des'4-. r4 aes4-. r4 | % 11
  ees4-. r4 bes,4-. r4 | % 12
  aes4-.\< r4 ees4-. r4 | % 13
  fes4-. r4 ces4-. r4 | % 14
  des4-. r4 aes,4-. r4 | % 15
  ees4-.\! r4 bes,4-. r4 | % 16
  \break
  \mark \default aes4--\mf ces'4-- ees4-- bes4-- | % 17
  fes4-- ces4-- ces4-- ges4-- | % 18
  des'4-- fes'4-- aes4-- ees'4-- | % 19
  ees4-- bes,4-- bes,4-- fes4-- | % 20
  aes4--\< ces'4-- ees4-- bes4-- \breathe | % 21
  fes4-- ces4-- ces4-- ges4-- | % 22
  des4-- fes4-- aes,4-- ees4-- | % 23
  ees4--\! bes,4-- bes,4-- fes4-- | % 24
  \break
  \mark \default aes2--\f ees2-- | % 25
  fes2-- \breathe ces2-- | % 26
  des'2-- aes2-- | % 27
  ees2-- bes,2-- | % 28
  aes2--\> ees2-- | % 29
  des'2-- aes2-- \breathe | % 30
  ees2--^\markup { \italic "rit." } bes,2-- | % 31
  aes,2--\!\mp ees2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key des \major \tempo "Waltz" 4 = 132 \mark \default des'4--\mp r2 | % 1
  ees4-- r2 | % 2
  des'4-- r2 | % 3
  ees4-- r2 | % 4
  des'4-- r2 | % 5
  ees4-- r2 | % 6
  aes4-- r2 | % 7
  aes,4-- r2 | % 8
  \break
  \key ges \major \mark \default ges,4--\mf r2 | % 9
  ges,4-- r2 | % 10
  aes,4-- r2 | % 11
  aes,4-- r2 | % 12
  ges4--\< r2 | % 13
  aes,4-- r2 | % 14
  ges4-- r2 | % 15
  des4--\! r2 | % 16
  \break
  \key cis \major \tempo "Più mosso" 4 = 142 \mark \default ais,4--\f r2 | % 17
  ais,4-- r2 | % 18
  ais,4-- r2 | % 19
  cis,4-- r2 | % 20
  cis,4--\< r2 | % 21
  cis,4-- r2 | % 22
  dis,4-- r2 | % 23
  dis,4--\! r2 | % 24
  \break
  \mark \default cis4\mf cis4 cis4 | % 25
  gis,2 gis,4 | % 26
  cis4 cis4 cis4 | % 27
  gis,4 gis,4 gis,4 | % 28
  ais,4\> ais,4 ais,4 | % 29
  dis4 dis4 dis4 | % 30
  gis2^\markup { \italic "rit." } gis4 | % 31
  cis2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key fis \major \tempo "Andante" 4 = 90 \mark \default fis4-.\mf r4 | % 1
  cis4-. r4 | % 2
  dis4-. r4 | % 3
  ais,4-. r4 | % 4
  cis4-. r4 | % 5
  dis4-. r4 | % 6
  eis4-. r4 | % 7
  fis4-. r4 | % 8
  \break
  \mark \default fis,2--\mp | % 9
  gis,2-- | % 10
  cis2-- | % 11
  fis2-- | % 12
  dis2--\< | % 13
  cis2-- | % 14
  fis2-- | % 15
  cis2--\! \breathe | % 16
  \break
  \key ges \major \mark \default des4--\mf f4-- | % 17
  ees4-- bes,4-- | % 18
  ces4-- ees4-- | % 19
  des4-- aes,4-- | % 20
  des4--\< f4-- | % 21
  ges4-- des4-- | % 22
  aes,4-- ces4-- | % 23
  des4--\! aes,4-- \breathe | % 24
  \break
  \mark \default ges,2--\f | % 25
  aes,2-- | % 26
  des2-- | % 27
  ges,2-- | % 28
  ces2--\> | % 29
  aes,2-- | % 30
  des2--^\markup { \italic "rit." } | % 31
  ges2--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Moderato" 4 = 74 \mark \default gis,1~--\p gis,4 | % 1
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
  e4-- e4-- gis4-- fis4-- fis4-- | % 11
  dis4-- ais,4-- ais,4-- e4-- e4-- \breathe | % 12
  gis4--\< b4-- dis4-- ais4-- ais4-- | % 13
  e4-- b,4-- b,4-- fis4-- fis4-- | % 14
  cis4-- e4-- gis,4-- dis4-- dis4-- \breathe | % 15
  dis4--\! ais,4-- ais,4-- e4-- e4-- | % 16
  \break
  \tempo "Più mosso" 4 = 79 \mark \default gis4--\mf b4-- dis4-- ais4-- ais4-- | % 17
  e4-- b,4-- b,4-- fis4-- fis4-- \breathe | % 18
  e4-- e4-- gis4-- fis4-- fis4-- | % 19
  dis4-- ais,4-- ais,4-- e4-- e4-- | % 20
  gis4--\< b4-- dis4-- ais4-- ais4-- \breathe | % 21
  e4-- b,4-- b,4-- fis4-- fis4-- | % 22
  cis4-- e4-- gis,4-- dis4-- dis4-- | % 23
  dis4--\! ais,4-- ais,4-- e4-- e4-- \breathe | % 24
  \break
  \mark \default gis,4--\f b,4-- dis,4-- ais,4-- ais,4-- | % 25
  e4-- b,4-- b,4-- e4-- e4-- | % 26
  cis4-- e4-- gis,4-- dis4-- dis4-- \breathe | % 27
  dis4-- ais,4-- ais,4-- e4-- e4-- | % 28
  gis,4--\> b,4-- dis,4-- ais,4-- ais,4-- | % 29
  e,4-- b,,4-- b,,4-- fis,4-- fis,4-- \breathe | % 30
  dis,4--^\markup { \italic "rit." } fisis,4-- ais,,4-- e,4-- e,4-- | % 31
  gis,4--\!\mp dis,4-- dis,4-- ais,4-- ais,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \minor \tempo "Moderato" 4 = 98 \mark \default bes,1--\mp | % 1
  aes,1-- | % 2
  ges,1-- | % 3
  a,1-- | % 4
  bes,1-- \breathe | % 5
  aes,1-- | % 6
  ges,1-- | % 7
  f1-- | % 8
  \break
  \mark \default bes,4-. r4 f,4-. r4 | % 9
  aes,4-. r4 ees4-. r4 | % 10
  ges,4-. r4 des4-. r4 | % 11
  a,4-. r4 c4-. r4 | % 12
  bes,4-.\< r4 f,4-. r4 | % 13
  aes,4-. r4 ees4-. r4 | % 14
  ges,4-. r4 des4-. r4 | % 15
  f4-.\! r4 c4-. r4 | % 16
  \break
  \mark \default bes,4--\mf des4-- f,4-- c4-- | % 17
  aes,4-- ees4-- ees4-- bes,4-- | % 18
  ges,4-- bes,4-- des4-- aes,4-- | % 19
  a,4-- c4-- c4-- bes,4-- | % 20
  bes,4--\< des4-- f,4-- c4-- \breathe | % 21
  aes,4-- ees4-- ees4-- bes,4-- | % 22
  ges,4-- bes,4-- des4-- aes,4-- | % 23
  f4--\! c4-- c4-- ges4-- | % 24
  \break
  \mark \default bes,2--\f f,2-- | % 25
  aes,2-- \breathe ees2-- | % 26
  ges,2-- des2-- | % 27
  f2-- c2-- | % 28
  bes2--\> f2-- | % 29
  ges2-- bes2-- \breathe | % 30
  f2--^\markup { \italic "rit." } c2-- | % 31
  bes,2--\!\mp f,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ces \major \tempo "Bossa nova" 4 = 114 \mark \default ces4.--\mf ges,8-. ces4.-- des8-. | % 1
  fes4.-- ces8-. fes'4-- ges4-- | % 2
  des4.-- aes,8-. des4.-- ees8-. | % 3
  ges4.-- des8-. ges4-- aes4-- | % 4
  ges4.-- des8-. ges4.-- aes8-. \breathe | % 5
  aes4.-- ees8-. aes4-- bes4-- | % 6
  ges4.-- des8-. ges4.-- aes8-. | % 7
  ces4.-- ges,8-. ces'4-- des4-- | % 8
  \break
  \key ges \major \mark \default des'4.--\mp aes8-. des'4.-- ees'8-. | % 9
  ges4.-- des8-. ges4-- aes4-- \breathe | % 10
  ces'4.-- ges8-. ces'4.-- des'8-. | % 11
  des4.-- aes,8-. des'4-- ees4-- | % 12
  des4.--\< aes,8-. des4.-- ees8-. | % 13
  ges,4.-- des8-. ges4-- aes,4-- | % 14
  ges,4.-- des8-. ges,4.-- aes,8-. \breathe | % 15
  ges,4.--\! des8-. ges4-- aes,4-- | % 16
  \break
  \key b \major \tempo "Più mosso" 4 = 123 \mark \default b4.--\mf fis8-. b4.-- cis'8-. | % 17
  fis4.-- cis8-. fis4-- gis4-- | % 18
  fis4.-- cis8-. fis4.-- gis8-. | % 19
  e4.-- b,8-. e'4-- fis4-- | % 20
  b4.--\< fis8-. b4.-- cis'8-. \breathe | % 21
  fis,4.-- cis8-. fis4-- gis,4-- | % 22
  gis,4.-- dis8-. gis,4.-- ais,8-. | % 23
  fis4.--\! cis8-. fis4-- gis4-- | % 24
  \break
  \mark \default b,4.--\f fis,8-. b,4.-- cis8-. | % 25
  cis4.-- gis,8-. cis'4-- dis4-- | % 26
  fis,4.-- cis8-. fis,4.-- gis,8-. \breathe | % 27
  b,4.-- fis,8-. b4-- cis4-- | % 28
  e4.--\> b,8-. e4.-- fis8-. | % 29
  cis4.-- gis,8-. cis'4-- dis4-- | % 30
  fis4.--^\markup { \italic "rit." } cis8-. fis4.-- gis8-. | % 31
  b,4.--\!\mp fis,8-. b4-- cis4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ees \minor \tempo "Allegretto" 4. = 72 \mark \default ees,4.--\mf bes,,4.-- | % 1
  ees,4.-- bes,,4.-- | % 2
  aes,4.-- ees,4.-- | % 3
  bes,4.-- f,4.-- | % 4
  ees4.-- bes,4.-- | % 5
  ees4.-- bes,4.-- | % 6
  bes,4.-- f,4.-- \breathe | % 7
  ees,4.-- bes,,4.-- | % 8
  \break
  \mark \default ees,4.\mp ees,4. | % 9
  ees,4. ees,4. | % 10
  aes,4. aes,4. | % 11
  aes,4. aes,4. | % 12
  bes,4.\< bes,4. | % 13
  bes,4. bes,4. \breathe | % 14
  ees4. ees4. | % 15
  bes,2.\! | % 16
  \break
  \key dis \minor \mark \default b4.--\f fis4.-- | % 17
  gis4.-- dis4.-- | % 18
  dis'4.-- ais4.-- | % 19
  b4.-- fis4.-- | % 20
  gis4.--\< dis4.-- \breathe | % 21
  b4.-- fis4.-- | % 22
  gis4.-- dis4.-- | % 23
  ais,4.--\! eis,4.-- | % 24
  \break
  \mark \default dis4.--\mf ais,4.-- | % 25
  cis4.-- gis,4.-- | % 26
  gis,4.-- dis,4.-- | % 27
  gis,4.-- dis,4.-- \breathe | % 28
  b,4.--\> fis,4.-- | % 29
  cis4.-- gis,4.-- | % 30
  ais,4.--^\markup { \italic "rit." } eis,4.-- | % 31
  dis,4.--\!\mp ais,,4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The key changes in the second phrase and the last section moves up a step: read each key signature." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Medium swing" 4 = 104 \mark \default aes4--\mf c'4-- ees4-- bes4-- | % 1
  f4-- c4-- f4-- g4-- | % 2
  ees4-- g4-- bes,4-- f4-- | % 3
  aes,4-- ees4-- aes4-- bes,4-- | % 4
  f4-- aes4-- c4-- g4-- \breathe | % 5
  c'4-- g4-- c'4-- des'4-- | % 6
  ees4-- g4-- bes,4-- f4-- | % 7
  aes4-- ees4-- aes4-- ees4-- | % 8
  \break
  \time 3/4 \key f \minor \tempo "Tempo" 4 = 104 \mark \default c4--\mp r2 | % 9
  g,4-- r2 | % 10
  c4-- r2 | % 11
  aes,4-- r2 | % 12
  c'4--\< r2 | % 13
  g4-- r2 | % 14
  f4-- r2 | % 15
  c4--\! r2 | % 16
  \break
  \time 4/4 \key aes \major \tempo "Più mosso" 4 = 112 \mark \default aes,4--\f c4-- ees,4-- bes,4-- | % 17
  ees,4-- bes,,4-- ees4-- f,4-- | % 18
  aes,4-- c4-- ees,4-- bes,4-- | % 19
  des4-- aes,4-- des4-- ees4-- | % 20
  aes,4--\< c4-- ees,4-- bes,4-- \breathe | % 21
  ees,4-- bes,,4-- ees4-- f,4-- | % 22
  f,4-- aes,4-- c,4-- g,4-- | % 23
  ees,4--\! bes,,4-- ees4-- bes,,4-- | % 24
  \break
  \key bes \major \mark \default bes,4--\mf d4-- f,4-- c4-- | % 25
  g,4-- d4-- g4-- a,4-- \breathe | % 26
  f,4-- a,4-- c4-- g,4-- | % 27
  bes,4-- f,4-- bes4-- c4-- | % 28
  g,4--\> bes,4-- d4-- a,4-- | % 29
  c4-- g,4-- c'4-- d4-- | % 30
  f4--^\markup { \italic "rit." } a4-- c4-- g4-- \breathe | % 31
  bes4--\!\mp f4-- bes4-- f4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \major \tempo "Andante" 4 = 66 \mark \default fis,2.--\p | % 1
  b,2.-- | % 2
  dis2.-- | % 3
  cis2.-- \breathe | % 4
  fis2.-- | % 5
  b2.-- | % 6
  gis2.-- | % 7
  cis'2.-- \breathe | % 8
  \break
  \mark \default fis4--\mp ais4-- cis4-- | % 9
  b,4-- fis,4-- fis,4-- | % 10
  dis4-- fis4-- ais,4-- | % 11
  cis'4-- gis4-- gis4-- \breathe | % 12
  fis4--\< ais4-- cis4-- | % 13
  b4-- fis4-- fis4-- | % 14
  gis4-- b4-- dis4-- | % 15
  cis4--\! gis,4-- gis,4-- \breathe | % 16
  \break
  \mark \default fis4--\mf ais4-- cis4-- | % 17
  b,4-- fis,4-- fis,4-- | % 18
  dis4-- fis4-- ais,4-- | % 19
  cis'4-- gis4-- gis4-- \breathe | % 20
  fis4--\< ais4-- cis4-- | % 21
  b4-- fis4-- fis4-- | % 22
  gis4-- b4-- dis4-- | % 23
  cis4--\! gis,4-- gis,4-- \breathe | % 24
  \break
  \mark \default fis,4--\f ais,4-- cis4-- | % 25
  b,4-- fis,4-- fis,4-- | % 26
  dis4-- fis4-- ais,4-- | % 27
  cis'4-- gis4-- gis4-- \breathe | % 28
  fis4--\> ais4-- cis4-- | % 29
  b4-- fis4-- fis4-- | % 30
  cis'4--^\markup { \italic "rit." } eis4-- gis4-- | % 31
  fis4--\!\mp cis4-- cis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key dis \minor \tempo "Moderato" 4 = 94 \mark \default dis4-.\mf r4 ais,4-. r4 ais,4-. | % 1
  b,4-. r4 fis,4-. r4 fis,4-. | % 2
  gis,4-. r4 dis,4-. r4 dis,4-. | % 3
  ais,4-. r4 eis,4-. r4 eis,4-. | % 4
  ais,4-. r4 eis,4-. r4 eis,4-. | % 5
  dis,4-. r4 ais,,4-. r4 ais,,4-. | % 6
  ais,4-. r4 eis,4-. r4 eis,4-. | % 7
  dis,4-. r4 ais,,4-. r4 ais,,4-. | % 8
  \break
  \key b \major \mark \default fis2--\mp cis2-- cis4-- | % 9
  b,2-- fis,2-- fis,4-- | % 10
  cis2-- gis,2-- gis,4-- | % 11
  fis2-- \breathe cis2-- cis4-- | % 12
  b2--\< fis2-- fis4-- | % 13
  gis2-- dis2-- dis4-- | % 14
  e2-- b,2-- \breathe b,4-- | % 15
  b,2--\! fis,2-- fis,4-- | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4 = 101 \mark \default ees4--\mf ges4-- bes,4-- f4-- f4-- | % 17
  bes4-- f4-- f4-- ces'4-- ces'4-- | % 18
  ees4-- ges4-- bes,4-- f4-- f4-- \breathe | % 19
  bes,4-- f,4-- f,4-- ces4-- ces4-- | % 20
  ees4--\< ges4-- bes,4-- f4-- f4-- | % 21
  ees4-- bes,4-- bes,4-- f4-- f4-- | % 22
  aes4-- ces'4-- ees4-- bes4-- bes4-- \breathe | % 23
  bes4--\! f4-- f4-- ces'4-- ces'4-- | % 24
  \break
  \mark \default bes,1~--\f bes,4 | % 25
  ees,1~-- ees,4 | % 26
  aes,1~-- aes,4 \breathe | % 27
  bes,,1~-- bes,,4 | % 28
  ces,1~--\> ces,4 | % 29
  des,1~-- des,4 | % 30
  bes,1~--^\markup { \italic "rit." } bes,4 \breathe | % 31
  ees,1~--\!\mp ees,4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \major \tempo "Moderato" 4 = 90 \mark \default e1--\mp | % 1
  cis1-- | % 2
  a,1-- | % 3
  b,1-- \breathe | % 4
  e1-- | % 5
  cis1-- | % 6
  cis1-- | % 7
  b,1-- \breathe | % 8
  \break
  \mark \default e4-. r4 b,4-. r4 | % 9
  cis4-. r4 gis,4-. r4 | % 10
  a,4-. r4 e4-. r4 | % 11
  b,4-. r4 fis,4-. r4 | % 12
  e4-.\< r4 b,4-. r4 | % 13
  cis4-. r4 gis,4-. r4 | % 14
  cis4-. r4 e4-. r4 | % 15
  b,4-.\! r4 fis,4-. r4 | % 16
  \break
  \mark \default e4--\mf gis4-- b,4-- fis4-- | % 17
  cis4-- gis,4-- gis,4-- dis4-- | % 18
  a,4-- cis4-- e4-- b,4-- | % 19
  b,4-- fis,4-- fis,4-- cis4-- \breathe | % 20
  e4--\< gis4-- b,4-- fis4-- | % 21
  cis4-- gis,4-- gis,4-- dis4-- | % 22
  cis4-- cis4-- e4-- dis4-- | % 23
  b,4--\! fis,4-- fis,4-- cis4-- \breathe | % 24
  \break
  \mark \default e2--\f b,2-- | % 25
  cis2-- gis,2-- | % 26
  a,2-- e,2-- | % 27
  b,2-- fis,2-- \breathe | % 28
  e,2--\> b,,2-- | % 29
  a,2-- e,2-- | % 30
  b,2--^\markup { \italic "rit." } fis,2-- | % 31
  e2--\!\mp b,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ges \major \tempo "Adagio" 4 = 58 \mark \default ges1--\p | % 1
  des1-- | % 2
  ees1-- \breathe | % 3
  ces1-- | % 4
  ges1-- | % 5
  des1-- \breathe | % 6
  des1-- | % 7
  ges1-- | % 8
  \break
  \key b \major \mark \default b4-.\mp r4 fis4-. r4 | % 9
  cis'4-. r4 gis4-. r4 | % 10
  e4-. r4 b,4-. r4 | % 11
  e4-. r4 b,4-. r4 | % 12
  b4-.\< r4 fis4-. r4 | % 13
  dis'4-. r4 ais4-. r4 | % 14
  gis4-. r4 dis4-. r4 | % 15
  b,4-.\! r4 fis,4-. r4 | % 16
  \break
  \key fis \major \tempo "Più mosso" 4 = 62 \mark \default cis4--\f eis4-- gis,4-- dis4-- | % 17
  cis4-- gis,4-- gis,4-- dis4-- | % 18
  fis4-- ais4-- cis4-- gis4-- \breathe | % 19
  cis4-- gis,4-- gis,4-- dis4-- | % 20
  dis4--\< fis4-- ais,4-- eis4-- | % 21
  ais,4-- eis,4-- eis,4-- b,4-- \breathe | % 22
  gis4-- b4-- dis4-- ais4-- | % 23
  cis'4--\! gis4-- gis4-- dis'4-- | % 24
  \break
  \mark \default fis2.\mf \breathe fis4 | % 25
  cis4 cis2. | % 26
  dis2 dis2 | % 27
  b,4 b,2. \breathe | % 28
  b,2.\> b,4 | % 29
  gis,2. gis,4 | % 30
  cis2.^\markup { \italic "rit." } \breathe cis4 | % 31
  fis1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Rhumba" 4 = 104 \mark \default gis,4.--\mf dis8-. gis,4.-- ais,8-. | % 1
  dis4.-- ais,8-. dis'4-- e4-- | % 2
  e4.-- b,8-. e4.-- fis8-. | % 3
  gis4.-- dis8-. gis4-- ais4-- | % 4
  dis4.-- ais,8-. dis4.-- e8-. \breathe | % 5
  gis4.-- dis8-. gis4-- ais4-- | % 6
  dis4.-- ais,8-. dis4.-- e8-. | % 7
  gis4.-- dis8-. gis4-- ais4-- | % 8
  \break
  \mark \default dis4.--\mp ais,8-. dis4.-- e8-. | % 9
  gis,4.-- dis8-. gis4-- ais,4-- \breathe | % 10
  cis4.-- gis,8-. cis4.-- dis8-. | % 11
  dis4.-- ais,8-. dis'4-- e4-- | % 12
  dis4.--\< ais,8-. dis4.-- e8-. | % 13
  gis4.-- dis8-. gis4-- ais4-- | % 14
  cis'4.-- gis8-. cis'4.-- dis'8-. \breathe | % 15
  dis'4.--\! ais8-. dis'4-- e'4-- | % 16
  \break
  \key aes \minor \mark \default aes,4.--\mf ees8-. aes,4.-- bes,8-. | % 17
  des4.-- aes,8-. des'4-- ees4-- | % 18
  ges4.-- des8-. ges4.-- aes8-. | % 19
  ees4.-- bes,8-. ees'4-- fes4-- \breathe | % 20
  aes4.--\< ees8-. aes4.-- bes8-. | % 21
  des'4.-- aes8-. des'4-- ees'4-- | % 22
  des'4.-- aes8-. des'4.-- ees'8-. | % 23
  ees'4.--\! bes8-. ees'4-- fes'4-- | % 24
  \break
  \mark \default fes4.--\f ces8-. fes4.-- ges8-. \breathe | % 25
  ges,4.-- des8-. ges4-- aes,4-- | % 26
  ees4.-- bes,8-. ees4.-- fes8-. | % 27
  aes4.-- ees8-. aes4-- bes4-- | % 28
  fes4.--\> ces8-. fes4.-- ges8-. | % 29
  ges4.-- des8-. ges4-- aes4-- \breathe | % 30
  ees4.--^\markup { \italic "rit." } bes,8-. ees4.-- fes8-. | % 31
  aes4.--\!\mp ees8-. aes4-- bes4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \minor \tempo "Adagio" 4 = 60 \mark \default aes,1--\p | % 1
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
  \tempo "Più mosso" 4 = 64 \mark \default aes,4--\mf ces4-- ees4-- bes,4-- | % 17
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
  des'2-- aes2-- | % 30
  ees2--^\markup { \italic "rit." } bes,2-- \breathe | % 31
  aes2--\!\mp ees2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \major \tempo "Allegro" 4 = 98 \mark \default b1--\mp | % 1
  e'1-- | % 2
  fis1-- | % 3
  e1-- | % 4
  b,1-- \breathe | % 5
  e1-- | % 6
  fis,1-- | % 7
  e1-- | % 8
  \break
  \mark \default b4-. r4 fis4-. r4 | % 9
  e'4-. r4 b4-. r4 | % 10
  fis4-. r4 cis4-. r4 | % 11
  e4-. r4 b,4-. r4 | % 12
  b,4-.\< r4 fis,4-. r4 | % 13
  e4-. r4 b,4-. r4 | % 14
  fis,4-. r4 cis4-. r4 | % 15
  e4-.\! r4 b,4-. r4 | % 16
  \break
  \mark \default b4--\mf dis'4-- fis4-- cis'4-- | % 17
  e'4-- b4-- b4-- e'4-- | % 18
  fis4-- ais4-- cis4-- gis4-- | % 19
  e4-- b,4-- b,4-- fis4-- | % 20
  b,4--\< dis4-- fis,4-- cis4-- \breathe | % 21
  e4-- b,4-- b,4-- fis4-- | % 22
  fis,4-- ais,4-- cis4-- gis,4-- | % 23
  e4--\! b,4-- b,4-- fis4-- | % 24
  \break
  \mark \default b,2--\f fis,2-- | % 25
  e2-- \breathe b,2-- | % 26
  fis2-- cis2-- | % 27
  e2-- b,2-- | % 28
  b2--\> fis2-- | % 29
  e'2-- b2-- \breathe | % 30
  fis2--^\markup { \italic "rit." } cis2-- | % 31
  b,2--\!\mp fis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Tempo di marcia" 4 = 110 \mark \default des4-.\mf r4 aes,4-. r4 | % 1
  bes,4-. r4 f,4-. r4 | % 2
  ees4-. r4 bes,4-. r4 | % 3
  aes4-. r4 ees4-. r4 | % 4
  des'4-. r4 aes4-. r4 | % 5
  bes4-. r4 f4-. r4 | % 6
  aes4-. r4 ees4-. r4 | % 7
  des4-. r4 aes,4-. r4 | % 8
  \break
  \key aes \major \mark \default aes4-.\f r4 ees4-. r4 | % 9
  ees4-. r4 bes,4-. r4 | % 10
  aes,4-. r4 ees4-. r4 | % 11
  des4-. r4 aes,4-. r4 | % 12
  aes,4-.\< r4 ees4-. r4 | % 13
  f,4-. r4 c4-. r4 | % 14
  aes,4-. r4 ees4-. r4 | % 15
  aes,4-.\! r4 ees4-. r4 | % 16
  \break
  \key cis \major \tempo "Più mosso" 4 = 118 \mark \default cis4-. r4 gis,4-. r4 | % 17
  fis4-. r4 cis4-. r4 | % 18
  eis4-. r4 bis,4-. r4 | % 19
  fis4-. r4 cis4-. r4 | % 20
  cis4-.\< r4 gis,4-. r4 | % 21
  gis,4-. r4 dis4-. r4 | % 22
  ais,4-. r4 eis,4-. r4 | % 23
  gis4-.\! r4 dis4-. r4 | % 24
  \break
  \mark \default cis'4-.\ff r4 gis4-. r4 | % 25
  gis4-. r4 dis4-. r4 | % 26
  gis4-. r4 dis4-. r4 | % 27
  ais4-. r4 eis4-. r4 | % 28
  fis4-.\> r4 cis4-. r4 | % 29
  dis4-. r4 ais,4-. r4 | % 30
  gis4-.^\markup { \italic "rit." } r4 dis4-. r4 | % 31
  cis4-.\!\mp r4 gis,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Allegretto" 4 = 98 \mark \default ges,4-.\mf r4 des4-. r4 | % 1
  ges,4-. r4 des4-. r4 | % 2
  ces4-. r4 ges,4-. r4 | % 3
  aes,4-. r4 ees4-. r4 | % 4
  des4-. r4 aes,4-. r4 | % 5
  ges4-. r4 des4-. r4 | % 6
  des4-. r4 aes,4-. r4 | % 7
  ges4-. r4 des4-. r4 | % 8
  \break
  \mark \default ges2--\mp des2-- | % 9
  des2-- aes,2-- | % 10
  ges,2-- des2-- | % 11
  des2-- aes,2-- | % 12
  ges2--\< \breathe des2-- | % 13
  ees2-- bes,2-- | % 14
  aes,2-- ees2-- | % 15
  des2--\! aes,2-- | % 16
  \break
  \key fis \major \mark \default dis4--\mf fis4-- ais,4-- eis4-- \breathe | % 17
  fis4-- cis4-- cis4-- gis4-- | % 18
  ais,4-- cis4-- eis,4-- b,4-- | % 19
  gis4-- dis4-- dis4-- ais4-- | % 20
  cis'4--\< eis4-- gis4-- dis'4-- | % 21
  cis'4-- gis4-- gis4-- dis'4-- \breathe | % 22
  b4-- dis'4-- fis4-- cis'4-- | % 23
  cis'4--\! gis4-- gis4-- dis'4-- | % 24
  \break
  \mark \default cis1--\f | % 25
  fis1-- | % 26
  dis1-- \breathe | % 27
  b,1-- | % 28
  b,1--\> | % 29
  gis,1-- | % 30
  cis1--^\markup { \italic "rit." } | % 31
  fis1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Allegro maestoso" 2 = 52 \mark \default cis2\f cis2 | % 1
  dis4 dis4 dis2 | % 2
  gis2 gis2 | % 3
  cis4 cis4 cis2 | % 4
  cis2 cis2 \breathe | % 5
  dis4 dis4 dis2 | % 6
  gis4 gis4 gis2 | % 7
  cis1 | % 8
  \break
  \time 3/4 \key bes \minor \tempo "Tempo" 4 = 52 \mark \default bes,4--\mp r2 | % 9
  f,4-- r2 | % 10
  ees4-- r2 | % 11
  c4-- r2 | % 12
  bes4--\< r2 | % 13
  bes4-- r2 | % 14
  ees'4-- r2 | % 15
  f4--\! r2 | % 16
  \break
  \time 4/4 \key des \major \tempo "Più mosso" 2 = 56 \mark \default aes4--\f c'4-- ees4-- bes4-- | % 17
  aes4-- ees4-- ees4-- bes4-- | % 18
  bes,4-- des4-- f,4-- c4-- | % 19
  ges4-- des4-- des4-- aes4-- | % 20
  f4--\< aes4-- c4-- ges4-- \breathe | % 21
  f4-- c4-- c4-- ges4-- | % 22
  ees4-- ges4-- bes,4-- f4-- | % 23
  aes4--\! ees4-- ees4-- bes4-- | % 24
  \break
  \mark \default des4-.\ff r4 aes,4-. r4 | % 25
  ees4-. r4 bes,4-. r4 | % 26
  aes4-. r4 ees4-. r4 | % 27
  des4-. r4 aes,4-. r4 | % 28
  ges4-.\> r4 des4-. r4 | % 29
  ees4-. r4 bes,4-. r4 | % 30
  aes4-.^\markup { \italic "rit." } r4 ees4-. r4 | % 31
  des4-.\!\mp r4 aes,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key ais \minor \tempo "Moderato" 4 = 72 \mark \default ais,1~--\p ais,4 | % 1
  gis,1~-- gis,4 | % 2
  fis,1~-- fis,4 \breathe | % 3
  eis,1~-- eis,4 | % 4
  ais,1~-- ais,4 | % 5
  dis1~-- dis4 \breathe | % 6
  fis1~-- fis4 | % 7
  eis1~-- eis4 | % 8
  \break
  \mark \default ais,4--\mp cis4-- eis,4-- bis,4-- bis,4-- \breathe | % 9
  gis,4-- dis4-- dis4-- ais,4-- ais,4-- | % 10
  fis,4-- ais,4-- cis4-- gis,4-- gis,4-- | % 11
  eis4-- bis,4-- bis,4-- fis4-- fis4-- \breathe | % 12
  ais,4--\< cis4-- eis,4-- bis,4-- bis,4-- | % 13
  dis4-- ais,4-- ais,4-- eis4-- eis4-- | % 14
  fis4-- ais4-- cis4-- gis4-- gis4-- \breathe | % 15
  eis4--\! bis,4-- bis,4-- fis4-- fis4-- | % 16
  \break
  \mark \default ais,4--\mf cis4-- eis,4-- bis,4-- bis,4-- | % 17
  gis,4-- dis4-- dis4-- ais,4-- ais,4-- \breathe | % 18
  fis,4-- ais,4-- cis4-- gis,4-- gis,4-- | % 19
  eis4-- bis,4-- bis,4-- fis4-- fis4-- | % 20
  ais,4--\< cis4-- eis,4-- bis,4-- bis,4-- \breathe | % 21
  dis4-- ais,4-- ais,4-- eis4-- eis4-- | % 22
  fis4-- ais4-- cis4-- gis4-- gis4-- | % 23
  eis4--\! bis,4-- bis,4-- fis4-- fis4-- \breathe | % 24
  \break
  \mark \default ais,4--\f cis4-- eis,4-- bis,4-- bis,4-- | % 25
  gis,4-- dis4-- dis4-- ais,4-- ais,4-- | % 26
  fis4-- ais4-- cis4-- gis4-- gis4-- \breathe | % 27
  eis4-- bis,4-- bis,4-- fis4-- fis4-- | % 28
  ais,4--\> cis4-- eis,4-- bis,4-- bis,4-- | % 29
  dis4-- ais,4-- ais,4-- eis4-- eis4-- \breathe | % 30
  eis,4--^\markup { \italic "rit." } gisis,4-- bis,4-- fis,4-- fis,4-- | % 31
  ais,4--\!\mp eis,4-- eis,4-- bis,4-- bis,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Latin groove" 4 = 102 \mark \default gis,4.--\mf dis,8-. gis,4.-- ais,8-. | % 1
  e,4.-- b,,8-. e4-- fis,4-- | % 2
  fis,4.-- cis,8-. fis,4.-- gis,8-. | % 3
  dis,4.-- ais,,8-. dis4-- e,4-- | % 4
  gis,4.-- dis,8-. gis,4.-- ais,8-. \breathe | % 5
  gis,4.-- dis,8-. gis,4-- ais,4-- | % 6
  dis,4.-- ais,,8-. dis,4.-- e,8-. | % 7
  gis,4.-- dis,8-. gis,4-- ais,4-- | % 8
  \break
  \key e \major \mark \default e4.--\mp b,8-. e4.-- fis8-. | % 9
  a,4.-- e8-. a4-- b,4-- \breathe | % 10
  fis4.-- cis8-. fis4.-- gis8-. | % 11
  e4.-- b,8-. e'4-- fis4-- | % 12
  cis4.--\< gis,8-. cis4.-- dis8-. | % 13
  b,4.-- fis,8-. b4-- cis4-- | % 14
  e4.-- b,8-. e4.-- fis8-. \breathe | % 15
  e4.--\! b,8-. e'4-- fis4-- | % 16
  \break
  \key aes \minor \tempo "Più mosso" 4 = 110 \mark \default ees4.--\mf bes,8-. ees4.-- fes8-. | % 17
  fes4.-- ces8-. fes4-- fes4-- | % 18
  des4.-- aes,8-. des4.-- ees8-. | % 19
  ees,4.-- bes,,8-. ees4-- fes,4-- \breathe | % 20
  ees,4.--\< bes,,8-. ees,4.-- fes,8-. | % 21
  aes,4.-- ees,8-. aes,4-- bes,4-- | % 22
  des4.-- aes,8-. des4.-- ees8-. | % 23
  ees4.--\! bes,8-. ees4-- fes4-- | % 24
  \break
  \mark \default aes,4.--\f ees8-. aes,4.-- bes,8-. \breathe | % 25
  des4.-- aes,8-. des'4-- ees4-- | % 26
  ees4.-- bes,8-. ees4.-- fes8-. | % 27
  aes4.-- ees8-. aes4-- bes4-- | % 28
  fes4.--\> ces8-. fes4.-- ges8-. | % 29
  ges4.-- des8-. ges4-- aes4-- \breathe | % 30
  ees4.--^\markup { \italic "rit." } bes,8-. ees4.-- fes8-. | % 31
  aes4.--\!\mp ees8-. aes4-- bes4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ces \major \tempo "Allegro" 4 = 88 \mark \default ces1--\mp | % 1
  aes,1-- | % 2
  ges,1-- | % 3
  fes,1-- \breathe | % 4
  ces,1-- | % 5
  fes,1-- | % 6
  ges,1-- | % 7
  fes1-- \breathe | % 8
  \break
  \mark \default ces'4-. r4 ges4-. r4 | % 9
  aes4-. r4 ces'4-. r4 | % 10
  ges4-. r4 des4-. r4 | % 11
  fes4-. r4 ces4-. r4 | % 12
  ces4-.\< r4 ges,4-. r4 | % 13
  fes4-. r4 ces4-. r4 | % 14
  ges4-. r4 des4-. r4 | % 15
  fes'4-.\! r4 ces'4-. r4 | % 16
  \break
  \mark \default ces'4--\mf ees'4-- ges4-- des'4-- | % 17
  aes4-- ces'4-- ces'4-- bes4-- | % 18
  ges4-- bes4-- des4-- aes4-- | % 19
  fes4-- ces4-- ces4-- ges4-- \breathe | % 20
  ces4--\< ees4-- ges,4-- des4-- | % 21
  fes4-- ces4-- ces4-- ges4-- | % 22
  ges4-- bes4-- des4-- aes4-- | % 23
  fes'4--\! ces'4-- ces'4-- fes'4-- \breathe | % 24
  \break
  \mark \default ces'2--\f ges2-- | % 25
  aes2-- ces'2-- | % 26
  ges2-- des2-- | % 27
  fes2-- ces2-- \breathe | % 28
  ces2--\> ges,2-- | % 29
  fes2-- ces2-- | % 30
  ges2--^\markup { \italic "rit." } des2-- | % 31
  ces'2--\!\mp ges2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Listen so no one sticks out: the tune should float and everyone else should support." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key fis \major \tempo "Andante" 4. = 36 \mark \default fis,1.--\pp | % 1
  b,1.-- \breathe | % 2
  gis,1.-- | % 3
  cis1.-- \breathe | % 4
  cis1.-- | % 5
  fis1.-- \breathe | % 6
  cis1.-- | % 7
  fis1.-- \breathe | % 8
  \break
  \key b \major \mark \default fis,1.--\p | % 9
  b,1.-- \breathe | % 10
  e1.-- | % 11
  cis'1.-- \breathe | % 12
  fis1.--\< | % 13
  e'1.-- \breathe | % 14
  b1.-- | % 15
  b1.--\! \breathe | % 16
  \break
  \key ges \major \tempo "Più mosso" 4. = 38 \mark \default des4-.\mp r4 aes,4-. r4 aes,4-. r4 | % 17
  des4-. r4 aes,4-. r4 aes,4-. r4 | % 18
  ges,4-. r4 des4-. r4 des4-. r4 | % 19
  ees4-. r4 bes,4-. r4 bes,4-. r4 | % 20
  ces4-.\< r4 ges,4-. r4 ges,4-. r4 | % 21
  ces4-. r4 ges,4-. r4 ges,4-. r4 | % 22
  aes,4-. r4 ees4-. r4 ees4-. r4 | % 23
  des4-.\! r4 aes,4-. r4 aes,4-. r4 | % 24
  \break
  \mark \default ges,1.--\p | % 25
  ces1.-- \breathe | % 26
  aes,1.-- | % 27
  des1.-- \breathe | % 28
  ees1.--\> | % 29
  aes,1.-- \breathe | % 30
  des1.--^\markup { \italic "rit." } | % 31
  ges1.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key dis \minor \tempo "March" 4 = 108 \mark \default dis4-.\mf r4 ais,4-. r4 | % 1
  ais,4-. r4 eis,4-. r4 | % 2
  ais,4-. r4 eis,4-. r4 | % 3
  dis4-. r4 ais,4-. r4 | % 4
  dis4-. r4 ais,4-. r4 | % 5
  ais,4-. r4 eis,4-. r4 | % 6
  ais,4-. r4 eis,4-. r4 | % 7
  dis,4-. r4 ais,,4-. r4 | % 8
  \break
  \mark \default ais4-.\f r4 eis4-. r4 | % 9
  dis'4-. r4 ais4-. r4 | % 10
  ais4-. r4 eis4-. r4 | % 11
  ais4-. r4 eis4-. r4 | % 12
  b4-.\< r4 fis4-. r4 | % 13
  fis4-. r4 cis4-. r4 | % 14
  gis,4-. r4 dis4-. r4 | % 15
  ais,4-.\! r4 eis,4-. r4 | % 16
  \break
  \key ees \minor \mark \default ces'4-. r4 ges4-. r4 | % 17
  aes4-. r4 ees4-. r4 | % 18
  aes4-. r4 ees4-. r4 | % 19
  bes,4-. r4 f,4-. r4 | % 20
  ees4-.\< r4 bes,4-. r4 | % 21
  ces4-. r4 ges,4-. r4 | % 22
  aes,4-. r4 ees4-. r4 | % 23
  bes,4-.\! r4 f,4-. r4 | % 24
  \break
  \mark \default ees4-.\ff r4 bes,4-. r4 | % 25
  bes,4-. r4 f,4-. r4 | % 26
  bes,4-. r4 f,4-. r4 | % 27
  ees4-. r4 bes,4-. r4 | % 28
  ces4-.\> r4 ges,4-. r4 | % 29
  des4-. r4 aes,4-. r4 | % 30
  bes,4-.^\markup { \italic "rit." } r4 f,4-. r4 | % 31
  ees,4-.\!\mp r4 bes,,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \major \tempo "Andante" 4 = 72 \mark \default b,2.--\p | % 1
  gis,2.-- | % 2
  e,2.-- | % 3
  fis,2.-- | % 4
  b,2.-- \breathe | % 5
  gis,2.-- | % 6
  e,2.-- | % 7
  fis,2.-- | % 8
  \break
  \mark \default b4--\mp dis'4-- fis4-- | % 9
  gis4-- dis4-- dis4-- \breathe | % 10
  gis4-- gis4-- b4-- | % 11
  fis4-- cis4-- cis4-- | % 12
  b4--\< dis'4-- fis4-- | % 13
  gis4-- dis4-- dis4-- | % 14
  e4-- gis4-- b,4-- \breathe | % 15
  fis,4--\! cis4-- cis4-- | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default b4--\mf dis'4-- fis4-- | % 17
  gis4-- dis4-- dis4-- | % 18
  gis4-- gis4-- b4-- | % 19
  fis4-- cis4-- cis4-- \breathe | % 20
  b4--\< dis'4-- fis4-- | % 21
  gis4-- dis4-- dis4-- | % 22
  e4-- gis4-- b,4-- | % 23
  fis,4--\! cis4-- cis4-- | % 24
  \break
  \mark \default b,4--\f dis4-- fis,4-- \breathe | % 25
  gis4-- dis4-- dis4-- | % 26
  e'4-- gis4-- b4-- | % 27
  fis4-- cis4-- cis4-- | % 28
  b,4--\> dis4-- fis,4-- | % 29
  gis4-- dis4-- dis4-- \breathe | % 30
  fis4--^\markup { \italic "rit." } ais4-- cis4-- | % 31
  b4--\!\mp fis4-- fis4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key des \major \tempo "Allegretto" 4 = 88 \mark \default des'1--\mp | % 1
  aes1-- | % 2
  bes,1-- | % 3
  ges,1-- \breathe | % 4
  des1-- | % 5
  aes,1-- | % 6
  bes,1-- | % 7
  ges,1-- \breathe | % 8
  \break
  \mark \default des'4-. r4 aes4-. r4 | % 9
  aes4-. r4 ees4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  ges,4-. r4 des4-. r4 | % 12
  des4-.\< r4 aes,4-. r4 | % 13
  aes,4-. r4 ees4-. r4 | % 14
  bes,4-. r4 f,4-. r4 | % 15
  ges,4-.\! r4 des4-. r4 | % 16
  \break
  \mark \default des'4--\mf f4-- aes4-- ees'4-- | % 17
  aes4-- ees4-- ees4-- bes4-- | % 18
  bes,4-- des4-- f,4-- c4-- | % 19
  ges,4-- des4-- des4-- aes,4-- \breathe | % 20
  des4--\< f4-- aes,4-- ees4-- | % 21
  aes,4-- ees4-- ees4-- bes,4-- | % 22
  bes,4-- des4-- f,4-- c4-- | % 23
  ges,4--\! des4-- des4-- aes,4-- \breathe | % 24
  \break
  \mark \default des'2--\f aes2-- | % 25
  aes2-- ees2-- | % 26
  bes,2-- f,2-- | % 27
  ges,2-- des2-- \breathe | % 28
  des2--\> aes,2-- | % 29
  ges2-- des2-- | % 30
  aes,2--^\markup { \italic "rit." } ees2-- | % 31
  des2--\!\mp aes,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Medium swing" 4 = 108 \mark \default bes,4--\mf des4-- f,4-- c4-- | % 1
  f,4-- c4-- f4-- ges,4-- | % 2
  bes,4-- des4-- f,4-- c4-- | % 3
  aes4-- ees4-- aes4-- bes4-- | % 4
  ees4-- ges4-- bes,4-- f4-- \breathe | % 5
  f4-- c4-- f4-- ges4-- | % 6
  f4-- a4-- c4-- ges4-- | % 7
  bes4-- f4-- bes4-- f4-- | % 8
  \break
  \key des \major \mark \default des4--\mp f4-- aes,4-- ees4-- | % 9
  ees4-- bes,4-- ees'4-- f4-- \breathe | % 10
  aes4-- c'4-- ees4-- bes4-- | % 11
  des4-- aes,4-- des'4-- ees4-- | % 12
  bes4--\< des'4-- f4-- c'4-- | % 13
  aes4-- ees4-- aes4-- bes4-- | % 14
  des'4-- f4-- aes4-- ees'4-- \breathe | % 15
  des'4--\! aes4-- des'4-- aes4-- | % 16
  \break
  \key ais \minor \tempo "Più mosso" 4 = 116 \mark \default ais4--\f cis'4-- eis4-- bis4-- | % 17
  gis4-- dis4-- gis4-- ais4-- | % 18
  dis4-- fis4-- ais,4-- eis4-- | % 19
  ais,4-- eis,4-- ais4-- bis,4-- | % 20
  cis4--\< eis4-- gis,4-- dis4-- \breathe | % 21
  gis,4-- dis4-- gis4-- ais,4-- | % 22
  dis4-- fis4-- ais,4-- eis4-- | % 23
  eis4--\! bis,4-- eis4-- bis,4-- | % 24
  \break
  \mark \default ais,4--\mf cis4-- eis,4-- bis,4-- | % 25
  fis,4-- cis4-- fis4-- gis,4-- | % 26
  gis,4-- bis,4-- dis4-- ais,4-- \breathe | % 27
  cis4-- gis,4-- cis'4-- dis4-- | % 28
  fis4--\> ais4-- cis4-- gis4-- | % 29
  gis4-- dis4-- gis4-- ais4-- | % 30
  eis4--^\markup { \italic "rit." } gisis4-- bis,4-- fis4-- | % 31
  ais4--\!\mp eis4-- ais4-- eis4-- | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 91" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \major \tempo "Bossa nova" 4 = 112 \mark \default fis4.--\mf cis8-. fis4.-- gis8-. | % 1
  cis4.-- gis,8-. cis'4-- dis4-- | % 2
  cis4.-- gis,8-. cis4.-- dis8-. | % 3
  fis,4.-- cis8-. fis4-- gis,4-- | % 4
  fis,4.-- cis8-. fis,4.-- gis,8-. \breathe | % 5
  gis,4.-- dis8-. gis4-- ais,4-- | % 6
  cis4.-- gis,8-. cis4.-- dis8-. | % 7
  fis4.-- cis8-. fis4-- gis4-- | % 8
  \break
  \mark \default fis4.--\mp cis8-. fis4.-- gis8-. | % 9
  cis4.-- gis,8-. cis'4-- dis4-- \breathe | % 10
  cis4.-- gis,8-. cis4.-- dis8-. | % 11
  fis4.-- cis8-. fis4-- gis4-- | % 12
  fis4.--\< cis8-. fis4.-- gis8-. | % 13
  cis4.-- gis,8-. cis'4-- dis4-- | % 14
  fis4.-- cis8-. fis4.-- gis8-. \breathe | % 15
  cis4.--\! gis,8-. cis'4-- dis4-- | % 16
  \break
  \key ges \major \mark \default aes,4.--\mf ees8-. aes,4.-- bes,8-. | % 17
  des4.-- aes,8-. des'4-- ees4-- | % 18
  des4.-- aes,8-. des4.-- ees8-. | % 19
  des4.-- aes,8-. des'4-- ees4-- \breathe | % 20
  aes,4.--\< ees8-. aes,4.-- bes,8-. | % 21
  des4.-- aes,8-. des'4-- ees4-- | % 22
  ces4.-- ges,8-. ces4.-- des8-. | % 23
  des4.--\! aes,8-. des'4-- ees4-- | % 24
  \break
  \mark \default ges4.--\f des8-. ges4.-- aes8-. \breathe | % 25
  des4.-- aes,8-. des'4-- ees4-- | % 26
  des4.-- aes,8-. des4.-- ees8-. | % 27
  ges,4.-- des8-. ges4-- aes,4-- | % 28
  ces4.--\> ges,8-. ces4.-- des8-. | % 29
  aes,4.-- ees8-. aes4-- bes,4-- \breathe | % 30
  des4.--^\markup { \italic "rit." } aes,8-. des4.-- ees8-. | % 31
  ges4.--\!\mp des8-. ges4-- aes4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \major \tempo "Straight eighths" 4 = 128 \mark \default cis8->\mf cis8-. cis'8-. cis8-. cis8-> cis8-. gis,8-. dis8-. | % 1
  ais,8-> ais,8-. ais,8-. ais8-. ais,8-> eis,8-. ais,8-. bis,8-. | % 2
  dis8-> dis8-. dis'8-. dis8-. dis8-> dis8-. ais,8-. eis8-. | % 3
  gis8-> gis8-. gis8-. gis8-. gis8-> dis8-. gis8-. ais8-. | % 4
  gis8-> gis8-. gis8-. gis8-. gis8-> gis8-. dis8-. ais8-. | % 5
  gis8-> gis8-. gis8-. gis8-. gis8-> dis8-. gis8-. ais8-. \breathe | % 6
  gis8-> gis8-. gis8-. gis8-. gis8-> gis8-. dis8-. ais8-. | % 7
  cis8-> cis8-. cis8-. cis'8-. cis8-> gis,8-. cis8-. dis8-. | % 8
  \break
  \time 3/4 \key bes \minor \tempo "Tempo" 4 = 128 \mark \default bes,4--\mp r2 | % 9
  c4-- r2 | % 10
  bes,4-- r2 | % 11
  c4-- r2 | % 12
  bes,4--\< r2 | % 13
  c4-- r2 | % 14
  ges,4-- r2 | % 15
  f,4--\! r2 | % 16
  \break
  \time 4/4 \key des \major \tempo "Più mosso" 4 = 138 \mark \default bes,8->\f bes,8-. bes8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 17
  aes,8-> aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. | % 18
  des8-> des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. | % 19
  bes8-> bes8-. bes8-. bes8-. bes8-> f8-. bes8-. c'8-. | % 20
  ees8->\< ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 21
  aes,8-> aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. | % 22
  bes,8-> bes,8-. bes8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. \breathe | % 23
  aes8->\! aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. | % 24
  \break
  \mark \default des8->\ff des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. | % 25
  bes,8-> bes,8-. bes,8-. bes8-. bes,8-> f,8-. bes,8-. c8-. | % 26
  ees8-> ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 27
  aes,8-> aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. | % 28
  bes,8->\> bes,8-. bes8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 29
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. \breathe | % 30
  aes8->^\markup { \italic "rit." } aes8-. aes8-. aes8-. aes8-> aes8-. ees8-. bes8-. | % 31
  des8->\!\mp des8-. des8-. des'8-. des8-> aes,8-. des8-. ees8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \minor \tempo "Adagio" 4 = 76 \mark \default aes1--\p | % 1
  ges1-- | % 2
  fes1-- | % 3
  ees1-- \breathe | % 4
  aes,1-- | % 5
  des1-- | % 6
  fes1-- | % 7
  ees1-- \breathe | % 8
  \break
  \mark \default aes4-.\mp r4 ees4-. r4 | % 9
  ges4-. r4 des4-. r4 | % 10
  fes4-. r4 ces4-. r4 | % 11
  ees4-. r4 bes,4-. r4 | % 12
  aes,4-.\< r4 ees4-. r4 | % 13
  des4-. r4 aes,4-. r4 | % 14
  fes4-. r4 ces4-. r4 | % 15
  ees'4-.\! r4 bes4-. r4 | % 16
  \break
  \mark \default aes4--\mf ces'4-- ees4-- bes4-- | % 17
  ges4-- des4-- des4-- aes4-- | % 18
  fes4-- aes4-- ces4-- ges4-- | % 19
  ees4-- bes,4-- bes,4-- fes4-- \breathe | % 20
  aes,4--\< ces4-- ees4-- bes,4-- | % 21
  des4-- aes,4-- aes,4-- ees4-- | % 22
  fes4-- aes4-- ces4-- ges4-- | % 23
  ees'4--\! bes4-- bes4-- fes'4-- \breathe | % 24
  \break
  \mark \default aes,2--\f ees2-- | % 25
  ges2-- des2-- | % 26
  fes'2-- ces'2-- | % 27
  ees'2-- \breathe bes2-- | % 28
  aes2--\> ees2-- | % 29
  des2-- aes,2-- | % 30
  g,2--^\markup { \italic "rit." } bes,2-- \breathe | % 31
  aes,2--\!\mp ees2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key b \major \tempo "Alla marcia" 4 = 100 \mark \default b8-.\mf r8 fis8-. r8 | % 1
  fis8-. r8 cis8-. r8 | % 2
  b8-. r8 fis8-. r8 | % 3
  fis8-. r8 cis8-. r8 | % 4
  b8-. r8 fis8-. r8 | % 5
  fis8-. r8 cis8-. r8 | % 6
  fis8-. r8 cis8-. r8 | % 7
  b,8-. r8 fis,8-. r8 | % 8
  \break
  \key ees \major \mark \default ees8-.\f r8 bes,8-. r8 | % 9
  f8-. r8 c8-. r8 | % 10
  f8-. r8 c8-. r8 | % 11
  f8-. r8 c8-. r8 | % 12
  g8-.\< r8 d8-. r8 | % 13
  c8-. r8 g,8-. r8 | % 14
  ees8-. r8 bes,8-. r8 | % 15
  ees8-.\! r8 bes,8-. r8 | % 16
  \break
  \key ces \major \tempo "Più mosso" 4 = 108 \mark \default ges,8-. r8 des8-. r8 | % 17
  ces8-. r8 ges,8-. r8 | % 18
  ces8-. r8 ges,8-. r8 | % 19
  ges8-. r8 des8-. r8 | % 20
  ces8-.\< r8 ges,8-. r8 | % 21
  ees8-. r8 bes,8-. r8 | % 22
  fes8-. r8 ces8-. r8 | % 23
  ges8-.\! r8 des8-. r8 | % 24
  \break
  \mark \default aes,8-.\ff r8 ees8-. r8 | % 25
  ges,8-. r8 des8-. r8 | % 26
  ces8-. r8 ges,8-. r8 | % 27
  ges,8-. r8 des8-. r8 | % 28
  aes,8-.\> r8 ees8-. r8 | % 29
  des8-. r8 aes,8-. r8 | % 30
  ges8-.^\markup { \italic "rit." } r8 des8-. r8 | % 31
  ces'8-.\!\mp r8 ges8-. r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 84 \mark \default des,1--\mp | % 1
  bes,1-- | % 2
  ges,1-- | % 3
  aes,1-- \breathe | % 4
  des1-- | % 5
  bes,1-- | % 6
  ges,1-- | % 7
  aes,1-- \breathe | % 8
  \break
  \mark \default des4-. r4 aes,4-. r4 | % 9
  bes4-. r4 f4-. r4 | % 10
  ges4-. r4 des4-. r4 | % 11
  aes4-. r4 ees4-. r4 | % 12
  des'4-.\< r4 aes4-. r4 | % 13
  bes4-. r4 f4-. r4 | % 14
  ges4-. r4 des4-. r4 | % 15
  aes4-.\! r4 ees4-. r4 | % 16
  \break
  \mark \default des4--\mf f4-- aes,4-- ees4-- | % 17
  bes4-- f4-- f4-- c'4-- | % 18
  ges4-- bes4-- des4-- aes4-- | % 19
  aes4-- ees4-- ees4-- bes4-- \breathe | % 20
  des'4--\< f4-- aes4-- ees'4-- | % 21
  bes4-- f4-- f4-- c'4-- | % 22
  ges4-- bes4-- des4-- aes4-- | % 23
  aes4--\! ees4-- ees4-- bes4-- \breathe | % 24
  \break
  \mark \default des2--\f aes,2-- | % 25
  bes2-- f2-- | % 26
  ges2-- des2-- | % 27
  aes2-- ees2-- \breathe | % 28
  des2--\> aes,2-- | % 29
  ges2-- des2-- | % 30
  aes,2--^\markup { \italic "rit." } ees2-- | % 31
  des2--\!\mp aes,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key dis \minor \tempo "Jig tempo" 4. = 44 \mark \default dis'4.--\mf ais4.-- r2. | % 1
  ais4.-- eis4.-- r2. | % 2
  b,4.-- fis,4.-- r2. | % 3
  gis4.-- dis4.-- r2. | % 4
  ais,4.-- eis,4.-- r2. | % 5
  dis4.-- ais,4.-- r2. | % 6
  ais4.-- eis4.-- r2. | % 7
  dis4.-- ais,4.-- r2. | % 8
  \break
  \key bes \minor \mark \default bes,4.\mp bes,4. bes,4. bes,4. | % 9
  a,4. a,4. a,4. a,4. \breathe | % 10
  bes,4. bes,4. bes,4. bes,4. | % 11
  f,4. f,4. f,4. f,4. \breathe | % 12
  f,4.\< f,4. f,4. f,4. | % 13
  bes,4. bes,4. bes,4. bes,4. \breathe | % 14
  ees2. ees2. | % 15
  bes,1.\! \breathe | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4. = 47 \mark \default bes,4.--\f f,4.-- r2. | % 17
  bes,4.-- f,4.-- r2. | % 18
  des4.-- aes,4.-- r2. | % 19
  des4.-- aes,4.-- r2. | % 20
  ges4.--\< des4.-- r2. | % 21
  des4.-- aes,4.-- r2. | % 22
  aes,4.-- ees4.-- r2. | % 23
  bes,4.--\! f,4.-- r2. | % 24
  \break
  \mark \default ees'4.--\mf bes4.-- r2. | % 25
  bes4.-- f4.-- r2. | % 26
  ces4.-- ges,4.-- r2. | % 27
  aes4.-- ees4.-- r2. | % 28
  ces4.--\> ges,4.-- r2. | % 29
  des4.-- aes,4.-- r2. | % 30
  bes4.--^\markup { \italic "rit." } f4.-- r2. | % 31
  ees4.--\!\mp bes,4.-- r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ces \major \tempo "Easy swing" 4 = 108 \mark \default ces4--\mf ees4-- ges,4-- des4-- | % 1
  ges,4-- des4-- ges4-- aes,4-- | % 2
  ges,4-- bes,4-- des4-- aes,4-- | % 3
  ces4-- ges,4-- ces'4-- des4-- | % 4
  ces4-- ees4-- ges,4-- des4-- \breathe | % 5
  ges4-- des4-- ges4-- aes4-- | % 6
  ges4-- bes4-- des4-- aes4-- | % 7
  ces4-- ges,4-- ces'4-- ges,4-- | % 8
  \break
  \mark \default ces4--\mp ees4-- ges,4-- des4-- | % 9
  des4-- aes,4-- des'4-- ees4-- \breathe | % 10
  ges4-- bes4-- des4-- aes4-- | % 11
  ces4-- ges,4-- ces'4-- des4-- | % 12
  ces'4--\< ees'4-- ges4-- des'4-- | % 13
  fes4-- ces4-- fes'4-- ges4-- | % 14
  des4-- fes4-- aes,4-- ees4-- \breathe | % 15
  ges,4--\! des4-- ges4-- des4-- | % 16
  \break
  \key b \major \mark \default e4--\f gis4-- b,4-- fis4-- | % 17
  b,4-- fis,4-- b4-- cis4-- | % 18
  dis4-- fis4-- ais,4-- e4-- | % 19
  e4-- b,4-- e'4-- fis4-- \breathe | % 20
  b4--\< dis'4-- fis4-- cis'4-- | % 21
  dis'4-- ais4-- dis'4-- e'4-- | % 22
  e4-- gis4-- b,4-- fis4-- | % 23
  fis4--\! cis4-- fis4-- cis4-- | % 24
  \break
  \mark \default b,4--\mf dis4-- fis,4-- cis4-- \breathe | % 25
  fis,4-- cis4-- fis4-- gis,4-- | % 26
  fis,4-- ais,4-- cis4-- gis,4-- | % 27
  b,4-- fis,4-- b4-- cis4-- | % 28
  e4--\> gis4-- b,4-- fis4-- | % 29
  cis4-- gis,4-- cis'4-- dis4-- \breathe | % 30
  fis4--^\markup { \italic "rit." } ais4-- cis4-- gis4-- | % 31
  b,4--\!\mp fis,4-- b4-- fis,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key ges \major \tempo "Moderato" 4 = 66 \mark \default ges1~--\p ges4 | % 1
  ees1~-- ees4 | % 2
  ces1~-- ces4 \breathe | % 3
  des1~-- des4 | % 4
  ges1~-- ges4 | % 5
  ees1~-- ees4 \breathe | % 6
  ces1~-- ces4 | % 7
  des1~-- des4 | % 8
  \break
  \mark \default ges4--\mp bes4-- des4-- aes4-- aes4-- \breathe | % 9
  ees4-- bes,4-- bes,4-- f4-- f4-- | % 10
  ces4-- ees4-- ges,4-- des4-- des4-- | % 11
  des4-- aes,4-- aes,4-- ees4-- ees4-- \breathe | % 12
  ges4--\< bes4-- des4-- aes4-- aes4-- | % 13
  ees4-- bes,4-- bes,4-- f4-- f4-- | % 14
  ces4-- ees4-- ges,4-- des4-- des4-- \breathe | % 15
  des4--\! aes,4-- aes,4-- ees4-- ees4-- | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default ges4--\mf bes4-- des4-- aes4-- aes4-- | % 17
  ees4-- bes,4-- bes,4-- f4-- f4-- \breathe | % 18
  ces4-- ees4-- ges,4-- des4-- des4-- | % 19
  des4-- aes,4-- aes,4-- ees4-- ees4-- | % 20
  ges4--\< bes4-- des4-- aes4-- aes4-- \breathe | % 21
  ees4-- bes,4-- bes,4-- f4-- f4-- | % 22
  ces4-- ees4-- ges,4-- des4-- des4-- | % 23
  des4--\! aes,4-- aes,4-- ees4-- ees4-- \breathe | % 24
  \break
  \mark \default ges4--\f bes4-- des4-- aes4-- aes4-- | % 25
  ees4-- bes,4-- bes,4-- f4-- f4-- | % 26
  ces4-- ees4-- ges,4-- des4-- des4-- \breathe | % 27
  des4-- aes,4-- aes,4-- ees4-- ees4-- | % 28
  ges4--\> bes4-- des4-- aes4-- aes4-- | % 29
  ees4-- bes,4-- bes,4-- f4-- f4-- \breathe | % 30
  des'4--^\markup { \italic "rit." } f4-- aes4-- ees'4-- ees'4-- | % 31
  ges4--\!\mp des4-- des4-- aes4-- aes4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Bassoon 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Moderato" 4 = 90 \mark \default ees,1--\mp | % 1
  aes,1-- | % 2
  des,1-- | % 3
  bes,,1-- \breathe | % 4
  ees,1-- | % 5
  aes,1-- | % 6
  des1-- | % 7
  bes,1-- \breathe | % 8
  \break
  \mark \default ees4-. r4 bes,4-. r4 | % 9
  aes4-. r4 ees4-. r4 | % 10
  des4-. r4 aes,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees4-.\< r4 bes,4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  des'4-. r4 aes4-. r4 | % 15
  bes4-.\! r4 f4-. r4 | % 16
  \break
  \mark \default ees4--\mf ges4-- bes,4-- f4-- | % 17
  aes4-- ees4-- ees4-- bes4-- | % 18
  des4-- f4-- aes,4-- ees4-- | % 19
  bes,4-- f,4-- f,4-- ces4-- \breathe | % 20
  ees4--\< ges4-- bes,4-- f4-- | % 21
  aes4-- ees4-- ees4-- bes4-- | % 22
  des'4-- f4-- aes4-- ees'4-- | % 23
  bes4--\! f4-- f4-- ces'4-- \breathe | % 24
  \break
  \mark \default ees2--\f bes,2-- | % 25
  aes2-- ees2-- | % 26
  des2-- aes,2-- | % 27
  bes,2-- f,2-- \breathe | % 28
  ees2--\> bes,2-- | % 29
  ces2-- ees2-- | % 30
  bes,2--^\markup { \italic "rit." } f,2-- | % 31
  ees2--\!\mp bes,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegro maestoso" 2 = 54 \mark \default ais,4\f ais,4 ais,2 | % 1
  eis,4 eis,4 eis,2 | % 2
  ais,4 ais,4 ais,2 | % 3
  gisis,4. gisis,4 gisis,4. | % 4
  ais,2 ais,2 \breathe | % 5
  eis,4 eis,4 eis,2 | % 6
  eis,4 eis,2 eis,4 | % 7
  ais,1 | % 8
  \break
  \key des \major \mark \default des2--\mp aes,2-- | % 9
  ees2-- bes,2-- \breathe | % 10
  aes2-- ees2-- | % 11
  des2-- aes,2-- | % 12
  des2--\< aes,2-- | % 13
  aes,2-- ees2-- | % 14
  bes,2-- f,2-- \breathe | % 15
  des2--\! aes,2-- | % 16
  \break
  \key bes \minor \tempo "Più mosso" 2 = 58 \mark \default ees4--\f ges4-- bes,4-- f4-- | % 17
  bes,4-- f,4-- f,4-- c4-- | % 18
  ees4-- ges4-- bes,4-- f4-- | % 19
  bes4-- f4-- f4-- c'4-- | % 20
  ges4--\< bes4-- des4-- aes4-- \breathe | % 21
  f4-- c4-- c4-- ges4-- | % 22
  ges4-- bes4-- des4-- aes4-- | % 23
  f4--\! c4-- c4-- ges4-- | % 24
  \break
  \mark \default bes,4-.\ff r4 f,4-. r4 | % 25
  ges,4-. r4 des4-. r4 | % 26
  aes,4-. r4 ees4-. r4 | % 27
  des4-. r4 aes,4-. r4 | % 28
  ges4-.\> r4 des4-. r4 | % 29
  aes4-. r4 ees4-. r4 | % 30
  f4-.^\markup { \italic "rit." } r4 c4-. r4 | % 31
  bes4-.\!\mp r4 f4-. r4 | % 32
 \bar "|." } }
 } }

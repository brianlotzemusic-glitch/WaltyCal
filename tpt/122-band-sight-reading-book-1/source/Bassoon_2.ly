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

\bookpart {  \header { title = "No. 1" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Easy swing" 4 = 120 \mark \default ees,4--\mf g,4-- bes,4-- f,4-- | % 1
  aes,4-- ees,4-- aes,4-- bes,4-- | % 2
  f,4-- aes,4-- c4-- g,4-- | % 3
  bes,4-- f,4-- bes,4-- c4-- \breathe | % 4
  ees,4-- g,4-- bes,4-- f,4-- | % 5
  f,4-- c4-- f,4-- g,4-- | % 6
  bes,4-- d,4-- f,4-- c4-- | % 7
  ees,4-- bes,4-- ees,4-- bes,4-- \breathe | % 8
  \break
  \key aes \major \mark \default aes,4--\mp c4-- ees,4-- bes,4-- | % 9
  bes,4-- f,4-- bes,4-- c4-- | % 10
  ees,4-- g,4-- bes,4-- f,4-- | % 11
  aes,4-- ees,4-- aes,4-- bes,4-- \breathe | % 12
  aes,4--\< c4-- ees,4-- bes,4-- | % 13
  des4-- aes,4-- des4-- des4-- | % 14
  des4-- f,4-- aes,4-- des4-- | % 15
  aes,4--\! ees,4-- aes,4-- ees,4-- \breathe | % 16
  \break
  \key ees \major \mark \default bes,4--\f d,4-- f,4-- c4-- | % 17
  ees,4-- g,4-- ees,4-- f,4-- | % 18
  aes,4-- c4-- ees,4-- bes,4-- | % 19
  g,4-- d,4-- g,4-- aes,4-- \breathe | % 20
  g,4--\< bes,4-- d,4-- aes,4-- | % 21
  aes,4-- ees,4-- aes,4-- bes,4-- | % 22
  f,4-- aes,4-- c4-- g,4-- | % 23
  bes,4--\! f,4-- bes,4-- f,4-- \breathe | % 24
  \break
  \mark \default ees,4--\mf g,4-- bes,4-- f,4-- | % 25
  ees,4-- bes,4-- ees,4-- f,4-- | % 26
  aes,4-- aes,4-- c4-- bes,4-- | % 27
  aes,4-- ees,4-- aes,4-- bes,4-- \breathe | % 28
  aes,4--\> c4-- ees,4-- bes,4-- | % 29
  f,4-- c4-- f,4-- g,4-- | % 30
  bes,4--^\markup { \italic "rit." } d,4-- f,4-- c4-- | % 31
  ees,4--\!\mp bes,4-- ees,4-- bes,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key g \minor \tempo "Tempo di valse" 4 = 116 \mark \default bes,4--\mp r2 | % 1
  f,4-- r2 | % 2
  c4-- r2 | % 3
  g,4-- r2 | % 4
  g,4-- r2 | % 5
  d,4-- r2 | % 6
  fis,4-- r2 | % 7
  d,4-- r2 | % 8
  \break
  \mark \default c4--\mf r2 | % 9
  d,4-- r2 | % 10
  ees,4-- r2 | % 11
  a,4-- r2 | % 12
  g,4--\< r2 | % 13
  g,4-- r2 | % 14
  g,4-- r2 | % 15
  a,4--\! r2 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default c4--\f r2 | % 17
  g,4-- r2 | % 18
  g,4-- r2 | % 19
  a,4-- r2 | % 20
  g,4--\< r2 | % 21
  f,4-- r2 | % 22
  c4-- r2 | % 23
  a,4--\! r2 | % 24
  \break
  \mark \default g,2\mf g,4 | % 25
  d,2. | % 26
  c4 c2 | % 27
  bes,2 bes,4 | % 28
  ees,2\> ees,4 | % 29
  ees,2 \breathe ees,4 | % 30
  d,2^\markup { \italic "rit." } d,4 | % 31
  g,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 58 \mark \default bes,2.--\p | % 1
  g,2.-- | % 2
  ees,2.-- \breathe | % 3
  f,2.-- | % 4
  bes,2.-- | % 5
  g,2.-- \breathe | % 6
  ees,2.-- | % 7
  f,2.-- | % 8
  \break
  \mark \default bes,4--\mp d,4-- f,4-- \breathe | % 9
  g,4-- d,4-- d,4-- | % 10
  ees,4-- g,4-- bes,4-- | % 11
  f,4-- c4-- c4-- \breathe | % 12
  bes,4--\< d,4-- f,4-- | % 13
  g,4-- d,4-- d,4-- | % 14
  ees,4-- g,4-- bes,4-- \breathe | % 15
  f,4--\! c4-- c4-- | % 16
  \break
  \mark \default bes,4--\mf d,4-- f,4-- | % 17
  g,4-- d,4-- d,4-- \breathe | % 18
  ees,4-- g,4-- bes,4-- | % 19
  f,4-- c4-- c4-- | % 20
  bes,4--\< d,4-- f,4-- \breathe | % 21
  g,4-- d,4-- d,4-- | % 22
  ees,4-- g,4-- bes,4-- | % 23
  f,4--\! c4-- c4-- \breathe | % 24
  \break
  \mark \default d,4--\f d,4-- f,4-- | % 25
  g,4-- d,4-- d,4-- | % 26
  ees,4-- g,4-- bes,4-- \breathe | % 27
  f,4-- c4-- c4-- | % 28
  bes,4--\> d,4-- f,4-- | % 29
  g,4-- d,4-- d,4-- \breathe | % 30
  f,4--^\markup { \italic "rit." } a,4-- c4-- | % 31
  bes,4--\!\mp f,4-- f,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro maestoso" 2 = 46 \mark \default bes,4\f bes,2 bes,4 | % 1
  c4 c2. | % 2
  f,4 f,2 f,4 \breathe | % 3
  bes,4 bes,2. | % 4
  g,2. g,4 | % 5
  c4 c2. \breathe | % 6
  a,4 a,2 a,4 | % 7
  bes,1 | % 8
  \break
  \key f \major \mark \default f,2--\mp c2-- \breathe | % 9
  g,2-- d,2-- | % 10
  c2-- g,2-- | % 11
  f,2-- c2-- \breathe | % 12
  d,2--\< a,2-- | % 13
  a,2-- e,2-- | % 14
  bes,2-- f,2-- \breathe | % 15
  f,2--\! c2-- | % 16
  \break
  \key bes \major \tempo "Più mosso" 2 = 49 \mark \default bes,4--\f d,4-- f,4-- c4-- | % 17
  ees,4-- bes,4-- bes,4-- f,4-- \breathe | % 18
  d,4-- f,4-- a,4-- ees,4-- | % 19
  c4-- g,4-- g,4-- c4-- | % 20
  f,4--\< a,4-- c4-- g,4-- | % 21
  bes,4-- f,4-- f,4-- c4-- \breathe | % 22
  c4-- ees,4-- g,4-- c4-- | % 23
  f,4--\! c4-- c4-- g,4-- | % 24
  \break
  \mark \default bes,4-.\ff r4 f,4-. r4 | % 25
  g,4-. r4 d,4-. r4 | % 26
  c4-. r4 g,4-. r4 | % 27
  f,4-. r4 c4-. r4 | % 28
  g,4-.\> r4 d,4-. r4 | % 29
  c4-. r4 g,4-. r4 | % 30
  a,4-.^\markup { \italic "rit." } r4 c4-. r4 | % 31
  bes,4-.\!\mp r4 f,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \minor \tempo "Allegretto" 4 = 82 \mark \default d,1--\mp | % 1
  g,1-- | % 2
  c1-- \breathe | % 3
  a,1-- | % 4
  d,1-- | % 5
  g,1-- \breathe | % 6
  c1-- | % 7
  a,1-- | % 8
  \break
  \mark \default d,4-. r4 a,4-. r4 | % 9
  g,4-. r4 d,4-. r4 | % 10
  c4-. r4 g,4-. r4 | % 11
  a,4-. r4 e,4-. r4 | % 12
  d,4-.\< r4 a,4-. r4 | % 13
  g,4-. r4 d,4-. r4 | % 14
  c4-. r4 g,4-. r4 | % 15
  a,4-.\! r4 e,4-. r4 | % 16
  \break
  \mark \default d,4--\mf f,4-- a,4-- e,4-- | % 17
  g,4-- d,4-- d,4-- a,4-- | % 18
  c4-- e,4-- g,4-- c4-- \breathe | % 19
  a,4-- e,4-- e,4-- bes,4-- | % 20
  d,4--\< f,4-- a,4-- e,4-- | % 21
  g,4-- d,4-- d,4-- a,4-- \breathe | % 22
  c4-- e,4-- g,4-- c4-- | % 23
  a,4--\! e,4-- e,4-- bes,4-- | % 24
  \break
  \mark \default d,2--\f a,2-- \breathe | % 25
  g,2-- d,2-- | % 26
  c2-- g,2-- | % 27
  a,2-- e,2-- \breathe | % 28
  d,2--\> a,2-- | % 29
  g,2-- d,2-- | % 30
  a,2--^\markup { \italic "rit." } e,2-- \breathe | % 31
  d,2--\!\mp a,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Latin groove" 4 = 102 \mark \default f,4.--\mf c8-. f,4.-- g,8-. | % 1
  des4.-- aes,8-. des4-- des4-- | % 2
  bes,4.-- f,8-. bes,4.-- c8-. | % 3
  ees,4.-- bes,8-. ees,4-- f,4-- \breathe | % 4
  aes,4.-- ees,8-. aes,4.-- bes,8-. | % 5
  des4.-- aes,8-. des4-- des4-- | % 6
  e,4.-- g,8-. e,4.-- f,8-. | % 7
  f,4.-- c8-. f,4-- g,4-- \breathe | % 8
  \break
  \mark \default f,4.--\mp c8-. f,4.-- g,8-. | % 9
  des4.-- aes,8-. des4-- des4-- | % 10
  ees,4.-- bes,8-. ees,4.-- f,8-. | % 11
  c4.-- g,8-. c4-- des4-- \breathe | % 12
  f,4.--\< c8-. f,4.-- g,8-. | % 13
  ees,4.-- bes,8-. ees,4-- f,4-- | % 14
  f,4.-- c8-. f,4.-- g,8-. | % 15
  c4.--\! g,8-. c4-- des4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 110 \mark \default f,4.--\mf c8-. f,4.-- g,8-. | % 17
  f,4.-- c8-. f,4-- g,4-- | % 18
  des4.-- aes,8-. des4.-- des8-. | % 19
  bes,4.-- f,8-. bes,4-- c4-- \breathe | % 20
  ees,4.--\< bes,8-. ees,4.-- f,8-. | % 21
  aes,4.-- ees,8-. aes,4-- bes,4-- | % 22
  bes,4.-- f,8-. bes,4.-- c8-. | % 23
  c4.--\! g,8-. c4-- des4-- \breathe | % 24
  \break
  \mark \default f,4.--\f c8-. f,4.-- g,8-. | % 25
  des4.-- aes,8-. des4-- des4-- | % 26
  bes,4.-- f,8-. bes,4.-- c8-. | % 27
  bes,4.-- f,8-. bes,4-- c4-- \breathe | % 28
  f,4.--\> aes,8-. f,4.-- g,8-. | % 29
  ees,4.-- bes,8-. ees,4-- f,4-- | % 30
  e,4.--^\markup { \italic "rit." } g,8-. e,4.-- f,8-. | % 31
  f,4.--\!\mp c8-. f,4-- g,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Rock" 4 = 120 \mark \default f,8->\mf f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 1
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 2
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 3
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> f,8-. bes,8-. c8-. \breathe | % 4
  f,8-> f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 5
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. | % 6
  e,8-> e,8-. e,8-. e,8-. e,8-> e,8-. g,8-. f,8-. | % 7
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. \breathe | % 8
  \break
  \key bes \major \mark \default bes,8->\mp bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 9
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. | % 10
  c8-> c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 11
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. \breathe | % 12
  bes,8->\< bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 13
  c8-> c8-. c8-. c8-. c8-> g,8-. c8-. c8-. | % 14
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. d,8-. c8-. | % 15
  bes,8->\! bes,8-. bes,8-. bes,8-. bes,8-> f,8-. bes,8-. c8-. \breathe | % 16
  \break
  \key f \major \mark \default f,8->\f f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 17
  f,8-> f,8-. f,8-. f,8-. f,8-> c8-. f,8-. g,8-. | % 18
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 19
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. \breathe | % 20
  c8->\< c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 21
  a,8-> a,8-. a,8-. a,8-. a,8-> c8-. a,8-. bes,8-. | % 22
  g,8-> g,8-. g,8-. g,8-. g,8-> g,8-. d,8-. a,8-. | % 23
  c8->\! c8-. c8-. c8-. c8-> g,8-. c8-. c8-. \breathe | % 24
  \break
  \mark \default f,8->\ff f,8-. f,8-. f,8-. f,8-> f,8-. c8-. g,8-. | % 25
  d,8-> d,8-. d,8-. d,8-. d,8-> a,8-. d,8-. e,8-. | % 26
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 27
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. \breathe | % 28
  bes,8->\> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 29
  g,8-> g,8-. g,8-. g,8-. g,8-> d,8-. g,8-. a,8-. | % 30
  c8->^\markup { \italic "rit." } c8-. c8-. c8-. c8-> c8-. g,8-. c8-. | % 31
  a,8->\!\mp a,8-. a,8-. a,8-. a,8-> c8-. a,8-. bes,8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Moderato" 4 = 64 \mark \default aes,1--\p | % 1
  f,1-- \breathe | % 2
  f,1-- | % 3
  ees,1-- \breathe | % 4
  aes,1-- | % 5
  f,1-- \breathe | % 6
  f,1-- | % 7
  ees,1-- \breathe | % 8
  \break
  \mark \default c4-.\mp r4 ees,4-. r4 | % 9
  f,4-. r4 c4-. r4 | % 10
  des4-. r4 aes,4-. r4 | % 11
  ees,4-. r4 bes,4-. r4 | % 12
  aes,4-.\< r4 ees,4-. r4 | % 13
  f,4-. r4 c4-. r4 | % 14
  f,4-. r4 aes,4-. r4 | % 15
  ees,4-.\! r4 bes,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default c4--\mf c4-- ees,4-- des4-- | % 17
  f,4-- c4-- c4-- g,4-- | % 18
  des4-- f,4-- aes,4-- des4-- \breathe | % 19
  ees,4-- bes,4-- bes,4-- f,4-- | % 20
  aes,4--\< c4-- ees,4-- bes,4-- | % 21
  f,4-- c4-- c4-- g,4-- \breathe | % 22
  f,4-- f,4-- aes,4-- g,4-- | % 23
  ees,4--\! bes,4-- bes,4-- f,4-- | % 24
  \break
  \mark \default aes,2--\f \breathe ees,2-- | % 25
  f,2-- c2-- | % 26
  des2-- aes,2-- \breathe | % 27
  ees,2-- bes,2-- | % 28
  aes,2--\> ees,2-- | % 29
  f,2-- \breathe c2-- | % 30
  ees,2--^\markup { \italic "rit." } bes,2-- | % 31
  aes,2--\!\mp ees,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Moderato" 4 = 96 \mark \default c1--\mp | % 1
  c1-- | % 2
  f,1-- \breathe | % 3
  g,1-- | % 4
  c1-- | % 5
  c1-- \breathe | % 6
  f,1-- | % 7
  g,1-- | % 8
  \break
  \mark \default c4-. r4 g,4-. r4 | % 9
  c4-. r4 ees,4-. r4 | % 10
  f,4-. r4 c4-. r4 | % 11
  g,4-. r4 d,4-. r4 | % 12
  c4-.\< r4 g,4-. r4 | % 13
  c4-. r4 ees,4-. r4 | % 14
  f,4-. r4 c4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \mark \default c4--\mf ees,4-- g,4-- c4-- | % 17
  c4-- ees,4-- ees,4-- c4-- | % 18
  f,4-- aes,4-- c4-- g,4-- \breathe | % 19
  g,4-- d,4-- d,4-- aes,4-- | % 20
  c4--\< ees,4-- g,4-- c4-- | % 21
  c4-- ees,4-- ees,4-- c4-- \breathe | % 22
  f,4-- aes,4-- c4-- g,4-- | % 23
  g,4--\! d,4-- d,4-- aes,4-- | % 24
  \break
  \mark \default c2--\f g,2-- \breathe | % 25
  c2-- ees,2-- | % 26
  f,2-- c2-- | % 27
  g,2-- d,2-- \breathe | % 28
  c2--\> g,2-- | % 29
  f,2-- c2-- | % 30
  b,2--^\markup { \italic "rit." } d,2-- \breathe | % 31
  c2--\!\mp g,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegro moderato" 4 = 118 \mark \default ees,2--\mf bes,2-- | % 1
  f,2-- c2-- | % 2
  aes,2-- ees,2-- | % 3
  ees,2-- bes,2-- \breathe | % 4
  f,2-- c2-- | % 5
  aes,2-- ees,2-- | % 6
  bes,2-- f,2-- | % 7
  ees,2-- bes,2-- \breathe | % 8
  \break
  \key bes \major \mark \default bes,4-.\mp r4 f,4-. r4 | % 9
  c4-. r4 g,4-. r4 | % 10
  ees,4-. r4 bes,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  bes,4-.\< r4 f,4-. r4 | % 13
  f,4-. r4 c4-. r4 | % 14
  bes,4-. r4 f,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 127 \mark \default c2--\mf g,2-- | % 17
  g,2-- d,2-- | % 18
  g,2-- d,2-- | % 19
  aes,2-- ees,2-- \breathe | % 20
  ees,2--\< bes,2-- | % 21
  g,2-- d,2-- | % 22
  aes,2-- c2-- | % 23
  bes,2--\! f,2-- \breathe | % 24
  \break
  \mark \default ees,4--\f g,4-- bes,4-- f,4-- | % 25
  c4-- g,4-- g,4-- c4-- | % 26
  f,4-- aes,4-- c4-- g,4-- | % 27
  bes,4-- f,4-- f,4-- c4-- \breathe | % 28
  c4--\> ees,4-- g,4-- c4-- | % 29
  f,4-- c4-- c4-- g,4-- | % 30
  bes,4--^\markup { \italic "rit." } d,4-- f,4-- c4-- | % 31
  ees,4--\!\mp bes,4-- bes,4-- f,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key des \major \tempo "Moderato" 2 = 52 \mark \default des4\f des4 des2 | % 1
  des4. des4. des4 | % 2
  ges,4 ges,4 ges,2 | % 3
  ges,4. ges,4. ges,4 \breathe | % 4
  des4 des4 des2 | % 5
  des4. des4. des4 | % 6
  c4. c4. c4 | % 7
  des1 \breathe | % 8
  \break
  \key ges \major \mark \default ges,2--\mp des2-- | % 9
  ces2-- ges,2-- | % 10
  des2-- aes,2-- | % 11
  ges,2-- \breathe des2-- | % 12
  ees,2--\< bes,2-- | % 13
  ces2-- ges,2-- | % 14
  ges,2-- des2-- \breathe | % 15
  ges,2--\! des2-- | % 16
  \break
  \key des \major \mark \default bes,4--\f des4-- f,4-- c4-- | % 17
  bes,4-- f,4-- f,4-- c4-- | % 18
  f,4-- aes,4-- c4-- ges,4-- \breathe | % 19
  f,4-- c4-- c4-- ges,4-- | % 20
  ges,4--\< bes,4-- des4-- aes,4-- | % 21
  des4-- aes,4-- aes,4-- des4-- | % 22
  ees,4-- ges,4-- bes,4-- f,4-- \breathe | % 23
  aes,4--\! ees,4-- ees,4-- bes,4-- | % 24
  \break
  \mark \default des4-.\ff r4 aes,4-. r4 | % 25
  aes,4-. r4 ees,4-. r4 | % 26
  ees,4-. r4 bes,4-. r4 | % 27
  bes,4-. r4 f,4-. r4 | % 28
  ges,4-.\> r4 des4-. r4 | % 29
  ees,4-. r4 bes,4-. r4 | % 30
  c4-.^\markup { \italic "rit." } r4 ees,4-. r4 | % 31
  des4-.\!\mp r4 aes,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Andante" 4 = 76 \mark \default c1--\p | % 1
  ees,1-- | % 2
  bes,1-- \breathe | % 3
  ees,1-- | % 4
  g,1-- | % 5
  c1-- \breathe | % 6
  b,1-- | % 7
  c1-- | % 8
  \break
  \mark \default g,4-.\mp r4 d,4-. r4 | % 9
  ees,4-. r4 g,4-. r4 | % 10
  f,4-. r4 c4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ees,4-.\< r4 bes,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  f,4-. r4 c4-. r4 | % 15
  g,4-.\! r4 d,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 82 \mark \default c4--\f ees,4-- g,4-- c4-- | % 17
  aes,4-- ees,4-- ees,4-- bes,4-- | % 18
  bes,4-- d,4-- f,4-- c4-- \breathe | % 19
  g,4-- bes,4-- bes,4-- aes,4-- | % 20
  f,4--\< aes,4-- c4-- g,4-- | % 21
  c4-- g,4-- g,4-- c4-- \breathe | % 22
  f,4-- aes,4-- c4-- g,4-- | % 23
  g,4--\! d,4-- d,4-- aes,4-- | % 24
  \break
  \mark \default c2\mf c4 c4 \breathe | % 25
  aes,2 aes,4 aes,4 | % 26
  f,4 f,2. | % 27
  aes,8 aes,4 aes,4 aes,4. \breathe | % 28
  f,4\> f,2. | % 29
  f,4 f,2. | % 30
  b,2.^\markup { \italic "rit." } \breathe b,4 | % 31
  c1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Andante" 4 = 72 \mark \default f,1--\p | % 1
  bes,1-- | % 2
  d,1-- \breathe | % 3
  c1-- | % 4
  f,1-- | % 5
  bes,1-- \breathe | % 6
  g,1-- | % 7
  c1-- | % 8
  \break
  \mark \default f,4-.\mp r4 c4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  d,4-. r4 a,4-. r4 | % 11
  c4-. r4 g,4-. r4 | % 12
  a,4-.\< r4 c4-. r4 | % 13
  bes,4-. r4 f,4-. r4 | % 14
  bes,4-. r4 d,4-. r4 | % 15
  c4-.\! r4 g,4-. r4 | % 16
  \break
  \mark \default f,4--\mf a,4-- c4-- g,4-- | % 17
  bes,4-- f,4-- f,4-- c4-- | % 18
  d,4-- f,4-- a,4-- e,4-- \breathe | % 19
  c4-- g,4-- g,4-- c4-- | % 20
  a,4--\< a,4-- c4-- bes,4-- | % 21
  bes,4-- f,4-- f,4-- c4-- \breathe | % 22
  bes,4-- bes,4-- d,4-- c4-- | % 23
  c4--\! g,4-- g,4-- c4-- | % 24
  \break
  \mark \default f,2--\f \breathe c2-- | % 25
  bes,2-- f,2-- | % 26
  d,2-- a,2-- \breathe | % 27
  c2-- g,2-- | % 28
  f,2--\> c2-- | % 29
  d,2-- \breathe f,2-- | % 30
  c2--^\markup { \italic "rit." } g,2-- | % 31
  f,2--\!\mp c2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Straight eighths" 4 = 116 \mark \default aes8->\mf aes8-. aes8-. aes8-. aes8-> aes8-. ees8-. bes8-. | % 1
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. | % 2
  des8-> des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. | % 3
  aes8-> aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. | % 4
  ees8-> ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. \breathe | % 5
  f8-> f8-. f8-. f8-. f8-> c8-. f8-. g8-. | % 6
  ees8-> ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 7
  aes8-> aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. | % 8
  \break
  \key ees \major \mark \default ees8->\mp ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 9
  bes,8-> bes,8-. bes,8-. bes8-. bes,8-> f8-. bes,8-. c8-. \breathe | % 10
  bes,8-> bes,8-. bes8-. bes,8-. bes,8-> bes,8-. f8-. c8-. | % 11
  c8-> c8-. c8-. c'8-. c8-> g,8-. c8-. d8-. | % 12
  ees8->\< ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 13
  c8-> c8-. c8-. c'8-. c8-> g,8-. c8-. d8-. | % 14
  f8-> f8-. f8-. f8-. f8-> f8-. c8-. g8-. \breathe | % 15
  ees8->\! ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 125 \mark \default ees,8->\f ees,8-. ees8-. ees,8-. ees,8-> ees,8-. bes,,8-. f,8-. | % 17
  aes,8-> aes,8-. aes,8-. aes,8-. aes,8-> ees,8-. aes,8-. bes,8-. | % 18
  des8-> des8-. des8-. des8-. des8-> des8-. aes,8-. ees8-. | % 19
  aes,8-> aes,8-. aes,8-. aes,8-. aes,8-> ees,8-. aes,8-. bes,8-. \breathe | % 20
  ees,8->\< ees,8-. ees8-. ees,8-. ees,8-> ees,8-. bes,,8-. f,8-. | % 21
  aes,8-> aes,8-. aes,8-. aes,8-. aes,8-> ees,8-. aes,8-. bes,8-. | % 22
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. c8-. | % 23
  ees8->\! ees8-. ees8-. ees8-. ees8-> bes,8-. ees8-. ees8-. | % 24
  \break
  \mark \default aes8->\ff aes8-. aes8-. aes8-. aes8-> aes8-. ees8-. bes8-. \breathe | % 25
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. | % 26
  des8-> des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. | % 27
  aes8-> aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. | % 28
  f8->\> f8-. f8-. f8-. f8-> f8-. c8-. g8-. | % 29
  bes,8-> bes,8-. bes,8-. bes8-. bes,8-> f8-. bes,8-. c8-. \breathe | % 30
  ees8->^\markup { \italic "rit." } ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 31
  aes8->\!\mp aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 98 \mark \default g,1--\mp | % 1
  ees,1-- | % 2
  c,1-- | % 3
  d,1-- \breathe | % 4
  g,1-- | % 5
  ees1-- | % 6
  c1-- | % 7
  d,1-- \breathe | % 8
  \break
  \mark \default g4-. r4 d4-. r4 | % 9
  ees4-. r4 bes,4-. r4 | % 10
  c4-. r4 g,4-. r4 | % 11
  d4-. r4 a,4-. r4 | % 12
  g4-.\< r4 d4-. r4 | % 13
  ees'4-. r4 bes4-. r4 | % 14
  c'4-. r4 g4-. r4 | % 15
  d4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default g4--\mf bes4-- d4-- a4-- | % 17
  ees4-- bes,4-- bes,4-- f4-- | % 18
  c4-- ees4-- g,4-- d4-- | % 19
  d4-- a,4-- a,4-- ees4-- \breathe | % 20
  g4--\< bes4-- d4-- a4-- | % 21
  ees'4-- bes4-- bes4-- ees'4-- | % 22
  c'4-- ees'4-- g4-- d'4-- | % 23
  d4--\! a,4-- a,4-- ees4-- \breathe | % 24
  \break
  \mark \default g2--\f d2-- | % 25
  ees2-- bes,2-- | % 26
  c2-- g,2-- | % 27
  d2-- a,2-- \breathe | % 28
  g2--\> d2-- | % 29
  c'2-- g2-- | % 30
  d'2--^\markup { \italic "rit." } a2-- | % 31
  g2--\!\mp d2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key bes \major \tempo "Alla marcia" 4 = 114 \mark \default bes,8-.\mf r8 f,8-. r8 | % 1
  bes,8-. r8 f,8-. r8 | % 2
  f,8-. r8 c,8-. r8 | % 3
  f,8-. r8 c,8-. r8 | % 4
  bes,8-. r8 f,8-. r8 | % 5
  bes,8-. r8 f,8-. r8 | % 6
  f,8-. r8 c,8-. r8 | % 7
  bes,,8-. r8 f,8-. r8 | % 8
  \break
  \mark \default f,8-.\f r8 c,8-. r8 | % 9
  bes,8-. r8 f,8-. r8 | % 10
  ees8-. r8 bes,8-. r8 | % 11
  ees8-. r8 bes,8-. r8 | % 12
  bes,8-.\< r8 f,8-. r8 | % 13
  ees8-. r8 bes,8-. r8 | % 14
  bes,8-. r8 f,8-. r8 | % 15
  f,8-.\! r8 c,8-. r8 | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default bes,8-. r8 f8-. r8 | % 17
  ees8-. r8 bes,8-. r8 | % 18
  c8-. r8 g,8-. r8 | % 19
  f8-. r8 c8-. r8 | % 20
  bes,8-.\< r8 f8-. r8 | % 21
  g,8-. r8 d8-. r8 | % 22
  c8-. r8 g,8-. r8 | % 23
  f8-.\! r8 c8-. r8 | % 24
  \break
  \mark \default bes8-.\ff r8 f8-. r8 | % 25
  bes8-. r8 f8-. r8 | % 26
  d8-. r8 a,8-. r8 | % 27
  d8-. r8 a,8-. r8 | % 28
  ees8-.\> r8 bes,8-. r8 | % 29
  c8-. r8 g,8-. r8 | % 30
  f8-.^\markup { \italic "rit." } r8 c8-. r8 | % 31
  bes8-.\!\mp r8 f8-. r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Vivace" 4 = 116 \mark \default ees,2--\mf bes,,2-- | % 1
  ees,2-- bes,,2-- | % 2
  aes,2-- ees,2-- | % 3
  f,2-- c,2-- | % 4
  bes,2-- \breathe f,2-- | % 5
  ees2-- bes,2-- | % 6
  bes,2-- f,2-- | % 7
  ees,2-- bes,,2-- | % 8
  \break
  \key aes \major \mark \default aes,4-.\mp r4 ees4-. r4 | % 9
  aes,4-. r4 ees4-. r4 | % 10
  bes,4-. r4 f4-. r4 | % 11
  ees4-. r4 bes,4-. r4 | % 12
  aes4-.\< r4 ees4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  des'4-. r4 aes4-. r4 | % 15
  aes4-.\! r4 ees4-. r4 | % 16
  \break
  \key ees \major \mark \default ees,2--\mf bes,,2-- | % 17
  g,2-- d,2-- | % 18
  c2-- g,2-- | % 19
  aes,2-- ees,2-- | % 20
  bes,,2--\< \breathe f,2-- | % 21
  bes,,2-- f,2-- | % 22
  f,2-- c,2-- | % 23
  bes,2--\! f,2-- | % 24
  \break
  \mark \default ees4--\f g4-- bes,4-- f4-- \breathe | % 25
  ees4-- bes,4-- bes,4-- f4-- | % 26
  bes,4-- d4-- f4-- c4-- | % 27
  ees4-- bes,4-- bes,4-- f4-- | % 28
  aes4--\> c'4-- ees4-- bes4-- | % 29
  f4-- c4-- c4-- g4-- \breathe | % 30
  bes4--^\markup { \italic "rit." } d'4-- f4-- c'4-- | % 31
  ees4--\!\mp bes,4-- bes,4-- f4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Adagio" 4 = 58 \mark \default d2.--\p | % 1
  c2.-- | % 2
  bes,2.-- \breathe | % 3
  a,2.-- | % 4
  d2.-- | % 5
  g,2.-- \breathe | % 6
  bes,2.-- | % 7
  a2.-- | % 8
  \break
  \mark \default d4--\mp f4-- a,4-- \breathe | % 9
  c4-- g,4-- g,4-- | % 10
  bes,4-- d4-- f4-- | % 11
  a,4-- e4-- e4-- \breathe | % 12
  d4--\< f4-- a,4-- | % 13
  g,4-- d4-- d4-- | % 14
  bes,4-- d4-- f4-- \breathe | % 15
  a4--\! e4-- e4-- | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default d4--\mf f4-- a,4-- | % 17
  c4-- g,4-- g,4-- | % 18
  bes,4-- d4-- f4-- \breathe | % 19
  a,4-- e4-- e4-- | % 20
  d4--\< f4-- a,4-- | % 21
  g,4-- d4-- d4-- | % 22
  bes,4-- d4-- f4-- \breathe | % 23
  a4--\! e4-- e4-- | % 24
  \break
  \mark \default d4--\f f4-- a,4-- | % 25
  c'4-- g4-- g4-- | % 26
  bes4-- d'4-- f4-- \breathe | % 27
  a4-- e4-- e4-- | % 28
  d4--\> f4-- a,4-- | % 29
  g4-- d4-- d4-- | % 30
  a,4--^\markup { \italic "rit." } cis4-- e4-- \breathe | % 31
  d4--\!\mp a,4-- a,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Allegro" 4 = 82 \mark \default f,1--\mp | % 1
  bes,,1-- | % 2
  ees,1-- | % 3
  c1-- \breathe | % 4
  f,1-- | % 5
  bes,1-- | % 6
  ees1-- | % 7
  c1-- \breathe | % 8
  \break
  \mark \default f,4-. r4 c,4-. r4 | % 9
  bes,,4-. r4 f,4-. r4 | % 10
  ees,4-. r4 bes,,4-. r4 | % 11
  c4-. r4 g,4-. r4 | % 12
  f,4-.\< r4 c,4-. r4 | % 13
  bes,4-. r4 f,4-. r4 | % 14
  ees4-. r4 bes,4-. r4 | % 15
  c4-.\! r4 g,4-. r4 | % 16
  \break
  \mark \default f,4--\mf aes,4-- c,4-- g,4-- | % 17
  bes,,4-- f,4-- f,4-- c,4-- | % 18
  ees,4-- g,4-- bes,,4-- f,4-- | % 19
  c4-- g,4-- g,4-- des4-- \breathe | % 20
  f,4--\< aes,4-- c,4-- g,4-- | % 21
  bes,4-- f,4-- f,4-- c4-- | % 22
  ees4-- g,4-- bes,4-- ees4-- | % 23
  c4--\! g,4-- g,4-- des4-- \breathe | % 24
  \break
  \mark \default f2--\f c2-- | % 25
  bes,2-- f2-- | % 26
  ees2-- bes,2-- | % 27
  e2-- \breathe g2-- | % 28
  f2--\> c2-- | % 29
  bes2-- f2-- | % 30
  c2--^\markup { \italic "rit." } g,2-- \breathe | % 31
  f2--\!\mp c2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Tempo di valse" 4 = 132 \mark \default bes,4--\mp r2 | % 1
  f4-- r2 | % 2
  ees4-- r2 | % 3
  bes,4-- r2 | % 4
  c4-- r2 | % 5
  g,4-- r2 | % 6
  f4-- r2 | % 7
  f4-- r2 | % 8
  \break
  \key f \major \mark \default f4--\mf r2 | % 9
  d4-- r2 | % 10
  c4-- r2 | % 11
  c4-- r2 | % 12
  bes4--\< r2 | % 13
  d4-- r2 | % 14
  bes4-- r2 | % 15
  c4--\! r2 | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 142 \mark \default bes4--\f r2 | % 17
  g4-- r2 | % 18
  ees4-- r2 | % 19
  f4-- r2 | % 20
  g,4--\< r2 | % 21
  g,4-- r2 | % 22
  c4-- r2 | % 23
  c4--\! r2 | % 24
  \break
  \mark \default bes8\mf bes4 bes4. | % 25
  f4 f4 f4 | % 26
  f8 f4 f4. | % 27
  d4 d4 d4 | % 28
  ees4\> ees4 ees4 | % 29
  c4 c4 c4 | % 30
  f2^\markup { \italic "rit." } f4 | % 31
  bes,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Driving rock" 4 = 130 \mark \default f8->\mf f8-. f8-. f8-. f8-> f8-. c8-. g8-. | % 1
  c8-> c8-. c8-. c'8-. c8-> g,8-. c8-. des8-. | % 2
  f8-> f8-. f8-. f8-. f8-> f8-. c8-. g8-. | % 3
  bes8-> bes8-. bes8-. bes8-. bes8-> f8-. bes8-. c'8-. | % 4
  f8-> f8-. f8-. f8-. f8-> f8-. c8-. g8-. \breathe | % 5
  c8-> c8-. c8-. c'8-. c8-> g,8-. c8-. des8-. | % 6
  c8-> c8-. c'8-. c8-. c8-> c8-. g,8-. des8-. | % 7
  f8-> f8-. f8-. f8-. f8-> c8-. f8-. g8-. | % 8
  \break
  \key aes \major \mark \default aes,8->\mp aes,8-. aes8-. aes,8-. aes,8-> aes,8-. ees8-. bes,8-. | % 9
  des8-> des8-. des8-. des'8-. des8-> aes,8-. des8-. ees8-. \breathe | % 10
  bes,8-> bes,8-. bes8-. bes,8-. bes,8-> bes,8-. f8-. c8-. | % 11
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. | % 12
  aes8->\< aes8-. aes8-. aes8-. aes8-> aes8-. ees8-. bes8-. | % 13
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. | % 14
  aes8-> aes8-. aes8-. aes8-. aes8-> aes8-. ees8-. bes8-. \breathe | % 15
  aes8->\! aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. | % 16
  \break
  \key f \minor \mark \default des8->\f des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. | % 17
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. des'8-. | % 18
  des8-> des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. | % 19
  c'8-> c'8-. c'8-. c'8-. c'8-> g8-. c'8-. des'8-. \breathe | % 20
  des'8->\< des'8-. des'8-. des'8-. des'8-> des'8-. aes8-. ees'8-. | % 21
  f8-> f8-. f8-. f8-. f8-> c8-. f8-. g8-. | % 22
  bes8-> bes8-. bes8-. bes8-. bes8-> bes8-. f8-. c'8-. | % 23
  c'8->\! c'8-. c'8-. c'8-. c'8-> g8-. c'8-. des'8-. | % 24
  \break
  \mark \default f8->\ff f8-. f8-. f8-. f8-> f8-. c8-. g8-. \breathe | % 25
  c8-> c8-. c8-. c'8-. c8-> g,8-. c8-. des8-. | % 26
  f8-> f8-. f8-. f8-. f8-> f8-. c8-. g8-. | % 27
  c8-> c8-. c8-. c'8-. c8-> g,8-. c8-. des8-. | % 28
  des8->\> des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. | % 29
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. \breathe | % 30
  c8->^\markup { \italic "rit." } c8-. c'8-. c8-. c8-> c8-. g,8-. des8-. | % 31
  f8->\!\mp f8-. f8-. f8-. f8-> c8-. f8-. g8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Adagio" 4 = 52 \mark \default d2.--\pp | % 1
  bes,2.-- | % 2
  a,2.-- \breathe | % 3
  d2.-- | % 4
  a,2.-- | % 5
  d2.-- \breathe | % 6
  a2.-- | % 7
  d2.-- | % 8
  \break
  \mark \default a,4--\p r2 | % 9
  a,4-- r2 | % 10
  g4-- r2 | % 11
  e4-- r2 | % 12
  d4--\< r2 | % 13
  e4-- r2 | % 14
  d4-- r2 | % 15
  e4--\! r2 | % 16
  \break
  \tempo "Più mosso" 4 = 56 \mark \default a,4-.\mp r4 e4-. | % 17
  a,4-. r4 e4-. | % 18
  d4-. r4 a,4-. | % 19
  bes,4-. r4 f4-. | % 20
  a4-.\< r4 e4-. | % 21
  a4-. r4 e4-. | % 22
  bes,4-. r4 f4-. | % 23
  a4-.\! r4 e4-. | % 24
  \break
  \mark \default d,2.--\p | % 25
  a,2.-- | % 26
  a,2.-- \breathe | % 27
  d2.-- | % 28
  bes,2.--\> | % 29
  c2.-- \breathe | % 30
  a,2.--^\markup { \italic "rit." } | % 31
  d,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Moderato" 4 = 66 \mark \default aes,2.--\p | % 1
  f,2.-- | % 2
  des,2.-- | % 3
  ees,2.-- \breathe | % 4
  aes,2.-- | % 5
  f,2.-- | % 6
  des,2.-- | % 7
  ees,2.-- \breathe | % 8
  \break
  \mark \default aes,4--\mp c4-- ees4-- | % 9
  f4-- c4-- c4-- | % 10
  f4-- f4-- aes4-- | % 11
  ees4-- bes,4-- bes,4-- \breathe | % 12
  aes4--\< c'4-- ees4-- | % 13
  f4-- c4-- c4-- | % 14
  f4-- f4-- aes4-- | % 15
  ees4--\! bes,4-- bes,4-- \breathe | % 16
  \break
  \mark \default aes,4--\mf c4-- ees4-- | % 17
  f4-- c4-- c4-- | % 18
  f4-- f4-- aes4-- | % 19
  ees4-- bes,4-- bes,4-- \breathe | % 20
  aes4--\< c'4-- ees4-- | % 21
  f4-- c4-- c4-- | % 22
  f4-- f4-- aes4-- | % 23
  ees4--\! bes,4-- bes,4-- \breathe | % 24
  \break
  \mark \default aes,4--\f c4-- ees,4-- | % 25
  f,4-- c,4-- c,4-- | % 26
  des4-- f,4-- aes,4-- | % 27
  ees,4-- bes,,4-- bes,,4-- \breathe | % 28
  aes,4--\> c4-- ees,4-- | % 29
  f,4-- c,4-- c,4-- | % 30
  ees,4--^\markup { \italic "rit." } g,4-- bes,,4-- | % 31
  aes,4--\!\mp ees,4-- ees,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 112 \mark \default c'2--\mf g2-- | % 1
  b2-- d'2-- | % 2
  c'2-- g2-- | % 3
  g2-- d2-- | % 4
  g2-- \breathe d2-- | % 5
  c'2-- g2-- | % 6
  g2-- d2-- | % 7
  c2-- g,2-- | % 8
  \break
  \key ees \major \mark \default bes,4-.\mp r4 f4-. r4 | % 9
  ees4-. r4 bes,4-. r4 | % 10
  f4-. r4 c4-. r4 | % 11
  bes,4-. r4 f4-. r4 | % 12
  ees4-.\< r4 bes,4-. r4 | % 13
  ees4-. r4 bes,4-. r4 | % 14
  aes4-. r4 ees4-. r4 | % 15
  ees4-.\! r4 bes,4-. r4 | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 120 \mark \default g,2--\mf d,2-- | % 17
  g,2-- d,2-- | % 18
  c2-- g,2-- | % 19
  aes,2-- ees,2-- | % 20
  bes,2--\< \breathe f,2-- | % 21
  bes,2-- f,2-- | % 22
  f,2-- c,2-- | % 23
  g,2--\! d,2-- | % 24
  \break
  \mark \default c'4--\f ees'4-- g4-- d'4-- \breathe | % 25
  g4-- d4-- d4-- aes4-- | % 26
  g4-- b4-- d4-- aes4-- | % 27
  g4-- d4-- d4-- aes4-- | % 28
  aes4--\> c'4-- ees4-- bes4-- | % 29
  bes4-- f4-- f4-- c'4-- \breathe | % 30
  g4--^\markup { \italic "rit." } b4-- d4-- aes4-- | % 31
  c4--\!\mp g,4-- g,4-- d4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \major \tempo "Allegro" 4 = 90 \mark \default f,1--\mp | % 1
  c,1-- | % 2
  d,1-- | % 3
  d,1-- \breathe | % 4
  f,1-- | % 5
  c1-- | % 6
  d,1-- | % 7
  bes,1-- \breathe | % 8
  \break
  \mark \default f4-. r4 c4-. r4 | % 9
  c4-. r4 g,4-. r4 | % 10
  d4-. r4 a,4-. r4 | % 11
  d4-. r4 f4-. r4 | % 12
  f4-.\< r4 c4-. r4 | % 13
  c'4-. r4 g4-. r4 | % 14
  d4-. r4 a,4-. r4 | % 15
  bes4-.\! r4 f4-. r4 | % 16
  \break
  \mark \default f4--\mf a4-- c4-- g4-- | % 17
  c4-- g,4-- g,4-- d4-- | % 18
  d4-- f4-- a,4-- e4-- | % 19
  d4-- f4-- f4-- e4-- \breathe | % 20
  f4--\< a4-- c4-- g4-- | % 21
  c'4-- g4-- g4-- d'4-- | % 22
  d4-- f4-- a,4-- e4-- | % 23
  bes4--\! f4-- f4-- c'4-- \breathe | % 24
  \break
  \mark \default f2--\f c2-- | % 25
  c2-- g,2-- | % 26
  d2-- a,2-- | % 27
  d2-- \breathe f2-- | % 28
  f2--\> c2-- | % 29
  bes,2-- f2-- | % 30
  c2--^\markup { \italic "rit." } g,2-- \breathe | % 31
  f2--\!\mp c2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 110 \mark \default ees4--\mf g,4-- bes,4-- ees4-- | % 1
  bes,4-- f,4-- bes,4-- c4-- | % 2
  bes,4-- d4-- f,4-- c4-- | % 3
  c4-- g,4-- c4-- d4-- | % 4
  ees4-- g,4-- bes,4-- ees4-- \breathe | % 5
  ees4-- bes,4-- ees4-- ees4-- | % 6
  bes,4-- d4-- f,4-- c4-- | % 7
  ees,4-- bes,,4-- ees4-- bes,,4-- | % 8
  \break
  \mark \default bes,,4--\mp d,4-- f,4-- c,4-- | % 9
  ees,4-- bes,,4-- ees4-- f,4-- \breathe | % 10
  f,4-- aes,4-- c,4-- g,4-- | % 11
  bes,,4-- f,4-- bes,4-- c,4-- | % 12
  ees,4--\< g,4-- bes,,4-- f,4-- | % 13
  aes,4-- ees,4-- aes,4-- bes,4-- | % 14
  f,4-- aes,4-- c,4-- g,4-- \breathe | % 15
  bes,4--\! f,4-- bes,4-- f,4-- | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default bes,4--\f d4-- f4-- c4-- | % 17
  c4-- g,4-- c'4-- d4-- | % 18
  c4-- ees4-- g,4-- d4-- | % 19
  g4-- d4-- g4-- aes4-- \breathe | % 20
  bes4--\< d'4-- f4-- c'4-- | % 21
  c'4-- g4-- c'4-- d'4-- | % 22
  f4-- aes4-- c4-- g4-- | % 23
  bes4--\! f4-- bes4-- f4-- | % 24
  \break
  \mark \default bes,,4--\mf d,4-- f,4-- c,4-- \breathe | % 25
  ees,4-- bes,,4-- ees4-- f,4-- | % 26
  aes,4-- c4-- ees,4-- bes,4-- | % 27
  ees,4-- bes,,4-- ees4-- f,4-- | % 28
  aes,4--\> c4-- ees,4-- bes,4-- | % 29
  f,4-- c,4-- f,4-- g,4-- \breathe | % 30
  bes,4--^\markup { \italic "rit." } d4-- f,4-- c4-- | % 31
  ees,4--\!\mp bes,,4-- ees4-- bes,,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key g \minor \tempo "Waltz" 4 = 106 \mark \default g4--\mp r2 | % 1
  bes,4-- r2 | % 2
  d4-- r2 | % 3
  bes,4-- r2 | % 4
  d'4-- r2 | % 5
  bes,4-- r2 | % 6
  d4-- r2 | % 7
  d4-- r2 | % 8
  \break
  \key bes \major \mark \default bes,4--\mf r2 | % 9
  g,4-- r2 | % 10
  f4-- r2 | % 11
  f4-- r2 | % 12
  ees4--\< r2 | % 13
  c4-- r2 | % 14
  bes4-- r2 | % 15
  f4--\! r2 | % 16
  \break
  \key g \minor \mark \default g,4--\f r2 | % 17
  g,4-- r2 | % 18
  c4-- r2 | % 19
  d4-- r2 | % 20
  bes,4--\< r2 | % 21
  bes,4-- r2 | % 22
  c4-- r2 | % 23
  a,4--\! r2 | % 24
  \break
  \mark \default g,4\mf g,4 g,4 | % 25
  d,4 d,4 d,4 | % 26
  d,8 d,4 d,4. | % 27
  g,2 g,4 | % 28
  ees,2\> ees,4 | % 29
  f,2 \breathe f,4 | % 30
  d,2^\markup { \italic "rit." } d,4 | % 31
  g,2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Andante" 4 = 72 \mark \default bes,1--\p | % 1
  aes,1-- | % 2
  ges,1-- \breathe | % 3
  f,1-- | % 4
  bes,,1-- | % 5
  ees,1-- \breathe | % 6
  ges,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default bes,4-.\mp r4 f4-. r4 | % 9
  aes4-. r4 ees4-. r4 | % 10
  ges4-. r4 des4-. r4 | % 11
  f4-. r4 c4-. r4 | % 12
  bes,4-.\< r4 f4-. r4 | % 13
  ees4-. r4 bes,4-. r4 | % 14
  ges4-. r4 des4-. r4 | % 15
  f4-.\! r4 c4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default bes,4--\mf des4-- f4-- c4-- | % 17
  aes4-- ees4-- ees4-- bes4-- | % 18
  ges4-- bes4-- des4-- aes4-- \breathe | % 19
  f4-- c4-- c4-- ges4-- | % 20
  bes,4--\< des4-- f4-- c4-- | % 21
  ees4-- bes,4-- bes,4-- f4-- \breathe | % 22
  ges4-- bes4-- des4-- aes4-- | % 23
  f4--\! c4-- c4-- ges4-- | % 24
  \break
  \mark \default bes,,2--\f f,2-- \breathe | % 25
  aes,2-- ees,2-- | % 26
  bes,2-- des2-- | % 27
  f,2-- c,2-- \breathe | % 28
  bes,,2--\> f,2-- | % 29
  ees,2-- bes,,2-- | % 30
  f,2--^\markup { \italic "rit." } c,2-- \breathe | % 31
  bes,2--\!\mp f,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegretto" 4 = 96 \mark \default bes1--\mp | % 1
  f1-- | % 2
  g,1-- | % 3
  g,1-- \breathe | % 4
  bes,1-- | % 5
  f1-- | % 6
  g,1-- | % 7
  ees1-- \breathe | % 8
  \break
  \mark \default bes4-. r4 f4-. r4 | % 9
  f4-. r4 c4-. r4 | % 10
  g,4-. r4 d4-. r4 | % 11
  g,4-. r4 bes,4-. r4 | % 12
  bes,4-.\< r4 f4-. r4 | % 13
  f4-. r4 c4-. r4 | % 14
  g,4-. r4 d4-. r4 | % 15
  ees4-.\! r4 bes,4-. r4 | % 16
  \break
  \mark \default bes4--\mf d'4-- f4-- c'4-- | % 17
  f4-- c4-- c4-- g4-- | % 18
  g,4-- bes,4-- d4-- a,4-- | % 19
  g,4-- bes,4-- bes,4-- a,4-- \breathe | % 20
  bes,4--\< d4-- f4-- c4-- | % 21
  f4-- c4-- c4-- g4-- | % 22
  g,4-- bes,4-- d4-- a,4-- | % 23
  ees4--\! bes,4-- bes,4-- f4-- \breathe | % 24
  \break
  \mark \default bes2--\f f2-- | % 25
  f2-- c2-- | % 26
  g,2-- d2-- | % 27
  g,2-- bes,2-- \breathe | % 28
  bes,2--\> f2-- | % 29
  ees2-- bes,2-- | % 30
  f2--^\markup { \italic "rit." } c2-- | % 31
  bes,2--\!\mp f2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Andante" 4 = 62 \mark \default des1--\p | % 1
  aes,1-- | % 2
  bes,,1-- \breathe | % 3
  bes,,1-- | % 4
  des,1-- | % 5
  aes,1-- \breathe | % 6
  aes,1-- | % 7
  des,1-- | % 8
  \break
  \key aes \major \mark \default aes,4-.\mp r4 ees4-. r4 | % 9
  bes,4-. r4 f4-. r4 | % 10
  ees4-. r4 bes,4-. r4 | % 11
  aes4-. r4 ees4-. r4 | % 12
  aes4-.\< r4 ees4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  aes4-. r4 ees4-. r4 | % 15
  aes4-.\! r4 ees4-. r4 | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 66 \mark \default des4--\f f4-- aes,4-- ees4-- | % 17
  ges4-- des4-- des4-- aes4-- | % 18
  ees4-- ges4-- bes,4-- f4-- \breathe | % 19
  aes,4-- ees4-- ees4-- bes,4-- | % 20
  des4--\< f4-- aes,4-- ees4-- | % 21
  ges4-- des4-- des4-- aes4-- \breathe | % 22
  ees'4-- ges4-- bes4-- ees'4-- | % 23
  aes4--\! ees4-- ees4-- bes4-- | % 24
  \break
  \mark \default des2\mf \breathe des2 | % 25
  aes,2 aes,2 | % 26
  aes,2 aes,2 \breathe | % 27
  ges,2 ges,2 | % 28
  ges,2.\> ges,4 | % 29
  ees,2. \breathe ees,4 | % 30
  aes,2.^\markup { \italic "rit." } aes,4 | % 31
  des,1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro moderato" 4 = 102 \mark \default g2--\mf d2-- | % 1
  g2-- d2-- | % 2
  g2-- d2-- | % 3
  d2-- a,2-- \breathe | % 4
  d2-- a,2-- | % 5
  g2-- d2-- | % 6
  d2-- a,2-- | % 7
  g2-- d2-- \breathe | % 8
  \break
  \key bes \major \mark \default bes4-.\mp r4 f4-. r4 | % 9
  d4-. r4 a,4-. r4 | % 10
  ees4-. r4 bes,4-. r4 | % 11
  c4-. r4 g,4-. r4 | % 12
  f4-.\< r4 c4-. r4 | % 13
  g,4-. r4 d4-. r4 | % 14
  ees4-. r4 bes,4-. r4 | % 15
  bes,4-.\! r4 f4-. r4 | % 16
  \break
  \key g \minor \mark \default g,2--\mf d2-- | % 17
  c2-- g,2-- | % 18
  d2-- a,2-- | % 19
  d2-- a,2-- \breathe | % 20
  g2--\< d2-- | % 21
  ees2-- bes,2-- | % 22
  c2-- g,2-- | % 23
  d2--\! a,2-- \breathe | % 24
  \break
  \mark \default d4--\f fis4-- a,4-- ees4-- | % 25
  g4-- d4-- d4-- a4-- | % 26
  d4-- fis4-- a,4-- ees4-- | % 27
  d4-- a,4-- a,4-- ees4-- \breathe | % 28
  ees4--\> g4-- bes,4-- f4-- | % 29
  f4-- c4-- c4-- g4-- | % 30
  d4--^\markup { \italic "rit." } fis4-- a,4-- ees4-- | % 31
  g4--\!\mp d4-- d4-- a4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key aes \major \tempo "Allegretto" 4. = 38 \mark \default aes,4.--\mf ees,4.-- r2. | % 1
  c4.-- g,4.-- r2. | % 2
  aes,4.-- ees,4.-- r2. | % 3
  ees,4.-- bes,,4.-- r2. | % 4
  aes,4.-- ees,4.-- r2. | % 5
  c4.-- g,4.-- r2. | % 6
  ees,4.-- bes,,4.-- r2. | % 7
  aes,4.-- ees,4.-- r2. | % 8
  \break
  \mark \default aes,4.\mp aes,4. aes,4. aes,4. | % 9
  bes,4. bes,4. bes,4. bes,4. \breathe | % 10
  ees4. ees4. ees4. ees4. | % 11
  aes,4. aes,4. aes,4. aes,4. \breathe | % 12
  bes,4.\< bes,4. bes,4. bes,4. | % 13
  bes,4. bes,4. bes,4. bes,4. \breathe | % 14
  bes,4. bes,4. bes,4. bes,4. | % 15
  ees1.\! \breathe | % 16
  \break
  \tempo "Più mosso" 4. = 41 \mark \default des4.--\f aes,4.-- r2. | % 17
  f4.-- c4.-- r2. | % 18
  des4.-- aes,4.-- r2. | % 19
  aes,4.-- ees4.-- r2. | % 20
  des4.--\< aes,4.-- r2. | % 21
  f4.-- c4.-- r2. | % 22
  bes4.-- f4.-- r2. | % 23
  ees'4.--\! bes4.-- r2. | % 24
  \break
  \mark \default aes4.--\mf ees4.-- r2. | % 25
  c'4.-- g4.-- r2. | % 26
  aes4.-- ees4.-- r2. | % 27
  ees4.-- bes,4.-- r2. | % 28
  f4.--\> c4.-- r2. | % 29
  bes,4.-- f4.-- r2. | % 30
  ees4.--^\markup { \italic "rit." } bes,4.-- r2. | % 31
  aes4.--\!\mp ees4.-- r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 66 \mark \default f1--\p | % 1
  des1-- | % 2
  bes,1-- \breathe | % 3
  c1-- | % 4
  f1-- | % 5
  des1-- \breathe | % 6
  bes,1-- | % 7
  c1-- | % 8
  \break
  \mark \default f4-.\mp r4 c4-. r4 | % 9
  des4-. r4 aes,4-. r4 | % 10
  bes,4-. r4 f4-. r4 | % 11
  c4-. r4 g,4-. r4 | % 12
  f4-.\< r4 c4-. r4 | % 13
  des4-. r4 aes,4-. r4 | % 14
  bes,4-. r4 f4-. r4 | % 15
  c4-.\! r4 g,4-. r4 | % 16
  \break
  \mark \default f4--\mf aes4-- c4-- g4-- | % 17
  des4-- aes,4-- aes,4-- ees4-- | % 18
  bes,4-- des4-- f4-- c4-- \breathe | % 19
  c4-- g,4-- g,4-- des4-- | % 20
  f4--\< aes4-- c4-- g4-- | % 21
  des4-- aes,4-- aes,4-- ees4-- \breathe | % 22
  bes,4-- des4-- f4-- c4-- | % 23
  c4--\! g,4-- g,4-- des4-- | % 24
  \break
  \mark \default f2--\f \breathe c2-- | % 25
  des2-- aes,2-- | % 26
  bes,2-- f2-- \breathe | % 27
  c2-- g,2-- | % 28
  f2--\> c2-- | % 29
  des2-- \breathe aes,2-- | % 30
  e2--^\markup { \italic "rit." } g2-- | % 31
  f2--\!\mp c2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \major \tempo "Moderato waltz" 4 = 110 \mark \default f4--\mp r2 | % 1
  g,4-- r2 | % 2
  c4-- r2 | % 3
  a,4-- r2 | % 4
  f4-- r2 | % 5
  g,4-- r2 | % 6
  c4-- r2 | % 7
  c4-- r2 | % 8
  \break
  \key c \major \mark \default c'4--\mf r2 | % 9
  d4-- r2 | % 10
  g4-- r2 | % 11
  e4-- r2 | % 12
  e4--\< r2 | % 13
  b,4-- r2 | % 14
  f4-- r2 | % 15
  g,4--\! r2 | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 118 \mark \default f4--\f r2 | % 17
  g,4-- r2 | % 18
  d4-- r2 | % 19
  d4-- r2 | % 20
  c4--\< r2 | % 21
  g,4-- r2 | % 22
  d4-- r2 | % 23
  g4--\! r2 | % 24
  \break
  \mark \default f,2.\mf | % 25
  g,8 g,4 g,4. | % 26
  c2 c4 | % 27
  a,4 a,4 a,4 | % 28
  bes,4\> bes,2 | % 29
  g,4 g,2 \breathe | % 30
  c,2^\markup { \italic "rit." } c,4 | % 31
  f,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 98 \mark \default ees'1--\mp | % 1
  bes1-- | % 2
  c1-- | % 3
  aes,1-- \breathe | % 4
  ees1-- | % 5
  bes,1-- | % 6
  c1-- | % 7
  aes,1-- \breathe | % 8
  \break
  \mark \default ees'4-. r4 bes4-. r4 | % 9
  bes4-. r4 f4-. r4 | % 10
  c4-. r4 g,4-. r4 | % 11
  aes,4-. r4 ees4-. r4 | % 12
  ees4-.\< r4 bes,4-. r4 | % 13
  bes,4-. r4 f4-. r4 | % 14
  c4-. r4 g,4-. r4 | % 15
  aes,4-.\! r4 ees4-. r4 | % 16
  \break
  \mark \default ees'4--\mf g4-- bes4-- ees'4-- | % 17
  bes4-- f4-- f4-- c'4-- | % 18
  c4-- ees4-- g,4-- d4-- | % 19
  aes,4-- ees4-- ees4-- bes,4-- \breathe | % 20
  ees4--\< g4-- bes,4-- f4-- | % 21
  bes,4-- f4-- f4-- c4-- | % 22
  c4-- ees4-- g,4-- d4-- | % 23
  aes,4--\! ees4-- ees4-- bes,4-- \breathe | % 24
  \break
  \mark \default ees'2--\f bes2-- | % 25
  bes2-- f2-- | % 26
  c2-- g,2-- | % 27
  aes,2-- ees2-- \breathe | % 28
  ees2--\> bes,2-- | % 29
  aes2-- ees2-- | % 30
  bes2--^\markup { \italic "rit." } f2-- | % 31
  ees'2--\!\mp bes2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Maestoso" 2 = 54 \mark \default c4\f c4 c2 | % 1
  aes,2. aes,4 | % 2
  f,4 f,4 f,2 | % 3
  g,2. g,4 | % 4
  g,4 g,4 g,2 \breathe | % 5
  c,2. c,4 | % 6
  g,4 g,4 g,2 | % 7
  c,1 | % 8
  \break
  \mark \default aes,2--\mp ees2-- | % 9
  bes,2-- \breathe f2-- | % 10
  ees2-- bes,2-- | % 11
  f2-- c2-- | % 12
  ees2--\< g2-- | % 13
  f2-- c2-- \breathe | % 14
  c2-- g,2-- | % 15
  g,2--\! d2-- | % 16
  \break
  \tempo "Più mosso" 2 = 58 \mark \default c4--\f ees4-- g,4-- d4-- | % 17
  g,4-- d4-- d4-- aes,4-- | % 18
  aes,4-- c4-- ees4-- bes,4-- \breathe | % 19
  g4-- d4-- d4-- aes4-- | % 20
  c4--\< ees4-- g,4-- d4-- | % 21
  c4-- g,4-- g,4-- d4-- | % 22
  f4-- aes4-- c4-- g4-- | % 23
  g4--\! d4-- d4-- aes4-- \breathe | % 24
  \break
  \mark \default g4-.\ff r4 d4-. r4 | % 25
  c4-. r4 g,4-. r4 | % 26
  aes4-. r4 ees4-. r4 | % 27
  g4-. r4 d4-. r4 | % 28
  aes4-.\> r4 ees4-. r4 | % 29
  bes4-. r4 f4-. r4 | % 30
  g4-.^\markup { \italic "rit." } r4 d4-. r4 | % 31
  c4-.\!\mp r4 g,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Adagio" 4 = 58 \mark \default bes,1--\p | % 1
  bes,1-- | % 2
  ees1-- \breathe | % 3
  c1-- | % 4
  f1-- | % 5
  f1-- \breathe | % 6
  f1-- | % 7
  bes,1-- | % 8
  \break
  \key ees \major \mark \default ees4-.\mp r4 bes,4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  c4-. r4 g,4-. r4 | % 11
  aes,4-. r4 ees,4-. r4 | % 12
  ees4-.\< r4 bes,4-. r4 | % 13
  aes,4-. r4 ees,4-. r4 | % 14
  aes,4-. r4 ees,4-. r4 | % 15
  ees,4-.\! r4 bes,,4-. r4 | % 16
  \break
  \key bes \major \mark \default bes,4--\f d4-- f4-- c4-- | % 17
  ees4-- bes,4-- bes,4-- f4-- | % 18
  c4-- ees4-- g,4-- d4-- \breathe | % 19
  f4-- c4-- c4-- g4-- | % 20
  bes4--\< d'4-- f4-- c'4-- | % 21
  g4-- d4-- d4-- a4-- \breathe | % 22
  ees4-- g4-- bes,4-- f4-- | % 23
  f4--\! c4-- c4-- g4-- | % 24
  \break
  \mark \default f,2.\mf \breathe f,4 | % 25
  bes,2. bes,4 | % 26
  f,2. f,4 \breathe | % 27
  f,2. f,4 | % 28
  g,2\> g,4 g,4 | % 29
  c,2 \breathe c,4 c,4 | % 30
  f,2.^\markup { \italic "rit." } f,4 | % 31
  bes,,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key c \major \tempo "Moderato" 4 = 62 \mark \default c1~--\p c4 | % 1
  a,1~-- a,4 \breathe | % 2
  f,1~-- f,4 | % 3
  g,1~-- g,4 \breathe | % 4
  c1~-- c4 | % 5
  a,1~-- a,4 \breathe | % 6
  f,1~-- f,4 | % 7
  g,1~-- g,4 \breathe | % 8
  \break
  \mark \default c4--\mp e4-- g,4-- d4-- d4-- | % 9
  a,4-- e,4-- e,4-- b,4-- b,4-- \breathe | % 10
  a,4-- a,4-- c4-- b,4-- b,4-- | % 11
  g,4-- d,4-- d,4-- a,4-- a,4-- \breathe | % 12
  c4--\< e4-- g,4-- d4-- d4-- | % 13
  a,4-- e,4-- e,4-- b,4-- b,4-- \breathe | % 14
  f,4-- a,4-- c,4-- g,4-- g,4-- | % 15
  g,4--\! d,4-- d,4-- a,4-- a,4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default c4--\mf e4-- g,4-- d4-- d4-- | % 17
  a,4-- e,4-- e,4-- b,4-- b,4-- \breathe | % 18
  a,4-- a,4-- c4-- b,4-- b,4-- | % 19
  g,4-- d,4-- d,4-- a,4-- a,4-- \breathe | % 20
  c4--\< e4-- g,4-- d4-- d4-- | % 21
  a,4-- e,4-- e,4-- b,4-- b,4-- \breathe | % 22
  f,4-- a,4-- c,4-- g,4-- g,4-- | % 23
  g,4--\! d,4-- d,4-- a,4-- a,4-- \breathe | % 24
  \break
  \mark \default c'4--\f e'4-- g4-- d'4-- d'4-- | % 25
  a4-- e4-- e4-- b4-- b4-- \breathe | % 26
  f4-- a4-- c4-- g4-- g4-- | % 27
  g4-- d4-- d4-- a4-- a4-- \breathe | % 28
  c4--\> e4-- g,4-- d4-- d4-- | % 29
  a,4-- e4-- e4-- b,4-- b,4-- \breathe | % 30
  g,4--^\markup { \italic "rit." } b,4-- d4-- a,4-- a,4-- | % 31
  c4--\!\mp g,4-- g,4-- d4-- d4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Moderato" 4 = 94 \mark \default des1--\mp | % 1
  ges1-- | % 2
  aes,1-- | % 3
  ges1-- \breathe | % 4
  f1-- | % 5
  ges1-- | % 6
  aes,1-- | % 7
  ges1-- \breathe | % 8
  \break
  \mark \default des4-. r4 aes,4-. r4 | % 9
  ges4-. r4 des4-. r4 | % 10
  aes,4-. r4 ees4-. r4 | % 11
  ges4-. r4 des4-. r4 | % 12
  f4-.\< r4 aes4-. r4 | % 13
  ges4-. r4 des4-. r4 | % 14
  aes,4-. r4 ees4-. r4 | % 15
  ges4-.\! r4 des4-. r4 | % 16
  \break
  \mark \default des4--\mf f4-- aes,4-- ees4-- | % 17
  ges4-- des4-- des4-- aes4-- | % 18
  aes,4-- c4-- ees4-- bes,4-- | % 19
  ges4-- des4-- des4-- aes4-- \breathe | % 20
  f4--\< f4-- aes4-- ges4-- | % 21
  ges4-- des4-- des4-- aes4-- | % 22
  aes,4-- c4-- ees4-- bes,4-- | % 23
  ges4--\! des4-- des4-- aes4-- \breathe | % 24
  \break
  \mark \default des2--\f aes,2-- | % 25
  ges2-- des2-- | % 26
  aes,2-- ees2-- | % 27
  ges2-- des2-- \breathe | % 28
  des'2--\> aes2-- | % 29
  ges2-- des2-- | % 30
  aes2--^\markup { \italic "rit." } ees2-- | % 31
  des'2--\!\mp aes2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \minor \tempo "Adagio" 4 = 58 \mark \default bes,2.--\pp | % 1
  bes,2.-- | % 2
  ees2.-- \breathe | % 3
  f2.-- | % 4
  f2.-- | % 5
  bes2.-- \breathe | % 6
  f2.-- | % 7
  bes,2.-- | % 8
  \break
  \key des \major \mark \default des,4--\p r2 | % 9
  f,4-- r2 | % 10
  ees,4-- r2 | % 11
  ees,4-- r2 | % 12
  des4--\< r2 | % 13
  ees,4-- r2 | % 14
  des4-- r2 | % 15
  aes,4--\! r2 | % 16
  \break
  \key bes \minor \tempo "Più mosso" 4 = 62 \mark \default bes,4-.\mp r4 f,4-. | % 17
  f,4-. r4 c,4-. | % 18
  ges,4-. r4 des,4-. | % 19
  ees4-. r4 bes,4-. | % 20
  f,4-.\< r4 c,4-. | % 21
  f,4-. r4 c,4-. | % 22
  ges,4-. r4 des,4-. | % 23
  a,4-.\! r4 c4-. | % 24
  \break
  \mark \default f2.--\p | % 25
  bes,2.-- | % 26
  ees2.-- \breathe | % 27
  f2.-- | % 28
  ges2.--\> | % 29
  aes2.-- | % 30
  f2.--^\markup { \italic "rit." } \breathe | % 31
  bes,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Tempo di valse" 4 = 110 \mark \default aes,4--\mp r2 | % 1
  f4-- r2 | % 2
  des4-- r2 | % 3
  ees4-- r2 | % 4
  aes4-- r2 | % 5
  f4-- r2 | % 6
  ees4-- r2 | % 7
  ees4-- r2 | % 8
  \break
  \key des \major \mark \default des4--\mf r2 | % 9
  ees4-- r2 | % 10
  aes,4-- r2 | % 11
  aes,4-- r2 | % 12
  bes,4--\< r2 | % 13
  bes,4-- r2 | % 14
  des4-- r2 | % 15
  aes,4--\! r2 | % 16
  \break
  \key aes \major \mark \default f4--\f r2 | % 17
  aes4-- r2 | % 18
  ees4-- r2 | % 19
  bes,4-- r2 | % 20
  f4--\< r2 | % 21
  aes,4-- r2 | % 22
  bes4-- r2 | % 23
  bes4--\! r2 | % 24
  \break
  \mark \default aes,4\mf aes,4 aes,4 | % 25
  bes,4 bes,4 bes,4 | % 26
  des2 des4 | % 27
  aes,2 aes,4 | % 28
  des2\> des4 | % 29
  bes,2 \breathe bes,4 | % 30
  ees2^\markup { \italic "rit." } ees4 | % 31
  aes2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Allegretto" 4 = 94 \mark \default f4-.\mf r4 c4-. r4 | % 1
  des'4-. r4 aes4-. r4 | % 2
  ees4-. r4 bes,4-. r4 | % 3
  c'4-. r4 g4-. r4 | % 4
  f4-. r4 c4-. r4 | % 5
  des4-. r4 aes,4-. r4 | % 6
  c4-. r4 g,4-. r4 | % 7
  f4-. r4 c4-. r4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 94 \mark \default f4--\mp r2 | % 9
  f4-- r2 | % 10
  ees4-- r2 | % 11
  g,4-- r2 | % 12
  f4--\< r2 | % 13
  g,4-- r2 | % 14
  f4-- r2 | % 15
  g,4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 101 \mark \default bes,4--\mf des4-- f4-- c4-- | % 17
  bes,4-- f4-- f4-- c4-- | % 18
  bes,4-- des4-- f4-- c4-- | % 19
  des4-- aes,4-- aes,4-- ees4-- \breathe | % 20
  bes,4--\< des4-- f4-- c4-- | % 21
  bes,4-- f4-- f4-- c4-- | % 22
  bes,4-- des4-- f4-- c4-- | % 23
  c4--\! g,4-- g,4-- des4-- \breathe | % 24
  \break
  \mark \default f,1--\f | % 25
  des1-- | % 26
  ees,1-- | % 27
  c1-- \breathe | % 28
  des1--\> | % 29
  ees,1-- | % 30
  c,1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Andante" 4 = 68 \mark \default ees2.--\p | % 1
  aes,2.-- | % 2
  c2.-- | % 3
  bes,2.-- \breathe | % 4
  ees2.-- | % 5
  aes2.-- | % 6
  f2.-- | % 7
  bes2.-- \breathe | % 8
  \break
  \mark \default ees4--\mp g4-- bes,4-- | % 9
  aes,4-- ees4-- ees4-- | % 10
  c4-- ees4-- g,4-- | % 11
  bes,4-- f4-- f4-- \breathe | % 12
  ees4--\< g4-- bes,4-- | % 13
  aes4-- ees4-- ees4-- | % 14
  f4-- aes4-- c4-- | % 15
  bes4--\! f4-- f4-- \breathe | % 16
  \break
  \mark \default ees4--\mf g4-- bes,4-- | % 17
  aes,4-- ees4-- ees4-- | % 18
  c4-- ees4-- g,4-- | % 19
  bes,4-- f4-- f4-- \breathe | % 20
  ees4--\< g4-- bes,4-- | % 21
  aes4-- ees4-- ees4-- | % 22
  f4-- aes4-- c4-- | % 23
  bes4--\! f4-- f4-- \breathe | % 24
  \break
  \mark \default ees,4--\f g,4-- bes,,4-- | % 25
  aes,4-- ees,4-- ees,4-- | % 26
  c4-- ees4-- g,4-- | % 27
  bes,4-- f,4-- f,4-- \breathe | % 28
  ees4--\> g,4-- bes,4-- | % 29
  aes,4-- ees,4-- ees,4-- | % 30
  bes,4--^\markup { \italic "rit." } d4-- f,4-- | % 31
  ees4--\!\mp bes,4-- bes,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key g \major \tempo "Moderato" 4 = 62 \mark \default g,1~--\p g,4 | % 1
  e,1~-- e,4 \breathe | % 2
  b,,1~-- b,,4 | % 3
  d,1~-- d,4 \breathe | % 4
  g,1~-- g,4 | % 5
  e,1~-- e,4 \breathe | % 6
  d,1~-- d,4 | % 7
  g,1~-- g,4 \breathe | % 8
  \break
  \key d \major \mark \default d4-.\mp r4 a,4-. r4 a,4-. | % 9
  g4-. r4 d4-. r4 d4-. | % 10
  e4-. r4 b,4-. r4 b,4-. | % 11
  a,4-. r4 e4-. r4 e4-. | % 12
  d4-.\< r4 a,4-. r4 a,4-. | % 13
  d4-. r4 a,4-. r4 a,4-. | % 14
  g4-. r4 d4-. r4 d4-. | % 15
  d4-.\! r4 a,4-. r4 a,4-. | % 16
  \break
  \key g \major \tempo "Più mosso" 4 = 66 \mark \default e4--\f g4-- b,4-- fis4-- fis4-- | % 17
  a,4-- e4-- e4-- b,4-- b,4-- \breathe | % 18
  d4-- fis4-- a,4-- e4-- e4-- | % 19
  d4-- a,4-- a,4-- e4-- e4-- \breathe | % 20
  g,4--\< b,4-- d4-- a,4-- a,4-- | % 21
  c4-- g,4-- g,4-- d4-- d4-- \breathe | % 22
  a4-- c'4-- e4-- b4-- b4-- | % 23
  d'4--\! a4-- a4-- e'4-- e'4-- \breathe | % 24
  \break
  \mark \default g2.\mf g2 | % 25
  e8 e4. e4 e2 \breathe | % 26
  d2 d2. | % 27
  g,2 g,4 g,4 g,4 \breathe | % 28
  c2\> c4 c2 | % 29
  a,2 a,4 a,2 \breathe | % 30
  d1^\markup { \italic "rit." } d4 | % 31
  g1\!\mp g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ges \major \tempo "Moderato" 4 = 100 \mark \default ges1--\mp | % 1
  des1-- | % 2
  ces1-- | % 3
  des1-- \breathe | % 4
  bes,1-- | % 5
  des1-- | % 6
  ces'1-- | % 7
  des1-- \breathe | % 8
  \break
  \mark \default ges4-. r4 des4-. r4 | % 9
  des4-. r4 aes,4-. r4 | % 10
  ces4-. r4 ges4-. r4 | % 11
  des4-. r4 aes,4-. r4 | % 12
  bes,4-.\< r4 des4-. r4 | % 13
  des4-. r4 aes,4-. r4 | % 14
  ces'4-. r4 ges4-. r4 | % 15
  des4-.\! r4 aes,4-. r4 | % 16
  \break
  \mark \default ges4--\mf bes4-- des4-- aes4-- | % 17
  des4-- aes,4-- aes,4-- ees4-- | % 18
  ces4-- ees4-- ges4-- des4-- | % 19
  des4-- aes,4-- aes,4-- ees4-- \breathe | % 20
  bes,4--\< bes,4-- des4-- ces4-- | % 21
  des4-- aes,4-- aes,4-- ees4-- | % 22
  ces'4-- ees'4-- ges4-- des'4-- | % 23
  des4--\! aes,4-- aes,4-- ees4-- \breathe | % 24
  \break
  \mark \default ges2--\f des2-- | % 25
  des2-- aes,2-- | % 26
  ces2-- ges2-- | % 27
  des2-- aes,2-- \breathe | % 28
  ges2--\> des2-- | % 29
  ces'2-- ges2-- | % 30
  des2--^\markup { \italic "rit." } aes,2-- | % 31
  ges2--\!\mp des2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Rock" 4 = 126 \mark \default ees,8->\mf ees,8-. ees8-. ees,8-. ees,8-> ees,8-. bes,,8-. f,8-. | % 1
  bes,,8-> bes,,8-. bes,,8-. bes,8-. bes,,8-> f,8-. bes,,8-. ces,8-. | % 2
  ces,8-> ces,8-. ces8-. ces,8-. ces,8-> ces,8-. ges,8-. des,8-. | % 3
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> f,8-. bes,8-. ces8-. | % 4
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. ces8-. \breathe | % 5
  ees8-> ees8-. ees8-. ees8-. ees8-> bes,8-. ees8-. ees8-. | % 6
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. ces8-. | % 7
  ees,8-> ees,8-. ees,8-. ees8-. ees,8-> bes,,8-. ees,8-. f,8-. | % 8
  \break
  \mark \default ees8->\mp ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. | % 9
  ees8-> ees8-. ees8-. ees'8-. ees8-> bes,8-. ees8-. f8-. \breathe | % 10
  aes,8-> aes,8-. aes8-. aes,8-. aes,8-> aes,8-. ees8-. bes,8-. | % 11
  des8-> des8-. des8-. des'8-. des8-> aes,8-. des8-. ees8-. | % 12
  ges8->\< ges8-. ges8-. ges8-. ges8-> ges8-. des8-. aes8-. | % 13
  aes8-> aes8-. aes8-. aes8-. aes8-> ees8-. aes8-. bes8-. | % 14
  ees8-> ees8-. ees'8-. ees8-. ees8-> ees8-. bes,8-. f8-. \breathe | % 15
  bes,8->\! bes,8-. bes,8-. bes8-. bes,8-> f8-. bes,8-. ces8-. | % 16
  \break
  \tempo "Più mosso" 4 = 136 \mark \default bes8->\f bes8-. bes8-. bes8-. bes8-> bes8-. f8-. ces'8-. | % 17
  bes8-> bes8-. bes8-. bes8-. bes8-> f8-. bes8-. ces'8-. | % 18
  ees'8-> ees'8-. ees'8-. ees'8-. ees'8-> ees'8-. bes8-. ees'8-. | % 19
  ces'8-> ces'8-. ces'8-. ces'8-. ces'8-> ges8-. ces'8-. des'8-. | % 20
  des8->\< des8-. des'8-. des8-. des8-> des8-. aes,8-. ees8-. \breathe | % 21
  aes,8-> aes,8-. aes,8-. aes8-. aes,8-> ees8-. aes,8-. bes,8-. | % 22
  aes,8-> aes,8-. aes8-. aes,8-. aes,8-> aes,8-. ees8-. bes,8-. | % 23
  bes,8->\! bes,8-. bes,8-. bes8-. bes,8-> f8-. bes,8-. ces8-. | % 24
  \break
  \mark \default bes,,8->\ff bes,,8-. bes,8-. bes,,8-. bes,,8-> bes,,8-. f,8-. ces,8-. | % 25
  ees,8-> ees,8-. ees,8-. ees8-. ees,8-> bes,,8-. ees,8-. f,8-. | % 26
  aes,8-> aes,8-. aes,8-. aes,8-. aes,8-> aes,8-. ees,8-. bes,8-. \breathe | % 27
  bes,8-> bes,8-. bes,8-. bes,8-. bes,8-> f,8-. bes,8-. ces8-. | % 28
  ces8->\> ces8-. ces8-. ces8-. ces8-> ces8-. ges,8-. des8-. | % 29
  des8-> des8-. des8-. des8-. des8-> aes,8-. des8-. ees8-. | % 30
  bes,8->^\markup { \italic "rit." } bes,8-. bes,8-. bes,8-. bes,8-> bes,8-. f,8-. ces8-. | % 31
  ees,8->\!\mp ees,8-. ees,8-. ees8-. ees,8-> bes,,8-. ees,8-. f,8-. | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 47" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key c \minor \tempo "Andante" 4. = 36 \mark \default c1.--\pp | % 1
  c1.-- \breathe | % 2
  g,1.-- | % 3
  g,1.-- \breathe | % 4
  aes,1.-- | % 5
  c1.-- \breathe | % 6
  g,1.-- | % 7
  c,1.-- \breathe | % 8
  \break
  \key ees \major \mark \default aes,1.--\p | % 9
  f,1.-- \breathe | % 10
  bes,1.-- | % 11
  ees1.-- \breathe | % 12
  c1.--\< | % 13
  bes,1.-- \breathe | % 14
  ees1.-- | % 15
  ees1.--\! \breathe | % 16
  \break
  \key c \minor \mark \default g4-.\mp r4 d4-. r4 d4-. r4 | % 17
  aes4-. r4 ees4-. r4 ees4-. r4 | % 18
  f4-. r4 c4-. r4 c4-. r4 | % 19
  c4-. r4 g,4-. r4 g,4-. r4 | % 20
  f4-.\< r4 c4-. r4 c4-. r4 | % 21
  aes4-. r4 ees4-. r4 ees4-. r4 | % 22
  f4-. r4 c4-. r4 c4-. r4 | % 23
  g4-.\! r4 d4-. r4 d4-. r4 | % 24
  \break
  \mark \default g1.--\p | % 25
  aes,1.-- \breathe | % 26
  g1.-- | % 27
  c1.-- \breathe | % 28
  aes1.--\> | % 29
  aes1.-- \breathe | % 30
  g1.--^\markup { \italic "rit." } | % 31
  c1.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Adagio" 4 = 72 \mark \default des,1--\p | % 1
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
  bes4-. r4 f4-. r4 | % 11
  aes4-. r4 ees4-. r4 | % 12
  des4-.\< r4 aes,4-. r4 | % 13
  ges4-. r4 des4-. r4 | % 14
  ees4-. r4 bes,4-. r4 | % 15
  aes4-.\! r4 ees4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default des4--\mf f4-- aes,4-- ees4-- | % 17
  ges4-- des4-- des4-- aes4-- | % 18
  bes4-- des'4-- f4-- c'4-- \breathe | % 19
  aes4-- ees4-- ees4-- bes4-- | % 20
  des4--\< f4-- aes,4-- ees4-- | % 21
  ges4-- des4-- des4-- aes4-- \breathe | % 22
  ees4-- ges4-- bes,4-- f4-- | % 23
  aes4--\! ees4-- ees4-- bes4-- | % 24
  \break
  \mark \default des2--\f aes,2-- \breathe | % 25
  ges2-- des2-- | % 26
  bes2-- f2-- | % 27
  aes2-- ees2-- \breathe | % 28
  des2--\> aes,2-- | % 29
  ges2-- des2-- | % 30
  c2--^\markup { \italic "rit." } ees2-- \breathe | % 31
  des2--\!\mp aes,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \minor \tempo "Allegro" 4 = 84 \mark \default bes,1--\mp | % 1
  ees,1-- | % 2
  aes,1-- | % 3
  f,1-- \breathe | % 4
  bes,,1-- | % 5
  ees,1-- | % 6
  aes,1-- | % 7
  f,1-- \breathe | % 8
  \break
  \mark \default bes4-. r4 f4-. r4 | % 9
  ees4-. r4 bes,4-. r4 | % 10
  aes4-. r4 ees4-. r4 | % 11
  f4-. r4 c4-. r4 | % 12
  bes,4-.\< r4 f4-. r4 | % 13
  ees4-. r4 bes,4-. r4 | % 14
  aes4-. r4 ees4-. r4 | % 15
  f4-.\! r4 c4-. r4 | % 16
  \break
  \mark \default bes,4--\mf des4-- f,4-- c4-- | % 17
  ees,4-- bes,,4-- bes,,4-- f,4-- | % 18
  aes,4-- c4-- ees,4-- bes,4-- | % 19
  f,4-- c,4-- c,4-- ges,4-- \breathe | % 20
  bes,,4--\< des,4-- f,4-- c,4-- | % 21
  ees,4-- bes,,4-- bes,,4-- f,4-- | % 22
  aes,4-- c4-- ees,4-- bes,4-- | % 23
  f,4--\! c,4-- c,4-- ges,4-- \breathe | % 24
  \break
  \mark \default bes,2--\f f,2-- | % 25
  ees,2-- bes,,2-- | % 26
  aes,2-- ees,2-- | % 27
  f,2-- \breathe c,2-- | % 28
  bes,2--\> f,2-- | % 29
  ees2-- bes,2-- | % 30
  f,2--^\markup { \italic "rit." } c,2-- \breathe | % 31
  bes,,2--\!\mp f,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "The dotted rhythms bounce: play the short note short and light.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key bes \major \tempo "Allegretto" 4. = 72 \mark \default bes4.--\mf f4.-- | % 1
  f4.-- c4.-- | % 2
  g4.-- d4.-- | % 3
  d4.-- a,4.-- | % 4
  f4.-- c4.-- | % 5
  bes4.-- f4.-- \breathe | % 6
  f4.-- c4.-- | % 7
  bes,4.-- f4.-- | % 8
  \break
  \key f \major \mark \default f,2\mp f,4 | % 9
  g,2. | % 10
  c,2. | % 11
  c,2. \breathe | % 12
  f,2\< f,4 | % 13
  f,2. | % 14
  f,2 f,4 | % 15
  f,2.\! | % 16
  \break
  \key bes \major \tempo "Più mosso" 4. = 77 \mark \default bes4.--\f f4.-- | % 17
  f4.-- c4.-- \breathe | % 18
  bes4.-- f4.-- | % 19
  f4.-- c4.-- | % 20
  f4.--\< c4.-- | % 21
  f4.-- c4.-- | % 22
  g,4.-- d4.-- | % 23
  f4.--\! c4.-- \breathe | % 24
  \break
  \mark \default bes,4.--\mf f4.-- | % 25
  c4.-- g,4.-- | % 26
  f4.-- c4.-- | % 27
  f4.-- c4.-- | % 28
  g,4.--\> d4.-- | % 29
  c4.-- g,4.-- \breathe | % 30
  f4.--^\markup { \italic "rit." } c4.-- | % 31
  bes,4.--\!\mp f4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Andante" 4 = 70 \mark \default aes,1--\p | % 1
  ees,1-- | % 2
  ees,1-- \breathe | % 3
  f,1-- | % 4
  aes,1-- | % 5
  ees,1-- \breathe | % 6
  ees,1-- | % 7
  aes,1-- | % 8
  \break
  \key des \major \mark \default des4-.\mp r4 aes,4-. r4 | % 9
  ges4-. r4 des4-. r4 | % 10
  ees4-. r4 bes,4-. r4 | % 11
  aes,4-. r4 ees4-. r4 | % 12
  des4-.\< r4 aes,4-. r4 | % 13
  aes,4-. r4 ees4-. r4 | % 14
  des4-. r4 aes,4-. r4 | % 15
  des4-.\! r4 aes,4-. r4 | % 16
  \break
  \key aes \major \mark \default aes,4--\f c4-- ees4-- bes,4-- | % 17
  des4-- aes,4-- aes,4-- ees4-- | % 18
  c4-- ees4-- g,4-- des4-- \breathe | % 19
  des4-- aes,4-- aes,4-- ees4-- | % 20
  aes,4--\< c4-- ees4-- bes,4-- | % 21
  bes,4-- f4-- f4-- c4-- \breathe | % 22
  bes,4-- des4-- f4-- c4-- | % 23
  ees4--\! bes,4-- bes,4-- f4-- | % 24
  \break
  \mark \default aes,2\mf aes,2 \breathe | % 25
  des1 | % 26
  bes,2 bes,2 | % 27
  ees1 \breathe | % 28
  f4\> f4 f2 | % 29
  bes,4 bes,4 bes,2 | % 30
  ees2.^\markup { \italic "rit." } \breathe ees4 | % 31
  aes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Bossa nova" 4 = 108 \mark \default f4.--\mf c8-. f4.-- g8-. | % 1
  des4.-- aes,8-. des'4-- ees4-- | % 2
  bes,4.-- f8-. bes,4.-- c8-. | % 3
  c4.-- g,8-. c'4-- des4-- | % 4
  f4.-- c8-. f4.-- g8-. \breathe | % 5
  des4.-- aes,8-. des'4-- ees4-- | % 6
  c4.-- g,8-. c4.-- des8-. | % 7
  f4.-- c8-. f4-- g4-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 108 \mark \default des4--\mp r2 | % 9
  ees,4-- r2 | % 10
  ees,4-- r2 | % 11
  g,4-- r2 | % 12
  f,4--\< r2 | % 13
  c,4-- r2 | % 14
  des,4-- r2 | % 15
  g,4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 116 \mark \default c4.--\mf g,8-. c4.-- des8-. | % 17
  f4.-- c8-. f4-- g4-- | % 18
  des4.-- aes,8-. des4.-- ees8-. | % 19
  bes4.-- f8-. bes4-- c'4-- | % 20
  c4.--\< g,8-. c4.-- des8-. \breathe | % 21
  f4.-- c8-. f4-- g4-- | % 22
  bes4.-- f8-. bes4.-- c'8-. | % 23
  c'4.--\! g8-. c'4-- des'4-- | % 24
  \break
  \mark \default f4.--\f c8-. f4.-- g8-. | % 25
  f4.-- c8-. f4-- g4-- \breathe | % 26
  c'4.-- g8-. c'4.-- des'8-. | % 27
  c'4.-- g8-. c'4-- des'4-- | % 28
  des4.--\> aes,8-. des4.-- ees8-. | % 29
  ees4.-- bes,8-. ees'4-- f4-- | % 30
  c4.--^\markup { \italic "rit." } g,8-. c4.-- des8-. \breathe | % 31
  f4.--\!\mp c8-. f4-- g4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key c \major \tempo "Moderato" 4 = 56 \mark \default c,1~--\p c,4 | % 1
  f,1~-- f,4 \breathe | % 2
  a,1~-- a,4 | % 3
  g,1~-- g,4 \breathe | % 4
  c,1~-- c,4 | % 5
  f,1~-- f,4 \breathe | % 6
  d,1~-- d,4 | % 7
  g,1~-- g,4 \breathe | % 8
  \break
  \mark \default c4--\mp e4-- g,4-- d4-- d4-- | % 9
  f4-- c4-- c4-- g4-- g4-- \breathe | % 10
  a,4-- c4-- e4-- b,4-- b,4-- | % 11
  g4-- d4-- d4-- a4-- a4-- \breathe | % 12
  c4--\< e4-- g,4-- d4-- d4-- | % 13
  f4-- c4-- c4-- g4-- g4-- \breathe | % 14
  d'4-- f4-- a4-- e'4-- e'4-- | % 15
  g4--\! d4-- d4-- a4-- a4-- \breathe | % 16
  \break
  \mark \default c4--\mf e4-- g,4-- d4-- d4-- | % 17
  f4-- c4-- c4-- g4-- g4-- \breathe | % 18
  a,4-- c4-- e4-- b,4-- b,4-- | % 19
  g4-- d4-- d4-- a4-- a4-- \breathe | % 20
  c4--\< e4-- g,4-- d4-- d4-- | % 21
  f4-- c4-- c4-- g4-- g4-- \breathe | % 22
  d'4-- f4-- a4-- e'4-- e'4-- | % 23
  g4--\! d4-- d4-- a4-- a4-- \breathe | % 24
  \break
  \mark \default c4--\f e4-- g,4-- d4-- d4-- | % 25
  f4-- c4-- c4-- g4-- g4-- \breathe | % 26
  a4-- c'4-- e4-- b4-- b4-- | % 27
  g4-- d4-- d4-- a4-- a4-- \breathe | % 28
  e4--\> e4-- g4-- f4-- f4-- | % 29
  f4-- c4-- c4-- g4-- g4-- \breathe | % 30
  g4--^\markup { \italic "rit." } b4-- d4-- a4-- a4-- | % 31
  c4--\!\mp g,4-- g,4-- d4-- d4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Lento" 4 = 60 \mark \default ges,1--\pp | % 1
  bes,1-- | % 2
  ces1-- \breathe | % 3
  ces1-- | % 4
  ges,1-- | % 5
  des,1-- \breathe | % 6
  des,1-- | % 7
  ges,1-- | % 8
  \break
  \key des \major \mark \default des1--\p \breathe | % 9
  f1-- | % 10
  ges1-- | % 11
  ges1-- \breathe | % 12
  des1--\< | % 13
  aes,1-- | % 14
  des1-- \breathe | % 15
  des1--\! | % 16
  \break
  \key ges \major \tempo "Più mosso" 4 = 64 \mark \default ees4-.\mp r4 bes,4-. r4 | % 17
  ces4-. r4 ges4-. r4 | % 18
  des4-. r4 aes,4-. r4 | % 19
  des4-. r4 aes,4-. r4 | % 20
  ges4-.\< r4 des4-. r4 | % 21
  ees4-. r4 bes,4-. r4 | % 22
  aes4-. r4 ees4-. r4 | % 23
  des'4-.\! r4 aes4-. r4 | % 24
  \break
  \mark \default ges1--\p | % 25
  ces'1-- | % 26
  aes1-- \breathe | % 27
  f1-- | % 28
  ees1--\> | % 29
  aes,1-- \breathe | % 30
  des1--^\markup { \italic "rit." } | % 31
  ges1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Allegro" 4 = 96 \mark \default ees,1--\mp | % 1
  des1-- | % 2
  ees1-- | % 3
  bes,1-- \breathe | % 4
  ees,1-- | % 5
  des,1-- | % 6
  ces,1-- | % 7
  bes,1-- \breathe | % 8
  \break
  \mark \default ees4-. r4 bes,4-. r4 | % 9
  des'4-. r4 aes4-. r4 | % 10
  ees'4-. r4 ges4-. r4 | % 11
  bes4-. r4 f4-. r4 | % 12
  ees4-.\< r4 bes,4-. r4 | % 13
  des4-. r4 aes,4-. r4 | % 14
  ces4-. r4 ges4-. r4 | % 15
  bes4-.\! r4 f4-. r4 | % 16
  \break
  \mark \default ees4--\mf ges4-- bes,4-- f4-- | % 17
  des'4-- aes4-- aes4-- ees'4-- | % 18
  ees'4-- ees'4-- ges4-- ees'4-- | % 19
  bes4-- f4-- f4-- ces'4-- \breathe | % 20
  ees4--\< ges4-- bes,4-- f4-- | % 21
  des4-- aes,4-- aes,4-- ees4-- | % 22
  ces4-- ees4-- ges4-- des4-- | % 23
  bes4--\! f4-- f4-- ces'4-- \breathe | % 24
  \break
  \mark \default ees,2--\f bes,,2-- | % 25
  des2-- aes,2-- | % 26
  ees2-- ges,2-- | % 27
  bes,2-- f,2-- \breathe | % 28
  ees,2--\> bes,,2-- | % 29
  aes,2-- ees,2-- | % 30
  bes,2--^\markup { \italic "rit." } f,2-- | % 31
  ees2--\!\mp bes,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key bes \major \tempo "Vivace" 4 = 106 \mark \default bes,2--\mf f2-- f4-- | % 1
  c2-- g,2-- g,4-- | % 2
  f2-- c2-- c4-- | % 3
  bes2-- \breathe f2-- f4-- | % 4
  f2-- c2-- c4-- | % 5
  f2-- c2-- c4-- | % 6
  f2-- c2-- \breathe c4-- | % 7
  bes,2-- f2-- f4-- | % 8
  \break
  \mark \default bes4-.\mp r4 f4-. r4 f4-. | % 9
  f4-. r4 c4-. r4 c4-. | % 10
  f4-. r4 c4-. r4 c4-. | % 11
  f4-. r4 c4-. r4 c4-. | % 12
  bes4-.\< r4 f4-. r4 f4-. | % 13
  ees4-. r4 bes,4-. r4 bes,4-. | % 14
  bes,4-. r4 f4-. r4 f4-. | % 15
  f4-.\! r4 c4-. r4 c4-. | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default f2--\mf c2-- c4-- | % 17
  bes,2-- f2-- f4-- | % 18
  c2-- g,2-- g,4-- | % 19
  f2-- \breathe c2-- c4-- | % 20
  f2--\< c2-- c4-- | % 21
  bes2-- f2-- f4-- | % 22
  c2-- g,2-- g,4-- \breathe | % 23
  f2--\! c2-- c4-- | % 24
  \break
  \mark \default bes4--\f d'4-- f4-- c'4-- c'4-- | % 25
  f4-- c4-- c4-- g4-- g4-- | % 26
  g,4-- bes,4-- d4-- a,4-- a,4-- \breathe | % 27
  f4-- c4-- c4-- g4-- g4-- | % 28
  g,4--\> bes,4-- d4-- a,4-- a,4-- | % 29
  c4-- g,4-- g,4-- d4-- d4-- | % 30
  f4--^\markup { \italic "rit." } a4-- c4-- g4-- g4-- \breathe | % 31
  bes,4--\!\mp f4-- f4-- c4-- c4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "The dotted rhythms bounce: play the short note short and light.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key des \major \tempo "Jig tempo" 4. = 76 \mark \default des4.--\mf aes,4.-- | % 1
  bes,4.-- f4.-- | % 2
  ees4.-- bes,4.-- | % 3
  aes4.-- ees4.-- | % 4
  des'4.-- aes4.-- | % 5
  bes4.-- f4.-- \breathe | % 6
  aes4.-- ees4.-- | % 7
  des4.-- aes,4.-- | % 8
  \break
  \key ges \major \mark \default ges2\mp ges4 | % 9
  ces4. ces4. | % 10
  aes,2 aes,4 | % 11
  des4. des4. \breathe | % 12
  ges2\< ges4 | % 13
  des2 des4 | % 14
  ges4. ges4. | % 15
  ges2.\! | % 16
  \break
  \key des \major \mark \default aes,4.--\f ees4.-- | % 17
  aes,4.-- ees4.-- \breathe | % 18
  des4.-- aes,4.-- | % 19
  des4.-- aes,4.-- | % 20
  ees4.--\< bes,4.-- | % 21
  ges4.-- des4.-- | % 22
  ees4.-- bes,4.-- | % 23
  aes4.--\! ees4.-- \breathe | % 24
  \break
  \mark \default des'4.--\mf aes4.-- | % 25
  aes4.-- ees4.-- | % 26
  aes4.-- ees4.-- | % 27
  bes4.-- f4.-- | % 28
  ges4.--\> des4.-- | % 29
  ees4.-- bes,4.-- \breathe | % 30
  aes4.--^\markup { \italic "rit." } ees4.-- | % 31
  des4.--\!\mp aes,4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \minor \tempo "Andante" 4 = 64 \mark \default bes,2.--\p | % 1
  aes,2.-- | % 2
  ges,2.-- | % 3
  f,2.-- \breathe | % 4
  bes,,2.-- | % 5
  ees,2.-- | % 6
  ges,2.-- | % 7
  f,2.-- \breathe | % 8
  \break
  \mark \default bes,4--\mp des4-- f4-- | % 9
  aes4-- ees4-- ees4-- | % 10
  bes4-- bes4-- des'4-- | % 11
  f4-- c4-- c4-- \breathe | % 12
  bes,4--\< des4-- f4-- | % 13
  ees4-- bes,4-- bes,4-- | % 14
  bes,4-- bes,4-- des4-- | % 15
  f4--\! c4-- c4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default bes,4--\mf des4-- f4-- | % 17
  aes4-- ees4-- ees4-- | % 18
  bes4-- bes4-- des'4-- | % 19
  f4-- c4-- c4-- \breathe | % 20
  bes,4--\< des4-- f4-- | % 21
  ees4-- bes,4-- bes,4-- | % 22
  bes,4-- bes,4-- des4-- | % 23
  f4--\! c4-- c4-- \breathe | % 24
  \break
  \mark \default bes,4--\f des4-- f,4-- | % 25
  aes,4-- ees,4-- ees,4-- | % 26
  bes,4-- bes,4-- des4-- | % 27
  f,4-- c,4-- c,4-- \breathe | % 28
  bes,4--\> des4-- f,4-- | % 29
  ees,4-- bes,,4-- bes,,4-- | % 30
  f,4--^\markup { \italic "rit." } a,4-- c,4-- | % 31
  bes,4--\!\mp f,4-- f,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 96 \mark \default ees1--\mp | % 1
  c1-- | % 2
  aes,1-- | % 3
  bes,,1-- \breathe | % 4
  ees,1-- | % 5
  c,1-- | % 6
  aes,1-- | % 7
  bes,,1-- \breathe | % 8
  \break
  \mark \default ees'4-. r4 bes4-. r4 | % 9
  c'4-. r4 g4-. r4 | % 10
  aes4-. r4 ees4-. r4 | % 11
  bes,4-. r4 f4-. r4 | % 12
  ees4-.\< r4 bes,4-. r4 | % 13
  c4-. r4 g,4-. r4 | % 14
  aes4-. r4 ees4-. r4 | % 15
  bes,4-.\! r4 f4-. r4 | % 16
  \break
  \mark \default ees'4--\mf g4-- bes4-- ees'4-- | % 17
  c'4-- g4-- g4-- d'4-- | % 18
  aes4-- c'4-- ees4-- bes4-- | % 19
  bes,4-- f4-- f4-- c4-- \breathe | % 20
  ees4--\< g4-- bes,4-- f4-- | % 21
  c4-- g,4-- g,4-- d4-- | % 22
  aes4-- c'4-- ees4-- bes4-- | % 23
  bes,4--\! f4-- f4-- c4-- \breathe | % 24
  \break
  \mark \default ees2--\f bes,2-- | % 25
  c2-- g,2-- | % 26
  c2-- ees2-- | % 27
  bes,2-- f2-- \breathe | % 28
  ees2--\> bes,2-- | % 29
  aes2-- ees2-- | % 30
  bes2--^\markup { \italic "rit." } f2-- | % 31
  ees'2--\!\mp bes2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Allegretto" 4 = 92 \mark \default a4-.\mf r4 e4-. r4 | % 1
  e4-. r4 b,4-. r4 | % 2
  f4-. r4 c4-. r4 | % 3
  d4-. r4 a,4-. r4 | % 4
  a4-. r4 e4-. r4 | % 5
  e4-. r4 b,4-. r4 | % 6
  e4-. r4 b,4-. r4 | % 7
  a4-. r4 e4-. r4 | % 8
  \break
  \key c \major \mark \default c'2--\mp g2-- | % 9
  d'2-- a2-- | % 10
  e'2-- b2-- | % 11
  f2-- \breathe c2-- | % 12
  c2--\< g,2-- | % 13
  e2-- b,2-- | % 14
  f2-- c2-- \breathe | % 15
  c2--\! g,2-- | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 99 \mark \default e,4--\mf gis,4-- b,,4-- f,4-- | % 17
  f,4-- c,4-- c,4-- g,4-- | % 18
  f,4-- a,4-- c,4-- g,4-- \breathe | % 19
  g,4-- d,4-- d,4-- a,4-- | % 20
  e,4--\< gis,4-- b,,4-- f,4-- | % 21
  a,4-- e,4-- e,4-- b,4-- | % 22
  d4-- f,4-- a,4-- e4-- \breathe | % 23
  e4--\! b,4-- b,4-- e4-- | % 24
  \break
  \mark \default a,1--\f | % 25
  e,1-- | % 26
  f,1-- \breathe | % 27
  d,1-- | % 28
  f,1--\> | % 29
  g,1-- | % 30
  e,1--^\markup { \italic "rit." } \breathe | % 31
  a,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \minor \tempo "Adagio" 4 = 54 \mark \default bes,2.--\pp | % 1
  des2.-- | % 2
  aes,2.-- \breathe | % 3
  ees2.-- | % 4
  bes,2.-- | % 5
  f2.-- \breathe | % 6
  f2.-- | % 7
  bes,2.-- | % 8
  \break
  \key des \major \mark \default des,4--\p r2 | % 9
  f,4-- r2 | % 10
  ees,4-- r2 | % 11
  ees,4-- r2 | % 12
  des4--\< r2 | % 13
  ees,4-- r2 | % 14
  des4-- r2 | % 15
  aes,4--\! r2 | % 16
  \break
  \key bes \minor \mark \default f4-.\mp r4 c4-. | % 17
  bes4-. r4 f4-. | % 18
  ges4-. r4 bes4-. | % 19
  f4-. r4 c4-. | % 20
  bes,4-.\< r4 f4-. | % 21
  bes,4-. r4 f4-. | % 22
  ees4-. r4 bes,4-. | % 23
  f4-.\! r4 c4-. | % 24
  \break
  \mark \default bes,2.--\p | % 25
  bes,2.-- | % 26
  f,2.-- \breathe | % 27
  f,2.-- | % 28
  ges,2.--\> | % 29
  aes,2.-- \breathe | % 30
  f,2.--^\markup { \italic "rit." } | % 31
  bes,,2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Tempo di marcia" 4 = 102 \mark \default ees4-.\mf r4 bes,4-. r4 | % 1
  aes4-. r4 ees4-. r4 | % 2
  f4-. r4 c4-. r4 | % 3
  bes,4-. r4 f4-. r4 | % 4
  bes,4-. r4 f4-. r4 | % 5
  c4-. r4 g,4-. r4 | % 6
  bes4-. r4 f4-. r4 | % 7
  ees4-. r4 bes,4-. r4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 102 \mark \default ees4--\f r2 | % 9
  ees4-- r2 | % 10
  f4-- r2 | % 11
  f4-- r2 | % 12
  bes,4--\< r2 | % 13
  g,4-- r2 | % 14
  f4-- r2 | % 15
  f4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 110 \mark \default bes,4-. r4 f4-. r4 | % 17
  c4-. r4 g,4-. r4 | % 18
  f4-. r4 c4-. r4 | % 19
  bes,4-. r4 f4-. r4 | % 20
  bes,4-.\< r4 f4-. r4 | % 21
  ees4-. r4 bes,4-. r4 | % 22
  f4-. r4 c4-. r4 | % 23
  bes4-.\! r4 f4-. r4 | % 24
  \break
  \mark \default ees4-.\ff r4 bes,4-. r4 | % 25
  f4-. r4 c4-. r4 | % 26
  bes,4-. r4 f4-. r4 | % 27
  ees4-. r4 bes,4-. r4 | % 28
  aes4-.\> r4 ees4-. r4 | % 29
  f4-. r4 c4-. r4 | % 30
  bes4-.^\markup { \italic "rit." } r4 f4-. r4 | % 31
  ees4-.\!\mp r4 bes,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Adagio" 4 = 58 \mark \default ges1--\p | % 1
  des1-- | % 2
  ees1-- \breathe | % 3
  bes,1-- | % 4
  ces1-- | % 5
  ges,1-- \breathe | % 6
  ces1-- | % 7
  des1-- | % 8
  \break
  \mark \default ges4-.\mp r4 des4-. r4 | % 9
  des4-. r4 aes,4-. r4 | % 10
  ees4-. r4 bes,4-. r4 | % 11
  bes,4-. r4 f,4-. r4 | % 12
  ces4-.\< r4 ges,4-. r4 | % 13
  ges4-. r4 des4-. r4 | % 14
  ces4-. r4 ges,4-. r4 | % 15
  des4-.\! r4 aes,4-. r4 | % 16
  \break
  \mark \default ges4--\mf bes4-- des4-- aes4-- | % 17
  des4-- aes,4-- aes,4-- ees4-- | % 18
  ees4-- ges4-- bes,4-- f4-- \breathe | % 19
  bes,4-- f,4-- f,4-- ces4-- | % 20
  ces4--\< ees4-- ges,4-- des4-- | % 21
  ges4-- des4-- des4-- aes4-- \breathe | % 22
  ces4-- ees4-- ges,4-- des4-- | % 23
  des4--\! aes,4-- aes,4-- ees4-- | % 24
  \break
  \mark \default ges2--\f des2-- \breathe | % 25
  des'2-- aes2-- | % 26
  ees2-- bes,2-- | % 27
  bes2-- f2-- \breathe | % 28
  ces2--\> ges,2-- | % 29
  ges,2-- des2-- | % 30
  des2--^\markup { \italic "rit." } aes,2-- \breathe | % 31
  ges2--\!\mp des2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ees \minor \tempo "Allegro" 4. = 64 \mark \default ees4.--\mf bes,4.-- | % 1
  bes,4.-- f,4.-- | % 2
  bes,4.-- f,4.-- | % 3
  ees4.-- bes,4.-- | % 4
  ces4.-- ges,4.-- | % 5
  bes4.-- f4.-- \breathe | % 6
  bes4.-- f4.-- | % 7
  ees4.-- bes,4.-- | % 8
  \break
  \key ges \major \mark \default ges,4.\mp ges,4. | % 9
  aes,4. aes,4. | % 10
  des4. des4. | % 11
  ges4. ges4. \breathe | % 12
  ees4.\< ees4. | % 13
  ces4. ces4. | % 14
  ces4. ces4. | % 15
  ges,2.\! | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4. = 69 \mark \default ces4.--\f ges,4.-- | % 17
  bes,4.-- f,4.-- \breathe | % 18
  ees4.-- bes,4.-- | % 19
  ges4.-- des4.-- | % 20
  aes4.--\< ees4.-- | % 21
  ees4.-- bes,4.-- | % 22
  aes4.-- ees4.-- | % 23
  bes4.--\! f4.-- | % 24
  \break
  \mark \default ees,4.--\mf bes,,4.-- \breathe | % 25
  bes,4.-- f,4.-- | % 26
  bes,4.-- f,4.-- | % 27
  ees4.-- bes,4.-- | % 28
  ces4.--\> ges,4.-- | % 29
  des4.-- aes,4.-- | % 30
  bes,4.--^\markup { \italic "rit." } f,4.-- | % 31
  ees,4.--\!\mp bes,,4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \major \tempo "Allegretto" 4 = 92 \mark \default g,1--\mp | % 1
  d,1-- | % 2
  c1-- | % 3
  d,1-- | % 4
  g,1-- \breathe | % 5
  d,1-- | % 6
  c1-- | % 7
  d1-- | % 8
  \break
  \mark \default g,4-. r4 d,4-. r4 | % 9
  d,4-. r4 a,,4-. r4 | % 10
  c4-. r4 g,4-. r4 | % 11
  d,4-. r4 a,,4-. r4 | % 12
  g,4-.\< r4 d,4-. r4 | % 13
  d,4-. r4 a,,4-. r4 | % 14
  c4-. r4 g,4-. r4 | % 15
  d4-.\! r4 a,4-. r4 | % 16
  \break
  \mark \default g,4--\mf b,4-- d,4-- a,4-- | % 17
  d,4-- a,,4-- a,,4-- e,4-- | % 18
  c4-- e4-- g,4-- d4-- | % 19
  d,4-- a,,4-- a,,4-- e,4-- | % 20
  g,4--\< b,4-- d,4-- a,4-- \breathe | % 21
  d,4-- a,,4-- a,,4-- e,4-- | % 22
  c4-- e4-- g,4-- d4-- | % 23
  d4--\! a,4-- a,4-- e4-- | % 24
  \break
  \mark \default g,2--\f d,2-- | % 25
  d,2-- \breathe a,,2-- | % 26
  c2-- g,2-- | % 27
  d,2-- a,,2-- | % 28
  g,2--\> d,2-- | % 29
  c2-- g,2-- \breathe | % 30
  d2--^\markup { \italic "rit." } a,2-- | % 31
  g,2--\!\mp d,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \minor \tempo "Waltz" 4 = 128 \mark \default e4--\mp r2 | % 1
  fis,4-- r2 | % 2
  c4-- r2 | % 3
  e,4-- r2 | % 4
  b,4-- r2 | % 5
  fis,4-- r2 | % 6
  b,4-- r2 | % 7
  b,,4-- r2 | % 8
  \break
  \mark \default b,4--\mf r2 | % 9
  b,4-- r2 | % 10
  a4-- r2 | % 11
  fis4-- r2 | % 12
  e4--\< r2 | % 13
  e4-- r2 | % 14
  e4-- r2 | % 15
  fis,4--\! r2 | % 16
  \break
  \tempo "Più mosso" 4 = 138 \mark \default d4--\f r2 | % 17
  d4-- r2 | % 18
  d4-- r2 | % 19
  fis,4-- r2 | % 20
  e4--\< r2 | % 21
  fis,4-- r2 | % 22
  c4-- r2 | % 23
  fis4--\! r2 | % 24
  \break
  \mark \default e,4\mf e,4 e,4 | % 25
  e,4 e,4 e,4 | % 26
  a,4 a,4 a,4 | % 27
  e,4 e,2 | % 28
  c4\> c4 c4 | % 29
  d4 d4 d4 | % 30
  b,2^\markup { \italic "rit." } b,4 | % 31
  e,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key aes \major \tempo "Andante" 4 = 100 \mark \default aes,4-.\mf r4 | % 1
  f,4-. r4 | % 2
  des,4-. r4 | % 3
  bes,4-. r4 | % 4
  bes,4-. r4 | % 5
  ees,4-. r4 | % 6
  ees,4-. r4 | % 7
  aes,4-. r4 | % 8
  \break
  \key des \major \mark \default des2--\mp | % 9
  bes,2-- | % 10
  ges,2-- | % 11
  ees2-- | % 12
  ees2--\< | % 13
  aes,2-- | % 14
  ges2-- | % 15
  des2--\! | % 16
  \break
  \key aes \major \mark \default ees,4--\mf g,4-- \breathe | % 17
  f,4-- c,4-- | % 18
  ees,4-- g,4-- | % 19
  aes,4-- ees,4-- | % 20
  c4--\< ees4-- | % 21
  bes,4-- f,4-- | % 22
  bes,4-- des4-- | % 23
  ees4--\! bes,4-- | % 24
  \break
  \mark \default aes,2--\f | % 25
  f,2-- \breathe | % 26
  bes,2-- | % 27
  ees2-- | % 28
  f2--\> | % 29
  bes,2-- | % 30
  ees2--^\markup { \italic "rit." } | % 31
  aes2--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key c \minor \tempo "Moderato" 4 = 72 \mark \default c,1~--\p c,4 | % 1
  f,1~-- f,4 | % 2
  d,1~-- d,4 \breathe | % 3
  ees,1~-- ees,4 | % 4
  aes,1~-- aes,4 | % 5
  f,1~-- f,4 \breathe | % 6
  g,1~-- g,4 | % 7
  g,1~-- g,4 | % 8
  \break
  \mark \default c4--\mp ees4-- g,4-- d4-- d4-- \breathe | % 9
  f,4-- c4-- c4-- g,4-- g,4-- | % 10
  bes,4-- d4-- f,4-- c4-- c4-- | % 11
  ees4-- bes,4-- bes,4-- f4-- f4-- \breathe | % 12
  aes,4--\< c4-- ees4-- bes,4-- bes,4-- | % 13
  f4-- c4-- c4-- g4-- g4-- | % 14
  g,4-- b,4-- d4-- aes,4-- aes,4-- \breathe | % 15
  g,4--\! d4-- d4-- aes,4-- aes,4-- | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default c4--\mf ees4-- g,4-- d4-- d4-- | % 17
  f,4-- c4-- c4-- g,4-- g,4-- \breathe | % 18
  bes,4-- d4-- f,4-- c4-- c4-- | % 19
  ees4-- bes,4-- bes,4-- f4-- f4-- | % 20
  aes,4--\< c4-- ees4-- bes,4-- bes,4-- \breathe | % 21
  f4-- c4-- c4-- g4-- g4-- | % 22
  g,4-- b,4-- d4-- aes,4-- aes,4-- | % 23
  g,4--\! d4-- d4-- aes,4-- aes,4-- \breathe | % 24
  \break
  \mark \default c4--\f ees4-- g,4-- d4-- d4-- | % 25
  f4-- c4-- c4-- g4-- g4-- | % 26
  bes,4-- d4-- f,4-- c4-- c4-- \breathe | % 27
  ees4-- bes,4-- bes,4-- f4-- f4-- | % 28
  aes4--\> c'4-- ees4-- bes4-- bes4-- | % 29
  f4-- c4-- c4-- g4-- g4-- \breathe | % 30
  g,4--^\markup { \italic "rit." } b,4-- d4-- aes,4-- aes,4-- | % 31
  c4--\!\mp g,4-- g,4-- d4-- d4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Moderato" 4 = 96 \mark \default bes,1--\mp | % 1
  g,1-- | % 2
  ees,1-- | % 3
  f,1-- | % 4
  bes,,1-- \breathe | % 5
  g,1-- | % 6
  g,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default bes4-. r4 f4-. r4 | % 9
  g4-. r4 d4-. r4 | % 10
  ees4-. r4 bes,4-. r4 | % 11
  f4-. r4 c4-. r4 | % 12
  bes,4-.\< r4 f,4-. r4 | % 13
  g4-. r4 d4-. r4 | % 14
  g4-. r4 bes4-. r4 | % 15
  f4-.\! r4 c4-. r4 | % 16
  \break
  \mark \default bes4--\mf d'4-- f4-- c'4-- | % 17
  g4-- d4-- d4-- a4-- | % 18
  ees4-- g4-- bes,4-- f4-- | % 19
  f4-- c4-- c4-- g4-- | % 20
  bes,4--\< d4-- f,4-- c4-- \breathe | % 21
  g4-- d4-- d4-- a4-- | % 22
  g4-- g4-- bes4-- a4-- | % 23
  f4--\! c4-- c4-- g4-- | % 24
  \break
  \mark \default bes,2--\f f,2-- | % 25
  g,2-- \breathe d,2-- | % 26
  ees,2-- bes,,2-- | % 27
  f,2-- c,2-- | % 28
  bes,2--\> f,2-- | % 29
  ees2-- bes,2-- \breathe | % 30
  f,2--^\markup { \italic "rit." } c,2-- | % 31
  bes,2--\!\mp f,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Bossa nova" 4 = 110 \mark \default des'4.--\mf aes8-. des'4.-- ees'8-. | % 1
  bes4.-- f8-. bes4-- c'4-- | % 2
  ges4.-- des8-. ges4.-- aes8-. | % 3
  f4.-- c8-. f4-- ges4-- | % 4
  ees4.-- bes,8-. ees4.-- f8-. \breathe | % 5
  aes4.-- ees8-. aes4-- bes4-- | % 6
  aes4.-- ees8-. aes4.-- bes8-. | % 7
  des4.-- aes,8-. des'4-- ees4-- | % 8
  \break
  \key aes \major \mark \default des'4.--\mp aes8-. des'4.-- ees'8-. | % 9
  aes4.-- ees8-. aes4-- bes4-- \breathe | % 10
  bes4.-- f8-. bes4.-- c'8-. | % 11
  des4.-- aes,8-. des'4-- ees4-- | % 12
  des4.--\< aes,8-. des4.-- ees8-. | % 13
  bes,4.-- f,8-. bes4-- c4-- | % 14
  des4.-- aes,8-. des4.-- ees8-. \breathe | % 15
  aes,4.--\! ees8-. aes4-- bes,4-- | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 118 \mark \default bes4.--\mf f8-. bes4.-- c'8-. | % 17
  ges4.-- des8-. ges4-- aes4-- | % 18
  aes,4.-- ees8-. aes,4.-- bes,8-. | % 19
  bes,4.-- f,8-. bes4-- c4-- | % 20
  aes,4.--\< ees8-. aes,4.-- bes,8-. \breathe | % 21
  bes,4.-- f,8-. bes4-- c4-- | % 22
  ees4.-- bes,8-. ees4.-- f8-. | % 23
  aes4.--\! ees8-. aes4-- bes4-- | % 24
  \break
  \mark \default aes4.--\f ees8-. aes4.-- bes8-. | % 25
  bes,4.-- f,8-. bes4-- c4-- | % 26
  ges4.-- des8-. ges4.-- aes8-. \breathe | % 27
  aes,4.-- ees8-. aes4-- bes,4-- | % 28
  bes,4.--\> f,8-. bes,4.-- c8-. | % 29
  ees4.-- bes,8-. ees'4-- f4-- | % 30
  aes4.--^\markup { \italic "rit." } ees8-. aes4.-- bes8-. | % 31
  des4.--\!\mp aes,8-. des'4-- ees4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key bes \major \tempo "Allegretto" 4. = 72 \mark \default bes,4.--\mf f,4.-- | % 1
  f4.-- c4.-- | % 2
  f4.-- c4.-- | % 3
  ees4.-- bes,4.-- | % 4
  c4.-- g,4.-- | % 5
  f4.-- c4.-- | % 6
  f4.-- c4.-- \breathe | % 7
  bes,4.-- f,4.-- | % 8
  \break
  \key ees \major \mark \default ees4.\mp ees4. | % 9
  bes,4. bes,4. | % 10
  bes,4. bes,4. | % 11
  bes,4. bes,4. | % 12
  ees4.\< ees4. | % 13
  c4. c4. \breathe | % 14
  aes,4. aes,4. | % 15
  ees2.\! | % 16
  \break
  \key bes \major \mark \default bes,4.--\f f,4.-- | % 17
  c4.-- g,4.-- | % 18
  f,4.-- c4.-- | % 19
  bes,4.-- f,4.-- | % 20
  g,4.--\< d4.-- \breathe | % 21
  c4.-- g,4.-- | % 22
  c4.-- g,4.-- | % 23
  f4.--\! c4.-- | % 24
  \break
  \mark \default f,4.--\mf c4.-- | % 25
  bes,4.-- f,4.-- | % 26
  f,4.-- c4.-- | % 27
  f,4.-- c4.-- \breathe | % 28
  g,4.--\> d4.-- | % 29
  c4.-- g,4.-- | % 30
  f4.--^\markup { \italic "rit." } c4.-- | % 31
  bes,4.--\!\mp f,4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Medium swing" 4 = 112 \mark \default f4--\mf a4-- c4-- g4-- | % 1
  c4-- g,4-- c'4-- d4-- | % 2
  f4-- a4-- c4-- g4-- | % 3
  c4-- g,4-- c'4-- d4-- | % 4
  f4-- a4-- c4-- g4-- \breathe | % 5
  c4-- g,4-- c'4-- d4-- | % 6
  c4-- e4-- g,4-- d4-- | % 7
  f4-- c4-- f4-- c4-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 112 \mark \default f4--\mp r2 | % 9
  g,4-- r2 | % 10
  c4-- r2 | % 11
  c4-- r2 | % 12
  f,4--\< r2 | % 13
  g,4-- r2 | % 14
  f4-- r2 | % 15
  g,4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 120 \mark \default d'4--\f f4-- a4-- e'4-- | % 17
  d'4-- a4-- d'4-- e'4-- | % 18
  bes4-- d'4-- f4-- c'4-- | % 19
  f4-- c4-- f4-- g4-- | % 20
  bes4--\< d'4-- f4-- c'4-- | % 21
  f4-- c4-- f4-- g4-- \breathe | % 22
  g,4-- bes,4-- d4-- a,4-- | % 23
  c4--\! g,4-- c'4-- g,4-- | % 24
  \break
  \mark \default f4--\mf a4-- c4-- g4-- | % 25
  c4-- g,4-- c'4-- d4-- | % 26
  f4-- a4-- c4-- g4-- | % 27
  c4-- g,4-- c'4-- d4-- \breathe | % 28
  d4--\> f4-- a,4-- e4-- | % 29
  g,4-- d4-- g4-- a,4-- | % 30
  c4--^\markup { \italic "rit." } e4-- g,4-- d4-- | % 31
  f4--\!\mp c4-- f4-- c4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Andante" 4 = 64 \mark \default aes,2.--\p | % 1
  des2.-- | % 2
  f2.-- | % 3
  ees2.-- \breathe | % 4
  aes2.-- | % 5
  des'2.-- | % 6
  bes2.-- | % 7
  ees'2.-- \breathe | % 8
  \break
  \mark \default aes,4--\mp c4-- ees4-- | % 9
  des4-- aes,4-- aes,4-- | % 10
  f4-- aes4-- c4-- | % 11
  ees4-- bes,4-- bes,4-- \breathe | % 12
  aes4--\< c'4-- ees4-- | % 13
  des'4-- aes4-- aes4-- | % 14
  bes4-- des'4-- f4-- | % 15
  ees'4--\! bes4-- bes4-- \breathe | % 16
  \break
  \mark \default aes,4--\mf c4-- ees4-- | % 17
  des4-- aes,4-- aes,4-- | % 18
  f4-- aes4-- c4-- | % 19
  ees4-- bes,4-- bes,4-- \breathe | % 20
  aes4--\< c'4-- ees4-- | % 21
  des'4-- aes4-- aes4-- | % 22
  bes4-- des'4-- f4-- | % 23
  ees'4--\! bes4-- bes4-- \breathe | % 24
  \break
  \mark \default aes,4--\f c4-- ees4-- | % 25
  des4-- aes,4-- aes,4-- | % 26
  f4-- aes4-- c4-- | % 27
  ees'4-- bes4-- bes4-- \breathe | % 28
  aes4--\> c'4-- ees4-- | % 29
  des4-- aes,4-- aes,4-- | % 30
  ees4--^\markup { \italic "rit." } g4-- bes,4-- | % 31
  aes4--\!\mp ees4-- ees4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key d \major \tempo "Moderato" 4 = 98 \mark \default d4-.\mf r4 a,4-. r4 a,4-. | % 1
  a,4-. r4 e4-. r4 e4-. | % 2
  b,4-. r4 fis,4-. r4 fis,4-. | % 3
  e4-. r4 b,4-. r4 b,4-. | % 4
  a4-. r4 e4-. r4 e4-. | % 5
  a4-. r4 e4-. r4 e4-. | % 6
  a4-. r4 e4-. r4 e4-. | % 7
  d4-. r4 a,4-. r4 a,4-. | % 8
  \break
  \key a \major \mark \default d'2--\mp a2-- a4-- | % 9
  a2-- e2-- e4-- | % 10
  e2-- b,2-- b,4-- | % 11
  e2-- \breathe b,2-- b,4-- | % 12
  fis2--\< cis2-- cis4-- | % 13
  fis2-- cis2-- cis4-- | % 14
  d2-- a,2-- a,4-- \breathe | % 15
  a,2--\! e2-- e4-- | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 105 \mark \default b,4--\mf d4-- fis,4-- cis4-- cis4-- | % 17
  e4-- b,4-- b,4-- fis4-- fis4-- | % 18
  a,4-- cis4-- e4-- b,4-- b,4-- \breathe | % 19
  d4-- a,4-- a,4-- e4-- e4-- | % 20
  e4--\< g4-- b,4-- fis4-- fis4-- | % 21
  a,4-- e4-- e4-- b,4-- b,4-- | % 22
  b,4-- d4-- fis,4-- cis4-- cis4-- \breathe | % 23
  a4--\! e4-- e4-- b4-- b4-- | % 24
  \break
  \mark \default d1~--\f d4 | % 25
  b,1~-- b,4 | % 26
  e1~-- e4 \breathe | % 27
  a,1~-- a,4 | % 28
  b,1~--\> b,4 | % 29
  e1~-- e4 | % 30
  a1~--^\markup { \italic "rit." } a4 \breathe | % 31
  d1~--\!\mp d4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Moderato" 4 = 82 \mark \default b,1--\mp | % 1
  a,1-- | % 2
  g,1-- | % 3
  fis1-- \breathe | % 4
  b1-- | % 5
  a1-- | % 6
  g1-- | % 7
  fis1-- \breathe | % 8
  \break
  \mark \default b,4-. r4 fis,4-. r4 | % 9
  a,4-. r4 e4-. r4 | % 10
  g,4-. r4 d4-. r4 | % 11
  fis4-. r4 cis4-. r4 | % 12
  b4-.\< r4 fis4-. r4 | % 13
  a4-. r4 e4-. r4 | % 14
  g4-. r4 d4-. r4 | % 15
  fis4-.\! r4 cis4-. r4 | % 16
  \break
  \mark \default b,4--\mf d4-- fis,4-- cis4-- | % 17
  a,4-- e4-- e4-- b,4-- | % 18
  g,4-- b,4-- d4-- a,4-- | % 19
  fis4-- cis4-- cis4-- g4-- \breathe | % 20
  b4--\< d'4-- fis4-- cis'4-- | % 21
  a4-- e4-- e4-- b4-- | % 22
  g4-- b4-- d4-- a4-- | % 23
  fis4--\! cis4-- cis4-- g4-- \breathe | % 24
  \break
  \mark \default b,2--\f fis,2-- | % 25
  a,2-- e2-- | % 26
  g,2-- d2-- | % 27
  fis2-- cis2-- \breathe | % 28
  d2--\> fis2-- | % 29
  e2-- b,2-- | % 30
  fis,2--^\markup { \italic "rit." } cis2-- | % 31
  b,2--\!\mp fis,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key des \major \tempo "Adagio" 4 = 62 \mark \default des,1--\p | % 1
  des,1-- | % 2
  ees,1-- \breathe | % 3
  aes,1-- | % 4
  des1-- | % 5
  aes,1-- \breathe | % 6
  aes,1-- | % 7
  des,1-- | % 8
  \break
  \mark \default aes4-.\mp r4 ees4-. r4 | % 9
  bes,4-. r4 f,4-. r4 | % 10
  ees4-. r4 bes,4-. r4 | % 11
  aes,4-. r4 ees4-. r4 | % 12
  des4-.\< r4 aes,4-. r4 | % 13
  ges4-. r4 des4-. r4 | % 14
  ees4-. r4 bes,4-. r4 | % 15
  aes4-.\! r4 ees4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default bes,4--\f des4-- f,4-- c4-- | % 17
  ees4-- bes,4-- bes,4-- f4-- | % 18
  aes,4-- c4-- ees4-- bes,4-- \breathe | % 19
  aes,4-- ees4-- ees4-- bes,4-- | % 20
  bes,4--\< des4-- f,4-- c4-- | % 21
  ges,4-- des4-- des4-- aes,4-- \breathe | % 22
  ees4-- ges4-- bes,4-- f4-- | % 23
  aes4--\! ees4-- ees4-- bes4-- | % 24
  \break
  \mark \default des2.\mf des4 \breathe | % 25
  aes,2. aes,4 | % 26
  bes,4 bes,2. | % 27
  aes4. aes4 aes4. \breathe | % 28
  bes,4\> bes,2. | % 29
  ees4 ees2. | % 30
  aes2.^\markup { \italic "rit." } aes4 \breathe | % 31
  des1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Rhumba" 4 = 116 \mark \default g,4.--\mf d,8-. g,4.-- a,8-. | % 1
  ees,4.-- bes,,8-. ees4-- f,4-- | % 2
  f,4.-- c,8-. f,4.-- g,8-. | % 3
  d,4.-- a,,8-. d4-- ees,4-- | % 4
  g,4.-- d,8-. g,4.-- a,8-. | % 5
  ees,4.-- bes,,8-. ees4-- f,4-- \breathe | % 6
  d,4.-- a,,8-. d,4.-- ees,8-. | % 7
  g,4.-- d,8-. g,4-- a,4-- | % 8
  \break
  \key bes \major \mark \default bes,4.--\mp f,8-. bes,4.-- c8-. | % 9
  ees4.-- bes,8-. ees'4-- f4-- | % 10
  c4.-- g,8-. c4.-- d8-. | % 11
  f4.-- c8-. f4-- g4-- \breathe | % 12
  bes4.--\< f8-. bes4.-- c'8-. | % 13
  bes4.-- f8-. bes4-- c'4-- | % 14
  ees'4.-- bes8-. ees'4.-- ees'8-. | % 15
  bes4.--\! f8-. bes4-- c'4-- | % 16
  \break
  \key g \minor \mark \default g,4.--\mf d8-. g,4.-- a,8-. | % 17
  g,4.-- d8-. g4-- a,4-- \breathe | % 18
  c4.-- g,8-. c4.-- d8-. | % 19
  d4.-- a,8-. d'4-- ees4-- | % 20
  g4.--\< d8-. g4.-- a8-. | % 21
  g4.-- d8-. g4-- a4-- | % 22
  c'4.-- g8-. c'4.-- d'8-. | % 23
  d'4.--\! a8-. d'4-- ees'4-- \breathe | % 24
  \break
  \mark \default g4.--\f d8-. g4.-- a8-. | % 25
  g4.-- d8-. g4-- a4-- | % 26
  d4.-- a,8-. d4.-- ees8-. | % 27
  d4.-- a,8-. d'4-- ees4-- | % 28
  ees4.--\> bes,8-. ees4.-- f8-. | % 29
  f4.-- c8-. f4-- g4-- \breathe | % 30
  d4.--^\markup { \italic "rit." } a,8-. d4.-- ees8-. | % 31
  g4.--\!\mp d8-. g4-- a4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 72 \mark \default ees1--\p | % 1
  bes,1-- | % 2
  c1-- | % 3
  g,1-- \breathe | % 4
  aes,1-- | % 5
  ees,1-- | % 6
  aes,1-- | % 7
  bes,1-- \breathe | % 8
  \break
  \mark \default ees'4-.\mp r4 bes4-. r4 | % 9
  bes4-. r4 f4-. r4 | % 10
  c'4-. r4 g4-. r4 | % 11
  g4-. r4 d4-. r4 | % 12
  aes,4-.\< r4 ees4-. r4 | % 13
  ees4-. r4 bes,4-. r4 | % 14
  aes4-. r4 ees4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default ees'4--\mf g4-- bes4-- ees'4-- | % 17
  bes4-- f4-- f4-- c'4-- | % 18
  c'4-- ees'4-- g4-- d'4-- | % 19
  g4-- d4-- d4-- aes4-- \breathe | % 20
  aes,4--\< c4-- ees4-- bes,4-- | % 21
  ees4-- bes,4-- bes,4-- f4-- | % 22
  aes4-- c'4-- ees4-- bes4-- | % 23
  bes,4--\! f,4-- f,4-- c4-- \breathe | % 24
  \break
  \mark \default ees'2--\f bes2-- | % 25
  bes2-- f2-- | % 26
  c2-- g,2-- | % 27
  g2-- \breathe d2-- | % 28
  aes,2--\> ees2-- | % 29
  ees2-- bes,2-- | % 30
  bes2--^\markup { \italic "rit." } f2-- \breathe | % 31
  ees2--\!\mp bes,2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Allegro" 4 = 90 \mark \default ges,1--\mp | % 1
  ces1-- | % 2
  des,1-- | % 3
  ces,1-- \breathe | % 4
  ges,1-- | % 5
  ces1-- | % 6
  des,1-- | % 7
  ces,1-- \breathe | % 8
  \break
  \mark \default ges4-. r4 des4-. r4 | % 9
  ces'4-. r4 ges4-. r4 | % 10
  des4-. r4 aes,4-. r4 | % 11
  ces4-. r4 ges,4-. r4 | % 12
  ges4-.\< r4 des4-. r4 | % 13
  ces'4-. r4 ges4-. r4 | % 14
  des4-. r4 aes,4-. r4 | % 15
  ces4-.\! r4 ges,4-. r4 | % 16
  \break
  \mark \default ges4--\mf bes4-- des4-- aes4-- | % 17
  ces'4-- ges4-- ges4-- des'4-- | % 18
  des4-- f4-- aes,4-- ees4-- | % 19
  ces4-- ges,4-- ges,4-- des4-- \breathe | % 20
  ges4--\< bes4-- des4-- aes4-- | % 21
  ces'4-- ges4-- ges4-- des'4-- | % 22
  des4-- f4-- aes,4-- ees4-- | % 23
  ces4--\! ges,4-- ges,4-- des4-- \breathe | % 24
  \break
  \mark \default ges2--\f des2-- | % 25
  ces'2-- ges2-- | % 26
  des2-- aes,2-- | % 27
  ces2-- ges,2-- \breathe | % 28
  ges2--\> des2-- | % 29
  ces'2-- ges2-- | % 30
  des2--^\markup { \italic "rit." } aes,2-- | % 31
  ges2--\!\mp des2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Tempo di marcia" 4 = 110 \mark \default ees,4-.\mf r4 bes,,4-. r4 | % 1
  ees,4-. r4 bes,,4-. r4 | % 2
  aes,4-. r4 ees,4-. r4 | % 3
  aes,4-. r4 ees,4-. r4 | % 4
  bes,4-. r4 f,4-. r4 | % 5
  bes,4-. r4 f,4-. r4 | % 6
  bes,4-. r4 f,4-. r4 | % 7
  ees,4-. r4 bes,,4-. r4 | % 8
  \break
  \key ges \major \mark \default ges,4-.\f r4 des4-. r4 | % 9
  ges,4-. r4 des4-. r4 | % 10
  ces4-. r4 ges,4-. r4 | % 11
  ces4-. r4 ges,4-. r4 | % 12
  aes,4-.\< r4 ees4-. r4 | % 13
  des4-. r4 aes,4-. r4 | % 14
  ges4-. r4 des4-. r4 | % 15
  ges4-.\! r4 des4-. r4 | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4 = 118 \mark \default ces'4-. r4 ges4-. r4 | % 17
  aes4-. r4 ees4-. r4 | % 18
  bes,4-. r4 f,4-. r4 | % 19
  bes,4-. r4 f,4-. r4 | % 20
  ees4-.\< r4 bes,4-. r4 | % 21
  ces4-. r4 ges,4-. r4 | % 22
  aes,4-. r4 ees4-. r4 | % 23
  bes,4-.\! r4 f,4-. r4 | % 24
  \break
  \mark \default ces4-.\ff r4 ges,4-. r4 | % 25
  bes4-. r4 f4-. r4 | % 26
  ees4-. r4 bes,4-. r4 | % 27
  bes4-. r4 f4-. r4 | % 28
  ces'4-.\> r4 ges4-. r4 | % 29
  des'4-. r4 aes4-. r4 | % 30
  bes4-.^\markup { \italic "rit." } r4 f4-. r4 | % 31
  ees4-.\!\mp r4 bes,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \major \tempo "Allegretto" 4 = 98 \mark \default g4-.\mf r4 d4-. r4 | % 1
  d'4-. r4 a4-. r4 | % 2
  e4-. r4 b,4-. r4 | % 3
  a,4-. r4 e4-. r4 | % 4
  d4-. r4 a,4-. r4 | % 5
  g4-. r4 d4-. r4 | % 6
  d4-. r4 a,4-. r4 | % 7
  g4-. r4 d4-. r4 | % 8
  \break
  \key c \major \mark \default c'2--\mp g2-- | % 9
  g2-- d2-- | % 10
  g2-- d2-- | % 11
  f2-- c2-- | % 12
  g2--\< \breathe d2-- | % 13
  a,2-- e2-- | % 14
  f,2-- c2-- | % 15
  c2--\! g,2-- | % 16
  \break
  \key g \major \mark \default d4--\mf fis4-- a,4-- e4-- \breathe | % 17
  c4-- g,4-- g,4-- d4-- | % 18
  e4-- g4-- b,4-- fis4-- | % 19
  b,4-- fis,4-- fis,4-- c4-- | % 20
  c4--\< e4-- g,4-- d4-- | % 21
  g,4-- d4-- d4-- a,4-- \breathe | % 22
  a,4-- c4-- e4-- b,4-- | % 23
  d4--\! a,4-- a,4-- e4-- | % 24
  \break
  \mark \default d,1--\f | % 25
  g,1-- | % 26
  d1-- \breathe | % 27
  d1-- | % 28
  e,1--\> | % 29
  a,,1-- | % 30
  d,1--^\markup { \italic "rit." } | % 31
  g,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Allegro maestoso" 2 = 52 \mark \default des4\f des4 des2 | % 1
  ges4 ges4 ges2 | % 2
  aes,4 aes,4 aes,2 | % 3
  bes,4 bes,4 bes,2 | % 4
  f,4 f,4 f,2 \breathe | % 5
  ees2 ees2 | % 6
  aes4 aes4 aes2 | % 7
  des1 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 52 \mark \default des4--\mp r2 | % 9
  ees4-- r2 | % 10
  aes4-- r2 | % 11
  des4-- r2 | % 12
  aes4--\< r2 | % 13
  f,4-- r2 | % 14
  ees4-- r2 | % 15
  ees4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 2 = 56 \mark \default des4--\f f4-- aes,4-- ees4-- | % 17
  ges,4-- des4-- des4-- aes,4-- | % 18
  ees4-- ges4-- bes,4-- f4-- | % 19
  aes,4-- ees4-- ees4-- bes,4-- | % 20
  des4--\< f4-- aes,4-- ees4-- \breathe | % 21
  bes,4-- f,4-- f,4-- c4-- | % 22
  ees4-- ges4-- bes,4-- f4-- | % 23
  aes4--\! ees4-- ees4-- bes4-- | % 24
  \break
  \mark \default aes4-.\ff r4 ees4-. r4 | % 25
  des4-. r4 aes,4-. r4 | % 26
  ges4-. r4 des4-. r4 | % 27
  ees4-. r4 bes,4-. r4 | % 28
  ges4-.\> r4 des4-. r4 | % 29
  ees4-. r4 bes,4-. r4 | % 30
  aes4-.^\markup { \italic "rit." } r4 ees4-. r4 | % 31
  des4-.\!\mp r4 aes,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key fis \minor \tempo "Moderato" 4 = 60 \mark \default fis1~--\p fis4 | % 1
  d1~-- d4 | % 2
  b,1~-- b,4 \breathe | % 3
  cis1~-- cis4 | % 4
  fis1~-- fis4 | % 5
  d1~-- d4 \breathe | % 6
  b,1~-- b,4 | % 7
  cis1~-- cis4 | % 8
  \break
  \mark \default fis4--\mp a4-- cis4-- gis4-- gis4-- \breathe | % 9
  d'4-- a4-- a4-- e'4-- e'4-- | % 10
  b4-- d'4-- fis4-- cis'4-- cis'4-- | % 11
  cis4-- gis,4-- gis,4-- d4-- d4-- \breathe | % 12
  fis4--\< a4-- cis4-- gis4-- gis4-- | % 13
  d4-- a,4-- a,4-- e4-- e4-- | % 14
  b,4-- d4-- fis,4-- cis4-- cis4-- \breathe | % 15
  cis4--\! gis,4-- gis,4-- d4-- d4-- | % 16
  \break
  \mark \default fis4--\mf a4-- cis4-- gis4-- gis4-- | % 17
  d'4-- a4-- a4-- e'4-- e'4-- \breathe | % 18
  b4-- d'4-- fis4-- cis'4-- cis'4-- | % 19
  cis4-- gis,4-- gis,4-- d4-- d4-- | % 20
  fis4--\< a4-- cis4-- gis4-- gis4-- \breathe | % 21
  d4-- a,4-- a,4-- e4-- e4-- | % 22
  b,4-- d4-- fis,4-- cis4-- cis4-- | % 23
  cis4--\! gis,4-- gis,4-- d4-- d4-- \breathe | % 24
  \break
  \mark \default fis4--\f a4-- cis4-- gis4-- gis4-- | % 25
  d4-- a,4-- a,4-- e4-- e4-- | % 26
  d4-- d4-- fis4-- e4-- e4-- \breathe | % 27
  cis4-- gis,4-- gis,4-- d4-- d4-- | % 28
  fis4--\> a4-- cis4-- gis4-- gis4-- | % 29
  d4-- a,4-- a,4-- e4-- e4-- \breathe | % 30
  cis'4--^\markup { \italic "rit." } eis4-- gis4-- d'4-- d'4-- | % 31
  fis4--\!\mp cis4-- cis4-- gis4-- gis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Latin groove" 4 = 112 \mark \default ees,4.--\mf bes,,8-. ees,4.-- f,8-. | % 1
  ees,4.-- bes,,8-. ees4-- f,4-- | % 2
  f,4.-- c,8-. f,4.-- g,8-. | % 3
  bes,4.-- f,8-. bes,4-- c4-- | % 4
  ees4.-- bes,8-. ees4.-- ees8-. \breathe | % 5
  bes,4.-- f,8-. bes,4-- c4-- | % 6
  bes,4.-- f,8-. bes,4.-- c8-. | % 7
  ees,4.-- bes,,8-. ees4-- f,4-- | % 8
  \break
  \key bes \major \mark \default bes,4.--\mp f,8-. bes,4.-- c8-. | % 9
  g,4.-- d8-. g4-- a,4-- \breathe | % 10
  f,4.-- c8-. f,4.-- g,8-. | % 11
  bes,4.-- f,8-. bes4-- c4-- | % 12
  f,4.--\< c8-. f,4.-- g,8-. | % 13
  bes,4.-- f,8-. bes4-- c4-- | % 14
  bes,4.-- f,8-. bes,4.-- c8-. \breathe | % 15
  bes,4.--\! f,8-. bes4-- c4-- | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 120 \mark \default c'4.--\mf g8-. c'4.-- d'8-. | % 17
  aes4.-- ees8-. aes4-- bes4-- | % 18
  ees4.-- bes,8-. ees4.-- f8-. | % 19
  c4.-- g,8-. c'4-- d4-- | % 20
  g4.--\< d8-. g4.-- aes8-. \breathe | % 21
  aes,4.-- ees8-. aes4-- bes,4-- | % 22
  f,4.-- c8-. f,4.-- g,8-. | % 23
  bes,4.--\! f,8-. bes4-- c4-- | % 24
  \break
  \mark \default ees4.--\f bes,8-. ees4.-- f8-. | % 25
  f4.-- c8-. f4-- g4-- | % 26
  bes,4.-- f,8-. bes,4.-- c8-. \breathe | % 27
  ees4.-- bes,8-. ees'4-- f4-- | % 28
  aes4.--\> ees8-. aes4.-- bes8-. | % 29
  f4.-- c8-. f4-- g4-- | % 30
  bes4.--^\markup { \italic "rit." } f8-. bes4.-- c'8-. | % 31
  ees4.--\!\mp bes,8-. ees'4-- f4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ges \major \tempo "Allegro" 4 = 84 \mark \default ges1--\mp | % 1
  ees1-- | % 2
  ces1-- | % 3
  des1-- \breathe | % 4
  ges1-- | % 5
  ees1-- | % 6
  ces1-- | % 7
  des1-- \breathe | % 8
  \break
  \mark \default ges4-. r4 des4-. r4 | % 9
  ees4-. r4 bes,4-. r4 | % 10
  ces4-. r4 ges,4-. r4 | % 11
  des4-. r4 aes,4-. r4 | % 12
  ges4-.\< r4 des4-. r4 | % 13
  ees4-. r4 bes,4-. r4 | % 14
  ces4-. r4 ges,4-. r4 | % 15
  des4-.\! r4 aes,4-. r4 | % 16
  \break
  \mark \default ges4--\mf bes4-- des4-- aes4-- | % 17
  ees4-- bes,4-- bes,4-- f4-- | % 18
  ces4-- ees4-- ges,4-- des4-- | % 19
  des4-- aes,4-- aes,4-- ees4-- \breathe | % 20
  ges4--\< bes4-- des4-- aes4-- | % 21
  ees4-- bes,4-- bes,4-- f4-- | % 22
  ces4-- ees4-- ges,4-- des4-- | % 23
  des4--\! aes,4-- aes,4-- ees4-- \breathe | % 24
  \break
  \mark \default ges2--\f des2-- | % 25
  ees2-- bes,2-- | % 26
  ces2-- ges,2-- | % 27
  des2-- aes,2-- \breathe | % 28
  ges2--\> des2-- | % 29
  ces2-- ges,2-- | % 30
  des2--^\markup { \italic "rit." } aes,2-- | % 31
  ges2--\!\mp des2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Listen so no one sticks out: the tune should float and everyone else should support." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key e \major \tempo "Andante" 4. = 36 \mark \default e1.--\pp | % 1
  cis1.-- \breathe | % 2
  a1.-- | % 3
  b,1.-- \breathe | % 4
  b,1.-- | % 5
  e1.-- \breathe | % 6
  b1.-- | % 7
  e1.-- \breathe | % 8
  \break
  \mark \default cis1.--\p | % 9
  a1.-- \breathe | % 10
  fis1.-- | % 11
  b,1.-- \breathe | % 12
  e1.--\< | % 13
  b,1.-- \breathe | % 14
  e1.-- | % 15
  b,1.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4. = 38 \mark \default b,4-.\mp r4 fis,4-. r4 fis,4-. r4 | % 17
  e4-. r4 b,4-. r4 b,4-. r4 | % 18
  cis4-. r4 gis,4-. r4 gis,4-. r4 | % 19
  fis,4-. r4 cis4-. r4 cis4-. r4 | % 20
  b,4-.\< r4 fis,4-. r4 fis,4-. r4 | % 21
  e4-. r4 b,4-. r4 b,4-. r4 | % 22
  fis4-. r4 cis4-. r4 cis4-. r4 | % 23
  b4-.\! r4 fis4-. r4 fis4-. r4 | % 24
  \break
  \mark \default e1.--\p | % 25
  e1.-- \breathe | % 26
  b,1.-- | % 27
  a,1.-- \breathe | % 28
  a,1.--\> | % 29
  fis,1.-- \breathe | % 30
  b,1.--^\markup { \italic "rit." } | % 31
  e,1.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "March" 4 = 106 \mark \default bes4-.\mf r4 f4-. r4 | % 1
  ees'4-. r4 bes4-. r4 | % 2
  bes4-. r4 f4-. r4 | % 3
  g4-. r4 d4-. r4 | % 4
  ees4-. r4 bes,4-. r4 | % 5
  c'4-. r4 g4-. r4 | % 6
  f4-. r4 c4-. r4 | % 7
  bes,4-. r4 f,4-. r4 | % 8
  \break
  \key ees \major \mark \default ees4-.\f r4 bes,4-. r4 | % 9
  ees4-. r4 bes,4-. r4 | % 10
  bes,4-. r4 f,4-. r4 | % 11
  f,4-. r4 c,4-. r4 | % 12
  f,4-.\< r4 c,4-. r4 | % 13
  bes,4-. r4 f,4-. r4 | % 14
  aes,4-. r4 ees,4-. r4 | % 15
  ees,4-.\! r4 bes,,4-. r4 | % 16
  \break
  \key bes \major \mark \default f4-. r4 c4-. r4 | % 17
  f4-. r4 c4-. r4 | % 18
  bes,4-. r4 f,4-. r4 | % 19
  ees4-. r4 bes,4-. r4 | % 20
  c4-.\< r4 g,4-. r4 | % 21
  f4-. r4 c4-. r4 | % 22
  ees4-. r4 bes,4-. r4 | % 23
  f4-.\! r4 c4-. r4 | % 24
  \break
  \mark \default f,4-.\ff r4 c4-. r4 | % 25
  bes,4-. r4 f,4-. r4 | % 26
  c4-. r4 g,4-. r4 | % 27
  f4-. r4 c4-. r4 | % 28
  g4-.\> r4 d4-. r4 | % 29
  c4-. r4 g,4-. r4 | % 30
  f4-.^\markup { \italic "rit." } r4 c4-. r4 | % 31
  bes,4-.\!\mp r4 f,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Andante" 4 = 76 \mark \default d2.--\p | % 1
  c2.-- | % 2
  bes,2.-- | % 3
  a,2.-- | % 4
  d2.-- \breathe | % 5
  g2.-- | % 6
  bes2.-- | % 7
  a2.-- | % 8
  \break
  \mark \default d,4--\mp f,4-- a,,4-- | % 9
  c4-- g,4-- g,4-- \breathe | % 10
  bes,4-- d4-- f,4-- | % 11
  a,4-- e,4-- e,4-- | % 12
  d,4--\< f,4-- a,,4-- | % 13
  g,4-- d,4-- d,4-- | % 14
  bes,4-- d4-- f,4-- \breathe | % 15
  a,4--\! e,4-- e,4-- | % 16
  \break
  \tempo "Più mosso" 4 = 82 \mark \default d,4--\mf f,4-- a,,4-- | % 17
  c4-- g,4-- g,4-- | % 18
  bes,4-- d4-- f,4-- | % 19
  a,4-- e,4-- e,4-- \breathe | % 20
  d,4--\< f,4-- a,,4-- | % 21
  g,4-- d,4-- d,4-- | % 22
  bes,4-- d4-- f,4-- | % 23
  a,4--\! e,4-- e,4-- | % 24
  \break
  \mark \default d4--\f f4-- a,4-- \breathe | % 25
  c4-- g,4-- g,4-- | % 26
  bes,4-- d4-- f,4-- | % 27
  a4-- e4-- e4-- | % 28
  d4--\> f4-- a,4-- | % 29
  g4-- d4-- d4-- \breathe | % 30
  a4--^\markup { \italic "rit." } cis'4-- e4-- | % 31
  d'4--\!\mp a4-- a4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \major \tempo "Allegretto" 4 = 98 \mark \default a,1--\mp | % 1
  e1-- | % 2
  d1-- | % 3
  e1-- | % 4
  a,1-- \breathe | % 5
  e,1-- | % 6
  d1-- | % 7
  e,1-- | % 8
  \break
  \mark \default a,4-. r4 e,4-. r4 | % 9
  e4-. r4 b,4-. r4 | % 10
  d4-. r4 a,4-. r4 | % 11
  e4-. r4 b,4-. r4 | % 12
  a,4-.\< r4 e,4-. r4 | % 13
  e,4-. r4 b,,4-. r4 | % 14
  d4-. r4 a,4-. r4 | % 15
  e,4-.\! r4 b,,4-. r4 | % 16
  \break
  \mark \default a,4--\mf cis4-- e,4-- b,4-- | % 17
  e4-- b,4-- b,4-- e4-- | % 18
  d4-- fis,4-- a,4-- e4-- | % 19
  e4-- b,4-- b,4-- e4-- | % 20
  a,4--\< cis4-- e,4-- b,4-- \breathe | % 21
  e,4-- b,,4-- b,,4-- fis,4-- | % 22
  d4-- fis,4-- a,4-- e4-- | % 23
  e,4--\! b,,4-- b,,4-- fis,4-- | % 24
  \break
  \mark \default a,2--\f e,2-- | % 25
  e2-- \breathe b,2-- | % 26
  d2-- a,2-- | % 27
  e,2-- b,,2-- | % 28
  a,2--\> e,2-- | % 29
  d2-- a,2-- \breathe | % 30
  e,2--^\markup { \italic "rit." } b,,2-- | % 31
  a,,2--\!\mp e,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Medium swing" 4 = 114 \mark \default ees4--\mf ges4-- bes,4-- f4-- | % 1
  ces4-- ges,4-- ces'4-- des4-- | % 2
  des4-- f4-- aes,4-- ees4-- | % 3
  bes4-- f4-- bes4-- ces'4-- | % 4
  ees4-- ges4-- bes,4-- f4-- \breathe | % 5
  ces4-- ges,4-- ces'4-- des4-- | % 6
  bes4-- d'4-- f4-- ces'4-- | % 7
  ees4-- bes,4-- ees'4-- bes,4-- | % 8
  \break
  \key ges \major \mark \default ges,4--\mp bes,4-- des4-- aes,4-- | % 9
  ges,4-- des4-- ges4-- aes,4-- \breathe | % 10
  aes,4-- ces4-- ees4-- bes,4-- | % 11
  des4-- aes,4-- des'4-- ees4-- | % 12
  ges4--\< bes4-- des4-- aes4-- | % 13
  aes4-- ees4-- aes4-- bes4-- | % 14
  ces'4-- ees'4-- ges4-- des'4-- \breathe | % 15
  ges4--\! des4-- ges4-- des4-- | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4 = 123 \mark \default bes,4--\f d4-- f,4-- ces4-- | % 17
  ees4-- bes,4-- ees'4-- f4-- | % 18
  ces4-- ees4-- ges,4-- des4-- | % 19
  aes,4-- ees4-- aes4-- bes,4-- | % 20
  bes,4--\< d4-- f,4-- ces4-- \breathe | % 21
  ees4-- bes,4-- ees'4-- f4-- | % 22
  aes4-- ces'4-- ees4-- bes4-- | % 23
  bes4--\! f4-- bes4-- f4-- | % 24
  \break
  \mark \default ees4--\mf ges4-- bes,4-- f4-- | % 25
  ces4-- ges,4-- ces'4-- des4-- | % 26
  des4-- f4-- aes,4-- ees4-- \breathe | % 27
  bes4-- f4-- bes4-- ces'4-- | % 28
  ces'4--\> ees'4-- ges4-- des'4-- | % 29
  des'4-- aes4-- des'4-- ees'4-- | % 30
  bes4--^\markup { \italic "rit." } d'4-- f4-- ces'4-- | % 31
  ees4--\!\mp bes,4-- ees'4-- bes,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \major \tempo "Bossa nova" 4 = 116 \mark \default b4.--\mf fis8-. b4.-- cis'8-. | % 1
  fis4.-- cis8-. fis4-- gis4-- | % 2
  gis,4.-- dis8-. gis,4.-- ais,8-. | % 3
  cis4.-- gis,8-. cis'4-- dis4-- | % 4
  fis4.-- cis8-. fis4.-- gis8-. | % 5
  b4.-- fis8-. b4-- cis'4-- \breathe | % 6
  fis4.-- cis8-. fis4.-- gis8-. | % 7
  b,4.-- fis,8-. b4-- cis4-- | % 8
  \break
  \key e \major \mark \default a,4.--\mp e8-. a,4.-- b,8-. | % 9
  fis4.-- cis8-. fis4-- gis4-- | % 10
  b,4.-- fis,8-. b,4.-- cis8-. | % 11
  b,4.-- fis,8-. b4-- cis4-- \breathe | % 12
  e4.--\< b,8-. e4.-- fis8-. | % 13
  a4.-- e8-. a4-- b4-- | % 14
  e4.-- b,8-. e4.-- fis8-. | % 15
  e4.--\! b,8-. e'4-- fis4-- | % 16
  \break
  \key b \major \mark \default b,4.--\mf fis,8-. b,4.-- cis8-. | % 17
  dis4.-- ais,8-. dis'4-- e4-- \breathe | % 18
  fis4.-- cis8-. fis4.-- gis8-. | % 19
  gis4.-- dis8-. gis4-- ais4-- | % 20
  b,4.--\< fis,8-. b,4.-- cis8-. | % 21
  dis4.-- ais,8-. dis'4-- e4-- | % 22
  cis'4.-- gis8-. cis'4.-- dis'8-. | % 23
  fis4.--\! cis8-. fis4-- gis4-- \breathe | % 24
  \break
  \mark \default fis,4.--\f cis8-. fis,4.-- gis,8-. | % 25
  b,4.-- fis,8-. b4-- cis4-- | % 26
  gis,4.-- dis8-. gis,4.-- ais,8-. | % 27
  fis,4.-- cis8-. fis4-- gis,4-- | % 28
  gis,4.--\> dis8-. gis,4.-- ais,8-. | % 29
  cis4.-- gis,8-. cis'4-- dis4-- \breathe | % 30
  fis4.--^\markup { \italic "rit." } cis8-. fis4.-- gis8-. | % 31
  b,4.--\!\mp fis,8-. b4-- cis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Straight eighths" 4 = 128 \mark \default cis8->\mf cis8-. cis'8-. cis8-. cis8-> cis8-. gis,8-. dis8-. | % 1
  cis8-> cis8-. cis8-. cis'8-. cis8-> gis,8-. cis8-. dis8-. | % 2
  fis8-> fis8-. fis8-. fis8-. fis8-> fis8-. cis8-. gis8-. | % 3
  gis8-> gis8-. gis8-. gis8-. gis8-> dis8-. gis8-. a8-. | % 4
  cis'8-> cis'8-. cis'8-. cis'8-. cis'8-> cis'8-. gis8-. dis'8-. | % 5
  gis8-> gis8-. gis8-. gis8-. gis8-> dis8-. gis8-. a8-. \breathe | % 6
  gis8-> gis8-. gis8-. gis8-. gis8-> gis8-. dis8-. a8-. | % 7
  cis8-> cis8-. cis8-. cis'8-. cis8-> gis,8-. cis8-. dis8-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 128 \mark \default gis,4--\mp r2 | % 9
  gis,4-- r2 | % 10
  fis,4-- r2 | % 11
  dis4-- r2 | % 12
  cis4--\< r2 | % 13
  cis4-- r2 | % 14
  cis4-- r2 | % 15
  dis4--\! r2 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 138 \mark \default cis8->\f cis8-. cis'8-. cis8-. cis8-> cis8-. gis,8-. dis8-. | % 17
  fis8-> fis8-. fis8-. fis8-. fis8-> cis8-. fis8-. gis8-. | % 18
  gis,8-> gis,8-. gis8-. gis,8-. gis,8-> gis,8-. dis8-. a,8-. | % 19
  gis,8-> gis,8-. gis,8-. gis8-. gis,8-> dis8-. gis,8-. a,8-. | % 20
  cis8->\< cis8-. cis'8-. cis8-. cis8-> cis8-. gis,8-. dis8-. | % 21
  a,8-> a,8-. a,8-. a8-. a,8-> e8-. a,8-. b,8-. | % 22
  fis,8-> fis,8-. fis8-. fis,8-. fis,8-> fis,8-. cis8-. gis,8-. \breathe | % 23
  gis,8->\! gis,8-. gis,8-. gis8-. gis,8-> dis8-. gis,8-. a,8-. | % 24
  \break
  \mark \default gis,8->\ff gis,8-. gis8-. gis,8-. gis,8-> gis,8-. dis8-. a,8-. | % 25
  cis8-> cis8-. cis8-. cis'8-. cis8-> gis,8-. cis8-. dis8-. | % 26
  fis8-> fis8-. fis8-. fis8-. fis8-> fis8-. cis8-. gis8-. | % 27
  gis8-> gis8-. gis8-. gis8-. gis8-> dis8-. gis8-. a8-. | % 28
  a8->\> a8-. a8-. a8-. a8-> a8-. e8-. b8-. | % 29
  b8-> b8-. b8-. b8-. b8-> fis8-. b8-. cis'8-. \breathe | % 30
  gis8->^\markup { \italic "rit." } gis8-. gis8-. gis8-. gis8-> gis8-. dis8-. a8-. | % 31
  cis8->\!\mp cis8-. cis8-. cis'8-. cis8-> gis,8-. cis8-. dis8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Adagio" 4 = 60 \mark \default ees,1--\p | % 1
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
  ges,4-. r4 des4-. r4 | % 12
  ces4-.\< r4 ges,4-. r4 | % 13
  aes4-. r4 ees4-. r4 | % 14
  bes,4-. r4 f,4-. r4 | % 15
  bes,4-.\! r4 f,4-. r4 | % 16
  \break
  \mark \default ees4--\mf ges4-- bes,4-- f4-- | % 17
  aes,4-- ees4-- ees4-- bes,4-- | % 18
  des4-- f4-- aes,4-- ees4-- \breathe | % 19
  ges,4-- des4-- des4-- aes,4-- | % 20
  ces4--\< ees4-- ges,4-- des4-- | % 21
  aes4-- ees4-- ees4-- bes4-- \breathe | % 22
  bes,4-- d4-- f,4-- ces4-- | % 23
  bes,4--\! f,4-- f,4-- ces4-- | % 24
  \break
  \mark \default ees,2--\f bes,,2-- \breathe | % 25
  aes,2-- ees,2-- | % 26
  f,2-- aes,2-- | % 27
  ges,2-- des,2-- \breathe | % 28
  ces2--\> ges,2-- | % 29
  aes,2-- ees,2-- | % 30
  d,2--^\markup { \italic "rit." } f,2-- \breathe | % 31
  ees,2--\!\mp bes,,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key ees \major \tempo "Alla marcia" 4 = 114 \mark \default ees8-.\mf r8 bes,8-. r8 | % 1
  f8-. r8 c8-. r8 | % 2
  bes,8-. r8 f,8-. r8 | % 3
  c8-. r8 g,8-. r8 | % 4
  c8-. r8 g,8-. r8 | % 5
  f8-. r8 c8-. r8 | % 6
  bes,8-. r8 f,8-. r8 | % 7
  ees8-. r8 bes,8-. r8 | % 8
  \break
  \key bes \major \mark \default bes,8-.\f r8 f,8-. r8 | % 9
  ees8-. r8 bes,8-. r8 | % 10
  c'8-. r8 g8-. r8 | % 11
  d8-. r8 a,8-. r8 | % 12
  g8-.\< r8 d8-. r8 | % 13
  f8-. r8 c8-. r8 | % 14
  bes8-. r8 f8-. r8 | % 15
  bes8-.\! r8 f8-. r8 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 123 \mark \default ees8-. r8 bes,8-. r8 | % 17
  ees8-. r8 bes,8-. r8 | % 18
  f8-. r8 c8-. r8 | % 19
  bes,8-. r8 f,8-. r8 | % 20
  ees8-.\< r8 bes,8-. r8 | % 21
  g8-. r8 d8-. r8 | % 22
  f8-. r8 c8-. r8 | % 23
  bes8-.\! r8 f8-. r8 | % 24
  \break
  \mark \default ees8-.\ff r8 bes,8-. r8 | % 25
  bes,8-. r8 f,8-. r8 | % 26
  bes,8-. r8 f,8-. r8 | % 27
  ees8-. r8 bes,8-. r8 | % 28
  aes8-.\> r8 ees8-. r8 | % 29
  f8-. r8 c8-. r8 | % 30
  bes8-.^\markup { \italic "rit." } r8 f8-. r8 | % 31
  ees'8-.\!\mp r8 bes8-. r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \major \tempo "Allegretto" 4 = 98 \mark \default a,,1--\mp | % 1
  d,1-- | % 2
  e,1-- | % 3
  d1-- | % 4
  a,1-- \breathe | % 5
  d1-- | % 6
  e,1-- | % 7
  d,1-- | % 8
  \break
  \mark \default a,,4-. r4 e,4-. r4 | % 9
  d,4-. r4 a,,4-. r4 | % 10
  e,4-. r4 b,,4-. r4 | % 11
  d4-. r4 a,4-. r4 | % 12
  a,4-.\< r4 e,4-. r4 | % 13
  d4-. r4 a,4-. r4 | % 14
  e,4-. r4 b,,4-. r4 | % 15
  d,4-.\! r4 a,,4-. r4 | % 16
  \break
  \mark \default a,,4--\mf cis,4-- e,4-- b,,4-- | % 17
  d,4-- a,,4-- a,,4-- e,4-- | % 18
  e,4-- gis,4-- b,,4-- fis,4-- | % 19
  d4-- a,4-- a,4-- e4-- | % 20
  a,4--\< cis4-- e,4-- b,4-- \breathe | % 21
  d4-- a,4-- a,4-- e4-- | % 22
  e,4-- gis,4-- b,,4-- fis,4-- | % 23
  d,4--\! a,,4-- a,,4-- e,4-- | % 24
  \break
  \mark \default a,2--\f e,2-- | % 25
  d2-- \breathe a,2-- | % 26
  e2-- b,2-- | % 27
  d2-- a,2-- | % 28
  a,2--\> e,2-- | % 29
  d2-- a,2-- \breathe | % 30
  e,2--^\markup { \italic "rit." } b,,2-- | % 31
  a,,2--\!\mp e,2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "The dotted rhythms bounce: play the short note short and light." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key des \major \tempo "Jig tempo" 4. = 42 \mark \default des'4.--\mf aes4.-- r2. | % 1
  aes4.-- ees4.-- r2. | % 2
  aes4.-- ees4.-- r2. | % 3
  aes4.-- ees4.-- r2. | % 4
  des'4.-- aes4.-- r2. | % 5
  bes4.-- f4.-- r2. | % 6
  aes4.-- ees4.-- r2. | % 7
  des4.-- aes,4.-- r2. | % 8
  \break
  \mark \default aes,4.\mp aes,4. aes,4. aes,4. | % 9
  des4. des4. des2. \breathe | % 10
  ees4. ees4. ees4. ees4. | % 11
  aes2. aes4. aes4. \breathe | % 12
  des'4.\< des'4. des'4. des'4. | % 13
  bes2. bes4. bes4. \breathe | % 14
  ees2. ees2. | % 15
  aes1.\! \breathe | % 16
  \break
  \tempo "Più mosso" 4. = 45 \mark \default des4.--\f aes,4.-- r2. | % 17
  ees4.-- bes,4.-- r2. | % 18
  aes,4.-- ees4.-- r2. | % 19
  aes,4.-- ees4.-- r2. | % 20
  des4.--\< aes,4.-- r2. | % 21
  ges,4.-- des4.-- r2. | % 22
  ees4.-- bes,4.-- r2. | % 23
  aes4.--\! ees4.-- r2. | % 24
  \break
  \mark \default aes,4.--\mf ees4.-- r2. | % 25
  des4.-- aes,4.-- r2. | % 26
  aes,4.-- ees4.-- r2. | % 27
  aes,4.-- ees4.-- r2. | % 28
  bes,4.--\> f,4.-- r2. | % 29
  ees4.-- bes,4.-- r2. | % 30
  aes4.--^\markup { \italic "rit." } ees4.-- r2. | % 31
  des4.--\!\mp aes,4.-- r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Easy swing" 4 = 114 \mark \default gis,4--\mf b,4-- dis,4-- ais,4-- | % 1
  dis,4-- ais,,4-- dis4-- e,4-- | % 2
  dis,4-- fisis,4-- ais,,4-- e,4-- | % 3
  gis,4-- dis,4-- gis,4-- ais,4-- | % 4
  gis,4-- b,4-- dis,4-- ais,4-- \breathe | % 5
  cis4-- gis,4-- cis4-- dis4-- | % 6
  dis,4-- fisis,4-- ais,,4-- e,4-- | % 7
  gis,4-- dis,4-- gis,4-- dis,4-- | % 8
  \break
  \mark \default e,4--\mp gis,4-- b,,4-- fis,4-- | % 9
  dis,4-- ais,,4-- dis4-- e,4-- \breathe | % 10
  dis,4-- fisis,4-- ais,,4-- e,4-- | % 11
  gis,4-- dis,4-- gis,4-- ais,4-- | % 12
  e,4--\< gis,4-- b,,4-- fis,4-- | % 13
  gis,4-- dis,4-- gis,4-- ais,4-- | % 14
  e,4-- gis,4-- b,,4-- fis,4-- \breathe | % 15
  dis4--\! ais,4-- dis4-- ais,4-- | % 16
  \break
  \mark \default dis4--\f fisis4-- ais,4-- e4-- | % 17
  gis4-- dis4-- gis4-- ais4-- | % 18
  dis4-- fisis4-- ais,4-- e4-- | % 19
  gis4-- dis4-- gis4-- ais4-- \breathe | % 20
  dis4--\< fisis4-- ais,4-- e4-- | % 21
  e4-- b,4-- e'4-- fis4-- | % 22
  cis4-- e4-- gis,4-- dis4-- | % 23
  dis4--\! ais,4-- dis'4-- ais,4-- | % 24
  \break
  \mark \default gis,4--\mf b,4-- dis4-- ais,4-- \breathe | % 25
  gis,4-- dis4-- gis4-- ais,4-- | % 26
  dis4-- fisis4-- ais,4-- e4-- | % 27
  dis4-- ais,4-- dis'4-- e4-- | % 28
  e4--\> gis4-- b,4-- fis4-- | % 29
  fis4-- cis4-- fis4-- gis4-- \breathe | % 30
  dis4--^\markup { \italic "rit." } fisis4-- ais,4-- e4-- | % 31
  gis4--\!\mp dis4-- gis4-- dis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key e \major \tempo "Moderato" 4 = 66 \mark \default e1~--\p e4 | % 1
  b,1~-- b,4 | % 2
  cis1~-- cis4 \breathe | % 3
  gis,1~-- gis,4 | % 4
  a,1~-- a,4 | % 5
  e,1~-- e,4 \breathe | % 6
  a,1~-- a,4 | % 7
  b,1~-- b,4 | % 8
  \break
  \mark \default e'4--\mp gis4-- b4-- e'4-- e'4-- \breathe | % 9
  b4-- fis4-- fis4-- cis'4-- cis'4-- | % 10
  cis4-- e4-- gis,4-- dis4-- dis4-- | % 11
  gis4-- dis4-- dis4-- a4-- a4-- \breathe | % 12
  a,4--\< cis4-- e4-- b,4-- b,4-- | % 13
  e4-- b,4-- b,4-- fis4-- fis4-- | % 14
  a4-- cis'4-- e4-- b4-- b4-- \breathe | % 15
  b4--\! fis4-- fis4-- cis'4-- cis'4-- | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default e'4--\mf gis4-- b4-- e'4-- e'4-- | % 17
  b4-- fis4-- fis4-- cis'4-- cis'4-- \breathe | % 18
  cis4-- e4-- gis,4-- dis4-- dis4-- | % 19
  gis4-- dis4-- dis4-- a4-- a4-- | % 20
  a,4--\< cis4-- e4-- b,4-- b,4-- \breathe | % 21
  e4-- b,4-- b,4-- fis4-- fis4-- | % 22
  a4-- cis'4-- e4-- b4-- b4-- | % 23
  b4--\! fis4-- fis4-- cis'4-- cis'4-- \breathe | % 24
  \break
  \mark \default e'4--\f gis4-- b4-- e'4-- e'4-- | % 25
  b4-- fis4-- fis4-- cis'4-- cis'4-- | % 26
  cis4-- e4-- gis,4-- dis4-- dis4-- \breathe | % 27
  gis4-- dis4-- dis4-- a4-- a4-- | % 28
  a,4--\> cis4-- e4-- b,4-- b,4-- | % 29
  e4-- b,4-- b,4-- fis4-- fis4-- \breathe | % 30
  b4--^\markup { \italic "rit." } dis'4-- fis4-- cis'4-- cis'4-- | % 31
  e4--\!\mp b,4-- b,4-- fis4-- fis4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Bassoon 2 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Moderato" 4 = 82 \mark \default ges1--\mp | % 1
  des'1-- | % 2
  ees1-- | % 3
  ces1-- \breathe | % 4
  ges,1-- | % 5
  des1-- | % 6
  ees1-- | % 7
  ces1-- \breathe | % 8
  \break
  \mark \default ges4-. r4 des4-. r4 | % 9
  des'4-. r4 aes4-. r4 | % 10
  ees4-. r4 bes,4-. r4 | % 11
  ces4-. r4 ges,4-. r4 | % 12
  ges,4-.\< r4 des4-. r4 | % 13
  des4-. r4 aes,4-. r4 | % 14
  ees4-. r4 bes,4-. r4 | % 15
  ces4-.\! r4 ges,4-. r4 | % 16
  \break
  \mark \default ges4--\mf bes4-- des4-- aes4-- | % 17
  des'4-- aes4-- aes4-- ees'4-- | % 18
  ees4-- ges4-- bes,4-- f4-- | % 19
  ces4-- ges,4-- ges,4-- des4-- \breathe | % 20
  ges,4--\< bes,4-- des4-- aes,4-- | % 21
  des4-- aes,4-- aes,4-- ees4-- | % 22
  ees4-- ges4-- bes,4-- f4-- | % 23
  ces4--\! ges,4-- ges,4-- des4-- \breathe | % 24
  \break
  \mark \default ges2--\f des2-- | % 25
  des'2-- aes2-- | % 26
  ees2-- bes,2-- | % 27
  ces2-- ges,2-- \breathe | % 28
  ges,2--\> des2-- | % 29
  ces2-- ges,2-- | % 30
  des2--^\markup { \italic "rit." } aes,2-- | % 31
  ges,2--\!\mp des2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Allegro maestoso" 2 = 54 \mark \default bes,2\f bes,2 | % 1
  f,2 f,4 f,4 | % 2
  f,2 f,2 | % 3
  bes,2 bes,2 | % 4
  bes,2 bes,2 \breathe | % 5
  ees2 ees2 | % 6
  f,2 f,2 | % 7
  bes,1 | % 8
  \break
  \key des \major \mark \default des'2--\mp aes2-- | % 9
  ees2-- bes,2-- \breathe | % 10
  aes2-- ees2-- | % 11
  des'2-- aes2-- | % 12
  bes2--\< f2-- | % 13
  aes2-- c'2-- | % 14
  bes2-- f2-- \breathe | % 15
  des2--\! aes,2-- | % 16
  \break
  \key bes \minor \tempo "Più mosso" 2 = 58 \mark \default f,4--\f a,4-- c,4-- ges,4-- | % 17
  bes,4-- f,4-- f,4-- c4-- | % 18
  a,4-- a,4-- c4-- bes,4-- | % 19
  bes,4-- f,4-- f,4-- c4-- | % 20
  f,4--\< a,4-- c,4-- ges,4-- \breathe | % 21
  ges,4-- des,4-- des,4-- aes,4-- | % 22
  ees,4-- ges,4-- bes,,4-- f,4-- | % 23
  f,4--\! c,4-- c,4-- ges,4-- | % 24
  \break
  \mark \default bes,4-.\ff r4 f,4-. r4 | % 25
  bes,4-. r4 f,4-. r4 | % 26
  f4-. r4 c4-. r4 | % 27
  f4-. r4 c4-. r4 | % 28
  ges4-.\> r4 des4-. r4 | % 29
  aes4-. r4 ees4-. r4 | % 30
  f4-.^\markup { \italic "rit." } r4 c4-. r4 | % 31
  bes4-.\!\mp r4 f4-. r4 | % 32
 \bar "|." } }
 } }

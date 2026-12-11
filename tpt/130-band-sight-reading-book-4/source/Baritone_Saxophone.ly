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

\bookpart {  \header { title = "No. 1" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Easy swing" 4 = 120 \mark \default c'4--\mf e'4-- g'4-- d'4-- | % 1
  c'4-- g'4-- c'4-- d'4-- | % 2
  d'4-- f'4-- a'4-- e'4-- | % 3
  d'4-- a'4-- d'4-- e'4-- \breathe | % 4
  e'4-- g'4-- b4-- f'4-- | % 5
  c'4-- g'4-- c'4-- d'4-- | % 6
  g'4-- b4-- d'4-- a'4-- | % 7
  c'4-- g'4-- c'4-- g'4-- \breathe | % 8
  \break
  \key f \major \mark \default f'4--\mp a'4-- c'4-- g'4-- | % 9
  d'4-- a'4-- d'4-- e'4-- | % 10
  g'4-- bes'4-- d'4-- a'4-- | % 11
  c'4-- g'4-- c'4-- d'4-- \breathe | % 12
  f'4--\< a'4-- c'4-- g'4-- | % 13
  bes'4-- f'4-- bes'4-- bes'4-- | % 14
  f'4-- a'4-- c'4-- g'4-- | % 15
  f'4--\! c'4-- f'4-- c'4-- \breathe | % 16
  \break
  \key c \major \mark \default c'4--\f e'4-- g'4-- d'4-- | % 17
  c'4-- g'4-- c'4-- d'4-- | % 18
  c'4-- e'4-- g'4-- d'4-- | % 19
  g'4-- d'4-- g'4-- a'4-- \breathe | % 20
  g'4--\< b4-- d'4-- a'4-- | % 21
  g'4-- d'4-- g'4-- a'4-- | % 22
  c'4-- c'4-- e'4-- d'4-- | % 23
  g'4--\! d'4-- g'4-- d'4-- \breathe | % 24
  \break
  \mark \default d'4--\mf f'4-- a'4-- e'4-- | % 25
  d'4-- a'4-- d'4-- e'4-- | % 26
  a'4-- c'4-- e'4-- a'4-- | % 27
  e'4-- b4-- e'4-- f'4-- \breathe | % 28
  f'4--\> a'4-- c'4-- g'4-- | % 29
  d'4-- a'4-- d'4-- e'4-- | % 30
  g'4--^\markup { \italic "rit." } b4-- d'4-- a'4-- | % 31
  c'4--\!\mp g'4-- c'4-- g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key a \major \tempo "Tempo di valse" 4 = 122 \mark \default a'4--\mp r2 | % 1
  a'4-- r2 | % 2
  b4-- r2 | % 3
  b4-- r2 | % 4
  a'4-- r2 | % 5
  fis'4-- r2 | % 6
  gis'4-- r2 | % 7
  e'4-- r2 | % 8
  \break
  \key fis \minor \mark \default fis'4--\mf r2 | % 9
  e'4-- r2 | % 10
  e'4-- r2 | % 11
  fis'4-- r2 | % 12
  fis'4--\< r2 | % 13
  fis'4-- r2 | % 14
  fis'4-- r2 | % 15
  cis'4--\! r2 | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 131 \mark \default a'4--\f r2 | % 17
  fis'4-- r2 | % 18
  gis'4-- r2 | % 19
  e'4-- r2 | % 20
  d'4--\< r2 | % 21
  fis'4-- r2 | % 22
  b4-- r2 | % 23
  b4--\! r2 | % 24
  \break
  \mark \default e'4\mf e'2 | % 25
  cis'4 cis'2 | % 26
  a'4 a'2 | % 27
  fis'4 fis'2 | % 28
  d'4\> d'2 | % 29
  b4 b2 \breathe | % 30
  gis'2^\markup { \italic "rit." } gis'4 | % 31
  a'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key cis \minor \tempo "Adagio" 4 = 66 \mark \default cis'2.--\p | % 1
  b2.-- | % 2
  a'2.-- \breathe | % 3
  gis'2.-- | % 4
  e'2.-- | % 5
  fis'2.-- \breathe | % 6
  a'2.-- | % 7
  gis'2.-- | % 8
  \break
  \mark \default cis'4--\mp e'4-- gis'4-- \breathe | % 9
  b4-- fis'4-- fis'4-- | % 10
  a'4-- cis'4-- e'4-- | % 11
  bis4-- dis'4-- dis'4-- \breathe | % 12
  cis'4--\< e'4-- gis'4-- | % 13
  fis'4-- cis'4-- cis'4-- | % 14
  a'4-- cis'4-- e'4-- \breathe | % 15
  gis'4--\! dis'4-- dis'4-- | % 16
  \break
  \mark \default cis'4--\mf e'4-- gis'4-- | % 17
  b4-- fis'4-- fis'4-- \breathe | % 18
  a'4-- cis'4-- e'4-- | % 19
  bis4-- dis'4-- dis'4-- | % 20
  cis'4--\< e'4-- gis'4-- \breathe | % 21
  fis'4-- cis'4-- cis'4-- | % 22
  a'4-- cis'4-- e'4-- | % 23
  gis'4--\! dis'4-- dis'4-- \breathe | % 24
  \break
  \mark \default cis'4--\f e'4-- gis'4-- | % 25
  b4-- fis'4-- fis'4-- | % 26
  a'4-- cis'4-- e'4-- \breathe | % 27
  gis'4-- dis'4-- dis'4-- | % 28
  cis'4--\> e'4-- gis'4-- | % 29
  fis'4-- cis'4-- cis'4-- \breathe | % 30
  bis4--^\markup { \italic "rit." } bis4-- dis'4-- | % 31
  cis'4--\!\mp gis'4-- gis'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \major \tempo "Allegro maestoso" 2 = 50 \mark \default g'4\f g'4 g'2 | % 1
  c'4. c'4. c'4 | % 2
  a'4 a'4 a'2 | % 3
  d'4. d'4. d'4 \breathe | % 4
  g'2 g'2 | % 5
  c'4. c'4. c'4 | % 6
  d'4 d'4 d'2 | % 7
  b1 \breathe | % 8
  \break
  \key b \major \mark \default b2--\mp fis'2-- | % 9
  e'2-- b2-- | % 10
  e'2-- b2-- | % 11
  b2-- \breathe fis'2-- | % 12
  b2--\< fis'2-- | % 13
  gis'2-- dis'2-- | % 14
  e'2-- b2-- \breathe | % 15
  b2--\! fis'2-- | % 16
  \break
  \key g \major \tempo "Più mosso" 2 = 54 \mark \default g'4--\f b4-- d'4-- a'4-- | % 17
  c'4-- e'4-- e'4-- d'4-- | % 18
  d'4-- fis'4-- a'4-- e'4-- \breathe | % 19
  g'4-- d'4-- d'4-- a'4-- | % 20
  c'4--\< e'4-- g'4-- d'4-- | % 21
  a'4-- e'4-- e'4-- a'4-- | % 22
  a'4-- c'4-- e'4-- a'4-- \breathe | % 23
  d'4--\! a'4-- a'4-- e'4-- | % 24
  \break
  \mark \default g'4-.\ff r4 d'4-. r4 | % 25
  g'4-. r4 d'4-. r4 | % 26
  c'4-. r4 g'4-. r4 | % 27
  a'4-. r4 e'4-. r4 | % 28
  c'4-.\> r4 g'4-. r4 | % 29
  a'4-. r4 e'4-. r4 | % 30
  fis'4-.^\markup { \italic "rit." } r4 a'4-. r4 | % 31
  g'4-.\!\mp r4 d'4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Allegretto" 4 = 90 \mark \default e'1--\mp | % 1
  a'1-- | % 2
  d'1-- \breathe | % 3
  b1-- | % 4
  e'1-- | % 5
  a'1-- \breathe | % 6
  d'1-- | % 7
  b1-- | % 8
  \break
  \mark \default e'4-. r4 b4-. r4 | % 9
  a'4-. r4 e'4-. r4 | % 10
  d'4-. r4 a'4-. r4 | % 11
  b4-. r4 fis'4-. r4 | % 12
  e'4-.\< r4 b4-. r4 | % 13
  a'4-. r4 e'4-. r4 | % 14
  d'4-. r4 a'4-. r4 | % 15
  b4-.\! r4 fis'4-. r4 | % 16
  \break
  \mark \default e'4--\mf g'4-- b4-- fis'4-- | % 17
  a'4-- e'4-- e'4-- a'4-- | % 18
  d'4-- fis'4-- a'4-- e'4-- \breathe | % 19
  b4-- fis'4-- fis'4-- c'4-- | % 20
  e'4--\< g'4-- b4-- fis'4-- | % 21
  a'4-- e'4-- e'4-- a'4-- \breathe | % 22
  d'4-- fis'4-- a'4-- e'4-- | % 23
  b4--\! fis'4-- fis'4-- c'4-- | % 24
  \break
  \mark \default e'2--\f b2-- \breathe | % 25
  a'2-- e'2-- | % 26
  d'2-- a'2-- | % 27
  b2-- fis'2-- \breathe | % 28
  g'2--\> b2-- | % 29
  a'2-- e'2-- | % 30
  dis'2--^\markup { \italic "rit." } fis'2-- \breathe | % 31
  e'2--\!\mp b2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \minor \tempo "Latin groove" 4 = 106 \mark \default fis'4.--\mf cis'8-. fis'4.-- gis'8-. | % 1
  a'4.-- e'8-. a'4-- a'4-- | % 2
  e'4.-- b8-. e'4.-- fis'8-. | % 3
  a'4.-- e'8-. a'4-- a'4-- \breathe | % 4
  eis'4.-- gis'8-. eis'4.-- fis'8-. | % 5
  fis'4.-- cis'8-. fis'4-- gis'4-- | % 6
  eis'4.-- gis'8-. eis'4.-- fis'8-. | % 7
  fis'4.-- cis'8-. fis'4-- gis'4-- \breathe | % 8
  \break
  \mark \default fis'4.--\mp cis'8-. fis'4.-- gis'8-. | % 9
  a'4.-- e'8-. a'4-- a'4-- | % 10
  e'4.-- b8-. e'4.-- fis'8-. | % 11
  e'4.-- b8-. e'4-- fis'4-- \breathe | % 12
  a'4.--\< e'8-. a'4.-- a'8-. | % 13
  d'4.-- a'8-. d'4-- e'4-- | % 14
  b4.-- fis'8-. b4.-- cis'8-. | % 15
  cis'4.--\! gis'8-. cis'4-- d'4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default cis'4.--\mf gis'8-. cis'4.-- d'8-. | % 17
  fis'4.-- cis'8-. fis'4-- gis'4-- | % 18
  e'4.-- b8-. e'4.-- fis'8-. | % 19
  a'4.-- e'8-. a'4-- a'4-- \breathe | % 20
  e'4.--\< b8-. e'4.-- fis'8-. | % 21
  e'4.-- b8-. e'4-- fis'4-- | % 22
  b4.-- fis'8-. b4.-- cis'8-. | % 23
  cis'4.--\! gis'8-. cis'4-- d'4-- \breathe | % 24
  \break
  \mark \default fis'4.--\f cis'8-. fis'4.-- gis'8-. | % 25
  cis'4.-- e'8-. cis'4-- d'4-- | % 26
  e'4.-- b8-. e'4.-- fis'8-. | % 27
  d'4.-- a'8-. d'4-- e'4-- \breathe | % 28
  b4.--\> fis'8-. b4.-- cis'8-. | % 29
  e'4.-- b8-. e'4-- fis'4-- | % 30
  eis'4.--^\markup { \italic "rit." } gis'8-. eis'4.-- fis'8-. | % 31
  fis'4.--\!\mp cis'8-. fis'4-- gis'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Rock" 4 = 126 \mark \default d'8->\mf d'8-. d'8-. d'8-. d'8-> d'8-. a'8-. e'8-. | % 1
  d'8-> d'8-. d'8-. d'8-. d'8-> a'8-. d'8-. e'8-. | % 2
  cis'8-> cis'8-. cis'8-. cis'8-. cis'8-> cis'8-. e'8-. d'8-. | % 3
  d'8-> d'8-. d'8-. d'8-. d'8-> a'8-. d'8-. e'8-. \breathe | % 4
  d'8-> d'8-. d'8-. d'8-. d'8-> d'8-. a'8-. e'8-. | % 5
  d'8-> d'8-. d'8-. d'8-. d'8-> a'8-. d'8-. e'8-. | % 6
  cis'8-> cis'8-. cis'8-. cis'8-. cis'8-> cis'8-. e'8-. d'8-. | % 7
  d'8-> d'8-. d'8-. d'8-. d'8-> a'8-. d'8-. e'8-. \breathe | % 8
  \break
  \key b \minor \mark \default b8->\mp b8-. b8-. b8-. b8-> b8-. fis'8-. cis'8-. | % 9
  b8-> b8-. b8-. b8-. b8-> fis'8-. b8-. cis'8-. | % 10
  a'8-> a'8-. a'8-. a'8-. a'8-> a'8-. e'8-. a'8-. | % 11
  a'8-> a'8-. a'8-. a'8-. a'8-> e'8-. a'8-. a'8-. \breathe | % 12
  fis'8->\< fis'8-. fis'8-. fis'8-. fis'8-> fis'8-. a'8-. g'8-. | % 13
  e'8-> e'8-. e'8-. e'8-. e'8-> b8-. e'8-. fis'8-. | % 14
  e'8-> e'8-. e'8-. e'8-. e'8-> e'8-. b8-. fis'8-. | % 15
  b8->\! b8-. b8-. b8-. b8-> fis'8-. b8-. cis'8-. \breathe | % 16
  \break
  \key d \major \mark \default d'8->\f d'8-. d'8-. d'8-. d'8-> d'8-. a'8-. e'8-. | % 17
  d'8-> d'8-. d'8-. d'8-. d'8-> a'8-. d'8-. e'8-. | % 18
  cis'8-> cis'8-. cis'8-. cis'8-. cis'8-> cis'8-. e'8-. d'8-. | % 19
  d'8-> d'8-. d'8-. d'8-. d'8-> a'8-. d'8-. e'8-. \breathe | % 20
  b8->\< b8-. b8-. b8-. b8-> b8-. fis'8-. cis'8-. | % 21
  g'8-> g'8-. g'8-. g'8-. g'8-> d'8-. g'8-. a'8-. | % 22
  e'8-> e'8-. e'8-. e'8-. e'8-> e'8-. b8-. fis'8-. | % 23
  a'8->\! a'8-. a'8-. a'8-. a'8-> e'8-. a'8-. a'8-. \breathe | % 24
  \break
  \mark \default a'8->\ff a'8-. a'8-. a'8-. a'8-> a'8-. e'8-. a'8-. | % 25
  a'8-> a'8-. a'8-. a'8-. a'8-> e'8-. a'8-. a'8-. | % 26
  d'8-> d'8-. d'8-. d'8-. d'8-> d'8-. a'8-. e'8-. | % 27
  d'8-> d'8-. d'8-. d'8-. d'8-> a'8-. d'8-. e'8-. \breathe | % 28
  g'8->\> g'8-. g'8-. g'8-. g'8-> g'8-. d'8-. a'8-. | % 29
  e'8-> e'8-. e'8-. e'8-. e'8-> b8-. e'8-. fis'8-. | % 30
  cis'8->^\markup { \italic "rit." } cis'8-. cis'8-. cis'8-. cis'8-> cis'8-. e'8-. d'8-. | % 31
  d'8->\!\mp d'8-. d'8-. d'8-. d'8-> a'8-. d'8-. e'8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Moderato" 4 = 66 \mark \default b1--\p | % 1
  e'1-- | % 2
  cis'1-- \breathe | % 3
  d'1-- | % 4
  g'1-- | % 5
  e'1-- \breathe | % 6
  fis'1-- | % 7
  fis'1-- | % 8
  \break
  \mark \default b4-.\mp r4 fis'4-. r4 | % 9
  e'4-. r4 b4-. r4 | % 10
  a'4-. r4 e'4-. r4 | % 11
  d'4-. r4 a'4-. r4 | % 12
  g'4-.\< r4 d'4-. r4 | % 13
  e'4-. r4 b4-. r4 | % 14
  fis'4-. r4 cis'4-. r4 | % 15
  fis'4-.\! r4 cis'4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default b4--\mf d'4-- fis'4-- cis'4-- | % 17
  e'4-- b4-- b4-- fis'4-- | % 18
  a'4-- cis'4-- e'4-- a'4-- \breathe | % 19
  d'4-- a'4-- a'4-- e'4-- | % 20
  g'4--\< b4-- d'4-- a'4-- | % 21
  e'4-- b4-- b4-- fis'4-- \breathe | % 22
  fis'4-- ais'4-- cis'4-- g'4-- | % 23
  fis'4--\! cis'4-- cis'4-- g'4-- | % 24
  \break
  \mark \default b2--\f \breathe fis'2-- | % 25
  e'2-- b2-- | % 26
  a'2-- e'2-- \breathe | % 27
  d'2-- a'2-- | % 28
  g'2--\> d'2-- | % 29
  e'2-- \breathe b2-- | % 30
  fis'2--^\markup { \italic "rit." } cis'2-- | % 31
  b2--\!\mp fis'2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \major \tempo "Moderato" 4 = 84 \mark \default e'1--\mp | % 1
  cis'1-- | % 2
  a'1-- \breathe | % 3
  b1-- | % 4
  e'1-- | % 5
  cis'1-- \breathe | % 6
  cis'1-- | % 7
  b1-- | % 8
  \break
  \mark \default e'4-. r4 b4-. r4 | % 9
  cis'4-. r4 gis'4-. r4 | % 10
  a'4-. r4 e'4-. r4 | % 11
  b4-. r4 fis'4-. r4 | % 12
  e'4-.\< r4 b4-. r4 | % 13
  cis'4-. r4 gis'4-. r4 | % 14
  cis'4-. r4 e'4-. r4 | % 15
  b4-.\! r4 fis'4-. r4 | % 16
  \break
  \mark \default e'4--\mf gis'4-- b4-- fis'4-- | % 17
  cis'4-- gis'4-- gis'4-- dis'4-- | % 18
  a'4-- cis'4-- e'4-- a'4-- \breathe | % 19
  b4-- fis'4-- fis'4-- cis'4-- | % 20
  e'4--\< gis'4-- b4-- fis'4-- | % 21
  cis'4-- gis'4-- gis'4-- dis'4-- \breathe | % 22
  cis'4-- cis'4-- e'4-- dis'4-- | % 23
  b4--\! fis'4-- fis'4-- cis'4-- | % 24
  \break
  \mark \default e'2--\f b2-- \breathe | % 25
  cis'2-- gis'2-- | % 26
  a'2-- e'2-- | % 27
  b2-- fis'2-- \breathe | % 28
  e'2--\> b2-- | % 29
  a'2-- e'2-- | % 30
  b2--^\markup { \italic "rit." } fis'2-- \breathe | % 31
  e'2--\!\mp b2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \major \tempo "Allegro moderato" 4 = 112 \mark \default b2--\mf fis'2-- | % 1
  b2-- fis'2-- | % 2
  e'2-- b2-- | % 3
  cis'2-- gis'2-- \breathe | % 4
  fis'2-- cis'2-- | % 5
  b2-- fis'2-- | % 6
  fis'2-- cis'2-- | % 7
  b2-- fis'2-- \breathe | % 8
  \break
  \key fis \major \mark \default fis'4-.\mp r4 cis'4-. r4 | % 9
  cis'4-. r4 eis'4-. r4 | % 10
  b4-. r4 fis'4-. r4 | % 11
  b4-. r4 fis'4-. r4 | % 12
  fis'4-.\< r4 cis'4-. r4 | % 13
  b4-. r4 fis'4-. r4 | % 14
  b4-. r4 fis'4-. r4 | % 15
  fis'4-.\! r4 cis'4-. r4 | % 16
  \break
  \key b \major \tempo "Più mosso" 4 = 120 \mark \default b2--\mf fis'2-- | % 17
  b2-- fis'2-- | % 18
  fis'2-- cis'2-- | % 19
  fis'2-- cis'2-- \breathe | % 20
  b2--\< fis'2-- | % 21
  e'2-- b2-- | % 22
  cis'2-- gis'2-- | % 23
  fis'2--\! cis'2-- \breathe | % 24
  \break
  \mark \default e'4--\f gis'4-- b4-- fis'4-- | % 25
  e'4-- gis'4-- gis'4-- fis'4-- | % 26
  fis'4-- ais'4-- cis'4-- gis'4-- | % 27
  b4-- fis'4-- fis'4-- cis'4-- \breathe | % 28
  e'4--\> gis'4-- b4-- fis'4-- | % 29
  cis'4-- gis'4-- gis'4-- dis'4-- | % 30
  fis'4--^\markup { \italic "rit." } ais'4-- cis'4-- gis'4-- | % 31
  b4--\!\mp fis'4-- fis'4-- cis'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \minor \tempo "Moderato" 2 = 48 \mark \default d'2\f d'2 | % 1
  bes'4 bes'4 bes'4 bes'4 | % 2
  a'2 a'2 \breathe | % 3
  a'4 a'4 a'4 a'4 | % 4
  d'2 d'4 d'4 | % 5
  bes'4 bes'4 bes'4 bes'4 \breathe | % 6
  cis'2 cis'2 | % 7
  d'1 | % 8
  \break
  \key a \minor \mark \default a'2--\mp e'2-- \breathe | % 9
  c'2-- g'2-- | % 10
  g'2-- d'2-- | % 11
  g'2-- d'2-- \breathe | % 12
  a'2--\< e'2-- | % 13
  g'2-- d'2-- | % 14
  c'2-- g'2-- \breathe | % 15
  a'2--\! e'2-- | % 16
  \break
  \key d \minor \mark \default d'4--\f f'4-- a'4-- e'4-- | % 17
  bes'4-- f'4-- f'4-- bes'4-- \breathe | % 18
  d'4-- f'4-- a'4-- e'4-- | % 19
  d'4-- a'4-- a'4-- e'4-- | % 20
  f'4--\< a'4-- c'4-- g'4-- \breathe | % 21
  f'4-- c'4-- c'4-- g'4-- | % 22
  g'4-- bes'4-- d'4-- a'4-- | % 23
  a'4--\! e'4-- e'4-- bes'4-- \breathe | % 24
  \break
  \mark \default d'4-.\ff r4 a'4-. r4 | % 25
  bes'4-. r4 f'4-. r4 | % 26
  c'4-. r4 g'4-. r4 | % 27
  f'4-. r4 c'4-. r4 | % 28
  bes'4-.\> r4 f'4-. r4 | % 29
  c'4-. r4 g'4-. r4 | % 30
  cis'4-.^\markup { \italic "rit." } r4 e'4-. r4 | % 31
  d'4-.\!\mp r4 a'4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Andante" 4 = 64 \mark \default e'1--\p | % 1
  c'1-- \breathe | % 2
  d'1-- | % 3
  d'1-- \breathe | % 4
  e'1-- | % 5
  c'1-- \breathe | % 6
  dis'1-- | % 7
  e'1-- \breathe | % 8
  \break
  \key a \minor \mark \default a'4-.\mp r4 e'4-. r4 | % 9
  f'4-. r4 c'4-. r4 | % 10
  g'4-. r4 d'4-. r4 | % 11
  c'4-. r4 g'4-. r4 | % 12
  d'4-.\< r4 a'4-. r4 | % 13
  gis'4-. r4 b4-. r4 | % 14
  a'4-. r4 e'4-. r4 | % 15
  a'4-.\! r4 e'4-. r4 | % 16
  \break
  \key e \minor \tempo "Più mosso" 4 = 69 \mark \default e'4--\f g'4-- b4-- fis'4-- | % 17
  c'4-- g'4-- g'4-- d'4-- | % 18
  e'4-- g'4-- b4-- fis'4-- \breathe | % 19
  e'4-- b4-- b4-- fis'4-- | % 20
  a'4--\< c'4-- e'4-- a'4-- | % 21
  a'4-- e'4-- e'4-- a'4-- \breathe | % 22
  a'4-- c'4-- e'4-- a'4-- | % 23
  b4--\! fis'4-- fis'4-- c'4-- | % 24
  \break
  \mark \default b2.\mf \breathe b4 | % 25
  b2 b2 | % 26
  e'2. e'4 \breathe | % 27
  c'2 c'2 | % 28
  a'2.\> a'4 | % 29
  a'2. \breathe a'4 | % 30
  b2.^\markup { \italic "rit." } b4 | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 74 \mark \default c'1--\p | % 1
  a'1-- | % 2
  f'1-- \breathe | % 3
  g'1-- | % 4
  e'1-- | % 5
  a'1-- \breathe | % 6
  f'1-- | % 7
  g'1-- | % 8
  \break
  \mark \default c'4-.\mp r4 g'4-. r4 | % 9
  a'4-. r4 e'4-. r4 | % 10
  a'4-. r4 c'4-. r4 | % 11
  g'4-. r4 d'4-. r4 | % 12
  c'4-.\< r4 g'4-. r4 | % 13
  a'4-. r4 e'4-. r4 | % 14
  f'4-. r4 c'4-. r4 | % 15
  g'4-.\! r4 d'4-. r4 | % 16
  \break
  \mark \default c'4--\mf e'4-- g'4-- d'4-- | % 17
  a'4-- e'4-- e'4-- a'4-- | % 18
  a'4-- a'4-- c'4-- a'4-- \breathe | % 19
  g'4-- d'4-- d'4-- a'4-- | % 20
  c'4--\< e'4-- g'4-- d'4-- | % 21
  a'4-- e'4-- e'4-- a'4-- \breathe | % 22
  f'4-- a'4-- c'4-- g'4-- | % 23
  g'4--\! d'4-- d'4-- a'4-- | % 24
  \break
  \mark \default c'2--\f \breathe g'2-- | % 25
  a'2-- e'2-- | % 26
  f'2-- c'2-- \breathe | % 27
  g'2-- d'2-- | % 28
  c'2--\> g'2-- | % 29
  a'2-- \breathe e'2-- | % 30
  g'2--^\markup { \italic "rit." } d'2-- | % 31
  c'2--\!\mp g'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Straight eighths" 4 = 120 \mark \default a'8->\mf a'8-. a''8-. a'8-. a'8-> a'8-. e'8-. b'8-. | % 1
  c''8-> c''8-. c''8-. c'''8-. c''8-> g'8-. c''8-. d''8-. | % 2
  g'8-> g'8-. g''8-. g'8-. g'8-> g'8-. d''8-. a'8-. | % 3
  c''8-> c''8-. c''8-. c'''8-. c''8-> g'8-. c''8-. d''8-. | % 4
  e''8-> e''8-. e''8-. e''8-. e''8-> e''8-. b'8-. f''8-. \breathe | % 5
  a''8-> a''8-. a''8-. a''8-. a''8-> e''8-. a''8-. b''8-. | % 6
  e''8-> e''8-. e''8-. e''8-. e''8-> e''8-. b'8-. f''8-. | % 7
  a'8-> a'8-. a'8-. a''8-. a'8-> e'8-. a'8-. b'8-. | % 8
  \break
  \key f \major \mark \default c''8->\mp c''8-. c'''8-. c''8-. c''8-> c''8-. g'8-. d''8-. | % 9
  f''8-> f''8-. f''8-. f''8-. f''8-> c''8-. f''8-. g''8-. \breathe | % 10
  bes''8-> bes''8-. bes''8-. bes''8-. bes''8-> bes''8-. f''8-. c'''8-. | % 11
  bes''8-> bes''8-. bes''8-. bes''8-. bes''8-> f''8-. bes''8-. c'''8-. | % 12
  f''8->\< f''8-. f''8-. f''8-. f''8-> f''8-. c''8-. g''8-. | % 13
  d''8-> d''8-. d''8-. d''8-. d''8-> a'8-. d''8-. e''8-. | % 14
  bes'8-> bes'8-. bes''8-. bes'8-. bes'8-> bes'8-. f'8-. c''8-. \breathe | % 15
  f'8->\! f'8-. f'8-. f''8-. f'8-> c''8-. f'8-. g'8-. | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 129 \mark \default a''8->\f a''8-. a''8-. a''8-. a''8-> a''8-. e''8-. b''8-. | % 17
  c'''8-> c'''8-. c'''8-. c'''8-. c'''8-> g''8-. c'''8-. c'''8-. | % 18
  g''8-> g''8-. g''8-. g''8-. g''8-> g''8-. d''8-. a''8-. | % 19
  c'''8-> c'''8-. c'''8-. c'''8-. c'''8-> g''8-. c'''8-. c'''8-. \breathe | % 20
  d''8->\< d''8-. d''8-. d''8-. d''8-> d''8-. a'8-. e''8-. | % 21
  a'8-> a'8-. a'8-. a''8-. a'8-> e'8-. a'8-. b'8-. | % 22
  d''8-> d''8-. d''8-. d''8-. d''8-> d''8-. a'8-. e''8-. | % 23
  e''8->\! e''8-. e''8-. e''8-. e''8-> b'8-. e''8-. f''8-. | % 24
  \break
  \mark \default d''8->\ff d''8-. d''8-. d''8-. d''8-> d''8-. a'8-. e''8-. \breathe | % 25
  d''8-> d''8-. d''8-. d''8-. d''8-> a'8-. d''8-. e''8-. | % 26
  e'8-> e'8-. e''8-. e'8-. e'8-> e'8-. b'8-. f'8-. | % 27
  a'8-> a'8-. a'8-. a''8-. a'8-> e'8-. a'8-. b'8-. | % 28
  f'8->\> f'8-. f''8-. f'8-. f'8-> f'8-. c''8-. g'8-. | % 29
  d''8-> d''8-. d''8-. d''8-. d''8-> a'8-. d''8-. e''8-. \breathe | % 30
  e''8->^\markup { \italic "rit." } e''8-. e''8-. e''8-. e''8-> e''8-. b'8-. f''8-. | % 31
  a'8->\!\mp a'8-. a'8-. a''8-. a'8-> e'8-. a'8-. b'8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \major \tempo "Moderato" 4 = 82 \mark \default b'1--\mp | % 1
  fis'1-- | % 2
  e'1-- | % 3
  fis'1-- \breathe | % 4
  b'1-- | % 5
  fis'1-- | % 6
  e'1-- | % 7
  fis'1-- \breathe | % 8
  \break
  \mark \default b'4-. r4 fis'4-. r4 | % 9
  fis'4-. r4 cis''4-. r4 | % 10
  e'4-. r4 b'4-. r4 | % 11
  fis'4-. r4 cis''4-. r4 | % 12
  b'4-.\< r4 fis'4-. r4 | % 13
  fis'4-. r4 cis''4-. r4 | % 14
  e'4-. r4 b'4-. r4 | % 15
  fis'4-.\! r4 cis''4-. r4 | % 16
  \break
  \mark \default b'4--\mf dis''4-- fis'4-- cis''4-- | % 17
  fis'4-- cis''4-- cis''4-- gis'4-- | % 18
  e'4-- gis'4-- b'4-- fis'4-- | % 19
  fis'4-- cis''4-- cis''4-- gis'4-- \breathe | % 20
  b'4--\< dis''4-- fis'4-- cis''4-- | % 21
  fis'4-- cis''4-- cis''4-- gis'4-- | % 22
  e'4-- gis'4-- b'4-- fis'4-- | % 23
  fis'4--\! cis''4-- cis''4-- gis'4-- \breathe | % 24
  \break
  \mark \default b'2--\f fis'2-- | % 25
  fis'2-- cis''2-- | % 26
  e'2-- b'2-- | % 27
  fis'2-- \breathe cis''2-- | % 28
  b'2--\> fis'2-- | % 29
  e''2-- b'2-- | % 30
  fis'2--^\markup { \italic "rit." } cis''2-- \breathe | % 31
  b'2--\!\mp fis'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key fis \major \tempo "Alla marcia" 4 = 106 \mark \default fis'8-.\mf r8 cis''8-. r8 | % 1
  b'8-. r8 fis'8-. r8 | % 2
  gis'8-. r8 dis''8-. r8 | % 3
  cis''8-. r8 gis'8-. r8 | % 4
  fis'8-. r8 cis''8-. r8 | % 5
  gis'8-. r8 dis''8-. r8 | % 6
  cis''8-. r8 gis'8-. r8 | % 7
  fis''8-. r8 cis''8-. r8 | % 8
  \break
  \key b \major \mark \default b'8-.\f r8 fis'8-. r8 | % 9
  cis''8-. r8 gis'8-. r8 | % 10
  fis''8-. r8 cis''8-. r8 | % 11
  b''8-. r8 fis''8-. r8 | % 12
  gis''8-.\< r8 dis''8-. r8 | % 13
  e''8-. r8 b'8-. r8 | % 14
  b'8-. r8 fis'8-. r8 | % 15
  b'8-.\! r8 fis'8-. r8 | % 16
  \break
  \key fis \major \tempo "Più mosso" 4 = 114 \mark \default fis''8-. r8 cis''8-. r8 | % 17
  b''8-. r8 fis''8-. r8 | % 18
  fis''8-. r8 cis''8-. r8 | % 19
  dis''8-. r8 ais'8-. r8 | % 20
  b'8-.\< r8 fis'8-. r8 | % 21
  ais'8-. r8 eis'8-. r8 | % 22
  b'8-. r8 fis'8-. r8 | % 23
  cis''8-.\! r8 gis'8-. r8 | % 24
  \break
  \mark \default cis''8-.\ff r8 gis'8-. r8 | % 25
  fis''8-. r8 cis''8-. r8 | % 26
  dis''8-. r8 ais'8-. r8 | % 27
  b'8-. r8 fis'8-. r8 | % 28
  gis'8-.\> r8 dis''8-. r8 | % 29
  gis'8-. r8 dis''8-. r8 | % 30
  cis''8-.^\markup { \italic "rit." } r8 gis'8-. r8 | % 31
  fis''8-.\!\mp r8 cis''8-. r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Vivace" 4 = 108 \mark \default d''2--\mf a'2-- | % 1
  fis'2-- cis''2-- | % 2
  e'2-- b'2-- | % 3
  g'2-- d''2-- | % 4
  d''2-- \breathe a'2-- | % 5
  a'2-- e'2-- | % 6
  a'2-- e'2-- | % 7
  d''2-- a'2-- | % 8
  \break
  \key b \minor \mark \default fis'4-.\mp r4 cis''4-. r4 | % 9
  b'4-. r4 fis'4-. r4 | % 10
  e''4-. r4 b'4-. r4 | % 11
  fis''4-. r4 cis''4-. r4 | % 12
  b'4-.\< r4 fis'4-. r4 | % 13
  e''4-. r4 b'4-. r4 | % 14
  b'4-. r4 fis'4-. r4 | % 15
  b'4-.\! r4 fis'4-. r4 | % 16
  \break
  \key d \major \mark \default d''2--\mf a'2-- | % 17
  a'2-- e'2-- | % 18
  a'2-- e'2-- | % 19
  a'2-- e'2-- | % 20
  b'2--\< \breathe fis'2-- | % 21
  b'2-- fis'2-- | % 22
  e''2-- b'2-- | % 23
  a''2--\! e''2-- | % 24
  \break
  \mark \default d''4--\f fis''4-- a'4-- e''4-- \breathe | % 25
  d''4-- a'4-- a'4-- e''4-- | % 26
  g'4-- b'4-- d''4-- a'4-- | % 27
  e''4-- b'4-- b'4-- fis''4-- | % 28
  g''4--\> b''4-- d''4-- a''4-- | % 29
  e''4-- b'4-- b'4-- fis''4-- \breathe | % 30
  a'4--^\markup { \italic "rit." } cis''4-- e'4-- b'4-- | % 31
  d''4--\!\mp a'4-- a'4-- e''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \major \tempo "Adagio" 4 = 64 \mark \default g'2.--\p | % 1
  e'2.-- | % 2
  c'2.-- | % 3
  d'2.-- \breathe | % 4
  g'2.-- | % 5
  e'2.-- | % 6
  c'2.-- | % 7
  d'2.-- \breathe | % 8
  \break
  \mark \default g''4--\mp b''4-- d''4-- | % 9
  e''4-- b'4-- b'4-- | % 10
  c'''4-- e''4-- g''4-- | % 11
  d''4-- a'4-- a'4-- \breathe | % 12
  g''4--\< b''4-- d''4-- | % 13
  e''4-- b'4-- b'4-- | % 14
  c''4-- e''4-- g'4-- | % 15
  d''4--\! a'4-- a'4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default g''4--\mf b''4-- d''4-- | % 17
  e''4-- b'4-- b'4-- | % 18
  c'''4-- e''4-- g''4-- | % 19
  d''4-- a'4-- a'4-- \breathe | % 20
  g''4--\< b''4-- d''4-- | % 21
  e''4-- b'4-- b'4-- | % 22
  c''4-- e''4-- g'4-- | % 23
  d''4--\! a'4-- a'4-- \breathe | % 24
  \break
  \mark \default g''4--\f b''4-- d''4-- | % 25
  e''4-- b'4-- b'4-- | % 26
  c''4-- e''4-- g'4-- | % 27
  d''4-- a'4-- a'4-- \breathe | % 28
  g'4--\> b'4-- d''4-- | % 29
  e'4-- b'4-- b'4-- | % 30
  d''4--^\markup { \italic "rit." } fis''4-- a'4-- | % 31
  g'4--\!\mp d''4-- d''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Allegro" 4 = 80 \mark \default gis'1--\mp | % 1
  cis''1-- | % 2
  fis''1-- \breathe | % 3
  dis''1-- | % 4
  gis'1-- | % 5
  cis''1-- \breathe | % 6
  fis''1-- | % 7
  dis''1-- | % 8
  \break
  \mark \default gis'4-. r4 dis''4-. r4 | % 9
  cis''4-. r4 gis'4-. r4 | % 10
  fis''4-. r4 cis''4-. r4 | % 11
  dis''4-. r4 ais'4-. r4 | % 12
  gis'4-.\< r4 dis''4-. r4 | % 13
  cis''4-. r4 gis'4-. r4 | % 14
  fis''4-. r4 cis''4-. r4 | % 15
  dis''4-.\! r4 ais'4-. r4 | % 16
  \break
  \mark \default gis'4--\mf b'4-- dis''4-- ais'4-- | % 17
  cis''4-- gis'4-- gis'4-- dis''4-- | % 18
  fis''4-- ais''4-- cis''4-- gis''4-- \breathe | % 19
  dis''4-- ais'4-- ais'4-- e''4-- | % 20
  gis'4--\< b'4-- dis''4-- ais'4-- | % 21
  cis''4-- gis'4-- gis'4-- dis''4-- \breathe | % 22
  fis''4-- ais''4-- cis''4-- gis''4-- | % 23
  dis''4--\! ais'4-- ais'4-- e''4-- | % 24
  \break
  \mark \default gis'2--\f dis''2-- \breathe | % 25
  cis''2-- gis'2-- | % 26
  fis''2-- cis''2-- | % 27
  dis''2-- ais'2-- \breathe | % 28
  gis'2--\> dis''2-- | % 29
  cis''2-- gis'2-- | % 30
  dis''2--^\markup { \italic "rit." } ais'2-- \breathe | % 31
  gis''2--\!\mp dis''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Tempo di valse" 4 = 108 \mark \default f''4--\mp r2 | % 1
  f''4-- r2 | % 2
  g''4-- r2 | % 3
  g'4-- r2 | % 4
  f'4-- r2 | % 5
  d''4-- r2 | % 6
  c''4-- r2 | % 7
  c''4-- r2 | % 8
  \break
  \key c \major \mark \default c''4--\mf r2 | % 9
  b'4-- r2 | % 10
  d''4-- r2 | % 11
  c''4-- r2 | % 12
  c''4--\< r2 | % 13
  c''4-- r2 | % 14
  c''4-- r2 | % 15
  g'4--\! r2 | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 116 \mark \default f'4--\f r2 | % 17
  d'4-- r2 | % 18
  c''4-- r2 | % 19
  c'4-- r2 | % 20
  c'4--\< r2 | % 21
  c'4-- r2 | % 22
  g'4-- r2 | % 23
  g'4--\! r2 | % 24
  \break
  \mark \default c''2\mf c''4 | % 25
  a'4 a'2 | % 26
  d''2 d''4 | % 27
  bes'4 bes'2 | % 28
  bes'2\> bes'4 | % 29
  g'2 g'4 \breathe | % 30
  c''2^\markup { \italic "rit." } c''4 | % 31
  f''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. The last section moves up a step: read the new key signature before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Driving rock" 4 = 120 \mark \default cis'''8->\mf cis'''8-. cis'''8-. cis'''8-. cis'''8-> cis'''8-. gis''8-. cis'''8-. | % 1
  gis''8-> gis''8-. gis''8-. gis''8-. gis''8-> dis''8-. gis''8-. ais''8-. | % 2
  gis''8-> gis''8-. gis''8-. gis''8-. gis''8-> gis''8-. dis''8-. ais''8-. | % 3
  gis''8-> gis''8-. gis''8-. gis''8-. gis''8-> dis''8-. gis''8-. ais''8-. | % 4
  cis'''8-> cis'''8-. cis'''8-. cis'''8-. cis'''8-> cis'''8-. gis''8-. cis'''8-. \breathe | % 5
  gis''8-> gis''8-. gis''8-. gis''8-. gis''8-> dis''8-. gis''8-. ais''8-. | % 6
  gis''8-> gis''8-. gis''8-. gis''8-. gis''8-> gis''8-. dis''8-. ais''8-. | % 7
  cis''8-> cis''8-. cis''8-. cis'''8-. cis''8-> gis'8-. cis''8-. dis''8-. | % 8
  \break
  \mark \default gis'8->\mp gis'8-. gis''8-. gis'8-. gis'8-> gis'8-. dis''8-. ais'8-. | % 9
  cis''8-> cis''8-. cis''8-. cis'''8-. cis''8-> gis'8-. cis''8-. dis''8-. \breathe | % 10
  dis''8-> dis''8-. dis''8-. dis''8-. dis''8-> dis''8-. ais'8-. eis''8-. | % 11
  gis''8-> gis''8-. gis''8-. gis''8-. gis''8-> dis''8-. gis''8-. ais''8-. | % 12
  cis''8->\< cis''8-. cis'''8-. cis''8-. cis''8-> cis''8-. gis'8-. dis''8-. | % 13
  fis''8-> fis''8-. fis''8-. fis''8-. fis''8-> cis''8-. fis''8-. gis''8-. | % 14
  dis''8-> dis''8-. dis''8-. dis''8-. dis''8-> dis''8-. ais'8-. eis''8-. \breathe | % 15
  gis''8->\! gis''8-. gis''8-. gis''8-. gis''8-> dis''8-. gis''8-. ais''8-. | % 16
  \break
  \mark \default cis''8->\f cis''8-. cis'''8-. cis''8-. cis''8-> cis''8-. gis'8-. dis''8-. | % 17
  gis'8-> gis'8-. gis'8-. gis''8-. gis'8-> dis''8-. gis'8-. ais'8-. | % 18
  gis'8-> gis'8-. gis''8-. gis'8-. gis'8-> gis'8-. dis''8-. ais'8-. | % 19
  gis'8-> gis'8-. gis'8-. gis''8-. gis'8-> dis''8-. gis'8-. ais'8-. \breathe | % 20
  cis''8->\< cis''8-. cis'''8-. cis''8-. cis''8-> cis''8-. gis'8-. dis''8-. | % 21
  ais'8-> ais'8-. ais'8-. ais''8-. ais'8-> eis'8-. ais'8-. bis'8-. | % 22
  dis''8-> dis''8-. dis''8-. dis''8-. dis''8-> dis''8-. ais'8-. eis''8-. | % 23
  gis''8->\! gis''8-. gis''8-. gis''8-. gis''8-> dis''8-. gis''8-. ais''8-. | % 24
  \break
  \key ees \major \mark \default aes'8->\ff aes'8-. aes''8-. aes'8-. aes'8-> aes'8-. ees''8-. bes'8-. \breathe | % 25
  f'8-> f'8-. f'8-. f''8-. f'8-> c''8-. f'8-. g'8-. | % 26
  bes'8-> bes'8-. bes''8-. bes'8-. bes'8-> bes'8-. f'8-. c''8-. | % 27
  bes'8-> bes'8-. bes'8-. bes''8-. bes'8-> f'8-. bes'8-. c''8-. | % 28
  c''8->\> c''8-. c'''8-. c''8-. c''8-> c''8-. g'8-. d''8-. | % 29
  f''8-> f''8-. f''8-. f''8-. f''8-> c''8-. f''8-. g''8-. \breathe | % 30
  bes''8->^\markup { \italic "rit." } bes''8-. bes''8-. bes''8-. bes''8-> bes''8-. f''8-. c'''8-. | % 31
  ees''8->\!\mp ees''8-. ees''8-. ees''8-. ees''8-> bes'8-. ees''8-. f''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \major \tempo "Adagio" 4 = 50 \mark \default d''2.--\pp | % 1
  a'2.-- | % 2
  a'2.-- \breathe | % 3
  a'2.-- | % 4
  d''2.-- | % 5
  a'2.-- \breathe | % 6
  a'2.-- | % 7
  d''2.-- | % 8
  \break
  \key b \minor \mark \default fis'4--\p r2 | % 9
  fis'4-- r2 | % 10
  e''4-- r2 | % 11
  cis''4-- r2 | % 12
  b'4--\< r2 | % 13
  d''4-- r2 | % 14
  e'4-- r2 | % 15
  fis'4--\! r2 | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 54 \mark \default d''4-.\mp r4 a'4-. | % 17
  a'4-. r4 e'4-. | % 18
  a'4-. r4 e'4-. | % 19
  a'4-. r4 e'4-. | % 20
  d''4-.\< r4 a'4-. | % 21
  b'4-. r4 fis'4-. | % 22
  e''4-. r4 b'4-. | % 23
  a''4-.\! r4 e''4-. | % 24
  \break
  \mark \default a''2.--\p | % 25
  b''2.-- | % 26
  fis''2.-- \breathe | % 27
  a'2.-- | % 28
  b'2.--\> | % 29
  e'2.-- \breathe | % 30
  a'2.--^\markup { \italic "rit." } | % 31
  d''2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \major \tempo "Moderato" 4 = 66 \mark \default g'2.--\p | % 1
  e'2.-- | % 2
  c'2.-- | % 3
  d'2.-- \breathe | % 4
  g'2.-- | % 5
  e'2.-- | % 6
  c'2.-- | % 7
  d'2.-- \breathe | % 8
  \break
  \mark \default g'4--\mp b'4-- d''4-- | % 9
  e''4-- b'4-- b'4-- | % 10
  c''4-- e''4-- g'4-- | % 11
  d''4-- a'4-- a'4-- \breathe | % 12
  g'4--\< b'4-- d''4-- | % 13
  e''4-- b'4-- b'4-- | % 14
  c'''4-- e''4-- g''4-- | % 15
  d''4--\! a'4-- a'4-- \breathe | % 16
  \break
  \mark \default g'4--\mf b'4-- d''4-- | % 17
  e''4-- b'4-- b'4-- | % 18
  c''4-- e''4-- g'4-- | % 19
  d''4-- a'4-- a'4-- \breathe | % 20
  g'4--\< b'4-- d''4-- | % 21
  e''4-- b'4-- b'4-- | % 22
  c'''4-- e''4-- g''4-- | % 23
  d''4--\! a'4-- a'4-- \breathe | % 24
  \break
  \mark \default g''4--\f b''4-- d''4-- | % 25
  e''4-- b'4-- b'4-- | % 26
  c'''4-- e''4-- g''4-- | % 27
  d''4-- a'4-- a'4-- \breathe | % 28
  g'4--\> b'4-- d''4-- | % 29
  e''4-- b'4-- b'4-- | % 30
  d''4--^\markup { \italic "rit." } fis''4-- a'4-- | % 31
  g''4--\!\mp d''4-- d''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Allegretto" 4 = 116 \mark \default c''2--\mf g'2-- | % 1
  f''2-- c''2-- | % 2
  d''2-- a'2-- | % 3
  g'2-- d''2-- | % 4
  c''2-- \breathe g'2-- | % 5
  d''2-- a'2-- | % 6
  g''2-- d''2-- | % 7
  c''2-- g'2-- | % 8
  \break
  \key e \major \mark \default e''4-.\mp r4 b'4-. r4 | % 9
  fis'4-. r4 cis''4-. r4 | % 10
  b'4-. r4 fis'4-. r4 | % 11
  e''4-. r4 b'4-. r4 | % 12
  b''4-.\< r4 fis''4-. r4 | % 13
  cis''4-. r4 gis'4-. r4 | % 14
  a'4-. r4 e'4-. r4 | % 15
  e'4-.\! r4 b'4-. r4 | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 125 \mark \default c''2--\mf g'2-- | % 17
  d''2-- a'2-- | % 18
  g''2-- d''2-- | % 19
  a''2-- e''2-- | % 20
  g''2--\< d''2-- \breathe | % 21
  c'''2-- g''2-- | % 22
  d''2-- a'2-- | % 23
  g''2--\! d''2-- | % 24
  \break
  \mark \default g'4--\f b'4-- d''4-- a'4-- | % 25
  c''4-- g'4-- g'4-- d''4-- \breathe | % 26
  c''4-- e''4-- g'4-- d''4-- | % 27
  f''4-- c''4-- c''4-- g''4-- | % 28
  f''4--\> a''4-- c''4-- g''4-- | % 29
  d''4-- a'4-- a'4-- e''4-- | % 30
  g''4--^\markup { \italic "rit." } b''4-- d''4-- a''4-- \breathe | % 31
  c''4--\!\mp g'4-- g'4-- d''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ais \minor \tempo "Allegro" 4 = 84 \mark \default ais''1--\mp | % 1
  fis''1-- | % 2
  dis''1-- | % 3
  eis'1-- \breathe | % 4
  ais'1-- | % 5
  fis''1-- | % 6
  dis''1-- | % 7
  eis'1-- \breathe | % 8
  \break
  \mark \default ais''4-. r4 eis''4-. r4 | % 9
  fis''4-. r4 cis''4-. r4 | % 10
  dis''4-. r4 ais'4-. r4 | % 11
  eis'4-. r4 bis'4-. r4 | % 12
  ais'4-.\< r4 eis'4-. r4 | % 13
  fis''4-. r4 cis''4-. r4 | % 14
  dis''4-. r4 ais'4-. r4 | % 15
  eis'4-.\! r4 bis'4-. r4 | % 16
  \break
  \mark \default ais''4--\mf cis'''4-- eis''4-- bis''4-- | % 17
  fis''4-- cis''4-- cis''4-- gis''4-- | % 18
  dis''4-- fis''4-- ais'4-- eis''4-- | % 19
  eis'4-- bis'4-- bis'4-- fis'4-- \breathe | % 20
  ais'4--\< cis''4-- eis'4-- bis'4-- | % 21
  fis''4-- cis''4-- cis''4-- gis''4-- | % 22
  dis''4-- fis''4-- ais'4-- eis''4-- | % 23
  eis'4--\! bis'4-- bis'4-- fis'4-- \breathe | % 24
  \break
  \mark \default ais''2--\f eis''2-- | % 25
  fis''2-- cis''2-- | % 26
  dis''2-- ais'2-- | % 27
  eis'2-- \breathe bis'2-- | % 28
  ais'2--\> eis'2-- | % 29
  dis''2-- ais'2-- | % 30
  eis''2--^\markup { \italic "rit." } bis'2-- \breathe | % 31
  ais''2--\!\mp eis''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 100 \mark \default bes'4--\mf d''4-- f'4-- c''4-- | % 1
  bes'4-- f'4-- bes''4-- c''4-- | % 2
  c''4-- ees''4-- g'4-- d''4-- | % 3
  f''4-- c''4-- f''4-- g''4-- \breathe | % 4
  bes''4-- d''4-- f''4-- c'''4-- | % 5
  bes''4-- f''4-- bes''4-- c'''4-- | % 6
  f''4-- a''4-- c''4-- g''4-- | % 7
  bes'4-- f'4-- bes''4-- f'4-- \breathe | % 8
  \break
  \key ees \major \mark \default ees''4--\mp g''4-- bes'4-- f''4-- | % 9
  c''4-- g'4-- c'''4-- d''4-- | % 10
  f'4-- aes'4-- c''4-- g'4-- | % 11
  bes'4-- f'4-- bes''4-- c''4-- \breathe | % 12
  ees''4--\< g''4-- bes'4-- f''4-- | % 13
  bes'4-- f'4-- bes''4-- c''4-- | % 14
  ees''4-- g''4-- bes'4-- f''4-- | % 15
  ees''4--\! bes'4-- ees''4-- bes'4-- \breathe | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 108 \mark \default bes'4--\f d'4-- f'4-- c''4-- | % 17
  bes'4-- f'4-- bes'4-- c''4-- | % 18
  f'4-- a'4-- c'4-- g'4-- | % 19
  f'4-- c'4-- f'4-- g'4-- | % 20
  g'4--\< bes'4-- d'4-- a'4-- \breathe | % 21
  ees'4-- bes4-- ees'4-- f'4-- | % 22
  c''4-- ees'4-- g'4-- c''4-- | % 23
  f'4--\! c'4-- f'4-- c'4-- | % 24
  \break
  \mark \default bes'4--\mf d''4-- f'4-- c''4-- | % 25
  g'4-- d''4-- g''4-- a'4-- \breathe | % 26
  c''4-- ees''4-- g'4-- d''4-- | % 27
  f'4-- c''4-- f''4-- g'4-- | % 28
  g'4--\> bes'4-- d''4-- a'4-- | % 29
  c''4-- g'4-- c'''4-- d''4-- | % 30
  f''4--^\markup { \italic "rit." } a''4-- c''4-- g''4-- \breathe | % 31
  bes'4--\!\mp f'4-- bes''4-- f'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \minor \tempo "Waltz" 4 = 104 \mark \default g''4--\mp r2 | % 1
  d''4-- r2 | % 2
  ees''4-- r2 | % 3
  g'4-- r2 | % 4
  d''4-- r2 | % 5
  d''4-- r2 | % 6
  d''4-- r2 | % 7
  d''4-- r2 | % 8
  \break
  \key c \minor \mark \default c''4--\mf r2 | % 9
  bes'4-- r2 | % 10
  bes'4-- r2 | % 11
  f'4-- r2 | % 12
  ees''4--\< r2 | % 13
  c''4-- r2 | % 14
  c''4-- r2 | % 15
  g'4--\! r2 | % 16
  \break
  \key g \minor \mark \default d''4--\f r2 | % 17
  d''4-- r2 | % 18
  f''4-- r2 | % 19
  f''4-- r2 | % 20
  f''4--\< r2 | % 21
  a'4-- r2 | % 22
  ees''4-- r2 | % 23
  a'4--\! r2 | % 24
  \break
  \mark \default c''2\mf c''4 | % 25
  f''2. | % 26
  d''2 d''4 | % 27
  g''2. | % 28
  ees''2\> ees''4 | % 29
  f''2 \breathe f''4 | % 30
  d''2^\markup { \italic "rit." } d''4 | % 31
  g'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Andante" 4 = 66 \mark \default a'1--\p | % 1
  d''1-- | % 2
  b'1-- \breathe | % 3
  c''1-- | % 4
  f''1-- | % 5
  d''1-- \breathe | % 6
  e''1-- | % 7
  e''1-- | % 8
  \break
  \mark \default a'4-.\mp r4 e'4-. r4 | % 9
  d''4-. r4 a'4-. r4 | % 10
  g'4-. r4 d''4-. r4 | % 11
  c''4-. r4 g'4-. r4 | % 12
  f'4-.\< r4 c''4-. r4 | % 13
  d''4-. r4 a'4-. r4 | % 14
  e''4-. r4 b'4-. r4 | % 15
  e''4-.\! r4 b'4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default a'4--\mf c''4-- e'4-- b'4-- | % 17
  d''4-- a'4-- a'4-- e''4-- | % 18
  g'4-- b'4-- d''4-- a'4-- \breathe | % 19
  c''4-- g'4-- g'4-- d''4-- | % 20
  f'4--\< a'4-- c''4-- g'4-- | % 21
  d''4-- a'4-- a'4-- e''4-- \breathe | % 22
  e''4-- gis''4-- b'4-- f''4-- | % 23
  e''4--\! b'4-- b'4-- f''4-- | % 24
  \break
  \mark \default a'2--\f e'2-- \breathe | % 25
  d''2-- a'2-- | % 26
  g'2-- d''2-- | % 27
  c''2-- g'2-- \breathe | % 28
  f''2--\> c''2-- | % 29
  d''2-- a'2-- | % 30
  e''2--^\markup { \italic "rit." } b'2-- \breathe | % 31
  a'2--\!\mp e'2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \major \tempo "Allegretto" 4 = 92 \mark \default f'1--\mp | % 1
  d''1-- | % 2
  d''1-- | % 3
  c''1-- \breathe | % 4
  a'1-- | % 5
  d''1-- | % 6
  bes''1-- | % 7
  c'''1-- \breathe | % 8
  \break
  \mark \default f'4-. r4 c''4-. r4 | % 9
  d''4-. r4 a'4-. r4 | % 10
  d''4-. r4 f''4-. r4 | % 11
  c''4-. r4 g'4-. r4 | % 12
  a'4-.\< r4 c''4-. r4 | % 13
  d''4-. r4 a'4-. r4 | % 14
  bes''4-. r4 f''4-. r4 | % 15
  c'''4-.\! r4 g''4-. r4 | % 16
  \break
  \mark \default f'4--\mf a'4-- c''4-- g'4-- | % 17
  d''4-- a'4-- a'4-- e''4-- | % 18
  d''4-- d''4-- f''4-- e''4-- | % 19
  c''4-- g'4-- g'4-- d''4-- \breathe | % 20
  a'4--\< a'4-- c''4-- bes'4-- | % 21
  d''4-- a'4-- a'4-- e''4-- | % 22
  bes''4-- d''4-- f''4-- c'''4-- | % 23
  c'''4--\! g''4-- g''4-- c'''4-- \breathe | % 24
  \break
  \mark \default f'2--\f c''2-- | % 25
  d''2-- a'2-- | % 26
  d''2-- f''2-- | % 27
  c''2-- \breathe g'2-- | % 28
  f'2--\> c''2-- | % 29
  bes'2-- f'2-- | % 30
  c''2--^\markup { \italic "rit." } g'2-- \breathe | % 31
  f''2--\!\mp c''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Andante" 4 = 76 \mark \default d''1--\p | % 1
  bes'1-- | % 2
  a'1-- \breathe | % 3
  d''1-- | % 4
  bes'1-- | % 5
  d''1-- \breathe | % 6
  a'1-- | % 7
  d''1-- | % 8
  \break
  \key f \major \mark \default f'4-.\mp r4 c''4-. r4 | % 9
  f'4-. r4 c''4-. r4 | % 10
  g'4-. r4 d''4-. r4 | % 11
  c''4-. r4 g'4-. r4 | % 12
  f''4-.\< r4 c''4-. r4 | % 13
  bes''4-. r4 f''4-. r4 | % 14
  bes''4-. r4 f''4-. r4 | % 15
  f''4-.\! r4 c''4-. r4 | % 16
  \break
  \key d \minor \tempo "Più mosso" 4 = 82 \mark \default d''4--\f f''4-- a'4-- e''4-- | % 17
  bes'4-- f'4-- f'4-- c''4-- | % 18
  a'4-- cis''4-- e'4-- bes'4-- | % 19
  d''4-- a'4-- a'4-- e''4-- \breathe | % 20
  a'4--\< cis''4-- e'4-- bes'4-- | % 21
  d''4-- a'4-- a'4-- e''4-- | % 22
  g''4-- bes''4-- d''4-- a''4-- | % 23
  a''4--\! e''4-- e''4-- bes''4-- \breathe | % 24
  \break
  \mark \default a'2.\mf a'4 | % 25
  a'4 a'4 a'2 | % 26
  d''2. d''4 | % 27
  bes'4 bes'4 bes'2 \breathe | % 28
  g'2.\> g'4 | % 29
  c''2. c''4 | % 30
  a'2.^\markup { \italic "rit." } a'4 | % 31
  d''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Allegro moderato" 4 = 112 \mark \default f''2--\mf c''2-- | % 1
  des''2-- aes'2-- | % 2
  c''2-- g'2-- | % 3
  c''2-- g'2-- | % 4
  f''2-- \breathe c''2-- | % 5
  des''2-- aes'2-- | % 6
  c''2-- g'2-- | % 7
  f''2-- c''2-- | % 8
  \break
  \mark \default des''4-.\mp r4 aes'4-. r4 | % 9
  aes'4-. r4 ees''4-. r4 | % 10
  ees''4-. r4 bes'4-. r4 | % 11
  bes'4-. r4 f'4-. r4 | % 12
  f'4-.\< r4 c''4-. r4 | % 13
  c''4-. r4 g'4-. r4 | % 14
  des''4-. r4 aes'4-. r4 | % 15
  c''4-.\! r4 g'4-. r4 | % 16
  \break
  \key f \minor \mark \default f'2--\mf c''2-- | % 17
  des''2-- aes'2-- | % 18
  c''2-- g'2-- | % 19
  f''2-- c''2-- | % 20
  des''2--\< \breathe aes'2-- | % 21
  c''2-- g'2-- | % 22
  des''2-- aes'2-- | % 23
  c''2--\! g'2-- | % 24
  \break
  \mark \default c''4--\f e''4-- g'4-- des''4-- \breathe | % 25
  c''4-- g'4-- g'4-- des''4-- | % 26
  f''4-- aes''4-- c''4-- g''4-- | % 27
  des''4-- aes'4-- aes'4-- ees''4-- | % 28
  des''4--\> f''4-- aes'4-- ees''4-- | % 29
  ees''4-- bes'4-- bes'4-- f''4-- \breathe | % 30
  c''4--^\markup { \italic "rit." } e''4-- g'4-- des''4-- | % 31
  f''4--\!\mp c''4-- c''4-- g''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "The dotted rhythms bounce: play the short note short and light.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key ees \major \tempo "Allegretto" 4. = 40 \mark \default ees''4.--\mf bes'4.-- r2. | % 1
  ees''4.-- bes'4.-- r2. | % 2
  f''4.-- c''4.-- r2. | % 3
  bes'4.-- f'4.-- r2. | % 4
  ees''4.-- bes'4.-- r2. | % 5
  bes'4.-- f'4.-- r2. | % 6
  bes'4.-- f'4.-- r2. | % 7
  ees''4.-- bes'4.-- r2. | % 8
  \break
  \mark \default bes4.\mp bes4. bes2. | % 9
  ees'4. ees'4. ees'2. \breathe | % 10
  f'4. f'4. f'2. | % 11
  bes4. bes4. bes2. \breathe | % 12
  ees'4.\< ees'4. ees'2. | % 13
  aes'4. aes'4. aes'2. \breathe | % 14
  ees'4. ees'4. ees'2. | % 15
  bes1.\! \breathe | % 16
  \break
  \key ees \major \tempo "Più mosso" 4. = 43 \mark \default ees''4.--\f bes'4.-- r2. | % 17
  ees''4.-- bes'4.-- r2. | % 18
  bes'4.-- f'4.-- r2. | % 19
  bes'4.-- f'4.-- r2. | % 20
  c''4.--\< g'4.-- r2. | % 21
  aes'4.-- ees''4.-- r2. | % 22
  f'4.-- c''4.-- r2. | % 23
  bes'4.--\! f'4.-- r2. | % 24
  \break
  \mark \default bes'4.--\mf f'4.-- r2. | % 25
  bes'4.-- f'4.-- r2. | % 26
  ees''4.-- bes'4.-- r2. | % 27
  bes''4.-- f''4.-- r2. | % 28
  c''4.--\> g'4.-- r2. | % 29
  f'4.-- c''4.-- r2. | % 30
  bes'4.--^\markup { \italic "rit." } f'4.-- r2. | % 31
  ees''4.--\!\mp bes'4.-- r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Adagio" 4 = 76 \mark \default c'1--\p | % 1
  f'1-- | % 2
  d'1-- \breathe | % 3
  ees'1-- | % 4
  aes'1-- | % 5
  f'1-- \breathe | % 6
  g'1-- | % 7
  g'1-- | % 8
  \break
  \mark \default c''4-.\mp r4 g'4-. r4 | % 9
  f'4-. r4 c''4-. r4 | % 10
  bes'4-. r4 f'4-. r4 | % 11
  ees''4-. r4 bes'4-. r4 | % 12
  aes'4-.\< r4 ees''4-. r4 | % 13
  f''4-. r4 c''4-. r4 | % 14
  g'4-. r4 d''4-. r4 | % 15
  g'4-.\! r4 d''4-. r4 | % 16
  \break
  \mark \default c''4--\mf ees''4-- g'4-- d''4-- | % 17
  f'4-- c''4-- c''4-- g'4-- | % 18
  bes'4-- d''4-- f'4-- c''4-- \breathe | % 19
  ees''4-- bes'4-- bes'4-- f''4-- | % 20
  aes'4--\< c''4-- ees''4-- bes'4-- | % 21
  f''4-- c''4-- c''4-- g''4-- \breathe | % 22
  g'4-- b'4-- d''4-- aes'4-- | % 23
  g'4--\! d''4-- d''4-- aes'4-- | % 24
  \break
  \mark \default c''2--\f g'2-- \breathe | % 25
  f'2-- c''2-- | % 26
  bes'2-- f'2-- | % 27
  ees''2-- bes'2-- \breathe | % 28
  aes'2--\> ees''2-- | % 29
  f''2-- c''2-- | % 30
  g'2--^\markup { \italic "rit." } d''2-- \breathe | % 31
  c''2--\!\mp g'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key dis \minor \tempo "Moderato waltz" 4 = 132 \mark \default dis''4--\mp r2 | % 1
  fis'4-- r2 | % 2
  gis'4-- r2 | % 3
  eis'4-- r2 | % 4
  dis''4-- r2 | % 5
  fis'4-- r2 | % 6
  ais'4-- r2 | % 7
  ais'4-- r2 | % 8
  \break
  \key b \major \mark \default b'4--\mf r2 | % 9
  dis''4-- r2 | % 10
  cis''4-- r2 | % 11
  cis''4-- r2 | % 12
  b'4--\< r2 | % 13
  b'4-- r2 | % 14
  e''4-- r2 | % 15
  fis'4--\! r2 | % 16
  \break
  \key dis \minor \tempo "Più mosso" 4 = 142 \mark \default dis''4--\f r2 | % 17
  fis'4-- r2 | % 18
  ais'4-- r2 | % 19
  ais'4-- r2 | % 20
  b'4--\< r2 | % 21
  dis''4-- r2 | % 22
  gis'4-- r2 | % 23
  eis'4--\! r2 | % 24
  \break
  \mark \default ais'2.\mf | % 25
  ais'4 ais'2 | % 26
  dis''2. | % 27
  b'4 b'2 | % 28
  gis'2.\> | % 29
  cis''2. | % 30
  ais'2^\markup { \italic "rit." } ais'4 | % 31
  dis''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 96 \mark \default bes''1--\mp | % 1
  f''1-- | % 2
  g'1-- | % 3
  ees''1-- \breathe | % 4
  bes'1-- | % 5
  f''1-- | % 6
  g'1-- | % 7
  ees''1-- \breathe | % 8
  \break
  \mark \default bes''4-. r4 f''4-. r4 | % 9
  f''4-. r4 c''4-. r4 | % 10
  g'4-. r4 d''4-. r4 | % 11
  ees''4-. r4 bes'4-. r4 | % 12
  bes'4-.\< r4 f'4-. r4 | % 13
  f''4-. r4 c''4-. r4 | % 14
  g'4-. r4 d''4-. r4 | % 15
  ees''4-.\! r4 bes'4-. r4 | % 16
  \break
  \mark \default bes''4--\mf d''4-- f''4-- c'''4-- | % 17
  f''4-- c''4-- c''4-- g''4-- | % 18
  g'4-- bes'4-- d''4-- a'4-- | % 19
  ees''4-- bes'4-- bes'4-- f''4-- \breathe | % 20
  bes'4--\< d''4-- f'4-- c''4-- | % 21
  f''4-- c''4-- c''4-- g''4-- | % 22
  g'4-- bes'4-- d''4-- a'4-- | % 23
  ees''4--\! bes'4-- bes'4-- f''4-- \breathe | % 24
  \break
  \mark \default bes''2--\f f''2-- | % 25
  f''2-- c''2-- | % 26
  g'2-- d''2-- | % 27
  ees''2-- bes'2-- \breathe | % 28
  bes'2--\> f'2-- | % 29
  ees''2-- bes'2-- | % 30
  f'2--^\markup { \italic "rit." } c''2-- | % 31
  bes'2--\!\mp f'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \minor \tempo "Maestoso" 2 = 50 \mark \default g''2.\f g''4 | % 1
  c'''4 c'''2. | % 2
  c'''2. c'''4 | % 3
  d''4 d''2. \breathe | % 4
  g'4 g'2 g'4 | % 5
  c''4 c''2. | % 6
  d''2. d''4 | % 7
  g'1 \breathe | % 8
  \break
  \mark \default g''2--\mp bes''2-- | % 9
  d''2-- a'2-- | % 10
  d''2-- a'2-- | % 11
  g''2-- d''2-- \breathe | % 12
  g''2--\< d''2-- | % 13
  c'''2-- g''2-- | % 14
  g''2-- d''2-- | % 15
  d''2--\! a'2-- \breathe | % 16
  \break
  \key g \minor \tempo "Più mosso" 2 = 54 \mark \default g'4--\f bes'4-- d''4-- a'4-- | % 17
  f'4-- c''4-- c''4-- g'4-- | % 18
  bes'4-- d''4-- f'4-- c''4-- | % 19
  ees''4-- bes'4-- bes'4-- f''4-- | % 20
  c''4--\< ees''4-- g'4-- d''4-- \breathe | % 21
  d''4-- a'4-- a'4-- ees''4-- | % 22
  g''4-- g''4-- bes''4-- a''4-- | % 23
  d''4--\! a'4-- a'4-- ees''4-- | % 24
  \break
  \mark \default g'4-.\ff r4 d''4-. r4 | % 25
  g'4-. r4 d''4-. r4 | % 26
  d''4-. r4 a'4-. r4 | % 27
  d''4-. r4 a'4-. r4 | % 28
  ees''4-.\> r4 bes'4-. r4 | % 29
  f''4-. r4 c''4-. r4 | % 30
  d''4-.^\markup { \italic "rit." } r4 a'4-. r4 | % 31
  g'4-.\!\mp r4 d''4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Adagio" 4 = 60 \mark \default aes''1--\p | % 1
  aes''1-- | % 2
  des'''1-- \breathe | % 3
  des'''1-- | % 4
  aes''1-- | % 5
  aes''1-- \breathe | % 6
  ees''1-- | % 7
  aes'1-- | % 8
  \break
  \mark \default aes'4-.\mp r4 ees''4-. r4 | % 9
  f'4-. r4 c''4-. r4 | % 10
  bes'4-. r4 f'4-. r4 | % 11
  ees''4-. r4 bes'4-. r4 | % 12
  aes''4-.\< r4 ees''4-. r4 | % 13
  ees''4-. r4 bes'4-. r4 | % 14
  aes''4-. r4 ees''4-. r4 | % 15
  ees''4-.\! r4 bes'4-. r4 | % 16
  \break
  \key aes \major \mark \default aes''4--\f c'''4-- ees''4-- bes''4-- | % 17
  aes''4-- ees''4-- ees''4-- bes''4-- | % 18
  aes''4-- c'''4-- ees''4-- bes''4-- \breathe | % 19
  ees''4-- bes'4-- bes'4-- f''4-- | % 20
  ees''4--\< g''4-- bes'4-- f''4-- | % 21
  ees''4-- bes'4-- bes'4-- f''4-- \breathe | % 22
  des''4-- f''4-- aes'4-- ees''4-- | % 23
  ees''4--\! bes'4-- bes'4-- f''4-- | % 24
  \break
  \mark \default aes''2\mf \breathe aes''2 | % 25
  aes''1 | % 26
  ees''2 ees''2 \breathe | % 27
  ees''1 | % 28
  f''4\> f''4 f''2 | % 29
  bes'4 bes'4 bes'2 \breathe | % 30
  ees''2.^\markup { \italic "rit." } ees''4 | % 31
  aes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key cis \major \tempo "Moderato" 4 = 58 \mark \default cis''1~--\p cis''4 | % 1
  fis'1~-- fis'4 \breathe | % 2
  ais'1~-- ais'4 | % 3
  gis'1~-- gis'4 \breathe | % 4
  cis''1~-- cis''4 | % 5
  fis''1~-- fis''4 \breathe | % 6
  dis''1~-- dis''4 | % 7
  gis''1~-- gis''4 \breathe | % 8
  \break
  \mark \default cis''4--\mp eis''4-- gis'4-- dis''4-- dis''4-- | % 9
  fis'4-- cis''4-- cis''4-- gis'4-- gis'4-- \breathe | % 10
  ais'4-- cis''4-- eis'4-- bis'4-- bis'4-- | % 11
  gis''4-- dis''4-- dis''4-- ais''4-- ais''4-- \breathe | % 12
  cis''4--\< eis''4-- gis'4-- dis''4-- dis''4-- | % 13
  fis'4-- cis''4-- cis''4-- gis'4-- gis'4-- \breathe | % 14
  dis''4-- fis''4-- ais'4-- eis''4-- eis''4-- | % 15
  gis''4--\! dis''4-- dis''4-- ais''4-- ais''4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default cis''4--\mf eis''4-- gis'4-- dis''4-- dis''4-- | % 17
  fis'4-- cis''4-- cis''4-- gis'4-- gis'4-- \breathe | % 18
  ais'4-- cis''4-- eis'4-- bis'4-- bis'4-- | % 19
  gis''4-- dis''4-- dis''4-- ais''4-- ais''4-- \breathe | % 20
  cis''4--\< eis''4-- gis'4-- dis''4-- dis''4-- | % 21
  fis'4-- cis''4-- cis''4-- gis'4-- gis'4-- \breathe | % 22
  dis''4-- fis''4-- ais'4-- eis''4-- eis''4-- | % 23
  gis''4--\! dis''4-- dis''4-- ais''4-- ais''4-- \breathe | % 24
  \break
  \mark \default cis''4--\f eis''4-- gis'4-- dis''4-- dis''4-- | % 25
  ais'4-- cis''4-- cis''4-- bis'4-- bis'4-- \breathe | % 26
  ais'4-- cis''4-- eis'4-- bis'4-- bis'4-- | % 27
  gis'4-- dis''4-- dis''4-- ais'4-- ais'4-- \breathe | % 28
  cis''4--\> eis''4-- gis'4-- dis''4-- dis''4-- | % 29
  fis''4-- cis''4-- cis''4-- gis''4-- gis''4-- \breathe | % 30
  gis'4--^\markup { \italic "rit." } bis'4-- dis''4-- ais'4-- ais'4-- | % 31
  cis''4--\!\mp gis'4-- gis'4-- dis''4-- dis''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 94 \mark \default f'1--\mp | % 1
  c'1-- | % 2
  bes'1-- | % 3
  c'1-- \breathe | % 4
  f'1-- | % 5
  c'1-- | % 6
  bes'1-- | % 7
  c''1-- \breathe | % 8
  \break
  \mark \default f''4-. r4 c''4-. r4 | % 9
  c''4-. r4 g'4-. r4 | % 10
  bes''4-. r4 f''4-. r4 | % 11
  c''4-. r4 g'4-. r4 | % 12
  f''4-.\< r4 c''4-. r4 | % 13
  c''4-. r4 g'4-. r4 | % 14
  bes''4-. r4 f''4-. r4 | % 15
  c'''4-.\! r4 g''4-. r4 | % 16
  \break
  \mark \default f''4--\mf a''4-- c''4-- g''4-- | % 17
  c''4-- g'4-- g'4-- d''4-- | % 18
  bes''4-- d''4-- f''4-- c'''4-- | % 19
  c''4-- g'4-- g'4-- d''4-- \breathe | % 20
  f''4--\< a''4-- c''4-- g''4-- | % 21
  c''4-- g'4-- g'4-- d''4-- | % 22
  bes''4-- d''4-- f''4-- c'''4-- | % 23
  c'''4--\! g''4-- g''4-- c'''4-- \breathe | % 24
  \break
  \mark \default f''2--\f c''2-- | % 25
  c''2-- g'2-- | % 26
  bes''2-- f''2-- | % 27
  c''2-- g'2-- \breathe | % 28
  f'2--\> c''2-- | % 29
  bes'2-- f'2-- | % 30
  c''2--^\markup { \italic "rit." } g'2-- | % 31
  f''2--\!\mp c''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Adagio" 4 = 52 \mark \default c''2.--\pp | % 1
  d''2.-- | % 2
  g'2.-- \breathe | % 3
  c''2.-- | % 4
  c''2.-- | % 5
  d''2.-- \breathe | % 6
  g''2.-- | % 7
  c''2.-- | % 8
  \break
  \key g \major \mark \default g'4--\p r2 | % 9
  g'4-- r2 | % 10
  a'4-- r2 | % 11
  a'4-- r2 | % 12
  g''4--\< r2 | % 13
  g''4-- r2 | % 14
  g''4-- r2 | % 15
  d''4--\! r2 | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 56 \mark \default c''4-.\mp r4 g'4-. | % 17
  d''4-. r4 a'4-. | % 18
  g'4-. r4 d''4-. | % 19
  a'4-. r4 e'4-. | % 20
  a'4-.\< r4 c''4-. | % 21
  e'4-. r4 b'4-. | % 22
  d''4-. r4 a'4-. | % 23
  g''4-.\! r4 d''4-. | % 24
  \break
  \mark \default g'2.--\p | % 25
  c''2.-- | % 26
  g''2.-- \breathe | % 27
  g''2.-- | % 28
  a'2.--\> | % 29
  d''2.-- \breathe | % 30
  g''2.--^\markup { \italic "rit." } | % 31
  c''2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \major \tempo "Tempo di valse" 4 = 120 \mark \default ees''4--\mp r2 | % 1
  g'4-- r2 | % 2
  f'4-- r2 | % 3
  f'4-- r2 | % 4
  ees''4-- r2 | % 5
  bes'4-- r2 | % 6
  bes'4-- r2 | % 7
  bes'4-- r2 | % 8
  \break
  \mark \default ees''4--\mf r2 | % 9
  bes'4-- r2 | % 10
  f''4-- r2 | % 11
  f'4-- r2 | % 12
  ees''4--\< r2 | % 13
  ees''4-- r2 | % 14
  f''4-- r2 | % 15
  f''4--\! r2 | % 16
  \break
  \key ees \major \mark \default ees''4--\f r2 | % 17
  bes'4-- r2 | % 18
  bes'4-- r2 | % 19
  bes'4-- r2 | % 20
  bes'4--\< r2 | % 21
  bes'4-- r2 | % 22
  f'4-- r2 | % 23
  f'4--\! r2 | % 24
  \break
  \mark \default bes'4\mf bes'4 bes'4 | % 25
  bes'4 bes'4 bes'4 | % 26
  ees''4 ees''4 ees''4 | % 27
  ees''4 ees''4 ees''4 | % 28
  aes'4\> aes'4 aes'4 | % 29
  f'4 f'4 f'4 \breathe | % 30
  bes'2^\markup { \italic "rit." } bes'4 | % 31
  ees''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 88 \mark \default c''4-.\mf r4 g'4-. r4 | % 1
  g'4-. r4 d''4-. r4 | % 2
  aes'4-. r4 ees''4-. r4 | % 3
  g''4-. r4 d''4-. r4 | % 4
  c'''4-. r4 g''4-. r4 | % 5
  aes''4-. r4 c'''4-. r4 | % 6
  g''4-. r4 d''4-. r4 | % 7
  c''4-. r4 g'4-. r4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 88 \mark \default g'4--\mp r2 | % 9
  ees'4-- r2 | % 10
  f'4-- r2 | % 11
  d'4-- r2 | % 12
  c'4--\< r2 | % 13
  c'4-- r2 | % 14
  c'4-- r2 | % 15
  d'4--\! r2 | % 16
  \break
  \time 4/4 \key c \minor \tempo "Più mosso" 4 = 95 \mark \default c''4--\mf ees''4-- g'4-- d''4-- | % 17
  bes''4-- f''4-- f''4-- c'''4-- | % 18
  ees''4-- g''4-- bes'4-- f''4-- | % 19
  f''4-- c''4-- c''4-- g''4-- \breathe | % 20
  c''4--\< ees''4-- g'4-- d''4-- | % 21
  ees''4-- bes'4-- bes'4-- f''4-- | % 22
  f''4-- aes''4-- c''4-- g''4-- | % 23
  g''4--\! d''4-- d''4-- aes''4-- \breathe | % 24
  \break
  \mark \default g'1--\f | % 25
  c''1-- | % 26
  g'1-- | % 27
  g'1-- \breathe | % 28
  aes'1--\> | % 29
  bes'1-- | % 30
  g'1--^\markup { \italic "rit." } | % 31
  c'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key cis \major \tempo "Andante" 4 = 76 \mark \default cis''2.--\p | % 1
  gis'2.-- | % 2
  ais'2.-- | % 3
  eis'2.-- \breathe | % 4
  fis'2.-- | % 5
  cis'2.-- | % 6
  fis'2.-- | % 7
  gis'2.-- \breathe | % 8
  \break
  \mark \default cis'''4--\mp eis''4-- gis''4-- | % 9
  gis''4-- dis''4-- dis''4-- | % 10
  ais''4-- cis'''4-- eis''4-- | % 11
  eis''4-- bis'4-- bis'4-- \breathe | % 12
  fis''4--\< ais''4-- cis''4-- | % 13
  cis''4-- gis'4-- gis'4-- | % 14
  fis''4-- ais''4-- cis''4-- | % 15
  gis''4--\! dis''4-- dis''4-- \breathe | % 16
  \break
  \mark \default cis'''4--\mf eis''4-- gis''4-- | % 17
  gis''4-- dis''4-- dis''4-- | % 18
  ais''4-- cis'''4-- eis''4-- | % 19
  eis''4-- bis'4-- bis'4-- \breathe | % 20
  fis''4--\< ais''4-- cis''4-- | % 21
  cis''4-- gis'4-- gis'4-- | % 22
  fis''4-- ais''4-- cis''4-- | % 23
  gis''4--\! dis''4-- dis''4-- \breathe | % 24
  \break
  \mark \default cis'''4--\f eis''4-- gis''4-- | % 25
  gis''4-- dis''4-- dis''4-- | % 26
  ais'4-- cis''4-- eis'4-- | % 27
  eis''4-- bis'4-- bis'4-- \breathe | % 28
  fis'4--\> ais'4-- cis''4-- | % 29
  cis''4-- gis'4-- gis'4-- | % 30
  gis'4--^\markup { \italic "rit." } bis'4-- dis''4-- | % 31
  cis''4--\!\mp gis'4-- gis'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key g \major \tempo "Moderato" 4 = 72 \mark \default g'1~--\p g'4 | % 1
  c''1~-- c''4 | % 2
  a'1~-- a'4 \breathe | % 3
  d''1~-- d''4 | % 4
  g'1~-- g'4 | % 5
  c''1~-- c''4 \breathe | % 6
  d''1~-- d''4 | % 7
  g'1~-- g'4 | % 8
  \break
  \key b \major \mark \default b'4-.\mp r4 fis'4-. r4 fis'4-. | % 9
  cis''4-. r4 gis'4-. r4 gis'4-. | % 10
  fis''4-. r4 cis''4-. r4 cis''4-. | % 11
  b''4-. r4 fis''4-. r4 fis''4-. | % 12
  fis''4-.\< r4 cis''4-. r4 cis''4-. | % 13
  gis'4-. r4 dis''4-. r4 dis''4-. | % 14
  e'4-. r4 b'4-. r4 b'4-. | % 15
  b'4-.\! r4 fis'4-. r4 fis'4-. | % 16
  \break
  \key g \major \tempo "Più mosso" 4 = 77 \mark \default g'4--\f b'4-- d''4-- a'4-- a'4-- | % 17
  c''4-- g'4-- g'4-- d''4-- d''4-- | % 18
  d''4-- fis''4-- a'4-- e''4-- e''4-- \breathe | % 19
  g''4-- d''4-- d''4-- a''4-- a''4-- | % 20
  d''4--\< fis''4-- a'4-- e''4-- e''4-- | % 21
  g'4-- d''4-- d''4-- a'4-- a'4-- \breathe | % 22
  a'4-- c''4-- e'4-- b'4-- b'4-- | % 23
  d''4--\! a'4-- a'4-- e''4-- e''4-- | % 24
  \break
  \mark \default d''2\mf \breathe d''4 d''4 d''4 | % 25
  d''4 d''4 d''2 d''4 | % 26
  g''2 g''4 g''4 g''4 \breathe | % 27
  e''4 e''4 e''2 e''4 | % 28
  c''2\> c''4 c''4 c''4 | % 29
  a'2 \breathe a'4 a'4 a'4 | % 30
  fis'1^\markup { \italic "rit." } fis'4 | % 31
  g'1\!\mp \breathe g'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Moderato" 4 = 98 \mark \default aes''1--\mp | % 1
  ees''1-- | % 2
  f'1-- | % 3
  des''1-- \breathe | % 4
  aes'1-- | % 5
  ees''1-- | % 6
  f'1-- | % 7
  des''1-- \breathe | % 8
  \break
  \mark \default aes''4-. r4 ees''4-. r4 | % 9
  ees''4-. r4 bes'4-. r4 | % 10
  f'4-. r4 c''4-. r4 | % 11
  des''4-. r4 aes'4-. r4 | % 12
  aes'4-.\< r4 ees''4-. r4 | % 13
  ees''4-. r4 bes'4-. r4 | % 14
  f'4-. r4 c''4-. r4 | % 15
  des''4-.\! r4 aes'4-. r4 | % 16
  \break
  \mark \default aes''4--\mf c'''4-- ees''4-- bes''4-- | % 17
  ees''4-- bes'4-- bes'4-- f''4-- | % 18
  f'4-- aes'4-- c''4-- g'4-- | % 19
  des''4-- aes'4-- aes'4-- ees''4-- \breathe | % 20
  aes'4--\< c''4-- ees''4-- bes'4-- | % 21
  ees''4-- bes'4-- bes'4-- f''4-- | % 22
  f'4-- aes'4-- c''4-- g'4-- | % 23
  des''4--\! aes'4-- aes'4-- ees''4-- \breathe | % 24
  \break
  \mark \default aes''2--\f ees''2-- | % 25
  ees''2-- bes'2-- | % 26
  f'2-- c''2-- | % 27
  des''2-- aes'2-- \breathe | % 28
  aes''2--\> ees''2-- | % 29
  des'''2-- aes''2-- | % 30
  ees''2--^\markup { \italic "rit." } bes'2-- | % 31
  aes''2--\!\mp ees''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Rock" 4 = 118 \mark \default f''8->\mf f''8-. f''8-. f''8-. f''8-> f''8-. c''8-. g''8-. | % 1
  c''8-> c''8-. c''8-. c'''8-. c''8-> g'8-. c''8-. d''8-. | % 2
  c''8-> c''8-. c'''8-. c''8-. c''8-> c''8-. g'8-. d''8-. | % 3
  f''8-> f''8-. f''8-. f''8-. f''8-> c''8-. f''8-. g''8-. | % 4
  d''8-> d''8-. d''8-. d''8-. d''8-> d''8-. a'8-. e''8-. \breathe | % 5
  g''8-> g''8-. g''8-. g''8-. g''8-> d''8-. g''8-. a''8-. | % 6
  c''8-> c''8-. c'''8-. c''8-. c''8-> c''8-. g'8-. d''8-. | % 7
  f''8-> f''8-. f''8-. f''8-. f''8-> c''8-. f''8-. g''8-. | % 8
  \break
  \key bes \major \mark \default bes'8->\mp bes'8-. bes''8-. bes'8-. bes'8-> bes'8-. f'8-. c''8-. | % 9
  c''8-> c''8-. c''8-. c'''8-. c''8-> g'8-. c''8-. d''8-. \breathe | % 10
  f''8-> f''8-. f''8-. f''8-. f''8-> f''8-. c''8-. g''8-. | % 11
  bes''8-> bes''8-. bes''8-. bes''8-. bes''8-> f''8-. bes''8-. c'''8-. | % 12
  bes''8->\< bes''8-. bes''8-. bes''8-. bes''8-> bes''8-. f''8-. c'''8-. | % 13
  f''8-> f''8-. f''8-. f''8-. f''8-> c''8-. f''8-. g''8-. | % 14
  bes''8-> bes''8-. bes''8-. bes''8-. bes''8-> bes''8-. f''8-. c'''8-. \breathe | % 15
  bes''8->\! bes''8-. bes''8-. bes''8-. bes''8-> f''8-. bes''8-. c'''8-. | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 127 \mark \default f''8->\f f''8-. f''8-. f''8-. f''8-> f''8-. c''8-. g''8-. | % 17
  c''8-> c''8-. c''8-. c'''8-. c''8-> g'8-. c''8-. d''8-. | % 18
  f'8-> f'8-. f''8-. f'8-. f'8-> f'8-. c''8-. g'8-. | % 19
  bes'8-> bes'8-. bes'8-. bes''8-. bes'8-> f'8-. bes'8-. c''8-. \breathe | % 20
  bes'8->\< bes'8-. bes''8-. bes'8-. bes'8-> bes'8-. f'8-. c''8-. | % 21
  f'8-> f'8-. f'8-. f''8-. f'8-> c''8-. f'8-. g'8-. | % 22
  g'8-> g'8-. g''8-. g'8-. g'8-> g'8-. d''8-. a'8-. | % 23
  c''8->\! c''8-. c''8-. c'''8-. c''8-> g'8-. c''8-. d''8-. | % 24
  \break
  \mark \default f'8->\ff f'8-. f''8-. f'8-. f'8-> f'8-. c''8-. g'8-. \breathe | % 25
  bes'8-> bes'8-. bes'8-. bes''8-. bes'8-> f'8-. bes'8-. c''8-. | % 26
  g'8-> g'8-. g''8-. g'8-. g'8-> g'8-. d''8-. a'8-. | % 27
  c''8-> c''8-. c''8-. c'''8-. c''8-> g'8-. c''8-. d''8-. | % 28
  d''8->\> d''8-. d''8-. d''8-. d''8-> d''8-. a'8-. e''8-. | % 29
  g'8-> g'8-. g'8-. g''8-. g'8-> d''8-. g'8-. a'8-. \breathe | % 30
  c''8->^\markup { \italic "rit." } c''8-. c'''8-. c''8-. c''8-> c''8-. g'8-. d''8-. | % 31
  f''8->\!\mp f''8-. f''8-. f''8-. f''8-> c''8-. f''8-. g''8-. | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 47" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key ais \minor \tempo "Andante" 4. = 36 \mark \default ais'1.--\pp | % 1
  cis''1.-- \breathe | % 2
  gis'1.-- | % 3
  dis'1.-- \breathe | % 4
  ais1.-- | % 5
  eis'1.-- \breathe | % 6
  eis'1.-- | % 7
  ais1.-- \breathe | % 8
  \break
  \mark \default fis'1.--\p | % 9
  gis'1.-- \breathe | % 10
  eis'1.-- | % 11
  ais'1.-- \breathe | % 12
  fis'1.--\< | % 13
  eis'1.-- \breathe | % 14
  ais'1.-- | % 15
  eis'1.--\! \breathe | % 16
  \break
  \mark \default ais''4-.\mp r4 eis''4-. r4 eis''4-. r4 | % 17
  eis''4-. r4 bis'4-. r4 bis'4-. r4 | % 18
  ais''4-. r4 eis''4-. r4 eis''4-. r4 | % 19
  gis''4-. r4 dis''4-. r4 dis''4-. r4 | % 20
  dis''4-.\< r4 ais'4-. r4 ais'4-. r4 | % 21
  ais'4-. r4 eis'4-. r4 eis'4-. r4 | % 22
  dis''4-. r4 ais'4-. r4 ais'4-. r4 | % 23
  eis''4-.\! r4 bis'4-. r4 bis'4-. r4 | % 24
  \break
  \key c \minor \mark \default g'1.--\p | % 25
  f'1.-- \breathe | % 26
  c'1.-- | % 27
  g'1.-- \breathe | % 28
  aes'1.--\> | % 29
  bes'1.-- \breathe | % 30
  g'1.--^\markup { \italic "rit." } | % 31
  c'1.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Adagio" 4 = 62 \mark \default bes'1--\p | % 1
  g'1-- | % 2
  ees'1-- \breathe | % 3
  f'1-- | % 4
  bes'1-- | % 5
  g'1-- \breathe | % 6
  ees'1-- | % 7
  f'1-- | % 8
  \break
  \mark \default bes''4-.\mp r4 f''4-. r4 | % 9
  g''4-. r4 d''4-. r4 | % 10
  ees''4-. r4 bes'4-. r4 | % 11
  f'4-. r4 c''4-. r4 | % 12
  bes'4-.\< r4 f'4-. r4 | % 13
  g'4-. r4 d''4-. r4 | % 14
  g'4-. r4 bes'4-. r4 | % 15
  f'4-.\! r4 c''4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default bes''4--\mf d''4-- f''4-- c'''4-- | % 17
  g''4-- d''4-- d''4-- a''4-- | % 18
  ees''4-- g''4-- bes'4-- f''4-- \breathe | % 19
  f'4-- c''4-- c''4-- g'4-- | % 20
  bes'4--\< d''4-- f'4-- c''4-- | % 21
  g'4-- d''4-- d''4-- a'4-- \breathe | % 22
  g'4-- g'4-- bes'4-- a'4-- | % 23
  f'4--\! c''4-- c''4-- g'4-- | % 24
  \break
  \mark \default bes'2--\f \breathe f'2-- | % 25
  g'2-- d''2-- | % 26
  ees''2-- bes'2-- \breathe | % 27
  f''2-- c''2-- | % 28
  bes'2--\> f'2-- | % 29
  g''2-- \breathe d''2-- | % 30
  f''2--^\markup { \italic "rit." } c''2-- | % 31
  bes''2--\!\mp f''2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \minor \tempo "Allegro" 4 = 100 \mark \default f'1--\mp | % 1
  bes'1-- | % 2
  ees''1-- | % 3
  c''1-- \breathe | % 4
  f'1-- | % 5
  bes'1-- | % 6
  ees''1-- | % 7
  c''1-- \breathe | % 8
  \break
  \mark \default f'4-. r4 c''4-. r4 | % 9
  bes'4-. r4 f'4-. r4 | % 10
  ees''4-. r4 bes'4-. r4 | % 11
  c''4-. r4 g'4-. r4 | % 12
  f'4-.\< r4 c''4-. r4 | % 13
  bes'4-. r4 f'4-. r4 | % 14
  ees''4-. r4 bes'4-. r4 | % 15
  c''4-.\! r4 g'4-. r4 | % 16
  \break
  \mark \default f'4--\mf aes'4-- c''4-- g'4-- | % 17
  bes'4-- f'4-- f'4-- c''4-- | % 18
  ees''4-- g''4-- bes'4-- f''4-- | % 19
  c''4-- g'4-- g'4-- des''4-- \breathe | % 20
  f'4--\< aes'4-- c''4-- g'4-- | % 21
  bes'4-- f'4-- f'4-- c''4-- | % 22
  ees''4-- g''4-- bes'4-- f''4-- | % 23
  c''4--\! g'4-- g'4-- des''4-- \breathe | % 24
  \break
  \mark \default f'2--\f c''2-- | % 25
  bes'2-- f'2-- | % 26
  ees''2-- bes'2-- | % 27
  c''2-- g'2-- \breathe | % 28
  f''2--\> c''2-- | % 29
  bes''2-- f''2-- | % 30
  c''2--^\markup { \italic "rit." } g'2-- | % 31
  f''2--\!\mp c''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key dis \minor \tempo "Allegretto" 4. = 66 \mark \default dis''4.--\mf ais'4.-- | % 1
  ais''4.-- eis''4.-- | % 2
  dis''4.-- ais'4.-- | % 3
  ais'4.-- eis'4.-- | % 4
  dis''4.-- ais'4.-- \breathe | % 5
  ais'4.-- eis'4.-- | % 6
  ais'4.-- eis'4.-- | % 7
  dis''4.-- ais'4.-- | % 8
  \break
  \key fis \major \mark \default fis'4.\mp fis'4. | % 9
  gis'4. gis'4. \breathe | % 10
  cis''4. cis''4. | % 11
  fis'4. fis'4. | % 12
  dis''4.\< dis''4. | % 13
  cis''4. cis''4. | % 14
  fis''4. fis''4. \breathe | % 15
  fis''2.\! | % 16
  \break
  \key dis \minor \tempo "Più mosso" 4. = 71 \mark \default dis'4.--\f ais4.-- | % 17
  ais'4.-- eis'4.-- | % 18
  dis'4.-- ais4.-- | % 19
  gis'4.-- dis'4.-- | % 20
  gis'4.--\< dis'4.-- \breathe | % 21
  dis'4.-- ais4.-- | % 22
  gis'4.-- dis'4.-- | % 23
  ais'4.--\! eis'4.-- | % 24
  \break
  \mark \default ais'4.--\mf eis'4.-- | % 25
  dis''4.-- ais'4.-- | % 26
  b'4.-- fis'4.-- \breathe | % 27
  ais''4.-- eis''4.-- | % 28
  b''4.--\> fis''4.-- | % 29
  cis''4.-- gis'4.-- | % 30
  ais'4.--^\markup { \italic "rit." } eis'4.-- | % 31
  dis''4.--\!\mp ais'4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Andante" 4 = 58 \mark \default ees'1--\p | % 1
  c'1-- | % 2
  bes1-- \breathe | % 3
  bes1-- | % 4
  ees'1-- | % 5
  c'1-- \breathe | % 6
  bes1-- | % 7
  ees'1-- | % 8
  \break
  \mark \default aes'4-.\mp r4 ees''4-. r4 | % 9
  f''4-. r4 c''4-. r4 | % 10
  bes'4-. r4 f'4-. r4 | % 11
  ees''4-. r4 bes'4-. r4 | % 12
  f''4-.\< r4 c''4-. r4 | % 13
  bes'4-. r4 f'4-. r4 | % 14
  c''4-. r4 g'4-. r4 | % 15
  bes''4-.\! r4 f''4-. r4 | % 16
  \break
  \key ees \major \mark \default ees''4--\f g''4-- bes'4-- f''4-- | % 17
  c''4-- g'4-- g'4-- d''4-- | % 18
  bes'4-- bes'4-- d''4-- c''4-- \breathe | % 19
  bes'4-- f'4-- f'4-- c''4-- | % 20
  ees''4--\< g''4-- bes'4-- f''4-- | % 21
  g'4-- d''4-- d''4-- aes'4-- \breathe | % 22
  f''4-- aes''4-- c''4-- g''4-- | % 23
  bes''4--\! f''4-- f''4-- c'''4-- | % 24
  \break
  \mark \default bes'2.\mf \breathe bes'4 | % 25
  bes'1 | % 26
  ees''2. ees''4 \breathe | % 27
  c''1 | % 28
  aes'2.\> aes'4 | % 29
  f'2. \breathe f'4 | % 30
  bes'2.^\markup { \italic "rit." } bes'4 | % 31
  ees''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short. The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Bossa nova" 4 = 116 \mark \default aes'4.--\mf ees''8-. aes'4.-- bes'8-. | % 1
  ees''4.-- bes'8-. ees''4-- f''4-- | % 2
  ees''4.-- bes'8-. ees''4.-- f''8-. | % 3
  ees''4.-- bes'8-. ees''4-- f''4-- | % 4
  aes'4.-- ees''8-. aes'4.-- bes'8-. \breathe | % 5
  ees''4.-- bes'8-. ees''4-- f''4-- | % 6
  ees''4.-- bes'8-. ees''4.-- f''8-. | % 7
  aes'4.-- ees''8-. aes''4-- bes'4-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 116 \mark \default ees''4--\mp r2 | % 9
  ees''4-- r2 | % 10
  bes'4-- r2 | % 11
  bes'4-- r2 | % 12
  aes'4--\< r2 | % 13
  aes'4-- r2 | % 14
  aes'4-- r2 | % 15
  bes'4--\! r2 | % 16
  \break
  \time 4/4 \key aes \major \tempo "Più mosso" 4 = 125 \mark \default aes'4.--\mf ees''8-. aes'4.-- bes'8-. | % 17
  ees''4.-- bes'8-. ees''4-- f''4-- | % 18
  ees''4.-- bes'8-. ees''4.-- f''8-. | % 19
  ees''4.-- bes'8-. ees''4-- f''4-- | % 20
  f''4.--\< c''8-. f''4.-- g''8-. \breathe | % 21
  aes''4.-- ees''8-. aes''4-- bes''4-- | % 22
  bes'4.-- f'8-. bes'4.-- c''8-. | % 23
  ees''4.--\! bes'8-. ees''4-- f''4-- | % 24
  \break
  \mark \default aes'4.--\f ees''8-. aes'4.-- bes'8-. | % 25
  f''4.-- c''8-. f''4-- g''4-- \breathe | % 26
  bes'4.-- f'8-. bes'4.-- c''8-. | % 27
  ees''4.-- bes'8-. ees''4-- f''4-- | % 28
  f''4.--\> c''8-. f''4.-- g''8-. | % 29
  bes'4.-- f'8-. bes''4-- c''4-- | % 30
  ees''4.--^\markup { \italic "rit." } bes'8-. ees''4.-- f''8-. \breathe | % 31
  aes'4.--\!\mp ees''8-. aes''4-- bes'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key dis \minor \tempo "Moderato" 4 = 72 \mark \default dis'1~--\p dis'4 | % 1
  gis'1~-- gis'4 | % 2
  eis'1~-- eis'4 \breathe | % 3
  fis'1~-- fis'4 | % 4
  b'1~-- b'4 | % 5
  gis'1~-- gis'4 \breathe | % 6
  ais'1~-- ais'4 | % 7
  ais'1~-- ais'4 | % 8
  \break
  \mark \default dis''4--\mp fis''4-- ais'4-- eis''4-- eis''4-- \breathe | % 9
  gis'4-- dis''4-- dis''4-- ais'4-- ais'4-- | % 10
  cis''4-- eis''4-- gis'4-- dis''4-- dis''4-- | % 11
  fis''4-- cis''4-- cis''4-- gis''4-- gis''4-- \breathe | % 12
  b''4--\< dis''4-- fis''4-- cis'''4-- cis'''4-- | % 13
  gis''4-- dis''4-- dis''4-- ais''4-- ais''4-- | % 14
  ais'4-- cisis''4-- eis'4-- b'4-- b'4-- \breathe | % 15
  ais'4--\! eis'4-- eis'4-- b'4-- b'4-- | % 16
  \break
  \mark \default dis''4--\mf fis''4-- ais'4-- eis''4-- eis''4-- | % 17
  gis'4-- dis''4-- dis''4-- ais'4-- ais'4-- \breathe | % 18
  cis''4-- eis''4-- gis'4-- dis''4-- dis''4-- | % 19
  fis''4-- cis''4-- cis''4-- gis''4-- gis''4-- | % 20
  b''4--\< dis''4-- fis''4-- cis'''4-- cis'''4-- \breathe | % 21
  gis''4-- dis''4-- dis''4-- ais''4-- ais''4-- | % 22
  ais'4-- cisis''4-- eis'4-- b'4-- b'4-- | % 23
  ais'4--\! eis'4-- eis'4-- b'4-- b'4-- \breathe | % 24
  \break
  \mark \default dis''4--\f fis''4-- ais'4-- eis''4-- eis''4-- | % 25
  gis'4-- dis''4-- dis''4-- ais'4-- ais'4-- | % 26
  cis''4-- eis''4-- gis'4-- dis''4-- dis''4-- \breathe | % 27
  fis'4-- cis''4-- cis''4-- gis'4-- gis'4-- | % 28
  b'4--\> dis''4-- fis'4-- cis''4-- cis''4-- | % 29
  gis'4-- dis''4-- dis''4-- ais'4-- ais'4-- \breathe | % 30
  ais'4--^\markup { \italic "rit." } cisis''4-- eis'4-- b'4-- b'4-- | % 31
  dis''4--\!\mp ais'4-- ais'4-- eis''4-- eis''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Lento" 4 = 50 \mark \default bes'1--\pp | % 1
  f'1-- \breathe | % 2
  f'1-- | % 3
  g'1-- \breathe | % 4
  g'1-- | % 5
  d'1-- \breathe | % 6
  f'1-- | % 7
  bes1-- \breathe | % 8
  \break
  \mark \default g'1--\p | % 9
  ees''1-- \breathe | % 10
  c''1-- | % 11
  f'1-- \breathe | % 12
  bes'1--\< | % 13
  ees''1-- \breathe | % 14
  c''1-- | % 15
  f''1--\! \breathe | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 54 \mark \default bes''4-.\mp r4 f''4-. r4 | % 17
  f''4-. r4 c''4-. r4 | % 18
  bes''4-. r4 f''4-. r4 | % 19
  d''4-. r4 a'4-. r4 | % 20
  d''4-.\< r4 a'4-. r4 | % 21
  c''4-. r4 g'4-. r4 | % 22
  c''4-. r4 g'4-. r4 | % 23
  f''4-.\! r4 c''4-. r4 | % 24
  \break
  \mark \default bes'1--\p | % 25
  g'1-- | % 26
  c''1-- \breathe | % 27
  f'1-- | % 28
  g'1--\> | % 29
  c''1-- \breathe | % 30
  f''1--^\markup { \italic "rit." } | % 31
  bes'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro" 4 = 82 \mark \default g'1--\mp | % 1
  f'1-- | % 2
  ees'1-- | % 3
  d'1-- \breathe | % 4
  g'1-- | % 5
  a'1-- | % 6
  ees'1-- | % 7
  d'1-- \breathe | % 8
  \break
  \mark \default g'4-. r4 d'4-. r4 | % 9
  f'4-. r4 c'4-. r4 | % 10
  ees'4-. r4 bes4-. r4 | % 11
  d'4-. r4 a4-. r4 | % 12
  g'4-.\< r4 d'4-. r4 | % 13
  a'4-. r4 c''4-. r4 | % 14
  ees'4-. r4 bes4-. r4 | % 15
  d'4-.\! r4 a4-. r4 | % 16
  \break
  \mark \default g'4--\mf bes'4-- d'4-- a'4-- | % 17
  f'4-- c'4-- c'4-- g'4-- | % 18
  ees'4-- g'4-- bes4-- f'4-- | % 19
  d'4-- a4-- a4-- ees'4-- \breathe | % 20
  g'4--\< bes'4-- d'4-- a'4-- | % 21
  a'4-- c''4-- c''4-- bes'4-- | % 22
  ees'4-- g'4-- bes4-- f'4-- | % 23
  d'4--\! a4-- a4-- ees'4-- \breathe | % 24
  \break
  \mark \default g''2--\f d''2-- | % 25
  f''2-- c''2-- | % 26
  ees''2-- bes'2-- | % 27
  d''2-- \breathe a'2-- | % 28
  g'2--\> d''2-- | % 29
  c''2-- g'2-- | % 30
  d''2--^\markup { \italic "rit." } a'2-- \breathe | % 31
  g''2--\!\mp d''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key f \minor \tempo "Vivace" 4 = 98 \mark \default f''2--\mf c''2-- c''4-- | % 1
  des''2-- aes'2-- aes'4-- | % 2
  bes'2-- f'2-- f'4-- \breathe | % 3
  c''2-- g'2-- g'4-- | % 4
  f''2-- c''2-- c''4-- | % 5
  des''2-- aes'2-- aes'4-- \breathe | % 6
  c''2-- g'2-- g'4-- | % 7
  f''2-- c''2-- c''4-- | % 8
  \break
  \mark \default des'''4-.\mp r4 aes''4-. r4 aes''4-. | % 9
  aes''4-. r4 ees''4-. r4 ees''4-. | % 10
  ees''4-. r4 bes'4-. r4 bes'4-. | % 11
  bes'4-. r4 f'4-. r4 f'4-. | % 12
  f'4-.\< r4 c''4-. r4 c''4-. | % 13
  c''4-. r4 g'4-. r4 g'4-. | % 14
  f''4-. r4 c''4-. r4 c''4-. | % 15
  c''4-.\! r4 g'4-. r4 g'4-. | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 105 \mark \default f''2--\mf c''2-- c''4-- | % 17
  des''2-- aes'2-- aes'4-- | % 18
  c''2-- g'2-- g'4-- \breathe | % 19
  f'2-- c''2-- c''4-- | % 20
  bes'2--\< f'2-- f'4-- | % 21
  c''2-- g'2-- g'4-- | % 22
  des''2-- \breathe aes'2-- aes'4-- | % 23
  c'''2--\! g''2-- g''4-- | % 24
  \break
  \mark \default c''4--\f e''4-- g'4-- des''4-- des''4-- | % 25
  c''4-- g'4-- g'4-- des''4-- des''4-- \breathe | % 26
  f''4-- aes''4-- c''4-- g''4-- g''4-- | % 27
  des''4-- aes'4-- aes'4-- ees''4-- ees''4-- | % 28
  bes'4--\> des''4-- f'4-- c''4-- c''4-- | % 29
  ees''4-- bes'4-- bes'4-- f''4-- f''4-- \breathe | % 30
  c''4--^\markup { \italic "rit." } e''4-- g'4-- des''4-- des''4-- | % 31
  f''4--\!\mp c''4-- c''4-- g''4-- g''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key ees \major \tempo "Jig tempo" 4. = 76 \mark \default ees''4.--\mf bes'4.-- | % 1
  bes'4.-- f'4.-- | % 2
  ees''4.-- bes'4.-- | % 3
  bes'4.-- f'4.-- | % 4
  c''4.-- g'4.-- | % 5
  g'4.-- d''4.-- \breathe | % 6
  bes'4.-- f'4.-- | % 7
  ees''4.-- bes'4.-- | % 8
  \break
  \mark \default g'4.\mp g'4. | % 9
  aes'2. | % 10
  f'4. f'4. | % 11
  bes'2. \breathe | % 12
  c''4.\< c''4. | % 13
  bes'4. bes'4. | % 14
  ees''4. ees''4. | % 15
  bes'2.\! | % 16
  \break
  \key ees \major \mark \default c''4.--\f g'4.-- | % 17
  bes'4.-- f'4.-- \breathe | % 18
  ees''4.-- bes'4.-- | % 19
  g'4.-- d''4.-- | % 20
  f''4.--\< c''4.-- | % 21
  aes'4.-- ees''4.-- | % 22
  f''4.-- c''4.-- | % 23
  bes''4.--\! f''4.-- \breathe | % 24
  \break
  \mark \default bes''4.--\mf f''4.-- | % 25
  bes''4.-- f''4.-- | % 26
  c'''4.-- g''4.-- | % 27
  bes''4.-- f''4.-- | % 28
  c''4.--\> g'4.-- | % 29
  f'4.-- c''4.-- \breathe | % 30
  bes'4.--^\markup { \italic "rit." } f'4.-- | % 31
  ees''4.--\!\mp bes'4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \minor \tempo "Andante" 4 = 62 \mark \default c''2.--\p | % 1
  bes'2.-- | % 2
  aes'2.-- | % 3
  g'2.-- \breathe | % 4
  c''2.-- | % 5
  f'2.-- | % 6
  aes'2.-- | % 7
  g''2.-- \breathe | % 8
  \break
  \mark \default c''4--\mp ees''4-- g'4-- | % 9
  bes''4-- f''4-- f''4-- | % 10
  aes''4-- c'''4-- ees''4-- | % 11
  g''4-- d''4-- d''4-- \breathe | % 12
  c''4--\< ees''4-- g'4-- | % 13
  f'4-- c''4-- c''4-- | % 14
  aes'4-- c''4-- ees''4-- | % 15
  g''4--\! d''4-- d''4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default c''4--\mf ees''4-- g'4-- | % 17
  bes''4-- f''4-- f''4-- | % 18
  aes''4-- c'''4-- ees''4-- | % 19
  g''4-- d''4-- d''4-- \breathe | % 20
  c''4--\< ees''4-- g'4-- | % 21
  f'4-- c''4-- c''4-- | % 22
  aes'4-- c''4-- ees''4-- | % 23
  g''4--\! d''4-- d''4-- \breathe | % 24
  \break
  \mark \default c''4--\f ees''4-- g'4-- | % 25
  bes'4-- f'4-- f'4-- | % 26
  aes'4-- c''4-- ees''4-- | % 27
  g''4-- d''4-- d''4-- \breathe | % 28
  c''4--\> ees''4-- g'4-- | % 29
  f''4-- c''4-- c''4-- | % 30
  g''4--^\markup { \italic "rit." } b''4-- d''4-- | % 31
  c''4--\!\mp g'4-- g'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 80 \mark \default bes''1--\mp | % 1
  f''1-- | % 2
  g'1-- \breathe | % 3
  g'1-- | % 4
  bes'1-- | % 5
  f''1-- \breathe | % 6
  g''1-- | % 7
  ees''1-- | % 8
  \break
  \mark \default bes''4-. r4 f''4-. r4 | % 9
  f''4-. r4 c''4-. r4 | % 10
  g'4-. r4 d''4-. r4 | % 11
  g'4-. r4 bes'4-. r4 | % 12
  bes'4-.\< r4 f'4-. r4 | % 13
  f''4-. r4 c''4-. r4 | % 14
  g''4-. r4 d''4-. r4 | % 15
  ees''4-.\! r4 bes'4-. r4 | % 16
  \break
  \mark \default bes''4--\mf d''4-- f''4-- c'''4-- | % 17
  f''4-- c''4-- c''4-- g''4-- | % 18
  g'4-- bes'4-- d''4-- a'4-- \breathe | % 19
  g'4-- bes'4-- bes'4-- a'4-- | % 20
  bes'4--\< d''4-- f'4-- c''4-- | % 21
  f''4-- c''4-- c''4-- g''4-- \breathe | % 22
  g''4-- bes''4-- d''4-- a''4-- | % 23
  ees''4--\! bes'4-- bes'4-- f''4-- | % 24
  \break
  \mark \default bes''2--\f f''2-- \breathe | % 25
  f''2-- c''2-- | % 26
  g'2-- d''2-- | % 27
  ees''2-- bes'2-- \breathe | % 28
  bes'2--\> f'2-- | % 29
  ees''2-- bes'2-- | % 30
  f''2--^\markup { \italic "rit." } c''2-- \breathe | % 31
  bes''2--\!\mp f''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Allegretto" 4 = 88 \mark \default f''4-.\mf r4 c''4-. r4 | % 1
  aes''4-. r4 ees''4-. r4 | % 2
  bes'4-. r4 f'4-. r4 | % 3
  ees''4-. r4 bes'4-. r4 | % 4
  c''4-. r4 g'4-. r4 | % 5
  f''4-. r4 c''4-. r4 | % 6
  c''4-. r4 g'4-. r4 | % 7
  f''4-. r4 c''4-. r4 | % 8
  \break
  \mark \default f''2--\mp c''2-- | % 9
  aes'2-- ees''2-- | % 10
  bes'2-- f'2-- | % 11
  bes'2-- \breathe f'2-- | % 12
  f'2--\< c''2-- | % 13
  bes'2-- f'2-- | % 14
  f'2-- c''2-- \breathe | % 15
  c''2--\! g'2-- | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 95 \mark \default c''4--\mf e''4-- g'4-- des''4-- | % 17
  f''4-- c''4-- c''4-- g''4-- | % 18
  c''4-- e''4-- g'4-- des''4-- \breathe | % 19
  c''4-- g'4-- g'4-- des''4-- | % 20
  f''4--\< aes''4-- c''4-- g''4-- | % 21
  des'''4-- aes''4-- aes''4-- des'''4-- | % 22
  bes''4-- des'''4-- f''4-- c'''4-- \breathe | % 23
  c'''4--\! g''4-- g''4-- des'''4-- | % 24
  \break
  \mark \default c''1--\f | % 25
  c''1-- | % 26
  f'1-- \breathe | % 27
  aes'1-- | % 28
  des'1--\> | % 29
  ees'1-- | % 30
  c'1--^\markup { \italic "rit." } \breathe | % 31
  f'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \minor \tempo "Adagio" 4 = 56 \mark \default c''2.--\pp | % 1
  g'2.-- | % 2
  c''2.-- \breathe | % 3
  g'2.-- | % 4
  c''2.-- | % 5
  c''2.-- \breathe | % 6
  g'2.-- | % 7
  c'2.-- | % 8
  \break
  \mark \default aes'4--\p r2 | % 9
  g'4-- r2 | % 10
  g'4-- r2 | % 11
  d''4-- r2 | % 12
  c''4--\< r2 | % 13
  d''4-- r2 | % 14
  c''4-- r2 | % 15
  d''4--\! r2 | % 16
  \break
  \key c \minor \mark \default c''4-.\mp r4 g'4-. | % 17
  g'4-. r4 d''4-. | % 18
  c''4-. r4 g'4-. | % 19
  bes'4-. r4 f'4-. | % 20
  ees''4-.\< r4 bes'4-. | % 21
  g'4-. r4 d''4-. | % 22
  aes'4-. r4 ees''4-. | % 23
  g''4-.\! r4 d''4-. | % 24
  \break
  \mark \default g''2.--\p | % 25
  g''2.-- | % 26
  c'''2.-- \breathe | % 27
  g''2.-- | % 28
  aes'2.--\> | % 29
  bes'2.-- \breathe | % 30
  g''2.--^\markup { \italic "rit." } | % 31
  c''2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Tempo di marcia" 4 = 102 \mark \default g''4-.\mf r4 d''4-. r4 | % 1
  d''4-. r4 a'4-. r4 | % 2
  ees''4-. r4 bes'4-. r4 | % 3
  c''4-. r4 g'4-. r4 | % 4
  g''4-. r4 d''4-. r4 | % 5
  d''4-. r4 a'4-. r4 | % 6
  d''4-. r4 a'4-. r4 | % 7
  g'4-. r4 d''4-. r4 | % 8
  \break
  \time 3/4 \key c \minor \tempo "Tempo" 4 = 102 \mark \default g'4--\f r2 | % 9
  g'4-- r2 | % 10
  f''4-- r2 | % 11
  d''4-- r2 | % 12
  c''4--\< r2 | % 13
  ees''4-- r2 | % 14
  f'4-- r2 | % 15
  g'4--\! r2 | % 16
  \break
  \time 4/4 \key g \minor \tempo "Più mosso" 4 = 110 \mark \default g''4-. r4 d''4-. r4 | % 17
  bes'4-. r4 f'4-. r4 | % 18
  f''4-. r4 c''4-. r4 | % 19
  d''4-. r4 a'4-. r4 | % 20
  d''4-.\< r4 a'4-. r4 | % 21
  d''4-. r4 a'4-. r4 | % 22
  ees''4-. r4 bes'4-. r4 | % 23
  d''4-.\! r4 a'4-. r4 | % 24
  \break
  \mark \default d''4-.\ff r4 a'4-. r4 | % 25
  c''4-. r4 g'4-. r4 | % 26
  g'4-. r4 d''4-. r4 | % 27
  d''4-. r4 a'4-. r4 | % 28
  ees''4-.\> r4 bes'4-. r4 | % 29
  f''4-. r4 c''4-. r4 | % 30
  d''4-.^\markup { \italic "rit." } r4 a'4-. r4 | % 31
  g'4-.\!\mp r4 d''4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Adagio" 4 = 60 \mark \default bes'1--\p | % 1
  g'1-- | % 2
  ees'1-- \breathe | % 3
  f'1-- | % 4
  bes'1-- | % 5
  g'1-- \breathe | % 6
  ees'1-- | % 7
  f'1-- | % 8
  \break
  \mark \default bes'4-.\mp r4 f'4-. r4 | % 9
  g''4-. r4 d''4-. r4 | % 10
  ees''4-. r4 bes'4-. r4 | % 11
  f''4-. r4 c''4-. r4 | % 12
  bes''4-.\< r4 f''4-. r4 | % 13
  g''4-. r4 d''4-. r4 | % 14
  ees''4-. r4 bes'4-. r4 | % 15
  f''4-.\! r4 c''4-. r4 | % 16
  \break
  \mark \default bes'4--\mf d''4-- f'4-- c''4-- | % 17
  g''4-- d''4-- d''4-- a''4-- | % 18
  ees''4-- g''4-- bes'4-- f''4-- \breathe | % 19
  f''4-- c''4-- c''4-- g''4-- | % 20
  bes''4--\< d''4-- f''4-- c'''4-- | % 21
  g''4-- d''4-- d''4-- a''4-- \breathe | % 22
  ees''4-- g''4-- bes'4-- f''4-- | % 23
  f''4--\! c''4-- c''4-- g''4-- | % 24
  \break
  \mark \default bes'2--\f f'2-- \breathe | % 25
  g'2-- d'2-- | % 26
  ees''2-- bes'2-- | % 27
  f''2-- c''2-- \breathe | % 28
  bes''2--\> f''2-- | % 29
  g''2-- d''2-- | % 30
  f''2--^\markup { \italic "rit." } c''2-- \breathe | % 31
  bes'2--\!\mp f'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key ees \major \tempo "Allegro" 4. = 64 \mark \default ees'4.--\mf bes'4.-- | % 1
  ees'4.-- bes'4.-- | % 2
  f'4.-- c''4.-- | % 3
  bes'4.-- f'4.-- | % 4
  ees''4.-- bes'4.-- | % 5
  bes'4.-- f'4.-- \breathe | % 6
  bes'4.-- f'4.-- | % 7
  ees''4.-- bes'4.-- | % 8
  \break
  \key g \major \mark \default g'4.\mp g'4. | % 9
  a'4. a'4. | % 10
  d''4. d''4. | % 11
  d''4. d''4. \breathe | % 12
  g''4.\< g''4. | % 13
  c'''4. c'''4. | % 14
  g''4. g''4. | % 15
  g''2.\! | % 16
  \break
  \key ees \major \tempo "Più mosso" 4. = 69 \mark \default ees''4.--\f bes'4.-- | % 17
  ees''4.-- bes'4.-- \breathe | % 18
  bes'4.-- f'4.-- | % 19
  bes'4.-- f'4.-- | % 20
  c''4.--\< g'4.-- | % 21
  aes'4.-- ees'4.-- | % 22
  f''4.-- c''4.-- | % 23
  bes''4.--\! f''4.-- | % 24
  \break
  \mark \default bes'4.--\mf f'4.-- \breathe | % 25
  bes'4.-- f'4.-- | % 26
  ees''4.-- bes'4.-- | % 27
  bes''4.-- f''4.-- | % 28
  c''4.--\> g'4.-- | % 29
  f'4.-- c''4.-- | % 30
  bes'4.--^\markup { \italic "rit." } f'4.-- | % 31
  ees''4.--\!\mp bes'4.-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \minor \tempo "Allegretto" 4 = 98 \mark \default f'1--\mp | % 1
  ees'1-- | % 2
  des''1-- | % 3
  c''1-- | % 4
  f'1-- \breathe | % 5
  ees''1-- | % 6
  des'''1-- | % 7
  c'''1-- | % 8
  \break
  \mark \default f'4-. r4 c''4-. r4 | % 9
  ees'4-. r4 bes'4-. r4 | % 10
  des''4-. r4 aes'4-. r4 | % 11
  c''4-. r4 g'4-. r4 | % 12
  f'4-.\< r4 c''4-. r4 | % 13
  ees''4-. r4 bes'4-. r4 | % 14
  des'''4-. r4 aes''4-. r4 | % 15
  c'''4-.\! r4 g''4-. r4 | % 16
  \break
  \mark \default f'4--\mf aes'4-- c''4-- g'4-- | % 17
  ees'4-- bes'4-- bes'4-- f'4-- | % 18
  des''4-- f''4-- aes'4-- ees''4-- | % 19
  c''4-- g'4-- g'4-- des''4-- | % 20
  f'4--\< aes'4-- c''4-- g'4-- \breathe | % 21
  ees''4-- bes'4-- bes'4-- f''4-- | % 22
  des'''4-- f''4-- aes''4-- des'''4-- | % 23
  c'''4--\! g''4-- g''4-- des'''4-- | % 24
  \break
  \mark \default f'2--\f c''2-- | % 25
  ees'2-- \breathe bes'2-- | % 26
  des''2-- aes'2-- | % 27
  c''2-- g'2-- | % 28
  f''2--\> c''2-- | % 29
  bes''2-- f''2-- \breathe | % 30
  c''2--^\markup { \italic "rit." } g'2-- | % 31
  f''2--\!\mp c''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Keep the accompaniment short and soft so the tune floats on top.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Waltz" 4 = 134 \mark \default bes'4--\mp r2 | % 1
  d''4-- r2 | % 2
  c''4-- r2 | % 3
  c''4-- r2 | % 4
  bes'4-- r2 | % 5
  f'4-- r2 | % 6
  f''4-- r2 | % 7
  f'4-- r2 | % 8
  \break
  \key ees \major \mark \default ees''4--\mf r2 | % 9
  d'4-- r2 | % 10
  aes'4-- r2 | % 11
  ees'4-- r2 | % 12
  ees'4--\< r2 | % 13
  ees'4-- r2 | % 14
  aes'4-- r2 | % 15
  bes'4--\! r2 | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 144 \mark \default bes'4--\f r2 | % 17
  f'4-- r2 | % 18
  f'4-- r2 | % 19
  f'4-- r2 | % 20
  g'4--\< r2 | % 21
  bes4-- r2 | % 22
  c'4-- r2 | % 23
  c'4--\! r2 | % 24
  \break
  \mark \default f'2\mf f'4 | % 25
  f'4 f'4 f'4 | % 26
  bes2 bes4 | % 27
  bes4 bes4 bes4 | % 28
  ees'2\> ees'4 | % 29
  c'2 c'4 | % 30
  f'2^\markup { \italic "rit." } f'4 | % 31
  bes2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key ees \major \tempo "Andante" 4 = 84 \mark \default ees'4-.\mf r4 | % 1
  f'4-. r4 | % 2
  bes'4-. r4 | % 3
  bes'4-. r4 | % 4
  ees'4-. r4 | % 5
  f'4-. r4 | % 6
  bes'4-. r4 | % 7
  ees''4-. r4 | % 8
  \break
  \mark \default ees'2--\mp | % 9
  ees'2-- | % 10
  f'2-- | % 11
  bes'2-- | % 12
  ees''2--\< | % 13
  bes'2-- | % 14
  ees''2-- | % 15
  bes'2--\! \breathe | % 16
  \break
  \key ees \major \mark \default ees'4--\mf g'4-- | % 17
  aes'4-- ees'4-- | % 18
  ees'4-- g'4-- | % 19
  c''4-- g'4-- | % 20
  bes'4--\< d''4-- | % 21
  ees''4-- bes'4-- | % 22
  f'4-- aes'4-- | % 23
  bes'4--\! f'4-- \breathe | % 24
  \break
  \mark \default bes'2--\f | % 25
  bes'2-- | % 26
  ees''2-- | % 27
  c''2-- | % 28
  aes'2--\> | % 29
  f'2-- | % 30
  bes'2--^\markup { \italic "rit." } | % 31
  ees''2--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key f \minor \tempo "Moderato" 4 = 64 \mark \default f'1~--\p f'4 | % 1
  bes'1~-- bes'4 | % 2
  g'1~-- g'4 \breathe | % 3
  aes'1~-- aes'4 | % 4
  des''1~-- des''4 | % 5
  bes'1~-- bes'4 \breathe | % 6
  c''1~-- c''4 | % 7
  c''1~-- c''4 | % 8
  \break
  \mark \default f'4--\mp aes'4-- c''4-- g'4-- g'4-- \breathe | % 9
  bes'4-- f'4-- f'4-- c''4-- c''4-- | % 10
  ees''4-- g''4-- bes'4-- f''4-- f''4-- | % 11
  aes''4-- ees''4-- ees''4-- bes''4-- bes''4-- \breathe | % 12
  des'''4--\< f''4-- aes''4-- des'''4-- des'''4-- | % 13
  bes''4-- f''4-- f''4-- c'''4-- c'''4-- | % 14
  c''4-- e''4-- g'4-- des''4-- des''4-- \breathe | % 15
  c''4--\! g'4-- g'4-- des''4-- des''4-- | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default f'4--\mf aes'4-- c''4-- g'4-- g'4-- | % 17
  bes'4-- f'4-- f'4-- c''4-- c''4-- \breathe | % 18
  ees''4-- g''4-- bes'4-- f''4-- f''4-- | % 19
  aes''4-- ees''4-- ees''4-- bes''4-- bes''4-- | % 20
  des'''4--\< f''4-- aes''4-- des'''4-- des'''4-- \breathe | % 21
  bes''4-- f''4-- f''4-- c'''4-- c'''4-- | % 22
  c''4-- e''4-- g'4-- des''4-- des''4-- | % 23
  c''4--\! g'4-- g'4-- des''4-- des''4-- \breathe | % 24
  \break
  \mark \default f'4--\f aes'4-- c''4-- g'4-- g'4-- | % 25
  bes'4-- f'4-- f'4-- c''4-- c''4-- | % 26
  ees''4-- g''4-- bes'4-- f''4-- f''4-- \breathe | % 27
  aes'4-- ees'4-- ees'4-- bes'4-- bes'4-- | % 28
  des''4--\> f''4-- aes'4-- ees''4-- ees''4-- | % 29
  bes''4-- f''4-- f''4-- c'''4-- c'''4-- \breathe | % 30
  c''4--^\markup { \italic "rit." } e''4-- g'4-- des''4-- des''4-- | % 31
  f''4--\!\mp c''4-- c''4-- g''4-- g''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \minor \tempo "Moderato" 4 = 100 \mark \default g'1--\mp | % 1
  f'1-- | % 2
  ees''1-- | % 3
  d''1-- | % 4
  g'1-- \breathe | % 5
  f''1-- | % 6
  ees''1-- | % 7
  d''1-- | % 8
  \break
  \mark \default g'4-. r4 d'4-. r4 | % 9
  f'4-. r4 c''4-. r4 | % 10
  ees''4-. r4 bes'4-. r4 | % 11
  d''4-. r4 a'4-. r4 | % 12
  g'4-.\< r4 d'4-. r4 | % 13
  f''4-. r4 c''4-. r4 | % 14
  ees''4-. r4 bes'4-. r4 | % 15
  d''4-.\! r4 a'4-. r4 | % 16
  \break
  \mark \default g'4--\mf bes'4-- d'4-- a'4-- | % 17
  f'4-- c''4-- c''4-- g'4-- | % 18
  ees''4-- g''4-- bes'4-- f''4-- | % 19
  d''4-- a'4-- a'4-- ees''4-- | % 20
  g'4--\< bes'4-- d'4-- a'4-- \breathe | % 21
  f''4-- c''4-- c''4-- g''4-- | % 22
  ees''4-- g''4-- bes'4-- f''4-- | % 23
  d''4--\! a'4-- a'4-- ees''4-- | % 24
  \break
  \mark \default g'2--\f d'2-- | % 25
  f'2-- \breathe c''2-- | % 26
  ees''2-- bes'2-- | % 27
  d''2-- a'2-- | % 28
  g''2--\> d''2-- | % 29
  c'''2-- g''2-- \breathe | % 30
  d''2--^\markup { \italic "rit." } a'2-- | % 31
  g''2--\!\mp d''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Bossa nova" 4 = 106 \mark \default aes''4.--\mf ees''8-. aes''4.-- bes''8-. | % 1
  ees''4.-- bes'8-. ees''4-- f''4-- | % 2
  ees''4.-- bes'8-. ees''4.-- f''8-. | % 3
  f''4.-- c''8-. f''4-- g''4-- | % 4
  aes''4.-- ees''8-. aes''4.-- bes''8-. \breathe | % 5
  ees''4.-- bes'8-. ees''4-- f''4-- | % 6
  ees''4.-- bes'8-. ees''4.-- f''8-. | % 7
  aes'4.-- ees'8-. aes''4-- bes'4-- | % 8
  \break
  \key ees \major \mark \default ees'4.--\mp bes'8-. ees'4.-- f'8-. | % 9
  f'4.-- c''8-. f''4-- g'4-- \breathe | % 10
  bes'4.-- f'8-. bes'4.-- c''8-. | % 11
  ees'4.-- bes'8-. ees''4-- f'4-- | % 12
  c''4.--\< g'8-. c''4.-- d''8-. | % 13
  bes'4.-- f'8-. bes''4-- c''4-- | % 14
  ees''4.-- bes'8-. ees''4.-- f''8-. \breathe | % 15
  ees''4.--\! bes'8-. ees''4-- f''4-- | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 114 \mark \default aes''4.--\mf ees''8-. aes''4.-- bes''8-. | % 17
  ees''4.-- bes'8-. ees''4-- f''4-- | % 18
  aes''4.-- ees''8-. aes''4.-- bes''8-. | % 19
  bes''4.-- f''8-. bes''4-- c'''4-- \breathe | % 20
  c'''4.--\< g''8-. c'''4.-- des'''8-. | % 21
  des''4.-- aes'8-. des'''4-- ees''4-- | % 22
  bes'4.-- f'8-. bes'4.-- c''8-. | % 23
  ees''4.--\! bes'8-. ees''4-- f''4-- | % 24
  \break
  \mark \default ees''4.--\f bes'8-. ees''4.-- f''8-. \breathe | % 25
  f''4.-- c''8-. f''4-- g''4-- | % 26
  c''4.-- g'8-. c''4.-- des''8-. | % 27
  ees''4.-- bes'8-. ees''4-- f''4-- | % 28
  f'4.--\> c''8-. f'4.-- g'8-. | % 29
  bes'4.-- f'8-. bes''4-- c''4-- \breathe | % 30
  ees''4.--^\markup { \italic "rit." } bes'8-. ees''4.-- f''8-. | % 31
  aes'4.--\!\mp ees'8-. aes''4-- bes'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key c \minor \tempo "Allegretto" 4. = 62 \mark \default c'''4.--\mf g''4.-- | % 1
  g''4.-- d''4.-- | % 2
  g''4.-- d''4.-- | % 3
  g''4.-- d''4.-- | % 4
  c'''4.-- g''4.-- | % 5
  g''4.-- d''4.-- \breathe | % 6
  g''4.-- d''4.-- | % 7
  c''4.-- g'4.-- | % 8
  \break
  \mark \default g'2.\mp | % 9
  c''2. | % 10
  aes'2. | % 11
  g'2. \breathe | % 12
  c''2.\< | % 13
  f''2. | % 14
  c''2. | % 15
  g'2.\! | % 16
  \break
  \key c \minor \mark \default c'''4.--\f g''4.-- | % 17
  c'''4.-- g''4.-- \breathe | % 18
  ees''4.-- bes'4.-- | % 19
  bes'4.-- f'4.-- | % 20
  g'4.--\< d'4.-- | % 21
  g'4.-- d'4.-- | % 22
  aes'4.-- ees'4.-- | % 23
  g''4.--\! d''4.-- \breathe | % 24
  \break
  \mark \default g''4.--\mf d''4.-- | % 25
  g''4.-- d''4.-- | % 26
  c'''4.-- g''4.-- | % 27
  g''4.-- d''4.-- | % 28
  aes'4.--\> ees'4.-- | % 29
  bes'4.-- f'4.-- \breathe | % 30
  g''4.--^\markup { \italic "rit." } d''4.-- | % 31
  c''4.--\!\mp g'4.-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The key changes in the second phrase and the last section moves up a step: read each key signature." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Medium swing" 4 = 122 \mark \default f'4--\mf a'4-- c''4-- g'4-- | % 1
  bes'4-- f'4-- bes''4-- c''4-- | % 2
  a'4-- c''4-- e'4-- bes'4-- | % 3
  bes'4-- f'4-- bes''4-- c''4-- | % 4
  f'4-- a'4-- c''4-- g'4-- | % 5
  g'4-- d'4-- g''4-- a'4-- \breathe | % 6
  c''4-- e''4-- g'4-- d''4-- | % 7
  f''4-- c''4-- f''4-- c''4-- | % 8
  \break
  \time 3/4 \key d \minor \tempo "Tempo" 4 = 122 \mark \default d''4--\mp r2 | % 9
  e'4-- r2 | % 10
  a'4-- r2 | % 11
  f'4-- r2 | % 12
  d''4--\< r2 | % 13
  d''4-- r2 | % 14
  g''4-- r2 | % 15
  a'4--\! r2 | % 16
  \break
  \time 4/4 \key f \major \tempo "Più mosso" 4 = 131 \mark \default f'4--\f a'4-- c''4-- g'4-- | % 17
  g'4-- d'4-- g''4-- a'4-- | % 18
  c''4-- e''4-- g'4-- d''4-- | % 19
  d''4-- a'4-- d''4-- e''4-- | % 20
  bes'4--\< d''4-- f'4-- c''4-- | % 21
  c''4-- g'4-- c'''4-- d''4-- \breathe | % 22
  bes'4-- d''4-- f'4-- c''4-- | % 23
  c''4--\! g'4-- c'''4-- g'4-- | % 24
  \break
  \key g \major \mark \default g'4--\mf b'4-- d'4-- a'4-- | % 25
  g'4-- d'4-- g''4-- a'4-- | % 26
  d''4-- fis''4-- a'4-- e''4-- | % 27
  d''4-- a'4-- d''4-- e''4-- \breathe | % 28
  e''4--\> g''4-- b'4-- fis''4-- | % 29
  a'4-- e'4-- a''4-- b'4-- | % 30
  d''4--^\markup { \italic "rit." } fis''4-- a'4-- e''4-- | % 31
  g''4--\!\mp d''4-- g''4-- d''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \major \tempo "Andante" 4 = 62 \mark \default ees''2.--\p | % 1
  c''2.-- | % 2
  aes'2.-- | % 3
  bes'2.-- \breathe | % 4
  ees''2.-- | % 5
  c''2.-- | % 6
  aes'2.-- | % 7
  bes'2.-- \breathe | % 8
  \break
  \mark \default ees''4--\mp g''4-- bes'4-- | % 9
  c''4-- g'4-- g'4-- | % 10
  aes''4-- c'''4-- ees''4-- | % 11
  bes'4-- f'4-- f'4-- \breathe | % 12
  ees''4--\< g''4-- bes'4-- | % 13
  c''4-- g'4-- g'4-- | % 14
  aes''4-- c'''4-- ees''4-- | % 15
  bes'4--\! f'4-- f'4-- \breathe | % 16
  \break
  \mark \default ees''4--\mf g''4-- bes'4-- | % 17
  c''4-- g'4-- g'4-- | % 18
  aes''4-- c'''4-- ees''4-- | % 19
  bes'4-- f'4-- f'4-- \breathe | % 20
  ees''4--\< g''4-- bes'4-- | % 21
  c''4-- g'4-- g'4-- | % 22
  aes''4-- c'''4-- ees''4-- | % 23
  bes'4--\! f'4-- f'4-- \breathe | % 24
  \break
  \mark \default ees''4--\f g''4-- bes'4-- | % 25
  c''4-- g'4-- g'4-- | % 26
  c''4-- c''4-- ees''4-- | % 27
  bes'4-- f'4-- f'4-- \breathe | % 28
  ees''4--\> g''4-- bes'4-- | % 29
  c''4-- g'4-- g'4-- | % 30
  bes'4--^\markup { \italic "rit." } d''4-- f'4-- | % 31
  ees''4--\!\mp bes'4-- bes'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key c \minor \tempo "Moderato" 4 = 100 \mark \default c''4-.\mf r4 g'4-. r4 g'4-. | % 1
  g'4-. r4 d'4-. r4 d'4-. | % 2
  c''4-. r4 g'4-. r4 g'4-. | % 3
  f''4-. r4 c''4-. r4 c''4-. | % 4
  c''4-. r4 g'4-. r4 g'4-. | % 5
  g''4-. r4 d''4-. r4 d''4-. | % 6
  g''4-. r4 d''4-. r4 d''4-. | % 7
  c''4-. r4 g'4-. r4 g'4-. | % 8
  \break
  \key aes \major \mark \default aes'2--\mp ees'2-- ees'4-- | % 9
  bes'2-- f'2-- f'4-- | % 10
  ees''2-- bes'2-- bes'4-- | % 11
  aes''2-- \breathe ees''2-- ees''4-- | % 12
  f''2--\< c''2-- c''4-- | % 13
  des''2-- aes'2-- aes'4-- | % 14
  des''2-- aes'2-- aes'4-- \breathe | % 15
  aes'2--\! ees'2-- ees'4-- | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 108 \mark \default c''4--\mf ees''4-- g'4-- d''4-- d''4-- | % 17
  g'4-- d'4-- d'4-- aes'4-- aes'4-- | % 18
  c''4-- ees''4-- g'4-- d''4-- d''4-- \breathe | % 19
  aes'4-- ees'4-- ees'4-- bes'4-- bes'4-- | % 20
  f'4--\< aes'4-- c''4-- g'4-- g'4-- | % 21
  ees'4-- bes'4-- bes'4-- f'4-- f'4-- | % 22
  f'4-- aes'4-- c''4-- g'4-- g'4-- \breathe | % 23
  g'4--\! d'4-- d'4-- aes'4-- aes'4-- | % 24
  \break
  \mark \default g'1~--\f g'4 | % 25
  c''1~-- c''4 | % 26
  aes'1~-- aes'4 \breathe | % 27
  g'1~-- g'4 | % 28
  aes'1~--\> aes'4 | % 29
  bes'1~-- bes'4 | % 30
  g'1~--^\markup { \italic "rit." } g'4 \breathe | % 31
  c'1~--\!\mp c'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Moderato" 4 = 88 \mark \default cis'''1--\mp | % 1
  gis''1-- | % 2
  fis''1-- | % 3
  gis'1-- \breathe | % 4
  cis''1-- | % 5
  gis''1-- | % 6
  fis''1-- | % 7
  gis'1-- \breathe | % 8
  \break
  \mark \default cis'''4-. r4 gis''4-. r4 | % 9
  gis''4-. r4 dis''4-. r4 | % 10
  fis''4-. r4 cis''4-. r4 | % 11
  gis'4-. r4 dis'4-. r4 | % 12
  cis''4-.\< r4 gis'4-. r4 | % 13
  gis''4-. r4 dis''4-. r4 | % 14
  fis''4-. r4 cis''4-. r4 | % 15
  gis'4-.\! r4 dis'4-. r4 | % 16
  \break
  \mark \default cis'''4--\mf eis''4-- gis''4-- cis'''4-- | % 17
  gis''4-- dis''4-- dis''4-- ais''4-- | % 18
  fis''4-- ais''4-- cis''4-- gis''4-- | % 19
  gis'4-- dis'4-- dis'4-- ais'4-- \breathe | % 20
  cis''4--\< eis''4-- gis'4-- dis''4-- | % 21
  gis''4-- dis''4-- dis''4-- ais''4-- | % 22
  fis''4-- ais''4-- cis''4-- gis''4-- | % 23
  gis'4--\! dis'4-- dis'4-- ais'4-- \breathe | % 24
  \break
  \mark \default cis'''2--\f gis''2-- | % 25
  gis''2-- dis''2-- | % 26
  fis''2-- cis''2-- | % 27
  gis'2-- dis'2-- \breathe | % 28
  cis''2--\> gis'2-- | % 29
  fis''2-- cis''2-- | % 30
  gis'2--^\markup { \italic "rit." } dis'2-- | % 31
  cis''2--\!\mp gis'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ees \major \tempo "Adagio" 4 = 64 \mark \default ees'1--\p | % 1
  f'1-- | % 2
  bes'1-- \breathe | % 3
  ees''1-- | % 4
  c''1-- | % 5
  f'1-- \breathe | % 6
  bes'1-- | % 7
  ees''1-- | % 8
  \break
  \key aes \major \mark \default aes'4-.\mp r4 ees'4-. r4 | % 9
  aes'4-. r4 ees'4-. r4 | % 10
  bes'4-. r4 f'4-. r4 | % 11
  ees''4-. r4 bes'4-. r4 | % 12
  aes''4-.\< r4 ees''4-. r4 | % 13
  des'''4-. r4 aes''4-. r4 | % 14
  des'''4-. r4 aes''4-. r4 | % 15
  aes''4-.\! r4 ees''4-. r4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 69 \mark \default ees'4--\f g'4-- bes'4-- f'4-- | % 17
  f'4-- c''4-- c''4-- g'4-- | % 18
  bes'4-- d''4-- f'4-- c''4-- | % 19
  ees''4-- bes'4-- bes'4-- f''4-- \breathe | % 20
  c''4--\< ees''4-- g'4-- d''4-- | % 21
  aes''4-- ees''4-- ees''4-- bes''4-- | % 22
  f''4-- aes''4-- c''4-- g''4-- | % 23
  bes''4--\! f''4-- f''4-- c'''4-- \breathe | % 24
  \break
  \mark \default bes'4\mf bes'2. | % 25
  bes'2. bes'4 | % 26
  ees''4 ees''2. | % 27
  c''2. \breathe c''4 | % 28
  aes'4\> aes'2. | % 29
  f'4 f'2. | % 30
  bes'2.^\markup { \italic "rit." } bes'4 \breathe | % 31
  ees''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Rhumba" 4 = 110 \mark \default f'4.--\mf c''8-. f'4.-- g'8-. | % 1
  aes'4.-- ees'8-. aes''4-- bes'4-- | % 2
  ees'4.-- bes'8-. ees'4.-- f'8-. | % 3
  aes'4.-- ees'8-. aes''4-- bes'4-- | % 4
  c''4.-- g'8-. c''4.-- des''8-. \breathe | % 5
  f''4.-- c''8-. f''4-- g''4-- | % 6
  c''4.-- g'8-. c''4.-- des''8-. | % 7
  f''4.-- c''8-. f''4-- g''4-- | % 8
  \break
  \mark \default c''4.--\mp g'8-. c''4.-- des''8-. | % 9
  f'4.-- c''8-. f''4-- g'4-- \breathe | % 10
  bes'4.-- f'8-. bes'4.-- c''8-. | % 11
  c''4.-- g'8-. c'''4-- des''4-- | % 12
  f''4.--\< c''8-. f''4.-- g''8-. | % 13
  bes''4.-- f''8-. bes''4-- c'''4-- | % 14
  f''4.-- c''8-. f''4.-- g''8-. \breathe | % 15
  c''4.--\! g'8-. c'''4-- des''4-- | % 16
  \break
  \key f \minor \mark \default c''4.--\mf g'8-. c''4.-- des''8-. | % 17
  f''4.-- c''8-. f''4-- g''4-- | % 18
  c''4.-- g'8-. c''4.-- des''8-. | % 19
  c''4.-- g'8-. c'''4-- des''4-- \breathe | % 20
  f''4.--\< c''8-. f''4.-- g''8-. | % 21
  des''4.-- aes'8-. des'''4-- ees''4-- | % 22
  bes'4.-- f'8-. bes'4.-- c''8-. | % 23
  c''4.--\! g'8-. c'''4-- des''4-- | % 24
  \break
  \mark \default c''4.--\f g'8-. c''4.-- des''8-. \breathe | % 25
  c''4.-- g'8-. c'''4-- des''4-- | % 26
  f''4.-- c''8-. f''4.-- g''8-. | % 27
  c'''4.-- g''8-. c'''4-- des'''4-- | % 28
  des''4.--\> aes'8-. des''4.-- ees''8-. | % 29
  ees''4.-- bes'8-. ees''4-- f''4-- \breathe | % 30
  c''4.--^\markup { \italic "rit." } g'8-. c''4.-- des''8-. | % 31
  f''4.--\!\mp c''8-. f''4-- g''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 58 \mark \default f'1--\p | % 1
  bes'1-- | % 2
  g'1-- \breathe | % 3
  aes'1-- | % 4
  des''1-- | % 5
  bes'1-- \breathe | % 6
  c''1-- | % 7
  c''1-- | % 8
  \break
  \mark \default f'4-.\mp r4 c''4-. r4 | % 9
  bes'4-. r4 f'4-. r4 | % 10
  ees'4-. r4 bes'4-. r4 | % 11
  aes'4-. r4 ees'4-. r4 | % 12
  des''4-.\< r4 aes'4-. r4 | % 13
  bes''4-. r4 f''4-. r4 | % 14
  c''4-. r4 g'4-. r4 | % 15
  c''4-.\! r4 g'4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default f'4--\mf aes'4-- c''4-- g'4-- | % 17
  bes'4-- f'4-- f'4-- c''4-- | % 18
  ees'4-- g'4-- bes'4-- f'4-- \breathe | % 19
  aes'4-- ees'4-- ees'4-- bes'4-- | % 20
  des''4--\< f''4-- aes'4-- ees''4-- | % 21
  bes''4-- f''4-- f''4-- c'''4-- \breathe | % 22
  c''4-- e''4-- g'4-- des''4-- | % 23
  c''4--\! g'4-- g'4-- des''4-- | % 24
  \break
  \mark \default f'2--\f c''2-- \breathe | % 25
  bes'2-- f'2-- | % 26
  ees'2-- bes'2-- | % 27
  aes'2-- ees'2-- \breathe | % 28
  des''2--\> aes'2-- | % 29
  bes'2-- f'2-- | % 30
  c''2--^\markup { \italic "rit." } g'2-- \breathe | % 31
  f''2--\!\mp c''2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Allegro" 4 = 90 \mark \default aes''1--\mp | % 1
  ees''1-- | % 2
  f''1-- | % 3
  des''1-- \breathe | % 4
  aes'1-- | % 5
  ees''1-- | % 6
  f'1-- | % 7
  des''1-- \breathe | % 8
  \break
  \mark \default aes''4-. r4 ees''4-. r4 | % 9
  ees''4-. r4 bes'4-. r4 | % 10
  f''4-. r4 c''4-. r4 | % 11
  des''4-. r4 aes'4-. r4 | % 12
  aes'4-.\< r4 ees'4-. r4 | % 13
  ees''4-. r4 bes'4-. r4 | % 14
  f'4-. r4 c''4-. r4 | % 15
  des''4-.\! r4 aes'4-. r4 | % 16
  \break
  \mark \default aes''4--\mf c'''4-- ees''4-- bes''4-- | % 17
  ees''4-- bes'4-- bes'4-- f''4-- | % 18
  f''4-- aes''4-- c''4-- g''4-- | % 19
  des''4-- aes'4-- aes'4-- ees''4-- \breathe | % 20
  aes'4--\< c''4-- ees'4-- bes'4-- | % 21
  ees''4-- bes'4-- bes'4-- f''4-- | % 22
  f'4-- aes'4-- c''4-- g'4-- | % 23
  des''4--\! aes'4-- aes'4-- ees''4-- \breathe | % 24
  \break
  \mark \default aes''2--\f ees''2-- | % 25
  ees''2-- bes'2-- | % 26
  f''2-- c''2-- | % 27
  des''2-- aes'2-- \breathe | % 28
  aes''2--\> ees''2-- | % 29
  des''2-- aes'2-- | % 30
  ees''2--^\markup { \italic "rit." } bes'2-- | % 31
  aes''2--\!\mp ees''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Tempo di marcia" 4 = 112 \mark \default bes'4-.\mf r4 f'4-. r4 | % 1
  c''4-. r4 g'4-. r4 | % 2
  f'4-. r4 c''4-. r4 | % 3
  bes'4-. r4 f'4-. r4 | % 4
  bes'4-. r4 f'4-. r4 | % 5
  c''4-. r4 g'4-. r4 | % 6
  f''4-. r4 c''4-. r4 | % 7
  bes'4-. r4 f'4-. r4 | % 8
  \break
  \key f \major \mark \default f''4-.\f r4 c''4-. r4 | % 9
  g'4-. r4 d'4-. r4 | % 10
  c''4-. r4 g'4-. r4 | % 11
  f''4-. r4 c''4-. r4 | % 12
  c'''4-.\< r4 g''4-. r4 | % 13
  d''4-. r4 a'4-. r4 | % 14
  bes'4-. r4 f'4-. r4 | % 15
  f'4-.\! r4 c''4-. r4 | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 120 \mark \default bes'4-. r4 f'4-. r4 | % 17
  c''4-. r4 g'4-. r4 | % 18
  f''4-. r4 c''4-. r4 | % 19
  g''4-. r4 d''4-. r4 | % 20
  c''4-.\< r4 g'4-. r4 | % 21
  f''4-. r4 c''4-. r4 | % 22
  c''4-. r4 g'4-. r4 | % 23
  f''4-.\! r4 c''4-. r4 | % 24
  \break
  \mark \default f'4-.\ff r4 c''4-. r4 | % 25
  bes'4-. r4 f'4-. r4 | % 26
  f'4-. r4 c''4-. r4 | % 27
  f'4-. r4 c''4-. r4 | % 28
  g'4-.\> r4 d'4-. r4 | % 29
  c''4-. r4 g'4-. r4 | % 30
  f''4-.^\markup { \italic "rit." } r4 c''4-. r4 | % 31
  bes'4-.\!\mp r4 f'4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 94 \mark \default ees''4-.\mf r4 bes'4-. r4 | % 1
  bes'4-. r4 f'4-. r4 | % 2
  g'4-. r4 bes'4-. r4 | % 3
  bes'4-. r4 f'4-. r4 | % 4
  ees''4-. r4 bes'4-. r4 | % 5
  bes'4-. r4 f'4-. r4 | % 6
  bes'4-. r4 f'4-. r4 | % 7
  ees''4-. r4 bes'4-. r4 | % 8
  \break
  \mark \default c''2--\mp g'2-- | % 9
  aes'2-- ees'2-- | % 10
  aes'2-- c''2-- | % 11
  g'2-- d'2-- | % 12
  c''2--\< \breathe g'2-- | % 13
  aes'2-- ees'2-- | % 14
  f'2-- c''2-- | % 15
  bes'2--\! f'2-- | % 16
  \break
  \key ees \major \mark \default ees''4--\mf g''4-- bes'4-- f''4-- \breathe | % 17
  bes'4-- f'4-- f'4-- c''4-- | % 18
  ees'4-- g'4-- bes'4-- f'4-- | % 19
  bes'4-- f'4-- f'4-- c''4-- | % 20
  bes'4--\< d''4-- f'4-- c''4-- | % 21
  c''4-- g'4-- g'4-- d''4-- \breathe | % 22
  f''4-- aes''4-- c''4-- g''4-- | % 23
  bes''4--\! f''4-- f''4-- c'''4-- | % 24
  \break
  \mark \default ees''1--\f | % 25
  c''1-- | % 26
  f'1-- \breathe | % 27
  bes'1-- | % 28
  c''1--\> | % 29
  f'1-- | % 30
  bes'1--^\markup { \italic "rit." } | % 31
  ees''1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Allegro maestoso" 2 = 48 \mark \default bes'2\f bes'4 bes'4 | % 1
  bes'2 bes'2 | % 2
  f'2 f'4 f'4 | % 3
  f'2 f'2 | % 4
  bes'4 bes'4 bes'4 bes'4 \breathe | % 5
  bes'2 bes'2 | % 6
  f'2 f'4 f'4 | % 7
  bes1 | % 8
  \break
  \time 3/4 \key g \minor \tempo "Tempo" 4 = 48 \mark \default d''4--\mp r2 | % 9
  f'4-- r2 | % 10
  c''4-- r2 | % 11
  g'4-- r2 | % 12
  g'4--\< r2 | % 13
  g'4-- r2 | % 14
  c''4-- r2 | % 15
  d'4--\! r2 | % 16
  \break
  \time 4/4 \key bes \major \tempo "Più mosso" 2 = 51 \mark \default bes''4--\f d''4-- f''4-- c'''4-- | % 17
  bes''4-- f''4-- f''4-- c'''4-- | % 18
  f''4-- a''4-- c''4-- g''4-- | % 19
  f''4-- c''4-- c''4-- g''4-- | % 20
  g''4--\< bes''4-- d''4-- a''4-- \breathe | % 21
  ees''4-- bes'4-- bes'4-- f''4-- | % 22
  c''4-- ees''4-- g'4-- d''4-- | % 23
  f''4--\! c''4-- c''4-- g''4-- | % 24
  \break
  \mark \default bes'4-.\ff r4 f'4-. r4 | % 25
  g''4-. r4 d''4-. r4 | % 26
  c''4-. r4 g'4-. r4 | % 27
  f'4-. r4 c''4-. r4 | % 28
  g'4-.\> r4 d'4-. r4 | % 29
  c''4-. r4 g'4-. r4 | % 30
  f''4-.^\markup { \italic "rit." } r4 c''4-. r4 | % 31
  bes'4-.\!\mp r4 f'4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key g \minor \tempo "Moderato" 4 = 60 \mark \default g'1~--\p g'4 | % 1
  c''1~-- c''4 | % 2
  a'1~-- a'4 \breathe | % 3
  bes'1~-- bes'4 | % 4
  ees''1~-- ees''4 | % 5
  c''1~-- c''4 \breathe | % 6
  d''1~-- d''4 | % 7
  d''1~-- d''4 | % 8
  \break
  \mark \default g'4--\mp bes'4-- d'4-- a'4-- a'4-- \breathe | % 9
  c''4-- g'4-- g'4-- d''4-- d''4-- | % 10
  f'4-- a'4-- c''4-- g'4-- g'4-- | % 11
  bes'4-- f'4-- f'4-- c''4-- c''4-- \breathe | % 12
  ees''4--\< g''4-- bes'4-- f''4-- f''4-- | % 13
  c''4-- g'4-- g'4-- d''4-- d''4-- | % 14
  d''4-- fis''4-- a'4-- ees''4-- ees''4-- \breathe | % 15
  d''4--\! a'4-- a'4-- ees''4-- ees''4-- | % 16
  \break
  \mark \default g'4--\mf bes'4-- d'4-- a'4-- a'4-- | % 17
  c''4-- g'4-- g'4-- d''4-- d''4-- \breathe | % 18
  f'4-- a'4-- c''4-- g'4-- g'4-- | % 19
  bes'4-- f'4-- f'4-- c''4-- c''4-- | % 20
  ees''4--\< g''4-- bes'4-- f''4-- f''4-- \breathe | % 21
  c''4-- g'4-- g'4-- d''4-- d''4-- | % 22
  d''4-- fis''4-- a'4-- ees''4-- ees''4-- | % 23
  d''4--\! a'4-- a'4-- ees''4-- ees''4-- \breathe | % 24
  \break
  \mark \default g''4--\f bes''4-- d''4-- a''4-- a''4-- | % 25
  c'''4-- g''4-- g''4-- c'''4-- c'''4-- | % 26
  a''4-- a''4-- c'''4-- bes''4-- bes''4-- \breathe | % 27
  bes''4-- f''4-- f''4-- c'''4-- c'''4-- | % 28
  ees''4--\> g''4-- bes'4-- f''4-- f''4-- | % 29
  c''4-- g'4-- g'4-- d''4-- d''4-- \breathe | % 30
  d'4--^\markup { \italic "rit." } fis'4-- a'4-- ees'4-- ees'4-- | % 31
  g'4--\!\mp d'4-- d'4-- a'4-- a'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Latin groove" 4 = 110 \mark \default f''4.--\mf c''8-. f''4.-- g''8-. | % 1
  des''4.-- aes'8-. des'''4-- ees''4-- | % 2
  c''4.-- g'8-. c''4.-- des''8-. | % 3
  f''4.-- c''8-. f''4-- g''4-- | % 4
  des''4.-- aes'8-. des''4.-- ees''8-. \breathe | % 5
  f''4.-- c''8-. f''4-- g''4-- | % 6
  c''4.-- g'8-. c''4.-- des''8-. | % 7
  f''4.-- c''8-. f''4-- g''4-- | % 8
  \break
  \key cis \major \mark \default cis''4.--\mp gis'8-. cis''4.-- dis''8-. | % 9
  cis''4.-- gis'8-. cis'''4-- dis''4-- \breathe | % 10
  dis''4.-- ais'8-. dis''4.-- eis''8-. | % 11
  gis'4.-- dis'8-. gis''4-- ais'4-- | % 12
  cis''4.--\< gis'8-. cis''4.-- dis''8-. | % 13
  fis''4.-- cis''8-. fis''4-- gis''4-- | % 14
  fis''4.-- cis''8-. fis''4.-- gis''8-. \breathe | % 15
  cis''4.--\! gis'8-. cis'''4-- dis''4-- | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 118 \mark \default f''4.--\mf c''8-. f''4.-- g''8-. | % 17
  des''4.-- aes'8-. des'''4-- ees''4-- | % 18
  c''4.-- g'8-. c''4.-- des''8-. | % 19
  f''4.-- c''8-. f''4-- g''4-- | % 20
  des''4.--\< aes'8-. des''4.-- ees''8-. \breathe | % 21
  bes''4.-- f''8-. bes''4-- c'''4-- | % 22
  bes''4.-- f''8-. bes''4.-- c'''8-. | % 23
  c'''4.--\! g''8-. c'''4-- des'''4-- | % 24
  \break
  \mark \default c''4.--\f g'8-. c''4.-- des''8-. | % 25
  c''4.-- g'8-. c'''4-- des''4-- | % 26
  f''4.-- c''8-. f''4.-- g''8-. \breathe | % 27
  des''4.-- aes'8-. des'''4-- ees''4-- | % 28
  bes'4.--\> f'8-. bes'4.-- c''8-. | % 29
  ees''4.-- bes'8-. ees''4-- f''4-- | % 30
  c''4.--^\markup { \italic "rit." } g'8-. c''4.-- des''8-. | % 31
  f''4.--\!\mp c''8-. f''4-- g''4-- | % 32
 \bar "|." } }
 } }

\bookpart { \paper { system-system-spacing = #'((basic-distance . 11.5) (minimum-distance . 8) (padding . 1.5) (stretchability . 1)) } \header { title = "No. 85" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Allegro" 4 = 92 \mark \default aes''1--\mp | % 1
  ees''1-- | % 2
  f'1-- | % 3
  des''1-- | % 4
  aes'1-- \breathe | % 5
  ees''1-- | % 6
  f'1-- | % 7
  des''1-- | % 8
  \break
  \mark \default aes''4-. r4 ees''4-. r4 | % 9
  ees''4-. r4 bes'4-. r4 | % 10
  f'4-. r4 c''4-. r4 | % 11
  des''4-. r4 aes'4-. r4 | % 12
  aes'4-.\< r4 ees'4-. r4 | % 13
  ees''4-. r4 bes'4-. r4 | % 14
  f'4-. r4 c''4-. r4 | % 15
  des''4-.\! r4 aes'4-. r4 | % 16
  \break
  \mark \default aes''4--\mf c'''4-- ees''4-- bes''4-- | % 17
  ees''4-- bes'4-- bes'4-- f''4-- | % 18
  f'4-- aes'4-- c''4-- g'4-- | % 19
  des''4-- aes'4-- aes'4-- ees''4-- | % 20
  aes'4--\< c''4-- ees'4-- bes'4-- \breathe | % 21
  ees''4-- bes'4-- bes'4-- f''4-- | % 22
  f'4-- aes'4-- c''4-- g'4-- | % 23
  des''4--\! aes'4-- aes'4-- ees''4-- | % 24
  \break
  \mark \default aes''2--\f ees''2-- | % 25
  ees''2-- \breathe bes'2-- | % 26
  f'2-- c''2-- | % 27
  des''2-- aes'2-- | % 28
  aes'2--\> ees'2-- | % 29
  des''2-- aes'2-- \breathe | % 30
  ees'2--^\markup { \italic "rit." } bes'2-- | % 31
  aes'2--\!\mp ees'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Listen so no one sticks out: the tune should float and everyone else should support." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key ees \major \tempo "Andante" 4. = 38 \mark \default ees'1.--\pp | % 1
  bes1.-- \breathe | % 2
  bes1.-- | % 3
  c'1.-- \breathe | % 4
  g'1.-- | % 5
  g'1.-- \breathe | % 6
  d'1.-- | % 7
  ees'1.-- \breathe | % 8
  \break
  \key aes \major \mark \default aes'1.--\p | % 9
  des''1.-- \breathe | % 10
  ees''1.-- | % 11
  ees''1.-- \breathe | % 12
  aes''1.--\< | % 13
  des'''1.-- \breathe | % 14
  aes''1.-- | % 15
  aes''1.--\! \breathe | % 16
  \break
  \key ees \major \tempo "Più mosso" 4. = 41 \mark \default ees''4-.\mp r4 bes'4-. r4 bes'4-. r4 | % 17
  bes'4-. r4 f'4-. r4 f'4-. r4 | % 18
  bes'4-. r4 f'4-. r4 f'4-. r4 | % 19
  bes'4-. r4 f'4-. r4 f'4-. r4 | % 20
  c''4-.\< r4 g'4-. r4 g'4-. r4 | % 21
  c''4-. r4 g'4-. r4 g'4-. r4 | % 22
  f''4-. r4 c''4-. r4 c''4-. r4 | % 23
  bes''4-.\! r4 f''4-. r4 f''4-. r4 | % 24
  \break
  \mark \default bes'1.--\p | % 25
  c''1.-- \breathe | % 26
  g''1.-- | % 27
  bes''1.-- \breathe | % 28
  c''1.--\> | % 29
  f'1.-- \breathe | % 30
  bes'1.--^\markup { \italic "rit." } | % 31
  ees''1.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \minor \tempo "March" 4 = 104 \mark \default c'''4-.\mf r4 g''4-. r4 | % 1
  g''4-. r4 d''4-. r4 | % 2
  aes''4-. r4 ees''4-. r4 | % 3
  f''4-. r4 c''4-. r4 | % 4
  c'''4-. r4 g''4-. r4 | % 5
  g''4-. r4 d''4-. r4 | % 6
  g''4-. r4 d''4-. r4 | % 7
  c''4-. r4 g'4-. r4 | % 8
  \break
  \mark \default g'4-.\f r4 d'4-. r4 | % 9
  c''4-. r4 g'4-. r4 | % 10
  bes'4-. r4 f'4-. r4 | % 11
  g''4-. r4 d''4-. r4 | % 12
  c''4-.\< r4 g'4-. r4 | % 13
  aes'4-. r4 ees'4-. r4 | % 14
  f'4-. r4 c''4-. r4 | % 15
  g'4-.\! r4 d'4-. r4 | % 16
  \break
  \key c \minor \mark \default c'''4-. r4 g''4-. r4 | % 17
  ees''4-. r4 bes'4-. r4 | % 18
  bes'4-. r4 f'4-. r4 | % 19
  bes'4-. r4 f'4-. r4 | % 20
  bes'4-.\< r4 f'4-. r4 | % 21
  g'4-. r4 d'4-. r4 | % 22
  aes'4-. r4 ees'4-. r4 | % 23
  g''4-.\! r4 d''4-. r4 | % 24
  \break
  \mark \default c'''4-.\ff r4 g''4-. r4 | % 25
  g''4-. r4 d''4-. r4 | % 26
  g''4-. r4 d''4-. r4 | % 27
  f''4-. r4 c''4-. r4 | % 28
  aes'4-.\> r4 ees'4-. r4 | % 29
  f''4-. r4 c''4-. r4 | % 30
  g''4-.^\markup { \italic "rit." } r4 d''4-. r4 | % 31
  c''4-.\!\mp r4 g'4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key aes \major \tempo "Andante" 4 = 66 \mark \default aes'2.--\p | % 1
  des''2.-- | % 2
  f''2.-- | % 3
  ees''2.-- \breathe | % 4
  aes'2.-- | % 5
  des''2.-- | % 6
  bes'2.-- | % 7
  ees''2.-- \breathe | % 8
  \break
  \mark \default aes'4--\mp c''4-- ees'4-- | % 9
  des''4-- aes'4-- aes'4-- | % 10
  f'4-- aes'4-- c''4-- | % 11
  ees''4-- bes'4-- bes'4-- \breathe | % 12
  aes'4--\< c''4-- ees'4-- | % 13
  des''4-- aes'4-- aes'4-- | % 14
  bes'4-- des''4-- f'4-- | % 15
  ees''4--\! bes'4-- bes'4-- \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default aes'4--\mf c''4-- ees'4-- | % 17
  des''4-- aes'4-- aes'4-- | % 18
  f'4-- aes'4-- c''4-- | % 19
  ees''4-- bes'4-- bes'4-- | % 20
  aes'4--\< c''4-- ees'4-- \breathe | % 21
  des''4-- aes'4-- aes'4-- | % 22
  bes'4-- des''4-- f'4-- | % 23
  ees''4--\! bes'4-- bes'4-- | % 24
  \break
  \mark \default aes'4--\f c''4-- ees'4-- | % 25
  f'4-- aes'4-- aes'4-- \breathe | % 26
  f'4-- aes'4-- c''4-- | % 27
  ees''4-- bes'4-- bes'4-- | % 28
  aes''4--\> c'''4-- ees''4-- | % 29
  des'''4-- aes''4-- aes''4-- | % 30
  ees''4--^\markup { \italic "rit." } g''4-- bes'4-- \breathe | % 31
  aes'4--\!\mp ees'4-- ees'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "Allegretto" 4 = 86 \mark \default bes'1--\mp | % 1
  f'1-- | % 2
  ees'1-- | % 3
  f'1-- \breathe | % 4
  bes'1-- | % 5
  f''1-- | % 6
  ees''1-- | % 7
  f''1-- \breathe | % 8
  \break
  \mark \default bes'4-. r4 f'4-. r4 | % 9
  f'4-. r4 c''4-. r4 | % 10
  ees'4-. r4 bes'4-. r4 | % 11
  f'4-. r4 c''4-. r4 | % 12
  bes'4-.\< r4 f'4-. r4 | % 13
  f''4-. r4 c''4-. r4 | % 14
  ees''4-. r4 bes'4-. r4 | % 15
  f''4-.\! r4 c''4-. r4 | % 16
  \break
  \mark \default bes'4--\mf d''4-- f'4-- c''4-- | % 17
  f'4-- c''4-- c''4-- g'4-- | % 18
  ees'4-- g'4-- bes'4-- f'4-- | % 19
  f'4-- c''4-- c''4-- g'4-- \breathe | % 20
  bes'4--\< d''4-- f'4-- c''4-- | % 21
  f''4-- c''4-- c''4-- g''4-- | % 22
  ees''4-- g''4-- bes'4-- f''4-- | % 23
  f''4--\! c''4-- c''4-- g''4-- \breathe | % 24
  \break
  \mark \default bes'2--\f f'2-- | % 25
  f'2-- c''2-- | % 26
  ees''2-- bes'2-- | % 27
  f'2-- c''2-- \breathe | % 28
  bes'2--\> f'2-- | % 29
  ees''2-- bes'2-- | % 30
  f'2--^\markup { \italic "rit." } c''2-- | % 31
  bes'2--\!\mp f'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Medium swing" 4 = 112 \mark \default g'4--\mf bes'4-- d'4-- a'4-- | % 1
  d'4-- a'4-- d''4-- ees'4-- | % 2
  d'4-- fis'4-- a'4-- ees'4-- | % 3
  ees'4-- bes'4-- ees''4-- f'4-- | % 4
  d''4-- fis''4-- a'4-- ees''4-- \breathe | % 5
  d''4-- a'4-- d''4-- ees''4-- | % 6
  d''4-- fis''4-- a'4-- ees''4-- | % 7
  g''4-- d''4-- g''4-- d''4-- | % 8
  \break
  \key bes \major \mark \default bes'4--\mp d''4-- f'4-- c''4-- | % 9
  ees''4-- bes'4-- ees''4-- f''4-- \breathe | % 10
  c''4-- ees''4-- g'4-- d''4-- | % 11
  f'4-- c''4-- f''4-- g'4-- | % 12
  bes'4--\< d''4-- f'4-- c''4-- | % 13
  ees''4-- bes'4-- ees''4-- f''4-- | % 14
  bes'4-- d''4-- f'4-- c''4-- \breathe | % 15
  bes'4--\! f'4-- bes''4-- f'4-- | % 16
  \break
  \key g \minor \tempo "Più mosso" 4 = 120 \mark \default g'4--\f bes'4-- d'4-- a'4-- | % 17
  d'4-- a'4-- d''4-- ees'4-- | % 18
  d'4-- fis'4-- a'4-- ees'4-- | % 19
  ees'4-- bes'4-- ees''4-- f'4-- | % 20
  d''4--\< fis''4-- a'4-- ees''4-- \breathe | % 21
  g'4-- d'4-- g''4-- a'4-- | % 22
  c''4-- ees''4-- g'4-- d''4-- | % 23
  d''4--\! a'4-- d''4-- a'4-- | % 24
  \break
  \mark \default d'4--\mf fis'4-- a'4-- ees'4-- | % 25
  g'4-- d'4-- g''4-- a'4-- | % 26
  c''4-- ees''4-- g'4-- d''4-- \breathe | % 27
  d''4-- a'4-- d''4-- ees''4-- | % 28
  ees''4--\> g''4-- bes'4-- f''4-- | % 29
  f''4-- c''4-- f''4-- g''4-- | % 30
  d''4--^\markup { \italic "rit." } fis''4-- a'4-- ees''4-- | % 31
  g''4--\!\mp d''4-- g''4-- d''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Bossa nova" 4 = 106 \mark \default ees''4.--\mf bes'8-. ees''4.-- f''8-. | % 1
  f'4.-- c''8-. f''4-- g'4-- | % 2
  bes'4.-- f'8-. bes'4.-- c''8-. | % 3
  ees''4.-- bes'8-. ees''4-- f''4-- | % 4
  ees''4.-- bes'8-. ees''4.-- f''8-. \breathe | % 5
  f'4.-- c''8-. f''4-- g'4-- | % 6
  bes'4.-- f'8-. bes'4.-- c''8-. | % 7
  ees''4.-- bes'8-. ees''4-- f''4-- | % 8
  \break
  \mark \default bes'4.--\mp f'8-. bes'4.-- c''8-. | % 9
  bes'4.-- f'8-. bes''4-- c''4-- \breathe | % 10
  bes'4.-- f'8-. bes'4.-- c''8-. | % 11
  ees''4.-- bes'8-. ees''4-- f''4-- | % 12
  bes''4.--\< f''8-. bes''4.-- c'''8-. | % 13
  c''4.-- g'8-. c'''4-- d''4-- | % 14
  f''4.-- c''8-. f''4.-- g''8-. \breathe | % 15
  bes''4.--\! f''8-. bes''4-- c'''4-- | % 16
  \break
  \key ees \major \mark \default ees''4.--\mf bes'8-. ees''4.-- f''8-. | % 17
  f'4.-- c''8-. f''4-- g'4-- | % 18
  bes'4.-- f'8-. bes'4.-- c''8-. | % 19
  ees''4.-- bes'8-. ees''4-- f''4-- \breathe | % 20
  aes''4.--\< ees''8-. aes''4.-- bes''8-. | % 21
  f''4.-- c''8-. f''4-- g''4-- | % 22
  f''4.-- c''8-. f''4.-- g''8-. | % 23
  bes''4.--\! f''8-. bes''4-- c'''4-- | % 24
  \break
  \mark \default bes'4.--\f f'8-. bes'4.-- c''8-. \breathe | % 25
  ees'4.-- bes'8-. ees''4-- f'4-- | % 26
  f'4.-- c''8-. f'4.-- g'8-. | % 27
  bes'4.-- f'8-. bes''4-- c''4-- | % 28
  c''4.--\> g'8-. c''4.-- d''8-. | % 29
  f'4.-- c''8-. f''4-- g'4-- \breathe | % 30
  bes'4.--^\markup { \italic "rit." } f'8-. bes'4.-- c''8-. | % 31
  ees''4.--\!\mp bes'8-. ees''4-- f''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Straight eighths" 4 = 122 \mark \default bes''8->\mf bes''8-. bes''8-. bes''8-. bes''8-> bes''8-. f''8-. c'''8-. | % 1
  d''8-> d''8-. d''8-. d''8-. d''8-> a'8-. d''8-. ees''8-. | % 2
  ees'8-> ees'8-. ees''8-. ees'8-. ees'8-> ees'8-. bes'8-. f'8-. | % 3
  ees'8-> ees'8-. ees'8-. ees''8-. ees'8-> bes'8-. ees'8-. f'8-. | % 4
  bes'8-> bes'8-. bes''8-. bes'8-. bes'8-> bes'8-. f'8-. c''8-. | % 5
  f''8-> f''8-. f''8-. f''8-. f''8-> c''8-. f''8-. g''8-. \breathe | % 6
  f''8-> f''8-. f''8-. f''8-. f''8-> f''8-. c''8-. g''8-. | % 7
  bes'8-> bes'8-. bes'8-. bes''8-. bes'8-> f'8-. bes'8-. c''8-. | % 8
  \break
  \time 3/4 \key g \minor \tempo "Tempo" 4 = 122 \mark \default d'4--\mp r2 | % 9
  d'4-- r2 | % 10
  c''4-- r2 | % 11
  a'4-- r2 | % 12
  g'4--\< r2 | % 13
  g'4-- r2 | % 14
  c''4-- r2 | % 15
  d'4--\! r2 | % 16
  \break
  \time 4/4 \key bes \major \tempo "Più mosso" 4 = 131 \mark \default bes'8->\f bes'8-. bes''8-. bes'8-. bes'8-> bes'8-. f'8-. c''8-. | % 17
  f'8-> f'8-. f'8-. f''8-. f'8-> c''8-. f'8-. g'8-. | % 18
  f'8-> f'8-. f''8-. f'8-. f'8-> f'8-. c''8-. g'8-. | % 19
  f'8-> f'8-. f'8-. f''8-. f'8-> c''8-. f'8-. g'8-. | % 20
  f'8->\< f'8-. f''8-. f'8-. f'8-> f'8-. c''8-. g'8-. | % 21
  f'8-> f'8-. f'8-. f''8-. f'8-> c''8-. f'8-. g'8-. \breathe | % 22
  g'8-> g'8-. g''8-. g'8-. g'8-> g'8-. d'8-. a'8-. | % 23
  f''8->\! f''8-. f''8-. f''8-. f''8-> c''8-. f''8-. g''8-. | % 24
  \break
  \mark \default bes'8->\ff bes'8-. bes''8-. bes'8-. bes'8-> bes'8-. f'8-. c''8-. | % 25
  bes'8-> bes'8-. bes'8-. bes''8-. bes'8-> f'8-. bes'8-. c''8-. | % 26
  c''8-> c''8-. c'''8-. c''8-. c''8-> c''8-. g'8-. d''8-. | % 27
  f'8-> f'8-. f'8-. f''8-. f'8-> c''8-. f'8-. g'8-. \breathe | % 28
  g'8->\> g'8-. g''8-. g'8-. g'8-> g'8-. d'8-. a'8-. | % 29
  c''8-> c''8-. c''8-. c'''8-. c''8-> g'8-. c''8-. d''8-. | % 30
  f''8->^\markup { \italic "rit." } f''8-. f''8-. f''8-. f''8-> f''8-. c''8-. g''8-. | % 31
  bes'8->\!\mp bes'8-. bes'8-. bes''8-. bes'8-> f'8-. bes'8-. c''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 62 \mark \default f'1--\p | % 1
  bes'1-- | % 2
  g'1-- \breathe | % 3
  aes'1-- | % 4
  des''1-- | % 5
  bes'1-- \breathe | % 6
  c''1-- | % 7
  c''1-- | % 8
  \break
  \mark \default f'4-.\mp r4 c''4-. r4 | % 9
  bes'4-. r4 f'4-. r4 | % 10
  ees''4-. r4 bes'4-. r4 | % 11
  aes''4-. r4 ees''4-. r4 | % 12
  des'''4-.\< r4 aes''4-. r4 | % 13
  bes''4-. r4 f''4-. r4 | % 14
  c''4-. r4 g'4-. r4 | % 15
  c''4-.\! r4 g'4-. r4 | % 16
  \break
  \mark \default f'4--\mf aes'4-- c''4-- g'4-- | % 17
  bes'4-- f'4-- f'4-- c''4-- | % 18
  ees''4-- g''4-- bes'4-- f''4-- \breathe | % 19
  aes''4-- ees''4-- ees''4-- bes''4-- | % 20
  des'''4--\< f''4-- aes''4-- des'''4-- | % 21
  bes''4-- f''4-- f''4-- c'''4-- \breathe | % 22
  c''4-- e''4-- g'4-- des''4-- | % 23
  c''4--\! g'4-- g'4-- des''4-- | % 24
  \break
  \mark \default f'2--\f c''2-- \breathe | % 25
  bes'2-- f'2-- | % 26
  ees''2-- bes'2-- | % 27
  aes''2-- ees''2-- \breathe | % 28
  des'''2--\> aes''2-- | % 29
  bes''2-- f''2-- | % 30
  c''2--^\markup { \italic "rit." } g'2-- \breathe | % 31
  f''2--\!\mp c''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key aes \major \tempo "Alla marcia" 4 = 108 \mark \default aes''8-.\mf r8 ees''8-. r8 | % 1
  bes'8-. r8 f'8-. r8 | % 2
  ees'8-. r8 bes'8-. r8 | % 3
  aes'8-. r8 ees'8-. r8 | % 4
  ees''8-. r8 bes'8-. r8 | % 5
  f'8-. r8 c''8-. r8 | % 6
  ees''8-. r8 bes'8-. r8 | % 7
  aes'8-. r8 ees'8-. r8 | % 8
  \break
  \key c \major \mark \default c''8-.\f r8 g'8-. r8 | % 9
  d''8-. r8 a'8-. r8 | % 10
  g'8-. r8 d'8-. r8 | % 11
  c''8-. r8 g'8-. r8 | % 12
  e''8-.\< r8 b'8-. r8 | % 13
  f''8-. r8 c''8-. r8 | % 14
  c''8-. r8 g'8-. r8 | % 15
  c''8-.\! r8 g'8-. r8 | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 116 \mark \default ees''8-. r8 bes'8-. r8 | % 17
  f'8-. r8 c''8-. r8 | % 18
  ees'8-. r8 bes'8-. r8 | % 19
  aes'8-. r8 ees'8-. r8 | % 20
  ees'8-.\< r8 bes'8-. r8 | % 21
  aes'8-. r8 ees'8-. r8 | % 22
  des''8-. r8 aes'8-. r8 | % 23
  ees''8-.\! r8 bes'8-. r8 | % 24
  \break
  \mark \default des''8-.\ff r8 aes'8-. r8 | % 25
  aes'8-. r8 ees'8-. r8 | % 26
  ees''8-. r8 bes'8-. r8 | % 27
  f'8-. r8 c''8-. r8 | % 28
  des''8-.\> r8 aes'8-. r8 | % 29
  bes'8-. r8 f'8-. r8 | % 30
  ees''8-.^\markup { \italic "rit." } r8 bes'8-. r8 | % 31
  aes''8-.\!\mp r8 ees''8-. r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 84 \mark \default bes''1--\mp | % 1
  f''1-- | % 2
  ees''1-- | % 3
  f'1-- \breathe | % 4
  bes'1-- | % 5
  f'1-- | % 6
  ees'1-- | % 7
  f'1-- \breathe | % 8
  \break
  \mark \default bes''4-. r4 f''4-. r4 | % 9
  f''4-. r4 c''4-. r4 | % 10
  ees''4-. r4 bes'4-. r4 | % 11
  f'4-. r4 c''4-. r4 | % 12
  bes'4-.\< r4 f'4-. r4 | % 13
  f'4-. r4 c''4-. r4 | % 14
  ees'4-. r4 bes'4-. r4 | % 15
  f'4-.\! r4 c''4-. r4 | % 16
  \break
  \mark \default bes''4--\mf d''4-- f''4-- c'''4-- | % 17
  f''4-- c''4-- c''4-- g''4-- | % 18
  ees''4-- g''4-- bes'4-- f''4-- | % 19
  f'4-- c''4-- c''4-- g'4-- \breathe | % 20
  bes'4--\< d''4-- f'4-- c''4-- | % 21
  f'4-- c''4-- c''4-- g'4-- | % 22
  ees'4-- g'4-- bes'4-- f'4-- | % 23
  f'4--\! c''4-- c''4-- g'4-- \breathe | % 24
  \break
  \mark \default bes''2--\f f''2-- | % 25
  f''2-- c''2-- | % 26
  ees''2-- bes'2-- | % 27
  f'2-- c''2-- \breathe | % 28
  d'2--\> f'2-- | % 29
  ees'2-- bes'2-- | % 30
  f'2--^\markup { \italic "rit." } c''2-- | % 31
  bes'2--\!\mp f'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key c \minor \tempo "Jig tempo" 4. = 44 \mark \default c''4.--\mf g'4.-- r2. | % 1
  f''4.-- c''4.-- r2. | % 2
  g'4.-- d'4.-- r2. | % 3
  c''4.-- g'4.-- r2. | % 4
  g''4.-- d''4.-- r2. | % 5
  aes'4.-- ees'4.-- r2. | % 6
  g''4.-- d''4.-- r2. | % 7
  c''4.-- g'4.-- r2. | % 8
  \break
  \key g \minor \mark \default g'2.\mp g'4. g'4. | % 9
  c''4. c''4. c''4. c''4. \breathe | % 10
  d''2. d''4. d''4. | % 11
  g''4. g''4. g''4. g''4. \breathe | % 12
  d''2.\< d''4. d''4. | % 13
  ees'2. ees'4. ees'4. \breathe | % 14
  c''2. c''4. c''4. | % 15
  g'1.\! \breathe | % 16
  \break
  \key c \minor \tempo "Più mosso" 4. = 47 \mark \default g''4.--\f d''4.-- r2. | % 17
  aes'4.-- ees'4.-- r2. | % 18
  g''4.-- d''4.-- r2. | % 19
  c''4.-- g'4.-- r2. | % 20
  g'4.--\< d'4.-- r2. | % 21
  c''4.-- g'4.-- r2. | % 22
  f''4.-- c''4.-- r2. | % 23
  g''4.--\! d''4.-- r2. | % 24
  \break
  \mark \default f''4.--\mf c''4.-- r2. | % 25
  g'4.-- d'4.-- r2. | % 26
  g''4.-- d''4.-- r2. | % 27
  aes'4.-- ees'4.-- r2. | % 28
  f'4.--\> c''4.-- r2. | % 29
  bes'4.-- f'4.-- r2. | % 30
  g''4.--^\markup { \italic "rit." } d''4.-- r2. | % 31
  c''4.--\!\mp g'4.-- r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Easy swing" 4 = 114 \mark \default aes'4--\mf c''4-- ees'4-- bes'4-- | % 1
  ees'4-- bes'4-- ees''4-- f'4-- | % 2
  ees'4-- g'4-- bes'4-- f'4-- | % 3
  aes'4-- ees'4-- aes''4-- bes'4-- | % 4
  bes'4-- des''4-- f'4-- c''4-- \breathe | % 5
  ees''4-- bes'4-- ees''4-- f''4-- | % 6
  ees''4-- g''4-- bes'4-- f''4-- | % 7
  aes'4-- ees'4-- aes''4-- ees'4-- | % 8
  \break
  \mark \default bes'4--\mp des''4-- f'4-- c''4-- | % 9
  ees'4-- bes'4-- ees''4-- f'4-- \breathe | % 10
  ees'4-- g'4-- bes'4-- f'4-- | % 11
  f'4-- c''4-- f''4-- g'4-- | % 12
  bes'4--\< des''4-- f'4-- c''4-- | % 13
  ees'4-- bes'4-- ees''4-- f'4-- | % 14
  aes'4-- c''4-- ees'4-- bes'4-- \breathe | % 15
  ees'4--\! bes'4-- ees''4-- bes'4-- | % 16
  \break
  \key aes \major \mark \default aes''4--\f c'''4-- ees''4-- bes''4-- | % 17
  ees''4-- bes'4-- ees''4-- f''4-- | % 18
  aes''4-- c'''4-- ees''4-- bes''4-- | % 19
  ees''4-- bes'4-- ees''4-- f''4-- \breathe | % 20
  aes'4--\< c''4-- ees'4-- bes'4-- | % 21
  des''4-- aes'4-- des'''4-- ees''4-- | % 22
  bes'4-- des''4-- f'4-- c''4-- | % 23
  ees''4--\! bes'4-- ees''4-- bes'4-- | % 24
  \break
  \mark \default aes'4--\mf c''4-- ees'4-- bes'4-- \breathe | % 25
  des''4-- aes'4-- des'''4-- ees''4-- | % 26
  ees''4-- g''4-- bes'4-- f''4-- | % 27
  ees''4-- bes'4-- ees''4-- f''4-- | % 28
  f''4--\> aes''4-- c''4-- g''4-- | % 29
  bes'4-- f'4-- bes''4-- c''4-- \breathe | % 30
  ees''4--^\markup { \italic "rit." } g''4-- bes'4-- f''4-- | % 31
  aes'4--\!\mp ees'4-- aes''4-- ees'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key ees \major \tempo "Moderato" 4 = 60 \mark \default ees''1~--\p ees''4 | % 1
  bes'1~-- bes'4 | % 2
  c''1~-- c''4 \breathe | % 3
  g'1~-- g'4 | % 4
  aes'1~-- aes'4 | % 5
  ees'1~-- ees'4 \breathe | % 6
  aes'1~-- aes'4 | % 7
  bes'1~-- bes'4 | % 8
  \break
  \mark \default ees''4--\mp g''4-- bes'4-- f''4-- f''4-- \breathe | % 9
  bes'4-- f'4-- f'4-- c''4-- c''4-- | % 10
  c''4-- ees''4-- g'4-- d''4-- d''4-- | % 11
  g'4-- d'4-- d'4-- aes'4-- aes'4-- \breathe | % 12
  c''4--\< c''4-- ees''4-- d''4-- d''4-- | % 13
  ees''4-- bes'4-- bes'4-- f''4-- f''4-- | % 14
  c''4-- c''4-- ees''4-- d''4-- d''4-- \breathe | % 15
  bes'4--\! f'4-- f'4-- c''4-- c''4-- | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default ees''4--\mf g''4-- bes'4-- f''4-- f''4-- | % 17
  bes'4-- f'4-- f'4-- c''4-- c''4-- \breathe | % 18
  c''4-- ees''4-- g'4-- d''4-- d''4-- | % 19
  g'4-- d'4-- d'4-- aes'4-- aes'4-- | % 20
  c''4--\< c''4-- ees''4-- d''4-- d''4-- \breathe | % 21
  ees''4-- bes'4-- bes'4-- f''4-- f''4-- | % 22
  c''4-- c''4-- ees''4-- d''4-- d''4-- | % 23
  bes'4--\! f'4-- f'4-- c''4-- c''4-- \breathe | % 24
  \break
  \mark \default ees''4--\f g''4-- bes'4-- f''4-- f''4-- | % 25
  bes'4-- f'4-- f'4-- c''4-- c''4-- | % 26
  c''4-- ees''4-- g'4-- d''4-- d''4-- \breathe | % 27
  g''4-- d''4-- d''4-- aes''4-- aes''4-- | % 28
  aes'4--\> c''4-- ees'4-- bes'4-- bes'4-- | % 29
  ees'4-- bes'4-- bes'4-- f'4-- f'4-- \breathe | % 30
  bes'4--^\markup { \italic "rit." } d''4-- f'4-- c''4-- c''4-- | % 31
  ees'4--\!\mp bes'4-- bes'4-- f'4-- f'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Baritone Saxophone — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 88 \mark \default c'''1--\mp | % 1
  f''1-- | % 2
  bes'1-- | % 3
  g'1-- \breathe | % 4
  c''1-- | % 5
  f''1-- | % 6
  bes''1-- | % 7
  g''1-- \breathe | % 8
  \break
  \mark \default c'''4-. r4 g''4-. r4 | % 9
  f''4-. r4 c''4-. r4 | % 10
  bes'4-. r4 f'4-. r4 | % 11
  g'4-. r4 d'4-. r4 | % 12
  c''4-.\< r4 g'4-. r4 | % 13
  f''4-. r4 c''4-. r4 | % 14
  bes''4-. r4 f''4-. r4 | % 15
  g''4-.\! r4 d''4-. r4 | % 16
  \break
  \mark \default c'''4--\mf ees''4-- g''4-- c'''4-- | % 17
  f''4-- c''4-- c''4-- g''4-- | % 18
  bes'4-- d''4-- f'4-- c''4-- | % 19
  g'4-- d'4-- d'4-- aes'4-- \breathe | % 20
  c''4--\< ees''4-- g'4-- d''4-- | % 21
  f''4-- c''4-- c''4-- g''4-- | % 22
  bes''4-- d''4-- f''4-- c'''4-- | % 23
  g''4--\! d''4-- d''4-- aes''4-- \breathe | % 24
  \break
  \mark \default c'''2--\f g''2-- | % 25
  f''2-- c''2-- | % 26
  bes'2-- f'2-- | % 27
  g'2-- d'2-- \breathe | % 28
  c''2--\> g'2-- | % 29
  f''2-- c''2-- | % 30
  g''2--^\markup { \italic "rit." } d''2-- | % 31
  c'''2--\!\mp g''2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro maestoso" 2 = 54 \mark \default g'4\f g'2 g'4 | % 1
  f'4 f'4 f'2 | % 2
  d''4 d''2 d''4 | % 3
  g''4 g''4 g''2 | % 4
  ees''2. \breathe ees''4 | % 5
  f'4 f'4 f'2 | % 6
  d'4 d'2 d'4 | % 7
  g'1 | % 8
  \break
  \key bes \major \mark \default bes'2--\mp f'2-- | % 9
  c''2-- \breathe g'2-- | % 10
  f''2-- c''2-- | % 11
  bes''2-- f''2-- | % 12
  g''2--\< d''2-- | % 13
  f''2-- c''2-- | % 14
  bes''2-- \breathe f''2-- | % 15
  bes''2--\! f''2-- | % 16
  \break
  \key g \minor \tempo "Più mosso" 2 = 58 \mark \default g''4--\f bes''4-- d''4-- a''4-- | % 17
  d''4-- a'4-- a'4-- ees''4-- | % 18
  g''4-- bes''4-- d''4-- a''4-- | % 19
  c'''4-- g''4-- g''4-- c'''4-- \breathe | % 20
  d''4--\< fis''4-- a'4-- ees''4-- | % 21
  ees''4-- bes'4-- bes'4-- f''4-- | % 22
  c''4-- ees''4-- g'4-- d''4-- | % 23
  d''4--\! a'4-- a'4-- ees''4-- | % 24
  \break
  \mark \default g'4-.\ff r4 d'4-. r4 | % 25
  ees'4-. r4 bes'4-. r4 | % 26
  d'4-. r4 a'4-. r4 | % 27
  d'4-. r4 a'4-. r4 | % 28
  ees'4-.\> r4 bes'4-. r4 | % 29
  f'4-. r4 c''4-. r4 | % 30
  d'4-.^\markup { \italic "rit." } r4 a'4-. r4 | % 31
  g'4-.\!\mp r4 d'4-. r4 | % 32
 \bar "|." } }
 } }

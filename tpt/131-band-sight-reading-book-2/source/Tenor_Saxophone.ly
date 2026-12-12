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

\bookpart {  \header { title = "No. 1" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \major \tempo "Easy swing" 4 = 126 \mark \default r4 b'4-.\mf r4 b'4-. | % 1
  gis'4.-- gis'8-. r2 | % 2
  r4 gis'4-. r4 gis'4-. | % 3
  fis'4.-- fis'8-. r2 | % 4
  r4 gis'4-. r4 gis'4-. | % 5
  gis'4.-- gis'8-. r2 | % 6
  r4 fis'4-. r4 fis'4-. | % 7
  fis'4.-- fis'8-. r2 | % 8
  \break
  \key e \major \mark \default r4 b'4-.\mp r4 b'4-. | % 9
  cis''4.-- cis''8-. r2 | % 10
  r4 cis''4-. r4 cis''4-. | % 11
  e''4.-- e''8-. r2 | % 12
  r4 cis''4-.\< r4 cis''4-. | % 13
  cis''4.-- cis''8-. r2 | % 14
  r4 b'4-. r4 b'4-. | % 15
  b'4.--\! b'8-. r2 | % 16
  \break
  \key b \major \mark \default r4 fis''4-.\f r4 fis''4-. | % 17
  fis''4.-- fis''8-. r2 | % 18
  r4 dis''4-. r4 dis''4-. | % 19
  e''4.-- e''8-. r2 | % 20
  r4 dis''4-.\< r4 dis''4-. | % 21
  cis''4.-- cis''8-. r2 | % 22
  r4 dis''4-. r4 dis''4-. | % 23
  cis''4.--\! cis''8-. r2 | % 24
  \break
  \mark \default r4 gis''4-.\mf r4 gis''4-. | % 25
  fis''4.-- fis''8-. r2 | % 26
  r4 fis''4-. r4 fis''4-. | % 27
  fis''4.-- fis''8-. r2 | % 28
  r4 dis''4-.\> r4 dis''4-. | % 29
  e''4.-- e''8-. r2 | % 30
  r4 fis''4-.^\markup { \italic "rit." } r4 fis''4-. | % 31
  fis''4.--\!\mp fis''8-. r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \major \tempo "Tempo di valse" 4 = 114 \mark \default r4 fis'4-.\mp fis'4-. | % 1
  r4 g'4-. g'4-. | % 2
  r4 fis'4-. fis'4-. | % 3
  r4 g'4-. g'4-. | % 4
  r4 fis'4-. fis'4-. | % 5
  r4 a'4-. a'4-. | % 6
  r4 a'4-. a'4-. | % 7
  r4 a'4-. a'4-. | % 8
  \break
  \mark \default r4 a'4-.\mf a'4-. | % 9
  r4 a'4-. a'4-. | % 10
  r4 b'4-. b'4-. | % 11
  r4 g'4-. g'4-. | % 12
  r4 fis'4-.\< fis'4-. | % 13
  r4 g'4-. g'4-. | % 14
  r4 a'4-. a'4-. | % 15
  r4 a'4-.\! a'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default r4 fis'4-.\f fis'4-. | % 17
  r4 e'4-. e'4-. | % 18
  r4 e'4-. e'4-. | % 19
  r4 fis'4-. fis'4-. | % 20
  r4 fis'4-.\< fis'4-. | % 21
  r4 g'4-. g'4-. | % 22
  r4 g'4-. g'4-. | % 23
  r4 a'4-.\! a'4-. | % 24
  \break
  \mark \default d''4\mf d''2 | % 25
  d''2. | % 26
  b'2 b'4 | % 27
  b'2. | % 28
  b'2\> \breathe b'4 | % 29
  b'2 b'4 | % 30
  cis''2^\markup { \italic "rit." } cis''4 | % 31
  d''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key e \minor \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default g'2.--\mp | % 9
  a'2.-- | % 10
  a'2.-- \breathe | % 11
  g'2.-- | % 12
  g'2.--\< | % 13
  a'2.-- \breathe | % 14
  fis'2.-- | % 15
  fis'2.--\! | % 16
  \break
  \mark \default g'2.--\mf \breathe | % 17
  a'2.-- | % 18
  a'2.-- | % 19
  g'2.-- \breathe | % 20
  g'2.--\< | % 21
  a'2.-- | % 22
  fis'2.-- \breathe | % 23
  fis'2.--\! | % 24
  \break
  \mark \default g'2.--\f | % 25
  a'2.-- \breathe | % 26
  a'2.-- | % 27
  g'2.-- | % 28
  g'2.--\> \breathe | % 29
  a'2.-- | % 30
  fis'2.--^\markup { \italic "rit." } | % 31
  g'2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \major \tempo "Allegro maestoso" 2 = 52 \mark \default e''4\f e''4 e''4 e''4 | % 1
  e''2 e''2 | % 2
  e''4 e''4 e''2 | % 3
  e''2 \breathe e''2 | % 4
  fis''2. fis''4 | % 5
  fis''2 fis''2 | % 6
  fis''4. fis''4 fis''4. \breathe | % 7
  gis''1 | % 8
  \break
  \key b \major \mark \default fis''4--\mp fis''2-- fis''4-- | % 9
  fis''4-- fis''2-- fis''4-- | % 10
  e''4-- e''2-- \breathe e''4-- | % 11
  fis''4-- fis''2-- fis''4-- | % 12
  dis''4--\< dis''2-- dis''4-- | % 13
  dis''4-- dis''2-- dis''4-- | % 14
  dis''4-- dis''2-- \breathe dis''4-- | % 15
  dis''4--\! dis''2-- dis''4-- | % 16
  \break
  \key e \major \tempo "Più mosso" 2 = 56 \mark \default gis''1--\f | % 17
  a''1-- | % 18
  fis''1-- \breathe | % 19
  e''1-- | % 20
  e''1--\< | % 21
  e''1-- | % 22
  fis''1-- \breathe | % 23
  dis''1--\! | % 24
  \break
  \mark \default r4 e''4-.\ff r4 e''4-. | % 25
  r4 e''4-. r4 e''4-. | % 26
  r4 dis''4-. r4 dis''4-. | % 27
  r4 e''4-. r4 e''4-. | % 28
  r4 e''4-.\> r4 e''4-. | % 29
  r4 fis''4-. r4 fis''4-. | % 30
  r4 fis''4-.^\markup { \italic "rit." } r4 fis''4-. | % 31
  r4 gis''4-.\!\mp r4 gis''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key cis \minor \tempo "Allegretto" 4 = 86 \mark \default r4 e''2--\mp e''4-- | % 1
  r4 e''2-- e''4-- | % 2
  r4 fis''2-- fis''4-- | % 3
  r4 dis''2-- dis''4-- | % 4
  r4 e''2-- e''4-- | % 5
  r4 e''2-- e''4-- | % 6
  r4 fis''2-- fis''4-- | % 7
  r4 dis''2-- dis''4-- | % 8
  \break
  \mark \default r4 e''4-. r4 e''4-. | % 9
  r4 e''4-. r4 e''4-. | % 10
  r4 fis''4-. r4 fis''4-. | % 11
  r4 dis''4-. r4 dis''4-. | % 12
  r4 e''4-.\< r4 e''4-. | % 13
  r4 e''4-. r4 e''4-. | % 14
  r4 fis''4-. r4 fis''4-. | % 15
  r4 dis''4-.\! r4 dis''4-. | % 16
  \break
  \mark \default e''1--\mf | % 17
  e''1-- | % 18
  fis''1-- \breathe | % 19
  dis''1-- | % 20
  e''1--\< | % 21
  e''1-- \breathe | % 22
  fis''1-- | % 23
  dis''1--\! | % 24
  \break
  \mark \default e''4--\f e''2-- \breathe e''4-- | % 25
  e''4-- e''2-- e''4-- | % 26
  fis''4-- fis''2-- fis''4-- | % 27
  dis''4-- dis''2-- \breathe dis''4-- | % 28
  e''4--\> e''2-- e''4-- | % 29
  a''4-- a''2-- a''4-- | % 30
  gis''4--^\markup { \italic "rit." } gis''2-- \breathe gis''4-- | % 31
  gis''4--\!\mp gis''2-- gis''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Latin groove" 4 = 106 \mark \default r8 b'8-.\mf r8 b'8-. r8 b'8-. r8 b'8-. | % 1
  r8 a'8-. r8 a'8-. r4 a'4-. | % 2
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 3
  r8 b'8-. r8 b'8-. r4 b'4-. | % 4
  r8 b'8-. r8 b'8-. r8 b'8-. r8 b'8-. | % 5
  r8 c''8-. r8 c''8-. r4 c''4-. | % 6
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 7
  r8 b'8-. r8 b'8-. r4 b'4-. | % 8
  \break
  \mark \default r8 b'8-.\mp r8 b'8-. r8 b'8-. r8 b'8-. | % 9
  r8 b'8-. r8 b'8-. r4 b'4-. | % 10
  r8 b'8-. r8 b'8-. r8 b'8-. r8 b'8-. | % 11
  r8 g'8-. r8 g'8-. r4 g'4-. | % 12
  r8 g'8-.\< r8 g'8-. r8 g'8-. r8 g'8-. | % 13
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 14
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 15
  r8 fis'8-.\! r8 fis'8-. r4 fis'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default r8 b'8-.\mf r8 b'8-. r8 b'8-. r8 b'8-. | % 17
  r8 e''8-. r8 e''8-. r4 e''4-. | % 18
  r8 e''8-. r8 e''8-. r8 e''8-. r8 e''8-. | % 19
  r8 fis''8-. r8 fis''8-. r4 fis''4-. | % 20
  r8 g''8-.\< r8 g''8-. r8 g''8-. r8 g''8-. | % 21
  r8 g''8-. r8 g''8-. r4 g''4-. | % 22
  r8 a''8-. r8 a''8-. r8 a''8-. r8 a''8-. | % 23
  r8 fis''8-.\! r8 fis''8-. r4 fis''4-. | % 24
  \break
  \mark \default r8 b'8-.\f r8 b'8-. r8 b'8-. r8 b'8-. | % 25
  r8 a'8-. r8 a'8-. r4 a'4-. | % 26
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 27
  r8 b'8-. r8 b'8-. r4 b'4-. | % 28
  r8 c''8-.\> r8 c''8-. r8 c''8-. r8 c''8-. | % 29
  r8 c''8-. r8 c''8-. r4 c''4-. | % 30
  r8 a'8-.^\markup { \italic "rit." } r8 a'8-. r8 a'8-. r8 a'8-. | % 31
  r8 b'8-.\!\mp r8 b'8-. r4 b'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \major \tempo "Rock" 4 = 118 \mark \default r4 e''4->\mf r4 e''4-> | % 1
  r4 e''4-> r4 e''4-> | % 2
  r4 e''4-> r4 e''4-> | % 3
  r4 e''4-> r4 e''8-> e''8-> | % 4
  r4 e''4-> r4 e''4-> | % 5
  r4 e''4-> r4 e''4-> | % 6
  r4 e''4-> r4 e''4-> | % 7
  r4 cis''4-> r4 cis''8-> cis''8-> | % 8
  \break
  \key d \major \mark \default r4 e'4->\mp r4 e'4-> | % 9
  r4 fis'4-> r4 fis'4-> | % 10
  r4 g'4-> r4 g'4-> | % 11
  r4 g'4-> r4 g'8-> g'8-> | % 12
  r4 a'4->\< r4 a'4-> | % 13
  r4 a'4-> r4 a'4-> | % 14
  r4 a'4-> r4 a'4-> | % 15
  r4 a'4->\! r4 a'8-> a'8-> | % 16
  \break
  \key a \major \mark \default r4 e''4->\f r4 e''4-> | % 17
  r4 e''4-> r4 e''4-> | % 18
  r4 e''4-> r4 e''4-> | % 19
  r4 fis''4-> r4 fis''8-> fis''8-> | % 20
  r4 fis''4->\< r4 fis''4-> | % 21
  r4 fis''4-> r4 fis''4-> | % 22
  r4 fis''4-> r4 fis''4-> | % 23
  r4 gis''4->\! r4 gis''8-> gis''8-> | % 24
  \break
  \mark \default r4 cis''4->\ff r4 cis''4-> | % 25
  r4 b'4-> r4 b'4-> | % 26
  r4 b'4-> r4 b'4-> | % 27
  r4 b'4-> r4 b'8-> b'8-> | % 28
  r4 a'4->\> r4 a'4-> | % 29
  r4 b'4-> r4 b'4-> | % 30
  r4 b'4->^\markup { \italic "rit." } r4 b'4-> | % 31
  r4 cis''4->\!\mp r4 cis''8-> cis''8-> | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \minor \tempo "Moderato" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 fis'4-.\mp r4 fis'4-. | % 9
  r4 fis'4-. r4 fis'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 fis'4-.\< r4 fis'4-. | % 13
  r4 fis'4-. r4 fis'4-. | % 14
  r4 gis'4-. r4 gis'4-. | % 15
  r4 gis'4-.\! r4 gis'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default fis'1--\mf | % 17
  fis'1-- \breathe | % 18
  e'1-- | % 19
  e'1-- | % 20
  fis'1--\< \breathe | % 21
  fis'1-- | % 22
  gis'1-- | % 23
  gis'1--\! \breathe | % 24
  \break
  \mark \default fis'4--\f fis'2-- fis'4-- | % 25
  fis'4-- fis'2-- fis'4-- | % 26
  gis'4-- gis'2-- \breathe gis'4-- | % 27
  a'4-- a'2-- a'4-- | % 28
  fis'4--\> fis'2-- fis'4-- \breathe | % 29
  fis'4-- fis'2-- fis'4-- | % 30
  eis'4--^\markup { \italic "rit." } eis'2-- eis'4-- | % 31
  a'4--\!\mp a'2-- \breathe a'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \minor \tempo "Moderato" 4 = 84 \mark \default r4 fis'2--\mp fis'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 a'2-- a'4-- | % 3
  r4 ais'2-- ais'4-- | % 4
  r4 b'2-- b'4-- | % 5
  r4 b'2-- b'4-- | % 6
  r4 a'2-- a'4-- | % 7
  r4 ais'2-- ais'4-- | % 8
  \break
  \mark \default r4 fis'4-. r4 fis'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 ais'4-. r4 ais'4-. | % 12
  r4 b'4-.\< r4 b'4-. | % 13
  r4 b'4-. r4 b'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 ais'4-.\! r4 ais'4-. | % 16
  \break
  \mark \default fis'1--\mf | % 17
  g'1-- | % 18
  a'1-- \breathe | % 19
  ais'1-- | % 20
  b'1--\< | % 21
  b'1-- \breathe | % 22
  a'1-- | % 23
  ais'1--\! | % 24
  \break
  \mark \default d''4--\f d''2-- \breathe d''4-- | % 25
  e''4-- e''2-- e''4-- | % 26
  e''4-- e''2-- e''4-- | % 27
  fis''4-- fis''2-- \breathe fis''4-- | % 28
  fis''4--\> fis''2-- fis''4-- | % 29
  g''4-- g''2-- g''4-- | % 30
  fis''4--^\markup { \italic "rit." } fis''2-- \breathe fis''4-- | % 31
  fis''4--\!\mp fis''2-- fis''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Allegro moderato" 4 = 106 \mark \default b'4--\mf b'2-- b'4-- | % 1
  cis''4-- cis''2-- cis''4-- | % 2
  cis''4-- cis''2-- cis''4-- | % 3
  b'4-- b'2-- \breathe b'4-- | % 4
  b'4-- b'2-- b'4-- | % 5
  b'4-- b'2-- b'4-- | % 6
  b'4-- b'2-- b'4-- | % 7
  gis'4-- gis'2-- \breathe gis'4-- | % 8
  \break
  \key b \major \mark \default r4 fis''4-.\mp r4 fis''4-. | % 9
  r4 gis''4-. r4 gis''4-. | % 10
  r4 gis''4-. r4 gis''4-. | % 11
  r4 fis''4-. r4 fis''4-. | % 12
  r4 fis''4-.\< r4 fis''4-. | % 13
  r4 dis''4-. r4 dis''4-. | % 14
  r4 dis''4-. r4 dis''4-. | % 15
  r4 dis''4-.\! r4 dis''4-. | % 16
  \break
  \key e \major \tempo "Più mosso" 4 = 114 \mark \default e''4--\mf e''2-- e''4-- | % 17
  e''4-- e''2-- e''4-- | % 18
  gis''4-- gis''2-- gis''4-- | % 19
  gis''4-- gis''2-- \breathe gis''4-- | % 20
  e''4--\< e''2-- e''4-- | % 21
  e''4-- e''2-- e''4-- | % 22
  fis''4-- fis''2-- fis''4-- | % 23
  fis''4--\! fis''2-- \breathe fis''4-- | % 24
  \break
  \mark \default e''1--\f | % 25
  e''1-- | % 26
  e''1-- | % 27
  e''1-- \breathe | % 28
  e''1--\> | % 29
  fis''1-- | % 30
  fis''1--^\markup { \italic "rit." } | % 31
  gis''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key gis \minor \tempo "Moderato" 2 = 48 \mark \default b'2\f b'4 b'4 | % 1
  gis'4 gis'4 gis'2 | % 2
  ais'4 ais'4 ais'2 \breathe | % 3
  ais'2 ais'2 | % 4
  b'2 b'2 | % 5
  ais'2 ais'2 \breathe | % 6
  ais'2. ais'4 | % 7
  b'1 | % 8
  \break
  \key b \major \mark \default dis''4--\mp dis''2-- dis''4-- \breathe | % 9
  dis''4-- dis''2-- dis''4-- | % 10
  e''4-- e''2-- e''4-- | % 11
  fis''4-- fis''2-- fis''4-- \breathe | % 12
  fis''4--\< fis''2-- fis''4-- | % 13
  e''4-- e''2-- e''4-- | % 14
  dis''4-- dis''2-- dis''4-- \breathe | % 15
  dis''4--\! dis''2-- dis''4-- | % 16
  \break
  \key gis \minor \mark \default b'1--\f | % 17
  cis''1-- \breathe | % 18
  cis''1-- | % 19
  b'1-- | % 20
  b'1--\< \breathe | % 21
  cis''1-- | % 22
  cis''1-- | % 23
  ais'1--\! | % 24
  \break
  \mark \default r4 gis'4-.\ff r4 gis'4-. | % 25
  r4 gis'4-. r4 gis'4-. | % 26
  r4 ais'4-. r4 ais'4-. | % 27
  r4 gis'4-. r4 gis'4-. | % 28
  r4 gis'4-.\> r4 gis'4-. | % 29
  r4 gis'4-. r4 gis'4-. | % 30
  r4 ais'4-.^\markup { \italic "rit." } r4 ais'4-. | % 31
  r4 b'4-.\!\mp r4 b'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \major \tempo "Andante" 4 = 58 \mark \default r4 a'2--\p a'4-- | % 1
  r4 a'2-- a'4-- | % 2
  r4 a'2-- a'4-- | % 3
  r4 a'2-- a'4-- | % 4
  r4 a'2-- a'4-- | % 5
  r4 a'2-- a'4-- | % 6
  r4 a'2-- a'4-- | % 7
  r4 a'2-- a'4-- | % 8
  \break
  \mark \default r4 fis'4-.\mp r4 fis'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 g'4-. r4 g'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 fis'4-.\< r4 fis'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 a'4-.\! r4 a'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default e''1--\f | % 17
  fis''1-- \breathe | % 18
  g''1-- | % 19
  e''1-- \breathe | % 20
  e''1--\< | % 21
  fis''1-- \breathe | % 22
  g''1-- | % 23
  a''1--\! \breathe | % 24
  \break
  \mark \default a'2.\mf a'4 | % 25
  a'2. a'4 \breathe | % 26
  a'2. a'4 | % 27
  a'2. a'4 \breathe | % 28
  b'2\> b'4 b'4 | % 29
  b'2 b'4 b'4 \breathe | % 30
  a'2.^\markup { \italic "rit." } a'4 | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Andante" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 gis'4-.\mp r4 gis'4-. | % 9
  r4 fis'4-. r4 fis'4-. | % 10
  r4 gis'4-. r4 gis'4-. | % 11
  r4 gis'4-. r4 gis'4-. | % 12
  r4 e'4-.\< r4 e'4-. | % 13
  r4 e'4-. r4 e'4-. | % 14
  r4 e'4-. r4 e'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \mark \default gis'1--\mf | % 17
  fis'1-- \breathe | % 18
  gis'1-- | % 19
  gis'1-- \breathe | % 20
  e'1--\< | % 21
  e'1-- \breathe | % 22
  e'1-- | % 23
  fis'1--\! \breathe | % 24
  \break
  \mark \default gis''4--\f gis''2-- gis''4-- | % 25
  fis''4-- fis''2-- fis''4-- \breathe | % 26
  e''4-- e''2-- e''4-- | % 27
  dis''4-- dis''2-- dis''4-- \breathe | % 28
  e''4--\> e''2-- e''4-- | % 29
  e''4-- e''2-- e''4-- \breathe | % 30
  fis''4--^\markup { \italic "rit." } fis''2-- fis''4-- | % 31
  gis''4--\!\mp gis''2-- gis''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \minor \tempo "Straight eighths" 4 = 124 \mark \default r4 e''4->\mf r4 e''4-> | % 1
  r4 e''4-> r4 e''4-> | % 2
  r4 a''4-> r4 a''4-> | % 3
  r4 gis''4-> r4 gis''8-> gis''8-> | % 4
  r4 e''4-> r4 e''4-> | % 5
  r4 fis''4-> r4 fis''4-> | % 6
  r4 dis''4-> r4 dis''4-> | % 7
  r4 e''4-> r4 e''8-> e''8-> | % 8
  \break
  \key e \major \mark \default r4 b'4->\mp r4 b'4-> | % 9
  r4 b'4-> r4 b'4-> | % 10
  r4 b'4-> r4 b'4-> | % 11
  r4 gis'4-> r4 gis'8-> gis'8-> | % 12
  r4 cis''4->\< r4 cis''4-> | % 13
  r4 cis''4-> r4 cis''4-> | % 14
  r4 gis'4-> r4 gis'4-> | % 15
  r4 gis'4->\! r4 gis'8-> gis'8-> | % 16
  \break
  \key cis \minor \tempo "Più mosso" 4 = 133 \mark \default r4 gis'4->\f r4 gis'4-> | % 17
  r4 gis'4-> r4 gis'4-> | % 18
  r4 a'4-> r4 a'4-> | % 19
  r4 a'4-> r4 a'8-> a'8-> | % 20
  r4 b'4->\< r4 b'4-> | % 21
  r4 b'4-> r4 b'4-> | % 22
  r4 cis''4-> r4 cis''4-> | % 23
  r4 bis'4->\! r4 bis'8-> bis'8-> | % 24
  \break
  \mark \default r4 cis''4->\ff r4 cis''4-> | % 25
  r4 cis''4-> r4 cis''4-> | % 26
  r4 b'4-> r4 b'4-> | % 27
  r4 b'4-> r4 b'8-> b'8-> | % 28
  r4 a'4->\> r4 a'4-> | % 29
  r4 a'4-> r4 a'4-> | % 30
  r4 gis'4->^\markup { \italic "rit." } r4 gis'4-> | % 31
  r4 gis'4->\!\mp r4 gis'8-> gis'8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \minor \tempo "Moderato" 4 = 86 \mark \default r4 cis''2--\mp cis''4-- | % 1
  r4 d''2-- d''4-- | % 2
  r4 e''2-- e''4-- | % 3
  r4 eis''2-- eis''4-- | % 4
  r4 fis''2-- fis''4-- | % 5
  r4 fis''2-- fis''4-- | % 6
  r4 gis''2-- gis''4-- | % 7
  r4 gis''2-- gis''4-- | % 8
  \break
  \mark \default r4 cis''4-. r4 cis''4-. | % 9
  r4 d''4-. r4 d''4-. | % 10
  r4 e''4-. r4 e''4-. | % 11
  r4 eis''4-. r4 eis''4-. | % 12
  r4 fis''4-.\< r4 fis''4-. | % 13
  r4 fis''4-. r4 fis''4-. | % 14
  r4 gis''4-. r4 gis''4-. | % 15
  r4 gis''4-.\! r4 gis''4-. | % 16
  \break
  \mark \default cis''1--\mf | % 17
  d''1-- | % 18
  e''1-- \breathe | % 19
  eis''1-- | % 20
  fis''1--\< | % 21
  fis''1-- | % 22
  gis''1-- \breathe | % 23
  gis''1--\! | % 24
  \break
  \mark \default fis'4--\f fis'2-- fis'4-- | % 25
  fis'4-- fis'2-- fis'4-- | % 26
  gis'4-- gis'2-- \breathe gis'4-- | % 27
  gis'4-- gis'2-- gis'4-- | % 28
  a'4--\> a'2-- a'4-- | % 29
  b'4-- b'2-- b'4-- \breathe | % 30
  gis'4--^\markup { \italic "rit." } gis'2-- gis'4-- | % 31
  a'4--\!\mp a'2-- a'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key b \major \tempo "Alla marcia" 4 = 106 \mark \default r8 fis''8-.\mf r8 fis''8-. | % 1
  r8 fis''8-. r8 fis''8-. | % 2
  r8 gis''8-. r8 gis''8-. | % 3
  r8 e''8-. r8 e''8-. | % 4
  r8 dis''8-. r8 dis''8-. | % 5
  r8 cis''8-. r8 cis''8-. | % 6
  r8 cis''8-. r8 cis''8-. | % 7
  r8 dis''8-. r8 dis''8-. | % 8
  \break
  \mark \default r8 fis'8-.\f r8 fis'8-. | % 9
  r8 fis'8-. r8 fis'8-. | % 10
  r8 gis'8-. r8 gis'8-. | % 11
  r8 fis'8-. r8 fis'8-. | % 12
  r8 fis'8-.\< r8 fis'8-. | % 13
  r8 gis'8-. r8 gis'8-. | % 14
  r8 gis'8-. r8 gis'8-. | % 15
  r8 ais'8-.\! r8 ais'8-. | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default r8 ais'8-. r8 ais'8-. | % 17
  r8 b'8-. r8 b'8-. | % 18
  r8 b'8-. r8 b'8-. | % 19
  r8 b'8-. r8 b'8-. | % 20
  r8 gis'8-.\< r8 gis'8-. | % 21
  r8 gis'8-. r8 gis'8-. | % 22
  r8 gis'8-. r8 gis'8-. | % 23
  r8 ais'8-.\! r8 ais'8-. | % 24
  \break
  \mark \default r8 fis'8-.\ff r8 fis'8-. | % 25
  r8 fis'8-. r8 fis'8-. | % 26
  r8 gis'8-. r8 gis'8-. | % 27
  r8 gis'8-. r8 gis'8-. | % 28
  r8 gis'8-.\> r8 gis'8-. | % 29
  r8 gis'8-. r8 gis'8-. | % 30
  r8 ais'8-.^\markup { \italic "rit." } r8 ais'8-. | % 31
  r8 b'8-.\!\mp r8 b'8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Vivace" 4 = 110 \mark \default ais'4--\mf ais'2-- ais'4-- | % 1
  b'4-- b'2-- b'4-- | % 2
  b'4-- b'2-- b'4-- | % 3
  cis''4-- cis''2-- cis''4-- | % 4
  cis''4-- cis''2-- \breathe cis''4-- | % 5
  b'4-- b'2-- b'4-- | % 6
  cis''4-- cis''2-- cis''4-- | % 7
  cis''4-- cis''2-- cis''4-- | % 8
  \break
  \key b \major \mark \default r4 dis''4-.\mp r4 dis''4-. | % 9
  r4 gis''4-. r4 gis''4-. | % 10
  r4 gis''4-. r4 gis''4-. | % 11
  r4 dis''4-. r4 dis''4-. | % 12
  r4 dis''4-.\< r4 dis''4-. | % 13
  r4 e''4-. r4 e''4-. | % 14
  r4 e''4-. r4 e''4-. | % 15
  r4 dis''4-.\! r4 dis''4-. | % 16
  \break
  \key fis \major \mark \default ais'4--\mf ais'2-- ais'4-- | % 17
  b'4-- b'2-- b'4-- | % 18
  cis''4-- cis''2-- cis''4-- | % 19
  cis''4-- cis''2-- cis''4-- \breathe | % 20
  b'4--\< b'2-- b'4-- | % 21
  b'4-- b'2-- b'4-- | % 22
  b'4-- b'2-- b'4-- | % 23
  cis''4--\! cis''2-- cis''4-- | % 24
  \break
  \mark \default fis'1--\f \breathe | % 25
  fis'1-- | % 26
  gis'1-- | % 27
  gis'1-- | % 28
  fis'1--\> | % 29
  gis'1-- \breathe | % 30
  gis'1--^\markup { \italic "rit." } | % 31
  ais'1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key a \major \tempo "Adagio" 4 = 72 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default cis''2.--\mp | % 9
  b'2.-- | % 10
  a'2.-- | % 11
  gis'2.-- \breathe | % 12
  fis'2.--\< | % 13
  e'2.-- | % 14
  fis'2.-- | % 15
  gis'2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default cis''2.--\mf | % 17
  b'2.-- | % 18
  a'2.-- | % 19
  gis'2.-- \breathe | % 20
  fis'2.--\< | % 21
  e'2.-- | % 22
  fis'2.-- | % 23
  gis'2.--\! \breathe | % 24
  \break
  \mark \default a'2.--\f | % 25
  b'2.-- | % 26
  cis''2.-- | % 27
  cis''2.-- \breathe | % 28
  a'2.--\> | % 29
  a'2.-- | % 30
  gis'2.--^\markup { \italic "rit." } | % 31
  a'2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Allegro" 4 = 80 \mark \default r4 fis'2--\mp fis'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 e'2-- e'4-- | % 3
  r4 fis'2-- fis'4-- | % 4
  r4 fis'2-- fis'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 a'2-- a'4-- | % 7
  r4 ais'2-- ais'4-- | % 8
  \break
  \mark \default r4 fis'4-. r4 fis'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 fis'4-. r4 fis'4-. | % 12
  r4 fis'4-.\< r4 fis'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 ais'4-.\! r4 ais'4-. | % 16
  \break
  \mark \default fis'1--\mf | % 17
  g'1-- | % 18
  e'1-- \breathe | % 19
  fis'1-- | % 20
  fis'1--\< | % 21
  g'1-- \breathe | % 22
  a'1-- | % 23
  ais'1--\! | % 24
  \break
  \mark \default fis'4--\f fis'2-- fis'4-- \breathe | % 25
  g'4-- g'2-- g'4-- | % 26
  e'4-- e'2-- e'4-- | % 27
  fis'4-- fis'2-- fis'4-- \breathe | % 28
  fis'4--\> fis'2-- fis'4-- | % 29
  g'4-- g'2-- g'4-- | % 30
  fis'4--^\markup { \italic "rit." } fis'2-- fis'4-- \breathe | % 31
  fis'4--\!\mp fis'2-- fis'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key b \major \tempo "Tempo di valse" 4 = 108 \mark \default r4 fis''4-.\mp fis''4-. | % 1
  r4 fis''4-. fis''4-. | % 2
  r4 fis''4-. fis''4-. | % 3
  r4 dis''4-. dis''4-. | % 4
  r4 dis''4-. dis''4-. | % 5
  r4 e''4-. e''4-. | % 6
  r4 fis''4-. fis''4-. | % 7
  r4 dis''4-. dis''4-. | % 8
  \break
  \key fis \major \mark \default r4 cis''4-.\mf cis''4-. | % 9
  r4 cis''4-. cis''4-. | % 10
  r4 cis''4-. cis''4-. | % 11
  r4 ais'4-. ais'4-. | % 12
  r4 ais'4-.\< ais'4-. | % 13
  r4 cis''4-. cis''4-. | % 14
  r4 ais'4-. ais'4-. | % 15
  r4 ais'4-.\! ais'4-. | % 16
  \break
  \key b \major \tempo "Più mosso" 4 = 116 \mark \default r4 fis'4-.\f fis'4-. | % 17
  r4 fis'4-. fis'4-. | % 18
  r4 gis'4-. gis'4-. | % 19
  r4 gis'4-. gis'4-. | % 20
  r4 gis'4-.\< gis'4-. | % 21
  r4 fis'4-. fis'4-. | % 22
  r4 dis'4-. dis'4-. | % 23
  r4 fis'4-.\! fis'4-. | % 24
  \break
  \mark \default dis''2.\mf | % 25
  dis''4 dis''2 | % 26
  cis''4 cis''4 cis''4 | % 27
  dis''4 dis''2 | % 28
  e''2.\> | % 29
  e''2. \breathe | % 30
  cis''2^\markup { \italic "rit." } cis''4 | % 31
  dis''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \minor \tempo "Driving rock" 4 = 112 \mark \default r4 cis''4->\mf r4 cis''4-> | % 1
  r4 a'4-> r4 a'4-> | % 2
  r4 a'4-> r4 a'4-> | % 3
  r4 gis'4-> r4 gis'8-> gis'8-> | % 4
  r4 gis'4-> r4 gis'4-> | % 5
  r4 fis'4-> r4 fis'4-> | % 6
  r4 dis'4-> r4 dis'4-> | % 7
  r4 e'4-> r4 e'8-> e'8-> | % 8
  \break
  \key e \major \mark \default r4 gis'4->\mp r4 gis'4-> | % 9
  r4 a'4-> r4 a'4-> | % 10
  r4 gis'4-> r4 gis'4-> | % 11
  r4 a'4-> r4 a'8-> a'8-> | % 12
  r4 gis'4->\< r4 gis'4-> | % 13
  r4 gis'4-> r4 gis'4-> | % 14
  r4 a'4-> r4 a'4-> | % 15
  r4 gis'4->\! r4 gis'8-> gis'8-> | % 16
  \break
  \key cis \minor \mark \default r4 e''4->\f r4 e''4-> | % 17
  r4 dis''4-> r4 dis''4-> | % 18
  r4 fis''4-> r4 fis''4-> | % 19
  r4 e''4-> r4 e''8-> e''8-> | % 20
  r4 e''4->\< r4 e''4-> | % 21
  r4 dis''4-> r4 dis''4-> | % 22
  r4 fis''4-> r4 fis''4-> | % 23
  r4 dis''4->\! r4 dis''8-> dis''8-> | % 24
  \break
  \mark \default r4 gis''4->\ff r4 gis''4-> | % 25
  r4 fis''4-> r4 fis''4-> | % 26
  r4 fis''4-> r4 fis''4-> | % 27
  r4 fis''4-> r4 fis''8-> fis''8-> | % 28
  r4 e''4->\> r4 e''4-> | % 29
  r4 dis''4-> r4 dis''4-> | % 30
  r4 fis''4->^\markup { \italic "rit." } r4 fis''4-> | % 31
  r4 e''4->\!\mp r4 e''8-> e''8-> | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key fis \major \tempo "Adagio" 4 = 54 \mark \default r4 fis'2--\pp | % 1
  r4 fis'2-- | % 2
  r4 gis'2-- | % 3
  r4 gis'2-- | % 4
  r4 ais'2-- | % 5
  r4 ais'2-- | % 6
  r4 b'2-- | % 7
  r4 ais'2-- | % 8
  \break
  \mark \default r4 b'4-.\p b'4-. | % 9
  r4 b'4-. b'4-. | % 10
  r4 b'4-. b'4-. | % 11
  r4 ais'4-. ais'4-. | % 12
  r4 b'4-.\< b'4-. | % 13
  r4 b'4-. b'4-. | % 14
  r4 ais'4-. ais'4-. | % 15
  r4 b'4-.\! b'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 58 \mark \default r4 ais'4-.\mp r4 | % 17
  r4 b'4-. r4 | % 18
  r4 cis''4-. r4 | % 19
  r4 cis''4-. r4 | % 20
  r4 cis''4-.\< r4 | % 21
  r4 dis''4-. r4 | % 22
  r4 dis''4-. r4 | % 23
  r4 eis''4-.\! r4 | % 24
  \break
  \mark \default r4 ais'2--\p | % 25
  r4 b'2-- | % 26
  r4 b'2-- | % 27
  r4 b'2-- | % 28
  r4 ais'2--\> | % 29
  r4 gis'2-- | % 30
  r4 gis'2--^\markup { \italic "rit." } | % 31
  r4 ais'2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key cis \major \tempo "Moderato" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default cis''2.--\mp | % 9
  bis'2.-- | % 10
  ais'2.-- | % 11
  gis'2.-- \breathe | % 12
  ais'2.--\< | % 13
  gis'2.-- | % 14
  ais'2.-- | % 15
  gis'2.--\! \breathe | % 16
  \break
  \mark \default cis''2.--\mf | % 17
  bis'2.-- | % 18
  ais'2.-- | % 19
  gis'2.-- \breathe | % 20
  ais'2.--\< | % 21
  gis'2.-- | % 22
  ais'2.-- | % 23
  gis'2.--\! \breathe | % 24
  \break
  \mark \default cis''2.--\f | % 25
  bis'2.-- | % 26
  cis''2.-- | % 27
  bis'2.-- \breathe | % 28
  cis''2.--\> | % 29
  cis''2.-- | % 30
  bis'2.--^\markup { \italic "rit." } | % 31
  cis''2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Allegretto" 4 = 96 \mark \default gis'4--\mf gis'2-- gis'4-- | % 1
  gis'4-- gis'2-- gis'4-- | % 2
  a'4-- a'2-- a'4-- | % 3
  a'4-- a'2-- \breathe a'4-- | % 4
  a'4-- a'2-- a'4-- | % 5
  b'4-- b'2-- b'4-- | % 6
  b'4-- b'2-- b'4-- | % 7
  gis'4-- gis'2-- \breathe gis'4-- | % 8
  \break
  \key b \major \mark \default r4 fis'4-.\mp r4 fis'4-. | % 9
  r4 gis'4-. r4 gis'4-. | % 10
  r4 gis'4-. r4 gis'4-. | % 11
  r4 ais'4-. r4 ais'4-. | % 12
  r4 b'4-.\< r4 b'4-. | % 13
  r4 ais'4-. r4 ais'4-. | % 14
  r4 b'4-. r4 b'4-. | % 15
  r4 b'4-.\! r4 b'4-. | % 16
  \break
  \key e \major \tempo "Più mosso" 4 = 103 \mark \default a''4--\mf a''2-- a''4-- | % 17
  gis''4-- gis''2-- gis''4-- | % 18
  dis''4-- dis''2-- dis''4-- | % 19
  e''4-- e''2-- \breathe e''4-- | % 20
  dis''4--\< dis''2-- dis''4-- | % 21
  e''4-- e''2-- e''4-- | % 22
  cis''4-- cis''2-- cis''4-- | % 23
  dis''4--\! dis''2-- \breathe dis''4-- | % 24
  \break
  \mark \default gis'1--\f | % 25
  a'1-- | % 26
  fis'1-- | % 27
  fis'1-- \breathe | % 28
  e'1--\> | % 29
  fis'1-- | % 30
  fis'1--^\markup { \italic "rit." } | % 31
  gis'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key fis \minor \tempo "Allegro" 4 = 82 \mark \default r4 a'2--\mp a'4-- | % 1
  r4 fis'2-- fis'4-- | % 2
  r4 fis'2-- fis'4-- | % 3
  r4 eis'2-- eis'4-- | % 4
  r4 fis'2-- fis'4-- | % 5
  r4 fis'2-- fis'4-- | % 6
  r4 fis'2-- fis'4-- | % 7
  r4 gis'2-- gis'4-- | % 8
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 9
  r4 fis'4-. r4 fis'4-. | % 10
  r4 fis'4-. r4 fis'4-. | % 11
  r4 eis'4-. r4 eis'4-. | % 12
  r4 fis'4-.\< r4 fis'4-. | % 13
  r4 fis'4-. r4 fis'4-. | % 14
  r4 fis'4-. r4 fis'4-. | % 15
  r4 gis'4-.\! r4 gis'4-. | % 16
  \break
  \mark \default a'1--\mf | % 17
  fis'1-- | % 18
  fis'1-- \breathe | % 19
  eis'1-- | % 20
  fis'1--\< | % 21
  fis'1-- | % 22
  fis'1-- \breathe | % 23
  gis'1--\! | % 24
  \break
  \mark \default cis''4--\f cis''2-- cis''4-- | % 25
  d''4-- d''2-- d''4-- | % 26
  d''4-- d''2-- \breathe d''4-- | % 27
  cis''4-- cis''2-- cis''4-- | % 28
  cis''4--\> cis''2-- cis''4-- | % 29
  b'4-- b'2-- b'4-- \breathe | % 30
  gis'4--^\markup { \italic "rit." } gis'2-- gis'4-- | % 31
  a'4--\!\mp a'2-- a'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 110 \mark \default r4 ais'4-.\mf r4 ais'4-. | % 1
  b'4.-- b'8-. r2 | % 2
  r4 b'4-. r4 b'4-. | % 3
  b'4.-- b'8-. r2 | % 4
  r4 ais'4-. r4 ais'4-. | % 5
  b'4.-- b'8-. r2 | % 6
  r4 b'4-. r4 b'4-. | % 7
  ais'4.-- ais'8-. r2 | % 8
  \break
  \mark \default r4 cis''4-.\mp r4 cis''4-. | % 9
  cis''4.-- cis''8-. r2 | % 10
  r4 cis''4-. r4 cis''4-. | % 11
  cis''4.-- cis''8-. r2 | % 12
  r4 b'4-.\< r4 b'4-. | % 13
  ais'4.-- ais'8-. r2 | % 14
  r4 b'4-. r4 b'4-. | % 15
  cis''4.--\! cis''8-. r2 | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default r4 ais'4-.\f r4 ais'4-. | % 17
  b'4.-- b'8-. r2 | % 18
  r4 gis'4-. r4 gis'4-. | % 19
  fis'4.-- fis'8-. r2 | % 20
  r4 fis'4-.\< r4 fis'4-. | % 21
  b'4.-- b'8-. r2 | % 22
  r4 b'4-. r4 b'4-. | % 23
  cis''4.--\! cis''8-. r2 | % 24
  \break
  \mark \default r4 ais'4-.\mf r4 ais'4-. | % 25
  b'4.-- b'8-. r2 | % 26
  r4 b'4-. r4 b'4-. | % 27
  b'4.-- b'8-. r2 | % 28
  r4 ais'4-.\> r4 ais'4-. | % 29
  gis'4.-- gis'8-. r2 | % 30
  r4 gis'4-.^\markup { \italic "rit." } r4 gis'4-. | % 31
  ais'4.--\!\mp ais'8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key dis \minor \tempo "Waltz" 4 = 110 \mark \default r4 ais'4-.\mp ais'4-. | % 1
  r4 b'4-. b'4-. | % 2
  r4 b'4-. b'4-. | % 3
  r4 ais'4-. ais'4-. | % 4
  r4 gis'4-. gis'4-. | % 5
  r4 fis'4-. fis'4-. | % 6
  r4 eis'4-. eis'4-. | % 7
  r4 fis'4-. fis'4-. | % 8
  \break
  \key fis \major \mark \default r4 ais'4-.\mf ais'4-. | % 9
  r4 ais'4-. ais'4-. | % 10
  r4 b'4-. b'4-. | % 11
  r4 cis''4-. cis''4-. | % 12
  r4 cis''4-.\< cis''4-. | % 13
  r4 b'4-. b'4-. | % 14
  r4 ais'4-. ais'4-. | % 15
  r4 ais'4-.\! ais'4-. | % 16
  \break
  \key dis \minor \mark \default r4 fis'4-.\f fis'4-. | % 17
  r4 gis'4-. gis'4-. | % 18
  r4 gis'4-. gis'4-. | % 19
  r4 fis'4-. fis'4-. | % 20
  r4 fis'4-.\< fis'4-. | % 21
  r4 gis'4-. gis'4-. | % 22
  r4 gis'4-. gis'4-. | % 23
  r4 eis'4-.\! eis'4-. | % 24
  \break
  \mark \default gis'4\mf gis'2 | % 25
  fis'4 fis'2 | % 26
  gis'2 gis'4 | % 27
  gis'4 gis'2 | % 28
  fis'4.\> fis'4. \breathe | % 29
  eis'4. eis'4. | % 30
  gis'2^\markup { \italic "rit." } gis'4 | % 31
  fis'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \major \tempo "Andante" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 a'4-.\mp r4 a'4-. | % 9
  r4 a'4-. r4 a'4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 gis'4-. r4 gis'4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 a'4-. r4 a'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 b'4-.\! r4 b'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default a'1--\mf | % 17
  a'1-- | % 18
  a'1-- \breathe | % 19
  gis'1-- | % 20
  a'1--\< | % 21
  a'1-- \breathe | % 22
  a'1-- | % 23
  b'1--\! | % 24
  \break
  \mark \default cis''4--\f cis''2-- \breathe cis''4-- | % 25
  cis''4-- cis''2-- cis''4-- | % 26
  d''4-- d''2-- d''4-- | % 27
  b'4-- b'2-- \breathe b'4-- | % 28
  a'4--\> a'2-- a'4-- | % 29
  a'4-- a'2-- a'4-- | % 30
  b'4--^\markup { \italic "rit." } b'2-- \breathe b'4-- | % 31
  cis''4--\!\mp cis''2-- cis''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \major \tempo "Allegretto" 4 = 98 \mark \default r4 fis'2--\mp fis'4-- | % 1
  r4 fis'2-- fis'4-- | % 2
  r4 b'2-- b'4-- | % 3
  r4 ais'2-- ais'4-- | % 4
  r4 b'2-- b'4-- | % 5
  r4 ais'2-- ais'4-- | % 6
  r4 b'2-- b'4-- | % 7
  r4 ais'2-- ais'4-- | % 8
  \break
  \mark \default r4 fis'4-. r4 fis'4-. | % 9
  r4 fis'4-. r4 fis'4-. | % 10
  r4 b'4-. r4 b'4-. | % 11
  r4 ais'4-. r4 ais'4-. | % 12
  r4 b'4-.\< r4 b'4-. | % 13
  r4 ais'4-. r4 ais'4-. | % 14
  r4 b'4-. r4 b'4-. | % 15
  r4 ais'4-.\! r4 ais'4-. | % 16
  \break
  \mark \default fis'1--\mf | % 17
  fis'1-- | % 18
  b'1-- | % 19
  ais'1-- \breathe | % 20
  b'1--\< | % 21
  ais'1-- | % 22
  b'1-- | % 23
  ais'1--\! \breathe | % 24
  \break
  \mark \default fis'4--\f fis'2-- fis'4-- | % 25
  fis'4-- fis'2-- fis'4-- | % 26
  b'4-- b'2-- b'4-- | % 27
  ais'4-- ais'2-- \breathe ais'4-- | % 28
  b'4--\> b'2-- b'4-- | % 29
  b'4-- b'2-- b'4-- | % 30
  ais'4--^\markup { \italic "rit." } ais'2-- ais'4-- | % 31
  b'4--\!\mp b'2-- \breathe b'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Andante" 4 = 74 \mark \default r4 dis''2--\p dis''4-- | % 1
  r4 dis''2-- dis''4-- | % 2
  r4 e''2-- e''4-- | % 3
  r4 cis''2-- cis''4-- | % 4
  r4 dis''2-- dis''4-- | % 5
  r4 dis''2-- dis''4-- | % 6
  r4 cis''2-- cis''4-- | % 7
  r4 b'2-- b'4-- | % 8
  \break
  \key b \major \mark \default r4 dis''4-.\mp r4 dis''4-. | % 9
  r4 e''4-. r4 e''4-. | % 10
  r4 e''4-. r4 e''4-. | % 11
  r4 e''4-. r4 e''4-. | % 12
  r4 dis''4-.\< r4 dis''4-. | % 13
  r4 fis''4-. r4 fis''4-. | % 14
  r4 fis''4-. r4 fis''4-. | % 15
  r4 fis''4-.\! r4 fis''4-. | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4 = 79 \mark \default ais'1--\f | % 17
  ais'1-- | % 18
  gis'1-- \breathe | % 19
  gis'1-- | % 20
  ais'1--\< | % 21
  b'1-- \breathe | % 22
  gis'1-- | % 23
  fisis'1--\! | % 24
  \break
  \mark \default dis''4\mf dis''4 dis''2 \breathe | % 25
  dis''4 dis''4 dis''4 dis''4 | % 26
  dis''2 dis''4 dis''4 | % 27
  b'2. b'4 \breathe | % 28
  cis''2.\> cis''4 | % 29
  cis''2. cis''4 | % 30
  cis''2.^\markup { \italic "rit." } cis''4 \breathe | % 31
  b'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \minor \tempo "Allegro moderato" 4 = 100 \mark \default gis''4--\mf gis''2-- gis''4-- | % 1
  fis''4-- fis''2-- fis''4-- | % 2
  fis''4-- fis''2-- fis''4-- | % 3
  e''4-- e''2-- e''4-- \breathe | % 4
  fis''4-- fis''2-- fis''4-- | % 5
  fis''4-- fis''2-- fis''4-- | % 6
  fis''4-- fis''2-- fis''4-- | % 7
  e''4-- e''2-- e''4-- | % 8
  \break
  \key e \major \mark \default r4 gis''4-.\mp r4 gis''4-. | % 9
  r4 fis''4-. r4 fis''4-. | % 10
  r4 dis''4-. r4 dis''4-. | % 11
  r4 e''4-. r4 e''4-. | % 12
  r4 e''4-.\< r4 e''4-. | % 13
  r4 dis''4-. r4 dis''4-. | % 14
  r4 e''4-. r4 e''4-. | % 15
  r4 e''4-.\! r4 e''4-. | % 16
  \break
  \key cis \minor \mark \default a'4--\mf a'2-- a'4-- | % 17
  gis'4-- gis'2-- gis'4-- | % 18
  fis'4-- fis'2-- fis'4-- | % 19
  gis'4-- gis'2-- \breathe gis'4-- | % 20
  a'4--\< a'2-- a'4-- | % 21
  fis'4-- fis'2-- fis'4-- | % 22
  fis'4-- fis'2-- fis'4-- | % 23
  dis'4--\! dis'2-- \breathe dis'4-- | % 24
  \break
  \mark \default fis''1--\f | % 25
  e''1-- | % 26
  fis''1-- | % 27
  e''1-- \breathe | % 28
  fis''1--\> | % 29
  fis''1-- | % 30
  fis''1--^\markup { \italic "rit." } | % 31
  e''1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "The dotted rhythms bounce: play the short note short and light." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key cis \major \tempo "Allegretto" 4. = 38 \mark \default r8 eis''8-.\mf eis''8-. r8 eis''8-. eis''8-. r2. | % 1
  r8 eis''8-. eis''8-. r8 eis''8-. eis''8-. r2. | % 2
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. r2. | % 3
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. r2. | % 4
  r8 gis''8-. gis''8-. r8 gis''8-. gis''8-. r2. | % 5
  r8 eis''8-. eis''8-. r8 eis''8-. eis''8-. r2. | % 6
  r8 dis''8-. dis''8-. r8 dis''8-. dis''8-. r2. | % 7
  r8 eis''8-. eis''8-. r8 eis''8-. eis''8-. r2. | % 8
  \break
  \mark \default cis''4.\mp cis''4. cis''4. cis''4. | % 9
  bis'2. \breathe bis'4. bis'4. | % 10
  bis'4. bis'4. bis'4. bis'4. \breathe | % 11
  cis''2. cis''4. cis''4. | % 12
  bis'4.\< bis'4. bis'4. bis'4. \breathe | % 13
  cis''4. cis''4. cis''4. cis''4. | % 14
  dis''8 dis''4 dis''4 dis''4. dis''2 \breathe | % 15
  bis'1.\! | % 16
  \break
  \tempo "Più mosso" 4. = 41 \mark \default r8 fis''8-.\f fis''8-. r8 fis''8-. fis''8-. r2. | % 17
  r8 eis''8-. eis''8-. r8 eis''8-. eis''8-. r2. | % 18
  r8 eis''8-. eis''8-. r8 eis''8-. eis''8-. r2. | % 19
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. r2. | % 20
  r8 fis''8-.\< fis''8-. r8 fis''8-. fis''8-. r2. | % 21
  r8 eis''8-. eis''8-. r8 eis''8-. eis''8-. r2. | % 22
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. r2. | % 23
  r8 gis''8-.\! gis''8-. r8 gis''8-. gis''8-. r2. | % 24
  \break
  \mark \default r8 fis''8-.\mf fis''8-. r8 fis''8-. fis''8-. r2. | % 25
  r8 eis''8-. eis''8-. r8 eis''8-. eis''8-. r2. | % 26
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. r2. | % 27
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. r2. | % 28
  r8 eis''8-.\> eis''8-. r8 eis''8-. eis''8-. r2. | % 29
  r8 dis''8-. dis''8-. r8 dis''8-. dis''8-. r2. | % 30
  r8 dis''8-.^\markup { \italic "rit." } dis''8-. r8 dis''8-. dis''8-. r2. | % 31
  r8 eis''8-.\!\mp eis''8-. r8 eis''8-. eis''8-. r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Adagio" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 cis''4-.\mp r4 cis''4-. | % 9
  r4 ais'4-. r4 ais'4-. | % 10
  r4 bis'4-. r4 bis'4-. | % 11
  r4 cis''4-. r4 cis''4-. | % 12
  r4 ais'4-.\< r4 ais'4-. | % 13
  r4 ais'4-. r4 ais'4-. | % 14
  r4 gisis'4-. r4 gisis'4-. | % 15
  r4 gisis'4-.\! r4 gisis'4-. | % 16
  \break
  \mark \default cis''1--\mf | % 17
  ais'1-- | % 18
  bis'1-- \breathe | % 19
  cis''1-- | % 20
  ais'1--\< | % 21
  ais'1-- \breathe | % 22
  gisis'1-- | % 23
  gisis'1--\! | % 24
  \break
  \mark \default cis''4--\f cis''2-- \breathe cis''4-- | % 25
  dis''4-- dis''2-- dis''4-- | % 26
  dis''4-- dis''2-- dis''4-- | % 27
  eis''4-- eis''2-- \breathe eis''4-- | % 28
  fis''4--\> fis''2-- fis''4-- | % 29
  fis''4-- fis''2-- fis''4-- | % 30
  eis''4--^\markup { \italic "rit." } eis''2-- \breathe eis''4-- | % 31
  eis''4--\!\mp eis''2-- eis''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key gis \minor \tempo "Moderato waltz" 4 = 124 \mark \default r4 dis''4-.\mp dis''4-. | % 1
  r4 dis''4-. dis''4-. | % 2
  r4 e''4-. e''4-. | % 3
  r4 cis''4-. cis''4-. | % 4
  r4 b'4-. b'4-. | % 5
  r4 b'4-. b'4-. | % 6
  r4 ais'4-. ais'4-. | % 7
  r4 b'4-. b'4-. | % 8
  \break
  \key b \major \mark \default r4 b'4-.\mf b'4-. | % 9
  r4 cis''4-. cis''4-. | % 10
  r4 cis''4-. cis''4-. | % 11
  r4 b'4-. b'4-. | % 12
  r4 ais'4-.\< ais'4-. | % 13
  r4 b'4-. b'4-. | % 14
  r4 b'4-. b'4-. | % 15
  r4 b'4-.\! b'4-. | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4 = 133 \mark \default r4 gis'4-.\f gis'4-. | % 17
  r4 ais'4-. ais'4-. | % 18
  r4 ais'4-. ais'4-. | % 19
  r4 gis'4-. gis'4-. | % 20
  r4 gis'4-.\< gis'4-. | % 21
  r4 fisis'4-. fisis'4-. | % 22
  r4 gis'4-. gis'4-. | % 23
  r4 fisis'4-.\! fisis'4-. | % 24
  \break
  \mark \default dis''4\mf dis''4 dis''4 | % 25
  e''4 e''2 | % 26
  dis''4 dis''4 dis''4 | % 27
  b'4 b'2 | % 28
  b'4\> b'2 | % 29
  ais'4 ais'2 \breathe | % 30
  cis''2^\markup { \italic "rit." } cis''4 | % 31
  b'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Allegretto" 4 = 86 \mark \default r4 fis'2--\mp fis'4-- | % 1
  r4 eis'2-- eis'4-- | % 2
  r4 fis'2-- fis'4-- | % 3
  r4 eis'2-- eis'4-- | % 4
  r4 ais'2-- ais'4-- | % 5
  r4 gis'2-- gis'4-- | % 6
  r4 fis'2-- fis'4-- | % 7
  r4 eis'2-- eis'4-- | % 8
  \break
  \mark \default r4 fis'4-. r4 fis'4-. | % 9
  r4 eis'4-. r4 eis'4-. | % 10
  r4 fis'4-. r4 fis'4-. | % 11
  r4 eis'4-. r4 eis'4-. | % 12
  r4 ais'4-.\< r4 ais'4-. | % 13
  r4 gis'4-. r4 gis'4-. | % 14
  r4 fis'4-. r4 fis'4-. | % 15
  r4 eis'4-.\! r4 eis'4-. | % 16
  \break
  \mark \default fis'1--\mf | % 17
  eis'1-- | % 18
  fis'1-- \breathe | % 19
  eis'1-- | % 20
  ais'1--\< | % 21
  gis'1-- | % 22
  fis'1-- \breathe | % 23
  eis'1--\! | % 24
  \break
  \mark \default fis'4--\f fis'2-- fis'4-- | % 25
  eis'4-- eis'2-- eis'4-- | % 26
  fis'4-- fis'2-- \breathe fis'4-- | % 27
  eis'4-- eis'2-- eis'4-- | % 28
  fis'4--\> fis'2-- fis'4-- | % 29
  fis'4-- fis'2-- fis'4-- \breathe | % 30
  gis'4--^\markup { \italic "rit." } gis'2-- gis'4-- | % 31
  ais'4--\!\mp ais'2-- ais'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key dis \minor \tempo "Maestoso" 2 = 46 \mark \default fis'2\f fis'4 fis'4 | % 1
  gis'4. gis'4 gis'4. | % 2
  ais'2 ais'4 ais'4 | % 3
  ais'4. ais'4 ais'4. \breathe | % 4
  ais'2 ais'2 | % 5
  ais'4. ais'4 ais'4. | % 6
  gis'4 gis'4 gis'2 | % 7
  fis'1 \breathe | % 8
  \break
  \mark \default ais'4--\mp ais'2-- ais'4-- | % 9
  ais'4-- ais'2-- ais'4-- | % 10
  b'4-- b'2-- b'4-- | % 11
  ais'4-- ais'2-- \breathe ais'4-- | % 12
  ais'4--\< ais'2-- ais'4-- | % 13
  gis'4-- gis'2-- gis'4-- | % 14
  gis'4-- gis'2-- gis'4-- | % 15
  gis'4--\! gis'2-- \breathe gis'4-- | % 16
  \break
  \tempo "Più mosso" 2 = 49 \mark \default b'1--\f | % 17
  ais'1-- | % 18
  ais'1-- | % 19
  ais'1-- \breathe | % 20
  gis'1--\< | % 21
  fis'1-- | % 22
  gis'1-- | % 23
  eis'1--\! | % 24
  \break
  \mark \default r4 fis'4-.\ff r4 fis'4-. | % 25
  r4 gis'4-. r4 gis'4-. | % 26
  r4 gis'4-. r4 gis'4-. | % 27
  r4 fis'4-. r4 fis'4-. | % 28
  r4 gis'4-.\> r4 gis'4-. | % 29
  r4 gis'4-. r4 gis'4-. | % 30
  r4 gis'4-.^\markup { \italic "rit." } r4 gis'4-. | % 31
  r4 fis'4-.\!\mp r4 fis'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \major \tempo "Adagio" 4 = 70 \mark \default r4 gis'2--\p gis'4-- | % 1
  r4 a'2-- a'4-- | % 2
  r4 gis'2-- gis'4-- | % 3
  r4 a'2-- a'4-- | % 4
  r4 a'2-- a'4-- | % 5
  r4 gis'2-- gis'4-- | % 6
  r4 fis'2-- fis'4-- | % 7
  r4 gis'2-- gis'4-- | % 8
  \break
  \key a \major \mark \default r4 e''4-.\mp r4 e''4-. | % 9
  r4 e''4-. r4 e''4-. | % 10
  r4 fis''4-. r4 fis''4-. | % 11
  r4 d''4-. r4 d''4-. | % 12
  r4 e''4-.\< r4 e''4-. | % 13
  r4 e''4-. r4 e''4-. | % 14
  r4 d''4-. r4 d''4-. | % 15
  r4 cis''4-.\! r4 cis''4-. | % 16
  \break
  \key e \major \mark \default a''1--\f | % 17
  gis''1-- | % 18
  fis''1-- \breathe | % 19
  fis''1-- | % 20
  e''1--\< | % 21
  dis''1-- \breathe | % 22
  fis''1-- | % 23
  dis''1--\! | % 24
  \break
  \mark \default gis'2\mf gis'2 \breathe | % 25
  gis'4 gis'4 gis'2 | % 26
  fis'2 fis'2 | % 27
  e'4 e'4 e'2 \breathe | % 28
  e'4\> e'4 e'2 | % 29
  fis'4 fis'4 fis'2 | % 30
  fis'2.^\markup { \italic "rit." } \breathe fis'4 | % 31
  gis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key cis \major \tempo "Moderato" 4 = 56 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default cis''1~--\mp cis''4 | % 9
  cis''1~-- cis''4 \breathe | % 10
  cis''1~-- cis''4 | % 11
  dis''1~-- dis''4 \breathe | % 12
  eis''1~--\< eis''4 | % 13
  fis''1~-- fis''4 \breathe | % 14
  fis''1~-- fis''4 | % 15
  dis''1~--\! dis''4 \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 60 \mark \default cis''1~--\mf cis''4 | % 17
  cis''1~-- cis''4 \breathe | % 18
  cis''1~-- cis''4 | % 19
  dis''1~-- dis''4 \breathe | % 20
  eis''1~--\< eis''4 | % 21
  fis''1~-- fis''4 \breathe | % 22
  fis''1~-- fis''4 | % 23
  dis''1~--\! dis''4 \breathe | % 24
  \break
  \mark \default eis'1~--\f eis'4 | % 25
  ais'1~-- ais'4 \breathe | % 26
  ais'1~-- ais'4 | % 27
  gis'1~-- gis'4 \breathe | % 28
  gis'1~--\> gis'4 | % 29
  ais'1~-- ais'4 \breathe | % 30
  gis'1~--^\markup { \italic "rit." } gis'4 | % 31
  eis'1~--\!\mp eis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Moderato" 4 = 94 \mark \default r4 aes'2--\mp aes'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 aes'2-- aes'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 aes'2-- aes'4-- | % 5
  r4 bes'2-- bes'4-- | % 6
  r4 des''2-- des''4-- | % 7
  r4 bes'2-- bes'4-- | % 8
  \break
  \mark \default r4 aes'4-. r4 aes'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 aes'4-. r4 aes'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 aes'4-.\< r4 aes'4-. | % 13
  r4 bes'4-. r4 bes'4-. | % 14
  r4 des''4-. r4 des''4-. | % 15
  r4 bes'4-.\! r4 bes'4-. | % 16
  \break
  \mark \default aes'1--\mf | % 17
  g'1-- | % 18
  aes'1-- | % 19
  g'1-- \breathe | % 20
  aes'1--\< | % 21
  bes'1-- | % 22
  des''1-- | % 23
  bes'1--\! \breathe | % 24
  \break
  \mark \default aes'4--\f aes'2-- aes'4-- | % 25
  g'4-- g'2-- g'4-- | % 26
  aes'4-- aes'2-- aes'4-- | % 27
  bes'4-- bes'2-- \breathe bes'4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  des''4-- des''2-- des''4-- | % 30
  bes'4--^\markup { \italic "rit." } bes'2-- bes'4-- | % 31
  c''4--\!\mp c''2-- \breathe c''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key b \major \tempo "Adagio" 4 = 56 \mark \default r4 fis''2--\pp | % 1
  r4 fis''2-- | % 2
  r4 fis''2-- | % 3
  r4 dis''2-- | % 4
  r4 dis''2-- | % 5
  r4 fis''2-- | % 6
  r4 e''2-- | % 7
  r4 dis''2-- | % 8
  \break
  \key fis \major \mark \default r4 fis''4-.\p fis''4-. | % 9
  r4 fis''4-. fis''4-. | % 10
  r4 fis''4-. fis''4-. | % 11
  r4 fis''4-. fis''4-. | % 12
  r4 eis''4-.\< eis''4-. | % 13
  r4 fis''4-. fis''4-. | % 14
  r4 fis''4-. fis''4-. | % 15
  r4 fis''4-.\! fis''4-. | % 16
  \break
  \key b \major \tempo "Più mosso" 4 = 60 \mark \default r4 dis'4-.\mp r4 | % 17
  r4 e'4-. r4 | % 18
  r4 fis'4-. r4 | % 19
  r4 fis'4-. r4 | % 20
  r4 fis'4-.\< r4 | % 21
  r4 gis'4-. r4 | % 22
  r4 gis'4-. r4 | % 23
  r4 ais'4-.\! r4 | % 24
  \break
  \mark \default r4 fis'2--\p | % 25
  r4 fis'2-- | % 26
  r4 fis'2-- | % 27
  r4 fis'2-- | % 28
  r4 gis'2--\> | % 29
  r4 gis'2-- | % 30
  r4 ais'2--^\markup { \italic "rit." } | % 31
  r4 b'2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key cis \major \tempo "Tempo di valse" 4 = 112 \mark \default r4 eis'4-.\mp eis'4-. | % 1
  r4 gis'4-. gis'4-. | % 2
  r4 gis'4-. gis'4-. | % 3
  r4 fis'4-. fis'4-. | % 4
  r4 fis'4-. fis'4-. | % 5
  r4 gis'4-. gis'4-. | % 6
  r4 fis'4-. fis'4-. | % 7
  r4 eis'4-. eis'4-. | % 8
  \break
  \key fis \major \mark \default r4 cis''4-.\mf cis''4-. | % 9
  r4 cis''4-. cis''4-. | % 10
  r4 eis''4-. eis''4-. | % 11
  r4 fis''4-. fis''4-. | % 12
  r4 eis''4-.\< eis''4-. | % 13
  r4 eis''4-. eis''4-. | % 14
  r4 fis''4-. fis''4-. | % 15
  r4 fis''4-.\! fis''4-. | % 16
  \break
  \key cis \major \mark \default r4 dis''4-.\f dis''4-. | % 17
  r4 cis''4-. cis''4-. | % 18
  r4 cis''4-. cis''4-. | % 19
  r4 bis'4-. bis'4-. | % 20
  r4 cis''4-.\< cis''4-. | % 21
  r4 dis''4-. dis''4-. | % 22
  r4 dis''4-. dis''4-. | % 23
  r4 bis'4-.\! bis'4-. | % 24
  \break
  \mark \default eis''4\mf eis''2 | % 25
  fis''2 fis''4 | % 26
  fis''4 fis''2 | % 27
  fis''4 fis''2 | % 28
  eis''4\> eis''2 \breathe | % 29
  dis''4 dis''2 | % 30
  dis''2^\markup { \italic "rit." } dis''4 | % 31
  eis''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegretto" 4 = 100 \mark \default r4 ais'4-.\mf r4 ais'4-. | % 1
  r4 ais'4-. r4 ais'4-. | % 2
  r4 gis'4-. r4 gis'4-. | % 3
  r4 eis'4-. r4 eis'4-. | % 4
  r4 eis'4-. r4 eis'4-. | % 5
  r4 fis'4-. r4 fis'4-. | % 6
  r4 eis'4-. r4 eis'4-. | % 7
  r4 eis'4-. r4 eis'4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default r4 cis''4-.\mp cis''4-. | % 9
  r4 eis''4-. eis''4-. | % 10
  r4 dis''4-. dis''4-. | % 11
  r4 fis''4-. fis''4-. | % 12
  r4 eis''4-.\< eis''4-. | % 13
  r4 fis''4-. fis''4-. | % 14
  r4 eis''4-. eis''4-. | % 15
  r4 dis''4-.\! dis''4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default ais'1--\mf | % 17
  bis'1-- | % 18
  bis'1-- | % 19
  ais'1-- \breathe | % 20
  ais'1--\< | % 21
  gisis'1-- | % 22
  ais'1-- | % 23
  gisis'1--\! | % 24
  \break
  \mark \default r4 cis''2--\f cis''4-- | % 25
  r4 cis''2-- cis''4-- | % 26
  r4 dis''2-- dis''4-- | % 27
  r4 dis''2-- dis''4-- | % 28
  r4 cis''2--\> cis''4-- | % 29
  r4 bis'2-- bis'4-- | % 30
  r4 dis''2--^\markup { \italic "rit." } dis''4-- | % 31
  r4 cis''2--\!\mp cis''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key b \major \tempo "Andante" 4 = 74 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default fis'2.--\mp | % 9
  fis'2.-- | % 10
  dis'2.-- | % 11
  fis'2.-- \breathe | % 12
  gis'2.--\< | % 13
  fis'2.-- | % 14
  gis'2.-- | % 15
  fis'2.--\! \breathe | % 16
  \break
  \mark \default fis'2.--\mf | % 17
  fis'2.-- | % 18
  dis'2.-- | % 19
  fis'2.-- \breathe | % 20
  gis'2.--\< | % 21
  fis'2.-- | % 22
  gis'2.-- | % 23
  fis'2.--\! \breathe | % 24
  \break
  \mark \default b'2.--\f | % 25
  ais'2.-- | % 26
  gis'2.-- | % 27
  fis'2.-- \breathe | % 28
  gis'2.--\> | % 29
  b'2.-- | % 30
  ais'2.--^\markup { \italic "rit." } | % 31
  b'2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key aes \major \tempo "Moderato" 4 = 64 \mark \default r4 aes'2--\p aes'2-- | % 1
  r4 g'2-- g'2-- | % 2
  r4 g'2-- g'2-- | % 3
  r4 aes'2-- aes'2-- | % 4
  r4 aes'2-- aes'2-- | % 5
  r4 bes'2-- bes'2-- | % 6
  r4 bes'2-- bes'2-- | % 7
  r4 c''2-- c''2-- | % 8
  \break
  \key ees \major \mark \default r4 bes'4-.\mp r4 bes'4-. r4 | % 9
  r4 bes'4-. r4 bes'4-. r4 | % 10
  r4 bes'4-. r4 bes'4-. r4 | % 11
  r4 g'4-. r4 g'4-. r4 | % 12
  r4 g'4-.\< r4 g'4-. r4 | % 13
  r4 aes'4-. r4 aes'4-. r4 | % 14
  r4 aes'4-. r4 aes'4-. r4 | % 15
  r4 g'4-.\! r4 g'4-. r4 | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 69 \mark \default aes'1~--\f aes'4 | % 17
  g'1~-- g'4 | % 18
  aes'1~-- aes'4 \breathe | % 19
  g'1~-- g'4 | % 20
  bes'1~--\< bes'4 | % 21
  aes'1~-- aes'4 \breathe | % 22
  bes'1~-- bes'4 | % 23
  g'1~--\! g'4 | % 24
  \break
  \mark \default aes'2\mf \breathe aes'4 aes'2 | % 25
  aes'4 aes'4 aes'2 aes'4 | % 26
  g'2. \breathe g'2 | % 27
  aes'4 aes'4 aes'4 aes'4 aes'4 | % 28
  aes'2\> aes'4 aes'2 \breathe | % 29
  bes'2 bes'4 bes'2 | % 30
  bes'1^\markup { \italic "rit." } bes'4 | % 31
  c''1\!\mp \breathe c''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ees \major \tempo "Moderato" 4 = 80 \mark \default r4 bes'2--\mp bes'4-- | % 1
  r4 c''2-- c''4-- | % 2
  r4 bes'2-- bes'4-- | % 3
  r4 c''2-- c''4-- | % 4
  r4 bes'2-- bes'4-- | % 5
  r4 c''2-- c''4-- | % 6
  r4 d''2-- d''4-- | % 7
  r4 c''2-- c''4-- | % 8
  \break
  \mark \default r4 bes'4-. r4 bes'4-. | % 9
  r4 c''4-. r4 c''4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 c''4-. r4 c''4-. | % 12
  r4 bes'4-.\< r4 bes'4-. | % 13
  r4 c''4-. r4 c''4-. | % 14
  r4 d''4-. r4 d''4-. | % 15
  r4 c''4-.\! r4 c''4-. | % 16
  \break
  \mark \default bes'1--\mf | % 17
  c''1-- | % 18
  bes'1-- \breathe | % 19
  c''1-- | % 20
  bes'1--\< | % 21
  c''1-- \breathe | % 22
  d''1-- | % 23
  c''1--\! | % 24
  \break
  \mark \default g'4--\f g'2-- g'4-- \breathe | % 25
  aes'4-- aes'2-- aes'4-- | % 26
  f'4-- f'2-- f'4-- | % 27
  aes'4-- aes'2-- aes'4-- \breathe | % 28
  bes'4--\> bes'2-- bes'4-- | % 29
  c''4-- c''2-- c''4-- | % 30
  bes'4--^\markup { \italic "rit." } bes'2-- bes'4-- \breathe | % 31
  g'4--\!\mp g'2-- g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Rock" 4 = 118 \mark \default r4 ais'4->\mf r4 ais'4-> | % 1
  r4 ais'4-> r4 ais'4-> | % 2
  r4 b'4-> r4 b'4-> | % 3
  r4 cis''4-> r4 cis''8-> cis''8-> | % 4
  r4 ais'4-> r4 ais'4-> | % 5
  r4 ais'4-> r4 ais'4-> | % 6
  r4 b'4-> r4 b'4-> | % 7
  r4 ais'4-> r4 ais'8-> ais'8-> | % 8
  \break
  \mark \default r4 fis''4->\mp r4 fis''4-> | % 9
  r4 fis''4-> r4 fis''4-> | % 10
  r4 fis''4-> r4 fis''4-> | % 11
  r4 eis''4-> r4 eis''8-> eis''8-> | % 12
  r4 eis''4->\< r4 eis''4-> | % 13
  r4 fis''4-> r4 fis''4-> | % 14
  r4 dis''4-> r4 dis''4-> | % 15
  r4 eis''4->\! r4 eis''8-> eis''8-> | % 16
  \break
  \tempo "Più mosso" 4 = 127 \mark \default r4 cis''4->\f r4 cis''4-> | % 17
  r4 b'4-> r4 b'4-> | % 18
  r4 ais'4-> r4 ais'4-> | % 19
  r4 gis'4-> r4 gis'8-> gis'8-> | % 20
  r4 gis'4->\< r4 gis'4-> | % 21
  r4 b'4-> r4 b'4-> | % 22
  r4 b'4-> r4 b'4-> | % 23
  r4 gis'4->\! r4 gis'8-> gis'8-> | % 24
  \break
  \mark \default r4 cis''4->\ff r4 cis''4-> | % 25
  r4 cis''4-> r4 cis''4-> | % 26
  r4 dis''4-> r4 dis''4-> | % 27
  r4 eis''4-> r4 eis''8-> eis''8-> | % 28
  r4 fis''4->\> r4 fis''4-> | % 29
  r4 dis''4-> r4 dis''4-> | % 30
  r4 eis''4->^\markup { \italic "rit." } r4 eis''4-> | % 31
  r4 fis''4->\!\mp r4 fis''8-> fis''8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key gis \minor \tempo "Andante" 4. = 36 \mark \default r4 dis''2--\pp dis''2-- dis''4-- | % 1
  r4 dis''2-- dis''2-- dis''4-- | % 2
  r4 dis''2-- dis''2-- dis''4-- | % 3
  r4 dis''2-- dis''2-- dis''4-- | % 4
  r4 dis''2-- dis''2-- dis''4-- | % 5
  r4 b'2-- b'2-- b'4-- | % 6
  r4 ais'2-- ais'2-- ais'4-- | % 7
  r4 b'2-- b'2-- b'4-- | % 8
  \break
  \key b \major \mark \default r4 fis''2--\p fis''2-- fis''4-- | % 9
  r4 fis''2-- fis''2-- fis''4-- | % 10
  r4 dis''2-- dis''2-- dis''4-- | % 11
  r4 cis''2-- cis''2-- cis''4-- | % 12
  r4 dis''2--\< dis''2-- dis''4-- | % 13
  r4 dis''2-- dis''2-- dis''4-- | % 14
  r4 dis''2-- dis''2-- dis''4-- | % 15
  r4 dis''2--\! dis''2-- dis''4-- | % 16
  \break
  \key gis \minor \mark \default r4 ais'4-.\mp r4 ais'4-. r4 ais'4-. | % 17
  r4 gis'4-. r4 gis'4-. r4 gis'4-. | % 18
  r4 gis'4-. r4 gis'4-. r4 gis'4-. | % 19
  r4 ais'4-. r4 ais'4-. r4 ais'4-. | % 20
  r4 fisis'4-.\< r4 fisis'4-. r4 fisis'4-. | % 21
  r4 gis'4-. r4 gis'4-. r4 gis'4-. | % 22
  r4 gis'4-. r4 gis'4-. r4 gis'4-. | % 23
  r4 fisis'4-.\! r4 fisis'4-. r4 fisis'4-. | % 24
  \break
  \mark \default r4 b'2--\p b'2-- b'4-- | % 25
  r4 b'2-- b'2-- b'4-- | % 26
  r4 ais'2-- ais'2-- ais'4-- | % 27
  r4 b'2-- b'2-- b'4-- | % 28
  r4 b'2--\> b'2-- b'4-- | % 29
  r4 ais'2-- ais'2-- ais'4-- | % 30
  r4 cis''2--^\markup { \italic "rit." } cis''2-- cis''4-- | % 31
  r4 b'2--\!\mp b'2-- b'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 c''4-.\mp r4 c''4-. | % 9
  r4 des''4-. r4 des''4-. | % 10
  r4 c''4-. r4 c''4-. | % 11
  r4 ees''4-. r4 ees''4-. | % 12
  r4 ees''4-.\< r4 ees''4-. | % 13
  r4 f''4-. r4 f''4-. | % 14
  r4 f''4-. r4 f''4-. | % 15
  r4 g''4-.\! r4 g''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default c''1--\mf | % 17
  des''1-- | % 18
  c''1-- \breathe | % 19
  ees''1-- | % 20
  ees''1--\< | % 21
  f''1-- \breathe | % 22
  f''1-- | % 23
  g''1--\! | % 24
  \break
  \mark \default c''4--\f c''2-- \breathe c''4-- | % 25
  des''4-- des''2-- des''4-- | % 26
  c''4-- c''2-- c''4-- | % 27
  bes'4-- bes'2-- \breathe bes'4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  des''4-- des''2-- des''4-- | % 30
  bes'4--^\markup { \italic "rit." } bes'2-- \breathe bes'4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \minor \tempo "Allegro" 4 = 82 \mark \default r4 c''2--\mp c''4-- | % 1
  r4 des''2-- des''4-- | % 2
  r4 ees''2-- ees''4-- | % 3
  r4 g''2-- g''4-- | % 4
  r4 f''2-- f''4-- | % 5
  r4 f''2-- f''4-- | % 6
  r4 g''2-- g''4-- | % 7
  r4 g''2-- g''4-- | % 8
  \break
  \mark \default r4 c''4-. r4 c''4-. | % 9
  r4 des''4-. r4 des''4-. | % 10
  r4 ees''4-. r4 ees''4-. | % 11
  r4 g''4-. r4 g''4-. | % 12
  r4 f''4-.\< r4 f''4-. | % 13
  r4 f''4-. r4 f''4-. | % 14
  r4 g''4-. r4 g''4-. | % 15
  r4 g''4-.\! r4 g''4-. | % 16
  \break
  \mark \default c''1--\mf | % 17
  des''1-- | % 18
  ees''1-- \breathe | % 19
  g''1-- | % 20
  f''1--\< | % 21
  f''1-- | % 22
  g''1-- \breathe | % 23
  g''1--\! | % 24
  \break
  \mark \default aes'4--\f aes'2-- aes'4-- | % 25
  bes'4-- bes'2-- bes'4-- | % 26
  bes'4-- bes'2-- \breathe bes'4-- | % 27
  c''4-- c''2-- c''4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  bes'4-- bes'2-- bes'4-- \breathe | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key dis \minor \tempo "Allegretto" 4. = 74 \mark \default r8 fis'8-.\mf fis'8-. r8 fis'8-. fis'8-. | % 1
  r8 fis'8-. fis'8-. r8 fis'8-. fis'8-. | % 2
  r8 gis'8-. gis'8-. r8 gis'8-. gis'8-. | % 3
  r8 gis'8-. gis'8-. r8 gis'8-. gis'8-. | % 4
  r8 fis'8-. fis'8-. r8 fis'8-. fis'8-. | % 5
  r8 fis'8-. fis'8-. r8 fis'8-. fis'8-. | % 6
  r8 eis'8-. eis'8-. r8 eis'8-. eis'8-. | % 7
  r8 fis'8-. fis'8-. r8 fis'8-. fis'8-. \breathe | % 8
  \break
  \key fis \major \mark \default cis''4.\mp cis''4. | % 9
  cis''4. cis''4. | % 10
  b'4. b'4. | % 11
  b'4. b'4. | % 12
  ais'4.\< ais'4. | % 13
  b'4. b'4. \breathe | % 14
  b'4. b'4. | % 15
  ais'2.\! | % 16
  \break
  \key dis \minor \tempo "Più mosso" 4. = 79 \mark \default r8 b'8-.\f b'8-. r8 b'8-. b'8-. | % 17
  r8 b'8-. b'8-. r8 b'8-. b'8-. | % 18
  r8 ais'8-. ais'8-. r8 ais'8-. ais'8-. | % 19
  r8 gis'8-. gis'8-. r8 gis'8-. gis'8-. | % 20
  r8 fis'8-.\< fis'8-. r8 fis'8-. fis'8-. | % 21
  r8 gis'8-. gis'8-. r8 gis'8-. gis'8-. | % 22
  r8 gis'8-. gis'8-. r8 gis'8-. gis'8-. | % 23
  r8 eis'8-.\! eis'8-. r8 eis'8-. eis'8-. | % 24
  \break
  \mark \default r8 ais'8-.\mf ais'8-. r8 ais'8-. ais'8-. | % 25
  r8 ais'8-. ais'8-. r8 ais'8-. ais'8-. | % 26
  r8 b'8-. b'8-. r8 b'8-. b'8-. | % 27
  r8 b'8-. b'8-. r8 b'8-. b'8-. | % 28
  r8 b'8-.\> b'8-. r8 b'8-. b'8-. | % 29
  r8 eis'8-. eis'8-. r8 eis'8-. eis'8-. | % 30
  r8 gis'8-.^\markup { \italic "rit." } gis'8-. r8 gis'8-. gis'8-. | % 31
  r8 fis'8-.\!\mp fis'8-. r8 fis'8-. fis'8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Andante" 4 = 66 \mark \default r4 gis'2--\p gis'4-- | % 1
  r4 gis'2-- gis'4-- | % 2
  r4 ais'2-- ais'4-- | % 3
  r4 ais'2-- ais'4-- | % 4
  r4 cis''2-- cis''4-- | % 5
  r4 cis''2-- cis''4-- | % 6
  r4 bis'2-- bis'4-- | % 7
  r4 cis''2-- cis''4-- | % 8
  \break
  \key fis \major \mark \default r4 fis'4-.\mp r4 fis'4-. | % 9
  r4 fis'4-. r4 fis'4-. | % 10
  r4 fis'4-. r4 fis'4-. | % 11
  r4 gis'4-. r4 gis'4-. | % 12
  r4 fis'4-.\< r4 fis'4-. | % 13
  r4 fis'4-. r4 fis'4-. | % 14
  r4 fis'4-. r4 fis'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \key cis \major \mark \default bis'1--\f | % 17
  bis'1-- | % 18
  cis''1-- \breathe | % 19
  cis''1-- | % 20
  cis''1--\< | % 21
  gis'1-- \breathe | % 22
  fis'1-- | % 23
  dis'1--\! | % 24
  \break
  \mark \default eis''2.\mf \breathe eis''4 | % 25
  eis''2 eis''4 eis''4 | % 26
  fis''2 fis''2 | % 27
  fis''4 fis''4 fis''2 \breathe | % 28
  fis''4\> fis''4 fis''2 | % 29
  fis''4 fis''4 fis''2 | % 30
  gis''2.^\markup { \italic "rit." } \breathe gis''4 | % 31
  eis''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Bossa nova" 4 = 112 \mark \default r8 ais'8-.\mf r8 ais'8-. r8 ais'8-. r8 ais'8-. | % 1
  r8 gisis'8-. r8 gisis'8-. r4 gisis'4-. | % 2
  r8 ais'8-. r8 ais'8-. r8 ais'8-. r8 ais'8-. | % 3
  r8 ais'8-. r8 ais'8-. r4 ais'4-. | % 4
  r8 ais'8-. r8 ais'8-. r8 ais'8-. r8 ais'8-. | % 5
  r8 ais'8-. r8 ais'8-. r4 ais'4-. | % 6
  r8 gisis'8-. r8 gisis'8-. r8 gisis'8-. r8 gisis'8-. | % 7
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 112 \mark \default r4 ais'4-.\mp ais'4-. | % 9
  r4 bis'4-. bis'4-. | % 10
  r4 bis'4-. bis'4-. | % 11
  r4 ais'4-. ais'4-. | % 12
  r4 bis'4-.\< bis'4-. | % 13
  r4 bis'4-. bis'4-. | % 14
  r4 ais'4-. ais'4-. | % 15
  r4 gisis'4-.\! gisis'4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 120 \mark \default r8 cis''8-.\mf r8 cis''8-. r8 cis''8-. r8 cis''8-. | % 17
  r8 eis''8-. r8 eis''8-. r4 eis''4-. | % 18
  r8 dis''8-. r8 dis''8-. r8 dis''8-. r8 dis''8-. | % 19
  r8 eis''8-. r8 eis''8-. r4 eis''4-. | % 20
  r8 fis''8-.\< r8 fis''8-. r8 fis''8-. r8 fis''8-. | % 21
  r8 dis''8-. r8 dis''8-. r4 dis''4-. | % 22
  r8 dis''8-. r8 dis''8-. r8 dis''8-. r8 dis''8-. | % 23
  r8 bis'8-.\! r8 bis'8-. r4 bis'4-. | % 24
  \break
  \mark \default r8 eis''8-.\f r8 eis''8-. r8 eis''8-. r8 eis''8-. | % 25
  r8 eis''8-. r8 eis''8-. r4 eis''4-. | % 26
  r8 dis''8-. r8 dis''8-. r8 dis''8-. r8 dis''8-. | % 27
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 28
  r8 cis''8-.\> r8 cis''8-. r8 cis''8-. r8 cis''8-. | % 29
  r8 bis'8-. r8 bis'8-. r4 bis'4-. | % 30
  r8 dis''8-.^\markup { \italic "rit." } r8 dis''8-. r8 dis''8-. r8 dis''8-. | % 31
  r8 cis''8-.\!\mp r8 cis''8-. r4 cis''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Moderato" 4 = 74 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default b'1~--\mp b'4 | % 9
  cis''1~-- cis''4 | % 10
  ais'1~-- ais'4 \breathe | % 11
  b'1~-- b'4 | % 12
  b'1~--\< b'4 | % 13
  cis''1~-- cis''4 \breathe | % 14
  ais'1~-- ais'4 | % 15
  ais'1~--\! ais'4 | % 16
  \break
  \mark \default b'1~--\mf b'4 \breathe | % 17
  cis''1~-- cis''4 | % 18
  ais'1~-- ais'4 | % 19
  b'1~-- b'4 \breathe | % 20
  b'1~--\< b'4 | % 21
  cis''1~-- cis''4 | % 22
  ais'1~-- ais'4 \breathe | % 23
  ais'1~--\! ais'4 | % 24
  \break
  \mark \default b'1~--\f b'4 | % 25
  cis''1~-- cis''4 \breathe | % 26
  cis''1~-- cis''4 | % 27
  dis''1~-- dis''4 | % 28
  e''1~--\> e''4 \breathe | % 29
  e''1~-- e''4 | % 30
  dis''1~--^\markup { \italic "rit." } dis''4 | % 31
  dis''1~--\!\mp dis''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Lento" 4 = 58 \mark \default r4 g'2--\pp g'4-- | % 1
  r4 aes'2-- aes'4-- | % 2
  r4 bes'2-- bes'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 aes'2-- aes'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 aes'2-- aes'4-- | % 7
  r4 g'2-- g'4-- | % 8
  \break
  \key bes \major \mark \default r4 bes'2--\p bes'4-- | % 9
  r4 g'2-- g'4-- | % 10
  r4 a'2-- a'4-- | % 11
  r4 bes'2-- bes'4-- | % 12
  r4 a'2--\< a'4-- | % 13
  r4 bes'2-- bes'4-- | % 14
  r4 bes'2-- bes'4-- | % 15
  r4 bes'2--\! bes'4-- | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 62 \mark \default r4 bes'4-.\mp r4 bes'4-. | % 17
  r4 aes'4-. r4 aes'4-. | % 18
  r4 g'4-. r4 g'4-. | % 19
  r4 aes'4-. r4 aes'4-. | % 20
  r4 aes'4-.\< r4 aes'4-. | % 21
  r4 aes'4-. r4 aes'4-. | % 22
  r4 g'4-. r4 g'4-. | % 23
  r4 aes'4-.\! r4 aes'4-. | % 24
  \break
  \mark \default r4 g'2--\p g'4-- | % 25
  r4 f'2-- f'4-- | % 26
  r4 f'2-- f'4-- | % 27
  r4 g'2-- g'4-- | % 28
  r4 aes'2--\> aes'4-- | % 29
  r4 aes'2-- aes'4-- | % 30
  r4 f'2--^\markup { \italic "rit." } f'4-- | % 31
  r4 g'2--\!\mp g'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 96 \mark \default r4 ees''2--\mp ees''4-- | % 1
  r4 d''2-- d''4-- | % 2
  r4 ees''2-- ees''4-- | % 3
  r4 g''2-- g''4-- | % 4
  r4 g''2-- g''4-- | % 5
  r4 d''2-- d''4-- | % 6
  r4 ees''2-- ees''4-- | % 7
  r4 g''2-- g''4-- | % 8
  \break
  \mark \default r4 ees''4-. r4 ees''4-. | % 9
  r4 d''4-. r4 d''4-. | % 10
  r4 ees''4-. r4 ees''4-. | % 11
  r4 g''4-. r4 g''4-. | % 12
  r4 g''4-.\< r4 g''4-. | % 13
  r4 d''4-. r4 d''4-. | % 14
  r4 ees''4-. r4 ees''4-. | % 15
  r4 g''4-.\! r4 g''4-. | % 16
  \break
  \mark \default ees''1--\mf | % 17
  d''1-- | % 18
  ees''1-- | % 19
  g''1-- \breathe | % 20
  g''1--\< | % 21
  d''1-- | % 22
  ees''1-- | % 23
  g''1--\! \breathe | % 24
  \break
  \mark \default ees''4--\f ees''2-- ees''4-- | % 25
  d''4-- d''2-- d''4-- | % 26
  ees''4-- ees''2-- ees''4-- | % 27
  g''4-- g''2-- \breathe g''4-- | % 28
  g''4--\> g''2-- g''4-- | % 29
  aes''4-- aes''2-- aes''4-- | % 30
  g''4--^\markup { \italic "rit." } g''2-- g''4-- | % 31
  g''4--\!\mp g''2-- \breathe g''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key cis \major \tempo "Vivace" 4 = 104 \mark \default gis'4--\mf gis'2-- gis'4-- r4 | % 1
  ais'4-- ais'2-- ais'4-- r4 | % 2
  ais'4-- ais'2-- ais'4-- r4 | % 3
  gis'4-- gis'2-- gis'4-- r4 | % 4
  fis'4-- fis'2-- fis'4-- r4 | % 5
  eis'4-- eis'2-- eis'4-- r4 | % 6
  dis'4-- dis'2-- dis'4-- r4 | % 7
  eis'4-- eis'2-- eis'4-- r4 | % 8
  \break
  \mark \default r4 bis'4-.\mp r4 bis'4-. r4 | % 9
  r4 cis''4-. r4 cis''4-. r4 | % 10
  r4 ais'4-. r4 ais'4-. r4 | % 11
  r4 ais'4-. r4 ais'4-. r4 | % 12
  r4 bis'4-.\< r4 bis'4-. r4 | % 13
  r4 ais'4-. r4 ais'4-. r4 | % 14
  r4 ais'4-. r4 ais'4-. r4 | % 15
  r4 bis'4-.\! r4 bis'4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 112 \mark \default gis''4--\mf gis''2-- gis''4-- r4 | % 17
  fis''4-- fis''2-- fis''4-- r4 | % 18
  eis''4-- eis''2-- eis''4-- r4 | % 19
  eis''4-- eis''2-- eis''4-- r4 | % 20
  fis''4--\< fis''2-- fis''4-- r4 | % 21
  fis''4-- fis''2-- fis''4-- r4 | % 22
  eis''4-- eis''2-- eis''4-- r4 | % 23
  fis''4--\! fis''2-- fis''4-- r4 | % 24
  \break
  \mark \default eis''1~--\f eis''4 | % 25
  fis''1~-- fis''4 | % 26
  fis''1~-- fis''4 | % 27
  fis''1~-- fis''4 \breathe | % 28
  eis''1~--\> eis''4 | % 29
  dis''1~-- dis''4 | % 30
  dis''1~--^\markup { \italic "rit." } dis''4 | % 31
  eis''1~--\!\mp eis''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key aes \major \tempo "Jig tempo" 4. = 62 \mark \default r8 c''8-.\mf c''8-. r8 c''8-. c''8-. | % 1
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. | % 2
  r8 des''8-. des''8-. r8 des''8-. des''8-. | % 3
  r8 c''8-. c''8-. r8 c''8-. c''8-. | % 4
  r8 c''8-. c''8-. r8 c''8-. c''8-. | % 5
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. | % 6
  r8 des''8-. des''8-. r8 des''8-. des''8-. | % 7
  r8 c''8-. c''8-. r8 c''8-. c''8-. \breathe | % 8
  \break
  \key cis \major \mark \default eis'4.\mp eis'4. | % 9
  eis'4. eis'4. | % 10
  fis'4. fis'4. | % 11
  eis'4. eis'4. | % 12
  gis'4.\< gis'4. \breathe | % 13
  gis'4. gis'4. | % 14
  gis'4. gis'4. | % 15
  gis'2.\! | % 16
  \break
  \key aes \major \mark \default r8 f'8-.\f f'8-. r8 f'8-. f'8-. | % 17
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. | % 18
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 19
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 20
  r8 aes'8-.\< aes'8-. r8 aes'8-. aes'8-. | % 21
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. | % 22
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 23
  r8 g'8-.\! g'8-. r8 g'8-. g'8-. | % 24
  \break
  \mark \default r8 c''8-.\mf c''8-. r8 c''8-. c''8-. | % 25
  r8 c''8-. c''8-. r8 c''8-. c''8-. | % 26
  r8 c''8-. c''8-. r8 c''8-. c''8-. | % 27
  r8 des''8-. des''8-. r8 des''8-. des''8-. | % 28
  r8 c''8-.\> c''8-. r8 c''8-. c''8-. | % 29
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. | % 30
  r8 bes'8-.^\markup { \italic "rit." } bes'8-. r8 bes'8-. bes'8-. | % 31
  r8 c''8-.\!\mp c''8-. r8 c''8-. c''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \minor \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default f''2.--\mp | % 9
  f''2.-- | % 10
  ees''2.-- | % 11
  ees''2.-- \breathe | % 12
  f''2.--\< | % 13
  f''2.-- | % 14
  e''2.-- | % 15
  e''2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default f''2.--\mf | % 17
  f''2.-- | % 18
  ees''2.-- | % 19
  ees''2.-- \breathe | % 20
  f''2.--\< | % 21
  f''2.-- | % 22
  e''2.-- | % 23
  e''2.--\! \breathe | % 24
  \break
  \mark \default c''2.--\f | % 25
  des''2.-- | % 26
  bes'2.-- | % 27
  c''2.-- \breathe | % 28
  des''2.--\> | % 29
  des''2.-- | % 30
  c''2.--^\markup { \italic "rit." } | % 31
  c''2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Allegretto" 4 = 90 \mark \default r4 fis''2--\mp fis''4-- | % 1
  r4 fis''2-- fis''4-- | % 2
  r4 fis''2-- fis''4-- | % 3
  r4 eis''2-- eis''4-- | % 4
  r4 fis''2-- fis''4-- | % 5
  r4 fis''2-- fis''4-- | % 6
  r4 fis''2-- fis''4-- | % 7
  r4 eis''2-- eis''4-- | % 8
  \break
  \mark \default r4 fis''4-. r4 fis''4-. | % 9
  r4 fis''4-. r4 fis''4-. | % 10
  r4 fis''4-. r4 fis''4-. | % 11
  r4 eis''4-. r4 eis''4-. | % 12
  r4 fis''4-.\< r4 fis''4-. | % 13
  r4 fis''4-. r4 fis''4-. | % 14
  r4 fis''4-. r4 fis''4-. | % 15
  r4 eis''4-.\! r4 eis''4-. | % 16
  \break
  \mark \default fis''1--\mf | % 17
  fis''1-- | % 18
  fis''1-- | % 19
  eis''1-- \breathe | % 20
  fis''1--\< | % 21
  fis''1-- | % 22
  fis''1-- | % 23
  eis''1--\! \breathe | % 24
  \break
  \mark \default ais'4--\f ais'2-- ais'4-- | % 25
  ais'4-- ais'2-- ais'4-- | % 26
  b'4-- b'2-- b'4-- | % 27
  gis'4-- gis'2-- \breathe gis'4-- | % 28
  ais'4--\> ais'2-- ais'4-- | % 29
  b'4-- b'2-- b'4-- | % 30
  gis'4--^\markup { \italic "rit." } gis'2-- gis'4-- | % 31
  ais'4--\!\mp ais'2-- \breathe ais'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 96 \mark \default r4 ees''4-.\mf r4 ees''4-. | % 1
  r4 ees''4-. r4 ees''4-. | % 2
  r4 f''4-. r4 f''4-. | % 3
  r4 f''4-. r4 f''4-. | % 4
  r4 g''4-. r4 g''4-. | % 5
  r4 g''4-. r4 g''4-. | % 6
  r4 aes''4-. r4 aes''4-. | % 7
  r4 g''4-. r4 g''4-. | % 8
  \break
  \key bes \major \mark \default d''4--\mp d''2-- d''4-- | % 9
  ees''4-- ees''2-- ees''4-- | % 10
  d''4-- d''2-- d''4-- | % 11
  ees''4-- ees''2-- \breathe ees''4-- | % 12
  d''4--\< d''2-- d''4-- | % 13
  d''4-- d''2-- d''4-- | % 14
  ees''4-- ees''2-- ees''4-- | % 15
  d''4--\! d''2-- \breathe d''4-- | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 103 \mark \default ees''1--\mf | % 17
  ees''1-- | % 18
  f''1-- | % 19
  ees''1-- \breathe | % 20
  f''1--\< | % 21
  d''1-- | % 22
  ees''1-- | % 23
  d''1--\! | % 24
  \break
  \mark \default r4 ees''2--\f ees''4-- | % 25
  r4 ees''2-- ees''4-- | % 26
  r4 f''2-- f''4-- | % 27
  r4 f''2-- f''4-- | % 28
  r4 ees''2--\> ees''4-- | % 29
  r4 f''2-- f''4-- | % 30
  r4 f''2--^\markup { \italic "rit." } f''4-- | % 31
  r4 g''2--\!\mp g''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \minor \tempo "Adagio" 4 = 58 \mark \default r4 aes'2--\pp | % 1
  r4 aes'2-- | % 2
  r4 g'2-- | % 3
  r4 c''2-- | % 4
  r4 bes'2-- | % 5
  r4 aes'2-- | % 6
  r4 g'2-- | % 7
  r4 aes'2-- | % 8
  \break
  \key aes \major \mark \default r4 g'4-.\p g'4-. | % 9
  r4 aes'4-. aes'4-. | % 10
  r4 f'4-. f'4-. | % 11
  r4 g'4-. g'4-. | % 12
  r4 aes'4-.\< aes'4-. | % 13
  r4 f'4-. f'4-. | % 14
  r4 f'4-. f'4-. | % 15
  r4 aes'4-.\! aes'4-. | % 16
  \break
  \key f \minor \mark \default r4 c''4-.\mp r4 | % 17
  r4 des''4-. r4 | % 18
  r4 c''4-. r4 | % 19
  r4 bes'4-. r4 | % 20
  r4 aes'4-.\< r4 | % 21
  r4 aes'4-. r4 | % 22
  r4 bes'4-. r4 | % 23
  r4 g'4-.\! r4 | % 24
  \break
  \mark \default r4 e'2--\p | % 25
  r4 f'2-- | % 26
  r4 g'2-- | % 27
  r4 aes'2-- | % 28
  r4 aes'2--\> | % 29
  r4 g'2-- | % 30
  r4 bes'2--^\markup { \italic "rit." } | % 31
  r4 aes'2--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Tempo di marcia" 4 = 106 \mark \default r4 cis''4-.\mf r4 cis''4-. | % 1
  r4 dis''4-. r4 dis''4-. | % 2
  r4 dis''4-. r4 dis''4-. | % 3
  r4 eis''4-. r4 eis''4-. | % 4
  r4 fis''4-. r4 fis''4-. | % 5
  r4 fis''4-. r4 fis''4-. | % 6
  r4 eis''4-. r4 eis''4-. | % 7
  r4 fis''4-. r4 fis''4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 106 \mark \default r4 fis''4-.\f fis''4-. | % 9
  r4 gis''4-. gis''4-. | % 10
  r4 eis''4-. eis''4-. | % 11
  r4 fis''4-. fis''4-. | % 12
  r4 fis''4-.\< fis''4-. | % 13
  r4 dis''4-. dis''4-. | % 14
  r4 dis''4-. dis''4-. | % 15
  r4 eis''4-.\! eis''4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 114 \mark \default r4 b'4-. r4 b'4-. | % 17
  r4 ais'4-. r4 ais'4-. | % 18
  r4 ais'4-. r4 ais'4-. | % 19
  r4 b'4-. r4 b'4-. | % 20
  r4 cis''4-.\< r4 cis''4-. | % 21
  r4 cis''4-. r4 cis''4-. | % 22
  r4 b'4-. r4 b'4-. | % 23
  r4 cis''4-.\! r4 cis''4-. | % 24
  \break
  \mark \default r4 ais'4-.\ff r4 ais'4-. | % 25
  r4 b'4-. r4 b'4-. | % 26
  r4 b'4-. r4 b'4-. | % 27
  r4 ais'4-. r4 ais'4-. | % 28
  r4 b'4-.\> r4 b'4-. | % 29
  r4 b'4-. r4 b'4-. | % 30
  r4 gis'4-.^\markup { \italic "rit." } r4 gis'4-. | % 31
  r4 ais'4-.\!\mp r4 ais'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 g'4-.\mp r4 g'4-. | % 9
  r4 aes'4-. r4 aes'4-. | % 10
  r4 g'4-. r4 g'4-. | % 11
  r4 bes'4-. r4 bes'4-. | % 12
  r4 bes'4-.\< r4 bes'4-. | % 13
  r4 c''4-. r4 c''4-. | % 14
  r4 c''4-. r4 c''4-. | % 15
  r4 d''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'1--\mf | % 17
  aes'1-- | % 18
  g'1-- \breathe | % 19
  bes'1-- | % 20
  bes'1--\< | % 21
  c''1-- \breathe | % 22
  c''1-- | % 23
  d''1--\! | % 24
  \break
  \mark \default g'4--\f g'2-- g'4-- \breathe | % 25
  aes'4-- aes'2-- aes'4-- | % 26
  g'4-- g'2-- g'4-- | % 27
  bes'4-- bes'2-- bes'4-- \breathe | % 28
  bes'4--\> bes'2-- bes'4-- | % 29
  c''4-- c''2-- c''4-- | % 30
  bes'4--^\markup { \italic "rit." } bes'2-- bes'4-- \breathe | % 31
  g'4--\!\mp g'2-- g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key c \minor \tempo "Allegro" 4. = 70 \mark \default r8 ees''8-.\mf ees''8-. r8 ees''8-. ees''8-. | % 1
  r8 f''8-. f''8-. r8 f''8-. f''8-. | % 2
  r8 g''8-. g''8-. r8 g''8-. g''8-. | % 3
  r8 f''8-. f''8-. r8 f''8-. f''8-. | % 4
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. | % 5
  r8 f''8-. f''8-. r8 f''8-. f''8-. | % 6
  r8 f''8-. f''8-. r8 f''8-. f''8-. | % 7
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. \breathe | % 8
  \break
  \key ees \major \mark \default ees''4.\mp ees''4. | % 9
  c''4. c''4. | % 10
  c''4. c''4. | % 11
  bes'4. bes'4. | % 12
  bes'4.\< bes'4. | % 13
  bes'4. bes'4. | % 14
  bes'2 \breathe bes'4 | % 15
  bes'2.\! | % 16
  \break
  \key c \minor \tempo "Più mosso" 4. = 75 \mark \default r8 f''8-.\f f''8-. r8 f''8-. f''8-. | % 17
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. | % 18
  r8 g''8-. g''8-. r8 g''8-. g''8-. | % 19
  r8 g''8-. g''8-. r8 g''8-. g''8-. | % 20
  r8 g''8-.\< g''8-. r8 g''8-. g''8-. | % 21
  r8 f''8-. f''8-. r8 f''8-. f''8-. | % 22
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. | % 23
  r8 d''8-.\! d''8-. r8 d''8-. d''8-. | % 24
  \break
  \mark \default r8 f''8-.\mf f''8-. r8 f''8-. f''8-. | % 25
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. | % 26
  r8 f''8-. f''8-. r8 f''8-. f''8-. | % 27
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. | % 28
  r8 ees''8-.\> ees''8-. r8 ees''8-. ees''8-. | % 29
  r8 d''8-. d''8-. r8 d''8-. d''8-. | % 30
  r8 f''8-.^\markup { \italic "rit." } f''8-. r8 f''8-. f''8-. | % 31
  r8 ees''8-.\!\mp ees''8-. r8 ees''8-. ees''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key dis \minor \tempo "Allegretto" 4 = 90 \mark \default r4 fis''2--\mp fis''4-- | % 1
  r4 fis''2-- fis''4-- | % 2
  r4 gis''2-- gis''4-- | % 3
  r4 eis''2-- eis''4-- | % 4
  r4 fis''2-- fis''4-- | % 5
  r4 dis''2-- dis''4-- | % 6
  r4 dis''2-- dis''4-- | % 7
  r4 cisis''2-- cisis''4-- | % 8
  \break
  \mark \default r4 fis''4-. r4 fis''4-. | % 9
  r4 fis''4-. r4 fis''4-. | % 10
  r4 gis''4-. r4 gis''4-. | % 11
  r4 eis''4-. r4 eis''4-. | % 12
  r4 fis''4-.\< r4 fis''4-. | % 13
  r4 dis''4-. r4 dis''4-. | % 14
  r4 dis''4-. r4 dis''4-. | % 15
  r4 cisis''4-.\! r4 cisis''4-. | % 16
  \break
  \mark \default fis''1--\mf | % 17
  fis''1-- | % 18
  gis''1-- | % 19
  eis''1-- \breathe | % 20
  fis''1--\< | % 21
  dis''1-- | % 22
  dis''1-- | % 23
  cisis''1--\! \breathe | % 24
  \break
  \mark \default dis''4--\f dis''2-- dis''4-- | % 25
  dis''4-- dis''2-- dis''4-- | % 26
  b'4-- b'2-- b'4-- | % 27
  ais'4-- ais'2-- ais'4-- \breathe | % 28
  ais'4--\> ais'2-- ais'4-- | % 29
  b'4-- b'2-- b'4-- | % 30
  ais'4--^\markup { \italic "rit." } ais'2-- ais'4-- | % 31
  ais'4--\!\mp ais'2-- ais'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key aes \major \tempo "Waltz" 4 = 112 \mark \default r4 aes'4-.\mp aes'4-. | % 1
  r4 aes'4-. aes'4-. | % 2
  r4 bes'4-. bes'4-. | % 3
  r4 bes'4-. bes'4-. | % 4
  r4 c''4-. c''4-. | % 5
  r4 ees''4-. ees''4-. | % 6
  r4 des''4-. des''4-. | % 7
  r4 c''4-. c''4-. | % 8
  \break
  \mark \default r4 g'4-.\mf g'4-. | % 9
  r4 aes'4-. aes'4-. | % 10
  r4 aes'4-. aes'4-. | % 11
  r4 g'4-. g'4-. | % 12
  r4 aes'4-.\< aes'4-. | % 13
  r4 aes'4-. aes'4-. | % 14
  r4 aes'4-. aes'4-. | % 15
  r4 g'4-.\! g'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 120 \mark \default r4 c''4-.\f c''4-. | % 17
  r4 bes'4-. bes'4-. | % 18
  r4 aes'4-. aes'4-. | % 19
  r4 bes'4-. bes'4-. | % 20
  r4 c''4-.\< c''4-. | % 21
  r4 des''4-. des''4-. | % 22
  r4 des''4-. des''4-. | % 23
  r4 ees''4-.\! ees''4-. | % 24
  \break
  \mark \default des''4\mf des''4 des''4 | % 25
  c''2 c''4 | % 26
  des''4 des''4 des''4 | % 27
  c''2 c''4 | % 28
  des''4\> des''4 des''4 | % 29
  des''4 des''4 des''4 | % 30
  bes'2^\markup { \italic "rit." } \breathe bes'4 | % 31
  c''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key cis \major \tempo "Andante" 4 = 88 \mark \default r4 eis''4-.\mf | % 1
  r4 eis''4-. | % 2
  r4 dis''4-. | % 3
  r4 dis''4-. | % 4
  r4 eis''4-. | % 5
  r4 eis''4-. | % 6
  r4 fis''4-. | % 7
  r4 eis''4-. | % 8
  \break
  \key fis \major \mark \default b'2\mp | % 9
  b'2 | % 10
  gis'2 | % 11
  ais'2 | % 12
  ais'2\< | % 13
  b'2 | % 14
  ais'2 | % 15
  ais'2\! \breathe | % 16
  \break
  \key cis \major \mark \default ais'2--\mf | % 17
  cis''2-- | % 18
  bis'2-- | % 19
  dis''2-- | % 20
  cis''2--\< | % 21
  cis''2-- | % 22
  dis''2-- | % 23
  bis'2--\! | % 24
  \break
  \mark \default r4 eis''4--\f | % 25
  r4 eis''4-- | % 26
  r4 eis''4-- | % 27
  r4 fis''4-- | % 28
  r4 eis''4--\> | % 29
  r4 dis''4-- | % 30
  r4 dis''4--^\markup { \italic "rit." } | % 31
  r4 eis''4--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key ais \minor \tempo "Moderato" 4 = 66 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default ais'1~--\mp ais'4 | % 9
  ais'1~-- ais'4 | % 10
  ais'1~-- ais'4 \breathe | % 11
  gisis'1~-- gisis'4 | % 12
  ais'1~--\< ais'4 | % 13
  ais'1~-- ais'4 \breathe | % 14
  ais'1~-- ais'4 | % 15
  gisis'1~--\! gisis'4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default ais'1~--\mf ais'4 \breathe | % 17
  ais'1~-- ais'4 | % 18
  ais'1~-- ais'4 | % 19
  gisis'1~-- gisis'4 \breathe | % 20
  ais'1~--\< ais'4 | % 21
  ais'1~-- ais'4 | % 22
  ais'1~-- ais'4 \breathe | % 23
  gisis'1~--\! gisis'4 | % 24
  \break
  \mark \default cis''1~--\f cis''4 | % 25
  cis''1~-- cis''4 \breathe | % 26
  dis''1~-- dis''4 | % 27
  bis'1~-- bis'4 | % 28
  cis''1~--\> cis''4 \breathe | % 29
  cis''1~-- cis''4 | % 30
  bis'1~--^\markup { \italic "rit." } bis'4 | % 31
  cis''1~--\!\mp cis''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key cis \major \tempo "Moderato" 4 = 92 \mark \default r4 cis''2--\mp cis''4-- | % 1
  r4 bis'2-- bis'4-- | % 2
  r4 cis''2-- cis''4-- | % 3
  r4 bis'2-- bis'4-- | % 4
  r4 cis''2-- cis''4-- | % 5
  r4 bis'2-- bis'4-- | % 6
  r4 cis''2-- cis''4-- | % 7
  r4 bis'2-- bis'4-- | % 8
  \break
  \mark \default r4 cis''4-. r4 cis''4-. | % 9
  r4 bis'4-. r4 bis'4-. | % 10
  r4 cis''4-. r4 cis''4-. | % 11
  r4 bis'4-. r4 bis'4-. | % 12
  r4 cis''4-.\< r4 cis''4-. | % 13
  r4 bis'4-. r4 bis'4-. | % 14
  r4 cis''4-. r4 cis''4-. | % 15
  r4 bis'4-.\! r4 bis'4-. | % 16
  \break
  \mark \default cis''1--\mf | % 17
  bis'1-- | % 18
  cis''1-- | % 19
  bis'1-- \breathe | % 20
  cis''1--\< | % 21
  bis'1-- | % 22
  cis''1-- | % 23
  bis'1--\! | % 24
  \break
  \mark \default gis'4--\f gis'2-- \breathe gis'4-- | % 25
  gis'4-- gis'2-- gis'4-- | % 26
  ais'4-- ais'2-- ais'4-- | % 27
  gis'4-- gis'2-- gis'4-- | % 28
  gis'4--\> gis'2-- gis'4-- \breathe | % 29
  ais'4-- ais'2-- ais'4-- | % 30
  gis'4--^\markup { \italic "rit." } gis'2-- gis'4-- | % 31
  eis'4--\!\mp eis'2-- eis'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Bossa nova" 4 = 102 \mark \default r8 c''8-.\mf r8 c''8-. r8 c''8-. r8 c''8-. | % 1
  r8 c''8-. r8 c''8-. r4 c''4-. | % 2
  r8 des''8-. r8 des''8-. r8 des''8-. r8 des''8-. | % 3
  r8 ees''8-. r8 ees''8-. r4 ees''4-. | % 4
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 5
  r8 c''8-. r8 c''8-. r4 c''4-. | % 6
  r8 des''8-. r8 des''8-. r8 des''8-. r8 des''8-. | % 7
  r8 c''8-. r8 c''8-. r4 c''4-. | % 8
  \break
  \key ees \major \mark \default r8 g'8-.\mp r8 g'8-. r8 g'8-. r8 g'8-. | % 9
  r8 aes'8-. r8 aes'8-. r4 aes'4-. | % 10
  r8 aes'8-. r8 aes'8-. r8 aes'8-. r8 aes'8-. | % 11
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 12
  r8 bes'8-.\< r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 13
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 14
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 15
  r8 bes'8-.\! r8 bes'8-. r4 bes'4-. | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 110 \mark \default r8 des''8-.\mf r8 des''8-. r8 des''8-. r8 des''8-. | % 17
  r8 des''8-. r8 des''8-. r4 des''4-. | % 18
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 19
  r8 c''8-. r8 c''8-. r4 c''4-. | % 20
  r8 des''8-.\< r8 des''8-. r8 des''8-. r8 des''8-. | % 21
  r8 c''8-. r8 c''8-. r4 c''4-. | % 22
  r8 des''8-. r8 des''8-. r8 des''8-. r8 des''8-. | % 23
  r8 des''8-.\! r8 des''8-. r4 des''4-. | % 24
  \break
  \mark \default r8 c''8-.\f r8 c''8-. r8 c''8-. r8 c''8-. | % 25
  r8 c''8-. r8 c''8-. r4 c''4-. | % 26
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 27
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 28
  r8 aes'8-.\> r8 aes'8-. r8 aes'8-. r8 aes'8-. | % 29
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 30
  r8 bes'8-.^\markup { \italic "rit." } r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 31
  r8 c''8-.\!\mp r8 c''8-. r4 c''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key b \major \tempo "Allegretto" 4. = 74 \mark \default r8 dis''8-.\mf dis''8-. r8 dis''8-. dis''8-. | % 1
  r8 dis''8-. dis''8-. r8 dis''8-. dis''8-. | % 2
  r8 e''8-. e''8-. r8 e''8-. e''8-. | % 3
  r8 e''8-. e''8-. r8 e''8-. e''8-. | % 4
  r8 dis''8-. dis''8-. r8 dis''8-. dis''8-. | % 5
  r8 dis''8-. dis''8-. r8 dis''8-. dis''8-. | % 6
  r8 e''8-. e''8-. r8 e''8-. e''8-. | % 7
  r8 dis''8-. dis''8-. r8 dis''8-. dis''8-. \breathe | % 8
  \break
  \key e \major \mark \default e''4.\mp e''4. | % 9
  cis''2. | % 10
  cis''4. cis''4. | % 11
  b'2. | % 12
  b'4.\< b'4. | % 13
  b'2. | % 14
  b'4. b'4. \breathe | % 15
  b'2.\! | % 16
  \break
  \key b \major \mark \default r8 b'8-.\f b'8-. r8 b'8-. b'8-. | % 17
  r8 b'8-. b'8-. r8 b'8-. b'8-. | % 18
  r8 b'8-. b'8-. r8 b'8-. b'8-. | % 19
  r8 b'8-. b'8-. r8 b'8-. b'8-. | % 20
  r8 b'8-.\< b'8-. r8 b'8-. b'8-. | % 21
  r8 fis'8-. fis'8-. r8 fis'8-. fis'8-. | % 22
  r8 gis'8-. gis'8-. r8 gis'8-. gis'8-. | % 23
  r8 ais'8-.\! ais'8-. r8 ais'8-. ais'8-. | % 24
  \break
  \mark \default r8 dis''8-.\mf dis''8-. r8 dis''8-. dis''8-. | % 25
  r8 dis''8-. dis''8-. r8 dis''8-. dis''8-. | % 26
  r8 e''8-. e''8-. r8 e''8-. e''8-. | % 27
  r8 e''8-. e''8-. r8 e''8-. e''8-. | % 28
  r8 dis''8-.\> dis''8-. r8 dis''8-. dis''8-. | % 29
  r8 cis''8-. cis''8-. r8 cis''8-. cis''8-. | % 30
  r8 cis''8-.^\markup { \italic "rit." } cis''8-. r8 cis''8-. cis''8-. | % 31
  r8 dis''8-.\!\mp dis''8-. r8 dis''8-. dis''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Medium swing" 4 = 120 \mark \default r4 gis'4-.\mf r4 gis'4-. | % 1
  gis'4.-- gis'8-. r2 | % 2
  r4 a'4-. r4 a'4-. | % 3
  a'4.-- a'8-. r2 | % 4
  r4 gis'4-. r4 gis'4-. | % 5
  gis'4.-- gis'8-. r2 | % 6
  r4 fis'4-. r4 fis'4-. | % 7
  gis'4.-- gis'8-. r2 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 120 \mark \default r4 e''4-.\mp e''4-. | % 9
  r4 cis''4-. cis''4-. | % 10
  r4 cis''4-. cis''4-. | % 11
  r4 dis''4-. dis''4-. | % 12
  r4 e''4-.\< e''4-. | % 13
  r4 e''4-. e''4-. | % 14
  r4 fis''4-. fis''4-. | % 15
  r4 dis''4-.\! dis''4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 129 \mark \default r4 b'4-.\f r4 b'4-. | % 17
  a'4.-- a'8-. r2 | % 18
  r4 b'4-. r4 b'4-. | % 19
  cis''4.-- cis''8-. r2 | % 20
  r4 b'4-.\< r4 b'4-. | % 21
  a'4.-- a'8-. r2 | % 22
  r4 a'4-. r4 a'4-. | % 23
  fis'4.--\! fis'8-. r2 | % 24
  \break
  \mark \default r4 gis'4-.\mf r4 gis'4-. | % 25
  a'4.-- a'8-. r2 | % 26
  r4 a'4-. r4 a'4-. | % 27
  gis'4.-- gis'8-. r2 | % 28
  r4 a'4-.\> r4 a'4-. | % 29
  a'4.-- a'8-. r2 | % 30
  r4 fis'4-.^\markup { \italic "rit." } r4 fis'4-. | % 31
  gis'4.--\!\mp gis'8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key cis \major \tempo "Andante" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default gis'2.--\mp | % 9
  ais'2.-- | % 10
  ais'2.-- | % 11
  bis'2.-- \breathe | % 12
  cis''2.--\< | % 13
  cis''2.-- | % 14
  cis''2.-- | % 15
  dis''2.--\! \breathe | % 16
  \break
  \mark \default gis'2.--\mf | % 17
  ais'2.-- | % 18
  ais'2.-- | % 19
  bis'2.-- \breathe | % 20
  cis''2.--\< | % 21
  cis''2.-- | % 22
  cis''2.-- | % 23
  dis''2.--\! \breathe | % 24
  \break
  \mark \default eis''2.--\f | % 25
  eis''2.-- | % 26
  fis''2.-- | % 27
  dis''2.-- \breathe | % 28
  eis''2.--\> | % 29
  eis''2.-- | % 30
  dis''2.--^\markup { \italic "rit." } | % 31
  eis''2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key fis \major \tempo "Moderato" 4 = 90 \mark \default r4 ais'4-.\mf r4 ais'4-. r4 | % 1
  r4 b'4-. r4 b'4-. r4 | % 2
  r4 cis''4-. r4 cis''4-. r4 | % 3
  r4 ais'4-. r4 ais'4-. r4 | % 4
  r4 ais'4-. r4 ais'4-. r4 | % 5
  r4 b'4-. r4 b'4-. r4 | % 6
  r4 cis''4-. r4 cis''4-. r4 | % 7
  r4 cis''4-. r4 cis''4-. r4 | % 8
  \break
  \key cis \major \mark \default gis'4--\mp gis'2-- gis'4-- r4 | % 9
  fis'4-- fis'2-- fis'4-- r4 | % 10
  gis'4-- gis'2-- gis'4-- r4 | % 11
  gis'4-- gis'2-- gis'4-- r4 | % 12
  ais'4--\< ais'2-- ais'4-- r4 | % 13
  ais'4-- ais'2-- ais'4-- r4 | % 14
  fis'4-- fis'2-- fis'4-- r4 | % 15
  eis'4--\! eis'2-- eis'4-- r4 | % 16
  \break
  \key fis \major \tempo "Più mosso" 4 = 97 \mark \default ais'1~--\mf ais'4 | % 17
  b'1~-- b'4 | % 18
  ais'1~-- ais'4 | % 19
  gis'1~-- gis'4 \breathe | % 20
  ais'1~--\< ais'4 | % 21
  b'1~-- b'4 | % 22
  ais'1~-- ais'4 | % 23
  b'1~--\! b'4 | % 24
  \break
  \mark \default r4 fis'2--\f fis'2-- | % 25
  r4 fis'2-- fis'2-- | % 26
  r4 eis'2-- eis'2-- | % 27
  r4 fis'2-- fis'2-- | % 28
  r4 fis'2--\> fis'2-- | % 29
  r4 gis'2-- gis'2-- | % 30
  r4 gis'2--^\markup { \italic "rit." } gis'2-- | % 31
  r4 ais'2--\!\mp ais'2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Moderato" 4 = 80 \mark \default r4 b'2--\mp b'4-- | % 1
  r4 gis'2-- gis'4-- | % 2
  r4 gis'2-- gis'4-- | % 3
  r4 fisis'2-- fisis'4-- | % 4
  r4 b'2-- b'4-- | % 5
  r4 gis'2-- gis'4-- | % 6
  r4 gis'2-- gis'4-- | % 7
  r4 fisis'2-- fisis'4-- | % 8
  \break
  \mark \default r4 b'4-. r4 b'4-. | % 9
  r4 gis'4-. r4 gis'4-. | % 10
  r4 gis'4-. r4 gis'4-. | % 11
  r4 fisis'4-. r4 fisis'4-. | % 12
  r4 b'4-.\< r4 b'4-. | % 13
  r4 gis'4-. r4 gis'4-. | % 14
  r4 gis'4-. r4 gis'4-. | % 15
  r4 fisis'4-.\! r4 fisis'4-. | % 16
  \break
  \mark \default b'1--\mf | % 17
  gis'1-- | % 18
  gis'1-- | % 19
  fisis'1-- \breathe | % 20
  b'1--\< | % 21
  gis'1-- | % 22
  gis'1-- | % 23
  fisis'1--\! \breathe | % 24
  \break
  \mark \default dis''4--\f dis''2-- dis''4-- | % 25
  e''4-- e''2-- e''4-- | % 26
  e''4-- e''2-- e''4-- | % 27
  dis''4-- dis''2-- \breathe dis''4-- | % 28
  dis''4--\> dis''2-- dis''4-- | % 29
  e''4-- e''2-- e''4-- | % 30
  dis''4--^\markup { \italic "rit." } dis''2-- dis''4-- | % 31
  dis''4--\!\mp dis''2-- \breathe dis''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Adagio" 4 = 70 \mark \default r4 ees''2--\p ees''4-- | % 1
  r4 ees''2-- ees''4-- | % 2
  r4 c''2-- c''4-- | % 3
  r4 des''2-- des''4-- | % 4
  r4 c''2-- c''4-- | % 5
  r4 bes'2-- bes'4-- | % 6
  r4 bes'2-- bes'4-- | % 7
  r4 c''2-- c''4-- | % 8
  \break
  \mark \default r4 aes'4-.\mp r4 aes'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 aes'4-. r4 aes'4-. | % 11
  r4 aes'4-. r4 aes'4-. | % 12
  r4 aes'4-.\< r4 aes'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 bes'4-. r4 bes'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default aes'1--\f | % 17
  bes'1-- | % 18
  bes'1-- | % 19
  aes'1-- \breathe | % 20
  aes'1--\< | % 21
  aes'1-- | % 22
  bes'1-- | % 23
  g'1--\! \breathe | % 24
  \break
  \mark \default c''2\mf c''2 | % 25
  bes'4 bes'2 bes'4 | % 26
  g'2 g'2 | % 27
  aes'4 aes'2 \breathe aes'4 | % 28
  aes'2\> aes'2 | % 29
  bes'2 bes'2 | % 30
  bes'2.^\markup { \italic "rit." } bes'4 | % 31
  c''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Rhumba" 4 = 114 \mark \default r8 c''8-.\mf r8 c''8-. r8 c''8-. r8 c''8-. | % 1
  r8 c''8-. r8 c''8-. r4 c''4-. | % 2
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 3
  r8 c''8-. r8 c''8-. r4 c''4-. | % 4
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 5
  r8 c''8-. r8 c''8-. r4 c''4-. | % 6
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 7
  r8 aes'8-. r8 aes'8-. r4 aes'4-. | % 8
  \break
  \key aes \major \mark \default r8 c''8-.\mp r8 c''8-. r8 c''8-. r8 c''8-. | % 9
  r8 des''8-. r8 des''8-. r4 des''4-. | % 10
  r8 ees''8-. r8 ees''8-. r8 ees''8-. r8 ees''8-. | % 11
  r8 c''8-. r8 c''8-. r4 c''4-. | % 12
  r8 c''8-.\< r8 c''8-. r8 c''8-. r8 c''8-. | % 13
  r8 f''8-. r8 f''8-. r4 f''4-. | % 14
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 15
  r8 c''8-.\! r8 c''8-. r4 c''4-. | % 16
  \break
  \key f \minor \mark \default r8 c''8-.\mf r8 c''8-. r8 c''8-. r8 c''8-. | % 17
  r8 c''8-. r8 c''8-. r4 c''4-. | % 18
  r8 des''8-. r8 des''8-. r8 des''8-. r8 des''8-. | % 19
  r8 c''8-. r8 c''8-. r4 c''4-. | % 20
  r8 bes'8-.\< r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 21
  r8 aes'8-. r8 aes'8-. r4 aes'4-. | % 22
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 23
  r8 g'8-.\! r8 g'8-. r4 g'4-. | % 24
  \break
  \mark \default r8 aes'8-.\f r8 aes'8-. r8 aes'8-. r8 aes'8-. | % 25
  r8 aes'8-. r8 aes'8-. r4 aes'4-. | % 26
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 27
  r8 g'8-. r8 g'8-. r4 g'4-. | % 28
  r8 f'8-.\> r8 f'8-. r8 f'8-. r8 f'8-. | % 29
  r8 g'8-. r8 g'8-. r4 g'4-. | % 30
  r8 bes'8-.^\markup { \italic "rit." } r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 31
  r8 aes'8-.\!\mp r8 aes'8-. r4 aes'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key dis \minor \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ais'4-.\mp r4 ais'4-. | % 9
  r4 b'4-. r4 b'4-. | % 10
  r4 cis''4-. r4 cis''4-. | % 11
  r4 cis''4-. r4 cis''4-. | % 12
  r4 dis''4-.\< r4 dis''4-. | % 13
  r4 dis''4-. r4 dis''4-. | % 14
  r4 eis''4-. r4 eis''4-. | % 15
  r4 eis''4-.\! r4 eis''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default ais'1--\mf | % 17
  b'1-- | % 18
  cis''1-- \breathe | % 19
  cis''1-- | % 20
  dis''1--\< | % 21
  dis''1-- \breathe | % 22
  eis''1-- | % 23
  eis''1--\! | % 24
  \break
  \mark \default fis'4--\f fis'2-- \breathe fis'4-- | % 25
  gis'4-- gis'2-- gis'4-- | % 26
  gis'4-- gis'2-- gis'4-- | % 27
  ais'4-- ais'2-- \breathe ais'4-- | % 28
  b'4--\> b'2-- b'4-- | % 29
  b'4-- b'2-- b'4-- | % 30
  ais'4--^\markup { \italic "rit." } ais'2-- \breathe ais'4-- | % 31
  ais'4--\!\mp ais'2-- ais'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegro" 4 = 90 \mark \default r4 ees''2--\mp ees''4-- | % 1
  r4 d''2-- d''4-- | % 2
  r4 ees''2-- ees''4-- | % 3
  r4 d''2-- d''4-- | % 4
  r4 ees''2-- ees''4-- | % 5
  r4 d''2-- d''4-- | % 6
  r4 ees''2-- ees''4-- | % 7
  r4 bes'2-- bes'4-- | % 8
  \break
  \mark \default r4 ees''4-. r4 ees''4-. | % 9
  r4 d''4-. r4 d''4-. | % 10
  r4 ees''4-. r4 ees''4-. | % 11
  r4 d''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 ees''4-. | % 13
  r4 d''4-. r4 d''4-. | % 14
  r4 ees''4-. r4 ees''4-. | % 15
  r4 bes'4-.\! r4 bes'4-. | % 16
  \break
  \mark \default ees''1--\mf | % 17
  d''1-- | % 18
  ees''1-- | % 19
  d''1-- \breathe | % 20
  ees''1--\< | % 21
  d''1-- | % 22
  ees''1-- | % 23
  bes'1--\! \breathe | % 24
  \break
  \mark \default g'4--\f g'2-- g'4-- | % 25
  bes'4-- bes'2-- bes'4-- | % 26
  c''4-- c''2-- c''4-- | % 27
  bes'4-- bes'2-- bes'4-- \breathe | % 28
  bes'4--\> bes'2-- bes'4-- | % 29
  c''4-- c''2-- c''4-- | % 30
  bes'4--^\markup { \italic "rit." } bes'2-- bes'4-- | % 31
  g'4--\!\mp g'2-- g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Tempo di marcia" 4 = 108 \mark \default r4 eis''4-.\mf r4 eis''4-. | % 1
  r4 eis''4-. r4 eis''4-. | % 2
  r4 fis''4-. r4 fis''4-. | % 3
  r4 eis''4-. r4 eis''4-. | % 4
  r4 eis''4-. r4 eis''4-. | % 5
  r4 eis''4-. r4 eis''4-. | % 6
  r4 eis''4-. r4 eis''4-. | % 7
  r4 eis''4-. r4 eis''4-. | % 8
  \break
  \key cis \major \mark \default r4 gis'4-.\f r4 gis'4-. | % 9
  r4 gis'4-. r4 gis'4-. | % 10
  r4 gis'4-. r4 gis'4-. | % 11
  r4 fis'4-. r4 fis'4-. | % 12
  r4 gis'4-.\< r4 gis'4-. | % 13
  r4 ais'4-. r4 ais'4-. | % 14
  r4 fis'4-. r4 fis'4-. | % 15
  r4 eis'4-.\! r4 eis'4-. | % 16
  \break
  \key ais \minor \tempo "Più mosso" 4 = 116 \mark \default r4 ais'4-. r4 ais'4-. | % 17
  r4 ais'4-. r4 ais'4-. | % 18
  r4 bis'4-. r4 bis'4-. | % 19
  r4 bis'4-. r4 bis'4-. | % 20
  r4 ais'4-.\< r4 ais'4-. | % 21
  r4 ais'4-. r4 ais'4-. | % 22
  r4 ais'4-. r4 ais'4-. | % 23
  r4 gisis'4-.\! r4 gisis'4-. | % 24
  \break
  \mark \default r4 eis''4-.\ff r4 eis''4-. | % 25
  r4 eis''4-. r4 eis''4-. | % 26
  r4 fis''4-. r4 fis''4-. | % 27
  r4 eis''4-. r4 eis''4-. | % 28
  r4 cis''4-.\> r4 cis''4-. | % 29
  r4 bis'4-. r4 bis'4-. | % 30
  r4 dis''4-.^\markup { \italic "rit." } r4 dis''4-. | % 31
  r4 cis''4-.\!\mp r4 cis''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key dis \minor \tempo "Allegretto" 4 = 86 \mark \default r4 fis'4-.\mf r4 fis'4-. | % 1
  r4 gis'4-. r4 gis'4-. | % 2
  r4 fis'4-. r4 fis'4-. | % 3
  r4 gis'4-. r4 gis'4-. | % 4
  r4 fis'4-. r4 fis'4-. | % 5
  r4 gis'4-. r4 gis'4-. | % 6
  r4 gis'4-. r4 gis'4-. | % 7
  r4 fis'4-. r4 fis'4-. | % 8
  \break
  \key fis \major \mark \default ais'4--\mp ais'2-- ais'4-- | % 9
  b'4-- b'2-- b'4-- | % 10
  ais'4-- ais'2-- ais'4-- | % 11
  b'4-- b'2-- \breathe b'4-- | % 12
  ais'4--\< ais'2-- ais'4-- | % 13
  b'4-- b'2-- b'4-- | % 14
  b'4-- b'2-- b'4-- | % 15
  ais'4--\! ais'2-- \breathe ais'4-- | % 16
  \break
  \key dis \minor \mark \default ais'1--\mf | % 17
  ais'1-- | % 18
  b'1-- | % 19
  ais'1-- \breathe | % 20
  gis'1--\< | % 21
  fis'1-- | % 22
  gis'1-- | % 23
  eis'1--\! | % 24
  \break
  \mark \default r4 fis'2--\f fis'4-- | % 25
  r4 gis'2-- gis'4-- | % 26
  r4 fis'2-- fis'4-- | % 27
  r4 gis'2-- gis'4-- | % 28
  r4 fis'2--\> fis'4-- | % 29
  r4 eis'2-- eis'4-- | % 30
  r4 gis'2--^\markup { \italic "rit." } gis'4-- | % 31
  r4 fis'2--\!\mp fis'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegro maestoso" 2 = 48 \mark \default g'2\f g'2 | % 1
  aes'8 aes'4. aes'2 | % 2
  g'2 g'2 | % 3
  aes'8 aes'4. aes'2 | % 4
  g'2 \breathe g'2 | % 5
  aes'8 aes'4. aes'2 | % 6
  aes'2 aes'2 | % 7
  g'1 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 48 \mark \default r4 bes'4-.\mp bes'4-. | % 9
  r4 aes'4-. aes'4-. | % 10
  r4 g'4-. g'4-. | % 11
  r4 aes'4-. aes'4-. | % 12
  r4 g'4-.\< g'4-. | % 13
  r4 aes'4-. aes'4-. | % 14
  r4 aes'4-. aes'4-. | % 15
  r4 f'4-.\! f'4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 2 = 51 \mark \default bes'1--\f | % 17
  bes'1-- | % 18
  bes'1-- | % 19
  aes'1-- \breathe | % 20
  g'1--\< | % 21
  g'1-- | % 22
  aes'1-- | % 23
  bes'1--\! | % 24
  \break
  \mark \default r4 g'4-.\ff r4 g'4-. | % 25
  r4 aes'4-. r4 aes'4-. | % 26
  r4 g'4-. r4 g'4-. | % 27
  r4 aes'4-. r4 aes'4-. | % 28
  r4 g'4-.\> r4 g'4-. | % 29
  r4 f'4-. r4 f'4-. | % 30
  r4 f'4-.^\markup { \italic "rit." } r4 f'4-. | % 31
  r4 g'4-.\!\mp r4 g'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key f \minor \tempo "Moderato" 4 = 74 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default aes'1~--\mp aes'4 | % 9
  bes'1~-- bes'4 | % 10
  g'1~-- g'4 \breathe | % 11
  aes'1~-- aes'4 | % 12
  aes'1~--\< aes'4 | % 13
  bes'1~-- bes'4 \breathe | % 14
  g'1~-- g'4 | % 15
  g'1~--\! g'4 | % 16
  \break
  \mark \default aes'1~--\mf aes'4 \breathe | % 17
  bes'1~-- bes'4 | % 18
  g'1~-- g'4 | % 19
  aes'1~-- aes'4 \breathe | % 20
  aes'1~--\< aes'4 | % 21
  bes'1~-- bes'4 | % 22
  g'1~-- g'4 \breathe | % 23
  g'1~--\! g'4 | % 24
  \break
  \mark \default aes'1~--\f aes'4 | % 25
  bes'1~-- bes'4 \breathe | % 26
  bes'1~-- bes'4 | % 27
  c''1~-- c''4 | % 28
  des''1~--\> des''4 \breathe | % 29
  des''1~-- des''4 | % 30
  c''1~--^\markup { \italic "rit." } c''4 | % 31
  c''1~--\!\mp c''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \major \tempo "Latin groove" 4 = 110 \mark \default r8 dis''8-.\mf r8 dis''8-. r8 dis''8-. r8 dis''8-. | % 1
  r8 e''8-. r8 e''8-. r4 e''4-. | % 2
  r8 dis''8-. r8 dis''8-. r8 dis''8-. r8 dis''8-. | % 3
  r8 dis''8-. r8 dis''8-. r4 dis''4-. | % 4
  r8 e''8-. r8 e''8-. r8 e''8-. r8 e''8-. | % 5
  r8 e''8-. r8 e''8-. r4 e''4-. | % 6
  r8 fis''8-. r8 fis''8-. r8 fis''8-. r8 fis''8-. | % 7
  r8 dis''8-. r8 dis''8-. r4 dis''4-. | % 8
  \break
  \key fis \major \mark \default r8 dis''8-.\mp r8 dis''8-. r8 dis''8-. r8 dis''8-. | % 9
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 10
  r8 cis''8-. r8 cis''8-. r8 cis''8-. r8 cis''8-. | % 11
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 12
  r8 cis''8-.\< r8 cis''8-. r8 cis''8-. r8 cis''8-. | % 13
  r8 b'8-. r8 b'8-. r4 b'4-. | % 14
  r8 b'8-. r8 b'8-. r8 b'8-. r8 b'8-. | % 15
  r8 cis''8-.\! r8 cis''8-. r4 cis''4-. | % 16
  \break
  \key b \major \tempo "Più mosso" 4 = 118 \mark \default r8 fis'8-.\mf r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 17
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 18
  r8 gis'8-. r8 gis'8-. r8 gis'8-. r8 gis'8-. | % 19
  r8 gis'8-. r8 gis'8-. r4 gis'4-. | % 20
  r8 fis'8-.\< r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 21
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 22
  r8 gis'8-. r8 gis'8-. r8 gis'8-. r8 gis'8-. | % 23
  r8 ais'8-.\! r8 ais'8-. r4 ais'4-. | % 24
  \break
  \mark \default r8 b'8-.\f r8 b'8-. r8 b'8-. r8 b'8-. | % 25
  r8 b'8-. r8 b'8-. r4 b'4-. | % 26
  r8 b'8-. r8 b'8-. r8 b'8-. r8 b'8-. | % 27
  r8 b'8-. r8 b'8-. r4 b'4-. | % 28
  r8 b'8-.\> r8 b'8-. r8 b'8-. r8 b'8-. | % 29
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 30
  r8 cis''8-.^\markup { \italic "rit." } r8 cis''8-. r8 cis''8-. r8 cis''8-. | % 31
  r8 dis''8-.\!\mp r8 dis''8-. r4 dis''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Allegro" 4 = 100 \mark \default r4 ees''2--\mp ees''4-- | % 1
  r4 ees''2-- ees''4-- | % 2
  r4 c''2-- c''4-- | % 3
  r4 des''2-- des''4-- | % 4
  r4 c''2-- c''4-- | % 5
  r4 bes'2-- bes'4-- | % 6
  r4 aes'2-- aes'4-- | % 7
  r4 aes'2-- aes'4-- | % 8
  \break
  \mark \default r4 ees''4-. r4 ees''4-. | % 9
  r4 ees''4-. r4 ees''4-. | % 10
  r4 c''4-. r4 c''4-. | % 11
  r4 des''4-. r4 des''4-. | % 12
  r4 c''4-.\< r4 c''4-. | % 13
  r4 bes'4-. r4 bes'4-. | % 14
  r4 aes'4-. r4 aes'4-. | % 15
  r4 aes'4-.\! r4 aes'4-. | % 16
  \break
  \mark \default ees''1--\mf | % 17
  ees''1-- | % 18
  c''1-- | % 19
  des''1-- | % 20
  c''1--\< \breathe | % 21
  bes'1-- | % 22
  aes'1-- | % 23
  aes'1--\! | % 24
  \break
  \mark \default ees''4--\f ees''2-- ees''4-- | % 25
  ees''4-- ees''2-- \breathe ees''4-- | % 26
  c''4-- c''2-- c''4-- | % 27
  des''4-- des''2-- des''4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  f''4-- f''2-- f''4-- | % 30
  ees''4--^\markup { \italic "rit." } ees''2-- \breathe ees''4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key c \minor \tempo "Andante" 4. = 36 \mark \default r4 ees''2--\pp ees''2-- ees''4-- | % 1
  r4 ees''2-- ees''2-- ees''4-- | % 2
  r4 g''2-- g''2-- g''4-- | % 3
  r4 f''2-- f''2-- f''4-- | % 4
  r4 ees''2-- ees''2-- ees''4-- | % 5
  r4 ees''2-- ees''2-- ees''4-- | % 6
  r4 d''2-- d''2-- d''4-- | % 7
  r4 ees''2-- ees''2-- ees''4-- | % 8
  \break
  \mark \default r4 ees''2--\p ees''2-- ees''4-- | % 9
  r4 d''2-- d''2-- d''4-- | % 10
  r4 d''2-- d''2-- d''4-- | % 11
  r4 c''2-- c''2-- c''4-- | % 12
  r4 c''2--\< c''2-- c''4-- | % 13
  r4 b'2-- b'2-- b'4-- | % 14
  r4 c''2-- c''2-- c''4-- | % 15
  r4 b'2--\! b'2-- b'4-- | % 16
  \break
  \tempo "Più mosso" 4. = 38 \mark \default r4 aes'4-.\mp r4 aes'4-. r4 aes'4-. | % 17
  r4 g'4-. r4 g'4-. r4 g'4-. | % 18
  r4 f'4-. r4 f'4-. r4 f'4-. | % 19
  r4 aes'4-. r4 aes'4-. r4 aes'4-. | % 20
  r4 aes'4-.\< r4 aes'4-. r4 aes'4-. | % 21
  r4 g'4-. r4 g'4-. r4 g'4-. | % 22
  r4 ees'4-. r4 ees'4-. r4 ees'4-. | % 23
  r4 d'4-.\! r4 d'4-. r4 d'4-. | % 24
  \break
  \mark \default r4 c''2--\p c''2-- c''4-- | % 25
  r4 c''2-- c''2-- c''4-- | % 26
  r4 ees''2-- ees''2-- ees''4-- | % 27
  r4 aes''2-- aes''2-- aes''4-- | % 28
  r4 aes''2--\> aes''2-- aes''4-- | % 29
  r4 f''2-- f''2-- f''4-- | % 30
  r4 f''2--^\markup { \italic "rit." } f''2-- f''4-- | % 31
  r4 ees''2--\!\mp ees''2-- ees''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key fis \major \tempo "March" 4 = 106 \mark \default r4 ais'4-.\mf r4 ais'4-. | % 1
  r4 b'4-. r4 b'4-. | % 2
  r4 cis''4-. r4 cis''4-. | % 3
  r4 ais'4-. r4 ais'4-. | % 4
  r4 ais'4-. r4 ais'4-. | % 5
  r4 b'4-. r4 b'4-. | % 6
  r4 cis''4-. r4 cis''4-. | % 7
  r4 ais'4-. r4 ais'4-. | % 8
  \break
  \key b \major \mark \default r4 fis''4-.\f r4 fis''4-. | % 9
  r4 e''4-. r4 e''4-. | % 10
  r4 fis''4-. r4 fis''4-. | % 11
  r4 fis''4-. r4 fis''4-. | % 12
  r4 gis''4-.\< r4 gis''4-. | % 13
  r4 gis''4-. r4 gis''4-. | % 14
  r4 e''4-. r4 e''4-. | % 15
  r4 dis''4-.\! r4 dis''4-. | % 16
  \break
  \key fis \major \mark \default r4 cis''4-. r4 cis''4-. | % 17
  r4 dis''4-. r4 dis''4-. | % 18
  r4 dis''4-. r4 dis''4-. | % 19
  r4 eis''4-. r4 eis''4-. | % 20
  r4 gis''4-.\< r4 gis''4-. | % 21
  r4 fis''4-. r4 fis''4-. | % 22
  r4 gis''4-. r4 gis''4-. | % 23
  r4 eis''4-.\! r4 eis''4-. | % 24
  \break
  \mark \default r4 fis'4-.\ff r4 fis'4-. | % 25
  r4 fis'4-. r4 fis'4-. | % 26
  r4 eis'4-. r4 eis'4-. | % 27
  r4 fis'4-. r4 fis'4-. | % 28
  r4 fis'4-.\> r4 fis'4-. | % 29
  r4 gis'4-. r4 gis'4-. | % 30
  r4 gis'4-.^\markup { \italic "rit." } r4 gis'4-. | % 31
  r4 ais'4-.\!\mp r4 ais'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key gis \minor \tempo "Andante" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default dis'2.--\mp | % 9
  e'2.-- | % 10
  fis'2.-- | % 11
  fis'2.-- \breathe | % 12
  gis'2.--\< | % 13
  gis'2.-- | % 14
  fisis'2.-- | % 15
  fisis'2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default dis'2.--\mf | % 17
  e'2.-- | % 18
  fis'2.-- | % 19
  fis'2.-- \breathe | % 20
  gis'2.--\< | % 21
  gis'2.-- | % 22
  fisis'2.-- | % 23
  fisis'2.--\! \breathe | % 24
  \break
  \mark \default b'2.--\f | % 25
  cis''2.-- | % 26
  cis''2.-- | % 27
  dis''2.-- \breathe | % 28
  e''2.--\> | % 29
  e''2.-- | % 30
  dis''2.--^\markup { \italic "rit." } | % 31
  dis''2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key cis \major \tempo "Allegretto" 4 = 84 \mark \default r4 eis''2--\mp eis''4-- | % 1
  r4 eis''2-- eis''4-- | % 2
  r4 fis''2-- fis''4-- | % 3
  r4 dis''2-- dis''4-- | % 4
  r4 eis''2-- eis''4-- | % 5
  r4 eis''2-- eis''4-- | % 6
  r4 fis''2-- fis''4-- | % 7
  r4 dis''2-- dis''4-- | % 8
  \break
  \mark \default r4 eis''4-. r4 eis''4-. | % 9
  r4 eis''4-. r4 eis''4-. | % 10
  r4 fis''4-. r4 fis''4-. | % 11
  r4 dis''4-. r4 dis''4-. | % 12
  r4 eis''4-.\< r4 eis''4-. | % 13
  r4 eis''4-. r4 eis''4-. | % 14
  r4 fis''4-. r4 fis''4-. | % 15
  r4 dis''4-.\! r4 dis''4-. | % 16
  \break
  \mark \default eis''1--\mf | % 17
  eis''1-- | % 18
  fis''1-- | % 19
  dis''1-- \breathe | % 20
  eis''1--\< | % 21
  eis''1-- | % 22
  fis''1-- | % 23
  dis''1--\! \breathe | % 24
  \break
  \mark \default gis'4--\f gis'2-- gis'4-- | % 25
  ais'4-- ais'2-- ais'4-- | % 26
  ais'4-- ais'2-- ais'4-- | % 27
  bis'4-- bis'2-- \breathe bis'4-- | % 28
  cis''4--\> cis''2-- cis''4-- | % 29
  ais'4-- ais'2-- ais'4-- | % 30
  gis'4--^\markup { \italic "rit." } gis'2-- gis'4-- | % 31
  gis'4--\!\mp gis'2-- \breathe gis'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Medium swing" 4 = 104 \mark \default r4 cis''4-.\mf r4 cis''4-. | % 1
  bis'4.-- bis'8-. r2 | % 2
  r4 cis''4-. r4 cis''4-. | % 3
  dis''4.-- dis''8-. r2 | % 4
  r4 cis''4-. r4 cis''4-. | % 5
  bis'4.-- bis'8-. r2 | % 6
  r4 dis''4-. r4 dis''4-. | % 7
  cis''4.-- cis''8-. r2 | % 8
  \break
  \key cis \major \mark \default r4 dis''4-.\mp r4 dis''4-. | % 9
  dis''4.-- dis''8-. r2 | % 10
  r4 dis''4-. r4 dis''4-. | % 11
  eis''4.-- eis''8-. r2 | % 12
  r4 eis''4-.\< r4 eis''4-. | % 13
  fis''4.-- fis''8-. r2 | % 14
  r4 fis''4-. r4 fis''4-. | % 15
  eis''4.--\! eis''8-. r2 | % 16
  \break
  \key ais \minor \tempo "Più mosso" 4 = 112 \mark \default r4 dis''4-.\f r4 dis''4-. | % 17
  cis''4.-- cis''8-. r2 | % 18
  r4 gisis'4-. r4 gisis'4-. | % 19
  ais'4.-- ais'8-. r2 | % 20
  r4 bis'4-.\< r4 bis'4-. | % 21
  cis''4.-- cis''8-. r2 | % 22
  r4 dis''4-. r4 dis''4-. | % 23
  bis'4.--\! bis'8-. r2 | % 24
  \break
  \mark \default r4 cis''4-.\mf r4 cis''4-. | % 25
  bis'4.-- bis'8-. r2 | % 26
  r4 cis''4-. r4 cis''4-. | % 27
  ais'4.-- ais'8-. r2 | % 28
  r4 ais'4-.\> r4 ais'4-. | % 29
  bis'4.-- bis'8-. r2 | % 30
  r4 dis''4-.^\markup { \italic "rit." } r4 dis''4-. | % 31
  cis''4.--\!\mp cis''8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Bossa nova" 4 = 108 \mark \default r8 g'8-.\mf r8 g'8-. r8 g'8-. r8 g'8-. | % 1
  r8 g'8-. r8 g'8-. r4 g'4-. | % 2
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 3
  r8 aes'8-. r8 aes'8-. r4 aes'4-. | % 4
  r8 aes'8-. r8 aes'8-. r8 aes'8-. r8 aes'8-. | % 5
  r8 aes'8-. r8 aes'8-. r4 aes'4-. | % 6
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 7
  r8 g'8-. r8 g'8-. r4 g'4-. | % 8
  \break
  \key aes \major \mark \default r8 bes'8-.\mp r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 9
  r8 c''8-. r8 c''8-. r4 c''4-. | % 10
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 11
  r8 des''8-. r8 des''8-. r4 des''4-. | % 12
  r8 des''8-.\< r8 des''8-. r8 des''8-. r8 des''8-. | % 13
  r8 des''8-. r8 des''8-. r4 des''4-. | % 14
  r8 des''8-. r8 des''8-. r8 des''8-. r8 des''8-. | % 15
  r8 c''8-.\! r8 c''8-. r4 c''4-. | % 16
  \break
  \key ees \major \mark \default r8 ees''8-.\mf r8 ees''8-. r8 ees''8-. r8 ees''8-. | % 17
  r8 d''8-. r8 d''8-. r4 d''4-. | % 18
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 19
  r8 ees''8-. r8 ees''8-. r4 ees''4-. | % 20
  r8 bes'8-.\< r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 21
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 22
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 23
  r8 d''8-.\! r8 d''8-. r4 d''4-. | % 24
  \break
  \mark \default r8 d''8-.\f r8 d''8-. r8 d''8-. r8 d''8-. | % 25
  r8 ees''8-. r8 ees''8-. r4 ees''4-. | % 26
  r8 ees''8-. r8 ees''8-. r8 ees''8-. r8 ees''8-. | % 27
  r8 ees''8-. r8 ees''8-. r4 ees''4-. | % 28
  r8 ees''8-.\> r8 ees''8-. r8 ees''8-. r8 ees''8-. | % 29
  r8 f''8-. r8 f''8-. r4 f''4-. | % 30
  r8 f''8-.^\markup { \italic "rit." } r8 f''8-. r8 f''8-. r8 f''8-. | % 31
  r8 g''8-.\!\mp r8 g''8-. r4 g''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Straight eighths" 4 = 110 \mark \default r4 ais'4->\mf r4 ais'4-> | % 1
  r4 ais'4-> r4 ais'4-> | % 2
  r4 gis'4-> r4 gis'4-> | % 3
  r4 b'4-> r4 b'8-> b'8-> | % 4
  r4 ais'4-> r4 ais'4-> | % 5
  r4 ais'4-> r4 ais'4-> | % 6
  r4 b'4-> r4 b'4-> | % 7
  r4 ais'4-> r4 ais'8-> ais'8-> | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default r4 ais'4-.\mp ais'4-. | % 9
  r4 ais'4-. ais'4-. | % 10
  r4 b'4-. b'4-. | % 11
  r4 b'4-. b'4-. | % 12
  r4 b'4-.\< b'4-. | % 13
  r4 ais'4-. ais'4-. | % 14
  r4 b'4-. b'4-. | % 15
  r4 cis''4-.\! cis''4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default r4 b'4->\f r4 b'4-> | % 17
  r4 ais'4-> r4 ais'4-> | % 18
  r4 b'4-> r4 b'4-> | % 19
  r4 b'4-> r4 b'8-> b'8-> | % 20
  r4 b'4->\< r4 b'4-> | % 21
  r4 ais'4-> r4 ais'4-> | % 22
  r4 b'4-> r4 b'4-> | % 23
  r4 cis''4->\! r4 cis''8-> cis''8-> | % 24
  \break
  \mark \default r4 b'4->\ff r4 b'4-> | % 25
  r4 cis''4-> r4 cis''4-> | % 26
  r4 cis''4-> r4 cis''4-> | % 27
  r4 ais'4-> r4 ais'8-> ais'8-> | % 28
  r4 b'4->\> r4 b'4-> | % 29
  r4 b'4-> r4 b'4-> | % 30
  r4 gis'4->^\markup { \italic "rit." } r4 gis'4-> | % 31
  r4 ais'4->\!\mp r4 ais'8-> ais'8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Adagio" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ais'4-.\mp r4 ais'4-. | % 9
  r4 ais'4-. r4 ais'4-. | % 10
  r4 ais'4-. r4 ais'4-. | % 11
  r4 bis'4-. r4 bis'4-. | % 12
  r4 cis''4-.\< r4 cis''4-. | % 13
  r4 cis''4-. r4 cis''4-. | % 14
  r4 dis''4-. r4 dis''4-. | % 15
  r4 bis'4-.\! r4 bis'4-. | % 16
  \break
  \mark \default ais'1--\mf | % 17
  ais'1-- | % 18
  ais'1-- \breathe | % 19
  bis'1-- | % 20
  cis''1--\< | % 21
  cis''1-- | % 22
  dis''1-- \breathe | % 23
  bis'1--\! | % 24
  \break
  \mark \default cis''4--\f cis''2-- cis''4-- | % 25
  cis''4-- cis''2-- cis''4-- | % 26
  dis''4-- dis''2-- \breathe dis''4-- | % 27
  bis'4-- bis'2-- bis'4-- | % 28
  cis''4--\> cis''2-- cis''4-- | % 29
  cis''4-- cis''2-- cis''4-- \breathe | % 30
  bis'4--^\markup { \italic "rit." } bis'2-- bis'4-- | % 31
  cis''4--\!\mp cis''2-- cis''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key cis \minor \tempo "Alla marcia" 4 = 102 \mark \default r8 e''8-.\mf r8 e''8-. | % 1
  r8 e''8-. r8 e''8-. | % 2
  r8 dis''8-. r8 dis''8-. | % 3
  r8 fis''8-. r8 fis''8-. | % 4
  r8 e''8-. r8 e''8-. | % 5
  r8 e''8-. r8 e''8-. | % 6
  r8 dis''8-. r8 dis''8-. | % 7
  r8 e''8-. r8 e''8-. | % 8
  \break
  \key e \major \mark \default r8 b'8-.\f r8 b'8-. | % 9
  r8 b'8-. r8 b'8-. | % 10
  r8 cis''8-. r8 cis''8-. | % 11
  r8 cis''8-. r8 cis''8-. | % 12
  r8 dis''8-.\< r8 dis''8-. | % 13
  r8 e''8-. r8 e''8-. | % 14
  r8 e''8-. r8 e''8-. | % 15
  r8 e''8-.\! r8 e''8-. | % 16
  \break
  \key cis \minor \tempo "Più mosso" 4 = 110 \mark \default r8 fis''8-. r8 fis''8-. | % 17
  r8 fis''8-. r8 fis''8-. | % 18
  r8 e''8-. r8 e''8-. | % 19
  r8 e''8-. r8 e''8-. | % 20
  r8 fis''8-.\< r8 fis''8-. | % 21
  r8 fis''8-. r8 fis''8-. | % 22
  r8 e''8-. r8 e''8-. | % 23
  r8 dis''8-.\! r8 dis''8-. | % 24
  \break
  \mark \default r8 fis''8-.\ff r8 fis''8-. | % 25
  r8 e''8-. r8 e''8-. | % 26
  r8 dis''8-. r8 dis''8-. | % 27
  r8 e''8-. r8 e''8-. | % 28
  r8 e''8-.\> r8 e''8-. | % 29
  r8 dis''8-. r8 dis''8-. | % 30
  r8 fis''8-.^\markup { \italic "rit." } r8 fis''8-. | % 31
  r8 e''8-.\!\mp r8 e''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Allegretto" 4 = 100 \mark \default r4 cis''2--\mp cis''4-- | % 1
  r4 cis''2-- cis''4-- | % 2
  r4 bis'2-- bis'4-- | % 3
  r4 cis''2-- cis''4-- | % 4
  r4 cis''2-- cis''4-- | % 5
  r4 cis''2-- cis''4-- | % 6
  r4 bis'2-- bis'4-- | % 7
  r4 cis''2-- cis''4-- | % 8
  \break
  \mark \default r4 cis''4-. r4 cis''4-. | % 9
  r4 cis''4-. r4 cis''4-. | % 10
  r4 bis'4-. r4 bis'4-. | % 11
  r4 cis''4-. r4 cis''4-. | % 12
  r4 cis''4-.\< r4 cis''4-. | % 13
  r4 cis''4-. r4 cis''4-. | % 14
  r4 bis'4-. r4 bis'4-. | % 15
  r4 cis''4-.\! r4 cis''4-. | % 16
  \break
  \mark \default cis''1--\mf | % 17
  cis''1-- | % 18
  bis'1-- | % 19
  cis''1-- | % 20
  cis''1--\< \breathe | % 21
  cis''1-- | % 22
  bis'1-- | % 23
  cis''1--\! | % 24
  \break
  \mark \default eis'4--\f eis'2-- eis'4-- | % 25
  ais'4-- ais'2-- \breathe ais'4-- | % 26
  gis'4-- gis'2-- gis'4-- | % 27
  ais'4-- ais'2-- ais'4-- | % 28
  gis'4--\> gis'2-- gis'4-- | % 29
  ais'4-- ais'2-- ais'4-- | % 30
  gis'4--^\markup { \italic "rit." } gis'2-- \breathe gis'4-- | % 31
  eis'4--\!\mp eis'2-- eis'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key f \minor \tempo "Jig tempo" 4. = 46 \mark \default r8 c''8-.\mf c''8-. r8 c''8-. c''8-. r2. | % 1
  r8 des''8-. des''8-. r8 des''8-. des''8-. r2. | % 2
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. r2. | % 3
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. r2. | % 4
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. r2. | % 5
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. r2. | % 6
  r8 g'8-. g'8-. r8 g'8-. g'8-. r2. | % 7
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. r2. | % 8
  \break
  \mark \default ees''2.\mp ees''2. | % 9
  ees''4. ees''4. ees''4. ees''4. | % 10
  f''2. \breathe f''2. | % 11
  f''4. f''4. f''4. f''4. | % 12
  f''2.\< f''2. \breathe | % 13
  f''2. f''2. | % 14
  f''2. f''2. | % 15
  e''1.\! | % 16
  \break
  \tempo "Più mosso" 4. = 49 \mark \default r8 c''8-.\f c''8-. r8 c''8-. c''8-. r2. | % 17
  r8 des''8-. des''8-. r8 des''8-. des''8-. r2. | % 18
  r8 c''8-. c''8-. r8 c''8-. c''8-. r2. | % 19
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. r2. | % 20
  r8 aes'8-.\< aes'8-. r8 aes'8-. aes'8-. r2. | % 21
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. r2. | % 22
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. r2. | % 23
  r8 g'8-.\! g'8-. r8 g'8-. g'8-. r2. | % 24
  \break
  \mark \default r8 bes'8-.\mf bes'8-. r8 bes'8-. bes'8-. r2. | % 25
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. r2. | % 26
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. r2. | % 27
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. r2. | % 28
  r8 aes'8-.\> aes'8-. r8 aes'8-. aes'8-. r2. | % 29
  r8 g'8-. g'8-. r8 g'8-. g'8-. r2. | % 30
  r8 bes'8-.^\markup { \italic "rit." } bes'8-. r8 bes'8-. bes'8-. r2. | % 31
  r8 aes'8-.\!\mp aes'8-. r8 aes'8-. aes'8-. r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Easy swing" 4 = 112 \mark \default r4 b'4-.\mf r4 b'4-. | % 1
  ais'4.-- ais'8-. r2 | % 2
  r4 b'4-. r4 b'4-. | % 3
  cis''4.-- cis''8-. r2 | % 4
  r4 dis''4-. r4 dis''4-. | % 5
  dis''4.-- dis''8-. r2 | % 6
  r4 cis''4-. r4 cis''4-. | % 7
  b'4.-- b'8-. r2 | % 8
  \break
  \key b \major \mark \default r4 b'4-.\mp r4 b'4-. | % 9
  b'4.-- b'8-. r2 | % 10
  r4 b'4-. r4 b'4-. | % 11
  b'4.-- b'8-. r2 | % 12
  r4 b'4-.\< r4 b'4-. | % 13
  dis''4.-- dis''8-. r2 | % 14
  r4 dis''4-. r4 dis''4-. | % 15
  dis''4.--\! dis''8-. r2 | % 16
  \break
  \key gis \minor \mark \default r4 b'4-.\f r4 b'4-. | % 17
  cis''4.-- cis''8-. r2 | % 18
  r4 b'4-. r4 b'4-. | % 19
  cis''4.-- cis''8-. r2 | % 20
  r4 dis''4-.\< r4 dis''4-. | % 21
  dis''4.-- dis''8-. r2 | % 22
  r4 cis''4-. r4 cis''4-. | % 23
  ais'4.--\! ais'8-. r2 | % 24
  \break
  \mark \default r4 b'4-.\mf r4 b'4-. | % 25
  ais'4.-- ais'8-. r2 | % 26
  r4 b'4-. r4 b'4-. | % 27
  b'4.-- b'8-. r2 | % 28
  r4 cis''4-.\> r4 cis''4-. | % 29
  cis''4.-- cis''8-. r2 | % 30
  r4 cis''4-.^\markup { \italic "rit." } r4 cis''4-. | % 31
  b'4.--\!\mp b'8-. r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key aes \major \tempo "Moderato" 4 = 66 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default c''1~--\mp c''4 | % 9
  c''1~-- c''4 | % 10
  des''1~-- des''4 \breathe | % 11
  bes'1~-- bes'4 | % 12
  c''1~--\< c''4 | % 13
  c''1~-- c''4 \breathe | % 14
  des''1~-- des''4 | % 15
  bes'1~--\! bes'4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default c''1~--\mf c''4 \breathe | % 17
  c''1~-- c''4 | % 18
  des''1~-- des''4 | % 19
  bes'1~-- bes'4 \breathe | % 20
  c''1~--\< c''4 | % 21
  c''1~-- c''4 | % 22
  des''1~-- des''4 \breathe | % 23
  bes'1~--\! bes'4 | % 24
  \break
  \mark \default c''1~--\f c''4 | % 25
  c''1~-- c''4 \breathe | % 26
  f''1~-- f''4 | % 27
  ees''1~-- ees''4 | % 28
  c''1~--\> c''4 \breathe | % 29
  c''1~-- c''4 | % 30
  ees''1~--^\markup { \italic "rit." } ees''4 | % 31
  c''1~--\!\mp c''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Tenor Saxophone — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 82 \mark \default r4 ees'2--\mp ees'4-- | % 1
  r4 f'2-- f'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 g'2-- g'4-- | % 5
  r4 aes'2-- aes'4-- | % 6
  r4 bes'2-- bes'4-- | % 7
  r4 b'2-- b'4-- | % 8
  \break
  \mark \default r4 ees'4-. r4 ees'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 aes'4-. r4 aes'4-. | % 14
  r4 bes'4-. r4 bes'4-. | % 15
  r4 b'4-.\! r4 b'4-. | % 16
  \break
  \mark \default ees'1--\mf | % 17
  f'1-- | % 18
  f'1-- | % 19
  g'1-- \breathe | % 20
  g'1--\< | % 21
  aes'1-- | % 22
  bes'1-- | % 23
  b'1--\! \breathe | % 24
  \break
  \mark \default c''4--\f c''2-- c''4-- | % 25
  c''4-- c''2-- c''4-- | % 26
  bes'4-- bes'2-- bes'4-- | % 27
  b'4-- b'2-- \breathe b'4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  c''4-- c''2-- c''4-- | % 30
  d''4--^\markup { \italic "rit." } d''2-- d''4-- | % 31
  ees''4--\!\mp ees''2-- \breathe ees''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key dis \minor \tempo "Allegro maestoso" 2 = 50 \mark \default fis'2\f fis'2 | % 1
  eis'4 eis'4 eis'2 | % 2
  gis'2 gis'2 | % 3
  ais'4 ais'4 ais'2 | % 4
  b'2 \breathe b'2 | % 5
  b'4 b'4 b'2 | % 6
  ais'4 ais'4 ais'2 | % 7
  ais'1 | % 8
  \break
  \key fis \major \mark \default cis''4--\mp cis''2-- cis''4-- \breathe | % 9
  cis''4-- cis''2-- cis''4-- | % 10
  b'4-- b'2-- b'4-- | % 11
  b'4-- b'2-- b'4-- | % 12
  ais'4--\< ais'2-- ais'4-- | % 13
  ais'4-- ais'2-- \breathe ais'4-- | % 14
  b'4-- b'2-- b'4-- | % 15
  ais'4--\! ais'2-- ais'4-- | % 16
  \break
  \key dis \minor \tempo "Più mosso" 2 = 54 \mark \default fis'1--\f | % 17
  fis'1-- | % 18
  gis'1-- \breathe | % 19
  gis'1-- | % 20
  fis'1--\< | % 21
  fis'1-- | % 22
  gis'1-- | % 23
  eis'1--\! | % 24
  \break
  \mark \default r4 ais'4-.\ff r4 ais'4-. | % 25
  r4 ais'4-. r4 ais'4-. | % 26
  r4 gis'4-. r4 gis'4-. | % 27
  r4 fis'4-. r4 fis'4-. | % 28
  r4 gis'4-.\> r4 gis'4-. | % 29
  r4 gis'4-. r4 gis'4-. | % 30
  r4 gis'4-.^\markup { \italic "rit." } r4 gis'4-. | % 31
  r4 fis'4-.\!\mp r4 fis'4-. | % 32
 \bar "|." } }
 } }

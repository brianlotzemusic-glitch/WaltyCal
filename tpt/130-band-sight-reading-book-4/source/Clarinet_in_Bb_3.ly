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

\bookpart {  \header { title = "No. 1" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Easy swing" 4 = 102 \mark \default r4 c'4-.\mf r4 c'4-. | % 1
  c'4.-- c'8-. r2 | % 2
  r4 c'4-. r4 c'4-. | % 3
  c'4.-- c'8-. r2 | % 4
  r4 c'4-. r4 c'4-. | % 5
  c'4.-- c'8-. r2 | % 6
  r4 c'4-. r4 c'4-. | % 7
  a4.-- a8-. r2 | % 8
  \break
  \key bes \major \mark \default r4 f'4-.\mp r4 f'4-. | % 9
  f'4.-- f'8-. r2 | % 10
  r4 f'4-. r4 f'4-. | % 11
  f'4.-- f'8-. r2 | % 12
  r4 bes'4-.\< r4 bes'4-. | % 13
  bes'4.-- bes'8-. r2 | % 14
  r4 bes'4-. r4 bes'4-. | % 15
  bes'4.--\! bes'8-. r2 | % 16
  \break
  \key f \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r4 c'4-.\mf r4 c'4-. | % 25
  c'4.-- c'8-. r2 | % 26
  r4 c'4-. r4 c'4-. | % 27
  c'4.-- c'8-. r2 | % 28
  r4 bes4-.\> r4 bes4-. | % 29
  bes4.-- bes8-. r2 | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  a4.--\!\mp a8-. r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \major \tempo "Tempo di valse" 4 = 134 \mark \default r4 fis4-.\mp fis4-. | % 1
  r4 g4-. g4-. | % 2
  r4 g4-. g4-. | % 3
  r4 fis4-. fis4-. | % 4
  r4 b4-. b4-. | % 5
  r4 a4-. a4-. | % 6
  r4 a4-. a4-. | % 7
  r4 a4-. a4-. | % 8
  \break
  \key b \minor \mark \default r4 fis'4-.\mf fis'4-. | % 9
  r4 g'4-. g'4-. | % 10
  r4 g'4-. g'4-. | % 11
  r4 fis'4-. fis'4-. | % 12
  r4 d'4-.\< d'4-. | % 13
  r4 e'4-. e'4-. | % 14
  r4 d'4-. d'4-. | % 15
  r4 d'4-.\! d'4-. | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 144 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default a4 fis2 | % 25
  g2 a4 | % 26
  b4 g2 | % 27
  a2 b4 | % 28
  b4\> b8 a16 a16 a4 | % 29
  g4 a8 cis'16 d'16 e'4 \breathe | % 30
  a2^\markup { \italic "rit." } e'4 | % 31
  d'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key fis \minor \tempo "Adagio" 4 = 70 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default fis2.--\mp | % 9
  fis2.-- | % 10
  gis2.-- \breathe | % 11
  a2.-- | % 12
  a2.--\< | % 13
  b2.-- \breathe | % 14
  gis2.-- | % 15
  gis2.--\! | % 16
  \break
  \mark \default fis2.--\mf \breathe | % 17
  fis2.-- | % 18
  gis2.-- | % 19
  a2.-- \breathe | % 20
  a2.--\< | % 21
  b2.-- | % 22
  gis2.-- \breathe | % 23
  gis2.--\! | % 24
  \break
  \mark \default fis'4\f d'8 d'8 fis'4 | % 25
  fis'4 gis'8 b'16 d''16 e''4 \breathe | % 26
  e''8 fis''4 e''4 fis''8 | % 27
  e''4 cis''4. a'8 | % 28
  a'8\> gis'16 a'16 gis'4 b'4 \breathe | % 29
  b'4 a'8 b'16 a'16 gis'4 | % 30
  gis'8^\markup { \italic "rit." } a'16 gis'16 a'4 fis'4 | % 31
  fis'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \major \tempo "Allegro maestoso" 2 = 48 \mark \default c'2\f c'2 | % 1
  a4 a4 a2 | % 2
  a2 a2 \breathe | % 3
  g4 g4 g2 | % 4
  a2 a2 | % 5
  g4 g4 g2 \breathe | % 6
  g4 g2. | % 7
  g1 | % 8
  \break
  \key e \major \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key c \major \tempo "Più mosso" 2 = 51 \mark \default a4-> c'2. | % 17
  a4-> c'2. | % 18
  b4-> d'2. | % 19
  a2-> \breathe c'2 | % 20
  g4->\< b2. | % 21
  a4-> c'2. | % 22
  a4-> f2. \breathe | % 23
  g1->\! | % 24
  \break
  \mark \default r4 c'4-.\ff r4 c'4-. | % 25
  r4 c'4-. r4 c'4-. | % 26
  r4 a4-. r4 a4-. | % 27
  r4 a4-. r4 a4-. | % 28
  r4 a4-.\> r4 a4-. | % 29
  r4 a4-. r4 a4-. | % 30
  r4 b4-.^\markup { \italic "rit." } r4 b4-. | % 31
  r4 c'4-.\!\mp r4 c'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \minor \tempo "Allegretto" 4 = 88 \mark \default r4 a2--\mp a4-- | % 1
  r4 b2-- b4-- | % 2
  r4 a2-- a4-- | % 3
  r4 b2-- b4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 b2-- b4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 b2-- b4-- | % 8
  \break
  \mark \default r4 a4-. r4 a4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 b4-. r4 b4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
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
  \mark \default c'4-.\f e'8-. d'16-. e'16-. c'2 | % 25
  b8-. d'4-. b8-. d'2 | % 26
  c'4-. d'8.-. f'16-. g'2 \breathe | % 27
  gis'4-. a'8-. gis'4-. e'8-. gis'4-. | % 28
  e'16-.\> c'16-. e'8-. f'4-. g'2 | % 29
  f'8-. f'8-. e'4-. f'2 \breathe | % 30
  gis'4-.^\markup { \italic "rit." } f'8-. a'8-. gis'4-. a'4-. | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Latin groove" 4 = 102 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default b2\mp d'4-. e'4-. | % 9
  e'16-. e'16-. b8-. d'4-. e'2 | % 10
  ais2 cis'4. d'8-. | % 11
  d'16-. d'16-. a8-. cis'4-. d'2 \breathe | % 12
  b2\< g4-. fis4-. | % 13
  cis'2 a4-. g4-. | % 14
  g2 b4-. e'4-. | % 15
  fis1\! | % 16
  \break
  \tempo "Più mosso" 4 = 110 \mark \default r8 cis'8-.\mf r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 17
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 18
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 19
  r8 d'8-. r8 d'8-. r4 d'4-. | % 20
  r8 e'8-.\< r8 e'8-. r8 e'8-. r8 e'8-. | % 21
  r8 e'8-. r8 e'8-. r4 e'4-. | % 22
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 23
  r8 cis'8-.\! r8 cis'8-. r4 cis'4-. | % 24
  \break
  \mark \default b4-.\f cis'8-. cis'4-. b8-. a4-. | % 25
  cis'4-. d'4-. cis'2 | % 26
  cis'2 ais4-. g4-. | % 27
  g16-. g16-. cis'8-. a4-. g2 \breathe | % 28
  g2\> g4-. fis4-. | % 29
  e'2 d'4-. cis'4-. | % 30
  fis2.^\markup { \italic "rit." } cis'4-. | % 31
  b1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Rock" 4 = 116 \mark \default r4 g'4->\mf r4 g'4-> | % 1
  r4 g'4-> r4 g'4-> | % 2
  r4 fis'4-> r4 fis'4-> | % 3
  r4 g'4-> r4 g'8-> g'8-> | % 4
  r4 g'4-> r4 g'4-> | % 5
  r4 g'4-> r4 g'4-> | % 6
  r4 a'4-> r4 a'4-> | % 7
  r4 b'4-> r4 b'8-> b'8-> | % 8
  \break
  \key e \minor \mark \default r4 b4->\mp r4 b4-> | % 9
  r4 a4-> r4 a4-> | % 10
  r4 a4-> r4 a4-> | % 11
  r4 b4-> r4 b8-> b8-> | % 12
  r4 c'4->\< r4 c'4-> | % 13
  r4 a4-> r4 a4-> | % 14
  r4 b4-> r4 b4-> | % 15
  r4 b4->\! r4 b8-> b8-> | % 16
  \break
  \key g \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r4 d'4->\ff r4 d'4-> | % 25
  r4 e'4-> r4 e'4-> | % 26
  r4 e'4-> r4 e'4-> | % 27
  r4 d'4-> r4 d'8-> d'8-> | % 28
  r4 e'4->\> r4 e'4-> | % 29
  r4 e'4-> r4 e'4-> | % 30
  r4 d'4->^\markup { \italic "rit." } r4 d'4-> | % 31
  r4 d'4->\!\mp r4 d'8-> d'8-> | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Moderato" 4 = 74 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 g'4-.\mp r4 g'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 fis'4-. r4 fis'4-. | % 12
  r4 e'4-.\< r4 e'4-. | % 13
  r4 e'4-. r4 e'4-. | % 14
  r4 e'4-. r4 e'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 79 \mark \default g'1--\mf | % 17
  g'1-- | % 18
  a'1-- \breathe | % 19
  fis'1-- | % 20
  e'1--\< | % 21
  e'1-- \breathe | % 22
  e'1-- | % 23
  fis'1--\! | % 24
  \break
  \mark \default b2\f \breathe c'4 e'4 | % 25
  e'16 d'16 e'8 c'4 e'2 | % 26
  e'4 fis'4 e'4. fis'8 \breathe | % 27
  fis'8 a'16 fis'16 g'4 a'2 | % 28
  g'4\> a'8 a'16 a'16 a'2 | % 29
  g'4 fis'4 e'4 d'4 \breathe | % 30
  dis'2^\markup { \italic "rit." } e'2 | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \major \tempo "Moderato" 4 = 98 \mark \default r4 a2--\mp a4-- | % 1
  r4 a2-- a4-- | % 2
  r4 a2-- a4-- | % 3
  r4 gis2-- gis4-- | % 4
  r4 a2-- a4-- | % 5
  r4 a2-- a4-- | % 6
  r4 a2-- a4-- | % 7
  r4 gis2-- gis4-- | % 8
  \break
  \mark \default r4 a4-. r4 a4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 gis4-. r4 gis4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 gis4-.\! r4 gis4-. | % 16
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
  \mark \default a'4-.\f fis'8.-. gis'16-. a'2 | % 25
  a'2 b'8-. cis''8-. a'4-. | % 26
  a'4. cis''8-. b'2 | % 27
  b'4-. cis''4-. b'8-. cis''8-. cis''4-. \breathe | % 28
  a'4-.\> fis'4-. d'8.-. e'16-. fis'4-. | % 29
  fis'8-. gis'4-. a'4-. b'4-. gis'8-. | % 30
  gis'2.^\markup { \italic "rit." } a'4-. | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Allegro moderato" 4 = 114 \mark \default b4--\mf b2-- b4-- | % 1
  b4-- b2-- b4-- | % 2
  b4-- b2-- b4-- | % 3
  b4-- b2-- \breathe b4-- | % 4
  b4-- b2-- b4-- | % 5
  b4-- b2-- b4-- | % 6
  b4-- b2-- b4-- | % 7
  gis4-- gis2-- \breathe gis4-- | % 8
  \break
  \key b \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key e \major \tempo "Più mosso" 4 = 123 \mark \default dis'4-. cis'4-. b4-. a4-. | % 17
  fis2 a2 | % 18
  e'4-. dis'4-. cis'4-. b4-. | % 19
  gis2 b2 \breathe | % 20
  cis'4-.\< b8.-. a16-. gis2 | % 21
  e2 gis2 | % 22
  cis'16-. b16-. b8-. b4-. a2 | % 23
  b1\! \breathe | % 24
  \break
  \mark \default b1--\f | % 25
  b1-- | % 26
  b1-- | % 27
  b1-- \breathe | % 28
  a1--\> | % 29
  a1-- | % 30
  fis1--^\markup { \italic "rit." } | % 31
  gis1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \minor \tempo "Moderato" 2 = 52 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \key d \minor \mark \default f'2->\mp f'2 | % 9
  e'2.-> e'4 | % 10
  f'2-> f'2 | % 11
  g'2-> \breathe g'2 | % 12
  f'2->\< f'2 | % 13
  a'4-> a'2. | % 14
  f'2-> f'8 g'8 g'4 \breathe | % 15
  a'1->\! | % 16
  \break
  \key g \minor \mark \default bes'1--\f | % 17
  a'1-- | % 18
  bes'1-- \breathe | % 19
  g'1-- | % 20
  g'1--\< | % 21
  fis'1-- | % 22
  g'1-- \breathe | % 23
  fis'1--\! | % 24
  \break
  \mark \default bes2->\ff bes2 | % 25
  c'4-> c'8 d'4 bes4. | % 26
  c'2-> \breathe c'2 | % 27
  d'4-> d'8 ees'4 c'4. | % 28
  ees'2->\> ees'8 d'8 d'4 | % 29
  c'2-> bes8 bes8 a4 \breathe | % 30
  d'2.->^\markup { \italic "rit." } a4 | % 31
  g1->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \minor \tempo "Andante" 4 = 74 \mark \default r4 e'2--\p e'4-- | % 1
  r4 e'2-- e'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 e'2-- e'4-- | % 5
  r4 e'2-- e'4-- | % 6
  r4 e'2-- e'4-- | % 7
  r4 e'2-- e'4-- | % 8
  \break
  \key d \minor \mark \default r4 f'4-.\mp r4 f'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 f'4-. r4 f'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 f'4-.\! r4 f'4-. | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 79 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default e'4\mf e'4 e'4 e'4 | % 25
  f'1 | % 26
  f'4 f'4 f'2 \breathe | % 27
  f'1 | % 28
  f'4\> f'4 f'4 f'4 | % 29
  f'4 f'4 f'4 f'4 \breathe | % 30
  e'2.^\markup { \italic "rit." } e'4 | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Andante" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 f'4-.\mp r4 f'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 f'4-. r4 f'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \mark \default f'1--\mf | % 17
  f'1-- \breathe | % 18
  f'1-- | % 19
  g'1-- \breathe | % 20
  f'1--\< | % 21
  f'1-- \breathe | % 22
  g'1-- | % 23
  g'1--\! \breathe | % 24
  \break
  \mark \default c'4\f a4 g4 \tuplet 3/2 { a8 g8 a8 } | % 25
  bes4 a4 g4 \tuplet 3/2 { bes8 c'8 bes8 \breathe } | % 26
  a4. c'8 d'2 | % 27
  e'2 d'4. d'8 \breathe | % 28
  c'4\> d'4 c'8. d'16 f'4 | % 29
  f'2 \tuplet 3/2 { a'4 bes'8 } a'4 \breathe | % 30
  g'2^\markup { \italic "rit." } f'4 e'4 | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Straight eighths" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key bes \major \mark \default r4 f'4->\mp r4 f'4-> | % 9
  r4 g'4-> r4 g'4-> | % 10
  r4 d'4-> r4 d'4-> | % 11
  r4 ees'4-> r4 ees'8-> ees'8-> | % 12
  r4 d'4->\< r4 d'4-> | % 13
  r4 d'4-> r4 d'4-> | % 14
  r4 ees'4-> r4 ees'4-> | % 15
  r4 d'4->\! r4 d'8-> d'8-> | % 16
  \break
  \key d \minor \tempo "Più mosso" 4 = 120 \mark \default r4 d'4->\f r4 d'4-> | % 17
  r4 d'4-> r4 d'4-> | % 18
  r4 d'4-> r4 d'4-> | % 19
  r4 a4-> r4 a8-> a8-> | % 20
  r4 g4->\< r4 g4-> | % 21
  r4 f4-> r4 f4-> | % 22
  r4 g4-> r4 g4-> | % 23
  r4 e4->\! r4 e8-> e8-> | % 24
  \break
  \mark \default f'2->\ff e'2 | % 25
  c'4-> bes4 g4. a8 | % 26
  e'2.-> d'4 | % 27
  bes8-> a4 f8 g2 | % 28
  bes4->\> a4 a2 \breathe | % 29
  g4-> c'4 e'2 | % 30
  a2.->^\markup { \italic "rit." } e'4 | % 31
  d'1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Moderato" 4 = 92 \mark \default r4 b2--\mp b4-- | % 1
  r4 cis'2-- cis'4-- | % 2
  r4 dis'2-- dis'4-- | % 3
  r4 e'2-- e'4-- | % 4
  r4 e'2-- e'4-- | % 5
  r4 e'2-- e'4-- | % 6
  r4 dis'2-- dis'4-- | % 7
  r4 e'2-- e'4-- | % 8
  \break
  \mark \default r4 b4-. r4 b4-. | % 9
  r4 cis'4-. r4 cis'4-. | % 10
  r4 dis'4-. r4 dis'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 e'4-.\< r4 e'4-. | % 13
  r4 e'4-. r4 e'4-. | % 14
  r4 dis'4-. r4 dis'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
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
  \mark \default b2\f gis2 | % 25
  a4-. gis8.-. a16-. b2 | % 26
  b8-. gis8-. b8-. cis'8-. dis'2 | % 27
  cis'4-. dis'8-. e'4-. fis'4. \breathe | % 28
  e'2\> fis'4. fis'8-. | % 29
  e'2 fis'4-. e'4-. | % 30
  dis'16-.^\markup { \italic "rit." } e'16-. gis'8-. fis'4-. e'2 | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key b \major \tempo "Alla marcia" 4 = 104 \mark \default r8 dis'8-.\mf r8 dis'8-. | % 1
  r8 dis'8-. r8 dis'8-. | % 2
  r8 e'8-. r8 e'8-. | % 3
  r8 fis'8-. r8 fis'8-. | % 4
  r8 dis'8-. r8 dis'8-. | % 5
  r8 dis'8-. r8 dis'8-. | % 6
  r8 cis'8-. r8 cis'8-. | % 7
  r8 dis'8-. r8 dis'8-. | % 8
  \break
  \key e \major \mark \default R1*2/4 | % 9
  R1*2/4 | % 10
  R1*2/4 | % 11
  R1*2/4 | % 12
  R1*2/4 | % 13
  R1*2/4 | % 14
  R1*2/4 | % 15
  R1*2/4 | % 16
  \break
  \key b \major \tempo "Più mosso" 4 = 112 \mark \default r8 fis8-.\f r8 fis8-. | % 17
  r8 fis8-. r8 fis8-. | % 18
  r8 gis8-. r8 gis8-. | % 19
  r8 gis8-. r8 gis8-. | % 20
  r8 ais8-.\< r8 ais8-. | % 21
  r8 b8-. r8 b8-. | % 22
  r8 gis8-. r8 gis8-. | % 23
  r8 ais8-.\! r8 ais8-. | % 24
  \break
  \mark \default dis'4-.\ff fis'8-. dis'8-. \breathe | % 25
  b4. dis'8-. | % 26
  e'8.-. gis'16-. e'4-. | % 27
  cis'4. e'8-. | % 28
  gis4-.\> fis'4-. | % 29
  e'4-. cis'4-. | % 30
  cis'2^\markup { \italic "rit." } | % 31
  b2\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Vivace" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key e \minor \mark \default b4-.\mp g4-. b8.-. a16-. b4-. | % 9
  g2 g4-. b4-. | % 10
  a4-. fis4-. a8.-. g16-. a4-. | % 11
  fis2 fis4-. a4-. \breathe | % 12
  b4-.\< d'4-. b8.-. c'16-. b4-. | % 13
  c'4-. e'4-. c'8.-. d'16-. c'4-. | % 14
  c'4-. b4-. a2 | % 15
  b1\! \breathe | % 16
  \break
  \key g \major \mark \default g4--\mf g2-- g4-- | % 17
  g4-- g2-- g4-- | % 18
  a4-- a2-- a4-- | % 19
  a4-- a2-- \breathe a4-- | % 20
  b4--\< b2-- b4-- | % 21
  c'4-- c'2-- c'4-- | % 22
  c'4-- c'2-- c'4-- | % 23
  d'4--\! d'2-- \breathe d'4-- | % 24
  \break
  \mark \default d'4-.\f fis'4-. d'8.-. e'16-. d'4-. | % 25
  c'4-. e'4-. c'8.-. d'16-. c'4-. | % 26
  d'4-. fis'4-. d'8.-. e'16-. d'4-. | % 27
  e'4-. g'4-. e'8.-. fis'16-. e'4-. \breathe | % 28
  e'4-.\> d'4-. d'2 | % 29
  c'4-. b4-. a2 | % 30
  d'2.^\markup { \italic "rit." } a4-. | % 31
  g1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c'2.--\mp | % 9
  b2.-- | % 10
  c'2.-- | % 11
  b2.-- \breathe | % 12
  c'2.--\< | % 13
  c'2.-- | % 14
  c'2.-- | % 15
  d'2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default c'2.--\mf | % 17
  b2.-- | % 18
  c'2.-- | % 19
  b2.-- \breathe | % 20
  c'2.--\< | % 21
  c'2.-- | % 22
  c'2.-- | % 23
  d'2.--\! \breathe | % 24
  \break
  \mark \default e'4\f d'4 d'4 | % 25
  d'4 d'8 e'4 e'8 | % 26
  e'4 e'4. d'8 | % 27
  e'4 f'2 \breathe | % 28
  f'8.\> g'16 a'4 c''4 | % 29
  c''4 b'8. a'16 a'4 | % 30
  b'4^\markup { \italic "rit." } c''8 e''4 d''8 | % 31
  c''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \minor \tempo "Allegro" 4 = 96 \mark \default r4 e'2--\mp e'4-- | % 1
  r4 dis'2-- dis'4-- | % 2
  r4 e'2-- e'4-- | % 3
  r4 gis'2-- gis'4-- | % 4
  r4 gis'2-- gis'4-- | % 5
  r4 b'2-- b'4-- | % 6
  r4 cis''2-- cis''4-- | % 7
  r4 bis'2-- bis'4-- | % 8
  \break
  \mark \default r4 e'4-. r4 e'4-. | % 9
  r4 dis'4-. r4 dis'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 gis'4-. r4 gis'4-. | % 12
  r4 gis'4-.\< r4 gis'4-. | % 13
  r4 b'4-. r4 b'4-. | % 14
  r4 cis''4-. r4 cis''4-. | % 15
  r4 bis'4-.\! r4 bis'4-. | % 16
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
  \mark \default gis8-.\f fis4-. fis4-. fis4-. fis8-. | % 25
  fis8-. gis16-. b16-. a4-. cis'2 | % 26
  cis'4-. e'4-. dis'8-. cis'8-. b4-. | % 27
  bis2 bis4-. a4-. \breathe | % 28
  e'8-.\> cis'16-. dis'16-. cis'4-. e'2 | % 29
  fis'8.-. e'16-. cis'4-. b2 | % 30
  bis2^\markup { \italic "rit." } cis'2 | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Tempo di valse" 4 = 126 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key f \major \mark \default r4 a'4-.\mf a'4-. | % 9
  r4 a'4-. a'4-. | % 10
  r4 a'4-. a'4-. | % 11
  r4 f'4-. f'4-. | % 12
  r4 f'4-.\< f'4-. | % 13
  r4 f'4-. f'4-. | % 14
  r4 f'4-. f'4-. | % 15
  r4 f'4-.\! f'4-. | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 136 \mark \default r4 f'4-.\f f'4-. | % 17
  r4 f'4-. f'4-. | % 18
  r4 f'4-. f'4-. | % 19
  r4 g'4-. g'4-. | % 20
  r4 g'4-.\< g'4-. | % 21
  r4 g'4-. g'4-. | % 22
  r4 g'4-. g'4-. | % 23
  r4 a'4-.\! a'4-. | % 24
  \break
  \mark \default f'4\mf g'2 | % 25
  ees'8 ees'16 c'16 bes4 d'4 | % 26
  ees'2 f'4 | % 27
  d'4 d'8 bes16 a16 c'4 | % 28
  g4\> c'4. f'8 | % 29
  ees'4 d'4. c'8 | % 30
  f'2^\markup { \italic "rit." } \breathe c'4 | % 31
  bes2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. The last section moves up a step: read the new key signature before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Driving rock" 4 = 124 \mark \default r4 ais4->\mf r4 ais4-> | % 1
  r4 b4-> r4 b4-> | % 2
  r4 b4-> r4 b4-> | % 3
  r4 cis'4-> r4 cis'8-> cis'8-> | % 4
  r4 b4-> r4 b4-> | % 5
  r4 ais4-> r4 ais4-> | % 6
  r4 b4-> r4 b4-> | % 7
  r4 ais4-> r4 ais8-> ais8-> | % 8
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
  \mark \default r4 gis'4->\f r4 gis'4-> | % 17
  r4 fis'4-> r4 fis'4-> | % 18
  r4 fis'4-> r4 fis'4-> | % 19
  r4 fis'4-> r4 fis'8-> fis'8-> | % 20
  r4 eis'4->\< r4 eis'4-> | % 21
  r4 fis'4-> r4 fis'4-> | % 22
  r4 dis'4-> r4 dis'4-> | % 23
  r4 eis'4->\! r4 eis'8-> eis'8-> | % 24
  \break
  \key aes \major \mark \default ees'2->\ff g'8 des'8 des'4 | % 25
  bes4.-> c'8 bes2 | % 26
  f'4-> aes'8 bes'4 g'4. | % 27
  g'2-> \tuplet 3/2 { aes'4 g'8 } f'4 | % 28
  f'4->\> f'8 ees'4 ees'4. \breathe | % 29
  des'4-> c'8 c'4 bes4. | % 30
  ees'2.->^\markup { \italic "rit." } bes4 | % 31
  aes'1->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \major \tempo "Adagio" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key e \minor \mark \default g'4\p fis'4 g'4 | % 9
  g'2-- a'4 | % 10
  a'4 g'4 a'4 \breathe | % 11
  fis'2-- g'4 | % 12
  g'4\< fis'4 g'4 | % 13
  g'4 g'4 a'4 \breathe | % 14
  c''2-- a'4 | % 15
  b'2.--\! | % 16
  \break
  \key g \major \tempo "Più mosso" 4 = 62 \mark \default r4 d'4-.\mp r4 | % 17
  r4 d'4-. r4 | % 18
  r4 d'4-. r4 | % 19
  r4 c'4-. r4 | % 20
  r4 d'4-.\< r4 | % 21
  r4 c'4-. r4 | % 22
  r4 b4-. r4 | % 23
  r4 c'4-.\! r4 | % 24
  \break
  \mark \default b4\p a4 b4 | % 25
  a2-- g8 b8 | % 26
  d'4. c'8 d'4 | % 27
  c'2-- \breathe b8 d'8 | % 28
  e'2--\> d'4 | % 29
  c'2-- a4 | % 30
  d'2--^\markup { \italic "rit." } a4 \breathe | % 31
  g2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Moderato" 4 = 56 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default e'2.--\mp | % 9
  e'2.-- | % 10
  f'2.-- \breathe | % 11
  d'2.-- | % 12
  e'2.--\< | % 13
  e'2.-- \breathe | % 14
  f'2.-- | % 15
  d'2.--\! | % 16
  \break
  \mark \default e'2.--\mf \breathe | % 17
  e'2.-- | % 18
  f'2.-- | % 19
  d'2.-- \breathe | % 20
  e'2.--\< | % 21
  e'2.-- | % 22
  f'2.-- \breathe | % 23
  d'2.--\! | % 24
  \break
  \mark \default g'4\f b'8 a'4 b'8 | % 25
  a'4 g'4 g'4 \breathe | % 26
  a'8 f'16 g'16 a'4 g'4 | % 27
  g'4 e'8 f'8 g'4 | % 28
  g'8.\> f'16 g'4 a'4 \breathe | % 29
  \tuplet 3/2 { a'4 g'8 } b'4 g'4 | % 30
  g'8^\markup { \italic "rit." } g'16 a'16 g'4 b'4 | % 31
  c''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Allegretto" 4 = 118 \mark \default a4--\mf a2-- a4-- | % 1
  bes4-- bes2-- bes4-- | % 2
  a4-- a2-- a4-- | % 3
  bes4-- bes2-- bes4-- | % 4
  a4-- a2-- \breathe a4-- | % 5
  c'4-- c'2-- c'4-- | % 6
  bes4-- bes2-- bes4-- | % 7
  a4-- a2-- a4-- | % 8
  \break
  \key a \major \mark \default r4 a4-.\mp r4 a4-. | % 9
  r4 gis4-. r4 gis4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 gis4-. r4 gis4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 gis4-. r4 gis4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 127 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default c'4-.\f bes4-. c'2 | % 25
  a4-. g4-. a4-. \tuplet 3/2 { c'8-. e'8-. c'8-. } | % 26
  bes4-. a4-. bes2 | % 27
  g4-. f4-. \tuplet 3/2 { g8-. bes8-. d'8-. } bes4-. | % 28
  d'4-.\> c'4-. c'2 \breathe | % 29
  bes4-. a4-. g2 | % 30
  c'2.^\markup { \italic "rit." } g4-. | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key dis \minor \tempo "Allegro" 4 = 92 \mark \default r4 fis'2--\mp fis'4-- | % 1
  r4 fis'2-- fis'4-- | % 2
  r4 gis'2-- gis'4-- | % 3
  r4 eis'2-- eis'4-- | % 4
  r4 fis'2-- fis'4-- | % 5
  r4 fis'2-- fis'4-- | % 6
  r4 gis'2-- gis'4-- | % 7
  r4 eis'2-- eis'4-- | % 8
  \break
  \mark \default r4 fis'4-. r4 fis'4-. | % 9
  r4 fis'4-. r4 fis'4-. | % 10
  r4 gis'4-. r4 gis'4-. | % 11
  r4 eis'4-. r4 eis'4-. | % 12
  r4 fis'4-.\< r4 fis'4-. | % 13
  r4 fis'4-. r4 fis'4-. | % 14
  r4 gis'4-. r4 gis'4-. | % 15
  r4 eis'4-.\! r4 eis'4-. | % 16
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
  \mark \default ais4-.\f b8-. gis4-. fis8-. ais4-. | % 25
  b2 gis8-. b8-. cis'4-. | % 26
  b8-. ais4-. cis'4-. dis'4-. cis'8-. | % 27
  cisis'2 \breathe \tuplet 3/2 { eis'4-. fis'8-. } gis'4-. | % 28
  ais2\> \tuplet 3/2 { gis4-. fis8-. } gis4-. | % 29
  gis8-. b8-. dis'8-. fis'8-. eis'2 | % 30
  eis'16-.^\markup { \italic "rit." } dis'16-. cisis'8-. eis'4-. dis'2 \breathe | % 31
  dis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 106 \mark \default r4 bes4-.\mf r4 bes4-. | % 1
  c'4.-- c'8-. r2 | % 2
  r4 g4-. r4 g4-. | % 3
  c'4.-- c'8-. r2 | % 4
  r4 bes4-. r4 bes4-. | % 5
  aes4.-- aes8-. r2 | % 6
  r4 bes4-. r4 bes4-. | % 7
  g4.-- g8-. r2 | % 8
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
  \key ees \major \tempo "Più mosso" 4 = 114 \mark \default ees'16\f d'16 c'8 c'4 c'2 | % 17
  ees'8 d'16 c'16 d'4 c'2 | % 18
  f'4 ees'8 d'16 d'16 d'2 | % 19
  f'8 ees'16 d'16 ees'4 d'2 | % 20
  ees'16\< d'16 c'8 c'4 c'2 \breathe | % 21
  ees'8 d'16 c'16 d'4 c'2 | % 22
  c'2 bes8 bes8 aes4 | % 23
  bes1\! | % 24
  \break
  \mark \default r4 g'4-.\mf r4 g'4-. | % 25
  g'4.-- g'8-. r2 | % 26
  r4 f'4-. r4 f'4-. | % 27
  aes'4.-- aes'8-. r2 | % 28
  r4 g'4-.\> r4 g'4-. | % 29
  f'4.-- f'8-. r2 | % 30
  r4 f'4-.^\markup { \italic "rit." } r4 f'4-. | % 31
  g'4.--\!\mp g'8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \minor \tempo "Waltz" 4 = 114 \mark \default r4 g'4-.\mp g'4-. | % 1
  r4 g'4-. g'4-. | % 2
  r4 f'4-. f'4-. | % 3
  r4 f'4-. f'4-. | % 4
  r4 g'4-. g'4-. | % 5
  r4 g'4-. g'4-. | % 6
  r4 f'4-. f'4-. | % 7
  r4 ees'4-. ees'4-. | % 8
  \break
  \key f \minor \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \key c \minor \mark \default r4 g4-.\f g4-. | % 17
  r4 aes4-. aes4-. | % 18
  r4 g4-. g4-. | % 19
  r4 aes4-. aes4-. | % 20
  r4 b4-.\< b4-. | % 21
  r4 c'4-. c'4-. | % 22
  r4 c'4-. c'4-. | % 23
  r4 b4-.\! b4-. | % 24
  \break
  \mark \default g4\mf c'8 aes8 g4 | % 25
  g4 aes4 g4 | % 26
  aes2 c'8 aes8 | % 27
  c'2 bes8 aes8 | % 28
  aes2\> aes8 g8 | % 29
  f'2 \breathe ees'8 d'8 | % 30
  g2^\markup { \italic "rit." } d'4 | % 31
  c'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 a4-.\mp r4 a4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 cis'4-. r4 cis'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 82 \mark \default a1--\mf | % 17
  bes1-- | % 18
  c'1-- \breathe | % 19
  c'1-- | % 20
  d'1--\< | % 21
  d'1-- | % 22
  cis'1-- \breathe | % 23
  e'1--\! | % 24
  \break
  \mark \default f4\f e4 f4 g8 f8 | % 25
  g8. bes16 bes4 c'2 | % 26
  c'2 \breathe d'2 | % 27
  c'2 \tuplet 3/2 { a4 bes8 } d'4 | % 28
  d'8\> f'8 e'4 f'2 | % 29
  g'4 \tuplet 3/2 { e'4 d'8 } c'4 e'4 \breathe | % 30
  e'2^\markup { \italic "rit." } f'4 e'4 | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "Allegretto" 4 = 86 \mark \default r4 f'2--\mp f'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 bes'2-- bes'4-- | % 5
  r4 bes'2-- bes'4-- | % 6
  r4 a'2-- a'4-- | % 7
  r4 g'2-- g'4-- | % 8
  \break
  \mark \default r4 f'4-. r4 f'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 bes'4-.\< r4 bes'4-. | % 13
  r4 bes'4-. r4 bes'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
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
  \mark \default d'4-.\f c'4-. a8-. g8-. g4-. | % 25
  g2 g4. g8-. | % 26
  a4-. bes4-. a8.-. c'16-. ees'4-. | % 27
  \tuplet 3/2 { ees'8-. d'8-. ees'8-. } g'4-. f'2 \breathe | % 28
  \tuplet 3/2 { bes4-.\> c'8-. } d'4-. f'2 | % 29
  ees'4-. ees'8.-. g'16-. f'2 | % 30
  f'4-.^\markup { \italic "rit." } g'4-. a'4-. bes'4-. | % 31
  bes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Andante" 4 = 72 \mark \default r4 bes2--\p bes4-- | % 1
  r4 c'2-- c'4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 bes2-- bes4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 c'2-- c'4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 bes2-- bes4-- | % 8
  \break
  \key bes \major \mark \default r4 d'4-.\mp r4 d'4-. | % 9
  r4 ees'4-. r4 ees'4-. | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 ees'4-. r4 ees'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \key g \minor \tempo "Più mosso" 4 = 77 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default d'2--\mf bes2-- | % 25
  a4 a4 c'4. bes8 | % 26
  ees'2.-- c'4 \breathe | % 27
  bes8. bes16 d'4 c'2-- | % 28
  ees'2--\> d'2-- | % 29
  c'2-- a2-- \breathe | % 30
  d'2.--^\markup { \italic "rit." } a4 | % 31
  g1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegro moderato" 4 = 116 \mark \default ais4--\mf ais2-- ais4-- | % 1
  ais4-- ais2-- ais4-- | % 2
  gisis4-- gisis2-- gisis4-- | % 3
  gisis4-- gisis2-- gisis4-- | % 4
  ais4-- ais2-- \breathe ais4-- | % 5
  ais4-- ais2-- ais4-- | % 6
  bis4-- bis2-- bis4-- | % 7
  cis'4-- cis'2-- cis'4-- | % 8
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
  \key bes \minor \mark \default a'8-. ges'4-. ees'4-. f'4-. ges'8-. | % 17
  a'4. ges'8-. f'4-. a'4-. | % 18
  bes'4-. aes'4-. f'8-. ges'8-. aes'4-. | % 19
  bes'2 aes'8-. ges'8-. bes'4-. | % 20
  c'4-.\< \tuplet 3/2 { bes4-. ges8-. } aes4-. bes4-. \breathe | % 21
  c'4. bes8-. aes4-. c'4-. | % 22
  ges4-. bes4-. ees'2 | % 23
  f'1\! | % 24
  \break
  \mark \default bes1--\f | % 25
  bes1-- \breathe | % 26
  a1-- | % 27
  a1-- | % 28
  bes1--\> | % 29
  c'1-- | % 30
  a1--^\markup { \italic "rit." } \breathe | % 31
  bes1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key aes \major \tempo "Allegretto" 4. = 38 \mark \default r8 c'8-.\mf c'8-. r8 c'8-. c'8-. r2. | % 1
  r8 c'8-. c'8-. r8 c'8-. c'8-. r2. | % 2
  r8 bes8-. bes8-. r8 bes8-. bes8-. r2. | % 3
  r8 bes8-. bes8-. r8 bes8-. bes8-. r2. | % 4
  r8 c'8-. c'8-. r8 c'8-. c'8-. r2. | % 5
  r8 c'8-. c'8-. r8 c'8-. c'8-. r2. | % 6
  r8 des'8-. des'8-. r8 des'8-. des'8-. r2. | % 7
  r8 c'8-. c'8-. r8 c'8-. c'8-. r2. | % 8
  \break
  \mark \default R1*12/8 | % 9
  R1*12/8 | % 10
  R1*12/8 | % 11
  R1*12/8 | % 12
  R1*12/8 | % 13
  R1*12/8 | % 14
  R1*12/8 | % 15
  R1*12/8 | % 16
  \break
  \key aes \major \tempo "Più mosso" 4. = 41 \mark \default r8 ees'8-.\f ees'8-. r8 ees'8-. ees'8-. r2. | % 17
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. r2. | % 18
  r8 f'8-. f'8-. r8 f'8-. f'8-. r2. | % 19
  r8 f'8-. f'8-. r8 f'8-. f'8-. r2. | % 20
  r8 g'8-.\< g'8-. r8 g'8-. g'8-. r2. | % 21
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. r2. | % 22
  r8 f'8-. f'8-. r8 f'8-. f'8-. r2. | % 23
  r8 g'8-.\! g'8-. r8 g'8-. g'8-. r2. | % 24
  \break
  \mark \default c'4.\mf bes4 aes8 c'4. aes4. | % 25
  g4. bes4. c'4. bes4. \breathe | % 26
  des'4 c'4 bes4 des'4. bes4. | % 27
  aes4. c'4. des'4. c'4. \breathe | % 28
  f'4.\> f'4. ees'4. ees'4. | % 29
  des'4. c'4. c'4. bes4. \breathe | % 30
  ees'2.^\markup { \italic "rit." } bes2. | % 31
  aes1.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 aes'4-.\mp r4 aes'4-. | % 9
  r4 aes'4-. r4 aes'4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 aes'4-.\< r4 aes'4-. | % 13
  r4 f'4-. r4 f'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \mark \default aes'1--\mf | % 17
  aes'1-- | % 18
  bes'1-- \breathe | % 19
  g'1-- | % 20
  aes'1--\< | % 21
  f'1-- \breathe | % 22
  f'1-- | % 23
  e'1--\! | % 24
  \break
  \mark \default c'8\f des'4 f'8 f'2 \breathe | % 25
  f'8. ees'16 f'4 ees'2 | % 26
  des'4 ees'8 des'4 ees'4. | % 27
  \tuplet 3/2 { e'8 f'8 aes'8 } bes'4 aes'2 \breathe | % 28
  aes'4\> \tuplet 3/2 { bes'4 bes'8 } aes'4 f'4 | % 29
  f'4 aes'4 g'8 bes'8 aes'4 | % 30
  g'4^\markup { \italic "rit." } e'8 g'4 e'4. \breathe | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key gis \minor \tempo "Moderato waltz" 4 = 122 \mark \default r4 b4-.\mp b4-. | % 1
  r4 ais4-. ais4-. | % 2
  r4 ais4-. ais4-. | % 3
  r4 gis4-. gis4-. | % 4
  r4 ais4-. ais4-. | % 5
  r4 ais4-. ais4-. | % 6
  r4 cis'4-. cis'4-. | % 7
  r4 b4-. b4-. | % 8
  \break
  \key e \major \mark \default r4 e'4-.\mf e'4-. | % 9
  r4 e'4-. e'4-. | % 10
  r4 fis'4-. fis'4-. | % 11
  r4 fis'4-. fis'4-. | % 12
  r4 gis'4-.\< gis'4-. | % 13
  r4 fis'4-. fis'4-. | % 14
  r4 gis'4-. gis'4-. | % 15
  r4 gis'4-.\! gis'4-. | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4 = 131 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default gis4 gis4 gis4 | % 25
  gis2. | % 26
  ais4 ais4 ais4 | % 27
  b2. | % 28
  b2\> b4 | % 29
  ais2 ais4 | % 30
  cis'2^\markup { \italic "rit." } \breathe cis'4 | % 31
  b2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 88 \mark \default r4 bes2--\mp bes4-- | % 1
  r4 c'2-- c'4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 c'2-- c'4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 c'2-- c'4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 9
  r4 c'4-. r4 c'4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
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
  \mark \default ees'4-.\f d'4-. ees'4-. d'8-. ees'8-. | % 25
  ees'2. d'4-. | % 26
  d'16-. f'16-. ees'16-. c'16-. d'4-. c'2 | % 27
  c'8-. ees'4-. f'8-. d'2 \breathe | % 28
  g'16-.\> f'16-. g'16-. f'16-. g'4-. f'2 | % 29
  ees'8.-. g'16-. aes'4-. bes'2 | % 30
  bes'4-.^\markup { \italic "rit." } aes'8.-. f'16-. d'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \minor \tempo "Maestoso" 2 = 46 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default b4--\mp b2-- b4-- | % 9
  c'4-- c'2-- c'4-- | % 10
  c'4-- c'2-- c'4-- | % 11
  c'4-- c'2-- \breathe c'4-- | % 12
  b4--\< b2-- b4-- | % 13
  c'4-- c'2-- c'4-- | % 14
  c'4-- c'2-- c'4-- | % 15
  d'4--\! d'2-- \breathe d'4-- | % 16
  \break
  \key c \minor \tempo "Più mosso" 2 = 49 \mark \default ees'1--\f | % 17
  d'1-- | % 18
  ees'1-- | % 19
  f'1-- \breathe | % 20
  ees'1--\< | % 21
  f'1-- | % 22
  f'1-- | % 23
  d'1--\! \breathe | % 24
  \break
  \mark \default g8->\ff aes8 bes4 g2 | % 25
  f4-> g8 aes4 g4. | % 26
  b4-> c'4 d'4 b4 | % 27
  aes4-> bes8 c'4 bes4. \breathe | % 28
  aes4->\> aes8 g4 g4. | % 29
  f'4-> ees'8 ees'4 d'4. | % 30
  g2.->^\markup { \italic "rit." } d'4 | % 31
  c'1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key cis \major \tempo "Adagio" 4 = 62 \mark \default r4 eis'2--\p eis'4-- | % 1
  r4 eis'2-- eis'4-- | % 2
  r4 fis'2-- fis'4-- | % 3
  r4 gis'2-- gis'4-- | % 4
  r4 fis'2-- fis'4-- | % 5
  r4 gis'2-- gis'4-- | % 6
  r4 gis'2-- gis'4-- | % 7
  r4 eis'2-- eis'4-- | % 8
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
  \key des \major \mark \default ees'2.--\f ees'4 | % 17
  ees'2.-- ees'4 | % 18
  ees'2.-- \breathe ees'4 | % 19
  ges'2.-- ges'4 | % 20
  ges'4\< ges'2.-- | % 21
  ees'2-- \breathe ees'2-- | % 22
  bes2-- ges2-- | % 23
  aes1--\! \breathe | % 24
  \break
  \mark \default f2.\mf f4 | % 25
  ges8 ges4 ges4 ges4. | % 26
  ges2 \breathe ges2 | % 27
  bes8 bes4 bes4 bes4. | % 28
  bes2\> bes2 \breathe | % 29
  bes2 bes2 | % 30
  c'2.^\markup { \italic "rit." } c'4 | % 31
  des'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key fis \major \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default ais1~--\mp ais4 | % 9
  cis'1~-- cis'4 | % 10
  ais1~-- ais4 \breathe | % 11
  ais1~-- ais4 | % 12
  b1~--\< b4 | % 13
  ais1~-- ais4 \breathe | % 14
  b1~-- b4 | % 15
  gis1~--\! gis4 | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default ais1~--\mf ais4 \breathe | % 17
  cis'1~-- cis'4 | % 18
  ais1~-- ais4 | % 19
  ais1~-- ais4 \breathe | % 20
  b1~--\< b4 | % 21
  ais1~-- ais4 | % 22
  b1~-- b4 \breathe | % 23
  gis1~--\! gis4 | % 24
  \break
  \mark \default cis'2\f cis'4 ais2 | % 25
  gis4. gis8 b4 ais2 \breathe | % 26
  ais4 b8 b8 ais4 ais2 | % 27
  ais2 gis4 ais2 | % 28
  b2\> \breathe ais4 b4 ais4 | % 29
  ais4. cis'8 b4 dis'4 eis'4 | % 30
  eis'4^\markup { \italic "rit." } fis'4 gis'4 ais'8 fis'8 fis'4 \breathe | % 31
  fis'1~\!\mp fis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Moderato" 4 = 82 \mark \default r4 bes2--\mp bes4-- | % 1
  r4 a2-- a4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 a2-- a4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 a2-- a4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 a2-- a4-- | % 8
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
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
  \mark \default bes4.\f c'8-. d'2 | % 25
  c'8-. bes16-. bes16-. c'8-. bes16-. a16-. a2 | % 26
  bes16-. d'16-. bes8-. a4-. c'2 | % 27
  c'4-. \tuplet 3/2 { bes4-. d'8-. } c'4-. ees'4-. \breathe | % 28
  d'4-.\> d'8-. d'8-. ees'4-. g'4-. | % 29
  g'4-. ees'4-. d'16-. f'16-. g'8-. a'4-. | % 30
  a'2.^\markup { \italic "rit." } bes'4-. | % 31
  bes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Adagio" 4 = 60 \mark \default r4 c'2--\pp | % 1
  r4 c'2-- | % 2
  r4 d'2-- | % 3
  r4 c'2-- | % 4
  r4 bes2-- | % 5
  r4 c'2-- | % 6
  r4 c'2-- | % 7
  r4 a2-- | % 8
  \break
  \key c \major \mark \default r4 e'4-.\p e'4-. | % 9
  r4 e'4-. e'4-. | % 10
  r4 f'4-. f'4-. | % 11
  r4 g'4-. g'4-. | % 12
  r4 g'4-.\< g'4-. | % 13
  r4 a'4-. a'4-. | % 14
  r4 a'4-. a'4-. | % 15
  r4 e'4-.\! e'4-. | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 64 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default r4 a'2-- | % 25
  r4 a'2-- | % 26
  r4 g'2-- | % 27
  r4 f'2-- | % 28
  r4 f'2--\> | % 29
  r4 g'2-- | % 30
  r4 g'2--^\markup { \italic "rit." } | % 31
  r4 a'2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key aes \major \tempo "Tempo di valse" 4 = 128 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default r4 c'4-.\mf c'4-. | % 9
  r4 des'4-. des'4-. | % 10
  r4 ees'4-. ees'4-. | % 11
  r4 ees'4-. ees'4-. | % 12
  r4 ees'4-.\< ees'4-. | % 13
  r4 ees'4-. ees'4-. | % 14
  r4 ees'4-. ees'4-. | % 15
  r4 des'4-.\! des'4-. | % 16
  \break
  \key aes \major \mark \default r4 aes4-.\f aes4-. | % 17
  r4 bes4-. bes4-. | % 18
  r4 bes4-. bes4-. | % 19
  r4 aes4-. aes4-. | % 20
  r4 aes4-.\< aes4-. | % 21
  r4 aes4-. aes4-. | % 22
  r4 bes4-. bes4-. | % 23
  r4 g4-.\! g4-. | % 24
  \break
  \mark \default \tuplet 3/2 { c'4\mf bes8 } aes4 aes4 | % 25
  g8. bes16 c'4 bes4 | % 26
  des'2 ees'4 | % 27
  c'4 aes4 aes8 c'8 | % 28
  \tuplet 3/2 { f'4\> f'8 } ees'4 ees'4 | % 29
  \tuplet 3/2 { des'4 c'8 } c'4 bes4 \breathe | % 30
  ees'2^\markup { \italic "rit." } bes4 | % 31
  aes2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Allegretto" 4 = 90 \mark \default r4 f'4-.\mf r4 f'4-. | % 1
  r4 f'4-. r4 f'4-. | % 2
  r4 g'4-. r4 g'4-. | % 3
  r4 bes'4-. r4 bes'4-. | % 4
  r4 aes'4-. r4 aes'4-. | % 5
  r4 aes'4-. r4 aes'4-. | % 6
  r4 g'4-. r4 g'4-. | % 7
  r4 aes'4-. r4 aes'4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 90 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \key f \minor \tempo "Più mosso" 4 = 97 \mark \default bes'2 c''2 | % 17
  c''4 aes'4 f'2 | % 18
  c'2. des'4 | % 19
  des'2 bes4 g4 \breathe | % 20
  des'2\< ees'2 | % 21
  ees'4 c'4 aes2 | % 22
  des'2 bes2 | % 23
  c'1\! | % 24
  \break
  \mark \default r4 f'2--\f f'4-- | % 25
  r4 f'2-- f'4-- | % 26
  r4 g'2-- g'4-- | % 27
  r4 aes'2-- aes'4-- | % 28
  r4 aes'2--\> aes'4-- | % 29
  r4 g'2-- g'4-- | % 30
  r4 bes'2--^\markup { \italic "rit." } bes'4-- | % 31
  r4 aes'2--\!\mp aes'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key fis \major \tempo "Andante" 4 = 70 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default cis'2.--\mp | % 9
  cis'2.-- | % 10
  ais2.-- | % 11
  ais2.-- \breathe | % 12
  fis2.--\< | % 13
  fis2.-- | % 14
  fis2.-- | % 15
  eis2.--\! \breathe | % 16
  \break
  \mark \default cis'2.--\mf | % 17
  cis'2.-- | % 18
  ais2.-- | % 19
  ais2.-- \breathe | % 20
  fis2.--\< | % 21
  fis2.-- | % 22
  fis2.-- | % 23
  eis2.--\! \breathe | % 24
  \break
  \mark \default ais'2.\f | % 25
  gis'4. fis'8 eis'4 | % 26
  dis'2 cis'8 eis'8 | % 27
  eis'2. \breathe | % 28
  dis'8\> eis'16 dis'16 cis'4 eis'4 | % 29
  fis'4 eis'8 gis'16 b'16 b'4 | % 30
  gis'4^\markup { \italic "rit." } \tuplet 3/2 { b'8 gis'8 ais'8 } fis'4 | % 31
  fis'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key c \major \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \key e \major \mark \default gis2--\mp b4 dis'4 cis'4 | % 9
  a4 gis4 b4 a4 gis4 \breathe | % 10
  fis4 a4 cis'4 b2-- | % 11
  gis4. fis8 a4 gis4 fis4 \breathe | % 12
  gis2--\< b4 dis'4 cis'4 | % 13
  b4 a4 cis'4 b4 a4 \breathe | % 14
  cis'2.-- a'2-- | % 15
  b1~--\! b4 \breathe | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 64 \mark \default f'1~--\f f'4 | % 17
  e'1~-- e'4 \breathe | % 18
  e'1~-- e'4 | % 19
  f'1~-- f'4 \breathe | % 20
  e'1~--\< e'4 | % 21
  f'1~-- f'4 \breathe | % 22
  f'1~-- f'4 | % 23
  g'1~--\! g'4 \breathe | % 24
  \break
  \mark \default c'2.--\mf d'2-- | % 25
  e'2-- f'4 g'4 e'4 \breathe | % 26
  e'2-- f'2.-- | % 27
  g'2-- a'4 b'4 g'4 \breathe | % 28
  a2.--\> g2-- | % 29
  f'2.-- d'2-- \breathe | % 30
  g1--^\markup { \italic "rit." } d'4 | % 31
  c'1~--\!\mp c'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key cis \major \tempo "Moderato" 4 = 86 \mark \default r4 cis'2--\mp cis'4-- | % 1
  r4 bis2-- bis4-- | % 2
  r4 cis'2-- cis'4-- | % 3
  r4 bis2-- bis4-- | % 4
  r4 cis'2-- cis'4-- | % 5
  r4 bis2-- bis4-- | % 6
  r4 cis'2-- cis'4-- | % 7
  r4 gis2-- gis4-- | % 8
  \break
  \mark \default r4 cis'4-. r4 cis'4-. | % 9
  r4 bis4-. r4 bis4-. | % 10
  r4 cis'4-. r4 cis'4-. | % 11
  r4 bis4-. r4 bis4-. | % 12
  r4 cis'4-.\< r4 cis'4-. | % 13
  r4 bis4-. r4 bis4-. | % 14
  r4 cis'4-. r4 cis'4-. | % 15
  r4 gis4-.\! r4 gis4-. | % 16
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
  \mark \default eis'2\f dis'2 | % 25
  dis'4-. bis8-. dis'4-. fis'4. | % 26
  fis'8.-. gis'16-. fis'4-. dis'2 | % 27
  dis'8-. eis'8-. gis'8-. fis'8-. eis'2 \breathe | % 28
  gis4-.\> ais4-. bis8.-. bis16-. ais4-. | % 29
  ais2 bis2 | % 30
  bis4-.^\markup { \italic "rit." } cis'8-. eis'8-. dis'4-. cis'4-. | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Rock" 4 = 118 \mark \default r4 bes'4->\mf r4 bes'4-> | % 1
  r4 a'4-> r4 a'4-> | % 2
  r4 bes'4-> r4 bes'4-> | % 3
  r4 g'4-> r4 g'8-> g'8-> | % 4
  r4 f'4-> r4 f'4-> | % 5
  r4 f'4-> r4 f'4-> | % 6
  r4 ees'4-> r4 ees'4-> | % 7
  r4 d'4-> r4 d'8-> d'8-> | % 8
  \break
  \key ees \major \mark \default r4 g'4->\mp r4 g'4-> | % 9
  r4 aes'4-> r4 aes'4-> | % 10
  r4 g'4-> r4 g'4-> | % 11
  r4 aes'4-> r4 aes'8-> aes'8-> | % 12
  r4 g'4->\< r4 g'4-> | % 13
  r4 aes'4-> r4 aes'4-> | % 14
  r4 aes'4-> r4 aes'4-> | % 15
  r4 g'4->\! r4 g'8-> g'8-> | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 127 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default f'2.->\ff a'4 | % 25
  c''1-> | % 26
  ees'2.-> g'4 | % 27
  bes'1-> | % 28
  g8->\> bes4 c'4 d'4 f'8 \breathe | % 29
  ees'8-> d'4 d'4 d'4 c'8 | % 30
  f'2.->^\markup { \italic "rit." } c'4 | % 31
  bes1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key dis \minor \tempo "Andante" 4. = 36 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \mark \default r4 cisis'2--\p cisis'2-- cisis'4-- | % 9
  r4 dis'2-- dis'2-- dis'4-- | % 10
  r4 cisis'2-- cisis'2-- cisis'4-- | % 11
  r4 cisis'2-- cisis'2-- cisis'4-- | % 12
  r4 dis'2--\< dis'2-- dis'4-- | % 13
  r4 dis'2-- dis'2-- dis'4-- | % 14
  r4 dis'2-- dis'2-- dis'4-- | % 15
  r4 cisis'2--\! cisis'2-- cisis'4-- | % 16
  \break
  \mark \default r4 ais4-.\mp r4 ais4-. r4 ais4-. | % 17
  r4 ais4-. r4 ais4-. r4 ais4-. | % 18
  r4 ais4-. r4 ais4-. r4 ais4-. | % 19
  r4 ais4-. r4 ais4-. r4 ais4-. | % 20
  r4 ais4-.\< r4 ais4-. r4 ais4-. | % 21
  r4 gis4-. r4 gis4-. r4 gis4-. | % 22
  r4 fis4-. r4 fis4-. r4 fis4-. | % 23
  r4 eis4-.\! r4 eis4-. r4 eis4-. | % 24
  \break
  \key f \minor \mark \default c'2.--\p des'4. e'4. | % 25
  aes'4. bes'4. g'2.-- \breathe | % 26
  des'4. c'4. bes2.-- | % 27
  des'4. des'4. des'2.-- \breathe | % 28
  des'2.--\> c'4. c'4. | % 29
  bes2.-- \breathe ees'4. g'4. | % 30
  c'2.--^\markup { \italic "rit." } g'2.-- \breathe | % 31
  f'1.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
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
  r4 f'4-. r4 f'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 aes'4-. r4 aes'4-. | % 14
  r4 aes'4-. r4 aes'4-. | % 15
  r4 bes'4-.\! r4 bes'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default g'1--\mf | % 17
  aes'1-- | % 18
  g'1-- \breathe | % 19
  f'1-- | % 20
  g'1--\< | % 21
  aes'1-- \breathe | % 22
  aes'1-- | % 23
  bes'1--\! | % 24
  \break
  \mark \default bes8\f aes8 bes8 d'8 bes2 \breathe | % 25
  c'2 c'8 d'8 bes4 | % 26
  c'4 bes4 d'4. d'8 | % 27
  d'2 \breathe d'4 ees'4 | % 28
  ees'2\> \tuplet 3/2 { c'4 d'8 } ees'4 | % 29
  ees'4 f'4 aes'8 g'16 g'16 f'4 \breathe | % 30
  f'4^\markup { \italic "rit." } d'8 ees'8 g'4 ees'4 | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ais \minor \tempo "Allegro" 4 = 96 \mark \default r4 eis'2--\mp eis'4-- | % 1
  r4 fis'2-- fis'4-- | % 2
  r4 fis'2-- fis'4-- | % 3
  r4 eis'2-- eis'4-- | % 4
  r4 cis'2-- cis'4-- | % 5
  r4 cis'2-- cis'4-- | % 6
  r4 dis'2-- dis'4-- | % 7
  r4 bis2-- bis4-- | % 8
  \break
  \mark \default r4 eis'4-. r4 eis'4-. | % 9
  r4 fis'4-. r4 fis'4-. | % 10
  r4 fis'4-. r4 fis'4-. | % 11
  r4 eis'4-. r4 eis'4-. | % 12
  r4 cis'4-.\< r4 cis'4-. | % 13
  r4 cis'4-. r4 cis'4-. | % 14
  r4 dis'4-. r4 dis'4-. | % 15
  r4 bis4-.\! r4 bis4-. | % 16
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
  \mark \default ais4.\f cis'8-. ais2 | % 25
  ais4. gis8-. ais4-. ais4-. | % 26
  ais8.-. bis16-. cis'4-. eis'2 | % 27
  eis'8.-. fis'16-. fis'4-. eis'2 \breathe | % 28
  ais8-.\> ais8-. bis16-. cis'16-. eis'16-. fis'16-. gis'2 | % 29
  ais'4-. bis'4-. gis'4. gis'8-. | % 30
  gisis'4-.^\markup { \italic "rit." } ais'4-. fis'4. ais'8-. | % 31
  ais'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key gis \minor \tempo "Allegretto" 4. = 70 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key b \major \mark \default dis'8\mp b16 cis'16 e'8 dis'4. | % 9
  dis'8 b16 cis'16 e'8 dis'4. | % 10
  fis'8 dis'16 e'16 gis'8 fis'4. | % 11
  fis'4 dis'8 e'8 gis'8 fis'8 | % 12
  e'4\< cis'8 dis'8 fis'8 e'8 | % 13
  dis'8 b16 cis'16 e'8 dis'4. \breathe | % 14
  dis'4. e'4. | % 15
  fis'2.\! | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4. = 75 \mark \default r8 dis'8-.\f dis'8-. r8 dis'8-. dis'8-. | % 17
  r8 cis'8-. cis'8-. r8 cis'8-. cis'8-. | % 18
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 19
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 20
  r8 cis'8-.\< cis'8-. r8 cis'8-. cis'8-. | % 21
  r8 cis'8-. cis'8-. r8 cis'8-. cis'8-. | % 22
  r8 cis'8-. cis'8-. r8 cis'8-. cis'8-. | % 23
  r8 ais8-.\! ais8-. r8 ais8-. ais8-. \breathe | % 24
  \break
  \mark \default b4.\mf dis'4 e'8 | % 25
  dis'4. b4. | % 26
  ais4. cis'4 dis'8 | % 27
  cis'4. ais4. | % 28
  e'4.\> dis'4. | % 29
  cis'4. ais4. \breathe | % 30
  dis'4.^\markup { \italic "rit." } ais4. | % 31
  gis2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Andante" 4 = 70 \mark \default r4 ees'2--\p ees'4-- | % 1
  r4 ees'2-- ees'4-- | % 2
  r4 des'2-- des'4-- | % 3
  r4 c'2-- c'4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 des'2-- des'4-- | % 6
  r4 ees'2-- ees'4-- | % 7
  r4 ees'2-- ees'4-- | % 8
  \break
  \mark \default r4 aes4-.\mp r4 aes4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 des'4-. r4 des'4-. | % 15
  r4 des'4-.\! r4 des'4-. | % 16
  \break
  \key aes \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default c'2--\mf des'2-- | % 25
  c'1-- | % 26
  bes2-- c'2-- \breathe | % 27
  bes1-- | % 28
  f'4\> ees'4 ees'2-- | % 29
  des'4 c'4 bes2-- \breathe | % 30
  ees'2.--^\markup { \italic "rit." } bes4 | % 31
  aes1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short. The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Bossa nova" 4 = 104 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 104 \mark \default r4 eis'4-.\mp eis'4-. | % 9
  r4 eis'4-. eis'4-. | % 10
  r4 fis'4-. fis'4-. | % 11
  r4 fis'4-. fis'4-. | % 12
  r4 eis'4-.\< eis'4-. | % 13
  r4 eis'4-. eis'4-. | % 14
  r4 eis'4-. eis'4-. | % 15
  r4 dis'4-.\! dis'4-. | % 16
  \break
  \time 4/4 \key des \major \tempo "Più mosso" 4 = 112 \mark \default r8 ges'8-.\mf r8 ges'8-. r8 ges'8-. r8 ges'8-. | % 17
  r8 f'8-. r8 f'8-. r4 f'4-. | % 18
  r8 f'8-. r8 f'8-. r8 f'8-. r8 f'8-. | % 19
  r8 ges'8-. r8 ges'8-. r4 ges'4-. | % 20
  r8 ges'8-.\< r8 ges'8-. r8 ges'8-. r8 ges'8-. | % 21
  r8 f'8-. r8 f'8-. r4 f'4-. | % 22
  r8 ges'8-. r8 ges'8-. r8 ges'8-. r8 ges'8-. | % 23
  r8 ees'8-.\! r8 ees'8-. r4 ees'4-. | % 24
  \break
  \mark \default aes2\f f4-. ges4-. | % 25
  aes2 aes2 | % 26
  bes4. ges8-. aes2 | % 27
  bes2 bes2 \breathe | % 28
  bes2\> bes4-. aes4-. | % 29
  ges'2 f'4-. ees'4-. | % 30
  aes2.^\markup { \italic "rit." } ees'4-. | % 31
  des'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default gis1~--\mp gis4 | % 9
  ais1~-- ais4 | % 10
  gis1~-- gis4 \breathe | % 11
  ais1~-- ais4 | % 12
  b1~--\< b4 | % 13
  gis1~-- gis4 \breathe | % 14
  gis1~-- gis4 | % 15
  fisis1~--\! fisis4 | % 16
  \break
  \mark \default gis1~--\mf gis4 \breathe | % 17
  ais1~-- ais4 | % 18
  gis1~-- gis4 | % 19
  ais1~-- ais4 \breathe | % 20
  b1~--\< b4 | % 21
  gis1~-- gis4 | % 22
  gis1~-- gis4 \breathe | % 23
  fisis1~--\! fisis4 | % 24
  \break
  \mark \default b4\f dis'8 fis'16 dis'16 cis'4 cis'2 | % 25
  cis'2 \breathe dis'4 cis'8 dis'8 fis'4 | % 26
  e'2 gis'2. | % 27
  fisis'2 dis'4 e'2 \breathe | % 28
  dis'2\> e'4 gis'8 fis'8 dis'4 | % 29
  e'4 dis'4 e'4 fis'8 gis'8 fis'4 | % 30
  fisis'4.^\markup { \italic "rit." } dis'8 b4 ais2 \breathe | % 31
  gis1~\!\mp gis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Lento" 4 = 52 \mark \default r4 ees'2--\pp ees'4-- | % 1
  r4 ees'2-- ees'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 aes'2-- aes'4-- | % 4
  r4 bes'2-- bes'4-- | % 5
  r4 bes'2-- bes'4-- | % 6
  r4 bes'2-- bes'4-- | % 7
  r4 g'2-- g'4-- | % 8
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
  \key ees \major \tempo "Più mosso" 4 = 56 \mark \default r4 f'4-.\mp r4 f'4-. | % 17
  r4 ees'4-. r4 ees'4-. | % 18
  r4 d'4-. r4 d'4-. | % 19
  r4 ees'4-. r4 ees'4-. | % 20
  r4 f'4-.\< r4 f'4-. | % 21
  r4 ees'4-. r4 ees'4-. | % 22
  r4 f'4-. r4 f'4-. | % 23
  r4 d'4-.\! r4 d'4-. | % 24
  \break
  \mark \default g2.--\p bes4 | % 25
  aes2-- \tuplet 3/2 { g4 f8 } g4 \breathe | % 26
  bes2.-- d'4 | % 27
  c'8 bes8 aes4 bes2-- | % 28
  c'4\> bes4 bes2-- \breathe | % 29
  aes4 d'4 f'2-- | % 30
  bes2.--^\markup { \italic "rit." } f'4 | % 31
  ees'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 84 \mark \default r4 ees'2--\mp ees'4-- | % 1
  r4 f'2-- f'4-- | % 2
  r4 d'2-- d'4-- | % 3
  r4 d'2-- d'4-- | % 4
  r4 ees'2-- ees'4-- | % 5
  r4 f'2-- f'4-- | % 6
  r4 d'2-- d'4-- | % 7
  r4 d'2-- d'4-- | % 8
  \break
  \mark \default r4 ees'4-. r4 ees'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 ees'4-.\< r4 ees'4-. | % 13
  r4 f'4-. r4 f'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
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
  \mark \default ees'4-.\f c'4-. ees'8-. f'16-. ees'16-. d'4-. | % 25
  c'2 \tuplet 3/2 { d'4-. ees'8-. } d'4-. | % 26
  d'4-. f'8-. ees'16-. f'16-. g'2 | % 27
  g'2 \breathe g'4-. aes'4-. | % 28
  g'16-.\> ees'16-. g'8-. f'4-. f'2 | % 29
  f'8-. g'4-. aes'8-. f'2 | % 30
  g'2^\markup { \italic "rit." } \tuplet 3/2 { ees'4-. f'8-. } d'4-. \breathe | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key ais \minor \tempo "Vivace" 4 = 108 \mark \default cis'4--\mf cis'2-- cis'4-- r4 | % 1
  bis4-- bis2-- bis4-- r4 | % 2
  dis'4-- dis'2-- dis'4-- r4 | % 3
  eis'4-- eis'2-- eis'4-- r4 | % 4
  eis'4-- eis'2-- eis'4-- r4 | % 5
  eis'4-- eis'2-- eis'4-- r4 | % 6
  eis'4-- eis'2-- eis'4-- r4 | % 7
  eis'4-- eis'2-- eis'4-- r4 | % 8
  \break
  \mark \default r4 cis'4-.\mp r4 cis'4-. r4 | % 9
  r4 cis'4-. r4 cis'4-. r4 | % 10
  r4 bis4-. r4 bis4-. r4 | % 11
  r4 bis4-. r4 bis4-. r4 | % 12
  r4 ais4-.\< r4 ais4-. r4 | % 13
  r4 gisis4-. r4 gisis4-. r4 | % 14
  r4 ais4-. r4 ais4-. r4 | % 15
  r4 gisis4-.\! r4 gisis4-. r4 | % 16
  \break
  \key bes \minor \tempo "Più mosso" 4 = 116 \mark \default R1*5/4 | % 17
  R1*5/4 | % 18
  R1*5/4 | % 19
  R1*5/4 | % 20
  R1*5/4 | % 21
  R1*5/4 | % 22
  R1*5/4 | % 23
  R1*5/4 | % 24
  \break
  \mark \default bes1~--\f bes4 | % 25
  c'1~-- c'4 | % 26
  c'1~-- c'4 | % 27
  des'1~-- des'4 \breathe | % 28
  des'1~--\> des'4 | % 29
  c'1~-- c'4 | % 30
  ees'1~--^\markup { \italic "rit." } ees'4 | % 31
  des'1~--\!\mp des'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "The dotted rhythms bounce: play the short note short and light.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key aes \major \tempo "Jig tempo" 4. = 78 \mark \default r8 c'8-.\mf c'8-. r8 c'8-. c'8-. | % 1
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 2
  r8 des'8-. des'8-. r8 des'8-. des'8-. | % 3
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. | % 4
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 5
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 6
  r8 des'8-. des'8-. r8 des'8-. des'8-. | % 7
  r8 c'8-. c'8-. r8 c'8-. c'8-. \breathe | % 8
  \break
  \mark \default ees'4.\mp ees'4. | % 9
  ees'2. | % 10
  ees'4. ees'4. | % 11
  des'2. | % 12
  ees'4.\< ees'4. | % 13
  f'4. f'4. \breathe | % 14
  ees'4. ees'4. | % 15
  des'2.\! | % 16
  \break
  \key aes \major \mark \default R1*6/8 | % 17
  R1*6/8 | % 18
  R1*6/8 | % 19
  R1*6/8 | % 20
  R1*6/8 | % 21
  R1*6/8 | % 22
  R1*6/8 | % 23
  R1*6/8 | % 24
  \break
  \mark \default c'4\mf des'8 bes8 c'8 des'8 | % 25
  ees'4. c'4. | % 26
  ees'8 f'16 des'16 ees'8 f'4. | % 27
  g'4. ees'4. | % 28
  f'4.\> ees'4. | % 29
  des'4. bes4. \breathe | % 30
  ees'4.^\markup { \italic "rit." } bes4. | % 31
  aes2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \minor \tempo "Andante" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c'2.--\mp | % 9
  des'2.-- | % 10
  ees'2.-- | % 11
  ees'2.-- \breathe | % 12
  f'2.--\< | % 13
  f'2.-- | % 14
  e'2.-- | % 15
  e'2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default c'2.--\mf | % 17
  des'2.-- | % 18
  ees'2.-- | % 19
  ees'2.-- \breathe | % 20
  f'2.--\< | % 21
  f'2.-- | % 22
  e'2.-- | % 23
  e'2.--\! \breathe | % 24
  \break
  \mark \default c'8\f c'8 des'4 c'4 | % 25
  bes4 c'8 bes16 des'16 ees'4 | % 26
  ees'2. | % 27
  ees'4 des'2 \breathe | % 28
  des'4\> ees'8 c'4 des'8 | % 29
  \tuplet 3/2 { des'4 bes8 } des'4 ees'4 | % 30
  e'8^\markup { \italic "rit." } des'8 e'4 f'4 | % 31
  f'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 100 \mark \default r4 g2--\mp g4-- | % 1
  r4 g2-- g4-- | % 2
  r4 aes2-- aes4-- | % 3
  r4 bes2-- bes4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 c'2-- c'4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 bes2-- bes4-- | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 aes4-. r4 aes4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 bes4-.\! r4 bes4-. | % 16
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
  \mark \default bes4-.\f g4-. bes16-. aes16-. bes8-. c'4-. | % 25
  c'4-. ees'4-. d'4-. c'8-. d'8-. | % 26
  c'8-. d'4-. ees'4-. c'4-. bes8-. | % 27
  bes4-. aes8-. f16-. g16-. f2 \breathe | % 28
  g'4-.\> bes'8-. aes'4-. bes'8-. bes'4-. | % 29
  c''4-. aes'4-. aes'16-. bes'16-. g'8-. aes'4-. | % 30
  bes'8.-.^\markup { \italic "rit." } aes'16-. g'4-. ees'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \minor \tempo "Allegretto" 4 = 92 \mark \default r4 f'4-.\mf r4 f'4-. | % 1
  r4 f'4-. r4 f'4-. | % 2
  r4 ees'4-. r4 ees'4-. | % 3
  r4 ees'4-. r4 ees'4-. | % 4
  r4 f'4-. r4 f'4-. | % 5
  r4 f'4-. r4 f'4-. | % 6
  r4 ees'4-. r4 ees'4-. | % 7
  r4 des'4-. r4 des'4-. | % 8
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
  \key ais \minor \tempo "Più mosso" 4 = 99 \mark \default ais1-- | % 17
  ais1-- | % 18
  ais1-- | % 19
  ais1-- \breathe | % 20
  cis'1--\< | % 21
  ais1-- | % 22
  ais1-- | % 23
  gisis1--\! \breathe | % 24
  \break
  \mark \default cis'4.\f bis8 ais2 | % 25
  gisis2 bis4 bis4 | % 26
  eis'4 dis'4 cis'2 | % 27
  bis4 dis'4 dis'2 \breathe | % 28
  fis'4\> eis'4 eis'2 | % 29
  dis'4 cis'4 bis2 | % 30
  eis'2.^\markup { \italic "rit." } bis4 | % 31
  ais1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \minor \tempo "Adagio" 4 = 52 \mark \default r4 aes2--\pp | % 1
  r4 bes2-- | % 2
  r4 bes2-- | % 3
  r4 bes2-- | % 4
  r4 aes2-- | % 5
  r4 bes2-- | % 6
  r4 g2-- | % 7
  r4 aes2-- | % 8
  \break
  \mark \default r4 bes4-.\p bes4-. | % 9
  r4 aes4-. aes4-. | % 10
  r4 bes4-. bes4-. | % 11
  r4 aes4-. aes4-. | % 12
  r4 bes4-.\< bes4-. | % 13
  r4 aes4-. aes4-. | % 14
  r4 bes4-. bes4-. | % 15
  r4 g4-.\! g4-. | % 16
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
  \mark \default r4 aes2-- | % 25
  r4 bes2-- | % 26
  r4 bes2-- | % 27
  r4 bes2-- | % 28
  r4 aes2--\> | % 29
  r4 g2-- | % 30
  r4 bes2--^\markup { \italic "rit." } | % 31
  r4 aes2--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Tempo di marcia" 4 = 106 \mark \default r4 g'4-.\mf r4 g'4-. | % 1
  r4 bes'4-. r4 bes'4-. | % 2
  r4 aes'4-. r4 aes'4-. | % 3
  r4 g'4-. r4 g'4-. | % 4
  r4 g'4-. r4 g'4-. | % 5
  r4 ees'4-. r4 ees'4-. | % 6
  r4 d'4-. r4 d'4-. | % 7
  r4 ees'4-. r4 ees'4-. | % 8
  \break
  \time 3/4 \key f \minor \tempo "Tempo" 4 = 106 \mark \default r4 c'4-.\f c'4-. | % 9
  r4 c'4-. c'4-. | % 10
  r4 c'4-. c'4-. | % 11
  r4 aes4-. aes4-. | % 12
  r4 aes4-.\< aes4-. | % 13
  r4 aes4-. aes4-. | % 14
  r4 bes4-. bes4-. | % 15
  r4 aes4-.\! aes4-. | % 16
  \break
  \time 4/4 \key c \minor \tempo "Più mosso" 4 = 114 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ees'4-.\ff d'4-. c'4-. bes4-. | % 25
  ees'1 | % 26
  d'4-. c'4-. b4-. aes4-. | % 27
  d'1 | % 28
  aes4-.\> aes4-. g2 \breathe | % 29
  f'4-. ees'4-. d'2 | % 30
  g2.^\markup { \italic "rit." } d'4-. | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 g'4-.\mp r4 g'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 g'4-. r4 g'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 ees'4-.\< r4 ees'4-. | % 13
  r4 ees'4-. r4 ees'4-. | % 14
  r4 ees'4-. r4 ees'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \mark \default g'1--\mf | % 17
  f'1-- | % 18
  g'1-- | % 19
  g'1-- \breathe | % 20
  ees'1--\< | % 21
  ees'1-- | % 22
  ees'1-- | % 23
  d'1--\! \breathe | % 24
  \break
  \mark \default bes4\f c'4 aes16 aes16 c'8 d'4 | % 25
  d'4 \tuplet 3/2 { d'4 c'8 } d'4 d'4 | % 26
  c'2 bes8 c'8 bes4 | % 27
  bes4 \tuplet 3/2 { d'4 d'8 } bes4 c'4 \breathe | % 28
  c'2\> ees'8 d'8 c'4 | % 29
  bes2. c'4 | % 30
  bes4^\markup { \italic "rit." } d'4 ees'4 d'4 | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key aes \major \tempo "Allegro" 4. = 72 \mark \default r8 ees'8-.\mf ees'8-. r8 ees'8-. ees'8-. | % 1
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. | % 2
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 3
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 4
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 5
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. | % 6
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 7
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. | % 8
  \break
  \key c \major \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  R1*6/8 | % 16
  \break
  \key aes \major \tempo "Più mosso" 4. = 77 \mark \default g'8\f ees'8 des'8 ees'4. | % 17
  f'8 aes'8 g'8 f'4. | % 18
  aes'8 f'8 ees'8 f'4. | % 19
  g'8 bes'8 aes'8 g'4. | % 20
  bes'8\< g'8 f'8 g'4. | % 21
  aes'8 c''8 bes'8 aes'4. | % 22
  f'4. des'4. \breathe | % 23
  ees'2.\! | % 24
  \break
  \mark \default r8 des'8-.\mf des'8-. r8 des'8-. des'8-. | % 25
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. | % 26
  r8 des'8-. des'8-. r8 des'8-. des'8-. | % 27
  r8 des'8-. des'8-. r8 des'8-. des'8-. | % 28
  r8 c'8-.\> c'8-. r8 c'8-. c'8-. | % 29
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 30
  r8 bes8-.^\markup { \italic "rit." } bes8-. r8 bes8-. bes8-. | % 31
  r8 c'8-.\!\mp c'8-. r8 c'8-. c'8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \minor \tempo "Allegretto" 4 = 96 \mark \default r4 des'2--\mp des'4-- | % 1
  r4 bes2-- bes4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 a2-- a4-- | % 4
  r4 des'2-- des'4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 a2-- a4-- | % 8
  \break
  \mark \default r4 des'4-. r4 des'4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 des'4-.\< r4 des'4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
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
  \mark \default f4-.\f ges4-. bes4. des'8-. | % 25
  des'2 des'2 | % 26
  ees'4. c'8-. des'4-. ees'4-. | % 27
  f'8-. ges'4-. f'8-. ges'2 | % 28
  des'8-.\> c'4-. des'4-. f'4-. ees'8-. \breathe | % 29
  ees'4-. des'8.-. f'16-. ees'2 | % 30
  f'8-.^\markup { \italic "rit." } a'8-. c''8-. des''8-. bes'2 | % 31
  bes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \major \tempo "Waltz" 4 = 132 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key aes \major \mark \default c'8\mf aes8 g4 bes4 | % 9
  aes2. | % 10
  bes'8 g'4 f'4 aes'8 | % 11
  g'2. | % 12
  c'8\< ees'8 f'4 des'4 | % 13
  des'8 f'8 g'4 ees'4 | % 14
  \tuplet 3/2 { c'4 c'8 } des'4 des'4 | % 15
  ees'2.\! | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 142 \mark \default r4 g'4-.\f g'4-. | % 17
  r4 aes'4-. aes'4-. | % 18
  r4 g'4-. g'4-. | % 19
  r4 aes'4-. aes'4-. | % 20
  r4 g'4-.\< g'4-. | % 21
  r4 aes'4-. aes'4-. | % 22
  r4 aes'4-. aes'4-. | % 23
  r4 bes'4-.\! bes'4-. | % 24
  \break
  \mark \default \tuplet 3/2 { g4\mf bes8 } c'4 aes4 | % 25
  f4 aes8 bes8 g4 | % 26
  \tuplet 3/2 { g4 bes8 } c'4 aes4 | % 27
  \tuplet 3/2 { aes4 c'8 } d'4 bes4 | % 28
  \tuplet 3/2 { c'4\> c'8 } bes4 bes4 | % 29
  \tuplet 3/2 { aes4 c'8 } d'4 f'4 | % 30
  bes2^\markup { \italic "rit." } f'4 | % 31
  ees'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key aes \major \tempo "Andante" 4 = 90 \mark \default r4 c'4-.\mf | % 1
  r4 des'4-. | % 2
  r4 c'4-. | % 3
  r4 c'4-. | % 4
  r4 des'4-. | % 5
  r4 c'4-. | % 6
  r4 des'4-. | % 7
  r4 c'4-. | % 8
  \break
  \mark \default c'2\mp | % 9
  bes2 | % 10
  g2 | % 11
  aes2 | % 12
  aes2\< | % 13
  g2 | % 14
  aes2 | % 15
  g2\! | % 16
  \break
  \key aes \major \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default r4 aes4--\f | % 25
  r4 f4-- | % 26
  r4 g4-- | % 27
  r4 aes4-- | % 28
  r4 aes4--\> | % 29
  r4 bes4-- | % 30
  r4 bes4--^\markup { \italic "rit." } | % 31
  r4 c'4--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key ais \minor \tempo "Moderato" 4 = 74 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default cis'1~--\mp cis'4 | % 9
  cis'1~-- cis'4 | % 10
  dis'1~-- dis'4 \breathe | % 11
  bis1~-- bis4 | % 12
  cis'1~--\< cis'4 | % 13
  cis'1~-- cis'4 \breathe | % 14
  dis'1~-- dis'4 | % 15
  bis1~--\! bis4 | % 16
  \break
  \tempo "Più mosso" 4 = 79 \mark \default cis'1~--\mf cis'4 \breathe | % 17
  cis'1~-- cis'4 | % 18
  dis'1~-- dis'4 | % 19
  bis1~-- bis4 \breathe | % 20
  cis'1~--\< cis'4 | % 21
  cis'1~-- cis'4 | % 22
  dis'1~-- dis'4 \breathe | % 23
  bis1~--\! bis4 | % 24
  \break
  \mark \default ais'2.\f fis'2 | % 25
  fis'4 eis'4 fis'4 fis'4 gis'4 \breathe | % 26
  fis'8 gis'4 eis'8 dis'4 eis'2 | % 27
  eis'4 gisis'8 ais'4 bis'8 bis'2 | % 28
  ais'2.\> cis''2 \breathe | % 29
  cis''4 bis'8 cis''4 ais'8 gis'2 | % 30
  gisis'2^\markup { \italic "rit." } fis'2. | % 31
  ais'1~\!\mp ais'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \minor \tempo "Moderato" 4 = 98 \mark \default r4 ees'2--\mp ees'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 ees'2-- ees'4-- | % 3
  r4 d'2-- d'4-- | % 4
  r4 ees'2-- ees'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 d'2-- d'4-- | % 8
  \break
  \mark \default r4 ees'4-. r4 ees'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 ees'4-.\< r4 ees'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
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
  \mark \default g4-.\f \tuplet 3/2 { f4-. g8-. } f4-. g4-. | % 25
  bes4-. d'8.-. f'16-. g'2 | % 26
  aes'4-. g'2. | % 27
  g'2 \tuplet 3/2 { ees'4-. c'8-. } d'4-. | % 28
  c'4-.\> d'4-. c'16-. d'16-. f'8-. ees'4-. \breathe | % 29
  f'4. d'8-. d'4-. f'4-. | % 30
  g'2^\markup { \italic "rit." } c''2 | % 31
  c''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key des \major \tempo "Bossa nova" 4 = 114 \mark \default r8 des'8-.\mf r8 des'8-. r8 des'8-. r8 des'8-. | % 1
  r8 des'8-. r8 des'8-. r4 des'4-. | % 2
  r8 des'8-. r8 des'8-. r8 des'8-. r8 des'8-. | % 3
  r8 ees'8-. r8 ees'8-. r4 ees'4-. | % 4
  r8 ees'8-. r8 ees'8-. r8 ees'8-. r8 ees'8-. | % 5
  r8 des'8-. r8 des'8-. r4 des'4-. | % 6
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 7
  r8 des'8-. r8 des'8-. r4 des'4-. | % 8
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
  \key cis \major \tempo "Più mosso" 4 = 123 \mark \default cis'4-. dis'4-. cis'8.-. dis'16-. eis'4-. | % 17
  gis'4-. ais'4-. \tuplet 3/2 { bis'8-. gis'8-. eis'8-. } cis'4-. | % 18
  bis8-. cis'8-. bis8-. cis'8-. dis'2 | % 19
  fis'4-. gis'4-. ais'4-. \tuplet 3/2 { fis'8-. dis'8-. bis8-. } | % 20
  cis'2\< cis'8.-. dis'16-. eis'4-. | % 21
  gis'4-. ais'4-. \tuplet 3/2 { bis'8-. gis'8-. eis'8-. } cis'4-. \breathe | % 22
  ais4-. bis4-. cis'8.-. eis'16-. fis'4-. | % 23
  gis1\! | % 24
  \break
  \mark \default r8 eis'8-.\f r8 eis'8-. r8 eis'8-. r8 eis'8-. | % 25
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 26
  r8 fis'8-. r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 27
  r8 eis'8-. r8 eis'8-. r4 eis'4-. | % 28
  r8 fis'8-.\> r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 29
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 30
  r8 gis'8-.^\markup { \italic "rit." } r8 gis'8-. r8 gis'8-. r8 gis'8-. | % 31
  r8 eis'8-.\!\mp r8 eis'8-. r4 eis'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key f \minor \tempo "Allegretto" 4. = 72 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \mark \default aes4\mp aes8 c'4. | % 9
  c'4 bes8 aes4. | % 10
  bes4 bes8 des'4. | % 11
  des'4 c'8 bes4. | % 12
  c'4.\< c'4 e'8 | % 13
  e'4 des'8 c'4. | % 14
  aes4 aes8 bes4. \breathe | % 15
  c'2.\! | % 16
  \break
  \key f \minor \mark \default r8 des''8-.\f des''8-. r8 des''8-. des''8-. | % 17
  r8 des''8-. des''8-. r8 des''8-. des''8-. | % 18
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. | % 19
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 20
  r8 f'8-.\< f'8-. r8 f'8-. f'8-. | % 21
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 22
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 23
  r8 g'8-.\! g'8-. r8 g'8-. g'8-. \breathe | % 24
  \break
  \mark \default aes8\mf bes8 c'8 c'4. | % 25
  bes4 f8 g8 f8 aes8 | % 26
  bes4 bes8 des'4. | % 27
  des'4 c'8 bes4. | % 28
  des'4\> c'8 c'4. | % 29
  bes4 ees'8 g'4. | % 30
  c'4.^\markup { \italic "rit." } g'4. \breathe | % 31
  f'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The key changes in the second phrase and the last section moves up a step: read each key signature." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Medium swing" 4 = 104 \mark \default r4 d'4-.\mf r4 d'4-. | % 1
  d'4.-- d'8-. r2 | % 2
  r4 ees'4-. r4 ees'4-. | % 3
  d'4.-- d'8-. r2 | % 4
  r4 d'4-. r4 d'4-. | % 5
  f'4.-- f'8-. r2 | % 6
  r4 ees'4-. r4 ees'4-. | % 7
  d'4.-- d'8-. r2 | % 8
  \break
  \time 3/4 \key g \minor \tempo "Tempo" 4 = 104 \mark \default r4 d'4-.\mp d'4-. | % 9
  r4 d'4-. d'4-. | % 10
  r4 c'4-. c'4-. | % 11
  r4 bes4-. bes4-. | % 12
  r4 a4-.\< a4-. | % 13
  r4 c'4-. c'4-. | % 14
  r4 bes4-. bes4-. | % 15
  r4 bes4-.\! bes4-. | % 16
  \break
  \time 4/4 \key bes \major \tempo "Più mosso" 4 = 112 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key c \major \mark \default r4 e'4-.\mf r4 e'4-. | % 25
  e'4.-- e'8-. r2 | % 26
  r4 f'4-. r4 f'4-. | % 27
  e'4.-- e'8-. r2 | % 28
  r4 e'4-.\> r4 e'4-. | % 29
  d'4.-- d'8-. r2 | % 30
  r4 d'4-.^\markup { \italic "rit." } r4 d'4-. | % 31
  e'4.--\!\mp e'8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key aes \major \tempo "Andante" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c'2.--\mp | % 9
  des'2.-- | % 10
  c'2.-- | % 11
  bes2.-- \breathe | % 12
  c'2.--\< | % 13
  des'2.-- | % 14
  des'2.-- | % 15
  ees'2.--\! \breathe | % 16
  \break
  \mark \default c'2.--\mf | % 17
  des'2.-- | % 18
  c'2.-- | % 19
  bes2.-- \breathe | % 20
  c'2.--\< | % 21
  des'2.-- | % 22
  des'2.-- | % 23
  ees'2.--\! \breathe | % 24
  \break
  \mark \default ees'4\f \tuplet 3/2 { f'8 f'8 ees'8 } f'4 | % 25
  f'8. ees'16 ees'4 ees'4 | % 26
  f'4 ees'8 f'16 g'16 f'4 | % 27
  ees'16 f'16 f'16 ees'16 ees'4 ees'4 \breathe | % 28
  ees'4\> f'8 ees'16 f'16 ees'4 | % 29
  f'4. ees'8 ees'4 | % 30
  ees'8^\markup { \italic "rit." } f'8 g'4 aes'4 | % 31
  aes'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key f \minor \tempo "Moderato" 4 = 94 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \key cis \major \mark \default gis'4--\mp gis'2-- gis'4-- r4 | % 9
  gis'4-- gis'2-- gis'4-- r4 | % 10
  fis'4-- fis'2-- fis'4-- r4 | % 11
  fis'4-- fis'2-- fis'4-- r4 | % 12
  eis'4--\< eis'2-- eis'4-- r4 | % 13
  eis'4-- eis'2-- eis'4-- r4 | % 14
  fis'4-- fis'2-- fis'4-- r4 | % 15
  eis'4--\! eis'2-- eis'4-- r4 | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 101 \mark \default aes1~--\mf aes4 | % 17
  g1~-- g4 | % 18
  aes1~-- aes4 | % 19
  bes1~-- bes4 \breathe | % 20
  aes1~--\< aes4 | % 21
  aes1~-- aes4 | % 22
  bes1~-- bes4 | % 23
  g1~--\! g4 \breathe | % 24
  \break
  \mark \default c'2\f des'4 c'2 | % 25
  f'2 f'4 ees'4 f'4 | % 26
  des'2 ees'4 des'2 | % 27
  e'2 e'4 des'4 e'4 \breathe | % 28
  des'2\> des'4 c'4 c'4 | % 29
  bes2 des'4 ees'4 g'4 | % 30
  c'1^\markup { \italic "rit." } g'4 | % 31
  f'1~\!\mp f'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Moderato" 4 = 90 \mark \default r4 ais2--\mp ais4-- | % 1
  r4 ais2-- ais4-- | % 2
  r4 b2-- b4-- | % 3
  r4 gis2-- gis4-- | % 4
  r4 ais2-- ais4-- | % 5
  r4 ais2-- ais4-- | % 6
  r4 b2-- b4-- | % 7
  r4 gis2-- gis4-- | % 8
  \break
  \mark \default r4 ais4-. r4 ais4-. | % 9
  r4 ais4-. r4 ais4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 gis4-. r4 gis4-. | % 12
  r4 ais4-.\< r4 ais4-. | % 13
  r4 ais4-. r4 ais4-. | % 14
  r4 b4-. r4 b4-. | % 15
  r4 gis4-.\! r4 gis4-. | % 16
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
  \mark \default cis'8-.\f dis'8-. eis'4-. fis'2 | % 25
  fis'2. gis'4-. | % 26
  fis'2 eis'4. dis'8-. | % 27
  cis'2 b4. dis'8-. \breathe | % 28
  fis'8-.\> eis'8-. eis'4-. fis'2 | % 29
  fis'2. eis'4-. | % 30
  eis'8.-.^\markup { \italic "rit." } gis'16-. fis'4-. gis'2 | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Adagio" 4 = 58 \mark \default r4 aes'2--\p aes'4-- | % 1
  r4 bes'2-- bes'4-- | % 2
  r4 aes'2-- aes'4-- | % 3
  r4 f'2-- f'4-- | % 4
  r4 ees'2-- ees'4-- | % 5
  r4 ees'2-- ees'4-- | % 6
  r4 des'2-- des'4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \key cis \major \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 62 \mark \default ees'1--\f | % 17
  ees'1-- | % 18
  ees'1-- \breathe | % 19
  ees'1-- | % 20
  aes'1--\< | % 21
  ees'1-- \breathe | % 22
  f'1-- | % 23
  g'1--\! | % 24
  \break
  \mark \default ees'2.--\mf \breathe f'4 | % 25
  g'4 ees'2.-- | % 26
  f'2-- g'2-- | % 27
  aes'4 f'2.-- \breathe | % 28
  f'2.--\> ees'4 | % 29
  des'2.-- bes4 | % 30
  ees'2.--^\markup { \italic "rit." } \breathe bes4 | % 31
  aes1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Rhumba" 4 = 104 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default eis'2.\mp dis'4-. | % 9
  cis'4-. cis'8-. dis'4-. fis'4. | % 10
  fis'2. eis'4-. | % 11
  bis4-. bis8-. cis'4-. eis'4. | % 12
  eis'2.\< \breathe dis'4-. | % 13
  cis'4-. cis'8-. dis'4-. fis'4. | % 14
  fis'4-. eis'8-. eis'4-. dis'4. | % 15
  bis1\! | % 16
  \break
  \key bes \minor \mark \default r8 des'8-.\mf r8 des'8-. r8 des'8-. r8 des'8-. | % 17
  r8 ees'8-. r8 ees'8-. r4 ees'4-. | % 18
  r8 ees'8-. r8 ees'8-. r8 ees'8-. r8 ees'8-. | % 19
  r8 ees'8-. r8 ees'8-. r4 ees'4-. | % 20
  r8 des'8-.\< r8 des'8-. r8 des'8-. r8 des'8-. | % 21
  r8 ees'8-. r8 ees'8-. r4 ees'4-. | % 22
  r8 ees'8-. r8 ees'8-. r8 ees'8-. r8 ees'8-. | % 23
  r8 ees'8-.\! r8 ees'8-. r4 ees'4-. | % 24
  \break
  \mark \default des'4-.\f des'8-. ees'4-. ges'4. | % 25
  ees'4. des'8-. c'2 | % 26
  c'8-. c'4-. des'8-. f'2 | % 27
  des'4. c'8-. bes2 | % 28
  ges'4-.\> ges'8-. f'4-. f'4. \breathe | % 29
  ees'4-. des'8-. des'4-. c'4. | % 30
  f'2.^\markup { \italic "rit." } c'4-. | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \minor \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 des'4-.\mp r4 des'4-. | % 9
  r4 ees'4-. r4 ees'4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 des'4-. r4 des'4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default des'1--\mf | % 17
  ees'1-- | % 18
  c'1-- \breathe | % 19
  des'1-- | % 20
  bes1--\< | % 21
  bes1-- \breathe | % 22
  c'1-- | % 23
  a1--\! | % 24
  \break
  \mark \default f'4\f ees'4 ees'4 ees'8 ees'8 \breathe | % 25
  ees'4 f'4 ges'16 aes'16 ges'8 f'4 | % 26
  ees'4 ees'4 ees'4 \tuplet 3/2 { f'8 ges'8 ees'8 } | % 27
  f'4 ges'4 ees'4. ees'8 \breathe | % 28
  ges'4\> f'8 ees'8 ees'4 ees'4 | % 29
  ees'2 f'4. aes'8 | % 30
  a'2^\markup { \italic "rit." } bes'4. c''8 \breathe | % 31
  bes'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Allegro" 4 = 98 \mark \default r4 cis'2--\mp cis'4-- | % 1
  r4 cis'2-- cis'4-- | % 2
  r4 bis2-- bis4-- | % 3
  r4 cis'2-- cis'4-- | % 4
  r4 cis'2-- cis'4-- | % 5
  r4 cis'2-- cis'4-- | % 6
  r4 bis2-- bis4-- | % 7
  r4 cis'2-- cis'4-- | % 8
  \break
  \mark \default r4 cis'4-. r4 cis'4-. | % 9
  r4 cis'4-. r4 cis'4-. | % 10
  r4 bis4-. r4 bis4-. | % 11
  r4 cis'4-. r4 cis'4-. | % 12
  r4 cis'4-.\< r4 cis'4-. | % 13
  r4 cis'4-. r4 cis'4-. | % 14
  r4 bis4-. r4 bis4-. | % 15
  r4 cis'4-.\! r4 cis'4-. | % 16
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
  \mark \default cis'8-.\f eis'8-. cis'8-. bis8-. ais2 | % 25
  ais2. gis4-. | % 26
  gis4-. ais8.-. ais16-. cis'2 | % 27
  cis'4-. bis4-. \tuplet 3/2 { dis'8-. eis'8-. fis'8-. } fis'4-. | % 28
  cis'4-.\> bis4-. ais8-. gis16-. gis16-. fis4-. \breathe | % 29
  fis2 eis8-. eis8-. eis4-. | % 30
  gis2^\markup { \italic "rit." } \tuplet 3/2 { bis4-. dis'8-. } cis'4-. | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Tempo di marcia" 4 = 110 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key bes \major \mark \default r4 f'4-.\f r4 f'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 118 \mark \default r4 g'4-. r4 g'4-. | % 17
  r4 aes'4-. r4 aes'4-. | % 18
  r4 bes'4-. r4 bes'4-. | % 19
  r4 aes'4-. r4 aes'4-. | % 20
  r4 g'4-.\< r4 g'4-. | % 21
  r4 aes'4-. r4 aes'4-. | % 22
  r4 g'4-. r4 g'4-. | % 23
  r4 aes'4-.\! r4 aes'4-. | % 24
  \break
  \mark \default g2\ff bes4-. aes4-. | % 25
  bes2 bes2 | % 26
  aes4. c'8-. bes2 | % 27
  c'2 c'2 | % 28
  c'2\> \tuplet 3/2 { c'4-. bes8-. } bes4-. \breathe | % 29
  aes2 \tuplet 3/2 { c'4-. d'8-. } f'4-. | % 30
  bes2.^\markup { \italic "rit." } f'4-. | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Allegretto" 4 = 98 \mark \default r4 c'4-.\mf r4 c'4-. | % 1
  r4 c'4-. r4 c'4-. | % 2
  r4 des'4-. r4 des'4-. | % 3
  r4 des'4-. r4 des'4-. | % 4
  r4 ees'4-. r4 ees'4-. | % 5
  r4 c'4-. r4 c'4-. | % 6
  r4 bes4-. r4 bes4-. | % 7
  r4 c'4-. r4 c'4-. | % 8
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
  \key aes \major \mark \default c'1-- | % 17
  c'1-- | % 18
  c'1-- | % 19
  des'1-- | % 20
  bes1--\< \breathe | % 21
  bes1-- | % 22
  des'1-- | % 23
  bes1--\! | % 24
  \break
  \mark \default ees'4\f ees'4 g'2 | % 25
  ees'16 g'16 f'8 des'4 c'2 \breathe | % 26
  f'2 f'4 aes'4 | % 27
  f'16 aes'16 g'8 ees'4 des'2 | % 28
  f'4\> ees'4 ees'2 | % 29
  des'4 c'4 bes2 | % 30
  ees'2.^\markup { \italic "rit." } \breathe bes4 | % 31
  aes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegro maestoso" 2 = 52 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \key c \minor \tempo "Tempo" 4 = 52 \mark \default ees'2->\mp g'4 | % 9
  ees'4-> g'4 f'16 f'16 g'8 | % 10
  f'4-> aes'2 | % 11
  f'4-> aes'4 g'16 g'16 aes'8 \breathe | % 12
  ees'2->\< g'4 | % 13
  f'4-> aes'4 g'16 g'16 aes'8 | % 14
  aes'4-> g'4 f'4 | % 15
  g'2.->\! \breathe | % 16
  \break
  \time 4/4 \key ees \major \tempo "Più mosso" 2 = 56 \mark \default d'1--\f | % 17
  d'1-- | % 18
  ees'1-- | % 19
  ees'1-- | % 20
  g'1--\< \breathe | % 21
  g'1-- | % 22
  aes'1-- | % 23
  bes'1--\! | % 24
  \break
  \mark \default g8->\ff aes16 g16 g8 aes16 g16 bes2 | % 25
  c'4-> bes4 aes4. bes8 \breathe | % 26
  f8-> g8 f16 f16 g16 f16 aes2 | % 27
  bes4-> aes4 g4. aes8 | % 28
  c'4->\> bes4 bes2 | % 29
  aes4-> d'4 f'2 | % 30
  bes2.->^\markup { \italic "rit." } f'4 \breathe | % 31
  ees'1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key c \minor \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default c'1~--\mp c'4 | % 9
  d'1~-- d'4 | % 10
  c'1~-- c'4 \breathe | % 11
  b1~-- b4 | % 12
  c'1~--\< c'4 | % 13
  c'1~-- c'4 \breathe | % 14
  c'1~-- c'4 | % 15
  d'1~--\! d'4 | % 16
  \break
  \mark \default c'1~--\mf c'4 \breathe | % 17
  d'1~-- d'4 | % 18
  c'1~-- c'4 | % 19
  b1~-- b4 \breathe | % 20
  c'1~--\< c'4 | % 21
  c'1~-- c'4 | % 22
  c'1~-- c'4 \breathe | % 23
  d'1~--\! d'4 | % 24
  \break
  \mark \default g4\f f8 g16 aes16 bes4 bes2 | % 25
  bes2 g4 aes4 aes4 \breathe | % 26
  aes2 c'4 bes2 | % 27
  b2 c'4 aes2 | % 28
  g4\> bes8 aes16 g16 aes4 g2 \breathe | % 29
  aes4 bes4 g4 aes2 | % 30
  b2.^\markup { \italic "rit." } c'2 | % 31
  c'1~\!\mp c'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Latin groove" 4 = 102 \mark \default r8 cis'8-.\mf r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 1
  r8 ais8-. r8 ais8-. r4 ais4-. | % 2
  r8 bis8-. r8 bis8-. r8 bis8-. r8 bis8-. | % 3
  r8 bis8-. r8 bis8-. r4 bis4-. | % 4
  r8 cis'8-. r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 5
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 6
  r8 bis8-. r8 bis8-. r8 bis8-. r8 bis8-. | % 7
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 8
  \break
  \key fis \major \mark \default r8 cis'8-.\mp r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 9
  r8 dis'8-. r8 dis'8-. r4 dis'4-. | % 10
  r8 b8-. r8 b8-. r8 b8-. r8 b8-. | % 11
  r8 ais8-. r8 ais8-. r4 ais4-. | % 12
  r8 ais8-.\< r8 ais8-. r8 ais8-. r8 ais8-. | % 13
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 14
  r8 ais8-. r8 ais8-. r8 ais8-. r8 ais8-. | % 15
  r8 ais8-.\! r8 ais8-. r4 ais4-. | % 16
  \break
  \key bes \minor \tempo "Più mosso" 4 = 110 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default des'4-.\f bes16-. ees'16-. c'16-. des'16-. c'4-. des'4-. | % 25
  bes4-. aes4-. c'2 | % 26
  ees'4-. f'8-. ees'4-. f'4. | % 27
  des'8-. ees'4-. des'4-. ees'4-. des'8-. | % 28
  ges'4-.\> f'4-. f'2 \breathe | % 29
  ees'4-. des'4-. c'2 | % 30
  f'2.^\markup { \italic "rit." } c'4-. | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key des \major \tempo "Allegro" 4 = 88 \mark \default r4 des'2--\mp des'4-- | % 1
  r4 des'2-- des'4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 des'2-- des'4-- | % 4
  r4 des'2-- des'4-- | % 5
  r4 des'2-- des'4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 des'2-- des'4-- | % 8
  \break
  \mark \default r4 des'4-. r4 des'4-. | % 9
  r4 des'4-. r4 des'4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 des'4-. r4 des'4-. | % 12
  r4 des'4-.\< r4 des'4-. | % 13
  r4 des'4-. r4 des'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 des'4-.\! r4 des'4-. | % 16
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
  \mark \default aes16-.\f c'16-. aes8-. bes4-. c'2 | % 25
  des'4-. c'4-. ees'16-. f'16-. ees'8-. f'4-. | % 26
  ees'4-. des'4-. bes4-. \tuplet 3/2 { c'8-. bes8-. ges8-. } | % 27
  ges4. f8-. ges4-. f4-. \breathe | % 28
  des'2\> ees'2 | % 29
  des'4-. \tuplet 3/2 { c'4-. ees'8-. } f'4-. des'4-. | % 30
  c'4-.^\markup { \italic "rit." } aes8-. c'4-. des'4. | % 31
  des'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Listen so no one sticks out: the tune should float and everyone else should support." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key aes \major \tempo "Andante" 4. = 36 \mark \default r4 aes2--\pp aes2-- aes4-- | % 1
  r4 aes2-- aes2-- aes4-- | % 2
  r4 bes2-- bes2-- bes4-- | % 3
  r4 bes2-- bes2-- bes4-- | % 4
  r4 des'2-- des'2-- des'4-- | % 5
  r4 c'2-- c'2-- c'4-- | % 6
  r4 bes2-- bes2-- bes4-- | % 7
  r4 c'2-- c'2-- c'4-- | % 8
  \break
  \key cis \major \mark \default R1*12/8 | % 9
  R1*12/8 | % 10
  R1*12/8 | % 11
  R1*12/8 | % 12
  R1*12/8 | % 13
  R1*12/8 | % 14
  R1*12/8 | % 15
  R1*12/8 | % 16
  \break
  \key aes \major \tempo "Più mosso" 4. = 38 \mark \default g'2.--\mp g'2.-- | % 17
  ees'2.-- des'4. ees'4. \breathe | % 18
  aes'2.-- aes'2.-- | % 19
  f'4. ees'4. f'2.-- \breathe | % 20
  f'2.--\< f'2.-- | % 21
  des'4. c'4. des'2.-- \breathe | % 22
  f'2.-- ees'4. des'4. | % 23
  ees'1.--\! | % 24
  \break
  \mark \default r4 c'2--\p c'2-- c'4-- | % 25
  r4 des'2-- des'2-- des'4-- | % 26
  r4 des'2-- des'2-- des'4-- | % 27
  r4 des'2-- des'2-- des'4-- | % 28
  r4 c'2--\> c'2-- c'4-- | % 29
  r4 bes2-- bes2-- bes4-- | % 30
  r4 bes2--^\markup { \italic "rit." } bes2-- bes4-- | % 31
  r4 c'2--\!\mp c'2-- c'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \minor \tempo "March" 4 = 108 \mark \default r4 c'4-.\mf r4 c'4-. | % 1
  r4 c'4-. r4 c'4-. | % 2
  r4 bes4-. r4 bes4-. | % 3
  r4 aes4-. r4 aes4-. | % 4
  r4 aes4-. r4 aes4-. | % 5
  r4 c'4-. r4 c'4-. | % 6
  r4 bes4-. r4 bes4-. | % 7
  r4 aes4-. r4 aes4-. | % 8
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
  \key f \minor \mark \default r4 f'4-.\f r4 f'4-. | % 17
  r4 f'4-. r4 f'4-. | % 18
  r4 f'4-. r4 f'4-. | % 19
  r4 g'4-. r4 g'4-. | % 20
  r4 aes'4-.\< r4 aes'4-. | % 21
  r4 aes'4-. r4 aes'4-. | % 22
  r4 bes'4-. r4 bes'4-. | % 23
  r4 g'4-.\! r4 g'4-. | % 24
  \break
  \mark \default aes4-.\ff aes8-. bes16-. c'16-. aes2 | % 25
  g4-. aes8-. bes4-. c'8-. aes4-. | % 26
  g4-. g8-. aes16-. bes16-. g2 | % 27
  f4-. g8-. aes4-. bes8-. g4-. | % 28
  des'4-.\> c'4-. c'2 \breathe | % 29
  bes4-. ees'4-. g'2 | % 30
  c'2.^\markup { \italic "rit." } g'4-. | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key cis \major \tempo "Andante" 4 = 72 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default cis'2.--\mp | % 9
  cis'2.-- | % 10
  cis'2.-- | % 11
  bis2.-- | % 12
  cis'2.--\< \breathe | % 13
  cis'2.-- | % 14
  cis'2.-- | % 15
  dis'2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default cis'2.--\mf | % 17
  cis'2.-- \breathe | % 18
  cis'2.-- | % 19
  bis2.-- | % 20
  cis'2.--\< | % 21
  cis'2.-- | % 22
  cis'2.-- \breathe | % 23
  dis'2.--\! | % 24
  \break
  \mark \default gis8\f fis16 eis16 fis4 eis4 | % 25
  eis4 fis8. eis16 fis4 | % 26
  fis2. | % 27
  gis4 bis4. cis'8 \breathe | % 28
  cis'4\> dis'8 bis16 cis'16 bis4 | % 29
  ais4 bis4 ais8 bis8 | % 30
  bis4^\markup { \italic "rit." } cis'2 | % 31
  cis'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ees \major \tempo "Allegretto" 4 = 88 \mark \default r4 g'2--\mp g'4-- | % 1
  r4 f'2-- f'4-- | % 2
  r4 ees'2-- ees'4-- | % 3
  r4 ees'2-- ees'4-- | % 4
  r4 ees'2-- ees'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 g'4-. r4 g'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  r4 ees'4-. r4 ees'4-. | % 12
  r4 ees'4-.\< r4 ees'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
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
  \mark \default bes8-.\f aes8-. g16-. aes16-. c'16-. d'16-. ees'2 | % 25
  f'2 aes'4. g'8-. | % 26
  g'4. ees'8-. g'2 | % 27
  aes'2. g'4-. \breathe | % 28
  ees'4-.\> ees'4-. c'8-. c'8-. d'4-. | % 29
  \tuplet 3/2 { c'4-. ees'8-. } f'4-. ees'2 | % 30
  d'2^\markup { \italic "rit." } d'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Medium swing" 4 = 108 \mark \default r4 c''4-.\mf r4 c''4-. | % 1
  b'4.-- b'8-. r2 | % 2
  r4 c''4-. r4 c''4-. | % 3
  bes'4.-- bes'8-. r2 | % 4
  r4 aes'4-. r4 aes'4-. | % 5
  g'4.-- g'8-. r2 | % 6
  r4 f'4-. r4 f'4-. | % 7
  ees'4.-- ees'8-. r2 | % 8
  \break
  \key ees \major \mark \default r4 g'4-.\mp r4 g'4-. | % 9
  aes'4.-- aes'8-. r2 | % 10
  r4 aes'4-. r4 aes'4-. | % 11
  g'4.-- g'8-. r2 | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  bes'4.-- bes'8-. r2 | % 14
  r4 g'4-. r4 g'4-. | % 15
  g'4.--\! g'8-. r2 | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 116 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ees'4\mf c'2 ees'4 | % 25
  c'1 | % 26
  d'4 bes2 d'4 | % 27
  bes1 | % 28
  aes8\> c'4 ees'8 g'2 | % 29
  f'8 ees'4 ees'8 d'2 \breathe | % 30
  g'2.^\markup { \italic "rit." } d'4 | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Bossa nova" 4 = 112 \mark \default r8 ees'8-.\mf r8 ees'8-. r8 ees'8-. r8 ees'8-. | % 1
  r8 ees'8-. r8 ees'8-. r4 ees'4-. | % 2
  r8 ees'8-. r8 ees'8-. r8 ees'8-. r8 ees'8-. | % 3
  r8 c'8-. r8 c'8-. r4 c'4-. | % 4
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 5
  r8 bes8-. r8 bes8-. r4 bes4-. | % 6
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 7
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
  \key aes \major \mark \default \tuplet 3/2 { bes'8-. f'8-. g'8-. } bes'4-. aes'2 | % 17
  bes'4-. g'4-. ees'4-. des'8-. f'8-. | % 18
  \tuplet 3/2 { des''8-. aes'8-. bes'8-. } des''4-. c''2 | % 19
  des''4-. bes'4-. g'4-. f'8-. aes'8-. | % 20
  \tuplet 3/2 { bes'8-.\< f'8-. g'8-. } bes'4-. aes'4-. aes'4-. \breathe | % 21
  bes'4-. g'4-. ees'4-. des'8-. f'8-. | % 22
  f'4. ees'8-. des'2 | % 23
  ees'1\! | % 24
  \break
  \mark \default r8 aes8-.\f r8 aes8-. r8 aes8-. r8 aes8-. | % 25
  r8 g8-. r8 g8-. r4 g4-. | % 26
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 27
  r8 aes8-. r8 aes8-. r4 aes4-. | % 28
  r8 aes8-.\> r8 aes8-. r8 aes8-. r8 aes8-. | % 29
  r8 bes8-. r8 bes8-. r4 bes4-. | % 30
  r8 bes8-.^\markup { \italic "rit." } r8 bes8-. r8 bes8-. r8 bes8-. | % 31
  r8 c'8-.\!\mp r8 c'8-. r4 c'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Straight eighths" 4 = 128 \mark \default r4 g'4->\mf r4 g'4-> | % 1
  r4 g'4-> r4 g'4-> | % 2
  r4 aes'4-> r4 aes'4-> | % 3
  r4 aes'4-> r4 aes'8-> aes'8-> | % 4
  r4 aes'4-> r4 aes'4-> | % 5
  r4 aes'4-> r4 aes'4-> | % 6
  r4 aes'4-> r4 aes'4-> | % 7
  r4 g'4-> r4 g'8-> g'8-> | % 8
  \break
  \time 3/4 \key c \minor \tempo "Tempo" 4 = 128 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \key ees \major \tempo "Più mosso" 4 = 138 \mark \default r4 g'4->\f r4 g'4-> | % 17
  r4 aes'4-> r4 aes'4-> | % 18
  r4 g'4-> r4 g'4-> | % 19
  r4 g'4-> r4 g'8-> g'8-> | % 20
  r4 aes'4->\< r4 aes'4-> | % 21
  r4 aes'4-> r4 aes'4-> | % 22
  r4 g'4-> r4 g'4-> | % 23
  r4 aes'4->\! r4 aes'8-> aes'8-> | % 24
  \break
  \mark \default g'2->\ff bes'4 aes'4 | % 25
  c''4-> bes'4 g'2 | % 26
  aes'2-> c''4 bes'4 | % 27
  d''4-> c''4 aes'2 | % 28
  c'4->\> c'4 bes8. bes16 bes4 | % 29
  aes4-> bes4 d'8. ees'16 f'4 \breathe | % 30
  bes2.->^\markup { \italic "rit." } f'4 | % 31
  ees'1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \minor \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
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
  \mark \default bes1--\mf | % 17
  c'1-- | % 18
  bes1-- | % 19
  c'1-- \breathe | % 20
  des'1--\< | % 21
  bes1-- | % 22
  bes1-- | % 23
  c'1--\! \breathe | % 24
  \break
  \mark \default bes2\f aes4 aes4 | % 25
  aes8. f16 ges4 aes2 | % 26
  ges2 ges8 bes8 aes4 | % 27
  a2 \breathe f2 | % 28
  f4\> f8 bes4 ges8 bes4 | % 29
  bes4. bes8 c'2 | % 30
  c'16^\markup { \italic "rit." } des'16 f'8 des'4 bes2 \breathe | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key cis \major \tempo "Alla marcia" 4 = 100 \mark \default r8 gis'8-.\mf r8 gis'8-. | % 1
  r8 gis'8-. r8 gis'8-. | % 2
  r8 gis'8-. r8 gis'8-. | % 3
  r8 gis'8-. r8 gis'8-. | % 4
  r8 gis'8-. r8 gis'8-. | % 5
  r8 gis'8-. r8 gis'8-. | % 6
  r8 fis'8-. r8 fis'8-. | % 7
  r8 eis'8-. r8 eis'8-. | % 8
  \break
  \key f \major \mark \default r8 c'8-.\f r8 c'8-. | % 9
  r8 bes8-. r8 bes8-. | % 10
  r8 bes8-. r8 bes8-. | % 11
  r8 bes8-. r8 bes8-. | % 12
  r8 c'8-.\< r8 c'8-. | % 13
  r8 f'8-. r8 f'8-. | % 14
  r8 f'8-. r8 f'8-. | % 15
  r8 f'8-.\! r8 f'8-. | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 108 \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default r8 f'8-.\ff r8 f'8-. | % 25
  r8 ges'8-. r8 ges'8-. | % 26
  r8 f'8-. r8 f'8-. | % 27
  r8 ges'8-. r8 ges'8-. | % 28
  r8 f'8-.\> r8 f'8-. | % 29
  r8 ees'8-. r8 ees'8-. | % 30
  r8 ees'8-.^\markup { \italic "rit." } r8 ees'8-. | % 31
  r8 f'8-.\!\mp r8 f'8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 84 \mark \default r4 ees'2--\mp ees'4-- | % 1
  r4 ees'2-- ees'4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 bes2-- bes4-- | % 4
  r4 g2-- g4-- | % 5
  r4 g2-- g4-- | % 6
  r4 aes2-- aes4-- | % 7
  r4 f2-- f4-- | % 8
  \break
  \mark \default r4 ees'4-. r4 ees'4-. | % 9
  r4 ees'4-. r4 ees'4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 f4-.\! r4 f4-. | % 16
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
  \mark \default ees'4-.\f c'8-. d'8-. bes4-. c'4-. | % 25
  c'2 ees'2 | % 26
  ees'4. g'8-. f'4-. d'4-. | % 27
  d'4-. bes8-. aes4-. aes8-. aes4-. \breathe | % 28
  ees'4-.\> \tuplet 3/2 { f'4-. ees'8-. } f'4-. ees'4-. | % 29
  ees'4. f'8-. g'4-. g'4-. | % 30
  f'4-.^\markup { \italic "rit." } ees'8.-. d'16-. ees'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key f \minor \tempo "Jig tempo" 4. = 44 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \key c \minor \mark \default g'4.\mp g'4. g'4. g'4. | % 9
  g'4. g'4. g'4. g'4. \breathe | % 10
  g'4. g'4. g'4. g'4. | % 11
  g'4. g'4. g'4. g'4. \breathe | % 12
  f'4.\< f'4. f'4. f'4. | % 13
  ees'4. ees'4. ees'4. ees'4. \breathe | % 14
  f'2. f'2. | % 15
  ees'1.\! | % 16
  \break
  \key f \minor \tempo "Più mosso" 4. = 47 \mark \default r8 g8-.\f g8-. r8 g8-. g8-. r2. | % 17
  r8 g8-. g8-. r8 g8-. g8-. r2. | % 18
  r8 g8-. g8-. r8 g8-. g8-. r2. | % 19
  r8 g8-. g8-. r8 g8-. g8-. r2. | % 20
  r8 c'8-.\< c'8-. r8 c'8-. c'8-. r2. | % 21
  r8 bes8-. bes8-. r8 bes8-. bes8-. r2. | % 22
  r8 bes8-. bes8-. r8 bes8-. bes8-. r2. | % 23
  r8 g8-.\! g8-. r8 g8-. g8-. r2. | % 24
  \break
  \mark \default c'4.\mf des'4. c'4. bes4. | % 25
  c'8 e'4 e'4 des'4. bes2 | % 26
  des'4. ees'4. des'4. c'4. \breathe | % 27
  bes8 des'4 des'4 c'4. aes2 | % 28
  des'2.\> c'2. | % 29
  bes2. \breathe g'2. | % 30
  c'2.^\markup { \italic "rit." } g'2. | % 31
  f'1.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key des \major \tempo "Easy swing" 4 = 108 \mark \default r4 aes4-.\mf r4 aes4-. | % 1
  aes4.-- aes8-. r2 | % 2
  r4 c'4-. r4 c'4-. | % 3
  f'4.-- f'8-. r2 | % 4
  r4 f'4-. r4 f'4-. | % 5
  ees'4.-- ees'8-. r2 | % 6
  r4 c'4-. r4 c'4-. | % 7
  des'4.-- des'8-. r2 | % 8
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
  \key cis \major \mark \default ais'4\f gis'4 fis'2 | % 17
  eis'8. gis'16 bis'4 gis'2 | % 18
  bis'4 ais'4 gis'2 | % 19
  fis'8. ais'16 cis''4 ais'2 | % 20
  cis'2\< bis4 ais4 \breathe | % 21
  gis2 bis8 dis'8 bis4 | % 22
  ais4 cis'4 fis'2 | % 23
  gis1\! | % 24
  \break
  \mark \default r4 gis4-.\mf r4 gis4-. | % 25
  gis4.-- gis8-. r2 | % 26
  r4 bis4-. r4 bis4-. | % 27
  eis'4.-- eis'8-. r2 | % 28
  r4 fis'4-.\> r4 fis'4-. | % 29
  fis'4.-- fis'8-. r2 | % 30
  r4 gis'4-.^\markup { \italic "rit." } r4 gis'4-. | % 31
  eis'4.--\!\mp eis'8-. r2 | % 32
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
  \mark \default ees'1~--\mp ees'4 | % 9
  f'1~-- f'4 | % 10
  f'1~-- f'4 \breathe | % 11
  ees'1~-- ees'4 | % 12
  c'1~--\< c'4 | % 13
  c'1~-- c'4 \breathe | % 14
  des'1~-- des'4 | % 15
  bes1~--\! bes4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default ees'1~--\mf ees'4 \breathe | % 17
  f'1~-- f'4 | % 18
  f'1~-- f'4 | % 19
  ees'1~-- ees'4 \breathe | % 20
  c'1~--\< c'4 | % 21
  c'1~-- c'4 | % 22
  des'1~-- des'4 \breathe | % 23
  bes1~--\! bes4 | % 24
  \break
  \mark \default c''4\f bes'4 g'4 f'4 ees'4 | % 25
  f'4 f'8 ees'16 g'16 f'4 g'2 \breathe | % 26
  aes'4. c''8 des''4 f''2 | % 27
  ees''4. g''8 f''4 des''2 | % 28
  c''8\> des''8 bes'4 c''4 des''2 \breathe | % 29
  c''2 aes'2. | % 30
  g'2^\markup { \italic "rit." } g'2. | % 31
  aes'1~\!\mp aes'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Moderato" 4 = 90 \mark \default r4 c'2--\mp c'4-- | % 1
  r4 des'2-- des'4-- | % 2
  r4 ees'2-- ees'4-- | % 3
  r4 e'2-- e'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 des'2-- des'4-- | % 6
  r4 g'2-- g'4-- | % 7
  r4 g'2-- g'4-- | % 8
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 9
  r4 des'4-. r4 des'4-. | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 des'4-. r4 des'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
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
  \mark \default f4-.\f f8-. g4-. f4. | % 25
  f8-. aes4-. g8-. aes2 | % 26
  bes4-. aes8-. bes4-. c'8-. bes4-. | % 27
  c'4-. e'4-. f'8.-. aes'16-. g'4-. \breathe | % 28
  c'8-.\> des'8-. f'4-. g'2 | % 29
  \tuplet 3/2 { f'4-. g'8-. } f'4-. aes'2 | % 30
  g'4-.^\markup { \italic "rit." } g'4-. f'4-. e'8-. f'8-. | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro maestoso" 2 = 54 \mark \default g'4\f g'4 g'2 | % 1
  g'4 g'4 g'2 | % 2
  g'4 g'4 g'2 | % 3
  g'4. g'4 g'4. | % 4
  g'2 g'2 \breathe | % 5
  g'4 g'4 g'2 | % 6
  f'4 f'2 f'4 | % 7
  ees'1 | % 8
  \break
  \key ees \major \mark \default g'4--\mp g'2-- g'4-- | % 9
  aes'4-- aes'2-- \breathe aes'4-- | % 10
  aes'4-- aes'2-- aes'4-- | % 11
  g'4-- g'2-- g'4-- | % 12
  g'4--\< g'2-- g'4-- | % 13
  aes'4-- aes'2-- aes'4-- | % 14
  g'4-- g'2-- \breathe g'4-- | % 15
  g'4--\! g'2-- g'4-- | % 16
  \break
  \key c \minor \tempo "Più mosso" 2 = 58 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r4 c''4-.\ff r4 c''4-. | % 25
  r4 c''4-. r4 c''4-. | % 26
  r4 bes'4-. r4 bes'4-. | % 27
  r4 g'4-. r4 g'4-. | % 28
  r4 aes'4-.\> r4 aes'4-. | % 29
  r4 f'4-. r4 f'4-. | % 30
  r4 f'4-.^\markup { \italic "rit." } r4 f'4-. | % 31
  r4 ees'4-.\!\mp r4 ees'4-. | % 32
 \bar "|." } }
 } }

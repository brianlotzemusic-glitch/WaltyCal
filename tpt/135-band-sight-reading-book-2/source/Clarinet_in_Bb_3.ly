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

\bookpart {  \header { title = "No. 1" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \major \tempo "Easy swing" 4 = 126 \mark \default r4 b'4-.\mf r4 b'4-. | % 1
  gis'4.-- gis'8-. r2 | % 2
  r4 gis'4-. r4 gis'4-. | % 3
  fis'4.-- fis'8-. r2 | % 4
  r4 gis'4-. r4 gis'4-. | % 5
  gis'4.-- gis'8-. r2 | % 6
  r4 fis'4-. r4 fis'4-. | % 7
  fis'4.-- fis'8-. r2 | % 8
  \break
  \key e \major \mark \default r4 b4-.\mp r4 b4-. | % 9
  cis'4.-- cis'8-. r2 | % 10
  r4 cis'4-. r4 cis'4-. | % 11
  e'4.-- e'8-. r2 | % 12
  r4 cis'4-.\< r4 cis'4-. | % 13
  cis'4.-- cis'8-. r2 | % 14
  r4 b4-. r4 b4-. | % 15
  b4.--\! b8-. r2 | % 16
  \break
  \key b \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r4 gis'4-.\mf r4 gis'4-. | % 25
  fis'4.-- fis'8-. r2 | % 26
  r4 fis'4-. r4 fis'4-. | % 27
  fis'4.-- fis'8-. r2 | % 28
  r4 dis'4-.\> r4 dis'4-. | % 29
  e'4.-- e'8-. r2 | % 30
  r4 fis'4-.^\markup { \italic "rit." } r4 fis'4-. | % 31
  fis'4.--\!\mp fis'8-. r2 | % 32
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
  \mark \default r4 a4-.\mf a4-. | % 9
  r4 a4-. a4-. | % 10
  r4 b4-. b4-. | % 11
  r4 g4-. g4-. | % 12
  r4 fis4-.\< fis4-. | % 13
  r4 g4-. g4-. | % 14
  r4 a4-. a4-. | % 15
  r4 a4-.\! a4-. | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default a4 g2 | % 25
  fis2. | % 26
  b2 a4 | % 27
  g2. | % 28
  b2\> a4 | % 29
  g2 \breathe e'4 | % 30
  a2^\markup { \italic "rit." } e'4 | % 31
  d'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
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
  \mark \default e2.\f | % 25
  e4 fis8 e4 g8 \breathe | % 26
  fis4 g4. a8 | % 27
  b2. | % 28
  c'4\> b8 a8 b4 \breathe | % 29
  c'4 d'8 e'4 e'8 | % 30
  fis'4^\markup { \italic "rit." } g'8 e'16 dis'16 fis'4 | % 31
  e'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \major \tempo "Allegro maestoso" 2 = 52 \mark \default e'4\f e'4 e'4 e'4 | % 1
  e'2 e'2 | % 2
  e'4 e'4 e'2 | % 3
  e'2 \breathe e'2 | % 4
  fis'2. fis'4 | % 5
  fis'2 fis'2 | % 6
  fis'4. fis'4 fis'4. \breathe | % 7
  gis'1 | % 8
  \break
  \key b \major \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key e \major \tempo "Più mosso" 2 = 56 \mark \default cis'2.-> b4 | % 17
  cis'4-> e'8 e'4 dis'4. | % 18
  dis'2.-> cis'4 | % 19
  b4-> dis'8 dis'4 cis'4. \breathe | % 20
  cis'2.->\< b4 | % 21
  cis'4-> e'8 e'4 dis'4. | % 22
  cis'4-> b8 b4 a4. | % 23
  b1->\! | % 24
  \break
  \mark \default r4 e'4-.\ff r4 e'4-. | % 25
  r4 e'4-. r4 e'4-. | % 26
  r4 dis'4-. r4 dis'4-. | % 27
  r4 e'4-. r4 e'4-. | % 28
  r4 e'4-.\> r4 e'4-. | % 29
  r4 fis'4-. r4 fis'4-. | % 30
  r4 fis'4-.^\markup { \italic "rit." } r4 fis'4-. | % 31
  r4 gis'4-.\!\mp r4 gis'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key cis \minor \tempo "Allegretto" 4 = 86 \mark \default r4 e'2--\mp e'4-- | % 1
  r4 e'2-- e'4-- | % 2
  r4 fis'2-- fis'4-- | % 3
  r4 dis'2-- dis'4-- | % 4
  r4 e'2-- e'4-- | % 5
  r4 e'2-- e'4-- | % 6
  r4 fis'2-- fis'4-- | % 7
  r4 dis'2-- dis'4-- | % 8
  \break
  \mark \default r4 e'4-. r4 e'4-. | % 9
  r4 e'4-. r4 e'4-. | % 10
  r4 fis'4-. r4 fis'4-. | % 11
  r4 dis'4-. r4 dis'4-. | % 12
  r4 e'4-.\< r4 e'4-. | % 13
  r4 e'4-. r4 e'4-. | % 14
  r4 fis'4-. r4 fis'4-. | % 15
  r4 dis'4-.\! r4 dis'4-. | % 16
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
  \mark \default gis4.\f b8-. b4-. a4-. | % 25
  a4-. b8-. a16-. b16-. a2 | % 26
  a2 gis2 \breathe | % 27
  gis8-. a16-. cis'16-. dis'4-. e'2 | % 28
  e'8.-.\> gis'16-. gis'4-. fis'2 | % 29
  fis'8-. fis'8-. a'8-. fis'8-. e'2 \breathe | % 30
  dis'8.-.^\markup { \italic "rit." } bis16-. dis'4-. cis'2 | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Latin groove" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'8-.\mp g'16-. fis'16-. e'4-. g'2 | % 9
  fis'4-. a'4-. fis'4-. fis'4-. | % 10
  fis'8-. fis'16-. e'16-. d'4-. fis'2 | % 11
  e'8-. g'4-. e'8-. e'2 \breathe | % 12
  g'8-.\< g'16-. a'16-. b'4-. g'2 | % 13
  a'8-. a'16-. b'16-. c''4-. a'2 | % 14
  b'2 b'4-. c''4-. | % 15
  d''1\! | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default r8 b8-.\mf r8 b8-. r8 b8-. r8 b8-. | % 17
  r8 e'8-. r8 e'8-. r4 e'4-. | % 18
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 19
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 20
  r8 g'8-.\< r8 g'8-. r8 g'8-. r8 g'8-. | % 21
  r8 g'8-. r8 g'8-. r4 g'4-. | % 22
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 23
  r8 fis'8-.\! r8 fis'8-. r4 fis'4-. | % 24
  \break
  \mark \default g8-.\f g16-. a16-. b4-. g2 | % 25
  a4-. fis4-. a4-. a4-. | % 26
  fis4-. fis8-. g8-. a4-. fis4-. | % 27
  g4-. e4-. g4-. g4-. \breathe | % 28
  e'2\> d'4-. d'4-. | % 29
  c'2 b4-. a4-. | % 30
  d'2.^\markup { \italic "rit." } a4-. | % 31
  g1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \major \tempo "Rock" 4 = 118 \mark \default r4 e'4->\mf r4 e'4-> | % 1
  r4 e'4-> r4 e'4-> | % 2
  r4 e'4-> r4 e'4-> | % 3
  r4 e'4-> r4 e'8-> e'8-> | % 4
  r4 e'4-> r4 e'4-> | % 5
  r4 e'4-> r4 e'4-> | % 6
  r4 e'4-> r4 e'4-> | % 7
  r4 cis'4-> r4 cis'8-> cis'8-> | % 8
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
  \key a \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r4 cis'4->\ff r4 cis'4-> | % 25
  r4 b4-> r4 b4-> | % 26
  r4 b4-> r4 b4-> | % 27
  r4 b4-> r4 b8-> b8-> | % 28
  r4 a4->\> r4 a4-> | % 29
  r4 b4-> r4 b4-> | % 30
  r4 b4->^\markup { \italic "rit." } r4 b4-> | % 31
  r4 cis'4->\!\mp r4 cis'8-> cis'8-> | % 32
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
  \mark \default fis'4.\f d'8 d'2 | % 25
  d'8 e'16 d'16 d'4 e'2 | % 26
  e'2 \breathe fis'8 e'8 d'4 | % 27
  e'2 gis'4. e'8 | % 28
  fis'8\> a'8 b'8 gis'8 b'2 \breathe | % 29
  b'8 cis''4 b'8 gis'2 | % 30
  gis'2^\markup { \italic "rit." } fis'8 d'8 fis'4 | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \minor \tempo "Moderato" 4 = 84 \mark \default r4 fis2--\mp fis4-- | % 1
  r4 g2-- g4-- | % 2
  r4 a2-- a4-- | % 3
  r4 ais2-- ais4-- | % 4
  r4 b2-- b4-- | % 5
  r4 b2-- b4-- | % 6
  r4 a2-- a4-- | % 7
  r4 ais2-- ais4-- | % 8
  \break
  \mark \default r4 fis4-. r4 fis4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 ais4-. r4 ais4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 b4-. r4 b4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 ais4-.\! r4 ais4-. | % 16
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
  \mark \default d'4.\f e'8-. cis'2 | % 25
  b4-. d'4-. fis'4. e'8-. | % 26
  e'2 d'4-. b4-. \breathe | % 27
  cis'4-. ais4-. b8-. d'16-. b16-. g4-. | % 28
  d'4-.\> b4-. d'8.-. e'16-. fis'4-. | % 29
  e'16-. g'16-. a'8-. g'4-. fis'2 \breathe | % 30
  fis'4.^\markup { \italic "rit." } d'8-. b2 | % 31
  b1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Allegro moderato" 4 = 106 \mark \default b4--\mf b2-- b4-- | % 1
  cis'4-- cis'2-- cis'4-- | % 2
  cis'4-- cis'2-- cis'4-- | % 3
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
  \key e \major \tempo "Più mosso" 4 = 114 \mark \default cis'4-. cis'8.-. dis'16-. cis'2 | % 17
  e'16-. fis'16-. dis'8-. fis'4-. e'2 | % 18
  dis'4-. dis'8.-. e'16-. dis'2 | % 19
  dis'16-. e'16-. cis'8-. e'4-. dis'2 \breathe | % 20
  cis'4-.\< cis'8.-. dis'16-. cis'2 | % 21
  e'16-. fis'16-. dis'8-. fis'4-. e'2 | % 22
  cis'4-. b8.-. b16-. a2 | % 23
  b1\! \breathe | % 24
  \break
  \mark \default e'1--\f | % 25
  e'1-- | % 26
  e'1-- | % 27
  e'1-- \breathe | % 28
  e'1--\> | % 29
  fis'1-- | % 30
  fis'1--^\markup { \italic "rit." } | % 31
  gis'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key gis \minor \tempo "Moderato" 2 = 48 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \key b \major \mark \default fis'2.->\mp dis'4 | % 9
  b4-> dis'2. | % 10
  e'2-> cis'2 \breathe | % 11
  ais2-> cis'2 | % 12
  dis'2->\< b2 | % 13
  gis2-> b2 \breathe | % 14
  dis'2.-> e'4 | % 15
  fis'1->\! | % 16
  \break
  \key gis \minor \mark \default b1--\f \breathe | % 17
  cis'1-- | % 18
  cis'1-- | % 19
  b1-- \breathe | % 20
  b1--\< | % 21
  cis'1-- | % 22
  cis'1-- \breathe | % 23
  ais1--\! | % 24
  \break
  \mark \default gis2->\ff e4 gis4 | % 25
  b4-> ais4 b2 \breathe | % 26
  ais4-> fis4 ais2 | % 27
  cis'2-> b4. cis'8 | % 28
  e'2.->\> dis'4 \breathe | % 29
  cis'2.-> ais4 | % 30
  dis'2.->^\markup { \italic "rit." } ais4 | % 31
  gis1->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \major \tempo "Andante" 4 = 58 \mark \default r4 a2--\p a4-- | % 1
  r4 a2-- a4-- | % 2
  r4 a2-- a4-- | % 3
  r4 a2-- a4-- | % 4
  r4 a2-- a4-- | % 5
  r4 a2-- a4-- | % 6
  r4 a2-- a4-- | % 7
  r4 a2-- a4-- | % 8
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
  \tempo "Più mosso" 4 = 62 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default a2.\mf a4 | % 25
  a2. a4 \breathe | % 26
  a2. a4 | % 27
  a2. a4 \breathe | % 28
  b2\> b4 b4 | % 29
  b2 b4 b4 \breathe | % 30
  a2.^\markup { \italic "rit." } a4 | % 31
  a1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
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
  \mark \default e'4\f \tuplet 3/2 { dis'4 e'8 } fis'4 e'4 | % 25
  dis'4 e'8 dis'4 dis'4. \breathe | % 26
  e'4 dis'4 dis'4 fis'4 | % 27
  gis'2 \tuplet 3/2 { e'4 fis'8 } b'4 \breathe | % 28
  cis''4\> dis''4 cis''8 a'16 b'16 a'4 | % 29
  b'2 dis''2 \breathe | % 30
  dis''2^\markup { \italic "rit." } e''2 | % 31
  e''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \minor \tempo "Straight eighths" 4 = 124 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key e \major \mark \default r4 b4->\mp r4 b4-> | % 9
  r4 b4-> r4 b4-> | % 10
  r4 b4-> r4 b4-> | % 11
  r4 gis4-> r4 gis8-> gis8-> | % 12
  r4 cis'4->\< r4 cis'4-> | % 13
  r4 cis'4-> r4 cis'4-> | % 14
  r4 gis4-> r4 gis4-> | % 15
  r4 gis4->\! r4 gis8-> gis8-> | % 16
  \break
  \key cis \minor \tempo "Più mosso" 4 = 133 \mark \default r4 gis4->\f r4 gis4-> | % 17
  r4 gis4-> r4 gis4-> | % 18
  r4 a4-> r4 a4-> | % 19
  r4 a4-> r4 a8-> a8-> | % 20
  r4 b4->\< r4 b4-> | % 21
  r4 b4-> r4 b4-> | % 22
  r4 cis'4-> r4 cis'4-> | % 23
  r4 bis4->\! r4 bis8-> bis8-> | % 24
  \break
  \mark \default \tuplet 3/2 { gis'8->\ff gis'8 e'8 } gis'4 gis'2 | % 25
  a'4.-> b'8 a'4 gis'4 | % 26
  \tuplet 3/2 { fis'8-> fis'8 dis'8 } fis'4 fis'2 | % 27
  gis'8.-> a'16 gis'4 fis'2 | % 28
  a'2->\> a'4 gis'4 \breathe | % 29
  fis''2-> e''4 dis''4 | % 30
  gis'2.->^\markup { \italic "rit." } dis''4 | % 31
  cis''1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \minor \tempo "Moderato" 4 = 86 \mark \default r4 cis'2--\mp cis'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 e'2-- e'4-- | % 3
  r4 eis'2-- eis'4-- | % 4
  r4 fis'2-- fis'4-- | % 5
  r4 fis'2-- fis'4-- | % 6
  r4 gis'2-- gis'4-- | % 7
  r4 gis'2-- gis'4-- | % 8
  \break
  \mark \default r4 cis'4-. r4 cis'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 eis'4-. r4 eis'4-. | % 12
  r4 fis'4-.\< r4 fis'4-. | % 13
  r4 fis'4-. r4 fis'4-. | % 14
  r4 gis'4-. r4 gis'4-. | % 15
  r4 gis'4-.\! r4 gis'4-. | % 16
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
  \mark \default a4-.\f fis4-. gis4-. b4-. | % 25
  b8.-. gis16-. fis4-. fis2 | % 26
  gis4-. fis4-. fis2 | % 27
  gis8-. a16-. cis'16-. d'4-. eis'2 \breathe | % 28
  fis'2\> e'4. fis'8-. | % 29
  \tuplet 3/2 { fis'4-. gis'8-. } fis'4-. e'2 | % 30
  eis'16-.^\markup { \italic "rit." } fis'16-. eis'8-. d'4-. eis'2 | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key b \major \tempo "Alla marcia" 4 = 106 \mark \default r8 fis'8-.\mf r8 fis'8-. | % 1
  r8 fis'8-. r8 fis'8-. | % 2
  r8 gis'8-. r8 gis'8-. | % 3
  r8 e'8-. r8 e'8-. | % 4
  r8 dis'8-. r8 dis'8-. | % 5
  r8 cis'8-. r8 cis'8-. | % 6
  r8 cis'8-. r8 cis'8-. | % 7
  r8 dis'8-. r8 dis'8-. | % 8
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
  \tempo "Più mosso" 4 = 114 \mark \default r8 ais8-.\f r8 ais8-. | % 17
  r8 b8-. r8 b8-. | % 18
  r8 b8-. r8 b8-. | % 19
  r8 b8-. r8 b8-. | % 20
  r8 gis8-.\< r8 gis8-. | % 21
  r8 gis8-. r8 gis8-. | % 22
  r8 gis8-. r8 gis8-. | % 23
  r8 ais8-.\! r8 ais8-. | % 24
  \break
  \mark \default fis'8.-.\ff gis'16-. fis'4-. \breathe | % 25
  ais'4. fis'8-. | % 26
  e'8-. fis'8-. e'4-. | % 27
  gis'4. e'8-. | % 28
  gis8-.\> b8-. dis'8-. fis'8-. | % 29
  e'8-. dis'8-. dis'8-. cis'8-. | % 30
  cis'2^\markup { \italic "rit." } | % 31
  b2\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Vivace" 4 = 110 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key b \major \mark \default fis'8-.\mp gis'8-. ais'8-. gis'8-. fis'2 | % 9
  e'4-. fis'4-. \tuplet 3/2 { e'8-. fis'8-. gis'8-. } ais'4-. | % 10
  e'8-. fis'4-. gis'4-. fis'4-. e'8-. | % 11
  dis'4-. e'4-. dis'4-. \tuplet 3/2 { e'8-. fis'8-. gis'8-. } | % 12
  fis'8-.\< e'8-. dis'8-. e'8-. fis'2 \breathe | % 13
  gis'8-. fis'8-. e'8-. fis'8-. gis'2 | % 14
  gis'8.-. fis'16-. fis'4-. e'2 | % 15
  fis'1\! | % 16
  \break
  \key fis \major \mark \default ais4--\mf ais2-- ais4-- | % 17
  b4-- b2-- \breathe b4-- | % 18
  cis'4-- cis'2-- cis'4-- | % 19
  cis'4-- cis'2-- cis'4-- | % 20
  b4--\< b2-- b4-- | % 21
  b4-- b2-- b4-- \breathe | % 22
  b4-- b2-- b4-- | % 23
  cis'4--\! cis'2-- cis'4-- | % 24
  \break
  \mark \default cis'8-.\f b8-. ais8-. b8-. cis'2 | % 25
  dis'4-. cis'4-. \tuplet 3/2 { dis'8-. cis'8-. b8-. } ais4-. | % 26
  dis'4-. cis'8-. b4-. cis'8-. dis'4-. \breathe | % 27
  eis'4-. dis'4-. \tuplet 3/2 { eis'8-. dis'8-. cis'8-. } b4-. | % 28
  dis'8.-.\> dis'16-. cis'4-. cis'2 | % 29
  b8.-. ais16-. ais4-. gis2 | % 30
  cis'2.^\markup { \italic "rit." } gis4-. | % 31
  fis'1\!\mp | % 32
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
  \mark \default cis'2.--\mp | % 9
  b2.-- | % 10
  a2.-- | % 11
  gis2.-- \breathe | % 12
  fis2.--\< | % 13
  e2.-- | % 14
  fis2.-- | % 15
  gis2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default cis'2.--\mf | % 17
  b2.-- | % 18
  a2.-- | % 19
  gis2.-- \breathe | % 20
  fis2.--\< | % 21
  e2.-- | % 22
  fis2.-- | % 23
  gis2.--\! \breathe | % 24
  \break
  \mark \default cis'2\f a8 fis8 | % 25
  gis8 gis16 b16 a4 a4 | % 26
  a8. b16 a4 gis4 | % 27
  gis4 b4 b8 b8 \breathe | % 28
  a4\> b4 cis'4 | % 29
  cis'2 d'8 cis'8 | % 30
  b2^\markup { \italic "rit." } a8 b8 | % 31
  a2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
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
  \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default d'4-.\f cis'4-. cis'4. b8-. | % 25
  b16-. a16-. b8-. d'4-. e'2 | % 26
  e'8-. d'8-. cis'8-. cis'8-. a2 \breathe | % 27
  ais2 b2 | % 28
  \tuplet 3/2 { d'4-.\> e'8-. } fis'4-. g'2 | % 29
  g'2 \tuplet 3/2 { a'4-. g'8-. } a'4-. \breathe | % 30
  ais'2.^\markup { \italic "rit." } cis''4-. | % 31
  b'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key b \major \tempo "Tempo di valse" 4 = 108 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key fis \major \mark \default r4 cis'4-.\mf cis'4-. | % 9
  r4 cis'4-. cis'4-. | % 10
  r4 cis'4-. cis'4-. | % 11
  r4 ais4-. ais4-. | % 12
  r4 ais4-.\< ais4-. | % 13
  r4 cis'4-. cis'4-. | % 14
  r4 ais4-. ais4-. | % 15
  r4 ais4-.\! ais4-. | % 16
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
  \mark \default fis'2\mf e'8 fis'8 | % 25
  dis'4 fis'2 | % 26
  ais'4 gis'4 ais'4 | % 27
  fis'4 ais'2 | % 28
  gis2\> cis'8 fis'8 | % 29
  e'2 \breathe dis'8 cis'8 | % 30
  fis'2^\markup { \italic "rit." } cis'4 | % 31
  b2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \minor \tempo "Driving rock" 4 = 112 \mark \default r4 cis''4->\mf r4 cis''4-> | % 1
  r4 a'4-> r4 a'4-> | % 2
  r4 a'4-> r4 a'4-> | % 3
  r4 gis'4-> r4 gis'8-> gis'8-> | % 4
  r4 gis'4-> r4 gis'4-> | % 5
  r4 fis'4-> r4 fis'4-> | % 6
  r4 dis'4-> r4 dis'4-> | % 7
  r4 e'4-> r4 e'8-> e'8-> | % 8
  \break
  \key e \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key cis \minor \mark \default r4 e'4->\f r4 e'4-> | % 17
  r4 dis'4-> r4 dis'4-> | % 18
  r4 fis'4-> r4 fis'4-> | % 19
  r4 e'4-> r4 e'8-> e'8-> | % 20
  r4 e'4->\< r4 e'4-> | % 21
  r4 dis'4-> r4 dis'4-> | % 22
  r4 fis'4-> r4 fis'4-> | % 23
  r4 dis'4->\! r4 dis'8-> dis'8-> | % 24
  \break
  \mark \default \tuplet 3/2 { gis4->\ff b8 } b4 gis2 | % 25
  a4.-> a8 fis4 gis4 | % 26
  \tuplet 3/2 { a4-> cis'8 } cis'4 a2 | % 27
  bis4.-> bis8 gis4 a4 \breathe | % 28
  a16->\> a16 a8 gis4 gis2 | % 29
  fis'16-> e'16 e'8 e'4 dis'2 | % 30
  gis2.->^\markup { \italic "rit." } dis'4 | % 31
  cis'1->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key fis \major \tempo "Adagio" 4 = 54 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default fis'4\p cis'4 b4 | % 9
  b8 cis'4 dis'4 cis'8 | % 10
  eis'2-- b8 ais8 \breathe | % 11
  ais8 b8 cis'4 b4 | % 12
  dis'4\< ais4. gis8 | % 13
  gis8 ais4 b4 ais8 \breathe | % 14
  ais4 ais4 b4 | % 15
  cis'2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 58 \mark \default r4 ais4-.\mp r4 | % 17
  r4 b4-. r4 | % 18
  r4 cis'4-. r4 | % 19
  r4 cis'4-. r4 | % 20
  r4 cis'4-.\< r4 | % 21
  r4 dis'4-. r4 | % 22
  r4 dis'4-. r4 | % 23
  r4 eis'4-.\! r4 | % 24
  \break
  \mark \default fis'4\p cis'4 b4 | % 25
  b8 cis'4 dis'4 cis'8 | % 26
  b4 cis'2-- \breathe | % 27
  b4 cis'4 ais8 b8 | % 28
  dis'4\> cis'4 cis'4 | % 29
  b4 ais4 gis4 \breathe | % 30
  cis'2--^\markup { \italic "rit." } gis4 | % 31
  fis'2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key cis \major \tempo "Moderato" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default cis'2.--\mp | % 9
  bis2.-- | % 10
  ais2.-- | % 11
  gis2.-- \breathe | % 12
  ais2.--\< | % 13
  gis2.-- | % 14
  ais2.-- | % 15
  gis2.--\! \breathe | % 16
  \break
  \mark \default cis'2.--\mf | % 17
  bis2.-- | % 18
  ais2.-- | % 19
  gis2.-- \breathe | % 20
  ais2.--\< | % 21
  gis2.-- | % 22
  ais2.-- | % 23
  gis2.--\! \breathe | % 24
  \break
  \mark \default eis'4\f dis'8 dis'16 dis'16 dis'4 | % 25
  dis'2. | % 26
  eis'4 fis'4 dis'4 | % 27
  eis'2 \breathe gis'4 | % 28
  fis'8\> gis'4 fis'4 ais'8 | % 29
  gis'2. | % 30
  gis'4^\markup { \italic "rit." } \tuplet 3/2 { bis'8 dis''8 cis''8 } cis''4 \breathe | % 31
  cis''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Allegretto" 4 = 96 \mark \default gis4--\mf gis2-- gis4-- | % 1
  gis4-- gis2-- gis4-- | % 2
  a4-- a2-- a4-- | % 3
  a4-- a2-- \breathe a4-- | % 4
  a4-- a2-- a4-- | % 5
  b4-- b2-- b4-- | % 6
  b4-- b2-- b4-- | % 7
  gis4-- gis2-- \breathe gis4-- | % 8
  \break
  \key b \major \mark \default r4 fis4-.\mp r4 fis4-. | % 9
  r4 gis4-. r4 gis4-. | % 10
  r4 gis4-. r4 gis4-. | % 11
  r4 ais4-. r4 ais4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 ais4-. r4 ais4-. | % 14
  r4 b4-. r4 b4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \key e \major \tempo "Più mosso" 4 = 103 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default b'4-.\f a'8-. gis'4-. a'4. | % 25
  fis'4. dis'8-. gis'4-. b'4-. | % 26
  dis''4-. cis''4-. b'4-. cis''4-. | % 27
  a'4. fis'8-. b'4-. dis''4-. \breathe | % 28
  cis''4-.\> b'4-. b'2 | % 29
  a'4-. dis''4-. fis''2 | % 30
  b'2.^\markup { \italic "rit." } fis''4-. | % 31
  e''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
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
  \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default cis'4-.\f d'8.-. cis'16-. a2 | % 25
  \tuplet 3/2 { a8-. cis'8-. b8-. } d'4-. cis'2 | % 26
  \tuplet 3/2 { b8-. d'8-. d'8-. } fis'4-. gis'2 | % 27
  gis'2 \breathe fis'2 | % 28
  a'2\> gis'8-. fis'8-. d'4-. | % 29
  d'4-. cis'4-. d'4-. cis'4-. | % 30
  cis'4-.^\markup { \italic "rit." } b8-. cis'16-. eis'16-. fis'2 \breathe | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 110 \mark \default r4 ais4-.\mf r4 ais4-. | % 1
  b4.-- b8-. r2 | % 2
  r4 b4-. r4 b4-. | % 3
  b4.-- b8-. r2 | % 4
  r4 ais4-. r4 ais4-. | % 5
  b4.-- b8-. r2 | % 6
  r4 b4-. r4 b4-. | % 7
  ais4.-- ais8-. r2 | % 8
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
  \tempo "Più mosso" 4 = 118 \mark \default fis'8\f eis'8 dis'8 eis'8 fis'2 | % 17
  gis'4 fis'4 \tuplet 3/2 { gis'8 fis'8 eis'8 } dis'4 | % 18
  gis'8 fis'8 eis'8 fis'8 gis'2 | % 19
  ais'4 gis'4 ais'8 gis'16 fis'16 eis'4 | % 20
  ais'4\< gis'8 fis'8 gis'4 ais'4 \breathe | % 21
  b'4 ais'4 b'4 \tuplet 3/2 { ais'8 gis'8 fis'8 } | % 22
  dis'8. cis'16 cis'4 b2 | % 23
  cis'1\! | % 24
  \break
  \mark \default r4 ais4-.\mf r4 ais4-. | % 25
  b4.-- b8-. r2 | % 26
  r4 b4-. r4 b4-. | % 27
  b4.-- b8-. r2 | % 28
  r4 ais4-.\> r4 ais4-. | % 29
  gis4.-- gis8-. r2 | % 30
  r4 gis4-.^\markup { \italic "rit." } r4 gis4-. | % 31
  ais4.--\!\mp ais8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key dis \minor \tempo "Waltz" 4 = 110 \mark \default r4 ais4-.\mp ais4-. | % 1
  r4 b4-. b4-. | % 2
  r4 b4-. b4-. | % 3
  r4 ais4-. ais4-. | % 4
  r4 gis4-. gis4-. | % 5
  r4 fis4-. fis4-. | % 6
  r4 eis4-. eis4-. | % 7
  r4 fis4-. fis4-. | % 8
  \break
  \key fis \major \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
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
  \mark \default ais4\mf b2 | % 25
  dis'4 eis'2 | % 26
  b2 cis'4 | % 27
  eis'4 fis'2 | % 28
  b4\> b8 ais4 ais8 \breathe | % 29
  gis4 b8 cis'4 eis'8 | % 30
  ais2^\markup { \italic "rit." } eis'4 | % 31
  dis'2.\!\mp | % 32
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
  \mark \default r4 a4-.\mp r4 a4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 gis4-. r4 gis4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default a1--\mf | % 17
  a1-- | % 18
  a1-- \breathe | % 19
  gis1-- | % 20
  a1--\< | % 21
  a1-- \breathe | % 22
  a1-- | % 23
  b1--\! | % 24
  \break
  \mark \default a'8.\f gis'16 fis'4 gis'2 \breathe | % 25
  a'16 fis'16 gis'8 b'4 gis'2 | % 26
  a'4 fis'8 e'4 d'8 fis'4 | % 27
  \tuplet 3/2 { gis'4 a'8 } b'4 cis''2 \breathe | % 28
  cis''2\> d''2 | % 29
  cis''4 b'8. a'16 cis''2 | % 30
  b'2^\markup { \italic "rit." } gis'4. a'8 \breathe | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \major \tempo "Allegretto" 4 = 98 \mark \default r4 fis2--\mp fis4-- | % 1
  r4 fis2-- fis4-- | % 2
  r4 b2-- b4-- | % 3
  r4 ais2-- ais4-- | % 4
  r4 b2-- b4-- | % 5
  r4 ais2-- ais4-- | % 6
  r4 b2-- b4-- | % 7
  r4 ais2-- ais4-- | % 8
  \break
  \mark \default r4 fis4-. r4 fis4-. | % 9
  r4 fis4-. r4 fis4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 ais4-. r4 ais4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 ais4-. r4 ais4-. | % 14
  r4 b4-. r4 b4-. | % 15
  r4 ais4-.\! r4 ais4-. | % 16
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
  \mark \default dis'4-.\f b4-. ais8-. gis8-. ais4-. | % 25
  ais8-. b16-. cis'16-. cis'4-. dis'2 | % 26
  \tuplet 3/2 { e'4-. fis'8-. } dis'4-. cis'2 | % 27
  \tuplet 3/2 { cis'4-. e'8-. } dis'4-. b2 \breathe | % 28
  dis'4-.\> cis'4-. e'2 | % 29
  e'2 fis'8-. ais'8-. cis''4-. | % 30
  cis''8-.^\markup { \italic "rit." } b'4-. dis''4-. cis''4-. b'8-. | % 31
  b'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Andante" 4 = 74 \mark \default r4 dis'2--\p dis'4-- | % 1
  r4 dis'2-- dis'4-- | % 2
  r4 e'2-- e'4-- | % 3
  r4 cis'2-- cis'4-- | % 4
  r4 dis'2-- dis'4-- | % 5
  r4 dis'2-- dis'4-- | % 6
  r4 cis'2-- cis'4-- | % 7
  r4 b2-- b4-- | % 8
  \break
  \key b \major \mark \default r4 dis'4-.\mp r4 dis'4-. | % 9
  r4 e'4-. r4 e'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 dis'4-.\< r4 dis'4-. | % 13
  r4 fis'4-. r4 fis'4-. | % 14
  r4 fis'4-. r4 fis'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4 = 79 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default dis'4\mf cis'4 dis'2-- | % 25
  fisis'4 e'4 fisis'4 dis'4 | % 26
  cis'2-- b4 cis'4 \breathe | % 27
  e'2-- dis'8 e'8 cis'4 | % 28
  e'2.--\> dis'4 | % 29
  cis'2.-- ais4 \breathe | % 30
  dis'2.--^\markup { \italic "rit." } ais4 | % 31
  gis1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \minor \tempo "Allegro moderato" 4 = 100 \mark \default gis'4--\mf gis'2-- gis'4-- | % 1
  fis'4-- fis'2-- fis'4-- | % 2
  fis'4-- fis'2-- fis'4-- | % 3
  e'4-- e'2-- e'4-- \breathe | % 4
  fis'4-- fis'2-- fis'4-- | % 5
  fis'4-- fis'2-- fis'4-- | % 6
  fis'4-- fis'2-- fis'4-- | % 7
  e'4-- e'2-- e'4-- | % 8
  \break
  \key e \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key cis \minor \mark \default a2 \tuplet 3/2 { a4-. gis8-. } a4-. | % 17
  bis2 dis'8-. bis8-. gis4-. | % 18
  bis4-. bis8.-. a16-. bis2 | % 19
  cis'4-. e'8-. cis'4-. a4. \breathe | % 20
  cis'2\< cis'8-. b8-. cis'4-. | % 21
  dis'2 fis'8-. dis'8-. b4-. | % 22
  a2 fis'2 | % 23
  gis1\! \breathe | % 24
  \break
  \mark \default fis'1--\f | % 25
  e'1-- | % 26
  fis'1-- | % 27
  e'1-- \breathe | % 28
  fis'1--\> | % 29
  fis'1-- | % 30
  fis'1--^\markup { \italic "rit." } | % 31
  e'1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "The dotted rhythms bounce: play the short note short and light." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key cis \major \tempo "Allegretto" 4. = 38 \mark \default r8 eis'8-.\mf eis'8-. r8 eis'8-. eis'8-. r2. | % 1
  r8 eis'8-. eis'8-. r8 eis'8-. eis'8-. r2. | % 2
  r8 fis'8-. fis'8-. r8 fis'8-. fis'8-. r2. | % 3
  r8 fis'8-. fis'8-. r8 fis'8-. fis'8-. r2. | % 4
  r8 gis'8-. gis'8-. r8 gis'8-. gis'8-. r2. | % 5
  r8 eis'8-. eis'8-. r8 eis'8-. eis'8-. r2. | % 6
  r8 dis'8-. dis'8-. r8 dis'8-. dis'8-. r2. | % 7
  r8 eis'8-. eis'8-. r8 eis'8-. eis'8-. r2. | % 8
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
  \tempo "Più mosso" 4. = 41 \mark \default r8 fis'8-.\f fis'8-. r8 fis'8-. fis'8-. r2. | % 17
  r8 eis'8-. eis'8-. r8 eis'8-. eis'8-. r2. | % 18
  r8 eis'8-. eis'8-. r8 eis'8-. eis'8-. r2. | % 19
  r8 fis'8-. fis'8-. r8 fis'8-. fis'8-. r2. | % 20
  r8 fis'8-.\< fis'8-. r8 fis'8-. fis'8-. r2. | % 21
  r8 eis'8-. eis'8-. r8 eis'8-. eis'8-. r2. | % 22
  r8 fis'8-. fis'8-. r8 fis'8-. fis'8-. r2. | % 23
  r8 gis'8-.\! gis'8-. r8 gis'8-. gis'8-. r2. | % 24
  \break
  \mark \default gis4\mf ais8 cis'4. bis4. cis'4. | % 25
  cis'2. eis'4. dis'4. \breathe | % 26
  ais4 bis4 dis'4 cis'4. dis'4. | % 27
  dis'4. fis'4. eis'2. \breathe | % 28
  ais8\> ais4 ais4 gis4. gis2 | % 29
  fis8 gis4 ais4 cis'4. dis'2 \breathe | % 30
  gis2.^\markup { \italic "rit." } dis'2. | % 31
  cis'1.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Adagio" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 cis'4-.\mp r4 cis'4-. | % 9
  r4 ais4-. r4 ais4-. | % 10
  r4 bis4-. r4 bis4-. | % 11
  r4 cis'4-. r4 cis'4-. | % 12
  r4 ais4-.\< r4 ais4-. | % 13
  r4 ais4-. r4 ais4-. | % 14
  r4 gisis4-. r4 gisis4-. | % 15
  r4 gisis4-.\! r4 gisis4-. | % 16
  \break
  \mark \default cis'1--\mf | % 17
  ais1-- | % 18
  bis1-- \breathe | % 19
  cis'1-- | % 20
  ais1--\< | % 21
  ais1-- \breathe | % 22
  gisis1-- | % 23
  gisis1--\! | % 24
  \break
  \mark \default eis'8\f dis'16 dis'16 eis'4 fis'2 \breathe | % 25
  fis'4 eis'4 eis'16 dis'16 dis'8 dis'4 | % 26
  dis'8 dis'4 eis'8 gis'2 | % 27
  gis'4. ais'8 gis'4 ais'4 \breathe | % 28
  ais'2\> \tuplet 3/2 { bis'4 ais'8 } fis'4 | % 29
  fis'2. ais'4 | % 30
  gisis'8^\markup { \italic "rit." } bis'8 bis'16 cis''16 eis''16 cis''16 ais'2 \breathe | % 31
  ais'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key gis \minor \tempo "Moderato waltz" 4 = 124 \mark \default r4 dis'4-.\mp dis'4-. | % 1
  r4 dis'4-. dis'4-. | % 2
  r4 e'4-. e'4-. | % 3
  r4 cis'4-. cis'4-. | % 4
  r4 b4-. b4-. | % 5
  r4 b4-. b4-. | % 6
  r4 ais4-. ais4-. | % 7
  r4 b4-. b4-. | % 8
  \break
  \key b \major \mark \default r4 b4-.\mf b4-. | % 9
  r4 cis'4-. cis'4-. | % 10
  r4 cis'4-. cis'4-. | % 11
  r4 b4-. b4-. | % 12
  r4 ais4-.\< ais4-. | % 13
  r4 b4-. b4-. | % 14
  r4 b4-. b4-. | % 15
  r4 b4-.\! b4-. | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4 = 133 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default dis'4 dis'4 dis'4 | % 25
  e'4 e'2 | % 26
  dis'4 dis'4 dis'4 | % 27
  b4 b2 | % 28
  b4\> b2 | % 29
  ais4 ais2 | % 30
  cis'2^\markup { \italic "rit." } \breathe cis'4 | % 31
  b2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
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
  \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default fis4-.\f fis4-. gis8.-. b16-. ais4-. | % 25
  gis4-. ais16-. b16-. ais16-. cis'16-. dis'4-. b4-. | % 26
  b4-. dis'8.-. eis'16-. fis'2 | % 27
  gis'4-. fis'8-. eis'8-. fis'4-. eis'4-. \breathe | % 28
  fis'2\> dis'2 | % 29
  dis'16-. fis'16-. dis'8-. cis'4-. eis'2 | % 30
  eis'4-.^\markup { \italic "rit." } fis'4-. \tuplet 3/2 { eis'8-. fis'8-. ais'8-. } fis'4-. | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key dis \minor \tempo "Maestoso" 2 = 46 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default ais4--\mp ais2-- ais4-- | % 9
  ais4-- ais2-- ais4-- | % 10
  b4-- b2-- b4-- | % 11
  ais4-- ais2-- \breathe ais4-- | % 12
  ais4--\< ais2-- ais4-- | % 13
  gis4-- gis2-- gis4-- | % 14
  gis4-- gis2-- gis4-- | % 15
  gis4--\! gis2-- \breathe gis4-- | % 16
  \break
  \tempo "Più mosso" 2 = 49 \mark \default b1--\f | % 17
  ais1-- | % 18
  ais1-- | % 19
  ais1-- \breathe | % 20
  gis1--\< | % 21
  fis1-- | % 22
  gis1-- | % 23
  eis1--\! \breathe | % 24
  \break
  \mark \default ais'8->\ff gis'8 eis'8 dis'8 fis'2 | % 25
  gis'4-> dis'8 fis'4 gis'8 ais'4 | % 26
  cisis''4-> b'8 gis'4 fis'8 ais'4 | % 27
  \tuplet 3/2 { b'8-> fis'8 ais'8 } b'4 cis''2 \breathe | % 28
  b'4->\> ais'4 ais'2 | % 29
  gis'4-> cis''4 eis''2 | % 30
  ais'2.->^\markup { \italic "rit." } eis''4 | % 31
  dis''1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \major \tempo "Adagio" 4 = 70 \mark \default r4 gis2--\p gis4-- | % 1
  r4 a2-- a4-- | % 2
  r4 gis2-- gis4-- | % 3
  r4 a2-- a4-- | % 4
  r4 a2-- a4-- | % 5
  r4 gis2-- gis4-- | % 6
  r4 fis2-- fis4-- | % 7
  r4 gis2-- gis4-- | % 8
  \break
  \key a \major \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key e \major \mark \default b2--\f cis'2-- | % 17
  b2-- cis'2-- | % 18
  dis'4 e'2.-- \breathe | % 19
  dis'4 e'2.-- | % 20
  cis'4\< dis'2.-- | % 21
  b2-- cis'2-- \breathe | % 22
  cis'4 b4 a2-- | % 23
  b1--\! | % 24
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
  \mark \default cis'1~--\mp cis'4 | % 9
  cis'1~-- cis'4 \breathe | % 10
  cis'1~-- cis'4 | % 11
  dis'1~-- dis'4 \breathe | % 12
  eis'1~--\< eis'4 | % 13
  fis'1~-- fis'4 \breathe | % 14
  fis'1~-- fis'4 | % 15
  dis'1~--\! dis'4 \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 60 \mark \default cis'1~--\mf cis'4 | % 17
  cis'1~-- cis'4 \breathe | % 18
  cis'1~-- cis'4 | % 19
  dis'1~-- dis'4 \breathe | % 20
  eis'1~--\< eis'4 | % 21
  fis'1~-- fis'4 \breathe | % 22
  fis'1~-- fis'4 | % 23
  dis'1~--\! dis'4 \breathe | % 24
  \break
  \mark \default gis'2\f fis'4 eis'8 gis'8 eis'4 | % 25
  fis'4. gis'8 fis'4 eis'4 dis'4 \breathe | % 26
  eis'2 gis'4 ais'4 bis'4 | % 27
  bis'2 bis'4 gis'8 fis'8 eis'4 \breathe | % 28
  eis'4.\> fis'8 eis'4 fis'2 | % 29
  fis'2 fis'4 gis'4 gis'4 \breathe | % 30
  gis'4^\markup { \italic "rit." } ais'8 ais'8 bis'4 cis''2 | % 31
  cis''1~\!\mp cis''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Moderato" 4 = 94 \mark \default r4 aes2--\mp aes4-- | % 1
  r4 g2-- g4-- | % 2
  r4 aes2-- aes4-- | % 3
  r4 g2-- g4-- | % 4
  r4 aes2-- aes4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 des'2-- des'4-- | % 7
  r4 bes2-- bes4-- | % 8
  \break
  \mark \default r4 aes4-. r4 aes4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 aes4-. r4 aes4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 aes4-.\< r4 aes4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 des'4-. r4 des'4-. | % 15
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
  \mark \default aes2\f \tuplet 3/2 { g4-. g8-. } aes4-. | % 25
  bes2 c'4. des'8-. | % 26
  des'4-. bes4-. \tuplet 3/2 { aes8-. bes8-. c'8-. } ees'4-. | % 27
  ees'4-. \tuplet 3/2 { f'4-. g'8-. } aes'4-. bes'4-. \breathe | % 28
  ees'4.\> g'8-. f'4-. des'4-. | % 29
  des'2 f'2 | % 30
  ees'4-.^\markup { \italic "rit." } f'4-. aes'2 | % 31
  aes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key b \major \tempo "Adagio" 4 = 56 \mark \default r4 fis'2--\pp | % 1
  r4 fis'2-- | % 2
  r4 fis'2-- | % 3
  r4 dis'2-- | % 4
  r4 dis'2-- | % 5
  r4 fis'2-- | % 6
  r4 e'2-- | % 7
  r4 dis'2-- | % 8
  \break
  \key fis \major \mark \default r4 fis'4-.\p fis'4-. | % 9
  r4 fis'4-. fis'4-. | % 10
  r4 fis'4-. fis'4-. | % 11
  r4 fis'4-. fis'4-. | % 12
  r4 eis'4-.\< eis'4-. | % 13
  r4 fis'4-. fis'4-. | % 14
  r4 fis'4-. fis'4-. | % 15
  r4 fis'4-.\! fis'4-. | % 16
  \break
  \key b \major \tempo "Più mosso" 4 = 60 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default r4 fis'2-- | % 25
  r4 fis'2-- | % 26
  r4 fis'2-- | % 27
  r4 fis'2-- | % 28
  r4 gis'2--\> | % 29
  r4 gis'2-- | % 30
  r4 ais'2--^\markup { \italic "rit." } | % 31
  r4 b'2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key cis \major \tempo "Tempo di valse" 4 = 112 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key fis \major \mark \default r4 cis'4-.\mf cis'4-. | % 9
  r4 cis'4-. cis'4-. | % 10
  r4 eis'4-. eis'4-. | % 11
  r4 fis'4-. fis'4-. | % 12
  r4 eis'4-.\< eis'4-. | % 13
  r4 eis'4-. eis'4-. | % 14
  r4 fis'4-. fis'4-. | % 15
  r4 fis'4-.\! fis'4-. | % 16
  \break
  \key cis \major \mark \default r4 dis'4-.\f dis'4-. | % 17
  r4 cis'4-. cis'4-. | % 18
  r4 cis'4-. cis'4-. | % 19
  r4 bis4-. bis4-. | % 20
  r4 cis'4-.\< cis'4-. | % 21
  r4 dis'4-. dis'4-. | % 22
  r4 dis'4-. dis'4-. | % 23
  r4 bis4-.\! bis4-. | % 24
  \break
  \mark \default cis'4\mf bis4. cis'8 | % 25
  dis'4. eis'8 dis'4 | % 26
  fis'4 gis'2 | % 27
  bis'4 gis'4 ais'8 fis'8 | % 28
  ais4\> gis2 \breathe | % 29
  fis'4 dis'2 | % 30
  gis2^\markup { \italic "rit." } dis'4 | % 31
  cis'2.\!\mp | % 32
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
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default fis'2. ais'4 | % 17
  bis'4 ais'4 bis'4 gisis'8 fis'8 | % 18
  gisis2 bis2 | % 19
  cis'4 bis4 cis'4 ais8 gis8 | % 20
  fis'2.\< \breathe ais'4 | % 21
  bis'4 ais'4 bis'4 gisis'8 fis'8 | % 22
  fis'2. dis'4 | % 23
  eis'1\! | % 24
  \break
  \mark \default r4 cis'2--\f cis'4-- | % 25
  r4 cis'2-- cis'4-- | % 26
  r4 dis'2-- dis'4-- | % 27
  r4 dis'2-- dis'4-- | % 28
  r4 cis'2--\> cis'4-- | % 29
  r4 bis2-- bis4-- | % 30
  r4 dis'2--^\markup { \italic "rit." } dis'4-- | % 31
  r4 cis'2--\!\mp cis'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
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
  \mark \default b4.\f dis'8 b4 | % 25
  cis'4. b8 ais4 | % 26
  b4 dis'8 e'8 gis'4 | % 27
  ais'4. gis'8 e'4 \breathe | % 28
  e'8\> fis'16 gis'16 gis'4 e'4 | % 29
  fis'4. dis'8 cis'4 | % 30
  cis'4^\markup { \italic "rit." } dis'8. dis'16 b4 | % 31
  b2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key aes \major \tempo "Moderato" 4 = 64 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \key ees \major \mark \default g''2.--\mp aes''2-- | % 9
  f''4 d''4 c''4 d''4 f''4 \breathe | % 10
  aes'2-- bes'2.-- | % 11
  g'4 ees'4 d'4 ees'4 g'4 \breathe | % 12
  bes'2--\< c''2.-- | % 13
  aes'2-- f'4 ees'8 f'8 aes'4 \breathe | % 14
  c''2-- bes'4 aes'2-- | % 15
  bes'1~--\! bes'4 \breathe | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 69 \mark \default aes1~--\f aes4 | % 17
  g1~-- g4 | % 18
  aes1~-- aes4 \breathe | % 19
  g1~-- g4 | % 20
  bes1~--\< bes4 | % 21
  aes1~-- aes4 \breathe | % 22
  bes1~-- bes4 | % 23
  g1~--\! g4 | % 24
  \break
  \mark \default c'2--\mf \breathe bes4 c'2-- | % 25
  bes4 bes4 bes4 c'8 aes8 c'4 | % 26
  des'2.-- \breathe ees'2-- | % 27
  c'4 aes4 g4 aes4 c'4 | % 28
  f'2--\> ees'4 ees'2-- \breathe | % 29
  des'2-- c'4 bes2-- | % 30
  ees'1--^\markup { \italic "rit." } bes4 | % 31
  aes1~--\!\mp aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ees \major \tempo "Moderato" 4 = 80 \mark \default r4 bes2--\mp bes4-- | % 1
  r4 c'2-- c'4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 c'2-- c'4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 c'2-- c'4-- | % 6
  r4 d'2-- d'4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 9
  r4 c'4-. r4 c'4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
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
  \mark \default bes8-.\f bes8-. aes8-. g8-. aes2 | % 25
  aes4-. c'4-. ees'8.-. c'16-. d'4-. | % 26
  d'2 f'8-. g'8-. f'4-. \breathe | % 27
  ees'8-. d'4-. bes4-. c'4-. ees'8-. | % 28
  g'4-.\> f'8-. d'8-. f'4-. g'4-. | % 29
  aes'4-. bes'4-. aes'4. bes'8-. \breathe | % 30
  bes'8-.^\markup { \italic "rit." } aes'16-. bes'16-. g'4-. ees'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Rock" 4 = 118 \mark \default r4 ais4->\mf r4 ais4-> | % 1
  r4 ais4-> r4 ais4-> | % 2
  r4 b4-> r4 b4-> | % 3
  r4 cis'4-> r4 cis'8-> cis'8-> | % 4
  r4 ais4-> r4 ais4-> | % 5
  r4 ais4-> r4 ais4-> | % 6
  r4 b4-> r4 b4-> | % 7
  r4 ais4-> r4 ais8-> ais8-> | % 8
  \break
  \mark \default r4 fis'4->\mp r4 fis'4-> | % 9
  r4 fis'4-> r4 fis'4-> | % 10
  r4 fis'4-> r4 fis'4-> | % 11
  r4 eis'4-> r4 eis'8-> eis'8-> | % 12
  r4 eis'4->\< r4 eis'4-> | % 13
  r4 fis'4-> r4 fis'4-> | % 14
  r4 dis'4-> r4 dis'4-> | % 15
  r4 eis'4->\! r4 eis'8-> eis'8-> | % 16
  \break
  \tempo "Più mosso" 4 = 127 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ais4->\ff gis8. b16 cis'2 | % 25
  eis'4.-> cis'8 cis'2 | % 26
  b8-> cis'8 dis'8 fis'8 dis'2 | % 27
  b4-> gis4 b4 \tuplet 3/2 { ais8 gis8 b8 } | % 28
  dis'4->\> dis'8. cis'16 cis'2 \breathe | % 29
  b4-> ais8. ais16 gis2 | % 30
  cis'2.->^\markup { \italic "rit." } gis4 | % 31
  fis'1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key gis \minor \tempo "Andante" 4. = 36 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \key b \major \mark \default r4 fis'2--\p fis'2-- fis'4-- | % 9
  r4 fis'2-- fis'2-- fis'4-- | % 10
  r4 dis'2-- dis'2-- dis'4-- | % 11
  r4 cis'2-- cis'2-- cis'4-- | % 12
  r4 dis'2--\< dis'2-- dis'4-- | % 13
  r4 dis'2-- dis'2-- dis'4-- | % 14
  r4 dis'2-- dis'2-- dis'4-- | % 15
  r4 dis'2--\! dis'2-- dis'4-- | % 16
  \break
  \key gis \minor \mark \default r4 ais4-.\mp r4 ais4-. r4 ais4-. | % 17
  r4 gis4-. r4 gis4-. r4 gis4-. | % 18
  r4 gis4-. r4 gis4-. r4 gis4-. | % 19
  r4 ais4-. r4 ais4-. r4 ais4-. | % 20
  r4 fisis4-.\< r4 fisis4-. r4 fisis4-. | % 21
  r4 gis4-. r4 gis4-. r4 gis4-. | % 22
  r4 gis4-. r4 gis4-. r4 gis4-. | % 23
  r4 fisis4-.\! r4 fisis4-. r4 fisis4-. | % 24
  \break
  \mark \default b4.\p ais4. gis4. ais4. | % 25
  gis4. fis4. fis4. ais4. \breathe | % 26
  ais4. gis4. fis4. gis4. | % 27
  fis4. e4. e4. gis4. \breathe | % 28
  e'2.--\> dis'2.-- | % 29
  cis'2.-- \breathe ais2.-- | % 30
  dis'2.--^\markup { \italic "rit." } ais2.-- \breathe | % 31
  gis1.--\!\mp | % 32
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
  \mark \default r4 c'4-.\mp r4 c'4-. | % 9
  r4 des'4-. r4 des'4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 ees'4-. r4 ees'4-. | % 12
  r4 ees'4-.\< r4 ees'4-. | % 13
  r4 f'4-. r4 f'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default c'1--\mf | % 17
  des'1-- | % 18
  c'1-- \breathe | % 19
  ees'1-- | % 20
  ees'1--\< | % 21
  f'1-- \breathe | % 22
  f'1-- | % 23
  g'1--\! | % 24
  \break
  \mark \default ees'4\f f'16 ees'16 ees'16 ees'16 ees'4 ees'4 \breathe | % 25
  f'4. ees'8 f'2 | % 26
  f'16 g'16 ees'16 f'16 ees'4 ees'2 | % 27
  ees'8 ees'16 ees'16 ees'8 ees'16 ees'16 g'2 \breathe | % 28
  aes'2\> \tuplet 3/2 { aes'4 g'8 } aes'4 | % 29
  aes'8 c''4 aes'8 bes'2 | % 30
  bes'2.^\markup { \italic "rit." } \breathe aes'4 | % 31
  aes'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \minor \tempo "Allegro" 4 = 82 \mark \default r4 c'2--\mp c'4-- | % 1
  r4 des'2-- des'4-- | % 2
  r4 ees'2-- ees'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 f'2-- f'4-- | % 6
  r4 g'2-- g'4-- | % 7
  r4 g'2-- g'4-- | % 8
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 9
  r4 des'4-. r4 des'4-. | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 f'4-. r4 f'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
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
  \mark \default aes'2\f f'2 | % 25
  f'4-. ees'4-. f'8-. ees'8-. f'4-. | % 26
  g'4-. f'4-. ees'4-. f'8-. ees'8-. | % 27
  \tuplet 3/2 { e'4-. f'8-. } aes'4-. bes'2 \breathe | % 28
  c'2\> \tuplet 3/2 { des'4-. c'8-. } des'4-. | % 29
  des'4-. bes4-. des'8.-. bes16-. des'4-. | % 30
  \tuplet 3/2 { e'4-.^\markup { \italic "rit." } f'8-. } g'4-. f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key dis \minor \tempo "Allegretto" 4. = 74 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key fis \major \mark \default cis'4.\mp eis'4 dis'8 | % 9
  eis'4. cis'4. | % 10
  b4 dis'8 cis'4. | % 11
  dis'4. b4. | % 12
  cis'4.\< ais4 b8 | % 13
  dis'4. b4 cis'8 \breathe | % 14
  dis'4 cis'8 b4. | % 15
  cis'2.\! | % 16
  \break
  \key dis \minor \tempo "Più mosso" 4. = 79 \mark \default r8 b8-.\f b8-. r8 b8-. b8-. | % 17
  r8 b8-. b8-. r8 b8-. b8-. | % 18
  r8 ais8-. ais8-. r8 ais8-. ais8-. | % 19
  r8 gis8-. gis8-. r8 gis8-. gis8-. | % 20
  r8 fis8-.\< fis8-. r8 fis8-. fis8-. | % 21
  r8 gis8-. gis8-. r8 gis8-. gis8-. | % 22
  r8 gis8-. gis8-. r8 gis8-. gis8-. | % 23
  r8 eis8-.\! eis8-. r8 eis8-. eis8-. \breathe | % 24
  \break
  \mark \default ais4.\mf fis4 gis8 | % 25
  fis4. ais4. | % 26
  b4. gis4 ais8 | % 27
  gis4. b4. | % 28
  b4\> ais8 ais4. | % 29
  gis4 cis'8 eis'4. \breathe | % 30
  ais4.^\markup { \italic "rit." } eis'4. | % 31
  dis'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Andante" 4 = 66 \mark \default r4 gis2--\p gis4-- | % 1
  r4 gis2-- gis4-- | % 2
  r4 ais2-- ais4-- | % 3
  r4 ais2-- ais4-- | % 4
  r4 cis'2-- cis'4-- | % 5
  r4 cis'2-- cis'4-- | % 6
  r4 bis2-- bis4-- | % 7
  r4 cis'2-- cis'4-- | % 8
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
  \key cis \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default eis'2.--\mf fis'4 | % 25
  gis'2-- gis'4 eis'4 | % 26
  fis'2-- \breathe gis'2-- | % 27
  ais'4 ais'4 fis'2-- | % 28
  ais4\> ais4 gis2-- \breathe | % 29
  fis'4 eis'4 dis'2-- | % 30
  gis2.--^\markup { \italic "rit." } dis'4 | % 31
  cis'1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Bossa nova" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 112 \mark \default r4 ais4-.\mp ais4-. | % 9
  r4 bis4-. bis4-. | % 10
  r4 bis4-. bis4-. | % 11
  r4 ais4-. ais4-. | % 12
  r4 bis4-.\< bis4-. | % 13
  r4 bis4-. bis4-. | % 14
  r4 ais4-. ais4-. | % 15
  r4 gisis4-.\! gisis4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 120 \mark \default r8 cis'8-.\mf r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 17
  r8 eis'8-. r8 eis'8-. r4 eis'4-. | % 18
  r8 dis'8-. r8 dis'8-. r8 dis'8-. r8 dis'8-. | % 19
  r8 eis'8-. r8 eis'8-. r4 eis'4-. | % 20
  r8 fis'8-.\< r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 21
  r8 dis'8-. r8 dis'8-. r4 dis'4-. | % 22
  r8 dis'8-. r8 dis'8-. r8 dis'8-. r8 dis'8-. | % 23
  r8 bis8-.\! r8 bis8-. r4 bis4-. | % 24
  \break
  \mark \default cis'1\f | % 25
  bis1 | % 26
  bis1 | % 27
  ais1 | % 28
  fis'2\> \breathe eis'2 | % 29
  dis'2 bis2 | % 30
  eis'2.^\markup { \italic "rit." } bis4-. | % 31
  ais1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Moderato" 4 = 74 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default b1~--\mp b4 | % 9
  cis'1~-- cis'4 | % 10
  ais1~-- ais4 \breathe | % 11
  b1~-- b4 | % 12
  b1~--\< b4 | % 13
  cis'1~-- cis'4 \breathe | % 14
  ais1~-- ais4 | % 15
  ais1~--\! ais4 | % 16
  \break
  \mark \default b1~--\mf b4 \breathe | % 17
  cis'1~-- cis'4 | % 18
  ais1~-- ais4 | % 19
  b1~-- b4 \breathe | % 20
  b1~--\< b4 | % 21
  cis'1~-- cis'4 | % 22
  ais1~-- ais4 \breathe | % 23
  ais1~--\! ais4 | % 24
  \break
  \mark \default gis'4\f fis'4 e'4 e'2 | % 25
  e'4 fis'8 e'16 fis'16 e'4 dis'2 \breathe | % 26
  fis'4 ais'4 cis''4 ais'2 | % 27
  b'8 gis'4 fis'8 e'4 dis'2 | % 28
  e'8\> dis'4 e'8 fis'4 e'2 \breathe | % 29
  e'4 gis'8 b'4 gis'8 ais'2 | % 30
  ais'2^\markup { \italic "rit." } gis'4 fisis'2 | % 31
  gis'1~\!\mp gis'4 | % 32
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
  \key bes \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 62 \mark \default r4 bes4-.\mp r4 bes4-. | % 17
  r4 aes4-. r4 aes4-. | % 18
  r4 g4-. r4 g4-. | % 19
  r4 aes4-. r4 aes4-. | % 20
  r4 aes4-.\< r4 aes4-. | % 21
  r4 aes4-. r4 aes4-. | % 22
  r4 g4-. r4 g4-. | % 23
  r4 aes4-.\! r4 aes4-. | % 24
  \break
  \mark \default bes2.--\p aes4 | % 25
  c'2.-- bes4 | % 26
  d'2.-- \breathe c'4 | % 27
  ees'2.-- d'4 | % 28
  c'2.--\> bes4 | % 29
  aes2.-- \breathe f'4 | % 30
  bes2.--^\markup { \italic "rit." } f'4 | % 31
  ees'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 96 \mark \default r4 ees'2--\mp ees'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 ees'2-- ees'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 g'2-- g'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 ees'2-- ees'4-- | % 7
  r4 g'2-- g'4-- | % 8
  \break
  \mark \default r4 ees'4-. r4 ees'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 ees'4-. r4 ees'4-. | % 15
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
  \mark \default g'4.\f f'8-. ees'4-. f'4-. | % 25
  f'2. aes'4-. | % 26
  aes'4-. aes'4-. f'8-. g'8-. aes'4-. | % 27
  b'4-. g'8.-. aes'16-. g'2 \breathe | % 28
  c'4.\> bes8-. aes4-. c'4-. | % 29
  c'4-. ees'8-. f'4-. d'8-. ees'4-. | % 30
  d'4-.^\markup { \italic "rit." } ees'4-. d'4-. \tuplet 3/2 { f'8-. d'8-. c'8-. } | % 31
  c'1\!\mp | % 32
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
  \mark \default r4 bis4-.\mp r4 bis4-. r4 | % 9
  r4 cis'4-. r4 cis'4-. r4 | % 10
  r4 ais4-. r4 ais4-. r4 | % 11
  r4 ais4-. r4 ais4-. r4 | % 12
  r4 bis4-.\< r4 bis4-. r4 | % 13
  r4 ais4-. r4 ais4-. r4 | % 14
  r4 ais4-. r4 ais4-. r4 | % 15
  r4 bis4-.\! r4 bis4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 112 \mark \default R1*5/4 | % 17
  R1*5/4 | % 18
  R1*5/4 | % 19
  R1*5/4 | % 20
  R1*5/4 | % 21
  R1*5/4 | % 22
  R1*5/4 | % 23
  R1*5/4 | % 24
  \break
  \mark \default eis'1~--\f eis'4 | % 25
  fis'1~-- fis'4 | % 26
  fis'1~-- fis'4 | % 27
  fis'1~-- fis'4 \breathe | % 28
  eis'1~--\> eis'4 | % 29
  dis'1~-- dis'4 | % 30
  dis'1~--^\markup { \italic "rit." } dis'4 | % 31
  eis'1~--\!\mp eis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key aes \major \tempo "Jig tempo" 4. = 62 \mark \default r8 c'8-.\mf c'8-. r8 c'8-. c'8-. | % 1
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. | % 2
  r8 des'8-. des'8-. r8 des'8-. des'8-. | % 3
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 4
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 5
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. | % 6
  r8 des'8-. des'8-. r8 des'8-. des'8-. | % 7
  r8 c'8-. c'8-. r8 c'8-. c'8-. \breathe | % 8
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
  \key aes \major \mark \default R1*6/8 | % 17
  R1*6/8 | % 18
  R1*6/8 | % 19
  R1*6/8 | % 20
  R1*6/8 | % 21
  R1*6/8 | % 22
  R1*6/8 | % 23
  R1*6/8 | % 24
  \break
  \mark \default c'4\mf g8 aes8 g8 aes8 | % 25
  c'4 bes8 c'4. | % 26
  ees'4 bes8 c'16 bes16 c'4 | % 27
  ees'4. des'4 ees'8 | % 28
  f'4.\> ees'4. \breathe | % 29
  des'4. bes4. | % 30
  ees'4.^\markup { \italic "rit." } bes4. | % 31
  aes2.\!\mp | % 32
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
  \mark \default f'2.--\mp | % 9
  f'2.-- | % 10
  ees'2.-- | % 11
  ees'2.-- \breathe | % 12
  f'2.--\< | % 13
  f'2.-- | % 14
  e'2.-- | % 15
  e'2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default f'2.--\mf | % 17
  f'2.-- | % 18
  ees'2.-- | % 19
  ees'2.-- \breathe | % 20
  f'2.--\< | % 21
  f'2.-- | % 22
  e'2.-- | % 23
  e'2.--\! \breathe | % 24
  \break
  \mark \default aes'4\f g'4. g'8 | % 25
  f'2 ees'4 | % 26
  ees'4 g'8 ees'4 ees'8 | % 27
  ees'4 ees'8 ees'4 ees'8 \breathe | % 28
  f'8\> g'4 bes'4 bes'8 | % 29
  bes'4 des''8 f''8 f''4 | % 30
  e''4^\markup { \italic "rit." } des''8 e''8 f''4 | % 31
  f''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Allegretto" 4 = 90 \mark \default r4 fis'2--\mp fis'4-- | % 1
  r4 fis'2-- fis'4-- | % 2
  r4 fis'2-- fis'4-- | % 3
  r4 eis'2-- eis'4-- | % 4
  r4 fis'2-- fis'4-- | % 5
  r4 fis'2-- fis'4-- | % 6
  r4 fis'2-- fis'4-- | % 7
  r4 eis'2-- eis'4-- | % 8
  \break
  \mark \default r4 fis'4-. r4 fis'4-. | % 9
  r4 fis'4-. r4 fis'4-. | % 10
  r4 fis'4-. r4 fis'4-. | % 11
  r4 eis'4-. r4 eis'4-. | % 12
  r4 fis'4-.\< r4 fis'4-. | % 13
  r4 fis'4-. r4 fis'4-. | % 14
  r4 fis'4-. r4 fis'4-. | % 15
  r4 eis'4-.\! r4 eis'4-. | % 16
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
  \mark \default fis8-.\f gis8-. ais4-. cis'2 | % 25
  dis'16-. cis'16-. dis'8-. eis'4-. dis'2 | % 26
  dis'4-. cis'8.-. dis'16-. cis'2 | % 27
  cis'4-. ais8.-. b16-. cis'2 \breathe | % 28
  fis4-.\> eis4-. fis8-. gis8-. fis4-. | % 29
  fis4-. eis16-. eis16-. gis16-. ais16-. b4-. cis'4-. | % 30
  cis'2^\markup { \italic "rit." } dis'4-. eis'4-. | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 96 \mark \default r4 ees'4-.\mf r4 ees'4-. | % 1
  r4 ees'4-. r4 ees'4-. | % 2
  r4 f'4-. r4 f'4-. | % 3
  r4 f'4-. r4 f'4-. | % 4
  r4 g'4-. r4 g'4-. | % 5
  r4 g'4-. r4 g'4-. | % 6
  r4 aes'4-. r4 aes'4-. | % 7
  r4 g'4-. r4 g'4-. | % 8
  \break
  \key bes \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 103 \mark \default ees'1-- | % 17
  ees'1-- | % 18
  f'1-- | % 19
  ees'1-- \breathe | % 20
  f'1--\< | % 21
  d'1-- | % 22
  ees'1-- | % 23
  d'1--\! \breathe | % 24
  \break
  \mark \default g2\f g4. aes8 | % 25
  g4 f4 g4 f8 g8 | % 26
  aes4 aes4 bes2 | % 27
  aes4 g8 aes4 g8 aes4 \breathe | % 28
  c'4\> c'4 bes4 bes4 | % 29
  aes4 c'4 d'4 f'4 | % 30
  bes2.^\markup { \italic "rit." } f'4 | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \minor \tempo "Adagio" 4 = 58 \mark \default r4 aes2--\pp | % 1
  r4 aes2-- | % 2
  r4 g2-- | % 3
  r4 c'2-- | % 4
  r4 bes2-- | % 5
  r4 aes2-- | % 6
  r4 g2-- | % 7
  r4 aes2-- | % 8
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
  \key f \minor \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default r4 e'2-- | % 25
  r4 f'2-- | % 26
  r4 g'2-- | % 27
  r4 aes'2-- | % 28
  r4 aes'2--\> | % 29
  r4 g'2-- | % 30
  r4 bes'2--^\markup { \italic "rit." } | % 31
  r4 aes'2--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Tempo di marcia" 4 = 106 \mark \default r4 cis'4-.\mf r4 cis'4-. | % 1
  r4 dis'4-. r4 dis'4-. | % 2
  r4 dis'4-. r4 dis'4-. | % 3
  r4 eis'4-. r4 eis'4-. | % 4
  r4 fis'4-. r4 fis'4-. | % 5
  r4 fis'4-. r4 fis'4-. | % 6
  r4 eis'4-. r4 eis'4-. | % 7
  r4 fis'4-. r4 fis'4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 106 \mark \default r4 fis'4-.\f fis'4-. | % 9
  r4 gis'4-. gis'4-. | % 10
  r4 eis'4-. eis'4-. | % 11
  r4 fis'4-. fis'4-. | % 12
  r4 fis'4-.\< fis'4-. | % 13
  r4 dis'4-. dis'4-. | % 14
  r4 dis'4-. dis'4-. | % 15
  r4 eis'4-.\! eis'4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 114 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ais4-.\ff gis4-. gis4. cis'8-. | % 25
  dis'2 \tuplet 3/2 { eis'4-. dis'8-. } cis'4-. | % 26
  cis'8-. b8-. b4-. eis'2 | % 27
  \tuplet 3/2 { fis'4-. gis'8-. } fis'4-. eis'2 | % 28
  dis'2\> \breathe cis'2 | % 29
  b2 gis2 | % 30
  cis'2.^\markup { \italic "rit." } gis4-. | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 64 \mark \default R1*4/4 | % 1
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
  r4 g4-. r4 g4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \mark \default g1--\mf | % 17
  aes1-- | % 18
  g1-- \breathe | % 19
  bes1-- | % 20
  bes1--\< | % 21
  c'1-- \breathe | % 22
  c'1-- | % 23
  d'1--\! | % 24
  \break
  \mark \default \tuplet 3/2 { ees'4\f f'8 } bes'4 g'2 \breathe | % 25
  aes'4 g'4 aes'8 f'8 ees'4 | % 26
  ees'4 f'4 g'4 aes'4 | % 27
  bes'4 d''8 bes'8 c''4 d''4 \breathe | % 28
  ees''8\> d''8 c''16 d''16 bes'16 g'16 g'2 | % 29
  aes'4 \tuplet 3/2 { c''4 d''8 } ees''4 g''4 | % 30
  f''4^\markup { \italic "rit." } d''8 c''4 d''4. \breathe | % 31
  ees''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key c \minor \tempo "Allegro" 4. = 70 \mark \default r8 ees'8-.\mf ees'8-. r8 ees'8-. ees'8-. | % 1
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 2
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 3
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 4
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. | % 5
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 6
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 7
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. | % 8
  \break
  \key ees \major \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  R1*6/8 | % 16
  \break
  \key c \minor \tempo "Più mosso" 4. = 75 \mark \default b4\f aes8 b16 aes16 b4 | % 17
  aes4 g8 aes8 g8 aes8 | % 18
  b4 aes8 b8 aes8 b8 | % 19
  c'4 bes8 c'16 bes16 c'4 | % 20
  b4\< aes8 b8 aes8 b8 | % 21
  d'8 c'16 d'16 c'8 d'4. | % 22
  aes4 bes8 c'16 ees'16 f'4 \breathe | % 23
  g2.\! | % 24
  \break
  \mark \default r8 f'8-.\mf f'8-. r8 f'8-. f'8-. | % 25
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. | % 26
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 27
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. | % 28
  r8 ees'8-.\> ees'8-. r8 ees'8-. ees'8-. | % 29
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 30
  r8 f'8-.^\markup { \italic "rit." } f'8-. r8 f'8-. f'8-. | % 31
  r8 ees'8-.\!\mp ees'8-. r8 ees'8-. ees'8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key dis \minor \tempo "Allegretto" 4 = 90 \mark \default r4 fis'2--\mp fis'4-- | % 1
  r4 fis'2-- fis'4-- | % 2
  r4 gis'2-- gis'4-- | % 3
  r4 eis'2-- eis'4-- | % 4
  r4 fis'2-- fis'4-- | % 5
  r4 dis'2-- dis'4-- | % 6
  r4 dis'2-- dis'4-- | % 7
  r4 cisis'2-- cisis'4-- | % 8
  \break
  \mark \default r4 fis'4-. r4 fis'4-. | % 9
  r4 fis'4-. r4 fis'4-. | % 10
  r4 gis'4-. r4 gis'4-. | % 11
  r4 eis'4-. r4 eis'4-. | % 12
  r4 fis'4-.\< r4 fis'4-. | % 13
  r4 dis'4-. r4 dis'4-. | % 14
  r4 dis'4-. r4 dis'4-. | % 15
  r4 cisis'4-.\! r4 cisis'4-. | % 16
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
  \mark \default ais2\f b2 | % 25
  b4-. \tuplet 3/2 { cis'4-. dis'8-. } cis'4-. dis'4-. | % 26
  dis'4-. \tuplet 3/2 { cis'4-. b8-. } ais4-. cis'4-. | % 27
  cisis'4. dis'8-. dis'4-. eis'4-. \breathe | % 28
  dis'4-.\> eis'8-. eis'4-. dis'8-. eis'4-. | % 29
  dis'2 eis'4-. fis'4-. | % 30
  eis'16-.^\markup { \italic "rit." } cisis'16-. ais8-. b4-. dis'2 | % 31
  dis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key aes \major \tempo "Waltz" 4 = 112 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ees'8\mf des'16 bes16 c'4 des'4 | % 9
  c'4 des'8 f'16 ees'16 c'4 | % 10
  des'4 c'8 aes16 bes16 c'4 | % 11
  bes8 c'16 ees'16 des'4 bes4 | % 12
  c'4\< bes8 g16 aes16 bes4 | % 13
  aes4 \tuplet 3/2 { bes8 des'8 c'8 } aes4 | % 14
  c'4 c'4 des'4 \breathe | % 15
  ees'2.\! | % 16
  \break
  \tempo "Più mosso" 4 = 120 \mark \default r4 c'4-.\f c'4-. | % 17
  r4 bes4-. bes4-. | % 18
  r4 aes4-. aes4-. | % 19
  r4 bes4-. bes4-. | % 20
  r4 c'4-.\< c'4-. | % 21
  r4 des'4-. des'4-. | % 22
  r4 des'4-. des'4-. | % 23
  r4 ees'4-.\! ees'4-. | % 24
  \break
  \mark \default ees'8\mf des'16 bes16 c'4 des'4 | % 25
  c'4 des'8 f'16 ees'16 c'4 | % 26
  g'8 f'16 des'16 ees'4 f'4 | % 27
  ees'4 \tuplet 3/2 { f'8 aes'8 g'8 } ees'4 | % 28
  f'4\> ees'4 ees'4 | % 29
  des'4 c'4 bes4 | % 30
  ees'2^\markup { \italic "rit." } \breathe bes4 | % 31
  aes2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key cis \major \tempo "Andante" 4 = 88 \mark \default r4 eis'4-.\mf | % 1
  r4 eis'4-. | % 2
  r4 dis'4-. | % 3
  r4 dis'4-. | % 4
  r4 eis'4-. | % 5
  r4 eis'4-. | % 6
  r4 fis'4-. | % 7
  r4 eis'4-. | % 8
  \break
  \key fis \major \mark \default b2\mp | % 9
  b2 | % 10
  gis2 | % 11
  ais2 | % 12
  ais2\< | % 13
  b2 | % 14
  ais2 | % 15
  ais2\! | % 16
  \break
  \key cis \major \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default r4 eis'4--\f | % 25
  r4 eis'4-- | % 26
  r4 eis'4-- | % 27
  r4 fis'4-- | % 28
  r4 eis'4--\> | % 29
  r4 dis'4-- | % 30
  r4 dis'4--^\markup { \italic "rit." } | % 31
  r4 eis'4--\!\mp | % 32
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
  \mark \default ais1~--\mp ais4 | % 9
  ais1~-- ais4 | % 10
  ais1~-- ais4 \breathe | % 11
  gisis1~-- gisis4 | % 12
  ais1~--\< ais4 | % 13
  ais1~-- ais4 \breathe | % 14
  ais1~-- ais4 | % 15
  gisis1~--\! gisis4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default ais1~--\mf ais4 \breathe | % 17
  ais1~-- ais4 | % 18
  ais1~-- ais4 | % 19
  gisis1~-- gisis4 \breathe | % 20
  ais1~--\< ais4 | % 21
  ais1~-- ais4 | % 22
  ais1~-- ais4 \breathe | % 23
  gisis1~--\! gisis4 | % 24
  \break
  \mark \default ais4\f bis4 bis4 ais4 gis4 | % 25
  ais2 fis4 gis4 ais4 \breathe | % 26
  ais2 fis4 gis2 | % 27
  gisis2 ais2. | % 28
  ais2.\> \breathe ais2 | % 29
  ais4. fis8 eis4 gis4 ais4 | % 30
  gisis4^\markup { \italic "rit." } gisis8 ais8 bis4 cis'2 | % 31
  ais1~\!\mp ais4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key cis \major \tempo "Moderato" 4 = 92 \mark \default r4 cis'2--\mp cis'4-- | % 1
  r4 bis2-- bis4-- | % 2
  r4 cis'2-- cis'4-- | % 3
  r4 bis2-- bis4-- | % 4
  r4 cis'2-- cis'4-- | % 5
  r4 bis2-- bis4-- | % 6
  r4 cis'2-- cis'4-- | % 7
  r4 bis2-- bis4-- | % 8
  \break
  \mark \default r4 cis'4-. r4 cis'4-. | % 9
  r4 bis4-. r4 bis4-. | % 10
  r4 cis'4-. r4 cis'4-. | % 11
  r4 bis4-. r4 bis4-. | % 12
  r4 cis'4-.\< r4 cis'4-. | % 13
  r4 bis4-. r4 bis4-. | % 14
  r4 cis'4-. r4 cis'4-. | % 15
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
  \mark \default eis4-.\f \tuplet 3/2 { eis4-. eis8-. } eis4-. fis4-. | % 25
  gis2 \tuplet 3/2 { eis4-. gis8-. } bis4-. | % 26
  cis'4-. dis'8.-. eis'16-. dis'2 | % 27
  dis'8-. cis'16-. dis'16-. eis'4-. fis'2 | % 28
  eis'4-.\> dis'4-. dis'8-. eis'8-. dis'4-. \breathe | % 29
  cis'4-. dis'8-. eis'16-. fis'16-. dis'2 | % 30
  dis'4-.^\markup { \italic "rit." } bis4-. ais8-. gis16-. ais16-. bis4-. | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Bossa nova" 4 = 102 \mark \default r8 c'8-.\mf r8 c'8-. r8 c'8-. r8 c'8-. | % 1
  r8 c'8-. r8 c'8-. r4 c'4-. | % 2
  r8 des'8-. r8 des'8-. r8 des'8-. r8 des'8-. | % 3
  r8 ees'8-. r8 ees'8-. r4 ees'4-. | % 4
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 5
  r8 c'8-. r8 c'8-. r4 c'4-. | % 6
  r8 des'8-. r8 des'8-. r8 des'8-. r8 des'8-. | % 7
  r8 c'8-. r8 c'8-. r4 c'4-. | % 8
  \break
  \key ees \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 110 \mark \default f'4-. \tuplet 3/2 { f'4-. g'8-. } bes'4-. bes'4-. | % 17
  aes'4-. c''4-. aes'2 | % 18
  ees'4-. \tuplet 3/2 { ees'4-. f'8-. } aes'4-. aes'4-. | % 19
  g'4-. bes'4-. g'2 | % 20
  f'4-.\< \tuplet 3/2 { f'4-. g'8-. } bes'2 \breathe | % 21
  aes'4-. c''4-. aes'2 | % 22
  f'2 des'2 | % 23
  ees'1\! | % 24
  \break
  \mark \default r8 c'8-.\f r8 c'8-. r8 c'8-. r8 c'8-. | % 25
  r8 c'8-. r8 c'8-. r4 c'4-. | % 26
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 27
  r8 bes8-. r8 bes8-. r4 bes4-. | % 28
  r8 aes8-.\> r8 aes8-. r8 aes8-. r8 aes8-. | % 29
  r8 bes8-. r8 bes8-. r4 bes4-. | % 30
  r8 bes8-.^\markup { \italic "rit." } r8 bes8-. r8 bes8-. r8 bes8-. | % 31
  r8 c'8-.\!\mp r8 c'8-. r4 c'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key b \major \tempo "Allegretto" 4. = 74 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key e \major \mark \default gis4.\mp b4 a8 | % 9
  fis2. | % 10
  a4. cis'4 b8 | % 11
  gis2. | % 12
  gis4.\< b4 a8 | % 13
  gis2. | % 14
  gis4. a4. \breathe | % 15
  b2.\! | % 16
  \break
  \key b \major \mark \default r8 b8-.\f b8-. r8 b8-. b8-. | % 17
  r8 b8-. b8-. r8 b8-. b8-. | % 18
  r8 b8-. b8-. r8 b8-. b8-. | % 19
  r8 b8-. b8-. r8 b8-. b8-. | % 20
  r8 b8-.\< b8-. r8 b8-. b8-. | % 21
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 22
  r8 gis8-. gis8-. r8 gis8-. gis8-. | % 23
  r8 ais8-.\! ais8-. r8 ais8-. ais8-. \breathe | % 24
  \break
  \mark \default dis'4.\mf cis'4. | % 25
  dis'4. fis'4. | % 26
  cis'4. b4. | % 27
  cis'4. e'4. | % 28
  gis4.\> fis'4. | % 29
  e'4. cis'4. | % 30
  fis'4.^\markup { \italic "rit." } cis'4. \breathe | % 31
  b2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Medium swing" 4 = 120 \mark \default r4 gis4-.\mf r4 gis4-. | % 1
  gis4.-- gis8-. r2 | % 2
  r4 a4-. r4 a4-. | % 3
  a4.-- a8-. r2 | % 4
  r4 gis4-. r4 gis4-. | % 5
  gis4.-- gis8-. r2 | % 6
  r4 fis4-. r4 fis4-. | % 7
  gis4.-- gis8-. r2 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 120 \mark \default r4 e'4-.\mp e'4-. | % 9
  r4 cis'4-. cis'4-. | % 10
  r4 cis'4-. cis'4-. | % 11
  r4 dis'4-. dis'4-. | % 12
  r4 e'4-.\< e'4-. | % 13
  r4 e'4-. e'4-. | % 14
  r4 fis'4-. fis'4-. | % 15
  r4 dis'4-.\! dis'4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 129 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r4 gis4-.\mf r4 gis4-. | % 25
  a4.-- a8-. r2 | % 26
  r4 a4-. r4 a4-. | % 27
  gis4.-- gis8-. r2 | % 28
  r4 a4-.\> r4 a4-. | % 29
  a4.-- a8-. r2 | % 30
  r4 fis4-.^\markup { \italic "rit." } r4 fis4-. | % 31
  gis4.--\!\mp gis8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key cis \major \tempo "Andante" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default gis2.--\mp | % 9
  ais2.-- | % 10
  ais2.-- | % 11
  bis2.-- \breathe | % 12
  cis'2.--\< | % 13
  cis'2.-- | % 14
  cis'2.-- | % 15
  dis'2.--\! \breathe | % 16
  \break
  \mark \default gis2.--\mf | % 17
  ais2.-- | % 18
  ais2.-- | % 19
  bis2.-- \breathe | % 20
  cis'2.--\< | % 21
  cis'2.-- | % 22
  cis'2.-- | % 23
  dis'2.--\! \breathe | % 24
  \break
  \mark \default eis'2\f dis'8 dis'8 | % 25
  eis'4 dis'8. fis'16 gis'4 | % 26
  ais'4 bis'2 | % 27
  bis'4 bis'8. ais'16 gis'4 \breathe | % 28
  gis'4\> fis'8 ais'8 gis'4 | % 29
  ais'4 bis'8 ais'4 gis'8 | % 30
  gis'8^\markup { \italic "rit." } fis'16 gis'16 ais'4 bis'4 | % 31
  cis''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key fis \major \tempo "Moderato" 4 = 90 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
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
  \key fis \major \tempo "Più mosso" 4 = 97 \mark \default ais1~--\mf ais4 | % 17
  b1~-- b4 | % 18
  ais1~-- ais4 | % 19
  gis1~-- gis4 \breathe | % 20
  ais1~--\< ais4 | % 21
  b1~-- b4 | % 22
  ais1~-- ais4 | % 23
  b1~--\! b4 \breathe | % 24
  \break
  \mark \default ais'2\f gis'2. | % 25
  gis'4. fis'8 eis'4 gis'2 | % 26
  gis'2. fis'2 | % 27
  fis'4. eis'8 dis'4 fis'2 \breathe | % 28
  dis''2\> cis''4 cis''2 | % 29
  b'2 ais'4 gis'2 | % 30
  cis''1^\markup { \italic "rit." } gis'4 | % 31
  fis''1~\!\mp fis''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Moderato" 4 = 80 \mark \default r4 b2--\mp b4-- | % 1
  r4 gis2-- gis4-- | % 2
  r4 gis2-- gis4-- | % 3
  r4 fisis2-- fisis4-- | % 4
  r4 b2-- b4-- | % 5
  r4 gis2-- gis4-- | % 6
  r4 gis2-- gis4-- | % 7
  r4 fisis2-- fisis4-- | % 8
  \break
  \mark \default r4 b4-. r4 b4-. | % 9
  r4 gis4-. r4 gis4-. | % 10
  r4 gis4-. r4 gis4-. | % 11
  r4 fisis4-. r4 fisis4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 gis4-. r4 gis4-. | % 14
  r4 gis4-. r4 gis4-. | % 15
  r4 fisis4-.\! r4 fisis4-. | % 16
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
  \mark \default gis4-.\f fis4-. gis8-. ais8-. b4-. | % 25
  b4-. dis'8-. b4-. ais8-. fis4-. | % 26
  gis4-. ais8-. ais4-. gis4. | % 27
  ais2 \breathe b4. ais8-. | % 28
  gis'16-.\> e'16-. dis'8-. cis'4-. e'2 | % 29
  e'4. fis'8-. gis'2 | % 30
  fisis'4-.^\markup { \italic "rit." } gis'8-. e'4-. gis'8-. ais'4-. \breathe | % 31
  gis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Adagio" 4 = 70 \mark \default r4 ees'2--\p ees'4-- | % 1
  r4 ees'2-- ees'4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 des'2-- des'4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 c'2-- c'4-- | % 8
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
  \tempo "Più mosso" 4 = 75 \mark \default aes1--\f | % 17
  bes1-- | % 18
  bes1-- | % 19
  aes1-- \breathe | % 20
  aes1--\< | % 21
  aes1-- | % 22
  bes1-- | % 23
  g1--\! \breathe | % 24
  \break
  \mark \default c'2--\mf ees'2-- | % 25
  des'4 ees'4 des'8 c'16 ees'16 c'4 | % 26
  ees'2-- g'2-- | % 27
  f'4 g'4 f'16 ees'16 g'8 ees'4 \breathe | % 28
  f'2--\> ees'2-- | % 29
  des'2-- bes2-- | % 30
  ees'2.--^\markup { \italic "rit." } bes4 | % 31
  aes1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Rhumba" 4 = 114 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default c'8-.\mp aes4-. bes8-. aes2 | % 9
  bes4. bes8-. aes2 | % 10
  bes8-. g4-. aes8-. g2 | % 11
  aes2 aes4. g8-. | % 12
  c'8-.\< ees'4-. des'8-. ees'2 \breathe | % 13
  des'8-. f'4-. ees'8-. f'2 | % 14
  c'2 c'4-. des'4-. | % 15
  ees'1\! | % 16
  \break
  \key f \minor \mark \default r8 c'8-.\mf r8 c'8-. r8 c'8-. r8 c'8-. | % 17
  r8 c'8-. r8 c'8-. r4 c'4-. | % 18
  r8 des'8-. r8 des'8-. r8 des'8-. r8 des'8-. | % 19
  r8 c'8-. r8 c'8-. r4 c'4-. | % 20
  r8 bes8-.\< r8 bes8-. r8 bes8-. r8 bes8-. | % 21
  r8 aes8-. r8 aes8-. r4 aes4-. | % 22
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 23
  r8 g8-.\! r8 g8-. r4 g4-. | % 24
  \break
  \mark \default aes4-.\f c'2 bes4-. | % 25
  c'1 | % 26
  g4-. bes2 aes4-. | % 27
  bes1 | % 28
  des'2\> c'4-. c'4-. \breathe | % 29
  bes2 ees'4-. g'4-. | % 30
  c'2.^\markup { \italic "rit." } g'4-. | % 31
  f'1\!\mp | % 32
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
  \mark \default r4 ais4-.\mp r4 ais4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 cis'4-. r4 cis'4-. | % 11
  r4 cis'4-. r4 cis'4-. | % 12
  r4 dis'4-.\< r4 dis'4-. | % 13
  r4 dis'4-. r4 dis'4-. | % 14
  r4 eis'4-. r4 eis'4-. | % 15
  r4 eis'4-.\! r4 eis'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default ais1--\mf | % 17
  b1-- | % 18
  cis'1-- \breathe | % 19
  cis'1-- | % 20
  dis'1--\< | % 21
  dis'1-- \breathe | % 22
  eis'1-- | % 23
  eis'1--\! | % 24
  \break
  \mark \default ais2\f b4 gis4 \breathe | % 25
  gis4 fis4 fis4. gis8 | % 26
  gis2 fis4. fis8 | % 27
  fis2 eis2 \breathe | % 28
  fis8\> ais4 cis'8 b2 | % 29
  \tuplet 3/2 { b4 ais8 } cis'4 b2 | % 30
  cisis'4^\markup { \italic "rit." } eis'8 fis'8 dis'4 eis'4 \breathe | % 31
  dis'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegro" 4 = 90 \mark \default r4 ees'2--\mp ees'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 ees'2-- ees'4-- | % 3
  r4 d'2-- d'4-- | % 4
  r4 ees'2-- ees'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 ees'2-- ees'4-- | % 7
  r4 bes2-- bes4-- | % 8
  \break
  \mark \default r4 ees'4-. r4 ees'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 ees'4-.\< r4 ees'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 ees'4-. r4 ees'4-. | % 15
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
  \mark \default bes2\f g4-. f4-. | % 25
  f8-. f4-. g8-. f2 | % 26
  aes2 bes2 | % 27
  bes4-. c'8-. d'4-. ees'8-. g'4-. \breathe | % 28
  ees'4-.\> d'4-. ees'8.-. d'16-. ees'4-. | % 29
  ees'16-. g'16-. bes'8-. aes'4-. g'2 | % 30
  f'4-.^\markup { \italic "rit." } g'8-. ees'8-. f'4-. ees'4-. | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Tempo di marcia" 4 = 108 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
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
  \key ais \minor \tempo "Più mosso" 4 = 116 \mark \default r4 ais4-. r4 ais4-. | % 17
  r4 ais4-. r4 ais4-. | % 18
  r4 bis4-. r4 bis4-. | % 19
  r4 bis4-. r4 bis4-. | % 20
  r4 ais4-.\< r4 ais4-. | % 21
  r4 ais4-. r4 ais4-. | % 22
  r4 ais4-. r4 ais4-. | % 23
  r4 gisis4-.\! r4 gisis4-. | % 24
  \break
  \mark \default cis'2\ff eis'4-. cis'4-. | % 25
  cis'4-. dis'8-. cis'4-. dis'8-. eis'4-. | % 26
  dis'2 fis'4-. dis'4-. | % 27
  dis'4-. eis'8-. dis'8-. eis'4-. fis'4-. | % 28
  fis'2.\> eis'4-. \breathe | % 29
  dis'2. bis4-. | % 30
  eis'2.^\markup { \italic "rit." } bis4-. | % 31
  ais1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key dis \minor \tempo "Allegretto" 4 = 86 \mark \default r4 fis'4-.\mf r4 fis'4-. | % 1
  r4 gis'4-. r4 gis'4-. | % 2
  r4 fis'4-. r4 fis'4-. | % 3
  r4 gis'4-. r4 gis'4-. | % 4
  r4 fis'4-. r4 fis'4-. | % 5
  r4 gis'4-. r4 gis'4-. | % 6
  r4 gis'4-. r4 gis'4-. | % 7
  r4 fis'4-. r4 fis'4-. | % 8
  \break
  \key fis \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key dis \minor \mark \default ais1-- | % 17
  ais1-- | % 18
  b1-- | % 19
  ais1-- \breathe | % 20
  gis1--\< | % 21
  fis1-- | % 22
  gis1-- | % 23
  eis1--\! \breathe | % 24
  \break
  \mark \default ais4.\f b8 ais2 | % 25
  ais8 b4 ais8 gis2 | % 26
  b4. cis'8 b2 | % 27
  gis8 ais4 gis8 fis2 \breathe | % 28
  b2\> ais2 | % 29
  gis2 eis'2 | % 30
  ais2.^\markup { \italic "rit." } eis'4 | % 31
  dis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegro maestoso" 2 = 48 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 48 \mark \default bes4.->\mp c'8 bes4 | % 9
  bes8-> c'4 bes8 aes4 | % 10
  c'4.-> d'8 c'4 \breathe | % 11
  aes8-> bes4 aes8 g4 | % 12
  bes4.->\< c'8 bes4 | % 13
  bes8-> c'4 bes8 aes4 \breathe | % 14
  c'2-> aes4 | % 15
  bes2.->\! | % 16
  \break
  \time 4/4 \tempo "Più mosso" 2 = 51 \mark \default bes1--\f | % 17
  bes1-- \breathe | % 18
  bes1-- | % 19
  aes1-- | % 20
  g1--\< | % 21
  g1-- | % 22
  aes1-- \breathe | % 23
  bes1--\! | % 24
  \break
  \mark \default bes4.->\ff c'8 bes2 | % 25
  bes8-> c'4 bes8 aes2 | % 26
  c'4.-> d'8 c'2 | % 27
  aes8-> bes4 aes8 g2 \breathe | % 28
  c'2->\> bes2 | % 29
  aes2-> f'2 | % 30
  bes2.->^\markup { \italic "rit." } f'4 | % 31
  ees'1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key f \minor \tempo "Moderato" 4 = 74 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default aes1~--\mp aes4 | % 9
  bes1~-- bes4 | % 10
  g1~-- g4 \breathe | % 11
  aes1~-- aes4 | % 12
  aes1~--\< aes4 | % 13
  bes1~-- bes4 \breathe | % 14
  g1~-- g4 | % 15
  g1~--\! g4 | % 16
  \break
  \mark \default aes1~--\mf aes4 \breathe | % 17
  bes1~-- bes4 | % 18
  g1~-- g4 | % 19
  aes1~-- aes4 \breathe | % 20
  aes1~--\< aes4 | % 21
  bes1~-- bes4 | % 22
  g1~-- g4 \breathe | % 23
  g1~--\! g4 | % 24
  \break
  \mark \default c''2\f aes'4 bes'8 c''8 bes'4 | % 25
  bes'4 aes'4 g'4 aes'8 bes'8 g'4 \breathe | % 26
  g'4 g'4 aes'4 bes'4 g'4 | % 27
  aes'4. c''8 bes'4 bes'2 | % 28
  aes'4.\> g'8 f'4 ees'2 \breathe | % 29
  f'4. aes'8 g'4 f'4 ees'4 | % 30
  e'8^\markup { \italic "rit." } g'4 aes'8 c''4 des''2 | % 31
  f''1~\!\mp f''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \major \tempo "Latin groove" 4 = 110 \mark \default r8 dis'8-.\mf r8 dis'8-. r8 dis'8-. r8 dis'8-. | % 1
  r8 e'8-. r8 e'8-. r4 e'4-. | % 2
  r8 dis'8-. r8 dis'8-. r8 dis'8-. r8 dis'8-. | % 3
  r8 dis'8-. r8 dis'8-. r4 dis'4-. | % 4
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 5
  r8 e'8-. r8 e'8-. r4 e'4-. | % 6
  r8 fis'8-. r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 7
  r8 dis'8-. r8 dis'8-. r4 dis'4-. | % 8
  \break
  \key fis \major \mark \default r8 dis'8-.\mp r8 dis'8-. r8 dis'8-. r8 dis'8-. | % 9
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 10
  r8 cis'8-. r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 11
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 12
  r8 cis'8-.\< r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 13
  r8 b8-. r8 b8-. r4 b4-. | % 14
  r8 b8-. r8 b8-. r8 b8-. r8 b8-. | % 15
  r8 cis'8-.\! r8 cis'8-. r4 cis'4-. | % 16
  \break
  \key b \major \tempo "Più mosso" 4 = 118 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default b2.\f ais4-. | % 25
  b8.-. gis16-. ais4-. cis'2 | % 26
  dis'2. cis'4-. | % 27
  dis'4. b8-. cis'4-. e'4-. | % 28
  gis2\> fis'2 | % 29
  e'2 \breathe cis'2 | % 30
  fis'2.^\markup { \italic "rit." } cis'4-. | % 31
  b1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Allegro" 4 = 100 \mark \default r4 ees'2--\mp ees'4-- | % 1
  r4 ees'2-- ees'4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 des'2-- des'4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 aes2-- aes4-- | % 7
  r4 aes2-- aes4-- | % 8
  \break
  \mark \default r4 ees'4-. r4 ees'4-. | % 9
  r4 ees'4-. r4 ees'4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 des'4-. r4 des'4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 aes4-.\! r4 aes4-. | % 16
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
  \mark \default c'4-.\f des'4-. c'4-. \tuplet 3/2 { bes8-. aes8-. f8-. } | % 25
  g4-. bes4-. aes4-. c'8-. ees'8-. | % 26
  f'4-. des'4-. des'4. ees'8-. | % 27
  f'4. g'8-. ees'4-. des'4-. | % 28
  aes'2.\> \breathe aes'4-. | % 29
  aes'4-. g'4-. bes'4-. c''4-. | % 30
  bes'2^\markup { \italic "rit." } \tuplet 3/2 { c''4-. bes'8-. } g'4-. | % 31
  aes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key c \minor \tempo "Andante" 4. = 36 \mark \default r4 ees'2--\pp ees'2-- ees'4-- | % 1
  r4 ees'2-- ees'2-- ees'4-- | % 2
  r4 g'2-- g'2-- g'4-- | % 3
  r4 f'2-- f'2-- f'4-- | % 4
  r4 ees'2-- ees'2-- ees'4-- | % 5
  r4 ees'2-- ees'2-- ees'4-- | % 6
  r4 d'2-- d'2-- d'4-- | % 7
  r4 ees'2-- ees'2-- ees'4-- | % 8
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
  \tempo "Più mosso" 4. = 38 \mark \default aes'2.--\mp f'2.-- | % 17
  d'4. g'4 f'8 g'4. aes'4. \breathe | % 18
  b'2.-- g'2.-- | % 19
  ees'4. aes'4 g'8 aes'4. bes'4. \breathe | % 20
  c''2.--\< aes'2.-- | % 21
  f'4 b'8 aes'4. b'4. c''4. \breathe | % 22
  aes2.-- c'4. f'4. | % 23
  g1.--\! | % 24
  \break
  \mark \default r4 c'2--\p c'2-- c'4-- | % 25
  r4 c'2-- c'2-- c'4-- | % 26
  r4 ees'2-- ees'2-- ees'4-- | % 27
  r4 aes'2-- aes'2-- aes'4-- | % 28
  r4 aes'2--\> aes'2-- aes'4-- | % 29
  r4 f'2-- f'2-- f'4-- | % 30
  r4 f'2--^\markup { \italic "rit." } f'2-- f'4-- | % 31
  r4 ees'2--\!\mp ees'2-- ees'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key fis \major \tempo "March" 4 = 106 \mark \default r4 ais4-.\mf r4 ais4-. | % 1
  r4 b4-. r4 b4-. | % 2
  r4 cis'4-. r4 cis'4-. | % 3
  r4 ais4-. r4 ais4-. | % 4
  r4 ais4-. r4 ais4-. | % 5
  r4 b4-. r4 b4-. | % 6
  r4 cis'4-. r4 cis'4-. | % 7
  r4 ais4-. r4 ais4-. | % 8
  \break
  \key b \major \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key fis \major \mark \default r4 cis'4-.\f r4 cis'4-. | % 17
  r4 dis'4-. r4 dis'4-. | % 18
  r4 dis'4-. r4 dis'4-. | % 19
  r4 eis'4-. r4 eis'4-. | % 20
  r4 gis'4-.\< r4 gis'4-. | % 21
  r4 fis'4-. r4 fis'4-. | % 22
  r4 gis'4-. r4 gis'4-. | % 23
  r4 eis'4-.\! r4 eis'4-. | % 24
  \break
  \mark \default ais2\ff gis2 | % 25
  fis4-. fis4-. eis4-. gis4-. | % 26
  cis'2 b2 | % 27
  ais4-. ais4-. gis4-. b4-. | % 28
  dis'2\> \breathe cis'2 | % 29
  b2 gis2 | % 30
  cis'2.^\markup { \italic "rit." } gis4-. | % 31
  fis'1\!\mp | % 32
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
  \mark \default gis2\f ais4 | % 25
  gis2 e8 gis8 | % 26
  ais16 b16 ais16 gis16 ais4 ais4 | % 27
  b4 ais8 b16 cis'16 b4 \breathe | % 28
  b2\> cis'4 | % 29
  cis'4 dis'8 e'16 e'16 dis'4 | % 30
  dis'4^\markup { \italic "rit." } b8. b16 ais4 | % 31
  gis2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key cis \major \tempo "Allegretto" 4 = 84 \mark \default r4 eis'2--\mp eis'4-- | % 1
  r4 eis'2-- eis'4-- | % 2
  r4 fis'2-- fis'4-- | % 3
  r4 dis'2-- dis'4-- | % 4
  r4 eis'2-- eis'4-- | % 5
  r4 eis'2-- eis'4-- | % 6
  r4 fis'2-- fis'4-- | % 7
  r4 dis'2-- dis'4-- | % 8
  \break
  \mark \default r4 eis'4-. r4 eis'4-. | % 9
  r4 eis'4-. r4 eis'4-. | % 10
  r4 fis'4-. r4 fis'4-. | % 11
  r4 dis'4-. r4 dis'4-. | % 12
  r4 eis'4-.\< r4 eis'4-. | % 13
  r4 eis'4-. r4 eis'4-. | % 14
  r4 fis'4-. r4 fis'4-. | % 15
  r4 dis'4-.\! r4 dis'4-. | % 16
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
  \mark \default gis16-.\f ais16-. fis16-. ais16-. ais4-. cis'2 | % 25
  \tuplet 3/2 { cis'4-. eis'8-. } fis'4-. dis'2 | % 26
  cis'4-. dis'8-. eis'16-. cis'16-. dis'2 | % 27
  dis'4-. cis'4-. ais4-. bis4-. \breathe | % 28
  cis''4.\> ais'8-. ais'4-. gis'4-. | % 29
  fis'8-. eis'4-. cis'4-. cis'4-. bis8-. | % 30
  bis4.^\markup { \italic "rit." } cis'8-. cis'2 | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Medium swing" 4 = 104 \mark \default r4 cis'4-.\mf r4 cis'4-. | % 1
  bis4.-- bis8-. r2 | % 2
  r4 cis'4-. r4 cis'4-. | % 3
  dis'4.-- dis'8-. r2 | % 4
  r4 cis'4-. r4 cis'4-. | % 5
  bis4.-- bis8-. r2 | % 6
  r4 dis'4-. r4 dis'4-. | % 7
  cis'4.-- cis'8-. r2 | % 8
  \break
  \key cis \major \mark \default r4 dis'4-.\mp r4 dis'4-. | % 9
  dis'4.-- dis'8-. r2 | % 10
  r4 dis'4-. r4 dis'4-. | % 11
  eis'4.-- eis'8-. r2 | % 12
  r4 eis'4-.\< r4 eis'4-. | % 13
  fis'4.-- fis'8-. r2 | % 14
  r4 fis'4-. r4 fis'4-. | % 15
  eis'4.--\! eis'8-. r2 | % 16
  \break
  \key ais \minor \tempo "Più mosso" 4 = 112 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default eis'4\mf dis'4 cis'8 eis'8 eis'4 | % 25
  dis'4 cis'4 bis8 dis'8 dis'4 | % 26
  eis'4 dis'4 cis'8 eis'8 eis'4 | % 27
  fis'4 eis'4 dis'8 fis'8 fis'4 | % 28
  fis'2\> eis'4 eis'4 \breathe | % 29
  dis'2 cis'4 bis4 | % 30
  eis'2.^\markup { \italic "rit." } bis4 | % 31
  ais1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Bossa nova" 4 = 108 \mark \default r8 g'8-.\mf r8 g'8-. r8 g'8-. r8 g'8-. | % 1
  r8 g'8-. r8 g'8-. r4 g'4-. | % 2
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 3
  r8 aes'8-. r8 aes'8-. r4 aes'4-. | % 4
  r8 aes'8-. r8 aes'8-. r8 aes'8-. r8 aes'8-. | % 5
  r8 aes'8-. r8 aes'8-. r4 aes'4-. | % 6
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 7
  r8 g'8-. r8 g'8-. r4 g'4-. | % 8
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
  \key ees \major \mark \default ees'4-. d'8-. bes4-. g4. | % 17
  bes2 aes8-. c'8-. ees'4-. | % 18
  \tuplet 3/2 { f'4-. ees'8-. } c'4-. aes2 | % 19
  c'4-. bes8.-. d'16-. f'2 | % 20
  g'4-.\< f'4-. d'4. bes8-. \breathe | % 21
  d'4-. c'4-. ees'4-. g'4-. | % 22
  c'4-. bes4-. aes2 | % 23
  bes1\! | % 24
  \break
  \mark \default r8 d'8-.\f r8 d'8-. r8 d'8-. r8 d'8-. | % 25
  r8 ees'8-. r8 ees'8-. r4 ees'4-. | % 26
  r8 ees'8-. r8 ees'8-. r8 ees'8-. r8 ees'8-. | % 27
  r8 ees'8-. r8 ees'8-. r4 ees'4-. | % 28
  r8 ees'8-.\> r8 ees'8-. r8 ees'8-. r8 ees'8-. | % 29
  r8 f'8-. r8 f'8-. r4 f'4-. | % 30
  r8 f'8-.^\markup { \italic "rit." } r8 f'8-. r8 f'8-. r8 f'8-. | % 31
  r8 g'8-.\!\mp r8 g'8-. r4 g'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Straight eighths" 4 = 110 \mark \default r4 ais4->\mf r4 ais4-> | % 1
  r4 ais4-> r4 ais4-> | % 2
  r4 gis4-> r4 gis4-> | % 3
  r4 b4-> r4 b8-> b8-> | % 4
  r4 ais4-> r4 ais4-> | % 5
  r4 ais4-> r4 ais4-> | % 6
  r4 b4-> r4 b4-> | % 7
  r4 ais4-> r4 ais8-> ais8-> | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default r4 b4->\f r4 b4-> | % 17
  r4 ais4-> r4 ais4-> | % 18
  r4 b4-> r4 b4-> | % 19
  r4 b4-> r4 b8-> b8-> | % 20
  r4 b4->\< r4 b4-> | % 21
  r4 ais4-> r4 ais4-> | % 22
  r4 b4-> r4 b4-> | % 23
  r4 cis'4->\! r4 cis'8-> cis'8-> | % 24
  \break
  \mark \default \tuplet 3/2 { cis'4->\ff eis'8 } dis'4 cis'2 | % 25
  ais2-> ais4. cis'8 | % 26
  eis'2-> gis'8 fis'8 eis'4 | % 27
  cis'2-> cis'4. eis'8 | % 28
  \tuplet 3/2 { dis'4->\> dis'8 } cis'4 cis'2 \breathe | % 29
  \tuplet 3/2 { b4-> ais8 } ais4 gis2 | % 30
  cis'2.->^\markup { \italic "rit." } gis4 | % 31
  fis'1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Adagio" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ais4-.\mp r4 ais4-. | % 9
  r4 ais4-. r4 ais4-. | % 10
  r4 ais4-. r4 ais4-. | % 11
  r4 bis4-. r4 bis4-. | % 12
  r4 cis'4-.\< r4 cis'4-. | % 13
  r4 cis'4-. r4 cis'4-. | % 14
  r4 dis'4-. r4 dis'4-. | % 15
  r4 bis4-.\! r4 bis4-. | % 16
  \break
  \mark \default ais1--\mf | % 17
  ais1-- | % 18
  ais1-- \breathe | % 19
  bis1-- | % 20
  cis'1--\< | % 21
  cis'1-- | % 22
  dis'1-- \breathe | % 23
  bis1--\! | % 24
  \break
  \mark \default \tuplet 3/2 { eis'8\f gis'8 eis'8 } eis'4 gis'2 | % 25
  ais'4 ais'4 fis'8 dis'8 fis'4 | % 26
  fis'8 eis'4 fis'8 ais'2 \breathe | % 27
  gisis'4 fis'8 eis'4 dis'4. | % 28
  eis'8\> eis'16 dis'16 eis'4 gis'2 | % 29
  ais'4 bis'4 gis'4 fis'4 | % 30
  eis'4^\markup { \italic "rit." } eis'8 fis'4 ais'4. \breathe | % 31
  ais'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key cis \minor \tempo "Alla marcia" 4 = 102 \mark \default r8 e'8-.\mf r8 e'8-. | % 1
  r8 e'8-. r8 e'8-. | % 2
  r8 dis'8-. r8 dis'8-. | % 3
  r8 fis'8-. r8 fis'8-. | % 4
  r8 e'8-. r8 e'8-. | % 5
  r8 e'8-. r8 e'8-. | % 6
  r8 dis'8-. r8 dis'8-. | % 7
  r8 e'8-. r8 e'8-. | % 8
  \break
  \key e \major \mark \default r8 b8-.\f r8 b8-. | % 9
  r8 b8-. r8 b8-. | % 10
  r8 cis'8-. r8 cis'8-. | % 11
  r8 cis'8-. r8 cis'8-. | % 12
  r8 dis'8-.\< r8 dis'8-. | % 13
  r8 e'8-. r8 e'8-. | % 14
  r8 e'8-. r8 e'8-. | % 15
  r8 e'8-.\! r8 e'8-. | % 16
  \break
  \key cis \minor \tempo "Più mosso" 4 = 110 \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default r8 fis'8-.\ff r8 fis'8-. | % 25
  r8 e'8-. r8 e'8-. | % 26
  r8 dis'8-. r8 dis'8-. | % 27
  r8 e'8-. r8 e'8-. | % 28
  r8 e'8-.\> r8 e'8-. | % 29
  r8 dis'8-. r8 dis'8-. | % 30
  r8 fis'8-.^\markup { \italic "rit." } r8 fis'8-. | % 31
  r8 e'8-.\!\mp r8 e'8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Allegretto" 4 = 100 \mark \default r4 cis'2--\mp cis'4-- | % 1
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
  \mark \default \tuplet 3/2 { gis4-.\f eis8-. } eis4-. fis2 | % 25
  fis8-. eis8-. gis16-. bis16-. dis'16-. eis'16-. cis'2 | % 26
  dis'2 eis'2 | % 27
  fis'8.-. dis'16-. eis'4-. dis'2 | % 28
  eis'4-.\> cis'8-. bis16-. cis'16-. fis'2 \breathe | % 29
  fis'2 dis'2 | % 30
  dis'8-.^\markup { \italic "rit." } cis'8-. ais4-. cis'2 | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key f \minor \tempo "Jig tempo" 4. = 46 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \mark \default ees'2.\mp ees'2. | % 9
  ees'4. ees'4. ees'4. ees'4. | % 10
  f'2. \breathe f'2. | % 11
  f'4. f'4. f'4. f'4. | % 12
  f'2.\< f'2. \breathe | % 13
  f'2. f'2. | % 14
  f'2. f'2. | % 15
  e'1.\! | % 16
  \break
  \tempo "Più mosso" 4. = 49 \mark \default r8 c'8-.\f c'8-. r8 c'8-. c'8-. r2. | % 17
  r8 des'8-. des'8-. r8 des'8-. des'8-. r2. | % 18
  r8 c'8-. c'8-. r8 c'8-. c'8-. r2. | % 19
  r8 bes8-. bes8-. r8 bes8-. bes8-. r2. | % 20
  r8 aes8-.\< aes8-. r8 aes8-. aes8-. r2. | % 21
  r8 aes8-. aes8-. r8 aes8-. aes8-. r2. | % 22
  r8 bes8-. bes8-. r8 bes8-. bes8-. r2. | % 23
  r8 g8-.\! g8-. r8 g8-. g8-. r2. | % 24
  \break
  \mark \default c'2.\mf bes2. | % 25
  aes4. bes4. aes4. c'4. | % 26
  des'2. \breathe c'2. | % 27
  bes4. c'4. bes4. des'4. | % 28
  des'2.\> c'2. \breathe | % 29
  bes2. g'2. | % 30
  c'2.^\markup { \italic "rit." } g'2. | % 31
  f'1.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Easy swing" 4 = 112 \mark \default r4 b4-.\mf r4 b4-. | % 1
  ais4.-- ais8-. r2 | % 2
  r4 b4-. r4 b4-. | % 3
  cis'4.-- cis'8-. r2 | % 4
  r4 dis'4-. r4 dis'4-. | % 5
  dis'4.-- dis'8-. r2 | % 6
  r4 cis'4-. r4 cis'4-. | % 7
  b4.-- b8-. r2 | % 8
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
  \key gis \minor \mark \default gis'8\f b'8 gis'8 ais'8 gis'2 | % 17
  ais'8 cis''8 ais'8 b'8 ais'2 | % 18
  b4 dis'8 b16 cis'16 b2 | % 19
  ais'4 \tuplet 3/2 { cis''4 ais'8 } b'4 ais'4 | % 20
  gis'8\< b'8 gis'8 ais'8 gis'2 \breathe | % 21
  fis'8 ais'8 fis'8 gis'8 fis'2 | % 22
  \tuplet 3/2 { e'4 dis'8 } dis'4 cis'2 | % 23
  dis'1\! | % 24
  \break
  \mark \default r4 b4-.\mf r4 b4-. | % 25
  ais4.-- ais8-. r2 | % 26
  r4 b4-. r4 b4-. | % 27
  b4.-- b8-. r2 | % 28
  r4 cis'4-.\> r4 cis'4-. | % 29
  cis'4.-- cis'8-. r2 | % 30
  r4 cis'4-.^\markup { \italic "rit." } r4 cis'4-. | % 31
  b4.--\!\mp b8-. r2 | % 32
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
  \mark \default c'1~--\mp c'4 | % 9
  c'1~-- c'4 | % 10
  des'1~-- des'4 \breathe | % 11
  bes1~-- bes4 | % 12
  c'1~--\< c'4 | % 13
  c'1~-- c'4 \breathe | % 14
  des'1~-- des'4 | % 15
  bes1~--\! bes4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default c'1~--\mf c'4 \breathe | % 17
  c'1~-- c'4 | % 18
  des'1~-- des'4 | % 19
  bes1~-- bes4 \breathe | % 20
  c'1~--\< c'4 | % 21
  c'1~-- c'4 | % 22
  des'1~-- des'4 \breathe | % 23
  bes1~--\! bes4 | % 24
  \break
  \mark \default aes'4\f bes'8 des''8 ees''4 des''2 | % 25
  c''4. bes'8 c''4 c''2 \breathe | % 26
  des''4 c''8 ees''4 c''8 bes'2 | % 27
  bes'2 aes'4 g'4 ees'4 | % 28
  ees'2.\> \breathe ees'2 | % 29
  f'2 g'4 bes'4 c''4 | % 30
  bes'8^\markup { \italic "rit." } c''4 des''8 c''4 aes'2 | % 31
  aes'1~\!\mp aes'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 2 } footer = "Hudson Beat · The Daily Read" }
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
  \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default g8-.\f f4-. aes8-. bes2 | % 25
  aes16-. bes16-. c'8-. d'4-. bes2 | % 26
  bes4-. d'8-. f'16-. d'16-. f'2 | % 27
  d'4-. c'4-. b4-. c'4-. \breathe | % 28
  g'2\> f'4-. g'4-. | % 29
  aes'4-. g'8.-. aes'16-. bes'2 | % 30
  b'4-.^\markup { \italic "rit." } g'4-. b'2 | % 31
  c''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key dis \minor \tempo "Allegro maestoso" 2 = 50 \mark \default fis2\f fis2 | % 1
  eis4 eis4 eis2 | % 2
  gis2 gis2 | % 3
  ais4 ais4 ais2 | % 4
  b2 \breathe b2 | % 5
  b4 b4 b2 | % 6
  ais4 ais4 ais2 | % 7
  ais1 | % 8
  \break
  \key fis \major \mark \default cis'4--\mp cis'2-- cis'4-- \breathe | % 9
  cis'4-- cis'2-- cis'4-- | % 10
  b4-- b2-- b4-- | % 11
  b4-- b2-- b4-- | % 12
  ais4--\< ais2-- ais4-- | % 13
  ais4-- ais2-- \breathe ais4-- | % 14
  b4-- b2-- b4-- | % 15
  ais4--\! ais2-- ais4-- | % 16
  \break
  \key dis \minor \tempo "Più mosso" 2 = 54 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r4 ais4-.\ff r4 ais4-. | % 25
  r4 ais4-. r4 ais4-. | % 26
  r4 gis4-. r4 gis4-. | % 27
  r4 fis4-. r4 fis4-. | % 28
  r4 gis4-.\> r4 gis4-. | % 29
  r4 gis4-. r4 gis4-. | % 30
  r4 gis4-.^\markup { \italic "rit." } r4 gis4-. | % 31
  r4 fis4-.\!\mp r4 fis4-. | % 32
 \bar "|." } }
 } }

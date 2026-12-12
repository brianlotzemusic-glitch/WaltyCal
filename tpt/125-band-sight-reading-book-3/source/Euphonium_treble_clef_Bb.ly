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

\bookpart {  \header { title = "No. 1" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \minor \tempo "Easy swing" 4 = 124 \mark \default r4 fis'4-.\mf r4 fis'4-. | % 1
  fis'4.-- fis'8-. r2 | % 2
  r4 fis'4-. r4 fis'4-. | % 3
  fis'4.-- fis'8-. r2 | % 4
  r4 eis'4-. r4 eis'4-. | % 5
  fis'4.-- fis'8-. r2 | % 6
  r4 gis'4-. r4 gis'4-. | % 7
  a'4.-- a'8-. r2 | % 8
  \break
  \key a \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key fis \minor \mark \default a'2--\f fis'2-- | % 17
  fis'4 fis'4 fis'2-- | % 18
  fis'2-- fis'4 fis'4 | % 19
  eis'4 eis'4 gis'4 gis'4 \breathe | % 20
  gis'2--\< eis'4 eis'4 | % 21
  fis'4 fis'4 fis'4 fis'4 | % 22
  fis'4 b'4 fis'2-- | % 23
  eis'2--\! eis'4 eis'4 \breathe | % 24
  \break
  \mark \default fis'4\mf fis'4 fis'4 fis'4 | % 25
  fis'4 fis'4 fis'2-- | % 26
  gis'2-- gis'4 gis'4 | % 27
  a'4 a'4 a'4 a'4 \breathe | % 28
  fis'1--\> | % 29
  gis'2-- b'4 b'4 | % 30
  eis'4^\markup { \italic "rit." } eis'4 eis'2-- | % 31
  a'2--\!\mp a'4 a'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key fis \dorian \tempo "Tempo di valse" 4 = 122 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default a'4\mf a'4 a'4 | % 9
  gis'4 gis'4 gis'4 | % 10
  fis'4 fis'4 fis'4 | % 11
  gis'4 gis'4 gis'4 | % 12
  fis'4\< fis'4 fis'4 | % 13
  a'4 a'4 a'4 \breathe | % 14
  b'4 b'4 gis'4 | % 15
  gis'4\! gis'4 gis'4 | % 16
  \break
  \tempo "Più mosso" 4 = 131 \mark \default a'4\f a'4 fis'4 | % 17
  a'4 a'4 a'4 | % 18
  a'4 a'4 a'4 | % 19
  b'4 gis'4 gis'4 \breathe | % 20
  b'4\< b'4 b'4 | % 21
  fis'4 fis'4 fis'4 | % 22
  b'4 b'4 gis'4 | % 23
  gis'4\! gis'4 gis'4 | % 24
  \break
  \mark \default fis'4\mf fis'4 fis'4 | % 25
  a'4 a'4 a'4 \breathe | % 26
  fis'4 fis'4 b'4 | % 27
  gis'4 gis'4 b'4 | % 28
  b'4\> b'4 b'4 | % 29
  gis'4 gis'4 b'4 | % 30
  gis'4^\markup { \italic "rit." } gis'4 gis'4 | % 31
  a'4\!\mp a'4 a'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key cis \minor \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default e'2.--\mp | % 9
  dis'2.-- | % 10
  e'2.-- \breathe | % 11
  dis'2.-- | % 12
  e'2.--\< | % 13
  cis'2.-- \breathe | % 14
  cis'2.-- | % 15
  dis'2.--\! | % 16
  \break
  \mark \default gis'4\mf fis'4 fis'8 fis'8 \breathe | % 17
  fis'2 gis'8 a'8 | % 18
  a'4 a'4. cis''8 | % 19
  bis'2. \breathe | % 20
  cis''4\< b'8 cis''4 b'8 | % 21
  a'4 fis'8 gis'16 fis'16 gis'4 | % 22
  a'8 a'4 b'4 cis''8 \breathe | % 23
  dis''4\! cis''4 dis''8 cis''8 | % 24
  \break
  \mark \default gis'2\f gis'4 | % 25
  fis'4 gis'4 a'4 \breathe | % 26
  a'2 b'4 | % 27
  bis'2 bis'4 | % 28
  cis''4\> e''4 dis''4 \breathe | % 29
  cis''2 dis''4 | % 30
  dis''4^\markup { \italic "rit." } cis''2 | % 31
  cis''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Allegro maestoso" 2 = 46 \mark \default g'8\f g'4. g'2 | % 1
  g'8 g'4. g'2 | % 2
  fis'8 fis'4. fis'2 \breathe | % 3
  g'4 g'4 g'2 | % 4
  b'8 b'4. b'2 | % 5
  b'2 b'2 \breathe | % 6
  b'2 b'4 b'4 | % 7
  b'1 | % 8
  \break
  \key g \major \mark \default g'2--\mp b'2-- \breathe | % 9
  g'1-- | % 10
  c''2-- a'4 a'4 | % 11
  fis'4 a'4 fis'2-- \breathe | % 12
  g'1--\< | % 13
  a'2-- c''4 c''4 | % 14
  g'4 g'4 g'2-- \breathe | % 15
  b'2--\! b'4 b'4 | % 16
  \break
  \key e \minor \tempo "Più mosso" 2 = 49 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default b'2--\ff b'2-- | % 25
  c''1-- | % 26
  fis'2-- a'4 a'4 | % 27
  fis'4 fis'4 fis'4 fis'4 \breathe | % 28
  g'1--\> | % 29
  c''2-- a'4 a'4 | % 30
  fis'4^\markup { \italic "rit." } fis'4 fis'2-- | % 31
  g'2--\!\mp \breathe g'4 g'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \dorian \tempo "Allegretto" 4 = 90 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default b8-.\mp a8-. b8-. cis'8-. d'2 | % 9
  cis'2 e'2 | % 10
  e'4. fis'8-. e'2 \breathe | % 11
  fis'4. fis'8-. d'2 | % 12
  g4-.\< fis4-. fis8-. fis8-. a4-. | % 13
  a2 b8-. cis'8-. a4-. \breathe | % 14
  a4-. g4-. a2 | % 15
  a8-.\! b4-. b8-. cis'2 | % 16
  \break
  \mark \default b8-.\mf a8-. b8-. cis'8-. d'2 \breathe | % 17
  cis'2 e'2 | % 18
  e'4. fis'8-. e'2 | % 19
  fis'4. fis'8-. d'2 \breathe | % 20
  g4-.\< fis4-. fis8-. fis8-. a4-. | % 21
  a2 b8-. cis'8-. a4-. | % 22
  a4-. g4-. a2 \breathe | % 23
  a8-.\! b4-. b8-. cis'2 | % 24
  \break
  \mark \default b8-.\f a8-. b8-. cis'8-. d'2 | % 25
  cis'2 e'2 \breathe | % 26
  e'4. fis'8-. e'2 | % 27
  fis'4. fis'8-. d'2 | % 28
  e'4-.\> d'8-. d'4-. e'8-. e'4-. \breathe | % 29
  e'2. cis'4-. | % 30
  d'8-.^\markup { \italic "rit." } e'8-. fis'4-. e'2 | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \mixolydian \tempo "Latin groove" 4 = 110 \mark \default r8 e'8-.\mf r8 e'8-. r8 e'8-. r8 e'8-. | % 1
  r8 e'8-. r8 e'8-. r4 e'4-. | % 2
  r8 fis'8-. r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 3
  r8 gis'8-. r8 gis'8-. r4 gis'4-. | % 4
  r8 b'8-. r8 b'8-. r8 b'8-. r8 b'8-. | % 5
  r8 b'8-. r8 b'8-. r4 b'4-. | % 6
  r8 b'8-. r8 b'8-. r8 b'8-. r8 b'8-. | % 7
  r8 gis'8-. r8 gis'8-. r4 gis'4-. | % 8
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
  \tempo "Più mosso" 4 = 118 \mark \default fis'4 fis'4 fis'4 b'4 | % 17
  b'4 b'4 b'2-- | % 18
  b'2-- b'4 b'4 | % 19
  b'4 b'4 b'4 b'4 \breathe | % 20
  b'2--\< b'4 b'4 | % 21
  b'4 b'4 b'4 b'4 | % 22
  a'4 a'4 a'2-- | % 23
  fis'2--\! fis'4 fis'4 \breathe | % 24
  \break
  \mark \default b'4\f b'4 b'4 gis'4 | % 25
  gis'4 gis'4 gis'2-- | % 26
  fis'2-- fis'4 fis'4 | % 27
  b'4 b'4 b'4 gis'4 \breathe | % 28
  a'1--\> | % 29
  fis'2-- a'4 a'4 | % 30
  fis'4^\markup { \italic "rit." } fis'4 fis'2-- | % 31
  gis'2--\!\mp gis'4 gis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Rock" 4 = 112 \mark \default r4 b'4->\mf r4 b'4-> | % 1
  r4 b'4-> r4 b'4-> | % 2
  r4 b'4-> r4 b'4-> | % 3
  r4 a'4-> r4 a'8-> a'8-> | % 4
  r4 a'4-> r4 a'4-> | % 5
  r4 g'4-> r4 g'4-> | % 6
  r4 ais'4-> r4 ais'4-> | % 7
  r4 b'4-> r4 b'8-> b'8-> | % 8
  \break
  \key d \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key b \minor \mark \default ais'2--\f fis'2-- | % 17
  ais'1-- | % 18
  b'2-- b'4 b'4 | % 19
  b'4 g'4 b'2-- \breathe | % 20
  b'1--\< | % 21
  a'2-- a'4 a'4 | % 22
  b'4 b'4 b'2-- | % 23
  ais'2--\! ais'4 ais'4 \breathe | % 24
  \break
  \mark \default fis'2--\ff fis'2-- | % 25
  a'1-- | % 26
  a'2-- a'4 a'4 | % 27
  a'4 a'4 a'2-- \breathe | % 28
  b'2--\> g'4 g'4 | % 29
  a'4 a'4 a'4 a'4 | % 30
  ais'4^\markup { \italic "rit." } ais'4 ais'2-- | % 31
  fis'2--\!\mp fis'4 fis'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Moderato" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 e'4-.\mp r4 e'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 g'4-. r4 g'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 a'4-. r4 a'4-. | % 14
  r4 gis'4-. r4 gis'4-. | % 15
  r4 gis'4-.\! r4 gis'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default c''2.\mf b'4 | % 17
  a'4 a'8 b'16 g'16 g'2 | % 18
  g'4 a'8. a'16 b'2 \breathe | % 19
  c''4 a'4 b'4 d''4 | % 20
  c''2.\< d''4 | % 21
  d''8. b'16 d''4 e''2 \breathe | % 22
  e''4. d''8 b'4 gis'4 | % 23
  gis'4.\! b'8 a'4 b'4 | % 24
  \break
  \mark \default e'4\f d'4 f'2 \breathe | % 25
  f'4 a'4 g'2 | % 26
  g'4 a'4 g'4 g'4 | % 27
  g'4 b'4 g'4 g'4 \breathe | % 28
  f'4\> a'4 g'2 | % 29
  f'2 g'2 | % 30
  gis'2^\markup { \italic "rit." } \breathe a'2 | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \mixolydian \tempo "Moderato" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default cis'8-.\mp e'8-. fis'8-. d'8-. e'2 | % 9
  e'2. d'4-. | % 10
  d'4-. fis'4-. g'8-. fis'8-. e'4-. | % 11
  d'2. \breathe b4-. | % 12
  cis'4-.\< b8-. a4-. b8-. a4-. | % 13
  b2 a2 | % 14
  a2. b4-. \breathe | % 15
  b16-.\! cis'16-. cis'8-. e'4-. cis'2 | % 16
  \break
  \mark \default cis'8-.\mf e'8-. fis'8-. d'8-. e'2 | % 17
  e'2. d'4-. | % 18
  d'4-. fis'4-. g'8-. fis'8-. e'4-. \breathe | % 19
  d'2. b4-. | % 20
  cis'4-.\< b8-. a4-. b8-. a4-. | % 21
  b2 a2 | % 22
  a2. \breathe b4-. | % 23
  b16-.\! cis'16-. cis'8-. e'4-. cis'2 | % 24
  \break
  \mark \default cis'8-.\f e'8-. fis'8-. d'8-. e'2 | % 25
  e'2. d'4-. \breathe | % 26
  d'4-. fis'4-. g'8-. fis'8-. e'4-. | % 27
  d'2. b4-. | % 28
  a4-.\> b8-. a4-. a4. | % 29
  a2 \breathe b8-. cis'8-. cis'4-. | % 30
  d'8-.^\markup { \italic "rit." } fis'8-. fis'4-. a'2 | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Allegro moderato" 4 = 102 \mark \default a'4--\mf a'2-- a'4-- | % 1
  a'4-- a'2-- a'4-- | % 2
  a'4-- a'2-- a'4-- | % 3
  f'4-- f'2-- \breathe f'4-- | % 4
  f'4-- f'2-- f'4-- | % 5
  a'4-- a'2-- a'4-- | % 6
  a'4-- a'2-- a'4-- \breathe | % 7
  a'4-- a'2-- a'4-- | % 8
  \break
  \key f \major \mark \default f'4\mp f'4 a'4 a'4 | % 9
  f'4 f'4 a'2-- | % 10
  g'2-- \breathe bes'4 bes'4 | % 11
  f'4 f'4 a'4 a'4 | % 12
  g'2--\< g'4 g'4 | % 13
  f'4 f'4 a'4 a'4 \breathe | % 14
  bes'4 bes'4 f'2-- | % 15
  a'2--\! a'4 a'4 | % 16
  \break
  \key d \minor \tempo "Più mosso" 4 = 110 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default a'4\f a'4 a'4 f'4 | % 25
  f'4 f'4 f'2-- | % 26
  g'2-- g'4 c''4 | % 27
  a'4 a'4 a'4 a'4 \breathe | % 28
  f'1--\> | % 29
  g'2-- g'4 g'4 | % 30
  a'4^\markup { \italic "rit." } a'4 a'2-- | % 31
  a'2--\!\mp \breathe a'4 a'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \dorian \tempo "Moderato" 2 = 52 \mark \default e'2.\f e'4 | % 1
  e'2 e'4 e'4 | % 2
  fis'2. fis'4 | % 3
  fis'2 \breathe fis'4 fis'4 | % 4
  e'2. e'4 | % 5
  e'4 e'4 e'4 e'4 | % 6
  g'2 g'2 \breathe | % 7
  c''1 | % 8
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
  \mark \default a'4 a'4 fis'4 fis'4 | % 17
  fis'4 fis'4 fis'2-- | % 18
  b'2-- g'4 g'4 | % 19
  c''4 c''4 c''4 a'4 \breathe | % 20
  g'2--\< g'4 b'4 | % 21
  a'4 a'4 c''4 c''4 | % 22
  b'4 b'4 b'2-- | % 23
  b'2--\! \breathe b'4 b'4 | % 24
  \break
  \mark \default c''4\ff c''4 c''4 c''4 | % 25
  c''4 c''4 c''2-- | % 26
  fis'2-- fis'4 fis'4 \breathe | % 27
  fis'4 fis'4 fis'4 fis'4 | % 28
  a'2--\> fis'4 fis'4 | % 29
  fis'4 fis'4 fis'4 fis'4 | % 30
  g'4^\markup { \italic "rit." } g'4 g'2-- \breathe | % 31
  c''2--\!\mp c''4 c''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \mixolydian \tempo "Andante" 4 = 58 \mark \default r4 d'2--\p d'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 e'2-- e'4-- | % 3
  r4 e'2-- e'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 d'2-- d'4-- | % 7
  r4 d'2-- d'4-- | % 8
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
  \tempo "Più mosso" 4 = 62 \mark \default f'4\f f'4 f'4 a'4 | % 17
  g'1-- \breathe | % 18
  g'2-- g'4 g'4 | % 19
  c''4 c''4 c''2-- \breathe | % 20
  a'2--\< a'4 a'4 | % 21
  g'2-- g'4 b'4 \breathe | % 22
  c''4 c''4 c''2-- | % 23
  a'2--\! a'4 a'4 \breathe | % 24
  \break
  \mark \default g'4\mf g'4 g'4 b'4 | % 25
  g'1-- \breathe | % 26
  f'2-- a'4 a'4 | % 27
  g'4 b'4 g'2-- \breathe | % 28
  g'2--\> g'4 c''4 | % 29
  a'4 a'4 a'4 c''4 \breathe | % 30
  a'4^\markup { \italic "rit." } a'4 a'2-- | % 31
  b'2--\!\mp b'4 b'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \minor \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 e'4-.\mp r4 e'4-. | % 9
  r4 a'4-. r4 a'4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 gis'4-. r4 gis'4-. | % 12
  r4 gis'4-.\< r4 gis'4-. | % 13
  r4 a'4-. r4 a'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 bis'4-.\! r4 bis'4-. | % 16
  \break
  \mark \default gis'2\mf fis'8 fis'8 gis'4 | % 17
  a'8 a'4 cis''4 b'4 cis''8 | % 18
  cis''2 \breathe dis''8 cis''8 b'4 | % 19
  bis'4 bis'4 dis''2 | % 20
  cis''4\< b'4 cis''4. a'8 \breathe | % 21
  a'2. b'4 | % 22
  cis''8 b'16 cis''16 e''4 e''2 | % 23
  dis''2.\! \breathe bis'4 | % 24
  \break
  \mark \default e'1\f | % 25
  e'4 cis'4 dis'4 e'4 | % 26
  fis'4 fis'4 dis'4 e'4 \breathe | % 27
  dis'2 e'2 | % 28
  e'4\> dis'4 e'2 | % 29
  e'2 \breathe fis'2 | % 30
  gis'2^\markup { \italic "rit." } e'4 cis'4 | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Straight eighths" 4 = 124 \mark \default r4 a'4->\mf r4 a'4-> | % 1
  r4 bes'4-> r4 bes'4-> | % 2
  r4 a'4-> r4 a'4-> | % 3
  r4 a'4-> r4 a'8-> a'8-> | % 4
  r4 bes'4-> r4 bes'4-> | % 5
  r4 bes'4-> r4 bes'4-> | % 6
  r4 a'4-> r4 a'4-> | % 7
  r4 a'4-> r4 a'8-> a'8-> | % 8
  \break
  \key f \major \mark \default f'2--\mp f'2-- | % 9
  f'4 f'4 f'2-- | % 10
  g'2-- g'4 c''4 | % 11
  g'4 g'4 g'2-- | % 12
  f'1--\< \breathe | % 13
  g'4 g'4 g'4 g'4 | % 14
  f'4 a'4 a'2-- | % 15
  a'2--\! a'4 a'4 | % 16
  \break
  \key d \minor \tempo "Più mosso" 4 = 133 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default a'2--\ff a'2-- | % 25
  bes'4 bes'4 g'2-- | % 26
  f'2-- a'4 f'4 | % 27
  a'4 a'4 a'2-- | % 28
  f'1--\> \breathe | % 29
  bes'2-- bes'4 g'4 | % 30
  a'4^\markup { \italic "rit." } a'4 a'2-- | % 31
  a'2--\!\mp a'4 a'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \mixolydian \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default fis'4-.\mp e'4-. fis'4-. e'8-. e'8-. | % 9
  e'2 fis'4-. g'4-. | % 10
  g'4-. e'8-. fis'4-. d'4. | % 11
  e'8-. g'8-. e'8-. fis'8-. g'2 \breathe | % 12
  d'8-.\< b16-. c'16-. d'4-. c'2 | % 13
  c'4-. b4-. c'8-. d'8-. e'4-. | % 14
  d'2 e'4. g'8-. | % 15
  g'4-.\! a'8-. g'4-. fis'8-. e'4-. \breathe | % 16
  \break
  \mark \default fis'4-.\mf e'4-. fis'4-. e'8-. e'8-. | % 17
  e'2 fis'4-. g'4-. | % 18
  g'4-. e'8-. fis'4-. d'4. | % 19
  e'8-. g'8-. e'8-. fis'8-. g'2 \breathe | % 20
  d'8-.\< b16-. c'16-. d'4-. c'2 | % 21
  c'4-. b4-. c'8-. d'8-. e'4-. | % 22
  d'2 e'4. g'8-. | % 23
  g'4-.\! a'8-. g'4-. fis'8-. e'4-. \breathe | % 24
  \break
  \mark \default fis'4-.\f e'4-. fis'4-. e'8-. e'8-. | % 25
  e'2 fis'4-. g'4-. | % 26
  g'4-. e'8-. fis'4-. d'4. | % 27
  e'8-. g'8-. e'8-. fis'8-. g'2 \breathe | % 28
  fis'8-.\> e'4-. fis'8-. g'2 | % 29
  g'8-. b'4-. g'8-. e'2 | % 30
  e'4.^\markup { \italic "rit." } c'8-. d'2 | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key e \minor \tempo "Alla marcia" 4 = 110 \mark \default R1*2/4 | % 1
  R1*2/4 | % 2
  R1*2/4 | % 3
  R1*2/4 | % 4
  R1*2/4 | % 5
  R1*2/4 | % 6
  R1*2/4 | % 7
  R1*2/4 | % 8
  \break
  \mark \default b'4\f b'4 | % 9
  c''4 c''4 | % 10
  a'4 fis'4 | % 11
  b'4 b'4 | % 12
  c''4\< c''4 | % 13
  c''4 c''4 | % 14
  b'4 b'4 | % 15
  fis'4\! fis'4 | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default g'4 g'4 \breathe | % 17
  b'4 g'4 | % 18
  g'4 g'4 | % 19
  fis'4 fis'4 | % 20
  g'4\< g'4 | % 21
  fis'4 fis'4 | % 22
  g'4 g'4 | % 23
  fis'4\! fis'4 | % 24
  \break
  \mark \default b'4\ff b'4 | % 25
  fis'4 fis'4 \breathe | % 26
  g'4 g'4 | % 27
  fis'4 fis'4 | % 28
  g'4\> g'4 | % 29
  c''4 c''4 | % 30
  b'4^\markup { \italic "rit." } b'4 | % 31
  b'4\!\mp b'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Vivace" 4 = 96 \mark \default b'4--\mf b'2-- b'4-- | % 1
  a'4-- a'2-- a'4-- | % 2
  g'4-- g'2-- g'4-- | % 3
  g'4-- g'2-- \breathe g'4-- | % 4
  d'4-- d'2-- d'4-- | % 5
  cis'4-- cis'2-- cis'4-- | % 6
  cis'4-- cis'2-- cis'4-- | % 7
  d'4-- d'2-- \breathe d'4-- | % 8
  \break
  \key d \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key b \minor \mark \default g'2-- b'2-- | % 17
  b'1-- | % 18
  a'2-- a'4 a'4 | % 19
  a'4 a'4 a'2-- \breathe | % 20
  b'1--\< | % 21
  b'2-- b'4 fis'4 | % 22
  b'4 b'4 b'2-- | % 23
  ais'2--\! ais'4 ais'4 \breathe | % 24
  \break
  \mark \default fis'2--\f fis'2-- | % 25
  a'4 a'4 fis'2-- | % 26
  b'2-- b'4 b'4 | % 27
  b'4 b'4 b'4 b'4 \breathe | % 28
  b'1--\> | % 29
  b'2-- b'4 b'4 | % 30
  ais'4^\markup { \italic "rit." } ais'4 ais'2-- | % 31
  fis'2--\!\mp fis'4 fis'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key b \dorian \tempo "Adagio" 4 = 68 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default d'2.--\mp | % 9
  e'2.-- | % 10
  cis'2.-- | % 11
  d'2.-- \breathe | % 12
  d'2.--\< | % 13
  e'2.-- | % 14
  e'2.-- | % 15
  cis'2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 73 \mark \default fis4\mf gis4 a4 | % 17
  b8 a4 cis'4 b8 | % 18
  a4 a2 | % 19
  b4 b8. cis'16 d'4 \breathe | % 20
  \tuplet 3/2 { d'4\< cis'8 } d'4 cis'4 | % 21
  cis'4 d'2 | % 22
  e'8 fis'4 e'4 cis'8 | % 23
  \tuplet 3/2 { cis'4\! e'8 } cis'4 e'4 \breathe | % 24
  \break
  \mark \default fis2\f gis4 | % 25
  gis4 b2 | % 26
  a4 b4 d'4 | % 27
  d'4 fis'4 fis'4 \breathe | % 28
  fis'4\> fis'2 | % 29
  e'4 d'2 | % 30
  cis'2^\markup { \italic "rit." } b4 | % 31
  b2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Allegro" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default b4-.\mp dis'8.-. dis'16-. cis'2 | % 9
  b4-. dis'4-. e'4. dis'8-. | % 10
  cis'4-. dis'4-. e'8-. gis'16-. e'16-. dis'4-. \breathe | % 11
  dis'2 cis'8-. b8-. ais4-. | % 12
  dis'4-.\< cis'4-. e'4-. cis'8-. b8-. | % 13
  b8-. ais8-. cis'4-. cis'2 \breathe | % 14
  cis'16-. b16-. cis'8-. dis'4-. e'2 | % 15
  fisis'8-.\! dis'4-. cis'4-. b4-. cis'8-. | % 16
  \break
  \mark \default b4-.\mf dis'8.-. dis'16-. cis'2 \breathe | % 17
  b4-. dis'4-. e'4. dis'8-. | % 18
  cis'4-. dis'4-. e'8-. gis'16-. e'16-. dis'4-. | % 19
  dis'2 cis'8-. b8-. ais4-. \breathe | % 20
  dis'4-.\< cis'4-. e'4-. cis'8-. b8-. | % 21
  b8-. ais8-. cis'4-. cis'2 | % 22
  cis'16-. b16-. cis'8-. dis'4-. e'2 \breathe | % 23
  fisis'8-.\! dis'4-. cis'4-. b4-. cis'8-. | % 24
  \break
  \mark \default b4-.\f dis'8.-. dis'16-. cis'2 | % 25
  b4-. dis'4-. e'4. dis'8-. \breathe | % 26
  cis'4-. dis'4-. e'8-. gis'16-. e'16-. dis'4-. | % 27
  dis'2 cis'8-. b8-. ais4-. | % 28
  gis2\> \tuplet 3/2 { ais4-. gis8-. } ais4-. \breathe | % 29
  gis4-. \tuplet 3/2 { ais4-. cis'8-. } dis'4-. e'4-. | % 30
  fisis'4-.^\markup { \italic "rit." } e'4-. \tuplet 3/2 { e'8-. e'8-. fisis'8-. } gis'4-. | % 31
  gis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \minor \tempo "Tempo di valse" 4 = 116 \mark \default r4 bes'4-.\mp bes'4-. | % 1
  r4 c''4-. c''4-. | % 2
  r4 a'4-. a'4-. | % 3
  r4 g'4-. g'4-. | % 4
  r4 f'4-. f'4-. | % 5
  r4 ees'4-. ees'4-. | % 6
  r4 d'4-. d'4-. | % 7
  r4 d'4-. d'4-. | % 8
  \break
  \key bes \major \mark \default f'4\mf f'4 f'4 | % 9
  bes'4 bes'4 g'4 | % 10
  g'4 g'4 c''4 | % 11
  a'4 a'4 c''4 | % 12
  a'4\< a'4 a'4 | % 13
  bes'4 bes'4 bes'4 \breathe | % 14
  bes'4 g'4 g'4 | % 15
  f'4\! f'4 f'4 | % 16
  \break
  \key g \minor \tempo "Più mosso" 4 = 125 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default g'4 g'4 g'4 | % 25
  g'4 g'4 g'4 | % 26
  g'4 g'4 g'4 | % 27
  bes'4 bes'4 g'4 | % 28
  g'4\> bes'4 bes'4 | % 29
  g'4 g'4 g'4 | % 30
  fis'4^\markup { \italic "rit." } fis'4 fis'4 \breathe | % 31
  bes'4\!\mp bes'4 bes'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \mixolydian \tempo "Driving rock" 4 = 118 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a'4\mp a'4 a'4 c''4 | % 9
  c''1-- | % 10
  a'2-- a'4 a'4 | % 11
  bes'4 bes'4 bes'2-- | % 12
  g'2--\< \breathe g'4 g'4 | % 13
  g'4 g'4 g'4 g'4 | % 14
  f'4 f'4 f'2-- | % 15
  bes'2--\! bes'4 bes'4 | % 16
  \break
  \mark \default g'4\f g'4 g'4 g'4 \breathe | % 17
  f'1-- | % 18
  f'2-- f'4 a'4 | % 19
  a'4 a'4 a'2-- | % 20
  g'2--\< g'4 g'4 | % 21
  f'4 f'4 f'4 f'4 \breathe | % 22
  f'4 f'4 f'2-- | % 23
  bes'2--\! bes'4 bes'4 | % 24
  \break
  \mark \default g'2--\ff g'2-- | % 25
  g'1-- | % 26
  a'2-- \breathe a'4 a'4 | % 27
  a'4 f'4 a'2-- | % 28
  c''2--\> c''4 a'4 | % 29
  a'4 a'4 a'4 a'4 | % 30
  bes'4^\markup { \italic "rit." } bes'4 bes'2-- \breathe | % 31
  g'2--\!\mp g'4 g'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key b \minor \tempo "Adagio" 4 = 60 \mark \default r4 fis'2--\pp | % 1
  r4 fis'2-- | % 2
  r4 g'2-- | % 3
  r4 g'2-- | % 4
  r4 fis'2-- | % 5
  r4 fis'2-- | % 6
  r4 fis'2-- | % 7
  r4 fis'2-- | % 8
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
  \tempo "Più mosso" 4 = 64 \mark \default fis'4\mp fis'4 fis'4 | % 17
  fis'4 fis'4 ais'4 | % 18
  b'4 b'4 b'4 | % 19
  g'4 g'4 b'4 \breathe | % 20
  b'4\< b'4 b'4 | % 21
  fis'4 fis'4 a'4 | % 22
  b'4 g'4 g'4 | % 23
  ais'4\! ais'4 ais'4 \breathe | % 24
  \break
  \mark \default fis'4\p b'4 b'4 | % 25
  b'4 b'4 b'4 | % 26
  ais'4 ais'4 ais'4 | % 27
  b'4 b'4 b'4 \breathe | % 28
  b'4\> b'4 g'4 | % 29
  a'4 a'4 a'4 | % 30
  ais'4^\markup { \italic "rit." } ais'4 ais'4 | % 31
  fis'4\!\mp fis'4 fis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key e \minor \tempo "Moderato" 4 = 70 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default g'2.--\mp | % 9
  fis'2.-- | % 10
  g'2.-- | % 11
  b'2.-- \breathe | % 12
  b'2.--\< | % 13
  c''2.-- | % 14
  c''2.-- | % 15
  fis'2.--\! \breathe | % 16
  \break
  \mark \default g2\mf b8 c'8 | % 17
  d'4 e'8 e'4 e'8 | % 18
  e'4 g'4. fis'8 | % 19
  fis'2 \breathe g'4 | % 20
  g'2\< e'8 d'8 | % 21
  c'2. | % 22
  c'4 e'8 fis'16 g'16 fis'4 | % 23
  fis'8\! e'4 e'4 c'8 \breathe | % 24
  \break
  \mark \default g2\f a4 | % 25
  a2 c'4 | % 26
  c'2. | % 27
  dis'2 \breathe e'4 | % 28
  e'4\> c'2 | % 29
  c'2. | % 30
  dis'4^\markup { \italic "rit." } e'2 | % 31
  e'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \dorian \tempo "Allegretto" 4 = 120 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f'2--\mp f'2-- | % 9
  bes'1-- | % 10
  a'2-- c''4 c''4 | % 11
  a'4 c''4 a'2-- | % 12
  bes'1--\< \breathe | % 13
  c''2-- c''4 c''4 | % 14
  c''4 c''4 c''2-- | % 15
  f'2--\! f'4 f'4 | % 16
  \break
  \tempo "Più mosso" 4 = 129 \mark \default g'2--\mf g'2-- | % 17
  g'1-- \breathe | % 18
  a'2-- c''4 a'4 | % 19
  a'4 c''4 c''2-- | % 20
  bes'2--\< g'4 g'4 | % 21
  f'2-- f'4 f'4 | % 22
  c''4 c''4 c''2-- \breathe | % 23
  a'2--\! a'4 a'4 | % 24
  \break
  \mark \default f'2--\f a'2-- | % 25
  bes'1-- | % 26
  a'2-- f'4 f'4 | % 27
  f'4 f'4 f'2-- \breathe | % 28
  g'1--\> | % 29
  a'2-- a'4 c''4 | % 30
  a'4^\markup { \italic "rit." } a'4 a'2-- | % 31
  bes'2--\!\mp bes'4 bes'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key fis \minor \tempo "Allegro" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default cis'4-.\mp d'4-. cis'4. e'8-. | % 9
  fis'4-. gis'4-. \tuplet 3/2 { fis'8-. e'8-. fis'8-. } d'4-. | % 10
  d'4. cis'8-. b4-. cis'4-. | % 11
  cis'4-. eis'2. \breathe | % 12
  a4-.\< \tuplet 3/2 { fis4-. gis8-. } fis4-. fis4-. | % 13
  fis4. fis8-. fis2 | % 14
  fis8-. a8-. b8-. d'8-. cis'2 | % 15
  cis'2\! \breathe b2 | % 16
  \break
  \mark \default cis'4-.\mf d'4-. cis'4. e'8-. | % 17
  fis'4-. gis'4-. \tuplet 3/2 { fis'8-. e'8-. fis'8-. } d'4-. | % 18
  d'4. cis'8-. b4-. cis'4-. \breathe | % 19
  cis'4-. eis'2. | % 20
  a4-.\< \tuplet 3/2 { fis4-. gis8-. } fis4-. fis4-. | % 21
  fis4. fis8-. fis2 | % 22
  fis8-. a8-. b8-. d'8-. cis'2 \breathe | % 23
  cis'2\! b2 | % 24
  \break
  \mark \default cis'4-.\f d'4-. cis'4. e'8-. | % 25
  fis'4-. gis'4-. \tuplet 3/2 { fis'8-. e'8-. fis'8-. } d'4-. | % 26
  d'4. cis'8-. b4-. cis'4-. \breathe | % 27
  cis'4-. eis'2. | % 28
  fis'4-.\> e'4-. fis'8-. gis'8-. fis'4-. | % 29
  fis'4. d'8-. fis'4-. fis'4-. | % 30
  gis'4-.^\markup { \italic "rit." } \tuplet 3/2 { gis'4-. a'8-. } gis'4-. fis'4-. \breathe | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 124 \mark \default r4 a'4-.\mf r4 a'4-. | % 1
  g'4.-- g'8-. r2 | % 2
  r4 g'4-. r4 g'4-. | % 3
  g'4.-- g'8-. r2 | % 4
  r4 gis'4-. r4 gis'4-. | % 5
  a'4.-- a'8-. r2 | % 6
  r4 gis'4-. r4 gis'4-. | % 7
  a'4.-- a'8-. r2 | % 8
  \break
  \mark \default c''2--\mp a'2-- | % 9
  g'1-- | % 10
  b'2-- g'4 g'4 | % 11
  b'4 g'4 b'2-- | % 12
  c''1--\< \breathe | % 13
  a'2-- c''4 c''4 | % 14
  a'4 f'4 f'2-- | % 15
  gis'2--\! gis'4 gis'4 | % 16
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
  \mark \default gis'2--\mf b'2-- | % 25
  c''1-- | % 26
  b'2-- gis'4 gis'4 | % 27
  b'4 gis'4 b'2-- | % 28
  a'1--\> \breathe | % 29
  b'2-- b'4 g'4 | % 30
  gis'4^\markup { \italic "rit." } gis'4 gis'2-- | % 31
  c''2--\!\mp c''4 c''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \dorian \tempo "Waltz" 4 = 136 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default a'4\mf a'4 c''4 | % 9
  a'4 a'4 a'4 | % 10
  g'4 g'4 b'4 | % 11
  c''4 c''4 c''4 | % 12
  a'4\< a'4 f'4 | % 13
  b'4 b'4 b'4 | % 14
  g'4 g'4 b'4 \breathe | % 15
  c''4\! c''4 c''4 | % 16
  \break
  \mark \default b'4\f b'4 b'4 | % 17
  b'4 b'4 b'4 | % 18
  c''4 c''4 c''4 | % 19
  f'4 f'4 f'4 | % 20
  g'4\< g'4 g'4 | % 21
  g'4 g'4 g'4 \breathe | % 22
  g'4 g'4 b'4 | % 23
  c''4\! c''4 c''4 | % 24
  \break
  \mark \default f'4\mf f'4 a'4 | % 25
  a'4 a'4 f'4 | % 26
  g'4 g'4 b'4 | % 27
  b'4 b'4 b'4 | % 28
  g'4\> g'4 g'4 \breathe | % 29
  b'4 b'4 b'4 | % 30
  c''4^\markup { \italic "rit." } c''4 c''4 | % 31
  a'4\!\mp a'4 a'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \mixolydian \tempo "Andante" 4 = 70 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 a'4-.\mp r4 a'4-. | % 9
  r4 bes'4-. r4 bes'4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 a'4-. r4 a'4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 bes'4-. r4 bes'4-. | % 15
  r4 bes'4-.\! r4 bes'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default a4\mf g4 g4 \tuplet 3/2 { g8 a8 g8 } | % 17
  bes4 c'4 \tuplet 3/2 { bes8 c'8 bes8 } a4 | % 18
  g4 bes8 a16 c'16 ees'2 \breathe | % 19
  f'2 ees'2 | % 20
  f'4\< \tuplet 3/2 { g'4 ees'8 } d'4 f'4 | % 21
  g'8 f'4 ees'8 ees'2 \breathe | % 22
  f'4 ees'8 c'4 bes4. | % 23
  bes4\! g4 a8. g16 g4 | % 24
  \break
  \mark \default c'4\f bes4 c'2 \breathe | % 25
  d'2 c'4 d'4 | % 26
  ees'2 f'4 ees'4 | % 27
  f'4 ees'4 f'2 \breathe | % 28
  f'2\> f'4 g'4 | % 29
  g'2 f'4 d'4 | % 30
  ees'4^\markup { \italic "rit." } g'4 f'2 \breathe | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \minor \tempo "Allegretto" 4 = 94 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default \tuplet 3/2 { a4-.\mp c'8-. } bes4-. c'2 | % 9
  d'2. bes4-. | % 10
  bes4-. c'4-. e'2 | % 11
  e'4-. g'4-. f'4-. \tuplet 3/2 { g'8-. e'8-. cis'8-. \breathe } | % 12
  a4-.\< c'4-. bes8.-. d'16-. c'4-. | % 13
  d'4-. bes4-. c'4-. e'4-. | % 14
  d'2 \tuplet 3/2 { bes4-. a8-. } bes4-. | % 15
  a4-.\! cis'8-. e'8-. cis'4-. a4-. \breathe | % 16
  \break
  \mark \default \tuplet 3/2 { a4-.\mf c'8-. } bes4-. c'2 | % 17
  d'2. bes4-. | % 18
  bes4-. c'4-. e'2 | % 19
  e'4-. g'4-. f'4-. \tuplet 3/2 { g'8-. e'8-. cis'8-. \breathe } | % 20
  a4-.\< c'4-. bes8.-. d'16-. c'4-. | % 21
  d'4-. bes4-. c'4-. e'4-. | % 22
  d'2 \tuplet 3/2 { bes4-. a8-. } bes4-. | % 23
  a4-.\! cis'8-. e'8-. cis'4-. a4-. \breathe | % 24
  \break
  \mark \default \tuplet 3/2 { a4-.\f c'8-. } bes4-. c'2 | % 25
  d'2. bes4-. | % 26
  bes4-. c'4-. e'2 | % 27
  e'4-. g'4-. f'4-. \tuplet 3/2 { g'8-. e'8-. cis'8-. \breathe } | % 28
  a2\> c'8-. bes8-. bes4-. | % 29
  bes2 c'4-. d'4-. | % 30
  e'2^\markup { \italic "rit." } d'2 | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Andante" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key ees \major \mark \default g'2--\mp bes'2-- | % 9
  g'1-- | % 10
  aes'2-- \breathe f'4 aes'4 | % 11
  f'4 f'4 f'2-- | % 12
  g'1--\< \breathe | % 13
  aes'2-- aes'4 f'4 | % 14
  bes'4 bes'4 bes'2-- | % 15
  g'2--\! \breathe g'4 g'4 | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 64 \mark \default aes'4\f aes'4 f'4 f'4 | % 17
  aes'1-- \breathe | % 18
  b'2-- g'4 g'4 | % 19
  f'4 f'4 g'2-- | % 20
  c''2--\< \breathe aes'4 aes'4 | % 21
  g'4 g'4 g'4 g'4 | % 22
  f'4 f'4 aes'2-- \breathe | % 23
  b'2--\! b'4 b'4 | % 24
  \break
  \mark \default b'4\mf b'4 b'4 b'4 | % 25
  c''4 c''4 c''2-- \breathe | % 26
  c''2-- c''4 c''4 | % 27
  b'4 b'4 b'4 b'4 | % 28
  c''1--\> \breathe | % 29
  bes'2-- bes'4 bes'4 | % 30
  b'4^\markup { \italic "rit." } b'4 b'2-- | % 31
  g'2--\!\mp \breathe g'4 g'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro moderato" 4 = 100 \mark \default g'4--\mf g'2-- g'4-- | % 1
  g'4-- g'2-- g'4-- | % 2
  g'4-- g'2-- g'4-- | % 3
  a'4-- a'2-- a'4-- \breathe | % 4
  g'4-- g'2-- g'4-- | % 5
  g'4-- g'2-- g'4-- | % 6
  fis'4-- fis'2-- fis'4-- | % 7
  g'4-- g'2-- g'4-- \breathe | % 8
  \break
  \key bes \major \mark \default f'2--\mp f'2-- | % 9
  f'1-- | % 10
  g'2-- g'4 g'4 | % 11
  bes'4 bes'4 g'2-- \breathe | % 12
  f'1--\< | % 13
  f'2-- f'4 a'4 | % 14
  bes'4 bes'4 bes'2-- | % 15
  bes'2--\! bes'4 bes'4 | % 16
  \break
  \key g \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default g'2--\f g'2-- | % 25
  g'1-- | % 26
  g'2-- g'4 g'4 | % 27
  a'4 a'4 fis'2-- \breathe | % 28
  g'1--\> | % 29
  a'2-- a'4 a'4 | % 30
  fis'4^\markup { \italic "rit." } fis'4 fis'2-- | % 31
  bes'2--\!\mp bes'4 bes'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key dis \minor \tempo "Allegretto" 4. = 48 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \mark \default fis'4\mp fis'4 fis'4 fis'4 fis'4 ais'4 | % 9
  gis'4 gis'4 gis'4 b'4 b'4 b'4 \breathe | % 10
  ais'4 ais'4 ais'4 ais'4 ais'4 gis'4 | % 11
  fis'4 fis'4 fis'4 ais'4 ais'4 ais'4 \breathe | % 12
  fis'4\< fis'4 fis'4 fis'4 fis'4 ais'4 | % 13
  gis'4 gis'4 gis'4 gis'4 gis'4 b'4 \breathe | % 14
  gis'4 gis'4 gis'4 gis'4 gis'4 b'4 | % 15
  eis'4\! eis'4 eis'4 eis'4 eis'4 eis'4 \breathe | % 16
  \break
  \tempo "Più mosso" 4. = 51 \mark \default fis'4\f fis'4 fis'4 fis'4 fis'4 fis'4 | % 17
  eis'4 eis'4 eis'4 eis'4 eis'4 eis'4 \breathe | % 18
  gis'4 gis'4 ais'4 gis'4 gis'4 ais'4 | % 19
  ais'4 ais'4 fis'4 ais'4 ais'4 fis'4 \breathe | % 20
  fis'4\< fis'4 fis'4 fis'4 fis'4 fis'4 | % 21
  gis'4 gis'4 ais'4 ais'4 ais'4 ais'4 \breathe | % 22
  fis'4 fis'4 fis'4 fis'4 fis'4 fis'4 | % 23
  eis'4\! eis'4 eis'4 eis'4 eis'4 eis'4 \breathe | % 24
  \break
  \mark \default eis'4\mf eis'4 eis'4 eis'4 eis'4 eis'4 | % 25
  fis'4 fis'4 fis'4 fis'4 fis'4 ais'4 \breathe | % 26
  gis'4 gis'4 gis'4 gis'4 gis'4 gis'4 | % 27
  eis'4 eis'4 eis'4 eis'4 eis'4 gis'4 \breathe | % 28
  fis'4\> fis'4 fis'4 fis'4 fis'4 fis'4 | % 29
  eis'4 eis'4 eis'4 eis'4 eis'4 gis'4 \breathe | % 30
  gis'4^\markup { \italic "rit." } gis'4 gis'4 gis'4 gis'4 gis'4 | % 31
  fis'4\!\mp fis'4 fis'4 fis'4 fis'4 fis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \dorian \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 a'4-.\mp r4 a'4-. | % 9
  r4 b'4-. r4 b'4-. | % 10
  r4 gis'4-. r4 gis'4-. | % 11
  r4 a'4-. r4 a'4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 b'4-. r4 b'4-. | % 14
  r4 b'4-. r4 b'4-. | % 15
  r4 b'4-.\! r4 b'4-. | % 16
  \break
  \mark \default fis8\mf fis4 gis8 fis2 | % 17
  fis2 gis4. fis8 \breathe | % 18
  gis4 fis4 fis4. gis8 | % 19
  fis4 fis8 a8 b4 a4 | % 20
  a4.\< cis'8 e'2 \breathe | % 21
  dis'16 e'16 gis'16 fis'16 dis'4 e'2 | % 22
  fis'4 e'8 cis'4 dis'4. | % 23
  b4\! cis'4 e'4 fis'8 gis'8 \breathe | % 24
  \break
  \mark \default fis'1\f | % 25
  fis'4 e'4 fis'2 | % 26
  gis'2 \breathe e'4 gis'4 | % 27
  a'4 b'4 a'2 | % 28
  a'2\> b'4 gis'4 \breathe | % 29
  gis'2 gis'4 e'4 | % 30
  e'2^\markup { \italic "rit." } fis'2 | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key fis \mixolydian \tempo "Moderato waltz" 4 = 112 \mark \default r4 ais'4-.\mp ais'4-. | % 1
  r4 ais'4-. ais'4-. | % 2
  r4 b'4-. b'4-. | % 3
  r4 b'4-. b'4-. | % 4
  r4 b'4-. b'4-. | % 5
  r4 cis''4-. cis''4-. | % 6
  r4 cis''4-. cis''4-. | % 7
  r4 ais'4-. ais'4-. | % 8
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
  \tempo "Più mosso" 4 = 120 \mark \default ais'4\f ais'4 ais'4 | % 17
  fis'4 fis'4 fis'4 | % 18
  fis'4 b'4 b'4 | % 19
  gis'4 gis'4 gis'4 | % 20
  fis'4\< fis'4 fis'4 | % 21
  b'4 b'4 b'4 \breathe | % 22
  b'4 fis'4 fis'4 | % 23
  gis'4\! gis'4 gis'4 | % 24
  \break
  \mark \default ais'4\mf ais'4 ais'4 | % 25
  gis'4 gis'4 gis'4 | % 26
  gis'4 gis'4 gis'4 | % 27
  b'4 gis'4 gis'4 \breathe | % 28
  fis'4\> b'4 b'4 | % 29
  gis'4 b'4 b'4 | % 30
  gis'4^\markup { \italic "rit." } gis'4 gis'4 | % 31
  ais'4\!\mp ais'4 ais'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Allegretto" 4 = 86 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default aes4-.\mp bes4-. c'4-. bes4-. | % 9
  bes4-. bes8-. aes4-. bes4. | % 10
  bes16-. des'16-. f'8-. ees'4-. f'2 | % 11
  g'4-. e'4-. f'8-. e'16-. des'16-. bes4-. \breathe | % 12
  aes2\< \tuplet 3/2 { bes4-. c'8-. } des'4-. | % 13
  des'4-. f'8-. g'4-. f'8-. ees'4-. | % 14
  ees'16-. des'16-. f'8-. des'4-. c'2 | % 15
  c'4-.\! aes8-. aes8-. g4-. aes4-. \breathe | % 16
  \break
  \mark \default aes4-.\mf bes4-. c'4-. bes4-. | % 17
  bes4-. bes8-. aes4-. bes4. | % 18
  bes16-. des'16-. f'8-. ees'4-. f'2 | % 19
  g'4-. e'4-. f'8-. e'16-. des'16-. bes4-. \breathe | % 20
  aes2\< \tuplet 3/2 { bes4-. c'8-. } des'4-. | % 21
  des'4-. f'8-. g'4-. f'8-. ees'4-. | % 22
  ees'16-. des'16-. f'8-. des'4-. c'2 | % 23
  c'4-.\! aes8-. aes8-. g4-. aes4-. \breathe | % 24
  \break
  \mark \default aes4-.\f bes4-. c'4-. bes4-. | % 25
  bes4-. bes8-. aes4-. bes4. | % 26
  bes16-. des'16-. f'8-. ees'4-. f'2 | % 27
  g'4-. e'4-. f'8-. e'16-. des'16-. bes4-. \breathe | % 28
  aes8-.\> bes4-. aes4-. c'4-. des'8-. | % 29
  des'4-. bes4-. g8-. aes16-. c'16-. ees'4-. | % 30
  e'4-.^\markup { \italic "rit." } des'8-. e'16-. des'16-. f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key cis \minor \tempo "Maestoso" 2 = 48 \mark \default gis'8\f gis'4 gis'4 gis'4. | % 1
  gis'4 gis'4 gis'2 | % 2
  a'8 a'4 a'4 a'4. | % 3
  fis'4 fis'4 fis'2 \breathe | % 4
  e'8 e'4 e'4 e'4. | % 5
  e'4 e'4 e'4 e'4 | % 6
  dis'8 dis'4 dis'4 dis'4. | % 7
  e'1 \breathe | % 8
  \break
  \mark \default a'2--\mp a'2-- | % 9
  gis'1-- | % 10
  fis'2-- gis'4 bis'4 | % 11
  a'4 a'4 a'2-- \breathe | % 12
  gis'1--\< | % 13
  gis'2-- gis'4 fis'4 | % 14
  a'4 a'4 a'2-- | % 15
  bis'2--\! bis'4 bis'4 | % 16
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
  \mark \default gis'2--\ff gis'2-- | % 25
  gis'1-- | % 26
  a'2-- a'4 fis'4 | % 27
  fis'4 gis'4 gis'2-- \breathe | % 28
  a'1--\> | % 29
  b'2-- b'4 b'4 | % 30
  bis'4^\markup { \italic "rit." } bis'4 bis'2-- | % 31
  gis'2--\!\mp gis'4 gis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \mixolydian \tempo "Adagio" 4 = 64 \mark \default r4 dis'2--\p dis'4-- | % 1
  r4 e'2-- e'4-- | % 2
  r4 e'2-- e'4-- | % 3
  r4 dis'2-- dis'4-- | % 4
  r4 e'2-- e'4-- | % 5
  r4 e'2-- e'4-- | % 6
  r4 cis'2-- cis'4-- | % 7
  r4 dis'2-- dis'4-- | % 8
  \break
  \mark \default fis'2--\mp fis'2-- | % 9
  gis'4 gis'4 gis'2-- \breathe | % 10
  a'2-- a'4 a'4 | % 11
  b'4 b'4 b'4 b'4 | % 12
  b'1--\< \breathe | % 13
  gis'2-- gis'4 gis'4 | % 14
  b'4 gis'4 gis'2-- | % 15
  a'2--\! \breathe a'4 a'4 | % 16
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
  \mark \default fis'4\mf fis'4 fis'4 fis'4 | % 25
  b'4 b'4 b'2-- | % 26
  a'2-- \breathe fis'4 fis'4 | % 27
  gis'4 gis'4 gis'4 gis'4 | % 28
  b'1--\> \breathe | % 29
  gis'2-- gis'4 gis'4 | % 30
  a'4^\markup { \italic "rit." } a'4 a'2-- | % 31
  fis'2--\!\mp \breathe fis'4 fis'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key a \minor \tempo "Moderato" 4 = 74 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default e'1~--\mp e'4 | % 9
  g'1~-- g'4 | % 10
  a'1~-- a'4 \breathe | % 11
  gis'1~-- gis'4 | % 12
  a'1~--\< a'4 | % 13
  a'1~-- a'4 \breathe | % 14
  a'1~-- a'4 | % 15
  b'1~--\! b'4 | % 16
  \break
  \tempo "Più mosso" 4 = 79 \mark \default c'2\mf \breathe d'2. | % 17
  d'2 e'4 f'2 | % 18
  f'8 d'8 c'4 d'4 c'2 \breathe | % 19
  b4 d'4 e'4 f'4 a'4 | % 20
  a'4.\< f'8 d'4 c'2 | % 21
  d'4 f'4 e'4 f'2 \breathe | % 22
  f'2 d'2. | % 23
  e'4\! gis'8 e'16 gis'16 a'4 gis'2 | % 24
  \break
  \mark \default c'4\f b4 c'4 a4 c'4 \breathe | % 25
  b2 g4 b4 a4 | % 26
  a2. g2 | % 27
  gis2 \breathe b4 gis2 | % 28
  a4\> c'4 d'4 b2 | % 29
  a4 c'4 d'4 e'2 \breathe | % 30
  e'2^\markup { \italic "rit." } a'2. | % 31
  a'1~\!\mp a'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Moderato" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default dis''2\mp cis''2 | % 9
  cis''4-. b'4-. \tuplet 3/2 { dis''8-. b'8-. dis''8-. } b'4-. | % 10
  cis''4-. dis''4-. fis''4-. dis''8-. cis''8-. \breathe | % 11
  dis''16-. cis''16-. b'16-. gis'16-. fisis'4-. fisis'2 | % 12
  dis''4-.\< cis''8-. ais'4-. gis'4. | % 13
  gis'4-. \tuplet 3/2 { fis'4-. ais'8-. } b'4-. gis'4-. \breathe | % 14
  fis'4-. ais'16-. b'16-. ais'16-. gis'16-. ais'4-. cis''4-. | % 15
  dis''2\! fisis''4-. e''4-. | % 16
  \break
  \mark \default dis''2\mf cis''2 \breathe | % 17
  cis''4-. b'4-. \tuplet 3/2 { dis''8-. b'8-. dis''8-. } b'4-. | % 18
  cis''4-. dis''4-. fis''4-. dis''8-. cis''8-. | % 19
  dis''16-. cis''16-. b'16-. gis'16-. fisis'4-. fisis'2 \breathe | % 20
  dis''4-.\< cis''8-. ais'4-. gis'4. | % 21
  gis'4-. \tuplet 3/2 { fis'4-. ais'8-. } b'4-. gis'4-. | % 22
  fis'4-. ais'16-. b'16-. ais'16-. gis'16-. ais'4-. cis''4-. \breathe | % 23
  dis''2\! fisis''4-. e''4-. | % 24
  \break
  \mark \default dis'2\f cis'2 | % 25
  cis'4-. b4-. \tuplet 3/2 { dis'8-. b8-. dis'8-. } b4-. \breathe | % 26
  cis'4-. dis'4-. fis'4-. dis'8-. cis'8-. | % 27
  dis'16-. cis'16-. b16-. gis16-. fisis4-. fisis2 | % 28
  gis8-.\> b4-. ais4-. gis4-. ais8-. \breathe | % 29
  gis16-. b16-. dis'8-. dis'4-. dis'2 | % 30
  dis'8-.^\markup { \italic "rit." } cis'8-. b16-. b16-. cis'16-. e'16-. gis'2 | % 31
  gis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key cis \dorian \tempo "Adagio" 4 = 48 \mark \default r4 e'2--\pp | % 1
  r4 e'2-- | % 2
  r4 e'2-- | % 3
  r4 dis'2-- | % 4
  r4 e'2-- | % 5
  r4 e'2-- | % 6
  r4 dis'2-- | % 7
  r4 e'2-- | % 8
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
  \tempo "Più mosso" 4 = 51 \mark \default gis'4\mp gis'4 gis'4 | % 17
  fis'4 ais'4 ais'4 | % 18
  b'4 b'4 b'4 \breathe | % 19
  gis'4 gis'4 gis'4 | % 20
  gis'4\< b'4 gis'4 | % 21
  ais'4 ais'4 ais'4 \breathe | % 22
  fis'4 ais'4 ais'4 | % 23
  b'4\! b'4 b'4 | % 24
  \break
  \mark \default gis'4\p gis'4 gis'4 \breathe | % 25
  b'4 gis'4 b'4 | % 26
  gis'4 gis'4 gis'4 | % 27
  gis'4 b'4 gis'4 \breathe | % 28
  fis'4\> fis'4 fis'4 | % 29
  ais'4 ais'4 ais'4 | % 30
  b'4^\markup { \italic "rit." } b'4 b'4 \breathe | % 31
  gis'4\!\mp gis'4 gis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \minor \tempo "Tempo di valse" 4 = 126 \mark \default r4 g'4-.\mp g'4-. | % 1
  r4 g'4-. g'4-. | % 2
  r4 g'4-. g'4-. | % 3
  r4 fis'4-. fis'4-. | % 4
  r4 g'4-. g'4-. | % 5
  r4 g'4-. g'4-. | % 6
  r4 a'4-. a'4-. | % 7
  r4 bes'4-. bes'4-. | % 8
  \break
  \key bes \major \mark \default f'4\mf f'4 f'4 | % 9
  f'4 f'4 f'4 | % 10
  g'4 c''4 c''4 | % 11
  c''4 c''4 c''4 | % 12
  bes'4\< bes'4 bes'4 | % 13
  c''4 c''4 c''4 \breathe | % 14
  bes'4 bes'4 bes'4 | % 15
  bes'4\! bes'4 bes'4 | % 16
  \break
  \key g \minor \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default g'4 g'4 g'4 | % 25
  bes'4 bes'4 bes'4 | % 26
  g'4 g'4 g'4 | % 27
  fis'4 a'4 fis'4 | % 28
  g'4\> g'4 bes'4 | % 29
  a'4 a'4 c''4 | % 30
  c''4^\markup { \italic "rit." } c''4 c''4 \breathe | % 31
  bes'4\!\mp bes'4 bes'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key dis \minor \tempo "Allegretto" 4 = 102 \mark \default r4 fis'4-.\mf r4 fis'4-. | % 1
  r4 gis'4-. r4 gis'4-. | % 2
  r4 ais'4-. r4 ais'4-. | % 3
  r4 gis'4-. r4 gis'4-. | % 4
  r4 fis'4-. r4 fis'4-. | % 5
  r4 gis'4-. r4 gis'4-. | % 6
  r4 eis'4-. r4 eis'4-. | % 7
  r4 fis'4-. r4 fis'4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 102 \mark \default fis'4\mp fis'4 fis'4 | % 9
  ais'4 ais'4 fis'4 | % 10
  b'4 b'4 gis'4 | % 11
  b'4 b'4 gis'4 | % 12
  ais'4\< ais'4 ais'4 \breathe | % 13
  gis'4 gis'4 eis'4 | % 14
  fis'4 fis'4 fis'4 | % 15
  eis'4\! eis'4 eis'4 | % 16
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
  \mark \default fis'4\f fis'4 fis'4 fis'4 | % 25
  gis'1-- | % 26
  ais'2-- ais'4 ais'4 | % 27
  b'4 b'4 b'2-- | % 28
  gis'2--\> \breathe gis'4 gis'4 | % 29
  eis'4 eis'4 eis'4 gis'4 | % 30
  gis'4^\markup { \italic "rit." } gis'4 gis'2-- | % 31
  fis'2--\!\mp fis'4 fis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \mixolydian \tempo "Andante" 4 = 74 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default bes2.--\mp | % 9
  bes2.-- | % 10
  c'2.-- | % 11
  d'2.-- \breathe | % 12
  d'2.--\< | % 13
  c'2.-- | % 14
  ees'2.-- | % 15
  ees'2.--\! \breathe | % 16
  \break
  \mark \default \tuplet 3/2 { d''4\mf bes'8 } g'4 ees'4 | % 17
  ees'4 d'8 ees'4 f'8 | % 18
  ees'4 ees'8 f'16 aes'16 bes'4 | % 19
  bes'4 g'8. aes'16 bes'4 \breathe | % 20
  bes'4\< c''8. d''16 c''4 | % 21
  c''2 bes'8 bes'8 | % 22
  bes'4 c''8. d''16 c''4 | % 23
  c''4\! ees''2 \breathe | % 24
  \break
  \mark \default bes'2.\f | % 25
  bes'2 aes'4 | % 26
  aes'2 bes'4 | % 27
  bes'2. \breathe | % 28
  bes'2.\> | % 29
  aes'4 bes'2 | % 30
  c''4^\markup { \italic "rit." } aes'2 | % 31
  bes'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key e \phrygian \tempo "Moderato" 4 = 62 \mark \default r4 g'2--\p g'2-- | % 1
  r4 g'2-- g'2-- | % 2
  r4 g'2-- g'2-- | % 3
  r4 g'2-- g'2-- | % 4
  r4 fis'2-- fis'2-- | % 5
  r4 g'2-- g'2-- | % 6
  r4 g'2-- g'2-- | % 7
  r4 g'2-- g'2-- | % 8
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
  \tempo "Più mosso" 4 = 66 \mark \default g'4\f g'4 b'4 b'4 b'4 | % 17
  b'4 b'4 b'4 b'4 b'4 \breathe | % 18
  b'4 b'4 b'4 b'4 b'4 | % 19
  b'4 b'4 b'4 b'4 b'4 \breathe | % 20
  a'4\< a'4 c''4 a'4 a'4 | % 21
  g'4 g'4 b'4 b'4 b'4 \breathe | % 22
  a'4 a'4 a'4 c''4 c''4 | % 23
  g'4\! g'4 g'4 g'4 g'4 \breathe | % 24
  \break
  \mark \default g'4\mf g'4 g'4 b'4 b'4 | % 25
  g'4 g'4 g'4 g'4 g'4 \breathe | % 26
  g'4 g'4 g'4 g'4 g'4 | % 27
  b'4 b'4 b'4 b'4 b'4 \breathe | % 28
  g'4\> g'4 g'4 g'4 g'4 | % 29
  fis'4 fis'4 fis'4 a'4 a'4 \breathe | % 30
  g'4^\markup { \italic "rit." } g'4 g'4 g'4 g'4 | % 31
  g'4\!\mp g'4 g'4 g'4 g'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ais \minor \tempo "Moderato" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default ais4-.\mp gis8-. bis8-. cis'4-. dis'4-. | % 9
  dis'4-. cis'4-. bis2 | % 10
  bis4-. gis8-. bis8-. cis'4-. dis'4-. | % 11
  eis'2 \breathe \tuplet 3/2 { fis'4-. eis'8-. } fis'4-. | % 12
  ais8-.\< cis'8-. eis'4-. dis'2 | % 13
  dis'16-. cis'16-. dis'16-. eis'16-. gis'4-. fis'2 | % 14
  gis'16-. ais'16-. fis'16-. ais'16-. gis'4-. fis'2 \breathe | % 15
  eis'4-.\! dis'8.-. cis'16-. ais2 | % 16
  \break
  \mark \default ais4-.\mf gis8-. bis8-. cis'4-. dis'4-. | % 17
  dis'4-. cis'4-. bis2 | % 18
  bis4-. gis8-. bis8-. cis'4-. dis'4-. \breathe | % 19
  eis'2 \tuplet 3/2 { fis'4-. eis'8-. } fis'4-. | % 20
  ais8-.\< cis'8-. eis'4-. dis'2 | % 21
  dis'16-. cis'16-. dis'16-. eis'16-. gis'4-. fis'2 | % 22
  gis'16-. ais'16-. fis'16-. ais'16-. gis'4-. fis'2 \breathe | % 23
  eis'4-.\! dis'8.-. cis'16-. ais2 | % 24
  \break
  \mark \default ais4-.\f gis8-. bis8-. cis'4-. dis'4-. | % 25
  dis'4-. cis'4-. bis2 | % 26
  bis4-. gis8-. bis8-. cis'4-. dis'4-. \breathe | % 27
  eis'2 \tuplet 3/2 { fis'4-. eis'8-. } fis'4-. | % 28
  eis'8-.\> eis'4-. gis'8-. eis'2 | % 29
  dis'8-. cis'8-. bis16-. bis16-. cis'16-. dis'16-. fis'2 | % 30
  gisis'4-.^\markup { \italic "rit." } ais'4-. ais'2 \breathe | % 31
  ais'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \dorian \tempo "Rock" 4 = 116 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f'2--\mp f'2-- | % 9
  g'1-- | % 10
  g'2-- g'4 b'4 | % 11
  a'4 a'4 a'2-- | % 12
  g'1--\< \breathe | % 13
  g'2-- g'4 g'4 | % 14
  a'4 f'4 a'2-- | % 15
  c''2--\! c''4 c''4 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default g'2--\f g'2-- | % 17
  c''1-- \breathe | % 18
  a'2-- f'4 f'4 | % 19
  a'4 a'4 a'2-- | % 20
  a'2--\< f'4 f'4 | % 21
  b'2-- b'4 b'4 | % 22
  g'4 g'4 g'2-- \breathe | % 23
  c''2--\! c''4 c''4 | % 24
  \break
  \mark \default f'2--\ff f'2-- | % 25
  g'1-- | % 26
  g'2-- g'4 g'4 | % 27
  f'4 f'4 f'2-- \breathe | % 28
  g'1--\> | % 29
  b'2-- b'4 b'4 | % 30
  c''4^\markup { \italic "rit." } c''4 c''2-- | % 31
  a'2--\!\mp a'4 a'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one. Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key fis \phrygian \tempo "Andante" 4. = 38 \mark \default r4 cis'2--\pp cis'2-- cis'4-- | % 1
  r4 d'2-- d'2-- d'4-- | % 2
  r4 cis'2-- cis'2-- cis'4-- | % 3
  r4 d'2-- d'2-- d'4-- | % 4
  r4 cis'2-- cis'2-- cis'4-- | % 5
  r4 d'2-- d'2-- d'4-- | % 6
  r4 cis'2-- cis'2-- cis'4-- | % 7
  r4 cis'2-- cis'2-- cis'4-- | % 8
  \break
  \mark \default fis'4\p fis'4 fis'4 fis'4 fis'4 fis'4 \breathe | % 9
  a'4 a'4 fis'4 fis'4 fis'4 fis'4 | % 10
  b'4 b'4 b'4 b'4 b'4 b'4 \breathe | % 11
  a'4 a'4 a'4 a'4 a'4 a'4 | % 12
  a'4\< a'4 a'4 a'4 a'4 a'4 \breathe | % 13
  b'4 b'4 g'4 b'4 b'4 g'4 | % 14
  fis'4 fis'4 fis'4 fis'4 fis'4 fis'4 \breathe | % 15
  a'4\! a'4 a'4 a'4 a'4 a'4 | % 16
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
  \mark \default fis'4 fis'4 fis'4 fis'4 fis'4 fis'4 | % 25
  fis'4 fis'4 fis'4 fis'4 fis'4 fis'4 \breathe | % 26
  a'4 a'4 a'4 a'4 a'4 a'4 | % 27
  fis'4 fis'4 a'4 fis'4 fis'4 a'4 \breathe | % 28
  fis'4\> fis'4 a'4 a'4 a'4 a'4 | % 29
  gis'4 gis'4 gis'4 b'4 b'4 b'4 \breathe | % 30
  a'4^\markup { \italic "rit." } a'4 a'4 a'4 a'4 a'4 | % 31
  a'4\!\mp a'4 a'4 a'4 a'4 a'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Adagio" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ees'4-.\mp r4 ees'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 aes'4-. r4 aes'4-. | % 14
  r4 aes'4-. r4 aes'4-. | % 15
  r4 b'4-.\! r4 b'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default g'2\mf \tuplet 3/2 { aes'4 c''8 } d''4 | % 17
  d''8 c''16 bes'16 aes'4 bes'2 | % 18
  aes'2 \breathe \tuplet 3/2 { g'4 aes'8 } g'4 | % 19
  \tuplet 3/2 { g'8 aes'8 b'8 } g'4 aes'2 | % 20
  g'4\< aes'4 aes'4 bes'8 bes'8 | % 21
  c''8 bes'4 g'4 g'4 aes'8 \breathe | % 22
  aes'4 bes'4 c''16 bes'16 d''8 c''4 | % 23
  d''4\! b'4 c''4 ees''4 | % 24
  \break
  \mark \default c'2\f bes4 d'4 \breathe | % 25
  d'2 ees'2 | % 26
  ees'1 | % 27
  d'1 \breathe | % 28
  ees'2\> f'4 g'4 | % 29
  f'4 f'4 d'2 | % 30
  d'4^\markup { \italic "rit." } ees'4 c'2 \breathe | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \dorian \tempo "Allegro" 4 = 94 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default g'8-.\mp a'8-. bes'8-. a'8-. c''2 | % 9
  c''4-. ees''16-. f''16-. ees''16-. g''16-. f''4-. d''4-. | % 10
  d''8-. d''8-. bes'16-. a'16-. g'16-. a'16-. c''2 | % 11
  c''4-. d''4-. ees''8-. d''16-. ees''16-. d''4-. \breathe | % 12
  c''4-.\< d''4-. c''4-. bes'4-. | % 13
  a'2 \tuplet 3/2 { g'4-. g'8-. } bes'4-. | % 14
  bes'4-. \tuplet 3/2 { a'4-. c''8-. } ees''4-. c''4-. | % 15
  c''4-.\! a'8-. g'4-. g'8-. g'4-. \breathe | % 16
  \break
  \mark \default g'8-.\mf a'8-. bes'8-. a'8-. c''2 | % 17
  c''4-. ees''16-. f''16-. ees''16-. g''16-. f''4-. d''4-. | % 18
  d''8-. d''8-. bes'16-. a'16-. g'16-. a'16-. c''2 | % 19
  c''4-. d''4-. ees''8-. d''16-. ees''16-. d''4-. \breathe | % 20
  c''4-.\< d''4-. c''4-. bes'4-. | % 21
  a'2 \tuplet 3/2 { g'4-. g'8-. } bes'4-. | % 22
  bes'4-. \tuplet 3/2 { a'4-. c''8-. } ees''4-. c''4-. | % 23
  c''4-.\! a'8-. g'4-. g'8-. g'4-. \breathe | % 24
  \break
  \mark \default g8-.\f a8-. bes8-. a8-. c'2 | % 25
  c'4-. ees'16-. f'16-. ees'16-. g'16-. f'4-. d'4-. | % 26
  d'8-. d'8-. bes16-. a16-. g16-. a16-. c'2 | % 27
  c'4-. d'4-. ees'8-. d'16-. ees'16-. d'4-. \breathe | % 28
  ees'4-.\> d'4-. f'4-. \tuplet 3/2 { ees'8-. f'8-. g'8-. } | % 29
  a'8.-. g'16-. a'4-. bes'2 | % 30
  bes'4-.^\markup { \italic "rit." } c''8-. bes'4-. bes'8-. c''4-. | % 31
  c''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key e \mixolydian \tempo "Allegretto" 4. = 64 \mark \default r8 gis'8-.\mf gis'8-. r8 gis'8-. gis'8-. | % 1
  r8 a'8-. a'8-. r8 a'8-. a'8-. | % 2
  r8 a'8-. a'8-. r8 a'8-. a'8-. | % 3
  r8 fis'8-. fis'8-. r8 fis'8-. fis'8-. | % 4
  r8 gis'8-. gis'8-. r8 gis'8-. gis'8-. | % 5
  r8 a'8-. a'8-. r8 a'8-. a'8-. | % 6
  r8 fis'8-. fis'8-. r8 fis'8-. fis'8-. | % 7
  r8 gis'8-. gis'8-. r8 gis'8-. gis'8-. | % 8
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
  \tempo "Più mosso" 4. = 69 \mark \default fis'4\f fis'4 fis'4 | % 17
  a'4 a'4 a'4 | % 18
  a'4 a'4 a'4 | % 19
  gis'4 gis'4 gis'4 | % 20
  fis'4\< fis'4 fis'4 | % 21
  a'4 a'4 a'4 \breathe | % 22
  a'4 a'4 a'4 | % 23
  fis'4\! fis'4 fis'4 | % 24
  \break
  \mark \default gis'4\mf gis'4 gis'4 | % 25
  a'4 a'4 a'4 | % 26
  fis'4 fis'4 fis'4 | % 27
  gis'4 gis'4 gis'4 \breathe | % 28
  a'4\> a'4 a'4 | % 29
  fis'4 fis'4 a'4 | % 30
  fis'4^\markup { \italic "rit." } fis'4 fis'4 | % 31
  gis'4\!\mp gis'4 gis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Andante" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key bes \major \mark \default f'2--\mp f'2-- | % 9
  g'1-- | % 10
  c''2-- \breathe c''4 c''4 | % 11
  bes'4 bes'4 bes'4 bes'4 | % 12
  bes'1--\< \breathe | % 13
  a'2-- a'4 a'4 | % 14
  bes'4 bes'4 g'2-- | % 15
  f'2--\! \breathe f'4 f'4 | % 16
  \break
  \key g \minor \mark \default bes'4\f bes'4 bes'4 g'4 | % 17
  fis'1-- \breathe | % 18
  g'2-- g'4 bes'4 | % 19
  a'4 a'4 a'2-- | % 20
  bes'2--\< \breathe g'4 g'4 | % 21
  f'2-- f'4 f'4 | % 22
  g'4 g'4 g'2-- \breathe | % 23
  fis'2--\! fis'4 fis'4 | % 24
  \break
  \mark \default bes'4\mf bes'4 bes'4 g'4 | % 25
  f'1-- \breathe | % 26
  g'2-- g'4 g'4 | % 27
  g'4 g'4 g'2-- | % 28
  g'2--\> \breathe bes'4 bes'4 | % 29
  a'4 a'4 c''4 c''4 | % 30
  c''4^\markup { \italic "rit." } c''4 c''2-- \breathe | % 31
  bes'2--\!\mp bes'4 bes'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \dorian \tempo "Bossa nova" 4 = 110 \mark \default r8 e'8-.\mf r8 e'8-. r8 e'8-. r8 e'8-. | % 1
  r8 e'8-. r8 e'8-. r4 e'4-. | % 2
  r8 fis'8-. r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 3
  r8 g'8-. r8 g'8-. r4 g'4-. | % 4
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 5
  r8 c''8-. r8 c''8-. r4 c''4-. | % 6
  r8 b'8-. r8 b'8-. r8 b'8-. r8 b'8-. | % 7
  r8 c''8-. r8 c''8-. r4 c''4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default fis'4\mp fis'4 fis'4 | % 9
  fis'4 fis'4 fis'4 | % 10
  b'4 b'4 b'4 | % 11
  c''4 c''4 c''4 | % 12
  fis'4\< fis'4 fis'4 | % 13
  g'4 g'4 g'4 \breathe | % 14
  a'4 a'4 a'4 | % 15
  g'4\! g'4 g'4 | % 16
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
  \mark \default c''2--\f c''2-- | % 25
  c''4 c''4 c''2-- | % 26
  c''2-- c''4 c''4 | % 27
  a'4 a'4 fis'4 fis'4 | % 28
  fis'1--\> \breathe | % 29
  fis'2-- fis'4 fis'4 | % 30
  g'4^\markup { \italic "rit." } g'4 g'2-- | % 31
  c''2--\!\mp c''4 c''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key b \phrygian \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default d'1~--\mp d'4 | % 9
  cis'1~-- cis'4 \breathe | % 10
  d'1~-- d'4 | % 11
  e'1~-- e'4 \breathe | % 12
  d'1~--\< d'4 | % 13
  e'1~-- e'4 \breathe | % 14
  e'1~-- e'4 | % 15
  e'1~--\! e'4 \breathe | % 16
  \break
  \mark \default d'4.\mf e'8 fis'4 e'2 | % 17
  e'4. c'8 c'4 e'4 d'4 \breathe | % 18
  d'4 c'4 e'4 d'8 fis'8 g'4 | % 19
  a'2 g'8 a'16 g'16 b'4 b'4 \breathe | % 20
  b'4\< c''4 b'4 a'8 fis'8 g'4 | % 21
  g'4 e'8 d'4 e'8 fis'2 \breathe | % 22
  e'8 g'8 fis'4 fis'4 fis'2 | % 23
  e'4.\! fis'8 d'4 d'4 fis'4 \breathe | % 24
  \break
  \mark \default fis'2\f fis'2. | % 25
  e'2. fis'2 \breathe | % 26
  g'2. fis'2 | % 27
  e'2. d'2 \breathe | % 28
  d'2.\> e'2 | % 29
  e'2 d'4 fis'2 \breathe | % 30
  g'2^\markup { \italic "rit." } a'4 b'2 | % 31
  b'1~\!\mp b'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Lento" 4 = 56 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key f \major \mark \default g'2--\p g'2-- | % 9
  a'1-- | % 10
  g'2-- \breathe bes'4 g'4 | % 11
  g'4 bes'4 g'2-- | % 12
  a'1--\< \breathe | % 13
  bes'2-- bes'4 bes'4 | % 14
  bes'4 bes'4 bes'2-- | % 15
  a'2--\! \breathe a'4 a'4 | % 16
  \break
  \key d \minor \tempo "Più mosso" 4 = 60 \mark \default bes'2--\mp bes'2-- | % 17
  f'1-- \breathe | % 18
  g'2-- g'4 g'4 | % 19
  f'4 f'4 f'2-- | % 20
  bes'2--\< \breathe bes'4 bes'4 | % 21
  f'2-- f'4 f'4 | % 22
  g'4 g'4 g'2-- \breathe | % 23
  a'2--\! a'4 a'4 | % 24
  \break
  \mark \default g'4\p g'4 a'4 a'4 | % 25
  a'4 a'4 a'2-- \breathe | % 26
  bes'2-- g'4 g'4 | % 27
  a'4 a'4 a'4 a'4 | % 28
  f'1--\> \breathe | % 29
  g'2-- g'4 g'4 | % 30
  g'4^\markup { \italic "rit." } g'4 g'2-- | % 31
  f'2--\!\mp \breathe f'4 f'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \dorian \tempo "Allegro" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'4.\mp f'8-. e'4-. d'4-. | % 9
  e'4-. f'8-. e'16-. g'16-. a'2 | % 10
  a'4-. g'8-. f'4-. e'4. \breathe | % 11
  e'4. d'8-. f'2 | % 12
  g2.\< a4-. | % 13
  g4-. f4-. f8.-. g16-. a4-. \breathe | % 14
  a8-. bes4-. d'8-. bes2 | % 15
  c'4-.\! \tuplet 3/2 { d'4-. f'8-. } g'4-. f'4-. | % 16
  \break
  \mark \default g'4.\mf f'8-. e'4-. d'4-. \breathe | % 17
  e'4-. f'8-. e'16-. g'16-. a'2 | % 18
  a'4-. g'8-. f'4-. e'4. | % 19
  e'4. d'8-. f'2 \breathe | % 20
  g2.\< a4-. | % 21
  g4-. f4-. f8.-. g16-. a4-. | % 22
  a8-. bes4-. d'8-. bes2 \breathe | % 23
  c'4-.\! \tuplet 3/2 { d'4-. f'8-. } g'4-. f'4-. | % 24
  \break
  \mark \default g'4.\f f'8-. e'4-. d'4-. | % 25
  e'4-. f'8-. e'16-. g'16-. a'2 \breathe | % 26
  a'4-. g'8-. f'4-. e'4. | % 27
  e'4. d'8-. f'2 | % 28
  g'4-.\> e'4-. g'2 \breathe | % 29
  g'2 a'4. f'8-. | % 30
  f'4-.^\markup { \italic "rit." } \tuplet 3/2 { g'4-. bes'8-. } a'4-. g'4-. | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key g \mixolydian \tempo "Vivace" 4 = 108 \mark \default b'4--\mf b'2-- b'4-- r4 | % 1
  b'4-- b'2-- b'4-- r4 | % 2
  c''4-- c''2-- c''4-- r4 | % 3
  a'4-- a'2-- a'4-- r4 | % 4
  b'4-- b'2-- b'4-- r4 | % 5
  b'4-- b'2-- b'4-- r4 | % 6
  a'4-- a'2-- a'4-- r4 | % 7
  b'4-- b'2-- b'4-- r4 | % 8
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
  \tempo "Più mosso" 4 = 116 \mark \default g'4 g'4 g'4 g'4 g'4 | % 17
  g'4 g'4 g'4 b'4 b'4 | % 18
  c''4 c''4 c''4 c''4 c''4 | % 19
  b'4 b'4 b'4 g'4 g'4 \breathe | % 20
  b'4\< b'4 g'4 g'4 g'4 | % 21
  g'4 g'4 g'4 b'4 b'4 | % 22
  c''4 c''4 c''4 g'4 g'4 | % 23
  f'4\! f'4 f'4 f'4 f'4 \breathe | % 24
  \break
  \mark \default g'4\f g'4 g'4 b'4 b'4 | % 25
  b'4 g'4 g'4 b'4 b'4 | % 26
  c''4 c''4 c''4 a'4 a'4 | % 27
  a'4 c''4 c''4 a'4 a'4 \breathe | % 28
  g'4\> g'4 c''4 c''4 c''4 | % 29
  a'4 a'4 a'4 c''4 c''4 | % 30
  a'4^\markup { \italic "rit." } a'4 a'4 a'4 f'4 | % 31
  b'4\!\mp b'4 b'4 b'4 b'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key f \minor \tempo "Jig tempo" 4. = 60 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key aes \major \mark \default aes'4\mp aes'4 c''4 | % 9
  c''4 c''4 g'4 | % 10
  g'4 g'4 g'4 | % 11
  g'4 bes'4 g'4 | % 12
  aes'4\< aes'4 c''4 \breathe | % 13
  f'4 aes'4 f'4 | % 14
  aes'4 aes'4 aes'4 | % 15
  c''4\! c''4 c''4 | % 16
  \break
  \key f \minor \mark \default g'4\f g'4 g'4 | % 17
  bes'4 c''4 bes'4 \breathe | % 18
  f'4 f'4 aes'4 | % 19
  f'4 aes'4 f'4 | % 20
  g'4\< g'4 bes'4 | % 21
  g'4 bes'4 g'4 | % 22
  f'4 f'4 f'4 \breathe | % 23
  g'4\! g'4 g'4 | % 24
  \break
  \mark \default f'4\mf f'4 aes'4 | % 25
  c''4 aes'4 c''4 | % 26
  f'4 aes'4 aes'4 | % 27
  bes'4 f'4 f'4 \breathe | % 28
  f'4\> f'4 aes'4 | % 29
  g'4 g'4 bes'4 | % 30
  bes'4^\markup { \italic "rit." } bes'4 bes'4 | % 31
  aes'4\!\mp aes'4 aes'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key a \minor \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c''2.--\mp | % 9
  c''2.-- | % 10
  d''2.-- | % 11
  b'2.-- \breathe | % 12
  c''2.--\< | % 13
  a'2.-- | % 14
  a'2.-- | % 15
  gis'2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default a'2.\mf | % 17
  a'8 b'16 c''16 c''4 a'4 | % 18
  a'4 g'4 g'4 | % 19
  gis'4. a'8 gis'4 \breathe | % 20
  a'4.\< b'8 c''4 | % 21
  c''8 e''4 d''4 c''8 | % 22
  d''4 f''8. e''16 f''4 | % 23
  e''4\! f''8 e''4 d''8 \breathe | % 24
  \break
  \mark \default e'4\f g'4 a'4 | % 25
  a'2 f'4 | % 26
  f'4 g'4 e'4 | % 27
  e'4 e'4 gis'4 \breathe | % 28
  a'4\> g'2 | % 29
  a'2. | % 30
  b'2^\markup { \italic "rit." } gis'4 | % 31
  a'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \mixolydian \tempo "Allegretto" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g'4-.\mp f'4-. \tuplet 3/2 { a'8-. bes'8-. a'8-. } f'4-. | % 9
  g'8-. bes'4-. c''4-. bes'4-. a'8-. | % 10
  a'8-. c''8-. a'16-. bes'16-. g'16-. e'16-. d'2 | % 11
  \tuplet 3/2 { d'4-. c'8-. } bes4-. bes2 \breathe | % 12
  \tuplet 3/2 { c'4-.\< bes8-. } c'4-. bes2 | % 13
  bes4. d'8-. c'4-. e'4-. | % 14
  f'8.-. d'16-. e'4-. g'2 | % 15
  f'8-.\! e'8-. f'4-. g'2 \breathe | % 16
  \break
  \mark \default g'4-.\mf f'4-. \tuplet 3/2 { a'8-. bes'8-. a'8-. } f'4-. | % 17
  g'8-. bes'4-. c''4-. bes'4-. a'8-. | % 18
  a'8-. c''8-. a'16-. bes'16-. g'16-. e'16-. d'2 | % 19
  \tuplet 3/2 { d'4-. c'8-. } bes4-. bes2 \breathe | % 20
  \tuplet 3/2 { c'4-.\< bes8-. } c'4-. bes2 | % 21
  bes4. d'8-. c'4-. e'4-. | % 22
  f'8.-. d'16-. e'4-. g'2 | % 23
  f'8-.\! e'8-. f'4-. g'2 \breathe | % 24
  \break
  \mark \default g'4-.\f f'4-. \tuplet 3/2 { a'8-. bes'8-. a'8-. } f'4-. | % 25
  g'8-. bes'4-. c''4-. bes'4-. a'8-. | % 26
  a'8-. c''8-. a'16-. bes'16-. g'16-. e'16-. d'2 | % 27
  \tuplet 3/2 { d'4-. c'8-. } bes4-. bes2 \breathe | % 28
  c'4-.\> c'4-. d'2 | % 29
  c'4. e'8-. d'4-. e'4-. | % 30
  f'4-.^\markup { \italic "rit." } e'4-. d'16-. f'16-. e'8-. c'4-. | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \lydian \tempo "Allegretto" 4 = 92 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default fis'2--\mp fis'2-- | % 9
  g'1-- | % 10
  fis'2-- fis'4 fis'4 | % 11
  b'4 b'4 b'2-- \breathe | % 12
  fis'1--\< | % 13
  g'2-- g'4 g'4 | % 14
  g'4 g'4 g'2-- | % 15
  fis'2--\! \breathe fis'4 fis'4 | % 16
  \break
  \tempo "Più mosso" 4 = 99 \mark \default b'2--\mf b'2-- | % 17
  a'1-- | % 18
  a'2-- a'4 a'4 | % 19
  b'4 b'4 b'2-- \breathe | % 20
  b'2--\< b'4 b'4 | % 21
  a'2-- a'4 a'4 | % 22
  a'4 a'4 a'2-- | % 23
  fis'2--\! fis'4 fis'4 \breathe | % 24
  \break
  \mark \default g'2--\f g'2-- | % 25
  a'1-- | % 26
  a'2-- a'4 a'4 | % 27
  g'4 g'4 g'2-- \breathe | % 28
  g'2--\> g'4 b'4 | % 29
  a'4 a'4 a'4 a'4 | % 30
  fis'4^\markup { \italic "rit." } fis'4 fis'2-- | % 31
  b'2--\!\mp b'4 b'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key gis \dorian \tempo "Adagio" 4 = 50 \mark \default r4 gis'2--\pp | % 1
  r4 gis'2-- | % 2
  r4 ais'2-- | % 3
  r4 fis'2-- | % 4
  r4 fis'2-- | % 5
  r4 b'2-- | % 6
  r4 ais'2-- | % 7
  r4 b'2-- | % 8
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
  \mark \default eis'4\mp eis'4 eis'4 | % 17
  fis'4 fis'4 fis'4 | % 18
  fis'4 ais'4 ais'4 \breathe | % 19
  b'4 b'4 gis'4 | % 20
  gis'4\< eis'4 eis'4 | % 21
  eis'4 eis'4 eis'4 \breathe | % 22
  gis'4 gis'4 eis'4 | % 23
  fis'4\! fis'4 fis'4 | % 24
  \break
  \mark \default gis'4\p gis'4 b'4 \breathe | % 25
  gis'4 eis'4 gis'4 | % 26
  ais'4 ais'4 ais'4 | % 27
  b'4 b'4 b'4 \breathe | % 28
  gis'4\> gis'4 eis'4 | % 29
  eis'4 eis'4 eis'4 | % 30
  fis'4^\markup { \italic "rit." } fis'4 fis'4 \breathe | % 31
  b'4\!\mp b'4 b'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \lydian \tempo "Tempo di marcia" 4 = 108 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 108 \mark \default gis'4\f gis'4 gis'4 | % 9
  b'4 b'4 b'4 | % 10
  b'4 b'4 b'4 | % 11
  fis'4 fis'4 fis'4 | % 12
  gis'4\< gis'4 gis'4 | % 13
  b'4 b'4 b'4 \breathe | % 14
  b'4 b'4 b'4 | % 15
  fis'4\! fis'4 fis'4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 116 \mark \default b'2-- b'2-- | % 17
  b'1-- | % 18
  gis'2-- gis'4 gis'4 \breathe | % 19
  gis'4 gis'4 gis'2-- | % 20
  b'2--\< b'4 b'4 | % 21
  b'2-- gis'4 gis'4 | % 22
  gis'4 gis'4 gis'2-- | % 23
  fis'2--\! \breathe fis'4 fis'4 | % 24
  \break
  \mark \default gis'2--\ff gis'2-- | % 25
  gis'1-- | % 26
  ais'2-- ais'4 ais'4 | % 27
  ais'4 ais'4 fis'2-- \breathe | % 28
  ais'2--\> ais'4 ais'4 | % 29
  fis'4 fis'4 fis'4 ais'4 | % 30
  fis'4^\markup { \italic "rit." } fis'4 fis'2-- | % 31
  gis'2--\!\mp gis'4 gis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key dis \minor \tempo "Adagio" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 dis'4-.\mp r4 dis'4-. | % 9
  r4 eis'4-. r4 eis'4-. | % 10
  r4 dis'4-. r4 dis'4-. | % 11
  r4 eis'4-. r4 eis'4-. | % 12
  r4 fis'4-.\< r4 fis'4-. | % 13
  r4 b'4-. r4 b'4-. | % 14
  r4 b'4-. r4 b'4-. | % 15
  r4 ais'4-.\! r4 ais'4-. | % 16
  \break
  \mark \default dis'4\mf b4 gis2 | % 17
  gis8 ais16 gis16 ais4 gis2 | % 18
  fis4 \tuplet 3/2 { gis4 b8 } cis'4 dis'4 \breathe | % 19
  cisis'2 dis'8 cisis'8 dis'4 | % 20
  dis'2\< dis'8 cis'8 ais4 | % 21
  b4 cis'16 eis'16 fis'16 gis'16 eis'4 dis'4 \breathe | % 22
  dis'4 dis'4 b16 cis'16 ais8 ais4 | % 23
  ais4\! b8 dis'4 fis'4. | % 24
  \break
  \mark \default ais1\f \breathe | % 25
  gis2 ais4 gis4 | % 26
  b2 dis'2 | % 27
  eis'2 cisis'2 \breathe | % 28
  dis'1\> | % 29
  dis'2 cis'4 b4 | % 30
  cisis'4^\markup { \italic "rit." } dis'4 eis'4 dis'4 \breathe | % 31
  dis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key cis \minor \tempo "Allegro" 4. = 68 \mark \default r8 cis'8-.\mf cis'8-. r8 cis'8-. cis'8-. | % 1
  r8 cis'8-. cis'8-. r8 cis'8-. cis'8-. | % 2
  r8 dis'8-. dis'8-. r8 dis'8-. dis'8-. | % 3
  r8 fis'8-. fis'8-. r8 fis'8-. fis'8-. | % 4
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 5
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 6
  r8 dis'8-. dis'8-. r8 dis'8-. dis'8-. | % 7
  r8 e'8-. e'8-. r8 e'8-. e'8-. \breathe | % 8
  \break
  \key e \major \mark \default b'4\mp b'4 gis'4 | % 9
  gis'4 gis'4 gis'4 | % 10
  a'4 a'4 a'4 | % 11
  fis'4 fis'4 fis'4 | % 12
  fis'4\< fis'4 b'4 | % 13
  gis'4 gis'4 gis'4 \breathe | % 14
  a'4 a'4 a'4 | % 15
  gis'4\! gis'4 gis'4 | % 16
  \break
  \key cis \minor \tempo "Più mosso" 4. = 73 \mark \default R1*6/8 | % 17
  R1*6/8 | % 18
  R1*6/8 | % 19
  R1*6/8 | % 20
  R1*6/8 | % 21
  R1*6/8 | % 22
  R1*6/8 | % 23
  R1*6/8 | % 24
  \break
  \mark \default gis'4\mf gis'4 gis'4 | % 25
  a'4 a'4 a'4 | % 26
  bis'4 bis'4 gis'4 | % 27
  gis'4 gis'4 gis'4 | % 28
  a'4\> a'4 a'4 | % 29
  b'4 b'4 b'4 | % 30
  bis'4^\markup { \italic "rit." } bis'4 bis'4 \breathe | % 31
  gis'4\!\mp gis'4 gis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \mixolydian \tempo "Allegretto" 4 = 94 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default fis'16-.\mp e'16-. dis'8-. cis'4-. e'2 | % 9
  e'2 \tuplet 3/2 { cis'4-. b8-. } cis'4-. | % 10
  b4-. dis'4-. e'8-. fis'16-. gis'16-. fis'4-. | % 11
  fis'16-. gis'16-. e'8-. fis'4-. a'2 | % 12
  fis4-.\< gis4-. fis4-. a4-. \breathe | % 13
  a2 fis4-. fis4-. | % 14
  gis4-. fis4-. fis4-. a8-. cis'8-. | % 15
  dis'4-.\! cis'4-. e'4-. \tuplet 3/2 { fis'8-. gis'8-. gis'8-. } | % 16
  \break
  \mark \default fis'16-.\mf e'16-. dis'8-. cis'4-. e'2 | % 17
  e'2 \breathe \tuplet 3/2 { cis'4-. b8-. } cis'4-. | % 18
  b4-. dis'4-. e'8-. fis'16-. gis'16-. fis'4-. | % 19
  fis'16-. gis'16-. e'8-. fis'4-. a'2 | % 20
  fis4-.\< gis4-. fis4-. a4-. | % 21
  a2 fis4-. fis4-. \breathe | % 22
  gis4-. fis4-. fis4-. a8-. cis'8-. | % 23
  dis'4-.\! cis'4-. e'4-. \tuplet 3/2 { fis'8-. gis'8-. gis'8-. } | % 24
  \break
  \mark \default fis'16-.\f e'16-. dis'8-. cis'4-. e'2 | % 25
  e'2 \tuplet 3/2 { cis'4-. b8-. } cis'4-. | % 26
  b4-. dis'4-. e'8-. fis'16-. gis'16-. fis'4-. \breathe | % 27
  fis'16-. gis'16-. e'8-. fis'4-. a'2 | % 28
  b'4-.\> a'8-. fis'4-. fis'8-. e'4-. | % 29
  e'4. gis'8-. gis'2 | % 30
  a'8-.^\markup { \italic "rit." } gis'16-. b'16-. cis''4-. b'2 | % 31
  b'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Keep the accompaniment short and soft so the tune floats on top.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key fis \lydian \tempo "Waltz" 4 = 126 \mark \default r4 ais'4-.\mp ais'4-. | % 1
  r4 ais'4-. ais'4-. | % 2
  r4 bis'4-. bis'4-. | % 3
  r4 bis'4-. bis'4-. | % 4
  r4 cis''4-. cis''4-. | % 5
  r4 cis''4-. cis''4-. | % 6
  r4 cis''4-. cis''4-. | % 7
  r4 ais'4-. ais'4-. | % 8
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
  \tempo "Più mosso" 4 = 136 \mark \default gis'4\f gis'4 gis'4 | % 17
  gis'4 gis'4 gis'4 | % 18
  ais'4 ais'4 ais'4 | % 19
  ais'4 fis'4 fis'4 | % 20
  eis'4\< eis'4 eis'4 | % 21
  eis'4 eis'4 eis'4 | % 22
  fis'4 fis'4 fis'4 | % 23
  eis'4\! eis'4 eis'4 \breathe | % 24
  \break
  \mark \default ais'4\mf ais'4 ais'4 | % 25
  gis'4 gis'4 gis'4 | % 26
  gis'4 gis'4 gis'4 | % 27
  fis'4 fis'4 fis'4 | % 28
  fis'4\> ais'4 ais'4 | % 29
  gis'4 bis'4 bis'4 | % 30
  eis'4^\markup { \italic "rit." } eis'4 eis'4 | % 31
  ais'4\!\mp ais'4 ais'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key ais \minor \tempo "Andante" 4 = 86 \mark \default r4 cis'4-.\mf | % 1
  r4 cis'4-. | % 2
  r4 dis'4-. | % 3
  r4 eis'4-. | % 4
  r4 dis'4-. | % 5
  r4 cis'4-. | % 6
  r4 bis4-. | % 7
  r4 cis'4-. | % 8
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
  \mark \default eis'4 eis'4 | % 17
  gisis'4 gisis'4 | % 18
  ais'4 ais'4 | % 19
  ais'4 ais'4 | % 20
  bis'4\< gisis'4 | % 21
  bis'4 gisis'4 | % 22
  ais'4 ais'4 | % 23
  gisis'4\! gisis'4 \breathe | % 24
  \break
  \mark \default gisis'4\f bis'4 | % 25
  eis'4 eis'4 | % 26
  eis'4 eis'4 | % 27
  eis'4 ais'4 | % 28
  ais'4\> ais'4 | % 29
  bis'4 bis'4 | % 30
  gisis'4^\markup { \italic "rit." } gisis'4 | % 31
  eis'4\!\mp eis'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key dis \dorian \tempo "Moderato" 4 = 68 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default fis'1~--\mp fis'4 | % 9
  gis'1~-- gis'4 | % 10
  gis'1~-- gis'4 \breathe | % 11
  fis'1~-- fis'4 | % 12
  fis'1~--\< fis'4 | % 13
  gis'1~-- gis'4 \breathe | % 14
  gis'1~-- gis'4 | % 15
  gis'1~--\! gis'4 | % 16
  \break
  \tempo "Più mosso" 4 = 73 \mark \default fis8\mf fis8 gis4 ais4 ais2 \breathe | % 17
  gis8 gis4 bis8 cis'4 dis'2 | % 18
  dis'2 eis'2. | % 19
  fis'4 dis'4 dis'4 dis'4 fis'4 \breathe | % 20
  fis'4.\< eis'8 fis'4 eis'4 gis'4 | % 21
  gis'8 fis'8 eis'4 gis'4 fis'2 | % 22
  gis'2 eis'4 fis'2 \breathe | % 23
  eis'2\! fis'2. | % 24
  \break
  \mark \default fis'4\f gis'4 fis'4 fis'4 eis'4 | % 25
  eis'4 eis'4 fis'4 gis'2 \breathe | % 26
  gis'4 fis'4 eis'4 fis'2 | % 27
  fis'2 fis'4 gis'2 | % 28
  fis'2\> gis'2. \breathe | % 29
  gis'2. ais'2 | % 30
  gis'2^\markup { \italic "rit." } bis'4 cis''2 | % 31
  dis''1~\!\mp dis''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \phrygian \tempo "Moderato" 4 = 82 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default d'2\mp c'4-. d'4-. | % 9
  ees'4-. c'8-. d'4-. c'4. | % 10
  c'2 ees'8-. d'8-. ees'4-. | % 11
  ees'4-. f'2. \breathe | % 12
  \tuplet 3/2 { g8-.\< bes8-. d'8-. } c'4-. d'2 | % 13
  ees'4-. d'4-. ees'4-. \tuplet 3/2 { g'8-. f'8-. ees'8-. } | % 14
  ees'4-. f'8-. f'8-. ees'4-. ees'4-. | % 15
  ees'4-.\! d'4-. f'4-. d'4-. \breathe | % 16
  \break
  \mark \default d'2\mf c'4-. d'4-. | % 17
  ees'4-. c'8-. d'4-. c'4. | % 18
  c'2 ees'8-. d'8-. ees'4-. | % 19
  ees'4-. f'2. \breathe | % 20
  \tuplet 3/2 { g8-.\< bes8-. d'8-. } c'4-. d'2 | % 21
  ees'4-. d'4-. ees'4-. \tuplet 3/2 { g'8-. f'8-. ees'8-. } | % 22
  ees'4-. f'8-. f'8-. ees'4-. ees'4-. | % 23
  ees'4-.\! d'4-. f'4-. d'4-. \breathe | % 24
  \break
  \mark \default d'2\f c'4-. d'4-. | % 25
  ees'4-. c'8-. d'4-. c'4. | % 26
  c'2 ees'8-. d'8-. ees'4-. | % 27
  ees'4-. f'2. \breathe | % 28
  g'2\> \tuplet 3/2 { aes'4-. bes'8-. } aes'4-. | % 29
  g'4-. bes'8-. aes'8-. g'4-. aes'4-. | % 30
  aes'8-.^\markup { \italic "rit." } c''16-. aes'16-. bes'8-. aes'16-. g'16-. g'2 | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Bossa nova" 4 = 106 \mark \default r8 b'8-.\mf r8 b'8-. r8 b'8-. r8 b'8-. | % 1
  r8 b'8-. r8 b'8-. r4 b'4-. | % 2
  r8 b'8-. r8 b'8-. r8 b'8-. r8 b'8-. | % 3
  r8 ais'8-. r8 ais'8-. r4 ais'4-. | % 4
  r8 b'8-. r8 b'8-. r8 b'8-. r8 b'8-. | % 5
  r8 b'8-. r8 b'8-. r4 b'4-. | % 6
  r8 ais'8-. r8 ais'8-. r8 ais'8-. r8 ais'8-. | % 7
  r8 b'8-. r8 b'8-. r4 b'4-. | % 8
  \break
  \key b \major \mark \default fis'2--\mp fis'2-- | % 9
  b'1-- | % 10
  ais'2-- ais'4 ais'4 | % 11
  ais'4 ais'4 ais'2-- | % 12
  b'1--\< \breathe | % 13
  gis'2-- b'4 gis'4 | % 14
  b'4 b'4 gis'2-- | % 15
  fis'2--\! fis'4 fis'4 | % 16
  \break
  \key gis \minor \tempo "Più mosso" 4 = 114 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default gis'4\f gis'4 gis'4 gis'4 | % 25
  gis'4 gis'4 gis'2-- | % 26
  b'2-- gis'4 gis'4 | % 27
  fisis'4 ais'4 fisis'2-- | % 28
  gis'2--\> b'4 b'4 \breathe | % 29
  ais'4 ais'4 fis'4 fis'4 | % 30
  fisis'4^\markup { \italic "rit." } fisis'4 fisis'2-- | % 31
  b'2--\!\mp b'4 b'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key fis \mixolydian \tempo "Allegretto" 4. = 74 \mark \default r8 ais'8-.\mf ais'8-. r8 ais'8-. ais'8-. | % 1
  r8 ais'8-. ais'8-. r8 ais'8-. ais'8-. | % 2
  r8 b'8-. b'8-. r8 b'8-. b'8-. | % 3
  r8 ais'8-. ais'8-. r8 ais'8-. ais'8-. | % 4
  r8 b'8-. b'8-. r8 b'8-. b'8-. | % 5
  r8 ais'8-. ais'8-. r8 ais'8-. ais'8-. | % 6
  r8 gis'8-. gis'8-. r8 gis'8-. gis'8-. | % 7
  r8 ais'8-. ais'8-. r8 ais'8-. ais'8-. | % 8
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
  \mark \default gis'4\f gis'4 gis'4 | % 17
  gis'4 gis'4 gis'4 | % 18
  ais'4 ais'4 ais'4 | % 19
  ais'4 ais'4 ais'4 | % 20
  gis'4\< gis'4 gis'4 | % 21
  b'4 b'4 b'4 | % 22
  b'4 b'4 fis'4 \breathe | % 23
  gis'4\! gis'4 gis'4 | % 24
  \break
  \mark \default ais'4\mf ais'4 ais'4 | % 25
  gis'4 gis'4 gis'4 | % 26
  fis'4 fis'4 fis'4 | % 27
  ais'4 ais'4 ais'4 | % 28
  b'4\> b'4 b'4 | % 29
  gis'4 gis'4 b'4 \breathe | % 30
  gis'4^\markup { \italic "rit." } gis'4 gis'4 | % 31
  ais'4\!\mp ais'4 ais'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \lydian \tempo "Medium swing" 4 = 122 \mark \default r4 d'4-.\mf r4 d'4-. | % 1
  d'4.-- d'8-. r2 | % 2
  r4 e'4-. r4 e'4-. | % 3
  fis'4.-- fis'8-. r2 | % 4
  r4 fis'4-. r4 fis'4-. | % 5
  fis'4.-- fis'8-. r2 | % 6
  r4 e'4-. r4 e'4-. | % 7
  fis'4.-- fis'8-. r2 | % 8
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
  \time 4/4 \tempo "Più mosso" 4 = 131 \mark \default fis'4\f fis'4 a'4 a'4 | % 17
  b'1-- | % 18
  gis'2-- gis'4 gis'4 | % 19
  fis'4 fis'4 a'4 a'4 | % 20
  a'2--\< a'4 a'4 | % 21
  fis'4 fis'4 a'4 a'4 \breathe | % 22
  gis'4 gis'4 b'2-- | % 23
  a'2--\! a'4 a'4 | % 24
  \break
  \mark \default fis'4\mf fis'4 a'4 a'4 | % 25
  fis'1-- | % 26
  a'2-- a'4 a'4 | % 27
  fis'4 fis'4 fis'2-- \breathe | % 28
  fis'1--\> | % 29
  b'2-- gis'4 gis'4 | % 30
  a'4^\markup { \italic "rit." } a'4 a'2-- | % 31
  fis'2--\!\mp fis'4 fis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key e \minor \tempo "Andante" 4 = 56 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default b'2.--\mp | % 9
  c''2.-- | % 10
  c''2.-- | % 11
  b'2.-- \breathe | % 12
  g'2.--\< | % 13
  g'2.-- | % 14
  a'2.-- | % 15
  fis'2.--\! \breathe | % 16
  \break
  \mark \default e'4\mf d'8 c'4 b8 | % 17
  c'4 c'2 | % 18
  c'4 a4 fis4 | % 19
  fis4 a8 c'16 dis'16 b4 \breathe | % 20
  b8\< b4 g4 fis8 | % 21
  \tuplet 3/2 { g4 b8 } d'4 e'4 | % 22
  e'4 fis'2 | % 23
  fis'4\! e'4 fis'4 \breathe | % 24
  \break
  \mark \default b4\f c'2 | % 25
  c'4 b4 d'4 | % 26
  e'4 d'4 e'4 | % 27
  fis'2 \breathe e'4 | % 28
  e'2\> fis'4 | % 29
  e'2. | % 30
  fis'4^\markup { \italic "rit." } e'2 \breathe | % 31
  e'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key e \dorian \tempo "Moderato" 4 = 88 \mark \default r4 b'4-.\mf r4 b'4-. r4 | % 1
  r4 b'4-. r4 b'4-. r4 | % 2
  r4 a'4-. r4 a'4-. r4 | % 3
  r4 b'4-. r4 b'4-. r4 | % 4
  r4 b'4-. r4 b'4-. r4 | % 5
  r4 b'4-. r4 b'4-. r4 | % 6
  r4 b'4-. r4 b'4-. r4 | % 7
  r4 b'4-. r4 b'4-. r4 | % 8
  \break
  \mark \default a'4\mp a'4 a'4 a'4 a'4 | % 9
  fis'4 fis'4 fis'4 a'4 a'4 | % 10
  b'4 b'4 b'4 b'4 b'4 | % 11
  g'4 g'4 g'4 b'4 b'4 \breathe | % 12
  b'4\< b'4 b'4 fis'4 fis'4 | % 13
  b'4 g'4 b'4 g'4 g'4 | % 14
  b'4 b'4 b'4 b'4 b'4 | % 15
  b'4\! b'4 b'4 b'4 b'4 | % 16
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
  \mark \default b'4\f g'4 g'4 g'4 g'4 | % 25
  b'4 b'4 g'4 g'4 g'4 | % 26
  a'4 a'4 a'4 a'4 a'4 | % 27
  a'4 a'4 fis'4 fis'4 fis'4 \breathe | % 28
  a'4\> a'4 a'4 a'4 a'4 | % 29
  fis'4 fis'4 fis'4 fis'4 a'4 | % 30
  fis'4^\markup { \italic "rit." } fis'4 fis'4 fis'4 fis'4 | % 31
  g'4\!\mp g'4 g'4 g'4 g'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \phrygian \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default cis'4-.\mp \tuplet 3/2 { d'4-. cis'8-. } b4-. b4-. | % 9
  b8-. a8-. cis'4-. b2 | % 10
  b4-. cis'4-. e'4-. d'4-. | % 11
  cis'4-. b4-. cis'8-. b16-. g16-. fis4-. \breathe | % 12
  a8.-.\< g16-. a4-. cis'2 | % 13
  d'4-. cis'4-. d'16-. e'16-. d'8-. cis'4-. | % 14
  e'4-. d'8-. e'4-. fis'4. | % 15
  fis'4-.\! e'8-. g'4-. e'4. \breathe | % 16
  \break
  \mark \default cis'4-.\mf \tuplet 3/2 { d'4-. cis'8-. } b4-. b4-. | % 17
  b8-. a8-. cis'4-. b2 | % 18
  b4-. cis'4-. e'4-. d'4-. | % 19
  cis'4-. b4-. cis'8-. b16-. g16-. fis4-. \breathe | % 20
  a8.-.\< g16-. a4-. cis'2 | % 21
  d'4-. cis'4-. d'16-. e'16-. d'8-. cis'4-. | % 22
  e'4-. d'8-. e'4-. fis'4. | % 23
  fis'4-.\! e'8-. g'4-. e'4. \breathe | % 24
  \break
  \mark \default cis''4-.\f \tuplet 3/2 { d''4-. cis''8-. } b'4-. b'4-. | % 25
  b'8-. a'8-. cis''4-. b'2 | % 26
  b'4-. cis''4-. e''4-. d''4-. | % 27
  cis''4-. b'4-. cis''8-. b'16-. g'16-. fis'4-. \breathe | % 28
  fis'4-.\> fis'8-. fis'8-. fis'4-. fis'4-. | % 29
  fis'4-. fis'4-. fis'16-. a'16-. g'8-. a'4-. | % 30
  g'4-.^\markup { \italic "rit." } b'4-. cis''4-. e''4-. | % 31
  fis''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \minor \tempo "Adagio" 4 = 58 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default a'2--\mp a'2-- | % 9
  f'1-- | % 10
  f'2-- f'4 bes'4 \breathe | % 11
  c''4 c''4 c''2-- | % 12
  g'1--\< | % 13
  f'4 f'4 a'4 a'4 \breathe | % 14
  bes'4 bes'4 bes'2-- | % 15
  a'2--\! a'4 a'4 | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default a'2--\f a'2-- \breathe | % 17
  a'1-- | % 18
  a'2-- a'4 f'4 | % 19
  g'4 g'4 bes'2-- \breathe | % 20
  g'1--\< | % 21
  a'4 a'4 c''4 c''4 | % 22
  g'4 g'4 bes'2-- \breathe | % 23
  a'2--\! a'4 a'4 | % 24
  \break
  \mark \default g'2--\mf a'2-- | % 25
  f'1-- \breathe | % 26
  g'2-- bes'4 bes'4 | % 27
  a'4 a'4 a'4 g'4 | % 28
  f'1--\> \breathe | % 29
  g'2-- g'4 g'4 | % 30
  g'4^\markup { \italic "rit." } g'4 g'2-- | % 31
  f'2--\!\mp f'4 f'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \dorian \tempo "Rhumba" 4 = 104 \mark \default r8 e'8-.\mf r8 e'8-. r8 e'8-. r8 e'8-. | % 1
  r8 e'8-. r8 e'8-. r4 e'4-. | % 2
  r8 fis'8-. r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 3
  r8 g'8-. r8 g'8-. r4 g'4-. | % 4
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 5
  r8 c''8-. r8 c''8-. r4 c''4-. | % 6
  r8 b'8-. r8 b'8-. r8 b'8-. r8 b'8-. | % 7
  r8 c''8-. r8 c''8-. r4 c''4-. | % 8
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
  \mark \default a'2-- a'2-- | % 17
  fis'4 fis'4 fis'2-- | % 18
  b'2-- b'4 b'4 | % 19
  a'4 a'4 a'4 c''4 | % 20
  c''1--\< \breathe | % 21
  fis'4 fis'4 fis'4 a'4 | % 22
  b'4 b'4 b'2-- | % 23
  b'2--\! b'4 b'4 | % 24
  \break
  \mark \default c''2--\f c''2-- | % 25
  c''4 c''4 c''2-- \breathe | % 26
  c''2-- c''4 c''4 | % 27
  a'4 a'4 fis'4 fis'4 | % 28
  fis'1--\> | % 29
  fis'2-- fis'4 fis'4 | % 30
  g'4^\markup { \italic "rit." } g'4 g'2-- \breathe | % 31
  c''2--\!\mp c''4 c''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \mixolydian \tempo "Adagio" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 gis'4-.\mp r4 gis'4-. | % 9
  r4 b'4-. r4 b'4-. | % 10
  r4 ais'4-. r4 ais'4-. | % 11
  r4 gis'4-. r4 gis'4-. | % 12
  r4 gis'4-.\< r4 gis'4-. | % 13
  r4 b'4-. r4 b'4-. | % 14
  r4 cis''4-. r4 cis''4-. | % 15
  r4 dis''4-.\! r4 dis''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default \tuplet 3/2 { gis'4\mf eis'8 } fis'4 ais'2 | % 17
  b'4. gis'8 ais'2 | % 18
  ais'8 gis'16 b'16 b'4 ais'2 \breathe | % 19
  gis'4 ais'4 cis''4 ais'4 | % 20
  gis'4\< b'4 cis''4 b'8 ais'8 | % 21
  \tuplet 3/2 { b'8 ais'8 fis'8 } eis'4 dis'2 | % 22
  cis'4 \tuplet 3/2 { ais4 cis'8 } b4 cis'4 \breathe | % 23
  b2\! dis'8 eis'8 eis'4 | % 24
  \break
  \mark \default cis'4\f cis'4 b2 | % 25
  b1 | % 26
  cis'4 dis'4 b4 cis'4 \breathe | % 27
  cis'4 b4 cis'2 | % 28
  cis'1\> | % 29
  b4 ais4 gis4 ais4 | % 30
  b4^\markup { \italic "rit." } cis'4 eis'4 cis'4 \breathe | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Allegro" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default e'4-.\mp d'4-. c'4. e'8-. | % 9
  f'8.-. f'16-. e'4-. d'2 | % 10
  d'2. b4-. | % 11
  b2. a4-. \breathe | % 12
  \tuplet 3/2 { e'4-.\< d'8-. } c'4-. a2 | % 13
  a4. b8-. a4-. b4-. | % 14
  a8-. b16-. c'16-. d'4-. e'2 | % 15
  e'8-.\! e'4-. d'4-. f'4-. e'8-. \breathe | % 16
  \break
  \mark \default e'4-.\mf d'4-. c'4. e'8-. | % 17
  f'8.-. f'16-. e'4-. d'2 | % 18
  d'2. b4-. | % 19
  b2. a4-. \breathe | % 20
  \tuplet 3/2 { e'4-.\< d'8-. } c'4-. a2 | % 21
  a4. b8-. a4-. b4-. | % 22
  a8-. b16-. c'16-. d'4-. e'2 | % 23
  e'8-.\! e'4-. d'4-. f'4-. e'8-. \breathe | % 24
  \break
  \mark \default e'4-.\f d'4-. c'4. e'8-. | % 25
  f'8.-. f'16-. e'4-. d'2 | % 26
  d'2. b4-. | % 27
  b2. a4-. \breathe | % 28
  \tuplet 3/2 { a8-.\> b8-. c'8-. } e'4-. d'2 | % 29
  d'4-. f'8-. d'4-. e'4. | % 30
  \tuplet 3/2 { e'8-.^\markup { \italic "rit." } d'8-. e'8-. } f'4-. a'2 | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Tempo di marcia" 4 = 102 \mark \default r4 d'4-.\mf r4 d'4-. | % 1
  r4 d'4-. r4 d'4-. | % 2
  r4 e'4-. r4 e'4-. | % 3
  r4 e'4-. r4 e'4-. | % 4
  r4 fis'4-. r4 fis'4-. | % 5
  r4 fis'4-. r4 fis'4-. | % 6
  r4 e'4-. r4 e'4-. | % 7
  r4 d'4-. r4 d'4-. | % 8
  \break
  \key d \major \mark \default fis'2--\f a'2-- | % 9
  b'1-- | % 10
  g'2-- g'4 g'4 | % 11
  g'4 g'4 g'2-- | % 12
  a'1--\< \breathe | % 13
  a'4 a'4 a'4 a'4 | % 14
  a'4 a'4 a'2-- | % 15
  fis'2--\! fis'4 fis'4 | % 16
  \break
  \key b \minor \tempo "Più mosso" 4 = 110 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default fis'2--\ff fis'2-- | % 25
  g'1-- | % 26
  a'2-- a'4 a'4 | % 27
  fis'4 fis'4 ais'4 ais'4 | % 28
  b'1--\> \breathe | % 29
  a'2-- a'4 a'4 | % 30
  ais'4^\markup { \italic "rit." } ais'4 ais'2-- | % 31
  fis'2--\!\mp fis'4 fis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \phrygian \tempo "Allegretto" 4 = 94 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default gis'4\mp gis'4 gis'4 gis'4 | % 9
  gis'1-- | % 10
  fis'2-- fis'4 a'4 | % 11
  a'4 fis'4 fis'2-- | % 12
  gis'2--\< \breathe gis'4 gis'4 | % 13
  gis'4 gis'4 gis'4 gis'4 | % 14
  a'4 a'4 a'2-- | % 15
  fis'2--\! fis'4 fis'4 | % 16
  \break
  \mark \default gis'4\mf gis'4 gis'4 gis'4 \breathe | % 17
  gis'4 gis'4 gis'2-- | % 18
  gis'2-- gis'4 gis'4 | % 19
  gis'4 gis'4 gis'4 gis'4 | % 20
  gis'2--\< gis'4 gis'4 | % 21
  gis'4 gis'4 gis'4 gis'4 \breathe | % 22
  fis'4 fis'4 fis'2-- | % 23
  gis'2--\! gis'4 gis'4 | % 24
  \break
  \mark \default gis'2--\f gis'2-- | % 25
  a'1-- | % 26
  fis'2-- \breathe fis'4 a'4 | % 27
  gis'4 gis'4 gis'2-- | % 28
  a'2--\> a'4 a'4 | % 29
  b'4 b'4 b'4 b'4 | % 30
  gis'4^\markup { \italic "rit." } gis'4 gis'2-- \breathe | % 31
  gis'2--\!\mp gis'4 gis'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegro maestoso" 2 = 54 \mark \default eis'2.\f eis'4 | % 1
  fis'4 fis'2 fis'4 | % 2
  dis'2. dis'4 | % 3
  eis'4 eis'2 eis'4 | % 4
  dis'2. \breathe dis'4 | % 5
  cis'4 cis'2 cis'4 | % 6
  bis2 bis2 | % 7
  cis'1 | % 8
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
  \time 4/4 \tempo "Più mosso" 2 = 58 \mark \default fis'4 fis'4 ais'4 ais'4 | % 17
  bis'4 bis'4 gisis'2-- | % 18
  gisis'2-- gisis'4 bis'4 | % 19
  ais'4 ais'4 ais'4 ais'4 | % 20
  ais'2--\< fis'4 fis'4 | % 21
  ais'4 ais'4 ais'4 ais'4 \breathe | % 22
  ais'4 ais'4 ais'2-- | % 23
  gisis'2--\! gisis'4 gisis'4 | % 24
  \break
  \mark \default gisis'4\ff gisis'4 gisis'4 bis'4 | % 25
  eis'1-- | % 26
  eis'2-- eis'4 gisis'4 | % 27
  ais'4 ais'4 ais'2-- \breathe | % 28
  ais'2--\> fis'4 fis'4 | % 29
  bis'4 bis'4 gis'4 gis'4 | % 30
  gisis'4^\markup { \italic "rit." } gisis'4 gisis'2-- | % 31
  eis'2--\!\mp eis'4 eis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key cis \dorian \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default e'1~--\mp e'4 | % 9
  fis'1~-- fis'4 | % 10
  gis'1~-- gis'4 \breathe | % 11
  fis'1~-- fis'4 | % 12
  e'1~--\< e'4 | % 13
  fis'1~-- fis'4 \breathe | % 14
  fis'1~-- fis'4 | % 15
  fis'1~--\! fis'4 | % 16
  \break
  \mark \default gis2\mf \breathe fis8 fis16 gis16 ais4 fis4 | % 17
  fis2 ais4 b2 | % 18
  b2 dis'4 fis'4 gis'4 \breathe | % 19
  fis'8 gis'4 ais'8 gis'4 ais'2 | % 20
  gis'4\< fis'4 dis'4 e'8 fis'8 e'4 | % 21
  cis'4 cis'8 dis'8 e'4 e'2 \breathe | % 22
  fis'4. e'8 cis'4 b2 | % 23
  b4\! ais8 gis4 ais8 gis2 | % 24
  \break
  \mark \default gis'4\f fis'4 fis'4 ais'4 b'4 \breathe | % 25
  b'2 gis'2. | % 26
  gis'4 fis'4 gis'4 ais'4 b'4 | % 27
  b'2. \breathe cis''2 | % 28
  cis''4\> ais'4 fis'4 fis'4 gis'4 | % 29
  fis'4 ais'4 b'4 b'2 \breathe | % 30
  b'4^\markup { \italic "rit." } ais'4 b'4 b'4 cis''4 | % 31
  cis''1~\!\mp cis''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \mixolydian \tempo "Latin groove" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes'4\mp bes'4 bes'4 g'4 | % 9
  g'1-- | % 10
  f'2-- f'4 a'4 | % 11
  bes'4 bes'4 bes'2-- | % 12
  c''2--\< c''4 c''4 \breathe | % 13
  c''4 c''4 c''4 c''4 | % 14
  c''4 c''4 c''2-- | % 15
  bes'2--\! bes'4 bes'4 | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default g'4\mf g'4 g'4 g'4 | % 17
  a'4 a'4 a'2-- \breathe | % 18
  a'2-- a'4 c''4 | % 19
  c''4 c''4 g'4 g'4 | % 20
  c''2--\< c''4 a'4 | % 21
  g'4 g'4 g'4 g'4 | % 22
  f'4 f'4 f'2-- \breathe | % 23
  bes'2--\! bes'4 bes'4 | % 24
  \break
  \mark \default g'2--\f g'2-- | % 25
  a'1-- | % 26
  f'2-- f'4 a'4 | % 27
  c''4 a'4 c''2-- \breathe | % 28
  c''2--\> c''4 a'4 | % 29
  a'4 a'4 a'4 a'4 | % 30
  bes'4^\markup { \italic "rit." } bes'4 bes'2-- | % 31
  g'2--\!\mp g'4 g'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \minor \tempo "Allegro" 4 = 88 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default aes8-.\mp bes8-. c'8-. ees'8-. c'2 | % 9
  des'8-. ees'16-. f'16-. ees'4-. g'2 | % 10
  f'4-. des'4-. ees'16-. des'16-. c'8-. aes4-. | % 11
  g4-. f8.-. g16-. f2 \breathe | % 12
  aes8-.\< bes8-. des'8-. ees'8-. f'2 | % 13
  f'8-. g'4-. f'4-. ees'4-. des'8-. | % 14
  des'2 ees'4-. c'4-. | % 15
  c'2\! aes2 \breathe | % 16
  \break
  \mark \default aes8-.\mf bes8-. c'8-. ees'8-. c'2 | % 17
  des'8-. ees'16-. f'16-. ees'4-. g'2 | % 18
  f'4-. des'4-. ees'16-. des'16-. c'8-. aes4-. | % 19
  g4-. f8.-. g16-. f2 \breathe | % 20
  aes8-.\< bes8-. des'8-. ees'8-. f'2 | % 21
  f'8-. g'4-. f'4-. ees'4-. des'8-. | % 22
  des'2 ees'4-. c'4-. | % 23
  c'2\! aes2 \breathe | % 24
  \break
  \mark \default aes'8-.\f bes'8-. c''8-. ees''8-. c''2 | % 25
  des''8-. ees''16-. f''16-. ees''4-. g''2 | % 26
  f''4-. des''4-. ees''16-. des''16-. c''8-. aes'4-. | % 27
  g'4-. f'8.-. g'16-. f'2 \breathe | % 28
  f'8.-.\> f'16-. aes'4-. bes'2 | % 29
  bes'16-. des''16-. bes'16-. bes'16-. c''4-. ees''2 | % 30
  e''2^\markup { \italic "rit." } des''4-. f''4-. | % 31
  f''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key g \minor \tempo "Andante" 4. = 36 \mark \default r4 bes'2--\pp bes'2-- bes'4-- | % 1
  r4 a'2-- a'2-- a'4-- | % 2
  r4 a'2-- a'2-- a'4-- | % 3
  r4 bes'2-- bes'2-- bes'4-- | % 4
  r4 c''2-- c''2-- c''4-- | % 5
  r4 g'2-- g'2-- g'4-- | % 6
  r4 a'2-- a'2-- a'4-- | % 7
  r4 bes'2-- bes'2-- bes'4-- | % 8
  \break
  \mark \default g'4\p g'4 g'4 g'4 g'4 g'4 \breathe | % 9
  fis'4 fis'4 fis'4 fis'4 fis'4 fis'4 | % 10
  a'4 a'4 a'4 fis'4 fis'4 fis'4 \breathe | % 11
  g'4 g'4 g'4 g'4 g'4 g'4 | % 12
  bes'4\< bes'4 bes'4 g'4 g'4 g'4 \breathe | % 13
  f'4 f'4 f'4 f'4 f'4 f'4 | % 14
  g'4 g'4 g'4 g'4 g'4 g'4 \breathe | % 15
  fis'4\! fis'4 fis'4 fis'4 fis'4 fis'4 | % 16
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
  \mark \default g'4 g'4 g'4 g'4 g'4 g'4 | % 25
  fis'4 fis'4 fis'4 fis'4 fis'4 fis'4 \breathe | % 26
  a'4 a'4 a'4 fis'4 fis'4 fis'4 | % 27
  g'4 g'4 g'4 g'4 g'4 g'4 \breathe | % 28
  g'4\> g'4 g'4 c''4 c''4 c''4 | % 29
  a'4 a'4 a'4 c''4 c''4 c''4 \breathe | % 30
  c''4^\markup { \italic "rit." } c''4 c''4 c''4 c''4 c''4 | % 31
  bes'4\!\mp bes'4 bes'4 bes'4 bes'4 bes'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key gis \mixolydian \tempo "March" 4 = 112 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default fis'4\f fis'4 fis'4 ais'4 | % 9
  bis'1-- | % 10
  ais'2-- ais'4 fis'4 | % 11
  ais'4 fis'4 ais'2-- | % 12
  bis'2--\< bis'4 bis'4 \breathe | % 13
  ais'2-- ais'4 ais'4 | % 14
  gis'4 eis'4 eis'2-- | % 15
  fis'2--\! fis'4 fis'4 | % 16
  \break
  \mark \default ais'4 ais'4 ais'4 fis'4 | % 17
  bis'4 bis'4 bis'2-- \breathe | % 18
  fis'2-- fis'4 fis'4 | % 19
  bis'4 bis'4 bis'4 bis'4 | % 20
  ais'2--\< ais'4 fis'4 | % 21
  eis'4 eis'4 eis'4 eis'4 | % 22
  gis'4 eis'4 eis'2-- \breathe | % 23
  fis'2--\! fis'4 fis'4 | % 24
  \break
  \mark \default bis'4\ff bis'4 bis'4 bis'4 | % 25
  bis'1-- | % 26
  eis'2-- eis'4 gis'4 | % 27
  ais'4 ais'4 ais'2-- \breathe | % 28
  gis'1--\> | % 29
  ais'2-- eis'4 eis'4 | % 30
  fis'4^\markup { \italic "rit." } fis'4 fis'2-- | % 31
  bis'2--\!\mp bis'4 bis'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key b \lydian \tempo "Andante" 4 = 72 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default b'2.--\mp | % 9
  ais'2.-- | % 10
  gis'2.-- | % 11
  b'2.-- | % 12
  b'2.--\< \breathe | % 13
  b'2.-- | % 14
  cis''2.-- | % 15
  cis''2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default fis4\mf gis8 fis16 gis16 fis4 | % 17
  fis4 \tuplet 3/2 { ais8 gis8 ais8 } b4 \breathe | % 18
  cis'8 dis'4 cis'4 b8 | % 19
  b2 dis'4 | % 20
  dis'8\< cis'4 eis'4 dis'8 | % 21
  dis'4 cis'2 | % 22
  cis'4 dis'8 eis'8 gis'4 \breathe | % 23
  fis'4\! dis'8 cis'16 eis'16 fis'4 | % 24
  \break
  \mark \default fis2\f ais4 | % 25
  ais2 b4 | % 26
  cis'2 dis'4 | % 27
  dis'2. \breathe | % 28
  dis'2.\> | % 29
  dis'2 cis'4 | % 30
  cis'2^\markup { \italic "rit." } b4 | % 31
  b2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \minor \tempo "Allegretto" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default c'8-.\mp d'4-. c'8-. c'2 | % 9
  c'4-. ees'8-. f'4-. g'8-. f'4-. | % 10
  f'4-. d'4-. f'8-. ees'16-. d'16-. ees'4-. | % 11
  d'8-. f'4-. ees'8-. d'2 \breathe | % 12
  g8-.\< f4-. g4-. g4-. bes8-. | % 13
  c'4-. d'4-. ees'2 | % 14
  f'4-. g'4-. ees'4. d'8-. | % 15
  d'4-.\! ees'4-. d'4-. \tuplet 3/2 { b8-. c'8-. d'8-. \breathe } | % 16
  \break
  \mark \default c'8-.\mf d'4-. c'8-. c'2 | % 17
  c'4-. ees'8-. f'4-. g'8-. f'4-. | % 18
  f'4-. d'4-. f'8-. ees'16-. d'16-. ees'4-. | % 19
  d'8-. f'4-. ees'8-. d'2 \breathe | % 20
  g8-.\< f4-. g4-. g4-. bes8-. | % 21
  c'4-. d'4-. ees'2 | % 22
  f'4-. g'4-. ees'4. d'8-. | % 23
  d'4-.\! ees'4-. d'4-. \tuplet 3/2 { b8-. c'8-. d'8-. \breathe } | % 24
  \break
  \mark \default c'8-.\f d'4-. c'8-. c'2 | % 25
  c'4-. ees'8-. f'4-. g'8-. f'4-. | % 26
  f'4-. d'4-. f'8-. ees'16-. d'16-. ees'4-. | % 27
  d'8-. f'4-. ees'8-. d'2 \breathe | % 28
  ees'4.\> g'8-. aes'4-. bes'4-. | % 29
  aes'4-. c''4-. c''4. d''8-. | % 30
  d''2.^\markup { \italic "rit." } c''4-. | % 31
  c''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \dorian \tempo "Medium swing" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default gis'2--\mp gis'2-- | % 9
  a'1-- | % 10
  b'2-- b'4 b'4 | % 11
  gis'4 gis'4 gis'2-- | % 12
  gis'1--\< \breathe | % 13
  a'4 a'4 a'4 a'4 | % 14
  b'4 b'4 gis'2-- | % 15
  gis'2--\! gis'4 gis'4 | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default a'2--\f a'2-- | % 17
  b'1-- \breathe | % 18
  b'2-- b'4 b'4 | % 19
  gis'4 gis'4 gis'2-- | % 20
  a'1--\< | % 21
  b'2-- b'4 b'4 | % 22
  b'4 b'4 gis'2-- \breathe | % 23
  gis'2--\! gis'4 gis'4 | % 24
  \break
  \mark \default a'2--\mf a'2-- | % 25
  a'4 a'4 a'2-- | % 26
  fis'2-- fis'4 fis'4 | % 27
  b'4 b'4 gis'4 gis'4 \breathe | % 28
  fis'1--\> | % 29
  gis'2-- b'4 b'4 | % 30
  gis'4^\markup { \italic "rit." } gis'4 gis'2-- | % 31
  a'2--\!\mp a'4 a'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Bossa nova" 4 = 100 \mark \default r8 g'8-.\mf r8 g'8-. r8 g'8-. r8 g'8-. | % 1
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 2
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 3
  r8 g'8-. r8 g'8-. r4 g'4-. | % 4
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 5
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 6
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 7
  r8 g'8-. r8 g'8-. r4 g'4-. | % 8
  \break
  \key g \major \mark \default b'2--\mp g'2-- | % 9
  fis'1-- | % 10
  a'2-- fis'4 fis'4 | % 11
  g'4 g'4 g'2-- | % 12
  g'1--\< \breathe | % 13
  fis'2-- fis'4 fis'4 | % 14
  g'4 g'4 g'2-- | % 15
  b'2--\! b'4 b'4 | % 16
  \break
  \key e \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default g'2--\f b'2-- | % 25
  b'1-- | % 26
  a'2-- c''4 c''4 | % 27
  c''4 c''4 g'2-- | % 28
  a'2--\> \breathe a'4 a'4 | % 29
  fis'4 fis'4 fis'4 a'4 | % 30
  a'4^\markup { \italic "rit." } a'4 a'2-- | % 31
  g'2--\!\mp g'4 g'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Straight eighths" 4 = 128 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 128 \mark \default fis'4\mp fis'4 fis'4 | % 9
  gis'4 gis'4 gis'4 | % 10
  gis'4 gis'4 gis'4 | % 11
  fisis'4 fisis'4 fisis'4 | % 12
  gis'4\< b'4 b'4 | % 13
  gis'4 gis'4 gis'4 | % 14
  gis'4 gis'4 gis'4 | % 15
  fisis'4\! fisis'4 fisis'4 \breathe | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 138 \mark \default fisis'4\f fisis'4 ais'4 ais'4 | % 17
  gis'1-- | % 18
  gis'2-- gis'4 b'4 | % 19
  gis'4 gis'4 gis'2-- | % 20
  ais'2--\< ais'4 ais'4 | % 21
  b'2-- b'4 b'4 | % 22
  gis'4 gis'4 gis'2-- \breathe | % 23
  fisis'2--\! fisis'4 fisis'4 | % 24
  \break
  \mark \default gis'2--\ff b'2-- | % 25
  b'1-- | % 26
  gis'2-- gis'4 gis'4 | % 27
  gis'4 gis'4 gis'2-- | % 28
  gis'1--\> | % 29
  ais'2-- \breathe fis'4 fis'4 | % 30
  fisis'4^\markup { \italic "rit." } fisis'4 fisis'2-- | % 31
  b'2--\!\mp b'4 b'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \dorian \tempo "Adagio" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 cis'4-.\mp r4 cis'4-. | % 9
  r4 dis'4-. r4 dis'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 cis'4-. r4 cis'4-. | % 12
  r4 cis'4-.\< r4 cis'4-. | % 13
  r4 b4-. r4 b4-. | % 14
  r4 b4-. r4 b4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \mark \default fis'2.\mf a'4 | % 17
  \tuplet 3/2 { b'4 b'8 } cis''4 b'2 | % 18
  b'4 b'4 cis''4 \tuplet 3/2 { dis''8 cis''8 b'8 \breathe } | % 19
  a'8 b'16 dis''16 e''4 cis''2 | % 20
  cis''16\< dis''16 cis''8 b'4 dis''2 | % 21
  dis''4. b'8 b'2 | % 22
  b'4 a'8 gis'8 a'4 b'4 \breathe | % 23
  b'4\! a'8 gis'4 fis'4. | % 24
  \break
  \mark \default fis4\f a4 cis'4 dis'4 | % 25
  dis'1 | % 26
  e'4 dis'4 cis'4 cis'4 \breathe | % 27
  cis'1 | % 28
  cis'2\> dis'2 | % 29
  dis'1 | % 30
  e'2^\markup { \italic "rit." } \breathe gis'4 gis'4 | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key g \lydian \tempo "Alla marcia" 4 = 104 \mark \default r8 d'8-.\mf r8 d'8-. | % 1
  r8 d'8-. r8 d'8-. | % 2
  r8 e'8-. r8 e'8-. | % 3
  r8 e'8-. r8 e'8-. | % 4
  r8 g'8-. r8 g'8-. | % 5
  r8 fis'8-. r8 fis'8-. | % 6
  r8 fis'8-. r8 fis'8-. | % 7
  r8 g'8-. r8 g'8-. | % 8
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
  \tempo "Più mosso" 4 = 112 \mark \default a'4\f a'4 | % 17
  b'4 b'4 | % 18
  b'4 b'4 | % 19
  a'4 a'4 | % 20
  a'4\< a'4 | % 21
  b'4 b'4 | % 22
  a'4 a'4 | % 23
  fis'4\! fis'4 | % 24
  \break
  \mark \default g'4\ff g'4 | % 25
  fis'4 fis'4 \breathe | % 26
  a'4 a'4 | % 27
  a'4 a'4 | % 28
  a'4\> a'4 | % 29
  a'4 a'4 | % 30
  a'4^\markup { \italic "rit." } a'4 | % 31
  b'4\!\mp b'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Allegretto" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default d'8-.\mp c'8-. d'4-. d'2 | % 9
  d'4-. bes4-. c'8.-. d'16-. bes4-. | % 10
  bes4-. c'4-. d'4. e'8-. | % 11
  e'4-. f'16-. g'16-. f'16-. e'16-. cis'4-. cis'4-. \breathe | % 12
  f'4.\< d'8-. e'4-. d'4-. | % 13
  d'4-. \tuplet 3/2 { e'4-. d'8-. } f'4-. g'4-. | % 14
  g'4-. bes'8-. a'8-. g'4-. e'4-. | % 15
  e'4-.\! d'4-. cis'8-. e'8-. cis'4-. \breathe | % 16
  \break
  \mark \default d'8-.\mf c'8-. d'4-. d'2 | % 17
  d'4-. bes4-. c'8.-. d'16-. bes4-. | % 18
  bes4-. c'4-. d'4. e'8-. | % 19
  e'4-. f'16-. g'16-. f'16-. e'16-. cis'4-. cis'4-. \breathe | % 20
  f'4.\< d'8-. e'4-. d'4-. | % 21
  d'4-. \tuplet 3/2 { e'4-. d'8-. } f'4-. g'4-. | % 22
  g'4-. bes'8-. a'8-. g'4-. e'4-. | % 23
  e'4-.\! d'4-. cis'8-. e'8-. cis'4-. \breathe | % 24
  \break
  \mark \default d'8-.\f c'8-. d'4-. d'2 | % 25
  d'4-. bes4-. c'8.-. d'16-. bes4-. | % 26
  bes4-. c'4-. d'4. e'8-. | % 27
  e'4-. f'16-. g'16-. f'16-. e'16-. cis'4-. cis'4-. \breathe | % 28
  d'2\> e'8-. d'8-. e'4-. | % 29
  d'4-. bes8-. d'8-. f'4-. a'4-. | % 30
  a'4-.^\markup { \italic "rit." } \tuplet 3/2 { a'4-. g'8-. } f'4-. d'4-. | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key ais \minor \tempo "Jig tempo" 4. = 44 \mark \default r8 cis'8-.\mf cis'8-. r8 cis'8-. cis'8-. r2. | % 1
  r8 dis'8-. dis'8-. r8 dis'8-. dis'8-. r2. | % 2
  r8 dis'8-. dis'8-. r8 dis'8-. dis'8-. r2. | % 3
  r8 cis'8-. cis'8-. r8 cis'8-. cis'8-. r2. | % 4
  r8 cis'8-. cis'8-. r8 cis'8-. cis'8-. r2. | % 5
  r8 dis'8-. dis'8-. r8 dis'8-. dis'8-. r2. | % 6
  r8 bis8-. bis8-. r8 bis8-. bis8-. r2. | % 7
  r8 cis'8-. cis'8-. r8 cis'8-. cis'8-. r2. | % 8
  \break
  \mark \default eis'4\mp ais'4 ais'4 ais'4 ais'4 ais'4 | % 9
  ais'4 ais'4 ais'4 ais'4 ais'4 ais'4 \breathe | % 10
  gisis'4 gisis'4 gisis'4 gisis'4 bis'4 bis'4 | % 11
  ais'4 ais'4 ais'4 ais'4 ais'4 ais'4 \breathe | % 12
  fis'4\< fis'4 fis'4 fis'4 fis'4 ais'4 | % 13
  ais'4 ais'4 ais'4 fis'4 fis'4 fis'4 \breathe | % 14
  ais'4 ais'4 ais'4 ais'4 ais'4 ais'4 | % 15
  gisis'4\! gisis'4 gisis'4 gisis'4 gisis'4 gisis'4 | % 16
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
  \mark \default eis'4\mf ais'4 ais'4 ais'4 ais'4 ais'4 | % 25
  ais'4 ais'4 ais'4 ais'4 ais'4 ais'4 | % 26
  gisis'4 bis'4 gisis'4 gisis'4 gisis'4 bis'4 \breathe | % 27
  eis'4 eis'4 eis'4 eis'4 eis'4 eis'4 | % 28
  ais'4\> ais'4 ais'4 fis'4 fis'4 fis'4 | % 29
  bis'4 bis'4 bis'4 gis'4 gis'4 gis'4 \breathe | % 30
  gisis'4^\markup { \italic "rit." } gisis'4 gisis'4 gisis'4 gisis'4 gisis'4 | % 31
  eis'4\!\mp eis'4 eis'4 eis'4 eis'4 eis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Play the off-beats lightly so the groove bounces.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \phrygian \tempo "Easy swing" 4 = 116 \mark \default r4 g'4-.\mf r4 g'4-. | % 1
  g'4.-- g'8-. r2 | % 2
  r4 a'4-. r4 a'4-. | % 3
  a'4.-- a'8-. r2 | % 4
  r4 g'4-. r4 g'4-. | % 5
  g'4.-- g'8-. r2 | % 6
  r4 g'4-. r4 g'4-. | % 7
  g'4.-- g'8-. r2 | % 8
  \break
  \mark \default g'4\mp g'4 g'4 b'4 | % 9
  g'1-- | % 10
  a'2-- a'4 c''4 | % 11
  c''4 a'4 a'2-- | % 12
  g'2--\< g'4 b'4 | % 13
  g'4 g'4 b'4 b'4 \breathe | % 14
  g'4 g'4 g'2-- | % 15
  a'2--\! a'4 a'4 | % 16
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
  \mark \default g'2--\mf b'2-- | % 25
  c''1-- | % 26
  a'2-- a'4 c''4 | % 27
  b'4 g'4 g'2-- | % 28
  g'2--\> g'4 g'4 | % 29
  fis'4 fis'4 fis'4 a'4 \breathe | % 30
  g'4^\markup { \italic "rit." } g'4 g'2-- | % 31
  g'2--\!\mp g'4 g'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key a \minor \tempo "Moderato" 4 = 68 \mark \default R1*5/4 | % 1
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
  d'1~-- d'4 \breathe | % 11
  c'1~-- c'4 | % 12
  c'1~--\< c'4 | % 13
  d'1~-- d'4 \breathe | % 14
  b1~-- b4 | % 15
  b1~--\! b4 | % 16
  \break
  \tempo "Più mosso" 4 = 73 \mark \default c''2\mf a'8 f'16 f'16 f'4 f'4 \breathe | % 17
  f'4. g'8 a'4 g'2 | % 18
  g'2. a'2 | % 19
  g'4 f'8 f'16 f'16 f'4 f'2 \breathe | % 20
  f'4\< a'4 b'4 g'2 | % 21
  a'2 g'4 a'8 g'8 f'4 | % 22
  gis'2 b'2. \breathe | % 23
  b'4\! c''4 c''4 d''8 c''8 d''4 | % 24
  \break
  \mark \default e'2.\f d'2 | % 25
  d'2 b2. \breathe | % 26
  b2 c'4 d'2 | % 27
  e'2 g'4 e'2 | % 28
  f'4\> g'4 f'4 g'4 f'4 \breathe | % 29
  f'2 g'2. | % 30
  gis'2.^\markup { \italic "rit." } a'2 | % 31
  a'1~\!\mp a'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Euphonium (treble clef, \concat { B \override #' (font-name . "FreeSerif Bold") "♭" }) — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key dis \minor \tempo "Moderato" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default fis'8-.\mp eis'8-. dis'8-. cis'8-. b2 | % 9
  b4. dis'8-. eis'4-. fis'4-. | % 10
  eis'4. fis'8-. eis'2 | % 11
  eis'4-. fis'8-. gis'4-. fis'4. | % 12
  fis2\< \breathe gis4-. b4-. | % 13
  b2 dis'2 | % 14
  cis'8-. eis'16-. fis'16-. eis'4-. fis'2 | % 15
  eis'4-.\! eis'4-. fis'2 | % 16
  \break
  \mark \default fis'8-.\mf eis'8-. dis'8-. cis'8-. b2 \breathe | % 17
  b4. dis'8-. eis'4-. fis'4-. | % 18
  eis'4. fis'8-. eis'2 | % 19
  eis'4-. fis'8-. gis'4-. fis'4. | % 20
  fis2\< gis4-. b4-. | % 21
  b2 \breathe dis'2 | % 22
  cis'8-. eis'16-. fis'16-. eis'4-. fis'2 | % 23
  eis'4-.\! eis'4-. fis'2 | % 24
  \break
  \mark \default fis'8-.\f eis'8-. dis'8-. cis'8-. b2 | % 25
  b4. dis'8-. eis'4-. fis'4-. \breathe | % 26
  eis'4. fis'8-. eis'2 | % 27
  eis'4-. fis'8-. gis'4-. fis'4. | % 28
  fis'4-.\> eis'4-. eis'16-. eis'16-. fis'8-. gis'4-. | % 29
  gis'8-. ais'16-. fis'16-. dis'4-. dis'2 | % 30
  \tuplet 3/2 { eis'4-.^\markup { \italic "rit." } dis'8-. } fis'4-. dis'2 \breathe | % 31
  dis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \mixolydian \tempo "Allegro maestoso" 2 = 52 \mark \default e'2\f e'2 | % 1
  d'2 d'2 | % 2
  e'2 e'2 | % 3
  d'2 d'2 | % 4
  d'2 d'2 \breathe | % 5
  d'2 d'2 | % 6
  d'4 d'4 d'2 | % 7
  e'1 | % 8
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
  \tempo "Più mosso" 2 = 56 \mark \default g'4 g'4 g'4 g'4 | % 17
  a'1-- | % 18
  g'2-- g'4 g'4 | % 19
  f'4 bes'4 f'2-- | % 20
  f'1--\< \breathe | % 21
  g'2-- c''4 c''4 | % 22
  c''4 a'4 a'2-- | % 23
  bes'2--\! bes'4 bes'4 | % 24
  \break
  \mark \default g'4\ff g'4 g'4 g'4 | % 25
  f'1-- \breathe | % 26
  g'2-- g'4 g'4 | % 27
  g'4 g'4 g'2-- | % 28
  f'1--\> | % 29
  a'2-- a'4 a'4 | % 30
  bes'4^\markup { \italic "rit." } bes'4 bes'2-- \breathe | % 31
  g'2--\!\mp g'4 g'4 | % 32
 \bar "|." } }
 } }

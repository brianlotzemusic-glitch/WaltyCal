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

\bookpart {  \header { title = "No. 1" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Easy swing" 4 = 124 \mark \default r4 e4-.\mf r4 e4-. | % 1
  e4.-- e8-. r2 | % 2
  r4 e4-. r4 e4-. | % 3
  e4.-- e8-. r2 | % 4
  r4 dis4-. r4 dis4-. | % 5
  e4.-- e8-. r2 | % 6
  r4 fis4-. r4 fis4-. | % 7
  g4.-- g8-. r2 | % 8
  \break
  \key g \major \mark \default r4 d4-.\mp r4 d4-. | % 9
  e4.-- e8-. r2 | % 10
  r4 e4-. r4 e4-. | % 11
  e4.-- e8-. r2 | % 12
  r4 fis4-.\< r4 fis4-. | % 13
  g4.-- g8-. r2 | % 14
  r4 g4-. r4 g4-. | % 15
  g4.--\! g8-. r2 | % 16
  \break
  \key e \minor \mark \default r4 g4-.\f r4 g4-. | % 17
  a4.-- a8-. r2 | % 18
  r4 a4-. r4 a4-. | % 19
  fis4.-- fis8-. r2 | % 20
  r4 fis4-.\< r4 fis4-. | % 21
  e4.-- e8-. r2 | % 22
  r4 e4-. r4 e4-. | % 23
  dis4.--\! dis8-. r2 | % 24
  \break
  \mark \default r4 g4-.\mf r4 g4-. | % 25
  g4.-- g8-. r2 | % 26
  r4 fis4-. r4 fis4-. | % 27
  g4.-- g8-. r2 | % 28
  r4 g4-.\> r4 g4-. | % 29
  fis4.-- fis8-. r2 | % 30
  r4 fis4-.^\markup { \italic "rit." } r4 fis4-. | % 31
  g4.--\!\mp g8-. r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \dorian \tempo "Tempo di valse" 4 = 122 \mark \default r4 b,4-.\mp b,4-. | % 1
  r4 b,4-. b,4-. | % 2
  r4 cis4-. cis4-. | % 3
  r4 d4-. d4-. | % 4
  r4 b,4-. b,4-. | % 5
  r4 b,4-. b,4-. | % 6
  r4 b,4-. b,4-. | % 7
  r4 b,4-. b,4-. | % 8
  \break
  \mark \default r4 d4-.\mf d4-. | % 9
  r4 d4-. d4-. | % 10
  r4 e4-. e4-. | % 11
  r4 fis4-. fis4-. | % 12
  r4 g4-.\< g4-. | % 13
  r4 g4-. g4-. | % 14
  r4 cis4-. cis4-. | % 15
  r4 d4-.\! d4-. | % 16
  \break
  \tempo "Più mosso" 4 = 131 \mark \default r4 g4-.\f g4-. | % 17
  r4 g4-. g4-. | % 18
  r4 g4-. g4-. | % 19
  r4 a4-. a4-. | % 20
  r4 a4-.\< a4-. | % 21
  r4 a4-. a4-. | % 22
  r4 a4-. a4-. | % 23
  r4 b4-.\! b4-. | % 24
  \break
  \mark \default e2.\mf | % 25
  d4 d2 | % 26
  cis4 cis4 cis4 | % 27
  cis2 cis4 | % 28
  cis2\> cis4 \breathe | % 29
  cis2 cis4 | % 30
  d2^\markup { \italic "rit." } d4 | % 31
  e2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \minor \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default d2.--\mp | % 9
  cis2.-- | % 10
  d2.-- \breathe | % 11
  cis2.-- | % 12
  d2.--\< | % 13
  b,2.-- \breathe | % 14
  b,2.-- | % 15
  cis2.--\! | % 16
  \break
  \mark \default d2.--\mf \breathe | % 17
  cis2.-- | % 18
  d2.-- | % 19
  cis2.-- \breathe | % 20
  d2.--\< | % 21
  b,2.-- | % 22
  b,2.-- \breathe | % 23
  cis2.--\! | % 24
  \break
  \mark \default d2.--\f | % 25
  cis2.-- \breathe | % 26
  d2.-- | % 27
  fis2.-- | % 28
  d2.--\> \breathe | % 29
  e2.-- | % 30
  cis2.--^\markup { \italic "rit." } | % 31
  d2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \minor \tempo "Allegro maestoso" 2 = 46 \mark \default f8\f f4. f2 | % 1
  f8 f4. f2 | % 2
  e8 e4. e2 \breathe | % 3
  f4 f4 f2 | % 4
  a8 a4. a2 | % 5
  a2 a2 \breathe | % 6
  a2 a4 a4 | % 7
  a1 | % 8
  \break
  \key f \major \mark \default f4--\mp f2-- f4-- \breathe | % 9
  f4-- f2-- f4-- | % 10
  g4-- g2-- g4-- | % 11
  e4-- e2-- e4-- \breathe | % 12
  f4--\< f2-- f4-- | % 13
  d4-- d2-- d4-- | % 14
  d4-- d2-- d4-- \breathe | % 15
  c4--\! c2-- c4-- | % 16
  \break
  \key d \minor \tempo "Più mosso" 2 = 49 \mark \default a1--\f | % 17
  a1-- \breathe | % 18
  f1-- | % 19
  g1-- | % 20
  e1--\< | % 21
  e1-- \breathe | % 22
  f1-- | % 23
  e1--\! | % 24
  \break
  \mark \default r4 f4-.\ff r4 f4-. | % 25
  r4 f4-. r4 f4-. | % 26
  r4 e4-. r4 e4-. | % 27
  r4 e4-. r4 e4-. | % 28
  r4 d4-.\> r4 d4-. | % 29
  r4 d4-. r4 d4-. | % 30
  r4 e4-.^\markup { \italic "rit." } r4 e4-. | % 31
  r4 f4-.\!\mp r4 f4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \dorian \tempo "Allegretto" 4 = 90 \mark \default r4 a2--\mp a4-- | % 1
  r4 g2-- g4-- | % 2
  r4 g2-- g4-- | % 3
  r4 e2-- e4-- | % 4
  r4 f2-- f4-- | % 5
  r4 g2-- g4-- | % 6
  r4 g2-- g4-- | % 7
  r4 g2-- g4-- | % 8
  \break
  \mark \default r4 a4-. r4 a4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 e4-. r4 e4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \mark \default a1--\mf | % 17
  g1-- | % 18
  g1-- \breathe | % 19
  e1-- | % 20
  f1--\< | % 21
  g1-- \breathe | % 22
  g1-- | % 23
  g1--\! | % 24
  \break
  \mark \default a4--\f a2-- a4-- \breathe | % 25
  g4-- g2-- g4-- | % 26
  g4-- g2-- g4-- | % 27
  e4-- e2-- e4-- \breathe | % 28
  f4--\> f2-- f4-- | % 29
  g4-- g2-- g4-- | % 30
  g4--^\markup { \italic "rit." } g2-- g4-- \breathe | % 31
  f4--\!\mp f2-- f4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \mixolydian \tempo "Latin groove" 4 = 110 \mark \default r8 d8-.\mf r8 d8-. r8 d8-. r8 d8-. | % 1
  r8 d8-. r8 d8-. r4 d4-. | % 2
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 3
  r8 fis8-. r8 fis8-. r4 fis4-. | % 4
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 5
  r8 a8-. r8 a8-. r4 a4-. | % 6
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 7
  r8 fis8-. r8 fis8-. r4 fis4-. | % 8
  \break
  \mark \default r8 d8-.\mp r8 d8-. r8 d8-. r8 d8-. | % 9
  r8 d8-. r8 d8-. r4 d4-. | % 10
  r8 d8-. r8 d8-. r8 d8-. r8 d8-. | % 11
  r8 e8-. r8 e8-. r4 e4-. | % 12
  r8 e8-.\< r8 e8-. r8 e8-. r8 e8-. | % 13
  r8 fis8-. r8 fis8-. r4 fis4-. | % 14
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 15
  r8 e8-.\! r8 e8-. r4 e4-. | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default r8 c8-.\mf r8 c8-. r8 c8-. r8 c8-. | % 17
  r8 c8-. r8 c8-. r4 c4-. | % 18
  r8 c8-. r8 c8-. r8 c8-. r8 c8-. | % 19
  r8 c8-. r8 c8-. r4 c4-. | % 20
  r8 c8-.\< r8 c8-. r8 c8-. r8 c8-. | % 21
  r8 c8-. r8 c8-. r4 c4-. | % 22
  r8 d8-. r8 d8-. r8 d8-. r8 d8-. | % 23
  r8 c8-.\! r8 c8-. r4 c4-. | % 24
  \break
  \mark \default r8 d8-.\f r8 d8-. r8 d8-. r8 d8-. | % 25
  r8 d8-. r8 d8-. r4 d4-. | % 26
  r8 c8-. r8 c8-. r8 c8-. r8 c8-. | % 27
  r8 d8-. r8 d8-. r4 d4-. | % 28
  r8 d8-.\> r8 d8-. r8 d8-. r8 d8-. | % 29
  r8 e8-. r8 e8-. r4 e4-. | % 30
  r8 e8-.^\markup { \italic "rit." } r8 e8-. r8 e8-. r8 e8-. | % 31
  r8 fis8-.\!\mp r8 fis8-. r4 fis4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Rock" 4 = 112 \mark \default r4 a4->\mf r4 a4-> | % 1
  r4 a4-> r4 a4-> | % 2
  r4 a4-> r4 a4-> | % 3
  r4 g4-> r4 g8-> g8-> | % 4
  r4 g4-> r4 g4-> | % 5
  r4 f4-> r4 f4-> | % 6
  r4 gis4-> r4 gis4-> | % 7
  r4 a4-> r4 a8-> a8-> | % 8
  \break
  \key c \major \mark \default r4 e4->\mp r4 e4-> | % 9
  r4 e4-> r4 e4-> | % 10
  r4 f4-> r4 f4-> | % 11
  r4 f4-> r4 f8-> f8-> | % 12
  r4 e4->\< r4 e4-> | % 13
  r4 f4-> r4 f4-> | % 14
  r4 f4-> r4 f4-> | % 15
  r4 e4->\! r4 e8-> e8-> | % 16
  \break
  \key a \minor \mark \default r4 e4->\f r4 e4-> | % 17
  r4 e4-> r4 e4-> | % 18
  r4 e4-> r4 e4-> | % 19
  r4 f4-> r4 f8-> f8-> | % 20
  r4 f4->\< r4 f4-> | % 21
  r4 d4-> r4 d4-> | % 22
  r4 d4-> r4 d4-> | % 23
  r4 b,4->\! r4 b,8-> b,8-> | % 24
  \break
  \mark \default r4 a4->\ff r4 a4-> | % 25
  r4 g4-> r4 g4-> | % 26
  r4 g4-> r4 g4-> | % 27
  r4 g4-> r4 g8-> g8-> | % 28
  r4 a4->\> r4 a4-> | % 29
  r4 g4-> r4 g4-> | % 30
  r4 e4->^\markup { \italic "rit." } r4 e4-> | % 31
  r4 e4->\!\mp r4 e8-> e8-> | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 d4-.\mp r4 d4-. | % 9
  r4 ees4-. r4 ees4-. | % 10
  r4 f4-. r4 f4-. | % 11
  r4 f4-. r4 f4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 fis4-. r4 fis4-. | % 15
  r4 fis4-.\! r4 fis4-. | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default d1--\mf | % 17
  ees1-- | % 18
  f1-- \breathe | % 19
  f1-- | % 20
  g1--\< | % 21
  g1-- \breathe | % 22
  fis1-- | % 23
  fis1--\! | % 24
  \break
  \mark \default g4--\f g2-- \breathe g4-- | % 25
  g4-- g2-- g4-- | % 26
  f4-- f2-- f4-- | % 27
  f4-- f2-- \breathe f4-- | % 28
  ees4--\> ees2-- ees4-- | % 29
  ees4-- ees2-- ees4-- | % 30
  fis4--^\markup { \italic "rit." } fis2-- \breathe fis4-- | % 31
  bes4--\!\mp bes2-- bes4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \mixolydian \tempo "Moderato" 4 = 98 \mark \default r4 g2--\mp g4-- | % 1
  r4 f2-- f4-- | % 2
  r4 e2-- e4-- | % 3
  r4 f2-- f4-- | % 4
  r4 d2-- d4-- | % 5
  r4 f2-- f4-- | % 6
  r4 e2-- e4-- | % 7
  r4 f2-- f4-- | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  r4 f4-. r4 f4-. | % 10
  r4 e4-. r4 e4-. | % 11
  r4 f4-. r4 f4-. | % 12
  r4 d4-.\< r4 d4-. | % 13
  r4 f4-. r4 f4-. | % 14
  r4 e4-. r4 e4-. | % 15
  r4 f4-.\! r4 f4-. | % 16
  \break
  \mark \default g1--\mf | % 17
  f1-- | % 18
  e1-- \breathe | % 19
  f1-- | % 20
  d1--\< | % 21
  f1-- | % 22
  e1-- \breathe | % 23
  f1--\! | % 24
  \break
  \mark \default g4--\f g2-- g4-- | % 25
  f4-- f2-- f4-- | % 26
  e4-- e2-- \breathe e4-- | % 27
  f4-- f2-- f4-- | % 28
  d4--\> d2-- d4-- | % 29
  e4-- e2-- e4-- \breathe | % 30
  a4--^\markup { \italic "rit." } a2-- a4-- | % 31
  g4--\!\mp g2-- g4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro moderato" 4 = 102 \mark \default g4--\mf g2-- g4-- | % 1
  g4-- g2-- g4-- | % 2
  g4-- g2-- g4-- | % 3
  ees4-- ees2-- \breathe ees4-- | % 4
  ees4-- ees2-- ees4-- | % 5
  g4-- g2-- g4-- | % 6
  g4-- g2-- g4-- \breathe | % 7
  g4-- g2-- g4-- | % 8
  \break
  \key ees \major \mark \default r4 ees4-.\mp r4 ees4-. | % 9
  r4 ees4-. r4 ees4-. | % 10
  r4 f4-. r4 f4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 110 \mark \default f4--\mf f2-- f4-- | % 17
  ees4-- ees2-- ees4-- | % 18
  d4-- d2-- d4-- | % 19
  c4-- c2-- \breathe c4-- | % 20
  c4--\< c2-- c4-- | % 21
  ees4-- ees2-- ees4-- | % 22
  f4-- f2-- f4-- | % 23
  d4--\! d2-- \breathe d4-- | % 24
  \break
  \mark \default ees1--\f | % 25
  ees1-- | % 26
  d1-- | % 27
  ees1-- \breathe | % 28
  ees1--\> | % 29
  d1-- | % 30
  d1--^\markup { \italic "rit." } | % 31
  ees1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \dorian \tempo "Moderato" 2 = 52 \mark \default d2.\f d4 | % 1
  d2 d4 d4 | % 2
  e2. e4 | % 3
  e2 \breathe e4 e4 | % 4
  d2. d4 | % 5
  d4 d4 d4 d4 | % 6
  f2 f2 \breathe | % 7
  bes1 | % 8
  \break
  \mark \default d4--\mp d2-- d4-- | % 9
  d4-- d2-- d4-- | % 10
  e4-- e2-- \breathe e4-- | % 11
  f4-- f2-- f4-- | % 12
  d4--\< d2-- d4-- | % 13
  d4-- d2-- d4-- | % 14
  d4-- d2-- \breathe d4-- | % 15
  f4--\! f2-- f4-- | % 16
  \break
  \mark \default e1--\f | % 17
  e1-- | % 18
  f1-- \breathe | % 19
  g1-- | % 20
  f1--\< | % 21
  g1-- | % 22
  e1-- \breathe | % 23
  f1--\! | % 24
  \break
  \mark \default r4 g4-.\ff r4 g4-. | % 25
  r4 f4-. r4 f4-. | % 26
  r4 e4-. r4 e4-. | % 27
  r4 e4-. r4 e4-. | % 28
  r4 e4-.\> r4 e4-. | % 29
  r4 e4-. r4 e4-. | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  r4 g4-.\!\mp r4 g4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \mixolydian \tempo "Andante" 4 = 58 \mark \default r4 c2--\p c4-- | % 1
  r4 c2-- c4-- | % 2
  r4 d2-- d4-- | % 3
  r4 d2-- d4-- | % 4
  r4 ees2-- ees4-- | % 5
  r4 c2-- c4-- | % 6
  r4 c2-- c4-- | % 7
  r4 c2-- c4-- | % 8
  \break
  \mark \default r4 f4-.\mp r4 f4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default ees1--\f | % 17
  f1-- \breathe | % 18
  f1-- | % 19
  g1-- \breathe | % 20
  g1--\< | % 21
  f1-- \breathe | % 22
  f1-- | % 23
  ees1--\! \breathe | % 24
  \break
  \mark \default f2.\mf f4 | % 25
  f4 f2 f4 \breathe | % 26
  g2 g2 | % 27
  f4 f2 f4 \breathe | % 28
  f2.\> f4 | % 29
  g2. g4 \breathe | % 30
  g2.^\markup { \italic "rit." } g4 | % 31
  a1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 d4-.\mp r4 d4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 fis4-. r4 fis4-. | % 12
  r4 fis4-.\< r4 fis4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 ais4-.\! r4 ais4-. | % 16
  \break
  \mark \default d1--\mf | % 17
  g1-- | % 18
  g1-- \breathe | % 19
  fis1-- | % 20
  fis1--\< | % 21
  g1-- \breathe | % 22
  g1-- | % 23
  ais1--\! | % 24
  \break
  \mark \default d4--\f d2-- \breathe d4-- | % 25
  b,4-- b,2-- b,4-- | % 26
  b,4-- b,2-- b,4-- | % 27
  cis4-- cis2-- \breathe cis4-- | % 28
  d4--\> d2-- d4-- | % 29
  d4-- d2-- d4-- | % 30
  fis4--^\markup { \italic "rit." } fis2-- \breathe fis4-- | % 31
  fis4--\!\mp fis2-- fis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Straight eighths" 4 = 124 \mark \default r4 g4->\mf r4 g4-> | % 1
  r4 aes4-> r4 aes4-> | % 2
  r4 g4-> r4 g4-> | % 3
  r4 g4-> r4 g8-> g8-> | % 4
  r4 aes4-> r4 aes4-> | % 5
  r4 aes4-> r4 aes4-> | % 6
  r4 g4-> r4 g4-> | % 7
  r4 g4-> r4 g8-> g8-> | % 8
  \break
  \key ees \major \mark \default r4 bes,4->\mp r4 bes,4-> | % 9
  r4 c4-> r4 c4-> | % 10
  r4 bes,4-> r4 bes,4-> | % 11
  r4 bes,4-> r4 bes,8-> bes,8-> | % 12
  r4 bes,4->\< r4 bes,4-> | % 13
  r4 bes,4-> r4 bes,4-> | % 14
  r4 bes,4-> r4 bes,4-> | % 15
  r4 bes,4->\! r4 bes,8-> bes,8-> | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 133 \mark \default r4 ees4->\f r4 ees4-> | % 17
  r4 d4-> r4 d4-> | % 18
  r4 c4-> r4 c4-> | % 19
  r4 c4-> r4 c8-> c8-> | % 20
  r4 c4->\< r4 c4-> | % 21
  r4 c4-> r4 c4-> | % 22
  r4 c4-> r4 c4-> | % 23
  r4 d4->\! r4 d8-> d8-> | % 24
  \break
  \mark \default r4 g4->\ff r4 g4-> | % 25
  r4 aes4-> r4 aes4-> | % 26
  r4 g4-> r4 g4-> | % 27
  r4 g4-> r4 g8-> g8-> | % 28
  r4 aes4->\> r4 aes4-> | % 29
  r4 aes4-> r4 aes4-> | % 30
  r4 g4->^\markup { \italic "rit." } r4 g4-> | % 31
  r4 g4->\!\mp r4 g8-> g8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \mixolydian \tempo "Moderato" 4 = 82 \mark \default r4 g2--\mp g4-- | % 1
  r4 g2-- g4-- | % 2
  r4 a2-- a4-- | % 3
  r4 bes2-- bes4-- | % 4
  r4 g2-- g4-- | % 5
  r4 g2-- g4-- | % 6
  r4 f2-- f4-- | % 7
  r4 f2-- f4-- | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 f4-. r4 f4-. | % 15
  r4 f4-.\! r4 f4-. | % 16
  \break
  \mark \default g1--\mf | % 17
  g1-- | % 18
  a1-- \breathe | % 19
  bes1-- | % 20
  g1--\< | % 21
  g1-- | % 22
  f1-- \breathe | % 23
  f1--\! | % 24
  \break
  \mark \default g4--\f g2-- g4-- | % 25
  g4-- g2-- g4-- | % 26
  a4-- a2-- \breathe a4-- | % 27
  bes4-- bes2-- bes4-- | % 28
  g4--\> g2-- g4-- | % 29
  a4-- a2-- a4-- \breathe | % 30
  bes4--^\markup { \italic "rit." } bes2-- bes4-- | % 31
  g4--\!\mp g2-- g4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key d \minor \tempo "Alla marcia" 4 = 110 \mark \default r8 d8-.\mf r8 d8-. | % 1
  r8 d8-. r8 d8-. | % 2
  r8 d8-. r8 d8-. | % 3
  r8 e8-. r8 e8-. | % 4
  r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. | % 6
  r8 e8-. r8 e8-. | % 7
  r8 f8-. r8 f8-. | % 8
  \break
  \mark \default r8 f8-.\f r8 f8-. | % 9
  r8 f8-. r8 f8-. | % 10
  r8 e8-. r8 e8-. | % 11
  r8 f8-. r8 f8-. | % 12
  r8 d8-.\< r8 d8-. | % 13
  r8 d8-. r8 d8-. | % 14
  r8 d8-. r8 d8-. | % 15
  r8 cis8-.\! r8 cis8-. | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default r8 f8-. r8 f8-. | % 17
  r8 f8-. r8 f8-. | % 18
  r8 f8-. r8 f8-. | % 19
  r8 e8-. r8 e8-. | % 20
  r8 f8-.\< r8 f8-. | % 21
  r8 e8-. r8 e8-. | % 22
  r8 f8-. r8 f8-. | % 23
  r8 e8-.\! r8 e8-. | % 24
  \break
  \mark \default r8 a8-.\ff r8 a8-. | % 25
  r8 a8-. r8 a8-. | % 26
  r8 a8-. r8 a8-. | % 27
  r8 a8-. r8 a8-. | % 28
  r8 bes8-.\> r8 bes8-. | % 29
  r8 bes8-. r8 bes8-. | % 30
  r8 a8-.^\markup { \italic "rit." } r8 a8-. | % 31
  r8 a8-.\!\mp r8 a8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Vivace" 4 = 96 \mark \default a4--\mf a2-- a4-- | % 1
  g4-- g2-- g4-- | % 2
  f4-- f2-- f4-- | % 3
  f4-- f2-- \breathe f4-- | % 4
  c4-- c2-- c4-- | % 5
  b,4-- b,2-- b,4-- | % 6
  b,4-- b,2-- b,4-- | % 7
  c4-- c2-- \breathe c4-- | % 8
  \break
  \key c \major \mark \default r4 g4-.\mp r4 g4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 e4-. r4 e4-. | % 15
  r4 e4-.\! r4 e4-. | % 16
  \break
  \key a \minor \mark \default a,4--\mf a,2-- a,4-- | % 17
  a,4-- a,2-- a,4-- | % 18
  b,4-- b,2-- b,4-- | % 19
  b,4-- b,2-- \breathe b,4-- | % 20
  c4--\< c2-- c4-- | % 21
  c4-- c2-- c4-- | % 22
  c4-- c2-- c4-- | % 23
  e4--\! e2-- \breathe e4-- | % 24
  \break
  \mark \default a1--\f | % 25
  g1-- | % 26
  f1-- | % 27
  f1-- \breathe | % 28
  f1--\> | % 29
  f1-- | % 30
  e1--^\markup { \italic "rit." } | % 31
  e1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \dorian \tempo "Adagio" 4 = 68 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c2.--\mp | % 9
  d2.-- | % 10
  b,2.-- | % 11
  c2.-- \breathe | % 12
  c2.--\< | % 13
  d2.-- | % 14
  d2.-- | % 15
  b,2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 73 \mark \default c2.--\mf | % 17
  d2.-- | % 18
  b,2.-- | % 19
  c2.-- \breathe | % 20
  c2.--\< | % 21
  d2.-- | % 22
  d2.-- | % 23
  b,2.--\! \breathe | % 24
  \break
  \mark \default e2.--\f | % 25
  fis2.-- | % 26
  g2.-- | % 27
  e2.-- \breathe | % 28
  e2.--\> | % 29
  d2.-- | % 30
  d2.--^\markup { \italic "rit." } | % 31
  c2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Allegro" 4 = 80 \mark \default r4 a2--\mp a4-- | % 1
  r4 fis2-- fis4-- | % 2
  r4 fis2-- fis4-- | % 3
  r4 gis2-- gis4-- | % 4
  r4 fis2-- fis4-- | % 5
  r4 fis2-- fis4-- | % 6
  r4 fis2-- fis4-- | % 7
  r4 eis2-- eis4-- | % 8
  \break
  \mark \default r4 a4-. r4 a4-. | % 9
  r4 fis4-. r4 fis4-. | % 10
  r4 fis4-. r4 fis4-. | % 11
  r4 gis4-. r4 gis4-. | % 12
  r4 fis4-.\< r4 fis4-. | % 13
  r4 fis4-. r4 fis4-. | % 14
  r4 fis4-. r4 fis4-. | % 15
  r4 eis4-.\! r4 eis4-. | % 16
  \break
  \mark \default a1--\mf | % 17
  fis1-- | % 18
  fis1-- \breathe | % 19
  gis1-- | % 20
  fis1--\< | % 21
  fis1-- \breathe | % 22
  fis1-- | % 23
  eis1--\! | % 24
  \break
  \mark \default a4--\f a2-- a4-- \breathe | % 25
  fis4-- fis2-- fis4-- | % 26
  fis4-- fis2-- fis4-- | % 27
  gis4-- gis2-- gis4-- \breathe | % 28
  a4--\> a2-- a4-- | % 29
  b4-- b2-- b4-- | % 30
  gis4--^\markup { \italic "rit." } gis2-- gis4-- \breathe | % 31
  a4--\!\mp a2-- a4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \minor \tempo "Tempo di valse" 4 = 116 \mark \default r4 aes4-.\mp aes4-. | % 1
  r4 bes4-. bes4-. | % 2
  r4 g4-. g4-. | % 3
  r4 f4-. f4-. | % 4
  r4 ees4-. ees4-. | % 5
  r4 des4-. des4-. | % 6
  r4 c4-. c4-. | % 7
  r4 c4-. c4-. | % 8
  \break
  \key aes \major \mark \default r4 c4-.\mf c4-. | % 9
  r4 f4-. f4-. | % 10
  r4 f4-. f4-. | % 11
  r4 g4-. g4-. | % 12
  r4 g4-.\< g4-. | % 13
  r4 aes4-. aes4-. | % 14
  r4 aes4-. aes4-. | % 15
  r4 aes4-.\! aes4-. | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 125 \mark \default r4 aes,4-.\f aes,4-. | % 17
  r4 aes,4-. aes,4-. | % 18
  r4 bes,4-. bes,4-. | % 19
  r4 bes,4-. bes,4-. | % 20
  r4 c4-.\< c4-. | % 21
  r4 des4-. des4-. | % 22
  r4 des4-. des4-. | % 23
  r4 g,4-.\! g,4-. | % 24
  \break
  \mark \default f2.\mf | % 25
  f2. | % 26
  f2 f4 | % 27
  f4 f4 f4 | % 28
  f4\> f4 f4 | % 29
  f4 f4 f4 \breathe | % 30
  g2^\markup { \italic "rit." } g4 | % 31
  aes2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Driving rock" 4 = 118 \mark \default r4 d4->\mf r4 d4-> | % 1
  r4 d4-> r4 d4-> | % 2
  r4 ees4-> r4 ees4-> | % 3
  r4 ees4-> r4 ees8-> ees8-> | % 4
  r4 c4-> r4 c4-> | % 5
  r4 d4-> r4 d4-> | % 6
  r4 c4-> r4 c4-> | % 7
  r4 d4-> r4 d8-> d8-> | % 8
  \break
  \mark \default r4 g4->\mp r4 g4-> | % 9
  r4 f4-> r4 f4-> | % 10
  r4 ees4-> r4 ees4-> | % 11
  r4 ees4-> r4 ees8-> ees8-> | % 12
  r4 d4->\< r4 d4-> | % 13
  r4 d4-> r4 d4-> | % 14
  r4 ees4-> r4 ees4-> | % 15
  r4 c4->\! r4 c8-> c8-> | % 16
  \break
  \mark \default r4 d4->\f r4 d4-> | % 17
  r4 ees4-> r4 ees4-> | % 18
  r4 ees4-> r4 ees4-> | % 19
  r4 d4-> r4 d8-> d8-> | % 20
  r4 d4->\< r4 d4-> | % 21
  r4 ees4-> r4 ees4-> | % 22
  r4 ees4-> r4 ees4-> | % 23
  r4 c4->\! r4 c8-> c8-> | % 24
  \break
  \mark \default r4 d4->\ff r4 d4-> | % 25
  r4 d4-> r4 d4-> | % 26
  r4 ees4-> r4 ees4-> | % 27
  r4 ees4-> r4 ees8-> ees8-> | % 28
  r4 ees4->\> r4 ees4-> | % 29
  r4 ees4-> r4 ees4-> | % 30
  r4 f4->^\markup { \italic "rit." } r4 f4-> | % 31
  r4 d4->\!\mp r4 d8-> d8-> | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \minor \tempo "Adagio" 4 = 60 \mark \default r4 e2--\pp | % 1
  r4 e2-- | % 2
  r4 f2-- | % 3
  r4 f2-- | % 4
  r4 e2-- | % 5
  r4 e2-- | % 6
  r4 e2-- | % 7
  r4 e2-- | % 8
  \break
  \mark \default r4 a4-.\p a4-. | % 9
  r4 g4-. g4-. | % 10
  r4 gis4-. gis4-. | % 11
  r4 a4-. a4-. | % 12
  r4 a4-.\< a4-. | % 13
  r4 gis4-. gis4-. | % 14
  r4 a4-. a4-. | % 15
  r4 gis4-.\! gis4-. | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default r4 c4-.\mp r4 | % 17
  r4 b,4-. r4 | % 18
  r4 a,4-. r4 | % 19
  r4 a,4-. r4 | % 20
  r4 c4-.\< r4 | % 21
  r4 c4-. r4 | % 22
  r4 a,4-. r4 | % 23
  r4 gis,4-.\! r4 | % 24
  \break
  \mark \default r4 c2--\p | % 25
  r4 c2-- | % 26
  r4 d2-- | % 27
  r4 c2-- | % 28
  r4 d2--\> | % 29
  r4 d2-- | % 30
  r4 d2--^\markup { \italic "rit." } | % 31
  r4 c2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Moderato" 4 = 70 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default f2.--\mp | % 9
  e2.-- | % 10
  f2.-- | % 11
  a2.-- \breathe | % 12
  a2.--\< | % 13
  bes2.-- | % 14
  bes2.-- | % 15
  e2.--\! \breathe | % 16
  \break
  \mark \default f2.--\mf | % 17
  e2.-- | % 18
  f2.-- | % 19
  a2.-- \breathe | % 20
  a2.--\< | % 21
  bes2.-- | % 22
  bes2.-- | % 23
  e2.--\! \breathe | % 24
  \break
  \mark \default f2.--\f | % 25
  e2.-- | % 26
  d2.-- | % 27
  cis2.-- \breathe | % 28
  d2.--\> | % 29
  d2.-- | % 30
  cis2.--^\markup { \italic "rit." } | % 31
  f2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \dorian \tempo "Allegretto" 4 = 120 \mark \default aes4--\mf aes2-- aes4-- | % 1
  aes4-- aes2-- aes4-- | % 2
  g4-- g2-- g4-- | % 3
  g4-- g2-- g4-- | % 4
  g4-- g2-- \breathe g4-- | % 5
  aes4-- aes2-- aes4-- | % 6
  g4-- g2-- g4-- | % 7
  aes4-- aes2-- aes4-- | % 8
  \break
  \mark \default r4 aes4-.\mp r4 aes4-. | % 9
  r4 aes4-. r4 aes4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 ees4-.\< r4 ees4-. | % 13
  r4 d4-. r4 d4-. | % 14
  r4 d4-. r4 d4-. | % 15
  r4 ees4-.\! r4 ees4-. | % 16
  \break
  \tempo "Più mosso" 4 = 129 \mark \default bes4--\mf bes2-- bes4-- | % 17
  aes4-- aes2-- aes4-- | % 18
  bes4-- bes2-- bes4-- | % 19
  bes4-- bes2-- bes4-- | % 20
  aes4--\< aes2-- \breathe aes4-- | % 21
  aes4-- aes2-- aes4-- | % 22
  bes4-- bes2-- bes4-- | % 23
  c'4--\! c'2-- c'4-- | % 24
  \break
  \mark \default g1--\f | % 25
  aes1-- \breathe | % 26
  g1-- | % 27
  aes1-- | % 28
  f1--\> | % 29
  g1-- | % 30
  g1--^\markup { \italic "rit." } \breathe | % 31
  aes1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \minor \tempo "Allegro" 4 = 92 \mark \default r4 b2--\mp b4-- | % 1
  r4 c'2-- c'4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 b2-- b4-- | % 4
  r4 g2-- g4-- | % 5
  r4 g2-- g4-- | % 6
  r4 a2-- a4-- | % 7
  r4 fis2-- fis4-- | % 8
  \break
  \mark \default r4 b4-. r4 b4-. | % 9
  r4 c'4-. r4 c'4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 fis4-.\! r4 fis4-. | % 16
  \break
  \mark \default b1--\mf | % 17
  c'1-- | % 18
  c'1-- | % 19
  b1-- \breathe | % 20
  g1--\< | % 21
  g1-- | % 22
  a1-- | % 23
  fis1--\! \breathe | % 24
  \break
  \mark \default b,4--\f b,2-- b,4-- | % 25
  c4-- c2-- c4-- | % 26
  c4-- c2-- c4-- | % 27
  b,4-- b,2-- \breathe b,4-- | % 28
  b,4--\> b,2-- b,4-- | % 29
  c4-- c2-- c4-- | % 30
  b,4--^\markup { \italic "rit." } b,2-- b,4-- | % 31
  b,4--\!\mp b,2-- \breathe b,4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 124 \mark \default r4 g4-.\mf r4 g4-. | % 1
  f4.-- f8-. r2 | % 2
  r4 f4-. r4 f4-. | % 3
  f4.-- f8-. r2 | % 4
  r4 fis4-. r4 fis4-. | % 5
  g4.-- g8-. r2 | % 6
  r4 fis4-. r4 fis4-. | % 7
  g4.-- g8-. r2 | % 8
  \break
  \mark \default r4 bes,4-.\mp r4 bes,4-. | % 9
  bes,4.-- bes,8-. r2 | % 10
  r4 a,4-. r4 a,4-. | % 11
  a,4.-- a,8-. r2 | % 12
  r4 bes,4-.\< r4 bes,4-. | % 13
  bes,4.-- bes,8-. r2 | % 14
  r4 c4-. r4 c4-. | % 15
  c4.--\! c8-. r2 | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default r4 bes4-.\f r4 bes4-. | % 17
  bes4.-- bes8-. r2 | % 18
  r4 a4-. r4 a4-. | % 19
  a4.-- a8-. r2 | % 20
  r4 bes4-.\< r4 bes4-. | % 21
  bes4.-- bes8-. r2 | % 22
  r4 c'4-. r4 c'4-. | % 23
  a4.--\! a8-. r2 | % 24
  \break
  \mark \default r4 c4-.\mf r4 c4-. | % 25
  d4.-- d8-. r2 | % 26
  r4 d4-. r4 d4-. | % 27
  c4.-- c8-. r2 | % 28
  r4 bes,4-.\> r4 bes,4-. | % 29
  a,4.-- a,8-. r2 | % 30
  r4 c4-.^\markup { \italic "rit." } r4 c4-. | % 31
  bes,4.--\!\mp bes,8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \dorian \tempo "Waltz" 4 = 136 \mark \default r4 c4-.\mp c4-. | % 1
  r4 c4-. c4-. | % 2
  r4 a,4-. a,4-. | % 3
  r4 bes,4-. bes,4-. | % 4
  r4 ees4-. ees4-. | % 5
  r4 ees4-. ees4-. | % 6
  r4 d4-. d4-. | % 7
  r4 ees4-. ees4-. | % 8
  \break
  \mark \default r4 g4-.\mf g4-. | % 9
  r4 g4-. g4-. | % 10
  r4 a4-. a4-. | % 11
  r4 bes4-. bes4-. | % 12
  r4 c'4-.\< c'4-. | % 13
  r4 a4-. a4-. | % 14
  r4 a4-. a4-. | % 15
  r4 bes4-.\! bes4-. | % 16
  \break
  \mark \default r4 a4-.\f a4-. | % 17
  r4 a4-. a4-. | % 18
  r4 bes4-. bes4-. | % 19
  r4 c'4-. c'4-. | % 20
  r4 a4-.\< a4-. | % 21
  r4 a4-. a4-. | % 22
  r4 a4-. a4-. | % 23
  r4 bes4-.\! bes4-. | % 24
  \break
  \mark \default ees4\mf ees4 ees4 | % 25
  ees4 ees4 ees4 | % 26
  f4 f4 f4 | % 27
  f4 f4 f4 | % 28
  f4\> f4 f4 | % 29
  f4 f4 f4 | % 30
  d2^\markup { \italic "rit." } \breathe d4 | % 31
  ees2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \mixolydian \tempo "Andante" 4 = 70 \mark \default R1*4/4 | % 1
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
  r4 aes4-. r4 aes4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 f4-. r4 f4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 aes4-.\! r4 aes4-. | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default g1--\mf | % 17
  aes1-- | % 18
  aes1-- \breathe | % 19
  g1-- | % 20
  g1--\< | % 21
  f1-- \breathe | % 22
  aes1-- | % 23
  aes1--\! | % 24
  \break
  \mark \default ees4--\f ees2-- ees4-- \breathe | % 25
  ees4-- ees2-- ees4-- | % 26
  f4-- f2-- f4-- | % 27
  ees4-- ees2-- ees4-- \breathe | % 28
  ees4--\> ees2-- ees4-- | % 29
  des4-- des2-- des4-- | % 30
  des4--^\markup { \italic "rit." } des2-- des4-- \breathe | % 31
  bes,4--\!\mp bes,2-- bes,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Allegretto" 4 = 94 \mark \default r4 ees2--\mp ees4-- | % 1
  r4 c2-- c4-- | % 2
  r4 c2-- c4-- | % 3
  r4 b,2-- b,4-- | % 4
  r4 ees2-- ees4-- | % 5
  r4 c2-- c4-- | % 6
  r4 c2-- c4-- | % 7
  r4 b,2-- b,4-- | % 8
  \break
  \mark \default r4 ees4-. r4 ees4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 c4-. r4 c4-. | % 11
  r4 b,4-. r4 b,4-. | % 12
  r4 ees4-.\< r4 ees4-. | % 13
  r4 c4-. r4 c4-. | % 14
  r4 c4-. r4 c4-. | % 15
  r4 b,4-.\! r4 b,4-. | % 16
  \break
  \mark \default ees1--\mf | % 17
  c1-- | % 18
  c1-- | % 19
  b,1-- \breathe | % 20
  ees1--\< | % 21
  c1-- | % 22
  c1-- | % 23
  b,1--\! \breathe | % 24
  \break
  \mark \default g4--\f g2-- g4-- | % 25
  aes4-- aes2-- aes4-- | % 26
  aes4-- aes2-- aes4-- | % 27
  g4-- g2-- \breathe g4-- | % 28
  ees4--\> ees2-- ees4-- | % 29
  f4-- f2-- f4-- | % 30
  d4--^\markup { \italic "rit." } d2-- d4-- | % 31
  ees4--\!\mp ees2-- \breathe ees4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Andante" 4 = 60 \mark \default r4 f2--\p f4-- | % 1
  r4 f2-- f4-- | % 2
  r4 f2-- f4-- | % 3
  r4 f2-- f4-- | % 4
  r4 ees2-- ees4-- | % 5
  r4 des2-- des4-- | % 6
  r4 c2-- c4-- | % 7
  r4 des2-- des4-- | % 8
  \break
  \key des \major \mark \default r4 f4-.\mp r4 f4-. | % 9
  r4 f4-. r4 f4-. | % 10
  r4 ges4-. r4 ges4-. | % 11
  r4 ges4-. r4 ges4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 ges4-. r4 ges4-. | % 14
  r4 f4-. r4 f4-. | % 15
  r4 f4-.\! r4 f4-. | % 16
  \break
  \key bes \minor \tempo "Più mosso" 4 = 64 \mark \default ges1--\f | % 17
  ges1-- | % 18
  f1-- \breathe | % 19
  ees1-- | % 20
  ges1--\< | % 21
  f1-- \breathe | % 22
  ees1-- | % 23
  c1--\! | % 24
  \break
  \mark \default ees1\mf \breathe | % 25
  f2 f2 | % 26
  ges1 | % 27
  ees2 \breathe ees2 | % 28
  des2\> des4 des4 | % 29
  c2 c4 c4 \breathe | % 30
  ees2.^\markup { \italic "rit." } ees4 | % 31
  des1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Allegro moderato" 4 = 100 \mark \default f4--\mf f2-- f4-- | % 1
  f4-- f2-- f4-- | % 2
  f4-- f2-- f4-- | % 3
  g4-- g2-- g4-- \breathe | % 4
  f4-- f2-- f4-- | % 5
  f4-- f2-- f4-- | % 6
  e4-- e2-- e4-- | % 7
  f4-- f2-- f4-- | % 8
  \break
  \key aes \major \mark \default r4 ees4-.\mp r4 ees4-. | % 9
  r4 ees4-. r4 ees4-. | % 10
  r4 f4-. r4 f4-. | % 11
  r4 f4-. r4 f4-. | % 12
  r4 aes4-.\< r4 aes4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 aes4-.\! r4 aes4-. | % 16
  \break
  \key f \minor \mark \default f4--\mf f2-- f4-- | % 17
  g4-- g2-- g4-- | % 18
  g4-- g2-- g4-- | % 19
  f4-- f2-- \breathe f4-- | % 20
  f4--\< f2-- f4-- | % 21
  e4-- e2-- e4-- | % 22
  f4-- f2-- f4-- | % 23
  e4--\! e2-- \breathe e4-- | % 24
  \break
  \mark \default f1--\f | % 25
  f1-- | % 26
  f1-- | % 27
  g1-- \breathe | % 28
  f1--\> | % 29
  ees1-- | % 30
  e1--^\markup { \italic "rit." } | % 31
  f1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key cis \minor \tempo "Allegretto" 4. = 48 \mark \default r8 e8-.\mf e8-. r8 e8-. e8-. r2. | % 1
  r8 e8-. e8-. r8 e8-. e8-. r2. | % 2
  r8 e8-. e8-. r8 e8-. e8-. r2. | % 3
  r8 dis8-. dis8-. r8 dis8-. dis8-. r2. | % 4
  r8 fis8-. fis8-. r8 fis8-. fis8-. r2. | % 5
  r8 e8-. e8-. r8 e8-. e8-. r2. | % 6
  r8 dis8-. dis8-. r8 dis8-. dis8-. r2. | % 7
  r8 e8-. e8-. r8 e8-. e8-. r2. | % 8
  \break
  \mark \default gis4.\mp gis4. gis4. gis4. | % 9
  fis4. fis4. fis4. fis4. \breathe | % 10
  fis4. fis4. fis4. fis4. | % 11
  e4. e4. e4. e4. \breathe | % 12
  e4.\< e4. e4. e4. | % 13
  fis4. fis4. fis4. fis4. \breathe | % 14
  fis2. fis4. fis4. | % 15
  dis1.\! | % 16
  \break
  \tempo "Più mosso" 4. = 51 \mark \default r8 gis8-.\f gis8-. r8 gis8-. gis8-. r2. | % 17
  r8 gis8-. gis8-. r8 gis8-. gis8-. r2. | % 18
  r8 fis8-. fis8-. r8 fis8-. fis8-. r2. | % 19
  r8 e8-. e8-. r8 e8-. e8-. r2. | % 20
  r8 e8-.\< e8-. r8 e8-. e8-. r2. | % 21
  r8 fis8-. fis8-. r8 fis8-. fis8-. r2. | % 22
  r8 e8-. e8-. r8 e8-. e8-. r2. | % 23
  r8 dis8-.\! dis8-. r8 dis8-. dis8-. r2. | % 24
  \break
  \mark \default r8 fis8-.\mf fis8-. r8 fis8-. fis8-. r2. | % 25
  r8 e8-. e8-. r8 e8-. e8-. r2. | % 26
  r8 fis8-. fis8-. r8 fis8-. fis8-. r2. | % 27
  r8 fis8-. fis8-. r8 fis8-. fis8-. r2. | % 28
  r8 e8-.\> e8-. r8 e8-. e8-. r2. | % 29
  r8 dis8-. dis8-. r8 dis8-. dis8-. r2. | % 30
  r8 fis8-.^\markup { \italic "rit." } fis8-. r8 fis8-. fis8-. r2. | % 31
  r8 e8-.\!\mp e8-. r8 e8-. e8-. r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \dorian \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 g4-.\mp r4 g4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 fis4-. r4 fis4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \mark \default g1--\mf | % 17
  a1-- \breathe | % 18
  fis1-- | % 19
  g1-- | % 20
  g1--\< \breathe | % 21
  a1-- | % 22
  a1-- | % 23
  a1--\! \breathe | % 24
  \break
  \mark \default g4--\f g2-- g4-- | % 25
  a4-- a2-- a4-- | % 26
  a4-- a2-- \breathe a4-- | % 27
  g4-- g2-- g4-- | % 28
  g4--\> g2-- g4-- \breathe | % 29
  fis4-- fis2-- fis4-- | % 30
  fis4--^\markup { \italic "rit." } fis2-- fis4-- | % 31
  e4--\!\mp e2-- \breathe e4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \mixolydian \tempo "Moderato waltz" 4 = 112 \mark \default r4 gis4-.\mp gis4-. | % 1
  r4 gis4-. gis4-. | % 2
  r4 a4-. a4-. | % 3
  r4 a4-. a4-. | % 4
  r4 a4-. a4-. | % 5
  r4 b4-. b4-. | % 6
  r4 b4-. b4-. | % 7
  r4 gis4-. gis4-. | % 8
  \break
  \mark \default r4 gis4-.\mf gis4-. | % 9
  r4 fis4-. fis4-. | % 10
  r4 fis4-. fis4-. | % 11
  r4 gis4-. gis4-. | % 12
  r4 fis4-.\< fis4-. | % 13
  r4 gis4-. gis4-. | % 14
  r4 a4-. a4-. | % 15
  r4 fis4-.\! fis4-. | % 16
  \break
  \tempo "Più mosso" 4 = 120 \mark \default r4 gis4-.\f gis4-. | % 17
  r4 gis4-. gis4-. | % 18
  r4 a4-. a4-. | % 19
  r4 a4-. a4-. | % 20
  r4 a4-.\< a4-. | % 21
  r4 a4-. a4-. | % 22
  r4 a4-. a4-. | % 23
  r4 fis4-.\! fis4-. | % 24
  \break
  \mark \default gis2.\mf | % 25
  fis2 fis4 | % 26
  fis2 fis4 | % 27
  a4 a2 | % 28
  a4\> a2 | % 29
  a4 a2 \breathe | % 30
  fis2^\markup { \italic "rit." } fis4 | % 31
  gis2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Allegretto" 4 = 86 \mark \default r4 ees2--\mp ees4-- | % 1
  r4 ees2-- ees4-- | % 2
  r4 f2-- f4-- | % 3
  r4 d2-- d4-- | % 4
  r4 ees2-- ees4-- | % 5
  r4 ees2-- ees4-- | % 6
  r4 f2-- f4-- | % 7
  r4 f2-- f4-- | % 8
  \break
  \mark \default r4 ees4-. r4 ees4-. | % 9
  r4 ees4-. r4 ees4-. | % 10
  r4 f4-. r4 f4-. | % 11
  r4 d4-. r4 d4-. | % 12
  r4 ees4-.\< r4 ees4-. | % 13
  r4 ees4-. r4 ees4-. | % 14
  r4 f4-. r4 f4-. | % 15
  r4 f4-.\! r4 f4-. | % 16
  \break
  \mark \default ees1--\mf | % 17
  ees1-- | % 18
  f1-- \breathe | % 19
  d1-- | % 20
  ees1--\< | % 21
  ees1-- | % 22
  f1-- \breathe | % 23
  f1--\! | % 24
  \break
  \mark \default ges4--\f ges2-- ges4-- | % 25
  aes4-- aes2-- aes4-- | % 26
  aes4-- aes2-- \breathe aes4-- | % 27
  bes4-- bes2-- bes4-- | % 28
  bes4--\> bes2-- bes4-- | % 29
  ces'4-- ces'2-- ces'4-- \breathe | % 30
  bes4--^\markup { \italic "rit." } bes2-- bes4-- | % 31
  bes4--\!\mp bes2-- bes4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \minor \tempo "Maestoso" 2 = 48 \mark \default fis8\f fis4 fis4 fis4. | % 1
  fis4 fis4 fis2 | % 2
  g8 g4 g4 g4. | % 3
  e4 e4 e2 \breathe | % 4
  d8 d4 d4 d4. | % 5
  d4 d4 d4 d4 | % 6
  cis8 cis4 cis4 cis4. | % 7
  d1 \breathe | % 8
  \break
  \mark \default g4--\mp g2-- g4-- | % 9
  fis4-- fis2-- fis4-- | % 10
  e4-- e2-- e4-- | % 11
  d4-- d2-- \breathe d4-- | % 12
  d4--\< d2-- d4-- | % 13
  cis4-- cis2-- cis4-- | % 14
  b,4-- b,2-- b,4-- | % 15
  cis4--\! cis2-- \breathe cis4-- | % 16
  \break
  \tempo "Più mosso" 2 = 51 \mark \default fis1--\f | % 17
  fis1-- | % 18
  fis1-- | % 19
  g1-- \breathe | % 20
  e1--\< | % 21
  e1-- | % 22
  d1-- | % 23
  cis1--\! | % 24
  \break
  \mark \default r4 fis4-.\ff r4 fis4-. | % 25
  r4 fis4-. r4 fis4-. | % 26
  r4 g4-. r4 g4-. | % 27
  r4 e4-. r4 e4-. | % 28
  r4 d4-.\> r4 d4-. | % 29
  r4 cis4-. r4 cis4-. | % 30
  r4 e4-.^\markup { \italic "rit." } r4 e4-. | % 31
  r4 d4-.\!\mp r4 d4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \mixolydian \tempo "Adagio" 4 = 64 \mark \default r4 cis2--\p cis4-- | % 1
  r4 d2-- d4-- | % 2
  r4 d2-- d4-- | % 3
  r4 cis2-- cis4-- | % 4
  r4 d2-- d4-- | % 5
  r4 d2-- d4-- | % 6
  r4 b,2-- b,4-- | % 7
  r4 cis2-- cis4-- | % 8
  \break
  \mark \default r4 e4-.\mp r4 e4-. | % 9
  r4 d4-. r4 d4-. | % 10
  r4 d4-. r4 d4-. | % 11
  r4 cis4-. r4 cis4-. | % 12
  r4 cis4-.\< r4 cis4-. | % 13
  r4 b,4-. r4 b,4-. | % 14
  r4 a,4-. r4 a,4-. | % 15
  r4 g,4-.\! r4 g,4-. | % 16
  \break
  \mark \default e1--\f | % 17
  e1-- | % 18
  fis1-- \breathe | % 19
  fis1-- | % 20
  a1--\< | % 21
  g1-- \breathe | % 22
  a1-- | % 23
  g1--\! | % 24
  \break
  \mark \default a2\mf \breathe a2 | % 25
  a1 | % 26
  g2 g2 \breathe | % 27
  fis1 | % 28
  fis4\> fis4 fis2 | % 29
  fis4 fis4 fis2 \breathe | % 30
  g2.^\markup { \italic "rit." } g4 | % 31
  a1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key g \minor \tempo "Moderato" 4 = 74 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default d1~--\mp d4 | % 9
  f1~-- f4 | % 10
  g1~-- g4 \breathe | % 11
  fis1~-- fis4 | % 12
  g1~--\< g4 | % 13
  g1~-- g4 \breathe | % 14
  g1~-- g4 | % 15
  a1~--\! a4 | % 16
  \break
  \tempo "Più mosso" 4 = 79 \mark \default d1~--\mf d4 \breathe | % 17
  f1~-- f4 | % 18
  g1~-- g4 | % 19
  fis1~-- fis4 \breathe | % 20
  g1~--\< g4 | % 21
  g1~-- g4 | % 22
  g1~-- g4 \breathe | % 23
  a1~--\! a4 | % 24
  \break
  \mark \default g1~--\f g4 | % 25
  a1~-- a4 \breathe | % 26
  bes1~-- bes4 | % 27
  a1~-- a4 | % 28
  bes1~--\> bes4 \breathe | % 29
  g1~-- g4 | % 30
  fis1~--^\markup { \italic "rit." } fis4 | % 31
  bes1~--\!\mp bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Moderato" 4 = 80 \mark \default r4 cis2--\mp cis4-- | % 1
  r4 d2-- d4-- | % 2
  r4 e2-- e4-- | % 3
  r4 eis2-- eis4-- | % 4
  r4 fis2-- fis4-- | % 5
  r4 fis2-- fis4-- | % 6
  r4 gis2-- gis4-- | % 7
  r4 gis2-- gis4-- | % 8
  \break
  \mark \default r4 cis4-. r4 cis4-. | % 9
  r4 d4-. r4 d4-. | % 10
  r4 e4-. r4 e4-. | % 11
  r4 eis4-. r4 eis4-. | % 12
  r4 fis4-.\< r4 fis4-. | % 13
  r4 fis4-. r4 fis4-. | % 14
  r4 gis4-. r4 gis4-. | % 15
  r4 gis4-.\! r4 gis4-. | % 16
  \break
  \mark \default cis1--\mf | % 17
  d1-- | % 18
  e1-- \breathe | % 19
  eis1-- | % 20
  fis1--\< | % 21
  fis1-- \breathe | % 22
  gis1-- | % 23
  gis1--\! | % 24
  \break
  \mark \default cis4--\f cis2-- cis4-- \breathe | % 25
  d4-- d2-- d4-- | % 26
  e4-- e2-- e4-- | % 27
  eis4-- eis2-- eis4-- \breathe | % 28
  fis4--\> fis2-- fis4-- | % 29
  fis4-- fis2-- fis4-- | % 30
  eis4--^\markup { \italic "rit." } eis2-- eis4-- \breathe | % 31
  a4--\!\mp a2-- a4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key b \dorian \tempo "Adagio" 4 = 48 \mark \default r4 d2--\pp | % 1
  r4 d2-- | % 2
  r4 d2-- | % 3
  r4 cis2-- | % 4
  r4 d2-- | % 5
  r4 d2-- | % 6
  r4 cis2-- | % 7
  r4 d2-- | % 8
  \break
  \mark \default r4 fis4-.\p fis4-. | % 9
  r4 fis4-. fis4-. | % 10
  r4 fis4-. fis4-. | % 11
  r4 fis4-. fis4-. | % 12
  r4 fis4-.\< fis4-. | % 13
  r4 gis4-. gis4-. | % 14
  r4 fis4-. fis4-. | % 15
  r4 fis4-.\! fis4-. | % 16
  \break
  \tempo "Più mosso" 4 = 51 \mark \default r4 d4-.\mp r4 | % 17
  r4 e4-. r4 | % 18
  r4 e4-. r4 | % 19
  r4 fis4-. r4 | % 20
  r4 fis4-.\< r4 | % 21
  r4 gis4-. r4 | % 22
  r4 gis4-. r4 | % 23
  r4 a4-.\! r4 | % 24
  \break
  \mark \default r4 d2--\p | % 25
  r4 d2-- | % 26
  r4 d2-- | % 27
  r4 d2-- | % 28
  r4 b,2--\> | % 29
  r4 cis2-- | % 30
  r4 cis2--^\markup { \italic "rit." } | % 31
  r4 d2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \minor \tempo "Tempo di valse" 4 = 126 \mark \default r4 f4-.\mp f4-. | % 1
  r4 f4-. f4-. | % 2
  r4 f4-. f4-. | % 3
  r4 e4-. e4-. | % 4
  r4 f4-. f4-. | % 5
  r4 f4-. f4-. | % 6
  r4 g4-. g4-. | % 7
  r4 aes4-. aes4-. | % 8
  \break
  \key aes \major \mark \default r4 c4-.\mf c4-. | % 9
  r4 c4-. c4-. | % 10
  r4 des4-. des4-. | % 11
  r4 ees4-. ees4-. | % 12
  r4 ees4-.\< ees4-. | % 13
  r4 ees4-. ees4-. | % 14
  r4 c4-. c4-. | % 15
  r4 c4-.\! c4-. | % 16
  \break
  \key f \minor \mark \default r4 e4-.\f e4-. | % 17
  r4 f4-. f4-. | % 18
  r4 f4-. f4-. | % 19
  r4 f4-. f4-. | % 20
  r4 g4-.\< g4-. | % 21
  r4 aes4-. aes4-. | % 22
  r4 f4-. f4-. | % 23
  r4 e4-.\! e4-. | % 24
  \break
  \mark \default c2\mf c4 | % 25
  des4 des4 des4 | % 26
  des4 des2 | % 27
  bes,2 bes,4 | % 28
  aes,2\> aes,4 | % 29
  g,2 \breathe g,4 | % 30
  bes,2^\markup { \italic "rit." } bes,4 | % 31
  aes,2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Allegretto" 4 = 102 \mark \default r4 e4-.\mf r4 e4-. | % 1
  r4 fis4-. r4 fis4-. | % 2
  r4 gis4-. r4 gis4-. | % 3
  r4 fis4-. r4 fis4-. | % 4
  r4 e4-. r4 e4-. | % 5
  r4 fis4-. r4 fis4-. | % 6
  r4 dis4-. r4 dis4-. | % 7
  r4 e4-. r4 e4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 102 \mark \default r4 cis4-.\mp cis4-. | % 9
  r4 cis4-. cis4-. | % 10
  r4 cis4-. cis4-. | % 11
  r4 cis4-. cis4-. | % 12
  r4 bis,4-.\< bis,4-. | % 13
  r4 bis,4-. bis,4-. | % 14
  r4 cis4-. cis4-. | % 15
  r4 bis,4-.\! bis,4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 110 \mark \default e1--\mf | % 17
  dis1-- | % 18
  fis1-- | % 19
  gis1-- \breathe | % 20
  a1--\< | % 21
  fis1-- | % 22
  e1-- | % 23
  dis1--\! | % 24
  \break
  \mark \default r4 cis2--\f cis4-- | % 25
  r4 cis2-- cis4-- | % 26
  r4 e2-- e4-- | % 27
  r4 e2-- e4-- | % 28
  r4 fis2--\> fis4-- | % 29
  r4 dis2-- dis4-- | % 30
  r4 fis2--^\markup { \italic "rit." } fis4-- | % 31
  r4 e2--\!\mp e4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \mixolydian \tempo "Andante" 4 = 74 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default aes,2.--\mp | % 9
  aes,2.-- | % 10
  bes,2.-- | % 11
  c2.-- \breathe | % 12
  c2.--\< | % 13
  bes,2.-- | % 14
  des2.-- | % 15
  des2.--\! \breathe | % 16
  \break
  \mark \default aes,2.--\mf | % 17
  aes,2.-- | % 18
  bes,2.-- | % 19
  c2.-- \breathe | % 20
  c2.--\< | % 21
  bes,2.-- | % 22
  des2.-- | % 23
  des2.--\! \breathe | % 24
  \break
  \mark \default c2.--\f | % 25
  des2.-- | % 26
  bes,2.-- | % 27
  c2.-- \breathe | % 28
  c2.--\> | % 29
  bes,2.-- | % 30
  bes,2.--^\markup { \italic "rit." } | % 31
  c2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key d \phrygian \tempo "Moderato" 4 = 62 \mark \default r4 f2--\p f2-- | % 1
  r4 f2-- f2-- | % 2
  r4 f2-- f2-- | % 3
  r4 f2-- f2-- | % 4
  r4 e2-- e2-- | % 5
  r4 f2-- f2-- | % 6
  r4 f2-- f2-- | % 7
  r4 f2-- f2-- | % 8
  \break
  \mark \default r4 f4-.\mp r4 f4-. r4 | % 9
  r4 f4-. r4 f4-. r4 | % 10
  r4 f4-. r4 f4-. r4 | % 11
  r4 f4-. r4 f4-. r4 | % 12
  r4 e4-.\< r4 e4-. r4 | % 13
  r4 f4-. r4 f4-. r4 | % 14
  r4 f4-. r4 f4-. r4 | % 15
  r4 f4-.\! r4 f4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default a1~--\f a4 | % 17
  a1~-- a4 \breathe | % 18
  a1~-- a4 | % 19
  a1~-- a4 \breathe | % 20
  g1~--\< g4 | % 21
  a1~-- a4 \breathe | % 22
  g1~-- g4 | % 23
  f1~--\! f4 \breathe | % 24
  \break
  \mark \default f2.\mf f2 | % 25
  f2 f2. \breathe | % 26
  f2 f2. | % 27
  f2 f2. \breathe | % 28
  f2.\> f2 | % 29
  e2. e2 \breathe | % 30
  f1^\markup { \italic "rit." } f4 | % 31
  f1\!\mp f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key gis \minor \tempo "Moderato" 4 = 86 \mark \default r4 b,2--\mp b,4-- | % 1
  r4 cis2-- cis4-- | % 2
  r4 cis2-- cis4-- | % 3
  r4 dis2-- dis4-- | % 4
  r4 dis2-- dis4-- | % 5
  r4 e2-- e4-- | % 6
  r4 fis2-- fis4-- | % 7
  r4 fisis2-- fisis4-- | % 8
  \break
  \mark \default r4 b,4-. r4 b,4-. | % 9
  r4 cis4-. r4 cis4-. | % 10
  r4 cis4-. r4 cis4-. | % 11
  r4 dis4-. r4 dis4-. | % 12
  r4 dis4-.\< r4 dis4-. | % 13
  r4 e4-. r4 e4-. | % 14
  r4 fis4-. r4 fis4-. | % 15
  r4 fisis4-.\! r4 fisis4-. | % 16
  \break
  \mark \default b,1--\mf | % 17
  cis1-- | % 18
  cis1-- \breathe | % 19
  dis1-- | % 20
  dis1--\< | % 21
  e1-- | % 22
  fis1-- \breathe | % 23
  fisis1--\! | % 24
  \break
  \mark \default b,4--\f b,2-- b,4-- | % 25
  cis4-- cis2-- cis4-- | % 26
  cis4-- cis2-- \breathe cis4-- | % 27
  dis4-- dis2-- dis4-- | % 28
  dis4--\> dis2-- dis4-- | % 29
  e4-- e2-- e4-- \breathe | % 30
  dis4--^\markup { \italic "rit." } dis2-- dis4-- | % 31
  dis4--\!\mp dis2-- dis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \dorian \tempo "Rock" 4 = 116 \mark \default r4 ees4->\mf r4 ees4-> | % 1
  r4 f4-> r4 f4-> | % 2
  r4 f4-> r4 f4-> | % 3
  r4 ees4-> r4 ees8-> ees8-> | % 4
  r4 ees4-> r4 ees4-> | % 5
  r4 d4-> r4 d4-> | % 6
  r4 d4-> r4 d4-> | % 7
  r4 ees4-> r4 ees8-> ees8-> | % 8
  \break
  \mark \default r4 ees4->\mp r4 ees4-> | % 9
  r4 f4-> r4 f4-> | % 10
  r4 f4-> r4 f4-> | % 11
  r4 ees4-> r4 ees8-> ees8-> | % 12
  r4 d4->\< r4 d4-> | % 13
  r4 d4-> r4 d4-> | % 14
  r4 ees4-> r4 ees4-> | % 15
  r4 d4->\! r4 d8-> d8-> | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default r4 f4->\f r4 f4-> | % 17
  r4 g4-> r4 g4-> | % 18
  r4 g4-> r4 g4-> | % 19
  r4 g4-> r4 g8-> g8-> | % 20
  r4 g4->\< r4 g4-> | % 21
  r4 a4-> r4 a4-> | % 22
  r4 a4-> r4 a4-> | % 23
  r4 bes4->\! r4 bes8-> bes8-> | % 24
  \break
  \mark \default r4 ees4->\ff r4 ees4-> | % 25
  r4 d4-> r4 d4-> | % 26
  r4 d4-> r4 d4-> | % 27
  r4 c4-> r4 c8-> c8-> | % 28
  r4 c4->\> r4 c4-> | % 29
  r4 d4-> r4 d4-> | % 30
  r4 d4->^\markup { \italic "rit." } r4 d4-> | % 31
  r4 ees4->\!\mp r4 ees8-> ees8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one. Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key e \phrygian \tempo "Andante" 4. = 38 \mark \default r4 b,2--\pp b,2-- b,4-- | % 1
  r4 c2-- c2-- c4-- | % 2
  r4 b,2-- b,2-- b,4-- | % 3
  r4 c2-- c2-- c4-- | % 4
  r4 b,2-- b,2-- b,4-- | % 5
  r4 c2-- c2-- c4-- | % 6
  r4 b,2-- b,2-- b,4-- | % 7
  r4 b,2-- b,2-- b,4-- | % 8
  \break
  \mark \default r4 b2--\p b2-- b4-- | % 9
  r4 b2-- b2-- b4-- | % 10
  r4 c'2-- c'2-- c'4-- | % 11
  r4 b2-- b2-- b4-- | % 12
  r4 b2--\< b2-- b4-- | % 13
  r4 a2-- a2-- a4-- | % 14
  r4 g2-- g2-- g4-- | % 15
  r4 g2--\! g2-- g4-- | % 16
  \break
  \mark \default r4 a4-.\mp r4 a4-. r4 a4-. | % 17
  r4 g4-. r4 g4-. r4 g4-. | % 18
  r4 g4-. r4 g4-. r4 g4-. | % 19
  r4 c'4-. r4 c'4-. r4 c'4-. | % 20
  r4 c'4-.\< r4 c'4-. r4 c'4-. | % 21
  r4 b4-. r4 b4-. r4 b4-. | % 22
  r4 a4-. r4 a4-. r4 a4-. | % 23
  r4 g4-.\! r4 g4-. r4 g4-. | % 24
  \break
  \mark \default r4 b2--\p b2-- b4-- | % 25
  r4 c'2-- c'2-- c'4-- | % 26
  r4 g2-- g2-- g4-- | % 27
  r4 g2-- g2-- g4-- | % 28
  r4 g2--\> g2-- g4-- | % 29
  r4 fis2-- fis2-- fis4-- | % 30
  r4 g2--^\markup { \italic "rit." } g2-- g4-- | % 31
  r4 g2--\!\mp g2-- g4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Adagio" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 des4-.\mp r4 des4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 des4-. r4 des4-. | % 11
  r4 f4-. r4 f4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 ges4-. r4 ges4-. | % 14
  r4 ges4-. r4 ges4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default des1--\mf | % 17
  c1-- | % 18
  des1-- \breathe | % 19
  f1-- | % 20
  f1--\< | % 21
  ges1-- \breathe | % 22
  ges1-- | % 23
  a1--\! | % 24
  \break
  \mark \default des4--\f des2-- \breathe des4-- | % 25
  c4-- c2-- c4-- | % 26
  des4-- des2-- des4-- | % 27
  f4-- f2-- \breathe f4-- | % 28
  f4--\> f2-- f4-- | % 29
  ges4-- ges2-- ges4-- | % 30
  f4--^\markup { \italic "rit." } f2-- \breathe f4-- | % 31
  f4--\!\mp f2-- f4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \dorian \tempo "Allegro" 4 = 94 \mark \default r4 bes2--\mp bes4-- | % 1
  r4 bes2-- bes4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 g2-- g4-- | % 4
  r4 f2-- f4-- | % 5
  r4 g2-- g4-- | % 6
  r4 aes2-- aes4-- | % 7
  r4 g2-- g4-- | % 8
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \mark \default bes1--\mf | % 17
  bes1-- | % 18
  c'1-- | % 19
  g1-- \breathe | % 20
  f1--\< | % 21
  g1-- | % 22
  aes1-- | % 23
  g1--\! \breathe | % 24
  \break
  \mark \default bes4--\f bes2-- bes4-- | % 25
  bes4-- bes2-- bes4-- | % 26
  aes4-- aes2-- aes4-- | % 27
  g4-- g2-- \breathe g4-- | % 28
  f4--\> f2-- f4-- | % 29
  ees4-- ees2-- ees4-- | % 30
  ees4--^\markup { \italic "rit." } ees2-- ees4-- | % 31
  des4--\!\mp des2-- \breathe des4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key d \mixolydian \tempo "Allegretto" 4. = 64 \mark \default r8 fis8-.\mf fis8-. r8 fis8-. fis8-. | % 1
  r8 g8-. g8-. r8 g8-. g8-. | % 2
  r8 g8-. g8-. r8 g8-. g8-. | % 3
  r8 e8-. e8-. r8 e8-. e8-. | % 4
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 5
  r8 g8-. g8-. r8 g8-. g8-. | % 6
  r8 e8-. e8-. r8 e8-. e8-. | % 7
  r8 fis8-. fis8-. r8 fis8-. fis8-. \breathe | % 8
  \break
  \mark \default e4.\mp e4. | % 9
  fis2. | % 10
  g4. g4. | % 11
  e2. | % 12
  fis4.\< fis4. \breathe | % 13
  g4. g4. | % 14
  g4. g4. | % 15
  e2.\! | % 16
  \break
  \tempo "Più mosso" 4. = 69 \mark \default r8 a8-.\f a8-. r8 a8-. a8-. | % 17
  r8 g8-. g8-. r8 g8-. g8-. | % 18
  r8 g8-. g8-. r8 g8-. g8-. | % 19
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 20
  r8 a8-.\< a8-. r8 a8-. a8-. | % 21
  r8 g8-. g8-. r8 g8-. g8-. | % 22
  r8 g8-. g8-. r8 g8-. g8-. | % 23
  r8 e8-.\! e8-. r8 e8-. e8-. | % 24
  \break
  \mark \default r8 fis8-.\mf fis8-. r8 fis8-. fis8-. | % 25
  r8 e8-. e8-. r8 e8-. e8-. | % 26
  r8 e8-. e8-. r8 e8-. e8-. | % 27
  r8 d8-. d8-. r8 d8-. d8-. | % 28
  r8 d8-.\> d8-. r8 d8-. d8-. | % 29
  r8 e8-. e8-. r8 e8-. e8-. | % 30
  r8 e8-.^\markup { \italic "rit." } e8-. r8 e8-. e8-. | % 31
  r8 fis8-.\!\mp fis8-. r8 fis8-. fis8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Andante" 4 = 64 \mark \default r4 c2--\p c4-- | % 1
  r4 c2-- c4-- | % 2
  r4 c2-- c4-- | % 3
  r4 c2-- c4-- | % 4
  r4 c2-- c4-- | % 5
  r4 des2-- des4-- | % 6
  r4 c2-- c4-- | % 7
  r4 c2-- c4-- | % 8
  \break
  \key aes \major \mark \default r4 c4-.\mp r4 c4-. | % 9
  r4 des4-. r4 des4-. | % 10
  r4 ees4-. r4 ees4-. | % 11
  r4 ees4-. r4 ees4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 ees4-. r4 ees4-. | % 14
  r4 des4-. r4 des4-. | % 15
  r4 c4-.\! r4 c4-. | % 16
  \break
  \key f \minor \mark \default f1--\f | % 17
  e1-- | % 18
  f1-- \breathe | % 19
  g1-- | % 20
  aes1--\< | % 21
  bes1-- \breathe | % 22
  bes1-- | % 23
  g1--\! | % 24
  \break
  \mark \default aes2.\mf \breathe aes4 | % 25
  bes4 bes4 bes2 | % 26
  bes2 bes2 | % 27
  aes4 aes4 aes2 \breathe | % 28
  aes2\> aes2 | % 29
  g2 g2 | % 30
  bes2.^\markup { \italic "rit." } \breathe bes4 | % 31
  aes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \dorian \tempo "Bossa nova" 4 = 110 \mark \default r8 d8-.\mf r8 d8-. r8 d8-. r8 d8-. | % 1
  r8 d8-. r8 d8-. r4 d4-. | % 2
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 3
  r8 f8-. r8 f8-. r4 f4-. | % 4
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 5
  r8 bes8-. r8 bes8-. r4 bes4-. | % 6
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 7
  r8 bes8-. r8 bes8-. r4 bes4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default r4 c'4-.\mp c'4-. | % 9
  r4 c'4-. c'4-. | % 10
  r4 a4-. a4-. | % 11
  r4 bes4-. bes4-. | % 12
  r4 g4-.\< g4-. | % 13
  r4 f4-. f4-. | % 14
  r4 g4-. g4-. | % 15
  r4 f4-.\! f4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default r8 g8-.\mf r8 g8-. r8 g8-. r8 g8-. | % 17
  r8 e8-. r8 e8-. r4 e4-. | % 18
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 19
  r8 d8-. r8 d8-. r4 d4-. | % 20
  r8 d8-.\< r8 d8-. r8 d8-. r8 d8-. | % 21
  r8 e8-. r8 e8-. r4 e4-. | % 22
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 23
  r8 f8-.\! r8 f8-. r4 f4-. | % 24
  \break
  \mark \default r8 bes,8-.\f r8 bes,8-. r8 bes,8-. r8 bes,8-. | % 25
  r8 bes,8-. r8 bes,8-. r4 bes,4-. | % 26
  r8 bes,8-. r8 bes,8-. r8 bes,8-. r8 bes,8-. | % 27
  r8 c8-. r8 c8-. r4 c4-. | % 28
  r8 c8-.\> r8 c8-. r8 c8-. r8 c8-. | % 29
  r8 a,8-. r8 a,8-. r4 a,4-. | % 30
  r8 a,8-.^\markup { \italic "rit." } r8 a,8-. r8 a,8-. r8 a,8-. | % 31
  r8 bes,8-.\!\mp r8 bes,8-. r4 bes,4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key a \phrygian \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default c1~--\mp c4 | % 9
  b,1~-- b,4 \breathe | % 10
  c1~-- c4 | % 11
  d1~-- d4 \breathe | % 12
  c1~--\< c4 | % 13
  d1~-- d4 \breathe | % 14
  d1~-- d4 | % 15
  d1~--\! d4 \breathe | % 16
  \break
  \mark \default c1~--\mf c4 | % 17
  b,1~-- b,4 \breathe | % 18
  c1~-- c4 | % 19
  d1~-- d4 \breathe | % 20
  c1~--\< c4 | % 21
  d1~-- d4 \breathe | % 22
  d1~-- d4 | % 23
  d1~--\! d4 \breathe | % 24
  \break
  \mark \default c1~--\f c4 | % 25
  b,1~-- b,4 \breathe | % 26
  c1~-- c4 | % 27
  b,1~-- b,4 \breathe | % 28
  c1~--\> c4 | % 29
  bes,1~-- bes,4 \breathe | % 30
  bes,1~--^\markup { \italic "rit." } bes,4 | % 31
  c1~--\!\mp c4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Lento" 4 = 56 \mark \default r4 ees2--\pp ees4-- | % 1
  r4 f2-- f4-- | % 2
  r4 ees2-- ees4-- | % 3
  r4 ees2-- ees4-- | % 4
  r4 ees2-- ees4-- | % 5
  r4 d2-- d4-- | % 6
  r4 f2-- f4-- | % 7
  r4 ees2-- ees4-- | % 8
  \break
  \key ees \major \mark \default r4 f2--\p f4-- | % 9
  r4 g2-- g4-- | % 10
  r4 aes2-- aes4-- | % 11
  r4 aes2-- aes4-- | % 12
  r4 g2--\< g4-- | % 13
  r4 aes2-- aes4-- | % 14
  r4 aes2-- aes4-- | % 15
  r4 g2--\! g4-- | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 60 \mark \default r4 aes4-.\mp r4 aes4-. | % 17
  r4 ees4-. r4 ees4-. | % 18
  r4 f4-. r4 f4-. | % 19
  r4 aes4-. r4 aes4-. | % 20
  r4 aes4-.\< r4 aes4-. | % 21
  r4 ees4-. r4 ees4-. | % 22
  r4 f4-. r4 f4-. | % 23
  r4 d4-.\! r4 d4-. | % 24
  \break
  \mark \default r4 f2--\p f4-- | % 25
  r4 ees2-- ees4-- | % 26
  r4 f2-- f4-- | % 27
  r4 f2-- f4-- | % 28
  r4 ees2--\> ees4-- | % 29
  r4 d2-- d4-- | % 30
  r4 f2--^\markup { \italic "rit." } f4-- | % 31
  r4 ees2--\!\mp ees4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \dorian \tempo "Allegro" 4 = 80 \mark \default r4 c2--\mp c4-- | % 1
  r4 d2-- d4-- | % 2
  r4 ees2-- ees4-- | % 3
  r4 d2-- d4-- | % 4
  r4 c2-- c4-- | % 5
  r4 bes,2-- bes,4-- | % 6
  r4 bes,2-- bes,4-- | % 7
  r4 bes,2-- bes,4-- | % 8
  \break
  \mark \default r4 c4-. r4 c4-. | % 9
  r4 d4-. r4 d4-. | % 10
  r4 ees4-. r4 ees4-. | % 11
  r4 d4-. r4 d4-. | % 12
  r4 c4-.\< r4 c4-. | % 13
  r4 bes,4-. r4 bes,4-. | % 14
  r4 bes,4-. r4 bes,4-. | % 15
  r4 bes,4-.\! r4 bes,4-. | % 16
  \break
  \mark \default c1--\mf | % 17
  d1-- | % 18
  ees1-- \breathe | % 19
  d1-- | % 20
  c1--\< | % 21
  bes,1-- \breathe | % 22
  bes,1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default aes4--\f aes2-- aes4-- \breathe | % 25
  bes4-- bes2-- bes4-- | % 26
  bes4-- bes2-- bes4-- | % 27
  bes4-- bes2-- bes4-- \breathe | % 28
  aes4--\> aes2-- aes4-- | % 29
  bes4-- bes2-- bes4-- | % 30
  bes4--^\markup { \italic "rit." } bes2-- bes4-- \breathe | % 31
  aes4--\!\mp aes2-- aes4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key f \mixolydian \tempo "Vivace" 4 = 108 \mark \default a4--\mf a2-- a4-- r4 | % 1
  a4-- a2-- a4-- r4 | % 2
  bes4-- bes2-- bes4-- r4 | % 3
  g4-- g2-- g4-- r4 | % 4
  a4-- a2-- a4-- r4 | % 5
  a4-- a2-- a4-- r4 | % 6
  g4-- g2-- g4-- r4 | % 7
  a4-- a2-- a4-- r4 | % 8
  \break
  \mark \default r4 g4-.\mp r4 g4-. r4 | % 9
  r4 a4-. r4 a4-. r4 | % 10
  r4 g4-. r4 g4-. r4 | % 11
  r4 g4-. r4 g4-. r4 | % 12
  r4 f4-.\< r4 f4-. r4 | % 13
  r4 f4-. r4 f4-. r4 | % 14
  r4 f4-. r4 f4-. r4 | % 15
  r4 ees4-.\! r4 ees4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default bes4--\mf bes2-- bes4-- r4 | % 17
  a4-- a2-- a4-- r4 | % 18
  bes4-- bes2-- bes4-- r4 | % 19
  a4-- a2-- a4-- r4 | % 20
  a4--\< a2-- a4-- r4 | % 21
  a4-- a2-- a4-- r4 | % 22
  bes4-- bes2-- bes4-- r4 | % 23
  g4--\! g2-- g4-- r4 | % 24
  \break
  \mark \default a1~--\f a4 | % 25
  a1~-- a4 | % 26
  bes1~-- bes4 | % 27
  bes1~-- bes4 \breathe | % 28
  bes1~--\> bes4 | % 29
  bes1~-- bes4 | % 30
  g1~--^\markup { \italic "rit." } g4 | % 31
  a1~--\!\mp a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ees \minor \tempo "Jig tempo" 4. = 60 \mark \default r8 bes,8-.\mf bes,8-. r8 bes,8-. bes,8-. | % 1
  r8 bes,8-. bes,8-. r8 bes,8-. bes,8-. | % 2
  r8 bes,8-. bes,8-. r8 bes,8-. bes,8-. | % 3
  r8 bes,8-. bes,8-. r8 bes,8-. bes,8-. | % 4
  r8 ces8-. ces8-. r8 ces8-. ces8-. | % 5
  r8 bes,8-. bes,8-. r8 bes,8-. bes,8-. | % 6
  r8 bes,8-. bes,8-. r8 bes,8-. bes,8-. | % 7
  r8 bes,8-. bes,8-. r8 bes,8-. bes,8-. \breathe | % 8
  \break
  \key ges \major \mark \default des4.\mp des4. | % 9
  des4. des4. | % 10
  des4. des4. | % 11
  des4. des4. | % 12
  des4.\< des4. \breathe | % 13
  ees4. ees4. | % 14
  des4. des4. | % 15
  des2.\! | % 16
  \break
  \key ees \minor \mark \default r8 bes8-.\f bes8-. r8 bes8-. bes8-. | % 17
  r8 aes8-. aes8-. r8 aes8-. aes8-. | % 18
  r8 ces'8-. ces'8-. r8 ces'8-. ces'8-. | % 19
  r8 ces'8-. ces'8-. r8 ces'8-. ces'8-. | % 20
  r8 aes8-.\< aes8-. r8 aes8-. aes8-. | % 21
  r8 aes8-. aes8-. r8 aes8-. aes8-. | % 22
  r8 aes8-. aes8-. r8 aes8-. aes8-. | % 23
  r8 f8-.\! f8-. r8 f8-. f8-. | % 24
  \break
  \mark \default r8 bes8-.\mf bes8-. r8 bes8-. bes8-. | % 25
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 26
  r8 ces'8-. ces'8-. r8 ces'8-. ces'8-. | % 27
  r8 ces'8-. ces'8-. r8 ces'8-. ces'8-. | % 28
  r8 ces'8-.\> ces'8-. r8 ces'8-. ces'8-. | % 29
  r8 f8-. f8-. r8 f8-. f8-. | % 30
  r8 aes8-.^\markup { \italic "rit." } aes8-. r8 aes8-. aes8-. | % 31
  r8 ges8-.\!\mp ges8-. r8 ges8-. ges8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key g \minor \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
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
  a2.-- \breathe | % 12
  bes2.--\< | % 13
  g2.-- | % 14
  g2.-- | % 15
  fis2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default bes2.--\mf | % 17
  bes2.-- | % 18
  c'2.-- | % 19
  a2.-- \breathe | % 20
  bes2.--\< | % 21
  g2.-- | % 22
  g2.-- | % 23
  fis2.--\! \breathe | % 24
  \break
  \mark \default bes,2.--\f | % 25
  bes,2.-- | % 26
  c2.-- | % 27
  a,2.-- \breathe | % 28
  bes,2.--\> | % 29
  bes,2.-- | % 30
  a,2.--^\markup { \italic "rit." } | % 31
  bes,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Allegretto" 4 = 88 \mark \default r4 d2--\mp d4-- | % 1
  r4 c2-- c4-- | % 2
  r4 ees2-- ees4-- | % 3
  r4 ees2-- ees4-- | % 4
  r4 d2-- d4-- | % 5
  r4 c2-- c4-- | % 6
  r4 ees2-- ees4-- | % 7
  r4 ees2-- ees4-- | % 8
  \break
  \mark \default r4 d4-. r4 d4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 ees4-. r4 ees4-. | % 11
  r4 ees4-. r4 ees4-. | % 12
  r4 d4-.\< r4 d4-. | % 13
  r4 c4-. r4 c4-. | % 14
  r4 ees4-. r4 ees4-. | % 15
  r4 ees4-.\! r4 ees4-. | % 16
  \break
  \mark \default d1--\mf | % 17
  c1-- | % 18
  ees1-- | % 19
  ees1-- \breathe | % 20
  d1--\< | % 21
  c1-- | % 22
  ees1-- | % 23
  ees1--\! \breathe | % 24
  \break
  \mark \default d4--\f d2-- d4-- | % 25
  c4-- c2-- c4-- | % 26
  ees4-- ees2-- ees4-- | % 27
  ees4-- ees2-- \breathe ees4-- | % 28
  d4--\> d2-- d4-- | % 29
  ees4-- ees2-- ees4-- | % 30
  ees4--^\markup { \italic "rit." } ees2-- ees4-- | % 31
  d4--\!\mp d2-- \breathe d4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \lydian \tempo "Allegretto" 4 = 92 \mark \default r4 c4-.\mf r4 c4-. | % 1
  r4 b,4-. r4 b,4-. | % 2
  r4 b,4-. r4 b,4-. | % 3
  r4 c4-. r4 c4-. | % 4
  r4 c4-. r4 c4-. | % 5
  r4 c4-. r4 c4-. | % 6
  r4 c4-. r4 c4-. | % 7
  r4 a,4-. r4 a,4-. | % 8
  \break
  \mark \default a4--\mp a2-- a4-- | % 9
  a4-- a2-- a4-- | % 10
  a4-- a2-- a4-- | % 11
  a4-- a2-- \breathe a4-- | % 12
  e4--\< e2-- e4-- | % 13
  f4-- f2-- f4-- | % 14
  f4-- f2-- f4-- | % 15
  g4--\! g2-- \breathe g4-- | % 16
  \break
  \tempo "Più mosso" 4 = 99 \mark \default a,1--\mf | % 17
  b,1-- | % 18
  b,1-- | % 19
  c1-- \breathe | % 20
  c1--\< | % 21
  d1-- | % 22
  d1-- | % 23
  e1--\! | % 24
  \break
  \mark \default r4 f2--\f f4-- | % 25
  r4 d2-- d4-- | % 26
  r4 d2-- d4-- | % 27
  r4 f2-- f4-- | % 28
  r4 f2--\> f4-- | % 29
  r4 g2-- g4-- | % 30
  r4 g2--^\markup { \italic "rit." } g4-- | % 31
  r4 a2--\!\mp a4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key fis \dorian \tempo "Adagio" 4 = 50 \mark \default r4 fis2--\pp | % 1
  r4 fis2-- | % 2
  r4 gis2-- | % 3
  r4 e2-- | % 4
  r4 e2-- | % 5
  r4 a2-- | % 6
  r4 gis2-- | % 7
  r4 a2-- | % 8
  \break
  \mark \default r4 b4-.\p b4-. | % 9
  r4 a4-. a4-. | % 10
  r4 a4-. a4-. | % 11
  r4 gis4-. gis4-. | % 12
  r4 a4-.\< a4-. | % 13
  r4 gis4-. gis4-. | % 14
  r4 fis4-. fis4-. | % 15
  r4 e4-.\! e4-. | % 16
  \break
  \mark \default r4 gis4-.\mp r4 | % 17
  r4 e4-. r4 | % 18
  r4 e4-. r4 | % 19
  r4 a4-. r4 | % 20
  r4 b4-.\< r4 | % 21
  r4 b4-. r4 | % 22
  r4 b4-. r4 | % 23
  r4 gis4-.\! r4 | % 24
  \break
  \mark \default r4 a2--\p | % 25
  r4 b2-- | % 26
  r4 b2-- | % 27
  r4 a2-- | % 28
  r4 fis2--\> | % 29
  r4 gis2-- | % 30
  r4 gis2--^\markup { \italic "rit." } | % 31
  r4 a2--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \lydian \tempo "Tempo di marcia" 4 = 108 \mark \default r4 a4-.\mf r4 a4-. | % 1
  r4 a4-. r4 a4-. | % 2
  r4 gis4-. r4 gis4-. | % 3
  r4 gis4-. r4 gis4-. | % 4
  r4 a4-. r4 a4-. | % 5
  r4 a4-. r4 a4-. | % 6
  r4 a4-. r4 a4-. | % 7
  r4 fis4-. r4 fis4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 108 \mark \default r4 d4-.\f d4-. | % 9
  r4 cis4-. cis4-. | % 10
  r4 d4-. d4-. | % 11
  r4 cis4-. cis4-. | % 12
  r4 d4-.\< d4-. | % 13
  r4 cis4-. cis4-. | % 14
  r4 d4-. d4-. | % 15
  r4 cis4-.\! cis4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 116 \mark \default r4 fis4-. r4 fis4-. | % 17
  r4 e4-. r4 e4-. | % 18
  r4 fis4-. r4 fis4-. | % 19
  r4 fis4-. r4 fis4-. | % 20
  r4 fis4-.\< r4 fis4-. | % 21
  r4 fis4-. r4 fis4-. | % 22
  r4 fis4-. r4 fis4-. | % 23
  r4 e4-.\! r4 e4-. | % 24
  \break
  \mark \default r4 d4-.\ff r4 d4-. | % 25
  r4 cis4-. r4 cis4-. | % 26
  r4 e4-. r4 e4-. | % 27
  r4 e4-. r4 e4-. | % 28
  r4 e4-.\> r4 e4-. | % 29
  r4 e4-. r4 e4-. | % 30
  r4 e4-.^\markup { \italic "rit." } r4 e4-. | % 31
  r4 fis4-.\!\mp r4 fis4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Adagio" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 cis4-.\mp r4 cis4-. | % 9
  r4 dis4-. r4 dis4-. | % 10
  r4 cis4-. r4 cis4-. | % 11
  r4 dis4-. r4 dis4-. | % 12
  r4 e4-.\< r4 e4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 gis4-.\! r4 gis4-. | % 16
  \break
  \mark \default cis1--\mf | % 17
  dis1-- | % 18
  cis1-- \breathe | % 19
  dis1-- | % 20
  e1--\< | % 21
  a1-- \breathe | % 22
  a1-- | % 23
  gis1--\! | % 24
  \break
  \mark \default e4--\f e2-- e4-- \breathe | % 25
  fis4-- fis2-- fis4-- | % 26
  a4-- a2-- a4-- | % 27
  gis4-- gis2-- gis4-- \breathe | % 28
  gis4--\> gis2-- gis4-- | % 29
  a4-- a2-- a4-- | % 30
  gis4--^\markup { \italic "rit." } gis2-- gis4-- \breathe | % 31
  gis4--\!\mp gis2-- gis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key b \minor \tempo "Allegro" 4. = 68 \mark \default r8 b,8-.\mf b,8-. r8 b,8-. b,8-. | % 1
  r8 b,8-. b,8-. r8 b,8-. b,8-. | % 2
  r8 cis8-. cis8-. r8 cis8-. cis8-. | % 3
  r8 e8-. e8-. r8 e8-. e8-. | % 4
  r8 d8-. d8-. r8 d8-. d8-. | % 5
  r8 d8-. d8-. r8 d8-. d8-. | % 6
  r8 cis8-. cis8-. r8 cis8-. cis8-. | % 7
  r8 d8-. d8-. r8 d8-. d8-. \breathe | % 8
  \break
  \key d \major \mark \default a,4.\mp a,4. | % 9
  b,2. | % 10
  b,4. b,4. | % 11
  b,2. | % 12
  cis4.\< cis4. | % 13
  d2. \breathe | % 14
  d4. d4. | % 15
  d2.\! | % 16
  \break
  \key b \minor \tempo "Più mosso" 4. = 73 \mark \default r8 fis8-.\f fis8-. r8 fis8-. fis8-. | % 17
  r8 e8-. e8-. r8 e8-. e8-. | % 18
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 19
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 20
  r8 e8-.\< e8-. r8 e8-. e8-. | % 21
  r8 d8-. d8-. r8 d8-. d8-. | % 22
  r8 e8-. e8-. r8 e8-. e8-. | % 23
  r8 cis8-.\! cis8-. r8 cis8-. cis8-. | % 24
  \break
  \mark \default r8 b,8-.\mf b,8-. r8 b,8-. b,8-. | % 25
  r8 b,8-. b,8-. r8 b,8-. b,8-. | % 26
  r8 cis8-. cis8-. r8 cis8-. cis8-. | % 27
  r8 d8-. d8-. r8 d8-. d8-. | % 28
  r8 d8-.\> d8-. r8 d8-. d8-. | % 29
  r8 cis8-. cis8-. r8 cis8-. cis8-. | % 30
  r8 e8-.^\markup { \italic "rit." } e8-. r8 e8-. e8-. | % 31
  r8 d8-.\!\mp d8-. r8 d8-. d8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \mixolydian \tempo "Allegretto" 4 = 94 \mark \default r4 cis2--\mp cis4-- | % 1
  r4 d2-- d4-- | % 2
  r4 d2-- d4-- | % 3
  r4 cis2-- cis4-- | % 4
  r4 cis2-- cis4-- | % 5
  r4 d2-- d4-- | % 6
  r4 d2-- d4-- | % 7
  r4 cis2-- cis4-- | % 8
  \break
  \mark \default r4 cis4-. r4 cis4-. | % 9
  r4 d4-. r4 d4-. | % 10
  r4 d4-. r4 d4-. | % 11
  r4 cis4-. r4 cis4-. | % 12
  r4 cis4-.\< r4 cis4-. | % 13
  r4 d4-. r4 d4-. | % 14
  r4 d4-. r4 d4-. | % 15
  r4 cis4-.\! r4 cis4-. | % 16
  \break
  \mark \default cis1--\mf | % 17
  d1-- | % 18
  d1-- | % 19
  cis1-- \breathe | % 20
  cis1--\< | % 21
  d1-- | % 22
  d1-- | % 23
  cis1--\! | % 24
  \break
  \mark \default cis4--\f cis2-- \breathe cis4-- | % 25
  d4-- d2-- d4-- | % 26
  d4-- d2-- d4-- | % 27
  cis4-- cis2-- cis4-- | % 28
  cis4--\> cis2-- cis4-- \breathe | % 29
  d4-- d2-- d4-- | % 30
  d4--^\markup { \italic "rit." } d2-- d4-- | % 31
  cis4--\!\mp cis2-- cis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Keep the accompaniment short and soft so the tune floats on top.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \lydian \tempo "Waltz" 4 = 126 \mark \default r4 gis4-.\mp gis4-. | % 1
  r4 gis4-. gis4-. | % 2
  r4 ais4-. ais4-. | % 3
  r4 ais4-. ais4-. | % 4
  r4 b4-. b4-. | % 5
  r4 b4-. b4-. | % 6
  r4 b4-. b4-. | % 7
  r4 gis4-. gis4-. | % 8
  \break
  \mark \default r4 dis4-.\mf dis4-. | % 9
  r4 e4-. e4-. | % 10
  r4 e4-. e4-. | % 11
  r4 cis4-. cis4-. | % 12
  r4 e4-.\< e4-. | % 13
  r4 dis4-. dis4-. | % 14
  r4 e4-. e4-. | % 15
  r4 dis4-.\! dis4-. | % 16
  \break
  \tempo "Più mosso" 4 = 136 \mark \default r4 fis4-.\f fis4-. | % 17
  r4 fis4-. fis4-. | % 18
  r4 gis4-. gis4-. | % 19
  r4 gis4-. gis4-. | % 20
  r4 gis4-.\< gis4-. | % 21
  r4 gis4-. gis4-. | % 22
  r4 gis4-. gis4-. | % 23
  r4 fis4-.\! fis4-. | % 24
  \break
  \mark \default e8\mf e4 e4. | % 25
  cis4 cis4 cis4 | % 26
  cis4 cis4 cis4 | % 27
  e4 e4 e4 | % 28
  e4\> e2 | % 29
  fis4 fis2 | % 30
  fis2^\markup { \italic "rit." } fis4 | % 31
  gis2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key gis \minor \tempo "Andante" 4 = 86 \mark \default r4 b,4-.\mf | % 1
  r4 b,4-. | % 2
  r4 cis4-. | % 3
  r4 dis4-. | % 4
  r4 cis4-. | % 5
  r4 b,4-. | % 6
  r4 ais,4-. | % 7
  r4 b,4-. | % 8
  \break
  \mark \default b2\mp | % 9
  b2 | % 10
  gis2 | % 11
  gis2 | % 12
  gis2\< | % 13
  fisis2 | % 14
  gis2 | % 15
  fisis2\! \breathe | % 16
  \break
  \mark \default gis2--\mf | % 17
  fisis2-- | % 18
  gis2-- | % 19
  gis2-- | % 20
  ais2--\< | % 21
  ais2-- | % 22
  gis2-- | % 23
  fisis2--\! | % 24
  \break
  \mark \default r4 cis4--\f | % 25
  r4 b,4-- | % 26
  r4 ais,4-- | % 27
  r4 b,4-- | % 28
  r4 b,4--\> | % 29
  r4 ais,4-- | % 30
  r4 cis4--^\markup { \italic "rit." } | % 31
  r4 b,4--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key cis \dorian \tempo "Moderato" 4 = 68 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default e1~--\mp e4 | % 9
  fis1~-- fis4 | % 10
  fis1~-- fis4 \breathe | % 11
  e1~-- e4 | % 12
  e1~--\< e4 | % 13
  fis1~-- fis4 \breathe | % 14
  fis1~-- fis4 | % 15
  fis1~--\! fis4 | % 16
  \break
  \tempo "Più mosso" 4 = 73 \mark \default e1~--\mf e4 \breathe | % 17
  fis1~-- fis4 | % 18
  fis1~-- fis4 | % 19
  e1~-- e4 \breathe | % 20
  e1~--\< e4 | % 21
  fis1~-- fis4 | % 22
  fis1~-- fis4 \breathe | % 23
  fis1~--\! fis4 | % 24
  \break
  \mark \default e1~--\f e4 | % 25
  fis1~-- fis4 \breathe | % 26
  fis1~-- fis4 | % 27
  e1~-- e4 | % 28
  e1~--\> e4 \breathe | % 29
  dis1~-- dis4 | % 30
  dis1~--^\markup { \italic "rit." } dis4 | % 31
  e1~--\!\mp e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \phrygian \tempo "Moderato" 4 = 82 \mark \default r4 c2--\mp c4-- | % 1
  r4 bes,2-- bes,4-- | % 2
  r4 bes,2-- bes,4-- | % 3
  r4 bes,2-- bes,4-- | % 4
  r4 c2-- c4-- | % 5
  r4 bes,2-- bes,4-- | % 6
  r4 des2-- des4-- | % 7
  r4 des2-- des4-- | % 8
  \break
  \mark \default r4 c4-. r4 c4-. | % 9
  r4 bes,4-. r4 bes,4-. | % 10
  r4 bes,4-. r4 bes,4-. | % 11
  r4 bes,4-. r4 bes,4-. | % 12
  r4 c4-.\< r4 c4-. | % 13
  r4 bes,4-. r4 bes,4-. | % 14
  r4 des4-. r4 des4-. | % 15
  r4 des4-.\! r4 des4-. | % 16
  \break
  \mark \default c1--\mf | % 17
  bes,1-- | % 18
  bes,1-- | % 19
  bes,1-- \breathe | % 20
  c1--\< | % 21
  bes,1-- | % 22
  des1-- | % 23
  des1--\! \breathe | % 24
  \break
  \mark \default c4--\f c2-- c4-- | % 25
  bes,4-- bes,2-- bes,4-- | % 26
  bes,4-- bes,2-- bes,4-- | % 27
  bes,4-- bes,2-- \breathe bes,4-- | % 28
  c4--\> c2-- c4-- | % 29
  des4-- des2-- des4-- | % 30
  des4--^\markup { \italic "rit." } des2-- des4-- | % 31
  c4--\!\mp c2-- \breathe c4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Bossa nova" 4 = 106 \mark \default r8 a8-.\mf r8 a8-. r8 a8-. r8 a8-. | % 1
  r8 a8-. r8 a8-. r4 a4-. | % 2
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 3
  r8 gis8-. r8 gis8-. r4 gis4-. | % 4
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 5
  r8 a8-. r8 a8-. r4 a4-. | % 6
  r8 gis8-. r8 gis8-. r8 gis8-. r8 gis8-. | % 7
  r8 a8-. r8 a8-. r4 a4-. | % 8
  \break
  \key a \major \mark \default r8 cis8-.\mp r8 cis8-. r8 cis8-. r8 cis8-. | % 9
  r8 cis8-. r8 cis8-. r4 cis4-. | % 10
  r8 cis8-. r8 cis8-. r8 cis8-. r8 cis8-. | % 11
  r8 d8-. r8 d8-. r4 d4-. | % 12
  r8 e8-.\< r8 e8-. r8 e8-. r8 e8-. | % 13
  r8 fis8-. r8 fis8-. r4 fis4-. | % 14
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 15
  r8 cis8-.\! r8 cis8-. r4 cis4-. | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4 = 114 \mark \default r8 a8-.\mf r8 a8-. r8 a8-. r8 a8-. | % 17
  r8 a8-. r8 a8-. r4 a4-. | % 18
  r8 b8-. r8 b8-. r8 b8-. r8 b8-. | % 19
  r8 b8-. r8 b8-. r4 b4-. | % 20
  r8 a8-.\< r8 a8-. r8 a8-. r8 a8-. | % 21
  r8 a8-. r8 a8-. r4 a4-. | % 22
  r8 b8-. r8 b8-. r8 b8-. r8 b8-. | % 23
  r8 gis8-.\! r8 gis8-. r4 gis4-. | % 24
  \break
  \mark \default r8 a8-.\f r8 a8-. r8 a8-. r8 a8-. | % 25
  r8 a8-. r8 a8-. r4 a4-. | % 26
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 27
  r8 b8-. r8 b8-. r4 b4-. | % 28
  r8 a8-.\> r8 a8-. r8 a8-. r8 a8-. | % 29
  r8 gis8-. r8 gis8-. r4 gis4-. | % 30
  r8 b8-.^\markup { \italic "rit." } r8 b8-. r8 b8-. r8 b8-. | % 31
  r8 a8-.\!\mp r8 a8-. r4 a4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key e \mixolydian \tempo "Allegretto" 4. = 74 \mark \default r8 gis8-.\mf gis8-. r8 gis8-. gis8-. | % 1
  r8 gis8-. gis8-. r8 gis8-. gis8-. | % 2
  r8 a8-. a8-. r8 a8-. a8-. | % 3
  r8 gis8-. gis8-. r8 gis8-. gis8-. | % 4
  r8 a8-. a8-. r8 a8-. a8-. | % 5
  r8 gis8-. gis8-. r8 gis8-. gis8-. | % 6
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 7
  r8 gis8-. gis8-. r8 gis8-. gis8-. \breathe | % 8
  \break
  \mark \default b4.\mp b4. | % 9
  b4. b4. | % 10
  a4. a4. | % 11
  a4. a4. | % 12
  gis4.\< gis4. | % 13
  a4. a4. | % 14
  b4. b4. \breathe | % 15
  b2.\! | % 16
  \break
  \mark \default r8 fis8-.\f fis8-. r8 fis8-. fis8-. | % 17
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 18
  r8 gis8-. gis8-. r8 gis8-. gis8-. | % 19
  r8 gis8-. gis8-. r8 gis8-. gis8-. | % 20
  r8 b8-.\< b8-. r8 b8-. b8-. | % 21
  r8 a8-. a8-. r8 a8-. a8-. | % 22
  r8 a8-. a8-. r8 a8-. a8-. | % 23
  r8 fis8-.\! fis8-. r8 fis8-. fis8-. | % 24
  \break
  \mark \default r8 gis8-.\mf gis8-. r8 gis8-. gis8-. | % 25
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 26
  r8 e8-. e8-. r8 e8-. e8-. | % 27
  r8 e8-. e8-. r8 e8-. e8-. | % 28
  r8 e8-.\> e8-. r8 e8-. e8-. | % 29
  r8 fis8-. fis8-. r8 fis8-. fis8-. | % 30
  r8 fis8-.^\markup { \italic "rit." } fis8-. r8 fis8-. fis8-. | % 31
  r8 gis8-.\!\mp gis8-. r8 gis8-. gis8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \lydian \tempo "Medium swing" 4 = 122 \mark \default r4 c4-.\mf r4 c4-. | % 1
  c4.-- c8-. r2 | % 2
  r4 d4-. r4 d4-. | % 3
  e4.-- e8-. r2 | % 4
  r4 e4-. r4 e4-. | % 5
  e4.-- e8-. r2 | % 6
  r4 d4-. r4 d4-. | % 7
  e4.-- e8-. r2 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 122 \mark \default r4 b,4-.\mp b,4-. | % 9
  r4 d4-. d4-. | % 10
  r4 d4-. d4-. | % 11
  r4 e4-. e4-. | % 12
  r4 e4-.\< e4-. | % 13
  r4 e4-. e4-. | % 14
  r4 e4-. e4-. | % 15
  r4 d4-.\! d4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 131 \mark \default r4 e4-.\f r4 e4-. | % 17
  e4.-- e8-. r2 | % 18
  r4 fis4-. r4 fis4-. | % 19
  g4.-- g8-. r2 | % 20
  r4 g4-.\< r4 g4-. | % 21
  g4.-- g8-. r2 | % 22
  r4 fis4-. r4 fis4-. | % 23
  g4.--\! g8-. r2 | % 24
  \break
  \mark \default r4 e4-.\mf r4 e4-. | % 25
  e4.-- e8-. r2 | % 26
  r4 g4-. r4 g4-. | % 27
  e4.-- e8-. r2 | % 28
  r4 e4-.\> r4 e4-. | % 29
  d4.-- d8-. r2 | % 30
  r4 d4-.^\markup { \italic "rit." } r4 d4-. | % 31
  e4.--\!\mp e8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Andante" 4 = 56 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default a2.--\mp | % 9
  bes2.-- | % 10
  bes2.-- | % 11
  a2.-- \breathe | % 12
  f2.--\< | % 13
  f2.-- | % 14
  g2.-- | % 15
  e2.--\! \breathe | % 16
  \break
  \mark \default a2.--\mf | % 17
  bes2.-- | % 18
  bes2.-- | % 19
  a2.-- \breathe | % 20
  f2.--\< | % 21
  f2.-- | % 22
  g2.-- | % 23
  e2.--\! \breathe | % 24
  \break
  \mark \default a2.--\f | % 25
  bes2.-- | % 26
  bes2.-- | % 27
  a2.-- \breathe | % 28
  a2.--\> | % 29
  bes2.-- | % 30
  a2.--^\markup { \italic "rit." } | % 31
  a2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key d \dorian \tempo "Moderato" 4 = 88 \mark \default r4 a4-.\mf r4 a4-. r4 | % 1
  r4 a4-. r4 a4-. r4 | % 2
  r4 g4-. r4 g4-. r4 | % 3
  r4 a4-. r4 a4-. r4 | % 4
  r4 a4-. r4 a4-. r4 | % 5
  r4 a4-. r4 a4-. r4 | % 6
  r4 a4-. r4 a4-. r4 | % 7
  r4 a4-. r4 a4-. r4 | % 8
  \break
  \mark \default b4--\mp b2-- b4-- r4 | % 9
  b4-- b2-- b4-- r4 | % 10
  c'4-- c'2-- c'4-- r4 | % 11
  a4-- a2-- a4-- r4 | % 12
  a4--\< a2-- a4-- r4 | % 13
  a4-- a2-- a4-- r4 | % 14
  a4-- a2-- a4-- r4 | % 15
  a4--\! a2-- a4-- r4 | % 16
  \break
  \tempo "Più mosso" 4 = 95 \mark \default g1~--\mf g4 | % 17
  g1~-- g4 | % 18
  e1~-- e4 | % 19
  f1~-- f4 \breathe | % 20
  g1~--\< g4 | % 21
  g1~-- g4 | % 22
  g1~-- g4 | % 23
  e1~--\! e4 | % 24
  \break
  \mark \default r4 a,2--\f a,2-- | % 25
  r4 a,2-- a,2-- | % 26
  r4 b,2-- b,2-- | % 27
  r4 b,2-- b,2-- | % 28
  r4 b,2--\> b,2-- | % 29
  r4 b,2-- b,2-- | % 30
  r4 c2--^\markup { \italic "rit." } c2-- | % 31
  r4 d2--\!\mp d2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \phrygian \tempo "Moderato" 4 = 82 \mark \default r4 g2--\mp g4-- | % 1
  r4 a2-- a4-- | % 2
  r4 a2-- a4-- | % 3
  r4 g2-- g4-- | % 4
  r4 g2-- g4-- | % 5
  r4 a2-- a4-- | % 6
  r4 a2-- a4-- | % 7
  r4 g2-- g4-- | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \mark \default g1--\mf | % 17
  a1-- | % 18
  a1-- | % 19
  g1-- \breathe | % 20
  g1--\< | % 21
  a1-- | % 22
  a1-- | % 23
  g1--\! \breathe | % 24
  \break
  \mark \default g4--\f g2-- g4-- | % 25
  f4-- f2-- f4-- | % 26
  fis4-- fis2-- fis4-- | % 27
  g4-- g2-- \breathe g4-- | % 28
  g4--\> g2-- g4-- | % 29
  a4-- a2-- a4-- | % 30
  a4--^\markup { \italic "rit." } a2-- a4-- | % 31
  g4--\!\mp g2-- \breathe g4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Adagio" 4 = 58 \mark \default r4 ees2--\p ees4-- | % 1
  r4 f2-- f4-- | % 2
  r4 f2-- f4-- | % 3
  r4 ees2-- ees4-- | % 4
  r4 ees2-- ees4-- | % 5
  r4 d2-- d4-- | % 6
  r4 f2-- f4-- | % 7
  r4 ees2-- ees4-- | % 8
  \break
  \mark \default r4 b,4-.\mp r4 b,4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 c4-. r4 c4-. | % 11
  r4 bes,4-. r4 bes,4-. | % 12
  r4 b,4-.\< r4 b,4-. | % 13
  r4 c4-. r4 c4-. | % 14
  r4 c4-. r4 c4-. | % 15
  r4 b,4-.\! r4 b,4-. | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default g1--\f | % 17
  f1-- | % 18
  ees1-- \breathe | % 19
  f1-- | % 20
  f1--\< | % 21
  g1-- \breathe | % 22
  f1-- | % 23
  d1--\! | % 24
  \break
  \mark \default f2\mf f4 f4 \breathe | % 25
  ees4 ees2 ees4 | % 26
  f4 f4 f2 | % 27
  f2. \breathe f4 | % 28
  ees4\> ees4 ees2 | % 29
  d4 d4 d2 | % 30
  f2.^\markup { \italic "rit." } \breathe f4 | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \dorian \tempo "Rhumba" 4 = 104 \mark \default r8 d8-.\mf r8 d8-. r8 d8-. r8 d8-. | % 1
  r8 d8-. r8 d8-. r4 d4-. | % 2
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 3
  r8 f8-. r8 f8-. r4 f4-. | % 4
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 5
  r8 bes8-. r8 bes8-. r4 bes4-. | % 6
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 7
  r8 bes8-. r8 bes8-. r4 bes4-. | % 8
  \break
  \mark \default r8 c'8-.\mp r8 c'8-. r8 c'8-. r8 c'8-. | % 9
  r8 c'8-. r8 c'8-. r4 c'4-. | % 10
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 11
  r8 bes8-. r8 bes8-. r4 bes4-. | % 12
  r8 g8-.\< r8 g8-. r8 g8-. r8 g8-. | % 13
  r8 f8-. r8 f8-. r4 f4-. | % 14
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 15
  r8 f8-.\! r8 f8-. r4 f4-. | % 16
  \break
  \mark \default r8 g8-.\mf r8 g8-. r8 g8-. r8 g8-. | % 17
  r8 e8-. r8 e8-. r4 e4-. | % 18
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 19
  r8 d8-. r8 d8-. r4 d4-. | % 20
  r8 d8-.\< r8 d8-. r8 d8-. r8 d8-. | % 21
  r8 e8-. r8 e8-. r4 e4-. | % 22
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 23
  r8 f8-.\! r8 f8-. r4 f4-. | % 24
  \break
  \mark \default r8 bes,8-.\f r8 bes,8-. r8 bes,8-. r8 bes,8-. | % 25
  r8 bes,8-. r8 bes,8-. r4 bes,4-. | % 26
  r8 bes,8-. r8 bes,8-. r8 bes,8-. r8 bes,8-. | % 27
  r8 c8-. r8 c8-. r4 c4-. | % 28
  r8 c8-.\> r8 c8-. r8 c8-. r8 c8-. | % 29
  r8 a,8-. r8 a,8-. r4 a,4-. | % 30
  r8 a,8-.^\markup { \italic "rit." } r8 a,8-. r8 a,8-. r8 a,8-. | % 31
  r8 bes,8-.\!\mp r8 bes,8-. r4 bes,4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \mixolydian \tempo "Adagio" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 fis4-.\mp r4 fis4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 gis4-. r4 gis4-. | % 11
  r4 fis4-. r4 fis4-. | % 12
  r4 fis4-.\< r4 fis4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 b4-. r4 b4-. | % 15
  r4 cis'4-.\! r4 cis'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default fis1--\mf | % 17
  a1-- | % 18
  gis1-- \breathe | % 19
  fis1-- | % 20
  fis1--\< | % 21
  a1-- | % 22
  b1-- \breathe | % 23
  cis'1--\! | % 24
  \break
  \mark \default fis4--\f fis2-- fis4-- | % 25
  a4-- a2-- a4-- | % 26
  gis4-- gis2-- \breathe gis4-- | % 27
  fis4-- fis2-- fis4-- | % 28
  fis4--\> fis2-- fis4-- | % 29
  e4-- e2-- e4-- \breathe | % 30
  e4--^\markup { \italic "rit." } e2-- e4-- | % 31
  dis4--\!\mp dis2-- dis4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro" 4 = 90 \mark \default r4 bes2--\mp bes4-- | % 1
  r4 g2-- g4-- | % 2
  r4 g2-- g4-- | % 3
  r4 fis2-- fis4-- | % 4
  r4 g2-- g4-- | % 5
  r4 g2-- g4-- | % 6
  r4 g2-- g4-- | % 7
  r4 fis2-- fis4-- | % 8
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 fis4-. r4 fis4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 fis4-.\! r4 fis4-. | % 16
  \break
  \mark \default bes1--\mf | % 17
  g1-- | % 18
  g1-- | % 19
  fis1-- \breathe | % 20
  g1--\< | % 21
  g1-- | % 22
  g1-- | % 23
  fis1--\! \breathe | % 24
  \break
  \mark \default d4--\f d2-- d4-- | % 25
  ees4-- ees2-- ees4-- | % 26
  ees4-- ees2-- ees4-- | % 27
  d4-- d2-- d4-- \breathe | % 28
  d4--\> d2-- d4-- | % 29
  ees4-- ees2-- ees4-- | % 30
  d4--^\markup { \italic "rit." } d2-- d4-- | % 31
  d4--\!\mp d2-- d4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Tempo di marcia" 4 = 102 \mark \default r4 c4-.\mf r4 c4-. | % 1
  r4 c4-. r4 c4-. | % 2
  r4 d4-. r4 d4-. | % 3
  r4 d4-. r4 d4-. | % 4
  r4 e4-. r4 e4-. | % 5
  r4 e4-. r4 e4-. | % 6
  r4 d4-. r4 d4-. | % 7
  r4 c4-. r4 c4-. | % 8
  \break
  \key c \major \mark \default r4 e4-.\f r4 e4-. | % 9
  r4 e4-. r4 e4-. | % 10
  r4 f4-. r4 f4-. | % 11
  r4 f4-. r4 f4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 110 \mark \default r4 e4-. r4 e4-. | % 17
  r4 e4-. r4 e4-. | % 18
  r4 g4-. r4 g4-. | % 19
  r4 g4-. r4 g4-. | % 20
  r4 gis4-.\< r4 gis4-. | % 21
  r4 c'4-. r4 c'4-. | % 22
  r4 a4-. r4 a4-. | % 23
  r4 gis4-.\! r4 gis4-. | % 24
  \break
  \mark \default r4 e4-.\ff r4 e4-. | % 25
  r4 f4-. r4 f4-. | % 26
  r4 d4-. r4 d4-. | % 27
  r4 d4-. r4 d4-. | % 28
  r4 c4-.\> r4 c4-. | % 29
  r4 b,4-. r4 b,4-. | % 30
  r4 d4-.^\markup { \italic "rit." } r4 d4-. | % 31
  r4 c4-.\!\mp r4 c4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \phrygian \tempo "Allegretto" 4 = 94 \mark \default r4 d4-.\mf r4 d4-. | % 1
  r4 d4-. r4 d4-. | % 2
  r4 e4-. r4 e4-. | % 3
  r4 e4-. r4 e4-. | % 4
  r4 d4-. r4 d4-. | % 5
  r4 d4-. r4 d4-. | % 6
  r4 d4-. r4 d4-. | % 7
  r4 d4-. r4 d4-. | % 8
  \break
  \mark \default d4--\mp d2-- d4-- | % 9
  d4-- d2-- d4-- | % 10
  e4-- e2-- e4-- | % 11
  e4-- e2-- e4-- \breathe | % 12
  d4--\< d2-- d4-- | % 13
  d4-- d2-- d4-- | % 14
  d4-- d2-- d4-- | % 15
  e4--\! e2-- e4-- | % 16
  \break
  \mark \default d1--\mf \breathe | % 17
  d1-- | % 18
  d1-- | % 19
  d1-- | % 20
  d1--\< | % 21
  d1-- \breathe | % 22
  e1-- | % 23
  d1--\! | % 24
  \break
  \mark \default r4 d2--\f d4-- | % 25
  r4 e2-- e4-- | % 26
  r4 e2-- e4-- | % 27
  r4 d2-- d4-- | % 28
  r4 d2--\> d4-- | % 29
  r4 cis2-- cis4-- | % 30
  r4 d2--^\markup { \italic "rit." } d4-- | % 31
  r4 d2--\!\mp d4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Allegro maestoso" 2 = 54 \mark \default dis2.\f dis4 | % 1
  e4 e2 e4 | % 2
  cis2. cis4 | % 3
  dis4 dis2 dis4 | % 4
  cis2. \breathe cis4 | % 5
  b,4 b,2 b,4 | % 6
  ais,2 ais,2 | % 7
  b,1 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 54 \mark \default r4 b,4-.\mp b,4-. | % 9
  r4 ais,4-. ais,4-. | % 10
  r4 ais,4-. ais,4-. | % 11
  r4 b,4-. b,4-. | % 12
  r4 cis4-.\< cis4-. | % 13
  r4 b,4-. b,4-. | % 14
  r4 cis4-. cis4-. | % 15
  r4 cis4-.\! cis4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 2 = 58 \mark \default b,1--\f | % 17
  cis1-- | % 18
  cis1-- | % 19
  b,1-- | % 20
  b,1--\< \breathe | % 21
  cis1-- | % 22
  cis1-- | % 23
  ais,1--\! | % 24
  \break
  \mark \default r4 cis4-.\ff r4 cis4-. | % 25
  r4 b,4-. r4 b,4-. | % 26
  r4 ais,4-. r4 ais,4-. | % 27
  r4 b,4-. r4 b,4-. | % 28
  r4 b,4-.\> r4 b,4-. | % 29
  r4 ais,4-. r4 ais,4-. | % 30
  r4 cis4-.^\markup { \italic "rit." } r4 cis4-. | % 31
  r4 b,4-.\!\mp r4 b,4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key b \dorian \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default d1~--\mp d4 | % 9
  e1~-- e4 | % 10
  fis1~-- fis4 \breathe | % 11
  e1~-- e4 | % 12
  d1~--\< d4 | % 13
  e1~-- e4 \breathe | % 14
  e1~-- e4 | % 15
  e1~--\! e4 | % 16
  \break
  \mark \default d1~--\mf d4 \breathe | % 17
  e1~-- e4 | % 18
  fis1~-- fis4 | % 19
  e1~-- e4 \breathe | % 20
  d1~--\< d4 | % 21
  e1~-- e4 | % 22
  e1~-- e4 \breathe | % 23
  e1~--\! e4 | % 24
  \break
  \mark \default fis1~--\f fis4 | % 25
  a1~-- a4 \breathe | % 26
  a1~-- a4 | % 27
  a1~-- a4 | % 28
  fis1~--\> fis4 \breathe | % 29
  gis1~-- gis4 | % 30
  a1~--^\markup { \italic "rit." } a4 | % 31
  fis1~--\!\mp fis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Latin groove" 4 = 106 \mark \default r8 d8-.\mf r8 d8-. r8 d8-. r8 d8-. | % 1
  r8 d8-. r8 d8-. r4 d4-. | % 2
  r8 ees8-. r8 ees8-. r8 ees8-. r8 ees8-. | % 3
  r8 ees8-. r8 ees8-. r4 ees4-. | % 4
  r8 d8-. r8 d8-. r8 d8-. r8 d8-. | % 5
  r8 d8-. r8 d8-. r4 d4-. | % 6
  r8 c8-. r8 c8-. r8 c8-. r8 c8-. | % 7
  r8 d8-. r8 d8-. r4 d4-. | % 8
  \break
  \mark \default r8 aes8-.\mp r8 aes8-. r8 aes8-. r8 aes8-. | % 9
  r8 f8-. r8 f8-. r4 f4-. | % 10
  r8 ees8-. r8 ees8-. r8 ees8-. r8 ees8-. | % 11
  r8 ees8-. r8 ees8-. r4 ees4-. | % 12
  r8 d8-.\< r8 d8-. r8 d8-. r8 d8-. | % 13
  r8 d8-. r8 d8-. r4 d4-. | % 14
  r8 ees8-. r8 ees8-. r8 ees8-. r8 ees8-. | % 15
  r8 c8-.\! r8 c8-. r4 c4-. | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default r8 d8-.\mf r8 d8-. r8 d8-. r8 d8-. | % 17
  r8 d8-. r8 d8-. r4 d4-. | % 18
  r8 ees8-. r8 ees8-. r8 ees8-. r8 ees8-. | % 19
  r8 d8-. r8 d8-. r4 d4-. | % 20
  r8 d8-.\< r8 d8-. r8 d8-. r8 d8-. | % 21
  r8 d8-. r8 d8-. r4 d4-. | % 22
  r8 ees8-. r8 ees8-. r8 ees8-. r8 ees8-. | % 23
  r8 c8-.\! r8 c8-. r4 c4-. | % 24
  \break
  \mark \default r8 d8-.\f r8 d8-. r8 d8-. r8 d8-. | % 25
  r8 ees8-. r8 ees8-. r4 ees4-. | % 26
  r8 ees8-. r8 ees8-. r8 ees8-. r8 ees8-. | % 27
  r8 bes,8-. r8 bes,8-. r4 bes,4-. | % 28
  r8 bes,8-.\> r8 bes,8-. r8 bes,8-. r8 bes,8-. | % 29
  r8 c8-. r8 c8-. r4 c4-. | % 30
  r8 c8-.^\markup { \italic "rit." } r8 c8-. r8 c8-. r8 c8-. | % 31
  r8 d8-.\!\mp r8 d8-. r4 d4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ees \minor \tempo "Allegro" 4 = 88 \mark \default r4 ees2--\mp ees4-- | % 1
  r4 ees2-- ees4-- | % 2
  r4 ees2-- ees4-- | % 3
  r4 d2-- d4-- | % 4
  r4 ees2-- ees4-- | % 5
  r4 ees2-- ees4-- | % 6
  r4 ees2-- ees4-- | % 7
  r4 d2-- d4-- | % 8
  \break
  \mark \default r4 ees4-. r4 ees4-. | % 9
  r4 ees4-. r4 ees4-. | % 10
  r4 ees4-. r4 ees4-. | % 11
  r4 d4-. r4 d4-. | % 12
  r4 ees4-.\< r4 ees4-. | % 13
  r4 ees4-. r4 ees4-. | % 14
  r4 ees4-. r4 ees4-. | % 15
  r4 d4-.\! r4 d4-. | % 16
  \break
  \mark \default ees1--\mf | % 17
  ees1-- | % 18
  ees1-- | % 19
  d1-- \breathe | % 20
  ees1--\< | % 21
  ees1-- | % 22
  ees1-- | % 23
  d1--\! \breathe | % 24
  \break
  \mark \default ees4--\f ees2-- ees4-- | % 25
  ees4-- ees2-- ees4-- | % 26
  ees4-- ees2-- ees4-- | % 27
  d4-- d2-- d4-- \breathe | % 28
  ges4--\> ges2-- ges4-- | % 29
  aes4-- aes2-- aes4-- | % 30
  f4--^\markup { \italic "rit." } f2-- f4-- | % 31
  ges4--\!\mp ges2-- ges4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key f \minor \tempo "Andante" 4. = 36 \mark \default r4 aes2--\pp aes2-- aes4-- | % 1
  r4 g2-- g2-- g4-- | % 2
  r4 g2-- g2-- g4-- | % 3
  r4 aes2-- aes2-- aes4-- | % 4
  r4 bes2-- bes2-- bes4-- | % 5
  r4 f2-- f2-- f4-- | % 6
  r4 g2-- g2-- g4-- | % 7
  r4 aes2-- aes2-- aes4-- | % 8
  \break
  \mark \default r4 f2--\p f2-- f4-- | % 9
  r4 g2-- g2-- g4-- | % 10
  r4 g2-- g2-- g4-- | % 11
  r4 aes2-- aes2-- aes4-- | % 12
  r4 aes2--\< aes2-- aes4-- | % 13
  r4 aes2-- aes2-- aes4-- | % 14
  r4 f2-- f2-- f4-- | % 15
  r4 e2--\! e2-- e4-- | % 16
  \break
  \tempo "Più mosso" 4. = 38 \mark \default r4 bes,4-.\mp r4 bes,4-. r4 bes,4-. | % 17
  r4 c4-. r4 c4-. r4 c4-. | % 18
  r4 des4-. r4 des4-. r4 des4-. | % 19
  r4 c4-. r4 c4-. r4 c4-. | % 20
  r4 bes,4-.\< r4 bes,4-. r4 bes,4-. | % 21
  r4 aes,4-. r4 aes,4-. r4 aes,4-. | % 22
  r4 bes,4-. r4 bes,4-. r4 bes,4-. | % 23
  r4 g,4-.\! r4 g,4-. r4 g,4-. | % 24
  \break
  \mark \default r4 c2--\p c2-- c4-- | % 25
  r4 c2-- c2-- c4-- | % 26
  r4 c2-- c2-- c4-- | % 27
  r4 aes,2-- aes,2-- aes,4-- | % 28
  r4 bes,2--\> bes,2-- bes,4-- | % 29
  r4 bes,2-- bes,2-- bes,4-- | % 30
  r4 bes,2--^\markup { \italic "rit." } bes,2-- bes,4-- | % 31
  r4 aes,2--\!\mp aes,2-- aes,4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Mixolydian is a major sound with a flat 7th, so there is no leading tone: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key fis \mixolydian \tempo "March" 4 = 112 \mark \default r4 ais4-.\mf r4 ais4-. | % 1
  r4 ais4-. r4 ais4-. | % 2
  r4 b4-. r4 b4-. | % 3
  r4 ais4-. r4 ais4-. | % 4
  r4 ais4-. r4 ais4-. | % 5
  r4 ais4-. r4 ais4-. | % 6
  r4 gis4-. r4 gis4-. | % 7
  r4 ais4-. r4 ais4-. | % 8
  \break
  \mark \default r4 gis4-.\f r4 gis4-. | % 9
  r4 ais4-. r4 ais4-. | % 10
  r4 gis4-. r4 gis4-. | % 11
  r4 gis4-. r4 gis4-. | % 12
  r4 ais4-.\< r4 ais4-. | % 13
  r4 b4-. r4 b4-. | % 14
  r4 b4-. r4 b4-. | % 15
  r4 gis4-.\! r4 gis4-. | % 16
  \break
  \mark \default r4 gis4-. r4 gis4-. | % 17
  r4 ais4-. r4 ais4-. | % 18
  r4 gis4-. r4 gis4-. | % 19
  r4 ais4-. r4 ais4-. | % 20
  r4 gis4-.\< r4 gis4-. | % 21
  r4 b4-. r4 b4-. | % 22
  r4 b4-. r4 b4-. | % 23
  r4 gis4-.\! r4 gis4-. | % 24
  \break
  \mark \default r4 ais,4-.\ff r4 ais,4-. | % 25
  r4 ais,4-. r4 ais,4-. | % 26
  r4 b,4-. r4 b,4-. | % 27
  r4 b,4-. r4 b,4-. | % 28
  r4 b,4-.\> r4 b,4-. | % 29
  r4 b,4-. r4 b,4-. | % 30
  r4 gis,4-.^\markup { \italic "rit." } r4 gis,4-. | % 31
  r4 ais,4-.\!\mp r4 ais,4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \lydian \tempo "Andante" 4 = 72 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default a2.--\mp | % 9
  gis2.-- | % 10
  fis2.-- | % 11
  a2.-- | % 12
  a2.--\< \breathe | % 13
  a2.-- | % 14
  b2.-- | % 15
  b2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default a2.--\mf | % 17
  gis2.-- \breathe | % 18
  fis2.-- | % 19
  a2.-- | % 20
  a2.--\< | % 21
  a2.-- | % 22
  b2.-- \breathe | % 23
  b2.--\! | % 24
  \break
  \mark \default a2.--\f | % 25
  gis2.-- | % 26
  fis2.-- | % 27
  a2.-- \breathe | % 28
  a2.--\> | % 29
  a2.-- | % 30
  gis2.--^\markup { \italic "rit." } | % 31
  a2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \minor \tempo "Allegretto" 4 = 86 \mark \default r4 f2--\mp f4-- | % 1
  r4 ges2-- ges4-- | % 2
  r4 aes2-- aes4-- | % 3
  r4 a2-- a4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 f4-. r4 f4-. | % 9
  r4 ges4-. r4 ges4-. | % 10
  r4 aes4-. r4 aes4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \mark \default f1--\mf | % 17
  ges1-- | % 18
  aes1-- | % 19
  a1-- \breathe | % 20
  bes1--\< | % 21
  bes1-- | % 22
  c'1-- | % 23
  c'1--\! \breathe | % 24
  \break
  \mark \default des4--\f des2-- des4-- | % 25
  bes,4-- bes,2-- bes,4-- | % 26
  c4-- c2-- c4-- | % 27
  c4-- c2-- c4-- \breathe | % 28
  bes,4--\> bes,2-- bes,4-- | % 29
  bes,4-- bes,2-- bes,4-- | % 30
  c4--^\markup { \italic "rit." } c2-- c4-- | % 31
  des4--\!\mp des2-- des4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \dorian \tempo "Medium swing" 4 = 106 \mark \default r4 g4-.\mf r4 g4-. | % 1
  g4.-- g8-. r2 | % 2
  r4 e4-. r4 e4-. | % 3
  fis4.-- fis8-. r2 | % 4
  r4 fis4-. r4 fis4-. | % 5
  g4.-- g8-. r2 | % 6
  r4 fis4-. r4 fis4-. | % 7
  g4.-- g8-. r2 | % 8
  \break
  \mark \default r4 d4-.\mp r4 d4-. | % 9
  e4.-- e8-. r2 | % 10
  r4 e4-. r4 e4-. | % 11
  fis4.-- fis8-. r2 | % 12
  r4 fis4-.\< r4 fis4-. | % 13
  g4.-- g8-. r2 | % 14
  r4 a4-. r4 a4-. | % 15
  b4.--\! b8-. r2 | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default r4 b,4-.\f r4 b,4-. | % 17
  cis4.-- cis8-. r2 | % 18
  r4 cis4-. r4 cis4-. | % 19
  d4.-- d8-. r2 | % 20
  r4 e4-.\< r4 e4-. | % 21
  cis4.-- cis8-. r2 | % 22
  r4 cis4-. r4 cis4-. | % 23
  d4.--\! d8-. r2 | % 24
  \break
  \mark \default r4 b4-.\mf r4 b4-. | % 25
  b4.-- b8-. r2 | % 26
  r4 a4-. r4 a4-. | % 27
  a4.-- a8-. r2 | % 28
  r4 a4-.\> r4 a4-. | % 29
  a4.-- a8-. r2 | % 30
  r4 fis4-.^\markup { \italic "rit." } r4 fis4-. | % 31
  g4.--\!\mp g8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Bossa nova" 4 = 100 \mark \default r8 f8-.\mf r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 e8-. r8 e8-. r4 e4-. | % 2
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 3
  r8 f8-. r8 f8-. r4 f4-. | % 4
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 5
  r8 e8-. r8 e8-. r4 e4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 f8-. r8 f8-. r4 f4-. | % 8
  \break
  \key f \major \mark \default r8 f8-.\mp r8 f8-. r8 f8-. r8 f8-. | % 9
  r8 e8-. r8 e8-. r4 e4-. | % 10
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 11
  r8 d8-. r8 d8-. r4 d4-. | % 12
  r8 c8-.\< r8 c8-. r8 c8-. r8 c8-. | % 13
  r8 c8-. r8 c8-. r4 c4-. | % 14
  r8 bes,8-. r8 bes,8-. r8 bes,8-. r8 bes,8-. | % 15
  r8 a,8-.\! r8 a,8-. r4 a,4-. | % 16
  \break
  \key d \minor \mark \default r8 f8-.\mf r8 f8-. r8 f8-. r8 f8-. | % 17
  r8 f8-. r8 f8-. r4 f4-. | % 18
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 19
  r8 bes8-. r8 bes8-. r4 bes4-. | % 20
  r8 bes8-.\< r8 bes8-. r8 bes8-. r8 bes8-. | % 21
  r8 f8-. r8 f8-. r4 f4-. | % 22
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 23
  r8 e8-.\! r8 e8-. r4 e4-. | % 24
  \break
  \mark \default r8 f8-.\f r8 f8-. r8 f8-. r8 f8-. | % 25
  r8 cis8-. r8 cis8-. r4 cis4-. | % 26
  r8 d8-. r8 d8-. r8 d8-. r8 d8-. | % 27
  r8 d8-. r8 d8-. r4 d4-. | % 28
  r8 d8-.\> r8 d8-. r8 d8-. r8 d8-. | % 29
  r8 e8-. r8 e8-. r4 e4-. | % 30
  r8 g8-.^\markup { \italic "rit." } r8 g8-. r8 g8-. r8 g8-. | % 31
  r8 f8-.\!\mp r8 f8-. r4 f4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key fis \minor \tempo "Straight eighths" 4 = 128 \mark \default r4 cis4->\mf r4 cis4-> | % 1
  r4 cis4-> r4 cis4-> | % 2
  r4 cis4-> r4 cis4-> | % 3
  r4 cis4-> r4 cis8-> cis8-> | % 4
  r4 cis4-> r4 cis4-> | % 5
  r4 cis4-> r4 cis4-> | % 6
  r4 b,4-> r4 b,4-> | % 7
  r4 a,4-> r4 a,8-> a,8-> | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 128 \mark \default r4 cis4-.\mp cis4-. | % 9
  r4 cis4-. cis4-. | % 10
  r4 d4-. d4-. | % 11
  r4 eis4-. eis4-. | % 12
  r4 fis4-.\< fis4-. | % 13
  r4 fis4-. fis4-. | % 14
  r4 fis4-. fis4-. | % 15
  r4 eis4-.\! eis4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 138 \mark \default r4 b,4->\f r4 b,4-> | % 17
  r4 cis4-> r4 cis4-> | % 18
  r4 d4-> r4 d4-> | % 19
  r4 d4-> r4 d8-> d8-> | % 20
  r4 e4->\< r4 e4-> | % 21
  r4 e4-> r4 e4-> | % 22
  r4 fis4-> r4 fis4-> | % 23
  r4 eis4->\! r4 eis8-> eis8-> | % 24
  \break
  \mark \default r4 a4->\ff r4 a4-> | % 25
  r4 a4-> r4 a4-> | % 26
  r4 fis4-> r4 fis4-> | % 27
  r4 fis4-> r4 fis8-> fis8-> | % 28
  r4 fis4->\> r4 fis4-> | % 29
  r4 gis4-> r4 gis4-> | % 30
  r4 b4->^\markup { \italic "rit." } r4 b4-> | % 31
  r4 a4->\!\mp r4 a8-> a8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  Dorian is a minor sound with a raised 6th: watch that note." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \dorian \tempo "Adagio" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 b,4-.\mp r4 b,4-. | % 9
  r4 cis4-. r4 cis4-. | % 10
  r4 d4-. r4 d4-. | % 11
  r4 b,4-. r4 b,4-. | % 12
  r4 b,4-.\< r4 b,4-. | % 13
  r4 a,4-. r4 a,4-. | % 14
  r4 a,4-. r4 a,4-. | % 15
  r4 a,4-.\! r4 a,4-. | % 16
  \break
  \mark \default b,1--\mf | % 17
  cis1-- | % 18
  d1-- \breathe | % 19
  b,1-- | % 20
  b,1--\< | % 21
  a,1-- | % 22
  a,1-- \breathe | % 23
  a,1--\! | % 24
  \break
  \mark \default e4--\f e2-- e4-- | % 25
  e4-- e2-- e4-- | % 26
  fis4-- fis2-- \breathe fis4-- | % 27
  g4-- g2-- g4-- | % 28
  g4--\> g2-- g4-- | % 29
  a4-- a2-- a4-- \breathe | % 30
  a4--^\markup { \italic "rit." } a2-- a4-- | % 31
  g4--\!\mp g2-- g4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Lydian is a major sound with a raised 4th, so it sounds bright and floating: watch that note." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key f \lydian \tempo "Alla marcia" 4 = 104 \mark \default r8 c8-.\mf r8 c8-. | % 1
  r8 c8-. r8 c8-. | % 2
  r8 d8-. r8 d8-. | % 3
  r8 d8-. r8 d8-. | % 4
  r8 f8-. r8 f8-. | % 5
  r8 e8-. r8 e8-. | % 6
  r8 e8-. r8 e8-. | % 7
  r8 f8-. r8 f8-. | % 8
  \break
  \mark \default r8 a8-.\f r8 a8-. | % 9
  r8 a8-. r8 a8-. | % 10
  r8 e8-. r8 e8-. | % 11
  r8 g8-. r8 g8-. | % 12
  r8 a8-.\< r8 a8-. | % 13
  r8 g8-. r8 g8-. | % 14
  r8 g8-. r8 g8-. | % 15
  r8 e8-.\! r8 e8-. | % 16
  \break
  \tempo "Più mosso" 4 = 112 \mark \default r8 b,8-. r8 b,8-. | % 17
  r8 c8-. r8 c8-. | % 18
  r8 c8-. r8 c8-. | % 19
  r8 b,8-. r8 b,8-. | % 20
  r8 b,8-.\< r8 b,8-. | % 21
  r8 c8-. r8 c8-. | % 22
  r8 b,8-. r8 b,8-. | % 23
  r8 c8-.\! r8 c8-. | % 24
  \break
  \mark \default r8 a,8-.\ff r8 a,8-. | % 25
  r8 a,8-. r8 a,8-. | % 26
  r8 b,8-. r8 b,8-. | % 27
  r8 b,8-. r8 b,8-. | % 28
  r8 b,8-.\> r8 b,8-. | % 29
  r8 b,8-. r8 b,8-. | % 30
  r8 b,8-.^\markup { \italic "rit." } r8 b,8-. | % 31
  r8 a,8-.\!\mp r8 a,8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 80 \mark \default r4 c2--\mp c4-- | % 1
  r4 c2-- c4-- | % 2
  r4 c2-- c4-- | % 3
  r4 b,2-- b,4-- | % 4
  r4 ees2-- ees4-- | % 5
  r4 c2-- c4-- | % 6
  r4 c2-- c4-- | % 7
  r4 b,2-- b,4-- | % 8
  \break
  \mark \default r4 c4-. r4 c4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 c4-. r4 c4-. | % 11
  r4 b,4-. r4 b,4-. | % 12
  r4 ees4-.\< r4 ees4-. | % 13
  r4 c4-. r4 c4-. | % 14
  r4 c4-. r4 c4-. | % 15
  r4 b,4-.\! r4 b,4-. | % 16
  \break
  \mark \default c1--\mf | % 17
  c1-- | % 18
  c1-- | % 19
  b,1-- \breathe | % 20
  ees1--\< | % 21
  c1-- | % 22
  c1-- | % 23
  b,1--\! \breathe | % 24
  \break
  \mark \default g4--\f g2-- g4-- | % 25
  aes4-- aes2-- aes4-- | % 26
  aes4-- aes2-- aes4-- | % 27
  g4-- g2-- \breathe g4-- | % 28
  g4--\> g2-- g4-- | % 29
  aes4-- aes2-- aes4-- | % 30
  g4--^\markup { \italic "rit." } g2-- g4-- | % 31
  g4--\!\mp g2-- \breathe g4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key gis \minor \tempo "Jig tempo" 4. = 44 \mark \default r8 b,8-.\mf b,8-. r8 b,8-. b,8-. r2. | % 1
  r8 cis8-. cis8-. r8 cis8-. cis8-. r2. | % 2
  r8 cis8-. cis8-. r8 cis8-. cis8-. r2. | % 3
  r8 b,8-. b,8-. r8 b,8-. b,8-. r2. | % 4
  r8 b,8-. b,8-. r8 b,8-. b,8-. r2. | % 5
  r8 cis8-. cis8-. r8 cis8-. cis8-. r2. | % 6
  r8 ais,8-. ais,8-. r8 ais,8-. ais,8-. r2. | % 7
  r8 b,8-. b,8-. r8 b,8-. b,8-. r2. | % 8
  \break
  \mark \default b,8\mp b,4 b,4 b,4. b,2 | % 9
  cis4. cis4. cis4. cis4. \breathe | % 10
  cis8 cis4 cis4 cis4. cis2 | % 11
  b,4. b,4. b,4. b,4. \breathe | % 12
  b,4\< b,4 b,4 b,4. b,4. | % 13
  cis4. cis4. cis4. cis4. \breathe | % 14
  cis2. cis2. | % 15
  cis1.\! | % 16
  \break
  \tempo "Più mosso" 4. = 47 \mark \default r8 gis8-.\f gis8-. r8 gis8-. gis8-. r2. | % 17
  r8 gis8-. gis8-. r8 gis8-. gis8-. r2. | % 18
  r8 ais8-. ais8-. r8 ais8-. ais8-. r2. | % 19
  r8 fisis8-. fisis8-. r8 fisis8-. fisis8-. r2. | % 20
  r8 gis8-.\< gis8-. r8 gis8-. gis8-. r2. | % 21
  r8 gis8-. gis8-. r8 gis8-. gis8-. r2. | % 22
  r8 gis8-. gis8-. r8 gis8-. gis8-. r2. | % 23
  r8 fisis8-.\! fisis8-. r8 fisis8-. fisis8-. r2. | % 24
  \break
  \mark \default r8 b,8-.\mf b,8-. r8 b,8-. b,8-. r2. | % 25
  r8 cis8-. cis8-. r8 cis8-. cis8-. r2. | % 26
  r8 cis8-. cis8-. r8 cis8-. cis8-. r2. | % 27
  r8 b,8-. b,8-. r8 b,8-. b,8-. r2. | % 28
  r8 b,8-.\> b,8-. r8 b,8-. b,8-. r2. | % 29
  r8 ais,8-. ais,8-. r8 ais,8-. ais,8-. r2. | % 30
  r8 cis8-.^\markup { \italic "rit." } cis8-. r8 cis8-. cis8-. r2. | % 31
  r8 b,8-.\!\mp b,8-. r8 b,8-. b,8-. r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Play the off-beats lightly so the groove bounces.  Phrygian is a dark minor sound with a flat 2nd above the tonic: listen for that half step." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \phrygian \tempo "Easy swing" 4 = 116 \mark \default r4 f4-.\mf r4 f4-. | % 1
  f4.-- f8-. r2 | % 2
  r4 g4-. r4 g4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 f4-. r4 f4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 f4-. r4 f4-. | % 7
  f4.-- f8-. r2 | % 8
  \break
  \mark \default r4 f4-.\mp r4 f4-. | % 9
  f4.-- f8-. r2 | % 10
  r4 g4-. r4 g4-. | % 11
  g4.-- g8-. r2 | % 12
  r4 f4-.\< r4 f4-. | % 13
  f4.-- f8-. r2 | % 14
  r4 f4-. r4 f4-. | % 15
  g4.--\! g8-. r2 | % 16
  \break
  \mark \default r4 f4-.\f r4 f4-. | % 17
  f4.-- f8-. r2 | % 18
  r4 f4-. r4 f4-. | % 19
  f4.-- f8-. r2 | % 20
  r4 f4-.\< r4 f4-. | % 21
  f4.-- f8-. r2 | % 22
  r4 g4-. r4 g4-. | % 23
  f4.--\! f8-. r2 | % 24
  \break
  \mark \default r4 f4-.\mf r4 f4-. | % 25
  g4.-- g8-. r2 | % 26
  r4 g4-. r4 g4-. | % 27
  f4.-- f8-. r2 | % 28
  r4 f4-.\> r4 f4-. | % 29
  e4.-- e8-. r2 | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  f4.--\!\mp f8-. r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key g \minor \tempo "Moderato" 4 = 68 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default bes,1~--\mp bes,4 | % 9
  c1~-- c4 | % 10
  c1~-- c4 \breathe | % 11
  bes,1~-- bes,4 | % 12
  bes,1~--\< bes,4 | % 13
  c1~-- c4 \breathe | % 14
  a,1~-- a,4 | % 15
  a,1~--\! a,4 | % 16
  \break
  \tempo "Più mosso" 4 = 73 \mark \default bes,1~--\mf bes,4 \breathe | % 17
  c1~-- c4 | % 18
  c1~-- c4 | % 19
  bes,1~-- bes,4 \breathe | % 20
  bes,1~--\< bes,4 | % 21
  c1~-- c4 | % 22
  a,1~-- a,4 \breathe | % 23
  a,1~--\! a,4 | % 24
  \break
  \mark \default bes,1~--\f bes,4 | % 25
  c1~-- c4 \breathe | % 26
  c1~-- c4 | % 27
  d1~-- d4 | % 28
  ees1~--\> ees4 \breathe | % 29
  ees1~-- ees4 | % 30
  d1~--^\markup { \italic "rit." } d4 | % 31
  d1~--\!\mp d4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Bassoon 1 — The Daily Read: Book 3 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Moderato" 4 = 96 \mark \default r4 cis2--\mp cis4-- | % 1
  r4 cis2-- cis4-- | % 2
  r4 dis2-- dis4-- | % 3
  r4 dis2-- dis4-- | % 4
  r4 cis2-- cis4-- | % 5
  r4 cis2-- cis4-- | % 6
  r4 dis2-- dis4-- | % 7
  r4 dis2-- dis4-- | % 8
  \break
  \mark \default r4 cis4-. r4 cis4-. | % 9
  r4 cis4-. r4 cis4-. | % 10
  r4 dis4-. r4 dis4-. | % 11
  r4 dis4-. r4 dis4-. | % 12
  r4 cis4-.\< r4 cis4-. | % 13
  r4 cis4-. r4 cis4-. | % 14
  r4 dis4-. r4 dis4-. | % 15
  r4 dis4-.\! r4 dis4-. | % 16
  \break
  \mark \default cis1--\mf | % 17
  cis1-- | % 18
  dis1-- | % 19
  dis1-- \breathe | % 20
  cis1--\< | % 21
  cis1-- | % 22
  dis1-- | % 23
  dis1--\! | % 24
  \break
  \mark \default e4--\f e2-- \breathe e4-- | % 25
  fis4-- fis2-- fis4-- | % 26
  fis4-- fis2-- fis4-- | % 27
  gis4-- gis2-- gis4-- | % 28
  gis4--\> gis2-- gis4-- \breathe | % 29
  a4-- a2-- a4-- | % 30
  gis4--^\markup { \italic "rit." } gis2-- gis4-- | % 31
  gis4--\!\mp gis2-- gis4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \mixolydian \tempo "Allegro maestoso" 2 = 52 \mark \default d2\f d2 | % 1
  c2 c2 | % 2
  d2 d2 | % 3
  c2 c2 | % 4
  c2 c2 \breathe | % 5
  c2 c2 | % 6
  c4 c4 c2 | % 7
  d1 | % 8
  \break
  \mark \default d4--\mp d2-- d4-- | % 9
  ees4-- ees2-- \breathe ees4-- | % 10
  c4-- c2-- c4-- | % 11
  d4-- d2-- d4-- | % 12
  d4--\< d2-- d4-- | % 13
  ees4-- ees2-- ees4-- | % 14
  f4-- f2-- \breathe f4-- | % 15
  f4--\! f2-- f4-- | % 16
  \break
  \tempo "Più mosso" 2 = 56 \mark \default c1--\f | % 17
  ees1-- | % 18
  d1-- | % 19
  c1-- \breathe | % 20
  c1--\< | % 21
  bes,1-- | % 22
  bes,1-- | % 23
  aes,1--\! | % 24
  \break
  \mark \default r4 d4-.\ff r4 d4-. | % 25
  r4 ees4-. r4 ees4-. | % 26
  r4 f4-. r4 f4-. | % 27
  r4 f4-. r4 f4-. | % 28
  r4 g4-.\> r4 g4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 aes4-.^\markup { \italic "rit." } r4 aes4-. | % 31
  r4 bes4-.\!\mp r4 bes4-. | % 32
 \bar "|." } }
 } }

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

\bookpart {  \header { title = "No. 1" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Easy swing" 4 = 120 \mark \default r4 ees4-.\mf r4 ees4-. | % 1
  ees4.-- ees8-. r2 | % 2
  r4 f4-. r4 f4-. | % 3
  f4.-- f8-. r2 | % 4
  r4 g4-. r4 g4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 f4-. r4 f4-. | % 7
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
  \key ees \major \mark \default f2--\f f2-- | % 17
  ees1-- | % 18
  ees2-- ees4 ees4 | % 19
  bes4 bes4 bes2-- \breathe | % 20
  g1--\< | % 21
  aes2-- aes4 aes4 | % 22
  aes4 aes4 f2-- | % 23
  f2--\! f4 f4 \breathe | % 24
  \break
  \mark \default ees4\mf ees4 g4 g4 | % 25
  g4 g4 g2-- | % 26
  aes2-- f4 f4 | % 27
  ees4 ees4 ees4 ees4 \breathe | % 28
  ees1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key g \minor \tempo "Tempo di valse" 4 = 116 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ees4\mf ees4 ees4 | % 9
  g4 g4 bes4 | % 10
  g4 g4 g4 | % 11
  fis4 a4 a4 | % 12
  bes4\< bes4 bes4 \breathe | % 13
  g4 g4 g4 | % 14
  g4 g4 g4 | % 15
  fis4\! fis4 fis4 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default ees4\f ees4 ees4 | % 17
  g4 g4 ees4 \breathe | % 18
  bes4 g4 g4 | % 19
  a4 a4 fis4 | % 20
  g4\< g4 g4 | % 21
  f4 f4 f4 | % 22
  g4 g4 g4 | % 23
  fis4\! fis4 fis4 \breathe | % 24
  \break
  \mark \default bes4\mf bes4 g4 | % 25
  f4 f4 f4 | % 26
  ees4 g4 g4 | % 27
  bes4 bes4 bes4 | % 28
  g4\> g4 bes4 | % 29
  g4 g4 g4 \breathe | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 | % 31
  bes4\!\mp bes4 bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default d2.--\mp | % 9
  d2.-- | % 10
  ees2.-- \breathe | % 11
  c2.-- | % 12
  d2.--\< | % 13
  d2.-- \breathe | % 14
  ees2.-- | % 15
  c2.--\! | % 16
  \break
  \mark \default d4.\mf c8 d4 \breathe | % 17
  d2 c8 ees8 | % 18
  ees8. d16 c4 c4 | % 19
  c4 bes,4. d8 \breathe | % 20
  d4\< f4 d8 d8 | % 21
  d2 c4 | % 22
  bes,4 a,4. g,8 \breathe | % 23
  a,8.\! g,16 f,4 f,4 | % 24
  \break
  \mark \default f4\f g2 | % 25
  g2 \breathe f4 | % 26
  g2. | % 27
  a2. | % 28
  bes2.\> \breathe | % 29
  bes4 a4 bes4 | % 30
  c'2^\markup { \italic "rit." } bes4 | % 31
  bes2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro maestoso" 2 = 46 \mark \default d4\f d2 d4 | % 1
  ees4 ees2. | % 2
  f4 f2 f4 \breathe | % 3
  d4 d2. | % 4
  d2. d4 | % 5
  ees4 ees2. \breathe | % 6
  f4 f2 f4 | % 7
  f1 | % 8
  \break
  \key f \major \mark \default f2--\mp a2-- \breathe | % 9
  bes4 bes4 bes2-- | % 10
  e2-- g4 e4 | % 11
  a4 a4 a4 a4 \breathe | % 12
  a1--\< | % 13
  a4 a4 a4 a4 | % 14
  bes4 bes4 bes2-- \breathe | % 15
  a2--\! a4 a4 | % 16
  \break
  \key bes \major \tempo "Più mosso" 2 = 49 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default f4\ff f4 bes4 bes4 | % 25
  g1-- | % 26
  g2-- g4 g4 | % 27
  f4 a4 a2-- \breathe | % 28
  bes1--\> | % 29
  g2-- ees4 ees4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp \breathe f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \minor \tempo "Allegretto" 4 = 82 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default d4-.\mp c4-. a,4-. g,8-. e,8-. | % 9
  g,2. a,4-. | % 10
  g,4-. a,4-. f,8-. e,8-. g,4-. \breathe | % 11
  a,4-. bes,4-. cis8-. d16-. e16-. d4-. | % 12
  f,4-.\< g,4-. g,8.-. a,16-. bes,4-. | % 13
  bes,8.-. a,16-. c4-. e2 \breathe | % 14
  e2 c2 | % 15
  cis8-.\! e4-. d8-. e2 | % 16
  \break
  \mark \default d4-.\mf c4-. a,4-. g,8-. e,8-. \breathe | % 17
  g,2. a,4-. | % 18
  g,4-. a,4-. f,8-. e,8-. g,4-. | % 19
  a,4-. bes,4-. cis8-. d16-. e16-. d4-. \breathe | % 20
  f,4-.\< g,4-. g,8.-. a,16-. bes,4-. | % 21
  bes,8.-. a,16-. c4-. e2 | % 22
  e2 c2 \breathe | % 23
  cis8-.\! e4-. d8-. e2 | % 24
  \break
  \mark \default d4-.\f c4-. a,4-. g,8-. e,8-. | % 25
  g,2. \breathe a,4-. | % 26
  g,4-. a,4-. f,8-. e,8-. g,4-. | % 27
  a,4-. bes,4-. cis8-. d16-. e16-. d4-. | % 28
  d4-.\> c4-. bes,4-. c4-. \breathe | % 29
  d4-. c2. | % 30
  cis2^\markup { \italic "rit." } e4-. d4-. | % 31
  d1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Latin groove" 4 = 102 \mark \default r8 f8-.\mf r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 3
  r8 g8-. r8 g8-. r4 g4-. | % 4
  r8 aes8-. r8 aes8-. r8 aes8-. r8 aes8-. | % 5
  r8 f8-. r8 f8-. r4 f4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 aes8-. r8 aes8-. r4 aes4-. | % 8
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
  \tempo "Più mosso" 4 = 110 \mark \default aes2-- aes2-- | % 17
  aes4 aes4 aes2-- | % 18
  f2-- f4 f4 | % 19
  f4 bes4 bes2-- \breathe | % 20
  g1--\< | % 21
  aes2-- aes4 aes4 | % 22
  bes4 bes4 f2-- | % 23
  e2--\! \breathe e4 e4 | % 24
  \break
  \mark \default f2--\f f2-- | % 25
  f4 f4 f2-- | % 26
  f2-- f4 f4 \breathe | % 27
  f4 f4 f4 f4 | % 28
  f2--\> aes4 aes4 | % 29
  g4 g4 bes4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- \breathe | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Rock" 4 = 120 \mark \default r4 c4->\mf r4 c4-> | % 1
  r4 d4-> r4 d4-> | % 2
  r4 d4-> r4 d4-> | % 3
  r4 d4-> r4 d8-> d8-> | % 4
  r4 c4-> r4 c4-> | % 5
  r4 c4-> r4 c4-> | % 6
  r4 c4-> r4 c4-> | % 7
  r4 c4-> r4 c8-> c8-> | % 8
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
  \key f \major \mark \default a2--\f a2-- | % 17
  a4 a4 a2-- | % 18
  bes2-- bes4 bes4 | % 19
  bes4 bes4 bes2-- \breathe | % 20
  e1--\< | % 21
  a4 a4 a4 a4 | % 22
  bes4 bes4 g2-- | % 23
  e2--\! e4 e4 \breathe | % 24
  \break
  \mark \default f2--\ff f2-- | % 25
  f4 f4 f2-- | % 26
  f2-- f4 f4 | % 27
  g4 g4 g4 g4 \breathe | % 28
  f2--\> bes4 bes4 | % 29
  g4 g4 bes4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Moderato" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ees4-.\mp r4 ees4-. | % 9
  r4 f4-. r4 f4-. | % 10
  r4 f4-. r4 f4-. | % 11
  r4 ees4-. r4 ees4-. | % 12
  r4 c4-.\< r4 c4-. | % 13
  r4 c4-. r4 c4-. | % 14
  r4 des4-. r4 des4-. | % 15
  r4 bes,4-.\! r4 bes,4-. | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default aes,4\mf f,4 g,2 | % 17
  aes,8 c4 c8 c2 \breathe | % 18
  des4 c8 aes,4 f,4. | % 19
  g,4. aes,8 c2 | % 20
  c8\< ees8 des4 c2 \breathe | % 21
  c4 des4 bes,2 | % 22
  aes,4 bes,4 des4 ees4 | % 23
  ees4\! des8 c4 des8 ees4 \breathe | % 24
  \break
  \mark \default aes4\f g4 f2 | % 25
  f2 g4 aes4 | % 26
  aes2 \breathe bes2 | % 27
  bes4 des'4 bes2 | % 28
  c'2\> aes2 \breathe | % 29
  aes2 g2 | % 30
  g1^\markup { \italic "rit." } | % 31
  aes1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Moderato" 4 = 96 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default ees2\mp d4-. ees4-. | % 9
  ees4-. d4-. c2 | % 10
  c4. bes,8-. aes,4-. bes,4-. \breathe | % 11
  b,16-. b,16-. d8-. ees4-. f2 | % 12
  c4-.\< aes,2. | % 13
  aes,4-. c8.-. d16-. c2 \breathe | % 14
  c4-. d4-. c8.-. d16-. c4-. | % 15
  b,8-.\! c4-. ees4-. c4-. ees8-. | % 16
  \break
  \mark \default ees2\mf d4-. ees4-. \breathe | % 17
  ees4-. d4-. c2 | % 18
  c4. bes,8-. aes,4-. bes,4-. | % 19
  b,16-. b,16-. d8-. ees4-. f2 \breathe | % 20
  c4-.\< aes,2. | % 21
  aes,4-. c8.-. d16-. c2 | % 22
  c4-. d4-. c8.-. d16-. c4-. \breathe | % 23
  b,8-.\! c4-. ees4-. c4-. ees8-. | % 24
  \break
  \mark \default ees2\f d4-. ees4-. | % 25
  ees4-. d4-. c2 \breathe | % 26
  c4. bes,8-. aes,4-. bes,4-. | % 27
  b,16-. b,16-. d8-. ees4-. f2 | % 28
  g8-.\> ees8-. g8-. g8-. f2 \breathe | % 29
  f4-. aes8-. aes4-. g4. | % 30
  g8-.^\markup { \italic "rit." } f4-. d8-. d2 | % 31
  c1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegro moderato" 4 = 118 \mark \default g4--\mf g2-- g4-- | % 1
  aes4-- aes2-- aes4-- | % 2
  aes4-- aes2-- aes4-- | % 3
  bes4-- bes2-- \breathe bes4-- | % 4
  aes4-- aes2-- aes4-- | % 5
  aes4-- aes2-- aes4-- | % 6
  f4-- f2-- f4-- | % 7
  g4-- g2-- \breathe g4-- | % 8
  \break
  \key bes \major \mark \default f2--\mp f2-- | % 9
  g4 g4 g2-- | % 10
  g2-- g4 g4 | % 11
  f4 f4 f4 f4 \breathe | % 12
  f1--\< | % 13
  a4 a4 a4 f4 | % 14
  f4 f4 f2-- | % 15
  f2--\! f4 f4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 127 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ees4\f ees4 ees4 ees4 | % 25
  ees4 ees4 ees2-- | % 26
  aes2-- aes4 aes4 | % 27
  bes4 bes4 bes4 bes4 \breathe | % 28
  g1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key des \major \tempo "Moderato" 2 = 52 \mark \default aes4\f aes4 aes2 | % 1
  aes4. aes4. aes4 | % 2
  bes4 bes4 bes2 | % 3
  bes4. bes4. bes4 \breathe | % 4
  aes4 aes4 aes2 | % 5
  aes4. aes4. aes4 | % 6
  aes4. aes4. aes4 | % 7
  aes1 | % 8
  \break
  \key ges \major \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key des \major \mark \default f2-- f2-- | % 17
  f1-- | % 18
  aes2-- aes4 aes4 | % 19
  aes4 f4 f2-- \breathe | % 20
  ges1--\< | % 21
  f2-- aes4 aes4 | % 22
  ges4 ges4 ges2-- | % 23
  ees2--\! \breathe ees4 ees4 | % 24
  \break
  \mark \default aes2--\ff aes2-- | % 25
  aes4 aes4 ees2-- | % 26
  ees2-- ees4 ees4 \breathe | % 27
  f4 f4 f2-- | % 28
  ges1--\> | % 29
  ees2-- ees4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees2-- \breathe | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Andante" 4 = 76 \mark \default r4 ees2--\p ees4-- | % 1
  r4 ees2-- ees4-- | % 2
  r4 d2-- d4-- | % 3
  r4 g2-- g4-- | % 4
  r4 g2-- g4-- | % 5
  r4 g2-- g4-- | % 6
  r4 g2-- g4-- | % 7
  r4 g2-- g4-- | % 8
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
  \tempo "Più mosso" 4 = 82 \mark \default ees2--\f ees2-- | % 17
  ees4 aes4 aes2-- | % 18
  bes2-- bes4 bes4 \breathe | % 19
  g4 g4 g4 g4 | % 20
  aes1--\< | % 21
  g4 g4 g4 g4 \breathe | % 22
  f4 aes4 aes2-- | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default ees2--\mf ees2-- \breathe | % 25
  ees1-- | % 26
  f2-- f4 f4 | % 27
  ees4 aes4 aes2-- \breathe | % 28
  f2--\> f4 f4 | % 29
  aes4 f4 f4 f4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- \breathe | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 f4-.\mp r4 f4-. | % 9
  r4 f4-. r4 f4-. | % 10
  r4 f4-. r4 f4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 d4-. r4 d4-. | % 14
  r4 d4-. r4 d4-. | % 15
  r4 e4-.\! r4 e4-. | % 16
  \break
  \mark \default a,8\mf g,8 g,8 f,8 f,2 | % 17
  f,2 e,2 \breathe | % 18
  f,4. e,8 e,2 | % 19
  e,4 \tuplet 3/2 { e,4 f,8 } f,4 e,4 | % 20
  \tuplet 3/2 { f,4\< a,8 } g,4 bes,2 \breathe | % 21
  bes,2. g,4 | % 22
  g,2 a,2 | % 23
  g,4\! bes,4 c4 e4 \breathe | % 24
  \break
  \mark \default f2\f e2 | % 25
  f1 | % 26
  f2 \breathe f2 | % 27
  e2 d2 | % 28
  c2\> d2 \breathe | % 29
  d2 e4 g4 | % 30
  g1^\markup { \italic "rit." } | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Straight eighths" 4 = 116 \mark \default r4 c4->\mf r4 c4-> | % 1
  r4 bes,4-> r4 bes,4-> | % 2
  r4 des4-> r4 des4-> | % 3
  r4 c4-> r4 c8-> c8-> | % 4
  r4 bes,4-> r4 bes,4-> | % 5
  r4 aes,4-> r4 aes,4-> | % 6
  r4 bes,4-> r4 bes,4-> | % 7
  r4 c4-> r4 c8-> c8-> | % 8
  \break
  \key ees \major \mark \default ees4\mp ees4 g4 g4 | % 9
  f1-- | % 10
  f2-- f4 f4 | % 11
  ees4 ees4 g2-- | % 12
  bes2--\< \breathe g4 g4 | % 13
  g2-- ees4 ees4 | % 14
  aes4 f4 aes2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 125 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ees4\ff ees4 ees4 ees4 | % 25
  ees1-- | % 26
  f2-- f4 f4 | % 27
  ees4 ees4 ees2-- | % 28
  aes1--\> \breathe | % 29
  bes2-- bes4 f4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 98 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g,16-.\mp bes,16-. c8-. a,4-. g,2 | % 9
  g,2 f,2 | % 10
  g,8-. a,8-. g,4-. a,2 | % 11
  a,4-. bes,4-. d4-. c4-. \breathe | % 12
  bes,4-.\< c4-. bes,4. c8-. | % 13
  bes,2 d2 | % 14
  ees4-. ees8.-. f16-. ees2 | % 15
  d4.\! bes,8-. a,2 \breathe | % 16
  \break
  \mark \default g,16-.\mf bes,16-. c8-. a,4-. g,2 | % 17
  g,2 f,2 | % 18
  g,8-. a,8-. g,4-. a,2 | % 19
  a,4-. bes,4-. d4-. c4-. \breathe | % 20
  bes,4-.\< c4-. bes,4. c8-. | % 21
  bes,2 d2 | % 22
  ees4-. ees8.-. f16-. ees2 | % 23
  d4.\! bes,8-. a,2 \breathe | % 24
  \break
  \mark \default g,16-.\f bes,16-. c8-. a,4-. g,2 | % 25
  g,2 f,2 | % 26
  g,8-. a,8-. g,4-. a,2 | % 27
  a,4-. bes,4-. d4-. c4-. \breathe | % 28
  bes,2\> d2 | % 29
  ees2 f4. d8-. | % 30
  d16-.^\markup { \italic "rit." } fis16-. g8-. ees4-. g2 | % 31
  g1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key bes \major \tempo "Alla marcia" 4 = 114 \mark \default R1*2/4 | % 1
  R1*2/4 | % 2
  R1*2/4 | % 3
  R1*2/4 | % 4
  R1*2/4 | % 5
  R1*2/4 | % 6
  R1*2/4 | % 7
  R1*2/4 | % 8
  \break
  \mark \default a4\f a4 | % 9
  bes4 bes4 | % 10
  g4 g4 | % 11
  g4 bes4 | % 12
  bes4\< bes4 | % 13
  bes4 bes4 | % 14
  bes4 bes4 | % 15
  a4\! a4 | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default f4 f4 \breathe | % 17
  g4 g4 | % 18
  g4 g4 | % 19
  a4 a4 | % 20
  bes4\< bes4 | % 21
  bes4 bes4 | % 22
  ees4 ees4 | % 23
  a4\! a4 | % 24
  \break
  \mark \default f4\ff f4 | % 25
  f4 f4 | % 26
  f4 f4 \breathe | % 27
  f4 f4 | % 28
  ees4\> ees4 | % 29
  g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 | % 31
  f4\!\mp f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Vivace" 4 = 116 \mark \default ees4--\mf ees2-- ees4-- | % 1
  ees4-- ees2-- ees4-- | % 2
  ees4-- ees2-- ees4-- | % 3
  f4-- f2-- f4-- | % 4
  f4-- f2-- \breathe f4-- | % 5
  g4-- g2-- g4-- | % 6
  f4-- f2-- f4-- | % 7
  g4-- g2-- g4-- | % 8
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
  \key ees \major \mark \default g2-- g2-- | % 17
  g1-- | % 18
  g2-- g4 g4 | % 19
  aes4 aes4 aes2-- | % 20
  bes1--\< \breathe | % 21
  bes2-- bes4 bes4 | % 22
  aes4 aes4 f2-- | % 23
  f2--\! f4 f4 | % 24
  \break
  \mark \default ees2--\f ees2-- | % 25
  g1-- \breathe | % 26
  f2-- f4 f4 | % 27
  ees4 ees4 ees2-- | % 28
  ees1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Adagio" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default a,2.--\mp | % 9
  c2.-- | % 10
  d2.-- \breathe | % 11
  e2.-- | % 12
  f2.--\< | % 13
  d2.-- \breathe | % 14
  d2.-- | % 15
  e2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default \tuplet 3/2 { f4\mf e8 } e4 g4 \breathe | % 17
  g4 g4. f8 | % 18
  f4 \tuplet 3/2 { g8 f8 g8 } f4 | % 19
  e4 f2 | % 20
  f2\< \breathe f8 g8 | % 21
  g2. | % 22
  f4 a8 g8 a4 | % 23
  a8.\! bes16 cis'4 d'4 \breathe | % 24
  \break
  \mark \default f,2.\f | % 25
  e,2. | % 26
  f,2. | % 27
  a,4 cis2 \breathe | % 28
  d2.\> | % 29
  d2. | % 30
  cis4^\markup { \italic "rit." } d2 | % 31
  d2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Allegro" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c8-.\mp bes,8-. des8-. bes,8-. des2 | % 9
  des8.-. ees16-. des4-. bes,2 | % 10
  \tuplet 3/2 { bes,4-. c8-. } des4-. ees2 | % 11
  e2 \breathe g2 | % 12
  \tuplet 3/2 { c4-.\< des8-. } c4-. des2 | % 13
  des4-. f4-. ees2 | % 14
  ees4-. des4-. bes,4-. c4-. \breathe | % 15
  c4.\! des8-. c2 | % 16
  \break
  \mark \default c8-.\mf bes,8-. des8-. bes,8-. des2 | % 17
  des8.-. ees16-. des4-. bes,2 | % 18
  \tuplet 3/2 { bes,4-. c8-. } des4-. ees2 \breathe | % 19
  e2 g2 | % 20
  \tuplet 3/2 { c4-.\< des8-. } c4-. des2 | % 21
  des4-. f4-. ees2 | % 22
  ees4-. des4-. bes,4-. c4-. \breathe | % 23
  c4.\! des8-. c2 | % 24
  \break
  \mark \default c8-.\f bes,8-. des8-. bes,8-. des2 | % 25
  des8.-. ees16-. des4-. bes,2 | % 26
  \tuplet 3/2 { bes,4-. c8-. } des4-. ees2 \breathe | % 27
  e2 g2 | % 28
  f4-.\> \tuplet 3/2 { f4-. g8-. } f4-. ees4-. | % 29
  \tuplet 3/2 { f4-. g8-. } g4-. g2 | % 30
  g2^\markup { \italic "rit." } \breathe aes4-. f4-. | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Tempo di valse" 4 = 132 \mark \default r4 d4-.\mp d4-. | % 1
  r4 d4-. d4-. | % 2
  r4 ees4-. ees4-. | % 3
  r4 ees4-. ees4-. | % 4
  r4 ees4-. ees4-. | % 5
  r4 c4-. c4-. | % 6
  r4 c4-. c4-. | % 7
  r4 d4-. d4-. | % 8
  \break
  \key f \major \mark \default a4\mf a4 a4 | % 9
  bes4 bes4 g4 | % 10
  g4 g4 e4 | % 11
  a4 a4 a4 | % 12
  bes4\< bes4 bes4 | % 13
  bes4 g4 bes4 \breathe | % 14
  bes4 bes4 f4 | % 15
  a4\! a4 a4 | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 142 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default f4 f4 f4 | % 25
  f4 f4 a4 | % 26
  a4 a4 a4 | % 27
  f4 f4 f4 | % 28
  ees4\> ees4 ees4 | % 29
  g4 ees4 ees4 | % 30
  a4^\markup { \italic "rit." } a4 a4 | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Driving rock" 4 = 130 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default ees2--\mp ees2-- | % 9
  f1-- | % 10
  f2-- f4 f4 | % 11
  ees4 g4 bes2-- | % 12
  aes1--\< \breathe | % 13
  bes2-- bes4 bes4 | % 14
  aes4 aes4 aes2-- | % 15
  aes2--\! aes4 aes4 | % 16
  \break
  \key f \minor \mark \default f2--\f aes2-- | % 17
  e1-- \breathe | % 18
  f2-- f4 f4 | % 19
  g4 e4 e2-- | % 20
  f1--\< | % 21
  aes2-- aes4 aes4 | % 22
  bes4 bes4 bes2-- \breathe | % 23
  e2--\! e4 e4 | % 24
  \break
  \mark \default f2--\ff f2-- | % 25
  e1-- | % 26
  aes2-- aes4 aes4 | % 27
  g4 g4 e2-- \breathe | % 28
  f1--\> | % 29
  g2-- g4 bes4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes2-- | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Adagio" 4 = 52 \mark \default r4 d2--\pp | % 1
  r4 d2-- | % 2
  r4 e2-- | % 3
  r4 f2-- | % 4
  r4 e2-- | % 5
  r4 f2-- | % 6
  r4 e2-- | % 7
  r4 f2-- | % 8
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
  \tempo "Più mosso" 4 = 56 \mark \default e4\mp e4 e4 | % 17
  g4 a4 a4 | % 18
  a4 f4 f4 \breathe | % 19
  f4 f4 f4 | % 20
  e4\< e4 e4 | % 21
  e4 e4 g4 \breathe | % 22
  f4 f4 f4 | % 23
  e4\! e4 e4 | % 24
  \break
  \mark \default f4\p f4 a4 \breathe | % 25
  a4 a4 a4 | % 26
  a4 a4 g4 | % 27
  f4 f4 f4 \breathe | % 28
  f4\> f4 f4 | % 29
  e4 e4 g4 | % 30
  g4^\markup { \italic "rit." } g4 g4 \breathe | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Moderato" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c2.--\mp | % 9
  c2.-- | % 10
  des2.-- | % 11
  bes,2.-- \breathe | % 12
  c2.--\< | % 13
  c2.-- | % 14
  des2.-- | % 15
  bes,2.--\! \breathe | % 16
  \break
  \mark \default aes,4\mf g,2 | % 17
  f,4 f,4. f,8 | % 18
  f,4 g,2 | % 19
  g,4 aes,4 c8 c8 \breathe | % 20
  c4\< des2 | % 21
  c8. bes,16 aes,4 c4 | % 22
  des4 c4 bes,4 | % 23
  bes,4\! \tuplet 3/2 { c8 ees8 f8 } g4 \breathe | % 24
  \break
  \mark \default ees4\f des2 | % 25
  c4 bes,4 c4 | % 26
  des4 f2 | % 27
  ees2 \breathe g4 | % 28
  aes2\> g4 | % 29
  aes4 g2 | % 30
  g4^\markup { \italic "rit." } bes4 aes4 \breathe | % 31
  aes2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key ees \major \mark \default f2--\mp f2-- | % 9
  g1-- | % 10
  f2-- f4 f4 | % 11
  f4 f4 f2-- | % 12
  ees2--\< \breathe ees4 ees4 | % 13
  ees2-- ees4 ees4 | % 14
  ees4 ees4 ees2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 120 \mark \default g2--\mf g2-- \breathe | % 17
  f1-- | % 18
  ees2-- ees4 ees4 | % 19
  ees4 ees4 ees2-- | % 20
  f2--\< f4 f4 | % 21
  f2-- \breathe f4 f4 | % 22
  f4 f4 aes2-- | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default ees2--\f ees2-- | % 25
  g1-- \breathe | % 26
  g2-- f4 f4 | % 27
  g4 f4 f2-- | % 28
  ees2--\> ees4 ees4 | % 29
  f4 f4 f4 f4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \major \tempo "Allegro" 4 = 90 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default c'4-.\mp d'4-. c'8.-. a16-. c'4-. | % 9
  c'4. bes8-. c'2 | % 10
  d'16-. e'16-. c'8-. bes4-. a2 | % 11
  \tuplet 3/2 { bes4-. a8-. } bes4-. d'2 \breathe | % 12
  a8-.\< g8-. f4-. e2 | % 13
  e4-. e4-. g8-. bes8-. a4-. | % 14
  a8-. g8-. f4-. g2 | % 15
  f4.\! a8-. c'2 \breathe | % 16
  \break
  \mark \default c'4-.\mf d'4-. c'8.-. a16-. c'4-. | % 17
  c'4. bes8-. c'2 | % 18
  d'16-. e'16-. c'8-. bes4-. a2 | % 19
  \tuplet 3/2 { bes4-. a8-. } bes4-. d'2 \breathe | % 20
  a8-.\< g8-. f4-. e2 | % 21
  e4-. e4-. g8-. bes8-. a4-. | % 22
  a8-. g8-. f4-. g2 | % 23
  f4.\! a8-. c'2 \breathe | % 24
  \break
  \mark \default c4-.\f d4-. c8.-. a,16-. c4-. | % 25
  c4. bes,8-. c2 | % 26
  d16-. e16-. c8-. bes,4-. a,2 | % 27
  \tuplet 3/2 { bes,4-. a,8-. } bes,4-. d2 \breathe | % 28
  c2\> d8-. bes,8-. a,4-. | % 29
  bes,4-. a,8-. c4-. e4. | % 30
  e2.^\markup { \italic "rit." } f4-. | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 110 \mark \default r4 bes4-.\mf r4 bes4-. | % 1
  bes4.-- bes8-. r2 | % 2
  r4 bes4-. r4 bes4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 g4-. r4 g4-. | % 5
  g4.-- g8-. r2 | % 6
  r4 aes4-. r4 aes4-. | % 7
  g4.-- g8-. r2 | % 8
  \break
  \mark \default f2--\mp f2-- | % 9
  g1-- | % 10
  f2-- f4 f4 | % 11
  f4 f4 f2-- | % 12
  g1--\< \breathe | % 13
  aes2-- aes4 ees4 | % 14
  aes4 aes4 aes2-- | % 15
  bes2--\! bes4 bes4 | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default f2--\mf f2-- | % 25
  g1-- | % 26
  aes2-- aes4 aes4 | % 27
  g4 g4 g2-- | % 28
  aes1--\> \breathe | % 29
  f2-- f4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key g \minor \tempo "Waltz" 4 = 106 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key bes \major \mark \default f4\mf f4 f4 | % 9
  ees4 ees4 ees4 | % 10
  a4 a4 f4 | % 11
  f4 f4 bes4 | % 12
  g4\< bes4 bes4 | % 13
  f4 f4 f4 \breathe | % 14
  f4 f4 f4 | % 15
  f4\! f4 f4 | % 16
  \break
  \key g \minor \mark \default bes4\f bes4 g4 | % 17
  g4 g4 ees4 | % 18
  g4 g4 g4 | % 19
  bes4 bes4 g4 \breathe | % 20
  f4\< f4 f4 | % 21
  g4 g4 g4 | % 22
  g4 g4 g4 | % 23
  fis4\! fis4 fis4 | % 24
  \break
  \mark \default g4\mf g4 bes4 | % 25
  fis4 fis4 fis4 \breathe | % 26
  a4 fis4 a4 | % 27
  g4 g4 g4 | % 28
  g4\> g4 bes4 | % 29
  a4 a4 f4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 | % 31
  bes4\!\mp bes4 bes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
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
  r4 c4-.\! r4 c4-. | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default f8\mf ges4 bes8 aes2 | % 17
  aes2 f4 ges4 | % 18
  ges4 f4 f2 \breathe | % 19
  f4 ges4 \tuplet 3/2 { f8 a8 bes8 } bes4 | % 20
  bes2.\< c'4 | % 21
  bes8. bes16 aes4 ges2 \breathe | % 22
  ges4 bes8 c'4 ees'4. | % 23
  c'8\! bes16 a16 bes4 des'2 | % 24
  \break
  \mark \default f2\f f2 \breathe | % 25
  aes2 ges2 | % 26
  ges2 bes2 | % 27
  a2 ges4 f4 \breathe | % 28
  f4\> ges4 bes2 | % 29
  bes1 | % 30
  a4^\markup { \italic "rit." } c'4 bes2 \breathe | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegretto" 4 = 96 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default d4-.\mp bes,4-. a,2 | % 9
  a,4-. bes,8.-. c16-. ees2 | % 10
  d4-. ees4-. d4. bes,8-. | % 11
  bes,2 g,4. a,8-. \breathe | % 12
  f,8-.\< f,4-. f,8-. f,2 | % 13
  f,4-. f,4-. f,4. g,8-. | % 14
  g,4-. f,8-. a,4-. bes,8-. d4-. | % 15
  ees4-.\! f4-. d4-. c4-. \breathe | % 16
  \break
  \mark \default d4-.\mf bes,4-. a,2 | % 17
  a,4-. bes,8.-. c16-. ees2 | % 18
  d4-. ees4-. d4. bes,8-. | % 19
  bes,2 g,4. a,8-. \breathe | % 20
  f,8-.\< f,4-. f,8-. f,2 | % 21
  f,4-. f,4-. f,4. g,8-. | % 22
  g,4-. f,8-. a,4-. bes,8-. d4-. | % 23
  ees4-.\! f4-. d4-. c4-. \breathe | % 24
  \break
  \mark \default d'4-.\f bes4-. a2 | % 25
  a4-. bes8.-. c'16-. ees'2 | % 26
  d'4-. ees'4-. d'4. bes8-. | % 27
  bes2 g4. a8-. \breathe | % 28
  bes2\> a4. g8-. | % 29
  g4-. f8.-. f16-. f2 | % 30
  f4-.^\markup { \italic "rit." } a4-. bes4-. c'8-. bes8-. | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Andante" 4 = 62 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default ees2--\mp ees2-- | % 9
  f1-- | % 10
  bes2-- \breathe g4 g4 | % 11
  aes4 aes4 aes4 aes4 | % 12
  aes1--\< \breathe | % 13
  aes2-- aes4 aes4 | % 14
  aes4 aes4 aes2-- | % 15
  aes2--\! \breathe aes4 aes4 | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 66 \mark \default f2--\f aes2-- | % 17
  bes4 bes4 bes2-- \breathe | % 18
  bes2-- bes4 bes4 | % 19
  aes4 aes4 aes4 aes4 | % 20
  f1--\< \breathe | % 21
  bes4 bes4 bes4 bes4 | % 22
  ges4 ges4 ges2-- | % 23
  ees2--\! \breathe ees4 ees4 | % 24
  \break
  \mark \default f4\mf f4 f4 f4 | % 25
  ees4 ees4 ees2-- \breathe | % 26
  ees2-- ees4 ees4 | % 27
  ges4 ges4 bes4 bes4 | % 28
  ges2--\> \breathe ges4 ges4 | % 29
  ees4 ees4 ees4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees2-- \breathe | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro moderato" 4 = 102 \mark \default d4--\mf d2-- d4-- | % 1
  d4-- d2-- d4-- | % 2
  d4-- d2-- d4-- | % 3
  d4-- d2-- d4-- \breathe | % 4
  c4-- c2-- c4-- | % 5
  bes,4-- bes,2-- bes,4-- | % 6
  a,4-- a,2-- a,4-- | % 7
  bes,4-- bes,2-- bes,4-- \breathe | % 8
  \break
  \key bes \major \mark \default f2--\mp f2-- | % 9
  f1-- | % 10
  g2-- g4 g4 | % 11
  ees4 ees4 g2-- \breathe | % 12
  a1--\< | % 13
  bes2-- g4 g4 | % 14
  bes4 g4 g2-- | % 15
  f2--\! f4 f4 | % 16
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
  \mark \default fis2--\f a2-- | % 25
  g1-- | % 26
  a2-- fis4 fis4 | % 27
  fis4 a4 a2-- \breathe | % 28
  g1--\> | % 29
  a2-- f4 f4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key aes \major \tempo "Allegretto" 4. = 38 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \mark \default ees4\mp ees4 ees4 ees4 ees4 ees4 | % 9
  f4 f4 bes4 bes4 bes4 f4 \breathe | % 10
  ees4 ees4 ees4 ees4 ees4 g4 | % 11
  aes4 aes4 aes4 aes4 aes4 ees4 \breathe | % 12
  f4\< f4 f4 f4 bes4 bes4 | % 13
  aes4 aes4 f4 f4 f4 f4 \breathe | % 14
  f4 f4 f4 f4 f4 f4 | % 15
  g4\! g4 g4 g4 g4 g4 \breathe | % 16
  \break
  \tempo "Più mosso" 4. = 41 \mark \default aes4\f aes4 aes4 f4 f4 f4 | % 17
  aes4 aes4 aes4 aes4 aes4 f4 \breathe | % 18
  f4 f4 f4 aes4 aes4 aes4 | % 19
  ees4 ees4 ees4 ees4 ees4 ees4 \breathe | % 20
  aes4\< aes4 aes4 f4 f4 f4 | % 21
  aes4 aes4 aes4 aes4 aes4 f4 \breathe | % 22
  f4 f4 f4 f4 f4 f4 | % 23
  g4\! g4 g4 g4 g4 g4 \breathe | % 24
  \break
  \mark \default ees4\mf ees4 ees4 ees4 ees4 ees4 | % 25
  ees4 ees4 ees4 ees4 ees4 g4 \breathe | % 26
  aes4 aes4 aes4 aes4 aes4 aes4 | % 27
  g4 g4 g4 bes4 bes4 bes4 \breathe | % 28
  aes4\> aes4 f4 aes4 aes4 f4 | % 29
  f4 f4 bes4 bes4 bes4 f4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g4 g4 g4 g4 | % 31
  ees4\!\mp ees4 ees4 ees4 ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 aes4-.\mp r4 aes4-. | % 9
  r4 aes4-. r4 aes4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 aes4-.\< r4 aes4-. | % 13
  r4 f4-. r4 f4-. | % 14
  r4 f4-. r4 f4-. | % 15
  r4 e4-.\! r4 e4-. | % 16
  \break
  \mark \default aes,4\mf g,4 aes,4. bes,8 | % 17
  \tuplet 3/2 { aes,4 bes,8 } g,4 f,2 | % 18
  f,4 g,8 aes,4 g,4. \breathe | % 19
  g,2 f,4. f,8 | % 20
  f,4\< aes,4 g,4 aes,8 aes,8 | % 21
  aes,2 \breathe c4 ees4 | % 22
  des8 f8 f4 ees2 | % 23
  e4\! c8 c16 bes,16 aes,2 \breathe | % 24
  \break
  \mark \default f,4\f aes,4 c4 bes,4 | % 25
  aes,2 aes,2 | % 26
  bes,4 aes,4 f,2 \breathe | % 27
  g,4 aes,4 c2 | % 28
  c1\> | % 29
  des4 ees4 ees2 \breathe | % 30
  e2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \major \tempo "Moderato waltz" 4 = 110 \mark \default r4 c4-.\mp c4-. | % 1
  r4 c4-. c4-. | % 2
  r4 c4-. c4-. | % 3
  r4 a,4-. a,4-. | % 4
  r4 a,4-. a,4-. | % 5
  r4 c4-. c4-. | % 6
  r4 bes,4-. bes,4-. | % 7
  r4 a,4-. a,4-. | % 8
  \break
  \key c \major \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 118 \mark \default a4\f a4 a4 | % 17
  g4 g4 g4 | % 18
  f4 f4 f4 | % 19
  bes4 g4 bes4 | % 20
  e4\< e4 e4 | % 21
  g4 g4 g4 \breathe | % 22
  f4 f4 f4 | % 23
  e4\! e4 e4 | % 24
  \break
  \mark \default f4\mf f4 f4 | % 25
  bes4 bes4 bes4 | % 26
  e4 e4 e4 | % 27
  a4 a4 a4 \breathe | % 28
  bes4\> bes4 bes4 | % 29
  g4 bes4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e4 | % 31
  a4\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 98 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g4-.\mp f4-. f8.-. f16-. f4-. | % 9
  f4-. g4-. \tuplet 3/2 { f8-. aes8-. bes8-. } c'4-. | % 10
  c'4-. d'4-. \tuplet 3/2 { c'8-. d'8-. ees'8-. } c'4-. | % 11
  c'16-. aes16-. g8-. f4-. aes2 \breathe | % 12
  bes4-.\< c'8-. bes4-. c'8-. bes4-. | % 13
  bes4-. c'8-. bes4-. d'8-. c'4-. | % 14
  c'16-. bes16-. c'8-. aes4-. c'2 | % 15
  c'4-.\! d'8-. c'8-. bes4-. g4-. \breathe | % 16
  \break
  \mark \default g4-.\mf f4-. f8.-. f16-. f4-. | % 17
  f4-. g4-. \tuplet 3/2 { f8-. aes8-. bes8-. } c'4-. | % 18
  c'4-. d'4-. \tuplet 3/2 { c'8-. d'8-. ees'8-. } c'4-. | % 19
  c'16-. aes16-. g8-. f4-. aes2 \breathe | % 20
  bes4-.\< c'8-. bes4-. c'8-. bes4-. | % 21
  bes4-. c'8-. bes4-. d'8-. c'4-. | % 22
  c'16-. bes16-. c'8-. aes4-. c'2 | % 23
  c'4-.\! d'8-. c'8-. bes4-. g4-. \breathe | % 24
  \break
  \mark \default g,4-.\f f,4-. f,8.-. f,16-. f,4-. | % 25
  f,4-. g,4-. \tuplet 3/2 { f,8-. aes,8-. bes,8-. } c4-. | % 26
  c4-. d4-. \tuplet 3/2 { c8-. d8-. ees8-. } c4-. | % 27
  c16-. aes,16-. g,8-. f,4-. aes,2 \breathe | % 28
  bes,2.\> aes,4-. | % 29
  \tuplet 3/2 { aes,8-. c8-. bes,8-. } c4-. d2 | % 30
  d4-.^\markup { \italic "rit." } f4-. g16-. f16-. d8-. ees4-. | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Maestoso" 2 = 54 \mark \default g4\f g4 g2 | % 1
  aes2. aes4 | % 2
  aes4 aes4 aes2 | % 3
  g2. g4 | % 4
  f4 f4 f2 \breathe | % 5
  ees2. ees4 | % 6
  d4 d4 d2 | % 7
  ees1 | % 8
  \break
  \mark \default ees4\mp ees4 ees4 ees4 | % 9
  f1-- \breathe | % 10
  g2-- g4 g4 | % 11
  f4 f4 aes2-- | % 12
  g2--\< g4 g4 | % 13
  aes2-- f4 aes4 | % 14
  g4 g4 g2-- \breathe | % 15
  g2--\! g4 g4 | % 16
  \break
  \tempo "Più mosso" 2 = 58 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default f2--\ff f2-- | % 25
  ees4 ees4 ees2-- | % 26
  ees2-- ees4 ees4 | % 27
  g4 g4 g4 g4 | % 28
  ees1--\> \breathe | % 29
  f2-- f4 f4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Adagio" 4 = 58 \mark \default r4 d2--\p d4-- | % 1
  r4 d2-- d4-- | % 2
  r4 ees2-- ees4-- | % 3
  r4 ees2-- ees4-- | % 4
  r4 f2-- f4-- | % 5
  r4 f2-- f4-- | % 6
  r4 ees2-- ees4-- | % 7
  r4 d2-- d4-- | % 8
  \break
  \key ees \major \mark \default g2--\mp g2-- | % 9
  f1-- \breathe | % 10
  ees2-- ees4 ees4 | % 11
  ees4 ees4 ees2-- | % 12
  g1--\< \breathe | % 13
  aes2-- aes4 aes4 | % 14
  aes4 aes4 aes2-- | % 15
  g2--\! \breathe g4 g4 | % 16
  \break
  \key bes \major \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default a4\mf a4 a4 a4 | % 25
  bes1-- | % 26
  f2-- \breathe f4 f4 | % 27
  f4 f4 a2-- | % 28
  bes1--\> \breathe | % 29
  g2-- ees4 ees4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp \breathe f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key c \major \tempo "Moderato" 4 = 62 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default c1~--\mp c4 | % 9
  c1~-- c4 \breathe | % 10
  c1~-- c4 | % 11
  b,1~-- b,4 \breathe | % 12
  c1~--\< c4 | % 13
  c1~-- c4 \breathe | % 14
  c1~-- c4 | % 15
  b,1~--\! b,4 \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default e8\mf d8 f4 d4 d2 | % 17
  e4. g8 a4 b2 \breathe | % 18
  a4 a8 c'16 b16 g4 f2 | % 19
  g2 e8 g16 f16 f4 e4 \breathe | % 20
  e4\< f4 g4 b8 a8 g4 | % 21
  a4 b4 c'4 b8 d'8 c'4 \breathe | % 22
  c'4 d'4 e'4 d'8 b8 a4 | % 23
  b2.\! c'2 \breathe | % 24
  \break
  \mark \default g2\f a2. | % 25
  a4 a4 g4 e2 \breathe | % 26
  f2. e2 | % 27
  g4 b4 c'4 b4 c'4 \breathe | % 28
  c'2\> b2. | % 29
  a2 f4 g4 b4 \breathe | % 30
  b2^\markup { \italic "rit." } c'2. | % 31
  c'1~\!\mp c'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Moderato" 4 = 94 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default des2\mp bes,8-. aes,8-. ges,4-. | % 9
  ges,8-. bes,4-. des4-. c4-. aes,8-. | % 10
  aes,8-. aes,8-. bes,16-. des16-. f16-. ees16-. des2 | % 11
  des16-. bes,16-. c16-. bes,16-. aes,4-. bes,2 \breathe | % 12
  f4-.\< ees8-. des8-. ees4-. des4-. | % 13
  des4-. f8.-. ees16-. f2 | % 14
  ees4-. ges8-. f4-. ees8-. des4-. | % 15
  des4-.\! c4-. bes,4-. c4-. \breathe | % 16
  \break
  \mark \default des2\mf bes,8-. aes,8-. ges,4-. | % 17
  ges,8-. bes,4-. des4-. c4-. aes,8-. | % 18
  aes,8-. aes,8-. bes,16-. des16-. f16-. ees16-. des2 | % 19
  des16-. bes,16-. c16-. bes,16-. aes,4-. bes,2 \breathe | % 20
  f4-.\< ees8-. des8-. ees4-. des4-. | % 21
  des4-. f8.-. ees16-. f2 | % 22
  ees4-. ges8-. f4-. ees8-. des4-. | % 23
  des4-.\! c4-. bes,4-. c4-. \breathe | % 24
  \break
  \mark \default des2\f bes,8-. aes,8-. ges,4-. | % 25
  ges,8-. bes,4-. des4-. c4-. aes,8-. | % 26
  aes,8-. aes,8-. bes,16-. des16-. f16-. ees16-. des2 | % 27
  des16-. bes,16-. c16-. bes,16-. aes,4-. bes,2 \breathe | % 28
  aes,8-.\> bes,4-. c8-. bes,2 | % 29
  bes,4-. ges,4-. bes,16-. c16-. ees8-. des4-. | % 30
  ees2^\markup { \italic "rit." } des2 | % 31
  des1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \minor \tempo "Adagio" 4 = 58 \mark \default r4 f2--\pp | % 1
  r4 f2-- | % 2
  r4 ges2-- | % 3
  r4 f2-- | % 4
  r4 ees2-- | % 5
  r4 des2-- | % 6
  r4 c2-- | % 7
  r4 des2-- | % 8
  \break
  \key des \major \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \key bes \minor \tempo "Più mosso" 4 = 62 \mark \default f4\mp f4 f4 | % 17
  f4 f4 f4 | % 18
  bes4 bes4 bes4 | % 19
  ges4 ges4 ges4 \breathe | % 20
  f4\< f4 f4 | % 21
  ees4 ees4 ees4 | % 22
  bes4 bes4 bes4 | % 23
  a4\! a4 a4 \breathe | % 24
  \break
  \mark \default a4\p a4 a4 | % 25
  bes4 bes4 bes4 | % 26
  bes4 bes4 bes4 | % 27
  a4 a4 a4 \breathe | % 28
  bes4\> ges4 ges4 | % 29
  aes4 aes4 aes4 | % 30
  a4^\markup { \italic "rit." } a4 a4 | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Tempo di valse" 4 = 110 \mark \default r4 c4-.\mp c4-. | % 1
  r4 des4-. des4-. | % 2
  r4 des4-. des4-. | % 3
  r4 c4-. c4-. | % 4
  r4 c4-. c4-. | % 5
  r4 des4-. des4-. | % 6
  r4 ees4-. ees4-. | % 7
  r4 c4-. c4-. | % 8
  \break
  \key des \major \mark \default aes4\mf aes4 f4 | % 9
  ees4 ees4 ees4 | % 10
  ees4 ees4 ges4 | % 11
  f4 f4 f4 | % 12
  f4\< bes4 bes4 \breathe | % 13
  bes4 bes4 bes4 | % 14
  aes4 aes4 aes4 | % 15
  f4\! f4 f4 | % 16
  \break
  \key aes \major \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default ees4 ees4 ees4 | % 25
  f4 f4 f4 | % 26
  aes4 aes4 f4 | % 27
  ees4 ees4 ees4 | % 28
  aes4\> aes4 f4 | % 29
  f4 f4 f4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g4 | % 31
  ees4\!\mp ees4 ees4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Allegretto" 4 = 94 \mark \default r4 f4-.\mf r4 f4-. | % 1
  r4 f4-. r4 f4-. | % 2
  r4 ees4-. r4 ees4-. | % 3
  r4 e4-. r4 e4-. | % 4
  r4 f4-. r4 f4-. | % 5
  r4 f4-. r4 f4-. | % 6
  r4 g4-. r4 g4-. | % 7
  r4 aes4-. r4 aes4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 94 \mark \default f4\mp f4 aes4 | % 9
  bes4 bes4 bes4 | % 10
  bes4 g4 bes4 | % 11
  bes4 bes4 g4 | % 12
  f4\< f4 aes4 \breathe | % 13
  g4 g4 e4 | % 14
  f4 f4 f4 | % 15
  e4\! e4 e4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 101 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default f2--\f aes2-- | % 25
  f1-- | % 26
  g2-- bes4 bes4 | % 27
  bes4 bes4 bes2-- \breathe | % 28
  f1--\> | % 29
  g2-- bes4 bes4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes2-- | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Andante" 4 = 68 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ees2.--\mp | % 9
  ees2.-- | % 10
  ees2.-- | % 11
  d2.-- \breathe | % 12
  ees2.--\< | % 13
  ees2.-- | % 14
  f2.-- | % 15
  d2.--\! \breathe | % 16
  \break
  \mark \default g,4\mf f,8 f,16 aes,16 aes,4 | % 17
  aes,4 \tuplet 3/2 { g,8 aes,8 bes,8 } aes,4 | % 18
  \tuplet 3/2 { g,4 bes,8 } c4 ees4 | % 19
  f2 \breathe ees4 | % 20
  ees4\< ees8 d8 c4 | % 21
  c2 bes,4 | % 22
  aes,8 c16 ees16 c4 d4 | % 23
  d8\! ees8 f4 g4 \breathe | % 24
  \break
  \mark \default bes,4\f c2 | % 25
  c2. | % 26
  c2 bes,4 | % 27
  bes,4 d4 ees4 \breathe | % 28
  ees4\> f4 ees4 | % 29
  ees4 d2 | % 30
  d2.^\markup { \italic "rit." } | % 31
  ees2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key g \major \tempo "Moderato" 4 = 62 \mark \default r4 b,2--\p b,2-- | % 1
  r4 b,2-- b,2-- | % 2
  r4 b,2-- b,2-- | % 3
  r4 c2-- c2-- | % 4
  r4 b,2-- b,2-- | % 5
  r4 b,2-- b,2-- | % 6
  r4 c2-- c2-- | % 7
  r4 b,2-- b,2-- | % 8
  \break
  \key d \major \mark \default R1*5/4 | % 9
  R1*5/4 | % 10
  R1*5/4 | % 11
  R1*5/4 | % 12
  R1*5/4 | % 13
  R1*5/4 | % 14
  R1*5/4 | % 15
  R1*5/4 | % 16
  \break
  \key g \major \tempo "Più mosso" 4 = 66 \mark \default g4\f g4 g4 g4 g4 | % 17
  a4 a4 a4 a4 a4 \breathe | % 18
  a4 a4 a4 a4 a4 | % 19
  a4 fis4 fis4 a4 fis4 \breathe | % 20
  g4\< g4 g4 g4 g4 | % 21
  e4 g4 e4 e4 e4 \breathe | % 22
  e4 e4 e4 e4 e4 | % 23
  fis4\! fis4 fis4 fis4 fis4 \breathe | % 24
  \break
  \mark \default g4\mf g4 g4 g4 g4 | % 25
  g4 e4 g4 g4 g4 \breathe | % 26
  fis4 fis4 fis4 fis4 fis4 | % 27
  g4 g4 g4 g4 g4 \breathe | % 28
  g4\> g4 e4 e4 e4 | % 29
  e4 e4 a4 e4 e4 \breathe | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 fis4 fis4 | % 31
  g4\!\mp g4 g4 g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ges \major \tempo "Moderato" 4 = 100 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default ges2\mp aes4. ges8-. | % 9
  aes4-. ges2. | % 10
  ges8-. ees16-. des16-. f8-. ges16-. f16-. aes2 | % 11
  aes4-. ces'4-. bes8.-. ces'16-. bes4-. \breathe | % 12
  bes,4-.\< ces8-. bes,16-. ces16-. aes,2 | % 13
  aes,16-. bes,16-. aes,8-. bes,4-. ces2 | % 14
  ces4-. bes,8.-. ces16-. bes,2 | % 15
  aes,4-.\! bes,4-. \tuplet 3/2 { des8-. ees8-. des8-. } f4-. \breathe | % 16
  \break
  \mark \default ges2\mf aes4. ges8-. | % 17
  aes4-. ges2. | % 18
  ges8-. ees16-. des16-. f8-. ges16-. f16-. aes2 | % 19
  aes4-. ces'4-. bes8.-. ces'16-. bes4-. \breathe | % 20
  bes,4-.\< ces8-. bes,16-. ces16-. aes,2 | % 21
  aes,16-. bes,16-. aes,8-. bes,4-. ces2 | % 22
  ces4-. bes,8.-. ces16-. bes,2 | % 23
  aes,4-.\! bes,4-. \tuplet 3/2 { des8-. ees8-. des8-. } f4-. \breathe | % 24
  \break
  \mark \default ges2\f aes4. ges8-. | % 25
  aes4-. ges2. | % 26
  ges8-. ees16-. des16-. f8-. ges16-. f16-. aes2 | % 27
  aes4-. ces'4-. bes8.-. ces'16-. bes4-. \breathe | % 28
  \tuplet 3/2 { bes4-.\> ges8-. } aes4-. bes2 | % 29
  ces'4-. bes4-. aes4. ces'8-. | % 30
  des'2^\markup { \italic "rit." } bes4. aes8-. | % 31
  ges1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Rock" 4 = 126 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ges4\mp ges4 ees4 ees4 | % 9
  ees4 ees4 ees2-- | % 10
  ees2-- ees4 ees4 | % 11
  aes4 aes4 aes4 aes4 | % 12
  ges2--\< bes4 bes4 \breathe | % 13
  aes4 aes4 aes4 aes4 | % 14
  bes4 bes4 bes2-- | % 15
  f2--\! f4 f4 | % 16
  \break
  \tempo "Più mosso" 4 = 136 \mark \default aes4\f aes4 f4 f4 | % 17
  f4 f4 f2-- \breathe | % 18
  ges2-- ees4 ees4 | % 19
  ees4 ees4 ees4 ees4 | % 20
  aes2--\< f4 f4 | % 21
  ees4 ees4 ees4 ees4 | % 22
  ees4 ees4 ees2-- | % 23
  f2--\! \breathe f4 f4 | % 24
  \break
  \mark \default f4\ff f4 f4 f4 | % 25
  ees1-- | % 26
  ees2-- ees4 ees4 | % 27
  f4 f4 f2-- | % 28
  ees2--\> ges4 ges4 \breathe | % 29
  f4 f4 aes4 aes4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes2-- | % 31
  ges2--\!\mp ges4 ges4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key c \minor \tempo "Andante" 4. = 36 \mark \default r4 g2--\pp g2-- g4-- | % 1
  r4 g2-- g2-- g4-- | % 2
  r4 g2-- g2-- g4-- | % 3
  r4 g2-- g2-- g4-- | % 4
  r4 ees2-- ees2-- ees4-- | % 5
  r4 ees2-- ees2-- ees4-- | % 6
  r4 d2-- d2-- d4-- | % 7
  r4 ees2-- ees2-- ees4-- | % 8
  \break
  \key ees \major \mark \default ees4\p ees4 ees4 ees4 ees4 aes4 \breathe | % 9
  f4 f4 f4 aes4 aes4 aes4 | % 10
  bes4 bes4 aes4 bes4 aes4 f4 \breathe | % 11
  ees4 ees4 ees4 g4 g4 g4 | % 12
  g4\< g4 g4 ees4 ees4 ees4 \breathe | % 13
  aes4 bes4 aes4 f4 f4 f4 | % 14
  ees4 ees4 ees4 g4 g4 g4 \breathe | % 15
  g4\! g4 g4 g4 g4 g4 | % 16
  \break
  \key c \minor \mark \default R1*12/8 | % 17
  R1*12/8 | % 18
  R1*12/8 | % 19
  R1*12/8 | % 20
  R1*12/8 | % 21
  R1*12/8 | % 22
  R1*12/8 | % 23
  R1*12/8 | % 24
  \break
  \mark \default f4 f4 f4 g4 g4 f4 | % 25
  ees4 ees4 ees4 ees4 ees4 ees4 \breathe | % 26
  g4 g4 g4 g4 g4 g4 | % 27
  g4 g4 g4 g4 g4 g4 \breathe | % 28
  ees4\> ees4 ees4 ees4 ees4 ees4 | % 29
  aes4 aes4 aes4 aes4 aes4 f4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g4 g4 g4 g4 | % 31
  g4\!\mp g4 g4 g4 g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Adagio" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 des4-.\mp r4 des4-. | % 9
  r4 des4-. r4 des4-. | % 10
  r4 des4-. r4 des4-. | % 11
  r4 ees4-. r4 ees4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 ges4-. r4 ges4-. | % 14
  r4 ges4-. r4 ges4-. | % 15
  r4 aes4-.\! r4 aes4-. | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default f2\mf \tuplet 3/2 { ges4 f8 } aes4 | % 17
  bes8 ges8 f4 f2 | % 18
  f4 aes16 bes16 aes16 bes16 c'4 des'4 \breathe | % 19
  c'4 aes16 ges16 f16 aes16 bes4 aes4 | % 20
  aes8\< c'16 c'16 des'4 des'2 | % 21
  des'8 bes4 aes8 ges2 \breathe | % 22
  ges4 aes4 bes8 c'16 ees'16 f'4 | % 23
  ees'4\! f'8 ees'8 f'4 des'4 | % 24
  \break
  \mark \default des1\f \breathe | % 25
  des1 | % 26
  des2 ees2 | % 27
  ees1 \breathe | % 28
  f2\> des2 | % 29
  des1 | % 30
  c1^\markup { \italic "rit." } \breathe | % 31
  des1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \minor \tempo "Allegro" 4 = 84 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default bes8-.\mp c'16-. aes16-. bes4-. ges2 | % 9
  ges4-. f4-. ges8-. f8-. aes4-. | % 10
  aes4-. bes8.-. des'16-. c'2 | % 11
  c'2 \breathe \tuplet 3/2 { des'4-. c'8-. } des'4-. | % 12
  f2\< f4-. aes4-. | % 13
  bes4-. des'4-. ees'4. des'8-. | % 14
  \tuplet 3/2 { c'4-. bes8-. } ges4-. aes2 \breathe | % 15
  a4-.\! bes4-. c'4-. bes4-. | % 16
  \break
  \mark \default bes8-.\mf c'16-. aes16-. bes4-. ges2 | % 17
  ges4-. f4-. ges8-. f8-. aes4-. | % 18
  aes4-. bes8.-. des'16-. c'2 \breathe | % 19
  c'2 \tuplet 3/2 { des'4-. c'8-. } des'4-. | % 20
  f2\< f4-. aes4-. | % 21
  bes4-. des'4-. ees'4. des'8-. | % 22
  \tuplet 3/2 { c'4-. bes8-. } ges4-. aes2 \breathe | % 23
  a4-.\! bes4-. c'4-. bes4-. | % 24
  \break
  \mark \default bes,8-.\f c16-. aes,16-. bes,4-. ges,2 | % 25
  ges,4-. f,4-. ges,8-. f,8-. aes,4-. | % 26
  aes,4-. bes,8.-. des16-. c2 \breathe | % 27
  c2 \tuplet 3/2 { des4-. c8-. } des4-. | % 28
  des4-.\> ees8-. f4-. ees8-. f4-. | % 29
  ees2 des4. f8-. | % 30
  f8-.^\markup { \italic "rit." } ges8-. bes16-. ges16-. ges16-. a16-. bes2 \breathe | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "The dotted rhythms bounce: play the short note short and light.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key bes \major \tempo "Allegretto" 4. = 72 \mark \default r8 d8-.\mf d8-. r8 d8-. d8-. | % 1
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 2
  r8 d8-. d8-. r8 d8-. d8-. | % 3
  r8 f8-. f8-. r8 f8-. f8-. | % 4
  r8 f8-. f8-. r8 f8-. f8-. | % 5
  r8 f8-. f8-. r8 f8-. f8-. | % 6
  r8 f8-. f8-. r8 f8-. f8-. | % 7
  r8 d8-. d8-. r8 d8-. d8-. | % 8
  \break
  \key f \major \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  R1*6/8 | % 16
  \break
  \key bes \major \tempo "Più mosso" 4. = 77 \mark \default f4\f f4 f4 | % 17
  a4 a4 a4 | % 18
  bes4 bes4 bes4 | % 19
  f4 f4 f4 | % 20
  a4\< a4 f4 | % 21
  ees4 ees4 ees4 \breathe | % 22
  bes4 bes4 g4 | % 23
  a4\! a4 a4 | % 24
  \break
  \mark \default f4\mf f4 f4 | % 25
  ees4 ees4 ees4 | % 26
  f4 f4 a4 | % 27
  a4 a4 a4 \breathe | % 28
  bes4\> bes4 g4 | % 29
  g4 ees4 ees4 | % 30
  a4^\markup { \italic "rit." } a4 a4 | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Andante" 4 = 70 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key des \major \mark \default aes2--\mp f2-- | % 9
  ges1-- | % 10
  ges2-- ges4 ges4 \breathe | % 11
  ees4 ees4 ees2-- | % 12
  aes1--\< | % 13
  aes2-- ges4 ges4 \breathe | % 14
  aes4 aes4 aes2-- | % 15
  f2--\! f4 f4 | % 16
  \break
  \key aes \major \mark \default ees2--\f ees2-- \breathe | % 17
  aes1-- | % 18
  ees2-- g4 g4 | % 19
  aes4 f4 f2-- \breathe | % 20
  ees2--\< ees4 ees4 | % 21
  f2-- f4 f4 | % 22
  f4 f4 f2-- \breathe | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default ees4\mf ees4 aes4 aes4 | % 25
  f4 f4 f2-- \breathe | % 26
  f2-- f4 f4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  aes1--\> \breathe | % 29
  bes2-- f4 f4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Bossa nova" 4 = 108 \mark \default r8 c8-.\mf r8 c8-. r8 c8-. r8 c8-. | % 1
  r8 des8-. r8 des8-. r4 des4-. | % 2
  r8 des8-. r8 des8-. r8 des8-. r8 des8-. | % 3
  r8 c8-. r8 c8-. r4 c4-. | % 4
  r8 c8-. r8 c8-. r8 c8-. r8 c8-. | % 5
  r8 des8-. r8 des8-. r4 des4-. | % 6
  r8 bes,8-. r8 bes,8-. r8 bes,8-. r8 bes,8-. | % 7
  r8 aes,8-. r8 aes,8-. r4 aes,4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 108 \mark \default f4\mp f4 aes4 | % 9
  ees4 ees4 ees4 | % 10
  g4 g4 bes4 | % 11
  bes4 bes4 bes4 | % 12
  f4\< f4 aes4 | % 13
  f4 f4 f4 \breathe | % 14
  f4 f4 f4 | % 15
  e4\! e4 e4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 116 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default f2--\f aes2-- | % 25
  f1-- | % 26
  e2-- g4 g4 | % 27
  e4 e4 g2-- | % 28
  f1--\> \breathe | % 29
  g2-- bes4 bes4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes2-- | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key c \major \tempo "Moderato" 4 = 56 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default g1~--\mp g4 | % 9
  a1~-- a4 \breathe | % 10
  a1~-- a4 | % 11
  g1~-- g4 \breathe | % 12
  g1~--\< g4 | % 13
  a1~-- a4 \breathe | % 14
  a1~-- a4 | % 15
  g1~--\! g4 \breathe | % 16
  \break
  \mark \default e,4\mf g,4 e,4 f,2 | % 17
  f,4 e,4 g,4 g,2 \breathe | % 18
  a,2 b,4 a,2 | % 19
  b,4 a,4 b,4 a,8 b,8 a,4 \breathe | % 20
  g,4\< e,8 g,4 f,8 g,2 | % 21
  a,2 b,4 b,4 d4 \breathe | % 22
  d2 e8 f16 d16 e4 f4 | % 23
  g2.\! e2 \breathe | % 24
  \break
  \mark \default g2.\f e2 | % 25
  f2 g4 a2 \breathe | % 26
  a2 f2. | % 27
  g2 a2. \breathe | % 28
  g4\> a4 b4 a2 | % 29
  a2. c'2 \breathe | % 30
  b2^\markup { \italic "rit." } c'2. | % 31
  c'1~\!\mp c'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Lento" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key des \major \mark \default aes4\p aes4 aes4 aes4 | % 9
  f1-- | % 10
  bes2-- \breathe bes4 bes4 | % 11
  bes4 bes4 ges2-- | % 12
  aes2--\< aes4 aes4 \breathe | % 13
  ees4 ees4 ees4 ees4 | % 14
  aes4 aes4 aes2-- | % 15
  f2--\! \breathe f4 f4 | % 16
  \break
  \key ges \major \tempo "Più mosso" 4 = 64 \mark \default ges2--\mp bes2-- | % 17
  ges1-- \breathe | % 18
  aes2-- f4 f4 | % 19
  aes4 aes4 f4 f4 | % 20
  bes2--\< \breathe ges4 ges4 | % 21
  ees2-- ges4 ees4 | % 22
  ees4 ees4 ees2-- \breathe | % 23
  f2--\! f4 f4 | % 24
  \break
  \mark \default ges4\p ges4 ges4 ges4 | % 25
  ges4 ges4 ges2-- \breathe | % 26
  ees2-- ees4 aes4 | % 27
  f4 f4 f4 aes4 | % 28
  ges2--\> \breathe ges4 bes4 | % 29
  aes4 aes4 aes4 ees4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Allegro" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees2\mp f2 | % 9
  f8-. ees16-. des16-. ees8-. des16-. ees16-. ges2 | % 10
  ges4-. aes4-. ges8.-. f16-. f4-. | % 11
  f4. ees8-. d2 \breathe | % 12
  bes,8-.\< ges,16-. f,16-. aes,4-. bes,2 | % 13
  aes,2 ges,2 | % 14
  ges,4-. aes,8.-. ces16-. des2 | % 15
  d2\! ees4-. f4-. \breathe | % 16
  \break
  \mark \default ees2\mf f2 | % 17
  f8-. ees16-. des16-. ees8-. des16-. ees16-. ges2 | % 18
  ges4-. aes4-. ges8.-. f16-. f4-. | % 19
  f4. ees8-. d2 \breathe | % 20
  bes,8-.\< ges,16-. f,16-. aes,4-. bes,2 | % 21
  aes,2 ges,2 | % 22
  ges,4-. aes,8.-. ces16-. des2 | % 23
  d2\! ees4-. f4-. \breathe | % 24
  \break
  \mark \default ees2\f f2 | % 25
  f8-. ees16-. des16-. ees8-. des16-. ees16-. ges2 | % 26
  ges4-. aes4-. ges8.-. f16-. f4-. | % 27
  f4. ees8-. d2 \breathe | % 28
  ees4-.\> des4-. ees2 | % 29
  ees4-. f8-. ges16-. f16-. des2 | % 30
  d8-.^\markup { \italic "rit." } ees4-. ces8-. ees2 | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key bes \major \tempo "Vivace" 4 = 106 \mark \default d4--\mf d2-- d4-- r4 | % 1
  ees4-- ees2-- ees4-- r4 | % 2
  f4-- f2-- f4-- r4 | % 3
  f4-- f2-- f4-- r4 | % 4
  f4-- f2-- f4-- r4 | % 5
  f4-- f2-- f4-- r4 | % 6
  ees4-- ees2-- ees4-- r4 | % 7
  d4-- d2-- d4-- r4 | % 8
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
  \tempo "Più mosso" 4 = 114 \mark \default ees4 ees4 f4 ees4 f4 | % 17
  f4 f4 bes4 bes4 bes4 | % 18
  g4 g4 g4 g4 g4 | % 19
  f4 f4 f4 f4 f4 \breathe | % 20
  ees4\< ees4 f4 f4 f4 | % 21
  f4 f4 bes4 bes4 bes4 | % 22
  ees4 ees4 g4 g4 g4 | % 23
  a4\! a4 a4 a4 a4 \breathe | % 24
  \break
  \mark \default f4\f f4 f4 f4 f4 | % 25
  f4 f4 a4 a4 a4 | % 26
  bes4 bes4 bes4 bes4 g4 | % 27
  a4 a4 a4 a4 a4 \breathe | % 28
  bes4\> bes4 bes4 g4 g4 | % 29
  g4 g4 ees4 ees4 ees4 | % 30
  a4^\markup { \italic "rit." } a4 a4 a4 a4 | % 31
  f4\!\mp f4 f4 f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "The dotted rhythms bounce: play the short note short and light.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key des \major \tempo "Jig tempo" 4. = 76 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key ges \major \mark \default ges4\mp ges4 ges4 | % 9
  ges4 ges4 ees4 | % 10
  ees4 ees4 ees4 | % 11
  f4 f4 aes4 | % 12
  ges4\< ges4 ges4 | % 13
  aes4 aes4 aes4 \breathe | % 14
  ges4 ges4 ges4 | % 15
  bes4\! bes4 bes4 | % 16
  \break
  \key des \major \mark \default ees4\f ees4 ees4 | % 17
  ees4 ees4 ges4 | % 18
  f4 f4 aes4 | % 19
  f4 f4 aes4 \breathe | % 20
  ges4\< ges4 ges4 | % 21
  ges4 ges4 bes4 | % 22
  ges4 ges4 ees4 | % 23
  ees4\! ees4 ees4 | % 24
  \break
  \mark \default aes4\mf aes4 f4 | % 25
  ees4 ges4 ges4 \breathe | % 26
  ees4 ees4 ees4 | % 27
  f4 f4 f4 | % 28
  ges4\> ges4 ges4 | % 29
  ees4 ees4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees4 | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \minor \tempo "Andante" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default des2.--\mp | % 9
  c2.-- | % 10
  des2.-- | % 11
  c2.-- \breathe | % 12
  des2.--\< | % 13
  bes,2.-- | % 14
  bes,2.-- | % 15
  c2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default des4\mf c8 bes,8 aes,4 | % 17
  aes,4 f,4. ges,8 | % 18
  ges,2. | % 19
  \tuplet 3/2 { a,4 c8 } bes,4 des4 \breathe | % 20
  des4\< ees4. f8 | % 21
  ees16 f16 ees16 f16 ees4 des4 | % 22
  des2. | % 23
  c2.\! \breathe | % 24
  \break
  \mark \default f2\f ees4 | % 25
  ees4 f2 | % 26
  ges4 aes4 f4 | % 27
  f2. \breathe | % 28
  f4\> des2 | % 29
  ees4 c4 ees4 | % 30
  c2^\markup { \italic "rit." } bes,4 | % 31
  bes,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g,4-.\mp f,8-. ees,8-. f,4-. ees,4-. | % 9
  ees,2 \tuplet 3/2 { ees,4-. ees,8-. } g,4-. | % 10
  aes,2 c4. d8-. | % 11
  d4-. \tuplet 3/2 { ees4-. f8-. } ees4-. d4-. \breathe | % 12
  ees16-.\< c16-. aes,16-. bes,16-. aes,4-. f,2 | % 13
  g,8-. bes,8-. c4-. ees2 | % 14
  ees4. c8-. ees4-. f4-. | % 15
  f8-.\! d8-. bes,8-. g,8-. f,2 \breathe | % 16
  \break
  \mark \default g,4-.\mf f,8-. ees,8-. f,4-. ees,4-. | % 17
  ees,2 \tuplet 3/2 { ees,4-. ees,8-. } g,4-. | % 18
  aes,2 c4. d8-. | % 19
  d4-. \tuplet 3/2 { ees4-. f8-. } ees4-. d4-. \breathe | % 20
  ees16-.\< c16-. aes,16-. bes,16-. aes,4-. f,2 | % 21
  g,8-. bes,8-. c4-. ees2 | % 22
  ees4. c8-. ees4-. f4-. | % 23
  f8-.\! d8-. bes,8-. g,8-. f,2 \breathe | % 24
  \break
  \mark \default g4-.\f f8-. ees8-. f4-. ees4-. | % 25
  ees2 \tuplet 3/2 { ees4-. ees8-. } g4-. | % 26
  aes2 c'4. d'8-. | % 27
  d'4-. \tuplet 3/2 { ees'4-. f'8-. } ees'4-. d'4-. \breathe | % 28
  \tuplet 3/2 { bes4-.\> aes8-. } bes4-. aes2 | % 29
  aes2 c'8-. aes8-. c'4-. | % 30
  d'4-.^\markup { \italic "rit." } c'8-. d'4-. c'8-. d'4-. | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Allegretto" 4 = 92 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key c \major \mark \default e4\mp e4 g4 g4 | % 9
  f1-- | % 10
  g2-- e4 e4 | % 11
  a4 a4 a2-- \breathe | % 12
  e2--\< g4 g4 | % 13
  g2-- g4 g4 | % 14
  f4 a4 a2-- | % 15
  e2--\! \breathe e4 e4 | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 99 \mark \default gis4\mf gis4 e4 e4 | % 17
  a1-- | % 18
  a2-- f4 f4 | % 19
  g4 g4 g2-- \breathe | % 20
  gis2--\< gis4 gis4 | % 21
  e2-- e4 e4 | % 22
  a4 f4 f2-- | % 23
  gis2--\! gis4 gis4 \breathe | % 24
  \break
  \mark \default e2--\f e2-- | % 25
  e1-- | % 26
  a2-- a4 a4 | % 27
  f4 f4 f2-- \breathe | % 28
  a1--\> | % 29
  g2-- g4 g4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \minor \tempo "Adagio" 4 = 54 \mark \default r4 des2--\pp | % 1
  r4 des2-- | % 2
  r4 ees2-- | % 3
  r4 ees2-- | % 4
  r4 f2-- | % 5
  r4 f2-- | % 6
  r4 ees2-- | % 7
  r4 des2-- | % 8
  \break
  \key des \major \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \key bes \minor \mark \default a4\mp a4 a4 | % 17
  bes4 bes4 bes4 | % 18
  bes4 bes4 bes4 \breathe | % 19
  a4 a4 a4 | % 20
  bes4\< bes4 bes4 | % 21
  bes4 bes4 bes4 \breathe | % 22
  bes4 ges4 ges4 | % 23
  a4\! a4 a4 | % 24
  \break
  \mark \default f4\p f4 bes4 \breathe | % 25
  bes4 bes4 bes4 | % 26
  a4 a4 a4 | % 27
  a4 a4 a4 \breathe | % 28
  bes4\> bes4 ges4 | % 29
  aes4 aes4 aes4 | % 30
  a4^\markup { \italic "rit." } a4 a4 \breathe | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Tempo di marcia" 4 = 102 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 102 \mark \default g4\f g4 g4 | % 9
  ees4 aes4 aes4 | % 10
  aes4 aes4 aes4 | % 11
  f4 bes4 bes4 | % 12
  bes4\< bes4 bes4 | % 13
  g4 ees4 g4 \breathe | % 14
  aes4 aes4 f4 | % 15
  f4\! f4 f4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 110 \mark \default f2-- f2-- | % 17
  g1-- | % 18
  f2-- aes4 aes4 \breathe | % 19
  bes4 bes4 bes2-- | % 20
  aes1--\< | % 21
  bes2-- g4 g4 | % 22
  aes4 aes4 f2-- | % 23
  f2--\! \breathe f4 f4 | % 24
  \break
  \mark \default ees2--\ff g2-- | % 25
  f4 f4 f2-- | % 26
  aes2-- f4 f4 | % 27
  ees4 ees4 ees4 ees4 \breathe | % 28
  ees2--\> aes4 aes4 | % 29
  f4 f4 aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes4-.\mp r4 bes4-. | % 9
  r4 aes4-. r4 aes4-. | % 10
  r4 ges4-. r4 ges4-. | % 11
  r4 des4-. r4 des4-. | % 12
  r4 ees4-.\< r4 ees4-. | % 13
  r4 des4-. r4 des4-. | % 14
  r4 ees4-. r4 ees4-. | % 15
  r4 des4-.\! r4 des4-. | % 16
  \break
  \mark \default bes,16\mf ces16 bes,16 aes,16 ges,4 aes,2 | % 17
  aes,8 aes,16 bes,16 des8 ces16 bes,16 aes,2 | % 18
  ges,2 \breathe bes,4. des8 | % 19
  des4 bes,4 ges,4 bes,8 ces8 | % 20
  ces2\< des4 ces4 | % 21
  bes,4. ces8 des4 ces4 \breathe | % 22
  ces4 des8. ees16 ees2 | % 23
  des2.\! ees4 | % 24
  \break
  \mark \default bes,2\f des2 \breathe | % 25
  des2 ees4 des4 | % 26
  ees2 des2 | % 27
  des2 ees2 \breathe | % 28
  ees2\> ges2 | % 29
  ges2 f2 | % 30
  f1^\markup { \italic "rit." } \breathe | % 31
  ges1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ees \minor \tempo "Allegro" 4. = 64 \mark \default r8 ees8-.\mf ees8-. r8 ees8-. ees8-. | % 1
  r8 d8-. d8-. r8 d8-. d8-. | % 2
  r8 d8-. d8-. r8 d8-. d8-. | % 3
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 4
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 5
  r8 f8-. f8-. r8 f8-. f8-. | % 6
  r8 aes8-. aes8-. r8 aes8-. aes8-. | % 7
  r8 ges8-. ges8-. r8 ges8-. ges8-. \breathe | % 8
  \break
  \key ges \major \mark \default ges4\mp ges4 ges4 | % 9
  aes4 aes4 aes4 | % 10
  f4 f4 f4 | % 11
  ges4 ges4 ges4 | % 12
  ges4\< ges4 ges4 | % 13
  ees4 ees4 ees4 \breathe | % 14
  ges4 ges4 ees4 | % 15
  bes4\! bes4 bes4 | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4. = 69 \mark \default R1*6/8 | % 17
  R1*6/8 | % 18
  R1*6/8 | % 19
  R1*6/8 | % 20
  R1*6/8 | % 21
  R1*6/8 | % 22
  R1*6/8 | % 23
  R1*6/8 | % 24
  \break
  \mark \default ees4\mf ees4 ees4 | % 25
  f4 f4 f4 | % 26
  f4 f4 f4 | % 27
  ees4 ees4 ees4 | % 28
  ees4\> ees4 ges4 | % 29
  f4 f4 aes4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes4 \breathe | % 31
  ges4\!\mp ges4 ges4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \major \tempo "Allegretto" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default d4-.\mp b,4-. g,8-. b,8-. g,4-. | % 9
  fis,4-. a,4-. g,4. e,8-. | % 10
  e,8-. fis,8-. g,8-. a,8-. b,2 | % 11
  a,4-. b,4-. c4-. e4-. | % 12
  b,4-.\< \tuplet 3/2 { c4-. d8-. } b,4-. d4-. \breathe | % 13
  d2 e4-. fis4-. | % 14
  e4-. fis8-. e4-. fis4. | % 15
  fis4-.\! fis8-. e4-. d8-. c4-. | % 16
  \break
  \mark \default d4-.\mf b,4-. g,8-. b,8-. g,4-. | % 17
  fis,4-. a,4-. g,4. e,8-. \breathe | % 18
  e,8-. fis,8-. g,8-. a,8-. b,2 | % 19
  a,4-. b,4-. c4-. e4-. | % 20
  b,4-.\< \tuplet 3/2 { c4-. d8-. } b,4-. d4-. | % 21
  d2 e4-. fis4-. | % 22
  e4-. fis8-. e4-. fis4. \breathe | % 23
  fis4-.\! fis8-. e4-. d8-. c4-. | % 24
  \break
  \mark \default d4-.\f b,4-. g,8-. b,8-. g,4-. | % 25
  fis,4-. a,4-. g,4. e,8-. | % 26
  e,8-. fis,8-. g,8-. a,8-. b,2 | % 27
  a,4-. b,4-. c4-. e4-. \breathe | % 28
  d4-.\> b,8-. a,8-. b,4-. g,4-. | % 29
  g,16-. e,16-. fis,16-. g,16-. a,4-. c2 | % 30
  d4-.^\markup { \italic "rit." } c8-. e4-. fis4. | % 31
  g1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \minor \tempo "Waltz" 4 = 128 \mark \default r4 g4-.\mp g4-. | % 1
  r4 a4-. a4-. | % 2
  r4 c'4-. c'4-. | % 3
  r4 c'4-. c'4-. | % 4
  r4 b4-. b4-. | % 5
  r4 b4-. b4-. | % 6
  r4 a4-. a4-. | % 7
  r4 g4-. g4-. | % 8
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
  \tempo "Più mosso" 4 = 138 \mark \default fis4\f fis4 fis4 | % 17
  g4 g4 g4 | % 18
  a4 fis4 fis4 | % 19
  dis4 dis4 dis4 | % 20
  g4\< g4 g4 | % 21
  fis4 dis4 fis4 | % 22
  e4 g4 g4 | % 23
  dis4\! dis4 dis4 | % 24
  \break
  \mark \default e4\mf g4 e4 \breathe | % 25
  g4 e4 e4 | % 26
  e4 e4 e4 | % 27
  g4 g4 e4 | % 28
  e4\> g4 g4 | % 29
  fis4 fis4 a4 | % 30
  a4^\markup { \italic "rit." } a4 a4 | % 31
  g4\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key aes \major \tempo "Andante" 4 = 100 \mark \default r4 ees4-.\mf | % 1
  r4 f4-. | % 2
  r4 f4-. | % 3
  r4 f4-. | % 4
  r4 aes4-. | % 5
  r4 bes4-. | % 6
  r4 g4-. | % 7
  r4 aes4-. | % 8
  \break
  \key des \major \mark \default R1*2/4 | % 9
  R1*2/4 | % 10
  R1*2/4 | % 11
  R1*2/4 | % 12
  R1*2/4 | % 13
  R1*2/4 | % 14
  R1*2/4 | % 15
  R1*2/4 | % 16
  \break
  \key aes \major \mark \default ees4 ees4 | % 17
  aes4 aes4 | % 18
  bes4 bes4 | % 19
  ees4 ees4 | % 20
  ees4\< ees4 | % 21
  f4 f4 | % 22
  f4 f4 | % 23
  g4\! g4 | % 24
  \break
  \mark \default ees4\f ees4 \breathe | % 25
  aes4 aes4 | % 26
  bes4 bes4 | % 27
  bes4 bes4 | % 28
  aes4\> f4 | % 29
  f4 f4 | % 30
  g4^\markup { \italic "rit." } g4 | % 31
  ees4\!\mp ees4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key c \minor \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default g,1~--\mp g,4 | % 9
  aes,1~-- aes,4 | % 10
  bes,1~-- bes,4 \breathe | % 11
  bes,1~-- bes,4 | % 12
  c1~--\< c4 | % 13
  c1~-- c4 \breathe | % 14
  b,1~-- b,4 | % 15
  b,1~--\! b,4 | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default ees4\mf ees8 f8 f4 aes2 \breathe | % 17
  aes4 g8 bes4 d'8 bes2 | % 18
  bes4. c'8 ees'4 c'4 aes4 | % 19
  g2 ees8 g16 f16 ees4 ees4 \breathe | % 20
  ees2\< g8 f16 f16 g4 ees4 | % 21
  f2. ees2 | % 22
  g2 g4 f8 ees8 g4 \breathe | % 23
  g4.\! f8 ees4 g4 ees4 | % 24
  \break
  \mark \default c2\f bes,2. | % 25
  aes,2 c4 bes,4 d4 \breathe | % 26
  d4 d4 ees4 f2 | % 27
  ees2 d4 ees4 c4 | % 28
  c4\> c4 c4 ees4 c4 \breathe | % 29
  c4 d4 ees4 d2 | % 30
  d2^\markup { \italic "rit." } c2. | % 31
  c1~\!\mp c4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Moderato" 4 = 96 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default f4.\mp ees8-. d2 | % 9
  d4-. c2. | % 10
  bes,2 c4. d8-. | % 11
  c4-. d4-. f8-. g8-. ees4-. | % 12
  bes,2\< \breathe c8-. d8-. ees4-. | % 13
  d4-. ees8-. d4-. ees4. | % 14
  ees8.-. ees16-. d4-. c2 | % 15
  \tuplet 3/2 { c4-.\! d8-. } ees4-. g2 | % 16
  \break
  \mark \default f4.\mf ees8-. d2 \breathe | % 17
  d4-. c2. | % 18
  bes,2 c4. d8-. | % 19
  c4-. d4-. f8-. g8-. ees4-. | % 20
  bes,2\< c8-. d8-. ees4-. | % 21
  d4-. ees8-. d4-. ees4. \breathe | % 22
  ees8.-. ees16-. d4-. c2 | % 23
  \tuplet 3/2 { c4-.\! d8-. } ees4-. g2 | % 24
  \break
  \mark \default f4.\f ees8-. d2 | % 25
  d4-. c2. | % 26
  bes,2 \breathe c4. d8-. | % 27
  c4-. d4-. f8-. g8-. ees4-. | % 28
  \tuplet 3/2 { d8-.\> bes,8-. d8-. } f4-. g2 | % 29
  g16-. a16-. bes8-. a4-. a2 | % 30
  a2^\markup { \italic "rit." } \tuplet 3/2 { g4-. ees8-. } c4-. \breathe | % 31
  bes,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Bossa nova" 4 = 110 \mark \default r8 f8-.\mf r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 ges8-. r8 ges8-. r8 ges8-. r8 ges8-. | % 3
  r8 aes8-. r8 aes8-. r4 aes4-. | % 4
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 5
  r8 c'8-. r8 c'8-. r4 c'4-. | % 6
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 7
  r8 des'8-. r8 des'8-. r4 des'4-. | % 8
  \break
  \key aes \major \mark \default f2--\mp f2-- | % 9
  ees4 ees4 ees2-- | % 10
  f2-- f4 f4 | % 11
  f4 f4 f4 aes4 | % 12
  f1--\< \breathe | % 13
  f4 f4 f4 bes4 | % 14
  aes4 f4 f2-- | % 15
  ees2--\! ees4 ees4 | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 118 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ees2--\f ees2-- | % 25
  f1-- | % 26
  ges2-- bes4 bes4 | % 27
  aes4 aes4 ges4 ges4 | % 28
  f1--\> | % 29
  ees2-- \breathe ges4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key bes \major \tempo "Allegretto" 4. = 72 \mark \default r8 d8-.\mf d8-. r8 d8-. d8-. | % 1
  r8 f8-. f8-. r8 f8-. f8-. | % 2
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 3
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 4
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 5
  r8 f8-. f8-. r8 f8-. f8-. | % 6
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 7
  r8 d8-. d8-. r8 d8-. d8-. | % 8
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
  \key bes \major \mark \default f4\f f4 f4 | % 17
  g4 g4 g4 | % 18
  a4 a4 a4 | % 19
  bes4 bes4 f4 | % 20
  g4\< g4 bes4 | % 21
  g4 g4 g4 | % 22
  ees4 ees4 g4 \breathe | % 23
  a4\! a4 a4 | % 24
  \break
  \mark \default a4\mf a4 f4 | % 25
  f4 f4 f4 | % 26
  f4 f4 a4 | % 27
  f4 f4 f4 | % 28
  bes4\> g4 g4 | % 29
  g4 ees4 ees4 \breathe | % 30
  a4^\markup { \italic "rit." } a4 a4 | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Medium swing" 4 = 112 \mark \default r4 c4-.\mf r4 c4-. | % 1
  c4.-- c8-. r2 | % 2
  r4 c4-. r4 c4-. | % 3
  c4.-- c8-. r2 | % 4
  r4 c4-. r4 c4-. | % 5
  c4.-- c8-. r2 | % 6
  r4 bes,4-. r4 bes,4-. | % 7
  a,4.-- a,8-. r2 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 112 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 120 \mark \default f2--\f f2-- | % 17
  a1-- | % 18
  bes2-- bes4 bes4 | % 19
  f4 a4 f2-- | % 20
  f1--\< | % 21
  a2-- \breathe f4 f4 | % 22
  bes4 bes4 g2-- | % 23
  e2--\! e4 e4 | % 24
  \break
  \mark \default f2--\mf f2-- | % 25
  e1-- | % 26
  a2-- a4 a4 \breathe | % 27
  g4 g4 e2-- | % 28
  f2--\> a4 a4 | % 29
  g4 g4 bes4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Andante" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default aes2.--\mp | % 9
  aes2.-- | % 10
  aes2.-- | % 11
  g2.-- \breathe | % 12
  aes2.--\< | % 13
  aes2.-- | % 14
  bes2.-- | % 15
  g2.--\! \breathe | % 16
  \break
  \mark \default aes8\mf bes4 c'4 bes8 | % 17
  aes4 bes8 des'16 bes16 aes4 | % 18
  aes4 g8. ees16 ees4 | % 19
  ees4. g8 bes4 \breathe | % 20
  c'4\< \tuplet 3/2 { des'8 ees'8 des'8 } c'4 | % 21
  des'8 bes8 g4 ees4 | % 22
  f4 ees4 g4 | % 23
  g4\! \tuplet 3/2 { f8 g8 aes8 } g4 \breathe | % 24
  \break
  \mark \default ees4\f f2 | % 25
  f2 ees4 | % 26
  f2. | % 27
  ees2 g4 \breathe | % 28
  aes2\> g4 | % 29
  aes2 bes4 | % 30
  bes4^\markup { \italic "rit." } c'4 aes4 | % 31
  aes2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key d \major \tempo "Moderato" 4 = 98 \mark \default r4 fis4-.\mf r4 fis4-. r4 | % 1
  r4 g4-. r4 g4-. r4 | % 2
  r4 fis4-. r4 fis4-. r4 | % 3
  r4 g4-. r4 g4-. r4 | % 4
  r4 a4-. r4 a4-. r4 | % 5
  r4 a4-. r4 a4-. r4 | % 6
  r4 g4-. r4 g4-. r4 | % 7
  r4 fis4-. r4 fis4-. r4 | % 8
  \break
  \key a \major \mark \default fis4\mp a4 fis4 fis4 fis4 | % 9
  e4 e4 e4 e4 e4 | % 10
  e4 gis4 gis4 gis4 gis4 | % 11
  gis4 gis4 gis4 gis4 gis4 \breathe | % 12
  a4\< fis4 fis4 a4 a4 | % 13
  fis4 fis4 a4 fis4 a4 | % 14
  a4 fis4 fis4 fis4 fis4 | % 15
  e4\! e4 e4 e4 e4 | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 105 \mark \default R1*5/4 | % 17
  R1*5/4 | % 18
  R1*5/4 | % 19
  R1*5/4 | % 20
  R1*5/4 | % 21
  R1*5/4 | % 22
  R1*5/4 | % 23
  R1*5/4 | % 24
  \break
  \mark \default fis4\f fis4 fis4 fis4 fis4 | % 25
  fis4 fis4 fis4 fis4 fis4 | % 26
  g4 e4 e4 g4 g4 | % 27
  e4 e4 g4 g4 g4 \breathe | % 28
  fis4\> fis4 fis4 fis4 fis4 | % 29
  e4 e4 e4 g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e4 e4 e4 | % 31
  fis4\!\mp fis4 fis4 fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default d8-.\mp b,8-. a,4-. cis2 | % 9
  cis2 d2 | % 10
  d8-. fis8-. a8-. fis8-. g2 | % 11
  fis4-. e4-. cis2 \breathe | % 12
  d4-.\< cis8-. b,8-. a,4-. b,4-. | % 13
  cis16-. d16-. e16-. fis16-. e4-. d2 | % 14
  d4-. cis4-. b,8-. cis16-. d16-. cis4-. | % 15
  cis4-.\! cis4-. d2 \breathe | % 16
  \break
  \mark \default d8-.\mf b,8-. a,4-. cis2 | % 17
  cis2 d2 | % 18
  d8-. fis8-. a8-. fis8-. g2 | % 19
  fis4-. e4-. cis2 \breathe | % 20
  d4-.\< cis8-. b,8-. a,4-. b,4-. | % 21
  cis16-. d16-. e16-. fis16-. e4-. d2 | % 22
  d4-. cis4-. b,8-. cis16-. d16-. cis4-. | % 23
  cis4-.\! cis4-. d2 \breathe | % 24
  \break
  \mark \default d8-.\f b,8-. a,4-. cis2 | % 25
  cis2 d2 | % 26
  d8-. fis8-. a8-. fis8-. g2 | % 27
  fis4-. e4-. cis2 \breathe | % 28
  b,4-.\> cis8.-. b,16-. a,2 | % 29
  b,16-. a,16-. cis8-. d4-. cis2 | % 30
  cis8-.^\markup { \italic "rit." } b,8-. g,16-. b,16-. d16-. d16-. b,2 | % 31
  b,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key des \major \tempo "Adagio" 4 = 62 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default ees4\mp ees4 ees4 ees4 | % 9
  f1-- | % 10
  ees2-- ees4 ees4 \breathe | % 11
  ees4 ees4 ees2-- | % 12
  f2--\< f4 f4 | % 13
  ges4 ges4 ges4 ges4 \breathe | % 14
  ges4 ees4 ees2-- | % 15
  ees2--\! ees4 ees4 | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default f4\f bes4 bes4 bes4 \breathe | % 17
  bes4 bes4 bes2-- | % 18
  aes2-- aes4 aes4 | % 19
  aes4 aes4 aes4 aes4 \breathe | % 20
  f2--\< bes4 bes4 | % 21
  bes4 bes4 bes4 bes4 | % 22
  ges4 ees4 ees2-- \breathe | % 23
  ees2--\! ees4 ees4 | % 24
  \break
  \mark \default f4\mf f4 f4 f4 | % 25
  ees1-- \breathe | % 26
  f2-- bes4 bes4 | % 27
  ges4 ges4 ges2-- | % 28
  f2--\> f4 f4 \breathe | % 29
  ees4 ges4 ges4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Rhumba" 4 = 116 \mark \default r8 bes8-.\mf r8 bes8-. r8 bes8-. r8 bes8-. | % 1
  r8 bes8-. r8 bes8-. r4 bes4-. | % 2
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 3
  r8 a8-. r8 a8-. r4 a4-. | % 4
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 5
  r8 g8-. r8 g8-. r4 g4-. | % 6
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 7
  r8 bes8-. r8 bes8-. r4 bes4-. | % 8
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
  \key g \minor \mark \default g2-- bes2-- | % 17
  bes1-- | % 18
  g2-- g4 ees4 | % 19
  a4 a4 fis2-- | % 20
  g1--\< | % 21
  bes2-- \breathe g4 g4 | % 22
  g4 g4 g2-- | % 23
  fis2--\! fis4 fis4 | % 24
  \break
  \mark \default bes4\f bes4 bes4 bes4 | % 25
  g4 g4 bes2-- | % 26
  a2-- a4 a4 \breathe | % 27
  fis4 fis4 a4 a4 | % 28
  g2--\> bes4 bes4 | % 29
  a4 a4 f4 f4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 g4-.\mp r4 g4-. | % 9
  r4 f4-. r4 f4-. | % 10
  r4 ees4-. r4 ees4-. | % 11
  r4 d4-. r4 d4-. | % 12
  r4 ees4-.\< r4 ees4-. | % 13
  r4 ees4-. r4 ees4-. | % 14
  r4 ees4-. r4 ees4-. | % 15
  r4 d4-.\! r4 d4-. | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default g4\mf ees8 ees4 ees4. | % 17
  f4 g4 f16 ees16 ees8 g4 | % 18
  g4 aes4 bes2 | % 19
  bes8. c'16 aes4 f2 \breathe | % 20
  ees4\< g8 g4 f4. | % 21
  ees2 \tuplet 3/2 { ees4 ees8 } ees4 | % 22
  ees4. f8 g2 | % 23
  f4\! aes8 aes4 g4. \breathe | % 24
  \break
  \mark \default ees1\f | % 25
  f2 g2 | % 26
  g2 aes2 | % 27
  g2 \breathe g2 | % 28
  ees2\> ees2 | % 29
  ees4 ees4 f4 aes4 | % 30
  bes2^\markup { \italic "rit." } c'4 ees'4 \breathe | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Allegro" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default des8-.\mp ees8-. ces4-. ees2 | % 9
  ees4-. des4-. ees8-. f16-. ges16-. f4-. | % 10
  f4. des8-. f4-. aes4-. | % 11
  ges2 f4-. ees4-. \breathe | % 12
  des4-.\< ces4-. ces8.-. bes,16-. ces4-. | % 13
  ces4-. des8.-. ees16-. des2 | % 14
  des4-. f8.-. f16-. ees2 | % 15
  ees4-.\! f4-. \tuplet 3/2 { ees8-. ces8-. ees8-. } f4-. \breathe | % 16
  \break
  \mark \default des8-.\mf ees8-. ces4-. ees2 | % 17
  ees4-. des4-. ees8-. f16-. ges16-. f4-. | % 18
  f4. des8-. f4-. aes4-. | % 19
  ges2 f4-. ees4-. \breathe | % 20
  des4-.\< ces4-. ces8.-. bes,16-. ces4-. | % 21
  ces4-. des8.-. ees16-. des2 | % 22
  des4-. f8.-. f16-. ees2 | % 23
  ees4-.\! f4-. \tuplet 3/2 { ees8-. ces8-. ees8-. } f4-. \breathe | % 24
  \break
  \mark \default des8-.\f ees8-. ces4-. ees2 | % 25
  ees4-. des4-. ees8-. f16-. ges16-. f4-. | % 26
  f4. des8-. f4-. aes4-. | % 27
  ges2 f4-. ees4-. \breathe | % 28
  des4-.\> bes,8-. ces16-. des16-. ees2 | % 29
  ees2 f4. ees8-. | % 30
  f4-.^\markup { \italic "rit." } ges8-. aes16-. ges16-. aes2 | % 31
  ges1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Tempo di marcia" 4 = 110 \mark \default r4 bes,4-.\mf r4 bes,4-. | % 1
  r4 bes,4-. r4 bes,4-. | % 2
  r4 ces4-. r4 ces4-. | % 3
  r4 ces4-. r4 ces4-. | % 4
  r4 d4-. r4 d4-. | % 5
  r4 bes,4-. r4 bes,4-. | % 6
  r4 aes,4-. r4 aes,4-. | % 7
  r4 ges,4-. r4 ges,4-. | % 8
  \break
  \key ges \major \mark \default ges2--\f bes2-- | % 9
  bes1-- | % 10
  ees2-- ges4 ees4 | % 11
  ges4 ges4 ees4 ees4 | % 12
  ees1--\< \breathe | % 13
  aes2-- f4 f4 | % 14
  ges4 ges4 ges2-- | % 15
  bes2--\! bes4 bes4 | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4 = 118 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ees2--\ff ees2-- | % 25
  f1-- | % 26
  ges2-- ges4 ges4 | % 27
  f4 f4 f2-- | % 28
  ees1--\> | % 29
  f2-- \breathe aes4 aes4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes2-- | % 31
  ges2--\!\mp ges4 ges4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \major \tempo "Allegretto" 4 = 98 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key c \major \mark \default e4\mp e4 e4 e4 | % 9
  g1-- | % 10
  g2-- f4 f4 | % 11
  f4 f4 a2-- | % 12
  f2--\< \breathe g4 g4 | % 13
  e4 e4 e4 e4 | % 14
  f4 f4 a2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \key g \major \mark \default fis2--\mf fis2-- \breathe | % 17
  e4 e4 g2-- | % 18
  g2-- g4 g4 | % 19
  fis4 fis4 fis4 fis4 | % 20
  e1--\< | % 21
  g4 g4 g4 g4 \breathe | % 22
  a4 a4 a2-- | % 23
  fis2--\! fis4 fis4 | % 24
  \break
  \mark \default fis4\f fis4 a4 a4 | % 25
  g1-- | % 26
  a2-- \breathe fis4 fis4 | % 27
  fis4 fis4 a2-- | % 28
  g1--\> | % 29
  a2-- e4 e4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- \breathe | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Allegro maestoso" 2 = 52 \mark \default des4\f des4 des2 | % 1
  des4 des4 des2 | % 2
  ees4 ees4 ees2 | % 3
  des4 des4 des2 | % 4
  c4 c4 c2 \breathe | % 5
  bes,2 bes,2 | % 6
  c4 c4 c2 | % 7
  des1 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 52 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 2 = 56 \mark \default f2-- aes2-- | % 17
  bes4 bes4 bes2-- | % 18
  bes2-- bes4 bes4 | % 19
  ges4 ees4 ges2-- | % 20
  aes1--\< \breathe | % 21
  f2-- f4 f4 | % 22
  ges4 ges4 ees2-- | % 23
  ees2--\! ees4 ees4 | % 24
  \break
  \mark \default ees2--\ff ees2-- | % 25
  f4 f4 f2-- \breathe | % 26
  ges2-- bes4 bes4 | % 27
  bes4 bes4 bes2-- | % 28
  ges1--\> | % 29
  ees2-- ges4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees2-- \breathe | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key fis \minor \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default a1~--\mp a4 | % 9
  a1~-- a4 | % 10
  b1~-- b4 \breathe | % 11
  gis1~-- gis4 | % 12
  a1~--\< a4 | % 13
  a1~-- a4 \breathe | % 14
  b1~-- b4 | % 15
  gis1~--\! gis4 | % 16
  \break
  \mark \default a4\mf gis4 a4 b8 d'8 cis'4 \breathe | % 17
  d'4 cis'4 b4 a2 | % 18
  b8 a8 b4 a4 gis2 | % 19
  gis4 fis4 gis4 a8 gis8 a4 \breathe | % 20
  a4\< gis8 b16 gis16 e4 a2 | % 21
  a2. fis2 | % 22
  fis4. a8 b4 cis'4 b4 \breathe | % 23
  cis'2\! d'4 eis'2 | % 24
  \break
  \mark \default a,4\f b,4 cis4 d4 cis4 | % 25
  d2 \breathe cis4 d4 cis4 | % 26
  d2. e2 | % 27
  eis2 d2. \breathe | % 28
  cis2\> a,4 b,4 b,4 | % 29
  a,2 a,4 gis,2 | % 30
  gis,4^\markup { \italic "rit." } b,4 d4 d4 fis4 \breathe | % 31
  fis1~\!\mp fis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Latin groove" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key bes \major \mark \default f2--\mp f2-- | % 9
  bes1-- | % 10
  a2-- a4 a4 | % 11
  bes4 bes4 f2-- | % 12
  a1--\< \breathe | % 13
  bes2-- f4 f4 | % 14
  f4 f4 f2-- | % 15
  f2--\! f4 f4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 120 \mark \default ees2--\mf ees2-- | % 17
  ees1-- | % 18
  g2-- \breathe g4 g4 | % 19
  g4 g4 g2-- | % 20
  bes1--\< | % 21
  aes2-- aes4 aes4 | % 22
  aes4 aes4 aes2-- | % 23
  f2--\! f4 f4 \breathe | % 24
  \break
  \mark \default ees2--\f ees2-- | % 25
  aes4 aes4 aes2-- | % 26
  f2-- f4 f4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  ees1--\> | % 29
  f2-- \breathe f4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ges \major \tempo "Allegro" 4 = 84 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default ges2\mp f4-. ges4-. | % 9
  ges8-. ges4-. f4-. ees4-. ges8-. | % 10
  ges4-. ges4-. f2 | % 11
  f4-. aes2. \breathe | % 12
  des4-.\< bes,8.-. des16-. ees2 | % 13
  ees8-. f4-. aes8-. ges2 | % 14
  ges4-. aes4-. f4-. ges4-. | % 15
  f4-.\! ees4-. f4-. aes8-. ges8-. \breathe | % 16
  \break
  \mark \default ges2\mf f4-. ges4-. | % 17
  ges8-. ges4-. f4-. ees4-. ges8-. | % 18
  ges4-. ges4-. f2 | % 19
  f4-. aes2. \breathe | % 20
  des4-.\< bes,8.-. des16-. ees2 | % 21
  ees8-. f4-. aes8-. ges2 | % 22
  ges4-. aes4-. f4-. ges4-. | % 23
  f4-.\! ees4-. f4-. aes8-. ges8-. \breathe | % 24
  \break
  \mark \default ges2\f f4-. ges4-. | % 25
  ges8-. ges4-. f4-. ees4-. ges8-. | % 26
  ges4-. ges4-. f2 | % 27
  f4-. aes2. \breathe | % 28
  ges4-.\> f8-. ges8-. aes4-. bes4-. | % 29
  ces'4. aes8-. f2 | % 30
  f8-.^\markup { \italic "rit." } ees4-. ees8-. f2 | % 31
  ges1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Listen so no one sticks out: the tune should float and everyone else should support." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key e \major \tempo "Andante" 4. = 36 \mark \default r4 e2--\pp e2-- e4-- | % 1
  r4 e2-- e2-- e4-- | % 2
  r4 e2-- e2-- e4-- | % 3
  r4 fis2-- fis2-- fis4-- | % 4
  r4 fis2-- fis2-- fis4-- | % 5
  r4 e2-- e2-- e4-- | % 6
  r4 dis2-- dis2-- dis4-- | % 7
  r4 e2-- e2-- e4-- | % 8
  \break
  \mark \default e4\p e4 e4 e4 e4 e4 \breathe | % 9
  e4 e4 e4 e4 e4 e4 | % 10
  e4 e4 e4 fis4 fis4 a4 \breathe | % 11
  fis4 fis4 fis4 dis4 dis4 fis4 | % 12
  e4\< e4 e4 e4 e4 e4 \breathe | % 13
  fis4 fis4 dis4 fis4 fis4 fis4 | % 14
  e4 e4 e4 e4 e4 e4 \breathe | % 15
  dis4\! dis4 dis4 dis4 dis4 dis4 | % 16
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
  \mark \default e4 e4 e4 e4 e4 e4 | % 25
  gis4 gis4 e4 gis4 gis4 gis4 \breathe | % 26
  fis4 fis4 fis4 dis4 dis4 fis4 | % 27
  e4 e4 e4 e4 e4 e4 \breathe | % 28
  e4\> e4 e4 a4 a4 a4 | % 29
  fis4 fis4 fis4 a4 a4 a4 \breathe | % 30
  dis4^\markup { \italic "rit." } dis4 dis4 dis4 dis4 dis4 | % 31
  gis4\!\mp gis4 gis4 gis4 gis4 gis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "March" 4 = 106 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \key ees \major \mark \default g2--\f bes2-- | % 9
  bes1-- | % 10
  bes2-- bes4 bes4 | % 11
  aes4 aes4 aes2-- | % 12
  f1--\< \breathe | % 13
  f2-- f4 f4 | % 14
  ees4 ees4 ees2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \key bes \major \mark \default f2-- f2-- | % 17
  a4 a4 f2-- \breathe | % 18
  f2-- f4 f4 | % 19
  ees4 g4 g4 g4 | % 20
  g1--\< | % 21
  f4 a4 a4 a4 | % 22
  bes4 g4 g2-- \breathe | % 23
  a2--\! a4 a4 | % 24
  \break
  \mark \default a2--\ff a2-- | % 25
  bes4 bes4 bes2-- | % 26
  g2-- ees4 ees4 | % 27
  ees4 ees4 f4 f4 \breathe | % 28
  bes1--\> | % 29
  g2-- g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Andante" 4 = 76 \mark \default R1*3/4 | % 1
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
  a2.-- | % 12
  a2.--\< \breathe | % 13
  bes2.-- | % 14
  bes2.-- | % 15
  cis'2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 82 \mark \default d'4\mf bes8 c'4 a8 | % 17
  g4 f8 g4 e8 \breathe | % 18
  f2 g8 f8 | % 19
  e4 e4 e8 e8 | % 20
  f4\< e8 f16 g16 f4 | % 21
  g4 f8 a8 c'4 | % 22
  d'2 c'4 \breathe | % 23
  cis'4\! d'8 e'8 d'4 | % 24
  \break
  \mark \default f4\f e4 e4 | % 25
  e4 e4 f4 | % 26
  f4 e2 | % 27
  e2. \breathe | % 28
  f4\> g2 | % 29
  g2. | % 30
  a4^\markup { \italic "rit." } bes4 d'4 | % 31
  d'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \major \tempo "Allegretto" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default e4-.\mp d4-. e16-. cis16-. d8-. e4-. | % 9
  e4-. gis8.-. fis16-. e2 | % 10
  d4-. fis4-. gis8-. fis16-. e16-. fis4-. | % 11
  e4-. d2. | % 12
  a,4.\< b,8-. a,4-. fis,4-. \breathe | % 13
  e,4-. gis,4-. \tuplet 3/2 { a,8-. cis8-. d8-. } e4-. | % 14
  \tuplet 3/2 { fis4-. d8-. } b,4-. cis2 | % 15
  \tuplet 3/2 { b,4-.\! a,8-. } cis4-. e2 | % 16
  \break
  \mark \default e4-.\mf d4-. e16-. cis16-. d8-. e4-. | % 17
  e4-. gis8.-. fis16-. e2 \breathe | % 18
  d4-. fis4-. gis8-. fis16-. e16-. fis4-. | % 19
  e4-. d2. | % 20
  a,4.\< b,8-. a,4-. fis,4-. | % 21
  e,4-. gis,4-. \tuplet 3/2 { a,8-. cis8-. d8-. } e4-. | % 22
  \tuplet 3/2 { fis4-. d8-. } b,4-. cis2 \breathe | % 23
  \tuplet 3/2 { b,4-.\! a,8-. } cis4-. e2 | % 24
  \break
  \mark \default e4-.\f d4-. e16-. cis16-. d8-. e4-. | % 25
  e4-. gis8.-. fis16-. e2 | % 26
  d4-. fis4-. gis8-. fis16-. e16-. fis4-. | % 27
  e4-. d2. \breathe | % 28
  cis4-.\> d4-. cis4-. b,8-. d8-. | % 29
  d4. b,8-. cis4-. e4-. | % 30
  e4-.^\markup { \italic "rit." } gis8.-. e16-. gis2 | % 31
  a1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Medium swing" 4 = 114 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key ges \major \mark \default ges2--\mp bes2-- | % 9
  bes1-- | % 10
  ees2-- ees4 ees4 | % 11
  aes4 f4 aes2-- | % 12
  ges1--\< \breathe | % 13
  aes2-- ees4 ees4 | % 14
  ges4 ges4 ees2-- | % 15
  bes2--\! bes4 bes4 | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4 = 123 \mark \default f2--\f f2-- | % 17
  ges1-- | % 18
  ges2-- \breathe ees4 ges4 | % 19
  aes4 aes4 aes2-- | % 20
  bes1--\< | % 21
  ges2-- ges4 ees4 | % 22
  ees4 ees4 aes2-- | % 23
  f2--\! f4 f4 \breathe | % 24
  \break
  \mark \default ees2--\mf ges2-- | % 25
  ges1-- | % 26
  f2-- f4 f4 | % 27
  aes4 bes4 aes2-- | % 28
  ees1--\> | % 29
  f2-- \breathe f4 aes4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes2-- | % 31
  ges2--\!\mp ges4 ges4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \major \tempo "Bossa nova" 4 = 116 \mark \default r8 dis8-.\mf r8 dis8-. r8 dis8-. r8 dis8-. | % 1
  r8 e8-. r8 e8-. r4 e4-. | % 2
  r8 dis8-. r8 dis8-. r8 dis8-. r8 dis8-. | % 3
  r8 e8-. r8 e8-. r4 e4-. | % 4
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 5
  r8 dis8-. r8 dis8-. r4 dis4-. | % 6
  r8 cis8-. r8 cis8-. r8 cis8-. r8 cis8-. | % 7
  r8 dis8-. r8 dis8-. r4 dis4-. | % 8
  \break
  \key e \major \mark \default e2--\mp e2-- | % 9
  a1-- | % 10
  dis2-- dis4 fis4 | % 11
  fis4 fis4 fis2-- | % 12
  e1--\< \breathe | % 13
  e2-- e4 e4 | % 14
  e4 e4 e2-- | % 15
  gis2--\! gis4 gis4 | % 16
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
  \mark \default ais2--\f ais2-- | % 25
  dis1-- | % 26
  dis2-- dis4 dis4 | % 27
  fis4 fis4 fis2-- | % 28
  dis1--\> | % 29
  gis2-- \breathe gis4 gis4 | % 30
  ais4^\markup { \italic "rit." } ais4 ais2-- | % 31
  dis2--\!\mp dis4 dis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Straight eighths" 4 = 128 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 128 \mark \default dis4\mp dis4 dis4 | % 9
  e4 e4 e4 | % 10
  a4 a4 a4 | % 11
  gis4 fis4 fis4 | % 12
  e4\< e4 e4 | % 13
  fis4 fis4 fis4 | % 14
  gis4 gis4 gis4 | % 15
  dis4\! dis4 dis4 \breathe | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 138 \mark \default e4\f e4 e4 e4 | % 17
  a1-- | % 18
  gis2-- gis4 gis4 | % 19
  fis4 gis4 fis2-- | % 20
  gis2--\< gis4 gis4 | % 21
  a2-- a4 a4 | % 22
  fis4 fis4 fis2-- \breathe | % 23
  dis2--\! dis4 dis4 | % 24
  \break
  \mark \default dis4\ff dis4 dis4 dis4 | % 25
  e1-- | % 26
  a2-- a4 a4 | % 27
  gis4 gis4 gis2-- | % 28
  e2--\> e4 e4 | % 29
  dis4 dis4 dis4 fis4 \breathe | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes,4-.\mp r4 bes,4-. | % 9
  r4 ces4-. r4 ces4-. | % 10
  r4 des4-. r4 des4-. | % 11
  r4 des4-. r4 des4-. | % 12
  r4 ees4-.\< r4 ees4-. | % 13
  r4 ees4-. r4 ees4-. | % 14
  r4 f4-. r4 f4-. | % 15
  r4 f4-.\! r4 f4-. | % 16
  \break
  \mark \default ees8\mf f16 aes16 ges4 ees2 | % 17
  ees16 f16 f8 ees4 ees2 | % 18
  f2. \breathe ges4 | % 19
  ges16 aes16 aes16 ges16 f4 ees2 | % 20
  ees8\< ees8 ees4 ees2 | % 21
  ees4 ees16 ees16 ees16 ees16 ges4 aes4 \breathe | % 22
  bes4 d'4 bes16 aes16 aes8 f4 | % 23
  f8\! ges8 ges8 ees8 f2 | % 24
  \break
  \mark \default bes,2\f aes,2 \breathe | % 25
  aes,1 | % 26
  aes,2 ges,2 | % 27
  ges,2 bes,4 des4 \breathe | % 28
  ees1\> | % 29
  ees1 | % 30
  f1^\markup { \italic "rit." } \breathe | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key ees \major \tempo "Alla marcia" 4 = 114 \mark \default r8 g8-.\mf r8 g8-. | % 1
  r8 aes8-. r8 aes8-. | % 2
  r8 bes8-. r8 bes8-. | % 3
  r8 g8-. r8 g8-. | % 4
  r8 g8-. r8 g8-. | % 5
  r8 aes8-. r8 aes8-. | % 6
  r8 bes8-. r8 bes8-. | % 7
  r8 g8-. r8 g8-. | % 8
  \break
  \key bes \major \mark \default R1*2/4 | % 9
  R1*2/4 | % 10
  R1*2/4 | % 11
  R1*2/4 | % 12
  R1*2/4 | % 13
  R1*2/4 | % 14
  R1*2/4 | % 15
  R1*2/4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 123 \mark \default g4\f g4 | % 17
  bes4 g4 | % 18
  aes4 aes4 | % 19
  f4 f4 | % 20
  ees4\< ees4 | % 21
  g4 bes4 | % 22
  aes4 f4 | % 23
  f4\! f4 | % 24
  \break
  \mark \default g4\ff g4 | % 25
  f4 f4 | % 26
  f4 f4 \breathe | % 27
  ees4 ees4 | % 28
  ees4\> aes4 | % 29
  f4 aes4 | % 30
  bes4^\markup { \italic "rit." } bes4 | % 31
  g4\!\mp g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \major \tempo "Allegretto" 4 = 98 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default cis4.\mp d8-. cis2 | % 9
  d8-. b,4-. gis,4-. fis,4-. gis,8-. | % 10
  gis,4-. a,4-. b,8.-. cis16-. e4-. | % 11
  d4. cis8-. d2 | % 12
  cis2.\< \breathe b,4-. | % 13
  a,4-. cis4-. b,4-. \tuplet 3/2 { cis8-. a,8-. gis,8-. } | % 14
  gis,2 a,8-. cis8-. d4-. | % 15
  d2\! e4-. d4-. | % 16
  \break
  \mark \default cis4.\mf d8-. cis2 | % 17
  d8-. b,4-. gis,4-. fis,4-. gis,8-. \breathe | % 18
  gis,4-. a,4-. b,8.-. cis16-. e4-. | % 19
  d4. cis8-. d2 | % 20
  cis2.\< b,4-. | % 21
  a,4-. cis4-. b,4-. \tuplet 3/2 { cis8-. a,8-. gis,8-. } | % 22
  gis,2 \breathe a,8-. cis8-. d4-. | % 23
  d2\! e4-. d4-. | % 24
  \break
  \mark \default cis4.\f d8-. cis2 | % 25
  d8-. b,4-. gis,4-. fis,4-. gis,8-. | % 26
  gis,4-. a,4-. b,8.-. cis16-. e4-. \breathe | % 27
  d4. cis8-. d2 | % 28
  e4-.\> cis8.-. d16-. d2 | % 29
  d4-. cis8-. d8-. e4-. fis4-. | % 30
  e8.-.^\markup { \italic "rit." } fis16-. gis4-. a2 | % 31
  a1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "The dotted rhythms bounce: play the short note short and light." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key des \major \tempo "Jig tempo" 4. = 42 \mark \default r8 f8-.\mf f8-. r8 f8-. f8-. r2. | % 1
  r8 ees8-. ees8-. r8 ees8-. ees8-. r2. | % 2
  r8 ees8-. ees8-. r8 ees8-. ees8-. r2. | % 3
  r8 ees8-. ees8-. r8 ees8-. ees8-. r2. | % 4
  r8 f8-. f8-. r8 f8-. f8-. r2. | % 5
  r8 f8-. f8-. r8 f8-. f8-. r2. | % 6
  r8 ges8-. ges8-. r8 ges8-. ges8-. r2. | % 7
  r8 f8-. f8-. r8 f8-. f8-. r2. | % 8
  \break
  \mark \default ees4\mp ees4 ees4 aes4 aes4 aes4 | % 9
  f4 f4 f4 f4 f4 f4 \breathe | % 10
  ees4 ees4 ees4 ees4 ees4 ges4 | % 11
  ees4 ees4 ees4 ees4 ees4 ees4 \breathe | % 12
  aes4\< aes4 aes4 aes4 aes4 f4 | % 13
  f4 f4 f4 f4 f4 f4 \breathe | % 14
  ges4 ges4 ges4 ees4 ees4 ees4 | % 15
  ees4\! ees4 ees4 ees4 ees4 ees4 | % 16
  \break
  \tempo "Più mosso" 4. = 45 \mark \default R1*12/8 | % 17
  R1*12/8 | % 18
  R1*12/8 | % 19
  R1*12/8 | % 20
  R1*12/8 | % 21
  R1*12/8 | % 22
  R1*12/8 | % 23
  R1*12/8 | % 24
  \break
  \mark \default ees4\mf ees4 ees4 ges4 ges4 aes4 | % 25
  f4 f4 f4 f4 f4 f4 \breathe | % 26
  ees4 ees4 ees4 ees4 ees4 ges4 | % 27
  ees4 ees4 ees4 ees4 ees4 ees4 \breathe | % 28
  f4\> f4 f4 f4 f4 f4 | % 29
  ees4 ees4 ees4 ges4 ges4 ges4 \breathe | % 30
  ees4^\markup { \italic "rit." } ees4 ees4 ees4 ees4 ees4 | % 31
  f4\!\mp f4 f4 f4 f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Easy swing" 4 = 114 \mark \default r4 b,4-.\mf r4 b,4-. | % 1
  ais,4.-- ais,8-. r2 | % 2
  r4 cis4-. r4 cis4-. | % 3
  dis4.-- dis8-. r2 | % 4
  r4 dis4-. r4 dis4-. | % 5
  e4.-- e8-. r2 | % 6
  r4 dis4-. r4 dis4-. | % 7
  dis4.-- dis8-. r2 | % 8
  \break
  \mark \default e4\mp e4 gis4 gis4 | % 9
  fisis1-- | % 10
  fisis2-- fisis4 ais4 | % 11
  gis4 gis4 gis4 gis4 | % 12
  e2--\< gis4 gis4 \breathe | % 13
  gis2-- gis4 gis4 | % 14
  gis4 gis4 gis2-- | % 15
  fisis2--\! fisis4 fisis4 | % 16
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
  \mark \default dis4\mf dis4 gis4 gis4 | % 25
  gis4 gis4 gis2-- | % 26
  fisis2-- fisis4 fisis4 | % 27
  ais4 ais4 ais4 ais4 | % 28
  gis2--\> e4 e4 \breathe | % 29
  ais4 ais4 fis4 fis4 | % 30
  fisis4^\markup { \italic "rit." } fisis4 fisis2-- | % 31
  dis2--\!\mp dis4 dis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key e \major \tempo "Moderato" 4 = 66 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default b1~--\mp b4 | % 9
  b1~-- b4 | % 10
  cis'1~-- cis'4 \breathe | % 11
  b1~-- b4 | % 12
  a1~--\< a4 | % 13
  gis1~-- gis4 \breathe | % 14
  a1~-- a4 | % 15
  fis1~--\! fis4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default b2\mf \breathe b4 gis2 | % 17
  fis4. gis8 a4 fis4 gis4 | % 18
  gis8 fis4 e8 fis4 gis2 \breathe | % 19
  gis4 b4 cis'4 a2 | % 20
  a2\< gis2. | % 21
  gis8 a4 gis8 fis4 a2 \breathe | % 22
  a2 b4 cis'2 | % 23
  dis'2\! fis'4 e'8 e'8 dis'4 | % 24
  \break
  \mark \default b,2\f b,4 cis2 \breathe | % 25
  b,2 dis2. | % 26
  e2 gis4 gis4 b4 | % 27
  b2 a2. \breathe | % 28
  a4\> gis4 b4 a4 gis4 | % 29
  gis2. fis2 | % 30
  fis2.^\markup { \italic "rit." } \breathe e2 | % 31
  e1~\!\mp e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Euphonium (bass clef) — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ges4-.\mp f4-. ges8-. aes8-. ges4-. | % 9
  f2. ees4-. | % 10
  ees8-. ges4-. aes8-. bes2 | % 11
  ces'2 bes4-. ces'4-. \breathe | % 12
  bes,8-.\< ces8-. des8-. ees8-. ces2 | % 13
  des2 ees4. ees8-. | % 14
  ees2 f4. ees8-. | % 15
  ees2\! ges2 \breathe | % 16
  \break
  \mark \default ges4-.\mf f4-. ges8-. aes8-. ges4-. | % 17
  f2. ees4-. | % 18
  ees8-. ges4-. aes8-. bes2 | % 19
  ces'2 bes4-. ces'4-. \breathe | % 20
  bes,8-.\< ces8-. des8-. ees8-. ces2 | % 21
  des2 ees4. ees8-. | % 22
  ees2 f4. ees8-. | % 23
  ees2\! ges2 \breathe | % 24
  \break
  \mark \default ges4-.\f f4-. ges8-. aes8-. ges4-. | % 25
  f2. ees4-. | % 26
  ees8-. ges4-. aes8-. bes2 | % 27
  ces'2 bes4-. ces'4-. \breathe | % 28
  bes4-.\> ges4-. bes2 | % 29
  ces'4-. bes4-. ges16-. f16-. ees8-. ces4-. | % 30
  des2^\markup { \italic "rit." } ees4-. ges4-. | % 31
  ges1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Allegro maestoso" 2 = 54 \mark \default des2\f des2 | % 1
  c2 c4 c4 | % 2
  ees2 ees2 | % 3
  f2 f2 | % 4
  f2 f2 \breathe | % 5
  ges2 ges2 | % 6
  f2 f2 | % 7
  f1 | % 8
  \break
  \key des \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key bes \minor \tempo "Più mosso" 2 = 58 \mark \default f2-- ees2-- | % 17
  f1-- | % 18
  ees2-- f4 f4 | % 19
  f4 f4 f2-- | % 20
  f1--\< | % 21
  bes2-- \breathe ges4 ges4 | % 22
  ees4 ees4 ges2-- | % 23
  a2--\! a4 a4 | % 24
  \break
  \mark \default f4\ff f4 bes4 bes4 | % 25
  bes4 bes4 bes2-- | % 26
  a2-- a4 a4 \breathe | % 27
  a4 a4 a4 a4 | % 28
  bes2--\> ges4 ges4 | % 29
  aes4 aes4 aes4 aes4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

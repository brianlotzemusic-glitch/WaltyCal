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

\bookpart {  \header { title = "No. 1" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Easy swing" 4 = 120 \mark \default r4 g4-.\mf r4 g4-. | % 1
  g4.-- g8-. r2 | % 2
  r4 f4-. r4 f4-. | % 3
  f4.-- f8-. r2 | % 4
  r4 d4-. r4 d4-. | % 5
  ees4.-- ees8-. r2 | % 6
  r4 d4-. r4 d4-. | % 7
  ees4.-- ees8-. r2 | % 8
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
  \key ees \major \mark \default ees2--\f ees2-- | % 17
  g1-- | % 18
  g2-- g4 g4 | % 19
  f4 f4 f2-- \breathe | % 20
  f1--\< | % 21
  f2-- f4 f4 | % 22
  ees4 g4 g2-- | % 23
  f2--\! f4 f4 \breathe | % 24
  \break
  \mark \default aes2--\mf aes2-- | % 25
  f1-- | % 26
  ees2-- ees4 ees4 | % 27
  g4 g4 bes2-- \breathe | % 28
  aes1--\> | % 29
  f2-- f4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key g \minor \tempo "Tempo di valse" 4 = 122 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default g4\mf g4 g4 | % 9
  f4 f4 f4 | % 10
  f4 f4 f4 | % 11
  g4 ees4 ees4 | % 12
  g4\< g4 g4 | % 13
  g4 g4 g4 \breathe | % 14
  g4 g4 g4 | % 15
  fis4\! fis4 fis4 | % 16
  \break
  \tempo "Più mosso" 4 = 131 \mark \default g4\f g4 g4 | % 17
  g4 g4 g4 | % 18
  fis4 fis4 fis4 | % 19
  bes4 bes4 bes4 \breathe | % 20
  g4\< g4 g4 | % 21
  f4 f4 f4 | % 22
  g4 ees4 ees4 | % 23
  fis4\! fis4 fis4 | % 24
  \break
  \mark \default fis4\mf fis4 fis4 | % 25
  bes4 g4 g4 \breathe | % 26
  g4 g4 g4 | % 27
  g4 g4 g4 | % 28
  g4\> g4 g4 | % 29
  g4 g4 g4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 | % 31
  bes4\!\mp bes4 bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default d'2.--\mp | % 9
  c'2.-- | % 10
  bes2.-- \breathe | % 11
  a2.-- | % 12
  g2.--\< | % 13
  bes2.-- \breathe | % 14
  bes2.-- | % 15
  a2.--\! | % 16
  \break
  \mark \default bes8\mf a16 bes16 c'4 bes4 \breathe | % 17
  a4 g8 g4 a8 | % 18
  g2 f8 f8 | % 19
  f8 a8 bes4 g4 \breathe | % 20
  g8\< g16 a16 f4 a4 | % 21
  bes8 d'8 c'4 ees'4 | % 22
  ees'4 c'8 bes8 a4 \breathe | % 23
  a2\! g4 | % 24
  \break
  \mark \default bes4\f a2 | % 25
  a2. \breathe | % 26
  g2 a4 | % 27
  a4 a4 bes4 | % 28
  bes2.\> \breathe | % 29
  bes2. | % 30
  c'2^\markup { \italic "rit." } bes4 | % 31
  bes2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro maestoso" 2 = 50 \mark \default bes4\f bes4 bes2 | % 1
  bes4. bes4. bes4 | % 2
  c'4 c'4 c'2 | % 3
  a4. a4. a4 \breathe | % 4
  bes2 bes2 | % 5
  g4. g4. g4 | % 6
  a4 a4 a2 | % 7
  bes1 \breathe | % 8
  \break
  \key f \major \mark \default a2--\mp a2-- | % 9
  f1-- | % 10
  f2-- f4 f4 | % 11
  f4 f4 f2-- \breathe | % 12
  a1--\< | % 13
  a2-- a4 a4 | % 14
  bes4 bes4 f2-- | % 15
  a2--\! \breathe a4 a4 | % 16
  \break
  \key bes \major \tempo "Più mosso" 2 = 54 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default f4\ff f4 f4 f4 | % 25
  f4 f4 f2-- | % 26
  g2-- bes4 bes4 | % 27
  g4 g4 g4 g4 \breathe | % 28
  bes1--\> | % 29
  g2-- g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp \breathe f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \minor \tempo "Allegretto" 4 = 90 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default d2\mp c4. d8-. | % 9
  d4-. e2. | % 10
  e4-. d8-. e4-. e4. \breathe | % 11
  e8.-. cis16-. e4-. d2 | % 12
  a,4-.\< c4-. a,4. bes,8-. | % 13
  bes,4-. d4-. c4-. a,8-. bes,8-. \breathe | % 14
  c4-. e8-. e8-. d4-. c4-. | % 15
  cis8-.\! d4-. bes,8-. d2 | % 16
  \break
  \mark \default d2\mf c4. d8-. \breathe | % 17
  d4-. e2. | % 18
  e4-. d8-. e4-. e4. | % 19
  e8.-. cis16-. e4-. d2 \breathe | % 20
  a,4-.\< c4-. a,4. bes,8-. | % 21
  bes,4-. d4-. c4-. a,8-. bes,8-. | % 22
  c4-. e8-. e8-. d4-. c4-. \breathe | % 23
  cis8-.\! d4-. bes,8-. d2 | % 24
  \break
  \mark \default d2\f c4. d8-. | % 25
  d4-. e2. \breathe | % 26
  e4-. d8-. e4-. e4. | % 27
  e8.-. cis16-. e4-. d2 | % 28
  d2\> d2 \breathe | % 29
  d4-. c8-. d4-. e4. | % 30
  e4-.^\markup { \italic "rit." } cis4-. d2 | % 31
  d1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Latin groove" 4 = 106 \mark \default r8 aes8-.\mf r8 aes8-. r8 aes8-. r8 aes8-. | % 1
  r8 aes8-. r8 aes8-. r4 aes4-. | % 2
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 3
  r8 aes8-. r8 aes8-. r4 aes4-. | % 4
  r8 aes8-. r8 aes8-. r8 aes8-. r8 aes8-. | % 5
  r8 aes8-. r8 aes8-. r4 aes4-. | % 6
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
  \tempo "Più mosso" 4 = 114 \mark \default f4 f4 f4 f4 | % 17
  aes1-- | % 18
  e2-- e4 g4 | % 19
  f4 aes4 aes2-- \breathe | % 20
  f2--\< f4 aes4 | % 21
  f2-- f4 f4 | % 22
  f4 f4 f2-- | % 23
  e2--\! e4 e4 \breathe | % 24
  \break
  \mark \default e4\f e4 e4 e4 | % 25
  g1-- | % 26
  f2-- f4 f4 | % 27
  aes4 f4 f2-- \breathe | % 28
  f2--\> f4 aes4 | % 29
  f4 f4 f4 f4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Rock" 4 = 126 \mark \default r4 a4->\mf r4 a4-> | % 1
  r4 a4-> r4 a4-> | % 2
  r4 g4-> r4 g4-> | % 3
  r4 a4-> r4 a8-> a8-> | % 4
  r4 a4-> r4 a4-> | % 5
  r4 a4-> r4 a4-> | % 6
  r4 g4-> r4 g4-> | % 7
  r4 a4-> r4 a8-> a8-> | % 8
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
  \key f \major \mark \default f4\f f4 f4 f4 | % 17
  a1-- | % 18
  e2-- e4 g4 | % 19
  f4 a4 a2-- \breathe | % 20
  a2--\< a4 a4 | % 21
  f2-- f4 f4 | % 22
  bes4 bes4 bes2-- | % 23
  e2--\! e4 e4 \breathe | % 24
  \break
  \mark \default e4\ff e4 e4 e4 | % 25
  g1-- | % 26
  f2-- f4 f4 | % 27
  a4 f4 f2-- \breathe | % 28
  f2--\> f4 bes4 | % 29
  g4 g4 g4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Moderato" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 c'4-.\mp r4 c'4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 aes4-.\< r4 aes4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default aes,8\mf g,4 g,8 f,2 | % 17
  g,8 aes,8 c8 bes,8 c2 \breathe | % 18
  c16 des16 ees8 f4 ees2 | % 19
  ees2 des2 | % 20
  des16\< ees16 des8 f4 ees2 \breathe | % 21
  ees8 f8 f4 f2 | % 22
  f4 ees4 c8. aes,16 f,4 | % 23
  g,4\! f,8 f,4 g,4. \breathe | % 24
  \break
  \mark \default ees2\f des4 f4 | % 25
  ees2 ees4 g4 | % 26
  f2 \breathe aes2 | % 27
  g2 f4 aes4 | % 28
  aes1\> \breathe | % 29
  aes1 | % 30
  bes4^\markup { \italic "rit." } aes4 g4 aes4 | % 31
  aes1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Moderato" 4 = 84 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default g,4.\mp f,8-. aes,2 | % 9
  bes,8-. d8-. f8-. ees8-. f2 | % 10
  ees4-. c8.-. aes,16-. g,2 \breathe | % 11
  g,2. f,4-. | % 12
  c8-.\< c8-. aes,8-. g,8-. f,2 | % 13
  f,8-. g,16-. f,16-. f,4-. aes,2 \breathe | % 14
  aes,2 bes,4-. d4-. | % 15
  d4-.\! c4-. d8-. c8-. aes,4-. | % 16
  \break
  \mark \default g,4.\mf f,8-. aes,2 \breathe | % 17
  bes,8-. d8-. f8-. ees8-. f2 | % 18
  ees4-. c8.-. aes,16-. g,2 | % 19
  g,2. \breathe f,4-. | % 20
  c8-.\< c8-. aes,8-. g,8-. f,2 | % 21
  f,8-. g,16-. f,16-. f,4-. aes,2 | % 22
  aes,2 \breathe bes,4-. d4-. | % 23
  d4-.\! c4-. d8-. c8-. aes,4-. | % 24
  \break
  \mark \default g,4.\f f,8-. aes,2 | % 25
  bes,8-. d8-. f8-. ees8-. f2 \breathe | % 26
  ees4-. c8.-. aes,16-. g,2 | % 27
  g,2. f,4-. | % 28
  g,2\> bes,4-. c4-. \breathe | % 29
  c4-. ees8-. c4-. d8-. bes,4-. | % 30
  b,2^\markup { \italic "rit." } d4. c8-. | % 31
  c1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegro moderato" 4 = 112 \mark \default bes4--\mf bes2-- bes4-- | % 1
  bes4-- bes2-- bes4-- | % 2
  c'4-- c'2-- c'4-- | % 3
  c'4-- c'2-- \breathe c'4-- | % 4
  d'4-- d'2-- d'4-- | % 5
  ees'4-- ees'2-- ees'4-- | % 6
  d'4-- d'2-- d'4-- | % 7
  ees'4-- ees'2-- \breathe ees'4-- | % 8
  \break
  \key bes \major \mark \default f2--\mp f2-- | % 9
  f1-- | % 10
  g2-- bes4 g4 | % 11
  bes4 g4 g2-- \breathe | % 12
  f1--\< | % 13
  ees2-- g4 bes4 | % 14
  bes4 g4 g2-- | % 15
  f2--\! f4 f4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 120 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ees2--\f ees2-- | % 25
  aes1-- | % 26
  f2-- f4 f4 | % 27
  ees4 g4 g2-- \breathe | % 28
  aes1--\> | % 29
  f2-- f4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key des \major \tempo "Moderato" 2 = 48 \mark \default f2\f f2 | % 1
  f4 f4 f2 | % 2
  ges2 ges2 \breathe | % 3
  ges4 ges4 ges2 | % 4
  f2 f2 | % 5
  f4 f4 f2 \breathe | % 6
  ees2 ees2 | % 7
  f1 | % 8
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
  \key des \major \mark \default f2-- aes2-- | % 17
  f1-- | % 18
  aes2-- f4 f4 \breathe | % 19
  aes4 f4 aes2-- | % 20
  bes1--\< | % 21
  bes2-- bes4 bes4 \breathe | % 22
  ges4 ges4 ees2-- | % 23
  ees2--\! ees4 ees4 | % 24
  \break
  \mark \default f4\ff f4 f4 f4 \breathe | % 25
  f4 f4 f2-- | % 26
  ees2-- ees4 ees4 | % 27
  ees4 ees4 ees4 ees4 \breathe | % 28
  f1--\> | % 29
  ees2-- ges4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees2-- \breathe | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Andante" 4 = 64 \mark \default c'2--\p c'2-- | % 1
  c'2-- c'2-- \breathe | % 2
  ees'2-- ees'2-- | % 3
  c'2-- c'2-- \breathe | % 4
  c'2-- c'2-- | % 5
  c'2-- c'2-- \breathe | % 6
  b2-- b2-- | % 7
  c'2-- c'2-- | % 8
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
  \tempo "Più mosso" 4 = 69 \mark \default ees4\f ees4 ees4 ees4 | % 17
  f1-- | % 18
  g2-- \breathe g4 g4 | % 19
  aes4 aes4 ees2-- | % 20
  aes2--\< aes4 aes4 \breathe | % 21
  bes2-- f4 bes4 | % 22
  f4 f4 aes2-- | % 23
  g2--\! \breathe g4 g4 | % 24
  \break
  \mark \default ees4\mf ees4 ees4 ees4 | % 25
  ees4 ees4 ees2-- \breathe | % 26
  aes2-- aes4 aes4 | % 27
  aes4 aes4 aes4 aes4 | % 28
  ees2--\> \breathe ees4 ees4 | % 29
  f4 f4 f4 f4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- \breathe | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Andante" 4 = 74 \mark \default R1*4/4 | % 1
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
  r4 e4-. r4 e4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 f4-. r4 f4-. | % 14
  r4 f4-. r4 f4-. | % 15
  r4 e4-.\! r4 e4-. | % 16
  \break
  \mark \default f,4\mf e,8 e,8 e,4 e,4 | % 17
  f,4. a,8 g,4 bes,4 | % 18
  bes,2 \breathe bes,4 c4 | % 19
  c8 e8 c4 c2 | % 20
  c2\< a,4. a,8 \breathe | % 21
  a,8. c16 bes,4 c2 | % 22
  d2 bes,4 c4 | % 23
  c8\! d8 e4 d2 \breathe | % 24
  \break
  \mark \default f4\f e4 d4 e4 | % 25
  d2 c2 | % 26
  d2 \breathe f2 | % 27
  g2 e2 | % 28
  f2\> g2 \breathe | % 29
  f2 e4 g4 | % 30
  g4^\markup { \italic "rit." } g4 f2 | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Straight eighths" 4 = 120 \mark \default r4 aes4->\mf r4 aes4-> | % 1
  r4 f4-> r4 f4-> | % 2
  r4 g4-> r4 g4-> | % 3
  r4 aes4-> r4 aes8-> aes8-> | % 4
  r4 aes4-> r4 aes4-> | % 5
  r4 bes4-> r4 bes4-> | % 6
  r4 g4-> r4 g4-> | % 7
  r4 aes4-> r4 aes8-> aes8-> | % 8
  \break
  \key ees \major \mark \default ees4\mp ees4 ees4 ees4 | % 9
  f1-- | % 10
  f2-- f4 f4 | % 11
  ees4 g4 bes2-- | % 12
  bes2--\< \breathe bes4 bes4 | % 13
  ees4 ees4 ees4 ees4 | % 14
  ees4 ees4 ees2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 129 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ees4\ff ees4 ees4 ees4 | % 25
  aes4 aes4 aes2-- | % 26
  f2-- f4 f4 | % 27
  g4 g4 g4 g4 | % 28
  aes2--\> f4 f4 \breathe | % 29
  f4 f4 f4 f4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes,2\mp a,8-. c8-. bes,4-. | % 9
  bes,4. a,8-. c4-. d4-. | % 10
  c4-. d4-. c4. d8-. | % 11
  d4. ees8-. d4-. fis4-. \breathe | % 12
  g,4-.\< a,4-. bes,4-. \tuplet 3/2 { a,8-. c8-. d8-. } | % 13
  ees2 \tuplet 3/2 { g4-. ees8-. } ees4-. | % 14
  ees4-. f4-. g8.-. ees16-. d4-. | % 15
  d4-.\! ees8-. d8-. c4-. bes,4-. \breathe | % 16
  \break
  \mark \default bes,2\mf a,8-. c8-. bes,4-. | % 17
  bes,4. a,8-. c4-. d4-. | % 18
  c4-. d4-. c4. d8-. | % 19
  d4. ees8-. d4-. fis4-. \breathe | % 20
  g,4-.\< a,4-. bes,4-. \tuplet 3/2 { a,8-. c8-. d8-. } | % 21
  ees2 \tuplet 3/2 { g4-. ees8-. } ees4-. | % 22
  ees4-. f4-. g8.-. ees16-. d4-. | % 23
  d4-.\! ees8-. d8-. c4-. bes,4-. \breathe | % 24
  \break
  \mark \default bes,2\f a,8-. c8-. bes,4-. | % 25
  bes,4. a,8-. c4-. d4-. | % 26
  c4-. d4-. c4. d8-. | % 27
  d4. ees8-. d4-. fis4-. \breathe | % 28
  g2\> a4. g8-. | % 29
  g8-. f4-. g8-. bes2 | % 30
  a4.^\markup { \italic "rit." } fis8-. g2 | % 31
  g1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key bes \major \tempo "Alla marcia" 4 = 106 \mark \default R1*2/4 | % 1
  R1*2/4 | % 2
  R1*2/4 | % 3
  R1*2/4 | % 4
  R1*2/4 | % 5
  R1*2/4 | % 6
  R1*2/4 | % 7
  R1*2/4 | % 8
  \break
  \mark \default f4\f f4 | % 9
  ees4 ees4 | % 10
  g4 g4 | % 11
  a4 a4 | % 12
  bes4\< bes4 | % 13
  bes4 bes4 | % 14
  bes4 bes4 | % 15
  a4\! a4 \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default f4 f4 | % 17
  g4 g4 | % 18
  f4 f4 | % 19
  ees4 ees4 | % 20
  f4\< f4 | % 21
  f4 f4 | % 22
  ees4 g4 | % 23
  a4\! a4 | % 24
  \break
  \mark \default g4\ff g4 \breathe | % 25
  f4 f4 | % 26
  f4 f4 | % 27
  g4 g4 | % 28
  bes4\> g4 | % 29
  g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 | % 31
  f4\!\mp f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Vivace" 4 = 108 \mark \default g4--\mf g2-- g4-- | % 1
  g4-- g2-- g4-- | % 2
  aes4-- aes2-- aes4-- | % 3
  aes4-- aes2-- aes4-- | % 4
  g4-- g2-- \breathe g4-- | % 5
  f4-- f2-- f4-- | % 6
  d4-- d2-- d4-- | % 7
  ees4-- ees2-- ees4-- | % 8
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
  \key ees \major \mark \default g2-- bes2-- | % 17
  bes4 bes4 bes2-- | % 18
  bes2-- f4 f4 | % 19
  f4 f4 f4 f4 | % 20
  g1--\< \breathe | % 21
  ees4 ees4 ees4 g4 | % 22
  aes4 aes4 aes2-- | % 23
  f2--\! f4 f4 | % 24
  \break
  \mark \default g4\f g4 g4 g4 | % 25
  bes4 bes4 g2-- \breathe | % 26
  ees2-- ees4 ees4 | % 27
  aes4 aes4 f4 f4 | % 28
  ees1--\> | % 29
  f2-- f4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default d'2.--\mp | % 9
  d'2.-- | % 10
  d'2.-- | % 11
  cis'2.-- \breathe | % 12
  d'2.--\< | % 13
  d'2.-- | % 14
  d'2.-- | % 15
  cis'2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default a4\mf bes4 g4 | % 17
  f4 a8 a8 g4 | % 18
  g2. | % 19
  \tuplet 3/2 { a4 bes8 } cis'4 bes4 \breathe | % 20
  a4\< c'2 | % 21
  d'4 c'8 d'4 e'8 | % 22
  d'4 c'8. bes16 a4 | % 23
  a4\! a8 g4 f8 \breathe | % 24
  \break
  \mark \default f2\f a4 | % 25
  bes4 c'2 | % 26
  d'4 bes2 | % 27
  a2. \breathe | % 28
  a2.\> | % 29
  bes2 c'4 | % 30
  cis'4^\markup { \italic "rit." } d'2 | % 31
  d'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Allegro" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f4-.\mp ees4-. des8-. c16-. des16-. f4-. | % 9
  \tuplet 3/2 { f4-. ees8-. } f4-. aes2 | % 10
  g4-. aes8-. f4-. ees8-. f4-. \breathe | % 11
  g4-. g4-. e8-. c8-. des4-. | % 12
  f,16-.\< g,16-. aes,8-. g,4-. f,2 | % 13
  f,4. aes,8-. c2 \breathe | % 14
  bes,2 \tuplet 3/2 { c4-. bes,8-. } c4-. | % 15
  c4-.\! des4-. e8.-. f16-. g4-. | % 16
  \break
  \mark \default f4-.\mf ees4-. des8-. c16-. des16-. f4-. \breathe | % 17
  \tuplet 3/2 { f4-. ees8-. } f4-. aes2 | % 18
  g4-. aes8-. f4-. ees8-. f4-. | % 19
  g4-. g4-. e8-. c8-. des4-. \breathe | % 20
  f,16-.\< g,16-. aes,8-. g,4-. f,2 | % 21
  f,4. aes,8-. c2 | % 22
  bes,2 \tuplet 3/2 { c4-. bes,8-. } c4-. \breathe | % 23
  c4-.\! des4-. e8.-. f16-. g4-. | % 24
  \break
  \mark \default f4-.\f ees4-. des8-. c16-. des16-. f4-. | % 25
  \tuplet 3/2 { f4-. ees8-. } f4-. aes2 \breathe | % 26
  g4-. aes8-. f4-. ees8-. f4-. | % 27
  g4-. g4-. e8-. c8-. des4-. | % 28
  c8-.\> des8-. c8-. des8-. des2 \breathe | % 29
  des4-. bes,4-. \tuplet 3/2 { g,8-. aes,8-. c8-. } bes,4-. | % 30
  \tuplet 3/2 { c8-.^\markup { \italic "rit." } des8-. f8-. } g4-. f2 | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Tempo di valse" 4 = 108 \mark \default r4 bes4-.\mp bes4-. | % 1
  r4 bes4-. bes4-. | % 2
  r4 bes4-. bes4-. | % 3
  r4 bes4-. bes4-. | % 4
  r4 bes4-. bes4-. | % 5
  r4 bes4-. bes4-. | % 6
  r4 a4-. a4-. | % 7
  r4 bes4-. bes4-. | % 8
  \break
  \key f \major \mark \default f4\mf f4 f4 | % 9
  a4 f4 f4 | % 10
  g4 e4 g4 | % 11
  g4 e4 e4 | % 12
  a4\< a4 a4 \breathe | % 13
  bes4 g4 bes4 | % 14
  bes4 bes4 f4 | % 15
  a4\! a4 a4 | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 116 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default f4 a4 f4 | % 25
  f4 f4 f4 | % 26
  f4 f4 f4 | % 27
  g4 g4 g4 | % 28
  bes4\> bes4 g4 | % 29
  g4 ees4 ees4 \breathe | % 30
  a4^\markup { \italic "rit." } a4 a4 | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Driving rock" 4 = 120 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default g2--\mp bes2-- | % 9
  aes1-- | % 10
  bes2-- bes4 bes4 | % 11
  g4 g4 bes2-- | % 12
  aes1--\< \breathe | % 13
  aes2-- f4 aes4 | % 14
  aes4 f4 f2-- | % 15
  ees2--\! ees4 ees4 | % 16
  \break
  \key f \minor \mark \default aes2--\f f2-- | % 17
  g1-- \breathe | % 18
  g2-- e4 g4 | % 19
  e4 e4 g2-- | % 20
  aes1--\< | % 21
  f2-- aes4 aes4 | % 22
  bes4 bes4 bes2-- \breathe | % 23
  e2--\! e4 e4 | % 24
  \break
  \mark \default g2--\ff bes2-- | % 25
  bes1-- | % 26
  aes2-- f4 aes4 | % 27
  g4 g4 e2-- \breathe | % 28
  f1--\> | % 29
  g2-- g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Adagio" 4 = 50 \mark \default f2--\pp f4-- | % 1
  f2-- f4-- | % 2
  e2-- \breathe e4-- | % 3
  cis2-- cis4-- | % 4
  f2-- f4-- | % 5
  e2-- \breathe e4-- | % 6
  cis2-- cis4-- | % 7
  d2-- d4-- | % 8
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
  \tempo "Più mosso" 4 = 54 \mark \default f4\mp a4 a4 | % 17
  a4 a4 f4 | % 18
  e4 g4 g4 \breathe | % 19
  g4 a4 a4 | % 20
  a4\< a4 a4 | % 21
  bes4 bes4 bes4 \breathe | % 22
  g4 bes4 bes4 | % 23
  e4\! e4 e4 | % 24
  \break
  \mark \default e4\p g4 g4 \breathe | % 25
  f4 f4 f4 | % 26
  e4 e4 e4 | % 27
  e4 g4 g4 \breathe | % 28
  f4\> f4 f4 | % 29
  e4 g4 g4 | % 30
  g4^\markup { \italic "rit." } g4 g4 \breathe | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Moderato" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c'2.--\mp | % 9
  c'2.-- | % 10
  des'2.-- | % 11
  bes2.-- \breathe | % 12
  c'2.--\< | % 13
  c'2.-- | % 14
  des'2.-- | % 15
  bes2.--\! \breathe | % 16
  \break
  \mark \default ees4\mf g4 f8 ees8 | % 17
  f2. | % 18
  f4 des8 f16 des16 ees4 | % 19
  ees4 des8 f8 aes4 \breathe | % 20
  aes2.\< | % 21
  aes8 g16 aes16 bes4 c'4 | % 22
  des'4 \tuplet 3/2 { ees'8 ees'8 des'8 } ees'4 | % 23
  ees'2.\! \breathe | % 24
  \break
  \mark \default ees4\f f2 | % 25
  f2. | % 26
  f2 g4 | % 27
  g4 aes2 \breathe | % 28
  aes2.\> | % 29
  aes2 aes4 | % 30
  bes2^\markup { \italic "rit." } aes4 | % 31
  aes2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 116 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key ees \major \mark \default g2--\mp g2-- | % 9
  aes1-- | % 10
  f2-- f4 f4 | % 11
  g4 g4 bes2-- | % 12
  aes1--\< \breathe | % 13
  g2-- g4 g4 | % 14
  aes4 aes4 ees2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 125 \mark \default ees2--\mf ees2-- | % 17
  aes1-- \breathe | % 18
  g2-- g4 g4 | % 19
  ees4 ees4 ees2-- | % 20
  g1--\< | % 21
  g2-- g4 ees4 | % 22
  f4 f4 aes2-- \breathe | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default g2--\f g2-- | % 25
  g1-- | % 26
  ees2-- ees4 ees4 | % 27
  aes4 aes4 f2-- \breathe | % 28
  ees1--\> | % 29
  f2-- f4 f4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \major \tempo "Allegro" 4 = 84 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default a4.\mp f8-. a2 | % 9
  a4. c'8-. c'4-. bes4-. | % 10
  bes8-. c'4-. bes8-. d'2 | % 11
  c'2. \breathe e'4-. | % 12
  f16-.\< e16-. e8-. f4-. e2 | % 13
  f4-. a4-. bes4-. \tuplet 3/2 { d'8-. bes8-. a8-. } | % 14
  bes4-. a8-. c'4-. e'8-. d'4-. \breathe | % 15
  \tuplet 3/2 { c'4-.\! bes8-. } c'4-. a2 | % 16
  \break
  \mark \default a4.\mf f8-. a2 | % 17
  a4. c'8-. c'4-. bes4-. | % 18
  bes8-. c'4-. bes8-. d'2 \breathe | % 19
  c'2. e'4-. | % 20
  f16-.\< e16-. e8-. f4-. e2 | % 21
  f4-. a4-. bes4-. \tuplet 3/2 { d'8-. bes8-. a8-. } | % 22
  bes4-. a8-. c'4-. e'8-. d'4-. \breathe | % 23
  \tuplet 3/2 { c'4-.\! bes8-. } c'4-. a2 | % 24
  \break
  \mark \default a,4.\f f,8-. a,2 | % 25
  a,4. c8-. c4-. bes,4-. | % 26
  bes,8-. c4-. bes,8-. d2 \breathe | % 27
  c2. e4-. | % 28
  c8.-.\> d16-. bes,4-. d2 | % 29
  d4-. c8-. d16-. d16-. c2 | % 30
  c8.-.^\markup { \italic "rit." } e16-. f4-. g2 \breathe | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Play the off-beats lightly so the groove bounces." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 100 \mark \default r4 ees4-.\mf r4 ees4-. | % 1
  ees4.-- ees8-. r2 | % 2
  r4 d4-. r4 d4-. | % 3
  d4.-- d8-. r2 | % 4
  r4 ees4-. r4 ees4-. | % 5
  ees4.-- ees8-. r2 | % 6
  r4 d4-. r4 d4-. | % 7
  ees4.-- ees8-. r2 | % 8
  \break
  \mark \default ees4\mp ees4 ees4 ees4 | % 9
  ees1-- | % 10
  aes2-- aes4 f4 | % 11
  f4 f4 f2-- \breathe | % 12
  ees2--\< ees4 ees4 | % 13
  ees4 ees4 ees4 aes4 | % 14
  aes4 aes4 aes2-- | % 15
  bes2--\! bes4 bes4 | % 16
  \break
  \tempo "Più mosso" 4 = 108 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default f4\mf f4 f4 f4 | % 25
  aes1-- | % 26
  bes2-- bes4 bes4 | % 27
  ees4 ees4 ees2-- | % 28
  ees2--\> \breathe ees4 aes4 | % 29
  f4 f4 f4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key g \minor \tempo "Waltz" 4 = 104 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key bes \major \mark \default f4\mf f4 f4 | % 9
  g4 g4 ees4 | % 10
  ees4 ees4 f4 | % 11
  f4 f4 bes4 | % 12
  bes4\< bes4 g4 | % 13
  f4 f4 ees4 \breathe | % 14
  f4 f4 f4 | % 15
  f4\! f4 f4 | % 16
  \break
  \key g \minor \mark \default g4\f g4 bes4 | % 17
  fis4 fis4 fis4 | % 18
  bes4 bes4 g4 | % 19
  a4 fis4 fis4 \breathe | % 20
  g4\< g4 g4 | % 21
  fis4 a4 fis4 | % 22
  g4 bes4 bes4 | % 23
  fis4\! fis4 fis4 | % 24
  \break
  \mark \default fis4\mf fis4 a4 | % 25
  bes4 g4 g4 \breathe | % 26
  g4 g4 bes4 | % 27
  fis4 fis4 fis4 | % 28
  g4\> bes4 bes4 | % 29
  a4 a4 f4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 | % 31
  bes4\!\mp bes4 bes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes4-.\mp r4 bes4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 des'4-. r4 des'4-. | % 12
  r4 des'4-.\< r4 des'4-. | % 13
  r4 ees'4-. r4 ees'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default bes8\mf aes16 f16 aes4 ges2 | % 17
  ges4 f8 f8 ges4 f4 | % 18
  \tuplet 3/2 { aes8 bes8 aes8 } ges4 f2 \breathe | % 19
  f4 aes4 c'8 ees'16 des'16 c'4 | % 20
  des'4\< \tuplet 3/2 { c'4 des'8 } bes4 ges4 | % 21
  ges4 aes8 ges4 f8 f4 \breathe | % 22
  f4 f8 f8 ges4 ges4 | % 23
  a4.\! f8 ges2 | % 24
  \break
  \mark \default f2\f des2 \breathe | % 25
  ees2 c4 des4 | % 26
  ees1 | % 27
  f1 \breathe | % 28
  ges2\> f4 ees4 | % 29
  ees2 des4 c4 | % 30
  c2^\markup { \italic "rit." } bes,2 \breathe | % 31
  bes,1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegretto" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default bes2\mp g4-. g4-. | % 9
  g2 a4-. bes4-. | % 10
  bes4-. d'8-. bes8-. c'4-. bes4-. | % 11
  c'2 \breathe d'4. ees'8-. | % 12
  bes4.\< g8-. a4-. bes4-. | % 13
  bes4. c'8-. ees'4-. ees'4-. | % 14
  ees'2 d'4. c'8-. \breathe | % 15
  c'8-.\! bes8-. a4-. c'2 | % 16
  \break
  \mark \default bes2\mf g4-. g4-. | % 17
  g2 a4-. bes4-. | % 18
  bes4-. d'8-. bes8-. c'4-. bes4-. \breathe | % 19
  c'2 d'4. ees'8-. | % 20
  bes4.\< g8-. a4-. bes4-. | % 21
  bes4. c'8-. ees'4-. ees'4-. | % 22
  ees'2 \breathe d'4. c'8-. | % 23
  c'8-.\! bes8-. a4-. c'2 | % 24
  \break
  \mark \default bes2\f g4-. g4-. | % 25
  g2 a4-. bes4-. \breathe | % 26
  bes4-. d'8-. bes8-. c'4-. bes4-. | % 27
  c'2 d'4. ees'8-. | % 28
  \tuplet 3/2 { d'4-.\> c'8-. } a4-. c'2 | % 29
  bes4. c'8-. ees'4-. d'4-. \breathe | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default g2--\mp g2-- | % 9
  bes1-- | % 10
  bes2-- bes4 bes4 \breathe | % 11
  aes4 f4 aes2-- | % 12
  g1--\< | % 13
  aes2-- aes4 aes4 \breathe | % 14
  aes4 aes4 aes2-- | % 15
  aes2--\! aes4 aes4 | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 82 \mark \default f2--\f f2-- \breathe | % 17
  f1-- | % 18
  ees2-- ees4 ees4 | % 19
  f4 aes4 f2-- | % 20
  ees1--\< \breathe | % 21
  aes2-- aes4 f4 | % 22
  ges4 ges4 ees2-- | % 23
  ees2--\! ees4 ees4 | % 24
  \break
  \mark \default f4\mf f4 aes4 aes4 \breathe | % 25
  f4 f4 f2-- | % 26
  ees2-- ges4 ges4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  f1--\> \breathe | % 29
  ees2-- ges4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro moderato" 4 = 112 \mark \default g4--\mf g2-- g4-- | % 1
  g4-- g2-- g4-- | % 2
  fis4-- fis2-- fis4-- | % 3
  fis4-- fis2-- fis4-- | % 4
  g4-- g2-- \breathe g4-- | % 5
  g4-- g2-- g4-- | % 6
  fis4-- fis2-- fis4-- | % 7
  g4-- g2-- g4-- | % 8
  \break
  \key bes \major \mark \default f2--\mp f2-- \breathe | % 9
  f4 f4 f2-- | % 10
  a2-- f4 f4 | % 11
  ees4 ees4 ees4 f4 | % 12
  f1--\< | % 13
  g2-- \breathe bes4 bes4 | % 14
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
  \mark \default g2--\f g2-- | % 25
  bes4 bes4 bes2-- | % 26
  fis2-- fis4 fis4 | % 27
  a4 a4 a4 a4 | % 28
  g1--\> \breathe | % 29
  a2-- f4 f4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "The dotted rhythms bounce: play the short note short and light." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key aes \major \tempo "Allegretto" 4. = 40 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \mark \default ees4\mp ees4 ees4 ees4 ees4 ees4 | % 9
  ees4 ees4 ees4 ees4 ees4 ees4 \breathe | % 10
  g4 g4 bes4 bes4 bes4 g4 | % 11
  aes4 aes4 f4 aes4 aes4 aes4 \breathe | % 12
  aes4\< aes4 aes4 ees4 ees4 ees4 | % 13
  ees4 ees4 ees4 g4 g4 g4 \breathe | % 14
  aes4 aes4 aes4 aes4 aes4 f4 | % 15
  g4\! g4 g4 g4 g4 g4 \breathe | % 16
  \break
  \tempo "Più mosso" 4. = 43 \mark \default ees4\f ees4 ees4 ees4 ees4 ees4 | % 17
  f4 f4 f4 f4 f4 f4 \breathe | % 18
  g4 g4 ees4 ees4 ees4 g4 | % 19
  f4 f4 f4 f4 f4 f4 \breathe | % 20
  f4\< f4 f4 f4 f4 bes4 | % 21
  g4 g4 g4 g4 g4 g4 \breathe | % 22
  aes4 aes4 aes4 aes4 aes4 f4 | % 23
  g4\! g4 g4 g4 g4 g4 \breathe | % 24
  \break
  \mark \default g4\mf g4 bes4 bes4 bes4 g4 | % 25
  aes4 aes4 aes4 ees4 ees4 ees4 \breathe | % 26
  aes4 aes4 f4 f4 f4 f4 | % 27
  f4 f4 f4 f4 f4 f4 \breathe | % 28
  aes4\> aes4 f4 aes4 aes4 f4 | % 29
  f4 f4 bes4 bes4 bes4 f4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g4 g4 g4 g4 | % 31
  ees4\!\mp ees4 ees4 ees4 ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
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
  r4 ees'4-. r4 ees'4-. | % 11
  r4 ees'4-. r4 ees'4-. | % 12
  r4 des'4-.\< r4 des'4-. | % 13
  r4 des'4-. r4 des'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \mark \default f2\mf f4. g8 | % 17
  f8 g16 bes16 c'4 bes2 | % 18
  bes2 g2 \breathe | % 19
  aes4 aes4 c'2 | % 20
  des'16\< c'16 bes16 c'16 aes4 bes2 | % 21
  bes2 g2 \breathe | % 22
  g2 f2 | % 23
  \tuplet 3/2 { g4\! aes8 } c'4 des'2 | % 24
  \break
  \mark \default aes,4\f bes,4 g,4 bes,4 \breathe | % 25
  bes,4 c4 des4 c4 | % 26
  bes,1 | % 27
  aes,2 bes,4 des4 \breathe | % 28
  des4\> f4 g4 aes4 | % 29
  bes4 g4 ees2 | % 30
  e2^\markup { \italic "rit." } f2 \breathe | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \major \tempo "Moderato waltz" 4 = 132 \mark \default r4 c4-.\mp c4-. | % 1
  r4 d4-. d4-. | % 2
  r4 d4-. d4-. | % 3
  r4 e4-. e4-. | % 4
  r4 f4-. f4-. | % 5
  r4 f4-. f4-. | % 6
  r4 e4-. e4-. | % 7
  r4 f4-. f4-. | % 8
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
  \key f \major \tempo "Più mosso" 4 = 142 \mark \default f4\f f4 f4 | % 17
  f4 f4 f4 | % 18
  e4 e4 e4 | % 19
  a4 a4 a4 | % 20
  a4\< a4 a4 | % 21
  bes4 bes4 bes4 | % 22
  bes4 bes4 bes4 | % 23
  e4\! e4 e4 \breathe | % 24
  \break
  \mark \default e4\mf e4 e4 | % 25
  e4 e4 e4 | % 26
  f4 f4 f4 | % 27
  f4 f4 f4 | % 28
  f4\> f4 bes4 | % 29
  g4 g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e4 | % 31
  a4\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g4-.\mp aes8-. g8-. f4-. f4-. | % 9
  f4-. f4-. f2 | % 10
  g4-. bes8-. aes4-. g8-. aes4-. | % 11
  aes4-. bes4-. d'8.-. c'16-. aes4-. \breathe | % 12
  g2\< \tuplet 3/2 { f4-. g8-. } bes4-. | % 13
  bes4. aes8-. bes4-. c'4-. | % 14
  \tuplet 3/2 { c'8-. c'8-. bes8-. } c'4-. aes2 | % 15
  aes8-.\! bes4-. c'8-. aes2 \breathe | % 16
  \break
  \mark \default g4-.\mf aes8-. g8-. f4-. f4-. | % 17
  f4-. f4-. f2 | % 18
  g4-. bes8-. aes4-. g8-. aes4-. | % 19
  aes4-. bes4-. d'8.-. c'16-. aes4-. \breathe | % 20
  g2\< \tuplet 3/2 { f4-. g8-. } bes4-. | % 21
  bes4. aes8-. bes4-. c'4-. | % 22
  \tuplet 3/2 { c'8-. c'8-. bes8-. } c'4-. aes2 | % 23
  aes8-.\! bes4-. c'8-. aes2 \breathe | % 24
  \break
  \mark \default g4-.\f aes8-. g8-. f4-. f4-. | % 25
  f4-. f4-. f2 | % 26
  g4-. bes8-. aes4-. g8-. aes4-. | % 27
  aes4-. bes4-. d'8.-. c'16-. aes4-. \breathe | % 28
  g4-.\> bes4-. d'8.-. bes16-. c'4-. | % 29
  c'4-. d'4-. bes4-. g4-. | % 30
  f16-.^\markup { \italic "rit." } f16-. aes8-. c'4-. ees'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "Maestoso" 2 = 50 \mark \default c'4\f c'4 c'2 | % 1
  b8 b4. b2 | % 2
  c'4 c'4 c'2 | % 3
  c'8 c'4. c'2 \breathe | % 4
  c'4 c'4 c'4 c'4 | % 5
  bes8 bes4. bes2 | % 6
  b4 b4 b2 | % 7
  c'1 \breathe | % 8
  \break
  \mark \default ees2--\mp ees2-- | % 9
  f1-- | % 10
  f2-- f4 f4 | % 11
  ees4 g4 g2-- \breathe | % 12
  aes1--\< | % 13
  g2-- g4 g4 | % 14
  g4 g4 g2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \tempo "Più mosso" 2 = 54 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default f2--\ff f2-- | % 25
  g1-- | % 26
  aes2-- aes4 aes4 | % 27
  g4 f4 f2-- | % 28
  ees1--\> \breathe | % 29
  f2-- f4 f4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Adagio" 4 = 60 \mark \default d2--\p d2-- | % 1
  d2-- d2-- | % 2
  ees2-- \breathe ees2-- | % 3
  ees2-- ees2-- | % 4
  d2-- d2-- \breathe | % 5
  d2-- d2-- | % 6
  c2-- c2-- | % 7
  d2-- \breathe d2-- | % 8
  \break
  \key ees \major \mark \default ees2--\mp ees2-- | % 9
  g4 g4 ees2-- \breathe | % 10
  aes2-- aes4 aes4 | % 11
  bes4 bes4 bes4 bes4 | % 12
  bes1--\< \breathe | % 13
  bes2-- bes4 bes4 | % 14
  bes4 bes4 bes2-- | % 15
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
  \mark \default f4\mf f4 f4 f4 | % 25
  f4 f4 f2-- | % 26
  a2-- \breathe f4 f4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  bes1--\> \breathe | % 29
  g2-- g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp \breathe f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key c \major \tempo "Moderato" 4 = 58 \mark \default R1*5/4 | % 1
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
  e1~--\< e4 | % 13
  f1~-- f4 \breathe | % 14
  f1~-- f4 | % 15
  g1~--\! g4 \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default g8\mf e4 e8 g4 a2 | % 17
  a2 g4 e8 f8 a4 \breathe | % 18
  a4 g4 g4 a8 g8 e4 | % 19
  g2 f4 a2 \breathe | % 20
  g4.\< f8 f4 e4 f4 | % 21
  f4 e4 e4 f8 g8 g4 \breathe | % 22
  a2 b2. | % 23
  b4\! c'8 d'4 c'8 d'2 \breathe | % 24
  \break
  \mark \default e2.\f e2 | % 25
  f2 g4 e2 \breathe | % 26
  e2 e2. | % 27
  g2. e2 \breathe | % 28
  e2\> f2. | % 29
  f2 a2. \breathe | % 30
  b2^\markup { \italic "rit." } c'4 d'2 | % 31
  c'1~\!\mp c'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Moderato" 4 = 94 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default aes8.-.\mp ges16-. f4-. ges2 | % 9
  aes4. f8-. ees2 | % 10
  des4-. f4-. ges4-. f8-. f8-. | % 11
  ees4-. ges8-. bes4-. c'4. \breathe | % 12
  des4-.\< \tuplet 3/2 { ees4-. f8-. } ees4-. c4-. | % 13
  c8-. des8-. ees8-. f8-. ges2 | % 14
  ges4-. bes4-. aes8-. f16-. f16-. ees4-. | % 15
  ees2\! f8-. aes8-. bes4-. \breathe | % 16
  \break
  \mark \default aes8.-.\mf ges16-. f4-. ges2 | % 17
  aes4. f8-. ees2 | % 18
  des4-. f4-. ges4-. f8-. f8-. | % 19
  ees4-. ges8-. bes4-. c'4. \breathe | % 20
  des4-.\< \tuplet 3/2 { ees4-. f8-. } ees4-. c4-. | % 21
  c8-. des8-. ees8-. f8-. ges2 | % 22
  ges4-. bes4-. aes8-. f16-. f16-. ees4-. | % 23
  ees2\! f8-. aes8-. bes4-. \breathe | % 24
  \break
  \mark \default aes8.-.\f ges16-. f4-. ges2 | % 25
  aes4. f8-. ees2 | % 26
  des4-. f4-. ges4-. f8-. f8-. | % 27
  ees4-. ges8-. bes4-. c'4. \breathe | % 28
  aes8-.\> ges16-. ges16-. f8-. f16-. des16-. bes,2 | % 29
  bes,4-. aes,8-. ges,4-. aes,8-. ges,4-. | % 30
  aes,8-.^\markup { \italic "rit." } ges,8-. bes,8-. c8-. des2 | % 31
  des1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \minor \tempo "Adagio" 4 = 52 \mark \default bes2--\pp bes4-- | % 1
  a2-- a4-- | % 2
  bes2-- \breathe bes4-- | % 3
  a2-- a4-- | % 4
  bes2-- bes4-- | % 5
  bes2-- \breathe bes4-- | % 6
  a2-- a4-- | % 7
  des'2-- des'4-- | % 8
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
  \key bes \minor \tempo "Più mosso" 4 = 56 \mark \default f4\mp f4 f4 | % 17
  ees4 ees4 ees4 | % 18
  f4 f4 f4 \breathe | % 19
  ees4 ees4 ees4 | % 20
  a4\< a4 a4 | % 21
  f4 f4 bes4 \breathe | % 22
  bes4 bes4 bes4 | % 23
  a4\! a4 a4 | % 24
  \break
  \mark \default f4\p f4 a4 \breathe | % 25
  bes4 bes4 bes4 | % 26
  a4 a4 a4 | % 27
  a4 a4 a4 \breathe | % 28
  bes4\> bes4 ges4 | % 29
  aes4 aes4 aes4 | % 30
  a4^\markup { \italic "rit." } a4 a4 \breathe | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Tempo di valse" 4 = 120 \mark \default r4 aes4-.\mp aes4-. | % 1
  r4 aes4-. aes4-. | % 2
  r4 g4-. g4-. | % 3
  r4 g4-. g4-. | % 4
  r4 aes4-. aes4-. | % 5
  r4 aes4-. aes4-. | % 6
  r4 g4-. g4-. | % 7
  r4 aes4-. aes4-. | % 8
  \break
  \key des \major \mark \default aes4\mf aes4 f4 | % 9
  f4 f4 f4 | % 10
  ges4 ges4 ees4 | % 11
  ees4 ees4 ees4 | % 12
  aes4\< aes4 f4 | % 13
  ees4 ees4 ges4 \breathe | % 14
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
  \mark \default g4 g4 bes4 | % 25
  g4 g4 g4 | % 26
  aes4 aes4 ees4 | % 27
  aes4 f4 f4 | % 28
  aes4\> f4 f4 | % 29
  f4 bes4 f4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g4 | % 31
  ees4\!\mp ees4 ees4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Allegretto" 4 = 88 \mark \default r4 aes4-.\mf r4 aes4-. | % 1
  r4 bes4-. r4 bes4-. | % 2
  r4 aes4-. r4 aes4-. | % 3
  r4 g4-. r4 g4-. | % 4
  r4 aes4-. r4 aes4-. | % 5
  r4 des'4-. r4 des'4-. | % 6
  r4 c'4-. r4 c'4-. | % 7
  r4 c'4-. r4 c'4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 88 \mark \default e4\mp g4 e4 | % 9
  f4 f4 f4 | % 10
  f4 f4 f4 | % 11
  e4 e4 e4 | % 12
  aes4\< f4 aes4 \breathe | % 13
  bes4 bes4 bes4 | % 14
  f4 f4 f4 | % 15
  e4\! e4 e4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 95 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default e4\f e4 e4 e4 | % 25
  aes4 aes4 aes2-- | % 26
  g2-- e4 e4 | % 27
  g4 g4 g4 g4 \breathe | % 28
  f1--\> | % 29
  g2-- bes4 bes4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes2-- | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Andante" 4 = 76 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default g2.--\mp | % 9
  f2.-- | % 10
  ees2.-- | % 11
  d2.-- \breathe | % 12
  c2.--\< | % 13
  bes,2.-- | % 14
  c2.-- | % 15
  d2.--\! \breathe | % 16
  \break
  \mark \default bes4.\mf bes8 d'4 | % 17
  d'8 bes4 c'4 c'8 | % 18
  c'4 aes8 f4 g8 | % 19
  g4 f4. aes8 \breathe | % 20
  aes2\< c'8 ees'8 | % 21
  ees'4. d'8 d'4 | % 22
  c'8 bes4 g4 aes8 | % 23
  f2.\! \breathe | % 24
  \break
  \mark \default bes2.\f | % 25
  bes4 aes4 c'4 | % 26
  c'4 bes2 | % 27
  bes2 d'4 \breathe | % 28
  ees'2.\> | % 29
  ees'2. | % 30
  d'2^\markup { \italic "rit." } ees'4 | % 31
  ees'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key g \major \tempo "Moderato" 4 = 72 \mark \default g2--\p g2-- g4-- | % 1
  fis2-- fis2-- fis4-- | % 2
  g2-- \breathe g2-- g4-- | % 3
  fis2-- fis2-- fis4-- | % 4
  g2-- g2-- \breathe g4-- | % 5
  e2-- e2-- e4-- | % 6
  fis2-- fis2-- fis4-- \breathe | % 7
  g2-- g2-- g4-- | % 8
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
  \key g \major \tempo "Più mosso" 4 = 77 \mark \default g4\f g4 g4 g4 g4 | % 17
  fis4 fis4 fis4 fis4 fis4 | % 18
  g4 g4 g4 g4 g4 \breathe | % 19
  e4 e4 e4 e4 e4 | % 20
  g4\< g4 g4 e4 e4 | % 21
  g4 g4 g4 g4 g4 \breathe | % 22
  a4 a4 a4 a4 a4 | % 23
  fis4\! fis4 fis4 fis4 fis4 | % 24
  \break
  \mark \default fis4\mf fis4 fis4 a4 a4 \breathe | % 25
  g4 g4 g4 g4 g4 | % 26
  g4 g4 g4 e4 e4 | % 27
  fis4 fis4 fis4 fis4 fis4 \breathe | % 28
  g4\> g4 g4 e4 e4 | % 29
  e4 e4 e4 e4 e4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 fis4 fis4 \breathe | % 31
  g4\!\mp g4 g4 g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ges \major \tempo "Moderato" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default des'4-.\mp bes2. | % 9
  aes8-. f8-. ges8-. aes8-. bes2 | % 10
  \tuplet 3/2 { bes4-. aes8-. } ces'4-. aes2 | % 11
  ges4-. bes4-. des'4-. ees'8-. f'8-. \breathe | % 12
  des'4-.\< ees'8-. des'16-. ees'16-. des'2 | % 13
  des'4. f'8-. ees'2 | % 14
  ees'4. des'8-. des'4-. ees'4-. | % 15
  ees'8-.\! f'8-. ees'4-. ees'2 \breathe | % 16
  \break
  \mark \default des'4-.\mf bes2. | % 17
  aes8-. f8-. ges8-. aes8-. bes2 | % 18
  \tuplet 3/2 { bes4-. aes8-. } ces'4-. aes2 | % 19
  ges4-. bes4-. des'4-. ees'8-. f'8-. \breathe | % 20
  des'4-.\< ees'8-. des'16-. ees'16-. des'2 | % 21
  des'4. f'8-. ees'2 | % 22
  ees'4. des'8-. des'4-. ees'4-. | % 23
  ees'8-.\! f'8-. ees'4-. ees'2 \breathe | % 24
  \break
  \mark \default des4-.\f bes,2. | % 25
  aes,8-. f,8-. ges,8-. aes,8-. bes,2 | % 26
  \tuplet 3/2 { bes,4-. aes,8-. } ces4-. aes,2 | % 27
  ges,4-. bes,4-. des4-. ees8-. f8-. \breathe | % 28
  ges8-.\> ees8-. des8-. ces8-. des2 | % 29
  ees2 ces4-. des4-. | % 30
  des4-.^\markup { \italic "rit." } f4-. ges8-. aes16-. ges16-. aes4-. | % 31
  ges1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Rock" 4 = 118 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees2--\mp ges2-- | % 9
  ges4 ges4 bes2-- | % 10
  aes2-- f4 f4 | % 11
  f4 f4 aes4 aes4 | % 12
  bes1--\< \breathe | % 13
  bes2-- aes4 bes4 | % 14
  ees4 ees4 ges2-- | % 15
  f2--\! f4 f4 | % 16
  \break
  \tempo "Più mosso" 4 = 127 \mark \default ees2--\f ges2-- | % 17
  ges4 ges4 ees2-- \breathe | % 18
  ges2-- ees4 ees4 | % 19
  ees4 ees4 ges4 ges4 | % 20
  f1--\< | % 21
  f4 f4 f4 f4 | % 22
  ees4 ees4 ges2-- \breathe | % 23
  f2--\! f4 f4 | % 24
  \break
  \mark \default ees4\ff ees4 ees4 ees4 | % 25
  ges4 ges4 ges2-- | % 26
  aes2-- aes4 aes4 | % 27
  bes4 bes4 bes4 bes4 \breathe | % 28
  ees1--\> | % 29
  f2-- f4 aes4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes2-- | % 31
  ges2--\!\mp ges4 ges4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key c \minor \tempo "Andante" 4. = 36 \mark \default ees'2--\pp ees'2-- ees'2-- | % 1
  ees'2-- ees'2-- \breathe ees'2-- | % 2
  c'2-- c'2-- c'2-- | % 3
  b2-- \breathe b2-- b2-- | % 4
  ees'2-- ees'2-- ees'2-- \breathe | % 5
  b2-- b2-- b2-- | % 6
  b2-- b2-- \breathe b2-- | % 7
  c'2-- c'2-- c'2-- | % 8
  \break
  \key ees \major \mark \default f4\p f4 bes4 f4 f4 f4 \breathe | % 9
  g4 g4 bes4 bes4 g4 g4 | % 10
  ees4 ees4 aes4 ees4 ees4 ees4 \breathe | % 11
  f4 f4 aes4 aes4 f4 f4 | % 12
  f4\< f4 f4 f4 f4 aes4 \breathe | % 13
  g4 g4 g4 g4 g4 ees4 | % 14
  ees4 ees4 aes4 aes4 aes4 ees4 \breathe | % 15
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
  \mark \default g4 g4 g4 g4 g4 f4 | % 25
  g4 f4 f4 f4 g4 g4 \breathe | % 26
  ees4 ees4 ees4 ees4 ees4 ees4 | % 27
  f4 f4 g4 g4 f4 f4 \breathe | % 28
  ees4\> ees4 ees4 ees4 ees4 ees4 | % 29
  f4 f4 f4 f4 f4 f4 \breathe | % 30
  f4^\markup { \italic "rit." } f4 f4 f4 f4 f4 | % 31
  ees4\!\mp ees4 ees4 ees4 ees4 ees4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 des'4-.\mp r4 des'4-. | % 9
  r4 des'4-. r4 des'4-. | % 10
  r4 des'4-. r4 des'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 des'4-.\< r4 des'4-. | % 13
  r4 des'4-. r4 des'4-. | % 14
  r4 des'4-. r4 des'4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default aes2.\mf bes4 | % 17
  bes2 aes2 | % 18
  ges8 ees16 des16 f8 aes16 ges16 aes2 \breathe | % 19
  aes4 c'8 bes8 ges4 ges4 | % 20
  aes16\< bes16 aes8 ges4 ees2 | % 21
  f4 des4 ees8 c16 des16 f4 \breathe | % 22
  ges4 aes4 ges8. f16 ees4 | % 23
  ees4.\! c8 des4 c4 | % 24
  \break
  \mark \default aes1\f \breathe | % 25
  bes2 des'2 | % 26
  des'1 | % 27
  ees'2 \breathe f'4 ees'4 | % 28
  des'1\> | % 29
  des'1 \breathe | % 30
  c'1^\markup { \italic "rit." } | % 31
  des'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \minor \tempo "Allegro" 4 = 100 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default des4-.\mp c8.-. aes,16-. bes,2 | % 9
  bes,8-. des8-. f4-. ges2 | % 10
  ges4-. aes8-. ges16-. ees16-. des2 | % 11
  c8-. bes,8-. a,16-. ges,16-. a,16-. bes,16-. c2 \breathe | % 12
  des2\< des4. des8-. | % 13
  \tuplet 3/2 { des8-. ees8-. f8-. } des4-. ees2 | % 14
  ees8-. f4-. ges4-. aes4-. f8-. | % 15
  f4-.\! ees2. \breathe | % 16
  \break
  \mark \default des4-.\mf c8.-. aes,16-. bes,2 | % 17
  bes,8-. des8-. f4-. ges2 | % 18
  ges4-. aes8-. ges16-. ees16-. des2 | % 19
  c8-. bes,8-. a,16-. ges,16-. a,16-. bes,16-. c2 \breathe | % 20
  des2\< des4. des8-. | % 21
  \tuplet 3/2 { des8-. ees8-. f8-. } des4-. ees2 | % 22
  ees8-. f4-. ges4-. aes4-. f8-. | % 23
  f4-.\! ees2. \breathe | % 24
  \break
  \mark \default des4-.\f c8.-. aes,16-. bes,2 | % 25
  bes,8-. des8-. f4-. ges2 | % 26
  ges4-. aes8-. ges16-. ees16-. des2 | % 27
  c8-. bes,8-. a,16-. ges,16-. a,16-. bes,16-. c2 \breathe | % 28
  bes,8-.\> ges,4-. aes,4-. ges,4-. bes,8-. | % 29
  bes,2 des4. f8-. | % 30
  f2.^\markup { \italic "rit." } a4-. | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "The dotted rhythms bounce: play the short note short and light.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key bes \major \tempo "Allegretto" 4. = 66 \mark \default r8 d'8-.\mf d'8-. r8 d'8-. d'8-. | % 1
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 2
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 3
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. | % 4
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 5
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 6
  r8 a8-. a8-. r8 a8-. a8-. | % 7
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 8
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
  \key bes \major \tempo "Più mosso" 4. = 71 \mark \default f4\f f4 f4 | % 17
  f4 f4 a4 | % 18
  f4 f4 f4 | % 19
  ees4 f4 f4 | % 20
  g4\< g4 g4 | % 21
  f4 bes4 f4 \breathe | % 22
  ees4 ees4 g4 | % 23
  a4\! a4 a4 | % 24
  \break
  \mark \default f4\mf a4 f4 | % 25
  ees4 ees4 g4 | % 26
  f4 f4 f4 | % 27
  f4 ees4 ees4 \breathe | % 28
  bes4\> g4 g4 | % 29
  g4 ees4 ees4 | % 30
  a4^\markup { \italic "rit." } a4 a4 | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Andante" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key des \major \mark \default bes4\mp bes4 bes4 ges4 | % 9
  ees4 ees4 ees2-- | % 10
  ees2-- \breathe ees4 ees4 | % 11
  aes4 aes4 aes4 aes4 | % 12
  bes2--\< bes4 bes4 \breathe | % 13
  ges4 ges4 ges4 ees4 | % 14
  aes4 aes4 aes2-- | % 15
  f2--\! \breathe f4 f4 | % 16
  \break
  \key aes \major \mark \default ees4\f ees4 ees4 ees4 | % 17
  g4 g4 g2-- \breathe | % 18
  aes2-- aes4 aes4 | % 19
  bes4 bes4 bes4 bes4 | % 20
  bes2--\< \breathe bes4 g4 | % 21
  ees4 ees4 ees4 ees4 | % 22
  f4 f4 f2-- \breathe | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default ees4\mf ees4 ees4 g4 | % 25
  bes4 bes4 bes2-- \breathe | % 26
  ees2-- ees4 ees4 | % 27
  g4 g4 g4 g4 | % 28
  aes2--\> \breathe aes4 f4 | % 29
  f4 f4 f4 f4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- \breathe | % 31
  ees2--\!\mp ees4 ees4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Bossa nova" 4 = 116 \mark \default r8 aes8-.\mf r8 aes8-. r8 aes8-. r8 aes8-. | % 1
  r8 aes8-. r8 aes8-. r4 aes4-. | % 2
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 3
  r8 bes8-. r8 bes8-. r4 bes4-. | % 4
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 5
  r8 des'8-. r8 des'8-. r4 des'4-. | % 6
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 7
  r8 f'8-. r8 f'8-. r4 f'4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 116 \mark \default f4\mp f4 f4 | % 9
  aes4 aes4 aes4 | % 10
  e4 e4 e4 | % 11
  g4 g4 g4 | % 12
  f4\< f4 f4 | % 13
  g4 g4 g4 \breathe | % 14
  f4 f4 f4 | % 15
  e4\! e4 e4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 125 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default e4\f e4 e4 e4 | % 25
  g4 g4 g2-- | % 26
  f2-- f4 f4 | % 27
  aes4 aes4 aes4 f4 | % 28
  f2--\> f4 bes4 \breathe | % 29
  g4 g4 g4 bes4 | % 30
  bes4^\markup { \italic "rit." } bes4 bes2-- | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key c \major \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default g1~--\mp g4 | % 9
  a1~-- a4 | % 10
  a1~-- a4 \breathe | % 11
  b1~-- b4 | % 12
  c'1~--\< c'4 | % 13
  c'1~-- c'4 \breathe | % 14
  d'1~-- d'4 | % 15
  d'1~--\! d'4 | % 16
  \break
  \mark \default g,2\mf \breathe a,2. | % 17
  a,8 b,4 d8 e4 f2 | % 18
  e2 d2. \breathe | % 19
  d2 b,4 g,8 b,8 g,4 | % 20
  g,4\< a,8 g,16 a,16 b,4 c2 | % 21
  c4 d4 c4 c8 b,8 d4 \breathe | % 22
  d4 c8 e16 g16 f4 e2 | % 23
  g4\! e8 d16 e16 g4 a2 | % 24
  \break
  \mark \default c2\f \breathe d4 c2 | % 25
  c2 d2. | % 26
  e2. \breathe f2 | % 27
  g4 f4 f4 a2 | % 28
  g2\> f2. \breathe | % 29
  f2 g2. | % 30
  g2^\markup { \italic "rit." } f4 d2 | % 31
  c1~\!\mp c4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Lento" 4 = 50 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key des \major \mark \default ees4\p ees4 ees4 ees4 | % 9
  f1-- \breathe | % 10
  ees2-- ees4 ees4 | % 11
  ees4 ees4 ees2-- \breathe | % 12
  f2--\< f4 f4 | % 13
  f4 f4 f4 bes4 \breathe | % 14
  ges4 ges4 ges2-- | % 15
  f2--\! f4 f4 \breathe | % 16
  \break
  \key ges \major \tempo "Più mosso" 4 = 54 \mark \default f4\mp f4 f4 f4 | % 17
  bes1-- | % 18
  bes2-- \breathe bes4 bes4 | % 19
  bes4 bes4 bes2-- | % 20
  ees2--\< ees4 aes4 \breathe | % 21
  f2-- f4 f4 | % 22
  ges4 ges4 ges2-- | % 23
  f2--\! \breathe f4 f4 | % 24
  \break
  \mark \default aes4\p aes4 aes4 f4 | % 25
  aes1-- \breathe | % 26
  bes2-- bes4 bes4 | % 27
  f4 f4 f2-- | % 28
  ges2--\> \breathe ges4 bes4 | % 29
  aes4 aes4 aes4 ees4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Allegro" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ges4-.\mp ees16-. des16-. ces16-. des16-. f4-. ges4-. | % 9
  f2 ees8-. f8-. ees4-. | % 10
  ees4-. ges8.-. ees16-. ges2 | % 11
  f4-. f4-. aes2 \breathe | % 12
  ges,8-.\< aes,4-. ges,4-. f,4-. ges,8-. | % 13
  aes,4-. bes,8.-. aes,16-. bes,2 | % 14
  ces4-. des8.-. ces16-. des2 | % 15
  d2\! \breathe f2 | % 16
  \break
  \mark \default ges4-.\mf ees16-. des16-. ces16-. des16-. f4-. ges4-. | % 17
  f2 ees8-. f8-. ees4-. | % 18
  ees4-. ges8.-. ees16-. ges2 \breathe | % 19
  f4-. f4-. aes2 | % 20
  ges,8-.\< aes,4-. ges,4-. f,4-. ges,8-. | % 21
  aes,4-. bes,8.-. aes,16-. bes,2 | % 22
  ces4-. des8.-. ces16-. des2 \breathe | % 23
  d2\! f2 | % 24
  \break
  \mark \default ges4-.\f ees16-. des16-. ces16-. des16-. f4-. ges4-. | % 25
  f2 ees8-. f8-. ees4-. | % 26
  ees4-. ges8.-. ees16-. ges2 \breathe | % 27
  f4-. f4-. aes2 | % 28
  \tuplet 3/2 { ges4-.\> ges8-. } f4-. aes2 | % 29
  aes4-. ges16-. aes16-. bes16-. aes16-. bes4-. ces'4-. | % 30
  bes4-.^\markup { \italic "rit." } ges4-. ges4-. \tuplet 3/2 { ees8-. d8-. ees8-. \breathe } | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key bes \major \tempo "Vivace" 4 = 98 \mark \default bes4--\mf bes2-- bes4-- r4 | % 1
  bes4-- bes2-- bes4-- r4 | % 2
  bes4-- bes2-- bes4-- r4 | % 3
  a4-- a2-- a4-- r4 | % 4
  bes4-- bes2-- bes4-- r4 | % 5
  bes4-- bes2-- bes4-- r4 | % 6
  a4-- a2-- a4-- r4 | % 7
  bes4-- bes2-- bes4-- r4 | % 8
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
  \tempo "Più mosso" 4 = 105 \mark \default f4 f4 f4 bes4 bes4 | % 17
  bes4 bes4 bes4 bes4 bes4 | % 18
  bes4 bes4 bes4 g4 g4 | % 19
  a4 a4 a4 a4 a4 \breathe | % 20
  a4\< a4 a4 a4 a4 | % 21
  bes4 bes4 bes4 bes4 bes4 | % 22
  ees4 ees4 ees4 g4 g4 | % 23
  a4\! a4 a4 a4 a4 \breathe | % 24
  \break
  \mark \default f4\f f4 f4 f4 f4 | % 25
  ees4 f4 f4 ees4 ees4 | % 26
  f4 f4 f4 bes4 bes4 | % 27
  bes4 bes4 bes4 bes4 bes4 \breathe | % 28
  bes4\> bes4 bes4 g4 g4 | % 29
  g4 g4 g4 g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a4 a4 a4 | % 31
  f4\!\mp f4 f4 f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key des \major \tempo "Jig tempo" 4. = 76 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key ges \major \mark \default ges4\mp ges4 bes4 | % 9
  ges4 ges4 ges4 | % 10
  ees4 ees4 ees4 | % 11
  f4 f4 f4 | % 12
  ges4\< ges4 bes4 | % 13
  aes4 aes4 ees4 \breathe | % 14
  ges4 ges4 ees4 | % 15
  bes4\! bes4 bes4 | % 16
  \break
  \key des \major \mark \default aes4\f aes4 f4 | % 17
  aes4 aes4 aes4 | % 18
  f4 f4 aes4 | % 19
  f4 f4 f4 \breathe | % 20
  ges4\< ges4 bes4 | % 21
  ges4 ges4 ges4 | % 22
  ges4 ges4 ges4 | % 23
  ees4\! ees4 ees4 | % 24
  \break
  \mark \default ees4\mf ees4 ees4 | % 25
  ges4 ges4 ges4 \breathe | % 26
  aes4 aes4 f4 | % 27
  f4 f4 f4 | % 28
  ges4\> ges4 ges4 | % 29
  ees4 ees4 ees4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees4 | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \minor \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default bes2.--\mp | % 9
  c'2.-- | % 10
  bes2.-- | % 11
  a2.-- \breathe | % 12
  bes2.--\< | % 13
  bes2.-- | % 14
  bes2.-- | % 15
  c'2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default f4\mf ges4. aes8 | % 17
  aes4. bes8 bes4 | % 18
  bes4 aes8 bes4 des'8 | % 19
  c'4 des'8 des'16 ees'16 f'4 \breathe | % 20
  f'8\< ees'8 f'4 ees'4 | % 21
  ees'2. | % 22
  des'4 ees'8. f'16 ees'4 | % 23
  f'4\! ees'8 c'16 des'16 ees'4 \breathe | % 24
  \break
  \mark \default f2.\f | % 25
  ees2 f4 | % 26
  ges2 aes4 | % 27
  a2 \breathe bes4 | % 28
  bes4\> des'2 | % 29
  ees'4 des'4 des'4 | % 30
  c'4^\markup { \italic "rit." } bes2 \breathe | % 31
  bes2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes4-.\mp aes4-. f4-. ees8-. f8-. | % 9
  f4-. aes4-. bes16-. c'16-. bes8-. c'4-. | % 10
  c'4-. d'8.-. c'16-. ees'2 \breathe | % 11
  \tuplet 3/2 { ees'8-. f'8-. f'8-. } d'4-. ees'2 | % 12
  bes8-.\< aes8-. g4-. bes2 | % 13
  bes4-. c'8-. c'8-. d'4-. c'4-. \breathe | % 14
  c'2 ees'4. c'8-. | % 15
  c'4-.\! bes4-. aes4. bes8-. | % 16
  \break
  \mark \default bes4-.\mf aes4-. f4-. ees8-. f8-. \breathe | % 17
  f4-. aes4-. bes16-. c'16-. bes8-. c'4-. | % 18
  c'4-. d'8.-. c'16-. ees'2 | % 19
  \tuplet 3/2 { ees'8-. f'8-. f'8-. } d'4-. ees'2 \breathe | % 20
  bes8-.\< aes8-. g4-. bes2 | % 21
  bes4-. c'8-. c'8-. d'4-. c'4-. | % 22
  c'2 ees'4. c'8-. \breathe | % 23
  c'4-.\! bes4-. aes4. bes8-. | % 24
  \break
  \mark \default bes4-.\f aes4-. f4-. ees8-. f8-. | % 25
  f4-. aes4-. bes16-. c'16-. bes8-. c'4-. \breathe | % 26
  c'4-. d'8.-. c'16-. ees'2 | % 27
  \tuplet 3/2 { ees'8-. f'8-. f'8-. } d'4-. ees'2 | % 28
  ees'4-.\> d'4-. ees'4-. \tuplet 3/2 { ees'8-. d'8-. ees'8-. \breathe } | % 29
  ees'8-. d'8-. c'16-. d'16-. bes16-. bes16-. aes2 | % 30
  bes4-.^\markup { \italic "rit." } d'4-. d'4-. \tuplet 3/2 { f'8-. d'8-. ees'8-. } | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Allegretto" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key c \major \mark \default g2--\mp g2-- | % 9
  e1-- | % 10
  a2-- a4 a4 | % 11
  g4 g4 g2-- \breathe | % 12
  e1--\< | % 13
  f2-- f4 f4 | % 14
  g4 g4 g2-- | % 15
  e2--\! \breathe e4 e4 | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 95 \mark \default gis2--\mf gis2-- | % 17
  a1-- | % 18
  e2-- e4 e4 | % 19
  e4 e4 e2-- \breathe | % 20
  e1--\< | % 21
  f2-- f4 f4 | % 22
  a4 a4 f2-- | % 23
  gis2--\! gis4 gis4 \breathe | % 24
  \break
  \mark \default e4\f e4 e4 e4 | % 25
  gis1-- | % 26
  gis2-- gis4 gis4 | % 27
  gis4 gis4 gis2-- \breathe | % 28
  a1--\> | % 29
  g2-- g4 g4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \minor \tempo "Adagio" 4 = 56 \mark \default bes2--\pp bes4-- | % 1
  a2-- a4-- | % 2
  bes2-- bes4-- \breathe | % 3
  c'2-- c'4-- | % 4
  bes2-- bes4-- | % 5
  bes2-- bes4-- \breathe | % 6
  a2-- a4-- | % 7
  bes2-- bes4-- | % 8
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
  \key bes \minor \mark \default f4\mp f4 f4 | % 17
  a4 a4 a4 | % 18
  bes4 bes4 bes4 \breathe | % 19
  ees4 ees4 ees4 | % 20
  f4\< f4 f4 | % 21
  ees4 f4 f4 \breathe | % 22
  bes4 bes4 bes4 | % 23
  a4\! a4 a4 | % 24
  \break
  \mark \default a4\p a4 a4 \breathe | % 25
  a4 a4 a4 | % 26
  bes4 bes4 bes4 | % 27
  a4 a4 a4 \breathe | % 28
  bes4\> ges4 ges4 | % 29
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
  bes4 bes4 g4 | % 10
  ees4 ees4 ees4 | % 11
  aes4 aes4 f4 | % 12
  f4\< f4 f4 | % 13
  ees4 ees4 ees4 \breathe | % 14
  ees4 ees4 ees4 | % 15
  f4\! f4 f4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 110 \mark \default f4 f4 f4 f4 | % 17
  ees1-- | % 18
  f2-- f4 bes4 \breathe | % 19
  aes4 aes4 bes2-- | % 20
  g2--\< g4 bes4 | % 21
  g2-- g4 g4 | % 22
  aes4 aes4 aes2-- | % 23
  f2--\! \breathe f4 f4 | % 24
  \break
  \mark \default ees4\ff ees4 ees4 ees4 | % 25
  aes1-- | % 26
  aes2-- aes4 f4 | % 27
  ees4 ees4 g2-- \breathe | % 28
  aes2--\> aes4 aes4 | % 29
  f4 f4 f4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes4-.\mp r4 bes4-. | % 9
  r4 ees'4-. r4 ees'4-. | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  r4 des'4-. r4 des'4-. | % 12
  r4 des'4-.\< r4 des'4-. | % 13
  r4 ees'4-. r4 ees'4-. | % 14
  r4 ees'4-. r4 ees'4-. | % 15
  r4 des'4-.\! r4 des'4-. | % 16
  \break
  \mark \default des4\mf bes,4 ces8 ees8 ces4 | % 17
  bes,4. des8 ees4 ges4 | % 18
  ges2 \breathe bes4 aes4 | % 19
  aes4 ges4 aes8 ges16 ges16 aes4 | % 20
  ges4\< aes4 \tuplet 3/2 { ces'8 aes8 bes8 } bes4 | % 21
  bes4 ges4 ees8 f16 ees16 ges4 \breathe | % 22
  ges4 f8. f16 ges2 | % 23
  f8\! aes8 ges4 aes2 | % 24
  \break
  \mark \default bes,1\f \breathe | % 25
  bes,4 ces4 des4 ces4 | % 26
  ces2 ees4 ges4 | % 27
  f1 \breathe | % 28
  ges4\> f4 ges2 | % 29
  ges4 aes4 ges4 bes4 | % 30
  aes4^\markup { \italic "rit." } bes4 ges2 \breathe | % 31
  ges1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key ees \minor \tempo "Allegro" 4. = 64 \mark \default r8 ees8-.\mf ees8-. r8 ees8-. ees8-. | % 1
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 2
  r8 des8-. des8-. r8 des8-. des8-. | % 3
  r8 d8-. d8-. r8 d8-. d8-. | % 4
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 5
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 6
  r8 d8-. d8-. r8 d8-. d8-. | % 7
  r8 ees8-. ees8-. r8 ees8-. ees8-. \breathe | % 8
  \break
  \key ges \major \mark \default ges4\mp ges4 bes4 | % 9
  ges4 ges4 ges4 | % 10
  ees4 aes4 aes4 | % 11
  f4 f4 f4 | % 12
  ges4\< ges4 bes4 | % 13
  aes4 aes4 f4 \breathe | % 14
  ges4 ges4 ges4 | % 15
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
  \mark \default aes4\mf bes4 bes4 | % 25
  aes4 aes4 aes4 | % 26
  bes4 ges4 ges4 | % 27
  ees4 ees4 ees4 | % 28
  ees4\> ees4 aes4 | % 29
  f4 f4 aes4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes4 \breathe | % 31
  ges4\!\mp ges4 ges4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \major \tempo "Allegretto" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default b,2\mp a,2 | % 9
  a,8-. c4-. d4-. e4-. e8-. | % 10
  e8-. g16-. fis16-. e4-. d2 | % 11
  c4-. d8-. c4-. d8-. c4-. | % 12
  b,8-.\< a,8-. b,4-. a,2 \breathe | % 13
  a,4. c8-. b,4-. a,4-. | % 14
  \tuplet 3/2 { b,4-. d8-. } e4-. d2 | % 15
  e4-.\! c8-. e8-. c4-. b,4-. | % 16
  \break
  \mark \default b,2\mf a,2 | % 17
  a,8-. c4-. d4-. e4-. e8-. \breathe | % 18
  e8-. g16-. fis16-. e4-. d2 | % 19
  c4-. d8-. c4-. d8-. c4-. | % 20
  b,8-.\< a,8-. b,4-. a,2 | % 21
  a,4. c8-. b,4-. a,4-. | % 22
  \tuplet 3/2 { b,4-. d8-. } e4-. d2 \breathe | % 23
  e4-.\! c8-. e8-. c4-. b,4-. | % 24
  \break
  \mark \default b,2\f a,2 | % 25
  a,8-. c4-. d4-. e4-. e8-. | % 26
  e8-. g16-. fis16-. e4-. d2 | % 27
  c4-. d8-. c4-. d8-. c4-. \breathe | % 28
  \tuplet 3/2 { b,8-.\> g,8-. a,8-. } fis,4-. g,2 | % 29
  g,8-. a,4-. b,4-. c4-. d8-. | % 30
  d4-.^\markup { \italic "rit." } e4-. d8.-. e16-. g4-. | % 31
  g1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key e \minor \tempo "Waltz" 4 = 134 \mark \default r4 e4-.\mp e4-. | % 1
  r4 e4-. e4-. | % 2
  r4 d4-. d4-. | % 3
  r4 dis4-. dis4-. | % 4
  r4 e4-. e4-. | % 5
  r4 e4-. e4-. | % 6
  r4 dis4-. dis4-. | % 7
  r4 e4-. e4-. | % 8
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
  \tempo "Più mosso" 4 = 144 \mark \default g4\f e4 e4 | % 17
  e4 e4 g4 | % 18
  fis4 dis4 dis4 | % 19
  g4 g4 e4 | % 20
  g4\< e4 e4 | % 21
  e4 e4 e4 | % 22
  e4 a4 e4 | % 23
  dis4\! dis4 dis4 | % 24
  \break
  \mark \default fis4\mf dis4 dis4 \breathe | % 25
  dis4 dis4 fis4 | % 26
  g4 e4 e4 | % 27
  e4 e4 g4 | % 28
  e4\> e4 g4 | % 29
  fis4 fis4 a4 | % 30
  a4^\markup { \italic "rit." } a4 a4 | % 31
  g4\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key aes \major \tempo "Andante" 4 = 84 \mark \default r4 aes4-.\mf | % 1
  r4 aes4-. | % 2
  r4 g4-. | % 3
  r4 bes4-. | % 4
  r4 aes4-. | % 5
  r4 aes4-. | % 6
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
  f4 f4 | % 18
  ees4 ees4 | % 19
  aes4 aes4 | % 20
  bes4\< bes4 | % 21
  bes4 bes4 | % 22
  aes4 aes4 | % 23
  g4\! g4 \breathe | % 24
  \break
  \mark \default g4\f bes4 | % 25
  bes4 bes4 | % 26
  aes4 ees4 | % 27
  f4 f4 | % 28
  aes4\> f4 | % 29
  f4 bes4 | % 30
  g4^\markup { \italic "rit." } g4 | % 31
  ees4\!\mp ees4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key c \minor \tempo "Moderato" 4 = 64 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default g1~--\mp g4 | % 9
  aes1~-- aes4 | % 10
  bes1~-- bes4 \breathe | % 11
  bes1~-- bes4 | % 12
  aes1~--\< aes4 | % 13
  aes1~-- aes4 \breathe | % 14
  g1~-- g4 | % 15
  g1~--\! g4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default ees4\mf c8 aes,4 bes,8 aes,2 \breathe | % 17
  aes,2 bes,2. | % 18
  bes,4. c8 bes,4 c4 ees4 | % 19
  ees2 f4 d8 d8 d4 \breathe | % 20
  c4\< bes,4 d4 ees8 ees8 c4 | % 21
  c4 ees4 f4 ees4 d4 | % 22
  d4 ees8 g8 f4 g2 \breathe | % 23
  g2.\! f2 | % 24
  \break
  \mark \default ees2\f ees4 ees4 ees4 | % 25
  f2 f4 ees4 ees4 \breathe | % 26
  f4 ees4 f4 ees2 | % 27
  ees2 ees4 f4 aes4 | % 28
  aes4\> f4 aes4 aes4 g4 \breathe | % 29
  f2 g4 bes2 | % 30
  b2^\markup { \italic "rit." } c'2. | % 31
  c'1~\!\mp c'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Moderato" 4 = 100 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default bes4-.\mp c'8-. bes8-. bes4-. a4-. | % 9
  a2. c'4-. | % 10
  bes4. c'8-. d'4-. ees'4-. | % 11
  ees'8-. d'8-. ees'16-. f'16-. ees'16-. f'16-. ees'2 | % 12
  d'4-.\< ees'8.-. ees'16-. d'2 \breathe | % 13
  c'4-. d'4-. ees'4. d'8-. | % 14
  d'2 f'4. ees'8-. | % 15
  ees'4-.\! c'2. | % 16
  \break
  \mark \default bes4-.\mf c'8-. bes8-. bes4-. a4-. | % 17
  a2. \breathe c'4-. | % 18
  bes4. c'8-. d'4-. ees'4-. | % 19
  ees'8-. d'8-. ees'16-. f'16-. ees'16-. f'16-. ees'2 | % 20
  d'4-.\< ees'8.-. ees'16-. d'2 | % 21
  c'4-. d'4-. ees'4. d'8-. | % 22
  d'2 \breathe f'4. ees'8-. | % 23
  ees'4-.\! c'2. | % 24
  \break
  \mark \default bes4-.\f c'8-. bes8-. bes4-. a4-. | % 25
  a2. c'4-. | % 26
  bes4. c'8-. d'4-. ees'4-. \breathe | % 27
  ees'8-. d'8-. ees'16-. f'16-. ees'16-. f'16-. ees'2 | % 28
  d'4-.\> bes8.-. c'16-. bes2 | % 29
  bes4-. c'8-. ees'4-. c'4. | % 30
  c'2^\markup { \italic "rit." } a2 | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Bossa nova" 4 = 106 \mark \default r8 des'8-.\mf r8 des'8-. r8 des'8-. r8 des'8-. | % 1
  r8 bes8-. r8 bes8-. r4 bes4-. | % 2
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 3
  r8 des'8-. r8 des'8-. r4 des'4-. | % 4
  r8 des'8-. r8 des'8-. r8 des'8-. r8 des'8-. | % 5
  r8 ees'8-. r8 ees'8-. r4 ees'4-. | % 6
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 7
  r8 des'8-. r8 des'8-. r4 des'4-. | % 8
  \break
  \key aes \major \mark \default ees2--\mp ees2-- | % 9
  f1-- | % 10
  g2-- g4 g4 | % 11
  aes4 aes4 ees2-- | % 12
  aes1--\< \breathe | % 13
  bes2-- bes4 g4 | % 14
  aes4 aes4 aes2-- | % 15
  aes2--\! aes4 aes4 | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 114 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default aes4\f aes4 aes4 f4 | % 25
  f4 f4 f2-- | % 26
  ges2-- ges4 bes4 | % 27
  ges4 ges4 aes4 aes4 | % 28
  f1--\> \breathe | % 29
  ees2-- ees4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "The dotted rhythms bounce: play the short note short and light.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key bes \major \tempo "Allegretto" 4. = 62 \mark \default r8 bes8-.\mf bes8-. r8 bes8-. bes8-. | % 1
  r8 a8-. a8-. r8 a8-. a8-. | % 2
  r8 a8-. a8-. r8 a8-. a8-. | % 3
  r8 a8-. a8-. r8 a8-. a8-. | % 4
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 5
  r8 a8-. a8-. r8 a8-. a8-. | % 6
  r8 a8-. a8-. r8 a8-. a8-. | % 7
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 8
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
  f4 f4 f4 | % 18
  f4 f4 a4 | % 19
  f4 f4 f4 | % 20
  ees4\< f4 f4 | % 21
  ees4 ees4 ees4 \breathe | % 22
  bes4 bes4 bes4 | % 23
  a4\! a4 a4 | % 24
  \break
  \mark \default f4\mf a4 a4 | % 25
  a4 a4 a4 | % 26
  bes4 bes4 bes4 | % 27
  a4 a4 a4 \breathe | % 28
  bes4\> bes4 g4 | % 29
  g4 ees4 ees4 | % 30
  a4^\markup { \italic "rit." } a4 a4 | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Medium swing" 4 = 122 \mark \default r4 a4-.\mf r4 a4-. | % 1
  a4.-- a8-. r2 | % 2
  r4 g4-. r4 g4-. | % 3
  e4.-- e8-. r2 | % 4
  r4 f4-. r4 f4-. | % 5
  f4.-- f8-. r2 | % 6
  r4 e4-. r4 e4-. | % 7
  f4.-- f8-. r2 | % 8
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
  \time 4/4 \tempo "Più mosso" 4 = 131 \mark \default f4\f f4 f4 f4 | % 17
  a1-- | % 18
  e2-- e4 e4 | % 19
  g4 bes4 bes2-- | % 20
  a2--\< a4 f4 | % 21
  f2-- f4 f4 \breathe | % 22
  bes4 bes4 bes2-- | % 23
  e2--\! e4 e4 | % 24
  \break
  \mark \default e4\mf e4 e4 e4 | % 25
  g1-- | % 26
  f2-- f4 f4 | % 27
  a4 a4 f2-- \breathe | % 28
  f2--\> f4 bes4 | % 29
  g4 g4 g4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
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
  aes2.-- | % 15
  ees2.--\! \breathe | % 16
  \break
  \mark \default aes4\mf bes4 aes8 g8 | % 17
  aes4 bes4 aes4 | % 18
  aes16 g16 f16 aes16 aes4 g4 | % 19
  g2 \breathe aes8 bes8 | % 20
  c'4\< \tuplet 3/2 { des'8 ees'8 des'8 } bes4 | % 21
  \tuplet 3/2 { aes4 f8 } ees4 g4 | % 22
  f4 g4. ees8 | % 23
  ees2.\! \breathe | % 24
  \break
  \mark \default c2.\f | % 25
  c2 des4 | % 26
  des4 ees2 | % 27
  ees2. \breathe | % 28
  ees2\> f4 | % 29
  f4 g2 | % 30
  g2^\markup { \italic "rit." } aes4 | % 31
  aes2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key d \major \tempo "Moderato" 4 = 100 \mark \default r4 a4-.\mf r4 a4-. r4 | % 1
  r4 b4-. r4 b4-. r4 | % 2
  r4 b4-. r4 b4-. r4 | % 3
  r4 cis'4-. r4 cis'4-. r4 | % 4
  r4 d'4-. r4 d'4-. r4 | % 5
  r4 d'4-. r4 d'4-. r4 | % 6
  r4 cis'4-. r4 cis'4-. r4 | % 7
  r4 d'4-. r4 d'4-. r4 | % 8
  \break
  \key a \major \mark \default e4\mp e4 e4 e4 e4 | % 9
  e4 e4 a4 a4 a4 | % 10
  fis4 fis4 fis4 fis4 fis4 | % 11
  e4 e4 e4 gis4 gis4 \breathe | % 12
  a4\< a4 a4 a4 a4 | % 13
  gis4 gis4 gis4 gis4 gis4 | % 14
  a4 a4 a4 a4 a4 | % 15
  a4\! a4 a4 a4 a4 | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 108 \mark \default R1*5/4 | % 17
  R1*5/4 | % 18
  R1*5/4 | % 19
  R1*5/4 | % 20
  R1*5/4 | % 21
  R1*5/4 | % 22
  R1*5/4 | % 23
  R1*5/4 | % 24
  \break
  \mark \default e4\f e4 e4 e4 e4 | % 25
  e4 e4 e4 g4 g4 | % 26
  a4 a4 fis4 fis4 fis4 | % 27
  fis4 fis4 fis4 fis4 fis4 \breathe | % 28
  g4\> g4 g4 g4 g4 | % 29
  e4 e4 g4 g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e4 e4 e4 | % 31
  fis4\!\mp fis4 fis4 fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \minor \tempo "Moderato" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default fis2\mp d2 | % 9
  e2 d4-. cis4-. | % 10
  cis4-. d4-. fis8-. a16-. g16-. a4-. | % 11
  ais4-. g8-. ais4-. g8-. ais4-. \breathe | % 12
  d4-.\< b,8-. b,4-. a,4. | % 13
  g,2 a,2 | % 14
  a,4-. b,4-. cis4-. b,4-. | % 15
  cis2\! e4. fis8-. \breathe | % 16
  \break
  \mark \default fis2\mf d2 | % 17
  e2 d4-. cis4-. | % 18
  cis4-. d4-. fis8-. a16-. g16-. a4-. | % 19
  ais4-. g8-. ais4-. g8-. ais4-. \breathe | % 20
  d4-.\< b,8-. b,4-. a,4. | % 21
  g,2 a,2 | % 22
  a,4-. b,4-. cis4-. b,4-. | % 23
  cis2\! e4. fis8-. \breathe | % 24
  \break
  \mark \default fis2\f d2 | % 25
  e2 d4-. cis4-. | % 26
  cis4-. d4-. fis8-. a16-. g16-. a4-. | % 27
  ais4-. g8-. ais4-. g8-. ais4-. \breathe | % 28
  fis4-.\> d16-. e16-. fis16-. d16-. fis4-. e4-. | % 29
  e2 e4-. d4-. | % 30
  cis8-.^\markup { \italic "rit." } d16-. e16-. cis4-. b,2 | % 31
  b,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key des \major \tempo "Adagio" 4 = 64 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default f2--\mp f2-- | % 9
  ees1-- | % 10
  ees2-- ees4 ees4 \breathe | % 11
  aes4 f4 aes2-- | % 12
  bes1--\< | % 13
  aes2-- aes4 aes4 \breathe | % 14
  aes4 aes4 aes2-- | % 15
  ees2--\! ees4 ees4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default aes2--\f aes2-- \breathe | % 17
  ges1-- | % 18
  f2-- f4 f4 | % 19
  ees4 ges4 ees2-- | % 20
  ees1--\< \breathe | % 21
  f2-- f4 bes4 | % 22
  ges4 ges4 ees2-- | % 23
  ees2--\! ees4 ees4 | % 24
  \break
  \mark \default aes4\mf aes4 f4 f4 \breathe | % 25
  f4 f4 f2-- | % 26
  ges2-- bes4 bes4 | % 27
  ges4 ges4 ges4 ges4 | % 28
  f1--\> \breathe | % 29
  ees2-- ges4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Rhumba" 4 = 110 \mark \default r8 g8-.\mf r8 g8-. r8 g8-. r8 g8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 3
  r8 f8-. r8 f8-. r4 f4-. | % 4
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 5
  r8 g8-. r8 g8-. r4 g4-. | % 6
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 7
  r8 g8-. r8 g8-. r4 g4-. | % 8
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
  \key g \minor \mark \default fis4 fis4 fis4 a4 | % 17
  bes1-- | % 18
  a2-- a4 fis4 | % 19
  a4 fis4 a2-- | % 20
  bes2--\< bes4 g4 \breathe | % 21
  bes2-- bes4 bes4 | % 22
  g4 g4 g2-- | % 23
  fis2--\! fis4 fis4 | % 24
  \break
  \mark \default a4\f a4 a4 fis4 | % 25
  a1-- \breathe | % 26
  bes2-- bes4 bes4 | % 27
  fis4 a4 fis2-- | % 28
  g2--\> g4 bes4 | % 29
  a4 a4 a4 f4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- \breathe | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 g4-.\mp r4 g4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 aes4-. r4 aes4-. | % 11
  r4 f4-. r4 f4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 bes4-.\! r4 bes4-. | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default g2\mf f2 | % 17
  ees4 \tuplet 3/2 { f4 g8 } f4 g4 | % 18
  aes4 g4 aes2 \breathe | % 19
  bes4 g4 f4 \tuplet 3/2 { g8 aes8 g8 } | % 20
  g2.\< aes4 | % 21
  g4 f4 ees4. f8 \breathe | % 22
  ees4 f4 ees2 | % 23
  f8\! ees8 f8 ees8 f2 | % 24
  \break
  \mark \default g4\f bes4 bes4 aes4 \breathe | % 25
  g1 | % 26
  aes4 bes4 g4 f4 | % 27
  f4 g4 aes2 \breathe | % 28
  g4\> f4 g2 | % 29
  g2 bes2 | % 30
  bes2^\markup { \italic "rit." } d'4 ees'4 \breathe | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Allegro" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ges2\mp f4. aes8-. | % 9
  aes4-. ges4-. ges2 | % 10
  ges4. f8-. des4-. ces4-. | % 11
  des2 f8-. aes8-. bes4-. \breathe | % 12
  des8.-.\< ees16-. f4-. des2 | % 13
  des2 bes,4. des8-. | % 14
  \tuplet 3/2 { ces4-. bes,8-. } des4-. f2 | % 15
  f4-.\! f8-. ges4-. f8-. ges4-. \breathe | % 16
  \break
  \mark \default ges2\mf f4. aes8-. | % 17
  aes4-. ges4-. ges2 | % 18
  ges4. f8-. des4-. ces4-. | % 19
  des2 f8-. aes8-. bes4-. \breathe | % 20
  des8.-.\< ees16-. f4-. des2 | % 21
  des2 bes,4. des8-. | % 22
  \tuplet 3/2 { ces4-. bes,8-. } des4-. f2 | % 23
  f4-.\! f8-. ges4-. f8-. ges4-. \breathe | % 24
  \break
  \mark \default ges2\f f4. aes8-. | % 25
  aes4-. ges4-. ges2 | % 26
  ges4. f8-. des4-. ces4-. | % 27
  des2 f8-. aes8-. bes4-. \breathe | % 28
  bes4-.\> ces'4-. bes4-. des'8-. ces'8-. | % 29
  ces'4-. ces'4-. des'8-. ees'8-. des'4-. | % 30
  des'4-.^\markup { \italic "rit." } ces'8.-. ces'16-. aes2 | % 31
  ges1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Tempo di marcia" 4 = 112 \mark \default r4 ges4-.\mf r4 ges4-. | % 1
  r4 ees4-. r4 ees4-. | % 2
  r4 d4-. r4 d4-. | % 3
  r4 ges4-. r4 ges4-. | % 4
  r4 ges4-. r4 ges4-. | % 5
  r4 ees4-. r4 ees4-. | % 6
  r4 d4-. r4 d4-. | % 7
  r4 ges4-. r4 ges4-. | % 8
  \break
  \key ges \major \mark \default bes2--\f bes2-- | % 9
  aes1-- | % 10
  aes2-- aes4 aes4 | % 11
  bes4 ges4 ges2-- | % 12
  f1--\< \breathe | % 13
  ges2-- ges4 ges4 | % 14
  ges4 ees4 ees2-- | % 15
  bes2--\! bes4 bes4 | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4 = 120 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default f4\ff f4 aes4 aes4 | % 25
  ges4 ges4 ges2-- | % 26
  f2-- f4 f4 | % 27
  f4 f4 f4 f4 | % 28
  ees1--\> | % 29
  f2-- \breathe aes4 aes4 | % 30
  aes4^\markup { \italic "rit." } aes4 aes2-- | % 31
  ges2--\!\mp ges4 ges4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \major \tempo "Allegretto" 4 = 94 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key c \major \mark \default g2--\mp g2-- | % 9
  g1-- | % 10
  a2-- a4 a4 | % 11
  f4 g4 g2-- | % 12
  e1--\< \breathe | % 13
  f2-- f4 f4 | % 14
  g4 g4 g2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \key g \major \mark \default g2--\mf g2-- | % 17
  fis1-- \breathe | % 18
  fis2-- fis4 fis4 | % 19
  fis4 a4 a2-- | % 20
  g1--\< | % 21
  g2-- e4 g4 | % 22
  a4 a4 a2-- \breathe | % 23
  fis2--\! fis4 fis4 | % 24
  \break
  \mark \default a2--\f a2-- | % 25
  g1-- | % 26
  g2-- g4 g4 | % 27
  a4 fis4 fis2-- \breathe | % 28
  g1--\> | % 29
  a2-- e4 e4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key des \major \tempo "Allegro maestoso" 2 = 48 \mark \default aes2\f aes2 | % 1
  aes2 aes2 | % 2
  aes2 aes2 | % 3
  f2 f2 | % 4
  f2 \breathe f4 f4 | % 5
  f2 f2 | % 6
  ges2 ges2 | % 7
  f1 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 48 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 2 = 51 \mark \default aes2-- f2-- | % 17
  ees4 ees4 ees2-- | % 18
  f2-- aes4 aes4 | % 19
  aes4 aes4 aes4 aes4 | % 20
  aes1--\< \breathe | % 21
  aes4 aes4 ges4 ges4 | % 22
  ges4 ges4 bes2-- | % 23
  ees2--\! ees4 ees4 | % 24
  \break
  \mark \default aes4\ff aes4 f4 f4 | % 25
  bes4 bes4 bes2-- \breathe | % 26
  bes2-- bes4 bes4 | % 27
  aes4 aes4 aes4 aes4 | % 28
  f1--\> | % 29
  ees2-- ges4 ges4 | % 30
  ees4^\markup { \italic "rit." } ees4 ees2-- \breathe | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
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
  b1~-- b4 | % 10
  b1~-- b4 \breathe | % 11
  cis'1~-- cis'4 | % 12
  d'1~--\< d'4 | % 13
  d'1~-- d'4 \breathe | % 14
  cis'1~-- cis'4 | % 15
  cis'1~--\! cis'4 | % 16
  \break
  \mark \default a4.\mf gis8 a4 b2 \breathe | % 17
  b8 gis8 a4 gis4 gis2 | % 18
  gis4 b4 a4 b4 a4 | % 19
  a2 \breathe gis4 b2 | % 20
  a2\< fis4 a4 a4 | % 21
  b8 cis'4 b8 cis'4 b2 \breathe | % 22
  cis'2. eis'2 | % 23
  eis'2.\! fis'2 | % 24
  \break
  \mark \default a2\f \breathe b2. | % 25
  b2 gis4 b2 | % 26
  b2 gis4 e2 \breathe | % 27
  e2 gis2. | % 28
  a2\> b4 b2 | % 29
  b2 \breathe cis'2. | % 30
  cis'2.^\markup { \italic "rit." } d'2 | % 31
  fis'1~\!\mp fis'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Latin groove" 4 = 110 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key bes \major \mark \default f2--\mp f2-- | % 9
  ees1-- | % 10
  a2-- a4 a4 | % 11
  f4 f4 f2-- | % 12
  bes1--\< \breathe | % 13
  g2-- g4 g4 | % 14
  bes4 g4 g2-- | % 15
  f2--\! f4 f4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 118 \mark \default ees2--\mf ees2-- | % 17
  f1-- \breathe | % 18
  g2-- g4 g4 | % 19
  aes4 aes4 f2-- | % 20
  f1--\< | % 21
  g2-- g4 g4 | % 22
  aes4 aes4 f2-- | % 23
  f2--\! \breathe f4 f4 | % 24
  \break
  \mark \default ees2--\f ees2-- | % 25
  ees4 ees4 ees2-- | % 26
  aes2-- aes4 f4 | % 27
  aes4 aes4 aes4 aes4 | % 28
  g1--\> \breathe | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ges \major \tempo "Allegro" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default des'4-.\mp ces'4-. des'4-. \tuplet 3/2 { ces'8-. bes8-. ges8-. } | % 9
  aes4-. bes4-. ces'16-. aes16-. ges8-. aes4-. | % 10
  bes4-. des'4-. ees'4-. des'8-. ees'8-. | % 11
  ees'2 ges'2 | % 12
  ges4-.\< aes4-. ges16-. aes16-. ges8-. f4-. \breathe | % 13
  f4-. ges2. | % 14
  ges8-. bes8-. bes8-. bes8-. ces'2 | % 15
  ces'4-.\! des'4-. ces'8-. ees'16-. f'16-. des'4-. | % 16
  \break
  \mark \default des'4-.\mf ces'4-. des'4-. \tuplet 3/2 { ces'8-. bes8-. ges8-. } | % 17
  aes4-. bes4-. ces'16-. aes16-. ges8-. aes4-. \breathe | % 18
  bes4-. des'4-. ees'4-. des'8-. ees'8-. | % 19
  ees'2 ges'2 | % 20
  ges4-.\< aes4-. ges16-. aes16-. ges8-. f4-. | % 21
  f4-. ges2. | % 22
  ges8-. bes8-. bes8-. bes8-. ces'2 \breathe | % 23
  ces'4-.\! des'4-. ces'8-. ees'16-. f'16-. des'4-. | % 24
  \break
  \mark \default des4-.\f ces4-. des4-. \tuplet 3/2 { ces8-. bes,8-. ges,8-. } | % 25
  aes,4-. bes,4-. ces16-. aes,16-. ges,8-. aes,4-. | % 26
  bes,4-. des4-. ees4-. des8-. ees8-. | % 27
  ees2 \breathe ges2 | % 28
  ges4-.\> ees8-. f4-. ges4. | % 29
  ges4-. bes2. | % 30
  aes4-.^\markup { \italic "rit." } bes4-. ces'8.-. bes16-. ges4-. | % 31
  ges1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Listen so no one sticks out: the tune should float and everyone else should support." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key e \major \tempo "Andante" 4. = 38 \mark \default gis2--\pp gis2-- gis2-- | % 1
  gis2-- gis2-- \breathe gis2-- | % 2
  fis2-- fis2-- fis2-- | % 3
  fis2-- \breathe fis2-- fis2-- | % 4
  e2-- e2-- e2-- \breathe | % 5
  dis2-- dis2-- dis2-- | % 6
  dis2-- dis2-- \breathe dis2-- | % 7
  e2-- e2-- e2-- | % 8
  \break
  \mark \default dis4\p dis4 fis4 dis4 dis4 dis4 \breathe | % 9
  gis4 gis4 gis4 gis4 gis4 gis4 | % 10
  fis4 fis4 fis4 fis4 fis4 fis4 \breathe | % 11
  fis4 fis4 fis4 fis4 dis4 fis4 | % 12
  gis4\< gis4 gis4 gis4 gis4 gis4 \breathe | % 13
  a4 a4 a4 a4 a4 a4 | % 14
  e4 e4 e4 e4 e4 e4 \breathe | % 15
  dis4\! dis4 dis4 dis4 dis4 dis4 | % 16
  \break
  \tempo "Più mosso" 4. = 41 \mark \default R1*12/8 | % 17
  R1*12/8 | % 18
  R1*12/8 | % 19
  R1*12/8 | % 20
  R1*12/8 | % 21
  R1*12/8 | % 22
  R1*12/8 | % 23
  R1*12/8 | % 24
  \break
  \mark \default fis4 fis4 dis4 fis4 fis4 fis4 | % 25
  fis4 fis4 fis4 fis4 fis4 fis4 \breathe | % 26
  gis4 gis4 gis4 gis4 gis4 gis4 | % 27
  a4 a4 a4 a4 fis4 dis4 \breathe | % 28
  e4\> e4 e4 gis4 gis4 gis4 | % 29
  fis4 fis4 fis4 fis4 fis4 a4 \breathe | % 30
  dis4^\markup { \italic "rit." } dis4 dis4 dis4 dis4 dis4 | % 31
  gis4\!\mp gis4 gis4 gis4 gis4 gis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "March" 4 = 104 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \key ees \major \mark \default ees2--\f ees2-- | % 9
  g1-- | % 10
  aes2-- aes4 aes4 | % 11
  f4 aes4 bes2-- | % 12
  bes1--\< \breathe | % 13
  ees2-- ees4 ees4 | % 14
  ees4 ees4 ees2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \key bes \major \mark \default f2-- f2-- | % 17
  f1-- \breathe | % 18
  f2-- f4 f4 | % 19
  f4 a4 f2-- | % 20
  f1--\< | % 21
  a2-- a4 f4 | % 22
  ees4 ees4 g2-- \breathe | % 23
  a2--\! a4 a4 | % 24
  \break
  \mark \default f4\ff f4 bes4 bes4 | % 25
  bes4 bes4 bes2-- | % 26
  bes2-- g4 g4 | % 27
  a4 a4 a4 a4 \breathe | % 28
  bes1--\> | % 29
  g2-- g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Andante" 4 = 66 \mark \default R1*3/4 | % 1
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
  c'2.-- | % 11
  c'2.-- \breathe | % 12
  d'2.--\< | % 13
  d'2.-- | % 14
  cis'2.-- | % 15
  e'2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default a4\mf \tuplet 3/2 { bes8 d'8 c'8 } bes4 | % 17
  bes4 a4 a8 bes8 | % 18
  c'4. e'8 f'4 | % 19
  f'4 e'4 d'8 c'8 | % 20
  bes2.\< \breathe | % 21
  bes4 a4. g8 | % 22
  a2. | % 23
  a2.\! | % 24
  \break
  \mark \default a4\f g4 a4 | % 25
  bes4 a2 \breathe | % 26
  g4 g4 bes4 | % 27
  c'2. | % 28
  bes4\> bes2 | % 29
  bes4 d'4 f'4 | % 30
  e'4^\markup { \italic "rit." } f'4 d'4 \breathe | % 31
  d'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \major \tempo "Allegretto" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default cis'2\mp d'4. b8-. | % 9
  b4-. b8-. a8-. cis'4-. e'4-. | % 10
  d'2 d'4-. e'4-. | % 11
  e'16-. d'16-. fis'8-. e'4-. cis'2 \breathe | % 12
  e'2\< \tuplet 3/2 { d'4-. b8-. } gis4-. | % 13
  gis2 a2 | % 14
  a4-. cis'4-. e'8.-. fis'16-. e'4-. | % 15
  e'8-.\! d'8-. cis'16-. d'16-. fis'16-. e'16-. cis'2 \breathe | % 16
  \break
  \mark \default cis'2\mf d'4. b8-. | % 17
  b4-. b8-. a8-. cis'4-. e'4-. | % 18
  d'2 d'4-. e'4-. | % 19
  e'16-. d'16-. fis'8-. e'4-. cis'2 \breathe | % 20
  e'2\< \tuplet 3/2 { d'4-. b8-. } gis4-. | % 21
  gis2 a2 | % 22
  a4-. cis'4-. e'8.-. fis'16-. e'4-. | % 23
  e'8-.\! d'8-. cis'16-. d'16-. fis'16-. e'16-. cis'2 \breathe | % 24
  \break
  \mark \default cis2\f d4. b,8-. | % 25
  b,4-. b,8-. a,8-. cis4-. e4-. | % 26
  d2 d4-. e4-. | % 27
  e16-. d16-. fis8-. e4-. cis2 \breathe | % 28
  cis4-.\> d4-. fis4-. a4-. | % 29
  a4-. gis4-. a4. b8-. | % 30
  b4-.^\markup { \italic "rit." } a4-. gis4-. a4-. | % 31
  a1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Medium swing" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key ges \major \mark \default f4\mp f4 f4 aes4 | % 9
  bes1-- | % 10
  aes2-- aes4 aes4 | % 11
  aes4 aes4 aes2-- | % 12
  bes2--\< bes4 bes4 \breathe | % 13
  ges4 ges4 ges4 ges4 | % 14
  ges4 ges4 ges2-- | % 15
  bes2--\! bes4 bes4 | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4 = 120 \mark \default f4\f f4 f4 aes4 | % 17
  ges1-- | % 18
  f2-- \breathe f4 f4 | % 19
  f4 f4 f2-- | % 20
  ges2--\< ges4 ges4 | % 21
  ges2-- ges4 ges4 | % 22
  aes4 aes4 aes2-- | % 23
  f2--\! f4 f4 \breathe | % 24
  \break
  \mark \default f4\mf f4 f4 f4 | % 25
  f1-- | % 26
  ges2-- ges4 ees4 | % 27
  f4 f4 f2-- | % 28
  ees2--\> ees4 ges4 | % 29
  f4 f4 f4 aes4 \breathe | % 30
  aes4^\markup { \italic "rit." } aes4 aes2-- | % 31
  ges2--\!\mp ges4 ges4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key b \major \tempo "Bossa nova" 4 = 106 \mark \default r8 b8-.\mf r8 b8-. r8 b8-. r8 b8-. | % 1
  r8 ais8-. r8 ais8-. r4 ais4-. | % 2
  r8 cis'8-. r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 3
  r8 b8-. r8 b8-. r4 b4-. | % 4
  r8 ais8-. r8 ais8-. r8 ais8-. r8 ais8-. | % 5
  r8 ais8-. r8 ais8-. r4 ais4-. | % 6
  r8 ais8-. r8 ais8-. r8 ais8-. r8 ais8-. | % 7
  r8 b8-. r8 b8-. r4 b4-. | % 8
  \break
  \key e \major \mark \default gis4\mp gis4 gis4 gis4 | % 9
  a1-- | % 10
  fis2-- fis4 fis4 | % 11
  dis4 dis4 fis2-- | % 12
  gis2--\< \breathe gis4 gis4 | % 13
  a4 a4 a4 a4 | % 14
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
  \mark \default ais4\f ais4 ais4 ais4 | % 25
  dis4 dis4 dis2-- | % 26
  gis2-- gis4 gis4 | % 27
  fis4 fis4 fis4 fis4 | % 28
  dis2--\> dis4 dis4 \breathe | % 29
  gis4 gis4 gis4 gis4 | % 30
  ais4^\markup { \italic "rit." } ais4 ais2-- | % 31
  dis2--\!\mp dis4 dis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key cis \minor \tempo "Straight eighths" 4 = 122 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 122 \mark \default dis4\mp dis4 dis4 | % 9
  gis4 e4 e4 | % 10
  a4 fis4 a4 | % 11
  fis4 dis4 dis4 | % 12
  e4\< gis4 e4 | % 13
  fis4 a4 fis4 | % 14
  fis4 fis4 fis4 | % 15
  gis4\! gis4 gis4 \breathe | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 131 \mark \default e2--\f e2-- | % 17
  gis1-- | % 18
  gis2-- gis4 gis4 | % 19
  fis4 dis4 dis2-- | % 20
  dis1--\< | % 21
  dis2-- fis4 fis4 \breathe | % 22
  e4 e4 e2-- | % 23
  dis2--\! dis4 dis4 | % 24
  \break
  \mark \default e4\ff e4 gis4 gis4 | % 25
  e1-- | % 26
  dis2-- fis4 fis4 | % 27
  dis4 dis4 dis2-- \breathe | % 28
  e1--\> | % 29
  a2-- fis4 fis4 | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \minor \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ges4-.\mp r4 ges4-. | % 9
  r4 aes4-. r4 aes4-. | % 10
  r4 aes4-. r4 aes4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 ces'4-.\< r4 ces'4-. | % 13
  r4 ces'4-. r4 ces'4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 bes4-.\! r4 bes4-. | % 16
  \break
  \mark \default bes2\mf bes4. bes8 | % 17
  aes2. f4 | % 18
  f2 \breathe ges8 f8 ees4 | % 19
  ges2 \tuplet 3/2 { bes4 aes8 } ges4 | % 20
  ges8\< f4 f4 ges4 aes8 | % 21
  aes8. ces'16 ees'4 ges'2 \breathe | % 22
  f'4. d'8 ces'2 | % 23
  bes2\! \tuplet 3/2 { ges4 ees8 } ees4 | % 24
  \break
  \mark \default bes2\f aes2 \breathe | % 25
  aes1 | % 26
  aes4 ges4 ees4 f4 | % 27
  ges4 bes4 des'2 \breathe | % 28
  ces'2\> aes2 | % 29
  aes4 ces'4 des'2 | % 30
  d'2^\markup { \italic "rit." } d'4 ees'4 \breathe | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key ees \major \tempo "Alla marcia" 4 = 108 \mark \default r8 g8-.\mf r8 g8-. | % 1
  r8 g8-. r8 g8-. | % 2
  r8 f8-. r8 f8-. | % 3
  r8 f8-. r8 f8-. | % 4
  r8 ees8-. r8 ees8-. | % 5
  r8 ees8-. r8 ees8-. | % 6
  r8 d8-. r8 d8-. | % 7
  r8 ees8-. r8 ees8-. | % 8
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
  \key ees \major \tempo "Più mosso" 4 = 116 \mark \default f4\f f4 | % 17
  g4 g4 | % 18
  bes4 g4 | % 19
  bes4 bes4 | % 20
  g4\< ees4 | % 21
  ees4 ees4 | % 22
  aes4 aes4 | % 23
  f4\! f4 | % 24
  \break
  \mark \default f4\ff aes4 | % 25
  bes4 bes4 | % 26
  g4 bes4 \breathe | % 27
  g4 g4 | % 28
  aes4\> aes4 | % 29
  f4 f4 | % 30
  f4^\markup { \italic "rit." } f4 | % 31
  g4\!\mp g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \major \tempo "Allegretto" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default \tuplet 3/2 { cis8-.\mp e8-. fis8-. } e4-. gis2 | % 9
  gis8-. e16-. cis16-. b,4-. d2 | % 10
  d8-. cis4-. d8-. e2 | % 11
  e4-. fis16-. gis16-. b16-. a16-. gis4-. fis4-. \breathe | % 12
  e,4-.\< e,8-. fis,4-. gis,4. | % 13
  gis,2 fis,4. a,8-. | % 14
  \tuplet 3/2 { a,4-. b,8-. } cis4-. b,2 | % 15
  b,4.\! gis,8-. b,2 \breathe | % 16
  \break
  \mark \default \tuplet 3/2 { cis8-.\mf e8-. fis8-. } e4-. gis2 | % 17
  gis8-. e16-. cis16-. b,4-. d2 | % 18
  d8-. cis4-. d8-. e2 | % 19
  e4-. fis16-. gis16-. b16-. a16-. gis4-. fis4-. \breathe | % 20
  e,4-.\< e,8-. fis,4-. gis,4. | % 21
  gis,2 fis,4. a,8-. | % 22
  \tuplet 3/2 { a,4-. b,8-. } cis4-. b,2 | % 23
  b,4.\! gis,8-. b,2 \breathe | % 24
  \break
  \mark \default \tuplet 3/2 { cis8-.\f e8-. fis8-. } e4-. gis2 | % 25
  gis8-. e16-. cis16-. b,4-. d2 | % 26
  d8-. cis4-. d8-. e2 | % 27
  e4-. fis16-. gis16-. b16-. a16-. gis4-. fis4-. \breathe | % 28
  e2\> \tuplet 3/2 { d4-. e8-. } cis4-. | % 29
  d16-. e16-. cis16-. e16-. fis4-. d2 | % 30
  e4-.^\markup { \italic "rit." } fis8-. gis8-. fis4-. a4-. | % 31
  a1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy." } \new Staff { \clef bass \compressMMRests { \time 12/8 \key des \major \tempo "Jig tempo" 4. = 44 \mark \default r8 des'8-.\mf des'8-. r8 des'8-. des'8-. r2. | % 1
  r8 des'8-. des'8-. r8 des'8-. des'8-. r2. | % 2
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. r2. | % 3
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. r2. | % 4
  r8 des'8-. des'8-. r8 des'8-. des'8-. r2. | % 5
  r8 des'8-. des'8-. r8 des'8-. des'8-. r2. | % 6
  r8 c'8-. c'8-. r8 c'8-. c'8-. r2. | % 7
  r8 des'8-. des'8-. r8 des'8-. des'8-. r2. | % 8
  \break
  \mark \default ees4\mp aes4 aes4 aes4 ees4 ees4 | % 9
  ees4 ees4 ges4 aes4 aes4 ges4 \breathe | % 10
  ees4 ees4 ees4 ees4 ees4 ees4 | % 11
  f4 f4 f4 f4 f4 f4 \breathe | % 12
  ges4\< ees4 ees4 ges4 ges4 ges4 | % 13
  f4 f4 f4 bes4 f4 f4 \breathe | % 14
  ges4 ges4 ges4 ges4 ees4 ees4 | % 15
  ees4\! ees4 ees4 ees4 ees4 ees4 | % 16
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
  \mark \default ees4\mf ees4 ees4 ees4 ees4 ees4 | % 25
  ees4 ees4 ees4 ges4 ges4 ees4 | % 26
  f4 f4 f4 f4 f4 f4 \breathe | % 27
  f4 f4 f4 f4 f4 f4 | % 28
  ges4\> ges4 ges4 ges4 ges4 ges4 | % 29
  ees4 ees4 ees4 ees4 ges4 ges4 \breathe | % 30
  ees4^\markup { \italic "rit." } ees4 ees4 ees4 ees4 ees4 | % 31
  f4\!\mp f4 f4 f4 f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key gis \minor \tempo "Easy swing" 4 = 114 \mark \default r4 dis4-.\mf r4 dis4-. | % 1
  dis4.-- dis8-. r2 | % 2
  r4 e4-. r4 e4-. | % 3
  e4.-- e8-. r2 | % 4
  r4 fisis4-. r4 fisis4-. | % 5
  gis4.-- gis8-. r2 | % 6
  r4 fisis4-. r4 fisis4-. | % 7
  gis4.-- gis8-. r2 | % 8
  \break
  \mark \default fisis4\mp fisis4 fisis4 fisis4 | % 9
  gis4 gis4 gis2-- | % 10
  ais2-- fisis4 fisis4 | % 11
  ais4 ais4 ais4 ais4 | % 12
  fisis2--\< ais4 ais4 \breathe | % 13
  gis4 gis4 e4 e4 | % 14
  dis4 dis4 dis2-- | % 15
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
  \mark \default dis4\mf dis4 dis4 dis4 | % 25
  e4 e4 e2-- | % 26
  dis2-- dis4 fisis4 | % 27
  gis4 gis4 gis4 gis4 | % 28
  gis2--\> e4 e4 \breathe | % 29
  ais4 ais4 fis4 fis4 | % 30
  fisis4^\markup { \italic "rit." } fisis4 fisis2-- | % 31
  dis2--\!\mp dis4 dis4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \key e \major \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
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
  b1~--\! b4 | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default gis,2\mf \breathe fis,2. | % 17
  fis,4 gis,8 a,16 fis,16 gis,4 a,2 | % 18
  gis,8 gis,8 a,4 b,4 dis2 \breathe | % 19
  dis4 b,4 dis4 cis4 a,4 | % 20
  a,8\< cis8 b,4 cis4 dis2 | % 21
  e2 \breathe dis4 e2 | % 22
  e4 fis8 gis8 fis4 dis2 | % 23
  dis2\! e8 dis16 dis16 cis4 b,4 \breathe | % 24
  \break
  \mark \default b,2\f b,2. | % 25
  b,4 a,4 a,4 cis4 dis4 | % 26
  e2. \breathe fis2 | % 27
  gis4 e4 cis4 b,4 gis,4 | % 28
  a,2\> b,4 cis4 a,4 \breathe | % 29
  b,2 cis2. | % 30
  b,4^\markup { \italic "rit." } dis4 dis4 cis4 e4 | % 31
  e1~\!\mp e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Trombone 1 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ges \major \tempo "Moderato" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes2\mp aes4-. aes4-. | % 9
  aes2 f4. ges8-. | % 10
  ges16-. ees16-. ees8-. f4-. aes2 | % 11
  aes2 ces'4-. des'4-. \breathe | % 12
  ges4-.\< f8-. ees8-. ges4-. aes4-. | % 13
  \tuplet 3/2 { aes8-. f8-. ees8-. } ees4-. ees2 | % 14
  ees4-. ges4-. ges4. aes8-. | % 15
  \tuplet 3/2 { aes4-.\! ces'8-. } des'4-. ces'2 \breathe | % 16
  \break
  \mark \default bes2\mf aes4-. aes4-. | % 17
  aes2 f4. ges8-. | % 18
  ges16-. ees16-. ees8-. f4-. aes2 | % 19
  aes2 ces'4-. des'4-. \breathe | % 20
  ges4-.\< f8-. ees8-. ges4-. aes4-. | % 21
  \tuplet 3/2 { aes8-. f8-. ees8-. } ees4-. ees2 | % 22
  ees4-. ges4-. ges4. aes8-. | % 23
  \tuplet 3/2 { aes4-.\! ces'8-. } des'4-. ces'2 \breathe | % 24
  \break
  \mark \default bes2\f aes4-. aes4-. | % 25
  aes2 f4. ges8-. | % 26
  ges16-. ees16-. ees8-. f4-. aes2 | % 27
  aes2 ces'4-. des'4-. \breathe | % 28
  des'16-.\> bes16-. ges16-. aes16-. ges4-. ges2 | % 29
  ges8-. aes4-. ges8-. aes2 | % 30
  aes8-.^\markup { \italic "rit." } ces'16-. ees'16-. ges'8-. f'16-. ees'16-. ges'2 | % 31
  ges'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \minor \tempo "Allegro maestoso" 2 = 54 \mark \default f4\f f2 f4 | % 1
  aes4 aes4 aes2 | % 2
  a4 a2 a4 | % 3
  bes4 bes4 bes2 | % 4
  bes2. \breathe bes4 | % 5
  aes4 aes4 aes2 | % 6
  a4 a2 a4 | % 7
  bes1 | % 8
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
  \key bes \minor \tempo "Più mosso" 2 = 58 \mark \default f2-- f2-- | % 17
  f1-- | % 18
  f2-- f4 f4 | % 19
  ees4 ees4 ges2-- | % 20
  f1--\< | % 21
  ges2-- \breathe bes4 bes4 | % 22
  bes4 bes4 ges2-- | % 23
  a2--\! a4 a4 | % 24
  \break
  \mark \default f4\ff f4 bes4 bes4 | % 25
  ges4 ges4 bes2-- | % 26
  a2-- a4 a4 \breathe | % 27
  f4 f4 ees4 ees4 | % 28
  bes1--\> | % 29
  aes2-- aes4 aes4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

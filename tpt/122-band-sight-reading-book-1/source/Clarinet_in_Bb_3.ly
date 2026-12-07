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

\bookpart {  \header { title = "No. 1" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Easy swing" 4 = 120 \mark \default r4 a4-.\mf r4 a4-. | % 1
  a4.-- a8-. r2 | % 2
  r4 bes4-. r4 bes4-. | % 3
  bes4.-- bes8-. r2 | % 4
  r4 c'4-. r4 c'4-. | % 5
  a4.-- a8-. r2 | % 6
  r4 g4-. r4 g4-. | % 7
  a4.-- a8-. r2 | % 8
  \break
  \key bes \major \mark \default r4 d'4-.\mp r4 d'4-. | % 9
  d'4.-- d'8-. r2 | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  f'4.-- f'8-. r2 | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  g'4.-- g'8-. r2 | % 14
  r4 d'4-. r4 d'4-. | % 15
  d'4.--\! d'8-. r2 | % 16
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
  \mark \default r4 bes'4-.\mf r4 bes'4-. | % 25
  g'4.-- g'8-. r2 | % 26
  r4 f'4-. r4 f'4-. | % 27
  e'4.-- e'8-. r2 | % 28
  r4 d'4-.\> r4 d'4-. | % 29
  d'4.-- d'8-. r2 | % 30
  r4 e'4-.^\markup { \italic "rit." } r4 e'4-. | % 31
  f'4.--\!\mp f'8-. r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key a \minor \tempo "Tempo di valse" 4 = 122 \mark \default r4 c'4-.\mp c'4-. | % 1
  r4 c'4-. c'4-. | % 2
  r4 b4-. b4-. | % 3
  r4 c'4-. c'4-. | % 4
  r4 c'4-. c'4-. | % 5
  r4 a4-. a4-. | % 6
  r4 b4-. b4-. | % 7
  r4 c'4-. c'4-. | % 8
  \break
  \mark \default r4 a4-.\mf a4-. | % 9
  r4 g4-. g4-. | % 10
  r4 g4-. g4-. | % 11
  r4 a4-. a4-. | % 12
  r4 a4-.\< a4-. | % 13
  r4 a4-. a4-. | % 14
  r4 a4-. a4-. | % 15
  r4 gis4-.\! gis4-. | % 16
  \break
  \tempo "Più mosso" 4 = 131 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default b4 b4. d'8 | % 25
  e'4 f'4. d'8 | % 26
  c'4 c'4. e'8 | % 27
  f'4 g'4. e'8 | % 28
  f4\> b4. e'8 | % 29
  d'4 c'4. b8 \breathe | % 30
  e'2^\markup { \italic "rit." } b4 | % 31
  a2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Adagio" 4 = 66 \mark \default R1*3/4 | % 1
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
  a2.-- \breathe | % 11
  g2.-- | % 12
  f2.--\< | % 13
  e2.-- \breathe | % 14
  a2.-- | % 15
  g2.--\! | % 16
  \break
  \mark \default c'2.--\mf \breathe | % 17
  b2.-- | % 18
  a2.-- | % 19
  g2.-- \breathe | % 20
  f2.--\< | % 21
  e2.-- | % 22
  a2.-- \breathe | % 23
  g2.--\! | % 24
  \break
  \mark \default e'4.\f f'8 f'4 | % 25
  g'8. f'16 e'4 f'4 \breathe | % 26
  e'4 d'4 e'4 | % 27
  e'4 d'8 d'16 d'16 d'4 | % 28
  f'4\> g'8. a'16 g'4 \breathe | % 29
  g'4 f'8 a'4 b'8 | % 30
  b'2^\markup { \italic "rit." } d''4 | % 31
  c''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \major \tempo "Allegro maestoso" 2 = 50 \mark \default e'4\f e'4 e'2 | % 1
  f'4. f'4. f'4 | % 2
  f'4 f'4 f'2 | % 3
  d'4. d'4. d'4 \breathe | % 4
  e'2 e'2 | % 5
  d'4. d'4. d'4 | % 6
  d'4 d'4 d'2 | % 7
  c'1 | % 8
  \break
  \key g \major \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key c \major \tempo "Più mosso" 2 = 54 \mark \default g4-> f4 g2 | % 17
  a4-> a8 b4 a8 g4 | % 18
  b4-> a4 b2 | % 19
  c'4-> c'8 d'4 c'8 b4 \breathe | % 20
  c'4->\< b4 c'2 | % 21
  d'4-> d'8 e'4 d'8 c'4 | % 22
  a4-> g4 f2 | % 23
  g1->\! | % 24
  \break
  \mark \default r4 g4-.\ff r4 g4-. | % 25
  r4 g4-. r4 g4-. | % 26
  r4 a4-. r4 a4-. | % 27
  r4 a4-. r4 a4-. | % 28
  r4 a4-.\> r4 a4-. | % 29
  r4 a4-. r4 a4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 g4-.\!\mp r4 g4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Allegretto" 4 = 90 \mark \default r4 e'2--\mp e'4-- | % 1
  r4 e'2-- e'4-- | % 2
  r4 fis'2-- fis'4-- | % 3
  r4 fis'2-- fis'4-- | % 4
  r4 g'2-- g'4-- | % 5
  r4 a'2-- a'4-- | % 6
  r4 a'2-- a'4-- | % 7
  r4 b'2-- b'4-- | % 8
  \break
  \mark \default r4 e'4-. r4 e'4-. | % 9
  r4 e'4-. r4 e'4-. | % 10
  r4 fis'4-. r4 fis'4-. | % 11
  r4 fis'4-. r4 fis'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 a'4-. r4 a'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 b'4-.\! r4 b'4-. | % 16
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
  \mark \default b4-.\f d'4-. b4. c'8-. | % 25
  c'4-. e'4-. d'4-. b8-. c'8-. | % 26
  d'4-. fis'8-. fis'8-. e'4-. d'4-. \breathe | % 27
  dis'8-. e'4-. c'8-. e'2 | % 28
  e'2\> e'2 | % 29
  e'4-. d'8-. e'4-. fis'4. \breathe | % 30
  fis'4-.^\markup { \italic "rit." } dis'4-. e'2 | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Latin groove" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes2.\mp c'4-. | % 9
  d'4-. bes8-. a16-. g16-. bes2 | % 10
  a2. bes4-. | % 11
  c'4-. a8-. g16-. f16-. a2 \breathe | % 12
  bes2.\< a4-. | % 13
  c'2. bes4-. | % 14
  ees'2. c'4-. | % 15
  a1\! | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default r8 bes8-.\mf r8 bes8-. r8 bes8-. r8 bes8-. | % 17
  r8 bes8-. r8 bes8-. r4 bes4-. | % 18
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 19
  r8 bes8-. r8 bes8-. r4 bes4-. | % 20
  r8 bes8-.\< r8 bes8-. r8 bes8-. r8 bes8-. | % 21
  r8 c'8-. r8 c'8-. r4 c'4-. | % 22
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 23
  r8 a8-.\! r8 a8-. r4 a4-. | % 24
  \break
  \mark \default a2.\f g4-. | % 25
  fis4-. a8-. bes16-. c'16-. a2 | % 26
  bes2. a4-. | % 27
  g4-. bes8-. c'16-. d'16-. bes2 \breathe | % 28
  ees'2.\> d'4-. | % 29
  c'2. a4-. | % 30
  d'2.^\markup { \italic "rit." } a4-. | % 31
  g1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Rock" 4 = 126 \mark \default r4 d'4->\mf r4 d'4-> | % 1
  r4 d'4-> r4 d'4-> | % 2
  r4 d'4-> r4 d'4-> | % 3
  r4 d'4-> r4 d'8-> d'8-> | % 4
  r4 d'4-> r4 d'4-> | % 5
  r4 d'4-> r4 d'4-> | % 6
  r4 d'4-> r4 d'4-> | % 7
  r4 d'4-> r4 d'8-> d'8-> | % 8
  \break
  \key c \major \mark \default r4 e'4->\mp r4 e'4-> | % 9
  r4 e'4-> r4 e'4-> | % 10
  r4 f'4-> r4 f'4-> | % 11
  r4 f'4-> r4 f'8-> f'8-> | % 12
  r4 a'4->\< r4 a'4-> | % 13
  r4 a'4-> r4 a'4-> | % 14
  r4 f'4-> r4 f'4-> | % 15
  r4 e'4->\! r4 e'8-> e'8-> | % 16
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
  \mark \default r4 fis4->\ff r4 fis4-> | % 25
  r4 a4-> r4 a4-> | % 26
  r4 b4-> r4 b4-> | % 27
  r4 b4-> r4 b8-> b8-> | % 28
  r4 c'4->\> r4 c'4-> | % 29
  r4 c'4-> r4 c'4-> | % 30
  r4 a4->^\markup { \italic "rit." } r4 a4-> | % 31
  r4 b4->\!\mp r4 b8-> b8-> | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Moderato" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes'4-.\mp r4 bes'4-. | % 9
  r4 a'4-. r4 a'4-. | % 10
  r4 g'4-. r4 g'4-. | % 11
  r4 f'4-. r4 f'4-. | % 12
  r4 ees'4-.\< r4 ees'4-. | % 13
  r4 f'4-. r4 f'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 f'4-.\! r4 f'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default bes'1--\mf | % 17
  a'1-- \breathe | % 18
  g'1-- | % 19
  f'1-- | % 20
  ees'1--\< \breathe | % 21
  f'1-- | % 22
  g'1-- | % 23
  f'1--\! \breathe | % 24
  \break
  \mark \default d'4\f ees'8. g'16 f'2 | % 25
  f'4 g'4 ees'8 g'8 g'4 | % 26
  g'4. bes'8 bes'2 \breathe | % 27
  a'4 g'8 f'8 d'4 bes4 | % 28
  bes8\> a4 bes4 g4 bes8 | % 29
  bes4 a8 a16 g16 bes2 \breathe | % 30
  a4^\markup { \italic "rit." } g8 a4 bes4. | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \minor \tempo "Moderato" 4 = 84 \mark \default r4 f'2--\mp f'4-- | % 1
  r4 e'2-- e'4-- | % 2
  r4 d'2-- d'4-- | % 3
  r4 e'2-- e'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 e'2-- e'4-- | % 6
  r4 f'2-- f'4-- | % 7
  r4 a'2-- a'4-- | % 8
  \break
  \mark \default r4 f'4-. r4 f'4-. | % 9
  r4 e'4-. r4 e'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 e'4-. r4 e'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 a'4-.\! r4 a'4-. | % 16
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
  \mark \default d'8-.\f d'8-. bes8-. a8-. g2 | % 25
  g8-. a16-. g16-. g4-. bes2 | % 26
  bes2 c'4-. e'4-. \breathe | % 27
  e'4-. d'4-. e'8-. d'8-. bes4-. | % 28
  a2\> c'4-. d'4-. | % 29
  d'4-. f'8-. d'4-. e'8-. c'4-. \breathe | % 30
  cis'2^\markup { \italic "rit." } e'4. d'8-. | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Allegro moderato" 4 = 112 \mark \default a4--\mf a2-- a4-- | % 1
  a4-- a2-- a4-- | % 2
  bes4-- bes2-- bes4-- | % 3
  bes4-- bes2-- \breathe bes4-- | % 4
  g4-- g2-- g4-- | % 5
  f4-- f2-- f4-- | % 6
  g4-- g2-- g4-- | % 7
  a4-- a2-- \breathe a4-- | % 8
  \break
  \key c \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 120 \mark \default c'4-. bes8-. a4-. c'4. | % 17
  a8-. c'4-. d'8-. c'2 | % 18
  e'4-. d'8-. c'4-. e'4. | % 19
  c'8-. e'4-. f'8-. e'2 \breathe | % 20
  f'4-.\< e'8-. d'4-. f'4. | % 21
  d'8-. f'4-. g'8-. f'2 | % 22
  d'4-. c'8-. c'4-. bes4. | % 23
  c'1\! \breathe | % 24
  \break
  \mark \default d'1--\f | % 25
  d'1-- | % 26
  e'1-- | % 27
  f'1-- \breathe | % 28
  f'1--\> | % 29
  g'1-- | % 30
  g'1--^\markup { \italic "rit." } | % 31
  a'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ees \major \tempo "Moderato" 2 = 48 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \key aes \major \mark \default ees'4->\mp des'8. ees'16 g'2 | % 9
  bes'8-> bes'16 aes'16 g'4 ees'2 | % 10
  des'4-> c'8. des'16 f'2 \breathe | % 11
  aes'8-> aes'16 g'16 f'4 des'2 | % 12
  ees'4->\< f'8. ees'16 c'2 | % 13
  f'4-> g'8. f'16 des'2 \breathe | % 14
  f'4-> ees'8. ees'16 des'2 | % 15
  ees'1->\! | % 16
  \break
  \key ees \major \mark \default g'1--\f \breathe | % 17
  g'1-- | % 18
  g'1-- | % 19
  g'1-- \breathe | % 20
  g'1--\< | % 21
  aes'1-- | % 22
  aes'1-- \breathe | % 23
  bes'1--\! | % 24
  \break
  \mark \default bes2->\ff c'4. bes8 | % 25
  g1-> \breathe | % 26
  aes2-> bes4. aes8 | % 27
  f1-> | % 28
  c'4->\> c'8. bes16 bes2 \breathe | % 29
  aes4-> c'8. d'16 f'2 | % 30
  bes2.->^\markup { \italic "rit." } f'4 | % 31
  ees'1->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \minor \tempo "Andante" 4 = 64 \mark \default r4 f'2--\p f'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 a'2-- a'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 e'2-- e'4-- | % 7
  r4 f'2-- f'4-- | % 8
  \break
  \mark \default r4 f'4-.\mp r4 f'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 f'4-. r4 f'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 f'4-. r4 f'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default a1\mf | % 25
  a1 | % 26
  bes1 \breathe | % 27
  bes1 | % 28
  bes2\> bes2 | % 29
  c'2 \breathe c'2 | % 30
  a2.^\markup { \italic "rit." } a4 | % 31
  a1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Andante" 4 = 74 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 b4-.\mp r4 b4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 b4-. r4 b4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \mark \default b1--\mf | % 17
  b1-- | % 18
  c'1-- \breathe | % 19
  a1-- | % 20
  b1--\< | % 21
  b1-- \breathe | % 22
  c'1-- | % 23
  a1--\! | % 24
  \break
  \mark \default g'8\f fis'16 e'16 d'4 e'2 \breathe | % 25
  e'2 \tuplet 3/2 { d'4 d'8 } d'4 | % 26
  e'8 d'4 d'8 d'2 | % 27
  d'4. d'8 e'2 \breathe | % 28
  g'4.\> b'8 b'4 a'4 | % 29
  b'4 a'4 g'4. e'8 | % 30
  fis'2^\markup { \italic "rit." } \breathe g'2 | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Straight eighths" 4 = 120 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key f \major \mark \default r4 c'4->\mp r4 c'4-> | % 9
  r4 bes4-> r4 bes4-> | % 10
  r4 c'4-> r4 c'4-> | % 11
  r4 c'4-> r4 c'8-> c'8-> | % 12
  r4 c'4->\< r4 c'4-> | % 13
  r4 d'4-> r4 d'4-> | % 14
  r4 a4-> r4 a4-> | % 15
  r4 a4->\! r4 a8-> a8-> | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 129 \mark \default r4 bes'4->\f r4 bes'4-> | % 17
  r4 a'4-> r4 a'4-> | % 18
  r4 bes'4-> r4 bes'4-> | % 19
  r4 g'4-> r4 g'8-> g'8-> | % 20
  r4 f'4->\< r4 f'4-> | % 21
  r4 d'4-> r4 d'4-> | % 22
  r4 ees'4-> r4 ees'4-> | % 23
  r4 f'4->\! r4 f'8-> f'8-> | % 24
  \break
  \mark \default d'2.->\ff f'4 | % 25
  d'1-> | % 26
  c'2.-> ees'4 | % 27
  c'1-> | % 28
  g4.->\> c'8 f'2 \breathe | % 29
  ees'4.-> d'8 c'2 | % 30
  f'2.->^\markup { \italic "rit." } c'4 | % 31
  bes1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Moderato" 4 = 82 \mark \default r4 c'2--\mp c'4-- | % 1
  r4 a2-- a4-- | % 2
  r4 a2-- a4-- | % 3
  r4 gis2-- gis4-- | % 4
  r4 a2-- a4-- | % 5
  r4 a2-- a4-- | % 6
  r4 a2-- a4-- | % 7
  r4 gis2-- gis4-- | % 8
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 gis4-. r4 gis4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 a4-. r4 a4-. | % 15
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
  \mark \default a4-.\f b4-. c'4-. \tuplet 3/2 { b8-. d'8-. e'8-. } | % 25
  f'2 \tuplet 3/2 { a'4-. f'8-. } f'4-. | % 26
  f'4-. g'4-. a'8.-. f'16-. e'4-. | % 27
  e'4-. f'8-. e'8-. d'4-. c'4-. \breathe | % 28
  a'2\> b'4. a'8-. | % 29
  a'8-. g'4-. a'8-. c''2 | % 30
  b'4.^\markup { \italic "rit." } gis'8-. a'2 | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key c \major \tempo "Alla marcia" 4 = 106 \mark \default r8 e'8-.\mf r8 e'8-. | % 1
  r8 f'8-. r8 f'8-. | % 2
  r8 f'8-. r8 f'8-. | % 3
  r8 g'8-. r8 g'8-. | % 4
  r8 e'8-. r8 e'8-. | % 5
  r8 d'8-. r8 d'8-. | % 6
  r8 d'8-. r8 d'8-. | % 7
  r8 e'8-. r8 e'8-. | % 8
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
  \tempo "Più mosso" 4 = 114 \mark \default r8 g'8-.\f r8 g'8-. | % 17
  r8 a'8-. r8 a'8-. | % 18
  r8 g'8-. r8 g'8-. | % 19
  r8 a'8-. r8 a'8-. | % 20
  r8 g'8-.\< r8 g'8-. | % 21
  r8 g'8-. r8 g'8-. | % 22
  r8 f'8-. r8 f'8-. | % 23
  r8 d'8-.\! r8 d'8-. | % 24
  \break
  \mark \default f8.-.\ff g16-. f4-. \breathe | % 25
  e4. f8-. | % 26
  g8.-. a16-. g4-. | % 27
  f4. g8-. | % 28
  a8.-.\> a16-. g4-. | % 29
  f'8.-. e'16-. d'4-. | % 30
  d'2^\markup { \italic "rit." } | % 31
  c'2\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Vivace" 4 = 108 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key bes \major \mark \default f'4.\mp g'8-. a'4-. f'4-. | % 9
  d'2. f'4-. | % 10
  ees'4. f'8-. g'4-. ees'4-. | % 11
  c'2. ees'4-. | % 12
  f'4.\< ees'8-. d'4-. f'4-. \breathe | % 13
  g'4. f'8-. ees'4-. g'4-. | % 14
  d'4. d'8-. ees'4-. ees'4-. | % 15
  f'1\! | % 16
  \break
  \key f \major \mark \default a'4--\mf a'2-- a'4-- | % 17
  g'4-- g'2-- \breathe g'4-- | % 18
  g'4-- g'2-- g'4-- | % 19
  e'4-- e'2-- e'4-- | % 20
  f'4--\< f'2-- f'4-- | % 21
  f'4-- f'2-- f'4-- \breathe | % 22
  g'4-- g'2-- g'4-- | % 23
  e'4--\! e'2-- e'4-- | % 24
  \break
  \mark \default c'2.\f bes4-. | % 25
  a2 c'2 | % 26
  bes2. \breathe a4-. | % 27
  g2 bes2 | % 28
  d'4.\> d'8-. c'4-. c'4-. | % 29
  bes4. a8-. a4-. g4-. | % 30
  c'2.^\markup { \italic "rit." } g4-. \breathe | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key e \minor \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default b2.--\mp | % 9
  c'2.-- | % 10
  c'2.-- | % 11
  b2.-- \breathe | % 12
  g2.--\< | % 13
  c'2.-- | % 14
  c'2.-- | % 15
  b2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default b2.--\mf | % 17
  c'2.-- | % 18
  c'2.-- | % 19
  b2.-- \breathe | % 20
  g2.--\< | % 21
  c'2.-- | % 22
  c'2.-- | % 23
  b2.--\! \breathe | % 24
  \break
  \mark \default g'2\f a'8 b'8 | % 25
  c''4 a'4 b'4 | % 26
  a'4 a'4 fis'4 | % 27
  fis'2 \breathe dis'4 | % 28
  e'4\> \tuplet 3/2 { d'8 d'8 d'8 } d'4 | % 29
  e'4 \tuplet 3/2 { fis'8 a'8 a'8 } c''4 | % 30
  dis''2^\markup { \italic "rit." } fis''8 e''8 | % 31
  e''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro" 4 = 80 \mark \default r4 bes2--\mp bes4-- | % 1
  r4 c'2-- c'4-- | % 2
  r4 a2-- a4-- | % 3
  r4 a2-- a4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 c'2-- c'4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 d'2-- d'4-- | % 8
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 9
  r4 c'4-. r4 c'4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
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
  \mark \default g16-.\f a16-. bes8-. a4-. g2 | % 25
  g4. bes8-. d'2 | % 26
  c'2 \tuplet 3/2 { d'4-. c'8-. } d'4-. \breathe | % 27
  d'4-. ees'4-. fis'8.-. g'16-. a'4-. | % 28
  d'8-.\> ees'8-. d'8-. ees'8-. ees'2 | % 29
  ees'4-. c'4-. \tuplet 3/2 { a8-. bes8-. d'8-. } c'4-. \breathe | % 30
  \tuplet 3/2 { d'8-.^\markup { \italic "rit." } ees'8-. g'8-. } a'4-. g'2 | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Tempo di valse" 4 = 108 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key g \major \mark \default r4 e'4-.\mf e'4-. | % 9
  r4 d'4-. d'4-. | % 10
  r4 d'4-. d'4-. | % 11
  r4 d'4-. d'4-. | % 12
  r4 d'4-.\< d'4-. | % 13
  r4 c'4-. c'4-. | % 14
  r4 c'4-. c'4-. | % 15
  r4 d'4-.\! d'4-. | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 116 \mark \default r4 e'4-.\f e'4-. | % 17
  r4 a'4-. a'4-. | % 18
  r4 g'4-. g'4-. | % 19
  r4 g'4-. g'4-. | % 20
  r4 g'4-.\< g'4-. | % 21
  r4 e'4-. e'4-. | % 22
  r4 f'4-. f'4-. | % 23
  r4 d'4-.\! d'4-. | % 24
  \break
  \mark \default b4\mf \tuplet 3/2 { g8 b8 d'8 } b4 | % 25
  b4 c'2 | % 26
  c'4 \tuplet 3/2 { a8 c'8 e'8 } c'4 | % 27
  c'4 d'2 | % 28
  a4\> \tuplet 3/2 { a8 a8 g8 } g4 | % 29
  f'4 \tuplet 3/2 { e'8 e'8 e'8 } d'4 \breathe | % 30
  g2^\markup { \italic "rit." } d'4 | % 31
  c'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Driving rock" 4 = 120 \mark \default r4 d'4->\mf r4 d'4-> | % 1
  r4 d'4-> r4 d'4-> | % 2
  r4 d'4-> r4 d'4-> | % 3
  r4 c'4-> r4 c'8-> c'8-> | % 4
  r4 d'4-> r4 d'4-> | % 5
  r4 d'4-> r4 d'4-> | % 6
  r4 c'4-> r4 c'4-> | % 7
  r4 bes4-> r4 bes8-> bes8-> | % 8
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
  \key g \minor \mark \default r4 d'4->\f r4 d'4-> | % 17
  r4 d'4-> r4 d'4-> | % 18
  r4 d'4-> r4 d'4-> | % 19
  r4 c'4-> r4 c'8-> c'8-> | % 20
  r4 bes4->\< r4 bes4-> | % 21
  r4 bes4-> r4 bes4-> | % 22
  r4 c'4-> r4 c'4-> | % 23
  r4 a4->\! r4 a8-> a8-> | % 24
  \break
  \mark \default c'8->\ff bes4 a4 c'4 c'8 | % 25
  ees'2-> \tuplet 3/2 { c'4 d'8 } c'4 | % 26
  d'8-> c'4 bes4 d'4 d'8 | % 27
  fis'2-> \tuplet 3/2 { d'4 ees'8 } d'4 | % 28
  ees'8->\> ees'4 d'4 d'4 d'8 \breathe | % 29
  c'8-> bes4 bes4 bes4 a8 | % 30
  d'2.->^\markup { \italic "rit." } a4 | % 31
  g1->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key e \minor \tempo "Adagio" 4 = 50 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default b4\p g2-- | % 9
  g4 a4 b4 | % 10
  a4 fis2-- \breathe | % 11
  fis4 g4 a4 | % 12
  b4\< d'2-- | % 13
  c'4 e'2-- \breathe | % 14
  c'4 a2-- | % 15
  fis'2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 54 \mark \default r4 b4-.\mp r4 | % 17
  r4 b4-. r4 | % 18
  r4 a4-. r4 | % 19
  r4 a4-. r4 | % 20
  r4 g4-.\< r4 | % 21
  r4 g4-. r4 | % 22
  r4 a4-. r4 | % 23
  r4 fis4-.\! r4 | % 24
  \break
  \mark \default a4\p c'2-- | % 25
  c'4 b4 a4 | % 26
  b4 dis'2-- \breathe | % 27
  dis'4 c'4 b4 | % 28
  c'4\> b2-- | % 29
  a4 fis'2-- \breathe | % 30
  b2--^\markup { \italic "rit." } fis'4 | % 31
  e'2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Moderato" 4 = 66 \mark \default R1*3/4 | % 1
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
  bes2.-- | % 11
  a2.-- \breathe | % 12
  bes2.--\< | % 13
  bes2.-- | % 14
  bes2.-- | % 15
  a2.--\! \breathe | % 16
  \break
  \mark \default bes2.--\mf | % 17
  bes2.-- | % 18
  bes2.-- | % 19
  a2.-- \breathe | % 20
  bes2.--\< | % 21
  bes2.-- | % 22
  bes2.-- | % 23
  a2.--\! \breathe | % 24
  \break
  \mark \default d'2\f d'4 | % 25
  d'2 f'8 a'8 | % 26
  g'4 bes'2 | % 27
  c''4 d''8 c''4 bes'8 \breathe | % 28
  bes'2\> g'8 bes'8 | % 29
  bes'8 c''4 a'4 bes'8 | % 30
  c''4.^\markup { \italic "rit." } d''8 bes'4 | % 31
  bes'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Allegretto" 4 = 116 \mark \default f'4--\mf f'2-- f'4-- | % 1
  g'4-- g'2-- g'4-- | % 2
  g'4-- g'2-- g'4-- | % 3
  e'4-- e'2-- e'4-- | % 4
  f'4-- f'2-- \breathe f'4-- | % 5
  g'4-- g'2-- g'4-- | % 6
  e'4-- e'2-- e'4-- | % 7
  f'4-- f'2-- f'4-- | % 8
  \break
  \key f \major \mark \default r4 a4-.\mp r4 a4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \key d \minor \tempo "Più mosso" 4 = 125 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default \tuplet 3/2 { g4-.\f g8-. } a4-. g2 | % 25
  f2 a4-. g4-. | % 26
  \tuplet 3/2 { a4-. a8-. } bes4-. a2 | % 27
  g2 bes4-. a4-. | % 28
  \tuplet 3/2 { bes4-.\> bes8-. } a4-. a2 \breathe | % 29
  \tuplet 3/2 { g4-. bes8-. } c'4-. e'2 | % 30
  a2.^\markup { \italic "rit." } e'4-. | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \major \tempo "Allegro" 4 = 84 \mark \default r4 g'2--\mp g'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 g'2-- g'4-- | % 3
  r4 fis'2-- fis'4-- | % 4
  r4 g'2-- g'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 g'2-- g'4-- | % 7
  r4 fis'2-- fis'4-- | % 8
  \break
  \mark \default r4 g'4-. r4 g'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 g'4-. r4 g'4-. | % 11
  r4 fis'4-. r4 fis'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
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
  \mark \default g16-.\f fis16-. fis8-. g4-. fis2 | % 25
  g4-. b4-. c'4-. \tuplet 3/2 { e'8-. c'8-. b8-. } | % 26
  c'4-. b8-. d'4-. fis'8-. e'4-. | % 27
  \tuplet 3/2 { d'4-. c'8-. } d'4-. b2 \breathe | % 28
  d'8.-.\> e'16-. c'4-. e'2 | % 29
  e'4-. d'8-. e'16-. e'16-. d'2 | % 30
  d'8.-.^\markup { \italic "rit." } fis'16-. g'4-. a'2 | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Play the off-beats lightly so the groove bounces." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 100 \mark \default r4 a4-.\mf r4 a4-. | % 1
  a4.-- a8-. r2 | % 2
  r4 a4-. r4 a4-. | % 3
  bes4.-- bes8-. r2 | % 4
  r4 a4-. r4 a4-. | % 5
  a4.-- a8-. r2 | % 6
  r4 bes4-. r4 bes4-. | % 7
  a4.-- a8-. r2 | % 8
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
  \tempo "Più mosso" 4 = 108 \mark \default a2.\f bes4 | % 17
  a4 g4 a2 | % 18
  c'2. d'4 | % 19
  c'4 bes4 c'2 | % 20
  d'2.\< \breathe e'4 | % 21
  d'4 c'4 d'2 | % 22
  d'2. bes4 | % 23
  c'1\! | % 24
  \break
  \mark \default r4 e'4-.\mf r4 e'4-. | % 25
  e'4.-- e'8-. r2 | % 26
  r4 f'4-. r4 f'4-. | % 27
  f'4.-- f'8-. r2 | % 28
  r4 f'4-.\> r4 f'4-. | % 29
  g'4.-- g'8-. r2 | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  a'4.--\!\mp a'8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key a \minor \tempo "Waltz" 4 = 104 \mark \default r4 a4-.\mp a4-. | % 1
  r4 gis4-. gis4-. | % 2
  r4 gis4-. gis4-. | % 3
  r4 a4-. a4-. | % 4
  r4 a4-. a4-. | % 5
  r4 b4-. b4-. | % 6
  r4 d'4-. d'4-. | % 7
  r4 c'4-. c'4-. | % 8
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
  \key a \minor \mark \default r4 a4-.\f a4-. | % 17
  r4 b4-. b4-. | % 18
  r4 c'4-. c'4-. | % 19
  r4 d'4-. d'4-. | % 20
  r4 c'4-.\< c'4-. | % 21
  r4 d'4-. d'4-. | % 22
  r4 c'4-. c'4-. | % 23
  r4 b4-.\! b4-. | % 24
  \break
  \mark \default b8.\mf a16 b4 gis4 | % 25
  a4 g4 b8 a8 | % 26
  c'8. b16 c'4 a4 | % 27
  b4 a4 c'8 b8 | % 28
  f'8.\> f'16 e'4 e'4 \breathe | % 29
  d'8. c'16 c'4 b4 | % 30
  e'2^\markup { \italic "rit." } b4 | % 31
  a2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ees'4-.\mp r4 ees'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 aes'4-.\< r4 aes'4-. | % 13
  r4 aes'4-. r4 aes'4-. | % 14
  r4 b'4-. r4 b'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default ees'1--\mf | % 17
  f'1-- | % 18
  f'1-- \breathe | % 19
  g'1-- | % 20
  aes'1--\< | % 21
  aes'1-- \breathe | % 22
  b'1-- | % 23
  g'1--\! | % 24
  \break
  \mark \default g4\f aes8 f16 aes16 bes2 \breathe | % 25
  c'8 aes16 g16 g4 aes2 | % 26
  bes8 c'16 d'16 bes4 c'2 | % 27
  bes4. bes8 c'2 \breathe | % 28
  \tuplet 3/2 { c'8\> d'8 f'8 } ees'4 d'2 | % 29
  c'2 c'2 | % 30
  b4^\markup { \italic "rit." } aes8 g4 aes4. \breathe | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \major \tempo "Allegretto" 4 = 92 \mark \default r4 c'2--\mp c'4-- | % 1
  r4 c'2-- c'4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 b2-- b4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 c'2-- c'4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 b2-- b4-- | % 8
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 9
  r4 c'4-. r4 c'4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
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
  \mark \default c'4.\f a8-. b4-. c'4-. | % 25
  c'4. d'8-. f'4-. f'4-. | % 26
  f'2 e'4. d'8-. | % 27
  d'8-. c'8-. b4-. d'2 \breathe | % 28
  \tuplet 3/2 { e'4-.\> d'8-. } b4-. d'2 | % 29
  c'4. d'8-. f'4-. e'4-. | % 30
  d'2^\markup { \italic "rit." } d'2 | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Andante" 4 = 76 \mark \default r4 g'2--\p g'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 aes'2-- aes'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 aes'2-- aes'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 aes'2-- aes'4-- | % 7
  r4 g'2-- g'4-- | % 8
  \break
  \key bes \major \mark \default r4 a4-.\mp r4 a4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 bes4-.\! r4 bes4-. | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 82 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default bes2--\mf g2-- | % 25
  bes1-- | % 26
  aes2-- f2-- | % 27
  aes1-- \breathe | % 28
  c'4\> bes4 bes2-- | % 29
  aes4 d'4 f'2-- | % 30
  bes2.--^\markup { \italic "rit." } f'4 | % 31
  ees'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Allegro moderato" 4 = 112 \mark \default e'4--\mf e'2-- e'4-- | % 1
  e'4-- e'2-- e'4-- | % 2
  e'4-- e'2-- e'4-- | % 3
  d'4-- d'2-- d'4-- | % 4
  c'4-- c'2-- \breathe c'4-- | % 5
  c'4-- c'2-- c'4-- | % 6
  d'4-- d'2-- d'4-- | % 7
  c'4-- c'2-- c'4-- | % 8
  \break
  \key c \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key a \minor \mark \default c'16-. d'16-. c'8-. d'4-. e'2 | % 17
  c'2. e'4-. | % 18
  e'16-. f'16-. e'8-. f'4-. gis'2 | % 19
  e'2. g'4-. | % 20
  g'16-.\< a'16-. g'8-. a'4-. b'2 \breathe | % 21
  g'2. b'4-. | % 22
  f'16-. e'16-. e'8-. e'4-. d'2 | % 23
  e'1\! | % 24
  \break
  \mark \default c'1--\f | % 25
  c'1-- \breathe | % 26
  b1-- | % 27
  b1-- | % 28
  a1--\> | % 29
  b1-- | % 30
  d'1--^\markup { \italic "rit." } \breathe | % 31
  c'1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "The dotted rhythms bounce: play the short note short and light." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key bes \major \tempo "Allegretto" 4. = 40 \mark \default r8 f'8-.\mf f'8-. r8 f'8-. f'8-. r2. | % 1
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. r2. | % 2
  r8 f'8-. f'8-. r8 f'8-. f'8-. r2. | % 3
  r8 g'8-. g'8-. r8 g'8-. g'8-. r2. | % 4
  r8 f'8-. f'8-. r8 f'8-. f'8-. r2. | % 5
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. r2. | % 6
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. r2. | % 7
  r8 d'8-. d'8-. r8 d'8-. d'8-. r2. | % 8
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
  \tempo "Più mosso" 4. = 43 \mark \default r8 f'8-.\f f'8-. r8 f'8-. f'8-. r2. | % 17
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. r2. | % 18
  r8 f'8-. f'8-. r8 f'8-. f'8-. r2. | % 19
  r8 g'8-. g'8-. r8 g'8-. g'8-. r2. | % 20
  r8 g'8-.\< g'8-. r8 g'8-. g'8-. r2. | % 21
  r8 a'8-. a'8-. r8 a'8-. a'8-. r2. | % 22
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. r2. | % 23
  r8 a'8-.\! a'8-. r8 a'8-. a'8-. r2. | % 24
  \break
  \mark \default c'4.\mf ees'4 c'8 a4. g4. | % 25
  f4. g4. bes2. \breathe | % 26
  d'4. f'4 d'8 bes4. a4. | % 27
  g4. a4. c'2. \breathe | % 28
  g4.\> bes4 c'8 d'4. f'4. | % 29
  ees'4. d'4 d'8 d'4. c'4. \breathe | % 30
  f'2.^\markup { \italic "rit." } c'2. | % 31
  bes1.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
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
  r4 a4-. r4 a4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \mark \default bes1--\mf | % 17
  c'1-- | % 18
  a1-- \breathe | % 19
  bes1-- | % 20
  g1--\< | % 21
  g1-- \breathe | % 22
  a1-- | % 23
  a1--\! | % 24
  \break
  \mark \default d'16\f d'16 ees'8 d'4 d'2 \breathe | % 25
  ees'2 \tuplet 3/2 { d'4 d'8 } d'4 | % 26
  f'2 f'4 d'4 | % 27
  d'4 d'4 d'4 d'4 \breathe | % 28
  ees'4\> f'4 d'16 d'16 d'8 d'4 | % 29
  ees'16 f'16 d'16 ees'16 g'4 bes'2 | % 30
  a'2^\markup { \italic "rit." } fis'4. g'8 \breathe | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \major \tempo "Moderato waltz" 4 = 132 \mark \default r4 g4-.\mp g4-. | % 1
  r4 g4-. g4-. | % 2
  r4 a4-. a4-. | % 3
  r4 a4-. a4-. | % 4
  r4 b4-. b4-. | % 5
  r4 b4-. b4-. | % 6
  r4 c'4-. c'4-. | % 7
  r4 b4-. b4-. | % 8
  \break
  \key d \major \mark \default r4 fis'4-.\mf fis'4-. | % 9
  r4 fis'4-. fis'4-. | % 10
  r4 g'4-. g'4-. | % 11
  r4 a'4-. a'4-. | % 12
  r4 a'4-.\< a'4-. | % 13
  r4 b'4-. b'4-. | % 14
  r4 g'4-. g'4-. | % 15
  r4 fis'4-.\! fis'4-. | % 16
  \break
  \key g \major \tempo "Più mosso" 4 = 142 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default fis'2. | % 25
  fis'4 fis'2 | % 26
  g'2. | % 27
  g'4 g'2 | % 28
  g'2.\> | % 29
  a'2. | % 30
  a'2^\markup { \italic "rit." } a'4 | % 31
  b'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Allegretto" 4 = 96 \mark \default r4 a'2--\mp a'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 f'2-- f'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 e'2-- e'4-- | % 6
  r4 f'2-- f'4-- | % 7
  r4 f'2-- f'4-- | % 8
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 f'4-. r4 f'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 e'4-. r4 e'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 f'4-.\! r4 f'4-. | % 16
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
  \mark \default a2\f \tuplet 3/2 { g4-. a8-. } c'4-. | % 25
  c'4. bes8-. c'4-. d'4-. | % 26
  \tuplet 3/2 { d'8-. d'8-. c'8-. } d'4-. bes2 | % 27
  bes8-. c'4-. d'8-. bes2 \breathe | % 28
  a4-.\> c'4-. e'8.-. c'16-. d'4-. | % 29
  d'4-. e'4-. c'4-. a4-. | % 30
  g16-.^\markup { \italic "rit." } g16-. bes8-. d'4-. f'2 | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \minor \tempo "Maestoso" 2 = 50 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default d'4--\mp d'2-- d'4-- | % 9
  c'4-- c'2-- c'4-- | % 10
  cis'4-- cis'2-- cis'4-- | % 11
  d'4-- d'2-- d'4-- \breathe | % 12
  d'4--\< d'2-- d'4-- | % 13
  cis'4-- cis'2-- cis'4-- | % 14
  d'4-- d'2-- d'4-- | % 15
  cis'4--\! cis'2-- cis'4-- \breathe | % 16
  \break
  \tempo "Più mosso" 2 = 54 \mark \default f'1--\f | % 17
  e'1-- | % 18
  f'1-- | % 19
  bes'1-- | % 20
  bes'1--\< \breathe | % 21
  a'1-- | % 22
  g'1-- | % 23
  e'1--\! | % 24
  \break
  \mark \default \tuplet 3/2 { e'4->\ff d'8 } e'4 e'2 | % 25
  f'8-> d'4 e'8 d'2 \breathe | % 26
  \tuplet 3/2 { f'4-> e'8 } f'4 f'2 | % 27
  g'8-> e'4 f'8 e'2 | % 28
  \tuplet 3/2 { bes4->\> bes8 } a4 a2 | % 29
  \tuplet 3/2 { g4-> bes8 } c'4 e'2 | % 30
  a2.->^\markup { \italic "rit." } \breathe e'4 | % 31
  d'1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \major \tempo "Adagio" 4 = 60 \mark \default r4 g2--\p g4-- | % 1
  r4 g2-- g4-- | % 2
  r4 a2-- a4-- | % 3
  r4 a2-- a4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 c'2-- c'4-- | % 6
  r4 b2-- b4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \key f \major \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key c \major \mark \default e'4\f c'4 e'2-- | % 17
  g'2-- e'2-- | % 18
  g'4 e'4 g'2-- \breathe | % 19
  b'2-- g'2-- | % 20
  a4\< f4 a2-- | % 21
  c'2-- \breathe a2-- | % 22
  a4 c'4 f'2-- | % 23
  g1--\! \breathe | % 24
  \break
  \mark \default g'2\mf g'2 | % 25
  g'1 | % 26
  g'2 \breathe g'2 | % 27
  f'1 | % 28
  e'4\> e'4 e'2 \breathe | % 29
  d'4 d'4 d'2 | % 30
  d'2.^\markup { \italic "rit." } d'4 | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key d \major \tempo "Moderato" 4 = 58 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default d'1~--\mp d'4 | % 9
  d'1~-- d'4 \breathe | % 10
  d'1~-- d'4 | % 11
  cis'1~-- cis'4 \breathe | % 12
  d'1~--\< d'4 | % 13
  b1~-- b4 \breathe | % 14
  b1~-- b4 | % 15
  cis'1~--\! cis'4 \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default d'1~--\mf d'4 | % 17
  d'1~-- d'4 \breathe | % 18
  d'1~-- d'4 | % 19
  cis'1~-- cis'4 \breathe | % 20
  d'1~--\< d'4 | % 21
  b1~-- b4 \breathe | % 22
  b1~-- b4 | % 23
  cis'1~--\! cis'4 \breathe | % 24
  \break
  \mark \default d'2\f e'4 d'8 e'8 g'4 | % 25
  g'4 e'8 g'8 e'4 fis'2 \breathe | % 26
  fis'2 a'8 b'16 cis''16 e''4 d''4 | % 27
  cis''2 b'8 cis''16 d''16 cis''4 e''4 \breathe | % 28
  d''2\> b'4 cis''2 | % 29
  d''2. d''2 \breathe | % 30
  e''8^\markup { \italic "rit." } d''8 cis''4 d''4 d''2 | % 31
  d''1~\!\mp d''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Moderato" 4 = 94 \mark \default r4 g'2--\mp g'4-- | % 1
  r4 f'2-- f'4-- | % 2
  r4 ees'2-- ees'4-- | % 3
  r4 d'2-- d'4-- | % 4
  r4 ees'2-- ees'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 ees'2-- ees'4-- | % 7
  r4 d'2-- d'4-- | % 8
  \break
  \mark \default r4 g'4-. r4 g'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 ees'4-.\< r4 ees'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 ees'4-. r4 ees'4-. | % 15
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
  \mark \default ees'4-.\f \tuplet 3/2 { f'4-. g'8-. } f'4-. d'4-. | % 25
  d'8-. ees'8-. f'8-. g'8-. aes'2 | % 26
  aes'4-. c''4-. bes'8-. g'16-. g'16-. f'4-. | % 27
  f'2 g'8-. bes'8-. c''4-. \breathe | % 28
  bes'8-.\> aes'16-. aes'16-. g'8-. g'16-. ees'16-. c'2 | % 29
  c'4-. bes8-. aes4-. bes8-. aes4-. | % 30
  bes8-.^\markup { \italic "rit." } aes8-. c'8-. d'8-. ees'2 | % 31
  ees'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \minor \tempo "Adagio" 4 = 52 \mark \default r4 ees'2--\pp | % 1
  r4 d'2-- | % 2
  r4 ees'2-- | % 3
  r4 d'2-- | % 4
  r4 ees'2-- | % 5
  r4 aes'2-- | % 6
  r4 g'2-- | % 7
  r4 g'2-- | % 8
  \break
  \key ees \major \mark \default r4 g'4-.\p g'4-. | % 9
  r4 aes'4-. aes'4-. | % 10
  r4 aes'4-. aes'4-. | % 11
  r4 aes'4-. aes'4-. | % 12
  r4 g'4-.\< g'4-. | % 13
  r4 g'4-. g'4-. | % 14
  r4 aes'4-. aes'4-. | % 15
  r4 g'4-.\! g'4-. | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 56 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default r4 g'2-- | % 25
  r4 g'2-- | % 26
  r4 g'2-- | % 27
  r4 g'2-- | % 28
  r4 ees'2--\> | % 29
  r4 d'2-- | % 30
  r4 f'2--^\markup { \italic "rit." } | % 31
  r4 ees'2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Tempo di valse" 4 = 120 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key ees \major \mark \default r4 g4-.\mf g4-. | % 9
  r4 g4-. g4-. | % 10
  r4 aes4-. aes4-. | % 11
  r4 bes4-. bes4-. | % 12
  r4 bes4-.\< bes4-. | % 13
  r4 bes4-. bes4-. | % 14
  r4 g4-. g4-. | % 15
  r4 g4-.\! g4-. | % 16
  \break
  \key bes \major \mark \default r4 bes4-.\f bes4-. | % 17
  r4 bes4-. bes4-. | % 18
  r4 a4-. a4-. | % 19
  r4 bes4-. bes4-. | % 20
  r4 c'4-.\< c'4-. | % 21
  r4 c'4-. c'4-. | % 22
  r4 bes4-. bes4-. | % 23
  r4 a4-.\! a4-. | % 24
  \break
  \mark \default c'4\mf c'8. bes16 a4 | % 25
  c'4 d'8 c'8 bes4 | % 26
  d'4 d'8. c'16 bes4 | % 27
  d'4 ees'8 d'8 c'4 | % 28
  g4\> bes8. d'16 f'4 | % 29
  ees'4 d'8. d'16 c'4 \breathe | % 30
  f'2^\markup { \italic "rit." } c'4 | % 31
  bes2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Allegretto" 4 = 88 \mark \default r4 g'4-.\mf r4 g'4-. | % 1
  r4 fis'4-. r4 fis'4-. | % 2
  r4 g'4-. r4 g'4-. | % 3
  r4 fis'4-. r4 fis'4-. | % 4
  r4 g'4-. r4 g'4-. | % 5
  r4 g'4-. r4 g'4-. | % 6
  r4 fis'4-. r4 fis'4-. | % 7
  r4 bes'4-. r4 bes'4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 88 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 95 \mark \default d'4 ees'4 d'2 | % 17
  c'2. d'4 | % 18
  f'4 g'4 f'2 | % 19
  ees'2. \breathe f'4 | % 20
  g'4\< a'4 g'2 | % 21
  f'2. g'4 | % 22
  ees'4 d'4 c'2 | % 23
  d'1\! | % 24
  \break
  \mark \default r4 c'2--\f c'4-- | % 25
  r4 bes2-- bes4-- | % 26
  r4 c'2-- c'4-- | % 27
  r4 c'2-- c'4-- | % 28
  r4 bes2--\> bes4-- | % 29
  r4 a2-- a4-- | % 30
  r4 c'2--^\markup { \italic "rit." } c'4-- | % 31
  r4 bes2--\!\mp bes4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Andante" 4 = 76 \mark \default R1*3/4 | % 1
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
  a2.-- | % 11
  c'2.-- \breathe | % 12
  bes2.--\< | % 13
  a2.-- | % 14
  bes2.-- | % 15
  g2.--\! \breathe | % 16
  \break
  \mark \default c'2.--\mf | % 17
  c'2.-- | % 18
  a2.-- | % 19
  c'2.-- \breathe | % 20
  bes2.--\< | % 21
  a2.-- | % 22
  bes2.-- | % 23
  g2.--\! \breathe | % 24
  \break
  \mark \default a2\f g4 | % 25
  g2 a4 | % 26
  a4 a8 bes16 g16 e4 | % 27
  e4. f8 g4 \breathe | % 28
  f16\> e16 f16 g16 a4 bes4 | % 29
  c'2 bes4 | % 30
  c'4^\markup { \italic "rit." } \tuplet 3/2 { d'8 e'8 f'8 } e'4 | % 31
  f'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key a \major \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \key e \major \mark \default gis2.--\mp b2-- | % 9
  a2-- gis2.-- | % 10
  fis2.-- \breathe a2-- | % 11
  gis2-- fis2.-- | % 12
  gis2.--\< e2-- \breathe | % 13
  a2.-- fis2-- | % 14
  cis'2.-- a2-- | % 15
  b1~--\! b4 \breathe | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 77 \mark \default a'1~--\f a'4 | % 17
  gis'1~-- gis'4 | % 18
  a'1~-- a'4 \breathe | % 19
  fis'1~-- fis'4 | % 20
  fis'1~--\< fis'4 | % 21
  a'1~-- a'4 \breathe | % 22
  fis'1~-- fis'4 | % 23
  gis'1~--\! gis'4 | % 24
  \break
  \mark \default b2.--\mf \breathe gis2-- | % 25
  a2-- b2.-- | % 26
  cis'2.-- a2-- \breathe | % 27
  b2-- cis'2.-- | % 28
  fis'2.--\> e'2-- | % 29
  d'2.-- \breathe b2-- | % 30
  e'1--^\markup { \italic "rit." } b4 | % 31
  a1~--\!\mp a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Moderato" 4 = 98 \mark \default r4 aes'2--\mp aes'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 aes'2-- aes'4-- | % 3
  r4 aes'2-- aes'4-- | % 4
  r4 aes'2-- aes'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 aes'2-- aes'4-- | % 7
  r4 aes'2-- aes'4-- | % 8
  \break
  \mark \default r4 aes'4-. r4 aes'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 aes'4-. r4 aes'4-. | % 11
  r4 aes'4-. r4 aes'4-. | % 12
  r4 aes'4-.\< r4 aes'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 aes'4-. r4 aes'4-. | % 15
  r4 aes'4-.\! r4 aes'4-. | % 16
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
  \mark \default ees'4-.\f f'8-. ees'16-. f'16-. ees'2 | % 25
  ees'4. g'8-. f'2 | % 26
  f'4. ees'8-. ees'4-. f'4-. | % 27
  f'8-. g'8-. f'4-. f'2 \breathe | % 28
  aes'8-.\> f'8-. ees'8-. des'8-. ees'2 | % 29
  f'2 des'4-. ees'4-. | % 30
  ees'4-.^\markup { \italic "rit." } g'4-. aes'8-. bes'16-. aes'16-. bes'4-. | % 31
  aes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Rock" 4 = 118 \mark \default r4 aes'4->\mf r4 aes'4-> | % 1
  r4 aes'4-> r4 aes'4-> | % 2
  r4 aes'4-> r4 aes'4-> | % 3
  r4 aes'4-> r4 aes'8-> aes'8-> | % 4
  r4 aes'4-> r4 aes'4-> | % 5
  r4 aes'4-> r4 aes'4-> | % 6
  r4 g'4-> r4 g'4-> | % 7
  r4 aes'4-> r4 aes'8-> aes'8-> | % 8
  \break
  \mark \default r4 aes'4->\mp r4 aes'4-> | % 9
  r4 aes'4-> r4 aes'4-> | % 10
  r4 g'4-> r4 g'4-> | % 11
  r4 g'4-> r4 g'8-> g'8-> | % 12
  r4 aes'4->\< r4 aes'4-> | % 13
  r4 g'4-> r4 g'4-> | % 14
  r4 f'4-> r4 f'4-> | % 15
  r4 g'4->\! r4 g'8-> g'8-> | % 16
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
  \mark \default aes'1->\ff | % 25
  f'2-> g'2 | % 26
  g'1-> | % 27
  ees'2-> f'2 | % 28
  des''2->\> c''4 c''4 \breathe | % 29
  bes'2-> ees''4 g''4 | % 30
  c''2.->^\markup { \italic "rit." } g''4 | % 31
  f''1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key d \minor \tempo "Andante" 4. = 36 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \key f \major \mark \default r4 g2--\p g2-- g4-- | % 9
  r4 a2-- a2-- a4-- | % 10
  r4 bes2-- bes2-- bes4-- | % 11
  r4 bes2-- bes2-- bes4-- | % 12
  r4 bes2--\< bes2-- bes4-- | % 13
  r4 a2-- a2-- a4-- | % 14
  r4 bes2-- bes2-- bes4-- | % 15
  r4 a2--\! a2-- a4-- | % 16
  \break
  \key d \minor \mark \default r4 f'4-.\mp r4 f'4-. r4 f'4-. | % 17
  r4 f'4-. r4 f'4-. r4 f'4-. | % 18
  r4 e'4-. r4 e'4-. r4 e'4-. | % 19
  r4 a'4-. r4 a'4-. r4 a'4-. | % 20
  r4 g'4-.\< r4 g'4-. r4 g'4-. | % 21
  r4 g'4-. r4 g'4-. r4 g'4-. | % 22
  r4 f'4-. r4 f'4-. r4 f'4-. | % 23
  r4 e'4-.\! r4 e'4-. r4 e'4-. | % 24
  \break
  \mark \default g4.\p f4. g4. a4. | % 25
  g8 a4 bes4 bes4. g2-- \breathe | % 26
  a4. g4. a4. bes4. | % 27
  a8 bes4 cis'4 cis'4. a2-- \breathe | % 28
  bes4.\> bes4. a4. a4. | % 29
  g4. bes4. c'4. e'4. \breathe | % 30
  a2.--^\markup { \italic "rit." } e'2.-- | % 31
  d'1.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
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
  r4 c'4-. r4 c'4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 f4-.\! r4 f4-. | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default bes1--\mf | % 17
  c'1-- | % 18
  c'1-- \breathe | % 19
  bes1-- | % 20
  g1--\< | % 21
  g1-- \breathe | % 22
  aes1-- | % 23
  f1--\! | % 24
  \break
  \mark \default ees'4\f ees'8 f'4 g'8 aes'4 \breathe | % 25
  g'4 ees'8 d'4 f'4. | % 26
  ees'8 d'16 f'16 ees'8 f'16 aes'16 bes'2 | % 27
  bes'4 c''4 ees''4 f''8 f''8 \breathe | % 28
  ees''4.\> d''8 c''2 | % 29
  \tuplet 3/2 { c''4 d''8 } ees''4 d''2 | % 30
  d''4^\markup { \italic "rit." } \tuplet 3/2 { ees''4 f''8 } ees''4 ees''4 \breathe | % 31
  ees''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \minor \tempo "Allegro" 4 = 100 \mark \default r4 c'2--\mp c'4-- | % 1
  r4 c'2-- c'4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 b2-- b4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 c'2-- c'4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 b2-- b4-- | % 8
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 9
  r4 c'4-. r4 c'4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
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
  \mark \default ees'2\f ees'4. ees'8-. | % 25
  \tuplet 3/2 { ees'8-. f'8-. g'8-. } ees'4-. f'2 | % 26
  f'8-. g'4-. aes'4-. bes'4-. g'8-. | % 27
  g'4-. f'2. \breathe | % 28
  c'8-.\> aes4-. bes4-. aes4-. c'8-. | % 29
  c'2 ees'4. g'8-. | % 30
  g'2.^\markup { \italic "rit." } b'4-. | % 31
  c''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "The dotted rhythms bounce: play the short note short and light.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key c \major \tempo "Allegretto" 4. = 66 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key g \major \mark \default d''8\mp c''8 c''8 a'4. | % 9
  b'4 c''8 d''4. | % 10
  c''8 b'8 b'8 g'4. | % 11
  a'4 b'8 c''4. | % 12
  d'8\< e'8 e'8 g'4. \breathe | % 13
  e'8 fis'8 fis'8 a'4. | % 14
  e'8 g'8 a'8 c''4. | % 15
  d'2.\! | % 16
  \break
  \key c \major \tempo "Più mosso" 4. = 71 \mark \default r8 g8-.\f g8-. r8 g8-. g8-. | % 17
  r8 g8-. g8-. r8 g8-. g8-. | % 18
  r8 g8-. g8-. r8 g8-. g8-. | % 19
  r8 b8-. b8-. r8 b8-. b8-. | % 20
  r8 a8-.\< a8-. r8 a8-. a8-. | % 21
  r8 g8-. g8-. r8 g8-. g8-. | % 22
  r8 a8-. a8-. r8 a8-. a8-. | % 23
  r8 b8-.\! b8-. r8 b8-. b8-. \breathe | % 24
  \break
  \mark \default f8\mf g8 g8 b4. | % 25
  a4 g8 f4. | % 26
  g8 a8 a8 c'4. | % 27
  b4 a8 g4. | % 28
  a8\> a8 g8 g4. | % 29
  f'8 e'8 e'8 d'4. \breathe | % 30
  g4.^\markup { \italic "rit." } d'4. | % 31
  c'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Andante" 4 = 58 \mark \default r4 d'2--\p d'4-- | % 1
  r4 f'2-- f'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 f'2-- f'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 f'2-- f'4-- | % 6
  r4 ees'2-- ees'4-- | % 7
  r4 d'2-- d'4-- | % 8
  \break
  \key ees \major \mark \default r4 ees'4-.\mp r4 ees'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 aes'4-. r4 aes'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \key bes \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default a2.--\mf c'4 | % 25
  ees'1-- | % 26
  bes2.-- \breathe d'4 | % 27
  f'1-- | % 28
  g2.--\> f'4 \breathe | % 29
  ees'2.-- c'4 | % 30
  f'2.--^\markup { \italic "rit." } c'4 | % 31
  bes1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Bossa nova" 4 = 116 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 116 \mark \default r4 g'4-.\mp g'4-. | % 9
  r4 g'4-. g'4-. | % 10
  r4 fis'4-. fis'4-. | % 11
  r4 fis'4-. fis'4-. | % 12
  r4 g'4-.\< g'4-. | % 13
  r4 fis'4-. fis'4-. | % 14
  r4 g'4-. g'4-. | % 15
  r4 fis'4-.\! fis'4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 125 \mark \default r8 bes8-.\mf r8 bes8-. r8 bes8-. r8 bes8-. | % 17
  r8 bes8-. r8 bes8-. r4 bes4-. | % 18
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 19
  r8 bes8-. r8 bes8-. r4 bes4-. | % 20
  r8 a8-.\< r8 a8-. r8 a8-. r8 a8-. | % 21
  r8 bes8-. r8 bes8-. r4 bes4-. | % 22
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 23
  r8 a8-.\! r8 a8-. r4 a4-. | % 24
  \break
  \mark \default a2.\f g4-. | % 25
  fis2. a4-. | % 26
  bes2. a4-. | % 27
  g2. bes4-. | % 28
  ees'2.\> \breathe d'4-. | % 29
  c'2. a4-. | % 30
  d'2.^\markup { \italic "rit." } a4-. | % 31
  g1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key d \major \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default fis1~--\mp fis4 | % 9
  g1~-- g4 | % 10
  fis1~-- fis4 \breathe | % 11
  a1~-- a4 | % 12
  a1~--\< a4 | % 13
  b1~-- b4 \breathe | % 14
  b1~-- b4 | % 15
  cis'1~--\! cis'4 | % 16
  \break
  \mark \default fis1~--\mf fis4 \breathe | % 17
  g1~-- g4 | % 18
  fis1~-- fis4 | % 19
  a1~-- a4 \breathe | % 20
  a1~--\< a4 | % 21
  b1~-- b4 | % 22
  b1~-- b4 \breathe | % 23
  cis'1~--\! cis'4 | % 24
  \break
  \mark \default a'2\f g'4 a'2 | % 25
  g'4 fis'4 g'4 g'4 fis'4 \breathe | % 26
  fis'8 a'4 g'8 a'4 b'2 | % 27
  a'2. b'2 | % 28
  a'2\> \breathe a'2. | % 29
  b'2 g'8 a'16 b'16 a'4 fis'4 | % 30
  e'2^\markup { \italic "rit." } cis'4 d'2 \breathe | % 31
  d'1~\!\mp d'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Lento" 4 = 50 \mark \default r4 c'2--\pp c'4-- | % 1
  r4 des'2-- des'4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 des'2-- des'4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 c'2-- c'4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 c'2-- c'4-- | % 8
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
  \key aes \major \tempo "Più mosso" 4 = 54 \mark \default r4 des'4-.\mp r4 des'4-. | % 17
  r4 c'4-. r4 c'4-. | % 18
  r4 c'4-. r4 c'4-. | % 19
  r4 c'4-. r4 c'4-. | % 20
  r4 des'4-.\< r4 des'4-. | % 21
  r4 des'4-. r4 des'4-. | % 22
  r4 c'4-. r4 c'4-. | % 23
  r4 bes4-.\! r4 bes4-. | % 24
  \break
  \mark \default des'2.--\p ees'4 | % 25
  des'4 des'8. c'16 des'2-- \breathe | % 26
  ees'2.-- f'4 | % 27
  ees'4 ees'8. des'16 ees'2-- | % 28
  f'2.--\> \breathe ees'4 | % 29
  des'2.-- bes4 | % 30
  ees'2.--^\markup { \italic "rit." } bes4 \breathe | % 31
  aes1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Allegro" 4 = 82 \mark \default r4 c'2--\mp c'4-- | % 1
  r4 ees'2-- ees'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 aes'2-- aes'4-- | % 7
  r4 c''2-- c''4-- | % 8
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 9
  r4 ees'4-. r4 ees'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 aes'4-. r4 aes'4-. | % 15
  r4 c''4-.\! r4 c''4-. | % 16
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
  \mark \default aes8-.\f bes4-. aes4-. g4-. aes8-. | % 25
  bes4-. c'8.-. bes16-. c'2 | % 26
  des'4-. ees'8.-. des'16-. ees'2 | % 27
  e'2 \breathe g'2 | % 28
  \tuplet 3/2 { aes'4-.\> aes'8-. } g'4-. bes'2 | % 29
  bes'4-. aes'16-. bes'16-. c''16-. bes'16-. c''4-. des''4-. | % 30
  c''4-.^\markup { \italic "rit." } aes'4-. aes'4-. \tuplet 3/2 { f'8-. e'8-. f'8-. \breathe } | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key c \major \tempo "Vivace" 4 = 98 \mark \default e'4--\mf e'2-- e'4-- r4 | % 1
  e'4-- e'2-- e'4-- r4 | % 2
  e'4-- e'2-- e'4-- r4 | % 3
  f'4-- f'2-- f'4-- r4 | % 4
  e'4-- e'2-- e'4-- r4 | % 5
  e'4-- e'2-- e'4-- r4 | % 6
  d'4-- d'2-- d'4-- r4 | % 7
  e'4-- e'2-- e'4-- r4 | % 8
  \break
  \mark \default r4 a4-.\mp r4 a4-. r4 | % 9
  r4 a4-. r4 a4-. r4 | % 10
  r4 g4-. r4 g4-. r4 | % 11
  r4 b4-. r4 b4-. r4 | % 12
  r4 c'4-.\< r4 c'4-. r4 | % 13
  r4 b4-. r4 b4-. r4 | % 14
  r4 c'4-. r4 c'4-. r4 | % 15
  r4 b4-.\! r4 b4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 105 \mark \default R1*5/4 | % 17
  R1*5/4 | % 18
  R1*5/4 | % 19
  R1*5/4 | % 20
  R1*5/4 | % 21
  R1*5/4 | % 22
  R1*5/4 | % 23
  R1*5/4 | % 24
  \break
  \mark \default g'1~--\f g'4 | % 25
  f'1~-- f'4 | % 26
  e'1~-- e'4 | % 27
  e'1~-- e'4 \breathe | % 28
  f'1~--\> f'4 | % 29
  f'1~-- f'4 | % 30
  g'1~--^\markup { \italic "rit." } g'4 | % 31
  g'1~--\!\mp g'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key ees \major \tempo "Jig tempo" 4. = 76 \mark \default r8 g'8-.\mf g'8-. r8 g'8-. g'8-. | % 1
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 2
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 3
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. | % 4
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 5
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 6
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. | % 7
  r8 g'8-. g'8-. r8 g'8-. g'8-. \breathe | % 8
  \break
  \key aes \major \mark \default aes'4.\mp aes'4. | % 9
  aes'2. | % 10
  bes'4. bes'4. | % 11
  g'2. | % 12
  aes'4.\< aes'4. | % 13
  f'4. f'4. \breathe | % 14
  f'4. f'4. | % 15
  aes'2.\! | % 16
  \break
  \key ees \major \mark \default R1*6/8 | % 17
  R1*6/8 | % 18
  R1*6/8 | % 19
  R1*6/8 | % 20
  R1*6/8 | % 21
  R1*6/8 | % 22
  R1*6/8 | % 23
  R1*6/8 | % 24
  \break
  \mark \default f'4.\mf d'4 ees'8 | % 25
  f'2. | % 26
  g'4. ees'4 f'8 | % 27
  g'2. | % 28
  c''4.\> bes'4 bes'8 | % 29
  aes'4. d''4 f''8 \breathe | % 30
  bes'4.^\markup { \italic "rit." } f''4. | % 31
  ees''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \minor \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ees'2.--\mp | % 9
  d'2.-- | % 10
  ees'2.-- | % 11
  g'2.-- \breathe | % 12
  ees'2.--\< | % 13
  f'2.-- | % 14
  ees'2.-- | % 15
  d'2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default ees'2.--\mf | % 17
  d'2.-- | % 18
  ees'2.-- | % 19
  g'2.-- \breathe | % 20
  ees'2.--\< | % 21
  f'2.-- | % 22
  ees'2.-- | % 23
  d'2.--\! \breathe | % 24
  \break
  \mark \default c''8\f bes'4 g'4 g'8 | % 25
  f'4 \tuplet 3/2 { d'8 f'8 d'8 } d'4 | % 26
  ees'4 \tuplet 3/2 { ees'8 f'8 d'8 } d'4 | % 27
  d'2 \breathe d'4 | % 28
  ees'4\> \tuplet 3/2 { f'8 g'8 f'8 } g'4 | % 29
  aes'4 c''4. d''8 | % 30
  d''4^\markup { \italic "rit." } b'4 d''8 d''8 \breathe | % 31
  c''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Allegretto" 4 = 80 \mark \default r4 a'2--\mp a'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 a'2-- a'4-- | % 3
  r4 bes'2-- bes'4-- | % 4
  r4 a'2-- a'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 f'2-- f'4-- | % 7
  r4 f'2-- f'4-- | % 8
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 bes'4-. r4 bes'4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 f'4-.\! r4 f'4-. | % 16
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
  \mark \default c'8-.\f bes8-. a4-. c'2 | % 25
  c'4-. d'8-. d'8-. e'4-. d'4-. | % 26
  d'2 f'4. d'8-. \breathe | % 27
  d'4-. c'4-. bes4. c'8-. | % 28
  f'4-.\> e'4-. f'4-. \tuplet 3/2 { f'8-. e'8-. f'8-. } | % 29
  f'8-. e'8-. d'16-. e'16-. c'16-. c'16-. bes2 \breathe | % 30
  c'4-.^\markup { \italic "rit." } e'4-. e'4-. \tuplet 3/2 { g'8-. e'8-. f'8-. } | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Allegretto" 4 = 88 \mark \default r4 d'4-.\mf r4 d'4-. | % 1
  r4 d'4-. r4 d'4-. | % 2
  r4 cis'4-. r4 cis'4-. | % 3
  r4 fis'4-. r4 fis'4-. | % 4
  r4 e'4-. r4 e'4-. | % 5
  r4 d'4-. r4 d'4-. | % 6
  r4 e'4-. r4 e'4-. | % 7
  r4 d'4-. r4 d'4-. | % 8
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
  \key b \minor \tempo "Più mosso" 4 = 95 \mark \default e'1-- | % 17
  d'1-- | % 18
  cis'1-- | % 19
  e'1-- \breathe | % 20
  d'1--\< | % 21
  b1-- | % 22
  b1-- | % 23
  ais1--\! \breathe | % 24
  \break
  \mark \default fis'2\f g'2 | % 25
  fis'2 \tuplet 3/2 { e'4 d'4 e'4 } | % 26
  e'2 fis'2 | % 27
  e'2 \tuplet 3/2 { d'4 cis'4 d'4 \breathe } | % 28
  g4\> a4 b4 \tuplet 3/2 { d'8 e'8 fis'8 } | % 29
  e'4 e'4 d'4 \tuplet 3/2 { d'8 cis'8 cis'8 } | % 30
  fis'2.^\markup { \italic "rit." } cis'4 | % 31
  b1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \minor \tempo "Adagio" 4 = 56 \mark \default r4 ees'2--\pp | % 1
  r4 f'2-- | % 2
  r4 ees'2-- | % 3
  r4 d'2-- | % 4
  r4 ees'2-- | % 5
  r4 ees'2-- | % 6
  r4 d'2-- | % 7
  r4 ees'2-- | % 8
  \break
  \key ees \major \mark \default r4 g4-.\p g4-. | % 9
  r4 g4-. g4-. | % 10
  r4 aes4-. aes4-. | % 11
  r4 bes4-. bes4-. | % 12
  r4 bes4-.\< bes4-. | % 13
  r4 bes4-. bes4-. | % 14
  r4 g4-. g4-. | % 15
  r4 g4-.\! g4-. | % 16
  \break
  \key c \minor \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default r4 g'2-- | % 25
  r4 g'2-- | % 26
  r4 g'2-- | % 27
  r4 f'2-- | % 28
  r4 ees'2--\> | % 29
  r4 d'2-- | % 30
  r4 f'2--^\markup { \italic "rit." } | % 31
  r4 ees'2--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Tempo di marcia" 4 = 102 \mark \default r4 c'4-.\mf r4 c'4-. | % 1
  r4 c'4-. r4 c'4-. | % 2
  r4 d'4-. r4 d'4-. | % 3
  r4 d'4-. r4 d'4-. | % 4
  r4 e'4-. r4 e'4-. | % 5
  r4 f'4-. r4 f'4-. | % 6
  r4 e'4-. r4 e'4-. | % 7
  r4 f'4-. r4 f'4-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 102 \mark \default r4 a4-.\f a4-. | % 9
  r4 a4-. a4-. | % 10
  r4 bes4-. bes4-. | % 11
  r4 bes4-. bes4-. | % 12
  r4 bes4-.\< bes4-. | % 13
  r4 a4-. a4-. | % 14
  r4 a4-. a4-. | % 15
  r4 g4-.\! g4-. | % 16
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
  \mark \default bes2.\ff a4-. | % 25
  \tuplet 3/2 { g8-. g8-. bes8-. } d'4-. bes2 | % 26
  c'2. bes4-. | % 27
  \tuplet 3/2 { a8-. a8-. c'8-. } e'4-. c'2 | % 28
  d'2.\> \breathe c'4-. | % 29
  bes2. g4-. | % 30
  c'2.^\markup { \italic "rit." } g4-. | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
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
  r4 aes'4-. r4 aes'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 aes'4-.\< r4 aes'4-. | % 13
  r4 aes'4-. r4 aes'4-. | % 14
  r4 aes'4-. r4 aes'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \mark \default aes'1--\mf | % 17
  aes'1-- | % 18
  aes'1-- \breathe | % 19
  g'1-- | % 20
  aes'1--\< | % 21
  aes'1-- \breathe | % 22
  aes'1-- | % 23
  g'1--\! | % 24
  \break
  \mark \default ees'4\f ees'16 ees'16 f'16 aes'16 f'4 aes'4 \breathe | % 25
  aes'4 g'8 aes'16 g'16 f'2 | % 26
  f'4 \tuplet 3/2 { ees'4 f'8 } ees'4 ees'4 | % 27
  ees'4 ees'4 f'8 g'16 aes'16 c''4 \breathe | % 28
  c''8\> des''8 ees''16 ees''16 des''16 c''16 bes'2 | % 29
  c''4 bes'4 \tuplet 3/2 { c''8 bes'8 c''8 } c''4 | % 30
  bes'4^\markup { \italic "rit." } \tuplet 3/2 { des''4 c''8 } bes'4 g'4 \breathe | % 31
  aes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key f \minor \tempo "Allegro" 4. = 64 \mark \default r8 c'8-.\mf c'8-. r8 c'8-. c'8-. | % 1
  r8 des'8-. des'8-. r8 des'8-. des'8-. | % 2
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 3
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 4
  r8 aes8-. aes8-. r8 aes8-. aes8-. | % 5
  r8 aes8-. aes8-. r8 aes8-. aes8-. | % 6
  r8 g8-. g8-. r8 g8-. g8-. | % 7
  r8 aes8-. aes8-. r8 aes8-. aes8-. | % 8
  \break
  \key aes \major \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  R1*6/8 | % 16
  \break
  \key f \minor \tempo "Più mosso" 4. = 69 \mark \default aes4\f g8 aes16 bes16 c'4 | % 17
  aes2. | % 18
  c'4 bes8 c'16 des'16 e'4 | % 19
  c'2. | % 20
  des'4\< c'8 des'16 ees'16 f'4 | % 21
  des'2. | % 22
  des'4 c'8 c'16 c'16 bes4 \breathe | % 23
  c'2.\! | % 24
  \break
  \mark \default r8 bes8-.\mf bes8-. r8 bes8-. bes8-. | % 25
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 26
  r8 aes8-. aes8-. r8 aes8-. aes8-. | % 27
  r8 aes8-. aes8-. r8 aes8-. aes8-. | % 28
  r8 bes8-.\> bes8-. r8 bes8-. bes8-. | % 29
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 30
  r8 bes8-.^\markup { \italic "rit." } bes8-. r8 bes8-. bes8-. | % 31
  r8 aes8-.\!\mp aes8-. r8 aes8-. aes8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \major \tempo "Allegretto" 4 = 98 \mark \default r4 a2--\mp a4-- | % 1
  r4 gis2-- gis4-- | % 2
  r4 a2-- a4-- | % 3
  r4 a2-- a4-- | % 4
  r4 a2-- a4-- | % 5
  r4 gis2-- gis4-- | % 6
  r4 a2-- a4-- | % 7
  r4 a2-- a4-- | % 8
  \break
  \mark \default r4 a4-. r4 a4-. | % 9
  r4 gis4-. r4 gis4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 gis4-. r4 gis4-. | % 14
  r4 a4-. r4 a4-. | % 15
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
  \mark \default cis'8-.\f b8-. cis'4-. b2 | % 25
  b4. d'8-. cis'4-. b4-. | % 26
  \tuplet 3/2 { cis'4-. e'8-. } fis'4-. e'2 | % 27
  fis'4-. d'8-. fis'8-. d'4-. cis'4-. | % 28
  \tuplet 3/2 { cis'8-.\> a8-. b8-. } gis4-. a2 \breathe | % 29
  a8-. b4-. cis'4-. d'4-. e'8-. | % 30
  e'4-.^\markup { \italic "rit." } fis'4-. e'8.-. fis'16-. a'4-. | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key fis \minor \tempo "Waltz" 4 = 134 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default cis'4\mf e'8 cis'8 e'4 | % 9
  e'8 d'8 e'4 cis'4 | % 10
  b4 d'8 b8 d'4 | % 11
  d'8 cis'8 d'4 b4 | % 12
  cis'4\< a8 cis'8 a4 | % 13
  d'4 b8 d'8 b4 | % 14
  d'4 cis'8 cis'8 b4 | % 15
  cis'2.\! | % 16
  \break
  \tempo "Più mosso" 4 = 144 \mark \default r4 a4-.\f a4-. | % 17
  r4 a4-. a4-. | % 18
  r4 gis4-. gis4-. | % 19
  r4 a4-. a4-. | % 20
  r4 a4-.\< a4-. | % 21
  r4 b4-. b4-. | % 22
  r4 b4-. b4-. | % 23
  r4 gis4-.\! gis4-. | % 24
  \break
  \mark \default b4\mf gis8 b8 gis4 | % 25
  gis8 a8 gis4 b4 | % 26
  cis'4 a8 cis'8 a4 | % 27
  a8 b8 a4 cis'4 | % 28
  d'4\> d'8 cis'8 cis'4 | % 29
  b4 a8 a8 gis4 | % 30
  cis'2^\markup { \italic "rit." } gis4 | % 31
  fis'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key bes \major \tempo "Andante" 4 = 84 \mark \default r4 d'4-.\mf | % 1
  r4 ees'4-. | % 2
  r4 c'4-. | % 3
  r4 ees'4-. | % 4
  r4 d'4-. | % 5
  r4 ees'4-. | % 6
  r4 ees'4-. | % 7
  r4 d'4-. | % 8
  \break
  \key ees \major \mark \default g2\mp | % 9
  g2 | % 10
  aes2 | % 11
  bes2 | % 12
  bes2\< | % 13
  bes2 | % 14
  g2 \breathe | % 15
  g2\! | % 16
  \break
  \key bes \major \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default r4 a4--\f | % 25
  r4 ees'4-- | % 26
  r4 d'4-- | % 27
  r4 d'4-- | % 28
  r4 ees'4--\> | % 29
  r4 ees'4-- | % 30
  r4 f'4--^\markup { \italic "rit." } | % 31
  r4 d'4--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key d \minor \tempo "Moderato" 4 = 64 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default f'1~--\mp f'4 | % 9
  g'1~-- g'4 | % 10
  g'1~-- g'4 \breathe | % 11
  f'1~-- f'4 | % 12
  d'1~--\< d'4 | % 13
  d'1~-- d'4 \breathe | % 14
  cis'1~-- cis'4 | % 15
  cis'1~--\! cis'4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default f'1~--\mf f'4 \breathe | % 17
  g'1~-- g'4 | % 18
  g'1~-- g'4 | % 19
  f'1~-- f'4 \breathe | % 20
  d'1~--\< d'4 | % 21
  d'1~-- d'4 | % 22
  cis'1~-- cis'4 \breathe | % 23
  cis'1~--\! cis'4 | % 24
  \break
  \mark \default f4\f g8 f8 g4 g2 | % 25
  g2 bes8 bes16 a16 c'4 d'4 \breathe | % 26
  c'2 d'8 f'16 d'16 c'4 d'4 | % 27
  c'4 d'4 c'4 d'8 d'8 e'4 | % 28
  d'2\> f'8 d'16 c'16 d'4 e'4 \breathe | % 29
  d'8 e'8 c'4 a4 a2 | % 30
  a4^\markup { \italic "rit." } a8 bes8 cis'4 d'2 | % 31
  d'1~\!\mp d'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \major \tempo "Moderato" 4 = 100 \mark \default r4 c'2--\mp c'4-- | % 1
  r4 b2-- b4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 c'2-- c'4-- | % 4
  r4 e'2-- e'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 e'4-.\< r4 e'4-. | % 13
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
  \mark \default e'4-.\f f'8.-. f'16-. e'2 | % 25
  d'4-. e'4-. f'4. e'8-. | % 26
  e'2 g'4. f'8-. | % 27
  f'4-. d'2. | % 28
  e'4-.\> c'8.-. d'16-. c'2 \breathe | % 29
  c'4-. d'8-. f'4-. d'4. | % 30
  d'2^\markup { \italic "rit." } b2 | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Bossa nova" 4 = 106 \mark \default r8 g8-.\mf r8 g8-. r8 g8-. r8 g8-. | % 1
  r8 aes8-. r8 aes8-. r4 aes4-. | % 2
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 3
  r8 g8-. r8 g8-. r4 g4-. | % 4
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 5
  r8 aes8-. r8 aes8-. r4 aes4-. | % 6
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 7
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
  \key ees \major \tempo "Più mosso" 4 = 114 \mark \default g4. f8-. g4-. aes4-. | % 17
  f2 aes4-. bes4-. | % 18
  bes4. aes8-. bes4-. c'4-. | % 19
  aes2 c'4-. d'4-. | % 20
  d'4.\< c'8-. d'4-. ees'4-. \breathe | % 21
  c'2 ees'4-. f'4-. | % 22
  c'4. bes8-. bes4-. aes4-. | % 23
  bes1\! | % 24
  \break
  \mark \default r8 g'8-.\f r8 g'8-. r8 g'8-. r8 g'8-. | % 25
  r8 g'8-. r8 g'8-. r4 g'4-. | % 26
  r8 aes'8-. r8 aes'8-. r8 aes'8-. r8 aes'8-. | % 27
  r8 aes'8-. r8 aes'8-. r4 aes'4-. | % 28
  r8 g'8-.\> r8 g'8-. r8 g'8-. r8 g'8-. | % 29
  r8 f'8-. r8 f'8-. r4 f'4-. | % 30
  r8 f'8-.^\markup { \italic "rit." } r8 f'8-. r8 f'8-. r8 f'8-. | % 31
  r8 g'8-.\!\mp r8 g'8-. r4 g'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "The dotted rhythms bounce: play the short note short and light.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key c \major \tempo "Allegretto" 4. = 62 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key f \major \mark \default c'4\mp bes8 g8 a8 bes8 | % 9
  c'2. | % 10
  bes4 a8 f8 g8 a8 | % 11
  bes2. | % 12
  c'4\< d'8 f'8 e'8 d'8 | % 13
  d'4 e'8 g'8 f'8 e'8 \breathe | % 14
  a'4 a'8 a'8 bes'8 bes'8 | % 15
  c'2.\! | % 16
  \break
  \key c \major \mark \default r8 e'8-.\f e'8-. r8 e'8-. e'8-. | % 17
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 18
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 19
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 20
  r8 f'8-.\< f'8-. r8 f'8-. f'8-. | % 21
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 22
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 23
  r8 d'8-.\! d'8-. r8 d'8-. d'8-. \breathe | % 24
  \break
  \mark \default f4\mf g8 b8 a8 g8 | % 25
  f2. | % 26
  g4 a8 c'8 b8 a8 | % 27
  g2. | % 28
  a4\> a8 a8 g8 g8 | % 29
  f'4 e'8 e'8 e'8 d'8 \breathe | % 30
  g4.^\markup { \italic "rit." } d'4. | % 31
  c'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Medium swing" 4 = 122 \mark \default r4 b4-.\mf r4 b4-. | % 1
  b4.-- b8-. r2 | % 2
  r4 c'4-. r4 c'4-. | % 3
  d'4.-- d'8-. r2 | % 4
  r4 b4-. r4 b4-. | % 5
  b4.-- b8-. r2 | % 6
  r4 a4-. r4 a4-. | % 7
  b4.-- b8-. r2 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 122 \mark \default r4 b4-.\mp b4-. | % 9
  r4 b4-. b4-. | % 10
  r4 c'4-. c'4-. | % 11
  r4 d'4-. d'4-. | % 12
  r4 d'4-.\< d'4-. | % 13
  r4 d'4-. d'4-. | % 14
  r4 d'4-. d'4-. | % 15
  r4 d'4-.\! d'4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 131 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r4 a4-.\mf r4 a4-. | % 25
  a4.-- a8-. r2 | % 26
  r4 b4-. r4 b4-. | % 27
  b4.-- b8-. r2 | % 28
  r4 c'4-.\> r4 c'4-. | % 29
  c'4.-- c'8-. r2 | % 30
  r4 a4-.^\markup { \italic "rit." } r4 a4-. | % 31
  b4.--\!\mp b8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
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
  ees'2.-- | % 11
  c'2.-- \breathe | % 12
  bes2.--\< | % 13
  bes2.-- | % 14
  bes2.-- | % 15
  a2.--\! \breathe | % 16
  \break
  \mark \default d'2.--\mf | % 17
  d'2.-- | % 18
  ees'2.-- | % 19
  c'2.-- \breathe | % 20
  bes2.--\< | % 21
  bes2.-- | % 22
  bes2.-- | % 23
  a2.--\! \breathe | % 24
  \break
  \mark \default f'4\f g'8. a'16 a'4 | % 25
  g'4 ees'4. g'8 | % 26
  g'4 a'8 g'8 bes'4 | % 27
  \tuplet 3/2 { a'4 a'8 } bes'4 bes'4 \breathe | % 28
  bes'4\> a'4. a'8 | % 29
  bes'4 a'2 | % 30
  a'4^\markup { \italic "rit." } bes'8 a'8 bes'4 | % 31
  bes'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key e \major \tempo "Moderato" 4 = 100 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \key b \major \mark \default dis'4--\mp dis'2-- dis'4-- r4 | % 9
  dis'4-- dis'2-- dis'4-- r4 | % 10
  e'4-- e'2-- e'4-- r4 | % 11
  fis'4-- fis'2-- fis'4-- r4 | % 12
  fis'4--\< fis'2-- fis'4-- r4 | % 13
  fis'4-- fis'2-- fis'4-- r4 | % 14
  dis'4-- dis'2-- dis'4-- r4 | % 15
  dis'4--\! dis'2-- dis'4-- r4 | % 16
  \break
  \key e \major \tempo "Più mosso" 4 = 108 \mark \default e'1~--\mf e'4 | % 17
  e'1~-- e'4 | % 18
  dis'1~-- dis'4 | % 19
  e'1~-- e'4 \breathe | % 20
  e'1~--\< e'4 | % 21
  cis'1~-- cis'4 | % 22
  cis'1~-- cis'4 | % 23
  dis'1~--\! dis'4 \breathe | % 24
  \break
  \mark \default fis'2\f e'2. | % 25
  dis'4. e'8 gis'4 fis'2 | % 26
  gis'2 fis'2. | % 27
  e'4. fis'8 a'4 gis'2 \breathe | % 28
  cis''2\> b'2. | % 29
  a'2 fis''2. | % 30
  b'1^\markup { \italic "rit." } fis''4 | % 31
  e''1~\!\mp e''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \minor \tempo "Moderato" 4 = 88 \mark \default r4 cis'2--\mp cis'4-- | % 1
  r4 cis'2-- cis'4-- | % 2
  r4 dis'2-- dis'4-- | % 3
  r4 dis'2-- dis'4-- | % 4
  r4 e'2-- e'4-- | % 5
  r4 fis'2-- fis'4-- | % 6
  r4 fis'2-- fis'4-- | % 7
  r4 gis'2-- gis'4-- | % 8
  \break
  \mark \default r4 cis'4-. r4 cis'4-. | % 9
  r4 cis'4-. r4 cis'4-. | % 10
  r4 dis'4-. r4 dis'4-. | % 11
  r4 dis'4-. r4 dis'4-. | % 12
  r4 e'4-.\< r4 e'4-. | % 13
  r4 fis'4-. r4 fis'4-. | % 14
  r4 fis'4-. r4 fis'4-. | % 15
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
  \mark \default e'4-.\f cis'8-. cis'4-. b4. | % 25
  a2 b2 | % 26
  b4-. cis'4-. dis'4-. cis'4-. | % 27
  dis'2 fis'4. gis'8-. \breathe | % 28
  gis'4-.\> e'16-. fis'16-. gis'16-. e'16-. gis'4-. fis'4-. | % 29
  fis'2 fis'4-. e'4-. | % 30
  dis'8-.^\markup { \italic "rit." } e'16-. fis'16-. dis'4-. cis'2 | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ees \major \tempo "Adagio" 4 = 64 \mark \default r4 g'2--\p g'4-- | % 1
  r4 aes'2-- aes'4-- | % 2
  r4 g'2-- g'4-- | % 3
  r4 f'2-- f'4-- | % 4
  r4 g'2-- g'4-- | % 5
  r4 aes'2-- aes'4-- | % 6
  r4 bes'2-- bes'4-- | % 7
  r4 g'2-- g'4-- | % 8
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
  \tempo "Più mosso" 4 = 69 \mark \default g'1--\f | % 17
  aes'1-- | % 18
  g'1-- | % 19
  aes'1-- \breathe | % 20
  aes'1--\< | % 21
  g'1-- | % 22
  aes'1-- | % 23
  bes'1--\! \breathe | % 24
  \break
  \mark \default g'2--\mf f'2-- | % 25
  g'1-- | % 26
  f'2-- ees'2-- | % 27
  f'1-- \breathe | % 28
  c''4\> bes'4 bes'2-- | % 29
  aes'4 d''4 f''2-- | % 30
  bes'2.--^\markup { \italic "rit." } f''4 | % 31
  ees''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Rhumba" 4 = 110 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key c \major \mark \default g'2.\mp a'4-. | % 9
  g'4-. a'4-. g'8-. e'8-. g'4-. | % 10
  f'2. g'4-. | % 11
  f'4-. g'4-. f'8-. d'8-. f'4-. | % 12
  g'2.\< f'4-. \breathe | % 13
  a'2. g'4-. | % 14
  e'2. f'4-. | % 15
  g'1\! | % 16
  \break
  \key a \minor \mark \default r8 d'8-.\mf r8 d'8-. r8 d'8-. r8 d'8-. | % 17
  r8 e'8-. r8 e'8-. r4 e'4-. | % 18
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 19
  r8 d'8-. r8 d'8-. r4 d'4-. | % 20
  r8 c'8-.\< r8 c'8-. r8 c'8-. r8 c'8-. | % 21
  r8 c'8-. r8 c'8-. r4 c'4-. | % 22
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 23
  r8 b8-.\! r8 b8-. r4 b4-. | % 24
  \break
  \mark \default d'2.\f c'4-. | % 25
  d'4-. c'4-. d'8-. f'8-. d'4-. | % 26
  e'2. d'4-. | % 27
  e'4-. d'4-. e'8-. gis'8-. e'4-. | % 28
  f'2.\> \breathe e'4-. | % 29
  d'2. b4-. | % 30
  e'2.^\markup { \italic "rit." } b4-. | % 31
  a1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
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
  r4 e'4-. r4 e'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 f'4-. r4 f'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default f'1--\mf | % 17
  f'1-- | % 18
  f'1-- \breathe | % 19
  e'1-- | % 20
  f'1--\< | % 21
  f'1-- \breathe | % 22
  f'1-- | % 23
  g'1--\! | % 24
  \break
  \mark \default f'4\f d'8 d'16 c'16 bes2 \breathe | % 25
  a2 a2 | % 26
  bes2 \tuplet 3/2 { c'4 d'8 } e'4 | % 27
  \tuplet 3/2 { e'8 f'8 e'8 } g'4 a'2 \breathe | % 28
  a'4\> a'4 f'8. g'16 g'4 | % 29
  a'8. g'16 f'4 e'2 | % 30
  e'2^\markup { \italic "rit." } d'8 e'8 f'4 \breathe | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Allegro" 4 = 90 \mark \default r4 aes2--\mp aes4-- | % 1
  r4 g2-- g4-- | % 2
  r4 aes2-- aes4-- | % 3
  r4 bes2-- bes4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 g2-- g4-- | % 6
  r4 aes2-- aes4-- | % 7
  r4 g2-- g4-- | % 8
  \break
  \mark \default r4 aes4-. r4 aes4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 aes4-. r4 aes4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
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
  \mark \default ees'8.-.\f f'16-. g'4-. ees'2 | % 25
  ees'2 c'4. ees'8-. | % 26
  \tuplet 3/2 { des'4-. c'8-. } ees'4-. g'2 | % 27
  g'4-. g'8-. aes'4-. g'8-. aes'4-. \breathe | % 28
  c''4-.\> des''4-. c''4-. ees''8-. des''8-. | % 29
  des''4-. des''4-. ees''8-. f''8-. ees''4-. | % 30
  ees''4-.^\markup { \italic "rit." } des''8.-. des''16-. bes'2 | % 31
  aes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Tempo di marcia" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default r4 c'4-.\f r4 c'4-. | % 9
  r4 des'4-. r4 des'4-. | % 10
  r4 des'4-. r4 des'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 des'4-.\< r4 des'4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 des'4-. r4 des'4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 120 \mark \default r4 aes4-. r4 aes4-. | % 17
  r4 bes4-. r4 bes4-. | % 18
  r4 bes4-. r4 bes4-. | % 19
  r4 aes4-. r4 aes4-. | % 20
  r4 aes4-.\< r4 aes4-. | % 21
  r4 g4-. r4 g4-. | % 22
  r4 bes4-. r4 bes4-. | % 23
  r4 g4-.\! r4 g4-. | % 24
  \break
  \mark \default c'4.\ff e'8-. des'2 | % 25
  c'1 | % 26
  bes4. des'8-. c'2 | % 27
  bes1 | % 28
  des'8.-.\> des'16-. c'4-. c'2 \breathe | % 29
  bes8.-. des'16-. ees'4-. g'2 | % 30
  c'2.^\markup { \italic "rit." } g'4-. | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \major \tempo "Allegretto" 4 = 94 \mark \default r4 e'4-.\mf r4 e'4-. | % 1
  r4 e'4-. r4 e'4-. | % 2
  r4 fis'4-. r4 fis'4-. | % 3
  r4 fis'4-. r4 fis'4-. | % 4
  r4 e'4-. r4 e'4-. | % 5
  r4 e'4-. r4 e'4-. | % 6
  r4 d'4-. r4 d'4-. | % 7
  r4 cis'4-. r4 cis'4-. | % 8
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
  \key a \major \mark \default e'1-- | % 17
  e'1-- | % 18
  e'1-- | % 19
  e'1-- | % 20
  e'1--\< \breathe | % 21
  fis'1-- | % 22
  fis'1-- | % 23
  gis'1--\! | % 24
  \break
  \mark \default \tuplet 3/2 { d'4\f fis'8 } e'4 gis'2 | % 25
  fis'8 d'4 d'4 fis'4 d'8 \breathe | % 26
  \tuplet 3/2 { e'4 gis'8 } fis'4 a'2 | % 27
  gis'8 e'4 e'4 gis'4 e'8 | % 28
  \tuplet 3/2 { fis'4\> fis'8 } e'4 e'2 | % 29
  \tuplet 3/2 { d'4 cis'8 } cis'4 b2 | % 30
  e'2.^\markup { \italic "rit." } \breathe b4 | % 31
  a1\!\mp | % 32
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
  \time 3/4 \tempo "Tempo" 4 = 48 \mark \default g'4->\mp ees'8. c'16 bes4 | % 9
  c'2-> ees'4 | % 10
  f'4-> d'8. bes16 aes4 \breathe | % 11
  bes2-> d'4 | % 12
  g4->\< bes8. d'16 ees'4 | % 13
  aes4-> c'8. ees'16 f'4 \breathe | % 14
  c'4-> bes8. bes16 aes4 | % 15
  bes2.->\! | % 16
  \break
  \time 4/4 \tempo "Più mosso" 2 = 51 \mark \default bes1--\f | % 17
  bes1-- \breathe | % 18
  bes1-- | % 19
  bes1-- | % 20
  aes1--\< | % 21
  aes1-- | % 22
  aes1-- \breathe | % 23
  f1--\! | % 24
  \break
  \mark \default g2->\ff bes4. d'8 | % 25
  ees'1-> | % 26
  f2-> aes4. c'8 | % 27
  d'1-> \breathe | % 28
  c'4->\> c'8. bes16 bes2 | % 29
  aes4-> c'8. d'16 f'2 | % 30
  bes2.->^\markup { \italic "rit." } f'4 | % 31
  ees'1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default dis'1~--\mp dis'4 | % 9
  e'1~-- e'4 | % 10
  fis'1~-- fis'4 \breathe | % 11
  fis'1~-- fis'4 | % 12
  gis'1~--\< gis'4 | % 13
  gis'1~-- gis'4 \breathe | % 14
  fisis'1~-- fisis'4 | % 15
  ais'1~--\! ais'4 | % 16
  \break
  \mark \default dis'1~--\mf dis'4 \breathe | % 17
  e'1~-- e'4 | % 18
  fis'1~-- fis'4 | % 19
  fis'1~-- fis'4 \breathe | % 20
  gis'1~--\< gis'4 | % 21
  gis'1~-- gis'4 | % 22
  fisis'1~-- fisis'4 \breathe | % 23
  ais'1~--\! ais'4 | % 24
  \break
  \mark \default gis'2\f ais'4 gis'2 | % 25
  gis'2 \breathe e'4 fis'2 | % 26
  fis'4 e'4 e'4 gis'4 b'4 | % 27
  b'4 ais'8 gis'4 fis'8 dis'2 \breathe | % 28
  e'2.\> dis'2 | % 29
  e'4 dis'8 dis'4 dis'8 dis'2 | % 30
  dis'4^\markup { \italic "rit." } e'4 e'4 fisis'8 gis'8 ais'4 \breathe | % 31
  gis'1~\!\mp gis'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Latin groove" 4 = 110 \mark \default r8 c'8-.\mf r8 c'8-. r8 c'8-. r8 c'8-. | % 1
  r8 c'8-. r8 c'8-. r4 c'4-. | % 2
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 3
  r8 bes8-. r8 bes8-. r4 bes4-. | % 4
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 5
  r8 bes8-. r8 bes8-. r4 bes4-. | % 6
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 7
  r8 a8-. r8 a8-. r4 a4-. | % 8
  \break
  \key c \major \mark \default r8 e'8-.\mp r8 e'8-. r8 e'8-. r8 e'8-. | % 9
  r8 f'8-. r8 f'8-. r4 f'4-. | % 10
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 11
  r8 e'8-. r8 e'8-. r4 e'4-. | % 12
  r8 a'8-.\< r8 a'8-. r8 a'8-. r8 a'8-. | % 13
  r8 a'8-. r8 a'8-. r4 a'4-. | % 14
  r8 f'8-. r8 f'8-. r8 f'8-. r8 f'8-. | % 15
  r8 e'8-.\! r8 e'8-. r4 e'4-. | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 118 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default a4-.\f a2 g4-. | % 25
  a1 | % 26
  g4-. g2 f4-. | % 27
  g1 | % 28
  d'8-.\> d'4-. c'8-. c'2 | % 29
  bes8-. a4-. a8-. g2 \breathe | % 30
  c'2.^\markup { \italic "rit." } g4-. | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Allegro" 4 = 92 \mark \default r4 ees'2--\mp ees'4-- | % 1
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
  \mark \default aes4-.\f bes4-. aes16-. bes16-. aes8-. g4-. | % 25
  g4-. aes2. | % 26
  aes8-. c'8-. c'8-. c'8-. des'2 | % 27
  des'4-. ees'4-. des'8-. f'16-. g'16-. ees'4-. | % 28
  aes'4-.\> f'8-. g'4-. aes'4. \breathe | % 29
  aes'4-. c''2. | % 30
  bes'4-.^\markup { \italic "rit." } c''4-. des''8.-. c''16-. aes'4-. | % 31
  aes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Listen so no one sticks out: the tune should float and everyone else should support." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key fis \major \tempo "Andante" 4. = 38 \mark \default r4 cis'2--\pp cis'2-- cis'4-- | % 1
  r4 cis'2-- cis'2-- cis'4-- | % 2
  r4 cis'2-- cis'2-- cis'4-- | % 3
  r4 b2-- b2-- b4-- | % 4
  r4 ais2-- ais2-- ais4-- | % 5
  r4 cis'2-- cis'2-- cis'4-- | % 6
  r4 b2-- b2-- b4-- | % 7
  r4 ais2-- ais2-- ais4-- | % 8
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
  \tempo "Più mosso" 4. = 41 \mark \default cis'4.\mp dis'4. cis'4. b4. | % 17
  cis'4. cis'4. cis'4 b8 cis'4. \breathe | % 18
  eis'4. fis'4. eis'4. dis'4. | % 19
  eis'4. eis'4. eis'4 dis'8 eis'4. \breathe | % 20
  fis'4.\< gis'4. fis'4. eis'4. | % 21
  fis'4. fis'4. fis'4 eis'8 fis'4. \breathe | % 22
  dis'4. cis'4. cis'4. b4. | % 23
  cis'1.--\! | % 24
  \break
  \mark \default r4 b2--\p b2-- b4-- | % 25
  r4 b2-- b2-- b4-- | % 26
  r4 ais2-- ais2-- ais4-- | % 27
  r4 b2-- b2-- b4-- | % 28
  r4 ais2--\> ais2-- ais4-- | % 29
  r4 gis2-- gis2-- gis4-- | % 30
  r4 gis2--^\markup { \italic "rit." } gis2-- gis4-- | % 31
  r4 ais2--\!\mp ais2-- ais4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \major \tempo "March" 4 = 104 \mark \default r4 e'4-.\mf r4 e'4-. | % 1
  r4 e'4-. r4 e'4-. | % 2
  r4 e'4-. r4 e'4-. | % 3
  r4 e'4-. r4 e'4-. | % 4
  r4 e'4-. r4 e'4-. | % 5
  r4 e'4-. r4 e'4-. | % 6
  r4 d'4-. r4 d'4-. | % 7
  r4 e'4-. r4 e'4-. | % 8
  \break
  \key f \major \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key c \major \mark \default r4 e'4-.\f r4 e'4-. | % 17
  r4 e'4-. r4 e'4-. | % 18
  r4 e'4-. r4 e'4-. | % 19
  r4 e'4-. r4 e'4-. | % 20
  r4 e'4-.\< r4 e'4-. | % 21
  r4 f'4-. r4 f'4-. | % 22
  r4 f'4-. r4 f'4-. | % 23
  r4 d'4-.\! r4 d'4-. | % 24
  \break
  \mark \default e'4.\ff c'8-. d'2 | % 25
  e'1 | % 26
  d'4. b8-. c'2 | % 27
  d'1 | % 28
  a8.-.\> a16-. g4-. g2 \breathe | % 29
  f'8.-. e'16-. e'4-. d'2 | % 30
  g2.^\markup { \italic "rit." } d'4-. | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key e \minor \tempo "Andante" 4 = 66 \mark \default R1*3/4 | % 1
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
  fis'2.-- | % 11
  g'2.-- \breathe | % 12
  g'2.--\< | % 13
  a'2.-- | % 14
  fis'2.-- | % 15
  fis'2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default e'2.--\mf | % 17
  e'2.-- | % 18
  fis'2.-- | % 19
  g'2.-- | % 20
  g'2.--\< \breathe | % 21
  a'2.-- | % 22
  fis'2.-- | % 23
  fis'2.--\! | % 24
  \break
  \mark \default e'8\f c'16 c'16 b4 d'4 | % 25
  c'4 d'2 \breathe | % 26
  d'8 e'4 fis'4 d'8 | % 27
  d'4 fis'4 e'4 | % 28
  e'2\> e'4 | % 29
  e'4 e'4 fis'4 | % 30
  fis'4^\markup { \italic "rit." } dis'8. c'16 e'4 \breathe | % 31
  e'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \major \tempo "Allegretto" 4 = 86 \mark \default r4 dis'2--\mp dis'4-- | % 1
  r4 cis'2-- cis'4-- | % 2
  r4 b2-- b4-- | % 3
  r4 ais2-- ais4-- | % 4
  r4 b2-- b4-- | % 5
  r4 ais2-- ais4-- | % 6
  r4 b2-- b4-- | % 7
  r4 ais2-- ais4-- | % 8
  \break
  \mark \default r4 dis'4-. r4 dis'4-. | % 9
  r4 cis'4-. r4 cis'4-. | % 10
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
  \mark \default fis'2\f \tuplet 3/2 { e'4-. cis'8-. } ais4-. | % 25
  ais2 b2 | % 26
  b4-. dis'4-. fis'8.-. gis'16-. fis'4-. | % 27
  fis'8-. e'8-. dis'16-. e'16-. gis'16-. fis'16-. dis'2 \breathe | % 28
  dis'4-.\> e'4-. gis'4-. b'4-. | % 29
  b'4-. ais'4-. b'4. cis''8-. | % 30
  cis''4-.^\markup { \italic "rit." } b'4-. ais'4-. b'4-. | % 31
  b'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Medium swing" 4 = 112 \mark \default r4 aes4-.\mf r4 aes4-. | % 1
  bes4.-- bes8-. r2 | % 2
  r4 aes4-. r4 aes4-. | % 3
  bes4.-- bes8-. r2 | % 4
  r4 g4-. r4 g4-. | % 5
  aes4.-- aes8-. r2 | % 6
  r4 g4-. r4 g4-. | % 7
  aes4.-- aes8-. r2 | % 8
  \break
  \key aes \major \mark \default r4 bes4-.\mp r4 bes4-. | % 9
  c'4.-- c'8-. r2 | % 10
  r4 des'4-. r4 des'4-. | % 11
  des'4.-- des'8-. r2 | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  des'4.-- des'8-. r2 | % 14
  r4 c'4-. r4 c'4-. | % 15
  c'4.--\! c'8-. r2 | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 120 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default bes2.\mf c'4 | % 25
  \tuplet 3/2 { bes4 aes8 } bes4 bes2 | % 26
  c'2. des'4 | % 27
  \tuplet 3/2 { c'4 bes8 } c'4 c'2 | % 28
  des'2.\> c'4 | % 29
  bes2. \breathe g'4 | % 30
  c'2.^\markup { \italic "rit." } g'4 | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Bossa nova" 4 = 106 \mark \default r8 eis'8-.\mf r8 eis'8-. r8 eis'8-. r8 eis'8-. | % 1
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 2
  r8 fis'8-. r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 3
  r8 eis'8-. r8 eis'8-. r4 eis'4-. | % 4
  r8 eis'8-. r8 eis'8-. r8 eis'8-. r8 eis'8-. | % 5
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 6
  r8 fis'8-. r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 7
  r8 eis'8-. r8 eis'8-. r4 eis'4-. | % 8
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
  \key cis \major \mark \default gis4. ais8-. gis2 | % 17
  fis4-. fis4-. gis4-. fis8-. gis8-. | % 18
  bis4. cis'8-. bis2 | % 19
  ais4-. ais4-. bis4-. ais8-. bis8-. | % 20
  dis'4.\< eis'8-. dis'2 \breathe | % 21
  cis'4-. cis'4-. dis'4-. cis'8-. dis'8-. | % 22
  ais4. cis'8-. fis'2 | % 23
  gis1\! | % 24
  \break
  \mark \default r8 fis'8-.\f r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 25
  r8 eis'8-. r8 eis'8-. r4 eis'4-. | % 26
  r8 fis'8-. r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 27
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 28
  r8 eis'8-.\> r8 eis'8-. r8 eis'8-. r8 eis'8-. | % 29
  r8 dis'8-. r8 dis'8-. r4 dis'4-. | % 30
  r8 dis'8-.^\markup { \italic "rit." } r8 dis'8-. r8 dis'8-. r8 dis'8-. | % 31
  r8 eis'8-.\!\mp r8 eis'8-. r4 eis'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key dis \minor \tempo "Straight eighths" 4 = 122 \mark \default r4 ais4->\mf r4 ais4-> | % 1
  r4 ais4-> r4 ais4-> | % 2
  r4 b4-> r4 b4-> | % 3
  r4 gis4-> r4 gis8-> gis8-> | % 4
  r4 ais4-> r4 ais4-> | % 5
  r4 ais4-> r4 ais4-> | % 6
  r4 gis4-> r4 gis4-> | % 7
  r4 fis4-> r4 fis8-> fis8-> | % 8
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
  \time 4/4 \tempo "Più mosso" 4 = 131 \mark \default r4 fis'4->\f r4 fis'4-> | % 17
  r4 fis'4-> r4 fis'4-> | % 18
  r4 fis'4-> r4 fis'4-> | % 19
  r4 eis'4-> r4 eis'8-> eis'8-> | % 20
  r4 eis'4->\< r4 eis'4-> | % 21
  r4 eis'4-> r4 eis'4-> | % 22
  r4 dis'4-> r4 dis'4-> | % 23
  r4 eis'4->\! r4 eis'8-> eis'8-> | % 24
  \break
  \mark \default ais2->\ff fis2 | % 25
  \tuplet 3/2 { ais4-> gis4 ais4 } b2 | % 26
  gis2-> eis2 | % 27
  \tuplet 3/2 { gis4-> fis4 gis4 } ais2 | % 28
  b4->\> b4 \tuplet 3/2 { b8 ais8 ais8 } ais4 | % 29
  gis4-> ais4 \tuplet 3/2 { b8 cis'8 dis'8 } eis'4 \breathe | % 30
  ais2.->^\markup { \italic "rit." } eis'4 | % 31
  dis'1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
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
  r4 f'4-.\< r4 f'4-. | % 13
  r4 f'4-. r4 f'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \mark \default c'1--\mf | % 17
  des'1-- | % 18
  ees'1-- \breathe | % 19
  ees'1-- | % 20
  f'1--\< | % 21
  f'1-- \breathe | % 22
  g'1-- | % 23
  g'1--\! | % 24
  \break
  \mark \default c'4\f des'4 ees'8 des'8 ees'4 \breathe | % 25
  f'2 ees'4. des'8 | % 26
  ees'4 ees'4 \tuplet 3/2 { f'8 g'8 f'8 } ees'4 | % 27
  ees'2 ees'2 \breathe | % 28
  des'4.\> ees'8 g'2 | % 29
  f'8 g'4 bes'8 c''2 | % 30
  c''4^\markup { \italic "rit." } bes'8. g'16 f'2 \breathe | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key f \major \tempo "Alla marcia" 4 = 108 \mark \default r8 a8-.\mf r8 a8-. | % 1
  r8 a8-. r8 a8-. | % 2
  r8 bes8-. r8 bes8-. | % 3
  r8 bes8-. r8 bes8-. | % 4
  r8 a8-. r8 a8-. | % 5
  r8 a8-. r8 a8-. | % 6
  r8 g8-. r8 g8-. | % 7
  r8 a8-. r8 a8-. | % 8
  \break
  \key c \major \mark \default r8 e'8-.\f r8 e'8-. | % 9
  r8 f'8-. r8 f'8-. | % 10
  r8 f'8-. r8 f'8-. | % 11
  r8 f'8-. r8 f'8-. | % 12
  r8 e'8-.\< r8 e'8-. | % 13
  r8 f'8-. r8 f'8-. | % 14
  r8 e'8-. r8 e'8-. | % 15
  r8 e'8-.\! r8 e'8-. | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 116 \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default r8 bes8-.\ff r8 bes8-. | % 25
  r8 bes8-. r8 bes8-. | % 26
  r8 a8-. r8 a8-. | % 27
  r8 a8-. r8 a8-. | % 28
  r8 bes8-.\> r8 bes8-. | % 29
  r8 bes8-. r8 bes8-. | % 30
  r8 c'8-.^\markup { \italic "rit." } r8 c'8-. | % 31
  r8 a8-.\!\mp r8 a8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \major \tempo "Allegretto" 4 = 84 \mark \default r4 dis'2--\mp dis'4-- | % 1
  r4 cis'2-- cis'4-- | % 2
  r4 b2-- b4-- | % 3
  r4 ais2-- ais4-- | % 4
  r4 b2-- b4-- | % 5
  r4 cis'2-- cis'4-- | % 6
  r4 b2-- b4-- | % 7
  r4 ais2-- ais4-- | % 8
  \break
  \mark \default r4 dis'4-. r4 dis'4-. | % 9
  r4 cis'4-. r4 cis'4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 ais4-. r4 ais4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 cis'4-. r4 cis'4-. | % 14
  r4 b4-. r4 b4-. | % 15
  r4 ais4-.\! r4 ais4-. | % 16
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
  \mark \default fis4-.\f fis8-. gis4-. ais4. | % 25
  ais2 gis4. b8-. | % 26
  \tuplet 3/2 { b4-. cis'8-. } dis'4-. cis'2 | % 27
  cis'4. ais8-. cis'2 \breathe | % 28
  fis'2\> \tuplet 3/2 { e'4-. fis'8-. } dis'4-. | % 29
  e'16-. fis'16-. dis'16-. fis'16-. gis'4-. e'2 | % 30
  fis'4-.^\markup { \italic "rit." } gis'8-. ais'8-. gis'4-. b'4-. | % 31
  b'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key ees \major \tempo "Jig tempo" 4. = 44 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \mark \default d'8\mp d'4 d'4 d'4. d'2 | % 9
  d'4 d'4 d'4 d'4. d'4. \breathe | % 10
  d'8 d'4 d'4 d'4. d'2 | % 11
  ees'4 ees'4 ees'4 ees'4. ees'4. \breathe | % 12
  d'8\< d'4 d'4 d'4. d'2 | % 13
  ees'8 ees'4 ees'4 ees'4. ees'2 \breathe | % 14
  f'8 f'4 f'4 f'4. f'2 | % 15
  d'1.\! | % 16
  \break
  \tempo "Più mosso" 4. = 47 \mark \default r8 aes8-.\f aes8-. r8 aes8-. aes8-. r2. | % 17
  r8 g8-. g8-. r8 g8-. g8-. r2. | % 18
  r8 aes8-. aes8-. r8 aes8-. aes8-. r2. | % 19
  r8 bes8-. bes8-. r8 bes8-. bes8-. r2. | % 20
  r8 aes8-.\< aes8-. r8 aes8-. aes8-. r2. | % 21
  r8 bes8-. bes8-. r8 bes8-. bes8-. r2. | % 22
  r8 c'8-. c'8-. r8 c'8-. c'8-. r2. | % 23
  r8 d'8-.\! d'8-. r8 d'8-. d'8-. r2. | % 24
  \break
  \mark \default aes8\mf g4 g4 bes4. aes2 | % 25
  bes4 aes4 g4 f4. aes4. | % 26
  bes8 aes4 aes4 c'4. bes2 \breathe | % 27
  c'4 bes4 aes4 g4. bes4. | % 28
  c'8\> c'4 bes4 bes4. bes2 | % 29
  aes8 bes4 d'4 ees'4. f'2 \breathe | % 30
  bes2.^\markup { \italic "rit." } f'2. | % 31
  ees'1.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Easy swing" 4 = 114 \mark \default r4 cis'4-.\mf r4 cis'4-. | % 1
  cis'4.-- cis'8-. r2 | % 2
  r4 dis'4-. r4 dis'4-. | % 3
  dis'4.-- dis'8-. r2 | % 4
  r4 dis'4-. r4 dis'4-. | % 5
  cis'4.-- cis'8-. r2 | % 6
  r4 bis4-. r4 bis4-. | % 7
  cis'4.-- cis'8-. r2 | % 8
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
  \mark \default eis'4.\f cis'8 dis'2 | % 17
  eis'2. eis'4 | % 18
  gisis'4. eis'8 fis'2 | % 19
  gisis'2. gisis'4 | % 20
  ais'4.\< fis'8 gis'2 \breathe | % 21
  ais'2. ais'4 | % 22
  fis'4. eis'8 dis'2 | % 23
  eis'1\! | % 24
  \break
  \mark \default r4 eis'4-.\mf r4 eis'4-. | % 25
  fis'4.-- fis'8-. r2 | % 26
  r4 eis'4-. r4 eis'4-. | % 27
  cis'4.-- cis'8-. r2 | % 28
  r4 cis'4-.\> r4 cis'4-. | % 29
  bis4.-- bis8-. r2 | % 30
  r4 dis'4-.^\markup { \italic "rit." } r4 dis'4-. | % 31
  cis'4.--\!\mp cis'8-. r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key fis \major \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default ais1~--\mp ais4 | % 9
  gis1~-- gis4 | % 10
  ais1~-- ais4 \breathe | % 11
  ais1~-- ais4 | % 12
  fis1~--\< fis4 | % 13
  fis1~-- fis4 \breathe | % 14
  fis1~-- fis4 | % 15
  gis1~--\! gis4 | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default ais1~--\mf ais4 \breathe | % 17
  gis1~-- gis4 | % 18
  ais1~-- ais4 | % 19
  ais1~-- ais4 \breathe | % 20
  fis1~--\< fis4 | % 21
  fis1~-- fis4 | % 22
  fis1~-- fis4 \breathe | % 23
  gis1~--\! gis4 | % 24
  \break
  \mark \default ais8\f b4 cis'8 cis'4 ais2 | % 25
  gis4 ais4 gis4 gis8 fis8 fis4 \breathe | % 26
  fis4 fis4 gis4 fis2 | % 27
  eis4 fis4 gis4 gis4 ais4 | % 28
  b4\> cis'4 cis'4 eis'2 \breathe | % 29
  fis'4 gis'4 fis'4 eis'2 | % 30
  eis'2.^\markup { \italic "rit." } fis'2 | % 31
  fis'1~\!\mp fis'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Moderato" 4 = 88 \mark \default r4 aes'2--\mp aes'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 aes'2-- aes'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 aes'2-- aes'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 aes'2-- aes'4-- | % 7
  r4 g'2-- g'4-- | % 8
  \break
  \mark \default r4 aes'4-. r4 aes'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 aes'4-. r4 aes'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 aes'4-.\< r4 aes'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 aes'4-. r4 aes'4-. | % 15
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
  \mark \default aes4-.\f g8-. f8-. aes4-. bes4-. | % 25
  \tuplet 3/2 { bes8-. g8-. f8-. } f4-. f2 | % 26
  f4-. aes4-. aes4. bes8-. | % 27
  \tuplet 3/2 { bes4-. des'8-. } ees'4-. des'2 \breathe | % 28
  ees'16-.\> c'16-. aes16-. bes16-. aes4-. aes2 | % 29
  aes8-. bes4-. aes8-. bes2 | % 30
  bes8-.^\markup { \italic "rit." } des'16-. f'16-. aes'8-. g'16-. f'16-. aes'2 | % 31
  aes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro maestoso" 2 = 54 \mark \default ees'4\f ees'2 ees'4 | % 1
  d'4 d'4 d'2 | % 2
  f'4 f'2 f'4 | % 3
  ees'4 ees'4 ees'2 | % 4
  ees'2. \breathe ees'4 | % 5
  d'4 d'4 d'2 | % 6
  f'4 f'2 f'4 | % 7
  ees'1 | % 8
  \break
  \key ees \major \mark \default g'4--\mp g'2-- g'4-- | % 9
  aes'4-- aes'2-- \breathe aes'4-- | % 10
  aes'4-- aes'2-- aes'4-- | % 11
  g'4-- g'2-- g'4-- | % 12
  g'4--\< g'2-- g'4-- | % 13
  bes'4-- bes'2-- bes'4-- | % 14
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
  \mark \default r4 ees'4-.\ff r4 ees'4-. | % 25
  r4 ees'4-. r4 ees'4-. | % 26
  r4 g'4-. r4 g'4-. | % 27
  r4 f'4-. r4 f'4-. | % 28
  r4 ees'4-.\> r4 ees'4-. | % 29
  r4 d'4-. r4 d'4-. | % 30
  r4 f'4-.^\markup { \italic "rit." } r4 f'4-. | % 31
  r4 ees'4-.\!\mp r4 ees'4-. | % 32
 \bar "|." } }
 } }

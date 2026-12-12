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

\bookpart {  \header { title = "No. 1" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Easy swing" 4 = 102 \mark \default r4 ees''4-.\mf r4 ees''4-. | % 1
  ees''4.-- ees''8-. r2 | % 2
  r4 ees''4-. r4 ees''4-. | % 3
  d''4.-- d''8-. r2 | % 4
  r4 d''4-. r4 d''4-. | % 5
  ees''4.-- ees''8-. r2 | % 6
  r4 d''4-. r4 d''4-. | % 7
  ees''4.-- ees''8-. r2 | % 8
  \break
  \key aes \major \mark \default r4 ees''4-.\mp r4 ees''4-. | % 9
  ees''4.-- ees''8-. r2 | % 10
  r4 ees''4-. r4 ees''4-. | % 11
  ees''4.-- ees''8-. r2 | % 12
  r4 f''4-.\< r4 f''4-. | % 13
  ees''4.-- ees''8-. r2 | % 14
  r4 des''4-. r4 des''4-. | % 15
  c''4.--\! c''8-. r2 | % 16
  \break
  \key ees \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r4 ees''4-.\mf r4 ees''4-. | % 25
  ees''4.-- ees''8-. r2 | % 26
  r4 ees''4-. r4 ees''4-. | % 27
  d''4.-- d''8-. r2 | % 28
  r4 c''4-.\> r4 c''4-. | % 29
  c''4.-- c''8-. r2 | % 30
  r4 d''4-.^\markup { \italic "rit." } r4 d''4-. | % 31
  ees''4.--\!\mp ees''8-. r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Tempo di valse" 4 = 134 \mark \default r4 g'4-.\mp g'4-. | % 1
  r4 a'4-. a'4-. | % 2
  r4 a'4-. a'4-. | % 3
  r4 c''4-. c''4-. | % 4
  r4 c''4-. c''4-. | % 5
  r4 c''4-. c''4-. | % 6
  r4 b'4-. b'4-. | % 7
  r4 c''4-. c''4-. | % 8
  \break
  \key a \minor \mark \default r4 c''4-.\mf c''4-. | % 9
  r4 a'4-. a'4-. | % 10
  r4 a'4-. a'4-. | % 11
  r4 gis'4-. gis'4-. | % 12
  r4 a'4-.\< a'4-. | % 13
  r4 a'4-. a'4-. | % 14
  r4 a'4-. a'4-. | % 15
  r4 a'4-.\! a'4-. | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 144 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default g'4 e'2 | % 25
  f'2 g'4 | % 26
  a'4 f'2 | % 27
  g'2 a'4 | % 28
  a'4\> a'8 g'16 g'16 g'4 | % 29
  f'4 g'8 b'16 c''16 d''4 \breathe | % 30
  g'2^\markup { \italic "rit." } d''4 | % 31
  c''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key e \minor \tempo "Adagio" 4 = 70 \mark \default R1*3/4 | % 1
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
  b'2.-- | % 12
  c''2.--\< | % 13
  c''2.-- \breathe | % 14
  dis''2.-- | % 15
  dis''2.--\! | % 16
  \break
  \mark \default g'2.--\mf \breathe | % 17
  a'2.-- | % 18
  a'2.-- | % 19
  b'2.-- \breathe | % 20
  c''2.--\< | % 21
  c''2.-- | % 22
  dis''2.-- \breathe | % 23
  dis''2.--\! | % 24
  \break
  \mark \default e'4\f c'8 c'8 e'4 | % 25
  e'4 fis'8 a'16 c''16 d''4 \breathe | % 26
  d''8 e''4 d''4 e''8 | % 27
  d''4 b'4. g'8 | % 28
  g'8\> fis'16 g'16 fis'4 a'4 \breathe | % 29
  a'4 g'8 a'16 g'16 fis'4 | % 30
  fis'8^\markup { \italic "rit." } g'16 fis'16 g'4 e'4 | % 31
  e'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro maestoso" 2 = 48 \mark \default d''2\f d''2 | % 1
  ees''4 ees''4 ees''2 | % 2
  ees''2 ees''2 \breathe | % 3
  f''4 f''4 f''2 | % 4
  ees''2 ees''2 | % 5
  d''4 d''4 d''2 \breathe | % 6
  c''4 c''2. | % 7
  d''1 | % 8
  \break
  \key d \major \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key bes \major \tempo "Più mosso" 2 = 51 \mark \default g''4-> bes''2. | % 17
  g''4-> bes''2. | % 18
  a''4-> c'''2. | % 19
  g''2-> \breathe bes''2 | % 20
  f''4->\< a''2. | % 21
  g''4-> bes''2. | % 22
  g''4-> ees''2. \breathe | % 23
  f''1->\! | % 24
  \break
  \mark \default r4 f''4-.\ff r4 f''4-. | % 25
  r4 g''4-. r4 g''4-. | % 26
  r4 g''4-. r4 g''4-. | % 27
  r4 g''4-. r4 g''4-. | % 28
  r4 g''4-.\> r4 g''4-. | % 29
  r4 g''4-. r4 g''4-. | % 30
  r4 f''4-.^\markup { \italic "rit." } r4 f''4-. | % 31
  r4 f''4-.\!\mp r4 f''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \minor \tempo "Allegretto" 4 = 88 \mark \default d''2--\mp d''2-- | % 1
  f''2-- f''2-- | % 2
  g''2-- g''2-- \breathe | % 3
  d''2-- d''2-- | % 4
  d''2-- d''2-- | % 5
  f''2-- f''2-- \breathe | % 6
  g''2-- g''2-- | % 7
  fis''2-- fis''2-- | % 8
  \break
  \mark \default r4 d''4-. r4 d''4-. | % 9
  r4 f''4-. r4 f''4-. | % 10
  r4 g''4-. r4 g''4-. | % 11
  r4 d''4-. r4 d''4-. | % 12
  r4 d''4-.\< r4 d''4-. | % 13
  r4 f''4-. r4 f''4-. | % 14
  r4 g''4-. r4 g''4-. | % 15
  r4 fis''4-.\! r4 fis''4-. | % 16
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
  \mark \default bes'4-.\f d''8-. c''16-. d''16-. bes'2 | % 25
  a'8-. c''4-. a'8-. c''2 | % 26
  bes'4-. c''8.-. ees''16-. f''2 \breathe | % 27
  fis''4-. g''8-. fis''4-. d''8-. fis''4-. | % 28
  d''16-.\> bes'16-. d''8-. ees''4-. f''2 | % 29
  ees''8-. ees''8-. d''4-. ees''2 \breathe | % 30
  fis''4-.^\markup { \italic "rit." } ees''8-. g''8-. fis''4-. g''4-. | % 31
  g''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Latin groove" 4 = 102 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a'2\mp c''4-. d''4-. | % 9
  d''16-. d''16-. a'8-. c''4-. d''2 | % 10
  gis'2 b'4. c''8-. | % 11
  c''16-. c''16-. g'8-. b'4-. c''2 \breathe | % 12
  a'2\< f'4-. e'4-. | % 13
  b'2 g'4-. f'4-. | % 14
  f'2 a'4-. d''4-. | % 15
  e'1\! | % 16
  \break
  \tempo "Più mosso" 4 = 110 \mark \default r8 b'8-.\mf r8 b'8-. r8 b'8-. r8 b'8-. | % 17
  r8 b'8-. r8 b'8-. r4 b'4-. | % 18
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 19
  r8 a'8-. r8 a'8-. r4 a'4-. | % 20
  r8 a'8-.\< r8 a'8-. r8 a'8-. r8 a'8-. | % 21
  r8 a'8-. r8 a'8-. r4 a'4-. | % 22
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 23
  r8 gis'8-.\! r8 gis'8-. r4 gis'4-. | % 24
  \break
  \mark \default a'4-.\f b'8-. b'4-. a'8-. g'4-. | % 25
  b'4-. c''4-. b'2 | % 26
  b'2 gis'4-. f'4-. | % 27
  f'16-. f'16-. b'8-. g'4-. f'2 \breathe | % 28
  f'2\> f'4-. e'4-. | % 29
  d''2 c''4-. b'4-. | % 30
  e'2.^\markup { \italic "rit." } b'4-. | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Rock" 4 = 116 \mark \default r4 c''4->\mf r4 c''4-> | % 1
  r4 c''4-> r4 c''4-> | % 2
  r4 c''4-> r4 c''4-> | % 3
  r4 c''4-> r4 c''8-> c''8-> | % 4
  r4 d''4-> r4 d''4-> | % 5
  r4 c''4-> r4 c''4-> | % 6
  r4 c''4-> r4 c''4-> | % 7
  r4 c''4-> r4 c''8-> c''8-> | % 8
  \break
  \key d \minor \mark \default r4 f''4->\mp r4 f''4-> | % 9
  r4 e''4-> r4 e''4-> | % 10
  r4 e''4-> r4 e''4-> | % 11
  r4 d''4-> r4 d''8-> d''8-> | % 12
  r4 d''4->\< r4 d''4-> | % 13
  r4 e''4-> r4 e''4-> | % 14
  r4 f''4-> r4 f''4-> | % 15
  r4 f''4->\! r4 f''8-> f''8-> | % 16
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
  \mark \default r4 f''4->\ff r4 f''4-> | % 25
  r4 f''4-> r4 f''4-> | % 26
  r4 f''4-> r4 f''4-> | % 27
  r4 f''4-> r4 f''8-> f''8-> | % 28
  r4 f''4->\> r4 f''4-> | % 29
  r4 g''4-> r4 g''4-> | % 30
  r4 g''4->^\markup { \italic "rit." } r4 g''4-> | % 31
  r4 a''4->\!\mp r4 a''8-> a''8-> | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Moderato" 4 = 74 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 d''4-.\mp r4 d''4-. | % 9
  r4 d''4-. r4 d''4-. | % 10
  r4 d''4-. r4 d''4-. | % 11
  r4 cis''4-. r4 cis''4-. | % 12
  r4 d''4-.\< r4 d''4-. | % 13
  r4 d''4-. r4 d''4-. | % 14
  r4 d''4-. r4 d''4-. | % 15
  r4 cis''4-.\! r4 cis''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 79 \mark \default d''1--\mf | % 17
  d''1-- | % 18
  d''1-- \breathe | % 19
  cis''1-- | % 20
  d''1--\< | % 21
  d''1-- \breathe | % 22
  d''1-- | % 23
  cis''1--\! | % 24
  \break
  \mark \default a'2\f \breathe bes'4 d''4 | % 25
  d''16 c''16 d''8 bes'4 d''2 | % 26
  d''4 e''4 d''4. e''8 \breathe | % 27
  e''8 g''16 e''16 f''4 g''2 | % 28
  f''4\> g''8 g''16 g''16 g''2 | % 29
  f''4 e''4 d''4 c''4 \breathe | % 30
  cis''2^\markup { \italic "rit." } d''2 | % 31
  d''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \major \tempo "Moderato" 4 = 98 \mark \default b'2--\mp b'2-- | % 1
  e''2-- e''2-- | % 2
  e''2-- e''2-- | % 3
  d''2-- \breathe d''2-- | % 4
  d''2-- d''2-- | % 5
  e''2-- e''2-- | % 6
  e''2-- e''2-- \breathe | % 7
  d''2-- d''2-- | % 8
  \break
  \mark \default r4 b'4-. r4 b'4-. | % 9
  r4 e''4-. r4 e''4-. | % 10
  r4 e''4-. r4 e''4-. | % 11
  r4 d''4-. r4 d''4-. | % 12
  r4 d''4-.\< r4 d''4-. | % 13
  r4 e''4-. r4 e''4-. | % 14
  r4 e''4-. r4 e''4-. | % 15
  r4 d''4-.\! r4 d''4-. | % 16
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
  \mark \default g''4-.\f e''8.-. fis''16-. g''2 | % 25
  g''2 a''8-. b''8-. g''4-. | % 26
  g''4. b''8-. a''2 | % 27
  a''4-. b''4-. a''8-. b''8-. b''4-. \breathe | % 28
  g''4-.\> e''4-. c''8.-. d''16-. e''4-. | % 29
  e''8-. fis''4-. g''4-. a''4-. fis''8-. | % 30
  fis''2.^\markup { \italic "rit." } g''4-. | % 31
  g''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Allegro moderato" 4 = 114 \mark \default d''4--\mf d''2-- d''4-- | % 1
  d''4-- d''2-- d''4-- | % 2
  d''4-- d''2-- d''4-- | % 3
  cis''4-- cis''2-- \breathe cis''4-- | % 4
  cis''4-- cis''2-- cis''4-- | % 5
  d''4-- d''2-- d''4-- | % 6
  cis''4-- cis''2-- cis''4-- | % 7
  d''4-- d''2-- \breathe d''4-- | % 8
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
  \key d \major \tempo "Più mosso" 4 = 123 \mark \default cis''4-. b'4-. a'4-. g'4-. | % 17
  e'2 g'2 | % 18
  d''4-. cis''4-. b'4-. a'4-. | % 19
  fis'2 a'2 \breathe | % 20
  b'4-.\< a'8.-. g'16-. fis'2 | % 21
  d'2 fis'2 | % 22
  b'16-. a'16-. a'8-. a'4-. g'2 | % 23
  a'1\! \breathe | % 24
  \break
  \mark \default d''1--\f | % 25
  d''1-- | % 26
  d''1-- | % 27
  cis''1-- \breathe | % 28
  b'1--\> | % 29
  b'1-- | % 30
  cis''1--^\markup { \italic "rit." } | % 31
  d''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \minor \tempo "Moderato" 2 = 52 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \key c \minor \mark \default ees''2->\mp ees''2 | % 9
  d''2.-> d''4 | % 10
  ees''2-> ees''2 | % 11
  f''2-> \breathe f''2 | % 12
  ees''2->\< ees''2 | % 13
  g''4-> g''2. | % 14
  ees''2-> ees''8 f''8 f''4 \breathe | % 15
  g''1->\! | % 16
  \break
  \key f \minor \mark \default f''1--\f | % 17
  ees''1-- | % 18
  ees''1-- \breathe | % 19
  des''1-- | % 20
  aes'1--\< | % 21
  g'1-- | % 22
  aes'1-- \breathe | % 23
  g'1--\! | % 24
  \break
  \mark \default aes'2->\ff aes'2 | % 25
  bes'4-> bes'8 c''4 aes'4. | % 26
  bes'2-> \breathe bes'2 | % 27
  c''4-> c''8 des''4 bes'4. | % 28
  des''2->\> des''8 c''8 c''4 | % 29
  bes'2-> aes'8 aes'8 g'4 \breathe | % 30
  c''2.->^\markup { \italic "rit." } g'4 | % 31
  f'1->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \minor \tempo "Andante" 4 = 74 \mark \default bes'2--\p bes'2-- | % 1
  bes'2-- bes'2-- | % 2
  c''2-- \breathe c''2-- | % 3
  a'2-- a'2-- | % 4
  bes'2-- bes'2-- \breathe | % 5
  bes'2-- bes'2-- | % 6
  a'2-- a'2-- | % 7
  bes'2-- \breathe bes'2-- | % 8
  \break
  \key c \minor \mark \default r4 c''4-.\mp r4 c''4-. | % 9
  r4 c''4-. r4 c''4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 b'4-. r4 b'4-. | % 12
  r4 c''4-.\< r4 c''4-. | % 13
  r4 c''4-. r4 c''4-. | % 14
  r4 c''4-. r4 c''4-. | % 15
  r4 c''4-.\! r4 c''4-. | % 16
  \break
  \key g \minor \tempo "Più mosso" 4 = 79 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default g''4\mf g''4 g''4 g''4 | % 25
  g''1 | % 26
  g''4 g''4 g''2 \breathe | % 27
  g''1 | % 28
  g''4\> g''4 g''4 g''4 | % 29
  g''4 g''4 g''4 g''4 \breathe | % 30
  fis''2.^\markup { \italic "rit." } fis''4 | % 31
  bes''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Andante" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes'4-.\mp r4 bes'4-. | % 9
  r4 c''4-. r4 c''4-. | % 10
  r4 c''4-. r4 c''4-. | % 11
  r4 d''4-. r4 d''4-. | % 12
  r4 ees''4-.\< r4 ees''4-. | % 13
  r4 c''4-. r4 c''4-. | % 14
  r4 c''4-. r4 c''4-. | % 15
  r4 d''4-.\! r4 d''4-. | % 16
  \break
  \mark \default bes'1--\mf | % 17
  c''1-- \breathe | % 18
  c''1-- | % 19
  d''1-- \breathe | % 20
  ees''1--\< | % 21
  c''1-- \breathe | % 22
  c''1-- | % 23
  d''1--\! \breathe | % 24
  \break
  \mark \default bes'4\f g'4 f'4 \tuplet 3/2 { g'8 f'8 g'8 } | % 25
  aes'4 g'4 f'4 \tuplet 3/2 { aes'8 bes'8 aes'8 \breathe } | % 26
  g'4. bes'8 c''2 | % 27
  d''2 c''4. c''8 \breathe | % 28
  bes'4\> c''4 bes'8. c''16 ees''4 | % 29
  ees''2 \tuplet 3/2 { g''4 aes''8 } g''4 \breathe | % 30
  f''2^\markup { \italic "rit." } ees''4 d''4 | % 31
  ees''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Straight eighths" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default r4 aes'4->\mp r4 aes'4-> | % 9
  r4 aes'4-> r4 aes'4-> | % 10
  r4 aes'4-> r4 aes'4-> | % 11
  r4 aes'4-> r4 aes'8-> aes'8-> | % 12
  r4 aes'4->\< r4 aes'4-> | % 13
  r4 aes'4-> r4 aes'4-> | % 14
  r4 aes'4-> r4 aes'4-> | % 15
  r4 aes'4->\! r4 aes'8-> aes'8-> | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 120 \mark \default r4 ees''4->\f r4 ees''4-> | % 17
  r4 ees''4-> r4 ees''4-> | % 18
  r4 ees''4-> r4 ees''4-> | % 19
  r4 ees''4-> r4 ees''8-> ees''8-> | % 20
  r4 c''4->\< r4 c''4-> | % 21
  r4 c''4-> r4 c''4-> | % 22
  r4 c''4-> r4 c''4-> | % 23
  r4 b'4->\! r4 b'8-> b'8-> | % 24
  \break
  \mark \default ees''2->\ff d''2 | % 25
  bes'4-> aes'4 f'4. g'8 | % 26
  d''2.-> c''4 | % 27
  aes'8-> g'4 ees'8 f'2 | % 28
  aes'4->\> g'4 g'2 \breathe | % 29
  f'4-> bes'4 d''2 | % 30
  g'2.->^\markup { \italic "rit." } d''4 | % 31
  c''1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Moderato" 4 = 92 \mark \default fis''2--\mp fis''2-- | % 1
  g''2-- g''2-- | % 2
  e''2-- e''2-- | % 3
  g''2-- \breathe g''2-- | % 4
  fis''2-- fis''2-- | % 5
  b''2-- b''2-- | % 6
  a''2-- a''2-- \breathe | % 7
  b''2-- b''2-- | % 8
  \break
  \mark \default r4 fis''4-. r4 fis''4-. | % 9
  r4 g''4-. r4 g''4-. | % 10
  r4 e''4-. r4 e''4-. | % 11
  r4 g''4-. r4 g''4-. | % 12
  r4 fis''4-.\< r4 fis''4-. | % 13
  r4 b''4-. r4 b''4-. | % 14
  r4 a''4-. r4 a''4-. | % 15
  r4 b''4-.\! r4 b''4-. | % 16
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
  \mark \default a'2\f fis'2 | % 25
  g'4-. fis'8.-. g'16-. a'2 | % 26
  a'8-. fis'8-. a'8-. b'8-. cis''2 | % 27
  b'4-. cis''8-. d''4-. e''4. \breathe | % 28
  d''2\> e''4. e''8-. | % 29
  d''2 e''4-. d''4-. | % 30
  cis''16-.^\markup { \italic "rit." } d''16-. fis''8-. e''4-. d''2 | % 31
  d''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key a \major \tempo "Alla marcia" 4 = 104 \mark \default r8 e''8-.\mf r8 e''8-. | % 1
  r8 fis''8-. r8 fis''8-. | % 2
  r8 fis''8-. r8 fis''8-. | % 3
  r8 gis''8-. r8 gis''8-. | % 4
  r8 a''8-. r8 a''8-. | % 5
  r8 a''8-. r8 a''8-. | % 6
  r8 gis''8-. r8 gis''8-. | % 7
  r8 a''8-. r8 a''8-. | % 8
  \break
  \key d \major \mark \default R1*2/4 | % 9
  R1*2/4 | % 10
  R1*2/4 | % 11
  R1*2/4 | % 12
  R1*2/4 | % 13
  R1*2/4 | % 14
  R1*2/4 | % 15
  R1*2/4 | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 112 \mark \default r8 gis'8-.\f r8 gis'8-. | % 17
  r8 a'8-. r8 a'8-. | % 18
  r8 a'8-. r8 a'8-. | % 19
  r8 b'8-. r8 b'8-. | % 20
  r8 b'8-.\< r8 b'8-. | % 21
  r8 cis''8-. r8 cis''8-. | % 22
  r8 d''8-. r8 d''8-. | % 23
  r8 e''8-.\! r8 e''8-. | % 24
  \break
  \mark \default cis''4-.\ff e''8-. cis''8-. \breathe | % 25
  a'4. cis''8-. | % 26
  d''8.-. fis''16-. d''4-. | % 27
  b'4. d''8-. | % 28
  fis'4-.\> e''4-. | % 29
  d''4-. b'4-. | % 30
  b'2^\markup { \italic "rit." } | % 31
  a'2\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Vivace" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key d \minor \mark \default a'4-.\mp f'4-. a'8.-. g'16-. a'4-. | % 9
  f'2 f'4-. a'4-. | % 10
  g'4-. e'4-. g'8.-. f'16-. g'4-. | % 11
  e'2 e'4-. g'4-. \breathe | % 12
  a'4-.\< c''4-. a'8.-. bes'16-. a'4-. | % 13
  bes'4-. d''4-. bes'8.-. c''16-. bes'4-. | % 14
  bes'4-. a'4-. g'2 | % 15
  a'1\! \breathe | % 16
  \break
  \key f \major \mark \default a'4--\mf a'2-- a'4-- | % 17
  bes'4-- bes'2-- bes'4-- | % 18
  bes'4-- bes'2-- bes'4-- | % 19
  c''4-- c''2-- \breathe c''4-- | % 20
  c''4--\< c''2-- c''4-- | % 21
  d''4-- d''2-- d''4-- | % 22
  d''4-- d''2-- d''4-- | % 23
  e''4--\! e''2-- \breathe e''4-- | % 24
  \break
  \mark \default c''4-.\f e''4-. c''8.-. d''16-. c''4-. | % 25
  bes'4-. d''4-. bes'8.-. c''16-. bes'4-. | % 26
  c''4-. e''4-. c''8.-. d''16-. c''4-. | % 27
  d''4-. f''4-. d''8.-. e''16-. d''4-. \breathe | % 28
  d''4-.\> c''4-. c''2 | % 29
  bes'4-. a'4-. g'2 | % 30
  c''2.^\markup { \italic "rit." } g'4-. | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default d''2.--\mp | % 9
  c''2.-- | % 10
  d''2.-- | % 11
  d''2.-- \breathe | % 12
  ees''2.--\< | % 13
  d''2.-- | % 14
  ees''2.-- | % 15
  f''2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default d''2.--\mf | % 17
  c''2.-- | % 18
  d''2.-- | % 19
  d''2.-- \breathe | % 20
  ees''2.--\< | % 21
  d''2.-- | % 22
  ees''2.-- | % 23
  f''2.--\! \breathe | % 24
  \break
  \mark \default d''4\f c''4 c''4 | % 25
  c''4 c''8 d''4 d''8 | % 26
  d''4 d''4. c''8 | % 27
  d''4 ees''2 \breathe | % 28
  ees''8.\> f''16 g''4 bes''4 | % 29
  bes''4 a''8. g''16 g''4 | % 30
  a''4^\markup { \italic "rit." } bes''8 d'''4 c'''8 | % 31
  bes''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Allegro" 4 = 96 \mark \default b'2--\mp b'2-- | % 1
  a'2-- a'2-- | % 2
  b'2-- b'2-- | % 3
  cis''2-- cis''2-- \breathe | % 4
  d''2-- d''2-- | % 5
  cis''2-- cis''2-- | % 6
  d''2-- d''2-- | % 7
  fis''2-- fis''2-- | % 8
  \break
  \mark \default r4 b'4-. r4 b'4-. | % 9
  r4 a'4-. r4 a'4-. | % 10
  r4 b'4-. r4 b'4-. | % 11
  r4 cis''4-. r4 cis''4-. | % 12
  r4 d''4-.\< r4 d''4-. | % 13
  r4 cis''4-. r4 cis''4-. | % 14
  r4 d''4-. r4 d''4-. | % 15
  r4 fis''4-.\! r4 fis''4-. | % 16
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
  \mark \default fis'8-.\f e'4-. e'4-. e'4-. e'8-. | % 25
  e'8-. fis'16-. a'16-. g'4-. b'2 | % 26
  b'4-. d''4-. cis''8-. b'8-. a'4-. | % 27
  ais'2 ais'4-. g'4-. \breathe | % 28
  d''8-.\> b'16-. cis''16-. b'4-. d''2 | % 29
  e''8.-. d''16-. b'4-. a'2 | % 30
  ais'2^\markup { \italic "rit." } b'2 | % 31
  b'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key aes \major \tempo "Tempo di valse" 4 = 126 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key ees \major \mark \default r4 ees''4-.\mf ees''4-. | % 9
  r4 ees''4-. ees''4-. | % 10
  r4 bes'4-. bes'4-. | % 11
  r4 aes'4-. aes'4-. | % 12
  r4 g'4-.\< g'4-. | % 13
  r4 c''4-. c''4-. | % 14
  r4 g'4-. g'4-. | % 15
  r4 g'4-.\! g'4-. | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 136 \mark \default r4 bes'4-.\f bes'4-. | % 17
  r4 bes'4-. bes'4-. | % 18
  r4 c''4-. c''4-. | % 19
  r4 c''4-. c''4-. | % 20
  r4 des''4-.\< des''4-. | % 21
  r4 des''4-. des''4-. | % 22
  r4 des''4-. des''4-. | % 23
  r4 ees''4-.\! ees''4-. | % 24
  \break
  \mark \default ees''4\mf f''2 | % 25
  des''8 des''16 bes'16 aes'4 c''4 | % 26
  des''2 ees''4 | % 27
  c''4 c''8 aes'16 g'16 bes'4 | % 28
  f'4\> bes'4. ees''8 | % 29
  des''4 c''4. bes'8 | % 30
  ees''2^\markup { \italic "rit." } \breathe bes'4 | % 31
  aes'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. The last section moves up a step: read the new key signature before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Driving rock" 4 = 124 \mark \default r4 e''4->\mf r4 e''4-> | % 1
  r4 e''4-> r4 e''4-> | % 2
  r4 fis''4-> r4 fis''4-> | % 3
  r4 fis''4-> r4 fis''8-> fis''8-> | % 4
  r4 fis''4-> r4 fis''4-> | % 5
  r4 e''4-> r4 e''4-> | % 6
  r4 dis''4-> r4 dis''4-> | % 7
  r4 e''4-> r4 e''8-> e''8-> | % 8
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
  \mark \default r4 a'4->\f r4 a'4-> | % 17
  r4 gis'4-> r4 gis'4-> | % 18
  r4 gis'4-> r4 gis'4-> | % 19
  r4 a'4-> r4 a'8-> a'8-> | % 20
  r4 a'4->\< r4 a'4-> | % 21
  r4 gis'4-> r4 gis'4-> | % 22
  r4 a'4-> r4 a'4-> | % 23
  r4 b'4->\! r4 b'8-> b'8-> | % 24
  \break
  \key ges \major \mark \default des''2->\ff f''8 ces''8 ces''4 | % 25
  aes'4.-> bes'8 aes'2 | % 26
  ees''4-> ges''8 aes''4 f''4. | % 27
  f''2-> \tuplet 3/2 { ges''4 f''8 } ees''4 | % 28
  ees''4->\> ees''8 des''4 des''4. \breathe | % 29
  ces''4-> bes'8 bes'4 aes'4. | % 30
  des''2.->^\markup { \italic "rit." } aes'4 | % 31
  ges''1->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Adagio" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key d \minor \mark \default f''4\p e''4 f''4 | % 9
  f''2-- g''4 | % 10
  g''4 f''4 g''4 \breathe | % 11
  e''2-- f''4 | % 12
  f''4\< e''4 f''4 | % 13
  f''4 f''4 g''4 \breathe | % 14
  bes''2-- g''4 | % 15
  a''2.--\! | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 62 \mark \default r4 bes''4-.\mp r4 | % 17
  r4 a''4-. r4 | % 18
  r4 a''4-. r4 | % 19
  r4 f''4-. r4 | % 20
  r4 e''4-.\< r4 | % 21
  r4 g''4-. r4 | % 22
  r4 f''4-. r4 | % 23
  r4 e''4-.\! r4 | % 24
  \break
  \mark \default a'4\p g'4 a'4 | % 25
  g'2-- f'8 a'8 | % 26
  c''4. bes'8 c''4 | % 27
  bes'2-- \breathe a'8 c''8 | % 28
  d''2--\> c''4 | % 29
  bes'2-- g'4 | % 30
  c''2--^\markup { \italic "rit." } g'4 \breathe | % 31
  f'2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Moderato" 4 = 56 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default bes'2.--\mp | % 9
  bes'2.-- | % 10
  bes'2.-- \breathe | % 11
  a'2.-- | % 12
  bes'2.--\< | % 13
  bes'2.-- \breathe | % 14
  g'2.-- | % 15
  f'2.--\! | % 16
  \break
  \mark \default bes'2.--\mf \breathe | % 17
  bes'2.-- | % 18
  bes'2.-- | % 19
  a'2.-- \breathe | % 20
  bes'2.--\< | % 21
  bes'2.-- | % 22
  g'2.-- \breathe | % 23
  f'2.--\! | % 24
  \break
  \mark \default f''4\f a''8 g''4 a''8 | % 25
  g''4 f''4 f''4 \breathe | % 26
  g''8 ees''16 f''16 g''4 f''4 | % 27
  f''4 d''8 ees''8 f''4 | % 28
  f''8.\> ees''16 f''4 g''4 \breathe | % 29
  \tuplet 3/2 { g''4 f''8 } a''4 f''4 | % 30
  f''8^\markup { \italic "rit." } f''16 g''16 f''4 a''4 | % 31
  bes''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 118 \mark \default ees''4--\mf ees''2-- ees''4-- | % 1
  d''4-- d''2-- d''4-- | % 2
  ees''4-- ees''2-- ees''4-- | % 3
  d''4-- d''2-- d''4-- | % 4
  ees''4-- ees''2-- \breathe ees''4-- | % 5
  d''4-- d''2-- d''4-- | % 6
  d''4-- d''2-- d''4-- | % 7
  ees''4-- ees''2-- ees''4-- | % 8
  \break
  \key g \major \mark \default r4 b'4-.\mp r4 b'4-. | % 9
  r4 c''4-. r4 c''4-. | % 10
  r4 b'4-. r4 b'4-. | % 11
  r4 c''4-. r4 c''4-. | % 12
  r4 b'4-.\< r4 b'4-. | % 13
  r4 b'4-. r4 b'4-. | % 14
  r4 c''4-. r4 c''4-. | % 15
  r4 b'4-.\! r4 b'4-. | % 16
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
  \mark \default bes'4-.\f aes'4-. bes'2 | % 25
  g'4-. f'4-. g'4-. \tuplet 3/2 { bes'8-. d''8-. bes'8-. } | % 26
  aes'4-. g'4-. aes'2 | % 27
  f'4-. ees'4-. \tuplet 3/2 { f'8-. aes'8-. c''8-. } aes'4-. | % 28
  c''4-.\> bes'4-. bes'2 \breathe | % 29
  aes'4-. g'4-. f'2 | % 30
  bes'2.^\markup { \italic "rit." } f'4-. | % 31
  ees''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key cis \minor \tempo "Allegro" 4 = 92 \mark \default cis''2--\mp cis''2-- | % 1
  cis''2-- cis''2-- | % 2
  cis''2-- cis''2-- | % 3
  dis''2-- \breathe dis''2-- | % 4
  cis''2-- cis''2-- | % 5
  cis''2-- cis''2-- | % 6
  cis''2-- cis''2-- \breathe | % 7
  bis'2-- bis'2-- | % 8
  \break
  \mark \default r4 cis''4-. r4 cis''4-. | % 9
  r4 cis''4-. r4 cis''4-. | % 10
  r4 cis''4-. r4 cis''4-. | % 11
  r4 dis''4-. r4 dis''4-. | % 12
  r4 cis''4-.\< r4 cis''4-. | % 13
  r4 cis''4-. r4 cis''4-. | % 14
  r4 cis''4-. r4 cis''4-. | % 15
  r4 bis'4-.\! r4 bis'4-. | % 16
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
  \mark \default gis'4-.\f a'8-. fis'4-. e'8-. gis'4-. | % 25
  a'2 fis'8-. a'8-. b'4-. | % 26
  a'8-. gis'4-. b'4-. cis''4-. b'8-. | % 27
  bis'2 \breathe \tuplet 3/2 { dis''4-. e''8-. } fis''4-. | % 28
  gis'2\> \tuplet 3/2 { fis'4-. e'8-. } fis'4-. | % 29
  fis'8-. a'8-. cis''8-. e''8-. dis''2 | % 30
  dis''16-.^\markup { \italic "rit." } cis''16-. bis'8-. dis''4-. cis''2 \breathe | % 31
  cis''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key des \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 106 \mark \default r4 des''4-.\mf r4 des''4-. | % 1
  des''4.-- des''8-. r2 | % 2
  r4 des''4-. r4 des''4-. | % 3
  des''4.-- des''8-. r2 | % 4
  r4 des''4-. r4 des''4-. | % 5
  bes'4.-- bes'8-. r2 | % 6
  r4 c''4-. r4 c''4-. | % 7
  des''4.-- des''8-. r2 | % 8
  \break
  \key ges \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key des \major \tempo "Più mosso" 4 = 114 \mark \default des''16\f c''16 bes'8 bes'4 bes'2 | % 17
  des''8 c''16 bes'16 c''4 bes'2 | % 18
  ees''4 des''8 c''16 c''16 c''2 | % 19
  ees''8 des''16 c''16 des''4 c''2 | % 20
  des''16\< c''16 bes'8 bes'4 bes'2 \breathe | % 21
  des''8 c''16 bes'16 c''4 bes'2 | % 22
  bes'2 aes'8 aes'8 ges'4 | % 23
  aes'1\! | % 24
  \break
  \mark \default r4 des''4-.\mf r4 des''4-. | % 25
  des''4.-- des''8-. r2 | % 26
  r4 ees''4-. r4 ees''4-. | % 27
  c''4.-- c''8-. r2 | % 28
  r4 des''4-.\> r4 des''4-. | % 29
  ees''4.-- ees''8-. r2 | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  des''4.--\!\mp des''8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \minor \tempo "Waltz" 4 = 114 \mark \default r4 des''4-.\mp des''4-. | % 1
  r4 des''4-. des''4-. | % 2
  r4 c''4-. c''4-. | % 3
  r4 a'4-. a'4-. | % 4
  r4 des''4-. des''4-. | % 5
  r4 c''4-. c''4-. | % 6
  r4 a'4-. a'4-. | % 7
  r4 bes'4-. bes'4-. | % 8
  \break
  \key ees \minor \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \key bes \minor \mark \default r4 des''4-.\f des''4-. | % 17
  r4 bes'4-. bes'4-. | % 18
  r4 bes'4-. bes'4-. | % 19
  r4 bes'4-. bes'4-. | % 20
  r4 c''4-.\< c''4-. | % 21
  r4 des''4-. des''4-. | % 22
  r4 ees''4-. ees''4-. | % 23
  r4 c''4-.\! c''4-. | % 24
  \break
  \mark \default f''4\mf bes''8 ges''8 f''4 | % 25
  f''4 ges''4 f''4 | % 26
  ges''2 bes''8 ges''8 | % 27
  bes''2 aes''8 ges''8 | % 28
  ges''2\> ges''8 f''8 | % 29
  ees'''2 \breathe des'''8 c'''8 | % 30
  f''2^\markup { \italic "rit." } c'''4 | % 31
  bes''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 ees''4-. | % 9
  r4 f''4-. r4 f''4-. | % 10
  r4 f''4-. r4 f''4-. | % 11
  r4 g''4-. r4 g''4-. | % 12
  r4 aes''4-.\< r4 aes''4-. | % 13
  r4 aes''4-. r4 aes''4-. | % 14
  r4 g''4-. r4 g''4-. | % 15
  r4 g''4-.\! r4 g''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 82 \mark \default ees''1--\mf | % 17
  f''1-- | % 18
  f''1-- \breathe | % 19
  g''1-- | % 20
  aes''1--\< | % 21
  aes''1-- | % 22
  g''1-- \breathe | % 23
  g''1--\! | % 24
  \break
  \mark \default ees'4\f d'4 ees'4 f'8 ees'8 | % 25
  f'8. aes'16 aes'4 bes'2 | % 26
  bes'2 \breathe c''2 | % 27
  bes'2 \tuplet 3/2 { g'4 aes'8 } c''4 | % 28
  c''8\> ees''8 d''4 ees''2 | % 29
  f''4 \tuplet 3/2 { d''4 c''8 } bes'4 d''4 \breathe | % 30
  d''2^\markup { \italic "rit." } ees''4 d''4 | % 31
  c''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Allegretto" 4 = 86 \mark \default c''2--\mp c''2-- | % 1
  des''2-- des''2-- | % 2
  bes'2-- bes'2-- | % 3
  des''2-- \breathe des''2-- | % 4
  c''2-- c''2-- | % 5
  des''2-- des''2-- | % 6
  bes'2-- bes'2-- \breathe | % 7
  des''2-- des''2-- | % 8
  \break
  \mark \default r4 c''4-. r4 c''4-. | % 9
  r4 des''4-. r4 des''4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 des''4-. r4 des''4-. | % 12
  r4 c''4-.\< r4 c''4-. | % 13
  r4 des''4-. r4 des''4-. | % 14
  r4 bes'4-. r4 bes'4-. | % 15
  r4 des''4-.\! r4 des''4-. | % 16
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
  \mark \default c''4-.\f bes'4-. g'8-. f'8-. f'4-. | % 25
  f'2 f'4. f'8-. | % 26
  g'4-. aes'4-. g'8.-. bes'16-. des''4-. | % 27
  \tuplet 3/2 { des''8-. c''8-. des''8-. } f''4-. ees''2 \breathe | % 28
  \tuplet 3/2 { aes'4-.\> bes'8-. } c''4-. ees''2 | % 29
  des''4-. des''8.-. f''16-. ees''2 | % 30
  ees''4-.^\markup { \italic "rit." } f''4-. g''4-. aes''4-. | % 31
  aes''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Andante" 4 = 72 \mark \default f''2--\p f''2-- | % 1
  e''2-- e''2-- | % 2
  f''2-- f''2-- \breathe | % 3
  f''2-- f''2-- | % 4
  ees''2-- ees''2-- | % 5
  ees''2-- ees''2-- \breathe | % 6
  e''2-- e''2-- | % 7
  f''2-- f''2-- | % 8
  \break
  \key aes \major \mark \default r4 c''4-.\mp r4 c''4-. | % 9
  r4 bes'4-. r4 bes'4-. | % 10
  r4 g'4-. r4 g'4-. | % 11
  r4 aes'4-. r4 aes'4-. | % 12
  r4 aes'4-.\< r4 aes'4-. | % 13
  r4 bes'4-. r4 bes'4-. | % 14
  r4 aes'4-. r4 aes'4-. | % 15
  r4 aes'4-.\! r4 aes'4-. | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 77 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default c''2--\mf aes'2-- | % 25
  g'4 g'4 bes'4. aes'8 | % 26
  des''2.-- bes'4 \breathe | % 27
  aes'8. aes'16 c''4 bes'2-- | % 28
  des''2--\> c''2-- | % 29
  bes'2-- g'2-- \breathe | % 30
  c''2.--^\markup { \italic "rit." } g'4 | % 31
  f'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Allegro moderato" 4 = 116 \mark \default b'4--\mf b'2-- b'4-- | % 1
  b'4-- b'2-- b'4-- | % 2
  dis''4-- dis''2-- dis''4-- | % 3
  cis''4-- cis''2-- cis''4-- | % 4
  dis''4-- dis''2-- \breathe dis''4-- | % 5
  e''4-- e''2-- e''4-- | % 6
  fisis''4-- fisis''2-- fisis''4-- | % 7
  gis''4-- gis''2-- gis''4-- | % 8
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
  \key aes \minor \mark \default g''8-. fes''4-. des''4-. ees''4-. fes''8-. | % 17
  g''4. fes''8-. ees''4-. g''4-. | % 18
  aes''4-. ges''4-. ees''8-. fes''8-. ges''4-. | % 19
  aes''2 ges''8-. fes''8-. aes''4-. | % 20
  bes'4-.\< \tuplet 3/2 { aes'4-. fes'8-. } ges'4-. aes'4-. \breathe | % 21
  bes'4. aes'8-. ges'4-. bes'4-. | % 22
  fes'4-. aes'4-. des''2 | % 23
  ees''1\! | % 24
  \break
  \mark \default ces''1--\f | % 25
  ces''1-- \breathe | % 26
  ees''1-- | % 27
  des''1-- | % 28
  ces''1--\> | % 29
  des''1-- | % 30
  des''1--^\markup { \italic "rit." } \breathe | % 31
  ces''1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key ges \major \tempo "Allegretto" 4. = 38 \mark \default r8 ges''8-.\mf ges''8-. r8 ges''8-. ges''8-. r2. | % 1
  r8 ges''8-. ges''8-. r8 ges''8-. ges''8-. r2. | % 2
  r8 aes''8-. aes''8-. r8 aes''8-. aes''8-. r2. | % 3
  r8 aes''8-. aes''8-. r8 aes''8-. aes''8-. r2. | % 4
  r8 ges''8-. ges''8-. r8 ges''8-. ges''8-. r2. | % 5
  r8 ges''8-. ges''8-. r8 ges''8-. ges''8-. r2. | % 6
  r8 f''8-. f''8-. r8 f''8-. f''8-. r2. | % 7
  r8 ges''8-. ges''8-. r8 ges''8-. ges''8-. r2. | % 8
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
  \key fis \major \tempo "Più mosso" 4. = 41 \mark \default r8 ais'8-.\f ais'8-. r8 ais'8-. ais'8-. r2. | % 17
  r8 ais'8-. ais'8-. r8 ais'8-. ais'8-. r2. | % 18
  r8 b'8-. b'8-. r8 b'8-. b'8-. r2. | % 19
  r8 b'8-. b'8-. r8 b'8-. b'8-. r2. | % 20
  r8 b'8-.\< b'8-. r8 b'8-. b'8-. r2. | % 21
  r8 ais'8-. ais'8-. r8 ais'8-. ais'8-. r2. | % 22
  r8 b'8-. b'8-. r8 b'8-. b'8-. r2. | % 23
  r8 cis''8-.\! cis''8-. r8 cis''8-. cis''8-. r2. | % 24
  \break
  \mark \default ais'4.\mf gis'4 fis'8 ais'4. fis'4. | % 25
  eis'4. gis'4. ais'4. gis'4. \breathe | % 26
  b'4 ais'4 gis'4 b'4. gis'4. | % 27
  fis'4. ais'4. b'4. ais'4. \breathe | % 28
  dis''4.\> dis''4. cis''4. cis''4. | % 29
  b'4. ais'4. ais'4. gis'4. \breathe | % 30
  cis''2.^\markup { \italic "rit." } gis'2. | % 31
  fis'1.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \minor \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes'4-.\mp r4 bes'4-. | % 9
  r4 ces''4-. r4 ces''4-. | % 10
  r4 ces''4-. r4 ces''4-. | % 11
  r4 bes'4-. r4 bes'4-. | % 12
  r4 bes'4-.\< r4 bes'4-. | % 13
  r4 ces''4-. r4 ces''4-. | % 14
  r4 ces''4-. r4 ces''4-. | % 15
  r4 bes'4-.\! r4 bes'4-. | % 16
  \break
  \mark \default bes'1--\mf | % 17
  ces''1-- | % 18
  ces''1-- \breathe | % 19
  bes'1-- | % 20
  bes'1--\< | % 21
  ces''1-- \breathe | % 22
  ces''1-- | % 23
  bes'1--\! | % 24
  \break
  \mark \default bes'8\f ces''4 ees''8 ees''2 \breathe | % 25
  ees''8. des''16 ees''4 des''2 | % 26
  ces''4 des''8 ces''4 des''4. | % 27
  \tuplet 3/2 { d''8 ees''8 ges''8 } aes''4 ges''2 \breathe | % 28
  ges''4\> \tuplet 3/2 { aes''4 aes''8 } ges''4 ees''4 | % 29
  ees''4 ges''4 f''8 aes''8 ges''4 | % 30
  f''4^\markup { \italic "rit." } d''8 f''4 d''4. \breathe | % 31
  ees''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key fis \minor \tempo "Moderato waltz" 4 = 122 \mark \default r4 fis''4-.\mp fis''4-. | % 1
  r4 eis''4-. eis''4-. | % 2
  r4 eis''4-. eis''4-. | % 3
  r4 fis''4-. fis''4-. | % 4
  r4 eis''4-. eis''4-. | % 5
  r4 eis''4-. eis''4-. | % 6
  r4 eis''4-. eis''4-. | % 7
  r4 fis''4-. fis''4-. | % 8
  \break
  \key d \major \mark \default r4 a'4-.\mf a'4-. | % 9
  r4 b'4-. b'4-. | % 10
  r4 b'4-. b'4-. | % 11
  r4 cis''4-. cis''4-. | % 12
  r4 d''4-.\< d''4-. | % 13
  r4 cis''4-. cis''4-. | % 14
  r4 d''4-. d''4-. | % 15
  r4 d''4-.\! d''4-. | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4 = 131 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default fis''4 fis''4 fis''4 | % 25
  fis''2. | % 26
  eis''4 eis''4 eis''4 | % 27
  fis''2. | % 28
  fis''2\> fis''4 | % 29
  e''2 e''4 | % 30
  eis''2^\markup { \italic "rit." } \breathe eis''4 | % 31
  fis''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 88 \mark \default f''2--\mp f''2-- | % 1
  ges''2-- ges''2-- | % 2
  ees''2-- ees''2-- | % 3
  ges''2-- \breathe ges''2-- | % 4
  f''2-- f''2-- | % 5
  ges''2-- ges''2-- | % 6
  ees''2-- ees''2-- \breathe | % 7
  ges''2-- ges''2-- | % 8
  \break
  \mark \default r4 f''4-. r4 f''4-. | % 9
  r4 ges''4-. r4 ges''4-. | % 10
  r4 ees''4-. r4 ees''4-. | % 11
  r4 ges''4-. r4 ges''4-. | % 12
  r4 f''4-.\< r4 f''4-. | % 13
  r4 ges''4-. r4 ges''4-. | % 14
  r4 ees''4-. r4 ees''4-. | % 15
  r4 ges''4-.\! r4 ges''4-. | % 16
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
  \mark \default des''4-.\f c''4-. des''4-. c''8-. des''8-. | % 25
  des''2. c''4-. | % 26
  c''16-. ees''16-. des''16-. bes'16-. c''4-. bes'2 | % 27
  bes'8-. des''4-. ees''8-. c''2 \breathe | % 28
  f''16-.\> ees''16-. f''16-. ees''16-. f''4-. ees''2 | % 29
  des''8.-. f''16-. ges''4-. aes''2 | % 30
  aes''4-.^\markup { \italic "rit." } ges''8.-. ees''16-. c''2 | % 31
  des''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \minor \tempo "Maestoso" 2 = 46 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default ees''4--\mp ees''2-- ees''4-- | % 9
  des''4-- des''2-- des''4-- | % 10
  des''4-- des''2-- des''4-- | % 11
  ees''4-- ees''2-- \breathe ees''4-- | % 12
  ees''4--\< ees''2-- ees''4-- | % 13
  des''4-- des''2-- des''4-- | % 14
  des''4-- des''2-- des''4-- | % 15
  f''4--\! f''2-- \breathe f''4-- | % 16
  \break
  \key ais \minor \tempo "Più mosso" 2 = 49 \mark \default eis''1--\f | % 17
  eis''1-- | % 18
  eis''1-- | % 19
  eis''1-- \breathe | % 20
  eis''1--\< | % 21
  fis''1-- | % 22
  fis''1-- | % 23
  gisis''1--\! \breathe | % 24
  \break
  \mark \default eis'8->\ff fis'8 gis'4 eis'2 | % 25
  dis'4-> eis'8 fis'4 eis'4. | % 26
  gisis'4-> ais'4 bis'4 gisis'4 | % 27
  fis'4-> gis'8 ais'4 gis'4. \breathe | % 28
  fis'4->\> fis'8 eis'4 eis'4. | % 29
  dis''4-> cis''8 cis''4 bis'4. | % 30
  eis'2.->^\markup { \italic "rit." } bis'4 | % 31
  ais'1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \major \tempo "Adagio" 4 = 62 \mark \default b'2--\p b'2-- | % 1
  b'2-- b'2-- | % 2
  cis''2-- \breathe cis''2-- | % 3
  ais'2-- ais'2-- | % 4
  ais'2-- ais'2-- \breathe | % 5
  b'2-- b'2-- | % 6
  ais'2-- ais'2-- | % 7
  b'2-- \breathe b'2-- | % 8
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
  \key ces \major \mark \default des''2.--\f des''4 | % 17
  des''2.-- des''4 | % 18
  des''2.-- \breathe des''4 | % 19
  fes''2.-- fes''4 | % 20
  fes''4\< fes''2.-- | % 21
  des''2-- \breathe des''2-- | % 22
  aes'2-- fes'2-- | % 23
  ges'1--\! \breathe | % 24
  \break
  \mark \default ees''2.\mf ees''4 | % 25
  des''8 des''4 des''4 des''4. | % 26
  des''2 \breathe des''2 | % 27
  ces''8 ces''4 ces''4 ces''4. | % 28
  ces''2\> ces''2 \breathe | % 29
  des''2 des''2 | % 30
  des''2.^\markup { \italic "rit." } des''4 | % 31
  ees''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key e \major \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default e''1~--\mp e''4 | % 9
  dis''1~-- dis''4 | % 10
  e''1~-- e''4 \breathe | % 11
  dis''1~-- dis''4 | % 12
  cis''1~--\< cis''4 | % 13
  e''1~-- e''4 \breathe | % 14
  e''1~-- e''4 | % 15
  dis''1~--\! dis''4 | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default e''1~--\mf e''4 \breathe | % 17
  dis''1~-- dis''4 | % 18
  e''1~-- e''4 | % 19
  dis''1~-- dis''4 \breathe | % 20
  cis''1~--\< cis''4 | % 21
  e''1~-- e''4 | % 22
  e''1~-- e''4 \breathe | % 23
  dis''1~--\! dis''4 | % 24
  \break
  \mark \default b'2\f b'4 gis'2 | % 25
  fis'4. fis'8 a'4 gis'2 \breathe | % 26
  gis'4 a'8 a'8 gis'4 gis'2 | % 27
  gis'2 fis'4 gis'2 | % 28
  a'2\> \breathe gis'4 a'4 gis'4 | % 29
  gis'4. b'8 a'4 cis''4 dis''4 | % 30
  dis''4^\markup { \italic "rit." } e''4 fis''4 gis''8 e''8 e''4 \breathe | % 31
  e''1~\!\mp e''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Moderato" 4 = 82 \mark \default c''2--\mp c''2-- | % 1
  ees''2-- ees''2-- | % 2
  f''2-- f''2-- | % 3
  ees''2-- \breathe ees''2-- | % 4
  ees''2-- ees''2-- | % 5
  ees''2-- ees''2-- | % 6
  des''2-- des''2-- \breathe | % 7
  bes'2-- bes'2-- | % 8
  \break
  \mark \default r4 c''4-. r4 c''4-. | % 9
  r4 ees''4-. r4 ees''4-. | % 10
  r4 f''4-. r4 f''4-. | % 11
  r4 ees''4-. r4 ees''4-. | % 12
  r4 ees''4-.\< r4 ees''4-. | % 13
  r4 ees''4-. r4 ees''4-. | % 14
  r4 des''4-. r4 des''4-. | % 15
  r4 bes'4-.\! r4 bes'4-. | % 16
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
  \mark \default aes'4.\f bes'8-. c''2 | % 25
  bes'8-. aes'16-. aes'16-. bes'8-. aes'16-. g'16-. g'2 | % 26
  aes'16-. c''16-. aes'8-. g'4-. bes'2 | % 27
  bes'4-. \tuplet 3/2 { aes'4-. c''8-. } bes'4-. des''4-. \breathe | % 28
  c''4-.\> c''8-. c''8-. des''4-. f''4-. | % 29
  f''4-. des''4-. c''16-. ees''16-. f''8-. g''4-. | % 30
  g''2.^\markup { \italic "rit." } aes''4-. | % 31
  aes''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \major \tempo "Adagio" 4 = 60 \mark \default ees''2--\pp ees''4-- | % 1
  ees''2-- ees''4-- | % 2
  ees''2-- ees''4-- \breathe | % 3
  ees''2-- ees''4-- | % 4
  d''2-- d''4-- | % 5
  ees''2-- ees''4-- \breathe | % 6
  d''2-- d''4-- | % 7
  ees''2-- ees''4-- | % 8
  \break
  \key bes \major \mark \default r4 bes'4-.\p bes'4-. | % 9
  r4 bes'4-. bes'4-. | % 10
  r4 c''4-. c''4-. | % 11
  r4 a'4-. a'4-. | % 12
  r4 bes'4-.\< bes'4-. | % 13
  r4 bes'4-. bes'4-. | % 14
  r4 bes'4-. bes'4-. | % 15
  r4 bes'4-.\! bes'4-. | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 64 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default ees''2-- ees''4-- | % 25
  ees''2-- ees''4-- | % 26
  d''2-- d''4-- | % 27
  c''2-- \breathe c''4-- | % 28
  c''2--\> c''4-- | % 29
  c''2-- c''4-- | % 30
  d''2--^\markup { \italic "rit." } d''4-- \breathe | % 31
  ees''2--\!\mp ees''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ges \major \tempo "Tempo di valse" 4 = 128 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default r4 ges''4-.\mf ges''4-. | % 9
  r4 aes''4-. aes''4-. | % 10
  r4 f''4-. f''4-. | % 11
  r4 ges''4-. ges''4-. | % 12
  r4 f''4-.\< f''4-. | % 13
  r4 f''4-. f''4-. | % 14
  r4 ges''4-. ges''4-. | % 15
  r4 f''4-.\! f''4-. | % 16
  \break
  \key fis \major \mark \default r4 ais'4-.\f ais'4-. | % 17
  r4 b'4-. b'4-. | % 18
  r4 cis''4-. cis''4-. | % 19
  r4 ais'4-. ais'4-. | % 20
  r4 ais'4-.\< ais'4-. | % 21
  r4 b'4-. b'4-. | % 22
  r4 b'4-. b'4-. | % 23
  r4 cis''4-.\! cis''4-. | % 24
  \break
  \mark \default \tuplet 3/2 { ais'4\mf gis'8 } fis'4 fis'4 | % 25
  eis'8. gis'16 ais'4 gis'4 | % 26
  b'2 cis''4 | % 27
  ais'4 fis'4 fis'8 ais'8 | % 28
  \tuplet 3/2 { dis''4\> dis''8 } cis''4 cis''4 | % 29
  \tuplet 3/2 { b'4 ais'8 } ais'4 gis'4 \breathe | % 30
  cis''2^\markup { \italic "rit." } gis'4 | % 31
  fis'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \minor \tempo "Allegretto" 4 = 90 \mark \default r4 ees''4-.\mf r4 ees''4-. | % 1
  r4 ees''4-. r4 ees''4-. | % 2
  r4 d''4-. r4 d''4-. | % 3
  r4 d''4-. r4 d''4-. | % 4
  r4 ees''4-. r4 ees''4-. | % 5
  r4 ees''4-. r4 ees''4-. | % 6
  r4 d''4-. r4 d''4-. | % 7
  r4 ees''4-. r4 ees''4-. | % 8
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
  \time 4/4 \key dis \minor \tempo "Più mosso" 4 = 97 \mark \default gis''2 ais''2 | % 17
  ais''4 fis''4 dis''2 | % 18
  ais'2. b'4 | % 19
  b'2 gis'4 eis'4 \breathe | % 20
  b'2\< cis''2 | % 21
  cis''4 ais'4 fis'2 | % 22
  b'2 gis'2 | % 23
  ais'1\! \breathe | % 24
  \break
  \mark \default dis''2--\f dis''2-- | % 25
  dis''2-- dis''2-- | % 26
  cisis''2-- cisis''2-- | % 27
  dis''2-- dis''2-- \breathe | % 28
  dis''2--\> dis''2-- | % 29
  cis''2-- cis''2-- | % 30
  cisis''2--^\markup { \italic "rit." } cisis''2-- | % 31
  dis''2--\!\mp dis''2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key e \major \tempo "Andante" 4 = 70 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default gis''2.--\mp | % 9
  fis''2.-- | % 10
  e''2.-- | % 11
  b'2.-- \breathe | % 12
  a'2.--\< | % 13
  gis'2.-- | % 14
  cis''2.-- | % 15
  b'2.--\! \breathe | % 16
  \break
  \mark \default gis''2.--\mf | % 17
  fis''2.-- | % 18
  e''2.-- | % 19
  b'2.-- \breathe | % 20
  a'2.--\< | % 21
  gis'2.-- | % 22
  cis''2.-- | % 23
  b'2.--\! \breathe | % 24
  \break
  \mark \default gis''2.\f | % 25
  fis''4. e''8 dis''4 | % 26
  cis''2 b'8 dis''8 | % 27
  dis''2. \breathe | % 28
  cis''8\> dis''16 cis''16 b'4 dis''4 | % 29
  e''4 dis''8 fis''16 a''16 a''4 | % 30
  fis''4^\markup { \italic "rit." } \tuplet 3/2 { a''8 fis''8 gis''8 } e''4 | % 31
  e''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key bes \major \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \key d \major \mark \default fis'2--\mp a'4 cis''4 b'4 | % 9
  g'4 fis'4 a'4 g'4 fis'4 \breathe | % 10
  e'4 g'4 b'4 a'2-- | % 11
  fis'4. e'8 g'4 fis'4 e'4 \breathe | % 12
  fis'2--\< a'4 cis''4 b'4 | % 13
  a'4 g'4 b'4 a'4 g'4 \breathe | % 14
  b'2.-- g''2-- | % 15
  a'1~--\! a'4 \breathe | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 64 \mark \default a'1~--\f a'4 | % 17
  bes'1~-- bes'4 \breathe | % 18
  d''1~-- d''4 | % 19
  c''1~-- c''4 \breathe | % 20
  bes'1~--\< bes'4 | % 21
  g'1~-- g'4 \breathe | % 22
  g'1~-- g'4 | % 23
  a'1~--\! a'4 \breathe | % 24
  \break
  \mark \default bes'2.--\mf c''2-- | % 25
  d''2-- ees''4 f''4 d''4 \breathe | % 26
  d''2-- ees''2.-- | % 27
  f''2-- g''4 a''4 f''4 \breathe | % 28
  g'2.--\> f'2-- | % 29
  ees''2.-- c''2-- \breathe | % 30
  f'1--^\markup { \italic "rit." } c''4 | % 31
  bes'1~--\!\mp bes'4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \major \tempo "Moderato" 4 = 86 \mark \default fis''2--\mp fis''2-- | % 1
  fis''2-- fis''2-- | % 2
  gis''2-- gis''2-- | % 3
  fis''2-- \breathe fis''2-- | % 4
  fis''2-- fis''2-- | % 5
  fis''2-- fis''2-- | % 6
  gis''2-- gis''2-- \breathe | % 7
  fis''2-- fis''2-- | % 8
  \break
  \mark \default r4 fis''4-. r4 fis''4-. | % 9
  r4 fis''4-. r4 fis''4-. | % 10
  r4 gis''4-. r4 gis''4-. | % 11
  r4 fis''4-. r4 fis''4-. | % 12
  r4 fis''4-.\< r4 fis''4-. | % 13
  r4 fis''4-. r4 fis''4-. | % 14
  r4 gis''4-. r4 gis''4-. | % 15
  r4 fis''4-.\! r4 fis''4-. | % 16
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
  \mark \default dis''2\f cis''2 | % 25
  cis''4-. ais'8-. cis''4-. e''4. | % 26
  e''8.-. fis''16-. e''4-. cis''2 | % 27
  cis''8-. dis''8-. fis''8-. e''8-. dis''2 \breathe | % 28
  fis'4-.\> gis'4-. ais'8.-. ais'16-. gis'4-. | % 29
  gis'2 ais'2 | % 30
  ais'4-.^\markup { \italic "rit." } b'8-. dis''8-. cis''4-. b'4-. | % 31
  b'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Rock" 4 = 118 \mark \default r4 c''4->\mf r4 c''4-> | % 1
  r4 des''4-> r4 des''4-> | % 2
  r4 c''4-> r4 c''4-> | % 3
  r4 des''4-> r4 des''8-> des''8-> | % 4
  r4 c''4-> r4 c''4-> | % 5
  r4 g'4-> r4 g'4-> | % 6
  r4 g'4-> r4 g'4-> | % 7
  r4 aes'4-> r4 aes'8-> aes'8-> | % 8
  \break
  \key des \major \mark \default r4 des''4->\mp r4 des''4-> | % 9
  r4 ees''4-> r4 ees''4-> | % 10
  r4 des''4-> r4 des''4-> | % 11
  r4 bes'4-> r4 bes'8-> bes'8-> | % 12
  r4 aes'4->\< r4 aes'4-> | % 13
  r4 bes'4-> r4 bes'4-> | % 14
  r4 bes'4-> r4 bes'4-> | % 15
  r4 aes'4->\! r4 aes'8-> aes'8-> | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 127 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ees''2.->\ff g''4 | % 25
  bes''1-> | % 26
  des''2.-> f''4 | % 27
  aes''1-> | % 28
  f'8->\> aes'4 bes'4 c''4 ees''8 \breathe | % 29
  des''8-> c''4 c''4 c''4 bes'8 | % 30
  ees''2.->^\markup { \italic "rit." } bes'4 | % 31
  aes'1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key cis \minor \tempo "Andante" 4. = 36 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \mark \default dis''2--\p dis''2-- dis''2-- | % 9
  e''2-- e''2-- \breathe e''2-- | % 10
  dis''2-- dis''2-- dis''2-- | % 11
  dis''2-- \breathe dis''2-- dis''2-- | % 12
  e''2--\< e''2-- e''2-- \breathe | % 13
  fis''2-- fis''2-- fis''2-- | % 14
  gis''2-- gis''2-- \breathe gis''2-- | % 15
  gis''2--\! gis''2-- gis''2-- | % 16
  \break
  \mark \default r4 bis'4-.\mp r4 bis'4-. r4 bis'4-. | % 17
  r4 bis'4-. r4 bis'4-. r4 bis'4-. | % 18
  r4 bis'4-. r4 bis'4-. r4 bis'4-. | % 19
  r4 bis'4-. r4 bis'4-. r4 bis'4-. | % 20
  r4 bis'4-.\< r4 bis'4-. r4 bis'4-. | % 21
  r4 bis'4-. r4 bis'4-. r4 bis'4-. | % 22
  r4 cis''4-. r4 cis''4-. r4 cis''4-. | % 23
  r4 bis'4-.\! r4 bis'4-. r4 bis'4-. | % 24
  \break
  \key ees \minor \mark \default bes'2.--\p ces''4. d''4. | % 25
  ges''4. aes''4. f''2.-- \breathe | % 26
  ces''4. bes'4. aes'2.-- | % 27
  ces''4. ces''4. ces''2.-- \breathe | % 28
  ces''2.--\> bes'4. bes'4. | % 29
  aes'2.-- \breathe des''4. f''4. | % 30
  bes'2.--^\markup { \italic "rit." } f''2.-- \breathe | % 31
  ees''1.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key des \major \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 des''4-.\mp r4 des''4-. | % 9
  r4 des''4-. r4 des''4-. | % 10
  r4 des''4-. r4 des''4-. | % 11
  r4 c''4-. r4 c''4-. | % 12
  r4 des''4-.\< r4 des''4-. | % 13
  r4 bes'4-. r4 bes'4-. | % 14
  r4 bes'4-. r4 bes'4-. | % 15
  r4 c''4-.\! r4 c''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default des''1--\mf | % 17
  des''1-- | % 18
  des''1-- \breathe | % 19
  c''1-- | % 20
  des''1--\< | % 21
  bes'1-- \breathe | % 22
  bes'1-- | % 23
  c''1--\! | % 24
  \break
  \mark \default aes'8\f ges'8 aes'8 c''8 aes'2 \breathe | % 25
  bes'2 bes'8 c''8 aes'4 | % 26
  bes'4 aes'4 c''4. c''8 | % 27
  c''2 \breathe c''4 des''4 | % 28
  des''2\> \tuplet 3/2 { bes'4 c''8 } des''4 | % 29
  des''4 ees''4 ges''8 f''16 f''16 ees''4 \breathe | % 30
  ees''4^\markup { \italic "rit." } c''8 des''8 f''4 des''4 | % 31
  des''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key gis \minor \tempo "Allegro" 4 = 96 \mark \default b''2--\mp b''2-- | % 1
  gis''2-- gis''2-- | % 2
  gis''2-- gis''2-- | % 3
  fisis''2-- fisis''2-- \breathe | % 4
  gis''2-- gis''2-- | % 5
  gis''2-- gis''2-- | % 6
  e''2-- e''2-- | % 7
  dis''2-- dis''2-- | % 8
  \break
  \mark \default r4 b''4-. r4 b''4-. | % 9
  r4 gis''4-. r4 gis''4-. | % 10
  r4 gis''4-. r4 gis''4-. | % 11
  r4 fisis''4-. r4 fisis''4-. | % 12
  r4 gis''4-.\< r4 gis''4-. | % 13
  r4 gis''4-. r4 gis''4-. | % 14
  r4 e''4-. r4 e''4-. | % 15
  r4 dis''4-.\! r4 dis''4-. | % 16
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
  \mark \default gis'4.\f b'8-. gis'2 | % 25
  gis'4. fis'8-. gis'4-. gis'4-. | % 26
  gis'8.-. ais'16-. b'4-. dis''2 | % 27
  dis''8.-. e''16-. e''4-. dis''2 \breathe | % 28
  gis'8-.\> gis'8-. ais'16-. b'16-. dis''16-. e''16-. fis''2 | % 29
  gis''4-. ais''4-. fis''4. fis''8-. | % 30
  fisis''4-.^\markup { \italic "rit." } gis''4-. e''4. gis''8-. | % 31
  gis''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key fis \minor \tempo "Allegretto" 4. = 70 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key a \major \mark \default cis''8\mp a'16 b'16 d''8 cis''4. | % 9
  cis''8 a'16 b'16 d''8 cis''4. | % 10
  e''8 cis''16 d''16 fis''8 e''4. | % 11
  e''4 cis''8 d''8 fis''8 e''8 | % 12
  d''4\< b'8 cis''8 e''8 d''8 | % 13
  cis''8 a'16 b'16 d''8 cis''4. \breathe | % 14
  cis''4. d''4. | % 15
  e''2.\! | % 16
  \break
  \key fis \minor \tempo "Più mosso" 4. = 75 \mark \default r8 gis''8-.\f gis''8-. r8 gis''8-. gis''8-. | % 17
  r8 eis''8-. eis''8-. r8 eis''8-. eis''8-. | % 18
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. | % 19
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. | % 20
  r8 gis''8-.\< gis''8-. r8 gis''8-. gis''8-. | % 21
  r8 gis''8-. gis''8-. r8 gis''8-. gis''8-. | % 22
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. | % 23
  r8 eis''8-.\! eis''8-. r8 eis''8-. eis''8-. \breathe | % 24
  \break
  \mark \default a'4.\mf cis''4 d''8 | % 25
  cis''4. a'4. | % 26
  gis'4. b'4 cis''8 | % 27
  b'4. gis'4. | % 28
  d''4.\> cis''4. | % 29
  b'4. gis'4. \breathe | % 30
  cis''4.^\markup { \italic "rit." } gis'4. | % 31
  fis'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ges \major \tempo "Andante" 4 = 70 \mark \default ges''2--\p ges''2-- | % 1
  f''2-- f''2-- | % 2
  f''2-- f''2-- \breathe | % 3
  ges''2-- ges''2-- | % 4
  ges''2-- ges''2-- | % 5
  aes''2-- aes''2-- \breathe | % 6
  aes''2-- aes''2-- | % 7
  bes''2-- bes''2-- | % 8
  \break
  \mark \default r4 bes'4-.\mp r4 bes'4-. | % 9
  r4 ces''4-. r4 ces''4-. | % 10
  r4 des''4-. r4 des''4-. | % 11
  r4 des''4-. r4 des''4-. | % 12
  r4 ees''4-.\< r4 ees''4-. | % 13
  r4 des''4-. r4 des''4-. | % 14
  r4 ees''4-. r4 ees''4-. | % 15
  r4 f''4-.\! r4 f''4-. | % 16
  \break
  \key fis \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ais'2--\mf b'2-- | % 25
  ais'1-- | % 26
  gis'2-- ais'2-- \breathe | % 27
  gis'1-- | % 28
  dis''4\> cis''4 cis''2-- | % 29
  b'4 ais'4 gis'2-- \breathe | % 30
  cis''2.--^\markup { \italic "rit." } gis'4 | % 31
  fis'1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short. The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \major \tempo "Bossa nova" 4 = 104 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 104 \mark \default r4 b'4-.\mp b'4-. | % 9
  r4 b'4-. b'4-. | % 10
  r4 ais'4-. ais'4-. | % 11
  r4 cis''4-. cis''4-. | % 12
  r4 b'4-.\< b'4-. | % 13
  r4 b'4-. b'4-. | % 14
  r4 b'4-. b'4-. | % 15
  r4 ais'4-.\! ais'4-. | % 16
  \break
  \time 4/4 \key ces \major \tempo "Più mosso" 4 = 112 \mark \default r8 bes'8-.\mf r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 17
  r8 ces''8-. r8 ces''8-. r4 ces''4-. | % 18
  r8 ces''8-. r8 ces''8-. r8 ces''8-. r8 ces''8-. | % 19
  r8 des''8-. r8 des''8-. r4 des''4-. | % 20
  r8 des''8-.\< r8 des''8-. r8 des''8-. r8 des''8-. | % 21
  r8 ces''8-. r8 ces''8-. r4 ces''4-. | % 22
  r8 ces''8-. r8 ces''8-. r8 ces''8-. r8 ces''8-. | % 23
  r8 bes'8-.\! r8 bes'8-. r4 bes'4-. | % 24
  \break
  \mark \default ges'2\f ees'4-. fes'4-. | % 25
  ges'2 ges'2 | % 26
  aes'4. fes'8-. ges'2 | % 27
  aes'2 aes'2 \breathe | % 28
  aes'2\> aes'4-. ges'4-. | % 29
  fes''2 ees''4-. des''4-. | % 30
  ges'2.^\markup { \italic "rit." } des''4-. | % 31
  ces''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key fis \minor \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default cis''1~--\mp cis''4 | % 9
  e''1~-- e''4 | % 10
  fis''1~-- fis''4 \breathe | % 11
  eis''1~-- eis''4 | % 12
  fis''1~--\< fis''4 | % 13
  d''1~-- d''4 \breathe | % 14
  d''1~-- d''4 | % 15
  cis''1~--\! cis''4 | % 16
  \break
  \mark \default cis''1~--\mf cis''4 \breathe | % 17
  e''1~-- e''4 | % 18
  fis''1~-- fis''4 | % 19
  eis''1~-- eis''4 \breathe | % 20
  fis''1~--\< fis''4 | % 21
  d''1~-- d''4 | % 22
  d''1~-- d''4 \breathe | % 23
  cis''1~--\! cis''4 | % 24
  \break
  \mark \default a'4\f cis''8 e''16 cis''16 b'4 b'2 | % 25
  b'2 \breathe cis''4 b'8 cis''8 e''4 | % 26
  d''2 fis''2. | % 27
  eis''2 cis''4 d''2 \breathe | % 28
  cis''2\> d''4 fis''8 e''8 cis''4 | % 29
  d''4 cis''4 d''4 e''8 fis''8 e''4 | % 30
  eis''4.^\markup { \italic "rit." } cis''8 a'4 gis'2 \breathe | % 31
  fis'1~\!\mp fis'4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Lento" 4 = 52 \mark \default gis'2--\pp gis'2-- | % 1
  ais'2-- ais'2-- \breathe | % 2
  ais'2-- ais'2-- | % 3
  bis'2-- bis'2-- \breathe | % 4
  cis''2-- cis''2-- | % 5
  cis''2-- cis''2-- \breathe | % 6
  bis'2-- bis'2-- | % 7
  cis''2-- cis''2-- | % 8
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
  \key des \major \tempo "Più mosso" 4 = 56 \mark \default r4 ges''4-.\mp r4 ges''4-. | % 17
  r4 f''4-. r4 f''4-. | % 18
  r4 ges''4-. r4 ges''4-. | % 19
  r4 f''4-. r4 f''4-. | % 20
  r4 ges''4-.\< r4 ges''4-. | % 21
  r4 f''4-. r4 f''4-. | % 22
  r4 ges''4-. r4 ges''4-. | % 23
  r4 aes''4-.\! r4 aes''4-. | % 24
  \break
  \mark \default f'2.--\p aes'4 | % 25
  ges'2-- \tuplet 3/2 { f'4 ees'8 } f'4 \breathe | % 26
  aes'2.-- c''4 | % 27
  bes'8 aes'8 ges'4 aes'2-- | % 28
  bes'4\> aes'4 aes'2-- \breathe | % 29
  ges'4 c''4 ees''2-- | % 30
  aes'2.--^\markup { \italic "rit." } ees''4 | % 31
  des''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegro" 4 = 84 \mark \default eis'2--\mp eis'2-- | % 1
  fis'2-- fis'2-- | % 2
  gis'2-- gis'2-- | % 3
  gisis'2-- \breathe gisis'2-- | % 4
  ais'2-- ais'2-- | % 5
  ais'2-- ais'2-- | % 6
  gis'2-- gis'2-- \breathe | % 7
  gisis'2-- gisis'2-- | % 8
  \break
  \mark \default r4 eis'4-. r4 eis'4-. | % 9
  r4 fis'4-. r4 fis'4-. | % 10
  r4 gis'4-. r4 gis'4-. | % 11
  r4 gisis'4-. r4 gisis'4-. | % 12
  r4 ais'4-.\< r4 ais'4-. | % 13
  r4 ais'4-. r4 ais'4-. | % 14
  r4 gis'4-. r4 gis'4-. | % 15
  r4 gisis'4-.\! r4 gisis'4-. | % 16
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
  \mark \default cis''4-.\f ais'4-. cis''8-. dis''16-. cis''16-. bis'4-. | % 25
  ais'2 \tuplet 3/2 { bis'4-. cis''8-. } bis'4-. | % 26
  bis'4-. dis''8-. cis''16-. dis''16-. eis''2 | % 27
  eis''2 \breathe eis''4-. fis''4-. | % 28
  eis''16-.\> cis''16-. eis''8-. dis''4-. dis''2 | % 29
  dis''8-. eis''4-. fis''8-. dis''2 | % 30
  eis''2^\markup { \italic "rit." } \tuplet 3/2 { cis''4-. dis''8-. } bis'4-. \breathe | % 31
  ais'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Vivace" 4 = 108 \mark \default gis'4--\mf gis'2-- gis'4-- r4 | % 1
  fisis'4-- fisis'2-- fisis'4-- r4 | % 2
  fisis'4-- fisis'2-- fisis'4-- r4 | % 3
  gis'4-- gis'2-- gis'4-- r4 | % 4
  ais'4-- ais'2-- ais'4-- r4 | % 5
  b'4-- b'2-- b'4-- r4 | % 6
  ais'4-- ais'2-- ais'4-- r4 | % 7
  b'4-- b'2-- b'4-- r4 | % 8
  \break
  \mark \default r4 gis''4-.\mp r4 gis''4-. r4 | % 9
  r4 gis''4-. r4 gis''4-. r4 | % 10
  r4 fisis''4-. r4 fisis''4-. r4 | % 11
  r4 cis''4-. r4 cis''4-. r4 | % 12
  r4 dis''4-.\< r4 dis''4-. r4 | % 13
  r4 dis''4-. r4 dis''4-. r4 | % 14
  r4 b'4-. r4 b'4-. r4 | % 15
  r4 cis''4-.\! r4 cis''4-. r4 | % 16
  \break
  \key aes \minor \tempo "Più mosso" 4 = 116 \mark \default R1*5/4 | % 17
  R1*5/4 | % 18
  R1*5/4 | % 19
  R1*5/4 | % 20
  R1*5/4 | % 21
  R1*5/4 | % 22
  R1*5/4 | % 23
  R1*5/4 | % 24
  \break
  \mark \default aes''1~--\f aes''4 | % 25
  g''1~-- g''4 | % 26
  g''1~-- g''4 | % 27
  aes''1~-- aes''4 \breathe | % 28
  aes''1~--\> aes''4 | % 29
  ges''1~-- ges''4 | % 30
  g''1~--^\markup { \italic "rit." } g''4 | % 31
  aes''1~--\!\mp aes''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "The dotted rhythms bounce: play the short note short and light.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key fis \major \tempo "Jig tempo" 4. = 78 \mark \default r8 fis''8-.\mf fis''8-. r8 fis''8-. fis''8-. | % 1
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. | % 2
  r8 gis''8-. gis''8-. r8 gis''8-. gis''8-. | % 3
  r8 eis''8-. eis''8-. r8 eis''8-. eis''8-. | % 4
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. | % 5
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. | % 6
  r8 eis''8-. eis''8-. r8 eis''8-. eis''8-. | % 7
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. \breathe | % 8
  \break
  \mark \default fis''4.\mp fis''4. | % 9
  fis''2. | % 10
  eis''4. eis''4. | % 11
  eis''2. | % 12
  fis''4.\< fis''4. | % 13
  fis''4. fis''4. \breathe | % 14
  fis''4. fis''4. | % 15
  eis''2.\! | % 16
  \break
  \key ges \major \mark \default R1*6/8 | % 17
  R1*6/8 | % 18
  R1*6/8 | % 19
  R1*6/8 | % 20
  R1*6/8 | % 21
  R1*6/8 | % 22
  R1*6/8 | % 23
  R1*6/8 | % 24
  \break
  \mark \default bes'4\mf ces''8 aes'8 bes'8 ces''8 | % 25
  des''4. bes'4. | % 26
  des''8 ees''16 ces''16 des''8 ees''4. | % 27
  f''4. des''4. | % 28
  ees''4.\> des''4. | % 29
  ces''4. aes'4. \breathe | % 30
  des''4.^\markup { \italic "rit." } aes'4. | % 31
  ges'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \minor \tempo "Andante" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ges'2.--\mp | % 9
  aes'2.-- | % 10
  aes'2.-- | % 11
  bes'2.-- \breathe | % 12
  ces''2.--\< | % 13
  ces''2.-- | % 14
  bes'2.-- | % 15
  bes'2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default ges'2.--\mf | % 17
  aes'2.-- | % 18
  aes'2.-- | % 19
  bes'2.-- \breathe | % 20
  ces''2.--\< | % 21
  ces''2.-- | % 22
  bes'2.-- | % 23
  bes'2.--\! \breathe | % 24
  \break
  \mark \default bes'8\f bes'8 ces''4 bes'4 | % 25
  aes'4 bes'8 aes'16 ces''16 des''4 | % 26
  des''2. | % 27
  des''4 ces''2 \breathe | % 28
  ces''4\> des''8 bes'4 ces''8 | % 29
  \tuplet 3/2 { ces''4 aes'8 } ces''4 des''4 | % 30
  d''8^\markup { \italic "rit." } ces''8 d''4 ees''4 | % 31
  ees''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 100 \mark \default des''2--\mp des''2-- | % 1
  des''2-- des''2-- | % 2
  des''2-- des''2-- | % 3
  c''2-- c''2-- \breathe | % 4
  des''2-- des''2-- | % 5
  des''2-- des''2-- | % 6
  des''2-- des''2-- | % 7
  c''2-- c''2-- | % 8
  \break
  \mark \default r4 des''4-. r4 des''4-. | % 9
  r4 des''4-. r4 des''4-. | % 10
  r4 des''4-. r4 des''4-. | % 11
  r4 c''4-. r4 c''4-. | % 12
  r4 des''4-.\< r4 des''4-. | % 13
  r4 des''4-. r4 des''4-. | % 14
  r4 des''4-. r4 des''4-. | % 15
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
  \mark \default aes'4-.\f f'4-. aes'16-. ges'16-. aes'8-. bes'4-. | % 25
  bes'4-. des''4-. c''4-. bes'8-. c''8-. | % 26
  bes'8-. c''4-. des''4-. bes'4-. aes'8-. | % 27
  aes'4-. ges'8-. ees'16-. f'16-. ees'2 \breathe | % 28
  f''4-.\> aes''8-. ges''4-. aes''8-. aes''4-. | % 29
  bes''4-. ges''4-. ges''16-. aes''16-. f''8-. ges''4-. | % 30
  aes''8.-.^\markup { \italic "rit." } ges''16-. f''4-. des''2 | % 31
  des''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \minor \tempo "Allegretto" 4 = 92 \mark \default r4 ces''4-.\mf r4 ces''4-. | % 1
  r4 bes'4-. r4 bes'4-. | % 2
  r4 g'4-. r4 g'4-. | % 3
  r4 g'4-. r4 g'4-. | % 4
  r4 aes'4-. r4 aes'4-. | % 5
  r4 bes'4-. r4 bes'4-. | % 6
  r4 g'4-. r4 g'4-. | % 7
  r4 aes'4-. r4 aes'4-. | % 8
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
  \key gis \minor \tempo "Più mosso" 4 = 99 \mark \default e''1-- | % 17
  e''1-- | % 18
  e''1-- | % 19
  e''1-- \breathe | % 20
  dis''1--\< | % 21
  cis''1-- | % 22
  cis''1-- | % 23
  ais'1--\! \breathe | % 24
  \break
  \mark \default b'4.\f ais'8 gis'2 | % 25
  fisis'2 ais'4 ais'4 | % 26
  dis''4 cis''4 b'2 | % 27
  ais'4 cis''4 cis''2 \breathe | % 28
  e''4\> dis''4 dis''2 | % 29
  cis''4 b'4 ais'2 | % 30
  dis''2.^\markup { \italic "rit." } ais'4 | % 31
  gis'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key dis \minor \tempo "Adagio" 4 = 52 \mark \default ais'2--\pp ais'4-- | % 1
  b'2-- b'4-- | % 2
  b'2-- \breathe b'4-- | % 3
  cisis''2-- cisis''4-- | % 4
  dis''2-- dis''4-- | % 5
  dis''2-- \breathe dis''4-- | % 6
  cisis''2-- cisis''4-- | % 7
  dis''2-- dis''4-- | % 8
  \break
  \mark \default r4 cisis''4-.\p cisis''4-. | % 9
  r4 dis''4-. dis''4-. | % 10
  r4 cisis''4-. cisis''4-. | % 11
  r4 dis''4-. dis''4-. | % 12
  r4 cisis''4-.\< cisis''4-. | % 13
  r4 dis''4-. dis''4-. | % 14
  r4 dis''4-. dis''4-. | % 15
  r4 cisis''4-.\! cisis''4-. | % 16
  \break
  \key ees \minor \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default bes'2-- bes'4-- | % 25
  ces''2-- ces''4-- | % 26
  ces''2-- \breathe ces''4-- | % 27
  d''2-- d''4-- | % 28
  ees''2--\> ees''4-- | % 29
  des''2-- \breathe des''4-- | % 30
  d''2--^\markup { \italic "rit." } d''4-- | % 31
  ees''2--\!\mp ees''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Tempo di marcia" 4 = 106 \mark \default r4 ais'4-.\mf r4 ais'4-. | % 1
  r4 bis'4-. r4 bis'4-. | % 2
  r4 ais'4-. r4 ais'4-. | % 3
  r4 ais'4-. r4 ais'4-. | % 4
  r4 gisis'4-. r4 gisis'4-. | % 5
  r4 ais'4-. r4 ais'4-. | % 6
  r4 gisis'4-. r4 gisis'4-. | % 7
  r4 ais'4-. r4 ais'4-. | % 8
  \break
  \time 3/4 \key ees \minor \tempo "Tempo" 4 = 106 \mark \default r4 ges''4-.\f ges''4-. | % 9
  r4 f''4-. f''4-. | % 10
  r4 d''4-. d''4-. | % 11
  r4 ees''4-. ees''4-. | % 12
  r4 ees''4-.\< ees''4-. | % 13
  r4 ees''4-. ees''4-. | % 14
  r4 ees''4-. ees''4-. | % 15
  r4 ees''4-.\! ees''4-. | % 16
  \break
  \time 4/4 \key bes \minor \tempo "Più mosso" 4 = 114 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default des''4-.\ff c''4-. bes'4-. aes'4-. | % 25
  des''1 | % 26
  c''4-. bes'4-. a'4-. ges'4-. | % 27
  c''1 | % 28
  ges'4-.\> ges'4-. f'2 \breathe | % 29
  ees''4-. des''4-. c''2 | % 30
  f'2.^\markup { \italic "rit." } c''4-. | % 31
  bes'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 cis''4-.\mp r4 cis''4-. | % 9
  r4 bis'4-. r4 bis'4-. | % 10
  r4 cis''4-. r4 cis''4-. | % 11
  r4 gis'4-. r4 gis'4-. | % 12
  r4 ais'4-.\< r4 ais'4-. | % 13
  r4 gis'4-. r4 gis'4-. | % 14
  r4 ais'4-. r4 ais'4-. | % 15
  r4 gis'4-.\! r4 gis'4-. | % 16
  \break
  \mark \default cis''1--\mf | % 17
  bis'1-- | % 18
  cis''1-- | % 19
  gis'1-- \breathe | % 20
  ais'1--\< | % 21
  gis'1-- | % 22
  ais'1-- | % 23
  gis'1--\! \breathe | % 24
  \break
  \mark \default gis'4\f ais'4 fis'16 fis'16 ais'8 bis'4 | % 25
  bis'4 \tuplet 3/2 { bis'4 ais'8 } bis'4 bis'4 | % 26
  ais'2 gis'8 ais'8 gis'4 | % 27
  gis'4 \tuplet 3/2 { bis'4 bis'8 } gis'4 ais'4 \breathe | % 28
  ais'2\> cis''8 bis'8 ais'4 | % 29
  gis'2. ais'4 | % 30
  gis'4^\markup { \italic "rit." } bis'4 cis''4 bis'4 | % 31
  cis''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key ges \major \tempo "Allegro" 4. = 72 \mark \default r8 bes'8-.\mf bes'8-. r8 bes'8-. bes'8-. | % 1
  r8 des''8-. des''8-. r8 des''8-. des''8-. | % 2
  r8 ces''8-. ces''8-. r8 ces''8-. ces''8-. | % 3
  r8 ces''8-. ces''8-. r8 ces''8-. ces''8-. | % 4
  r8 ces''8-. ces''8-. r8 ces''8-. ces''8-. | % 5
  r8 des''8-. des''8-. r8 des''8-. des''8-. | % 6
  r8 des''8-. des''8-. r8 des''8-. des''8-. | % 7
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. | % 8
  \break
  \key bes \major \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  R1*6/8 | % 16
  \break
  \key fis \major \tempo "Più mosso" 4. = 77 \mark \default eis''8\f cis''8 b'8 cis''4. | % 17
  dis''8 fis''8 eis''8 dis''4. | % 18
  fis''8 dis''8 cis''8 dis''4. | % 19
  eis''8 gis''8 fis''8 eis''4. | % 20
  gis''8\< eis''8 dis''8 eis''4. | % 21
  fis''8 ais''8 gis''8 fis''4. | % 22
  dis''4. b'4. \breathe | % 23
  cis''2.\! | % 24
  \break
  \mark \default r8 eis''8-.\mf eis''8-. r8 eis''8-. eis''8-. | % 25
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. | % 26
  r8 dis''8-. dis''8-. r8 dis''8-. dis''8-. | % 27
  r8 eis''8-. eis''8-. r8 eis''8-. eis''8-. | % 28
  r8 fis''8-.\> fis''8-. r8 fis''8-. fis''8-. | % 29
  r8 gis''8-. gis''8-. r8 gis''8-. gis''8-. | % 30
  r8 eis''8-.^\markup { \italic "rit." } eis''8-. r8 eis''8-. eis''8-. | % 31
  r8 fis''8-.\!\mp fis''8-. r8 fis''8-. fis''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \minor \tempo "Allegretto" 4 = 96 \mark \default ees''2--\mp ees''2-- | % 1
  fes''2-- fes''2-- | % 2
  fes''2-- fes''2-- | % 3
  ees''2-- ees''2-- | % 4
  ees''2-- \breathe ees''2-- | % 5
  fes''2-- fes''2-- | % 6
  fes''2-- fes''2-- | % 7
  ees''2-- ees''2-- | % 8
  \break
  \mark \default r4 ees''4-. r4 ees''4-. | % 9
  r4 fes''4-. r4 fes''4-. | % 10
  r4 fes''4-. r4 fes''4-. | % 11
  r4 ees''4-. r4 ees''4-. | % 12
  r4 ees''4-.\< r4 ees''4-. | % 13
  r4 fes''4-. r4 fes''4-. | % 14
  r4 fes''4-. r4 fes''4-. | % 15
  r4 ees''4-.\! r4 ees''4-. | % 16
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
  \mark \default ees'4-.\f fes'4-. aes'4. ces''8-. | % 25
  ces''2 ces''2 | % 26
  des''4. bes'8-. ces''4-. des''4-. | % 27
  ees''8-. fes''4-. ees''8-. fes''2 | % 28
  ces''8-.\> bes'4-. ces''4-. ees''4-. des''8-. \breathe | % 29
  des''4-. ces''8.-. ees''16-. des''2 | % 30
  ees''8-.^\markup { \italic "rit." } g''8-. bes''8-. ces'''8-. aes''2 | % 31
  aes''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key des \major \tempo "Waltz" 4 = 132 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key ges \major \mark \default bes'8\mf ges'8 f'4 aes'4 | % 9
  ges'2. | % 10
  aes''8 f''4 ees''4 ges''8 | % 11
  f''2. | % 12
  bes'8\< des''8 ees''4 ces''4 | % 13
  ces''8 ees''8 f''4 des''4 | % 14
  \tuplet 3/2 { bes'4 bes'8 } ces''4 ces''4 | % 15
  des''2.\! | % 16
  \break
  \key cis \major \tempo "Più mosso" 4 = 142 \mark \default r4 cis''4-.\f cis''4-. | % 17
  r4 dis''4-. dis''4-. | % 18
  r4 cis''4-. cis''4-. | % 19
  r4 ais'4-. ais'4-. | % 20
  r4 gis'4-.\< gis'4-. | % 21
  r4 ais'4-. ais'4-. | % 22
  r4 ais'4-. ais'4-. | % 23
  r4 bis'4-.\! bis'4-. | % 24
  \break
  \mark \default \tuplet 3/2 { eis'4\mf gis'8 } ais'4 fis'4 | % 25
  dis'4 fis'8 gis'8 eis'4 | % 26
  \tuplet 3/2 { eis'4 gis'8 } ais'4 fis'4 | % 27
  \tuplet 3/2 { fis'4 ais'8 } bis'4 gis'4 | % 28
  \tuplet 3/2 { ais'4\> ais'8 } gis'4 gis'4 | % 29
  \tuplet 3/2 { fis'4 ais'8 } bis'4 dis''4 | % 30
  gis'2^\markup { \italic "rit." } dis''4 | % 31
  cis''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key fis \major \tempo "Andante" 4 = 90 \mark \default r4 fis''4-.\mf | % 1
  r4 eis''4-. | % 2
  r4 fis''4-. | % 3
  r4 ais''4-. | % 4
  r4 gis''4-. | % 5
  r4 fis''4-. | % 6
  r4 gis''4-. | % 7
  r4 fis''4-. | % 8
  \break
  \mark \default cis''2\mp | % 9
  b'2 | % 10
  b'2 | % 11
  ais'2 | % 12
  ais'2\< | % 13
  cis''2 | % 14
  cis''2 | % 15
  cis''2\! | % 16
  \break
  \key ges \major \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default bes'2--\f | % 25
  ces''2-- | % 26
  des''2-- | % 27
  des''2-- | % 28
  ees''2--\> | % 29
  ees''2-- | % 30
  f''2--^\markup { \italic "rit." } | % 31
  ges''2--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key gis \minor \tempo "Moderato" 4 = 74 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default gis'1~--\mp gis'4 | % 9
  gis'1~-- gis'4 | % 10
  gis'1~-- gis'4 \breathe | % 11
  ais'1~-- ais'4 | % 12
  gis'1~--\< gis'4 | % 13
  gis'1~-- gis'4 \breathe | % 14
  gis'1~-- gis'4 | % 15
  fisis'1~--\! fisis'4 | % 16
  \break
  \tempo "Più mosso" 4 = 79 \mark \default gis'1~--\mf gis'4 \breathe | % 17
  gis'1~-- gis'4 | % 18
  gis'1~-- gis'4 | % 19
  ais'1~-- ais'4 \breathe | % 20
  gis'1~--\< gis'4 | % 21
  gis'1~-- gis'4 | % 22
  gis'1~-- gis'4 \breathe | % 23
  fisis'1~--\! fisis'4 | % 24
  \break
  \mark \default gis''2.\f e''2 | % 25
  e''4 dis''4 e''4 e''4 fis''4 \breathe | % 26
  e''8 fis''4 dis''8 cis''4 dis''2 | % 27
  dis''4 fisis''8 gis''4 ais''8 ais''2 | % 28
  gis''2.\> b''2 \breathe | % 29
  b''4 ais''8 b''4 gis''8 fis''2 | % 30
  fisis''2^\markup { \italic "rit." } e''2. | % 31
  gis''1~\!\mp gis''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \minor \tempo "Moderato" 4 = 98 \mark \default bes'2--\mp bes'2-- | % 1
  c''2-- c''2-- | % 2
  bes'2-- bes'2-- | % 3
  f'2-- f'2-- | % 4
  f'2-- \breathe f'2-- | % 5
  aes'2-- aes'2-- | % 6
  bes'2-- bes'2-- | % 7
  a'2-- a'2-- | % 8
  \break
  \mark \default r4 bes'4-. r4 bes'4-. | % 9
  r4 c''4-. r4 c''4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 f'4-. r4 f'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 aes'4-. r4 aes'4-. | % 14
  r4 bes'4-. r4 bes'4-. | % 15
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
  \mark \default f'4-.\f \tuplet 3/2 { ees'4-. f'8-. } ees'4-. f'4-. | % 25
  aes'4-. c''8.-. ees''16-. f''2 | % 26
  ges''4-. f''2. | % 27
  f''2 \tuplet 3/2 { des''4-. bes'8-. } c''4-. | % 28
  bes'4-.\> c''4-. bes'16-. c''16-. ees''8-. des''4-. \breathe | % 29
  ees''4. c''8-. c''4-. ees''4-. | % 30
  f''2^\markup { \italic "rit." } bes''2 | % 31
  bes''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ces \major \tempo "Bossa nova" 4 = 114 \mark \default r8 ees''8-.\mf r8 ees''8-. r8 ees''8-. r8 ees''8-. | % 1
  r8 fes''8-. r8 fes''8-. r4 fes''4-. | % 2
  r8 fes''8-. r8 fes''8-. r8 fes''8-. r8 fes''8-. | % 3
  r8 ges''8-. r8 ges''8-. r4 ges''4-. | % 4
  r8 fes''8-. r8 fes''8-. r8 fes''8-. r8 fes''8-. | % 5
  r8 ees''8-. r8 ees''8-. r4 ees''4-. | % 6
  r8 fes''8-. r8 fes''8-. r8 fes''8-. r8 fes''8-. | % 7
  r8 ees''8-. r8 ees''8-. r4 ees''4-. | % 8
  \break
  \key ges \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key b \major \tempo "Più mosso" 4 = 123 \mark \default b'4-. cis''4-. b'8.-. cis''16-. dis''4-. | % 17
  fis''4-. gis''4-. \tuplet 3/2 { ais''8-. fis''8-. dis''8-. } b'4-. | % 18
  ais'8-. b'8-. ais'8-. b'8-. cis''2 | % 19
  e''4-. fis''4-. gis''4-. \tuplet 3/2 { e''8-. cis''8-. ais'8-. } | % 20
  b'2\< b'8.-. cis''16-. dis''4-. | % 21
  fis''4-. gis''4-. \tuplet 3/2 { ais''8-. fis''8-. dis''8-. } b'4-. \breathe | % 22
  gis'4-. ais'4-. b'8.-. dis''16-. e''4-. | % 23
  fis'1\! | % 24
  \break
  \mark \default r8 dis''8-.\f r8 dis''8-. r8 dis''8-. r8 dis''8-. | % 25
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 26
  r8 ais'8-. r8 ais'8-. r8 ais'8-. r8 ais'8-. | % 27
  r8 b'8-. r8 b'8-. r4 b'4-. | % 28
  r8 b'8-.\> r8 b'8-. r8 b'8-. r8 b'8-. | % 29
  r8 cis''8-. r8 cis''8-. r4 cis''4-. | % 30
  r8 ais'8-.^\markup { \italic "rit." } r8 ais'8-. r8 ais'8-. r8 ais'8-. | % 31
  r8 b'8-.\!\mp r8 b'8-. r4 b'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key ees \minor \tempo "Allegretto" 4. = 72 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \mark \default ges'4\mp ges'8 bes'4. | % 9
  bes'4 aes'8 ges'4. | % 10
  aes'4 aes'8 ces''4. | % 11
  ces''4 bes'8 aes'4. | % 12
  bes'4.\< bes'4 d''8 | % 13
  d''4 ces''8 bes'4. | % 14
  ges'4 ges'8 aes'4. \breathe | % 15
  bes'2.\! | % 16
  \break
  \key dis \minor \mark \default r8 dis''8-.\f dis''8-. r8 dis''8-. dis''8-. | % 17
  r8 dis''8-. dis''8-. r8 dis''8-. dis''8-. | % 18
  r8 dis''8-. dis''8-. r8 dis''8-. dis''8-. | % 19
  r8 dis''8-. dis''8-. r8 dis''8-. dis''8-. | % 20
  r8 dis''8-.\< dis''8-. r8 dis''8-. dis''8-. | % 21
  r8 dis''8-. dis''8-. r8 dis''8-. dis''8-. | % 22
  r8 dis''8-. dis''8-. r8 dis''8-. dis''8-. | % 23
  r8 cisis''8-.\! cisis''8-. r8 cisis''8-. cisis''8-. \breathe | % 24
  \break
  \mark \default fis'8\mf gis'8 ais'8 ais'4. | % 25
  gis'4 dis'8 eis'8 dis'8 fis'8 | % 26
  gis'4 gis'8 b'4. | % 27
  b'4 ais'8 gis'4. | % 28
  b'4\> ais'8 ais'4. | % 29
  gis'4 cis''8 eis''4. | % 30
  ais'4.^\markup { \italic "rit." } eis''4. \breathe | % 31
  dis''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The key changes in the second phrase and the last section moves up a step: read each key signature." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Medium swing" 4 = 104 \mark \default r4 aes''4-.\mf r4 aes''4-. | % 1
  aes''4.-- aes''8-. r2 | % 2
  r4 g''4-. r4 g''4-. | % 3
  aes''4.-- aes''8-. r2 | % 4
  r4 aes''4-. r4 aes''4-. | % 5
  g''4.-- g''8-. r2 | % 6
  r4 g''4-. r4 g''4-. | % 7
  aes''4.-- aes''8-. r2 | % 8
  \break
  \time 3/4 \key f \minor \tempo "Tempo" 4 = 104 \mark \default r4 e''4-.\mp e''4-. | % 9
  r4 e''4-. e''4-. | % 10
  r4 g''4-. g''4-. | % 11
  r4 f''4-. f''4-. | % 12
  r4 e''4-.\< e''4-. | % 13
  r4 e''4-. e''4-. | % 14
  r4 f''4-. f''4-. | % 15
  r4 f''4-.\! f''4-. | % 16
  \break
  \time 4/4 \key aes \major \tempo "Più mosso" 4 = 112 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key bes \major \mark \default r4 bes'4-.\mf r4 bes'4-. | % 25
  bes'4.-- bes'8-. r2 | % 26
  r4 a'4-. r4 a'4-. | % 27
  bes'4.-- bes'8-. r2 | % 28
  r4 bes'4-.\> r4 bes'4-. | % 29
  c''4.-- c''8-. r2 | % 30
  r4 a'4-.^\markup { \italic "rit." } r4 a'4-. | % 31
  bes'4.--\!\mp bes'8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key fis \major \tempo "Andante" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default cis''2.--\mp | % 9
  dis''2.-- | % 10
  dis''2.-- | % 11
  cis''2.-- \breathe | % 12
  cis''2.--\< | % 13
  dis''2.-- | % 14
  dis''2.-- | % 15
  eis''2.--\! \breathe | % 16
  \break
  \mark \default cis''2.--\mf | % 17
  dis''2.-- | % 18
  dis''2.-- | % 19
  cis''2.-- \breathe | % 20
  cis''2.--\< | % 21
  dis''2.-- | % 22
  dis''2.-- | % 23
  eis''2.--\! \breathe | % 24
  \break
  \mark \default cis''4\f \tuplet 3/2 { dis''8 dis''8 cis''8 } dis''4 | % 25
  dis''8. cis''16 cis''4 cis''4 | % 26
  dis''4 cis''8 dis''16 eis''16 dis''4 | % 27
  cis''16 dis''16 dis''16 cis''16 cis''4 cis''4 \breathe | % 28
  cis''4\> dis''8 cis''16 dis''16 cis''4 | % 29
  dis''4. cis''8 cis''4 | % 30
  cis''8^\markup { \italic "rit." } dis''8 eis''4 fis''4 | % 31
  fis''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key dis \minor \tempo "Moderato" 4 = 94 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \key b \major \mark \default ais'4--\mp ais'2-- ais'4-- r4 | % 9
  dis''4-- dis''2-- dis''4-- r4 | % 10
  cis''4-- cis''2-- cis''4-- r4 | % 11
  cis''4-- cis''2-- cis''4-- r4 | % 12
  b'4--\< b'2-- b'4-- r4 | % 13
  b'4-- b'2-- b'4-- r4 | % 14
  b'4-- b'2-- b'4-- r4 | % 15
  b'4--\! b'2-- b'4-- r4 | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4 = 101 \mark \default ees''1~--\mf ees''4 | % 17
  d''1~-- d''4 | % 18
  ees''1~-- ees''4 | % 19
  f''1~-- f''4 \breathe | % 20
  ees''1~--\< ees''4 | % 21
  ees''1~-- ees''4 | % 22
  ees''1~-- ees''4 | % 23
  d''1~--\! d''4 \breathe | % 24
  \break
  \mark \default bes'2\f ces''4 bes'2 | % 25
  ees''2 ees''4 des''4 ees''4 | % 26
  ces''2 des''4 ces''2 | % 27
  d''2 d''4 ces''4 d''4 \breathe | % 28
  ces''2\> ces''4 bes'4 bes'4 | % 29
  aes'2 ces''4 des''4 f''4 | % 30
  bes'1^\markup { \italic "rit." } f''4 | % 31
  ees''1~\!\mp ees''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Moderato" 4 = 90 \mark \default b'2--\mp b'2-- | % 1
  cis''2-- cis''2-- | % 2
  cis''2-- cis''2-- | % 3
  dis''2-- dis''2-- \breathe | % 4
  e''2-- e''2-- | % 5
  e''2-- e''2-- | % 6
  e''2-- e''2-- | % 7
  dis''2-- dis''2-- | % 8
  \break
  \mark \default r4 b'4-. r4 b'4-. | % 9
  r4 cis''4-. r4 cis''4-. | % 10
  r4 cis''4-. r4 cis''4-. | % 11
  r4 dis''4-. r4 dis''4-. | % 12
  r4 e''4-.\< r4 e''4-. | % 13
  r4 e''4-. r4 e''4-. | % 14
  r4 e''4-. r4 e''4-. | % 15
  r4 dis''4-.\! r4 dis''4-. | % 16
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
  \mark \default b'8-.\f cis''8-. dis''4-. e''2 | % 25
  e''2. fis''4-. | % 26
  e''2 dis''4. cis''8-. | % 27
  b'2 a'4. cis''8-. \breathe | % 28
  e''8-.\> dis''8-. dis''4-. e''2 | % 29
  e''2. dis''4-. | % 30
  dis''8.-.^\markup { \italic "rit." } fis''16-. e''4-. fis''2 | % 31
  e''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ges \major \tempo "Adagio" 4 = 58 \mark \default bes'2--\p bes'2-- | % 1
  ces''2-- ces''2-- | % 2
  bes'2-- bes'2-- \breathe | % 3
  ces''2-- ces''2-- | % 4
  bes'2-- bes'2-- | % 5
  aes'2-- aes'2-- \breathe | % 6
  f'2-- f'2-- | % 7
  ges'2-- ges'2-- | % 8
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
  \key fis \major \tempo "Più mosso" 4 = 62 \mark \default cis''1--\f | % 17
  b'1-- | % 18
  ais'1-- \breathe | % 19
  b'1-- | % 20
  ais'1--\< | % 21
  ais'1-- \breathe | % 22
  b'1-- | % 23
  cis''1--\! | % 24
  \break
  \mark \default cis''2.--\mf \breathe dis''4 | % 25
  eis''4 cis''2.-- | % 26
  dis''2-- eis''2-- | % 27
  fis''4 dis''2.-- \breathe | % 28
  dis''2.--\> cis''4 | % 29
  b'2.-- gis'4 | % 30
  cis''2.--^\markup { \italic "rit." } \breathe gis'4 | % 31
  fis'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Rhumba" 4 = 104 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default dis''2.\mp cis''4-. | % 9
  b'4-. b'8-. cis''4-. e''4. | % 10
  e''2. dis''4-. | % 11
  ais'4-. ais'8-. b'4-. dis''4. | % 12
  dis''2.\< \breathe cis''4-. | % 13
  b'4-. b'8-. cis''4-. e''4. | % 14
  e''4-. dis''8-. dis''4-. cis''4. | % 15
  ais'1\! | % 16
  \break
  \key aes \minor \mark \default r8 aes'8-.\mf r8 aes'8-. r8 aes'8-. r8 aes'8-. | % 17
  r8 aes'8-. r8 aes'8-. r4 aes'4-. | % 18
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 19
  r8 g'8-. r8 g'8-. r4 g'4-. | % 20
  r8 aes'8-.\< r8 aes'8-. r8 aes'8-. r8 aes'8-. | % 21
  r8 aes'8-. r8 aes'8-. r4 aes'4-. | % 22
  r8 aes'8-. r8 aes'8-. r8 aes'8-. r8 aes'8-. | % 23
  r8 g'8-.\! r8 g'8-. r4 g'4-. | % 24
  \break
  \mark \default ces''4-.\f ces''8-. des''4-. fes''4. | % 25
  des''4. ces''8-. bes'2 | % 26
  bes'8-. bes'4-. ces''8-. ees''2 | % 27
  ces''4. bes'8-. aes'2 | % 28
  fes''4-.\> fes''8-. ees''4-. ees''4. \breathe | % 29
  des''4-. ces''8-. ces''4-. bes'4. | % 30
  ees''2.^\markup { \italic "rit." } bes'4-. | % 31
  aes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \minor \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 ees''4-. | % 9
  r4 fes''4-. r4 fes''4-. | % 10
  r4 ges''4-. r4 ges''4-. | % 11
  r4 ges''4-. r4 ges''4-. | % 12
  r4 fes''4-.\< r4 fes''4-. | % 13
  r4 fes''4-. r4 fes''4-. | % 14
  r4 ees''4-. r4 ees''4-. | % 15
  r4 ees''4-.\! r4 ees''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default ees''1--\mf | % 17
  fes''1-- | % 18
  ges''1-- \breathe | % 19
  ges''1-- | % 20
  fes''1--\< | % 21
  fes''1-- \breathe | % 22
  ees''1-- | % 23
  ees''1--\! | % 24
  \break
  \mark \default ees''4\f des''4 des''4 des''8 des''8 \breathe | % 25
  des''4 ees''4 fes''16 ges''16 fes''8 ees''4 | % 26
  des''4 des''4 des''4 \tuplet 3/2 { ees''8 fes''8 des''8 } | % 27
  ees''4 fes''4 des''4. des''8 \breathe | % 28
  fes''4\> ees''8 des''8 des''4 des''4 | % 29
  des''2 ees''4. ges''8 | % 30
  g''2^\markup { \italic "rit." } aes''4. bes''8 \breathe | % 31
  aes''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \major \tempo "Allegro" 4 = 98 \mark \default dis''2--\mp dis''2-- | % 1
  e''2-- e''2-- | % 2
  fis''2-- fis''2-- | % 3
  gis''2-- gis''2-- | % 4
  fis''2-- \breathe fis''2-- | % 5
  gis''2-- gis''2-- | % 6
  fis''2-- fis''2-- | % 7
  gis''2-- gis''2-- | % 8
  \break
  \mark \default r4 dis''4-. r4 dis''4-. | % 9
  r4 e''4-. r4 e''4-. | % 10
  r4 fis''4-. r4 fis''4-. | % 11
  r4 gis''4-. r4 gis''4-. | % 12
  r4 fis''4-.\< r4 fis''4-. | % 13
  r4 gis''4-. r4 gis''4-. | % 14
  r4 fis''4-. r4 fis''4-. | % 15
  r4 gis''4-.\! r4 gis''4-. | % 16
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
  \mark \default b'8-.\f dis''8-. b'8-. ais'8-. gis'2 | % 25
  gis'2. fis'4-. | % 26
  fis'4-. gis'8.-. gis'16-. b'2 | % 27
  b'4-. ais'4-. \tuplet 3/2 { cis''8-. dis''8-. e''8-. } e''4-. | % 28
  b'4-.\> ais'4-. gis'8-. fis'16-. fis'16-. e'4-. \breathe | % 29
  e'2 dis'8-. dis'8-. dis'4-. | % 30
  fis'2^\markup { \italic "rit." } \tuplet 3/2 { ais'4-. cis''8-. } b'4-. | % 31
  b'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key des \major \tempo "Tempo di marcia" 4 = 110 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default r4 aes''4-.\f r4 aes''4-. | % 9
  r4 g''4-. r4 g''4-. | % 10
  r4 aes''4-. r4 aes''4-. | % 11
  r4 aes''4-. r4 aes''4-. | % 12
  r4 aes''4-.\< r4 aes''4-. | % 13
  r4 aes''4-. r4 aes''4-. | % 14
  r4 aes''4-. r4 aes''4-. | % 15
  r4 aes''4-.\! r4 aes''4-. | % 16
  \break
  \key cis \major \tempo "Più mosso" 4 = 118 \mark \default r4 cis''4-. r4 cis''4-. | % 17
  r4 cis''4-. r4 cis''4-. | % 18
  r4 eis''4-. r4 eis''4-. | % 19
  r4 cis''4-. r4 cis''4-. | % 20
  r4 cis''4-.\< r4 cis''4-. | % 21
  r4 bis'4-. r4 bis'4-. | % 22
  r4 cis''4-. r4 cis''4-. | % 23
  r4 bis'4-.\! r4 bis'4-. | % 24
  \break
  \mark \default eis'2\ff gis'4-. fis'4-. | % 25
  gis'2 gis'2 | % 26
  fis'4. ais'8-. gis'2 | % 27
  ais'2 ais'2 | % 28
  ais'2\> \tuplet 3/2 { ais'4-. gis'8-. } gis'4-. \breathe | % 29
  fis'2 \tuplet 3/2 { ais'4-. bis'8-. } dis''4-. | % 30
  gis'2.^\markup { \italic "rit." } dis''4-. | % 31
  cis''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ges \major \tempo "Allegretto" 4 = 98 \mark \default r4 ges''4-.\mf r4 ges''4-. | % 1
  r4 ges''4-. r4 ges''4-. | % 2
  r4 ges''4-. r4 ges''4-. | % 3
  r4 aes''4-. r4 aes''4-. | % 4
  r4 f''4-. r4 f''4-. | % 5
  r4 ges''4-. r4 ges''4-. | % 6
  r4 f''4-. r4 f''4-. | % 7
  r4 ges''4-. r4 ges''4-. | % 8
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
  \key fis \major \mark \default fis''1-- | % 17
  fis''1-- | % 18
  cis''1-- | % 19
  fis''1-- | % 20
  eis''1--\< \breathe | % 21
  eis''1-- | % 22
  fis''1-- | % 23
  eis''1--\! | % 24
  \break
  \mark \default cis''4\f cis''4 eis''2 | % 25
  cis''16 eis''16 dis''8 b'4 ais'2 \breathe | % 26
  dis''2 dis''4 fis''4 | % 27
  dis''16 fis''16 eis''8 cis''4 b'2 | % 28
  dis''4\> cis''4 cis''2 | % 29
  b'4 ais'4 gis'2 | % 30
  cis''2.^\markup { \italic "rit." } \breathe gis'4 | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Allegro maestoso" 2 = 52 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \key bes \minor \tempo "Tempo" 4 = 52 \mark \default des''2->\mp f''4 | % 9
  des''4-> f''4 ees''16 ees''16 f''8 | % 10
  ees''4-> ges''2 | % 11
  ees''4-> ges''4 f''16 f''16 ges''8 \breathe | % 12
  des''2->\< f''4 | % 13
  ees''4-> ges''4 f''16 f''16 ges''8 | % 14
  ges''4-> f''4 ees''4 | % 15
  f''2.->\! \breathe | % 16
  \break
  \time 4/4 \key des \major \tempo "Più mosso" 2 = 56 \mark \default aes'1--\f | % 17
  ges'1-- | % 18
  bes'1-- | % 19
  bes'1-- | % 20
  c''1--\< \breathe | % 21
  c''1-- | % 22
  ees''1-- | % 23
  c''1--\! | % 24
  \break
  \mark \default f''8->\ff ges''16 f''16 f''8 ges''16 f''16 aes''2 | % 25
  bes''4-> aes''4 ges''4. aes''8 \breathe | % 26
  ees''8-> f''8 ees''16 ees''16 f''16 ees''16 ges''2 | % 27
  aes''4-> ges''4 f''4. ges''8 | % 28
  bes''4->\> aes''4 aes''2 | % 29
  ges''4-> c'''4 ees'''2 | % 30
  aes''2.->^\markup { \italic "rit." } ees'''4 \breathe | % 31
  des'''1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key ais \minor \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default cis''1~--\mp cis''4 | % 9
  dis''1~-- dis''4 | % 10
  fis''1~-- fis''4 \breathe | % 11
  eis''1~-- eis''4 | % 12
  eis''1~--\< eis''4 | % 13
  fis''1~-- fis''4 \breathe | % 14
  fis''1~-- fis''4 | % 15
  gisis''1~--\! gisis''4 | % 16
  \break
  \mark \default cis''1~--\mf cis''4 \breathe | % 17
  dis''1~-- dis''4 | % 18
  fis''1~-- fis''4 | % 19
  eis''1~-- eis''4 \breathe | % 20
  eis''1~--\< eis''4 | % 21
  fis''1~-- fis''4 | % 22
  fis''1~-- fis''4 \breathe | % 23
  gisis''1~--\! gisis''4 | % 24
  \break
  \mark \default eis''4\f dis''8 eis''16 fis''16 gis''4 gis''2 | % 25
  gis''2 eis''4 fis''4 fis''4 \breathe | % 26
  fis''2 ais''4 gis''2 | % 27
  gisis''2 ais''4 fis''2 | % 28
  eis''4\> gis''8 fis''16 eis''16 fis''4 eis''2 \breathe | % 29
  fis''4 gis''4 eis''4 fis''2 | % 30
  gisis''2.^\markup { \italic "rit." } ais''2 | % 31
  ais''1~\!\mp ais''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Latin groove" 4 = 102 \mark \default r8 gis''8-.\mf r8 gis''8-. r8 gis''8-. r8 gis''8-. | % 1
  r8 gis''8-. r8 gis''8-. r4 gis''4-. | % 2
  r8 fis''8-. r8 fis''8-. r8 fis''8-. r8 fis''8-. | % 3
  r8 fisis''8-. r8 fisis''8-. r4 fisis''4-. | % 4
  r8 gis''8-. r8 gis''8-. r8 gis''8-. r8 gis''8-. | % 5
  r8 gis''8-. r8 gis''8-. r4 gis''4-. | % 6
  r8 fisis''8-. r8 fisis''8-. r8 fisis''8-. r8 fisis''8-. | % 7
  r8 gis''8-. r8 gis''8-. r4 gis''4-. | % 8
  \break
  \key e \major \mark \default r8 e''8-.\mp r8 e''8-. r8 e''8-. r8 e''8-. | % 9
  r8 e''8-. r8 e''8-. r4 e''4-. | % 10
  r8 e''8-. r8 e''8-. r8 e''8-. r8 e''8-. | % 11
  r8 e''8-. r8 e''8-. r4 e''4-. | % 12
  r8 e''8-.\< r8 e''8-. r8 e''8-. r8 e''8-. | % 13
  r8 dis''8-. r8 dis''8-. r4 dis''4-. | % 14
  r8 e''8-. r8 e''8-. r8 e''8-. r8 e''8-. | % 15
  r8 e''8-.\! r8 e''8-. r4 e''4-. | % 16
  \break
  \key aes \minor \tempo "Più mosso" 4 = 110 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default ces''4-.\f aes'16-. des''16-. bes'16-. ces''16-. bes'4-. ces''4-. | % 25
  aes'4-. ges'4-. bes'2 | % 26
  des''4-. ees''8-. des''4-. ees''4. | % 27
  ces''8-. des''4-. ces''4-. des''4-. ces''8-. | % 28
  fes''4-.\> ees''4-. ees''2 \breathe | % 29
  des''4-. ces''4-. bes'2 | % 30
  ees''2.^\markup { \italic "rit." } bes'4-. | % 31
  aes'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ces \major \tempo "Allegro" 4 = 88 \mark \default ees''2--\mp ees''2-- | % 1
  fes''2-- fes''2-- | % 2
  ges''2-- ges''2-- | % 3
  aes''2-- aes''2-- \breathe | % 4
  ges''2-- ges''2-- | % 5
  aes''2-- aes''2-- | % 6
  ges''2-- ges''2-- | % 7
  aes''2-- aes''2-- | % 8
  \break
  \mark \default r4 ees''4-. r4 ees''4-. | % 9
  r4 fes''4-. r4 fes''4-. | % 10
  r4 ges''4-. r4 ges''4-. | % 11
  r4 aes''4-. r4 aes''4-. | % 12
  r4 ges''4-.\< r4 ges''4-. | % 13
  r4 aes''4-. r4 aes''4-. | % 14
  r4 ges''4-. r4 ges''4-. | % 15
  r4 aes''4-.\! r4 aes''4-. | % 16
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
  \mark \default ges'16-.\f bes'16-. ges'8-. aes'4-. bes'2 | % 25
  ces''4-. bes'4-. des''16-. ees''16-. des''8-. ees''4-. | % 26
  des''4-. ces''4-. aes'4-. \tuplet 3/2 { bes'8-. aes'8-. fes'8-. } | % 27
  fes'4. ees'8-. fes'4-. ees'4-. \breathe | % 28
  ces''2\> des''2 | % 29
  ces''4-. \tuplet 3/2 { bes'4-. des''8-. } ees''4-. ces''4-. | % 30
  bes'4-.^\markup { \italic "rit." } ges'8-. bes'4-. ces''4. | % 31
  ces''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Listen so no one sticks out: the tune should float and everyone else should support." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key fis \major \tempo "Andante" 4. = 36 \mark \default fis''2--\pp fis''2-- fis''2-- | % 1
  fis''2-- fis''2-- \breathe fis''2-- | % 2
  fis''2-- fis''2-- fis''2-- | % 3
  gis''2-- \breathe gis''2-- gis''2-- | % 4
  eis''2-- eis''2-- eis''2-- \breathe | % 5
  fis''2-- fis''2-- fis''2-- | % 6
  eis''2-- eis''2-- \breathe eis''2-- | % 7
  fis''2-- fis''2-- fis''2-- | % 8
  \break
  \key b \major \mark \default R1*12/8 | % 9
  R1*12/8 | % 10
  R1*12/8 | % 11
  R1*12/8 | % 12
  R1*12/8 | % 13
  R1*12/8 | % 14
  R1*12/8 | % 15
  R1*12/8 | % 16
  \break
  \key ges \major \tempo "Più mosso" 4. = 38 \mark \default f''2.--\mp f''2.-- | % 17
  des''2.-- ces''4. des''4. \breathe | % 18
  ges''2.-- ges''2.-- | % 19
  ees''4. des''4. ees''2.-- \breathe | % 20
  ees''2.--\< ees''2.-- | % 21
  ces''4. bes'4. ces''2.-- \breathe | % 22
  ees''2.-- des''4. ces''4. | % 23
  des''1.--\! \breathe | % 24
  \break
  \mark \default ges''2--\p ges''2-- ges''2-- | % 25
  ges''2-- ges''2-- \breathe ges''2-- | % 26
  ges''2-- ges''2-- ges''2-- | % 27
  aes''2-- \breathe aes''2-- aes''2-- | % 28
  ges''2--\> ges''2-- ges''2-- \breathe | % 29
  aes''2-- aes''2-- aes''2-- | % 30
  f''2--^\markup { \italic "rit." } f''2-- \breathe f''2-- | % 31
  ges''2--\!\mp ges''2-- ges''2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key dis \minor \tempo "March" 4 = 108 \mark \default r4 dis''4-.\mf r4 dis''4-. | % 1
  r4 cisis''4-. r4 cisis''4-. | % 2
  r4 cisis''4-. r4 cisis''4-. | % 3
  r4 dis''4-. r4 dis''4-. | % 4
  r4 dis''4-. r4 dis''4-. | % 5
  r4 cisis''4-. r4 cisis''4-. | % 6
  r4 cisis''4-. r4 cisis''4-. | % 7
  r4 dis''4-. r4 dis''4-. | % 8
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
  \key ees \minor \mark \default r4 ces''4-.\f r4 ces''4-. | % 17
  r4 ces''4-. r4 ces''4-. | % 18
  r4 ces''4-. r4 ces''4-. | % 19
  r4 bes'4-. r4 bes'4-. | % 20
  r4 bes'4-.\< r4 bes'4-. | % 21
  r4 ces''4-. r4 ces''4-. | % 22
  r4 ces''4-. r4 ces''4-. | % 23
  r4 d''4-.\! r4 d''4-. | % 24
  \break
  \mark \default ges'4-.\ff ges'8-. aes'16-. bes'16-. ges'2 | % 25
  f'4-. ges'8-. aes'4-. bes'8-. ges'4-. | % 26
  f'4-. f'8-. ges'16-. aes'16-. f'2 | % 27
  ees'4-. f'8-. ges'4-. aes'8-. f'4-. | % 28
  ces''4-.\> bes'4-. bes'2 \breathe | % 29
  aes'4-. des''4-. f''2 | % 30
  bes'2.^\markup { \italic "rit." } f''4-. | % 31
  ees''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key b \major \tempo "Andante" 4 = 72 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default dis''2.--\mp | % 9
  dis''2.-- | % 10
  e''2.-- | % 11
  cis''2.-- | % 12
  dis''2.--\< \breathe | % 13
  dis''2.-- | % 14
  e''2.-- | % 15
  fis''2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default dis''2.--\mf | % 17
  dis''2.-- \breathe | % 18
  e''2.-- | % 19
  cis''2.-- | % 20
  dis''2.--\< | % 21
  dis''2.-- | % 22
  e''2.-- \breathe | % 23
  fis''2.--\! | % 24
  \break
  \mark \default fis''8\f e''16 dis''16 e''4 dis''4 | % 25
  dis''4 e''8. dis''16 e''4 | % 26
  e''2. | % 27
  fis''4 ais''4. b''8 \breathe | % 28
  b''4\> cis'''8 ais''16 b''16 ais''4 | % 29
  gis''4 ais''4 gis''8 ais''8 | % 30
  ais''4^\markup { \italic "rit." } b''2 | % 31
  b''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key des \major \tempo "Allegretto" 4 = 88 \mark \default des''2--\mp des''2-- | % 1
  c''2-- c''2-- | % 2
  bes'2-- bes'2-- | % 3
  bes'2-- bes'2-- \breathe | % 4
  aes'2-- aes'2-- | % 5
  aes'2-- aes'2-- | % 6
  f'2-- f'2-- | % 7
  ges'2-- ges'2-- | % 8
  \break
  \mark \default r4 des''4-. r4 des''4-. | % 9
  r4 c''4-. r4 c''4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 bes'4-. r4 bes'4-. | % 12
  r4 aes'4-.\< r4 aes'4-. | % 13
  r4 aes'4-. r4 aes'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 ges'4-.\! r4 ges'4-. | % 16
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
  \mark \default aes'8-.\f ges'8-. f'16-. ges'16-. bes'16-. c''16-. des''2 | % 25
  ees''2 ges''4. f''8-. | % 26
  f''4. des''8-. f''2 | % 27
  ges''2. f''4-. \breathe | % 28
  des''4-.\> des''4-. bes'8-. bes'8-. c''4-. | % 29
  \tuplet 3/2 { bes'4-. des''8-. } ees''4-. des''2 | % 30
  c''2^\markup { \italic "rit." } c''2 | % 31
  des''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \minor \tempo "Medium swing" 4 = 108 \mark \default r4 des''4-.\mf r4 des''4-. | % 1
  ees''4.-- ees''8-. r2 | % 2
  r4 des''4-. r4 des''4-. | % 3
  ees''4.-- ees''8-. r2 | % 4
  r4 ees''4-. r4 ees''4-. | % 5
  c''4.-- c''8-. r2 | % 6
  r4 a'4-. r4 a'4-. | % 7
  bes'4.-- bes'8-. r2 | % 8
  \break
  \key des \major \mark \default r4 f''4-.\mp r4 f''4-. | % 9
  ees''4.-- ees''8-. r2 | % 10
  r4 c''4-. r4 c''4-. | % 11
  des''4.-- des''8-. r2 | % 12
  r4 des''4-.\< r4 des''4-. | % 13
  c''4.-- c''8-. r2 | % 14
  r4 des''4-. r4 des''4-. | % 15
  des''4.--\! des''8-. r2 | % 16
  \break
  \key ais \minor \tempo "Più mosso" 4 = 116 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default cis''4\mf ais'2 cis''4 | % 25
  ais'1 | % 26
  bis'4 gis'2 bis'4 | % 27
  gis'1 | % 28
  fis'8\> ais'4 cis''8 eis''2 | % 29
  dis''8 cis''4 cis''8 bis'2 \breathe | % 30
  eis''2.^\markup { \italic "rit." } bis'4 | % 31
  ais'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \major \tempo "Bossa nova" 4 = 112 \mark \default r8 fis''8-.\mf r8 fis''8-. r8 fis''8-. r8 fis''8-. | % 1
  r8 eis''8-. r8 eis''8-. r4 eis''4-. | % 2
  r8 eis''8-. r8 eis''8-. r8 eis''8-. r8 eis''8-. | % 3
  r8 fis''8-. r8 fis''8-. r4 fis''4-. | % 4
  r8 fis''8-. r8 fis''8-. r8 fis''8-. r8 fis''8-. | % 5
  r8 dis''8-. r8 dis''8-. r4 dis''4-. | % 6
  r8 eis''8-. r8 eis''8-. r8 eis''8-. r8 eis''8-. | % 7
  r8 fis''8-. r8 fis''8-. r4 fis''4-. | % 8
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
  \key ges \major \mark \default \tuplet 3/2 { aes''8-. ees''8-. f''8-. } aes''4-. ges''2 | % 17
  aes''4-. f''4-. des''4-. ces''8-. ees''8-. | % 18
  \tuplet 3/2 { ces'''8-. ges''8-. aes''8-. } ces'''4-. bes''2 | % 19
  ces'''4-. aes''4-. f''4-. ees''8-. ges''8-. | % 20
  \tuplet 3/2 { aes''8-.\< ees''8-. f''8-. } aes''4-. ges''4-. ges''4-. \breathe | % 21
  aes''4-. f''4-. des''4-. ces''8-. ees''8-. | % 22
  ees''4. des''8-. ces''2 | % 23
  des''1\! | % 24
  \break
  \mark \default r8 des''8-.\f r8 des''8-. r8 des''8-. r8 des''8-. | % 25
  r8 des''8-. r8 des''8-. r4 des''4-. | % 26
  r8 des''8-. r8 des''8-. r8 des''8-. r8 des''8-. | % 27
  r8 des''8-. r8 des''8-. r4 des''4-. | % 28
  r8 ees''8-.\> r8 ees''8-. r8 ees''8-. r8 ees''8-. | % 29
  r8 ees''8-. r8 ees''8-. r4 ees''4-. | % 30
  r8 f''8-.^\markup { \italic "rit." } r8 f''8-. r8 f''8-. r8 f''8-. | % 31
  r8 ges''8-.\!\mp r8 ges''8-. r4 ges''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Straight eighths" 4 = 128 \mark \default r4 cis''4->\mf r4 cis''4-> | % 1
  r4 cis''4-> r4 cis''4-> | % 2
  r4 dis''4-> r4 dis''4-> | % 3
  r4 dis''4-> r4 dis''8-> dis''8-> | % 4
  r4 bis'4-> r4 bis'4-> | % 5
  r4 bis'4-> r4 bis'4-> | % 6
  r4 bis'4-> r4 bis'4-> | % 7
  r4 cis''4-> r4 cis''8-> cis''8-> | % 8
  \break
  \time 3/4 \key bes \minor \tempo "Tempo" 4 = 128 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \key des \major \tempo "Più mosso" 4 = 138 \mark \default r4 des''4->\f r4 des''4-> | % 17
  r4 c''4-> r4 c''4-> | % 18
  r4 des''4-> r4 des''4-> | % 19
  r4 des''4-> r4 des''8-> des''8-> | % 20
  r4 ees''4->\< r4 ees''4-> | % 21
  r4 c''4-> r4 c''4-> | % 22
  r4 des''4-> r4 des''4-> | % 23
  r4 c''4->\! r4 c''8-> c''8-> | % 24
  \break
  \mark \default f''2->\ff aes''4 ges''4 | % 25
  bes''4-> aes''4 f''2 | % 26
  ges''2-> bes''4 aes''4 | % 27
  c'''4-> bes''4 ges''2 | % 28
  bes'4->\> bes'4 aes'8. aes'16 aes'4 | % 29
  ges'4-> aes'4 c''8. des''16 ees''4 \breathe | % 30
  aes'2.->^\markup { \italic "rit." } ees''4 | % 31
  des''1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \minor \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ees''4-.\mp r4 ees''4-. | % 9
  r4 ges''4-. r4 ges''4-. | % 10
  r4 aes''4-. r4 aes''4-. | % 11
  r4 g''4-. r4 g''4-. | % 12
  r4 aes''4-.\< r4 aes''4-. | % 13
  r4 aes''4-. r4 aes''4-. | % 14
  r4 aes''4-. r4 aes''4-. | % 15
  r4 g''4-.\! r4 g''4-. | % 16
  \break
  \mark \default ees''1--\mf | % 17
  ges''1-- | % 18
  aes''1-- | % 19
  g''1-- \breathe | % 20
  aes''1--\< | % 21
  aes''1-- | % 22
  aes''1-- | % 23
  g''1--\! \breathe | % 24
  \break
  \mark \default aes''2\f ges''4 ges''4 | % 25
  ges''8. ees''16 fes''4 ges''2 | % 26
  fes''2 fes''8 aes''8 ges''4 | % 27
  g''2 \breathe ees''2 | % 28
  ees''4\> ees''8 aes''4 fes''8 aes''4 | % 29
  aes''4. aes''8 bes''2 | % 30
  bes''16^\markup { \italic "rit." } ces'''16 ees'''8 ces'''4 aes''2 \breathe | % 31
  aes''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key b \major \tempo "Alla marcia" 4 = 100 \mark \default r8 dis''8-.\mf r8 dis''8-. | % 1
  r8 e''8-. r8 e''8-. | % 2
  r8 b'8-. r8 b'8-. | % 3
  r8 ais'8-. r8 ais'8-. | % 4
  r8 dis''8-. r8 dis''8-. | % 5
  r8 cis''8-. r8 cis''8-. | % 6
  r8 ais'8-. r8 ais'8-. | % 7
  r8 b'8-. r8 b'8-. | % 8
  \break
  \key ees \major \mark \default r8 g''8-.\f r8 g''8-. | % 9
  r8 aes''8-. r8 aes''8-. | % 10
  r8 aes''8-. r8 aes''8-. | % 11
  r8 aes''8-. r8 aes''8-. | % 12
  r8 g''8-.\< r8 g''8-. | % 13
  r8 g''8-. r8 g''8-. | % 14
  r8 g''8-. r8 g''8-. | % 15
  r8 g''8-.\! r8 g''8-. | % 16
  \break
  \key ces \major \tempo "Più mosso" 4 = 108 \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default r8 ces''8-.\ff r8 ces''8-. | % 25
  r8 des''8-. r8 des''8-. | % 26
  r8 ces''8-. r8 ces''8-. | % 27
  r8 bes'8-. r8 bes'8-. | % 28
  r8 ces''8-.\> r8 ces''8-. | % 29
  r8 des''8-. r8 des''8-. | % 30
  r8 bes'8-.^\markup { \italic "rit." } r8 bes'8-. | % 31
  r8 ces''8-.\!\mp r8 ces''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key des \major \tempo "Allegretto" 4 = 84 \mark \default f''2--\mp f''2-- | % 1
  f''2-- f''2-- | % 2
  ges''2-- ges''2-- | % 3
  ees''2-- ees''2-- \breathe | % 4
  des''2-- des''2-- | % 5
  des''2-- des''2-- | % 6
  des''2-- des''2-- | % 7
  c''2-- c''2-- | % 8
  \break
  \mark \default r4 f''4-. r4 f''4-. | % 9
  r4 f''4-. r4 f''4-. | % 10
  r4 ges''4-. r4 ges''4-. | % 11
  r4 ees''4-. r4 ees''4-. | % 12
  r4 des''4-.\< r4 des''4-. | % 13
  r4 des''4-. r4 des''4-. | % 14
  r4 des''4-. r4 des''4-. | % 15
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
  \mark \default des''4-.\f bes'8-. c''8-. aes'4-. bes'4-. | % 25
  bes'2 des''2 | % 26
  des''4. f''8-. ees''4-. c''4-. | % 27
  c''4-. aes'8-. ges'4-. ges'8-. ges'4-. \breathe | % 28
  des''4-.\> \tuplet 3/2 { ees''4-. des''8-. } ees''4-. des''4-. | % 29
  des''4. ees''8-. f''4-. f''4-. | % 30
  ees''4-.^\markup { \italic "rit." } des''8.-. c''16-. des''2 | % 31
  des''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key dis \minor \tempo "Jig tempo" 4. = 44 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \key bes \minor \mark \default des''4.\mp des''4. des''4. des''4. | % 9
  ees''4. ees''4. ees''4. ees''4. \breathe | % 10
  des''4. des''4. des''4. des''4. | % 11
  c''4. c''4. c''4. c''4. \breathe | % 12
  c''4.\< c''4. c''4. c''4. | % 13
  bes'4. bes'4. bes'4. bes'4. \breathe | % 14
  bes'2. bes'2. | % 15
  bes'1.\! | % 16
  \break
  \key ees \minor \tempo "Più mosso" 4. = 47 \mark \default r8 f''8-.\f f''8-. r8 f''8-. f''8-. r2. | % 17
  r8 d''8-. d''8-. r8 d''8-. d''8-. r2. | % 18
  r8 des''8-. des''8-. r8 des''8-. des''8-. r2. | % 19
  r8 des''8-. des''8-. r8 des''8-. des''8-. r2. | % 20
  r8 des''8-.\< des''8-. r8 des''8-. des''8-. r2. | % 21
  r8 des''8-. des''8-. r8 des''8-. des''8-. r2. | % 22
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. r2. | % 23
  r8 d''8-.\! d''8-. r8 d''8-. d''8-. r2. | % 24
  \break
  \mark \default bes'4.\mf ces''4. bes'4. aes'4. | % 25
  bes'8 d''4 d''4 ces''4. aes'2 | % 26
  ces''4. des''4. ces''4. bes'4. \breathe | % 27
  aes'8 ces''4 ces''4 bes'4. ges'2 | % 28
  ces''2.\> bes'2. | % 29
  aes'2. \breathe f''2. | % 30
  bes'2.^\markup { \italic "rit." } f''2. | % 31
  ees''1.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ces \major \tempo "Easy swing" 4 = 108 \mark \default r4 ges''4-.\mf r4 ges''4-. | % 1
  ges''4.-- ges''8-. r2 | % 2
  r4 ges''4-. r4 ges''4-. | % 3
  ges''4.-- ges''8-. r2 | % 4
  r4 ges''4-. r4 ges''4-. | % 5
  ges''4.-- ges''8-. r2 | % 6
  r4 fes''4-. r4 fes''4-. | % 7
  ees''4.-- ees''8-. r2 | % 8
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
  \key b \major \mark \default gis''4\f fis''4 e''2 | % 17
  dis''8. fis''16 ais''4 fis''2 | % 18
  ais''4 gis''4 fis''2 | % 19
  e''8. gis''16 b''4 gis''2 | % 20
  b'2\< ais'4 gis'4 \breathe | % 21
  fis'2 ais'8 cis''8 ais'4 | % 22
  gis'4 b'4 e''2 | % 23
  fis'1\! | % 24
  \break
  \mark \default r4 fis''4-.\mf r4 fis''4-. | % 25
  fis''4.-- fis''8-. r2 | % 26
  r4 fis''4-. r4 fis''4-. | % 27
  fis''4.-- fis''8-. r2 | % 28
  r4 gis''4-.\> r4 gis''4-. | % 29
  gis''4.-- gis''8-. r2 | % 30
  r4 ais''4-.^\markup { \italic "rit." } r4 ais''4-. | % 31
  b''4.--\!\mp b''8-. r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key ges \major \tempo "Moderato" 4 = 66 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default bes''1~--\mp bes''4 | % 9
  bes''1~-- bes''4 | % 10
  ces'''1~-- ces'''4 \breathe | % 11
  aes''1~-- aes''4 | % 12
  ges''1~--\< ges''4 | % 13
  ges''1~-- ges''4 \breathe | % 14
  ees''1~-- ees''4 | % 15
  des''1~--\! des''4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default bes''1~--\mf bes''4 \breathe | % 17
  bes''1~-- bes''4 | % 18
  ces'''1~-- ces'''4 | % 19
  aes''1~-- aes''4 \breathe | % 20
  ges''1~--\< ges''4 | % 21
  ges''1~-- ges''4 | % 22
  ees''1~-- ees''4 \breathe | % 23
  des''1~--\! des''4 | % 24
  \break
  \mark \default bes''4\f aes''4 f''4 ees''4 des''4 | % 25
  ees''4 ees''8 des''16 f''16 ees''4 f''2 \breathe | % 26
  ges''4. bes''8 ces'''4 ees'''2 | % 27
  des'''4. f'''8 ees'''4 ces'''2 | % 28
  bes''8\> ces'''8 aes''4 bes''4 ces'''2 \breathe | % 29
  bes''2 ges''2. | % 30
  f''2^\markup { \italic "rit." } f''2. | % 31
  ges''1~\!\mp ges''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Flute 2 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \minor \tempo "Moderato" 4 = 90 \mark \default ges''2--\mp ges''2-- | % 1
  aes''2-- aes''2-- | % 2
  f''2-- f''2-- | % 3
  f''2-- f''2-- \breathe | % 4
  ges''2-- ges''2-- | % 5
  aes''2-- aes''2-- | % 6
  aes''2-- aes''2-- | % 7
  bes''2-- bes''2-- | % 8
  \break
  \mark \default r4 ges''4-. r4 ges''4-. | % 9
  r4 aes''4-. r4 aes''4-. | % 10
  r4 f''4-. r4 f''4-. | % 11
  r4 f''4-. r4 f''4-. | % 12
  r4 ges''4-.\< r4 ges''4-. | % 13
  r4 aes''4-. r4 aes''4-. | % 14
  r4 aes''4-. r4 aes''4-. | % 15
  r4 bes''4-.\! r4 bes''4-. | % 16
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
  \mark \default ees'4-.\f ees'8-. f'4-. ees'4. | % 25
  ees'8-. ges'4-. f'8-. ges'2 | % 26
  aes'4-. ges'8-. aes'4-. bes'8-. aes'4-. | % 27
  bes'4-. d''4-. ees''8.-. ges''16-. f''4-. \breathe | % 28
  bes'8-.\> ces''8-. ees''4-. f''2 | % 29
  \tuplet 3/2 { ees''4-. f''8-. } ees''4-. ges''2 | % 30
  f''4-.^\markup { \italic "rit." } f''4-. ees''4-. d''8-. ees''8-. | % 31
  ees''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ais \minor \tempo "Allegro maestoso" 2 = 54 \mark \default cis''4\f cis''4 cis''2 | % 1
  dis''4 dis''4 dis''2 | % 2
  cis''4 cis''4 cis''2 | % 3
  dis''4. dis''4 dis''4. | % 4
  cis''2 cis''2 \breathe | % 5
  bis'4 bis'4 bis'2 | % 6
  gisis'4 gisis'2 gisis'4 | % 7
  ais'1 | % 8
  \break
  \key des \major \mark \default f''4--\mp f''2-- f''4-- | % 9
  ees''4-- ees''2-- \breathe ees''4-- | % 10
  c''4-- c''2-- c''4-- | % 11
  des''4-- des''2-- des''4-- | % 12
  des''4--\< des''2-- des''4-- | % 13
  c''4-- c''2-- c''4-- | % 14
  des''4-- des''2-- \breathe des''4-- | % 15
  des''4--\! des''2-- des''4-- | % 16
  \break
  \key bes \minor \tempo "Più mosso" 2 = 58 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r4 des''4-.\ff r4 des''4-. | % 25
  r4 des''4-. r4 des''4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 des''4-. r4 des''4-. | % 28
  r4 bes'4-.\> r4 bes'4-. | % 29
  r4 c''4-. r4 c''4-. | % 30
  r4 a'4-.^\markup { \italic "rit." } r4 a'4-. | % 31
  r4 bes'4-.\!\mp r4 bes'4-. | % 32
 \bar "|." } }
 } }

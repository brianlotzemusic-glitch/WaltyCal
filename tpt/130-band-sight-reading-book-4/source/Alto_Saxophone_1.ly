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

\bookpart {  \header { title = "No. 1" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Easy swing" 4 = 120 \mark \default r4 e''4-.\mf r4 e''4-. | % 1
  e''4.-- e''8-. r2 | % 2
  r4 d''4-. r4 d''4-. | % 3
  d''4.-- d''8-. r2 | % 4
  r4 b'4-. r4 b'4-. | % 5
  c''4.-- c''8-. r2 | % 6
  r4 b'4-. r4 b'4-. | % 7
  c''4.-- c''8-. r2 | % 8
  \break
  \key f \major \mark \default c''2--\mp c''2-- | % 9
  d''1-- | % 10
  d''2-- d''4 d''4 | % 11
  c''4 c''4 e''2-- \breathe | % 12
  f''1--\< | % 13
  d''2-- d''4 d''4 | % 14
  c''4 c''4 c''2-- | % 15
  c''2--\! c''4 c''4 | % 16
  \break
  \key c \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default f''2--\mf f''2-- | % 25
  d''1-- | % 26
  c''2-- c''4 c''4 | % 27
  e''4 e''4 g''2-- \breathe | % 28
  f''1--\> | % 29
  d''2-- d''4 f''4 | % 30
  d''4^\markup { \italic "rit." } d''4 d''2-- | % 31
  e''2--\!\mp e''4 e''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key a \major \tempo "Tempo di valse" 4 = 122 \mark \default r4 a'4-.\mp a'4-. | % 1
  r4 a'4-. a'4-. | % 2
  r4 b'4-. b'4-. | % 3
  r4 b'4-. b'4-. | % 4
  r4 a'4-. a'4-. | % 5
  r4 b'4-. b'4-. | % 6
  r4 b'4-. b'4-. | % 7
  r4 cis''4-. cis''4-. | % 8
  \break
  \key fis \minor \mark \default cis''4\mf cis''4 cis''4 | % 9
  cis''4 cis''4 cis''4 | % 10
  e''4 e''4 e''4 | % 11
  fis''4 d''4 d''4 | % 12
  cis''4\< cis''4 cis''4 \breathe | % 13
  d''4 d''4 d''4 | % 14
  cis''4 cis''4 cis''4 | % 15
  cis''4\! cis''4 cis''4 | % 16
  \break
  \key a \major \tempo "Più mosso" 4 = 131 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default e''4 e''2 | % 25
  e''4 e''2 | % 26
  e''4 e''2 | % 27
  fis''4 fis''2 | % 28
  fis''4\> fis''2 | % 29
  fis''4 fis''2 \breathe | % 30
  e''2^\markup { \italic "rit." } e''4 | % 31
  e''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key cis \minor \tempo "Adagio" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default e''2.--\mp | % 9
  fis''2.-- | % 10
  e''2.-- \breathe | % 11
  gis''2.-- | % 12
  gis''2.--\< | % 13
  a''2.-- \breathe | % 14
  a''2.-- | % 15
  bis''2.--\! | % 16
  \break
  \mark \default e'2\mf dis'8 cis'8 \breathe | % 17
  dis'4 cis'8 e'16 dis'16 e'4 | % 18
  e'4 fis'8 e'4 gis'8 | % 19
  gis'4 e'4. fis'8 \breathe | % 20
  gis'8\< b'8 cis''4 a'4 | % 21
  a'8. b'16 dis''4 cis''4 | % 22
  cis''2 dis''4 \breathe | % 23
  dis''4\! cis''8 bis'16 dis''16 bis'4 | % 24
  \break
  \mark \default gis'2.--\f | % 25
  b'2.-- \breathe | % 26
  cis''2.-- | % 27
  dis''2.-- | % 28
  e''2.--\> \breathe | % 29
  fis''2.-- | % 30
  dis''2.--^\markup { \italic "rit." } | % 31
  e''2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \major \tempo "Allegro maestoso" 2 = 50 \mark \default g''4\f g''4 g''2 | % 1
  g''4. g''4. g''4 | % 2
  a''4 a''4 a''2 | % 3
  fis''4. fis''4. fis''4 \breathe | % 4
  g''2 g''2 | % 5
  e''4. e''4. e''4 | % 6
  fis''4 fis''4 fis''2 | % 7
  g''1 | % 8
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
  \key g \major \tempo "Più mosso" 2 = 54 \mark \default g''1-- | % 17
  e''1-- | % 18
  d''1-- | % 19
  d''1-- \breathe | % 20
  e''1--\< | % 21
  e''1-- | % 22
  e''1-- | % 23
  fis''1--\! \breathe | % 24
  \break
  \mark \default d''4\ff d''4 d''4 d''4 | % 25
  d''4 d''4 d''2-- | % 26
  e''2-- g''4 g''4 | % 27
  e''4 e''4 e''4 e''4 \breathe | % 28
  g''1--\> | % 29
  e''2-- e''4 e''4 | % 30
  fis''4^\markup { \italic "rit." } fis''4 fis''2-- | % 31
  d''2--\!\mp \breathe d''4 d''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Allegretto" 4 = 90 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  e''4-. d''8-. e''4-. fis''8-. e''4-. | % 5
  e''2 fis''8-. e''8-. d''4-. | % 6
  d''16-. d''16-. fis''8-. a''4-. g''2 \breathe | % 7
  fis''2. dis''4-. | % 8
  \break
  \mark \default e''4-.\mp e''4-. fis''4-. g''8-. b''8-. | % 9
  c'''4-. a''4-. g''2 \breathe | % 10
  a''2. b''4-. | % 11
  b''4-. a''2. | % 12
  e''4-.\< d''8-. e''4-. fis''8-. e''4-. \breathe | % 13
  e''2 fis''8-. e''8-. d''4-. | % 14
  d''16-. d''16-. fis''8-. a''4-. g''2 | % 15
  fis''2.\! dis''4-. | % 16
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
  \mark \default g''4--\f g''2-- g''4-- | % 25
  e''4-- e''2-- e''4-- | % 26
  fis''4-- fis''2-- fis''4-- \breathe | % 27
  fis''4-- fis''2-- fis''4-- | % 28
  e''4--\> e''2-- e''4-- | % 29
  e''4-- e''2-- e''4-- \breathe | % 30
  fis''4--^\markup { \italic "rit." } fis''2-- fis''4-- | % 31
  g''4--\!\mp g''2-- g''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \minor \tempo "Latin groove" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r8 fis''8-.\mp r8 fis''8-. r8 fis''8-. r8 fis''8-. | % 9
  r8 e''8-. r8 e''8-. r4 e''4-. | % 10
  r8 e''8-. r8 e''8-. r8 e''8-. r8 e''8-. | % 11
  r8 e''8-. r8 e''8-. r4 e''4-. | % 12
  r8 e''8-.\< r8 e''8-. r8 e''8-. r8 e''8-. | % 13
  r8 d''8-. r8 d''8-. r4 d''4-. | % 14
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 15
  r8 cis''8-.\! r8 cis''8-. r4 cis''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default eis''2--\mf cis''2-- | % 17
  cis''1-- | % 18
  e''2-- e''4 e''4 | % 19
  cis''4 cis''4 cis''2-- \breathe | % 20
  e''1--\< | % 21
  e''2-- e''4 e''4 | % 22
  fis''4 d''4 d''2-- | % 23
  eis''2--\! eis''4 eis''4 | % 24
  \break
  \mark \default r8 a'8-.\f r8 a'8-. r8 a'8-. r8 a'8-. | % 25
  r8 a'8-. r8 a'8-. r4 a'4-. | % 26
  r8 gis'8-. r8 gis'8-. r8 gis'8-. r8 gis'8-. | % 27
  r8 a'8-. r8 a'8-. r4 a'4-. | % 28
  r8 b'8-.\> r8 b'8-. r8 b'8-. r8 b'8-. | % 29
  r8 b'8-. r8 b'8-. r4 b'4-. | % 30
  r8 cis''8-.^\markup { \italic "rit." } r8 cis''8-. r8 cis''8-. r8 cis''8-. | % 31
  r8 cis''8-.\!\mp r8 cis''8-. r4 cis''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Rock" 4 = 126 \mark \default r4 fis''4->\mf r4 fis''4-> | % 1
  r4 fis''4-> r4 fis''4-> | % 2
  r4 e''4-> r4 e''4-> | % 3
  r4 fis''4-> r4 fis''8-> fis''8-> | % 4
  r4 fis''4-> r4 fis''4-> | % 5
  r4 fis''4-> r4 fis''4-> | % 6
  r4 e''4-> r4 e''4-> | % 7
  r4 fis''4-> r4 fis''8-> fis''8-> | % 8
  \break
  \key b \minor \mark \default fis''4\mp fis''4 fis''4 fis''4 | % 9
  d''1-- | % 10
  e''2-- e''4 e''4 | % 11
  cis''4 e''4 e''2-- \breathe | % 12
  fis''2--\< fis''4 d''4 | % 13
  g''4 g''4 g''4 e''4 | % 14
  e''4 e''4 e''2-- | % 15
  d''2--\! d''4 d''4 | % 16
  \break
  \key d \major \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default cis''4\ff cis''4 cis''4 cis''4 | % 25
  e''1-- | % 26
  d''2-- d''4 d''4 | % 27
  fis''4 d''4 d''2-- \breathe | % 28
  d''2--\> d''4 g''4 | % 29
  e''4 e''4 e''4 g''4 | % 30
  cis''4^\markup { \italic "rit." } cis''4 cis''2-- | % 31
  fis''2--\!\mp fis''4 fis''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Moderato" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 fis''4-.\mp r4 fis''4-. | % 9
  r4 g''4-. r4 g''4-. | % 10
  r4 a''4-. r4 a''4-. | % 11
  r4 a''4-. r4 a''4-. | % 12
  r4 b''4-.\< r4 b''4-. | % 13
  r4 g''4-. r4 g''4-. | % 14
  r4 fis''4-. r4 fis''4-. | % 15
  r4 fis''4-.\! r4 fis''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default fis''16\mf e''16 cis''8 cis''4 cis''2 | % 17
  e''4 d''4 cis''2 \breathe | % 18
  cis''4 e''4 fis''8. e''16 g''4 | % 19
  fis''2. d''4 | % 20
  d''4\< e''4 d''8 fis''16 e''16 g''4 \breathe | % 21
  g''4 g''8 e''4 d''4. | % 22
  cis''4 cis''4 cis''4 cis''8 d''8 | % 23
  cis''16\! cis''16 cis''8 d''4 cis''2 \breathe | % 24
  \break
  \mark \default fis''4--\f fis''2-- fis''4-- | % 25
  g''4-- g''2-- g''4-- | % 26
  e''4-- e''2-- \breathe e''4-- | % 27
  fis''4-- fis''2-- fis''4-- | % 28
  g''4--\> g''2-- g''4-- \breathe | % 29
  g''4-- g''2-- g''4-- | % 30
  fis''4--^\markup { \italic "rit." } fis''2-- fis''4-- | % 31
  fis''4--\!\mp fis''2-- \breathe fis''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \major \tempo "Moderato" 4 = 84 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  gis''8-. gis''8-. e''8-. dis''8-. cis''2 | % 5
  cis''8-. dis''16-. cis''16-. cis''4-. e''2 | % 6
  e''2 fis''4-. a''4-. \breathe | % 7
  b''4-. a''4-. b''8-. a''8-. fis''4-. | % 8
  \break
  \mark \default e''4.\mp dis''8-. fis''2 | % 9
  e''8-. gis''8-. b''8-. a''8-. b''2 \breathe | % 10
  a''4-. fis''8.-. dis''16-. cis''2 | % 11
  dis''2. cis''4-. | % 12
  gis''8-.\< gis''8-. e''8-. dis''8-. cis''2 \breathe | % 13
  cis''8-. dis''16-. cis''16-. cis''4-. e''2 | % 14
  e''2 fis''4-. a''4-. | % 15
  b''4-.\! a''4-. b''8-. a''8-. fis''4-. | % 16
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
  \mark \default e''4--\f e''2-- e''4-- | % 25
  e''4-- e''2-- e''4-- | % 26
  e''4-- e''2-- \breathe e''4-- | % 27
  dis''4-- dis''2-- dis''4-- | % 28
  e''4--\> e''2-- e''4-- | % 29
  cis''4-- cis''2-- \breathe cis''4-- | % 30
  b'4--^\markup { \italic "rit." } b'2-- b'4-- | % 31
  b'4--\!\mp b'2-- b'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \major \tempo "Allegro moderato" 4 = 112 \mark \default dis''4--\mf dis''2-- dis''4-- | % 1
  dis''4-- dis''2-- dis''4-- | % 2
  e''4-- e''2-- e''4-- | % 3
  e''4-- e''2-- \breathe e''4-- | % 4
  ais'4-- ais'2-- ais'4-- | % 5
  b'4-- b'2-- b'4-- | % 6
  ais'4-- ais'2-- ais'4-- | % 7
  b'4-- b'2-- \breathe b'4-- | % 8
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
  \key b \major \tempo "Più mosso" 4 = 120 \mark \default dis''4-- dis''2-- dis''4-- | % 17
  dis''4-- dis''2-- dis''4-- | % 18
  cis''4-- cis''2-- cis''4-- | % 19
  ais'4-- ais'2-- \breathe ais'4-- | % 20
  b'4--\< b'2-- b'4-- | % 21
  b'4-- b'2-- b'4-- | % 22
  cis''4-- cis''2-- cis''4-- | % 23
  ais'4--\! ais'2-- \breathe ais'4-- | % 24
  \break
  \mark \default e''2--\f e''2-- | % 25
  e''1-- | % 26
  cis''2-- cis''4 cis''4 | % 27
  fis''4 dis''4 dis''2-- \breathe | % 28
  e''1--\> | % 29
  cis''2-- cis''4 e''4 | % 30
  cis''4^\markup { \italic "rit." } cis''4 cis''2-- | % 31
  dis''2--\!\mp dis''4 dis''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \minor \tempo "Moderato" 2 = 48 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \key a \minor \mark \default c''4--\mp c''2-- c''4-- | % 9
  c''4-- c''2-- c''4-- | % 10
  b'4-- b'2-- b'4-- \breathe | % 11
  b'4-- b'2-- b'4-- | % 12
  c''4--\< c''2-- c''4-- | % 13
  b'4-- b'2-- b'4-- \breathe | % 14
  c''4-- c''2-- c''4-- | % 15
  c''4--\! c''2-- c''4-- | % 16
  \break
  \key d \minor \mark \default d''2--\f f''2-- \breathe | % 17
  f''1-- | % 18
  f''2-- d''4 d''4 | % 19
  d''4 d''4 f''2-- \breathe | % 20
  f''1--\< | % 21
  f''2-- f''4 f''4 | % 22
  g''4 g''4 d''2-- \breathe | % 23
  cis''2--\! cis''4 cis''4 | % 24
  \break
  \mark \default r4 d''4-.\ff r4 d''4-. | % 25
  r4 d''4-. r4 d''4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 e''4-. r4 e''4-. | % 30
  r4 e''4-.^\markup { \italic "rit." } r4 e''4-. | % 31
  r4 f''4-.\!\mp r4 f''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Andante" 4 = 64 \mark \default e''2--\p e''2-- | % 1
  e''2-- e''2-- \breathe | % 2
  d''2-- d''2-- | % 3
  d''2-- d''2-- \breathe | % 4
  b'2-- b'2-- | % 5
  c''2-- c''2-- \breathe | % 6
  b'2-- b'2-- | % 7
  b'2-- b'2-- \breathe | % 8
  \break
  \key a \minor \mark \default c''4\mp c''4 c''4 e''4 | % 9
  f''1-- \breathe | % 10
  d''2-- d''4 d''4 | % 11
  e''4 g''4 g''2-- \breathe | % 12
  f''2--\< f''4 d''4 | % 13
  e''4 e''4 e''4 e''4 \breathe | % 14
  e''4 e''4 e''2-- | % 15
  c''2--\! c''4 c''4 | % 16
  \break
  \key e \minor \tempo "Più mosso" 4 = 69 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default fis''4\mf fis''4 fis''4 fis''4 | % 25
  fis''1-- | % 26
  g''2-- \breathe g''4 g''4 | % 27
  g''4 e''4 e''2-- | % 28
  e''2--\> e''4 c''4 \breathe | % 29
  c''4 c''4 c''4 c''4 | % 30
  dis''4^\markup { \italic "rit." } dis''4 dis''2-- | % 31
  g''2--\!\mp \breathe g''4 g''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses triplets: three notes in the space of two: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 74 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 c'''4-.\mp r4 c'''4-. | % 9
  r4 c'''4-. r4 c'''4-. | % 10
  r4 c'''4-. r4 c'''4-. | % 11
  r4 b''4-. r4 b''4-. | % 12
  r4 c'''4-.\< r4 c'''4-. | % 13
  r4 a''4-. r4 a''4-. | % 14
  r4 a''4-. r4 a''4-. | % 15
  r4 g''4-.\! r4 g''4-. | % 16
  \break
  \mark \default e'4\mf g'4 a'4. g'8 | % 17
  a'4. b'8 g'4 f'4 | % 18
  f'8. g'16 f'4 f'2 \breathe | % 19
  g'4 a'8 a'4 c''8 d''4 | % 20
  c''2\< c''4 c''4 | % 21
  c''4 b'8 a'4 c''4. \breathe | % 22
  c''2 b'8 c''8 d''4 | % 23
  d''2\! c''4. b'8 | % 24
  \break
  \mark \default c''4--\f c''2-- \breathe c''4-- | % 25
  c''4-- c''2-- c''4-- | % 26
  c''4-- c''2-- c''4-- | % 27
  b'4-- b'2-- \breathe b'4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  c''4-- c''2-- c''4-- | % 30
  d''4--^\markup { \italic "rit." } d''2-- \breathe d''4-- | % 31
  e''4--\!\mp e''2-- e''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Straight eighths" 4 = 120 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key f \major \mark \default e''2--\mp e''2-- | % 9
  f''4 f''4 f''2-- | % 10
  d''2-- d''4 d''4 | % 11
  d''4 d''4 d''4 d''4 | % 12
  c''1--\< \breathe | % 13
  f''2-- f''4 f''4 | % 14
  f''4 d''4 d''2-- | % 15
  c''2--\! c''4 c''4 | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 129 \mark \default c''2--\f c''2-- | % 17
  c''4 c''4 c''2-- \breathe | % 18
  d''2-- d''4 d''4 | % 19
  e''4 e''4 e''4 e''4 | % 20
  f''1--\< | % 21
  e''4 e''4 e''4 e''4 | % 22
  d''4 d''4 d''2-- \breathe | % 23
  e''2--\! e''4 e''4 | % 24
  \break
  \mark \default r4 f''4->\ff r4 f''4-> | % 25
  r4 f''4-> r4 f''4-> | % 26
  r4 e''4-> r4 e''4-> | % 27
  r4 c''4-> r4 c''8-> c''8-> | % 28
  r4 f''4->\> r4 f''4-> | % 29
  r4 f''4-> r4 f''4-> | % 30
  r4 e''4->^\markup { \italic "rit." } r4 e''4-> | % 31
  r4 e''4->\!\mp r4 e''8-> e''8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \major \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  dis''8-. e''8-. dis''8-. cis''8-. cis''2 | % 5
  cis''4-. e''4-. \tuplet 3/2 { gis''8-. ais''8-. gis''8-. } fis''4-. | % 6
  gis''4-. e''4-. dis''8.-. cis''16-. dis''4-. | % 7
  cis''4-. cis''8-. dis''8-. fis''4-. ais''4-. \breathe | % 8
  \break
  \mark \default b'2\mp ais'4-. b'4-. | % 9
  cis''8-. dis''8-. b'4-. gis'2 | % 10
  gis'2. ais'4-. | % 11
  ais'8-. gis'8-. fis'4-. dis'2 \breathe | % 12
  dis'8-.\< e'8-. dis'8-. cis'8-. cis'2 | % 13
  cis'4-. e'4-. \tuplet 3/2 { gis'8-. ais'8-. gis'8-. } fis'4-. | % 14
  gis'4-. e'4-. dis'8.-. cis'16-. dis'4-. | % 15
  cis'4-.\! cis'8-. dis'8-. fis'4-. ais'4-. | % 16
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
  \mark \default fis''4--\f fis''2-- fis''4-- | % 25
  fis''4-- fis''2-- fis''4-- | % 26
  gis''4-- gis''2-- gis''4-- | % 27
  fis''4-- fis''2-- \breathe fis''4-- | % 28
  fis''4--\> fis''2-- fis''4-- | % 29
  gis''4-- gis''2-- gis''4-- | % 30
  fis''4--^\markup { \italic "rit." } fis''2-- fis''4-- \breathe | % 31
  fis''4--\!\mp fis''2-- fis''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key fis \major \tempo "Alla marcia" 4 = 106 \mark \default r8 cis''8-.\mf r8 cis''8-. | % 1
  r8 dis''8-. r8 dis''8-. | % 2
  r8 dis''8-. r8 dis''8-. | % 3
  r8 eis''8-. r8 eis''8-. | % 4
  r8 fis''8-. r8 fis''8-. | % 5
  r8 dis''8-. r8 dis''8-. | % 6
  r8 eis''8-. r8 eis''8-. | % 7
  r8 fis''8-. r8 fis''8-. | % 8
  \break
  \key b \major \mark \default R1*2/4 | % 9
  R1*2/4 | % 10
  R1*2/4 | % 11
  R1*2/4 | % 12
  R1*2/4 | % 13
  R1*2/4 | % 14
  R1*2/4 | % 15
  R1*2/4 | % 16
  \break
  \key fis \major \tempo "Più mosso" 4 = 114 \mark \default cis''4\f cis''4 | % 17
  dis''4 fis''4 | % 18
  fis''4 fis''4 | % 19
  fis''4 dis''4 | % 20
  fis''4\< fis''4 | % 21
  cis''4 cis''4 | % 22
  fis''4 dis''4 | % 23
  eis''4\! eis''4 | % 24
  \break
  \mark \default r8 cis''8-.\ff r8 cis''8-. | % 25
  r8 cis''8-. r8 cis''8-. | % 26
  r8 dis''8-. r8 dis''8-. | % 27
  r8 dis''8-. r8 dis''8-. | % 28
  r8 dis''8-.\> r8 dis''8-. | % 29
  r8 dis''8-. r8 dis''8-. | % 30
  r8 eis''8-.^\markup { \italic "rit." } r8 eis''8-. | % 31
  r8 fis''8-.\!\mp r8 fis''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Short notes, bright sound: do not let the tempo drag.  This piece uses triplets: three notes in the space of two: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Vivace" 4 = 108 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key b \minor \mark \default r4 fis''4-.\mp r4 fis''4-. | % 9
  r4 fis''4-. r4 fis''4-. | % 10
  r4 g''4-. r4 g''4-. | % 11
  r4 fis''4-. r4 fis''4-. | % 12
  r4 d''4-.\< r4 d''4-. | % 13
  r4 e''4-. r4 e''4-. | % 14
  r4 d''4-. r4 d''4-. | % 15
  r4 d''4-.\! r4 d''4-. | % 16
  \break
  \key d \major \mark \default fis''2--\mf d''2-- | % 17
  e''4 e''4 e''2-- | % 18
  e''2-- cis''4 e''4 | % 19
  cis''4 cis''4 cis''4 e''4 \breathe | % 20
  fis''1--\< | % 21
  d''4 d''4 d''4 fis''4 | % 22
  g''4 g''4 g''2-- | % 23
  cis''2--\! cis''4 cis''4 | % 24
  \break
  \mark \default a'1--\f \breathe | % 25
  a'1-- | % 26
  b'1-- | % 27
  b'1-- | % 28
  b'1--\> | % 29
  b'1-- \breathe | % 30
  cis''1--^\markup { \italic "rit." } | % 31
  d''1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \major \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default g''2.--\mp | % 9
  g''2.-- | % 10
  g''2.-- | % 11
  fis''2.-- \breathe | % 12
  g''2.--\< | % 13
  g''2.-- | % 14
  e''2.-- | % 15
  d''2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default d'4\mf d'8 d'4 d'8 | % 17
  e'4 d'4. fis'8 | % 18
  e'4 d'8 e'16 d'16 d'4 | % 19
  d'2. \breathe | % 20
  d'2\< fis'4 | % 21
  e'4 d'4 d'4 | % 22
  e'2. | % 23
  fis'4\! a'4 c''8 d''8 \breathe | % 24
  \break
  \mark \default b''2.--\f | % 25
  b''2.-- | % 26
  c'''2.-- | % 27
  a''2.-- \breathe | % 28
  b''2.--\> | % 29
  b''2.-- | % 30
  a''2.--^\markup { \italic "rit." } | % 31
  b''2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key gis \minor \tempo "Allegro" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  gis''4. fis''8-. dis''4-. fis''4-. | % 5
  gis''4. b''8-. ais''2 | % 6
  ais''4-. gis''8.-. fis''16-. e''2 \breathe | % 7
  fisis''2 gis''8-. b''8-. ais''4-. | % 8
  \break
  \mark \default gis''8-.\mp e''4-. dis''4-. dis''4-. cis''8-. | % 9
  cis''4. cis''8-. cis''4-. cis''4-. \breathe | % 10
  cis''8-. e''4-. fis''4-. e''4-. fis''8-. | % 11
  fisis''8-. ais''8-. b''4-. cis'''2 | % 12
  gis''4.\< fis''8-. dis''4-. fis''4-. \breathe | % 13
  gis''4. b''8-. ais''2 | % 14
  ais''4-. gis''8.-. fis''16-. e''2 | % 15
  fisis''2\! gis''8-. b''8-. ais''4-. | % 16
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
  \mark \default b'4--\f b'2-- b'4-- | % 25
  cis''4-- cis''2-- cis''4-- | % 26
  ais'4-- ais'2-- ais'4-- \breathe | % 27
  ais'4-- ais'2-- ais'4-- | % 28
  b'4--\> b'2-- b'4-- | % 29
  cis''4-- cis''2-- cis''4-- \breathe | % 30
  ais'4--^\markup { \italic "rit." } ais'2-- ais'4-- | % 31
  b'4--\!\mp b'2-- b'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Keep the accompaniment short and soft so the tune floats on top.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Tempo di valse" 4 = 108 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key c \major \mark \default c''4\mf c''4 c''4 | % 9
  g''4 e''4 e''4 | % 10
  f''4 f''4 d''4 | % 11
  c''4 c''4 c''4 | % 12
  c''4\< c''4 c''4 | % 13
  c''4 c''4 f''4 \breathe | % 14
  g''4 g''4 g''4 | % 15
  e''4\! e''4 e''4 | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 116 \mark \default c''4\f c''4 c''4 | % 17
  d''4 d''4 d''4 | % 18
  e''4 e''4 e''4 | % 19
  c''4 c''4 c''4 \breathe | % 20
  c''4\< c''4 c''4 | % 21
  c''4 f''4 f''4 | % 22
  g''4 g''4 g''4 | % 23
  e''4\! e''4 e''4 | % 24
  \break
  \mark \default e''2\mf e''4 | % 25
  f''4 f''2 \breathe | % 26
  f''2 f''4 | % 27
  f''4 f''2 | % 28
  f''2\> f''4 | % 29
  g''2 g''4 | % 30
  g''2^\markup { \italic "rit." } g''4 | % 31
  a''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. The last section moves up a step: read the new key signature before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Driving rock" 4 = 120 \mark \default r4 eis''4->\mf r4 eis''4-> | % 1
  r4 dis''4-> r4 dis''4-> | % 2
  r4 dis''4-> r4 dis''4-> | % 3
  r4 bis'4-> r4 bis'8-> bis'8-> | % 4
  r4 cis''4-> r4 cis''4-> | % 5
  r4 dis''4-> r4 dis''4-> | % 6
  r4 bis'4-> r4 bis'4-> | % 7
  r4 cis''4-> r4 cis''8-> cis''8-> | % 8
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
  \mark \default eis''2--\f cis''2-- | % 17
  dis''1-- | % 18
  dis''2-- bis'4 dis''4 | % 19
  bis'4 bis'4 dis''2-- | % 20
  eis''1--\< \breathe | % 21
  cis''2-- eis''4 eis''4 | % 22
  fis''4 fis''4 fis''2-- | % 23
  bis'2--\! bis'4 bis'4 | % 24
  \break
  \key ees \major \mark \default r4 c''4->\ff r4 c''4-> | % 25
  r4 c''4-> r4 c''4-> | % 26
  r4 d''4-> r4 d''4-> | % 27
  r4 f''4-> r4 f''8-> f''8-> | % 28
  r4 ees''4->\> r4 ees''4-> | % 29
  r4 f''4-> r4 f''4-> | % 30
  r4 f''4->^\markup { \italic "rit." } r4 f''4-> | % 31
  r4 g''4->\!\mp r4 g''8-> g''8-> | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \major \tempo "Adagio" 4 = 50 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key b \minor \mark \default r4 fis''4-.\p fis''4-. | % 9
  r4 fis''4-. fis''4-. | % 10
  r4 g''4-. g''4-. | % 11
  r4 e''4-. e''4-. | % 12
  r4 d''4-.\< d''4-. | % 13
  r4 d''4-. d''4-. | % 14
  r4 e''4-. e''4-. | % 15
  r4 d''4-.\! d''4-. | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 54 \mark \default fis''4\mp d''4 d''4 | % 17
  e''4 cis''4 cis''4 \breathe | % 18
  e''4 cis''4 cis''4 | % 19
  cis''4 cis''4 e''4 | % 20
  fis''4\< d''4 d''4 \breathe | % 21
  d''4 d''4 fis''4 | % 22
  g''4 e''4 e''4 | % 23
  cis''4\! cis''4 cis''4 | % 24
  \break
  \mark \default r4 g''2--\p | % 25
  r4 fis''2-- | % 26
  r4 fis''2-- | % 27
  r4 g''2-- | % 28
  r4 fis''2--\> | % 29
  r4 e''2-- | % 30
  r4 e''2--^\markup { \italic "rit." } | % 31
  r4 fis''2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \major \tempo "Moderato" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default b''2.--\mp | % 9
  b''2.-- | % 10
  c'''2.-- | % 11
  a''2.-- \breathe | % 12
  b''2.--\< | % 13
  g''2.-- | % 14
  g''2.-- | % 15
  fis''2.--\! \breathe | % 16
  \break
  \mark \default d'4\mf e'4. fis'8 | % 17
  g'2. | % 18
  g'8 a'4 g'4 fis'8 | % 19
  fis'4 d'2 \breathe | % 20
  d'4\< fis'8 g'4 a'8 | % 21
  g'8 b'4 a'4 g'8 | % 22
  g'4 a'2 | % 23
  a'4\! c''8. c''16 d''4 \breathe | % 24
  \break
  \mark \default d''2.--\f | % 25
  e''2.-- | % 26
  e''2.-- | % 27
  d''2.-- \breathe | % 28
  b'2.--\> | % 29
  b'2.-- | % 30
  d''2.--^\markup { \italic "rit." } | % 31
  d''2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Allegretto" 4 = 116 \mark \default g''4--\mf g''2-- g''4-- | % 1
  a''4-- a''2-- a''4-- | % 2
  a''4-- a''2-- a''4-- | % 3
  b''4-- b''2-- b''4-- | % 4
  c'''4-- c'''2-- \breathe c'''4-- | % 5
  a''4-- a''2-- a''4-- | % 6
  b''4-- b''2-- b''4-- | % 7
  c'''4-- c'''2-- c'''4-- | % 8
  \break
  \key e \major \mark \default e''2--\mp e''2-- | % 9
  fis''1-- \breathe | % 10
  fis''2-- fis''4 fis''4 | % 11
  e''4 e''4 e''2-- | % 12
  dis''1--\< | % 13
  e''2-- e''4 e''4 | % 14
  e''4 cis''4 cis''2-- \breathe | % 15
  e''2--\! e''4 e''4 | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 125 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default b'1--\f | % 25
  c''1-- | % 26
  c''1-- | % 27
  c''1-- | % 28
  c''1--\> \breathe | % 29
  d''1-- | % 30
  d''1--^\markup { \italic "rit." } | % 31
  e''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ais \minor \tempo "Allegro" 4 = 84 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  eis''4. fis''8-. eis''4-. gis''4-. | % 5
  fis''2 ais''2 | % 6
  ais''4-. bis''2. | % 7
  bis''4-. ais''4-. cis'''2 \breathe | % 8
  \break
  \mark \default cis''2\mp ais'4-. fis'4-. | % 9
  fis'8.-. ais'16-. gis'4-. fis'2 | % 10
  fis'4-. dis'4-. fis'8-. gis'16-. ais'16-. gis'4-. | % 11
  gisis'8-. ais'8-. bis'4-. dis''2 \breathe | % 12
  eis'4.\< fis'8-. eis'4-. gis'4-. | % 13
  fis'2 ais'2 | % 14
  ais'4-. bis'2. | % 15
  bis'4-.\! ais'4-. cis''2 | % 16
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
  \mark \default cis''4--\f cis''2-- cis''4-- | % 25
  fis''4-- fis''2-- fis''4-- | % 26
  fis''4-- fis''2-- fis''4-- | % 27
  eis''4-- eis''2-- \breathe eis''4-- | % 28
  eis''4--\> eis''2-- eis''4-- | % 29
  fis''4-- fis''2-- fis''4-- | % 30
  eis''4--^\markup { \italic "rit." } eis''2-- eis''4-- \breathe | % 31
  eis''4--\!\mp eis''2-- eis''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Play the off-beats lightly so the groove bounces.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 100 \mark \default r4 bes''4-.\mf r4 bes''4-. | % 1
  bes''4.-- bes''8-. r2 | % 2
  r4 bes''4-. r4 bes''4-. | % 3
  a''4.-- a''8-. r2 | % 4
  r4 bes''4-. r4 bes''4-. | % 5
  bes''4.-- bes''8-. r2 | % 6
  r4 a''4-. r4 a''4-. | % 7
  bes''4.-- bes''8-. r2 | % 8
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
  \key bes \major \tempo "Più mosso" 4 = 108 \mark \default r4 d''4-.\f r4 d''4-. | % 17
  d''4.-- d''8-. r2 | % 18
  r4 f''4-. r4 f''4-. | % 19
  ees''4.-- ees''8-. r2 | % 20
  r4 d''4-.\< r4 d''4-. | % 21
  ees''4.-- ees''8-. r2 | % 22
  r4 ees''4-. r4 ees''4-. | % 23
  f''4.--\! f''8-. r2 | % 24
  \break
  \mark \default f''4\mf f''4 d''4 d''4 | % 25
  d''4 d''4 d''2-- | % 26
  ees''2-- g''4 g''4 | % 27
  ees''4 ees''4 f''4 f''4 | % 28
  d''1--\> \breathe | % 29
  c''2-- c''4 ees''4 | % 30
  c''4^\markup { \italic "rit." } c''4 c''2-- | % 31
  d''2--\!\mp d''4 d''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  This piece uses seventh chords, so listen for the tension and release: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \minor \tempo "Waltz" 4 = 104 \mark \default r4 g''4-.\mp g''4-. | % 1
  r4 g''4-. g''4-. | % 2
  r4 g''4-. g''4-. | % 3
  r4 g''4-. g''4-. | % 4
  r4 fis''4-. fis''4-. | % 5
  r4 g''4-. g''4-. | % 6
  r4 fis''4-. fis''4-. | % 7
  r4 g''4-. g''4-. | % 8
  \break
  \key c \minor \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \key g \minor \mark \default fis''4\f fis''4 fis''4 | % 17
  g''4 g''4 g''4 | % 18
  c''4 f''4 f''4 | % 19
  d''4 d''4 f''4 | % 20
  f''4\< f''4 f''4 | % 21
  fis''4 fis''4 d''4 \breathe | % 22
  g''4 g''4 g''4 | % 23
  fis''4\! fis''4 fis''4 | % 24
  \break
  \mark \default g''2\mf g''4 | % 25
  a''2. | % 26
  c'''2 c'''4 | % 27
  bes''2. \breathe | % 28
  bes''2\> bes''4 | % 29
  a''2 a''4 | % 30
  c'''2^\markup { \italic "rit." } c'''4 | % 31
  bes''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 e''4-.\mp r4 e''4-. | % 9
  r4 f''4-. r4 f''4-. | % 10
  r4 g''4-. r4 g''4-. | % 11
  r4 g''4-. r4 g''4-. | % 12
  r4 f''4-.\< r4 f''4-. | % 13
  r4 f''4-. r4 f''4-. | % 14
  r4 e''4-. r4 e''4-. | % 15
  r4 e''4-.\! r4 e''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default e''2.\mf f''4 | % 17
  f''2. d''4 | % 18
  d''2. \breathe e''4 | % 19
  e''4 g''4 a''2 | % 20
  a''4\< g''8. g''16 a''2 | % 21
  a''4 b''8. a''16 g''2 \breathe | % 22
  gis''4 f''8 e''4 gis''8 a''4 | % 23
  b''4\! a''4 b''8 a''8 c'''4 | % 24
  \break
  \mark \default a'4--\f a'2-- \breathe a'4-- | % 25
  a'4-- a'2-- a'4-- | % 26
  b'4-- b'2-- b'4-- | % 27
  c''4-- c''2-- \breathe c''4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  d''4-- d''2-- d''4-- | % 30
  b'4--^\markup { \italic "rit." } b'2-- \breathe b'4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \major \tempo "Allegretto" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  f''4. d''8-. f''4-. d''4-. | % 5
  d''4-. e''4-. d''8-. e''16-. f''16-. g''4-. | % 6
  f''8-. g''4-. e''8-. g''2 | % 7
  g''4-. a''4-. c'''4. c'''8-. \breathe | % 8
  \break
  \mark \default c'''2\mp bes''2 | % 9
  \tuplet 3/2 { a''8-. f''8-. e''8-. } d''4-. f''2 | % 10
  f''4. a''8-. bes''2 | % 11
  c'''4-. c'''8-. bes''16-. c'''16-. d'''2 \breathe | % 12
  f''4.\< d''8-. f''4-. d''4-. | % 13
  d''4-. e''4-. d''8-. e''16-. f''16-. g''4-. | % 14
  f''8-. g''4-. e''8-. g''2 | % 15
  g''4-.\! a''4-. c'''4. c'''8-. | % 16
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
  \mark \default f''4--\f f''2-- f''4-- | % 25
  f''4-- f''2-- f''4-- | % 26
  f''4-- f''2-- f''4-- | % 27
  e''4-- e''2-- \breathe e''4-- | % 28
  f''4--\> f''2-- f''4-- | % 29
  d''4-- d''2-- d''4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  c''4--\!\mp c''2-- \breathe c''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Andante" 4 = 76 \mark \default d''2--\p d''2-- | % 1
  d''2-- d''2-- | % 2
  cis''2-- cis''2-- \breathe | % 3
  d''2-- d''2-- | % 4
  d''2-- d''2-- | % 5
  d''2-- d''2-- \breathe | % 6
  cis''2-- cis''2-- | % 7
  d''2-- d''2-- | % 8
  \break
  \key f \major \mark \default c''4\mp c''4 c''4 c''4 \breathe | % 9
  c''1-- | % 10
  d''2-- d''4 g''4 | % 11
  g''4 e''4 g''2-- \breathe | % 12
  f''2--\< f''4 f''4 | % 13
  d''4 d''4 d''4 f''4 | % 14
  f''4 f''4 f''2-- \breathe | % 15
  f''2--\! f''4 f''4 | % 16
  \break
  \key d \minor \tempo "Più mosso" 4 = 82 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default a''2.\mf a''4 | % 25
  g''4 g''4 g''2 | % 26
  f''2. f''4 | % 27
  f''4 f''4 f''2 \breathe | % 28
  g''2.\> g''4 | % 29
  g''2. g''4 | % 30
  g''2.^\markup { \italic "rit." } g''4 | % 31
  f''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Allegro moderato" 4 = 112 \mark \default f''4--\mf f''2-- f''4-- | % 1
  f''4-- f''2-- f''4-- | % 2
  e''4-- e''2-- e''4-- | % 3
  e''4-- e''2-- e''4-- | % 4
  f''4-- f''2-- \breathe f''4-- | % 5
  f''4-- f''2-- f''4-- | % 6
  e''4-- e''2-- e''4-- | % 7
  f''4-- f''2-- f''4-- | % 8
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
  \key f \minor \mark \default f''4-- f''2-- f''4-- | % 17
  f''4-- f''2-- f''4-- | % 18
  g''4-- g''2-- g''4-- | % 19
  aes''4-- aes''2-- aes''4-- | % 20
  aes''4--\< aes''2-- \breathe aes''4-- | % 21
  bes''4-- bes''2-- bes''4-- | % 22
  aes''4-- aes''2-- aes''4-- | % 23
  c'''4--\! c'''2-- c'''4-- | % 24
  \break
  \mark \default e''2--\f e''2-- \breathe | % 25
  e''1-- | % 26
  f''2-- f''4 f''4 | % 27
  f''4 f''4 des''2-- | % 28
  f''1--\> | % 29
  g''2-- \breathe g''4 ees''4 | % 30
  e''4^\markup { \italic "rit." } e''4 e''2-- | % 31
  c''2--\!\mp c''4 c''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "The dotted rhythms bounce: play the short note short and light.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key ees \major \tempo "Allegretto" 4. = 40 \mark \default r8 g''8-.\mf g''8-. r8 g''8-. g''8-. r2. | % 1
  r8 g''8-. g''8-. r8 g''8-. g''8-. r2. | % 2
  r8 f''8-. f''8-. r8 f''8-. f''8-. r2. | % 3
  r8 d''8-. d''8-. r8 d''8-. d''8-. r2. | % 4
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. r2. | % 5
  r8 d''8-. d''8-. r8 d''8-. d''8-. r2. | % 6
  r8 d''8-. d''8-. r8 d''8-. d''8-. r2. | % 7
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. r2. | % 8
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
  \key ees \major \tempo "Più mosso" 4. = 43 \mark \default g''4\f g''4 g''4 ees''4 ees''4 ees''4 | % 17
  g''4 g''4 ees''4 g''4 g''4 g''4 \breathe | % 18
  f''4 f''4 d''4 d''4 d''4 d''4 | % 19
  f''4 f''4 d''4 f''4 f''4 f''4 \breathe | % 20
  g''4\< g''4 ees''4 ees''4 ees''4 ees''4 | % 21
  c''4 c''4 ees''4 c''4 c''4 c''4 \breathe | % 22
  c''4 c''4 c''4 c''4 c''4 c''4 | % 23
  d''4\! d''4 d''4 d''4 d''4 d''4 | % 24
  \break
  \mark \default r8 aes''8-.\mf aes''8-. r8 aes''8-. aes''8-. r2. | % 25
  r8 aes''8-. aes''8-. r8 aes''8-. aes''8-. r2. | % 26
  r8 g''8-. g''8-. r8 g''8-. g''8-. r2. | % 27
  r8 aes''8-. aes''8-. r8 aes''8-. aes''8-. r2. | % 28
  r8 g''8-.\> g''8-. r8 g''8-. g''8-. r2. | % 29
  r8 f''8-. f''8-. r8 f''8-. f''8-. r2. | % 30
  r8 f''8-.^\markup { \italic "rit." } f''8-. r8 f''8-. f''8-. r2. | % 31
  r8 g''8-.\!\mp g''8-. r8 g''8-. g''8-. r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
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
  \mark \default ees''16\mf ees''16 c''8 ees''4 c''2 | % 17
  c''2 d''2 | % 18
  d''8 f''4 g''8 aes''2 \breathe | % 19
  bes''8 c'''4 c'''4 c'''4 c'''8 | % 20
  c'''2.\< c'''4 | % 21
  c'''2 aes''4. g''8 \breathe | % 22
  g''4 f''4 g''4 ees''4 | % 23
  d''2\! \tuplet 3/2 { d''4 c''8 } ees''4 | % 24
  \break
  \mark \default g'4--\f g'2-- g'4-- \breathe | % 25
  aes'4-- aes'2-- aes'4-- | % 26
  bes'4-- bes'2-- bes'4-- | % 27
  bes'4-- bes'2-- bes'4-- \breathe | % 28
  c''4--\> c''2-- c''4-- | % 29
  c''4-- c''2-- c''4-- | % 30
  d''4--^\markup { \italic "rit." } d''2-- d''4-- \breathe | % 31
  ees''4--\!\mp ees''2-- ees''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key dis \minor \tempo "Moderato waltz" 4 = 132 \mark \default r4 ais'4-.\mp ais'4-. | % 1
  r4 b'4-. b'4-. | % 2
  r4 b'4-. b'4-. | % 3
  r4 ais'4-. ais'4-. | % 4
  r4 ais'4-. ais'4-. | % 5
  r4 b'4-. b'4-. | % 6
  r4 cisis''4-. cisis''4-. | % 7
  r4 dis''4-. dis''4-. | % 8
  \break
  \key b \major \mark \default fis''4\mf fis''4 fis''4 | % 9
  dis''4 dis''4 dis''4 | % 10
  e''4 e''4 e''4 | % 11
  fis''4 fis''4 fis''4 | % 12
  fis''4\< fis''4 fis''4 | % 13
  e''4 e''4 e''4 \breathe | % 14
  e''4 e''4 e''4 | % 15
  dis''4\! dis''4 dis''4 | % 16
  \break
  \key dis \minor \tempo "Più mosso" 4 = 142 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default cisis''4 cisis''4 cisis''4 | % 25
  cisis''4 cisis''4 cisis''4 | % 26
  dis''4 dis''4 dis''4 | % 27
  dis''4 dis''4 dis''4 | % 28
  dis''4\> dis''4 dis''4 | % 29
  eis''4 eis''4 eis''4 | % 30
  cisis''4^\markup { \italic "rit." } cisis''4 cisis''4 | % 31
  fis''4\!\mp fis''4 fis''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  d''4-. d''8-. d''4-. ees''4. | % 5
  f''8-. ees''16-. f''16-. g''4-. f''2 | % 6
  g''4-. bes''4-. c'''8.-. a''16-. f''4-. | % 7
  ees''8-. d''16-. f''16-. ees''4-. d''2 \breathe | % 8
  \break
  \mark \default d''4-.\mp ees''4-. d''8-. ees''16-. d''16-. f''4-. | % 9
  f''8-. a''4-. bes''8-. g''2 | % 10
  g''8-. f''4-. ees''8-. ees''2 | % 11
  ees''4-. d''8-. ees''8-. d''4-. d''4-. \breathe | % 12
  d''4-.\< d''8-. d''4-. ees''4. | % 13
  f''8-. ees''16-. f''16-. g''4-. f''2 | % 14
  g''4-. bes''4-. c'''8.-. a''16-. f''4-. | % 15
  ees''8-.\! d''16-. f''16-. ees''4-. d''2 | % 16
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
  \mark \default d''4--\f d''2-- d''4-- | % 25
  c''4-- c''2-- c''4-- | % 26
  bes'4-- bes'2-- bes'4-- | % 27
  bes'4-- bes'2-- \breathe bes'4-- | % 28
  bes'4--\> bes'2-- bes'4-- | % 29
  bes'4-- bes'2-- bes'4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  d''4--\!\mp d''2-- \breathe d''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \minor \tempo "Maestoso" 2 = 50 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default g''2--\mp ees''2-- | % 9
  fis''4 fis''4 fis''2-- | % 10
  fis''2-- d''4 d''4 | % 11
  d''4 g''4 g''4 g''4 \breathe | % 12
  g''1--\< | % 13
  g''2-- g''4 g''4 | % 14
  g''4 g''4 g''2-- | % 15
  fis''2--\! fis''4 fis''4 \breathe | % 16
  \break
  \key g \minor \tempo "Più mosso" 2 = 54 \mark \default d''2--\f d''2-- | % 17
  c''4 c''4 c''2-- | % 18
  f''2-- d''4 d''4 | % 19
  g''4 ees''4 ees''4 ees''4 | % 20
  c''1--\< \breathe | % 21
  d''4 c''4 c''4 c''4 | % 22
  g''4 g''4 ees''2-- | % 23
  fis''2--\! fis''4 fis''4 | % 24
  \break
  \mark \default r4 bes''4-.\ff r4 bes''4-. | % 25
  r4 bes''4-. r4 bes''4-. | % 26
  r4 a''4-. r4 a''4-. | % 27
  r4 a''4-. r4 a''4-. | % 28
  r4 g''4-.\> r4 g''4-. | % 29
  r4 a''4-. r4 a''4-. | % 30
  r4 c'''4-.^\markup { \italic "rit." } r4 c'''4-. | % 31
  r4 bes''4-.\!\mp r4 bes''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses sixteenth-note runs: keep the fingers even and the tempo steady: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Adagio" 4 = 60 \mark \default c''2--\p c''2-- | % 1
  c''2-- c''2-- | % 2
  des''2-- \breathe des''2-- | % 3
  des''2-- des''2-- | % 4
  c''2-- c''2-- \breathe | % 5
  c''2-- c''2-- | % 6
  bes'2-- bes'2-- | % 7
  c''2-- \breathe c''2-- | % 8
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
  \key aes \major \mark \default ees''1--\f | % 17
  ees''1-- | % 18
  ees''1-- \breathe | % 19
  ees''1-- | % 20
  ees''1--\< | % 21
  des''1-- \breathe | % 22
  des''1-- | % 23
  bes'1--\! | % 24
  \break
  \mark \default ees''4\mf ees''4 c''4 c''4 \breathe | % 25
  ees''4 ees''4 ees''2-- | % 26
  g''2-- ees''4 ees''4 | % 27
  des''4 des''4 des''4 des''4 \breathe | % 28
  c''1--\> | % 29
  f''2-- f''4 f''4 | % 30
  g''4^\markup { \italic "rit." } g''4 g''2-- \breathe | % 31
  c''2--\!\mp c''4 c''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key cis \major \tempo "Moderato" 4 = 58 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default eis''1~--\mp eis''4 | % 9
  ais''1~-- ais''4 \breathe | % 10
  ais''1~-- ais''4 | % 11
  gis''1~-- gis''4 \breathe | % 12
  gis''1~--\< gis''4 | % 13
  ais''1~-- ais''4 \breathe | % 14
  ais''1~-- ais''4 | % 15
  gis''1~--\! gis''4 \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default eis''2\mf eis''4 fis''2 | % 17
  fis''4. fis''8 eis''4 eis''4 cis''4 \breathe | % 18
  cis''8 dis''4 eis''8 gis''4 fis''2 | % 19
  gis''4 fis''4 ais''4 fis''4 ais''4 \breathe | % 20
  gis''8\< eis''8 dis''4 cis''4 dis''2 | % 21
  cis''2 eis''2. \breathe | % 22
  fis''4 dis''4 dis''4 cis''2 | % 23
  dis''4.\! cis''8 cis''4 cis''2 \breathe | % 24
  \break
  \mark \default eis''1~--\f eis''4 | % 25
  fis''1~-- fis''4 \breathe | % 26
  eis''1~-- eis''4 | % 27
  gis''1~-- gis''4 \breathe | % 28
  gis''1~--\> gis''4 | % 29
  ais''1~-- ais''4 \breathe | % 30
  gis''1~--^\markup { \italic "rit." } gis''4 | % 31
  gis''1~--\!\mp gis''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 94 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  f''2 e''4-. f''4-. | % 5
  e''4-. f''4-. g''8.-. a''16-. bes''4-. | % 6
  bes''4-. c'''8-. bes''4-. a''8-. bes''4-. | % 7
  c'''8-. bes''16-. g''16-. f''8-. d''16-. d''16-. d''2 \breathe | % 8
  \break
  \mark \default f''2.\mp e''4-. | % 9
  \tuplet 3/2 { e''8-. f''8-. d''8-. } e''4-. f''2 | % 10
  f''4-. \tuplet 3/2 { d''4-. f''8-. } g''4-. bes''4-. | % 11
  c'''4. d'''8-. d'''4-. c'''4-. \breathe | % 12
  f''2\< e''4-. f''4-. | % 13
  e''4-. f''4-. g''8.-. a''16-. bes''4-. | % 14
  bes''4-. c'''8-. bes''4-. a''8-. bes''4-. | % 15
  c'''8-.\! bes''16-. g''16-. f''8-. d''16-. d''16-. d''2 | % 16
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
  \mark \default a''4--\f a''2-- a''4-- | % 25
  g''4-- g''2-- g''4-- | % 26
  f''4-- f''2-- f''4-- | % 27
  e''4-- e''2-- \breathe e''4-- | % 28
  f''4--\> f''2-- f''4-- | % 29
  d''4-- d''2-- d''4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  c''4--\!\mp c''2-- \breathe c''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Adagio" 4 = 52 \mark \default c''2--\pp c''4-- | % 1
  a'2-- a'4-- | % 2
  b'2-- \breathe b'4-- | % 3
  c''2-- c''4-- | % 4
  c''2-- c''4-- | % 5
  a'2-- \breathe a'4-- | % 6
  b'2-- b'4-- | % 7
  c''2-- c''4-- | % 8
  \break
  \key g \major \mark \default d''4\p d''4 d''4 \breathe | % 9
  c''4 c''4 c''4 | % 10
  e''4 e''4 e''4 | % 11
  fis''4 fis''4 fis''4 \breathe | % 12
  g''4\< g''4 g''4 | % 13
  g''4 g''4 g''4 | % 14
  g''4 g''4 g''4 \breathe | % 15
  g''4\! g''4 g''4 | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 56 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default d''4 d''4 d''4 | % 25
  c''4 c''4 c''4 | % 26
  d''4 d''4 d''4 \breathe | % 27
  d''4 d''4 d''4 | % 28
  c''4\> c''4 e''4 | % 29
  d''4 d''4 f''4 \breathe | % 30
  d''4^\markup { \italic "rit." } d''4 d''4 | % 31
  e''4\!\mp e''4 e''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Keep the accompaniment short and soft so the tune floats on top.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \major \tempo "Tempo di valse" 4 = 120 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ees''4\mf ees''4 ees''4 | % 9
  g''4 ees''4 g''4 | % 10
  c''4 c''4 f''4 | % 11
  f''4 d''4 f''4 | % 12
  ees''4\< ees''4 ees''4 | % 13
  c''4 c''4 ees''4 \breathe | % 14
  f''4 f''4 f''4 | % 15
  d''4\! d''4 d''4 | % 16
  \break
  \key ees \major \mark \default ees''4\f ees''4 ees''4 | % 17
  g''4 ees''4 g''4 | % 18
  d''4 d''4 f''4 | % 19
  ees''4 g''4 ees''4 \breathe | % 20
  f''4\< f''4 d''4 | % 21
  g''4 ees''4 ees''4 | % 22
  f''4 f''4 f''4 | % 23
  d''4\! d''4 d''4 | % 24
  \break
  \mark \default d''4\mf d''4 d''4 | % 25
  aes''4 aes''4 aes''4 \breathe | % 26
  g''4 g''4 g''4 | % 27
  g''4 g''4 g''4 | % 28
  aes''4\> aes''4 aes''4 | % 29
  aes''4 aes''4 aes''4 | % 30
  f''2^\markup { \italic "rit." } f''4 | % 31
  g''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 88 \mark \default r4 c''4-.\mf r4 c''4-. | % 1
  r4 b'4-. r4 b'4-. | % 2
  r4 c''4-. r4 c''4-. | % 3
  r4 b'4-. r4 b'4-. | % 4
  r4 c''4-. r4 c''4-. | % 5
  r4 c''4-. r4 c''4-. | % 6
  r4 b'4-. r4 b'4-. | % 7
  r4 c''4-. r4 c''4-. | % 8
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
  \time 4/4 \key c \minor \tempo "Più mosso" 4 = 95 \mark \default ees''1-- | % 17
  f''1-- | % 18
  g''1-- | % 19
  aes''1-- \breathe | % 20
  g''1--\< | % 21
  g''1-- | % 22
  f''1-- | % 23
  d''1--\! \breathe | % 24
  \break
  \mark \default d''4\f d''4 f''4 f''4 | % 25
  ees''4 ees''4 ees''2-- | % 26
  d''2-- d''4 d''4 | % 27
  d''4 d''4 d''4 d''4 \breathe | % 28
  c''1--\> | % 29
  d''2-- f''4 f''4 | % 30
  f''4^\markup { \italic "rit." } f''4 f''2-- | % 31
  ees''2--\!\mp ees''4 ees''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key cis \major \tempo "Andante" 4 = 76 \mark \default R1*3/4 | % 1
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
  cis''2.-- | % 11
  bis'2.-- \breathe | % 12
  ais'2.--\< | % 13
  cis''2.-- | % 14
  cis''2.-- | % 15
  bis'2.--\! \breathe | % 16
  \break
  \mark \default cis'4\mf dis'4 eis'4 | % 17
  \tuplet 3/2 { dis'4 eis'8 } dis'4 eis'4 | % 18
  eis'8 eis'4 eis'4 dis'8 | % 19
  eis'2 fis'4 \breathe | % 20
  fis'2.\< | % 21
  eis'4 gis'8 ais'16 bis'16 ais'4 | % 22
  ais'4 ais'8. cis''16 eis''4 | % 23
  dis''4\! eis''4. dis''8 \breathe | % 24
  \break
  \mark \default eis''2.--\f | % 25
  dis''2.-- | % 26
  cis''2.-- | % 27
  bis'2.-- \breathe | % 28
  ais'2.--\> | % 29
  gis'2.-- | % 30
  gis'2.--^\markup { \italic "rit." } | % 31
  gis'2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key g \major \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \key b \major \mark \default r4 dis''4-.\mp r4 dis''4-. r4 | % 9
  r4 cis''4-. r4 cis''4-. r4 | % 10
  r4 cis''4-. r4 cis''4-. r4 | % 11
  r4 dis''4-. r4 dis''4-. r4 | % 12
  r4 e''4-.\< r4 e''4-. r4 | % 13
  r4 dis''4-. r4 dis''4-. r4 | % 14
  r4 e''4-. r4 e''4-. r4 | % 15
  r4 dis''4-.\! r4 dis''4-. r4 | % 16
  \break
  \key g \major \tempo "Più mosso" 4 = 77 \mark \default d''4\f d''4 d''4 d''4 d''4 | % 17
  c''4 e''4 e''4 g''4 e''4 | % 18
  d''4 d''4 d''4 fis''4 d''4 \breathe | % 19
  d''4 d''4 g''4 d''4 d''4 | % 20
  fis''4\< fis''4 fis''4 d''4 fis''4 | % 21
  g''4 g''4 g''4 g''4 g''4 \breathe | % 22
  c''4 c''4 e''4 e''4 e''4 | % 23
  fis''4\! fis''4 fis''4 fis''4 fis''4 | % 24
  \break
  \mark \default c''2\mf \breathe c''4 c''4 c''4 | % 25
  c''4 c''4 c''2 c''4 | % 26
  b'2 b'4 b'4 b'4 \breathe | % 27
  b'4 b'4 b'2 b'4 | % 28
  c''2\> c''4 c''4 c''4 | % 29
  c''2 \breathe c''4 c''4 c''4 | % 30
  d''1^\markup { \italic "rit." } d''4 | % 31
  d''1\!\mp \breathe d''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Moderato" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  aes''4-. g''8-. aes''4-. aes''8-. aes''4-. | % 5
  g''4-. ees''8-. f''8-. aes''4-. c'''4-. | % 6
  c'''8-. des'''4-. c'''4-. bes''4-. des'''8-. | % 7
  des'''8-. bes''16-. aes''16-. bes''8-. c'''16-. aes''16-. f''2 \breathe | % 8
  \break
  \mark \default \tuplet 3/2 { ees''8-.\mp des''8-. ees''8-. } f''4-. ees''2 | % 9
  ees''8-. des''4-. des''4-. ees''4-. f''8-. | % 10
  f''2 aes''2 | % 11
  aes''8-. bes''16-. c'''16-. des'''4-. ees'''2 \breathe | % 12
  aes''4-.\< g''8-. aes''4-. aes''8-. aes''4-. | % 13
  g''4-. ees''8-. f''8-. aes''4-. c'''4-. | % 14
  c'''8-. des'''4-. c'''4-. bes''4-. des'''8-. | % 15
  des'''8-.\! bes''16-. aes''16-. bes''8-. c'''16-. aes''16-. f''2 | % 16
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
  \mark \default ees''4--\f ees''2-- ees''4-- | % 25
  ees''4-- ees''2-- ees''4-- | % 26
  f''4-- f''2-- f''4-- | % 27
  f''4-- f''2-- \breathe f''4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  f''4-- f''2-- f''4-- | % 30
  ees''4--^\markup { \italic "rit." } ees''2-- ees''4-- | % 31
  c''4--\!\mp c''2-- \breathe c''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Rock" 4 = 118 \mark \default r4 f''4->\mf r4 f''4-> | % 1
  r4 e''4-> r4 e''4-> | % 2
  r4 e''4-> r4 e''4-> | % 3
  r4 f''4-> r4 f''8-> f''8-> | % 4
  r4 f''4-> r4 f''4-> | % 5
  r4 g''4-> r4 g''4-> | % 6
  r4 e''4-> r4 e''4-> | % 7
  r4 f''4-> r4 f''8-> f''8-> | % 8
  \break
  \key bes \major \mark \default f''2--\mp d''2-- | % 9
  c''1-- | % 10
  ees''2-- c''4 c''4 | % 11
  f''4 d''4 f''2-- | % 12
  f''1--\< \breathe | % 13
  f''2-- ees''4 ees''4 | % 14
  f''4 f''4 f''2-- | % 15
  d''2--\! d''4 d''4 | % 16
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
  \mark \default r4 a''4->\ff r4 a''4-> | % 25
  r4 bes''4-> r4 bes''4-> | % 26
  r4 bes''4-> r4 bes''4-> | % 27
  r4 bes''4-> r4 bes''8-> bes''8-> | % 28
  r4 a''4->\> r4 a''4-> | % 29
  r4 g''4-> r4 g''4-> | % 30
  r4 g''4->^\markup { \italic "rit." } r4 g''4-> | % 31
  r4 a''4->\!\mp r4 a''8-> a''8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses a chromatic note that leans into the dominant: watch the accidental: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key ais \minor \tempo "Andante" 4. = 36 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \mark \default cis''4\p cis''4 cis''4 cis''4 cis''4 cis''4 | % 9
  dis''4 dis''4 dis''4 bis'4 bis'4 bis'4 \breathe | % 10
  bis'4 bis'4 bis'4 bis'4 bis'4 bis'4 | % 11
  cis''4 cis''4 cis''4 eis''4 eis''4 eis''4 \breathe | % 12
  fis''4\< fis''4 fis''4 fis''4 fis''4 fis''4 | % 13
  dis''4 dis''4 dis''4 bis'4 bis'4 dis''4 \breathe | % 14
  eis''4 eis''4 eis''4 eis''4 eis''4 eis''4 | % 15
  eis''4\! eis''4 eis''4 eis''4 eis''4 eis''4 \breathe | % 16
  \break
  \mark \default cis''4\mp cis''4 cis''4 eis''4 eis''4 eis''4 | % 17
  eis''4 eis''4 eis''4 bis'4 bis'4 bis'4 \breathe | % 18
  eis''4 eis''4 eis''4 cis''4 cis''4 eis''4 | % 19
  dis''4 dis''4 dis''4 bis'4 bis'4 bis'4 \breathe | % 20
  fis''4\< fis''4 fis''4 dis''4 dis''4 fis''4 | % 21
  eis''4 eis''4 eis''4 eis''4 eis''4 eis''4 \breathe | % 22
  dis''4 dis''4 dis''4 dis''4 dis''4 fis''4 | % 23
  bis'4\! bis'4 bis'4 bis'4 bis'4 bis'4 | % 24
  \break
  \key c \minor \mark \default r4 g''2--\p g''2-- g''4-- | % 25
  r4 aes''2-- aes''2-- aes''4-- | % 26
  r4 g''2-- g''2-- g''4-- | % 27
  r4 f''2-- f''2-- f''4-- | % 28
  r4 ees''2--\> ees''2-- ees''4-- | % 29
  r4 d''2-- d''2-- d''4-- | % 30
  r4 f''2--^\markup { \italic "rit." } f''2-- f''4-- | % 31
  r4 ees''2--\!\mp ees''2-- ees''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes''4-.\mp r4 bes''4-. | % 9
  r4 bes''4-. r4 bes''4-. | % 10
  r4 bes''4-. r4 bes''4-. | % 11
  r4 a''4-. r4 a''4-. | % 12
  r4 bes''4-.\< r4 bes''4-. | % 13
  r4 bes''4-. r4 bes''4-. | % 14
  r4 bes''4-. r4 bes''4-. | % 15
  r4 a''4-.\! r4 a''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default f''2.\mf g''4 | % 17
  g''2 f''2 | % 18
  ees''8 c''16 bes'16 d''8 f''16 ees''16 f''2 \breathe | % 19
  f''4 a''8 g''8 ees''4 ees''4 | % 20
  f''16\< g''16 f''8 ees''4 c''2 | % 21
  d''4 bes'4 c''8 a'16 bes'16 d''4 \breathe | % 22
  ees''4 f''4 ees''8. d''16 c''4 | % 23
  c''4.\! a'8 bes'4 a'4 | % 24
  \break
  \mark \default d''4--\f d''2-- \breathe d''4-- | % 25
  g''4-- g''2-- g''4-- | % 26
  g''4-- g''2-- g''4-- | % 27
  f''4-- f''2-- \breathe f''4-- | % 28
  d''4--\> d''2-- d''4-- | % 29
  d''4-- d''2-- d''4-- | % 30
  f''4--^\markup { \italic "rit." } f''2-- \breathe f''4-- | % 31
  f''4--\!\mp f''2-- f''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \minor \tempo "Allegro" 4 = 100 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  aes''4-. aes''4-. bes''2 | % 5
  bes''4-. aes''4-. g''4-. aes''4-. | % 6
  g''2. f''4-. | % 7
  g''2 aes''4. c'''8-. \breathe | % 8
  \break
  \mark \default c''2\mp des''8-. bes'8-. aes'4-. | % 9
  bes'2 c''2 | % 10
  bes'4-. c''8-. bes'8-. des''4-. c''4-. | % 11
  \tuplet 3/2 { c''4-. des''8-. } f''4-. g''2 \breathe | % 12
  aes'4-.\< aes'4-. bes'2 | % 13
  bes'4-. aes'4-. g'4-. aes'4-. | % 14
  g'2. f'4-. | % 15
  g'2\! aes'4. c''8-. | % 16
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
  \mark \default f''4--\f f''2-- f''4-- | % 25
  f''4-- f''2-- f''4-- | % 26
  g''4-- g''2-- g''4-- | % 27
  g''4-- g''2-- g''4-- \breathe | % 28
  aes''4--\> aes''2-- aes''4-- | % 29
  des'''4-- des'''2-- des'''4-- | % 30
  c'''4--^\markup { \italic "rit." } c'''2-- c'''4-- | % 31
  c'''4--\!\mp c'''2-- c'''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key dis \minor \tempo "Allegretto" 4. = 66 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key fis \major \mark \default ais''4.\mp ais''4. | % 9
  gis''4. gis''4. | % 10
  gis''4. gis''4. | % 11
  fis''4. fis''4. | % 12
  fis''4.\< fis''4. \breathe | % 13
  gis''4. gis''4. | % 14
  ais''4. ais''4. | % 15
  ais''2.\! | % 16
  \break
  \key dis \minor \tempo "Più mosso" 4. = 71 \mark \default dis''4\f dis''4 dis''4 | % 17
  cisis''4 cisis''4 cisis''4 | % 18
  fis''4 fis''4 fis''4 \breathe | % 19
  dis''4 dis''4 dis''4 | % 20
  dis''4\< dis''4 dis''4 | % 21
  fis''4 fis''4 fis''4 | % 22
  dis''4 dis''4 dis''4 | % 23
  cisis''4\! cisis''4 cisis''4 | % 24
  \break
  \mark \default r8 gis''8-.\mf gis''8-. r8 gis''8-. gis''8-. | % 25
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. | % 26
  r8 fis''8-. fis''8-. r8 fis''8-. fis''8-. | % 27
  r8 gis''8-. gis''8-. r8 gis''8-. gis''8-. | % 28
  r8 fis''8-.\> fis''8-. r8 fis''8-. fis''8-. | % 29
  r8 gis''8-. gis''8-. r8 gis''8-. gis''8-. | % 30
  r8 gis''8-.^\markup { \italic "rit." } gis''8-. r8 gis''8-. gis''8-. | % 31
  r8 fis''8-.\!\mp fis''8-. r8 fis''8-. fis''8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Andante" 4 = 58 \mark \default ees''2--\p ees''2-- | % 1
  ees''2-- ees''2-- | % 2
  d''2-- \breathe d''2-- | % 3
  d''2-- d''2-- | % 4
  ees''2-- ees''2-- \breathe | % 5
  ees''2-- ees''2-- | % 6
  d''2-- d''2-- | % 7
  ees''2-- \breathe ees''2-- | % 8
  \break
  \mark \default c''4\mp c''4 c''4 c''4 | % 9
  c''4 c''4 c''2-- \breathe | % 10
  f''2-- f''4 d''4 | % 11
  g''4 g''4 g''4 g''4 | % 12
  f''2--\< \breathe f''4 ees''4 | % 13
  d''4 d''4 d''4 d''4 | % 14
  ees''4 ees''4 ees''2-- \breathe | % 15
  d''2--\! d''4 d''4 | % 16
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
  \mark \default bes''2.\mf bes''4 | % 25
  aes''1 | % 26
  g''2. \breathe g''4 | % 27
  g''1 | % 28
  aes''2.\> aes''4 \breathe | % 29
  aes''2. aes''4 | % 30
  f''2.^\markup { \italic "rit." } f''4 | % 31
  g''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short. The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Bossa nova" 4 = 116 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 116 \mark \default g''4\mp ees''4 ees''4 | % 9
  c''4 c''4 c''4 | % 10
  f''4 des''4 des''4 | % 11
  ees''4 g''4 g''4 | % 12
  c''4\< ees''4 ees''4 | % 13
  des''4 f''4 f''4 \breathe | % 14
  ees''4 ees''4 ees''4 | % 15
  g''4\! g''4 g''4 | % 16
  \break
  \time 4/4 \key aes \major \tempo "Più mosso" 4 = 125 \mark \default c''2--\mf ees''2-- | % 17
  g''1-- | % 18
  ees''2-- g''4 g''4 | % 19
  g''4 g''4 ees''2-- \breathe | % 20
  f''1--\< | % 21
  c''2-- c''4 c''4 | % 22
  des''4 f''4 f''2-- | % 23
  g''2--\! g''4 g''4 | % 24
  \break
  \mark \default r8 c''8-.\f r8 c''8-. r8 c''8-. r8 c''8-. | % 25
  r8 c''8-. r8 c''8-. r4 c''4-. | % 26
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 27
  r8 des''8-. r8 des''8-. r4 des''4-. | % 28
  r8 c''8-.\> r8 c''8-. r8 c''8-. r8 c''8-. | % 29
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 30
  r8 bes'8-.^\markup { \italic "rit." } r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 31
  r8 c''8-.\!\mp r8 c''8-. r4 c''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key dis \minor \tempo "Moderato" 4 = 72 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default fis''1~--\mp fis''4 | % 9
  gis''1~-- gis''4 | % 10
  gis''1~-- gis''4 \breathe | % 11
  ais''1~-- ais''4 | % 12
  b''1~--\< b''4 | % 13
  b''1~-- b''4 \breathe | % 14
  ais''1~-- ais''4 | % 15
  ais''1~--\! ais''4 | % 16
  \break
  \mark \default dis''4\mf dis''8 cis''4 dis''8 eis''2 \breathe | % 17
  dis''2 cis''4 cis''4 eis''4 | % 18
  eis''4 fis''4 dis''4 dis''4 cis''4 | % 19
  cis''4 dis''8 cis''16 cis''16 dis''4 fis''2 \breathe | % 20
  fis''4.\< eis''8 gis''4 fis''2 | % 21
  gis''4 eis''4 gis''4 eis''8 fis''8 fis''4 | % 22
  eis''8 fis''8 gis''4 ais''4 b''2 \breathe | % 23
  cisis'''2\! b''4 cisis'''2 | % 24
  \break
  \mark \default fis''1~--\f fis''4 | % 25
  gis''1~-- gis''4 \breathe | % 26
  gis''1~-- gis''4 | % 27
  fis''1~-- fis''4 | % 28
  fis''1~--\> fis''4 \breathe | % 29
  gis''1~-- gis''4 | % 30
  eis''1~--^\markup { \italic "rit." } eis''4 | % 31
  fis''1~--\!\mp fis''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Play very softly and smoothly, as if rocking a baby: long, even, gentle sounds that blend into one." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Lento" 4 = 50 \mark \default bes''2--\pp bes''2-- | % 1
  a''2-- a''2-- \breathe | % 2
  a''2-- a''2-- | % 3
  bes''2-- bes''2-- \breathe | % 4
  bes''2-- bes''2-- | % 5
  a''2-- a''2-- \breathe | % 6
  a''2-- a''2-- | % 7
  bes''2-- bes''2-- | % 8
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
  \key bes \major \tempo "Più mosso" 4 = 54 \mark \default f''2--\mp f''2-- | % 17
  c''4 c''4 c''2-- | % 18
  d''2-- \breathe d''4 d''4 | % 19
  f''4 f''4 f''4 f''4 | % 20
  f''1--\< \breathe | % 21
  ees''4 ees''4 ees''4 ees''4 | % 22
  ees''4 ees''4 c''2-- | % 23
  c''2--\! \breathe c''4 c''4 | % 24
  \break
  \mark \default r4 d''2--\p d''4-- | % 25
  r4 d''2-- d''4-- | % 26
  r4 ees''2-- ees''4-- | % 27
  r4 ees''2-- ees''4-- | % 28
  r4 d''2--\> d''4-- | % 29
  r4 c''2-- c''4-- | % 30
  r4 c''2--^\markup { \italic "rit." } c''4-- | % 31
  r4 d''2--\!\mp d''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  g'4-. \tuplet 3/2 { a'4-. c''8-. } d''4-. c''4-. | % 5
  c''8-. d''16-. ees''16-. f''4-. ees''2 | % 6
  ees''8-. d''8-. c''8-. a'8-. g'2 | % 7
  fis'8-. ees'16-. ees'16-. fis'4-. g'2 \breathe | % 8
  \break
  \mark \default g'4-.\mp f'8.-. g'16-. ees'2 | % 9
  f'4-. ees'4-. f'4-. g'8-. ees'8-. | % 10
  ees'2 f'4. a'8-. | % 11
  a'4-. \tuplet 3/2 { g'4-. bes'8-. } g'4-. a'4-. \breathe | % 12
  g'4-.\< \tuplet 3/2 { a'4-. c''8-. } d''4-. c''4-. | % 13
  c''8-. d''16-. ees''16-. f''4-. ees''2 | % 14
  ees''8-. d''8-. c''8-. a'8-. g'2 | % 15
  fis'8-.\! ees'16-. ees'16-. fis'4-. g'2 | % 16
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
  \mark \default bes'4--\f bes'2-- bes'4-- | % 25
  a'4-- a'2-- a'4-- | % 26
  bes'4-- bes'2-- bes'4-- | % 27
  d''4-- d''2-- \breathe d''4-- | % 28
  d''4--\> d''2-- d''4-- | % 29
  ees''4-- ees''2-- ees''4-- | % 30
  d''4--^\markup { \italic "rit." } d''2-- d''4-- \breathe | % 31
  d''4--\!\mp d''2-- d''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key f \minor \tempo "Vivace" 4 = 98 \mark \default f''4--\mf f''2-- f''4-- r4 | % 1
  f''4-- f''2-- f''4-- r4 | % 2
  f''4-- f''2-- f''4-- r4 | % 3
  e''4-- e''2-- e''4-- r4 | % 4
  f''4-- f''2-- f''4-- r4 | % 5
  f''4-- f''2-- f''4-- r4 | % 6
  e''4-- e''2-- e''4-- r4 | % 7
  f''4-- f''2-- f''4-- r4 | % 8
  \break
  \mark \default f''4\mp f''4 f''4 des''4 f''4 | % 9
  ees''4 c''4 c''4 c''4 c''4 | % 10
  ees''4 ees''4 ees''4 g''4 g''4 \breathe | % 11
  f''4 f''4 f''4 f''4 f''4 | % 12
  f''4\< f''4 f''4 c''4 c''4 | % 13
  c''4 c''4 c''4 e''4 e''4 \breathe | % 14
  f''4 f''4 f''4 f''4 f''4 | % 15
  e''4\! e''4 e''4 e''4 e''4 | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 105 \mark \default R1*5/4 | % 17
  R1*5/4 | % 18
  R1*5/4 | % 19
  R1*5/4 | % 20
  R1*5/4 | % 21
  R1*5/4 | % 22
  R1*5/4 | % 23
  R1*5/4 | % 24
  \break
  \mark \default e''4\f e''4 e''4 g''4 e''4 | % 25
  g''4 e''4 g''4 g''4 g''4 | % 26
  f''4 f''4 f''4 c''4 c''4 | % 27
  des''4 f''4 des''4 des''4 des''4 \breathe | % 28
  f''4\> f''4 f''4 des''4 des''4 | % 29
  g''4 g''4 g''4 g''4 ees''4 | % 30
  e''4^\markup { \italic "rit." } e''4 e''4 e''4 e''4 | % 31
  c''4\!\mp c''4 c''4 c''4 c''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key ees \major \tempo "Jig tempo" 4. = 76 \mark \default r8 ees''8-.\mf ees''8-. r8 ees''8-. ees''8-. | % 1
  r8 d''8-. d''8-. r8 d''8-. d''8-. | % 2
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. | % 3
  r8 f''8-. f''8-. r8 f''8-. f''8-. | % 4
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. | % 5
  r8 d''8-. d''8-. r8 d''8-. d''8-. | % 6
  r8 d''8-. d''8-. r8 d''8-. d''8-. | % 7
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. \breathe | % 8
  \break
  \mark \default d''4\mp d''4 d''4 | % 9
  c''4 c''4 c''4 | % 10
  c''4 c''4 c''4 | % 11
  f''4 f''4 f''4 | % 12
  ees''4\< g''4 g''4 | % 13
  f''4 d''4 f''4 \breathe | % 14
  ees''4 ees''4 ees''4 | % 15
  d''4\! d''4 d''4 | % 16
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
  \mark \default r8 d''8-.\mf d''8-. r8 d''8-. d''8-. | % 25
  r8 d''8-. d''8-. r8 d''8-. d''8-. | % 26
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. | % 27
  r8 d''8-. d''8-. r8 d''8-. d''8-. | % 28
  r8 ees''8-.\> ees''8-. r8 ees''8-. ees''8-. | % 29
  r8 f''8-. f''8-. r8 f''8-. f''8-. | % 30
  r8 f''8-.^\markup { \italic "rit." } f''8-. r8 f''8-. f''8-. | % 31
  r8 g''8-.\!\mp g''8-. r8 g''8-. g''8-. | % 32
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
  \mark \default c''2.--\mp | % 9
  d''2.-- | % 10
  c''2.-- | % 11
  b'2.-- \breathe | % 12
  ees''2.--\< | % 13
  c''2.-- | % 14
  c''2.-- | % 15
  b'2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default ees'2\mf g'8 bes'8 | % 17
  bes'8 c''4 bes'4 c''8 | % 18
  c''4 bes'8 c''4 bes'8 | % 19
  b'4 b'8 c''16 ees''16 d''4 \breathe | % 20
  c''4\< d''8 ees''4 f''8 | % 21
  f''8 d''16 c''16 aes'4 c''4 | % 22
  c''4 bes'4 c''4 | % 23
  d''4\! ees''8. d''16 ees''4 \breathe | % 24
  \break
  \mark \default c''2.--\f | % 25
  d''2.-- | % 26
  ees''2.-- | % 27
  d''2.-- \breathe | % 28
  ees''2.--\> | % 29
  aes''2.-- | % 30
  g''2.--^\markup { \italic "rit." } | % 31
  g''2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  bes'4-. c''4-. bes'4. c''8-. | % 5
  c''4-. d''4-. ees''4-. d''8-. ees''8-. | % 6
  d''2 f''4. ees''8-. \breathe | % 7
  ees''8-. c''16-. d''16-. bes'4-. c''2 | % 8
  \break
  \mark \default bes'8-.\mp a'16-. f'16-. ees'4-. f'2 | % 9
  f'2. a'4-. \breathe | % 10
  bes'4-. c''8-. bes'8-. c''4-. ees''4-. | % 11
  ees''4-. d''4-. c''4-. d''8-. f''8-. | % 12
  bes'4-.\< c''4-. bes'4. c''8-. \breathe | % 13
  c''4-. d''4-. ees''4-. d''8-. ees''8-. | % 14
  d''2 f''4. ees''8-. | % 15
  ees''8-.\! c''16-. d''16-. bes'4-. c''2 | % 16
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
  \mark \default d''4--\f d''2-- d''4-- | % 25
  c''4-- c''2-- c''4-- | % 26
  bes'4-- bes'2-- bes'4-- \breathe | % 27
  bes'4-- bes'2-- bes'4-- | % 28
  d''4--\> d''2-- d''4-- | % 29
  ees''4-- ees''2-- ees''4-- \breathe | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  d''4--\!\mp d''2-- d''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Allegretto" 4 = 88 \mark \default r4 aes''4-.\mf r4 aes''4-. | % 1
  r4 aes''4-. r4 aes''4-. | % 2
  r4 f''4-. r4 f''4-. | % 3
  r4 ees''4-. r4 ees''4-. | % 4
  r4 e''4-. r4 e''4-. | % 5
  r4 f''4-. r4 f''4-. | % 6
  r4 e''4-. r4 e''4-. | % 7
  r4 f''4-. r4 f''4-. | % 8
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
  \key f \minor \tempo "Più mosso" 4 = 95 \mark \default e''4 e''4 e''4 g''4 | % 17
  f''1-- | % 18
  g''2-- g''4 e''4 | % 19
  e''4 e''4 g''2-- \breathe | % 20
  c''2--\< c''4 c''4 | % 21
  f''2-- des''4 des''4 | % 22
  f''4 f''4 f''2-- | % 23
  e''2--\! e''4 e''4 | % 24
  \break
  \mark \default r4 e''2--\f e''4-- | % 25
  r4 e''2-- e''4-- | % 26
  r4 c''2-- c''4-- | % 27
  r4 c''2-- c''4-- | % 28
  r4 f''2--\> f''4-- | % 29
  r4 ees''2-- ees''4-- | % 30
  r4 e''2--^\markup { \italic "rit." } e''4-- | % 31
  r4 f''2--\!\mp f''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \minor \tempo "Adagio" 4 = 56 \mark \default c''2--\pp c''4-- | % 1
  b'2-- b'4-- | % 2
  c''2-- c''4-- \breathe | % 3
  d''2-- d''4-- | % 4
  c''2-- c''4-- | % 5
  c''2-- c''4-- \breathe | % 6
  b'2-- b'4-- | % 7
  c''2-- c''4-- | % 8
  \break
  \mark \default c''4\p c''4 c''4 \breathe | % 9
  ees''4 ees''4 c''4 | % 10
  d''4 d''4 d''4 | % 11
  d''4 d''4 f''4 \breathe | % 12
  g''4\< g''4 g''4 | % 13
  g''4 f''4 f''4 | % 14
  g''4 g''4 g''4 \breathe | % 15
  d''4\! d''4 d''4 | % 16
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
  \mark \default d''4 d''4 d''4 | % 25
  d''4 d''4 f''4 | % 26
  g''4 g''4 g''4 \breathe | % 27
  f''4 d''4 d''4 | % 28
  c''4\> ees''4 ees''4 | % 29
  d''4 f''4 f''4 \breathe | % 30
  f''4^\markup { \italic "rit." } f''4 f''4 | % 31
  ees''4\!\mp ees''4 ees''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Tempo di marcia" 4 = 102 \mark \default r4 bes''4-.\mf r4 bes''4-. | % 1
  r4 a''4-. r4 a''4-. | % 2
  r4 g''4-. r4 g''4-. | % 3
  r4 g''4-. r4 g''4-. | % 4
  r4 bes''4-. r4 bes''4-. | % 5
  r4 a''4-. r4 a''4-. | % 6
  r4 fis''4-. r4 fis''4-. | % 7
  r4 g''4-. r4 g''4-. | % 8
  \break
  \time 3/4 \key c \minor \tempo "Tempo" 4 = 102 \mark \default d''4\f d''4 d''4 | % 9
  c''4 c''4 ees''4 | % 10
  c''4 c''4 c''4 | % 11
  f''4 f''4 d''4 | % 12
  ees''4\< c''4 ees''4 \breathe | % 13
  c''4 c''4 c''4 | % 14
  c''4 c''4 c''4 | % 15
  ees''4\! ees''4 ees''4 | % 16
  \break
  \time 4/4 \key g \minor \tempo "Più mosso" 4 = 110 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r4 c'''4-.\ff r4 c'''4-. | % 25
  r4 c'''4-. r4 c'''4-. | % 26
  r4 bes''4-. r4 bes''4-. | % 27
  r4 c'''4-. r4 c'''4-. | % 28
  r4 bes''4-.\> r4 bes''4-. | % 29
  r4 a''4-. r4 a''4-. | % 30
  r4 c'''4-.^\markup { \italic "rit." } r4 c'''4-. | % 31
  r4 bes''4-.\!\mp r4 bes''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Adagio" 4 = 60 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes''4-.\mp r4 bes''4-. | % 9
  r4 bes''4-. r4 bes''4-. | % 10
  r4 bes''4-. r4 bes''4-. | % 11
  r4 a''4-. r4 a''4-. | % 12
  r4 bes''4-.\< r4 bes''4-. | % 13
  r4 bes''4-. r4 bes''4-. | % 14
  r4 bes''4-. r4 bes''4-. | % 15
  r4 a''4-.\! r4 a''4-. | % 16
  \break
  \mark \default bes''4\mf d'''8 bes''4 g''4. | % 17
  g''2 f''2 | % 18
  ees''4 g''8. f''16 ees''2 \breathe | % 19
  f''8. g''16 f''4 a''2 | % 20
  bes''4\< c'''4 \tuplet 3/2 { d'''8 ees'''8 ees'''8 } d'''4 | % 21
  d'''4 ees'''8 c'''4 a''8 c'''4 \breathe | % 22
  bes''4 g''8 f''4 a''8 a''4 | % 23
  a''8\! g''8 a''8 bes''8 d'''2 | % 24
  \break
  \mark \default f''4--\f f''2-- \breathe f''4-- | % 25
  g''4-- g''2-- g''4-- | % 26
  g''4-- g''2-- g''4-- | % 27
  f''4-- f''2-- \breathe f''4-- | % 28
  f''4--\> f''2-- f''4-- | % 29
  g''4-- g''2-- g''4-- | % 30
  a''4--^\markup { \italic "rit." } a''2-- \breathe a''4-- | % 31
  bes''4--\!\mp bes''2-- bes''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key ees \major \tempo "Allegro" 4. = 64 \mark \default r8 g''8-.\mf g''8-. r8 g''8-. g''8-. | % 1
  r8 g''8-. g''8-. r8 g''8-. g''8-. | % 2
  r8 f''8-. f''8-. r8 f''8-. f''8-. | % 3
  r8 d''8-. d''8-. r8 d''8-. d''8-. | % 4
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. | % 5
  r8 d''8-. d''8-. r8 d''8-. d''8-. | % 6
  r8 d''8-. d''8-. r8 d''8-. d''8-. | % 7
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. | % 8
  \break
  \key g \major \mark \default R1*6/8 | % 9
  R1*6/8 | % 10
  R1*6/8 | % 11
  R1*6/8 | % 12
  R1*6/8 | % 13
  R1*6/8 | % 14
  R1*6/8 | % 15
  R1*6/8 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4. = 69 \mark \default r8 ees''8-.\f ees''8-. r8 ees''8-. ees''8-. | % 17
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. | % 18
  r8 d''8-. d''8-. r8 d''8-. d''8-. | % 19
  r8 f''8-. f''8-. r8 f''8-. f''8-. | % 20
  r8 ees''8-.\< ees''8-. r8 ees''8-. ees''8-. | % 21
  r8 c''8-. c''8-. r8 c''8-. c''8-. | % 22
  r8 c''8-. c''8-. r8 c''8-. c''8-. | % 23
  r8 d''8-.\! d''8-. r8 d''8-. d''8-. \breathe | % 24
  \break
  \mark \default d''4\mf d''4 f''4 | % 25
  f''4 f''4 f''4 | % 26
  ees''4 ees''4 g''4 | % 27
  d''4 f''4 d''4 | % 28
  ees''4\> ees''4 g''4 | % 29
  f''4 f''4 f''4 | % 30
  d''4^\markup { \italic "rit." } d''4 d''4 \breathe | % 31
  g''4\!\mp g''4 g''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \minor \tempo "Allegretto" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  aes''2 c'''8-. aes''8-. c'''4-. | % 5
  bes''8-. g''16-. aes''16-. g''4-. aes''2 | % 6
  aes''2. bes''4-. | % 7
  c'''2. e'''4-. | % 8
  \break
  \mark \default c'''4-.\mp bes''8.-. aes''16-. bes''2 \breathe | % 9
  bes''4-. c'''4-. des'''8-. des'''16-. bes''16-. c'''4-. | % 10
  aes''4-. g''4-. ees''8.-. des''16-. c''4-. | % 11
  c''4-. e''4-. e''4-. g''4-. | % 12
  aes''2\< c'''8-. aes''8-. c'''4-. | % 13
  bes''8-. g''16-. aes''16-. g''4-. aes''2 \breathe | % 14
  aes''2. bes''4-. | % 15
  c'''2.\! e'''4-. | % 16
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
  \mark \default aes''4--\f aes''2-- aes''4-- | % 25
  g''4-- g''2-- g''4-- | % 26
  f''4-- f''2-- f''4-- | % 27
  g''4-- g''2-- g''4-- | % 28
  f''4--\> f''2-- \breathe f''4-- | % 29
  f''4-- f''2-- f''4-- | % 30
  g''4--^\markup { \italic "rit." } g''2-- g''4-- | % 31
  aes''4--\!\mp aes''2-- aes''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Keep the accompaniment short and soft so the tune floats on top.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Waltz" 4 = 134 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \key ees \major \mark \default r4 bes''4-.\mf bes''4-. | % 9
  r4 bes''4-. bes''4-. | % 10
  r4 c'''4-. c'''4-. | % 11
  r4 aes''4-. aes''4-. | % 12
  r4 g''4-.\< g''4-. | % 13
  r4 aes''4-. aes''4-. | % 14
  r4 aes''4-. aes''4-. | % 15
  r4 g''4-.\! g''4-. | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 144 \mark \default d''4\f f''4 f''4 | % 17
  f''4 f''4 d''4 | % 18
  c''4 c''4 c''4 | % 19
  d''4 d''4 f''4 | % 20
  g''4\< d''4 d''4 | % 21
  ees''4 ees''4 g''4 | % 22
  ees''4 ees''4 c''4 | % 23
  c''4\! c''4 c''4 \breathe | % 24
  \break
  \mark \default ees''2\mf ees''4 | % 25
  ees''4 ees''4 ees''4 | % 26
  d''2 d''4 | % 27
  d''4 d''4 d''4 | % 28
  ees''2\> ees''4 | % 29
  ees''2 ees''4 | % 30
  c''2^\markup { \italic "rit." } c''4 | % 31
  d''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key ees \major \tempo "Andante" 4 = 84 \mark \default r4 ees''4-.\mf | % 1
  r4 ees''4-. | % 2
  r4 d''4-. | % 3
  r4 f''4-. | % 4
  r4 ees''4-. | % 5
  r4 ees''4-. | % 6
  r4 d''4-. | % 7
  r4 ees''4-. | % 8
  \break
  \mark \default ees''4\mp g''4 | % 9
  g''4 g''4 | % 10
  c''4 c''4 | % 11
  f''4 f''4 | % 12
  ees''4\< g''4 | % 13
  f''4 d''4 | % 14
  ees''4 ees''4 \breathe | % 15
  d''4\! d''4 | % 16
  \break
  \key ees \major \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default d''4\f f''4 | % 25
  f''4 f''4 | % 26
  ees''4 g''4 | % 27
  g''4 g''4 | % 28
  ees''4\> ees''4 | % 29
  f''4 f''4 | % 30
  d''4^\markup { \italic "rit." } d''4 | % 31
  g''4\!\mp g''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key f \minor \tempo "Moderato" 4 = 64 \mark \default R1*5/4 | % 1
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
  bes'1~-- bes'4 \breathe | % 11
  c''1~-- c''4 | % 12
  des''1~--\< des''4 | % 13
  des''1~-- des''4 \breathe | % 14
  c''1~-- c''4 | % 15
  c''1~--\! c''4 | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default aes'2\mf \breathe g'4 f'2 | % 17
  f'4. g'8 f'4 g'2 | % 18
  g'2 f'4 ees'2 \breathe | % 19
  ees'2 des'2. | % 20
  des'2\< f'4 ees'2 | % 21
  f'2 aes'8 bes'16 c''16 des''4 ees''4 \breathe | % 22
  e''2 des''2. | % 23
  e''2\! e''8 c''16 des''16 f''4 e''4 | % 24
  \break
  \mark \default aes'1~--\f aes'4 \breathe | % 25
  bes'1~-- bes'4 | % 26
  bes'1~-- bes'4 | % 27
  c''1~-- c''4 \breathe | % 28
  des''1~--\> des''4 | % 29
  des''1~-- des''4 | % 30
  c''1~--^\markup { \italic "rit." } c''4 \breathe | % 31
  c''1~--\!\mp c''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \minor \tempo "Moderato" 4 = 100 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  d''4-. ees''4-. f''4-. f''4-. | % 5
  f''8-. ees''8-. c''4-. ees''2 | % 6
  ees''8-. f''8-. ees''4-. f''2 | % 7
  fis''4-. \tuplet 3/2 { d''4-. d''8-. } fis''4-. g''4-. | % 8
  \break
  \mark \default g''4-.\mp f''4-. \tuplet 3/2 { ees''8-. d''8-. c''8-. } ees''4-. \breathe | % 9
  f''16-. ees''16-. f''8-. ees''4-. g''2 | % 10
  \tuplet 3/2 { g''4-. bes''8-. } a''4-. g''2 | % 11
  a''8-. fis''8-. g''8-. a''8-. c'''2 | % 12
  d''4-.\< ees''4-. f''4-. f''4-. | % 13
  f''8-. ees''8-. c''4-. ees''2 \breathe | % 14
  ees''8-. f''8-. ees''4-. f''2 | % 15
  fis''4-.\! \tuplet 3/2 { d''4-. d''8-. } fis''4-. g''4-. | % 16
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
  \mark \default bes'4--\f bes'2-- bes'4-- | % 25
  a'4-- a'2-- a'4-- | % 26
  bes'4-- bes'2-- bes'4-- | % 27
  d''4-- d''2-- d''4-- | % 28
  d''4--\> d''2-- \breathe d''4-- | % 29
  ees''4-- ees''2-- ees''4-- | % 30
  d''4--^\markup { \italic "rit." } d''2-- d''4-- | % 31
  d''4--\!\mp d''2-- d''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Bossa nova" 4 = 106 \mark \default r8 ees''8-.\mf r8 ees''8-. r8 ees''8-. r8 ees''8-. | % 1
  r8 ees''8-. r8 ees''8-. r4 ees''4-. | % 2
  r8 des''8-. r8 des''8-. r8 des''8-. r8 des''8-. | % 3
  r8 c''8-. r8 c''8-. r4 c''4-. | % 4
  r8 c''8-. r8 c''8-. r8 c''8-. r8 c''8-. | % 5
  r8 ees''8-. r8 ees''8-. r4 ees''4-. | % 6
  r8 des''8-. r8 des''8-. r8 des''8-. r8 des''8-. | % 7
  r8 c''8-. r8 c''8-. r4 c''4-. | % 8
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
  \key aes \major \tempo "Più mosso" 4 = 114 \mark \default r8 ees''8-. r8 ees''8-. r8 ees''8-. r8 ees''8-. | % 17
  r8 ees''8-. r8 ees''8-. r4 ees''4-. | % 18
  r8 ees''8-. r8 ees''8-. r8 ees''8-. r8 ees''8-. | % 19
  r8 des''8-. r8 des''8-. r4 des''4-. | % 20
  r8 ees''8-.\< r8 ees''8-. r8 ees''8-. r8 ees''8-. | % 21
  r8 f''8-. r8 f''8-. r4 f''4-. | % 22
  r8 f''8-. r8 f''8-. r8 f''8-. r8 f''8-. | % 23
  r8 g''8-.\! r8 g''8-. r4 g''4-. | % 24
  \break
  \mark \default des''2--\f des''2-- | % 25
  c''1-- | % 26
  ees''2-- ees''4 g''4 | % 27
  ees''4 ees''4 des''2-- | % 28
  c''1--\> \breathe | % 29
  f''2-- des''4 des''4 | % 30
  g''4^\markup { \italic "rit." } g''4 g''2-- | % 31
  c''2--\!\mp c''4 c''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key c \minor \tempo "Allegretto" 4. = 62 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \mark \default b'2.\mp | % 9
  c''2. | % 10
  c''2. | % 11
  b'2. | % 12
  c''2.\< | % 13
  c''2. \breathe | % 14
  c''2. | % 15
  b'2.\! | % 16
  \break
  \key c \minor \mark \default ees''4\f c''4 c''4 | % 17
  ees''4 ees''4 ees''4 | % 18
  g''4 g''4 ees''4 | % 19
  d''4 d''4 d''4 \breathe | % 20
  f''4\< g''4 g''4 | % 21
  f''4 f''4 f''4 | % 22
  c''4 ees''4 ees''4 | % 23
  d''4\! d''4 d''4 | % 24
  \break
  \mark \default r8 d''8-.\mf d''8-. r8 d''8-. d''8-. | % 25
  r8 d''8-. d''8-. r8 d''8-. d''8-. | % 26
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. | % 27
  r8 f''8-. f''8-. r8 f''8-. f''8-. | % 28
  r8 ees''8-.\> ees''8-. r8 ees''8-. ees''8-. | % 29
  r8 d''8-. d''8-. r8 d''8-. d''8-. | % 30
  r8 f''8-.^\markup { \italic "rit." } f''8-. r8 f''8-. f''8-. | % 31
  r8 ees''8-.\!\mp ees''8-. r8 ees''8-. ees''8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Play the off-beats lightly so the groove bounces.  The key changes in the second phrase and the last section moves up a step: read each key signature." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Medium swing" 4 = 122 \mark \default r4 a''4-.\mf r4 a''4-. | % 1
  bes''4.-- bes''8-. r2 | % 2
  r4 c'''4-. r4 c'''4-. | % 3
  bes''4.-- bes''8-. r2 | % 4
  r4 a''4-. r4 a''4-. | % 5
  g''4.-- g''8-. r2 | % 6
  r4 e''4-. r4 e''4-. | % 7
  f''4.-- f''8-. r2 | % 8
  \break
  \time 3/4 \key d \minor \tempo "Tempo" 4 = 122 \mark \default d''4\mp d''4 f''4 | % 9
  e''4 cis''4 cis''4 | % 10
  cis''4 cis''4 e''4 | % 11
  d''4 f''4 f''4 | % 12
  d''4\< d''4 f''4 | % 13
  d''4 g''4 g''4 | % 14
  g''4 g''4 d''4 | % 15
  f''4\! f''4 f''4 | % 16
  \break
  \time 4/4 \key f \major \tempo "Più mosso" 4 = 131 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \key g \major \mark \default d''2--\mf d''2-- | % 25
  d''4 d''4 d''2-- | % 26
  fis''2-- fis''4 fis''4 | % 27
  fis''4 fis''4 fis''4 fis''4 | % 28
  g''1--\> | % 29
  e''2-- e''4 e''4 \breathe | % 30
  fis''4^\markup { \italic "rit." } fis''4 fis''2-- | % 31
  d''2--\!\mp d''4 d''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \major \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default g''2.--\mp | % 9
  g''2.-- | % 10
  aes''2.-- | % 11
  bes''2.-- \breathe | % 12
  bes''2.--\< | % 13
  c'''2.-- | % 14
  c'''2.-- | % 15
  d'''2.--\! \breathe | % 16
  \break
  \mark \default g''2\mf aes''4 | % 17
  g''4 ees''4. d''8 | % 18
  c''4 d''8 f''4 aes''8 | % 19
  \tuplet 3/2 { bes''4 bes''8 } aes''4 g''4 \breathe | % 20
  g''4\< aes''8 bes''16 aes''16 bes''4 | % 21
  c'''2. | % 22
  c'''4 aes''8 bes''8 c'''4 | % 23
  bes''8\! aes''4 c'''4 bes''8 \breathe | % 24
  \break
  \mark \default ees''2.--\f | % 25
  ees''2.-- | % 26
  ees''2.-- | % 27
  f''2.-- \breathe | % 28
  g''2.--\> | % 29
  g''2.-- | % 30
  bes''2.--^\markup { \italic "rit." } | % 31
  g''2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key c \minor \tempo "Moderato" 4 = 100 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \key aes \major \mark \default ees''4\mp ees''4 ees''4 c''4 ees''4 | % 9
  des''4 des''4 f''4 des''4 f''4 | % 10
  g''4 g''4 g''4 g''4 g''4 | % 11
  c''4 c''4 ees''4 c''4 ees''4 \breathe | % 12
  f''4\< f''4 f''4 f''4 f''4 | % 13
  f''4 f''4 f''4 f''4 f''4 | % 14
  des''4 des''4 des''4 des''4 f''4 | % 15
  c''4\! c''4 c''4 c''4 c''4 \breathe | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 108 \mark \default c''4\mf c''4 c''4 c''4 c''4 | % 17
  d''4 d''4 d''4 d''4 d''4 | % 18
  ees''4 ees''4 ees''4 c''4 ees''4 | % 19
  c''4 c''4 c''4 c''4 c''4 \breathe | % 20
  c''4\< c''4 c''4 c''4 c''4 | % 21
  g''4 g''4 g''4 g''4 g''4 | % 22
  f''4 f''4 f''4 f''4 c''4 | % 23
  d''4\! d''4 d''4 d''4 d''4 | % 24
  \break
  \mark \default r4 f''2--\f f''2-- | % 25
  r4 g''2-- g''2-- | % 26
  r4 aes''2-- aes''2-- | % 27
  r4 f''2-- f''2-- | % 28
  r4 ees''2--\> ees''2-- | % 29
  r4 d''2-- d''2-- | % 30
  r4 f''2--^\markup { \italic "rit." } f''2-- | % 31
  r4 ees''2--\!\mp ees''2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key cis \major \tempo "Moderato" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  eis''2 eis''4. dis''8-. | % 5
  dis''4-. eis''4-. fis''16-. gis''16-. bis''8-. ais''4-. | % 6
  ais''4-. bis''4-. cis'''4-. ais''4-. | % 7
  bis''4-. ais''4-. gis''2 \breathe | % 8
  \break
  \mark \default gis''8-.\mp fis''4-. eis''8-. dis''2 | % 9
  dis''2 \tuplet 3/2 { dis''4-. cis''8-. } eis''4-. | % 10
  fis''4-. ais''8-. gis''4-. bis''4. | % 11
  bis''8-. cis'''8-. bis''8-. cis'''8-. ais''2 \breathe | % 12
  eis''2\< eis''4. dis''8-. | % 13
  dis''4-. eis''4-. fis''16-. gis''16-. bis''8-. ais''4-. | % 14
  ais''4-. bis''4-. cis'''4-. ais''4-. | % 15
  bis''4-.\! ais''4-. gis''2 | % 16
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
  \mark \default gis''4--\f gis''2-- gis''4-- | % 25
  gis''4-- gis''2-- gis''4-- | % 26
  ais''4-- ais''2-- ais''4-- | % 27
  gis''4-- gis''2-- gis''4-- \breathe | % 28
  gis''4--\> gis''2-- gis''4-- | % 29
  fis''4-- fis''2-- fis''4-- | % 30
  gis''4--^\markup { \italic "rit." } gis''2-- gis''4-- | % 31
  gis''4--\!\mp gis''2-- gis''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ees \major \tempo "Adagio" 4 = 64 \mark \default ees''2--\p ees''2-- | % 1
  ees''2-- ees''2-- | % 2
  d''2-- d''2-- \breathe | % 3
  ees''2-- ees''2-- | % 4
  ees''2-- ees''2-- | % 5
  ees''2-- ees''2-- \breathe | % 6
  d''2-- d''2-- | % 7
  ees''2-- ees''2-- | % 8
  \break
  \key aes \major \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 69 \mark \default ees''4\f ees''4 ees''4 ees''4 | % 17
  c''4 c''4 c''2-- | % 18
  d''2-- f''4 f''4 | % 19
  ees''4 ees''4 ees''4 ees''4 \breathe | % 20
  ees''2--\< g''4 g''4 | % 21
  c''4 c''4 c''4 c''4 | % 22
  c''4 c''4 c''2-- | % 23
  d''2--\! \breathe d''4 d''4 | % 24
  \break
  \mark \default d''4\mf d''2. | % 25
  aes''2. aes''4 | % 26
  g''4 g''2. \breathe | % 27
  g''2. g''4 | % 28
  aes''4\> aes''2. | % 29
  aes''4 aes''2. | % 30
  f''2.^\markup { \italic "rit." } \breathe f''4 | % 31
  g''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Rhumba" 4 = 110 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r8 c''8-.\mp r8 c''8-. r8 c''8-. r8 c''8-. | % 9
  r8 c''8-. r8 c''8-. r4 c''4-. | % 10
  r8 des''8-. r8 des''8-. r8 des''8-. r8 des''8-. | % 11
  r8 e''8-. r8 e''8-. r4 e''4-. | % 12
  r8 f''8-.\< r8 f''8-. r8 f''8-. r8 f''8-. | % 13
  r8 f''8-. r8 f''8-. r4 f''4-. | % 14
  r8 f''8-. r8 f''8-. r8 f''8-. r8 f''8-. | % 15
  r8 e''8-.\! r8 e''8-. r4 e''4-. | % 16
  \break
  \key f \minor \mark \default e''4\mf e''4 e''4 g''4 | % 17
  f''1-- | % 18
  g''2-- g''4 e''4 | % 19
  g''4 e''4 g''2-- | % 20
  c''2--\< c''4 c''4 \breathe | % 21
  des''2-- des''4 des''4 | % 22
  f''4 f''4 f''2-- | % 23
  e''2--\! e''4 e''4 | % 24
  \break
  \mark \default r8 g''8-.\f r8 g''8-. r8 g''8-. r8 g''8-. | % 25
  r8 g''8-. r8 g''8-. r4 g''4-. | % 26
  r8 aes''8-. r8 aes''8-. r8 aes''8-. r8 aes''8-. | % 27
  r8 bes''8-. r8 bes''8-. r4 bes''4-. | % 28
  r8 aes''8-.\> r8 aes''8-. r8 aes''8-. r8 aes''8-. | % 29
  r8 g''8-. r8 g''8-. r4 g''4-. | % 30
  r8 bes''8-.^\markup { \italic "rit." } r8 bes''8-. r8 bes''8-. r8 bes''8-. | % 31
  r8 aes''8-.\!\mp r8 aes''8-. r4 aes''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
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
  r4 ees''4-. r4 ees''4-. | % 11
  r4 ees''4-. r4 ees''4-. | % 12
  r4 des''4-.\< r4 des''4-. | % 13
  r4 des''4-. r4 des''4-. | % 14
  r4 c''4-. r4 c''4-. | % 15
  r4 c''4-.\! r4 c''4-. | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default aes''4\mf g''8 aes''4 bes''8 aes''4 | % 17
  bes''8. g''16 f''4 g''2 | % 18
  g''8 aes''4 g''8 aes''2 \breathe | % 19
  aes''2 c'''4. des'''8 | % 20
  des'''2\< c'''8 aes''8 g''4 | % 21
  f''4. ees''8 des''2 \breathe | % 22
  c''4 des''8 des''8 des''4 e''4 | % 23
  e''4\! des''4 f''4 aes''8 g''8 | % 24
  \break
  \mark \default c''4--\f c''2-- \breathe c''4-- | % 25
  des''4-- des''2-- des''4-- | % 26
  ees''4-- ees''2-- ees''4-- | % 27
  ees''4-- ees''2-- \breathe ees''4-- | % 28
  des''4--\> des''2-- des''4-- | % 29
  des''4-- des''2-- des''4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- \breathe c''4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Allegro" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  aes''4-. bes''4-. aes''4-. \tuplet 3/2 { g''8-. bes''8-. aes''8-. } | % 5
  g''4-. g''4-. f''2 | % 6
  \tuplet 3/2 { f''4-. aes''8-. } g''4-. f''2 | % 7
  f''8-. aes''8-. c'''16-. des'''16-. f'''16-. des'''16-. bes''2 \breathe | % 8
  \break
  \mark \default c'''4-.\mp \tuplet 3/2 { bes''4-. aes''8-. } aes''4-. bes''4-. | % 9
  bes''2 des'''4-. c'''4-. | % 10
  c'''4-. ees'''4-. des'''8.-. c'''16-. aes''4-. | % 11
  aes''16-. g''16-. bes''8-. g''4-. aes''2 \breathe | % 12
  aes''4-.\< bes''4-. aes''4-. \tuplet 3/2 { g''8-. bes''8-. aes''8-. } | % 13
  g''4-. g''4-. f''2 | % 14
  \tuplet 3/2 { f''4-. aes''8-. } g''4-. f''2 | % 15
  f''8-.\! aes''8-. c'''16-. des'''16-. f'''16-. des'''16-. bes''2 | % 16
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
  \mark \default ees''4--\f ees''2-- ees''4-- | % 25
  ees''4-- ees''2-- ees''4-- | % 26
  c''4-- c''2-- c''4-- | % 27
  des''4-- des''2-- des''4-- \breathe | % 28
  c''4--\> c''2-- c''4-- | % 29
  des''4-- des''2-- des''4-- | % 30
  bes'4--^\markup { \italic "rit." } bes'2-- bes'4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Tempo di marcia" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key f \major \mark \default c''2--\f c''2-- | % 9
  d''1-- | % 10
  g''2-- g''4 g''4 | % 11
  f''4 f''4 f''2-- | % 12
  e''1--\< \breathe | % 13
  f''2-- f''4 f''4 | % 14
  f''4 d''4 d''2-- | % 15
  c''2--\! c''4 c''4 | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 120 \mark \default d''2-- d''2-- | % 17
  c''1-- | % 18
  c''2-- \breathe c''4 c''4 | % 19
  d''4 d''4 d''2-- | % 20
  g''1--\< | % 21
  f''2-- f''4 f''4 | % 22
  ees''4 ees''4 c''2-- | % 23
  c''2--\! c''4 c''4 | % 24
  \break
  \mark \default r4 ees''4-.\ff r4 ees''4-. | % 25
  r4 d''4-. r4 d''4-. | % 26
  r4 ees''4-. r4 ees''4-. | % 27
  r4 ees''4-. r4 ees''4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 c''4-. r4 c''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 d''4-.\!\mp r4 d''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 94 \mark \default r4 ees''4-.\mf r4 ees''4-. | % 1
  r4 d''4-. r4 d''4-. | % 2
  r4 ees''4-. r4 ees''4-. | % 3
  r4 d''4-. r4 d''4-. | % 4
  r4 ees''4-. r4 ees''4-. | % 5
  r4 d''4-. r4 d''4-. | % 6
  r4 d''4-. r4 d''4-. | % 7
  r4 ees''4-. r4 ees''4-. | % 8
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
  \key ees \major \mark \default ees''4 ees''4 ees''4 ees''4 | % 17
  d''4 d''4 d''2-- | % 18
  g''2-- g''4 g''4 | % 19
  f''4 f''4 f''4 f''4 | % 20
  f''2--\< \breathe f''4 f''4 | % 21
  ees''4 ees''4 ees''4 ees''4 | % 22
  f''4 f''4 f''2-- | % 23
  d''2--\! d''4 d''4 | % 24
  \break
  \mark \default r4 g''2--\f g''4-- | % 25
  r4 g''2-- g''4-- | % 26
  r4 aes''2-- aes''4-- | % 27
  r4 aes''2-- aes''4-- | % 28
  r4 g''2--\> g''4-- | % 29
  r4 f''2-- f''4-- | % 30
  r4 f''2--^\markup { \italic "rit." } f''4-- | % 31
  r4 g''2--\!\mp g''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Allegro maestoso" 2 = 48 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \key g \minor \tempo "Tempo" 4 = 48 \mark \default r4 d''4-.\mp d''4-. | % 9
  r4 d''4-. d''4-. | % 10
  r4 c''4-. c''4-. | % 11
  r4 c''4-. c''4-. | % 12
  r4 bes'4-.\< bes'4-. | % 13
  r4 c''4-. c''4-. | % 14
  r4 c''4-. c''4-. | % 15
  r4 bes'4-.\! bes'4-. | % 16
  \break
  \time 4/4 \key bes \major \tempo "Più mosso" 2 = 51 \mark \default d''2--\f f''2-- | % 17
  f''1-- | % 18
  f''2-- c''4 f''4 | % 19
  ees''4 ees''4 f''2-- \breathe | % 20
  g''1--\< | % 21
  ees''2-- g''4 g''4 | % 22
  ees''4 ees''4 ees''2-- | % 23
  c''2--\! c''4 c''4 | % 24
  \break
  \mark \default r4 d''4-.\ff r4 d''4-. | % 25
  r4 d''4-. r4 d''4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 ees''4-. r4 ees''4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 c''4-. r4 c''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 d''4-.\!\mp r4 d''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key g \minor \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
  R1*5/4 | % 2
  R1*5/4 | % 3
  R1*5/4 | % 4
  R1*5/4 | % 5
  R1*5/4 | % 6
  R1*5/4 | % 7
  R1*5/4 | % 8
  \break
  \mark \default d''1~--\mp d''4 | % 9
  ees''1~-- ees''4 | % 10
  f''1~-- f''4 \breathe | % 11
  f''1~-- f''4 | % 12
  g''1~--\< g''4 | % 13
  g''1~-- g''4 \breathe | % 14
  fis''1~-- fis''4 | % 15
  fis''1~--\! fis''4 | % 16
  \break
  \mark \default g''2\mf \breathe g''2. | % 17
  g''2. f''2 | % 18
  f''2 a''4 f''2 \breathe | % 19
  f''2. g''2 | % 20
  g''2\< g''4 a''4 g''4 | % 21
  g''4 a''8 c'''16 d'''16 c'''4 d'''2 \breathe | % 22
  d'''8 c'''8 bes''4 bes''4 a''2 | % 23
  a''4.\! c'''8 bes''4 g''4 ees''4 | % 24
  \break
  \mark \default d''1~--\f d''4 \breathe | % 25
  ees''1~-- ees''4 | % 26
  f''1~-- f''4 | % 27
  f''1~-- f''4 \breathe | % 28
  g''1~--\> g''4 | % 29
  g''1~-- g''4 | % 30
  a''1~--^\markup { \italic "rit." } a''4 \breathe | % 31
  bes''1~--\!\mp bes''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Latin groove" 4 = 110 \mark \default r8 f''8-.\mf r8 f''8-. r8 f''8-. r8 f''8-. | % 1
  r8 f''8-. r8 f''8-. r4 f''4-. | % 2
  r8 e''8-. r8 e''8-. r8 e''8-. r8 e''8-. | % 3
  r8 f''8-. r8 f''8-. r4 f''4-. | % 4
  r8 f''8-. r8 f''8-. r8 f''8-. r8 f''8-. | % 5
  r8 f''8-. r8 f''8-. r4 f''4-. | % 6
  r8 e''8-. r8 e''8-. r8 e''8-. r8 e''8-. | % 7
  r8 f''8-. r8 f''8-. r4 f''4-. | % 8
  \break
  \key cis \major \mark \default cis''2--\mp cis''2-- | % 9
  eis''1-- | % 10
  fis''2-- fis''4 fis''4 | % 11
  dis''4 dis''4 bis'2-- | % 12
  cis''1--\< \breathe | % 13
  cis''2-- cis''4 cis''4 | % 14
  cis''4 fis''4 fis''2-- | % 15
  eis''2--\! eis''4 eis''4 | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 118 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r8 c'''8-.\f r8 c'''8-. r8 c'''8-. r8 c'''8-. | % 25
  r8 bes''8-. r8 bes''8-. r4 bes''4-. | % 26
  r8 aes''8-. r8 aes''8-. r8 aes''8-. r8 aes''8-. | % 27
  r8 aes''8-. r8 aes''8-. r4 aes''4-. | % 28
  r8 bes''8-.\> r8 bes''8-. r8 bes''8-. r8 bes''8-. | % 29
  r8 bes''8-. r8 bes''8-. r4 bes''4-. | % 30
  r8 bes''8-.^\markup { \italic "rit." } r8 bes''8-. r8 bes''8-. r8 bes''8-. | % 31
  r8 aes''8-.\!\mp r8 aes''8-. r4 aes''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key aes \major \tempo "Allegro" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  aes'2 bes'2 | % 5
  bes'8-. c''4-. aes'8-. bes'2 | % 6
  c''2 des''2 | % 7
  des''4-. ees''4-. ees''8-. c''16-. des''16-. c''4-. | % 8
  \break
  \mark \default \tuplet 3/2 { c''8-.\mp bes'8-. aes'8-. } g'4-. aes'2 \breathe | % 9
  bes'2. c''4-. | % 10
  c''4-. c''8-. des''16-. c''16-. bes'2 | % 11
  aes'8.-. c''16-. bes'4-. c''2 | % 12
  aes'2\< bes'2 | % 13
  bes'8-. c''4-. aes'8-. bes'2 \breathe | % 14
  c''2 des''2 | % 15
  des''4-.\! ees''4-. ees''8-. c''16-. des''16-. c''4-. | % 16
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
  \mark \default aes''4--\f aes''2-- aes''4-- | % 25
  g''4-- g''2-- g''4-- | % 26
  f''4-- f''2-- f''4-- | % 27
  f''4-- f''2-- f''4-- | % 28
  ees''4--\> ees''2-- \breathe ees''4-- | % 29
  f''4-- f''2-- f''4-- | % 30
  ees''4--^\markup { \italic "rit." } ees''2-- ees''4-- | % 31
  c''4--\!\mp c''2-- c''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Listen so no one sticks out: the tune should float and everyone else should support." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key ees \major \tempo "Andante" 4. = 38 \mark \default bes''2--\pp bes''2-- bes''2-- | % 1
  bes''2-- bes''2-- \breathe bes''2-- | % 2
  aes''2-- aes''2-- aes''2-- | % 3
  g''2-- \breathe g''2-- g''2-- | % 4
  g''2-- g''2-- g''2-- \breathe | % 5
  g''2-- g''2-- g''2-- | % 6
  aes''2-- aes''2-- \breathe aes''2-- | % 7
  g''2-- g''2-- g''2-- | % 8
  \break
  \key aes \major \mark \default R1*12/8 | % 9
  R1*12/8 | % 10
  R1*12/8 | % 11
  R1*12/8 | % 12
  R1*12/8 | % 13
  R1*12/8 | % 14
  R1*12/8 | % 15
  R1*12/8 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4. = 41 \mark \default r4 bes'4-.\mp r4 bes'4-. r4 bes'4-. | % 17
  r4 bes'4-. r4 bes'4-. r4 bes'4-. | % 18
  r4 d''4-. r4 d''4-. r4 d''4-. | % 19
  r4 d''4-. r4 d''4-. r4 d''4-. | % 20
  r4 ees''4-.\< r4 ees''4-. r4 ees''4-. | % 21
  r4 ees''4-. r4 ees''4-. r4 ees''4-. | % 22
  r4 f''4-. r4 f''4-. r4 f''4-. | % 23
  r4 d''4-.\! r4 d''4-. r4 d''4-. | % 24
  \break
  \mark \default d''4\p d''4 d''4 f''4 f''4 f''4 | % 25
  ees''4 g''4 g''4 g''4 g''4 g''4 \breathe | % 26
  d''4 d''4 d''4 d''4 d''4 d''4 | % 27
  f''4 d''4 f''4 d''4 d''4 d''4 \breathe | % 28
  ees''4\> ees''4 g''4 g''4 g''4 g''4 | % 29
  f''4 f''4 f''4 c''4 c''4 c''4 \breathe | % 30
  d''4^\markup { \italic "rit." } d''4 d''4 d''4 d''4 d''4 | % 31
  g''4\!\mp g''4 g''4 g''4 g''4 g''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \minor \tempo "March" 4 = 104 \mark \default r4 ees''4-.\mf r4 ees''4-. | % 1
  r4 d''4-. r4 d''4-. | % 2
  r4 c''4-. r4 c''4-. | % 3
  r4 c''4-. r4 c''4-. | % 4
  r4 ees''4-. r4 ees''4-. | % 5
  r4 d''4-. r4 d''4-. | % 6
  r4 b'4-. r4 b'4-. | % 7
  r4 c''4-. r4 c''4-. | % 8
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
  \key c \minor \mark \default ees''2--\f ees''2-- | % 17
  g''1-- | % 18
  d''2-- d''4 f''4 | % 19
  f''4 f''4 d''2-- | % 20
  f''1--\< \breathe | % 21
  d''2-- f''4 f''4 | % 22
  c''4 c''4 ees''2-- | % 23
  d''2--\! d''4 d''4 | % 24
  \break
  \mark \default r4 g''4-.\ff r4 g''4-. | % 25
  r4 g''4-. r4 g''4-. | % 26
  r4 g''4-. r4 g''4-. | % 27
  r4 aes''4-. r4 aes''4-. | % 28
  r4 aes''4-.\> r4 aes''4-. | % 29
  r4 aes''4-. r4 aes''4-. | % 30
  r4 g''4-.^\markup { \italic "rit." } r4 g''4-. | % 31
  r4 g''4-.\!\mp r4 g''4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key aes \major \tempo "Andante" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ees''2.--\mp | % 9
  f''2.-- | % 10
  f''2.-- | % 11
  g''2.-- \breathe | % 12
  aes''2.--\< | % 13
  f''2.-- | % 14
  des''2.-- | % 15
  ees''2.--\! \breathe | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default aes''2.\mf | % 17
  aes''4 \tuplet 3/2 { g''8 f''8 g''8 } f''4 | % 18
  f''8 g''8 ees''4 g''4 | % 19
  g''4 aes''8 bes''4 aes''8 | % 20
  aes''4.\< bes''8 c'''4 \breathe | % 21
  des'''2 ees'''4 | % 22
  des'''8 des'''16 bes''16 c'''4 des'''4 | % 23
  ees'''8\! ees'''8 ees'''4 ees'''4 | % 24
  \break
  \mark \default c''2.--\f | % 25
  des''2.-- \breathe | % 26
  c''2.-- | % 27
  ees''2.-- | % 28
  ees''2.--\> | % 29
  f''2.-- | % 30
  ees''2.--^\markup { \italic "rit." } \breathe | % 31
  c''2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "Allegretto" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  d'''2 \tuplet 3/2 { c'''4-. a''8-. } f''4-. | % 5
  f''2 g''2 | % 6
  g''4-. bes''4-. d'''8.-. ees'''16-. d'''4-. | % 7
  c'''8-. bes''8-. a''16-. bes''16-. d'''16-. c'''16-. a''2 \breathe | % 8
  \break
  \mark \default bes''16-.\mp a''16-. g''8-. a''4-. f''2 | % 9
  f''2 a''2 | % 10
  bes''4. bes''8-. c'''4-. bes''4-. | % 11
  a''4-. g''4-. f''8-. ees''16-. c''16-. c''4-. \breathe | % 12
  d'''2\< \tuplet 3/2 { c'''4-. a''8-. } f''4-. | % 13
  f''2 g''2 | % 14
  g''4-. bes''4-. d'''8.-. ees'''16-. d'''4-. | % 15
  c'''8-.\! bes''8-. a''16-. bes''16-. d'''16-. c'''16-. a''2 | % 16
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
  \mark \default f''4--\f f''2-- f''4-- | % 25
  f''4-- f''2-- f''4-- | % 26
  ees''4-- ees''2-- ees''4-- | % 27
  f''4-- f''2-- f''4-- \breathe | % 28
  f''4--\> f''2-- f''4-- | % 29
  g''4-- g''2-- g''4-- | % 30
  f''4--^\markup { \italic "rit." } f''2-- f''4-- | % 31
  d''4--\!\mp d''2-- d''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Medium swing" 4 = 112 \mark \default r4 g''4-.\mf r4 g''4-. | % 1
  fis''4.-- fis''8-. r2 | % 2
  r4 a''4-. r4 a''4-. | % 3
  g''4.-- g''8-. r2 | % 4
  r4 fis''4-. r4 fis''4-. | % 5
  fis''4.-- fis''8-. r2 | % 6
  r4 fis''4-. r4 fis''4-. | % 7
  g''4.-- g''8-. r2 | % 8
  \break
  \key bes \major \mark \default d''4\mp d''4 d''4 d''4 | % 9
  ees''1-- | % 10
  c''2-- c''4 c''4 | % 11
  c''4 c''4 c''2-- | % 12
  d''2--\< d''4 d''4 \breathe | % 13
  ees''4 ees''4 ees''4 ees''4 | % 14
  f''4 f''4 f''2-- | % 15
  d''2--\! d''4 d''4 | % 16
  \break
  \key g \minor \tempo "Più mosso" 4 = 120 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r4 c''4-.\mf r4 c''4-. | % 25
  bes'4.-- bes'8-. r2 | % 26
  r4 ees''4-. r4 ees''4-. | % 27
  d''4.-- d''8-. r2 | % 28
  r4 bes'4-.\> r4 bes'4-. | % 29
  a'4.-- a'8-. r2 | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  bes'4.--\!\mp bes'8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Bossa nova" 4 = 106 \mark \default r8 g''8-.\mf r8 g''8-. r8 g''8-. r8 g''8-. | % 1
  r8 f''8-. r8 f''8-. r4 f''4-. | % 2
  r8 f''8-. r8 f''8-. r8 f''8-. r8 f''8-. | % 3
  r8 g''8-. r8 g''8-. r4 g''4-. | % 4
  r8 g''8-. r8 g''8-. r8 g''8-. r8 g''8-. | % 5
  r8 f''8-. r8 f''8-. r4 f''4-. | % 6
  r8 d''8-. r8 d''8-. r8 d''8-. r8 d''8-. | % 7
  r8 ees''8-. r8 ees''8-. r4 ees''4-. | % 8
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
  \key ees \major \mark \default r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 17
  r8 aes'8-. r8 aes'8-. r4 aes'4-. | % 18
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 19
  r8 bes'8-. r8 bes'8-. r4 bes'4-. | % 20
  r8 c''8-.\< r8 c''8-. r8 c''8-. r8 c''8-. | % 21
  r8 ees''8-. r8 ees''8-. r4 ees''4-. | % 22
  r8 f''8-. r8 f''8-. r8 f''8-. r8 f''8-. | % 23
  r8 d''8-.\! r8 d''8-. r4 d''4-. | % 24
  \break
  \mark \default d''4\f d''4 d''4 d''4 | % 25
  g''4 g''4 g''2-- | % 26
  f''2-- f''4 f''4 | % 27
  f''4 f''4 f''4 f''4 | % 28
  ees''2--\> \breathe g''4 g''4 | % 29
  f''4 f''4 c''4 c''4 | % 30
  d''4^\markup { \italic "rit." } d''4 d''2-- | % 31
  g''2--\!\mp g''4 g''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones. The meter changes in the second phrase: keep the beat steady through the change." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Straight eighths" 4 = 122 \mark \default r4 f''4->\mf r4 f''4-> | % 1
  r4 f''4-> r4 f''4-> | % 2
  r4 g''4-> r4 g''4-> | % 3
  r4 g''4-> r4 g''8-> g''8-> | % 4
  r4 bes''4-> r4 bes''4-> | % 5
  r4 c'''4-> r4 c'''4-> | % 6
  r4 a''4-> r4 a''4-> | % 7
  r4 bes''4-> r4 bes''8-> bes''8-> | % 8
  \break
  \time 3/4 \key g \minor \tempo "Tempo" 4 = 122 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \key bes \major \tempo "Più mosso" 4 = 131 \mark \default d''2--\f d''2-- | % 17
  c''1-- | % 18
  c''2-- c''4 c''4 | % 19
  c''4 c''4 c''2-- | % 20
  c''1--\< | % 21
  c''2-- ees''4 ees''4 \breathe | % 22
  d''4 d''4 d''2-- | % 23
  ees''2--\! ees''4 ees''4 | % 24
  \break
  \mark \default r4 d''4->\ff r4 d''4-> | % 25
  r4 d''4-> r4 d''4-> | % 26
  r4 ees''4-> r4 ees''4-> | % 27
  r4 ees''4-> r4 ees''8-> ees''8-> | % 28
  r4 d''4->\> r4 d''4-> | % 29
  r4 c''4-> r4 c''4-> | % 30
  r4 c''4->^\markup { \italic "rit." } r4 c''4-> | % 31
  r4 d''4->\!\mp r4 d''8-> d''8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 aes''4-.\mp r4 aes''4-. | % 9
  r4 bes''4-. r4 bes''4-. | % 10
  r4 g''4-. r4 g''4-. | % 11
  r4 aes''4-. r4 aes''4-. | % 12
  r4 aes''4-.\< r4 aes''4-. | % 13
  r4 bes''4-. r4 bes''4-. | % 14
  r4 c'''4-. r4 c'''4-. | % 15
  r4 c'''4-.\! r4 c'''4-. | % 16
  \break
  \mark \default c''2.\mf des''4 | % 17
  des''4 c''16 des''16 c''16 c''16 c''4 ees''4 | % 18
  ees''8. g''16 f''4 aes''2 \breathe | % 19
  aes''16 g''16 ees''16 des''16 c''4 des''2 | % 20
  des''4\< ees''4 g''16 aes''16 g''8 bes''4 | % 21
  bes''8 aes''8 f''16 des''16 c''16 c''16 des''2 \breathe | % 22
  c''2 \tuplet 3/2 { c''4 c''8 } c''4 | % 23
  c''4.\! des''8 e''2 | % 24
  \break
  \mark \default c''4--\f c''2-- \breathe c''4-- | % 25
  des''4-- des''2-- des''4-- | % 26
  ees''4-- ees''2-- ees''4-- | % 27
  ees''4-- ees''2-- \breathe ees''4-- | % 28
  f''4--\> f''2-- f''4-- | % 29
  f''4-- f''2-- f''4-- | % 30
  g''4--^\markup { \italic "rit." } g''2-- \breathe g''4-- | % 31
  aes''4--\!\mp aes''2-- aes''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  The key signature changes spelling for the second half (an enharmonic change): the pitches stay the same, only the notation changes." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key aes \major \tempo "Alla marcia" 4 = 108 \mark \default r8 c''8-.\mf r8 c''8-. | % 1
  r8 bes'8-. r8 bes'8-. | % 2
  r8 bes'8-. r8 bes'8-. | % 3
  r8 c''8-. r8 c''8-. | % 4
  r8 des''8-. r8 des''8-. | % 5
  r8 c''8-. r8 c''8-. | % 6
  r8 des''8-. r8 des''8-. | % 7
  r8 c''8-. r8 c''8-. | % 8
  \break
  \key c \major \mark \default e''4\f g''4 | % 9
  d''4 d''4 \breathe | % 10
  d''4 f''4 | % 11
  g''4 g''4 | % 12
  e''4\< g''4 | % 13
  f''4 f''4 | % 14
  g''4 g''4 | % 15
  e''4\! e''4 | % 16
  \break
  \key aes \major \tempo "Più mosso" 4 = 116 \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default f''4\ff des''4 | % 25
  c''4 c''4 | % 26
  des''4 ees''4 | % 27
  c''4 c''4 | % 28
  des''4\> des''4 | % 29
  f''4 f''4 | % 30
  g''4^\markup { \italic "rit." } g''4 | % 31
  c''4\!\mp c''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  f''4-. a''4-. f''16-. g''16-. ees''8-. f''4-. | % 5
  f''4-. f''4-. g''4. bes''8-. | % 6
  bes''4-. g''8-. bes''4-. d'''4. | % 7
  c'''16-. d'''16-. bes''8-. a''4-. g''2 \breathe | % 8
  \break
  \mark \default \tuplet 3/2 { f''8-.\mp a''8-. bes''8-. } a''4-. c'''2 | % 9
  c'''8-. a''16-. f''16-. ees''4-. g''2 | % 10
  g''8-. f''4-. g''8-. a''2 | % 11
  a''4-. bes''16-. c'''16-. ees'''16-. d'''16-. c'''4-. bes''4-. \breathe | % 12
  f''4-.\< a''4-. f''16-. g''16-. ees''8-. f''4-. | % 13
  f''4-. f''4-. g''4. bes''8-. | % 14
  bes''4-. g''8-. bes''4-. d'''4. | % 15
  c'''16-.\! d'''16-. bes''8-. a''4-. g''2 | % 16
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
  \mark \default d''4--\f d''2-- d''4-- | % 25
  f''4-- f''2-- f''4-- | % 26
  g''4-- g''2-- g''4-- | % 27
  f''4-- f''2-- \breathe f''4-- | % 28
  f''4--\> f''2-- f''4-- | % 29
  g''4-- g''2-- g''4-- | % 30
  f''4--^\markup { \italic "rit." } f''2-- f''4-- | % 31
  d''4--\!\mp d''2-- \breathe d''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 12/8 \key c \minor \tempo "Jig tempo" 4. = 44 \mark \default R1*12/8 | % 1
  R1*12/8 | % 2
  R1*12/8 | % 3
  R1*12/8 | % 4
  R1*12/8 | % 5
  R1*12/8 | % 6
  R1*12/8 | % 7
  R1*12/8 | % 8
  \break
  \key g \minor \mark \default d''4\mp d''4 d''4 d''4 d''4 d''4 | % 9
  ees''4 ees''4 c''4 ees''4 ees''4 ees''4 \breathe | % 10
  d''4 d''4 d''4 c''4 c''4 d''4 | % 11
  d''4 d''4 d''4 d''4 d''4 d''4 \breathe | % 12
  fis''4\< fis''4 fis''4 d''4 d''4 c''4 | % 13
  g''4 g''4 g''4 ees''4 ees''4 ees''4 \breathe | % 14
  c''4 c''4 c''4 c''4 c''4 ees''4 | % 15
  d''4\! d''4 d''4 d''4 d''4 d''4 \breathe | % 16
  \break
  \key c \minor \tempo "Più mosso" 4. = 47 \mark \default d''4\f d''4 d''4 d''4 d''4 f''4 | % 17
  c''4 c''4 ees''4 c''4 c''4 ees''4 | % 18
  d''4 d''4 d''4 d''4 d''4 d''4 \breathe | % 19
  ees''4 ees''4 c''4 ees''4 ees''4 g''4 | % 20
  f''4\< f''4 f''4 d''4 d''4 d''4 | % 21
  c''4 c''4 ees''4 c''4 c''4 c''4 \breathe | % 22
  c''4 c''4 c''4 f''4 f''4 c''4 | % 23
  d''4\! d''4 d''4 d''4 d''4 d''4 | % 24
  \break
  \mark \default r8 aes''8-.\mf aes''8-. r8 aes''8-. aes''8-. r2. | % 25
  r8 g''8-. g''8-. r8 g''8-. g''8-. r2. | % 26
  r8 f''8-. f''8-. r8 f''8-. f''8-. r2. | % 27
  r8 ees''8-. ees''8-. r8 ees''8-. ees''8-. r2. | % 28
  r8 f''8-.\> f''8-. r8 f''8-. f''8-. r2. | % 29
  r8 f''8-. f''8-. r8 f''8-. f''8-. r2. | % 30
  r8 f''8-.^\markup { \italic "rit." } f''8-. r8 f''8-. f''8-. r2. | % 31
  r8 ees''8-.\!\mp ees''8-. r8 ees''8-. ees''8-. r2. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key aes \major \tempo "Easy swing" 4 = 114 \mark \default r4 ees''4-.\mf r4 ees''4-. | % 1
  ees''4.-- ees''8-. r2 | % 2
  r4 des''4-. r4 des''4-. | % 3
  c''4.-- c''8-. r2 | % 4
  r4 des''4-. r4 des''4-. | % 5
  ees''4.-- ees''8-. r2 | % 6
  r4 des''4-. r4 des''4-. | % 7
  c''4.-- c''8-. r2 | % 8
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
  \key aes \major \mark \default r4 ees''4-.\f r4 ees''4-. | % 17
  ees''4.-- ees''8-. r2 | % 18
  r4 ees''4-. r4 ees''4-. | % 19
  des''4.-- des''8-. r2 | % 20
  r4 c''4-.\< r4 c''4-. | % 21
  des''4.-- des''8-. r2 | % 22
  r4 des''4-. r4 des''4-. | % 23
  ees''4.--\! ees''8-. r2 | % 24
  \break
  \mark \default c''2--\mf ees''2-- | % 25
  f''4 f''4 f''2-- | % 26
  ees''2-- ees''4 ees''4 | % 27
  ees''4 ees''4 ees''4 ees''4 | % 28
  c''1--\> \breathe | % 29
  f''2-- f''4 f''4 | % 30
  g''4^\markup { \italic "rit." } g''4 g''2-- | % 31
  c''2--\!\mp c''4 c''4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3,2 5/4 \key ees \major \tempo "Moderato" 4 = 60 \mark \default R1*5/4 | % 1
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
  g''1~-- g''4 \breathe | % 11
  g''1~-- g''4 | % 12
  ees''1~--\< ees''4 | % 13
  ees''1~-- ees''4 \breathe | % 14
  ees''1~-- ees''4 | % 15
  d''1~--\! d''4 | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default ees''2\mf \breathe d''4 ees''8 g''8 ees''4 | % 17
  f''4. g''8 aes''4 bes''4 bes''4 | % 18
  c'''2 aes''2. \breathe | % 19
  g''2 aes''4 bes''2 | % 20
  aes''2.\< bes''2 | % 21
  bes''2 \breathe bes''2. | % 22
  aes''2. g''2 | % 23
  f''4.\! d''8 c''4 d''4 c''4 \breathe | % 24
  \break
  \mark \default bes''1~--\f bes''4 | % 25
  bes''1~-- bes''4 | % 26
  g''1~-- g''4 \breathe | % 27
  g''1~-- g''4 | % 28
  aes''1~--\> aes''4 | % 29
  g''1~-- g''4 \breathe | % 30
  f''1~--^\markup { \italic "rit." } f''4 | % 31
  g''1~--\!\mp g''4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Alto Saxophone 1 — The Daily Read: Book 4 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  c''4-. c''8-. d''8-. ees''4-. g''4-. | % 5
  f''4-. ees''4-. g''4-. \tuplet 3/2 { aes''8-. aes''8-. bes''8-. } | % 6
  \tuplet 3/2 { bes''4-. aes''8-. } bes''4-. d'''2 | % 7
  d'''4. c'''8-. b''2 \breathe | % 8
  \break
  \mark \default c'''4-.\mp bes''8-. aes''4-. aes''8-. bes''4-. | % 9
  c'''2 bes''8-. aes''8-. bes''4-. | % 10
  bes''2 d'''4. d'''8-. | % 11
  d'''2 c'''4-. b''4-. \breathe | % 12
  c''4-.\< c''8-. d''8-. ees''4-. g''4-. | % 13
  f''4-. ees''4-. g''4-. \tuplet 3/2 { aes''8-. aes''8-. bes''8-. } | % 14
  \tuplet 3/2 { bes''4-. aes''8-. } bes''4-. d'''2 | % 15
  d'''4.\! c'''8-. b''2 | % 16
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
  \mark \default g''4--\f g''2-- g''4-- | % 25
  aes''4-- aes''2-- aes''4-- | % 26
  bes''4-- bes''2-- bes''4-- | % 27
  b''4-- b''2-- b''4-- \breathe | % 28
  g''4--\> g''2-- g''4-- | % 29
  aes''4-- aes''2-- aes''4-- | % 30
  g''4--^\markup { \italic "rit." } g''2-- g''4-- | % 31
  g''4--\!\mp g''2-- g''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro maestoso" 2 = 54 \mark \default d''4\f d''2 d''4 | % 1
  f''4 f''4 f''2 | % 2
  fis''4 fis''2 fis''4 | % 3
  g''4 g''4 g''2 | % 4
  g''2. \breathe g''4 | % 5
  f''4 f''4 f''2 | % 6
  fis''4 fis''2 fis''4 | % 7
  g''1 | % 8
  \break
  \key bes \major \mark \default f''2--\mp d''2-- | % 9
  ees''1-- \breathe | % 10
  ees''2-- c''4 ees''4 | % 11
  d''4 d''4 f''2-- | % 12
  g''1--\< | % 13
  f''2-- ees''4 c''4 | % 14
  f''4 f''4 f''2-- \breathe | % 15
  d''2--\! d''4 d''4 | % 16
  \break
  \key g \minor \tempo "Più mosso" 2 = 58 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default d''4\ff d''4 g''4 g''4 | % 25
  ees''4 ees''4 g''2-- | % 26
  fis''2-- fis''4 fis''4 | % 27
  d''4 d''4 c''4 c''4 | % 28
  g''1--\> | % 29
  f''2-- \breathe f''4 f''4 | % 30
  fis''4^\markup { \italic "rit." } fis''4 fis''2-- | % 31
  d''2--\!\mp d''4 d''4 | % 32
 \bar "|." } }
 } }

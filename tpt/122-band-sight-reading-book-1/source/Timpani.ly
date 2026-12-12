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

\bookpart {  \header { title = "No. 1" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Easy swing" 4 = 120 \mark \default ees,4-.\mf r4 ees,4-. r4 | % 1
  ees,4-. r8 ees,4-. r8 r4 | % 2
  ees,4-. r4 ees,4-. r4 | % 3
  bes,4-. r4 bes,4-. r4 | % 4
  ees,4-. r4 ees,4-. r4 | % 5
  ees,4-. r8 ees,4-. r8 r4 | % 6
  bes,4-. r4 bes,4-. r4 | % 7
  ees,4-. r4 ees,4-. r4 | % 8
  \break
  \mark \default aes,4-.\mp r4 aes,4-. r4 | % 9
  aes,4-. r8 aes,4-. r8 r4 | % 10
  ees,4-. r4 ees,4-. r4 | % 11
  aes,4-. r4 aes,4-. r4 | % 12
  aes,4-.\< r4 aes,4-. r4 | % 13
  aes,4-. r8 aes,4-. r8 r4 | % 14
  aes,4-. r4 aes,4-. r4 | % 15
  aes,4-.\! r4 aes,4-. r4 | % 16
  \break
  \mark \default bes,4-.\f r4 bes,4-. r4 | % 17
  ees,4-. r8 ees,4-. r8 r4 | % 18
  ees,4-. r4 ees,4-. r4 | % 19
  bes,4-. r4 bes,4-. r4 | % 20
  bes,4-.\< r4 bes,4-. r4 | % 21
  ees,4-. r8 ees,4-. r8 r4 | % 22
  ees,4-. r4 ees,4-. r4 | % 23
  bes,4-.\! r4 bes,4-. r4 | % 24
  \break
  \mark \default ees,4-.\mf r4 ees,4-. r4 | % 25
  ees,4-. r8 ees,4-. r8 r4 | % 26
  ees,4-. r4 ees,4-. r4 | % 27
  ees,4-. r4 ees,4-. r4 | % 28
  ees,4-.\> r4 ees,4-. r4 | % 29
  ees,4-. r8 ees,4-. r8 r4 | % 30
  bes,4-.^\markup { \italic "rit." } r4 bes,4-. r4 | % 31
  ees,4-.\!\mp r4 ees,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Tempo di valse" 4 = 116 \mark \default g,4-.\mp r4 r4 | % 1
  d,4-. r4 r4 | % 2
  g,4-. r4 g,4-. | % 3
  g,4-. r4 r4 | % 4
  g,4-. r4 r4 | % 5
  g,4-. r4 r4 | % 6
  d,4-. r4 d,4-. | % 7
  g,4-. r4 r4 | % 8
  \break
  \mark \default g,4-.\mf r4 r4 | % 9
  g,4-. r4 r4 | % 10
  g,4-. r4 g,4-. | % 11
  d,4-. r4 r4 | % 12
  g,4-.\< r4 r4 | % 13
  g,4-. r4 r4 | % 14
  g,4-. r4 g,4-. | % 15
  d,4-.\! r4 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default g,4-.\f r4 r4 | % 17
  g,4-. r4 r4 | % 18
  g,4-. r4 g,4-. | % 19
  d,4-. r4 r4 | % 20
  g,4-.\< r4 r4 | % 21
  d,4-. r4 r4 | % 22
  g,4-. r4 g,4-. | % 23
  d,4-.\! r4 r4 | % 24
  \break
  \mark \default g,2.--\mf | % 25
  R1*3/4 | % 26
  g,2.-- | % 27
  R1*3/4 | % 28
  g,2.--\> | % 29
  R1*3/4 | % 30
  d,2.--^\markup { \italic "rit." } | % 31
  g,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 58 \mark \default bes,2.--\p | % 1
  R1*3/4 | % 2
  bes,2.-- | % 3
  R1*3/4 | % 4
  bes,2.-- | % 5
  R1*3/4 | % 6
  bes,2.-- | % 7
  f,2.-- | % 8
  \break
  \mark \default bes,2.--\mp | % 9
  R1*3/4 | % 10
  bes,2.-- | % 11
  R1*3/4 | % 12
  bes,2.--\< | % 13
  R1*3/4 | % 14
  bes,2.-- | % 15
  f,2.--\! | % 16
  \break
  \mark \default bes,2.--\mf | % 17
  R1*3/4 | % 18
  bes,2.-- | % 19
  R1*3/4 | % 20
  bes,2.--\< | % 21
  R1*3/4 | % 22
  bes,2.-- | % 23
  f,2.--\! | % 24
  \break
  \mark \default bes,2.--\f | % 25
  R1*3/4 | % 26
  bes,2.-- | % 27
  R1*3/4 | % 28
  bes,2.--\> | % 29
  R1*3/4 | % 30
  f,2.--^\markup { \italic "rit." } | % 31
  bes,2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Strong strokes on the first note of each bar and a rolled-sounding build into the finish, tonic or dominant. Play with the brass." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegro maestoso" 2 = 46 \mark \default bes,1--\f | % 1
  R1*2/2 | % 2
  f,1-- | % 3
  R1*2/2 | % 4
  bes,1-- | % 5
  R1*2/2 | % 6
  f,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default f,1--\mp | % 9
  R1*2/2 | % 10
  c1-- | % 11
  R1*2/2 | % 12
  f,1--\< | % 13
  R1*2/2 | % 14
  f,1-- | % 15
  f,1--\! | % 16
  \break
  \tempo "Più mosso" 2 = 49 \mark \default bes,1--\f | % 17
  R1*2/2 | % 18
  f,1-- | % 19
  R1*2/2 | % 20
  f,1--\< | % 21
  R1*2/2 | % 22
  bes,1-- | % 23
  f,1--\! | % 24
  \break
  \mark \default bes,2-.\ff bes,2-. | % 25
  bes,2.-. bes,4-. | % 26
  bes,2-. bes,2-. | % 27
  f,2-. f,2-. | % 28
  bes,2-.\> bes,2-. | % 29
  bes,2.-. bes,4-. | % 30
  f,2-.^\markup { \italic "rit." } f,2-. | % 31
  bes,2-.\!\mp bes,2-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 82 \mark \default d,1--\mp | % 1
  R1*2/2 | % 2
  d,1-- | % 3
  R1*2/2 | % 4
  d,1-- | % 5
  R1*2/2 | % 6
  d,1-- | % 7
  a,1-- | % 8
  \break
  \mark \default d,1-- | % 9
  R1*2/2 | % 10
  d,1-- | % 11
  R1*2/2 | % 12
  d,1--\< | % 13
  R1*2/2 | % 14
  d,1-- | % 15
  a,1--\! | % 16
  \break
  \mark \default d,1--\mf | % 17
  R1*2/2 | % 18
  d,1-- | % 19
  R1*2/2 | % 20
  d,1--\< | % 21
  R1*2/2 | % 22
  d,1-- | % 23
  a,1--\! | % 24
  \break
  \mark \default d,1--\f | % 25
  R1*2/2 | % 26
  d,1-- | % 27
  R1*2/2 | % 28
  d,1--\> | % 29
  R1*2/2 | % 30
  a,1--^\markup { \italic "rit." } | % 31
  d,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Latin groove" 4 = 102 \mark \default f,4.--\mf f,8-. r2 | % 1
  f,4.-- f,8-. f,4.-- r8 | % 2
  f,4.-- f,8-. r2 | % 3
  f,4.-- f,8-. f,4.-- r8 | % 4
  c4.-- c8-. r2 | % 5
  f,4.-- f,8-. f,4.-- r8 | % 6
  c4.-- c8-. r2 | % 7
  f,4.-- f,8-. f,4.-- r8 | % 8
  \break
  \mark \default f,4.--\mp f,8-. r2 | % 9
  f,4.-- f,8-. f,4.-- r8 | % 10
  f,4.-- f,8-. r2 | % 11
  c4.-- c8-. c4.-- r8 | % 12
  f,4.--\< f,8-. r2 | % 13
  f,4.-- f,8-. f,4.-- r8 | % 14
  f,4.-- f,8-. r2 | % 15
  c4.--\! c8-. c4.-- r8 | % 16
  \break
  \tempo "Più mosso" 4 = 110 \mark \default f,4.--\mf f,8-. r2 | % 17
  f,4.-- f,8-. f,4.-- r8 | % 18
  f,4.-- f,8-. r2 | % 19
  f,4.-- f,8-. f,4.-- r8 | % 20
  f,4.--\< f,8-. r2 | % 21
  c4.-- c8-. c4.-- r8 | % 22
  f,4.-- f,8-. r2 | % 23
  c4.--\! c8-. c4.-- r8 | % 24
  \break
  \mark \default f,4.--\f f,8-. r2 | % 25
  f,4.-- f,8-. f,4.-- r8 | % 26
  f,4.-- f,8-. r2 | % 27
  f,4.-- f,8-. f,4.-- r8 | % 28
  f,4.--\> f,8-. r2 | % 29
  f,4.-- f,8-. f,4.-- r8 | % 30
  c4.--^\markup { \italic "rit." } c8-. r2 | % 31
  f,4.--\!\mp f,8-. f,4.-- r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Rock" 4 = 120 \mark \default f,4-.\mf r4 f,4-. r4 | % 1
  f,4-. r4 f,4-. r4 | % 2
  f,4-. r4 f,4-. r4 | % 3
  f,4-. r4 f,4-. r4 | % 4
  f,4-. r4 f,4-. r4 | % 5
  f,4-. r4 f,4-. r4 | % 6
  c4-. r4 c4-. r4 | % 7
  f,4-. r4 f,4-. r4 | % 8
  \break
  \mark \default bes,4-.\mp r4 bes,4-. r4 | % 9
  bes,4-. r4 bes,4-. r4 | % 10
  bes,4-. r4 bes,4-. r4 | % 11
  f,4-. r4 f,4-. r4 | % 12
  bes,4-.\< r4 bes,4-. r4 | % 13
  bes,4-. r4 bes,4-. r4 | % 14
  bes,4-. r4 bes,4-. r4 | % 15
  bes,4-.\! r4 bes,4-. r4 | % 16
  \break
  \mark \default f,4-.\f r4 f,4-. r4 | % 17
  f,4-. r4 f,4-. r4 | % 18
  f,4-. r4 f,4-. r4 | % 19
  f,4-. r4 f,4-. r4 | % 20
  c4-.\< r4 c4-. r4 | % 21
  f,4-. r4 f,4-. r4 | % 22
  f,4-. r4 f,4-. r4 | % 23
  c4-.\! r4 c4-. r4 | % 24
  \break
  \mark \default f,4-.\ff r4 f,4-. r4 | % 25
  f,4-. r4 f,4-. r4 | % 26
  f,4-. r4 f,4-. r4 | % 27
  f,4-. r4 f,4-. r4 | % 28
  f,4-.\> r4 f,4-. r4 | % 29
  f,4-. r4 f,4-. r4 | % 30
  c4-.^\markup { \italic "rit." } r4 c4-. r4 | % 31
  f,4-.\!\mp r4 f,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 64 \mark \default aes,1--\p | % 1
  R1*4/4 | % 2
  aes,1-- | % 3
  R1*4/4 | % 4
  aes,1-- | % 5
  R1*4/4 | % 6
  aes,1-- | % 7
  ees,1-- | % 8
  \break
  \mark \default aes,1--\mp | % 9
  R1*4/4 | % 10
  aes,1-- | % 11
  R1*4/4 | % 12
  aes,1--\< | % 13
  R1*4/4 | % 14
  aes,1-- | % 15
  ees,1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default aes,1--\mf | % 17
  R1*4/4 | % 18
  aes,1-- | % 19
  R1*4/4 | % 20
  aes,1--\< | % 21
  R1*4/4 | % 22
  aes,1-- | % 23
  ees,1--\! | % 24
  \break
  \mark \default aes,1--\f | % 25
  R1*4/4 | % 26
  aes,1-- | % 27
  R1*4/4 | % 28
  aes,1--\> | % 29
  R1*4/4 | % 30
  ees,1--^\markup { \italic "rit." } | % 31
  aes,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Moderato" 4 = 96 \mark \default c1--\mp | % 1
  R1*2/2 | % 2
  c1-- | % 3
  R1*2/2 | % 4
  c1-- | % 5
  R1*2/2 | % 6
  c1-- | % 7
  g,1-- | % 8
  \break
  \mark \default c1-- | % 9
  R1*2/2 | % 10
  c1-- | % 11
  R1*2/2 | % 12
  c1--\< | % 13
  R1*2/2 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \mark \default c1--\mf | % 17
  R1*2/2 | % 18
  c1-- | % 19
  R1*2/2 | % 20
  c1--\< | % 21
  R1*2/2 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\f | % 25
  R1*2/2 | % 26
  c1-- | % 27
  R1*2/2 | % 28
  c1--\> | % 29
  R1*2/2 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegro moderato" 4 = 118 \mark \default ees,1--\mf | % 1
  R1*4/4 | % 2
  ees,1-- | % 3
  R1*4/4 | % 4
  ees,1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  ees,1-- | % 8
  \break
  \mark \default bes,1--\mp | % 9
  R1*4/4 | % 10
  bes,1-- | % 11
  R1*4/4 | % 12
  bes,1--\< | % 13
  R1*4/4 | % 14
  bes,1-- | % 15
  bes,1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 127 \mark \default ees,1--\mf | % 17
  R1*4/4 | % 18
  bes,1-- | % 19
  R1*4/4 | % 20
  ees,1--\< | % 21
  R1*4/4 | % 22
  ees,1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees,1--\f | % 25
  R1*4/4 | % 26
  ees,1-- | % 27
  R1*4/4 | % 28
  ees,1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Strong strokes on the first note of each bar and a rolled-sounding build into the finish, tonic or dominant. Play with the brass." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Moderato" 2 = 52 \mark \default des1--\f | % 1
  R1*2/2 | % 2
  des1-- | % 3
  R1*2/2 | % 4
  des1-- | % 5
  R1*2/2 | % 6
  aes,1-- | % 7
  des1-- | % 8
  \break
  \mark \default ges,1--\mp | % 9
  R1*2/2 | % 10
  des1-- | % 11
  R1*2/2 | % 12
  ges,1--\< | % 13
  R1*2/2 | % 14
  ges,1-- | % 15
  ges,1--\! | % 16
  \break
  \mark \default des1--\f | % 17
  R1*2/2 | % 18
  aes,1-- | % 19
  R1*2/2 | % 20
  des1--\< | % 21
  R1*2/2 | % 22
  des1-- | % 23
  aes,1--\! | % 24
  \break
  \mark \default des2-.\ff des2-. | % 25
  aes,2.-. aes,4-. | % 26
  des2-. des2-. | % 27
  des2-. des2-. | % 28
  des2-.\> des2-. | % 29
  des2.-. des4-. | % 30
  aes,2-.^\markup { \italic "rit." } aes,2-. | % 31
  des2-.\!\mp des2-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Andante" 4 = 76 \mark \default c1--\p | % 1
  R1*2/2 | % 2
  c1-- | % 3
  R1*2/2 | % 4
  g,1-- | % 5
  R1*2/2 | % 6
  g,1-- | % 7
  c1-- | % 8
  \break
  \mark \default g,1--\mp | % 9
  R1*2/2 | % 10
  c1-- | % 11
  R1*2/2 | % 12
  g,1--\< | % 13
  R1*2/2 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 82 \mark \default c1--\f | % 17
  R1*2/2 | % 18
  c1-- | % 19
  R1*2/2 | % 20
  c1--\< | % 21
  R1*2/2 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\mf | % 25
  R1*2/2 | % 26
  c1-- | % 27
  R1*2/2 | % 28
  c1--\> | % 29
  R1*2/2 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 72 \mark \default f,1--\p | % 1
  R1*4/4 | % 2
  f,1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  f,1-- | % 7
  c1-- | % 8
  \break
  \mark \default f,1--\mp | % 9
  R1*4/4 | % 10
  f,1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  f,1-- | % 15
  c1--\! | % 16
  \break
  \mark \default f,1--\mf | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  f,1--\< | % 21
  R1*4/4 | % 22
  f,1-- | % 23
  c1--\! | % 24
  \break
  \mark \default f,1--\f | % 25
  R1*4/4 | % 26
  f,1-- | % 27
  R1*4/4 | % 28
  f,1--\> | % 29
  R1*4/4 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Straight eighths" 4 = 116 \mark \default aes,4-.\mf r4 aes,4-. r4 | % 1
  ees,4-. r4 ees,4-. r4 | % 2
  aes,4-. r4 aes,4-. r4 | % 3
  aes,4-. r4 aes,4-. r4 | % 4
  ees,4-. r4 ees,4-. r4 | % 5
  aes,4-. r4 aes,4-. r4 | % 6
  ees,4-. r4 ees,4-. r4 | % 7
  aes,4-. r4 aes,4-. r4 | % 8
  \break
  \mark \default ees,4-.\mp r4 ees,4-. r4 | % 9
  bes,4-. r4 bes,4-. r4 | % 10
  bes,4-. r4 bes,4-. r4 | % 11
  ees,4-. r4 ees,4-. r4 | % 12
  ees,4-.\< r4 ees,4-. r4 | % 13
  ees,4-. r4 ees,4-. r4 | % 14
  ees,4-. r4 ees,4-. r4 | % 15
  ees,4-.\! r4 ees,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default ees,4-.\f r4 ees,4-. r4 | % 17
  aes,4-. r4 aes,4-. r4 | % 18
  aes,4-. r4 aes,4-. r4 | % 19
  aes,4-. r4 aes,4-. r4 | % 20
  ees,4-.\< r4 ees,4-. r4 | % 21
  aes,4-. r4 aes,4-. r4 | % 22
  aes,4-. r4 aes,4-. r4 | % 23
  ees,4-.\! r4 ees,4-. r4 | % 24
  \break
  \mark \default aes,4-.\ff r4 aes,4-. r4 | % 25
  ees,4-. r4 ees,4-. r4 | % 26
  aes,4-. r4 aes,4-. r4 | % 27
  aes,4-. r4 aes,4-. r4 | % 28
  aes,4-.\> r4 aes,4-. r4 | % 29
  aes,4-. r4 aes,4-. r4 | % 30
  ees,4-.^\markup { \italic "rit." } r4 ees,4-. r4 | % 31
  aes,4-.\!\mp r4 aes,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 98 \mark \default g,1--\mp | % 1
  R1*4/4 | % 2
  g,1-- | % 3
  R1*4/4 | % 4
  g,1-- | % 5
  R1*4/4 | % 6
  g,1-- | % 7
  d,1-- | % 8
  \break
  \mark \default g,1-- | % 9
  R1*4/4 | % 10
  g,1-- | % 11
  R1*4/4 | % 12
  g,1--\< | % 13
  R1*4/4 | % 14
  g,1-- | % 15
  d,1--\! | % 16
  \break
  \mark \default g,1--\mf | % 17
  R1*4/4 | % 18
  g,1-- | % 19
  R1*4/4 | % 20
  g,1--\< | % 21
  R1*4/4 | % 22
  g,1-- | % 23
  d,1--\! | % 24
  \break
  \mark \default g,1--\f | % 25
  R1*4/4 | % 26
  g,1-- | % 27
  R1*4/4 | % 28
  g,1--\> | % 29
  R1*4/4 | % 30
  d,1--^\markup { \italic "rit." } | % 31
  g,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests { \time 2/4 \tempo "Alla marcia" 4 = 114 \mark \default bes,4-.\mf bes,4-. | % 1
  bes,4.-. bes,8-. | % 2
  f,4-. f,4-. | % 3
  f,4-. f,4-. | % 4
  bes,4-. bes,4-. | % 5
  bes,4.-. bes,8-. | % 6
  f,4-. f,4-. | % 7
  bes,4-. bes,4-. | % 8
  \break
  \mark \default f,4-.\f f,4-. | % 9
  bes,4.-. bes,8-. | % 10
  bes,4-. bes,4-. | % 11
  bes,4-. bes,4-. | % 12
  bes,4-.\< bes,4-. | % 13
  bes,4.-. bes,8-. | % 14
  bes,4-. bes,4-. | % 15
  f,4-.\! f,4-. | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default bes,4-. bes,4-. | % 17
  bes,4.-. bes,8-. | % 18
  bes,4-. bes,4-. | % 19
  f,4-. f,4-. | % 20
  bes,4-.\< bes,4-. | % 21
  bes,4.-. bes,8-. | % 22
  bes,4-. bes,4-. | % 23
  f,4-.\! f,4-. | % 24
  \break
  \mark \default bes,4-.\ff bes,4-. | % 25
  bes,4.-. bes,8-. | % 26
  f,4-. f,4-. | % 27
  f,4-. f,4-. | % 28
  bes,4-.\> bes,4-. | % 29
  bes,4.-. bes,8-. | % 30
  f,4-.^\markup { \italic "rit." } f,4-. | % 31
  bes,4-.\!\mp bes,4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Vivace" 4 = 116 \mark \default ees,1--\mf | % 1
  R1*4/4 | % 2
  ees,1-- | % 3
  R1*4/4 | % 4
  bes,1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  ees,1-- | % 8
  \break
  \mark \default aes,1--\mp | % 9
  R1*4/4 | % 10
  aes,1-- | % 11
  R1*4/4 | % 12
  aes,1--\< | % 13
  R1*4/4 | % 14
  aes,1-- | % 15
  aes,1--\! | % 16
  \break
  \mark \default ees,1--\mf | % 17
  R1*4/4 | % 18
  ees,1-- | % 19
  R1*4/4 | % 20
  bes,1--\< | % 21
  R1*4/4 | % 22
  ees,1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees,1--\f | % 25
  R1*4/4 | % 26
  bes,1-- | % 27
  R1*4/4 | % 28
  ees,1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 58 \mark \default d,2.--\p | % 1
  R1*3/4 | % 2
  d,2.-- | % 3
  R1*3/4 | % 4
  d,2.-- | % 5
  R1*3/4 | % 6
  d,2.-- | % 7
  a,2.-- | % 8
  \break
  \mark \default d,2.--\mp | % 9
  R1*3/4 | % 10
  d,2.-- | % 11
  R1*3/4 | % 12
  d,2.--\< | % 13
  R1*3/4 | % 14
  d,2.-- | % 15
  a,2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default d,2.--\mf | % 17
  R1*3/4 | % 18
  d,2.-- | % 19
  R1*3/4 | % 20
  d,2.--\< | % 21
  R1*3/4 | % 22
  d,2.-- | % 23
  a,2.--\! | % 24
  \break
  \mark \default d,2.--\f | % 25
  R1*3/4 | % 26
  d,2.-- | % 27
  R1*3/4 | % 28
  d,2.--\> | % 29
  R1*3/4 | % 30
  a,2.--^\markup { \italic "rit." } | % 31
  d,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegro" 4 = 82 \mark \default f,1--\mp | % 1
  R1*4/4 | % 2
  f,1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  f,1-- | % 7
  c1-- | % 8
  \break
  \mark \default f,1-- | % 9
  R1*4/4 | % 10
  f,1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  f,1-- | % 15
  c1--\! | % 16
  \break
  \mark \default f,1--\mf | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  f,1--\< | % 21
  R1*4/4 | % 22
  f,1-- | % 23
  c1--\! | % 24
  \break
  \mark \default f,1--\f | % 25
  R1*4/4 | % 26
  f,1-- | % 27
  R1*4/4 | % 28
  f,1--\> | % 29
  R1*4/4 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Tempo di valse" 4 = 132 \mark \default bes,4-.\mp r4 r4 | % 1
  bes,4-. r4 r4 | % 2
  bes,4-. r4 bes,4-. | % 3
  bes,4-. r4 r4 | % 4
  bes,4-. r4 r4 | % 5
  bes,4-. r4 r4 | % 6
  f,4-. r4 f,4-. | % 7
  bes,4-. r4 r4 | % 8
  \break
  \mark \default f,4-.\mf r4 r4 | % 9
  f,4-. r4 r4 | % 10
  c4-. r4 c4-. | % 11
  f,4-. r4 r4 | % 12
  f,4-.\< r4 r4 | % 13
  f,4-. r4 r4 | % 14
  f,4-. r4 f,4-. | % 15
  f,4-.\! r4 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 142 \mark \default bes,4-.\f r4 r4 | % 17
  bes,4-. r4 r4 | % 18
  bes,4-. r4 bes,4-. | % 19
  bes,4-. r4 r4 | % 20
  bes,4-.\< r4 r4 | % 21
  bes,4-. r4 r4 | % 22
  bes,4-. r4 bes,4-. | % 23
  f,4-.\! r4 r4 | % 24
  \break
  \mark \default bes,2.--\mf | % 25
  R1*3/4 | % 26
  f,2.-- | % 27
  R1*3/4 | % 28
  bes,2.--\> | % 29
  R1*3/4 | % 30
  f,2.--^\markup { \italic "rit." } | % 31
  bes,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Driving rock" 4 = 130 \mark \default f,4-.\mf r4 f,4-. r4 | % 1
  c4-. r4 c4-. r4 | % 2
  f,4-. r4 f,4-. r4 | % 3
  f,4-. r4 f,4-. r4 | % 4
  f,4-. r4 f,4-. r4 | % 5
  c4-. r4 c4-. r4 | % 6
  c4-. r4 c4-. r4 | % 7
  f,4-. r4 f,4-. r4 | % 8
  \break
  \mark \default aes,4-.\mp r4 aes,4-. r4 | % 9
  aes,4-. r4 aes,4-. r4 | % 10
  aes,4-. r4 aes,4-. r4 | % 11
  ees,4-. r4 ees,4-. r4 | % 12
  aes,4-.\< r4 aes,4-. r4 | % 13
  ees,4-. r4 ees,4-. r4 | % 14
  aes,4-. r4 aes,4-. r4 | % 15
  aes,4-.\! r4 aes,4-. r4 | % 16
  \break
  \mark \default f,4-.\f r4 f,4-. r4 | % 17
  c4-. r4 c4-. r4 | % 18
  f,4-. r4 f,4-. r4 | % 19
  c4-. r4 c4-. r4 | % 20
  f,4-.\< r4 f,4-. r4 | % 21
  f,4-. r4 f,4-. r4 | % 22
  f,4-. r4 f,4-. r4 | % 23
  c4-.\! r4 c4-. r4 | % 24
  \break
  \mark \default f,4-.\ff r4 f,4-. r4 | % 25
  c4-. r4 c4-. r4 | % 26
  f,4-. r4 f,4-. r4 | % 27
  c4-. r4 c4-. r4 | % 28
  f,4-.\> r4 f,4-. r4 | % 29
  f,4-. r4 f,4-. r4 | % 30
  c4-.^\markup { \italic "rit." } r4 c4-. r4 | % 31
  f,4-.\!\mp r4 f,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Long, soft, warm notes on the tonic or dominant, like a heartbeat; let them ring." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 52 \mark \default d,2.--\pp | % 1
  R1*3/4 | % 2
  a,2.-- | % 3
  R1*3/4 | % 4
  a,2.-- | % 5
  R1*3/4 | % 6
  a,2.-- | % 7
  d,2.-- | % 8
  \break
  \mark \default a,4-.\p r4 r4 | % 9
  d,4-. r4 r4 | % 10
  d,4-. r4 d,4-. | % 11
  a,4-. r4 r4 | % 12
  d,4-.\< r4 r4 | % 13
  a,4-. r4 r4 | % 14
  d,4-. r4 d,4-. | % 15
  a,4-.\! r4 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 56 \mark \default a,2.--\mp | % 17
  R1*3/4 | % 18
  d,2.-- | % 19
  R1*3/4 | % 20
  a,2.--\< | % 21
  R1*3/4 | % 22
  d,2.-- | % 23
  a,2.--\! | % 24
  \break
  \mark \default d,2.--\p | % 25
  R1*3/4 | % 26
  a,2.-- | % 27
  R1*3/4 | % 28
  d,2.--\> | % 29
  R1*3/4 | % 30
  a,2.--^\markup { \italic "rit." } | % 31
  d,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Moderato" 4 = 66 \mark \default aes,2.--\p | % 1
  R1*3/4 | % 2
  aes,2.-- | % 3
  R1*3/4 | % 4
  aes,2.-- | % 5
  R1*3/4 | % 6
  aes,2.-- | % 7
  ees,2.-- | % 8
  \break
  \mark \default aes,2.--\mp | % 9
  R1*3/4 | % 10
  aes,2.-- | % 11
  R1*3/4 | % 12
  aes,2.--\< | % 13
  R1*3/4 | % 14
  aes,2.-- | % 15
  ees,2.--\! | % 16
  \break
  \mark \default aes,2.--\mf | % 17
  R1*3/4 | % 18
  aes,2.-- | % 19
  R1*3/4 | % 20
  aes,2.--\< | % 21
  R1*3/4 | % 22
  aes,2.-- | % 23
  ees,2.--\! | % 24
  \break
  \mark \default aes,2.--\f | % 25
  R1*3/4 | % 26
  aes,2.-- | % 27
  R1*3/4 | % 28
  aes,2.--\> | % 29
  R1*3/4 | % 30
  ees,2.--^\markup { \italic "rit." } | % 31
  aes,2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 112 \mark \default c1--\mf | % 1
  R1*4/4 | % 2
  c1-- | % 3
  R1*4/4 | % 4
  g,1-- | % 5
  R1*4/4 | % 6
  g,1-- | % 7
  c1-- | % 8
  \break
  \mark \default bes,1--\mp | % 9
  R1*4/4 | % 10
  ees,1-- | % 11
  R1*4/4 | % 12
  ees,1--\< | % 13
  R1*4/4 | % 14
  ees,1-- | % 15
  ees,1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 120 \mark \default g,1--\mf | % 17
  R1*4/4 | % 18
  c1-- | % 19
  R1*4/4 | % 20
  c1--\< | % 21
  R1*4/4 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default c1--\f | % 25
  R1*4/4 | % 26
  g,1-- | % 27
  R1*4/4 | % 28
  c1--\> | % 29
  R1*4/4 | % 30
  g,1--^\markup { \italic "rit." } | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegro" 4 = 90 \mark \default f,1--\mp | % 1
  R1*2/2 | % 2
  f,1-- | % 3
  R1*2/2 | % 4
  f,1-- | % 5
  R1*2/2 | % 6
  f,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default f,1-- | % 9
  R1*2/2 | % 10
  f,1-- | % 11
  R1*2/2 | % 12
  f,1--\< | % 13
  R1*2/2 | % 14
  f,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default f,1--\mf | % 17
  R1*2/2 | % 18
  f,1-- | % 19
  R1*2/2 | % 20
  f,1--\< | % 21
  R1*2/2 | % 22
  f,1-- | % 23
  f,1--\! | % 24
  \break
  \mark \default f,1--\f | % 25
  R1*2/2 | % 26
  f,1-- | % 27
  R1*2/2 | % 28
  f,1--\> | % 29
  R1*2/2 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 110 \mark \default ees,4-.\mf r4 ees,4-. r4 | % 1
  bes,4-. r8 bes,4-. r8 r4 | % 2
  bes,4-. r4 bes,4-. r4 | % 3
  ees,4-. r4 ees,4-. r4 | % 4
  ees,4-. r4 ees,4-. r4 | % 5
  ees,4-. r8 ees,4-. r8 r4 | % 6
  bes,4-. r4 bes,4-. r4 | % 7
  ees,4-. r4 ees,4-. r4 | % 8
  \break
  \mark \default bes,4-.\mp r4 bes,4-. r4 | % 9
  ees,4-. r8 ees,4-. r8 r4 | % 10
  ees,4-. r4 ees,4-. r4 | % 11
  bes,4-. r4 bes,4-. r4 | % 12
  ees,4-.\< r4 ees,4-. r4 | % 13
  ees,4-. r8 ees,4-. r8 r4 | % 14
  ees,4-. r4 ees,4-. r4 | % 15
  bes,4-.\! r4 bes,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default bes,4-.\f r4 bes,4-. r4 | % 17
  ees,4-. r8 ees,4-. r8 r4 | % 18
  ees,4-. r4 ees,4-. r4 | % 19
  bes,4-. r4 bes,4-. r4 | % 20
  bes,4-.\< r4 bes,4-. r4 | % 21
  ees,4-. r8 ees,4-. r8 r4 | % 22
  ees,4-. r4 ees,4-. r4 | % 23
  bes,4-.\! r4 bes,4-. r4 | % 24
  \break
  \mark \default bes,4-.\mf r4 bes,4-. r4 | % 25
  ees,4-. r8 ees,4-. r8 r4 | % 26
  ees,4-. r4 ees,4-. r4 | % 27
  ees,4-. r4 ees,4-. r4 | % 28
  ees,4-.\> r4 ees,4-. r4 | % 29
  ees,4-. r8 ees,4-. r8 r4 | % 30
  bes,4-.^\markup { \italic "rit." } r4 bes,4-. r4 | % 31
  ees,4-.\!\mp r4 ees,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Waltz" 4 = 106 \mark \default g,4-.\mp r4 r4 | % 1
  g,4-. r4 r4 | % 2
  d,4-. r4 d,4-. | % 3
  g,4-. r4 r4 | % 4
  d,4-. r4 r4 | % 5
  g,4-. r4 r4 | % 6
  d,4-. r4 d,4-. | % 7
  g,4-. r4 r4 | % 8
  \break
  \mark \default bes,4-.\mf r4 r4 | % 9
  bes,4-. r4 r4 | % 10
  f,4-. r4 f,4-. | % 11
  bes,4-. r4 r4 | % 12
  bes,4-.\< r4 r4 | % 13
  f,4-. r4 r4 | % 14
  bes,4-. r4 bes,4-. | % 15
  bes,4-.\! r4 r4 | % 16
  \break
  \mark \default g,4-.\f r4 r4 | % 17
  g,4-. r4 r4 | % 18
  g,4-. r4 g,4-. | % 19
  g,4-. r4 r4 | % 20
  d,4-.\< r4 r4 | % 21
  g,4-. r4 r4 | % 22
  g,4-. r4 g,4-. | % 23
  d,4-.\! r4 r4 | % 24
  \break
  \mark \default g,2.--\mf | % 25
  R1*3/4 | % 26
  d,2.-- | % 27
  R1*3/4 | % 28
  g,2.--\> | % 29
  R1*3/4 | % 30
  d,2.--^\markup { \italic "rit." } | % 31
  g,2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 72 \mark \default bes,1--\p | % 1
  R1*4/4 | % 2
  bes,1-- | % 3
  R1*4/4 | % 4
  bes,1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default bes,1--\mp | % 9
  R1*4/4 | % 10
  bes,1-- | % 11
  R1*4/4 | % 12
  bes,1--\< | % 13
  R1*4/4 | % 14
  bes,1-- | % 15
  f,1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default bes,1--\mf | % 17
  R1*4/4 | % 18
  bes,1-- | % 19
  R1*4/4 | % 20
  bes,1--\< | % 21
  R1*4/4 | % 22
  bes,1-- | % 23
  f,1--\! | % 24
  \break
  \mark \default bes,1--\f | % 25
  R1*4/4 | % 26
  bes,1-- | % 27
  R1*4/4 | % 28
  bes,1--\> | % 29
  R1*4/4 | % 30
  f,1--^\markup { \italic "rit." } | % 31
  bes,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 96 \mark \default bes,1--\mp | % 1
  R1*2/2 | % 2
  bes,1-- | % 3
  R1*2/2 | % 4
  bes,1-- | % 5
  R1*2/2 | % 6
  bes,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default bes,1-- | % 9
  R1*2/2 | % 10
  bes,1-- | % 11
  R1*2/2 | % 12
  bes,1--\< | % 13
  R1*2/2 | % 14
  bes,1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default bes,1--\mf | % 17
  R1*2/2 | % 18
  bes,1-- | % 19
  R1*2/2 | % 20
  bes,1--\< | % 21
  R1*2/2 | % 22
  bes,1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default bes,1--\f | % 25
  R1*2/2 | % 26
  bes,1-- | % 27
  R1*2/2 | % 28
  bes,1--\> | % 29
  R1*2/2 | % 30
  f,1--^\markup { \italic "rit." } | % 31
  bes,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 62 \mark \default des1--\p | % 1
  R1*4/4 | % 2
  des1-- | % 3
  R1*4/4 | % 4
  des1-- | % 5
  R1*4/4 | % 6
  aes,1-- | % 7
  des1-- | % 8
  \break
  \mark \default aes,1--\mp | % 9
  R1*4/4 | % 10
  ees,1-- | % 11
  R1*4/4 | % 12
  aes,1--\< | % 13
  R1*4/4 | % 14
  aes,1-- | % 15
  aes,1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default des1--\f | % 17
  R1*4/4 | % 18
  des1-- | % 19
  R1*4/4 | % 20
  des1--\< | % 21
  R1*4/4 | % 22
  des1-- | % 23
  aes,1--\! | % 24
  \break
  \mark \default des1--\mf | % 25
  R1*4/4 | % 26
  aes,1-- | % 27
  R1*4/4 | % 28
  des1--\> | % 29
  R1*4/4 | % 30
  aes,1--^\markup { \italic "rit." } | % 31
  des1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegro moderato" 4 = 102 \mark \default g,1--\mf | % 1
  R1*4/4 | % 2
  g,1-- | % 3
  R1*4/4 | % 4
  d,1-- | % 5
  R1*4/4 | % 6
  d,1-- | % 7
  g,1-- | % 8
  \break
  \mark \default bes,1--\mp | % 9
  R1*4/4 | % 10
  bes,1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  bes,1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default g,1--\mf | % 17
  R1*4/4 | % 18
  d,1-- | % 19
  R1*4/4 | % 20
  g,1--\< | % 21
  R1*4/4 | % 22
  g,1-- | % 23
  d,1--\! | % 24
  \break
  \mark \default d,1--\f | % 25
  R1*4/4 | % 26
  d,1-- | % 27
  R1*4/4 | % 28
  g,1--\> | % 29
  R1*4/4 | % 30
  d,1--^\markup { \italic "rit." } | % 31
  g,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 12/8 \tempo "Allegretto" 4. = 38 \mark \default aes,4.--\mf r4. r4. r4. | % 1
  ees,4.-- r4. r4. r4. | % 2
  aes,4.-- aes,4.-- r4. r4. | % 3
  ees,4.-- r4. r4. r4. | % 4
  aes,4.-- r4. r4. r4. | % 5
  ees,4.-- r4. r4. r4. | % 6
  ees,4.-- ees,4.-- r4. r4. | % 7
  aes,4.-- r4. r4. r4. | % 8
  \break
  \mark \default aes,1--\mp r8 r4. | % 9
  R1*12/8 | % 10
  ees,1-- r8 r4. | % 11
  R1*12/8 | % 12
  aes,1--\< r8 r4. | % 13
  R1*12/8 | % 14
  aes,1-- r8 r4. | % 15
  ees,1--\! r8 r4. | % 16
  \break
  \tempo "Più mosso" 4. = 41 \mark \default aes,4.--\f r4. r4. r4. | % 17
  aes,4.-- r4. r4. r4. | % 18
  aes,4.-- aes,4.-- r4. r4. | % 19
  aes,4.-- r4. r4. r4. | % 20
  aes,4.--\< r4. r4. r4. | % 21
  aes,4.-- r4. r4. r4. | % 22
  aes,4.-- aes,4.-- r4. r4. | % 23
  ees,4.--\! r4. r4. r4. | % 24
  \break
  \mark \default aes,4.--\mf r4. r4. r4. | % 25
  ees,4.-- r4. r4. r4. | % 26
  aes,4.-- aes,4.-- r4. r4. | % 27
  ees,4.-- r4. r4. r4. | % 28
  aes,4.--\> r4. r4. r4. | % 29
  aes,4.-- r4. r4. r4. | % 30
  ees,4.--^\markup { \italic "rit." } ees,4.-- r4. r4. | % 31
  aes,4.--\!\mp r4. r4. r4. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 66 \mark \default f,1--\p | % 1
  R1*4/4 | % 2
  f,1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  f,1-- | % 7
  c1-- | % 8
  \break
  \mark \default f,1--\mp | % 9
  R1*4/4 | % 10
  f,1-- | % 11
  R1*4/4 | % 12
  f,1--\< | % 13
  R1*4/4 | % 14
  f,1-- | % 15
  c1--\! | % 16
  \break
  \mark \default f,1--\mf | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  f,1--\< | % 21
  R1*4/4 | % 22
  f,1-- | % 23
  c1--\! | % 24
  \break
  \mark \default f,1--\f | % 25
  R1*4/4 | % 26
  f,1-- | % 27
  R1*4/4 | % 28
  f,1--\> | % 29
  R1*4/4 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Moderato waltz" 4 = 110 \mark \default f,4-.\mp r4 r4 | % 1
  c4-. r4 r4 | % 2
  c4-. r4 c4-. | % 3
  f,4-. r4 r4 | % 4
  f,4-. r4 r4 | % 5
  c4-. r4 r4 | % 6
  c4-. r4 c4-. | % 7
  f,4-. r4 r4 | % 8
  \break
  \mark \default c4-.\mf r4 r4 | % 9
  g,4-. r4 r4 | % 10
  g,4-. r4 g,4-. | % 11
  c4-. r4 r4 | % 12
  g,4-.\< r4 r4 | % 13
  g,4-. r4 r4 | % 14
  c4-. r4 c4-. | % 15
  c4-.\! r4 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default f,4-.\f r4 r4 | % 17
  c4-. r4 r4 | % 18
  f,4-. r4 f,4-. | % 19
  f,4-. r4 r4 | % 20
  c4-.\< r4 r4 | % 21
  c4-. r4 r4 | % 22
  f,4-. r4 f,4-. | % 23
  c4-.\! r4 r4 | % 24
  \break
  \mark \default f,2.--\mf | % 25
  R1*3/4 | % 26
  c2.-- | % 27
  R1*3/4 | % 28
  f,2.--\> | % 29
  R1*3/4 | % 30
  c2.--^\markup { \italic "rit." } | % 31
  f,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 98 \mark \default ees,1--\mp | % 1
  R1*4/4 | % 2
  ees,1-- | % 3
  R1*4/4 | % 4
  ees,1-- | % 5
  R1*4/4 | % 6
  ees,1-- | % 7
  ees,1-- | % 8
  \break
  \mark \default ees,1-- | % 9
  R1*4/4 | % 10
  ees,1-- | % 11
  R1*4/4 | % 12
  ees,1--\< | % 13
  R1*4/4 | % 14
  ees,1-- | % 15
  ees,1--\! | % 16
  \break
  \mark \default ees,1--\mf | % 17
  R1*4/4 | % 18
  ees,1-- | % 19
  R1*4/4 | % 20
  ees,1--\< | % 21
  R1*4/4 | % 22
  ees,1-- | % 23
  ees,1--\! | % 24
  \break
  \mark \default ees,1--\f | % 25
  R1*4/4 | % 26
  ees,1-- | % 27
  R1*4/4 | % 28
  ees,1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Strong strokes on the first note of each bar and a rolled-sounding build into the finish, tonic or dominant. Play with the brass." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Maestoso" 2 = 54 \mark \default c1--\f | % 1
  R1*2/2 | % 2
  c1-- | % 3
  R1*2/2 | % 4
  g,1-- | % 5
  R1*2/2 | % 6
  g,1-- | % 7
  c1-- | % 8
  \break
  \mark \default c1--\mp | % 9
  R1*2/2 | % 10
  g,1-- | % 11
  R1*2/2 | % 12
  c1--\< | % 13
  R1*2/2 | % 14
  c1-- | % 15
  g,1--\! | % 16
  \break
  \tempo "Più mosso" 2 = 58 \mark \default c1--\f | % 17
  R1*2/2 | % 18
  c1-- | % 19
  R1*2/2 | % 20
  c1--\< | % 21
  R1*2/2 | % 22
  c1-- | % 23
  g,1--\! | % 24
  \break
  \mark \default g,2-.\ff g,2-. | % 25
  c2.-. c4-. | % 26
  c2-. c2-. | % 27
  g,2-. g,2-. | % 28
  c2-.\> c2-. | % 29
  c2.-. c4-. | % 30
  g,2-.^\markup { \italic "rit." } g,2-. | % 31
  c2-.\!\mp c2-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Adagio" 4 = 58 \mark \default bes,1--\p | % 1
  R1*2/2 | % 2
  bes,1-- | % 3
  R1*2/2 | % 4
  f,1-- | % 5
  R1*2/2 | % 6
  f,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default ees,1--\mp | % 9
  R1*2/2 | % 10
  ees,1-- | % 11
  R1*2/2 | % 12
  ees,1--\< | % 13
  R1*2/2 | % 14
  ees,1-- | % 15
  ees,1--\! | % 16
  \break
  \mark \default bes,1--\f | % 17
  R1*2/2 | % 18
  bes,1-- | % 19
  R1*2/2 | % 20
  bes,1--\< | % 21
  R1*2/2 | % 22
  bes,1-- | % 23
  f,1--\! | % 24
  \break
  \mark \default f,1--\mf | % 25
  R1*2/2 | % 26
  f,1-- | % 27
  R1*2/2 | % 28
  bes,1--\> | % 29
  R1*2/2 | % 30
  f,1--^\markup { \italic "rit." } | % 31
  bes,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 62 \mark \default c1--\p r4 | % 1
  R1*5/4 | % 2
  c1-- r4 | % 3
  R1*5/4 | % 4
  c1-- r4 | % 5
  R1*5/4 | % 6
  c1-- r4 | % 7
  g,1-- r4 | % 8
  \break
  \mark \default c1--\mp r4 | % 9
  R1*5/4 | % 10
  c1-- r4 | % 11
  R1*5/4 | % 12
  c1--\< r4 | % 13
  R1*5/4 | % 14
  c1-- r4 | % 15
  g,1--\! r4 | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default c1--\mf r4 | % 17
  R1*5/4 | % 18
  c1-- r4 | % 19
  R1*5/4 | % 20
  c1--\< r4 | % 21
  R1*5/4 | % 22
  c1-- r4 | % 23
  g,1--\! r4 | % 24
  \break
  \mark \default c1--\f r4 | % 25
  R1*5/4 | % 26
  c1-- r4 | % 27
  R1*5/4 | % 28
  c1--\> r4 | % 29
  R1*5/4 | % 30
  g,1--^\markup { \italic "rit." } r4 | % 31
  c1--\!\mp r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 94 \mark \default des1--\mp | % 1
  R1*4/4 | % 2
  aes,1-- | % 3
  R1*4/4 | % 4
  des1-- | % 5
  R1*4/4 | % 6
  aes,1-- | % 7
  des1-- | % 8
  \break
  \mark \default des1-- | % 9
  R1*4/4 | % 10
  aes,1-- | % 11
  R1*4/4 | % 12
  des1--\< | % 13
  R1*4/4 | % 14
  aes,1-- | % 15
  des1--\! | % 16
  \break
  \mark \default des1--\mf | % 17
  R1*4/4 | % 18
  aes,1-- | % 19
  R1*4/4 | % 20
  des1--\< | % 21
  R1*4/4 | % 22
  aes,1-- | % 23
  des1--\! | % 24
  \break
  \mark \default des1--\f | % 25
  R1*4/4 | % 26
  aes,1-- | % 27
  R1*4/4 | % 28
  des1--\> | % 29
  R1*4/4 | % 30
  aes,1--^\markup { \italic "rit." } | % 31
  des1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Long, soft, warm notes on the tonic or dominant, like a heartbeat; let them ring." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 58 \mark \default bes,2.--\pp | % 1
  R1*3/4 | % 2
  bes,2.-- | % 3
  R1*3/4 | % 4
  f,2.-- | % 5
  R1*3/4 | % 6
  f,2.-- | % 7
  bes,2.-- | % 8
  \break
  \mark \default des4-.\p r4 r4 | % 9
  des4-. r4 r4 | % 10
  des4-. r4 des4-. | % 11
  aes,4-. r4 r4 | % 12
  des4-.\< r4 r4 | % 13
  aes,4-. r4 r4 | % 14
  des4-. r4 des4-. | % 15
  des4-.\! r4 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default bes,2.--\mp | % 17
  R1*3/4 | % 18
  bes,2.-- | % 19
  R1*3/4 | % 20
  f,2.--\< | % 21
  R1*3/4 | % 22
  bes,2.-- | % 23
  f,2.--\! | % 24
  \break
  \mark \default f,2.--\p | % 25
  R1*3/4 | % 26
  bes,2.-- | % 27
  R1*3/4 | % 28
  bes,2.--\> | % 29
  R1*3/4 | % 30
  f,2.--^\markup { \italic "rit." } | % 31
  bes,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Tempo di valse" 4 = 110 \mark \default aes,4-.\mp r4 r4 | % 1
  aes,4-. r4 r4 | % 2
  aes,4-. r4 aes,4-. | % 3
  aes,4-. r4 r4 | % 4
  aes,4-. r4 r4 | % 5
  aes,4-. r4 r4 | % 6
  ees,4-. r4 ees,4-. | % 7
  aes,4-. r4 r4 | % 8
  \break
  \mark \default des4-.\mf r4 r4 | % 9
  aes,4-. r4 r4 | % 10
  aes,4-. r4 aes,4-. | % 11
  des4-. r4 r4 | % 12
  des4-.\< r4 r4 | % 13
  des4-. r4 r4 | % 14
  des4-. r4 des4-. | % 15
  des4-.\! r4 r4 | % 16
  \break
  \mark \default aes,4-.\f r4 r4 | % 17
  aes,4-. r4 r4 | % 18
  ees,4-. r4 ees,4-. | % 19
  ees,4-. r4 r4 | % 20
  aes,4-.\< r4 r4 | % 21
  aes,4-. r4 r4 | % 22
  aes,4-. r4 aes,4-. | % 23
  ees,4-.\! r4 r4 | % 24
  \break
  \mark \default aes,2.--\mf | % 25
  R1*3/4 | % 26
  aes,2.-- | % 27
  R1*3/4 | % 28
  aes,2.--\> | % 29
  R1*3/4 | % 30
  ees,2.--^\markup { \italic "rit." } | % 31
  aes,2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 94 \mark \default f,1--\mf | % 1
  R1*4/4 | % 2
  f,1-- | % 3
  R1*4/4 | % 4
  f,1-- | % 5
  R1*4/4 | % 6
  c1-- | % 7
  f,1-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 94 \mark \default f,4-.\mp r4 r4 | % 9
  f,4-. r4 r4 | % 10
  f,4-. r4 f,4-. | % 11
  c4-. r4 r4 | % 12
  f,4-.\< r4 r4 | % 13
  c4-. r4 r4 | % 14
  f,4-. r4 f,4-. | % 15
  c4-.\! r4 r4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 101 \mark \default f,1--\mf | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  f,1--\< | % 21
  R1*4/4 | % 22
  f,1-- | % 23
  c1--\! | % 24
  \break
  \mark \default f,1--\f | % 25
  R1*4/4 | % 26
  f,1-- | % 27
  R1*4/4 | % 28
  f,1--\> | % 29
  R1*4/4 | % 30
  c1--^\markup { \italic "rit." } | % 31
  f,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Andante" 4 = 68 \mark \default ees,2.--\p | % 1
  R1*3/4 | % 2
  ees,2.-- | % 3
  R1*3/4 | % 4
  ees,2.-- | % 5
  R1*3/4 | % 6
  ees,2.-- | % 7
  bes,2.-- | % 8
  \break
  \mark \default ees,2.--\mp | % 9
  R1*3/4 | % 10
  ees,2.-- | % 11
  R1*3/4 | % 12
  ees,2.--\< | % 13
  R1*3/4 | % 14
  ees,2.-- | % 15
  bes,2.--\! | % 16
  \break
  \mark \default ees,2.--\mf | % 17
  R1*3/4 | % 18
  ees,2.-- | % 19
  R1*3/4 | % 20
  ees,2.--\< | % 21
  R1*3/4 | % 22
  ees,2.-- | % 23
  bes,2.--\! | % 24
  \break
  \mark \default ees,2.--\f | % 25
  R1*3/4 | % 26
  ees,2.-- | % 27
  R1*3/4 | % 28
  ees,2.--\> | % 29
  R1*3/4 | % 30
  bes,2.--^\markup { \italic "rit." } | % 31
  ees,2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 62 \mark \default g,1--\p r4 | % 1
  R1*5/4 | % 2
  d,1-- r4 | % 3
  R1*5/4 | % 4
  g,1-- r4 | % 5
  R1*5/4 | % 6
  d,1-- r4 | % 7
  g,1-- r4 | % 8
  \break
  \mark \default d,1--\mp r4 | % 9
  R1*5/4 | % 10
  d,1-- r4 | % 11
  R1*5/4 | % 12
  d,1--\< r4 | % 13
  R1*5/4 | % 14
  d,1-- r4 | % 15
  d,1--\! r4 | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default g,1--\f r4 | % 17
  R1*5/4 | % 18
  d,1-- r4 | % 19
  R1*5/4 | % 20
  g,1--\< r4 | % 21
  R1*5/4 | % 22
  g,1-- r4 | % 23
  d,1--\! r4 | % 24
  \break
  \mark \default g,1--\mf r4 | % 25
  R1*5/4 | % 26
  d,1-- r4 | % 27
  R1*5/4 | % 28
  g,1--\> r4 | % 29
  R1*5/4 | % 30
  d,1--^\markup { \italic "rit." } r4 | % 31
  g,1--\!\mp r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Moderato" 4 = 100 \mark \default ges,1--\mp | % 1
  R1*2/2 | % 2
  ges,1-- | % 3
  R1*2/2 | % 4
  ges,1-- | % 5
  R1*2/2 | % 6
  ges,1-- | % 7
  des1-- | % 8
  \break
  \mark \default ges,1-- | % 9
  R1*2/2 | % 10
  ges,1-- | % 11
  R1*2/2 | % 12
  ges,1--\< | % 13
  R1*2/2 | % 14
  ges,1-- | % 15
  des1--\! | % 16
  \break
  \mark \default ges,1--\mf | % 17
  R1*2/2 | % 18
  ges,1-- | % 19
  R1*2/2 | % 20
  ges,1--\< | % 21
  R1*2/2 | % 22
  ges,1-- | % 23
  des1--\! | % 24
  \break
  \mark \default ges,1--\f | % 25
  R1*2/2 | % 26
  ges,1-- | % 27
  R1*2/2 | % 28
  ges,1--\> | % 29
  R1*2/2 | % 30
  des1--^\markup { \italic "rit." } | % 31
  ges,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Rock" 4 = 126 \mark \default ees,4-.\mf r4 ees,4-. r4 | % 1
  bes,4-. r4 bes,4-. r4 | % 2
  ees,4-. r4 ees,4-. r4 | % 3
  bes,4-. r4 bes,4-. r4 | % 4
  bes,4-. r4 bes,4-. r4 | % 5
  ees,4-. r4 ees,4-. r4 | % 6
  bes,4-. r4 bes,4-. r4 | % 7
  ees,4-. r4 ees,4-. r4 | % 8
  \break
  \mark \default ees,4-.\mp r4 ees,4-. r4 | % 9
  ees,4-. r4 ees,4-. r4 | % 10
  ees,4-. r4 ees,4-. r4 | % 11
  ees,4-. r4 ees,4-. r4 | % 12
  bes,4-.\< r4 bes,4-. r4 | % 13
  ees,4-. r4 ees,4-. r4 | % 14
  ees,4-. r4 ees,4-. r4 | % 15
  bes,4-.\! r4 bes,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 136 \mark \default bes,4-.\f r4 bes,4-. r4 | % 17
  bes,4-. r4 bes,4-. r4 | % 18
  ees,4-. r4 ees,4-. r4 | % 19
  ees,4-. r4 ees,4-. r4 | % 20
  ees,4-.\< r4 ees,4-. r4 | % 21
  ees,4-. r4 ees,4-. r4 | % 22
  ees,4-. r4 ees,4-. r4 | % 23
  bes,4-.\! r4 bes,4-. r4 | % 24
  \break
  \mark \default bes,4-.\ff r4 bes,4-. r4 | % 25
  ees,4-. r4 ees,4-. r4 | % 26
  ees,4-. r4 ees,4-. r4 | % 27
  bes,4-. r4 bes,4-. r4 | % 28
  ees,4-.\> r4 ees,4-. r4 | % 29
  ees,4-. r4 ees,4-. r4 | % 30
  bes,4-.^\markup { \italic "rit." } r4 bes,4-. r4 | % 31
  ees,4-.\!\mp r4 ees,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Long, soft, warm notes on the tonic or dominant, like a heartbeat; let them ring." } \new Staff { \clef bass \compressMMRests { \time 12/8 \tempo "Andante" 4. = 36 \mark \default c1--\pp r8 r4. | % 1
  R1*12/8 | % 2
  g,1-- r8 r4. | % 3
  R1*12/8 | % 4
  c1-- r8 r4. | % 5
  R1*12/8 | % 6
  g,1-- r8 r4. | % 7
  c1-- r8 r4. | % 8
  \break
  \mark \default ees,1--\p r8 r4. | % 9
  R1*12/8 | % 10
  bes,1-- r8 r4. | % 11
  R1*12/8 | % 12
  ees,1--\< r8 r4. | % 13
  R1*12/8 | % 14
  ees,1-- r8 r4. | % 15
  ees,1--\! r8 r4. | % 16
  \break
  \mark \default g,1--\mp r8 r4. | % 17
  R1*12/8 | % 18
  c1-- r8 r4. | % 19
  R1*12/8 | % 20
  c1--\< r8 r4. | % 21
  R1*12/8 | % 22
  c1-- r8 r4. | % 23
  g,1--\! r8 r4. | % 24
  \break
  \mark \default g,1--\p r8 r4. | % 25
  R1*12/8 | % 26
  g,1-- r8 r4. | % 27
  R1*12/8 | % 28
  c1--\> r8 r4. | % 29
  R1*12/8 | % 30
  g,1--^\markup { \italic "rit." } r8 r4. | % 31
  c1--\!\mp r8 r4. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 72 \mark \default des1--\p | % 1
  R1*4/4 | % 2
  des1-- | % 3
  R1*4/4 | % 4
  des1-- | % 5
  R1*4/4 | % 6
  des1-- | % 7
  aes,1-- | % 8
  \break
  \mark \default des1--\mp | % 9
  R1*4/4 | % 10
  des1-- | % 11
  R1*4/4 | % 12
  des1--\< | % 13
  R1*4/4 | % 14
  des1-- | % 15
  aes,1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default des1--\mf | % 17
  R1*4/4 | % 18
  des1-- | % 19
  R1*4/4 | % 20
  des1--\< | % 21
  R1*4/4 | % 22
  des1-- | % 23
  aes,1--\! | % 24
  \break
  \mark \default des1--\f | % 25
  R1*4/4 | % 26
  des1-- | % 27
  R1*4/4 | % 28
  des1--\> | % 29
  R1*4/4 | % 30
  aes,1--^\markup { \italic "rit." } | % 31
  des1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegro" 4 = 84 \mark \default bes,1--\mp | % 1
  R1*2/2 | % 2
  bes,1-- | % 3
  R1*2/2 | % 4
  bes,1-- | % 5
  R1*2/2 | % 6
  bes,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default bes,1-- | % 9
  R1*2/2 | % 10
  bes,1-- | % 11
  R1*2/2 | % 12
  bes,1--\< | % 13
  R1*2/2 | % 14
  bes,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default bes,1--\mf | % 17
  R1*2/2 | % 18
  bes,1-- | % 19
  R1*2/2 | % 20
  bes,1--\< | % 21
  R1*2/2 | % 22
  bes,1-- | % 23
  f,1--\! | % 24
  \break
  \mark \default bes,1--\f | % 25
  R1*2/2 | % 26
  bes,1-- | % 27
  R1*2/2 | % 28
  bes,1--\> | % 29
  R1*2/2 | % 30
  f,1--^\markup { \italic "rit." } | % 31
  bes,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 6/8 \tempo "Allegretto" 4. = 72 \mark \default bes,4.--\mf r4. | % 1
  f,4.-- r4. | % 2
  bes,4.-- bes,4.-- | % 3
  f,4.-- r4. | % 4
  f,4.-- r4. | % 5
  bes,4.-- r4. | % 6
  f,4.-- f,4.-- | % 7
  bes,4.-- r4. | % 8
  \break
  \mark \default f,2.--\mp | % 9
  R1*6/8 | % 10
  c2.-- | % 11
  R1*6/8 | % 12
  f,2.--\< | % 13
  R1*6/8 | % 14
  f,2.-- | % 15
  f,2.--\! | % 16
  \break
  \tempo "Più mosso" 4. = 77 \mark \default bes,4.--\f r4. | % 17
  f,4.-- r4. | % 18
  bes,4.-- bes,4.-- | % 19
  f,4.-- r4. | % 20
  f,4.--\< r4. | % 21
  f,4.-- r4. | % 22
  bes,4.-- bes,4.-- | % 23
  f,4.--\! r4. | % 24
  \break
  \mark \default bes,4.--\mf r4. | % 25
  bes,4.-- r4. | % 26
  f,4.-- f,4.-- | % 27
  f,4.-- r4. | % 28
  bes,4.--\> r4. | % 29
  bes,4.-- r4. | % 30
  f,4.--^\markup { \italic "rit." } f,4.-- | % 31
  bes,4.--\!\mp r4. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Andante" 4 = 70 \mark \default aes,1--\p | % 1
  R1*4/4 | % 2
  ees,1-- | % 3
  R1*4/4 | % 4
  aes,1-- | % 5
  R1*4/4 | % 6
  ees,1-- | % 7
  aes,1-- | % 8
  \break
  \mark \default des1--\mp | % 9
  R1*4/4 | % 10
  des1-- | % 11
  R1*4/4 | % 12
  des1--\< | % 13
  R1*4/4 | % 14
  des1-- | % 15
  des1--\! | % 16
  \break
  \mark \default aes,1--\f | % 17
  R1*4/4 | % 18
  ees,1-- | % 19
  R1*4/4 | % 20
  aes,1--\< | % 21
  R1*4/4 | % 22
  aes,1-- | % 23
  ees,1--\! | % 24
  \break
  \mark \default aes,1--\mf | % 25
  R1*4/4 | % 26
  aes,1-- | % 27
  R1*4/4 | % 28
  aes,1--\> | % 29
  R1*4/4 | % 30
  ees,1--^\markup { \italic "rit." } | % 31
  aes,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Bossa nova" 4 = 108 \mark \default f,4.--\mf f,8-. r2 | % 1
  f,4.-- f,8-. f,4.-- r8 | % 2
  f,4.-- f,8-. r2 | % 3
  c4.-- c8-. c4.-- r8 | % 4
  f,4.-- f,8-. r2 | % 5
  f,4.-- f,8-. f,4.-- r8 | % 6
  c4.-- c8-. r2 | % 7
  f,4.-- f,8-. f,4.-- r8 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 108 \mark \default f,4-.\mp r4 r4 | % 9
  c4-. r4 r4 | % 10
  f,4-. r4 f,4-. | % 11
  c4-. r4 r4 | % 12
  f,4-.\< r4 r4 | % 13
  f,4-. r4 r4 | % 14
  f,4-. r4 f,4-. | % 15
  c4-.\! r4 r4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 116 \mark \default c4.--\mf c8-. r2 | % 17
  f,4.-- f,8-. f,4.-- r8 | % 18
  f,4.-- f,8-. r2 | % 19
  f,4.-- f,8-. f,4.-- r8 | % 20
  c4.--\< c8-. r2 | % 21
  f,4.-- f,8-. f,4.-- r8 | % 22
  f,4.-- f,8-. r2 | % 23
  c4.--\! c8-. c4.-- r8 | % 24
  \break
  \mark \default f,4.--\f f,8-. r2 | % 25
  f,4.-- f,8-. f,4.-- r8 | % 26
  c4.-- c8-. r2 | % 27
  c4.-- c8-. c4.-- r8 | % 28
  f,4.--\> f,8-. r2 | % 29
  f,4.-- f,8-. f,4.-- r8 | % 30
  c4.--^\markup { \italic "rit." } c8-. r2 | % 31
  f,4.--\!\mp f,8-. f,4.-- r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 56 \mark \default c1--\p r4 | % 1
  R1*5/4 | % 2
  c1-- r4 | % 3
  R1*5/4 | % 4
  c1-- r4 | % 5
  R1*5/4 | % 6
  c1-- r4 | % 7
  g,1-- r4 | % 8
  \break
  \mark \default c1--\mp r4 | % 9
  R1*5/4 | % 10
  c1-- r4 | % 11
  R1*5/4 | % 12
  c1--\< r4 | % 13
  R1*5/4 | % 14
  c1-- r4 | % 15
  g,1--\! r4 | % 16
  \break
  \mark \default c1--\mf r4 | % 17
  R1*5/4 | % 18
  c1-- r4 | % 19
  R1*5/4 | % 20
  c1--\< r4 | % 21
  R1*5/4 | % 22
  c1-- r4 | % 23
  g,1--\! r4 | % 24
  \break
  \mark \default c1--\f r4 | % 25
  R1*5/4 | % 26
  c1-- r4 | % 27
  R1*5/4 | % 28
  c1--\> r4 | % 29
  R1*5/4 | % 30
  g,1--^\markup { \italic "rit." } r4 | % 31
  c1--\!\mp r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Long, soft, warm notes on the tonic or dominant, like a heartbeat; let them ring." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Lento" 4 = 60 \mark \default ges,1--\pp | % 1
  R1*4/4 | % 2
  ges,1-- | % 3
  R1*4/4 | % 4
  ges,1-- | % 5
  R1*4/4 | % 6
  des1-- | % 7
  ges,1-- | % 8
  \break
  \mark \default des1--\p | % 9
  R1*4/4 | % 10
  des1-- | % 11
  R1*4/4 | % 12
  des1--\< | % 13
  R1*4/4 | % 14
  des1-- | % 15
  des1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default ges,1--\mp | % 17
  R1*4/4 | % 18
  des1-- | % 19
  R1*4/4 | % 20
  ges,1--\< | % 21
  R1*4/4 | % 22
  ges,1-- | % 23
  des1--\! | % 24
  \break
  \mark \default ges,1--\p | % 25
  R1*4/4 | % 26
  ges,1-- | % 27
  R1*4/4 | % 28
  ges,1--\> | % 29
  R1*4/4 | % 30
  des1--^\markup { \italic "rit." } | % 31
  ges,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegro" 4 = 96 \mark \default ees,1--\mp | % 1
  R1*4/4 | % 2
  ees,1-- | % 3
  R1*4/4 | % 4
  ees,1-- | % 5
  R1*4/4 | % 6
  ees,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default ees,1-- | % 9
  R1*4/4 | % 10
  ees,1-- | % 11
  R1*4/4 | % 12
  ees,1--\< | % 13
  R1*4/4 | % 14
  ees,1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default ees,1--\mf | % 17
  R1*4/4 | % 18
  ees,1-- | % 19
  R1*4/4 | % 20
  ees,1--\< | % 21
  R1*4/4 | % 22
  ees,1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees,1--\f | % 25
  R1*4/4 | % 26
  ees,1-- | % 27
  R1*4/4 | % 28
  ees,1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Light, short strokes locked with the bass line; the off-beats belong to the others." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \tempo "Vivace" 4 = 106 \mark \default bes,1--\mf r4 | % 1
  R1*5/4 | % 2
  f,1-- r4 | % 3
  R1*5/4 | % 4
  f,1-- r4 | % 5
  R1*5/4 | % 6
  f,1-- r4 | % 7
  bes,1-- r4 | % 8
  \break
  \mark \default bes,1--\mp r4 | % 9
  R1*5/4 | % 10
  f,1-- r4 | % 11
  R1*5/4 | % 12
  bes,1--\< r4 | % 13
  R1*5/4 | % 14
  bes,1-- r4 | % 15
  f,1--\! r4 | % 16
  \break
  \tempo "Più mosso" 4 = 114 \mark \default f,1--\mf r4 | % 17
  R1*5/4 | % 18
  bes,1-- r4 | % 19
  R1*5/4 | % 20
  f,1--\< r4 | % 21
  R1*5/4 | % 22
  bes,1-- r4 | % 23
  f,1--\! r4 | % 24
  \break
  \mark \default bes,1--\f r4 | % 25
  R1*5/4 | % 26
  bes,1-- r4 | % 27
  R1*5/4 | % 28
  bes,1--\> r4 | % 29
  R1*5/4 | % 30
  f,1--^\markup { \italic "rit." } r4 | % 31
  bes,1--\!\mp r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 6/8 \tempo "Jig tempo" 4. = 76 \mark \default des4.--\mf r4. | % 1
  des4.-- r4. | % 2
  des4.-- des4.-- | % 3
  aes,4.-- r4. | % 4
  des4.-- r4. | % 5
  des4.-- r4. | % 6
  aes,4.-- aes,4.-- | % 7
  des4.-- r4. | % 8
  \break
  \mark \default ges,2.--\mp | % 9
  R1*6/8 | % 10
  ges,2.-- | % 11
  R1*6/8 | % 12
  ges,2.--\< | % 13
  R1*6/8 | % 14
  ges,2.-- | % 15
  ges,2.--\! | % 16
  \break
  \mark \default aes,4.--\f r4. | % 17
  aes,4.-- r4. | % 18
  des4.-- des4.-- | % 19
  des4.-- r4. | % 20
  des4.--\< r4. | % 21
  des4.-- r4. | % 22
  des4.-- des4.-- | % 23
  aes,4.--\! r4. | % 24
  \break
  \mark \default des4.--\mf r4. | % 25
  aes,4.-- r4. | % 26
  aes,4.-- aes,4.-- | % 27
  des4.-- r4. | % 28
  des4.--\> r4. | % 29
  des4.-- r4. | % 30
  aes,4.--^\markup { \italic "rit." } aes,4.-- | % 31
  des4.--\!\mp r4. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Andante" 4 = 64 \mark \default bes,2.--\p | % 1
  R1*3/4 | % 2
  bes,2.-- | % 3
  R1*3/4 | % 4
  bes,2.-- | % 5
  R1*3/4 | % 6
  bes,2.-- | % 7
  f,2.-- | % 8
  \break
  \mark \default bes,2.--\mp | % 9
  R1*3/4 | % 10
  bes,2.-- | % 11
  R1*3/4 | % 12
  bes,2.--\< | % 13
  R1*3/4 | % 14
  bes,2.-- | % 15
  f,2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default bes,2.--\mf | % 17
  R1*3/4 | % 18
  bes,2.-- | % 19
  R1*3/4 | % 20
  bes,2.--\< | % 21
  R1*3/4 | % 22
  bes,2.-- | % 23
  f,2.--\! | % 24
  \break
  \mark \default bes,2.--\f | % 25
  R1*3/4 | % 26
  bes,2.-- | % 27
  R1*3/4 | % 28
  bes,2.--\> | % 29
  R1*3/4 | % 30
  f,2.--^\markup { \italic "rit." } | % 31
  bes,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 96 \mark \default ees,1--\mp | % 1
  R1*4/4 | % 2
  ees,1-- | % 3
  R1*4/4 | % 4
  ees,1-- | % 5
  R1*4/4 | % 6
  ees,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default ees,1-- | % 9
  R1*4/4 | % 10
  ees,1-- | % 11
  R1*4/4 | % 12
  ees,1--\< | % 13
  R1*4/4 | % 14
  ees,1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default ees,1--\mf | % 17
  R1*4/4 | % 18
  ees,1-- | % 19
  R1*4/4 | % 20
  ees,1--\< | % 21
  R1*4/4 | % 22
  ees,1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees,1--\f | % 25
  R1*4/4 | % 26
  ees,1-- | % 27
  R1*4/4 | % 28
  ees,1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 92 \mark \default a,1--\mf | % 1
  R1*4/4 | % 2
  a,1-- | % 3
  R1*4/4 | % 4
  a,1-- | % 5
  R1*4/4 | % 6
  e,1-- | % 7
  a,1-- | % 8
  \break
  \mark \default c1--\mp | % 9
  R1*4/4 | % 10
  g,1-- | % 11
  R1*4/4 | % 12
  c1--\< | % 13
  R1*4/4 | % 14
  c1-- | % 15
  c1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 99 \mark \default e,1--\mf | % 17
  R1*4/4 | % 18
  a,1-- | % 19
  R1*4/4 | % 20
  e,1--\< | % 21
  R1*4/4 | % 22
  a,1-- | % 23
  e,1--\! | % 24
  \break
  \mark \default a,1--\f | % 25
  R1*4/4 | % 26
  a,1-- | % 27
  R1*4/4 | % 28
  a,1--\> | % 29
  R1*4/4 | % 30
  e,1--^\markup { \italic "rit." } | % 31
  a,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "Long, soft, warm notes on the tonic or dominant, like a heartbeat; let them ring." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Adagio" 4 = 54 \mark \default bes,2.--\pp | % 1
  R1*3/4 | % 2
  bes,2.-- | % 3
  R1*3/4 | % 4
  bes,2.-- | % 5
  R1*3/4 | % 6
  f,2.-- | % 7
  bes,2.-- | % 8
  \break
  \mark \default des4-.\p r4 r4 | % 9
  des4-. r4 r4 | % 10
  des4-. r4 des4-. | % 11
  aes,4-. r4 r4 | % 12
  des4-.\< r4 r4 | % 13
  aes,4-. r4 r4 | % 14
  des4-. r4 des4-. | % 15
  des4-.\! r4 r4 | % 16
  \break
  \mark \default f,2.--\mp | % 17
  R1*3/4 | % 18
  bes,2.-- | % 19
  R1*3/4 | % 20
  bes,2.--\< | % 21
  R1*3/4 | % 22
  bes,2.-- | % 23
  f,2.--\! | % 24
  \break
  \mark \default bes,2.--\p | % 25
  R1*3/4 | % 26
  f,2.-- | % 27
  R1*3/4 | % 28
  bes,2.--\> | % 29
  R1*3/4 | % 30
  f,2.--^\markup { \italic "rit." } | % 31
  bes,2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Tempo di marcia" 4 = 102 \mark \default ees,2-.\mf ees,2-. | % 1
  ees,2.-. ees,4-. | % 2
  ees,2-. ees,2-. | % 3
  bes,2-. bes,2-. | % 4
  bes,2-. bes,2-. | % 5
  ees,2.-. ees,4-. | % 6
  bes,2-. bes,2-. | % 7
  ees,2-. ees,2-. | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 102 \mark \default ees,4-.\f r4 r4 | % 9
  ees,4-. r4 r4 | % 10
  ees,4-. r4 ees,4-. | % 11
  bes,4-. r4 r4 | % 12
  bes,4-.\< r4 r4 | % 13
  ees,4-. r4 r4 | % 14
  ees,4-. r4 ees,4-. | % 15
  bes,4-.\! r4 r4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 110 \mark \default bes,2-. bes,2-. | % 17
  ees,2.-. ees,4-. | % 18
  ees,2-. ees,2-. | % 19
  bes,2-. bes,2-. | % 20
  bes,2-.\< bes,2-. | % 21
  ees,2.-. ees,4-. | % 22
  ees,2-. ees,2-. | % 23
  bes,2-.\! bes,2-. | % 24
  \break
  \mark \default ees,2-.\ff ees,2-. | % 25
  ees,2.-. ees,4-. | % 26
  bes,2-. bes,2-. | % 27
  ees,2-. ees,2-. | % 28
  ees,2-.\> ees,2-. | % 29
  ees,2.-. ees,4-. | % 30
  bes,2-.^\markup { \italic "rit." } bes,2-. | % 31
  ees,2-.\!\mp ees,2-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 58 \mark \default ges,1--\p | % 1
  R1*4/4 | % 2
  ges,1-- | % 3
  R1*4/4 | % 4
  ges,1-- | % 5
  R1*4/4 | % 6
  ges,1-- | % 7
  des1-- | % 8
  \break
  \mark \default ges,1--\mp | % 9
  R1*4/4 | % 10
  ges,1-- | % 11
  R1*4/4 | % 12
  ges,1--\< | % 13
  R1*4/4 | % 14
  ges,1-- | % 15
  des1--\! | % 16
  \break
  \mark \default ges,1--\mf | % 17
  R1*4/4 | % 18
  ges,1-- | % 19
  R1*4/4 | % 20
  ges,1--\< | % 21
  R1*4/4 | % 22
  ges,1-- | % 23
  des1--\! | % 24
  \break
  \mark \default ges,1--\f | % 25
  R1*4/4 | % 26
  ges,1-- | % 27
  R1*4/4 | % 28
  ges,1--\> | % 29
  R1*4/4 | % 30
  des1--^\markup { \italic "rit." } | % 31
  ges,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 6/8 \tempo "Allegro" 4. = 64 \mark \default ees,4.--\mf r4. | % 1
  bes,4.-- r4. | % 2
  bes,4.-- bes,4.-- | % 3
  ees,4.-- r4. | % 4
  ees,4.-- r4. | % 5
  bes,4.-- r4. | % 6
  bes,4.-- bes,4.-- | % 7
  ees,4.-- r4. | % 8
  \break
  \mark \default ges,2.--\mp | % 9
  R1*6/8 | % 10
  des2.-- | % 11
  R1*6/8 | % 12
  ges,2.--\< | % 13
  R1*6/8 | % 14
  ges,2.-- | % 15
  ges,2.--\! | % 16
  \break
  \tempo "Più mosso" 4. = 69 \mark \default ees,4.--\f r4. | % 17
  bes,4.-- r4. | % 18
  ees,4.-- ees,4.-- | % 19
  bes,4.-- r4. | % 20
  ees,4.--\< r4. | % 21
  ees,4.-- r4. | % 22
  ees,4.-- ees,4.-- | % 23
  bes,4.--\! r4. | % 24
  \break
  \mark \default ees,4.--\mf r4. | % 25
  bes,4.-- r4. | % 26
  bes,4.-- bes,4.-- | % 27
  ees,4.-- r4. | % 28
  ees,4.--\> r4. | % 29
  ees,4.-- r4. | % 30
  bes,4.--^\markup { \italic "rit." } bes,4.-- | % 31
  ees,4.--\!\mp r4. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 92 \mark \default g,1--\mp | % 1
  R1*2/2 | % 2
  g,1-- | % 3
  R1*2/2 | % 4
  g,1-- | % 5
  R1*2/2 | % 6
  g,1-- | % 7
  d,1-- | % 8
  \break
  \mark \default g,1-- | % 9
  R1*2/2 | % 10
  g,1-- | % 11
  R1*2/2 | % 12
  g,1--\< | % 13
  R1*2/2 | % 14
  g,1-- | % 15
  d,1--\! | % 16
  \break
  \mark \default g,1--\mf | % 17
  R1*2/2 | % 18
  g,1-- | % 19
  R1*2/2 | % 20
  g,1--\< | % 21
  R1*2/2 | % 22
  g,1-- | % 23
  d,1--\! | % 24
  \break
  \mark \default g,1--\f | % 25
  R1*2/2 | % 26
  g,1-- | % 27
  R1*2/2 | % 28
  g,1--\> | % 29
  R1*2/2 | % 30
  d,1--^\markup { \italic "rit." } | % 31
  g,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Waltz" 4 = 128 \mark \default e,4-.\mp r4 r4 | % 1
  b,4-. r4 r4 | % 2
  e,4-. r4 e,4-. | % 3
  e,4-. r4 r4 | % 4
  b,4-. r4 r4 | % 5
  b,4-. r4 r4 | % 6
  b,4-. r4 b,4-. | % 7
  e,4-. r4 r4 | % 8
  \break
  \mark \default b,4-.\mf r4 r4 | % 9
  e,4-. r4 r4 | % 10
  e,4-. r4 e,4-. | % 11
  b,4-. r4 r4 | % 12
  e,4-.\< r4 r4 | % 13
  e,4-. r4 r4 | % 14
  e,4-. r4 e,4-. | % 15
  b,4-.\! r4 r4 | % 16
  \break
  \tempo "Più mosso" 4 = 138 \mark \default e,4-.\f r4 r4 | % 17
  b,4-. r4 r4 | % 18
  e,4-. r4 e,4-. | % 19
  b,4-. r4 r4 | % 20
  e,4-.\< r4 r4 | % 21
  b,4-. r4 r4 | % 22
  e,4-. r4 e,4-. | % 23
  b,4-.\! r4 r4 | % 24
  \break
  \mark \default e,2.--\mf | % 25
  R1*3/4 | % 26
  e,2.-- | % 27
  R1*3/4 | % 28
  e,2.--\> | % 29
  R1*3/4 | % 30
  b,2.--^\markup { \italic "rit." } | % 31
  e,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 2/4 \tempo "Andante" 4 = 100 \mark \default aes,2--\mf | % 1
  R1*2/4 | % 2
  aes,2-- | % 3
  R1*2/4 | % 4
  aes,2-- | % 5
  R1*2/4 | % 6
  ees,2-- | % 7
  aes,2-- | % 8
  \break
  \mark \default des2--\mp | % 9
  R1*2/4 | % 10
  des2-- | % 11
  R1*2/4 | % 12
  des2--\< | % 13
  R1*2/4 | % 14
  des2-- | % 15
  des2--\! | % 16
  \break
  \mark \default ees,2--\mf | % 17
  R1*2/4 | % 18
  ees,2-- | % 19
  R1*2/4 | % 20
  ees,2--\< | % 21
  R1*2/4 | % 22
  aes,2-- | % 23
  ees,2--\! | % 24
  \break
  \mark \default aes,2--\f | % 25
  R1*2/4 | % 26
  aes,2-- | % 27
  R1*2/4 | % 28
  aes,2--\> | % 29
  R1*2/4 | % 30
  ees,2--^\markup { \italic "rit." } | % 31
  aes,2--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 72 \mark \default c1--\p r4 | % 1
  R1*5/4 | % 2
  c1-- r4 | % 3
  R1*5/4 | % 4
  c1-- r4 | % 5
  R1*5/4 | % 6
  g,1-- r4 | % 7
  g,1-- r4 | % 8
  \break
  \mark \default c1--\mp r4 | % 9
  R1*5/4 | % 10
  c1-- r4 | % 11
  R1*5/4 | % 12
  c1--\< r4 | % 13
  R1*5/4 | % 14
  g,1-- r4 | % 15
  g,1--\! r4 | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default c1--\mf r4 | % 17
  R1*5/4 | % 18
  c1-- r4 | % 19
  R1*5/4 | % 20
  c1--\< r4 | % 21
  R1*5/4 | % 22
  g,1-- r4 | % 23
  g,1--\! r4 | % 24
  \break
  \mark \default c1--\f r4 | % 25
  R1*5/4 | % 26
  c1-- r4 | % 27
  R1*5/4 | % 28
  c1--\> r4 | % 29
  R1*5/4 | % 30
  g,1--^\markup { \italic "rit." } r4 | % 31
  c1--\!\mp r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Moderato" 4 = 96 \mark \default bes,1--\mp | % 1
  R1*2/2 | % 2
  bes,1-- | % 3
  R1*2/2 | % 4
  bes,1-- | % 5
  R1*2/2 | % 6
  bes,1-- | % 7
  f,1-- | % 8
  \break
  \mark \default bes,1-- | % 9
  R1*2/2 | % 10
  bes,1-- | % 11
  R1*2/2 | % 12
  bes,1--\< | % 13
  R1*2/2 | % 14
  bes,1-- | % 15
  f,1--\! | % 16
  \break
  \mark \default bes,1--\mf | % 17
  R1*2/2 | % 18
  bes,1-- | % 19
  R1*2/2 | % 20
  bes,1--\< | % 21
  R1*2/2 | % 22
  bes,1-- | % 23
  f,1--\! | % 24
  \break
  \mark \default bes,1--\f | % 25
  R1*2/2 | % 26
  bes,1-- | % 27
  R1*2/2 | % 28
  bes,1--\> | % 29
  R1*2/2 | % 30
  f,1--^\markup { \italic "rit." } | % 31
  bes,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Bossa nova" 4 = 110 \mark \default des4.--\mf des8-. r2 | % 1
  des4.-- des8-. des4.-- r8 | % 2
  des4.-- des8-. r2 | % 3
  aes,4.-- aes,8-. aes,4.-- r8 | % 4
  des4.-- des8-. r2 | % 5
  aes,4.-- aes,8-. aes,4.-- r8 | % 6
  aes,4.-- aes,8-. r2 | % 7
  des4.-- des8-. des4.-- r8 | % 8
  \break
  \mark \default aes,4.--\mp aes,8-. r2 | % 9
  aes,4.-- aes,8-. aes,4.-- r8 | % 10
  aes,4.-- aes,8-. r2 | % 11
  aes,4.-- aes,8-. aes,4.-- r8 | % 12
  aes,4.--\< aes,8-. r2 | % 13
  aes,4.-- aes,8-. aes,4.-- r8 | % 14
  aes,4.-- aes,8-. r2 | % 15
  aes,4.--\! aes,8-. aes,4.-- r8 | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default des4.--\mf des8-. r2 | % 17
  des4.-- des8-. des4.-- r8 | % 18
  aes,4.-- aes,8-. r2 | % 19
  des4.-- des8-. des4.-- r8 | % 20
  aes,4.--\< aes,8-. r2 | % 21
  des4.-- des8-. des4.-- r8 | % 22
  des4.-- des8-. r2 | % 23
  aes,4.--\! aes,8-. aes,4.-- r8 | % 24
  \break
  \mark \default aes,4.--\f aes,8-. r2 | % 25
  des4.-- des8-. des4.-- r8 | % 26
  des4.-- des8-. r2 | % 27
  aes,4.-- aes,8-. aes,4.-- r8 | % 28
  des4.--\> des8-. r2 | % 29
  des4.-- des8-. des4.-- r8 | % 30
  aes,4.--^\markup { \italic "rit." } aes,8-. r2 | % 31
  des4.--\!\mp des8-. des4.-- r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 6/8 \tempo "Allegretto" 4. = 72 \mark \default bes,4.--\mf r4. | % 1
  f,4.-- r4. | % 2
  f,4.-- f,4.-- | % 3
  bes,4.-- r4. | % 4
  bes,4.-- r4. | % 5
  f,4.-- r4. | % 6
  f,4.-- f,4.-- | % 7
  bes,4.-- r4. | % 8
  \break
  \mark \default ees,2.--\mp | % 9
  R1*6/8 | % 10
  bes,2.-- | % 11
  R1*6/8 | % 12
  ees,2.--\< | % 13
  R1*6/8 | % 14
  ees,2.-- | % 15
  ees,2.--\! | % 16
  \break
  \mark \default bes,4.--\f r4. | % 17
  bes,4.-- r4. | % 18
  f,4.-- f,4.-- | % 19
  bes,4.-- r4. | % 20
  bes,4.--\< r4. | % 21
  bes,4.-- r4. | % 22
  bes,4.-- bes,4.-- | % 23
  f,4.--\! r4. | % 24
  \break
  \mark \default f,4.--\mf r4. | % 25
  bes,4.-- r4. | % 26
  f,4.-- f,4.-- | % 27
  f,4.-- r4. | % 28
  bes,4.--\> r4. | % 29
  bes,4.-- r4. | % 30
  f,4.--^\markup { \italic "rit." } f,4.-- | % 31
  bes,4.--\!\mp r4. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Medium swing" 4 = 112 \mark \default f,4-.\mf r4 f,4-. r4 | % 1
  c4-. r8 c4-. r8 r4 | % 2
  f,4-. r4 f,4-. r4 | % 3
  c4-. r4 c4-. r4 | % 4
  f,4-. r4 f,4-. r4 | % 5
  c4-. r8 c4-. r8 r4 | % 6
  c4-. r4 c4-. r4 | % 7
  f,4-. r4 f,4-. r4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 112 \mark \default f,4-.\mp r4 r4 | % 9
  c4-. r4 r4 | % 10
  c4-. r4 c4-. | % 11
  f,4-. r4 r4 | % 12
  f,4-.\< r4 r4 | % 13
  c4-. r4 r4 | % 14
  f,4-. r4 f,4-. | % 15
  c4-.\! r4 r4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 120 \mark \default f,4-.\f r4 f,4-. r4 | % 17
  f,4-. r8 f,4-. r8 r4 | % 18
  f,4-. r4 f,4-. r4 | % 19
  f,4-. r4 f,4-. r4 | % 20
  f,4-.\< r4 f,4-. r4 | % 21
  f,4-. r8 f,4-. r8 r4 | % 22
  f,4-. r4 f,4-. r4 | % 23
  c4-.\! r4 c4-. r4 | % 24
  \break
  \mark \default f,4-.\mf r4 f,4-. r4 | % 25
  c4-. r8 c4-. r8 r4 | % 26
  f,4-. r4 f,4-. r4 | % 27
  c4-. r4 c4-. r4 | % 28
  f,4-.\> r4 f,4-. r4 | % 29
  f,4-. r8 f,4-. r8 r4 | % 30
  c4-.^\markup { \italic "rit." } r4 c4-. r4 | % 31
  f,4-.\!\mp r4 f,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Andante" 4 = 64 \mark \default aes,2.--\p | % 1
  R1*3/4 | % 2
  aes,2.-- | % 3
  R1*3/4 | % 4
  aes,2.-- | % 5
  R1*3/4 | % 6
  aes,2.-- | % 7
  ees,2.-- | % 8
  \break
  \mark \default aes,2.--\mp | % 9
  R1*3/4 | % 10
  aes,2.-- | % 11
  R1*3/4 | % 12
  aes,2.--\< | % 13
  R1*3/4 | % 14
  aes,2.-- | % 15
  ees,2.--\! | % 16
  \break
  \mark \default aes,2.--\mf | % 17
  R1*3/4 | % 18
  aes,2.-- | % 19
  R1*3/4 | % 20
  aes,2.--\< | % 21
  R1*3/4 | % 22
  aes,2.-- | % 23
  ees,2.--\! | % 24
  \break
  \mark \default aes,2.--\f | % 25
  R1*3/4 | % 26
  aes,2.-- | % 27
  R1*3/4 | % 28
  aes,2.--\> | % 29
  R1*3/4 | % 30
  ees,2.--^\markup { \italic "rit." } | % 31
  aes,2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 98 \mark \default d,1--\mf r4 | % 1
  R1*5/4 | % 2
  d,1-- r4 | % 3
  R1*5/4 | % 4
  a,1-- r4 | % 5
  R1*5/4 | % 6
  a,1-- r4 | % 7
  d,1-- r4 | % 8
  \break
  \mark \default a,1--\mp r4 | % 9
  R1*5/4 | % 10
  e,1-- r4 | % 11
  R1*5/4 | % 12
  a,1--\< r4 | % 13
  R1*5/4 | % 14
  a,1-- r4 | % 15
  a,1--\! r4 | % 16
  \break
  \tempo "Più mosso" 4 = 105 \mark \default d,1--\mf r4 | % 17
  R1*5/4 | % 18
  a,1-- r4 | % 19
  R1*5/4 | % 20
  d,1--\< r4 | % 21
  R1*5/4 | % 22
  d,1-- r4 | % 23
  a,1--\! r4 | % 24
  \break
  \mark \default d,1--\f r4 | % 25
  R1*5/4 | % 26
  d,1-- r4 | % 27
  R1*5/4 | % 28
  d,1--\> r4 | % 29
  R1*5/4 | % 30
  a,1--^\markup { \italic "rit." } r4 | % 31
  d,1--\!\mp r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 82 \mark \default b,1--\mp | % 1
  R1*4/4 | % 2
  b,1-- | % 3
  R1*4/4 | % 4
  b,1-- | % 5
  R1*4/4 | % 6
  b,1-- | % 7
  fis,1-- | % 8
  \break
  \mark \default b,1-- | % 9
  R1*4/4 | % 10
  b,1-- | % 11
  R1*4/4 | % 12
  b,1--\< | % 13
  R1*4/4 | % 14
  b,1-- | % 15
  fis,1--\! | % 16
  \break
  \mark \default b,1--\mf | % 17
  R1*4/4 | % 18
  b,1-- | % 19
  R1*4/4 | % 20
  b,1--\< | % 21
  R1*4/4 | % 22
  b,1-- | % 23
  fis,1--\! | % 24
  \break
  \mark \default b,1--\f | % 25
  R1*4/4 | % 26
  b,1-- | % 27
  R1*4/4 | % 28
  b,1--\> | % 29
  R1*4/4 | % 30
  fis,1--^\markup { \italic "rit." } | % 31
  b,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Adagio" 4 = 62 \mark \default des1--\p | % 1
  R1*2/2 | % 2
  des1-- | % 3
  R1*2/2 | % 4
  des1-- | % 5
  R1*2/2 | % 6
  aes,1-- | % 7
  des1-- | % 8
  \break
  \mark \default aes,1--\mp | % 9
  R1*2/2 | % 10
  des1-- | % 11
  R1*2/2 | % 12
  des1--\< | % 13
  R1*2/2 | % 14
  des1-- | % 15
  aes,1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default des1--\f | % 17
  R1*2/2 | % 18
  aes,1-- | % 19
  R1*2/2 | % 20
  des1--\< | % 21
  R1*2/2 | % 22
  des1-- | % 23
  aes,1--\! | % 24
  \break
  \mark \default des1--\mf | % 25
  R1*2/2 | % 26
  des1-- | % 27
  R1*2/2 | % 28
  des1--\> | % 29
  R1*2/2 | % 30
  aes,1--^\markup { \italic "rit." } | % 31
  des1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Rhumba" 4 = 116 \mark \default g,4.--\mf g,8-. r2 | % 1
  g,4.-- g,8-. g,4.-- r8 | % 2
  g,4.-- g,8-. r2 | % 3
  d,4.-- d,8-. d,4.-- r8 | % 4
  g,4.-- g,8-. r2 | % 5
  g,4.-- g,8-. g,4.-- r8 | % 6
  d,4.-- d,8-. r2 | % 7
  g,4.-- g,8-. g,4.-- r8 | % 8
  \break
  \mark \default bes,4.--\mp bes,8-. r2 | % 9
  bes,4.-- bes,8-. bes,4.-- r8 | % 10
  bes,4.-- bes,8-. r2 | % 11
  f,4.-- f,8-. f,4.-- r8 | % 12
  bes,4.--\< bes,8-. r2 | % 13
  bes,4.-- bes,8-. bes,4.-- r8 | % 14
  bes,4.-- bes,8-. r2 | % 15
  bes,4.--\! bes,8-. bes,4.-- r8 | % 16
  \break
  \mark \default g,4.--\mf g,8-. r2 | % 17
  g,4.-- g,8-. g,4.-- r8 | % 18
  g,4.-- g,8-. r2 | % 19
  d,4.-- d,8-. d,4.-- r8 | % 20
  g,4.--\< g,8-. r2 | % 21
  g,4.-- g,8-. g,4.-- r8 | % 22
  g,4.-- g,8-. r2 | % 23
  d,4.--\! d,8-. d,4.-- r8 | % 24
  \break
  \mark \default g,4.--\f g,8-. r2 | % 25
  g,4.-- g,8-. g,4.-- r8 | % 26
  d,4.-- d,8-. r2 | % 27
  d,4.-- d,8-. d,4.-- r8 | % 28
  g,4.--\> g,8-. r2 | % 29
  g,4.-- g,8-. g,4.-- r8 | % 30
  d,4.--^\markup { \italic "rit." } d,8-. r2 | % 31
  g,4.--\!\mp g,8-. g,4.-- r8 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 72 \mark \default ees,1--\p | % 1
  R1*4/4 | % 2
  ees,1-- | % 3
  R1*4/4 | % 4
  ees,1-- | % 5
  R1*4/4 | % 6
  ees,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default ees,1--\mp | % 9
  R1*4/4 | % 10
  ees,1-- | % 11
  R1*4/4 | % 12
  ees,1--\< | % 13
  R1*4/4 | % 14
  ees,1-- | % 15
  bes,1--\! | % 16
  \break
  \tempo "Più mosso" 4 = 77 \mark \default ees,1--\mf | % 17
  R1*4/4 | % 18
  ees,1-- | % 19
  R1*4/4 | % 20
  ees,1--\< | % 21
  R1*4/4 | % 22
  ees,1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees,1--\f | % 25
  R1*4/4 | % 26
  ees,1-- | % 27
  R1*4/4 | % 28
  ees,1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees,1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegro" 4 = 90 \mark \default ges,1--\mp | % 1
  R1*4/4 | % 2
  des1-- | % 3
  R1*4/4 | % 4
  ges,1-- | % 5
  R1*4/4 | % 6
  des1-- | % 7
  ges,1-- | % 8
  \break
  \mark \default ges,1-- | % 9
  R1*4/4 | % 10
  des1-- | % 11
  R1*4/4 | % 12
  ges,1--\< | % 13
  R1*4/4 | % 14
  des1-- | % 15
  ges,1--\! | % 16
  \break
  \mark \default ges,1--\mf | % 17
  R1*4/4 | % 18
  des1-- | % 19
  R1*4/4 | % 20
  ges,1--\< | % 21
  R1*4/4 | % 22
  des1-- | % 23
  ges,1--\! | % 24
  \break
  \mark \default ges,1--\f | % 25
  R1*4/4 | % 26
  des1-- | % 27
  R1*4/4 | % 28
  ges,1--\> | % 29
  R1*4/4 | % 30
  des1--^\markup { \italic "rit." } | % 31
  ges,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Tempo di marcia" 4 = 110 \mark \default ees,2-.\mf ees,2-. | % 1
  ees,2.-. ees,4-. | % 2
  ees,2-. ees,2-. | % 3
  ees,2-. ees,2-. | % 4
  bes,2-. bes,2-. | % 5
  bes,2.-. bes,4-. | % 6
  bes,2-. bes,2-. | % 7
  ees,2-. ees,2-. | % 8
  \break
  \mark \default ges,2-.\f ges,2-. | % 9
  ges,2.-. ges,4-. | % 10
  ges,2-. ges,2-. | % 11
  ges,2-. ges,2-. | % 12
  ges,2-.\< ges,2-. | % 13
  des2.-. des4-. | % 14
  ges,2-. ges,2-. | % 15
  ges,2-.\! ges,2-. | % 16
  \break
  \tempo "Più mosso" 4 = 118 \mark \default ees,2-. ees,2-. | % 17
  ees,2.-. ees,4-. | % 18
  bes,2-. bes,2-. | % 19
  bes,2-. bes,2-. | % 20
  ees,2-.\< ees,2-. | % 21
  ees,2.-. ees,4-. | % 22
  ees,2-. ees,2-. | % 23
  bes,2-.\! bes,2-. | % 24
  \break
  \mark \default ees,2-.\ff ees,2-. | % 25
  bes,2.-. bes,4-. | % 26
  ees,2-. ees,2-. | % 27
  bes,2-. bes,2-. | % 28
  ees,2-.\> ees,2-. | % 29
  ees,2.-. ees,4-. | % 30
  bes,2-.^\markup { \italic "rit." } bes,2-. | % 31
  ees,2-.\!\mp ees,2-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 98 \mark \default g,1--\mf | % 1
  R1*4/4 | % 2
  g,1-- | % 3
  R1*4/4 | % 4
  d,1-- | % 5
  R1*4/4 | % 6
  d,1-- | % 7
  g,1-- | % 8
  \break
  \mark \default c1--\mp | % 9
  R1*4/4 | % 10
  g,1-- | % 11
  R1*4/4 | % 12
  g,1--\< | % 13
  R1*4/4 | % 14
  c1-- | % 15
  c1--\! | % 16
  \break
  \mark \default d,1--\mf | % 17
  R1*4/4 | % 18
  g,1-- | % 19
  R1*4/4 | % 20
  g,1--\< | % 21
  R1*4/4 | % 22
  g,1-- | % 23
  d,1--\! | % 24
  \break
  \mark \default d,1--\f | % 25
  R1*4/4 | % 26
  d,1-- | % 27
  R1*4/4 | % 28
  g,1--\> | % 29
  R1*4/4 | % 30
  d,1--^\markup { \italic "rit." } | % 31
  g,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Strong strokes on the first note of each bar and a rolled-sounding build into the finish, tonic or dominant. Play with the brass." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegro maestoso" 2 = 52 \mark \default des1--\f | % 1
  R1*4/4 | % 2
  aes,1-- | % 3
  R1*4/4 | % 4
  aes,1-- | % 5
  R1*4/4 | % 6
  aes,1-- | % 7
  des1-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 52 \mark \default des4-.\mp r4 r4 | % 9
  aes,4-. r4 r4 | % 10
  aes,4-. r4 aes,4-. | % 11
  des4-. r4 r4 | % 12
  aes,4-.\< r4 r4 | % 13
  des4-. r4 r4 | % 14
  des4-. r4 des4-. | % 15
  aes,4-.\! r4 r4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 2 = 56 \mark \default des1--\f | % 17
  R1*4/4 | % 18
  des1-- | % 19
  R1*4/4 | % 20
  des1--\< | % 21
  R1*4/4 | % 22
  des1-- | % 23
  aes,1--\! | % 24
  \break
  \mark \default aes,2-.\ff aes,2-. | % 25
  des2.-. des4-. | % 26
  des2-. des2-. | % 27
  des2-. des2-. | % 28
  des2-.\> des2-. | % 29
  des2.-. des4-. | % 30
  aes,2-.^\markup { \italic "rit." } aes,2-. | % 31
  des2-.\!\mp des2-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 60 \mark \default fis,1--\p r4 | % 1
  R1*5/4 | % 2
  fis,1-- r4 | % 3
  R1*5/4 | % 4
  fis,1-- r4 | % 5
  R1*5/4 | % 6
  fis,1-- r4 | % 7
  cis1-- r4 | % 8
  \break
  \mark \default fis,1--\mp r4 | % 9
  R1*5/4 | % 10
  fis,1-- r4 | % 11
  R1*5/4 | % 12
  fis,1--\< r4 | % 13
  R1*5/4 | % 14
  fis,1-- r4 | % 15
  cis1--\! r4 | % 16
  \break
  \mark \default fis,1--\mf r4 | % 17
  R1*5/4 | % 18
  fis,1-- r4 | % 19
  R1*5/4 | % 20
  fis,1--\< r4 | % 21
  R1*5/4 | % 22
  fis,1-- r4 | % 23
  cis1--\! r4 | % 24
  \break
  \mark \default fis,1--\f r4 | % 25
  R1*5/4 | % 26
  fis,1-- r4 | % 27
  R1*5/4 | % 28
  fis,1--\> r4 | % 29
  R1*5/4 | % 30
  cis1--^\markup { \italic "rit." } r4 | % 31
  fis,1--\!\mp r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Latin groove" 4 = 112 \mark \default ees,4.--\mf ees,8-. r2 | % 1
  ees,4.-- ees,8-. ees,4.-- r8 | % 2
  ees,4.-- ees,8-. r2 | % 3
  bes,4.-- bes,8-. bes,4.-- r8 | % 4
  ees,4.-- ees,8-. r2 | % 5
  bes,4.-- bes,8-. bes,4.-- r8 | % 6
  bes,4.-- bes,8-. r2 | % 7
  ees,4.-- ees,8-. ees,4.-- r8 | % 8
  \break
  \mark \default bes,4.--\mp bes,8-. r2 | % 9
  bes,4.-- bes,8-. bes,4.-- r8 | % 10
  f,4.-- f,8-. r2 | % 11
  bes,4.-- bes,8-. bes,4.-- r8 | % 12
  f,4.--\< f,8-. r2 | % 13
  bes,4.-- bes,8-. bes,4.-- r8 | % 14
  bes,4.-- bes,8-. r2 | % 15
  bes,4.--\! bes,8-. bes,4.-- r8 | % 16
  \break
  \tempo "Più mosso" 4 = 120 \mark \default ees,4.--\mf ees,8-. r2 | % 17
  ees,4.-- ees,8-. ees,4.-- r8 | % 18
  ees,4.-- ees,8-. r2 | % 19
  ees,4.-- ees,8-. ees,4.-- r8 | % 20
  bes,4.--\< bes,8-. r2 | % 21
  ees,4.-- ees,8-. ees,4.-- r8 | % 22
  ees,4.-- ees,8-. r2 | % 23
  bes,4.--\! bes,8-. bes,4.-- r8 | % 24
  \break
  \mark \default ees,4.--\f ees,8-. r2 | % 25
  ees,4.-- ees,8-. ees,4.-- r8 | % 26
  bes,4.-- bes,8-. r2 | % 27
  ees,4.-- ees,8-. ees,4.-- r8 | % 28
  ees,4.--\> ees,8-. r2 | % 29
  ees,4.-- ees,8-. ees,4.-- r8 | % 30
  bes,4.--^\markup { \italic "rit." } bes,8-. r2 | % 31
  ees,4.--\!\mp ees,8-. ees,4.-- r8 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegro" 4 = 84 \mark \default ges,1--\mp | % 1
  R1*2/2 | % 2
  ges,1-- | % 3
  R1*2/2 | % 4
  ges,1-- | % 5
  R1*2/2 | % 6
  ges,1-- | % 7
  des1-- | % 8
  \break
  \mark \default ges,1-- | % 9
  R1*2/2 | % 10
  ges,1-- | % 11
  R1*2/2 | % 12
  ges,1--\< | % 13
  R1*2/2 | % 14
  ges,1-- | % 15
  des1--\! | % 16
  \break
  \mark \default ges,1--\mf | % 17
  R1*2/2 | % 18
  ges,1-- | % 19
  R1*2/2 | % 20
  ges,1--\< | % 21
  R1*2/2 | % 22
  ges,1-- | % 23
  des1--\! | % 24
  \break
  \mark \default ges,1--\f | % 25
  R1*2/2 | % 26
  ges,1-- | % 27
  R1*2/2 | % 28
  ges,1--\> | % 29
  R1*2/2 | % 30
  des1--^\markup { \italic "rit." } | % 31
  ges,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Long, soft, warm notes on the tonic or dominant, like a heartbeat; let them ring." } \new Staff { \clef bass \compressMMRests { \time 12/8 \tempo "Andante" 4. = 36 \mark \default e,1--\pp r8 r4. | % 1
  R1*12/8 | % 2
  e,1-- r8 r4. | % 3
  R1*12/8 | % 4
  b,1-- r8 r4. | % 5
  R1*12/8 | % 6
  b,1-- r8 r4. | % 7
  e,1-- r8 r4. | % 8
  \break
  \mark \default e,1--\p r8 r4. | % 9
  R1*12/8 | % 10
  e,1-- r8 r4. | % 11
  R1*12/8 | % 12
  e,1--\< r8 r4. | % 13
  R1*12/8 | % 14
  e,1-- r8 r4. | % 15
  b,1--\! r8 r4. | % 16
  \break
  \tempo "Più mosso" 4. = 38 \mark \default b,1--\mp r8 r4. | % 17
  R1*12/8 | % 18
  e,1-- r8 r4. | % 19
  R1*12/8 | % 20
  b,1--\< r8 r4. | % 21
  R1*12/8 | % 22
  e,1-- r8 r4. | % 23
  b,1--\! r8 r4. | % 24
  \break
  \mark \default e,1--\p r8 r4. | % 25
  R1*12/8 | % 26
  b,1-- r8 r4. | % 27
  R1*12/8 | % 28
  e,1--\> r8 r4. | % 29
  R1*12/8 | % 30
  b,1--^\markup { \italic "rit." } r8 r4. | % 31
  e,1--\!\mp r8 r4. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "March" 4 = 106 \mark \default bes,2-.\mf bes,2-. | % 1
  bes,2.-. bes,4-. | % 2
  bes,2-. bes,2-. | % 3
  bes,2-. bes,2-. | % 4
  bes,2-. bes,2-. | % 5
  bes,2.-. bes,4-. | % 6
  f,2-. f,2-. | % 7
  bes,2-. bes,2-. | % 8
  \break
  \mark \default ees,2-.\f ees,2-. | % 9
  ees,2.-. ees,4-. | % 10
  bes,2-. bes,2-. | % 11
  ees,2-. ees,2-. | % 12
  ees,2-.\< ees,2-. | % 13
  bes,2.-. bes,4-. | % 14
  ees,2-. ees,2-. | % 15
  ees,2-.\! ees,2-. | % 16
  \break
  \mark \default f,2-. f,2-. | % 17
  f,2.-. f,4-. | % 18
  bes,2-. bes,2-. | % 19
  bes,2-. bes,2-. | % 20
  bes,2-.\< bes,2-. | % 21
  f,2.-. f,4-. | % 22
  bes,2-. bes,2-. | % 23
  f,2-.\! f,2-. | % 24
  \break
  \mark \default f,2-.\ff f,2-. | % 25
  bes,2.-. bes,4-. | % 26
  bes,2-. bes,2-. | % 27
  f,2-. f,2-. | % 28
  bes,2-.\> bes,2-. | % 29
  bes,2.-. bes,4-. | % 30
  f,2-.^\markup { \italic "rit." } f,2-. | % 31
  bes,2-.\!\mp bes,2-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3/4 \tempo "Andante" 4 = 76 \mark \default d,2.--\p | % 1
  R1*3/4 | % 2
  d,2.-- | % 3
  R1*3/4 | % 4
  d,2.-- | % 5
  R1*3/4 | % 6
  d,2.-- | % 7
  a,2.-- | % 8
  \break
  \mark \default d,2.--\mp | % 9
  R1*3/4 | % 10
  d,2.-- | % 11
  R1*3/4 | % 12
  d,2.--\< | % 13
  R1*3/4 | % 14
  d,2.-- | % 15
  a,2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 82 \mark \default d,2.--\mf | % 17
  R1*3/4 | % 18
  d,2.-- | % 19
  R1*3/4 | % 20
  d,2.--\< | % 21
  R1*3/4 | % 22
  d,2.-- | % 23
  a,2.--\! | % 24
  \break
  \mark \default d,2.--\f | % 25
  R1*3/4 | % 26
  d,2.-- | % 27
  R1*3/4 | % 28
  d,2.--\> | % 29
  R1*3/4 | % 30
  a,2.--^\markup { \italic "rit." } | % 31
  d,2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 2/2 \tempo "Allegretto" 4 = 98 \mark \default a,1--\mp | % 1
  R1*2/2 | % 2
  a,1-- | % 3
  R1*2/2 | % 4
  a,1-- | % 5
  R1*2/2 | % 6
  a,1-- | % 7
  e,1-- | % 8
  \break
  \mark \default a,1-- | % 9
  R1*2/2 | % 10
  a,1-- | % 11
  R1*2/2 | % 12
  a,1--\< | % 13
  R1*2/2 | % 14
  a,1-- | % 15
  e,1--\! | % 16
  \break
  \mark \default a,1--\mf | % 17
  R1*2/2 | % 18
  a,1-- | % 19
  R1*2/2 | % 20
  a,1--\< | % 21
  R1*2/2 | % 22
  a,1-- | % 23
  e,1--\! | % 24
  \break
  \mark \default a,1--\f | % 25
  R1*2/2 | % 26
  a,1-- | % 27
  R1*2/2 | % 28
  a,1--\> | % 29
  R1*2/2 | % 30
  e,1--^\markup { \italic "rit." } | % 31
  a,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Medium swing" 4 = 114 \mark \default ees,4-.\mf r4 ees,4-. r4 | % 1
  ees,4-. r8 ees,4-. r8 r4 | % 2
  ees,4-. r4 ees,4-. r4 | % 3
  bes,4-. r4 bes,4-. r4 | % 4
  ees,4-. r4 ees,4-. r4 | % 5
  ees,4-. r8 ees,4-. r8 r4 | % 6
  bes,4-. r4 bes,4-. r4 | % 7
  ees,4-. r4 ees,4-. r4 | % 8
  \break
  \mark \default ges,4-.\mp r4 ges,4-. r4 | % 9
  ges,4-. r8 ges,4-. r8 r4 | % 10
  ges,4-. r4 ges,4-. r4 | % 11
  des4-. r4 des4-. r4 | % 12
  ges,4-.\< r4 ges,4-. r4 | % 13
  ges,4-. r8 ges,4-. r8 r4 | % 14
  ges,4-. r4 ges,4-. r4 | % 15
  ges,4-.\! r4 ges,4-. r4 | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default bes,4-.\f r4 bes,4-. r4 | % 17
  ees,4-. r8 ees,4-. r8 r4 | % 18
  ees,4-. r4 ees,4-. r4 | % 19
  ees,4-. r4 ees,4-. r4 | % 20
  bes,4-.\< r4 bes,4-. r4 | % 21
  ees,4-. r8 ees,4-. r8 r4 | % 22
  ees,4-. r4 ees,4-. r4 | % 23
  bes,4-.\! r4 bes,4-. r4 | % 24
  \break
  \mark \default ees,4-.\mf r4 ees,4-. r4 | % 25
  ees,4-. r8 ees,4-. r8 r4 | % 26
  ees,4-. r4 ees,4-. r4 | % 27
  bes,4-. r4 bes,4-. r4 | % 28
  ees,4-.\> r4 ees,4-. r4 | % 29
  ees,4-. r8 ees,4-. r8 r4 | % 30
  bes,4-.^\markup { \italic "rit." } r4 bes,4-. r4 | % 31
  ees,4-.\!\mp r4 ees,4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Bossa nova" 4 = 116 \mark \default b,4.--\mf b,8-. r2 | % 1
  fis,4.-- fis,8-. fis,4.-- r8 | % 2
  b,4.-- b,8-. r2 | % 3
  b,4.-- b,8-. b,4.-- r8 | % 4
  fis,4.-- fis,8-. r2 | % 5
  b,4.-- b,8-. b,4.-- r8 | % 6
  fis,4.-- fis,8-. r2 | % 7
  b,4.-- b,8-. b,4.-- r8 | % 8
  \break
  \mark \default e,4.--\mp e,8-. r2 | % 9
  e,4.-- e,8-. e,4.-- r8 | % 10
  b,4.-- b,8-. r2 | % 11
  b,4.-- b,8-. b,4.-- r8 | % 12
  e,4.--\< e,8-. r2 | % 13
  e,4.-- e,8-. e,4.-- r8 | % 14
  e,4.-- e,8-. r2 | % 15
  e,4.--\! e,8-. e,4.-- r8 | % 16
  \break
  \mark \default b,4.--\mf b,8-. r2 | % 17
  fis,4.-- fis,8-. fis,4.-- r8 | % 18
  fis,4.-- fis,8-. r2 | % 19
  b,4.-- b,8-. b,4.-- r8 | % 20
  b,4.--\< b,8-. r2 | % 21
  fis,4.-- fis,8-. fis,4.-- r8 | % 22
  b,4.-- b,8-. r2 | % 23
  fis,4.--\! fis,8-. fis,4.-- r8 | % 24
  \break
  \mark \default fis,4.--\f fis,8-. r2 | % 25
  b,4.-- b,8-. b,4.-- r8 | % 26
  b,4.-- b,8-. r2 | % 27
  fis,4.-- fis,8-. fis,4.-- r8 | % 28
  b,4.--\> b,8-. r2 | % 29
  b,4.-- b,8-. b,4.-- r8 | % 30
  fis,4.--^\markup { \italic "rit." } fis,8-. r2 | % 31
  b,4.--\!\mp b,8-. b,4.-- r8 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Straight eighths" 4 = 128 \mark \default cis4-.\mf r4 cis4-. r4 | % 1
  cis4-. r4 cis4-. r4 | % 2
  cis4-. r4 cis4-. r4 | % 3
  gis,4-. r4 gis,4-. r4 | % 4
  cis4-. r4 cis4-. r4 | % 5
  gis,4-. r4 gis,4-. r4 | % 6
  gis,4-. r4 gis,4-. r4 | % 7
  cis4-. r4 cis4-. r4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 128 \mark \default gis,4-.\mp r4 r4 | % 9
  cis4-. r4 r4 | % 10
  cis4-. r4 cis4-. | % 11
  gis,4-. r4 r4 | % 12
  cis4-.\< r4 r4 | % 13
  cis4-. r4 r4 | % 14
  cis4-. r4 cis4-. | % 15
  gis,4-.\! r4 r4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 138 \mark \default cis4-.\f r4 cis4-. r4 | % 17
  cis4-. r4 cis4-. r4 | % 18
  gis,4-. r4 gis,4-. r4 | % 19
  gis,4-. r4 gis,4-. r4 | % 20
  cis4-.\< r4 cis4-. r4 | % 21
  cis4-. r4 cis4-. r4 | % 22
  cis4-. r4 cis4-. r4 | % 23
  gis,4-.\! r4 gis,4-. r4 | % 24
  \break
  \mark \default gis,4-.\ff r4 gis,4-. r4 | % 25
  cis4-. r4 cis4-. r4 | % 26
  cis4-. r4 cis4-. r4 | % 27
  gis,4-. r4 gis,4-. r4 | % 28
  cis4-.\> r4 cis4-. r4 | % 29
  cis4-. r4 cis4-. r4 | % 30
  gis,4-.^\markup { \italic "rit." } r4 gis,4-. r4 | % 31
  cis4-.\!\mp r4 cis4-. r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Adagio" 4 = 60 \mark \default ees,1--\p | % 1
  R1*4/4 | % 2
  ees,1-- | % 3
  R1*4/4 | % 4
  ees,1-- | % 5
  R1*4/4 | % 6
  bes,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default ees,1--\mp | % 9
  R1*4/4 | % 10
  ees,1-- | % 11
  R1*4/4 | % 12
  ees,1--\< | % 13
  R1*4/4 | % 14
  bes,1-- | % 15
  bes,1--\! | % 16
  \break
  \mark \default ees,1--\mf | % 17
  R1*4/4 | % 18
  ees,1-- | % 19
  R1*4/4 | % 20
  ees,1--\< | % 21
  R1*4/4 | % 22
  bes,1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default ees,1--\f | % 25
  R1*4/4 | % 26
  ees,1-- | % 27
  R1*4/4 | % 28
  ees,1--\> | % 29
  R1*4/4 | % 30
  bes,1--^\markup { \italic "rit." } | % 31
  ees,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Short, dry strokes on the beat, tonic or dominant, doubling the bass line. Damp each note so it does not blur." } \new Staff { \clef bass \compressMMRests { \time 2/4 \tempo "Alla marcia" 4 = 114 \mark \default ees,4-.\mf ees,4-. | % 1
  ees,4.-. ees,8-. | % 2
  bes,4-. bes,4-. | % 3
  ees,4-. ees,4-. | % 4
  ees,4-. ees,4-. | % 5
  ees,4.-. ees,8-. | % 6
  bes,4-. bes,4-. | % 7
  ees,4-. ees,4-. | % 8
  \break
  \mark \default bes,4-.\f bes,4-. | % 9
  bes,4.-. bes,8-. | % 10
  bes,4-. bes,4-. | % 11
  f,4-. f,4-. | % 12
  bes,4-.\< bes,4-. | % 13
  f,4.-. f,8-. | % 14
  bes,4-. bes,4-. | % 15
  bes,4-.\! bes,4-. | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default ees,4-. ees,4-. | % 17
  ees,4.-. ees,8-. | % 18
  ees,4-. ees,4-. | % 19
  bes,4-. bes,4-. | % 20
  ees,4-.\< ees,4-. | % 21
  bes,4.-. bes,8-. | % 22
  ees,4-. ees,4-. | % 23
  bes,4-.\! bes,4-. | % 24
  \break
  \mark \default ees,4-.\ff ees,4-. | % 25
  bes,4.-. bes,8-. | % 26
  bes,4-. bes,4-. | % 27
  ees,4-. ees,4-. | % 28
  ees,4-.\> ees,4-. | % 29
  ees,4.-. ees,8-. | % 30
  bes,4-.^\markup { \italic "rit." } bes,4-. | % 31
  ees,4-.\!\mp ees,4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegretto" 4 = 98 \mark \default a,1--\mp | % 1
  R1*4/4 | % 2
  e,1-- | % 3
  R1*4/4 | % 4
  a,1-- | % 5
  R1*4/4 | % 6
  e,1-- | % 7
  a,1-- | % 8
  \break
  \mark \default a,1-- | % 9
  R1*4/4 | % 10
  e,1-- | % 11
  R1*4/4 | % 12
  a,1--\< | % 13
  R1*4/4 | % 14
  e,1-- | % 15
  a,1--\! | % 16
  \break
  \mark \default a,1--\mf | % 17
  R1*4/4 | % 18
  e,1-- | % 19
  R1*4/4 | % 20
  a,1--\< | % 21
  R1*4/4 | % 22
  e,1-- | % 23
  a,1--\! | % 24
  \break
  \mark \default a,1--\f | % 25
  R1*4/4 | % 26
  e,1-- | % 27
  R1*4/4 | % 28
  a,1--\> | % 29
  R1*4/4 | % 30
  e,1--^\markup { \italic "rit." } | % 31
  a,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 12/8 \tempo "Jig tempo" 4. = 42 \mark \default des4.--\mf r4. r4. r4. | % 1
  aes,4.-- r4. r4. r4. | % 2
  aes,4.-- aes,4.-- r4. r4. | % 3
  aes,4.-- r4. r4. r4. | % 4
  des4.-- r4. r4. r4. | % 5
  des4.-- r4. r4. r4. | % 6
  aes,4.-- aes,4.-- r4. r4. | % 7
  des4.-- r4. r4. r4. | % 8
  \break
  \mark \default aes,1--\mp r8 r4. | % 9
  R1*12/8 | % 10
  des1-- r8 r4. | % 11
  R1*12/8 | % 12
  des1--\< r8 r4. | % 13
  R1*12/8 | % 14
  des1-- r8 r4. | % 15
  aes,1--\! r8 r4. | % 16
  \break
  \tempo "Più mosso" 4. = 45 \mark \default des4.--\f r4. r4. r4. | % 17
  des4.-- r4. r4. r4. | % 18
  aes,4.-- aes,4.-- r4. r4. | % 19
  aes,4.-- r4. r4. r4. | % 20
  des4.--\< r4. r4. r4. | % 21
  des4.-- r4. r4. r4. | % 22
  des4.-- des4.-- r4. r4. | % 23
  aes,4.--\! r4. r4. r4. | % 24
  \break
  \mark \default aes,4.--\mf r4. r4. r4. | % 25
  des4.-- r4. r4. r4. | % 26
  aes,4.-- aes,4.-- r4. r4. | % 27
  aes,4.-- r4. r4. r4. | % 28
  des4.--\> r4. r4. r4. | % 29
  des4.-- r4. r4. r4. | % 30
  aes,4.--^\markup { \italic "rit." } aes,4.-- r4. r4. | % 31
  des4.--\!\mp r4. r4. r4. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Tune to the tonic and the dominant of each key. Play long, warm notes on the first beat of a phrase and let them ring: you are the root of the chord, so match the low brass in pitch and length." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Easy swing" 4 = 114 \mark \default gis,4-.\mf r4 gis,4-. r4 | % 1
  dis,4-. r8 dis,4-. r8 r4 | % 2
  dis,4-. r4 dis,4-. r4 | % 3
  gis,4-. r4 gis,4-. r4 | % 4
  gis,4-. r4 gis,4-. r4 | % 5
  gis,4-. r8 gis,4-. r8 r4 | % 6
  dis,4-. r4 dis,4-. r4 | % 7
  gis,4-. r4 gis,4-. r4 | % 8
  \break
  \mark \default gis,4-.\mp r4 gis,4-. r4 | % 9
  dis,4-. r8 dis,4-. r8 r4 | % 10
  dis,4-. r4 dis,4-. r4 | % 11
  gis,4-. r4 gis,4-. r4 | % 12
  gis,4-.\< r4 gis,4-. r4 | % 13
  gis,4-. r8 gis,4-. r8 r4 | % 14
  gis,4-. r4 gis,4-. r4 | % 15
  dis,4-.\! r4 dis,4-. r4 | % 16
  \break
  \mark \default dis,4-.\f r4 dis,4-. r4 | % 17
  gis,4-. r8 gis,4-. r8 r4 | % 18
  dis,4-. r4 dis,4-. r4 | % 19
  gis,4-. r4 gis,4-. r4 | % 20
  dis,4-.\< r4 dis,4-. r4 | % 21
  gis,4-. r8 gis,4-. r8 r4 | % 22
  gis,4-. r4 gis,4-. r4 | % 23
  dis,4-.\! r4 dis,4-. r4 | % 24
  \break
  \mark \default gis,4-.\mf r4 gis,4-. r4 | % 25
  gis,4-. r8 gis,4-. r8 r4 | % 26
  dis,4-. r4 dis,4-. r4 | % 27
  dis,4-. r4 dis,4-. r4 | % 28
  gis,4-.\> r4 gis,4-. r4 | % 29
  gis,4-. r8 gis,4-. r8 r4 | % 30
  dis,4-.^\markup { \italic "rit." } r4 dis,4-. r4 | % 31
  gis,4-.\!\mp r4 gis,4-. r4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "Play the ground bass with the tuba and basses: tonic and dominant, even and warm. You are part of the foundation." } \new Staff { \clef bass \compressMMRests { \time 3,2 5/4 \tempo "Moderato" 4 = 66 \mark \default e,1--\p r4 | % 1
  R1*5/4 | % 2
  e,1-- r4 | % 3
  R1*5/4 | % 4
  e,1-- r4 | % 5
  R1*5/4 | % 6
  e,1-- r4 | % 7
  b,1-- r4 | % 8
  \break
  \mark \default e,1--\mp r4 | % 9
  R1*5/4 | % 10
  e,1-- r4 | % 11
  R1*5/4 | % 12
  e,1--\< r4 | % 13
  R1*5/4 | % 14
  e,1-- r4 | % 15
  b,1--\! r4 | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default e,1--\mf r4 | % 17
  R1*5/4 | % 18
  e,1-- r4 | % 19
  R1*5/4 | % 20
  e,1--\< r4 | % 21
  R1*5/4 | % 22
  e,1-- r4 | % 23
  b,1--\! r4 | % 24
  \break
  \mark \default e,1--\f r4 | % 25
  R1*5/4 | % 26
  e,1-- r4 | % 27
  R1*5/4 | % 28
  e,1--\> r4 | % 29
  R1*5/4 | % 30
  b,1--^\markup { \italic "rit." } r4 | % 31
  e,1--\!\mp r4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Timpani — The Daily Read: Book 1 } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "Support the bass line with tonic and dominant notes on the strong beats; keep the sound clear so the tune entries are heard." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Moderato" 4 = 82 \mark \default ges,1--\mp | % 1
  R1*4/4 | % 2
  ges,1-- | % 3
  R1*4/4 | % 4
  ges,1-- | % 5
  R1*4/4 | % 6
  ges,1-- | % 7
  ges,1-- | % 8
  \break
  \mark \default ges,1-- | % 9
  R1*4/4 | % 10
  ges,1-- | % 11
  R1*4/4 | % 12
  ges,1--\< | % 13
  R1*4/4 | % 14
  ges,1-- | % 15
  ges,1--\! | % 16
  \break
  \mark \default ges,1--\mf | % 17
  R1*4/4 | % 18
  ges,1-- | % 19
  R1*4/4 | % 20
  ges,1--\< | % 21
  R1*4/4 | % 22
  ges,1-- | % 23
  ges,1--\! | % 24
  \break
  \mark \default ges,1--\f | % 25
  R1*4/4 | % 26
  ges,1-- | % 27
  R1*4/4 | % 28
  ges,1--\> | % 29
  R1*4/4 | % 30
  des1--^\markup { \italic "rit." } | % 31
  ges,1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Strong strokes on the first note of each bar and a rolled-sounding build into the finish, tonic or dominant. Play with the brass." } \new Staff { \clef bass \compressMMRests { \time 4/4 \tempo "Allegro maestoso" 2 = 54 \mark \default bes,1--\f | % 1
  R1*4/4 | % 2
  f,1-- | % 3
  R1*4/4 | % 4
  bes,1-- | % 5
  R1*4/4 | % 6
  f,1-- | % 7
  bes,1-- | % 8
  \break
  \mark \default des1--\mp | % 9
  R1*4/4 | % 10
  aes,1-- | % 11
  R1*4/4 | % 12
  des1--\< | % 13
  R1*4/4 | % 14
  des1-- | % 15
  des1--\! | % 16
  \break
  \tempo "Più mosso" 2 = 58 \mark \default f,1--\f | % 17
  R1*4/4 | % 18
  f,1-- | % 19
  R1*4/4 | % 20
  f,1--\< | % 21
  R1*4/4 | % 22
  bes,1-- | % 23
  f,1--\! | % 24
  \break
  \mark \default bes,2-.\ff bes,2-. | % 25
  bes,2.-. bes,4-. | % 26
  f,2-. f,2-. | % 27
  f,2-. f,2-. | % 28
  bes,2-.\> bes,2-. | % 29
  bes,2.-. bes,4-. | % 30
  f,2-.^\markup { \italic "rit." } f,2-. | % 31
  bes,2-.\!\mp bes,2-. | % 32
 \bar "|." } }
 } }

\version "2.24.3"
#(set-global-staff-size 14.5)

\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.55\in right-margin = 0.55\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 0 ragged-right = ##f ragged-bottom = ##t ragged-last-bottom = ##t page-breaking = #ly:minimal-breaking
  system-system-spacing = #'((basic-distance . 16) (minimum-distance . 11) (padding . 3) (stretchability . 3))
  score-system-spacing = #'((basic-distance . 12) (minimum-distance . 9) (padding . 2) (stretchability . 0))
  markup-system-spacing = #'((basic-distance . 6) (minimum-distance . 4) (padding . 1) (stretchability . 0))
  score-markup-spacing = #'((basic-distance . 9) (minimum-distance . 6) (padding . 1) (stretchability . 0))
  scoreTitleMarkup = \markup { \column { \vspace #1.6
       \override #'(baseline-skip . 2.4) \line {
         \override #'(font-name . "TeX Gyre Schola Bold") \fontsize #10 \fromproperty #'header:number
         \hspace #1.2 \with-color #(x11-color 'grey55) \override #'(thickness . 1.6) \draw-line #'(0 . 4.6) \hspace #1.4
         \column { \vspace #0.15
           \with-color #(x11-color 'grey35) \fontsize #-3 \bold \caps "Focus"
           \vspace #0.25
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

\bookpart {  \header { title = "No. 1" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 1" number = "1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 66 \mark \default r4 g'2--\p g'4-- | % 1
  r4 a'2-- a'4-- | % 2
  r4 a'2-- a'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 g'2-- g'4-- | % 5
  r4 a'2-- a'4-- | % 6
  r4 g'2-- g'4-- | % 7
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
  \mark \default g1--\f | % 17
  a1-- \breathe | % 18
  g1-- | % 19
  c'1-- \breathe | % 20
  a1--\< | % 21
  g1-- \breathe | % 22
  a1-- | % 23
  b1--\! \breathe | % 24
  \break
  \mark \default g'2--\mf f'2-- | % 25
  e'1-- \breathe | % 26
  f'2-- e'2-- | % 27
  d'1-- \breathe | % 28
  a'4\> a'4 g'2-- | % 29
  f'4 a'4 d''2-- \breathe | % 30
  g'2--^\markup { \italic "rit." } d''2-- | % 31
  c''1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" number = "2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 c'4-.\mp r4 c'4-. | % 9
  r4 c'4-. r4 c'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \mark \default c'1--\mf | % 17
  c'1-- \breathe | % 18
  d'1-- | % 19
  c'1-- \breathe | % 20
  d'1--\< | % 21
  c'1-- \breathe | % 22
  bes1-- | % 23
  g1--\! \breathe | % 24
  \break
  \mark \default f'4\f e'4 d'2 | % 25
  e'2 \breathe d'2 | % 26
  d'4 d'4 e'2 \breathe | % 27
  e'2 g'2 | % 28
  f'2\> \breathe a'2 | % 29
  a'2 bes'2 \breathe | % 30
  c''4^\markup { \italic "rit." } a'4 g'4 f'4 | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 3" number = "3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Moderato" 4 = 84 \mark \default r4 b2--\mp b4-- | % 1
  r4 b2-- b4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 a2-- a4-- | % 4
  r4 b2-- b4-- | % 5
  r4 b2-- b4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 a2-- a4-- | % 8
  \break
  \mark \default r4 b4-. r4 b4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 b4-. r4 b4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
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
  \mark \default g'1\f | % 25
  g'1 | % 26
  g'2 \breathe a'4 fis'4 | % 27
  fis'2 a'2 | % 28
  g'4\> a'4 g'2 \breathe | % 29
  g'4 a'4 b'4 a'4 | % 30
  a'2^\markup { \italic "rit." } g'2 | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" number = "4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \major \tempo "March" 2 = 54 \mark \default r4 c'4-.\mf r4 c'4-. | % 1
  r4 c'4-. r4 c'4-. | % 2
  r4 b4-. r4 b4-. | % 3
  r4 g4-. r4 g4-. | % 4
  r4 g4-. r4 g4-. | % 5
  r4 g4-. r4 g4-. | % 6
  r4 g4-. r4 g4-. | % 7
  r4 g4-. r4 g4-. | % 8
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
  \mark \default r4 g4-.\f r4 g4-. | % 17
  r4 g4-. r4 g4-. | % 18
  r4 g4-. r4 g4-. | % 19
  r4 g4-. r4 g4-. | % 20
  r4 c'4-.\< r4 c'4-. | % 21
  r4 a4-. r4 a4-. | % 22
  r4 d'4-. r4 d'4-. | % 23
  r4 b4-.\! r4 b4-. | % 24
  \break
  \mark \default e'2\ff f'2 | % 25
  g'1 | % 26
  d'2 \breathe e'2 | % 27
  f'1 | % 28
  a'4-.\> a'4-. g'2 | % 29
  f'4-. a'4-. d''2 \breathe | % 30
  g'2^\markup { \italic "rit." } d''2 | % 31
  c''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 5" number = "5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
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
  r4 b4-. r4 b4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 b4-. r4 b4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \mark \default g1--\f | % 17
  a1-- \breathe | % 18
  b1-- | % 19
  b1-- \breathe | % 20
  g1--\< | % 21
  b1-- \breathe | % 22
  c'1-- | % 23
  a1--\! \breathe | % 24
  \break
  \mark \default d'2\mf d'2 | % 25
  d'2 e'2 \breathe | % 26
  e'4 d'4 d'2 | % 27
  d'4 d'4 d'2 \breathe | % 28
  e'4\> d'4 fis'2 | % 29
  g'2 fis'2 \breathe | % 30
  fis'4^\markup { \italic "rit." } g'4 g'2 | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" number = "6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Allegretto" 4 = 104 \mark \default c'4--\mf c'2-- c'4-- | % 1
  d'4-- d'2-- d'4-- | % 2
  d'4-- d'2-- \breathe d'4-- | % 3
  c'4-- c'2-- c'4-- | % 4
  c'4-- c'2-- c'4-- | % 5
  c'4-- c'2-- \breathe c'4-- | % 6
  c'4-- c'2-- c'4-- | % 7
  c'4-- c'2-- c'4-- | % 8
  \break
  \mark \default r4 a4-.\mp r4 a4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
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
  \mark \default a1--\f | % 25
  a1-- | % 26
  bes1-- \breathe | % 27
  c'1-- | % 28
  d'1--\> | % 29
  d'1-- \breathe | % 30
  c'1--^\markup { \italic "rit." } | % 31
  c'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 7" number = "7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Lento" 4 = 54 \mark \default r4 b2--\pp b4-- | % 1
  r4 b2-- b4-- | % 2
  r4 b2-- b4-- | % 3
  r4 a2-- a4-- | % 4
  r4 g2-- g4-- | % 5
  r4 g2-- g4-- | % 6
  r4 a2-- a4-- | % 7
  r4 b2-- b4-- | % 8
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
  \mark \default r4 b4-.\mp r4 b4-. | % 17
  r4 b4-. r4 b4-. | % 18
  r4 b4-. r4 b4-. | % 19
  r4 b4-. r4 b4-. | % 20
  r4 c'4-.\< r4 c'4-. | % 21
  r4 c'4-. r4 c'4-. | % 22
  r4 c'4-. r4 c'4-. | % 23
  r4 d'4-.\! r4 d'4-. | % 24
  \break
  \mark \default b1--\p | % 25
  g2-- \breathe a2-- | % 26
  a1-- \breathe | % 27
  fis2-- g2-- | % 28
  e2--\> \breathe a4 d'4 | % 29
  c'2-- b4 a4 \breathe | % 30
  d'2--^\markup { \italic "rit." } a2-- | % 31
  g1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" number = "8" opus = "Open with a big, proud brass sound, answer softly in the woodwinds, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \major \tempo "Maestoso" 2 = 50 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default c'4--\mp c'2-- c'4-- | % 9
  c'4-- c'2-- c'4-- | % 10
  c'4-- c'2-- \breathe c'4-- | % 11
  c'4-- c'2-- c'4-- | % 12
  c'4--\< c'2-- c'4-- | % 13
  bes4-- bes2-- \breathe bes4-- | % 14
  bes4-- bes2-- bes4-- | % 15
  c'4--\! c'2-- c'4-- | % 16
  \break
  \mark \default c'1--\f \breathe | % 17
  c'1-- | % 18
  c'1-- | % 19
  a1-- \breathe | % 20
  a1--\< | % 21
  bes1-- | % 22
  bes1-- \breathe | % 23
  c'1--\! | % 24
  \break
  \mark \default a2->\ff bes2 | % 25
  c'1-> \breathe | % 26
  g2-> a2 | % 27
  bes1-> | % 28
  d'4->\> d'4 c'2 \breathe | % 29
  bes4-> a4 g2 | % 30
  c'2->^\markup { \italic "rit." } g2 | % 31
  f1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 9" number = "9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \major \tempo "Allegro" 2 = 58 \mark \default r4 c'2--\mf c'4-- | % 1
  r4 b2-- b4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 b2-- b4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 b2-- b4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 b2-- b4-- | % 8
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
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
  \mark \default g4\ff f4 g2 | % 25
  g2 f2 | % 26
  f2 e4 f4 \breathe | % 27
  g2 a2 | % 28
  g2\> a4 b4 | % 29
  a4 g4 a4 b4 \breathe | % 30
  b2^\markup { \italic "rit." } c'4 c'4 | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" number = "10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Moderato" 4 = 92 \mark \default b1--\mf | % 1
  b1-- | % 2
  b1-- \breathe | % 3
  a1-- | % 4
  b1-- | % 5
  b1-- \breathe | % 6
  a1-- | % 7
  b1-- | % 8
  \break
  \mark \default g4--\mp g2-- \breathe g4-- | % 9
  a4-- a2-- a4-- | % 10
  a4-- a2-- a4-- | % 11
  b4-- b2-- \breathe b4-- | % 12
  c'4--\< c'2-- c'4-- | % 13
  a4-- a2-- a4-- | % 14
  g4-- g2-- \breathe g4-- | % 15
  a4--\! a2-- a4-- | % 16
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
  \mark \default g2->\ff fis2 | % 25
  g1-> | % 26
  fis2-> \breathe e2 | % 27
  fis1-> | % 28
  e4->\> a4 d'2 \breathe | % 29
  c'4-> b4 a2 | % 30
  d'2->^\markup { \italic "rit." } a2 | % 31
  g1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 11" number = "11" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Moderato" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a'2--\mp f'4 a'4 | % 9
  f'4 e'4 f'4 a'4 \breathe | % 10
  g'2-- e'4 g'4 | % 11
  e'4 d'4 e'4 g'4 \breathe | % 12
  a'2--\< c''4 a'4 | % 13
  bes'2-- d''4 bes'4 \breathe | % 14
  bes'2-- a'4 g'4 | % 15
  e'1--\! \breathe | % 16
  \break
  \mark \default cis'1--\f | % 17
  a1-- \breathe | % 18
  a1-- | % 19
  cis'1-- \breathe | % 20
  d'1--\< | % 21
  d'1-- \breathe | % 22
  d'1-- | % 23
  cis'1--\! \breathe | % 24
  \break
  \mark \default a1--\mf | % 25
  c'2-- a2-- \breathe | % 26
  g1-- | % 27
  bes2-- g2-- \breathe | % 28
  bes2--\> a4 a4 | % 29
  g2-- f4 e4 \breathe | % 30
  a2.--^\markup { \italic "rit." } e4 | % 31
  d'1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" number = "12" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Waltz" 4 = 116 \mark \default r4 c'4-.\mp c'4-. | % 1
  r4 d'4-. d'4-. | % 2
  r4 d'4-. d'4-. | % 3
  r4 a4-. a4-. | % 4
  r4 a4-. a4-. | % 5
  r4 bes4-. bes4-. | % 6
  r4 c'4-. c'4-. | % 7
  r4 c'4-. c'4-. | % 8
  \break
  \mark \default r4 d'4-.\mf d'4-. | % 9
  r4 d'4-. d'4-. | % 10
  r4 c'4-. c'4-. | % 11
  r4 c'4-. c'4-. | % 12
  r4 d'4-.\< d'4-. | % 13
  r4 d'4-. d'4-. | % 14
  r4 bes4-. bes4-. | % 15
  r4 c'4-.\! c'4-. | % 16
  \break
  \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default g4 g2 | % 25
  a4 a2 | % 26
  a4 a2 | % 27
  bes4 bes2 \breathe | % 28
  bes4\> bes2 | % 29
  bes4 bes2 | % 30
  g2^\markup { \italic "rit." } g4 | % 31
  a2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 13" number = "13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Andante" 4 = 74 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 d'4-.\mp r4 d'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 cis'4-. r4 cis'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \mark \default d'1--\mf | % 17
  d'1-- \breathe | % 18
  d'1-- | % 19
  cis'1-- \breathe | % 20
  d'1--\< | % 21
  d'1-- \breathe | % 22
  d'1-- | % 23
  a1--\! \breathe | % 24
  \break
  \mark \default a8\f f8 a8 f8 g2 | % 25
  f2 a2 \breathe | % 26
  bes4 c'4 e'2 | % 27
  e'2 d'8 cis'8 bes4 \breathe | % 28
  a2.\> bes4 | % 29
  bes8 c'8 a4 g2 \breathe | % 30
  a2^\markup { \italic "rit." } bes4 cis'4 | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" number = "14" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Vivace" 4 = 108 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 c'4-.\mp r4 c'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \mark \default c'4--\mf c'2-- c'4-- | % 17
  c'4-- c'2-- c'4-- | % 18
  c'4-- c'2-- \breathe c'4-- | % 19
  c'4-- c'2-- c'4-- | % 20
  d'4--\< d'2-- d'4-- | % 21
  d'4-- d'2-- \breathe d'4-- | % 22
  g4-- g2-- g4-- | % 23
  g4--\! g2-- g4-- | % 24
  \break
  \mark \default a2\f \breathe g2 | % 25
  f2 a2 | % 26
  g2 f2 | % 27
  e2 \breathe g2 | % 28
  d'4-.\> d'4-. c'4-. c'4-. | % 29
  bes4-. a4-. a4-. g4-. | % 30
  c'2.^\markup { \italic "rit." } \breathe g4-. | % 31
  f1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 15" number = "15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Moderato" 4 = 82 \mark \default r4 d'2--\mp d'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 a2-- a4-- | % 4
  r4 d'2-- d'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 d'2-- d'4-- | % 7
  r4 cis'2-- cis'4-- | % 8
  \break
  \mark \default r4 d'4-. r4 d'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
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
  \mark \default a2\f g4-. bes4-. | % 25
  bes8-. c'8-. e'8-. f'8-. e'2 | % 26
  d'2. \breathe c'4-. | % 27
  cis'2. bes4-. | % 28
  a4-.\> g4-. a4-. bes4-. \breathe | % 29
  bes4-. c'4-. d'8-. f'8-. d'4-. | % 30
  cis'2^\markup { \italic "rit." } d'2 | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" number = "16" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Andante" 4 = 92 \mark \default r4 a4-.\mf r4 a4-. | % 1
  r4 bes4-. r4 bes4-. | % 2
  r4 bes4-. r4 bes4-. | % 3
  r4 g4-. r4 g4-. | % 4
  r4 a4-. r4 a4-. | % 5
  r4 bes4-. r4 bes4-. | % 6
  r4 g4-. r4 g4-. | % 7
  r4 a4-. r4 a4-. | % 8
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
  \mark \default a1-- | % 17
  bes1-- | % 18
  g1-- \breathe | % 19
  a1-- | % 20
  c'1--\< | % 21
  c'1-- \breathe | % 22
  bes1-- | % 23
  c'1--\! | % 24
  \break
  \mark \default c'1\f \breathe | % 25
  c'1 | % 26
  bes1 | % 27
  bes1 \breathe | % 28
  d'2\> c'2 | % 29
  bes2 g2 | % 30
  c'2.^\markup { \italic "rit." } \breathe g4 | % 31
  f1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 17" number = "17" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Moderato" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f'2--\mp d'2-- | % 9
  d'4 bes4 d'2-- \breathe | % 10
  e'2-- cis'2-- | % 11
  cis'4 a4 cis'2-- \breathe | % 12
  f2--\< a2-- | % 13
  g2-- bes2-- \breathe | % 14
  bes2-- g2-- | % 15
  a1--\! \breathe | % 16
  \break
  \mark \default d'1--\f | % 17
  d'1-- \breathe | % 18
  c'1-- | % 19
  c'1-- \breathe | % 20
  d'1--\< | % 21
  d'1-- \breathe | % 22
  d'1-- | % 23
  cis'1--\! \breathe | % 24
  \break
  \mark \default f'1--\mf | % 25
  a'1-- \breathe | % 26
  e'1-- | % 27
  g'1-- \breathe | % 28
  bes'2--\> a'2-- | % 29
  g'2-- e'2-- \breathe | % 30
  a'2.--^\markup { \italic "rit." } e'4 | % 31
  d''1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" number = "18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default a2.--\mp | % 9
  a2.-- | % 10
  bes2.-- \breathe | % 11
  g2.-- | % 12
  a2.--\< | % 13
  a2.-- \breathe | % 14
  bes2.-- | % 15
  g2.--\! | % 16
  \break
  \mark \default a2.--\mf \breathe | % 17
  a2.-- | % 18
  bes2.-- | % 19
  g2.-- \breathe | % 20
  a2.--\< | % 21
  a2.-- | % 22
  bes2.-- \breathe | % 23
  g2.--\! | % 24
  \break
  \mark \default a'2\f g'8 f'8 | % 25
  f'4 f'4 g'8 f'8 \breathe | % 26
  f'2 g'4 | % 27
  g'4 f'4 g'4 | % 28
  a'8\> bes'8 bes'4 bes'4 \breathe | % 29
  a'2. | % 30
  g'4^\markup { \italic "rit." } f'4 e'4 | % 31
  f'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 19" number = "19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Allegro" 4 = 80 \mark \default r4 a2--\mp a4-- | % 1
  r4 bes2-- bes4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 cis'2-- cis'4-- | % 4
  r4 a2-- a4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 cis'2-- cis'4-- | % 8
  \break
  \mark \default r4 a4-. r4 a4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 cis'4-. r4 cis'4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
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
  \mark \default a2.\f g4-. | % 25
  g4-. a4-. g4-. a4-. \breathe | % 26
  g4-. a4-. c'4-. a4-. | % 27
  a2. g4-. \breathe | % 28
  d'2.\> bes4-. | % 29
  bes2 c'2 \breathe | % 30
  cis'8-.^\markup { \italic "rit." } d'8-. e'4-. d'2 | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" number = "20" opus = "Short notes, bright sound: do not let the tempo drag." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Vivace" 4 = 98 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 d'4-.\mp r4 d'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \mark \default c'4--\mf c'2-- c'4-- | % 17
  c'4-- c'2-- c'4-- | % 18
  c'4-- c'2-- \breathe c'4-- | % 19
  d'4-- d'2-- d'4-- | % 20
  c'4--\< c'2-- c'4-- | % 21
  bes4-- bes2-- \breathe bes4-- | % 22
  bes4-- bes2-- bes4-- | % 23
  c'4--\! c'2-- c'4-- | % 24
  \break
  \mark \default a1\f \breathe | % 25
  a1 | % 26
  g1 | % 27
  g1 \breathe | % 28
  d'2\> c'2 | % 29
  bes2 g2 | % 30
  c'2.^\markup { \italic "rit." } \breathe g4-. | % 31
  f1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 21" number = "21" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Allegretto" 4 = 108 \mark \default d'4--\mf d'2-- d'4-- | % 1
  c'4-- c'2-- c'4-- | % 2
  bes4-- bes2-- \breathe bes4-- | % 3
  bes4-- bes2-- bes4-- | % 4
  d'4-- d'2-- d'4-- | % 5
  a4-- a2-- \breathe a4-- | % 6
  cis'4-- cis'2-- cis'4-- | % 7
  d'4-- d'2-- d'4-- | % 8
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
  \mark \default d'4-- d'2-- d'4-- | % 17
  c'4-- c'2-- c'4-- | % 18
  c'4-- c'2-- \breathe c'4-- | % 19
  cis'4-- cis'2-- cis'4-- | % 20
  d'4--\< d'2-- d'4-- | % 21
  d'4-- d'2-- \breathe d'4-- | % 22
  d'4-- d'2-- d'4-- | % 23
  cis'4--\! cis'2-- cis'4-- | % 24
  \break
  \mark \default g2.\f \breathe a4-. | % 25
  bes2 g2 | % 26
  a2. bes4-. | % 27
  cis'2 \breathe a2 | % 28
  bes2.\> a4-. | % 29
  g2. e4-. | % 30
  a2.^\markup { \italic "rit." } \breathe e4-. | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" number = "22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Adagio" 4 = 50 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes2.--\p c'4 | % 9
  ees'2-- \breathe c'2-- | % 10
  a2.-- \breathe bes4 | % 11
  d'2-- bes2-- \breathe | % 12
  bes2.--\< a4 | % 13
  c'2.-- \breathe bes4 | % 14
  bes2.-- c'4 \breathe | % 15
  d'1--\! | % 16
  \break
  \mark \default r4 bes4-.\mp r4 bes4-. | % 17
  r4 a4-. r4 a4-. | % 18
  r4 bes4-. r4 bes4-. | % 19
  r4 c'4-. r4 c'4-. | % 20
  r4 d'4-.\< r4 d'4-. | % 21
  r4 c'4-. r4 c'4-. | % 22
  r4 c'4-. r4 c'4-. | % 23
  r4 a4-.\! r4 a4-. | % 24
  \break
  \mark \default a'2.--\p g'4 \breathe | % 25
  ees'2-- g'2-- | % 26
  bes'2.-- \breathe a'4 | % 27
  fis'2-- a'2-- \breathe | % 28
  ees'2.--\> d''4 | % 29
  c''2.-- \breathe a'4 | % 30
  d''2.--^\markup { \italic "rit." } a'4 \breathe | % 31
  g'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 23" number = "23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \major \tempo "Moderato" 4 = 66 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default b2.--\mp | % 9
  b2.-- | % 10
  c'2.-- \breathe | % 11
  a2.-- | % 12
  b2.--\< | % 13
  b2.-- \breathe | % 14
  c'2.-- | % 15
  a2.--\! | % 16
  \break
  \mark \default b2.--\mf \breathe | % 17
  b2.-- | % 18
  c'2.-- | % 19
  a2.-- \breathe | % 20
  b2.--\< | % 21
  b2.-- | % 22
  c'2.-- \breathe | % 23
  a2.--\! | % 24
  \break
  \mark \default d'4\f e'4 fis'8 fis'8 | % 25
  e'2 \breathe g'8 e'8 | % 26
  e'4 g'2 | % 27
  fis'2 d'4 \breathe | % 28
  d'2\> d'4 | % 29
  e'4 g'2 | % 30
  fis'4^\markup { \italic "rit." } a'8 g'8 g'4 \breathe | % 31
  g'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" number = "24" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Andante" 4 = 72 \mark \default r4 c'2--\p c'4-- | % 1
  r4 c'2-- c'4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 a2-- a4-- | % 4
  r4 a2-- a4-- | % 5
  r4 b2-- b4-- | % 6
  r4 b2-- b4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 c'4-.\mp r4 c'4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 b4-. r4 b4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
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
  \mark \default a'1--\mf | % 25
  f'1-- \breathe | % 26
  gis'1-- | % 27
  e'1-- \breathe | % 28
  f'2--\> e'2-- | % 29
  d''2-- b'2-- \breathe | % 30
  e'2.--^\markup { \italic "rit." } b'4 | % 31
  a'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 25" number = "25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \minor \tempo "Allegro" 4 = 84 \mark \default r4 b2--\mp b4-- | % 1
  r4 b2-- b4-- | % 2
  r4 b2-- b4-- | % 3
  r4 cis'2-- cis'4-- | % 4
  r4 b2-- b4-- | % 5
  r4 b2-- b4-- | % 6
  r4 b2-- b4-- | % 7
  r4 cis'2-- cis'4-- | % 8
  \break
  \mark \default r4 b4-. r4 b4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 cis'4-. r4 cis'4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 b4-. r4 b4-. | % 14
  r4 b4-. r4 b4-. | % 15
  r4 cis'4-.\! r4 cis'4-. | % 16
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
  \mark \default b8-.\f a8-. g4-. g2 | % 25
  g2 b2 | % 26
  b4-. cis'4-. a8-. g8-. g4-. \breathe | % 27
  ais2 b4-. d'4-. | % 28
  d'4-.\> b4-. b2 | % 29
  b4-. d'8-. e'8-. d'4-. d'4-. \breathe | % 30
  cis'4-.^\markup { \italic "rit." } d'4-. cis'2 | % 31
  b1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" number = "26" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Tempo di marcia" 4 = 100 \mark \default r4 a4-.\mf r4 a4-. | % 1
  r4 bes4-. r4 bes4-. | % 2
  r4 c'4-. r4 c'4-. | % 3
  r4 a4-. r4 a4-. | % 4
  r4 a4-. r4 a4-. | % 5
  r4 bes4-. r4 bes4-. | % 6
  r4 c'4-. r4 c'4-. | % 7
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
  \mark \default a8-.\f bes8-. c'8-. bes8-. a2 | % 17
  g2. a4-. | % 18
  c'8-. d'8-. e'8-. d'8-. c'2 \breathe | % 19
  bes2. c'4-. | % 20
  d'8-.\< e'8-. f'8-. e'8-. d'2 | % 21
  c'2. \breathe d'4-. | % 22
  d'8-. c'8-. c'8-. c'8-. bes2 | % 23
  c'1\! | % 24
  \break
  \mark \default r4 a4-.\ff r4 a4-. | % 25
  r4 a4-. r4 a4-. | % 26
  r4 bes4-. r4 bes4-. | % 27
  r4 c'4-. r4 c'4-. | % 28
  r4 d'4-.\> r4 d'4-. | % 29
  r4 d'4-. r4 d'4-. | % 30
  r4 c'4-.^\markup { \italic "rit." } r4 c'4-. | % 31
  r4 c'4-.\!\mp r4 c'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 27" number = "27" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 96 \mark \default bes4--\mf bes2-- bes4-- | % 1
  g4-- g2-- g4-- | % 2
  a4-- a2-- \breathe a4-- | % 3
  bes4-- bes2-- bes4-- | % 4
  bes4-- bes2-- bes4-- | % 5
  c'4-- c'2-- \breathe c'4-- | % 6
  c'4-- c'2-- c'4-- | % 7
  d'4-- d'2-- d'4-- | % 8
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
  \mark \default bes4-- bes2-- bes4-- | % 17
  a4-- a2-- a4-- | % 18
  bes4-- bes2-- \breathe bes4-- | % 19
  g4-- g2-- g4-- | % 20
  g4--\< g2-- g4-- | % 21
  d'4-- d'2-- \breathe d'4-- | % 22
  c'4-- c'2-- c'4-- | % 23
  c'4--\! c'2-- c'4-- | % 24
  \break
  \mark \default d''4-.\f ees''4-. f''4-. ees''4-. \breathe | % 25
  d''1 | % 26
  c''4-. d''4-. ees''4-. d''4-. | % 27
  c''1 \breathe | % 28
  g'8-.\> g'8-. g'8-. f'8-. f'2 | % 29
  ees'8-. f'8-. g'8-. bes'8-. c''2 | % 30
  f'2.^\markup { \italic "rit." } \breathe c''4-. | % 31
  bes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" number = "28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 b4-.\mp r4 b4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \mark \default b1--\mf | % 17
  d'1-- \breathe | % 18
  g1-- | % 19
  b1-- \breathe | % 20
  b1--\< | % 21
  c'1-- \breathe | % 22
  g1-- | % 23
  b1--\! \breathe | % 24
  \break
  \mark \default e'2\f fis'4 e'4 | % 25
  fis'4 e'8 d'8 fis'4 e'4 \breathe | % 26
  e'2 e'8 d'8 d'4 | % 27
  dis'8 e'8 e'4 dis'2 \breathe | % 28
  e'8\> d'8 fis'4 g'2 | % 29
  e'4 g'4 e'4 d'4 \breathe | % 30
  dis'2.^\markup { \italic "rit." } e'4 | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 29" number = "29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \major \tempo "Allegretto" 4 = 92 \mark \default r4 c'2--\mp c'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 c'2-- c'4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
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
  \mark \default g2\f b2 | % 25
  b4-. d'4-. e'2 | % 26
  e'2 \breathe d'8-. e'8-. c'4-. | % 27
  c'2 b8-. c'8-. c'4-. | % 28
  g4-.\> g4-. g4-. a8-. c'8-. \breathe | % 29
  c'4-. d'4-. c'8-. a8-. b4-. | % 30
  b2^\markup { \italic "rit." } a4-. c'4-. | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" number = "30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Andante" 4 = 76 \mark \default r4 d'2--\p d'4-- | % 1
  r4 a2-- a4-- | % 2
  r4 a2-- a4-- | % 3
  r4 cis'2-- cis'4-- | % 4
  r4 d'2-- d'4-- | % 5
  r4 a2-- a4-- | % 6
  r4 cis'2-- cis'4-- | % 7
  r4 d'2-- d'4-- | % 8
  \break
  \mark \default r4 cis'4-.\mp r4 cis'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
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
  \mark \default a1--\mf | % 25
  a2-- b2-- \breathe | % 26
  g1-- | % 27
  g2-- a2-- \breathe | % 28
  b2--\> a4 a4 | % 29
  g2-- fis4 e4 \breathe | % 30
  a2.--^\markup { \italic "rit." } e4 | % 31
  d'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 31" number = "31" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Andante" 4 = 98 \mark \default r4 d'4-.\mf r4 d'4-. | % 1
  r4 d'4-. r4 d'4-. | % 2
  r4 b4-. r4 b4-. | % 3
  r4 b4-. r4 b4-. | % 4
  r4 cis'4-. r4 cis'4-. | % 5
  r4 d'4-. r4 d'4-. | % 6
  r4 cis'4-. r4 cis'4-. | % 7
  r4 d'4-. r4 d'4-. | % 8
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
  \mark \default fis8 e8 g4 fis2 | % 17
  fis2 fis2 | % 18
  a8 g8 b4 a2 \breathe | % 19
  a2 a2 | % 20
  b8\< a8 cis'4 b2 | % 21
  b2 \breathe b2 | % 22
  g8 fis8 fis4 e2 | % 23
  fis1\! | % 24
  \break
  \mark \default r4 d'2--\f d'4-- | % 25
  r4 d'2-- d'4-- | % 26
  r4 b2-- b4-- | % 27
  r4 b2-- b4-- | % 28
  r4 b2--\> b4-- | % 29
  r4 cis'2-- cis'4-- | % 30
  r4 cis'2--^\markup { \italic "rit." } cis'4-- | % 31
  r4 d'2--\!\mp d'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" number = "32" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 2 = 50 \mark \default c'4\f c'4 c'2 | % 1
  c'2 c'2 | % 2
  d'4 d'4 d'2 \breathe | % 3
  d'2 d'2 | % 4
  c'2 c'2 | % 5
  c'2 \breathe c'2 | % 6
  c'4 c'4 c'2 | % 7
  c'1 | % 8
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
  \mark \default c'1-- | % 17
  c'1-- | % 18
  a1-- \breathe | % 19
  a1-- | % 20
  bes1--\< | % 21
  a1-- \breathe | % 22
  bes1-- | % 23
  c'1--\! | % 24
  \break
  \mark \default a2->\ff \breathe a2 | % 25
  a1-> | % 26
  g2-> g2 \breathe | % 27
  g1-> | % 28
  d'4->\> c'4 c'2 | % 29
  bes4-> a4 g2 \breathe | % 30
  c'2.->^\markup { \italic "rit." } g4 | % 31
  f1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 33" number = "33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes4-.\mp r4 bes4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \mark \default bes1--\mf | % 17
  a1-- \breathe | % 18
  bes1-- | % 19
  a1-- \breathe | % 20
  bes1--\< | % 21
  bes1-- \breathe | % 22
  bes1-- | % 23
  c'1--\! \breathe | % 24
  \break
  \mark \default d'4\f d'4 ees'4. d'8 | % 25
  f'4 ees'4 f'2 \breathe | % 26
  g'4. f'8 ees'2 | % 27
  d'2 d'8 ees'8 d'4 \breathe | % 28
  ees'4\> d'4 f'8 d'8 d'4 | % 29
  d'4 d'4 f'4. g'8 \breathe | % 30
  a'4^\markup { \italic "rit." } g'4 a'4. bes'8 | % 31
  bes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" number = "34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key e \minor \tempo "Moderato waltz" 4 = 132 \mark \default r4 b4-.\mp b4-. | % 1
  r4 b4-. b4-. | % 2
  r4 b4-. b4-. | % 3
  r4 c'4-. c'4-. | % 4
  r4 b4-. b4-. | % 5
  r4 b4-. b4-. | % 6
  r4 b4-. b4-. | % 7
  r4 b4-. b4-. | % 8
  \break
  \mark \default r4 c'4-.\mf c'4-. | % 9
  r4 c'4-. c'4-. | % 10
  r4 b4-. b4-. | % 11
  r4 b4-. b4-. | % 12
  r4 c'4-.\< c'4-. | % 13
  r4 c'4-. c'4-. | % 14
  r4 b4-. b4-. | % 15
  r4 b4-.\! b4-. | % 16
  \break
  \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default b2. | % 25
  g4 g2 | % 26
  g2. | % 27
  b4 b2 | % 28
  c'2.\> \breathe | % 29
  c'2. | % 30
  b2^\markup { \italic "rit." } b4 | % 31
  b2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 35" number = "35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Allegretto" 4 = 96 \mark \default r4 c'2--\mp c'4-- | % 1
  r4 b2-- b4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 c'2-- c'4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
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
  \mark \default c'4-.\f b4-. c'4. d'8-. | % 25
  d'4-. c'4-. e'8-. f'8-. e'4-. | % 26
  e'4-. f'4-. e'4-. d'8-. c'8-. \breathe | % 27
  c'4-. b4-. c'4-. c'8-. b8-. | % 28
  e'4-.\> f'4-. g'4-. f'4-. | % 29
  f'4-. g'4-. f'4-. g'4-. \breathe | % 30
  g'8-.^\markup { \italic "rit." } a'8-. f'4-. e'2 | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" number = "36" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Allegretto" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 a4-.\mp r4 a4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 cis'4-.\! r4 cis'4-. | % 16
  \break
  \mark \default d'4--\mf d'2-- d'4-- | % 17
  b4-- b2-- b4-- | % 18
  a4-- a2-- \breathe a4-- | % 19
  a4-- a2-- a4-- | % 20
  cis'4--\< cis'2-- cis'4-- | % 21
  d'4-- d'2-- \breathe d'4-- | % 22
  b4-- b2-- b4-- | % 23
  cis'4--\! cis'2-- cis'4-- | % 24
  \break
  \mark \default g2.\f \breathe g4-. | % 25
  a4-. g4-. a8-. b8-. g4-. | % 26
  a2. a4-. | % 27
  b4-. a4-. b8-. cis'8-. a4-. \breathe | % 28
  b2.\> a4-. | % 29
  g2. e'4-. | % 30
  a2.^\markup { \italic "rit." } \breathe e'4-. | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 37" number = "37" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Adagio" 4 = 50 \mark \default r4 d'2--\pp d'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 cis'2-- cis'4-- | % 4
  r4 a2-- a4-- | % 5
  r4 bes2-- bes4-- | % 6
  r4 cis'2-- cis'4-- | % 7
  r4 d'2-- d'4-- | % 8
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
  \mark \default a2--\mp f4 e4 | % 17
  f1-- \breathe | % 18
  cis'2-- a4 g4 | % 19
  a1-- \breathe | % 20
  d'2--\< bes4 a4 | % 21
  bes1-- \breathe | % 22
  bes2-- a4 g4 | % 23
  a1--\! | % 24
  \break
  \mark \default r4 a2--\p a4-- | % 25
  r4 bes2-- bes4-- | % 26
  r4 bes2-- bes4-- | % 27
  r4 cis'2-- cis'4-- | % 28
  r4 d'2--\> d'4-- | % 29
  r4 c'2-- c'4-- | % 30
  r4 cis'2--^\markup { \italic "rit." } cis'4-- | % 31
  r4 d'2--\!\mp d'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" number = "38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \minor \tempo "Moderato" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default bes2.--\mp | % 9
  c'2.-- \breathe | % 10
  a2.-- | % 11
  bes2.-- \breathe | % 12
  g2.--\< | % 13
  g2.-- \breathe | % 14
  a2.-- | % 15
  a2.--\! \breathe | % 16
  \break
  \mark \default bes2.--\mf | % 17
  c'2.-- \breathe | % 18
  a2.-- | % 19
  bes2.-- \breathe | % 20
  g2.--\< | % 21
  g2.-- \breathe | % 22
  a2.-- | % 23
  a2.--\! \breathe | % 24
  \break
  \mark \default d'2.\f | % 25
  ees'4 d'2 \breathe | % 26
  f'4 ees'4 f'8 ees'8 | % 27
  d'4 ees'4 d'4 \breathe | % 28
  ees'4\> d'4. ees'8 | % 29
  ees'4 f'4. ees'8 \breathe | % 30
  fis'4^\markup { \italic "rit." } ees'4 g'4 | % 31
  g'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 39" number = "39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Moderato" 4 = 94 \mark \default r4 g2--\mp g4-- | % 1
  r4 a2-- a4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 a2-- a4-- | % 4
  r4 b2-- b4-- | % 5
  r4 a2-- a4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 d'2-- d'4-- | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 a4-. r4 a4-. | % 14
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
  \mark \default b4-.\f g8-. a8-. g4-. a4-. | % 25
  a8-. b8-. a4-. g2 | % 26
  g2. \breathe a4-. | % 27
  a2 b4. d'8-. | % 28
  d'2.\> e'4-. | % 29
  e'2 \breathe fis'2 | % 30
  fis'2.^\markup { \italic "rit." } g'4-. | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" number = "40" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \minor \tempo "Adagio" 4 = 64 \mark \default r4 a2--\p a4-- | % 1
  r4 b2-- b4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 a2-- a4-- | % 4
  r4 a2-- a4-- | % 5
  r4 gis2-- gis4-- | % 6
  r4 gis2-- gis4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 a4-.\mp r4 a4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 a4-. r4 a4-. | % 15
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
  \mark \default a2\mf a2 | % 25
  a2 a2 \breathe | % 26
  b2 b2 | % 27
  b2 b2 \breathe | % 28
  a4\> a4 a4 a4 | % 29
  a4 a4 a4 a4 \breathe | % 30
  b2.^\markup { \italic "rit." } b4 | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 41" number = "41" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Moderato" 2 = 50 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key g \major \mark \default a4--\mp a2-- a4-- | % 9
  b4-- b2-- b4-- | % 10
  c'4-- c'2-- \breathe c'4-- | % 11
  c'4-- c'2-- c'4-- | % 12
  b4--\< b2-- b4-- | % 13
  c'4-- c'2-- \breathe c'4-- | % 14
  c'4-- c'2-- c'4-- | % 15
  b4--\! b2-- b4-- | % 16
  \break
  \key c \major \mark \default g1--\f \breathe | % 17
  g1-- | % 18
  g1-- | % 19
  g1-- \breathe | % 20
  b1--\< | % 21
  b1-- | % 22
  c'1-- \breathe | % 23
  b1--\! | % 24
  \break
  \mark \default g'1->\ff | % 25
  e'2-> \breathe f'2 | % 26
  f'1-> | % 27
  d'2-> e'2 \breathe | % 28
  a'2->\> a'4 g'4 | % 29
  f'2-> a'4 d''4 | % 30
  g'2.->^\markup { \italic "rit." } \breathe d''4 | % 31
  c''1->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" number = "42" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Andante" 4 = 62 \mark \default r4 a2--\p a4-- | % 1
  r4 g2-- g4-- | % 2
  r4 a2-- a4-- | % 3
  r4 a2-- a4-- | % 4
  r4 b2-- b4-- | % 5
  r4 b2-- b4-- | % 6
  r4 cis'2-- cis'4-- | % 7
  r4 d'2-- d'4-- | % 8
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
  \mark \default d'2--\f fis'4 e'4 | % 17
  g'8 g'8 d'4 e'2-- \breathe | % 18
  fis2-- a4 g4 | % 19
  b8 b8 fis4 g2-- \breathe | % 20
  a2--\< cis'4 b4 | % 21
  d'8 d'8 a4 b2-- \breathe | % 22
  b2-- a4 g4 | % 23
  a1--\! \breathe | % 24
  \break
  \mark \default d'1\mf | % 25
  d'2 d'2 \breathe | % 26
  a1 | % 27
  b2 b2 \breathe | % 28
  b2\> b4 b4 | % 29
  b2 b4 b4 \breathe | % 30
  cis'2.^\markup { \italic "rit." } cis'4 | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 43" number = "43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \minor \tempo "Andante" 4 = 76 \mark \default R1*3/4 | % 1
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
  d'2.-- \breathe | % 11
  cis'2.-- | % 12
  d'2.--\< | % 13
  d'2.-- \breathe | % 14
  d'2.-- | % 15
  cis'2.--\! | % 16
  \break
  \mark \default d'2.--\mf \breathe | % 17
  c'2.-- | % 18
  d'2.-- | % 19
  cis'2.-- \breathe | % 20
  d'2.--\< | % 21
  d'2.-- | % 22
  d'2.-- \breathe | % 23
  cis'2.--\! | % 24
  \break
  \mark \default a'4\f bes'8 a'4 g'8 | % 25
  g'4 f'8 d'4 f'8 \breathe | % 26
  f'4 e'4 g'8 a'8 | % 27
  a'2 a'8 a'8 | % 28
  a'8\> bes'4 a'4 bes'8 \breathe | % 29
  bes'2 d''4 | % 30
  cis''2.^\markup { \italic "rit." } | % 31
  d''2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" number = "44" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Tempo di marcia" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key bes \major \mark \default d'2.\f c'4-. | % 9
  c'2 ees'4. d'8-. | % 10
  c'2. bes4-. \breathe | % 11
  bes2 d'4. c'8-. | % 12
  d'2.\< ees'4-. | % 13
  ees'2. f'4-. \breathe | % 14
  d'2. ees'4-. | % 15
  f'1\! | % 16
  \break
  \key g \minor \mark \default r4 bes4-. r4 bes4-. | % 17
  r4 a4-. r4 a4-. | % 18
  r4 bes4-. r4 bes4-. | % 19
  r4 g4-. r4 g4-. | % 20
  r4 g4-.\< r4 g4-. | % 21
  r4 bes4-. r4 bes4-. | % 22
  r4 g4-. r4 g4-. | % 23
  r4 a4-.\! r4 a4-. | % 24
  \break
  \mark \default a2.\ff bes4-. | % 25
  bes2 g4. a8-. | % 26
  bes2. \breathe c'4-. | % 27
  c'2 a4. bes8-. | % 28
  ees'2.\> d'4-. | % 29
  c'2. \breathe a4-. | % 30
  d'2.^\markup { \italic "rit." } a4-. | % 31
  g1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 45" number = "45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \major \tempo "Moderato" 4 = 98 \mark \default r4 b2--\mp b4-- | % 1
  r4 a2-- a4-- | % 2
  r4 g2-- g4-- | % 3
  r4 g2-- g4-- | % 4
  r4 b2-- b4-- | % 5
  r4 a2-- a4-- | % 6
  r4 g2-- g4-- | % 7
  r4 g2-- g4-- | % 8
  \break
  \mark \default r4 b4-. r4 b4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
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
  \mark \default g4-.\f g4-. g4. a8-. | % 25
  a4-. c'8-. b4-. c'4. | % 26
  b8-. a8-. c'4-. b2 \breathe | % 27
  c'8-. d'4-. fis'8-. d'2 | % 28
  b2\> a4. b8-. | % 29
  c'4-. b4-. c'8-. d'8-. fis'4-. \breathe | % 30
  fis'2^\markup { \italic "rit." } g'2 | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" number = "46" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key a \minor \tempo "Allegro" 4. = 68 \mark \default r8 c'8-.\mf c'8-. r8 c'8-. c'8-. | % 1
  r8 b8-. b8-. r8 b8-. b8-. | % 2
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 3
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 4
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 5
  r8 b8-. b8-. r8 b8-. b8-. | % 6
  r8 b8-. b8-. r8 b8-. b8-. | % 7
  r8 c'8-. c'8-. r8 c'8-. c'8-. \breathe | % 8
  \break
  \mark \default a4.\mp a4. | % 9
  b4. b4. | % 10
  b4. b4. | % 11
  c'4. c'4. \breathe | % 12
  a4.\< a4. | % 13
  a4. a4. | % 14
  a4. a4. | % 15
  b2.\! | % 16
  \break
  \mark \default R1*6/8 | % 17
  R1*6/8 | % 18
  R1*6/8 | % 19
  R1*6/8 | % 20
  R1*6/8 | % 21
  R1*6/8 | % 22
  R1*6/8 | % 23
  R1*6/8 | % 24
  \break
  \mark \default b4\mf c'8 b4. | % 25
  c'4. a4. | % 26
  c'4 d'8 c'4. | % 27
  d'4. b4. \breathe | % 28
  f4\> b8 e'4. | % 29
  d'4 c'8 b4. | % 30
  e'4.^\markup { \italic "rit." } b4. | % 31
  a2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 47" number = "47" opus = "Play the off-beats lightly so the groove bounces.  This piece uses syncopation: count them carefully before you play. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 102 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key d \major \mark \default r4 cis'4-.\mp r4 cis'4-. | % 9
  d'4.-- d'8-. r2 | % 10
  r4 b4-. r4 b4-. | % 11
  cis'4.-- cis'8-. r2 | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  d'4.-- d'8-. r2 | % 14
  r4 d'4-. r4 d'4-. | % 15
  d'4.--\! d'8-. r2 | % 16
  \break
  \key b \minor \mark \default r4 b4-.\f r4 b4-. | % 17
  cis'4.-- cis'8-. r2 | % 18
  r4 a4-. r4 a4-. | % 19
  a4.-- a8-. r2 | % 20
  r4 a4-.\< r4 a4-. | % 21
  g4.-- g8-. r2 | % 22
  r4 b4-. r4 b4-. | % 23
  cis'4.--\! cis'8-. r2 | % 24
  \break
  \mark \default e2.\mf fis4 | % 25
  g2. e4 | % 26
  fis2. \breathe g4 | % 27
  ais2. fis4 | % 28
  g2.\> fis4 | % 29
  e'2. \breathe cis'4 | % 30
  fis2.^\markup { \italic "rit." } cis'4 | % 31
  b1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" number = "48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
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
  r4 bes4-. r4 bes4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \mark \default a1--\mf | % 17
  a1-- \breathe | % 18
  bes1-- | % 19
  g1-- \breathe | % 20
  a1--\< | % 21
  d'1-- \breathe | % 22
  d'1-- | % 23
  c'1--\! \breathe | % 24
  \break
  \mark \default c''2\f bes'8 a'8 g'4 | % 25
  f'4. d'8 e'2 \breathe | % 26
  d'2 e'2 | % 27
  e'4. f'8 a'4 a'4 \breathe | % 28
  a'2\> f'2 | % 29
  f'4 g'4 e'2 \breathe | % 30
  e'2.^\markup { \italic "rit." } f'4 | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 49" number = "49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro" 4 = 100 \mark \default r4 bes2--\mp bes4-- | % 1
  r4 a2-- a4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 a2-- a4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 a2-- a4-- | % 6
  r4 g2-- g4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 g4-. r4 g4-. | % 15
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
  \mark \default bes4-.\f g8-. bes4-. bes8-. c'4-. | % 25
  c'4-. d'2. | % 26
  ees'4-. d'8-. c'8-. d'4-. c'4-. \breathe | % 27
  c'4. ees'8-. d'2 | % 28
  bes2\> a4-. bes4-. | % 29
  bes4-. c'4-. bes4. c'8-. \breathe | % 30
  c'8-.^\markup { \italic "rit." } bes4-. a4-. a4-. bes8-. | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" number = "50" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Moderato" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key g \major \mark \default b2.--\mp b4 | % 9
  a8 c'4 d'8 c'2-- \breathe | % 10
  a2.-- a4 | % 11
  g8 b4 c'8 b2-- \breathe | % 12
  b2.--\< b4 | % 13
  c'2.-- \breathe c'4 | % 14
  e'2.-- c'4 | % 15
  d'1--\! \breathe | % 16
  \break
  \key e \minor \mark \default b1--\f | % 17
  d'1-- \breathe | % 18
  d'1-- | % 19
  c'1-- \breathe | % 20
  b1--\< | % 21
  g1-- \breathe | % 22
  a1-- | % 23
  b1--\! \breathe | % 24
  \break
  \mark \default fis'2.--\mf fis'4 | % 25
  g'8 e'4 d'8 e'2-- \breathe | % 26
  g'2.-- g'4 | % 27
  a'8 fis'4 e'8 fis'2-- \breathe | % 28
  c''2.--\> b'4 | % 29
  a'2.-- \breathe fis'4 | % 30
  b'2.--^\markup { \italic "rit." } fis'4 | % 31
  e''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 51" number = "51" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  This piece uses sixteenth notes: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key g \major \tempo "Jig tempo" 4. = 60 \mark \default r8 g8-.\mf g8-. r8 g8-. g8-. | % 1
  r8 g8-. g8-. r8 g8-. g8-. | % 2
  r8 g8-. g8-. r8 g8-. g8-. | % 3
  r8 a8-. a8-. r8 a8-. a8-. | % 4
  r8 a8-. a8-. r8 a8-. a8-. | % 5
  r8 b8-. b8-. r8 b8-. b8-. | % 6
  r8 a8-. a8-. r8 a8-. a8-. | % 7
  r8 b8-. b8-. r8 b8-. b8-. \breathe | % 8
  \break
  \key d \major \mark \default fis'4.\mp fis'4. | % 9
  fis'2. | % 10
  e'4. e'4. | % 11
  e'2. \breathe | % 12
  e'4.\< e'4. | % 13
  fis'4. fis'4. | % 14
  g'4. g'4. | % 15
  fis'2.\! | % 16
  \break
  \key g \major \mark \default R1*6/8 | % 17
  R1*6/8 | % 18
  R1*6/8 | % 19
  R1*6/8 | % 20
  R1*6/8 | % 21
  R1*6/8 | % 22
  R1*6/8 | % 23
  R1*6/8 | % 24
  \break
  \mark \default c'4\mf d'8 e'4. | % 25
  c'2. | % 26
  d'4 e'8 fis'4. | % 27
  d'2. \breathe | % 28
  e'4\> d'8 d'4. | % 29
  c'4 b8 a4. | % 30
  d'4.^\markup { \italic "rit." } a4. | % 31
  g2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" number = "52" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Easy swing" 4 = 124 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 a4-.\mp r4 a4-. | % 9
  a4.-- a8-. r2 | % 10
  r4 g4-. r4 g4-. | % 11
  g4.-- g8-. r2 | % 12
  r4 a4-.\< r4 a4-. | % 13
  a4.-- a8-. r2 | % 14
  r4 a4-. r4 a4-. | % 15
  gis4.--\! gis8-. r2 | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default r4 a4-.\f r4 a4-. | % 17
  gis4.-- gis8-. r2 | % 18
  r4 a4-. r4 a4-. | % 19
  b4.-- b8-. r2 | % 20
  r4 c'4-.\< r4 c'4-. | % 21
  b4.-- b8-. r2 | % 22
  r4 a4-. r4 a4-. | % 23
  gis4.--\! gis8-. r2 | % 24
  \break
  \mark \default c'2\mf d'2 | % 25
  c'1 | % 26
  b2 c'2 | % 27
  b1 | % 28
  f4\> b4 e'2 \breathe | % 29
  d'4 c'4 b2 | % 30
  e'2.^\markup { \italic "rit." } b4 | % 31
  a1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 53" number = "53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Moderato" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 fis'4-.\mp r4 fis'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 a'4-. r4 a'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 fis'4-. r4 fis'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \mark \default fis'1--\mf | % 17
  g'1-- \breathe | % 18
  a'1-- | % 19
  a'1-- | % 20
  g'1--\< \breathe | % 21
  g'1-- | % 22
  fis'1-- | % 23
  fis'1--\! \breathe | % 24
  \break
  \mark \default b'2\f a'4 g'4 | % 25
  g'8 e'16 d'16 e'4 g'2 | % 26
  a'8 fis'4 d'8 d'2 \breathe | % 27
  d'4. e'8 fis'2 | % 28
  g'4\> fis'4 g'8 fis'8 a'4 | % 29
  b'4. a'8 cis''4 b'4 \breathe | % 30
  cis''4^\markup { \italic "rit." } d''4 cis''4. b'8 | % 31
  b'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" number = "54" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key f \major \tempo "Allegretto" 4 = 86 \mark \default r4 f'4-.\mf | % 1
  r4 f'4-. | % 2
  r4 f'4-. | % 3
  r4 g'4-. | % 4
  r4 e'4-. | % 5
  r4 f'4-. | % 6
  r4 g'4-. | % 7
  r4 a'4-. | % 8
  \break
  \key c \major \mark \default R1*2/4 | % 9
  R1*2/4 | % 10
  R1*2/4 | % 11
  R1*2/4 | % 12
  R1*2/4 | % 13
  R1*2/4 | % 14
  R1*2/4 | % 15
  R1*2/4 | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 92 \mark \default a2-- | % 17
  a2-- | % 18
  g2-- | % 19
  a2-- | % 20
  a2--\< | % 21
  bes2-- \breathe | % 22
  bes2-- | % 23
  c'2--\! | % 24
  \break
  \mark \default bes8\f a4 bes8 | % 25
  g8 e8 g4 | % 26
  c'8 bes4 c'8 | % 27
  a8 f8 a4 \breathe | % 28
  d'8\> c'4 c'8 | % 29
  bes8 a4 g8 | % 30
  g2^\markup { \italic "rit." } | % 31
  f2\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 55" number = "55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Allegro" 4 = 82 \mark \default r4 bes'2--\mp bes'4-- | % 1
  r4 bes'2-- bes'4-- | % 2
  r4 a'2-- a'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 f'2-- f'4-- | % 7
  r4 g'2-- g'4-- | % 8
  \break
  \mark \default r4 bes'4-. r4 bes'4-. | % 9
  r4 bes'4-. r4 bes'4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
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
  \mark \default bes4-.\f c'4-. ees'2 | % 25
  ees'2 g'8-. f'8-. ees'4-. | % 26
  f'2. \breathe ees'4-. | % 27
  ees'2 d'4. c'8-. | % 28
  f'4.\> a'8-. g'2 | % 29
  g'2 \breathe a'2 | % 30
  a'4-.^\markup { \italic "rit." } a'8-. f'8-. a'4-. bes'4-. | % 31
  bes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" number = "56" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Moderato" 4 = 60 \mark \default r4 b2--\p b4-- | % 1
  r4 c'2-- c'4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 g2-- g4-- | % 4
  r4 g2-- g4-- | % 5
  r4 a2-- a4-- | % 6
  r4 fis2-- fis4-- | % 7
  r4 g2-- g4-- | % 8
  \break
  \mark \default r4 g'4-.\mp r4 g'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 fis'4-. r4 fis'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default fis'4\mf fis'2. | % 25
  g'2 g'4 g'4 \breathe | % 26
  g'4 g'2. | % 27
  fis'2 fis'4 fis'4 \breathe | % 28
  e'4\> e'2. | % 29
  e'4 e'2. \breathe | % 30
  fis'2.^\markup { \italic "rit." } fis'4 | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 57" number = "57" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \major \tempo "March" 4 = 114 \mark \default r4 g'4-.\mf r4 g'4-. | % 1
  r4 g'4-. r4 g'4-. | % 2
  r4 g'4-. r4 g'4-. | % 3
  r4 a'4-. r4 a'4-. | % 4
  r4 g'4-. r4 g'4-. | % 5
  r4 g'4-. r4 g'4-. | % 6
  r4 g'4-. r4 g'4-. | % 7
  r4 g'4-. r4 g'4-. | % 8
  \break
  \key g \major \mark \default r4 d'4-.\f r4 d'4-. | % 9
  r4 e'4-. r4 e'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 e'4-.\< r4 e'4-. | % 13
  r4 e'4-. r4 e'4-. | % 14
  r4 e'4-. r4 e'4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \key c \major \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default d'2.\ff e'4-. | % 25
  f'4. e'8-. c'2 | % 26
  e'2. f'4-. | % 27
  g'4. f'8-. d'2 \breathe | % 28
  a2.\> g4-. | % 29
  f2. d'4-. | % 30
  g2.^\markup { \italic "rit." } d'4-. | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" number = "58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \major \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default fis'2.--\mp | % 9
  a'2.-- | % 10
  fis'2.-- \breathe | % 11
  a'2.-- | % 12
  g'2.--\< | % 13
  fis'2.-- \breathe | % 14
  g'2.-- | % 15
  e'2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default fis'2.--\mf \breathe | % 17
  a'2.-- | % 18
  fis'2.-- | % 19
  a'2.-- \breathe | % 20
  g'2.--\< | % 21
  fis'2.-- | % 22
  g'2.-- \breathe | % 23
  e'2.--\! | % 24
  \break
  \mark \default fis'2.\f | % 25
  e'2 d'4 \breathe | % 26
  d'4 e'4 fis'4 | % 27
  fis'2. | % 28
  g'4\> a'8 b'8 a'4 \breathe | % 29
  a'4 cis''8 d''4 cis''8 | % 30
  cis''8^\markup { \italic "rit." } d''8 fis''4 e''4 | % 31
  d''2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 59" number = "59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Allegretto" 4 = 80 \mark \default r4 f'2--\mp f'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 e'2-- e'4-- | % 3
  r4 e'2-- e'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 e'2-- e'4-- | % 7
  r4 e'2-- e'4-- | % 8
  \break
  \mark \default r4 f'4-. r4 f'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 e'4-. r4 e'4-. | % 15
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
  \mark \default d'4-.\f c'8-. bes8-. c'4-. d'4-. | % 25
  d'8-. c'8-. d'4-. e'2 | % 26
  e'2. \breathe d'4-. | % 27
  cis'4-. bes8-. cis'4-. cis'4. | % 28
  a4-.\> g4-. g2 | % 29
  g2 \breathe g4. g8-. | % 30
  a8-.^\markup { \italic "rit." } bes4-. cis'8-. d'2 | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" number = "60" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Medium swing" 4 = 106 \mark \default r4 bes4-.\mf r4 bes4-. | % 1
  a4.-- a8-. r2 | % 2
  r4 a4-. r4 a4-. | % 3
  g4.-- g8-. r2 | % 4
  r4 g4-. r4 g4-. | % 5
  a4.-- a8-. r2 | % 6
  r4 a4-. r4 a4-. | % 7
  bes4.-- bes8-. r2 | % 8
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
  \key g \minor \tempo "Più mosso" 4 = 114 \mark \default r4 bes4-.\f r4 bes4-. | % 17
  a4.-- a8-. r2 | % 18
  r4 bes4-. r4 bes4-. | % 19
  a4.-- a8-. r2 | % 20
  r4 g4-.\< r4 g4-. | % 21
  g4.-- g8-. r2 | % 22
  r4 g4-. r4 g4-. | % 23
  fis4.--\! fis8-. r2 | % 24
  \break
  \mark \default bes2\mf a2 | % 25
  bes1 | % 26
  a2 g2 | % 27
  a1 \breathe | % 28
  ees'4\> d'4 d'2 | % 29
  c'4 bes4 a2 | % 30
  d'2.^\markup { \italic "rit." } a4 | % 31
  g1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 61" number = "61" opus = "The dotted rhythms bounce: play the short note short and light.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key bes \major \tempo "Allegro" 4. = 70 \mark \default r8 f'8-.\mf f'8-. r8 f'8-. f'8-. | % 1
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 2
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 3
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. | % 4
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 5
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 6
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 7
  r8 f'8-. f'8-. r8 f'8-. f'8-. \breathe | % 8
  \break
  \mark \default d'4.\mp d'4. | % 9
  c'4. c'4. | % 10
  c'4. c'4. | % 11
  g'4. g'4. | % 12
  g'4.\< g'4. \breathe | % 13
  f'4. f'4. | % 14
  ees'4. ees'4. | % 15
  f'2.\! | % 16
  \break
  \mark \default R1*6/8 | % 17
  R1*6/8 | % 18
  R1*6/8 | % 19
  R1*6/8 | % 20
  R1*6/8 | % 21
  R1*6/8 | % 22
  R1*6/8 | % 23
  R1*6/8 | % 24
  \break
  \mark \default r8 c'8-.\mf c'8-. r8 c'8-. c'8-. | % 25
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 26
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 27
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 28
  r8 d'8-.\> d'8-. r8 d'8-. d'8-. | % 29
  r8 ees'8-. ees'8-. r8 ees'8-. ees'8-. | % 30
  r8 f'8-.^\markup { \italic "rit." } f'8-. r8 f'8-. f'8-. | % 31
  r8 f'8-.\!\mp f'8-. r8 f'8-. f'8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" number = "62" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key d \minor \tempo "Tempo di valse" 4 = 108 \mark \default r4 a4-.\mp a4-. | % 1
  r4 bes4-. bes4-. | % 2
  r4 g4-. g4-. | % 3
  r4 a4-. a4-. | % 4
  r4 a4-. a4-. | % 5
  r4 bes4-. bes4-. | % 6
  r4 a4-. a4-. | % 7
  r4 a4-. a4-. | % 8
  \break
  \mark \default r4 bes4-.\mf bes4-. | % 9
  r4 a4-. a4-. | % 10
  r4 a4-. a4-. | % 11
  r4 a4-. a4-. | % 12
  r4 a4-.\< a4-. | % 13
  r4 bes4-. bes4-. | % 14
  r4 a4-. a4-. | % 15
  r4 a4-.\! a4-. | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default e2 f8 g8 | % 25
  e2. | % 26
  f2 g8 a8 | % 27
  f2. | % 28
  bes2\> a8 a8 \breathe | % 29
  g2 c'8 e'8 | % 30
  a2^\markup { \italic "rit." } e'4 | % 31
  d'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 63" number = "63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Adagio" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default g2.--\mp | % 9
  a2.-- | % 10
  a2.-- \breathe | % 11
  g2.-- | % 12
  g2.--\< | % 13
  a2.-- \breathe | % 14
  a2.-- | % 15
  b2.--\! | % 16
  \break
  \mark \default g2.--\mf \breathe | % 17
  a2.-- | % 18
  a2.-- | % 19
  g2.-- \breathe | % 20
  g2.--\< | % 21
  a2.-- | % 22
  a2.-- \breathe | % 23
  b2.--\! | % 24
  \break
  \mark \default e4.\f a8 g4 | % 25
  a2. \breathe | % 26
  a4 b4 a8 g8 | % 27
  g4. a8 b4 | % 28
  c'4\> a2 \breathe | % 29
  a2 c'4 | % 30
  d'4^\markup { \italic "rit." } d'4. c'8 | % 31
  c'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" number = "64" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Bossa nova" 4 = 104 \mark \default r8 a8-.\mf r8 a8-. r8 a8-. r8 a8-. | % 1
  r8 a8-. r8 a8-. r4 a4-. | % 2
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 3
  r8 a8-. r8 a8-. r4 a4-. | % 4
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 5
  r8 a8-. r8 a8-. r4 a4-. | % 6
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 7
  r8 a8-. r8 a8-. r4 a4-. | % 8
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
  \key d \major \tempo "Più mosso" 4 = 112 \mark \default a8-. b4-. a4-. g4-. e8-. | % 17
  fis2. a4-. | % 18
  cis'8-. d'4-. cis'4-. b4-. g8-. | % 19
  a2. \breathe cis'4-. | % 20
  e'8-.\< fis'4-. e'4-. d'4-. b8-. | % 21
  cis'2. e'4-. | % 22
  b8-. a4-. a4-. a4-. g8-. | % 23
  a1\! | % 24
  \break
  \mark \default r8 b8-.\f r8 b8-. r8 b8-. r8 b8-. | % 25
  r8 b8-. r8 b8-. r4 b4-. | % 26
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 27
  r8 a8-. r8 a8-. r4 a4-. | % 28
  r8 b8-.\> r8 b8-. r8 b8-. r8 b8-. | % 29
  r8 b8-. r8 b8-. r4 b4-. | % 30
  r8 a8-.^\markup { \italic "rit." } r8 a8-. r8 a8-. r8 a8-. | % 31
  r8 a8-.\!\mp r8 a8-. r4 a4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 65" number = "65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \minor \tempo "Allegretto" 4 = 98 \mark \default r4 c'2--\mp c'4-- | % 1
  r4 b2-- b4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 b2-- b4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 b2-- b4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 b2-- b4-- | % 8
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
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
  \mark \default e'8-.\f d'16-. b16-. d'4-. c'2 | % 25
  d'2 e'2 | % 26
  f'2 e'2 | % 27
  e'2. \breathe f'4-. | % 28
  e'4-.\> d'8-. c'4-. d'8-. e'4-. | % 29
  f'2 g'4-. e'4-. | % 30
  e'4.^\markup { \italic "rit." } f'8-. f'4-. a'4-. \breathe | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" number = "66" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Medium swing" 4 = 124 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default b8\mp a4 b8 g2 | % 9
  a8 g4 fis8 a2 | % 10
  a8 g4 a8 fis2 | % 11
  g8 fis4 e8 g2 \breathe | % 12
  b8\< cis'4 b8 d'2 | % 13
  cis'8 d'4 cis'8 e'2 | % 14
  d'8 d'4 e'8 e'2 | % 15
  cis'1\! | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default r4 fis4-.\f r4 fis4-. | % 17
  a4.-- a8-. r2 | % 18
  r4 a4-. r4 a4-. | % 19
  a4.-- a8-. r2 | % 20
  r4 a4-.\< r4 a4-. | % 21
  b4.-- b8-. r2 | % 22
  r4 b4-. r4 b4-. | % 23
  ais4.--\! ais8-. r2 | % 24
  \break
  \mark \default b4\mf cis'2 b4 | % 25
  d'1 | % 26
  a4 b2 a4 | % 27
  cis'1 | % 28
  g8\> g4 fis8 fis2 \breathe | % 29
  e'8 d'4 d'8 cis'2 | % 30
  fis2.^\markup { \italic "rit." } cis'4 | % 31
  b1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 67" number = "67" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key g \major \tempo "Alla marcia" 4 = 100 \mark \default r8 b8-.\mf r8 b8-. | % 1
  r8 b8-. r8 b8-. | % 2
  r8 a8-. r8 a8-. | % 3
  r8 g8-. r8 g8-. | % 4
  r8 g8-. r8 g8-. | % 5
  r8 g8-. r8 g8-. | % 6
  r8 fis8-. r8 fis8-. | % 7
  r8 g8-. r8 g8-. | % 8
  \break
  \key d \major \mark \default r8 fis'8-.\f r8 fis'8-. | % 9
  r8 fis'8-. r8 fis'8-. | % 10
  r8 g'8-. r8 g'8-. | % 11
  r8 g'8-. r8 g'8-. | % 12
  r8 a'8-.\< r8 a'8-. | % 13
  r8 b'8-. r8 b'8-. | % 14
  r8 g'8-. r8 g'8-. | % 15
  r8 fis'8-.\! r8 fis'8-. | % 16
  \break
  \key g \major \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default r8 fis8-.\ff r8 fis8-. | % 25
  r8 a8-. r8 a8-. | % 26
  r8 g8-. r8 g8-. | % 27
  r8 g8-. r8 g8-. | % 28
  r8 g8-.\> r8 g8-. | % 29
  r8 a8-. r8 a8-. | % 30
  r8 a8-.^\markup { \italic "rit." } r8 a8-. | % 31
  r8 b8-.\!\mp r8 b8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" number = "68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \major \tempo "Moderato" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 e'4-.\mp r4 e'4-. | % 9
  r4 fis'4-. r4 fis'4-. | % 10
  r4 fis'4-. r4 fis'4-. | % 11
  r4 gis'4-. r4 gis'4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 a'4-. r4 a'4-. | % 14
  r4 b'4-. r4 b'4-. | % 15
  r4 gis'4-.\! r4 gis'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default e'1--\mf | % 17
  fis'1-- \breathe | % 18
  fis'1-- | % 19
  gis'1-- | % 20
  a'1--\< \breathe | % 21
  a'1-- | % 22
  b'1-- | % 23
  gis'1--\! \breathe | % 24
  \break
  \mark \default e'8\f d'8 d'8 d'8 e'2 | % 25
  fis'4. d'8 d'4 e'4 | % 26
  fis'4 e'4 fis'4. e'8 \breathe | % 27
  e'4 e'4 gis'2 | % 28
  a'4\> fis'4 gis'4 b'8 cis''8 | % 29
  d''2 \breathe cis''4 b'4 | % 30
  b'2^\markup { \italic "rit." } cis''4. a'8 | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 69" number = "69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key fis \minor \tempo "Moderato" 4 = 100 \mark \default r4 cis'2--\mp cis'4-- | % 1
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
  \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default fis4-.\f fis4-. fis4-. a8-. b8-. | % 25
  b16-. cis'16-. d'8-. b4-. a2 | % 26
  gis4-. a4-. fis8-. fis16-. fis16-. gis4-. | % 27
  gis2. \breathe b4-. | % 28
  fis'8-.\> d'4-. cis'8-. e'2 | % 29
  d'4-. cis'4-. b8.-. a16-. cis'4-. | % 30
  cis'8-.^\markup { \italic "rit." } d'8-. fis'4-. gis'2 \breathe | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" number = "70" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Moderato waltz" 4 = 116 \mark \default r4 a4-.\mp a4-. | % 1
  r4 a4-. a4-. | % 2
  r4 bes4-. bes4-. | % 3
  r4 g4-. g4-. | % 4
  r4 a4-. a4-. | % 5
  r4 a4-. a4-. | % 6
  r4 c'4-. c'4-. | % 7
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
  \key f \major \tempo "Più mosso" 4 = 125 \mark \default a2\f bes4 | % 17
  c'8 bes4 a4 c'8 | % 18
  c'2 d'4 | % 19
  e'8 d'4 c'4 e'8 | % 20
  d'2\< e'4 | % 21
  f'8 e'4 d'4 f'8 \breathe | % 22
  d'2 bes4 | % 23
  c'2.\! | % 24
  \break
  \mark \default bes'2\mf bes'4 | % 25
  g'8 g'4 g'4. | % 26
  f'2 f'4 | % 27
  e'8 e'4 e'4. \breathe | % 28
  d'2\> d'4 | % 29
  d'2 d'4 | % 30
  c'2^\markup { \italic "rit." } c'4 | % 31
  c'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 71" number = "71" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \major \tempo "Rhumba" 4 = 102 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default cis'4-.\mp a8-. b8-. a4-. cis'4-. | % 9
  b4-. a8-. gis4-. a4. | % 10
  b4-. gis8-. a8-. gis4-. b4-. | % 11
  a4-. gis8-. fis4-. gis4. \breathe | % 12
  cis'4-.\< e'8-. d'8-. e'4-. cis'4-. | % 13
  d'4-. fis'8-. e'8-. fis'4-. d'4-. | % 14
  cis'4-. cis'8-. cis'8-. d'4-. d'4-. | % 15
  e'1\! | % 16
  \break
  \mark \default r8 a'8-.\mf r8 a'8-. r8 a'8-. r8 a'8-. | % 17
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 18
  r8 gis'8-. r8 gis'8-. r8 gis'8-. r8 gis'8-. | % 19
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 20
  r8 e'8-.\< r8 e'8-. r8 e'8-. r8 e'8-. | % 21
  r8 cis'8-. r8 cis'8-. r4 cis'4-. | % 22
  r8 cis'8-. r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 23
  r8 b8-.\! r8 b8-. r4 b4-. | % 24
  \break
  \mark \default cis'2\f e'4-. d'4-. | % 25
  e'2 cis'2 | % 26
  b2 d'4-. cis'4-. \breathe | % 27
  d'2 b2 | % 28
  fis4-.\> a8-. b8-. cis'4-. e'4-. | % 29
  d'4-. cis'8-. cis'8-. cis'4-. b4-. | % 30
  e'2.^\markup { \italic "rit." } \breathe b4-. | % 31
  a1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" number = "72" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \minor \tempo "Driving rock" 4 = 126 \mark \default r4 fis'4->\mf r4 fis'4-> | % 1
  r4 fis'4-> r4 fis'4-> | % 2
  r4 gis'4-> r4 gis'4-> | % 3
  r4 gis'4-> r4 gis'8-> gis'8-> | % 4
  r4 fis'4-> r4 fis'4-> | % 5
  r4 fis'4-> r4 fis'4-> | % 6
  r4 gis'4-> r4 gis'4-> | % 7
  r4 a'4-> r4 a'8-> a'8-> | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 126 \mark \default r4 fis'4-.\mp fis'4-. | % 9
  r4 e'4-. e'4-. | % 10
  r4 e'4-. e'4-. | % 11
  r4 e'4-. e'4-. | % 12
  r4 e'4-.\< e'4-. | % 13
  r4 fis'4-. fis'4-. | % 14
  r4 fis'4-. fis'4-. | % 15
  r4 eis'4-.\! eis'4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 136 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r4 a4->\ff r4 a4-> | % 25
  r4 a4-> r4 a4-> | % 26
  r4 b4-> r4 b4-> | % 27
  r4 b4-> r4 b8-> b8-> | % 28
  r4 a4->\> r4 a4-> | % 29
  r4 gis4-> r4 gis4-> | % 30
  r4 gis4->^\markup { \italic "rit." } r4 gis4-> | % 31
  r4 a4->\!\mp r4 a8-> a8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 73" number = "73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 62 \mark \default R1*4/4 | % 1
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
  r4 e'4-. r4 e'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \mark \default g'1--\mf | % 17
  g'1-- \breathe | % 18
  e'1-- | % 19
  e'1-- \breathe | % 20
  c'1--\< | % 21
  c'1-- \breathe | % 22
  c'1-- | % 23
  b1--\! \breathe | % 24
  \break
  \mark \default e'8\f e'4 f'8 d'2 | % 25
  d'4 d'4 d'8 d'8 d'4 \breathe | % 26
  e'4 d'8 d'16 d'16 d'2 | % 27
  e'2 g'4. b'8 \breathe | % 28
  c''4\> b'8 c''4 d''8 b'4 | % 29
  c''4 c''4 b'2 \breathe | % 30
  b'2^\markup { \italic "rit." } c''2 | % 31
  c''1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" number = "74" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Tempo di marcia" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key a \major \mark \default r4 e'4-.\f r4 e'4-. | % 9
  r4 e'4-. r4 e'4-. | % 10
  r4 fis'4-. r4 fis'4-. | % 11
  r4 fis'4-. r4 fis'4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 a'4-. r4 a'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 a'4-.\! r4 a'4-. | % 16
  \break
  \key d \major \tempo "Più mosso" 4 = 120 \mark \default r4 fis'4-. r4 fis'4-. | % 17
  r4 fis'4-. r4 fis'4-. | % 18
  r4 fis'4-. r4 fis'4-. | % 19
  r4 fis'4-. r4 fis'4-. | % 20
  r4 g'4-.\< r4 g'4-. | % 21
  r4 e'4-. r4 e'4-. | % 22
  r4 e'4-. r4 e'4-. | % 23
  r4 cis'4-.\! r4 cis'4-. | % 24
  \break
  \mark \default a2.\ff fis4-. | % 25
  a1 | % 26
  g2. e4-. | % 27
  g1 \breathe | % 28
  b4.\> a8-. a2 | % 29
  g4. cis'8-. e'2 | % 30
  a2.^\markup { \italic "rit." } e'4-. | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 75" number = "75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Moderato" 4 = 88 \mark \default r4 a2--\mp a4-- | % 1
  r4 a2-- a4-- | % 2
  r4 b2-- b4-- | % 3
  r4 b2-- b4-- | % 4
  r4 a2-- a4-- | % 5
  r4 a2-- a4-- | % 6
  r4 b2-- b4-- | % 7
  r4 b2-- b4-- | % 8
  \break
  \mark \default r4 a4-. r4 a4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 b4-. r4 b4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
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
  \mark \default c'8.-.\f e'16-. f'4-. d'2 | % 25
  d'8-. f'8-. f'4-. g'2 | % 26
  g'2 g'4-. f'4-. \breathe | % 27
  e'2 c'8-. e'8-. d'4-. | % 28
  e'8.-.\> f'16-. g'4-. f'2 | % 29
  f'2 g'4-. b'4-. \breathe | % 30
  b'16-.^\markup { \italic "rit." } b'16-. a'8-. b'4-. a'2 | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" number = "76" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key b \minor \tempo "Moderato waltz" 4 = 116 \mark \default r4 d'4-.\mp d'4-. | % 1
  r4 cis'4-. cis'4-. | % 2
  r4 b4-. b4-. | % 3
  r4 d'4-. d'4-. | % 4
  r4 d'4-. d'4-. | % 5
  r4 fis'4-. fis'4-. | % 6
  r4 fis'4-. fis'4-. | % 7
  r4 fis'4-. fis'4-. | % 8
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
  \tempo "Più mosso" 4 = 125 \mark \default r4 d'4-.\f d'4-. | % 17
  r4 e'4-. e'4-. | % 18
  r4 fis'4-. fis'4-. | % 19
  r4 g'4-. g'4-. | % 20
  r4 fis'4-.\< fis'4-. | % 21
  r4 d'4-. d'4-. | % 22
  r4 e'4-. e'4-. | % 23
  r4 cis'4-.\! cis'4-. | % 24
  \break
  \mark \default e4\mf fis4 g8 a8 | % 25
  b2 b4 | % 26
  fis4 g4 a8 b8 | % 27
  cis'2 cis'4 | % 28
  g4\> g4 fis8 fis8 \breathe | % 29
  e'4 d'4 d'8 cis'8 | % 30
  fis2^\markup { \italic "rit." } cis'4 | % 31
  b2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 77" number = "77" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \major \tempo "Moderato" 2 = 52 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \key c \major \mark \default e'8->\mp d'4 e'8 c'2 | % 9
  a2-> c'2 | % 10
  d'8-> c'4 d'8 b2 | % 11
  g2-> \breathe b2 | % 12
  e'8->\< f'4 e'8 g'2 | % 13
  f'8-> g'4 f'8 a'2 | % 14
  e'8-> e'4 f'8 f'2 \breathe | % 15
  g'1->\! | % 16
  \break
  \key f \major \mark \default f'1--\f | % 17
  g'1-- | % 18
  e'1-- \breathe | % 19
  e'1-- | % 20
  g'1--\< | % 21
  g'1-- | % 22
  g'1-- \breathe | % 23
  e'1--\! | % 24
  \break
  \mark \default a4->\ff bes2 a4 | % 25
  c'1-> | % 26
  g4-> a2 \breathe g4 | % 27
  bes1-> | % 28
  d'8->\> d'4 c'8 c'2 | % 29
  bes8-> a4 a8 g2 | % 30
  c'2.->^\markup { \italic "rit." } \breathe g4 | % 31
  f1->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" number = "78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default f'2.--\mp | % 9
  g'2.-- | % 10
  g'2.-- \breathe | % 11
  f'2.-- | % 12
  f'2.--\< | % 13
  g'2.-- \breathe | % 14
  g'2.-- | % 15
  a'2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default f'2.--\mf \breathe | % 17
  g'2.-- | % 18
  g'2.-- | % 19
  f'2.-- \breathe | % 20
  f'2.--\< | % 21
  g'2.-- | % 22
  g'2.-- \breathe | % 23
  a'2.--\! | % 24
  \break
  \mark \default bes'2.\f | % 25
  bes'4 g'4 ees'8 d'8 \breathe | % 26
  d'2 d'4 | % 27
  f'2 f'4 | % 28
  f'4\> g'4. a'8 \breathe | % 29
  bes'8. a'16 f'4 g'4 | % 30
  a'4^\markup { \italic "rit." } c''8 d''8 bes'4 | % 31
  bes'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 79" number = "79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Allegro" 4 = 90 \mark \default r4 f'2--\mp f'4-- | % 1
  r4 f'2-- f'4-- | % 2
  r4 g'2-- g'4-- | % 3
  r4 e'2-- e'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 bes'2-- bes'4-- | % 6
  r4 bes'2-- bes'4-- | % 7
  r4 a'2-- a'4-- | % 8
  \break
  \mark \default r4 f'4-. r4 f'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 g'4-. r4 g'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 bes'4-. r4 bes'4-. | % 14
  r4 bes'4-. r4 bes'4-. | % 15
  r4 a'4-.\! r4 a'4-. | % 16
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
  \mark \default a8.-.\f bes16-. d'4-. d'2 | % 25
  d'2 c'4. d'8-. | % 26
  d'2 e'2 \breathe | % 27
  e'2 d'4. cis'8-. | % 28
  d'4-.\> bes4-. d'4-. bes4-. | % 29
  bes4-. d'4-. c'8.-. c'16-. e'4-. \breathe | % 30
  e'8-.^\markup { \italic "rit." } f'4-. e'4-. cis'4-. d'8-. | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" number = "80" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Straight eighths" 4 = 126 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key g \major \mark \default r4 a4->\mp r4 a4-> | % 9
  r4 b4-> r4 b4-> | % 10
  r4 a4-> r4 a4-> | % 11
  r4 a4-> r4 a8-> a8-> | % 12
  r4 b4->\< r4 b4-> | % 13
  r4 b4-> r4 b4-> | % 14
  r4 c'4-> r4 c'4-> | % 15
  r4 b4->\! r4 b8-> b8-> | % 16
  \break
  \key e \minor \tempo "Più mosso" 4 = 136 \mark \default r4 g4->\f r4 g4-> | % 17
  r4 fis4-> r4 fis4-> | % 18
  r4 b4-> r4 b4-> | % 19
  r4 a4-> r4 a8-> a8-> | % 20
  r4 a4->\< r4 a4-> | % 21
  r4 a4-> r4 a4-> | % 22
  r4 a4-> r4 a4-> | % 23
  r4 fis4->\! r4 fis8-> fis8-> | % 24
  \break
  \mark \default a8->\ff b4 c'4 d'4 b8 | % 25
  c'2.-> a4 | % 26
  b8-> c'4 d'4 e'4 c'8 | % 27
  dis'2.-> b4 \breathe | % 28
  c'8->\> c'4 b4 b4 b8 | % 29
  a8-> g4 g4 g4 fis8 | % 30
  b2.->^\markup { \italic "rit." } fis4 | % 31
  e'1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 81" number = "81" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \minor \tempo "March" 4 = 108 \mark \default r4 f'4-.\mf r4 f'4-. | % 1
  r4 f'4-. r4 f'4-. | % 2
  r4 g'4-. r4 g'4-. | % 3
  r4 g'4-. r4 g'4-. | % 4
  r4 a'4-. r4 a'4-. | % 5
  r4 a'4-. r4 a'4-. | % 6
  r4 a'4-. r4 a'4-. | % 7
  r4 a'4-. r4 a'4-. | % 8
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
  \key d \minor \mark \default r4 a4-.\f r4 a4-. | % 17
  r4 a4-. r4 a4-. | % 18
  r4 a4-. r4 a4-. | % 19
  r4 a4-. r4 a4-. | % 20
  r4 bes4-.\< r4 bes4-. | % 21
  r4 bes4-. r4 bes4-. | % 22
  r4 g4-. r4 g4-. | % 23
  r4 e4-.\! r4 e4-. | % 24
  \break
  \mark \default f2.\ff a4-. | % 25
  c'1 | % 26
  e2. g4-. | % 27
  bes1 \breathe | % 28
  bes4.\> a8-. a2 | % 29
  g4. c'8-. e'2 | % 30
  a2.^\markup { \italic "rit." } e'4-. | % 31
  d'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" number = "82" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Allegro moderato" 4 = 100 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default b4-.\mp c'4-. b4-. | % 9
  g2. | % 10
  a4-. b4-. a4-. | % 11
  fis2. | % 12
  b4-.\< a4-. b4-. \breathe | % 13
  c'4-. b4-. c'4-. | % 14
  c'4-. b4-. b4-. | % 15
  b2.\! | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default g'4--\mf g'2-- g'4-- \breathe | % 17
  fis'4-- fis'2-- fis'4-- | % 18
  g'4-- g'2-- g'4-- | % 19
  fis'4-- fis'2-- fis'4-- | % 20
  g'4--\< g'2-- \breathe g'4-- | % 21
  g'4-- g'2-- g'4-- | % 22
  a'4-- a'2-- a'4-- | % 23
  fis'4--\! fis'2-- fis'4-- | % 24
  \break
  \mark \default b2\f \breathe a2 | % 25
  b2. b4-. | % 26
  a2 g2 | % 27
  a2. a4-. \breathe | % 28
  c'4-.\> c'4-. b4. b8-. | % 29
  a4-. g4-. g4. fis8-. | % 30
  b2.^\markup { \italic "rit." } fis4-. | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 83" number = "83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \major \tempo "Moderato" 4 = 60 \mark \default R1*3/4 | % 1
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
  b2.-- \breathe | % 11
  a2.-- | % 12
  b2.--\< | % 13
  c'2.-- \breathe | % 14
  c'2.-- | % 15
  a2.--\! | % 16
  \break
  \mark \default b2.--\mf \breathe | % 17
  c'2.-- | % 18
  b2.-- | % 19
  a2.-- \breathe | % 20
  b2.--\< | % 21
  c'2.-- | % 22
  c'2.-- \breathe | % 23
  a2.--\! | % 24
  \break
  \mark \default g'8.\f b'16 a'4 g'4 | % 25
  g'4 a'4 b'8 a'8 \breathe | % 26
  g'4 e'4 d'4 | % 27
  d'8 fis'4 a'4 b'8 | % 28
  b'4\> d''2 \breathe | % 29
  e''8 fis''4 fis''4 d''8 | % 30
  d''4^\markup { \italic "rit." } c''8 b'4 g'8 | % 31
  g'2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" number = "84" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \major \tempo "Maestoso" 2 = 52 \mark \default b2.\f b4 | % 1
  b4 b4 b2 | % 2
  b2. b4 | % 3
  b4 b4 b2 \breathe | % 4
  b2. b4 | % 5
  b4 b4 b2 | % 6
  b2. b4 | % 7
  gis1 \breathe | % 8
  \break
  \key b \major \mark \default dis'4--\mp dis'2-- dis'4-- | % 9
  dis'4-- dis'2-- dis'4-- | % 10
  e'4-- e'2-- e'4-- | % 11
  fis'4-- fis'2-- \breathe fis'4-- | % 12
  fis'4--\< fis'2-- fis'4-- | % 13
  gis'4-- gis'2-- gis'4-- | % 14
  e'4-- e'2-- e'4-- | % 15
  dis'4--\! dis'2-- \breathe dis'4-- | % 16
  \break
  \key e \major \tempo "Più mosso" 2 = 56 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default fis2.->\ff gis4 | % 25
  a8-> a16 gis16 a4 fis2 | % 26
  gis2.-> a4 | % 27
  b8-> b16 a16 b4 gis2 \breathe | % 28
  cis'2.->\> b4 | % 29
  a2.-> fis4 | % 30
  b2.->^\markup { \italic "rit." } fis4 | % 31
  e'1->\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 85" number = "85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key fis \minor \tempo "Allegro" 4 = 92 \mark \default r4 fis2--\mp fis4-- | % 1
  r4 gis2-- gis4-- | % 2
  r4 fis2-- fis4-- | % 3
  r4 gis2-- gis4-- | % 4
  r4 a2-- a4-- | % 5
  r4 gis2-- gis4-- | % 6
  r4 a2-- a4-- | % 7
  r4 cis'2-- cis'4-- | % 8
  \break
  \mark \default r4 fis4-. r4 fis4-. | % 9
  r4 gis4-. r4 gis4-. | % 10
  r4 fis4-. r4 fis4-. | % 11
  r4 gis4-. r4 gis4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 gis4-. r4 gis4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 cis'4-.\! r4 cis'4-. | % 16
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
  \mark \default a8-.\f b16-. gis16-. a4-. gis2 | % 25
  gis4-. b4-. cis'4. a8-. | % 26
  a8-. gis4-. b8-. cis'2 \breathe | % 27
  cis'8-. d'8-. cis'4-. b2 | % 28
  a8-.\> b16-. a16-. a4-. b2 | % 29
  b8.-. cis'16-. cis'4-. e'2 \breathe | % 30
  eis'4-.^\markup { \italic "rit." } d'4-. eis'8-. eis'8-. fis'4-. | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" number = "86" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Rhumba" 4 = 114 \mark \default r8 g'8-.\mf r8 g'8-. r8 g'8-. r8 g'8-. | % 1
  r8 g'8-. r8 g'8-. r4 g'4-. | % 2
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 3
  r8 g'8-. r8 g'8-. r4 g'4-. | % 4
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 5
  r8 g'8-. r8 g'8-. r4 g'4-. | % 6
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 7
  r8 g'8-. r8 g'8-. r4 g'4-. | % 8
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
  \tempo "Più mosso" 4 = 123 \mark \default g2. f4-. | % 17
  e8.-. g16-. b4-. g2 | % 18
  b2. a4-. | % 19
  g8.-. b16-. d'4-. b2 \breathe | % 20
  c'2.\< b4-. | % 21
  a8.-. c'16-. e'4-. c'2 | % 22
  a2. f4-. | % 23
  g1\! | % 24
  \break
  \mark \default r8 f'8-.\f r8 f'8-. r8 f'8-. r8 f'8-. | % 25
  r8 f'8-. r8 f'8-. r4 f'4-. | % 26
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 27
  r8 g'8-. r8 g'8-. r4 g'4-. | % 28
  r8 a'8-.\> r8 a'8-. r8 a'8-. r8 a'8-. | % 29
  r8 a'8-. r8 a'8-. r4 a'4-. | % 30
  r8 g'8-.^\markup { \italic "rit." } r8 g'8-. r8 g'8-. r8 g'8-. | % 31
  r8 g'8-.\!\mp r8 g'8-. r4 g'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 87" number = "87" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Driving rock" 4 = 112 \mark \default r4 fis'4->\mf r4 fis'4-> | % 1
  r4 g'4-> r4 g'4-> | % 2
  r4 g'4-> r4 g'4-> | % 3
  r4 a'4-> r4 a'8-> a'8-> | % 4
  r4 fis'4-> r4 fis'4-> | % 5
  r4 e'4-> r4 e'4-> | % 6
  r4 e'4-> r4 e'4-> | % 7
  r4 fis'4-> r4 fis'8-> fis'8-> | % 8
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
  \key d \major \mark \default r4 fis'4->\f r4 fis'4-> | % 17
  r4 d'4-> r4 d'4-> | % 18
  r4 fis'4-> r4 fis'4-> | % 19
  r4 fis'4-> r4 fis'8-> fis'8-> | % 20
  r4 g'4->\< r4 g'4-> | % 21
  r4 e'4-> r4 e'4-> | % 22
  r4 e'4-> r4 e'4-> | % 23
  r4 cis'4->\! r4 cis'8-> cis'8-> | % 24
  \break
  \mark \default a'4->\ff fis'4 e'2 | % 25
  fis'1-> | % 26
  g'4-> e'4 d'2 | % 27
  e'1-> \breathe | % 28
  b'8->\> b'8 a'4 a'2 | % 29
  g'8-> b'8 cis''4 e''2 | % 30
  a'2.->^\markup { \italic "rit." } e''4 | % 31
  d''1->\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" number = "88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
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
  r4 b'4-. r4 b'4-. | % 15
  r4 b'4-.\! r4 b'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default e'1--\mf | % 17
  f'1-- \breathe | % 18
  g'1-- | % 19
  g'1-- | % 20
  a'1--\< \breathe | % 21
  a'1-- | % 22
  b'1-- | % 23
  b'1--\! \breathe | % 24
  \break
  \mark \default e'8\f d'8 b4 g2 | % 25
  a4 b8 d'4 c'8 d'4 | % 26
  d'4 e'8 f'16 a'16 f'2 \breathe | % 27
  e'4. c'8 d'2 | % 28
  c'4\> b4 c'4. c'8 | % 29
  d'4 d'4 b4 a8 b8 \breathe | % 30
  b2^\markup { \italic "rit." } a2 | % 31
  a1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 89" number = "89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key cis \minor \tempo "Allegretto" 4 = 86 \mark \default r4 cis'2--\mp cis'4-- | % 1
  r4 cis'2-- cis'4-- | % 2
  r4 cis'2-- cis'4-- | % 3
  r4 bis2-- bis4-- | % 4
  r4 cis'2-- cis'4-- | % 5
  r4 cis'2-- cis'4-- | % 6
  r4 cis'2-- cis'4-- | % 7
  r4 bis2-- bis4-- | % 8
  \break
  \mark \default r4 cis'4-. r4 cis'4-. | % 9
  r4 cis'4-. r4 cis'4-. | % 10
  r4 cis'4-. r4 cis'4-. | % 11
  r4 bis4-. r4 bis4-. | % 12
  r4 cis'4-.\< r4 cis'4-. | % 13
  r4 cis'4-. r4 cis'4-. | % 14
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
  \mark \default cis'2\f e'2 | % 25
  e'4-. cis'8-. b4-. cis'4. | % 26
  cis'8-. cis'16-. b16-. cis'4-. e'2 \breathe | % 27
  dis'4-. cis'4-. dis'8-. fis'8-. e'4-. | % 28
  gis'8.-.\> fis'16-. e'4-. fis'2 | % 29
  fis'8-. a'16-. gis'16-. a'4-. fis'2 \breathe | % 30
  gis'4-.^\markup { \italic "rit." } e'8-. e'16-. dis'16-. bis2 | % 31
  cis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" number = "90" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Allegretto" 4 = 106 \mark \default a4--\mf a2-- a4-- | % 1
  bes4-- bes2-- bes4-- | % 2
  bes4-- bes2-- bes4-- | % 3
  c'4-- c'2-- \breathe c'4-- | % 4
  a4-- a2-- a4-- | % 5
  g4-- g2-- g4-- | % 6
  g4-- g2-- g4-- | % 7
  a4-- a2-- \breathe a4-- | % 8
  \break
  \key c \major \mark \default r4 d'4-.\mp r4 d'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 e'4-.\< r4 e'4-. | % 13
  r4 f'4-. r4 f'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \key f \major \tempo "Più mosso" 4 = 114 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default c'4-.\f a4-. g2 | % 25
  a1 | % 26
  bes4-. g4-. f2 | % 27
  g1 \breathe | % 28
  d'8-.\> d'8-. c'4-. c'2 | % 29
  bes8-. a8-. a4-. g2 | % 30
  c'2.^\markup { \italic "rit." } g4-. | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 91" number = "91" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key fis \minor \tempo "Alla marcia" 4 = 106 \mark \default r8 fis'8-.\mf r8 fis'8-. | % 1
  r8 fis'8-. r8 fis'8-. | % 2
  r8 fis'8-. r8 fis'8-. | % 3
  r8 fis'8-. r8 fis'8-. | % 4
  r8 eis'8-. r8 eis'8-. | % 5
  r8 cis'8-. r8 cis'8-. | % 6
  r8 cis'8-. r8 cis'8-. | % 7
  r8 cis'8-. r8 cis'8-. | % 8
  \break
  \key a \major \mark \default R1*2/4 | % 9
  R1*2/4 | % 10
  R1*2/4 | % 11
  R1*2/4 | % 12
  R1*2/4 | % 13
  R1*2/4 | % 14
  R1*2/4 | % 15
  R1*2/4 | % 16
  \break
  \key fis \minor \mark \default cis'4.\f b8-. | % 17
  cis'8-. d'8-. cis'4-. | % 18
  e'4. d'8-. | % 19
  e'8-. fis'8-. e'4-. | % 20
  fis'4.\< e'8-. | % 21
  fis'8-. gis'8-. fis'4-. | % 22
  d'4. b8-. \breathe | % 23
  cis'2\! | % 24
  \break
  \mark \default r8 fis'8-.\ff r8 fis'8-. | % 25
  r8 fis'8-. r8 fis'8-. | % 26
  r8 gis'8-. r8 gis'8-. | % 27
  r8 a'8-. r8 a'8-. | % 28
  r8 fis'8-.\> r8 fis'8-. | % 29
  r8 fis'8-. r8 fis'8-. | % 30
  r8 gis'8-.^\markup { \italic "rit." } r8 gis'8-. | % 31
  r8 a'8-.\!\mp r8 a'8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" number = "92" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Vivace" 4 = 110 \mark \default d'4--\mf d'2-- d'4-- | % 1
  cis'4-- cis'2-- cis'4-- | % 2
  g'4-- g'2-- g'4-- | % 3
  g'4-- g'2-- \breathe g'4-- | % 4
  fis'4-- fis'2-- fis'4-- | % 5
  fis'4-- fis'2-- fis'4-- | % 6
  fis'4-- fis'2-- fis'4-- | % 7
  fis'4-- fis'2-- \breathe fis'4-- | % 8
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
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default d'4-- d'2-- d'4-- | % 17
  d'4-- d'2-- d'4-- | % 18
  cis'4-- cis'2-- cis'4-- | % 19
  cis'4-- cis'2-- \breathe cis'4-- | % 20
  d'4--\< d'2-- d'4-- | % 21
  d'4-- d'2-- d'4-- | % 22
  e'4-- e'2-- e'4-- | % 23
  cis'4--\! cis'2-- \breathe cis'4-- | % 24
  \break
  \mark \default e'2.\f fis'4-. | % 25
  g'4. fis'8-. e'2 | % 26
  fis'2. g'4-. | % 27
  ais'4. g'8-. fis'2 \breathe | % 28
  g'2.\> fis'4-. | % 29
  e''2. cis''4-. | % 30
  fis'2.^\markup { \italic "rit." } cis''4-. | % 31
  b'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 93" number = "93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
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
  r4 g'4-. r4 g'4-. | % 11
  r4 fis'4-. r4 fis'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 a'4-.\! r4 a'4-. | % 16
  \break
  \mark \default g'1--\mf | % 17
  g'1-- \breathe | % 18
  g'1-- | % 19
  fis'1-- \breathe | % 20
  g'1--\< | % 21
  g'1-- \breathe | % 22
  a'1-- | % 23
  a'1--\! \breathe | % 24
  \break
  \mark \default d'4\f d'8. e'16 fis'2 | % 25
  e'4. e'8 e'4 d'4 \breathe | % 26
  e'4 d'8 e'16 fis'16 g'2 | % 27
  a'4. g'8 b'2 \breathe | % 28
  b'2\> a'2 | % 29
  g'4 e'4 fis'8 g'8 a'4 \breathe | % 30
  a'2^\markup { \italic "rit." } fis'4 g'4 | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" number = "94" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \major \tempo "Allegro maestoso" 2 = 50 \mark \default gis'2.\f gis'4 | % 1
  gis'2 gis'2 | % 2
  gis'2. gis'4 | % 3
  a'2 \breathe a'2 | % 4
  gis'2. gis'4 | % 5
  fis'2 fis'2 | % 6
  fis'2. \breathe fis'4 | % 7
  gis'1 | % 8
  \break
  \key b \major \mark \default fis4--\mp fis2-- fis4-- | % 9
  fis4-- fis2-- fis4-- \breathe | % 10
  gis4-- gis2-- gis4-- | % 11
  gis4-- gis2-- gis4-- | % 12
  ais4--\< ais2-- ais4-- | % 13
  b4-- b2-- \breathe b4-- | % 14
  b4-- b2-- b4-- | % 15
  b4--\! b2-- b4-- | % 16
  \break
  \key e \major \tempo "Più mosso" 2 = 54 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default r4 cis'4-.\ff r4 cis'4-. | % 25
  r4 cis'4-. r4 cis'4-. | % 26
  r4 e'4-. r4 e'4-. | % 27
  r4 b4-. r4 b4-. | % 28
  r4 cis'4-.\> r4 cis'4-. | % 29
  r4 cis'4-. r4 cis'4-. | % 30
  r4 dis'4-.^\markup { \italic "rit." } r4 dis'4-. | % 31
  r4 e'4-.\!\mp r4 e'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 95" number = "95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \minor \tempo "Allegretto" 4 = 84 \mark \default r4 fis'2--\mp fis'4-- | % 1
  r4 fis'2-- fis'4-- | % 2
  r4 fis'2-- fis'4-- | % 3
  r4 gis'2-- gis'4-- | % 4
  r4 a'2-- a'4-- | % 5
  r4 a'2-- a'4-- | % 6
  r4 b'2-- b'4-- | % 7
  r4 gis'2-- gis'4-- | % 8
  \break
  \mark \default r4 fis'4-. r4 fis'4-. | % 9
  r4 fis'4-. r4 fis'4-. | % 10
  r4 fis'4-. r4 fis'4-. | % 11
  r4 gis'4-. r4 gis'4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 a'4-. r4 a'4-. | % 14
  r4 b'4-. r4 b'4-. | % 15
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
  \mark \default a8.-.\f cis'16-. b4-. a2 | % 25
  a8-. b8-. a4-. b2 | % 26
  b2 d'4-. b4-. \breathe | % 27
  cis'2 d'4. b8-. | % 28
  fis'2\> gis'8-. fis'8-. gis'4-. | % 29
  fis'8-. d'4-. e'8-. gis'2 \breathe | % 30
  gis'8-.^\markup { \italic "rit." } a'4-. gis'8-. fis'2 | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" number = "96" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \minor \tempo "Andante" 4 = 70 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default r4 g'4-.\mp r4 g'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 a'4-. r4 a'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 fis'4-. r4 fis'4-. | % 14
  r4 fis'4-. r4 fis'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default d'1--\f | % 17
  d'1-- | % 18
  d'1-- \breathe | % 19
  d'1-- | % 20
  g'1--\< | % 21
  g'1-- \breathe | % 22
  e'1-- | % 23
  cis'1--\! | % 24
  \break
  \mark \default ais2.--\mf \breathe g4 | % 25
  ais8 cis'16 b16 cis'4 cis'2-- | % 26
  b2.-- a4 | % 27
  b8 d'16 cis'16 d'4 d'2-- \breathe | % 28
  g2.--\> fis4 | % 29
  e'2.-- cis'4 | % 30
  fis2.--^\markup { \italic "rit." } \breathe cis'4 | % 31
  b1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 97" number = "97" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Bossa nova" 4 = 108 \mark \default r8 g'8-.\mf r8 g'8-. r8 g'8-. r8 g'8-. | % 1
  r8 g'8-. r8 g'8-. r4 g'4-. | % 2
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 3
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 4
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 5
  r8 g'8-. r8 g'8-. r4 g'4-. | % 6
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 7
  r8 b'8-. r8 b'8-. r4 b'4-. | % 8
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
  \key g \major \mark \default b2 g4-. a4-. | % 17
  b2. b4-. | % 18
  d'2 b4-. c'4-. | % 19
  d'2. \breathe d'4-. | % 20
  fis'2\< d'4-. e'4-. | % 21
  fis'2. fis'4-. | % 22
  e'2 d'4-. c'4-. | % 23
  d'1\! | % 24
  \break
  \mark \default r8 b8-.\f r8 b8-. r8 b8-. r8 b8-. | % 25
  r8 c'8-. r8 c'8-. r4 c'4-. | % 26
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 27
  r8 a8-. r8 a8-. r4 a4-. | % 28
  r8 g8-.\> r8 g8-. r8 g8-. r8 g8-. | % 29
  r8 a8-. r8 a8-. r4 a4-. | % 30
  r8 a8-.^\markup { \italic "rit." } r8 a8-. r8 a8-. r8 a8-. | % 31
  r8 b8-.\!\mp r8 b8-. r4 b4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" number = "98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key e \major \tempo "Moderato" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default b2.--\mp | % 9
  b2.-- | % 10
  gis2.-- \breathe | % 11
  gis2.-- | % 12
  a2.--\< | % 13
  gis2.-- \breathe | % 14
  a2.-- | % 15
  fis2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default b2.--\mf \breathe | % 17
  b2.-- | % 18
  gis2.-- | % 19
  gis2.-- \breathe | % 20
  a2.--\< | % 21
  gis2.-- | % 22
  a2.-- \breathe | % 23
  fis2.--\! | % 24
  \break
  \mark \default b4\f cis'4 e'4 | % 25
  dis'8 e'4 gis'4 fis'8 \breathe | % 26
  gis'4 a'8 a'4 gis'8 | % 27
  gis'8. fis'16 gis'4 a'4 | % 28
  a'2\> \breathe fis'4 | % 29
  gis'4 a'8. a'16 fis'4 | % 30
  fis'4^\markup { \italic "rit." } gis'8. e'16 fis'4 | % 31
  e'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Clarinet in \concat { B \override #' (font-name . "FreeSerif Bold") "♭" } 3 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read" }
\score { \header { piece = "No. 99" number = "99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key fis \minor \tempo "Moderato" 4 = 88 \mark \default r4 a'2--\mp a'4-- | % 1
  r4 fis'2-- fis'4-- | % 2
  r4 fis'2-- fis'4-- | % 3
  r4 eis'2-- eis'4-- | % 4
  r4 fis'2-- fis'4-- | % 5
  r4 fis'2-- fis'4-- | % 6
  r4 fis'2-- fis'4-- | % 7
  r4 eis'2-- eis'4-- | % 8
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 9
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
  \mark \default fis4-.\f a8-. cis'4-. a4. | % 25
  a4-. b4-. d'8.-. cis'16-. b4-. | % 26
  b2 a4-. gis4-. \breathe | % 27
  gis8-. gis4-. fis8-. fis2 | % 28
  cis'2.\> e'4-. | % 29
  d'4. fis'8-. e'2 \breathe | % 30
  eis'4-.^\markup { \italic "rit." } d'4-. fis'8-. a'8-. fis'4-. | % 31
  fis'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" number = "100" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key b \minor \tempo "Alla marcia" 4 = 116 \mark \default r8 d'8-.\mf r8 d'8-. | % 1
  r8 d'8-. r8 d'8-. | % 2
  r8 e'8-. r8 e'8-. | % 3
  r8 e'8-. r8 e'8-. | % 4
  r8 fis'8-. r8 fis'8-. | % 5
  r8 fis'8-. r8 fis'8-. | % 6
  r8 fis'8-. r8 fis'8-. | % 7
  r8 fis'8-. r8 fis'8-. | % 8
  \break
  \key d \major \mark \default r8 e'8-.\f r8 e'8-. | % 9
  r8 fis'8-. r8 fis'8-. | % 10
  r8 g'8-. r8 g'8-. | % 11
  r8 g'8-. r8 g'8-. | % 12
  r8 fis'8-.\< r8 fis'8-. | % 13
  r8 g'8-. r8 g'8-. | % 14
  r8 g'8-. r8 g'8-. | % 15
  r8 fis'8-.\! r8 fis'8-. | % 16
  \break
  \key b \minor \tempo "Più mosso" 4 = 125 \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default r8 a8-.\ff r8 a8-. | % 25
  r8 a8-. r8 a8-. | % 26
  r8 a8-. r8 a8-. | % 27
  r8 b8-. r8 b8-. | % 28
  r8 b8-.\> r8 b8-. | % 29
  r8 a8-. r8 a8-. | % 30
  r8 ais8-.^\markup { \italic "rit." } r8 ais8-. | % 31
  r8 b8-.\!\mp r8 b8-. | % 32
 \bar "|." } }
 } }

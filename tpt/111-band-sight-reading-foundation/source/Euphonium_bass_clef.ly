\version "2.24.3"
#(set-global-staff-size 14.5)

\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.55\in right-margin = 0.55\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 0 ragged-right = ##f ragged-bottom = ##t ragged-last-bottom = ##t page-breaking = #ly:minimal-breaking
  system-system-spacing = #'((basic-distance . 16) (minimum-distance . 11) (padding . 3) (stretchability . 3))
  score-system-spacing = #'((basic-distance . 12) (minimum-distance . 9) (padding . 2) (stretchability . 0))
  markup-system-spacing = #'((basic-distance . 6) (minimum-distance . 4) (padding . 1) (stretchability . 0))
  score-markup-spacing = #'((basic-distance . 9) (minimum-distance . 6) (padding . 1) (stretchability . 0))
  scoreTitleMarkup = \markup { \column { \vspace #1.5
       \fill-line { \fontsize #6 \fromproperty #'header:piece }
       \vspace #0.2
       \override #'(line-width . 118) \fontsize #-1 \italic \wordwrap-field #'header:opus \vspace #0.6 } }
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

\bookpart {  \header { title = "No. 1" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default a2--\mp f2-- | % 9
  ees1-- \breathe | % 10
  g2-- bes4 bes4 | % 11
  bes4 bes4 bes2-- \breathe | % 12
  bes1--\< | % 13
  bes2-- g4 g4 \breathe | % 14
  ees4 ees4 g2-- | % 15
  a2--\! a4 a4 \breathe | % 16
  \break
  \mark \default f2--\f f2-- | % 17
  g1-- \breathe | % 18
  f2-- a4 a4 | % 19
  bes4 bes4 g2-- \breathe | % 20
  g1--\< | % 21
  f2-- a4 a4 \breathe | % 22
  ees4 ees4 g2-- | % 23
  a2--\! a4 a4 \breathe | % 24
  \break
  \mark \default f2\mf f2 | % 25
  g1 \breathe | % 26
  g2 g2 | % 27
  a1 \breathe | % 28
  g4\> g4 g2 | % 29
  g4 g4 g2 \breathe | % 30
  f2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 bes,4-.\mp r4 bes,4-. | % 9
  r4 bes,4-. r4 bes,4-. | % 10
  r4 c4-. r4 c4-. | % 11
  r4 bes,4-. r4 bes,4-. | % 12
  r4 c4-.\< r4 c4-. | % 13
  r4 bes,4-. r4 bes,4-. | % 14
  r4 aes,4-. r4 aes,4-. | % 15
  r4 f,4-.\! r4 f,4-. | % 16
  \break
  \mark \default ees4\mf d4 ees4 ees4 | % 17
  d4 ees4 c4 c4 \breathe | % 18
  c2 c4 d4 | % 19
  d4 ees4 d2 \breathe | % 20
  ees4\< f4 g2 | % 21
  g2 \breathe ees2 | % 22
  ees2 f2 \breathe | % 23
  f4\! g4 f2 | % 24
  \break
  \mark \default ees1\f \breathe | % 25
  d2 c2 | % 26
  c1 \breathe | % 27
  d1 | % 28
  ees1\> \breathe | % 29
  ees1 | % 30
  f2^\markup { \italic "rit." } \breathe ees2 | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default f1\mp | % 9
  f1 | % 10
  f4 g4 f4 g4 \breathe | % 11
  g1 | % 12
  f1\< | % 13
  f1 \breathe | % 14
  f2 g4 e4 | % 15
  e2\! g2 | % 16
  \break
  \mark \default f1\mf \breathe | % 17
  f1 | % 18
  f4 g4 f4 g4 | % 19
  g1 \breathe | % 20
  f1\< | % 21
  f1 | % 22
  f2 \breathe g4 e4 | % 23
  e2\! g2 | % 24
  \break
  \mark \default f1\f \breathe | % 25
  f1 | % 26
  f4 g4 f4 g4 | % 27
  g1 \breathe | % 28
  f4\> g4 f2 | % 29
  f4 g4 a4 g4 | % 30
  g2^\markup { \italic "rit." } \breathe f2 | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "March" 2 = 54 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default f2--\f f2-- | % 9
  f1-- | % 10
  a2-- f4 f4 \breathe | % 11
  f4 f4 a2-- | % 12
  bes1--\< | % 13
  g2-- bes4 bes4 \breathe | % 14
  ees4 ees4 g2-- | % 15
  a2--\! a4 a4 | % 16
  \break
  \mark \default f2-- f2-- \breathe | % 17
  f1-- | % 18
  a2-- f4 f4 | % 19
  f4 f4 a2-- \breathe | % 20
  bes1--\< | % 21
  g2-- bes4 bes4 | % 22
  ees4 ees4 g2-- \breathe | % 23
  a2--\! a4 a4 | % 24
  \break
  \mark \default f4\ff f4 f4 f4 | % 25
  f4 f4 f2-- \breathe | % 26
  ees2-- ees4 ees4 | % 27
  g4 g4 g4 g4 | % 28
  bes1--\> \breathe | % 29
  g2-- g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 f4-.\mp r4 f4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \mark \default f2\f e4 c4 | % 17
  c4 c4 c2 \breathe | % 18
  d4 c4 c4 d4 | % 19
  c4 d4 f2 \breathe | % 20
  f2\< f2 | % 21
  f2 g2 \breathe | % 22
  f2 e2 | % 23
  e2\! f4 a4 \breathe | % 24
  \break
  \mark \default f2\mf e2 | % 25
  e2 f2 \breathe | % 26
  f2 g2 | % 27
  e1 \breathe | % 28
  f1\> | % 29
  f1 \breathe | % 30
  e2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 104 \mark \default bes,4--\mf bes,2-- bes,4-- | % 1
  c4-- c2-- c4-- | % 2
  c4-- c2-- \breathe c4-- | % 3
  bes,4-- bes,2-- bes,4-- | % 4
  bes,4-- bes,2-- bes,4-- | % 5
  bes,4-- bes,2-- \breathe bes,4-- | % 6
  bes,4-- bes,2-- bes,4-- | % 7
  bes,4-- bes,2-- bes,4-- | % 8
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
  \mark \default ees2-- ees2-- | % 17
  g1-- | % 18
  f2-- f4 f4 \breathe | % 19
  ees4 ees4 g2-- | % 20
  g1--\< | % 21
  ees2-- ees4 ees4 \breathe | % 22
  aes4 aes4 f2-- | % 23
  f2--\! f4 f4 | % 24
  \break
  \mark \default ees4\f ees4 g4 g4 \breathe | % 25
  ees4 ees4 ees2-- | % 26
  aes2-- f4 f4 | % 27
  f4 f4 f4 f4 \breathe | % 28
  ees1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Lento" 4 = 54 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 a,2--\p a,4-- | % 9
  r4 a,2-- a,4-- | % 10
  r4 bes,2-- bes,4-- | % 11
  r4 c2-- c4-- | % 12
  r4 c2--\< c4-- | % 13
  r4 bes,2-- bes,4-- | % 14
  r4 c2-- c4-- | % 15
  r4 c2--\! c4-- | % 16
  \break
  \mark \default r4 a,4-.\mp r4 a,4-. | % 17
  r4 a,4-. r4 a,4-. | % 18
  r4 a,4-. r4 a,4-. | % 19
  r4 a,4-. r4 a,4-. | % 20
  r4 bes,4-.\< r4 bes,4-. | % 21
  r4 bes,4-. r4 bes,4-. | % 22
  r4 bes,4-. r4 bes,4-. | % 23
  r4 c4-.\! r4 c4-. | % 24
  \break
  \mark \default R1*4/4 | % 25
  R1*4/4 | % 26
  R1*4/4 | % 27
  R1*4/4 | % 28
  R1*4/4 | % 29
  R1*4/4 | % 30
  R1*4/4 | % 31
  R1*4/4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" opus = "Open with a big, proud brass sound, answer softly in the woodwinds, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ees \major \tempo "Maestoso" 2 = 50 \mark \default g4\f g4 g2 | % 1
  g1 | % 2
  aes4 aes4 aes2 \breathe | % 3
  bes1 | % 4
  bes2 bes2 | % 5
  bes1 \breathe | % 6
  bes4 bes4 bes2 | % 7
  bes1 | % 8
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
  \mark \default ees2-- g2-- | % 17
  bes4 bes4 bes2-- | % 18
  f2-- \breathe f4 f4 | % 19
  g4 g4 g4 g4 | % 20
  g1--\< \breathe | % 21
  aes4 aes4 aes4 aes4 | % 22
  aes4 aes4 f2-- | % 23
  f2--\! \breathe f4 f4 | % 24
  \break
  \mark \default ees4\ff ees4 ees4 ees4 | % 25
  g4 g4 g2-- \breathe | % 26
  aes2-- aes4 aes4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  ees1--\> \breathe | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp \breathe g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro" 2 = 58 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default f1\mf | % 9
  f1 | % 10
  g2 f2 \breathe | % 11
  f1 | % 12
  f4\< ees4 f2 | % 13
  f2 ees2 \breathe | % 14
  ees2 d4 ees4 | % 15
  f2\! g2 | % 16
  \break
  \mark \default f1\f \breathe | % 17
  f1 | % 18
  g2 f2 | % 19
  f1 \breathe | % 20
  f4\< ees4 f2 | % 21
  f2 ees2 | % 22
  ees2 d4 ees4 \breathe | % 23
  f2\! g2 | % 24
  \break
  \mark \default f1\ff | % 25
  f1 \breathe | % 26
  g2 f2 | % 27
  f1 | % 28
  f2\> g4 a4 \breathe | % 29
  g4 f4 g4 a4 | % 30
  a2^\markup { \italic "rit." } bes4 bes4 | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default a1--\mf | % 1
  a1-- | % 2
  a1-- \breathe | % 3
  g1-- | % 4
  a1-- | % 5
  a1-- \breathe | % 6
  g1-- | % 7
  a1-- | % 8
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
  \mark \default a2--\f a2-- | % 17
  f4 f4 f2-- | % 18
  f2-- \breathe f4 f4 | % 19
  e4 e4 e4 e4 | % 20
  f1--\< \breathe | % 21
  f4 f4 f4 f4 | % 22
  bes4 bes4 g2-- | % 23
  e2--\! \breathe e4 e4 | % 24
  \break
  \mark \default a4\ff a4 f4 f4 | % 25
  a4 a4 a2-- \breathe | % 26
  a2-- a4 a4 | % 27
  a4 a4 a4 a4 | % 28
  bes1--\> \breathe | % 29
  g2-- bes4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp \breathe a4 a4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 11" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 64 \mark \default r4 c2--\p c4-- | % 1
  r4 g,2-- g,4-- | % 2
  r4 c2-- c4-- | % 3
  r4 c2-- c4-- | % 4
  r4 b,2-- b,4-- | % 5
  r4 g,2-- g,4-- | % 6
  r4 b,2-- b,4-- | % 7
  r4 c2-- c4-- | % 8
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
  \mark \default g2--\f g2-- | % 17
  g1-- \breathe | % 18
  g2-- g4 g4 | % 19
  g4 g4 g2-- \breathe | % 20
  g1--\< | % 21
  aes2-- aes4 aes4 \breathe | % 22
  f4 f4 f2-- | % 23
  g2--\! g4 g4 \breathe | % 24
  \break
  \mark \default ees4\mf ees4 ees4 ees4 | % 25
  g4 g4 bes2-- \breathe | % 26
  aes2-- aes4 aes4 | % 27
  f4 f4 aes4 aes4 \breathe | % 28
  ees1--\> | % 29
  aes2-- f4 f4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Waltz" 4 = 116 \mark \default r4 bes,4-.\mp bes,4-. | % 1
  r4 c4-. c4-. | % 2
  r4 c4-. c4-. | % 3
  r4 g,4-. g,4-. | % 4
  r4 g,4-. g,4-. | % 5
  r4 aes,4-. aes,4-. | % 6
  r4 bes,4-. bes,4-. | % 7
  r4 bes,4-. bes,4-. | % 8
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
  \mark \default ees4\f ees4 g4 | % 17
  f4 f4 f4 | % 18
  g4 g4 bes4 | % 19
  ees4 aes4 aes4 \breathe | % 20
  bes4\< bes4 g4 | % 21
  aes4 aes4 aes4 | % 22
  aes4 aes4 aes4 | % 23
  f4\! f4 f4 \breathe | % 24
  \break
  \mark \default f4\mf f4 f4 | % 25
  g4 g4 g4 | % 26
  ees4 ees4 g4 | % 27
  aes4 aes4 aes4 \breathe | % 28
  aes4\> aes4 aes4 | % 29
  f4 f4 f4 | % 30
  f4^\markup { \italic "rit." } f4 f4 | % 31
  g4\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Andante" 4 = 74 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 c4-.\mp r4 c4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 c4-. r4 c4-. | % 11
  r4 b,4-. r4 b,4-. | % 12
  r4 c4-.\< r4 c4-. | % 13
  r4 c4-. r4 c4-. | % 14
  r4 c4-. r4 c4-. | % 15
  r4 g,4-.\! r4 g,4-. | % 16
  \break
  \mark \default c2\mf ees2 | % 17
  ees2 d4 ees4 \breathe | % 18
  f2 ees8 f8 g4 | % 19
  g8 b8 aes8 b8 g2 \breathe | % 20
  g8\< aes8 f4 d2 | % 21
  c8 bes,8 d4 ees2 \breathe | % 22
  f4 ees8 d8 ees4 c4 | % 23
  b,4\! c4 b,4 d4 \breathe | % 24
  \break
  \mark \default g,1\f | % 25
  aes,4 g,4 aes,4 bes,4 \breathe | % 26
  c2 d4 bes,4 | % 27
  b,2 aes,4 b,4 \breathe | % 28
  c1\> | % 29
  c1 \breathe | % 30
  d1^\markup { \italic "rit." } | % 31
  c1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Vivace" 4 = 108 \mark \default bes,4--\mf bes,2-- bes,4-- | % 1
  bes,4-- bes,2-- bes,4-- | % 2
  bes,4-- bes,2-- \breathe bes,4-- | % 3
  bes,4-- bes,2-- bes,4-- | % 4
  bes,4-- bes,2-- bes,4-- | % 5
  bes,4-- bes,2-- \breathe bes,4-- | % 6
  bes,4-- bes,2-- bes,4-- | % 7
  bes,4-- bes,2-- bes,4-- | % 8
  \break
  \mark \default ees2--\mp \breathe g2-- | % 9
  g1-- | % 10
  aes2-- f4 aes4 | % 11
  bes4 bes4 bes2-- \breathe | % 12
  bes1--\< | % 13
  f2-- aes4 f4 | % 14
  aes4 aes4 aes2-- \breathe | % 15
  f2--\! f4 f4 | % 16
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
  \mark \default ees4\f ees4 ees4 ees4 | % 25
  g4 g4 ees2-- | % 26
  aes2-- f4 f4 \breathe | % 27
  f4 f4 f4 f4 | % 28
  ees1--\> | % 29
  f2-- f4 aes4 \breathe | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g,4-.\mp aes,4-. bes,2 | % 9
  aes,2 c2 | % 10
  c4-. ees8-. c8-. aes,4-. g,4-. \breathe | % 11
  g,4-. aes,8-. c8-. aes,4-. g,4-. | % 12
  g,2\< f,4-. aes,4-. | % 13
  aes,8-. bes,8-. d8-. ees8-. d2 \breathe | % 14
  c2. bes,4-. | % 15
  b,2.\! aes,4-. | % 16
  \break
  \mark \default g,4-.\mf aes,4-. bes,2 \breathe | % 17
  aes,2 c2 | % 18
  c4-. ees8-. c8-. aes,4-. g,4-. | % 19
  g,4-. aes,8-. c8-. aes,4-. g,4-. \breathe | % 20
  g,2\< f,4-. aes,4-. | % 21
  aes,8-. bes,8-. d8-. ees8-. d2 | % 22
  c2. \breathe bes,4-. | % 23
  b,2.\! aes,4-. | % 24
  \break
  \mark \default g,4-.\f aes,4-. bes,2 \breathe | % 25
  aes,2 c2 | % 26
  c4-. ees8-. c8-. aes,4-. g,4-. | % 27
  g,4-. aes,8-. c8-. aes,4-. g,4-. \breathe | % 28
  g,4-.\> f,4-. g,4-. aes,4-. | % 29
  aes,4-. bes,4-. c8-. ees8-. c4-. | % 30
  b,2^\markup { \italic "rit." } \breathe c2 | % 31
  c1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Andante" 4 = 92 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g4\mp g4 g4 g4 | % 9
  f1-- | % 10
  ees2-- \breathe ees4 ees4 | % 11
  ees4 ees4 g2-- | % 12
  g2--\< g4 g4 \breathe | % 13
  aes4 aes4 aes4 aes4 | % 14
  bes4 bes4 bes2-- | % 15
  f2--\! \breathe f4 f4 | % 16
  \break
  \mark \default g4\mf g4 g4 g4 | % 17
  aes1-- \breathe | % 18
  bes2-- bes4 bes4 | % 19
  g4 g4 bes2-- | % 20
  bes2--\< \breathe bes4 bes4 | % 21
  bes2-- g4 g4 | % 22
  aes4 aes4 f2-- \breathe | % 23
  f2--\! f4 f4 | % 24
  \break
  \mark \default g4\f g4 g4 g4 | % 25
  g4 g4 g2-- \breathe | % 26
  ees2-- ees4 ees4 | % 27
  f4 f4 f4 f4 | % 28
  ees2--\> \breathe aes4 aes4 | % 29
  f4 f4 aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 17" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 66 \mark \default r4 g,2--\p g,4-- | % 1
  r4 g,2-- g,4-- | % 2
  r4 aes,2-- aes,4-- | % 3
  r4 aes,2-- aes,4-- | % 4
  r4 g,2-- g,4-- | % 5
  r4 g,2-- g,4-- | % 6
  r4 b,2-- b,4-- | % 7
  r4 c2-- c4-- | % 8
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
  \mark \default g4\f g4 ees4 ees4 | % 17
  ees1-- \breathe | % 18
  ees2-- g4 g4 | % 19
  f4 f4 f2-- \breathe | % 20
  f2--\< aes4 aes4 | % 21
  g2-- g4 g4 \breathe | % 22
  f4 f4 aes2-- | % 23
  g2--\! g4 g4 \breathe | % 24
  \break
  \mark \default g4\mf g4 g4 g4 | % 25
  bes4 bes4 bes2-- \breathe | % 26
  bes2-- bes4 bes4 | % 27
  aes4 aes4 aes4 aes4 \breathe | % 28
  ees2--\> ees4 ees4 | % 29
  f4 f4 f4 f4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default g2.--\mp | % 9
  g2.-- | % 10
  aes2.-- \breathe | % 11
  f2.-- | % 12
  g2.--\< | % 13
  g2.-- \breathe | % 14
  aes2.-- | % 15
  f2.--\! | % 16
  \break
  \mark \default bes,2\mf \breathe aes,8 g,8 | % 17
  g,2. | % 18
  aes,4 g,4 f,8 f,8 \breathe | % 19
  f,4 f,4 f,4 | % 20
  g,4\< aes,4 g,8 f,8 | % 21
  g,4 aes,2 \breathe | % 22
  aes,4 bes,2 | % 23
  bes,4\! d4 d4 | % 24
  \break
  \mark \default bes,4\f c2 \breathe | % 25
  c2 c4 | % 26
  c4 d4 f4 | % 27
  f2 \breathe d4 | % 28
  ees2\> g4 | % 29
  g4 f2 \breathe | % 30
  f2^\markup { \italic "rit." } ees4 | % 31
  ees2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g,2\mp bes,2 | % 9
  c8-. bes,8-. aes,8-. g,8-. bes,2 \breathe | % 10
  bes,2. d4-. | % 11
  d2 c8-. ees8-. d4-. \breathe | % 12
  g,2.\< f,4-. | % 13
  f,4-. g,4-. f,4-. g,4-. \breathe | % 14
  f,4-. g,4-. bes,4-. g,4-. | % 15
  g,2.\! f,4-. \breathe | % 16
  \break
  \mark \default g,2\mf bes,2 | % 17
  c8-. bes,8-. aes,8-. g,8-. bes,2 \breathe | % 18
  bes,2. d4-. | % 19
  d2 c8-. ees8-. d4-. \breathe | % 20
  g,2.\< f,4-. | % 21
  f,4-. g,4-. f,4-. g,4-. \breathe | % 22
  f,4-. g,4-. bes,4-. g,4-. | % 23
  g,2.\! f,4-. \breathe | % 24
  \break
  \mark \default g,2\f bes,2 | % 25
  c8-. bes,8-. aes,8-. g,8-. bes,2 \breathe | % 26
  bes,2. d4-. | % 27
  d2 c8-. ees8-. d4-. \breathe | % 28
  c2.\> aes,4-. | % 29
  aes,2 bes,2 \breathe | % 30
  b,8-.^\markup { \italic "rit." } c8-. d4-. c2 | % 31
  c1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" opus = "Short notes, bright sound: do not let the tempo drag." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Vivace" 4 = 98 \mark \default bes,4--\mf bes,2-- bes,4-- | % 1
  c4-- c2-- c4-- | % 2
  c4-- c2-- \breathe c4-- | % 3
  g,4-- g,2-- g,4-- | % 4
  g,4-- g,2-- g,4-- | % 5
  aes,4-- aes,2-- \breathe aes,4-- | % 6
  bes,4-- bes,2-- bes,4-- | % 7
  bes,4-- bes,2-- bes,4-- | % 8
  \break
  \mark \default ees4\mp ees4 ees4 ees4 \breathe | % 9
  f1-- | % 10
  f2-- f4 f4 | % 11
  ees4 g4 g2-- \breathe | % 12
  ees2--\< ees4 ees4 | % 13
  ees4 ees4 ees4 ees4 | % 14
  aes4 aes4 f2-- \breathe | % 15
  f2--\! f4 f4 | % 16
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
  \mark \default ees4\f ees4 ees4 ees4 | % 25
  ees4 ees4 ees2-- | % 26
  aes2-- \breathe aes4 aes4 | % 27
  bes4 bes4 bes4 bes4 | % 28
  g2--\> g4 g4 \breathe | % 29
  f4 f4 aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp \breathe g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 21" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 108 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g4\mp g4 g4 g4 | % 9
  g4 g4 ees2-- | % 10
  aes2-- aes4 f4 \breathe | % 11
  f4 f4 f4 f4 | % 12
  ees2--\< ees4 ees4 | % 13
  f4 f4 f4 f4 \breathe | % 14
  g4 g4 g2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \mark \default ees4\mf ees4 ees4 ees4 \breathe | % 17
  g4 g4 bes2-- | % 18
  f2-- f4 bes4 | % 19
  g4 g4 g4 g4 \breathe | % 20
  g2--\< g4 ees4 | % 21
  ees4 ees4 ees4 ees4 | % 22
  f4 f4 f2-- \breathe | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default aes4\f aes4 aes4 aes4 | % 25
  f4 f4 aes2-- \breathe | % 26
  ees2-- ees4 ees4 | % 27
  g4 g4 g4 g4 | % 28
  ees2--\> ees4 ees4 \breathe | % 29
  aes4 aes4 aes4 f4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 50 \mark \default r4 aes,2--\pp aes,4-- | % 1
  r4 g,2-- g,4-- | % 2
  r4 aes,2-- aes,4-- | % 3
  r4 bes,2-- bes,4-- | % 4
  r4 c2-- c4-- | % 5
  r4 g,2-- g,4-- | % 6
  r4 g,2-- g,4-- | % 7
  r4 aes,2-- aes,4-- | % 8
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
  \mark \default f4\mp f4 f4 f4 | % 17
  g4 g4 e2-- \breathe | % 18
  aes2-- aes4 aes4 | % 19
  bes4 bes4 g4 g4 \breathe | % 20
  aes2--\< aes4 aes4 | % 21
  f4 f4 f4 f4 \breathe | % 22
  f4 f4 f2-- | % 23
  e2--\! \breathe e4 e4 | % 24
  \break
  \mark \default e4\p e4 e4 e4 \breathe | % 25
  f4 f4 aes2-- | % 26
  f2-- \breathe f4 f4 | % 27
  g4 g4 e4 e4 \breathe | % 28
  f2--\> f4 aes4 | % 29
  f4 f4 f4 f4 \breathe | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  aes2--\!\mp \breathe aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \major \tempo "Moderato" 4 = 66 \mark \default R1*3/4 | % 1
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
  \mark \default f,2\mf \breathe g,8 f,8 | % 17
  f,8 g,8 f,4 f,4 | % 18
  f,4 a,4 bes,8 a,8 \breathe | % 19
  g,2. | % 20
  f,4\< a,4 c8 c8 | % 21
  d8 bes,8 g,4 f,4 \breathe | % 22
  f,4 f,4 g,4 | % 23
  g,4\! f,4 f,8 f,8 | % 24
  \break
  \mark \default f2.\f \breathe | % 25
  f2. | % 26
  f2. | % 27
  e2. \breathe | % 28
  f2\> a4 | % 29
  a2 g4 | % 30
  g2^\markup { \italic "rit." } \breathe f4 | % 31
  f2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Andante" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees4\mp ees4 g4 g4 | % 9
  f1-- \breathe | % 10
  a2-- fis4 fis4 | % 11
  bes4 bes4 g2-- \breathe | % 12
  ees2--\< g4 g4 | % 13
  fis4 fis4 a4 a4 \breathe | % 14
  g4 g4 g2-- | % 15
  fis2--\! fis4 fis4 \breathe | % 16
  \break
  \mark \default ees4\f ees4 g4 g4 | % 17
  a1-- \breathe | % 18
  g2-- bes4 bes4 | % 19
  fis4 fis4 a2-- \breathe | % 20
  bes2--\< g4 g4 | % 21
  a2-- f4 f4 \breathe | % 22
  g4 g4 g2-- | % 23
  fis2--\! fis4 fis4 \breathe | % 24
  \break
  \mark \default bes4\mf bes4 bes4 bes4 | % 25
  g4 g4 g2-- \breathe | % 26
  a2-- a4 a4 | % 27
  bes4 bes4 bes4 bes4 \breathe | % 28
  g2--\> bes4 bes4 | % 29
  a4 a4 f4 f4 \breathe | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \minor \tempo "Allegro" 4 = 84 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default c4-.\mp a,4-. c8-. b,8-. d4-. | % 9
  c4-. d4-. b,4-. c8-. d8-. | % 10
  d2 \breathe e8-. c8-. d4-. | % 11
  e2 d2 | % 12
  a,8-.\< g,8-. f,4-. f,2 \breathe | % 13
  f,2 a,2 | % 14
  a,4-. b,4-. g,8-. f,8-. f,4-. | % 15
  gis,2\! \breathe a,4-. c4-. | % 16
  \break
  \mark \default c4-.\mf a,4-. c8-. b,8-. d4-. | % 17
  c4-. d4-. b,4-. c8-. d8-. \breathe | % 18
  d2 e8-. c8-. d4-. | % 19
  e2 d2 | % 20
  a,8-.\< g,8-. f,4-. f,2 \breathe | % 21
  f,2 a,2 | % 22
  a,4-. b,4-. g,8-. f,8-. f,4-. | % 23
  gis,2\! \breathe a,4-. c4-. | % 24
  \break
  \mark \default c4-.\f a,4-. c8-. b,8-. d4-. | % 25
  c4-. d4-. b,4-. c8-. d8-. \breathe | % 26
  d2 e8-. c8-. d4-. | % 27
  e2 d2 | % 28
  c4-.\> a,4-. a,2 \breathe | % 29
  a,4-. c8-. d8-. c4-. c4-. | % 30
  b,4-.^\markup { \italic "rit." } c4-. b,2 | % 31
  a,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Tempo di marcia" 4 = 100 \mark \default r4 g4-.\mf r4 g4-. | % 1
  r4 aes4-. r4 aes4-. | % 2
  r4 bes4-. r4 bes4-. | % 3
  r4 g4-. r4 g4-. | % 4
  r4 g4-. r4 g4-. | % 5
  r4 aes4-. r4 aes4-. | % 6
  r4 bes4-. r4 bes4-. | % 7
  r4 bes4-. r4 bes4-. | % 8
  \break
  \mark \default ees2--\f ees2-- | % 9
  f4 f4 f2-- | % 10
  f2-- \breathe f4 f4 | % 11
  ees4 ees4 ees4 ees4 | % 12
  ees1--\< \breathe | % 13
  ees2-- ees4 ees4 | % 14
  aes4 aes4 f2-- | % 15
  f2--\! \breathe f4 f4 | % 16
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
  \mark \default ees2--\ff g2-- | % 25
  ees4 ees4 ees2-- | % 26
  aes2-- \breathe f4 f4 | % 27
  f4 f4 f4 f4 | % 28
  ees1--\> \breathe | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp \breathe g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 27" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Allegretto" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default aes2--\mp aes2-- | % 9
  bes4 bes4 bes2-- | % 10
  g2-- \breathe g4 g4 | % 11
  aes4 aes4 aes4 aes4 | % 12
  aes1--\< \breathe | % 13
  aes2-- aes4 aes4 | % 14
  bes4 bes4 bes2-- | % 15
  g2--\! \breathe g4 g4 | % 16
  \break
  \mark \default ees2--\mf ees2-- | % 17
  g4 g4 g2-- \breathe | % 18
  aes2-- aes4 aes4 | % 19
  f4 f4 f4 f4 | % 20
  aes1--\< \breathe | % 21
  aes4 aes4 aes4 aes4 | % 22
  bes4 bes4 bes2-- | % 23
  g2--\! \breathe g4 g4 | % 24
  \break
  \mark \default ees2--\f ees2-- | % 25
  aes4 aes4 aes2-- \breathe | % 26
  f2-- f4 bes4 | % 27
  g4 g4 g4 g4 | % 28
  aes1--\> \breathe | % 29
  bes2-- f4 f4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  ees2--\!\mp \breathe ees4 ees4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 a,4-.\mp r4 a,4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 f,4-. r4 f,4-. | % 11
  r4 a,4-. r4 a,4-. | % 12
  r4 a,4-.\< r4 a,4-. | % 13
  r4 bes,4-. r4 bes,4-. | % 14
  r4 f,4-. r4 f,4-. | % 15
  r4 a,4-.\! r4 a,4-. | % 16
  \break
  \mark \default a,8\mf bes,8 c4 bes,2 | % 17
  c4 a,4 bes,2 \breathe | % 18
  bes,4 a,8 bes,8 g,4 f,4 | % 19
  a,8 bes,8 d4 e2 \breathe | % 20
  d2.\< e4 | % 21
  d8 c8 d8 bes,8 c2 \breathe | % 22
  bes,2 c2 | % 23
  cis4\! bes,4 cis4 bes,4 \breathe | % 24
  \break
  \mark \default a,4\f a,4 c2 | % 25
  c2 a,4 bes,4 \breathe | % 26
  bes,4 g,4 a,4 c4 | % 27
  cis2 cis4 bes,4 \breathe | % 28
  a,2\> g,4 bes,4 | % 29
  bes,2 c2 \breathe | % 30
  cis2^\markup { \italic "rit." } d2 | % 31
  d1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegretto" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default bes,4-.\mp a,2. | % 9
  a,2 bes,2 | % 10
  bes,4-. d4-. c4-. a,8-. g,8-. \breathe | % 11
  g,2 f,4-. g,4-. | % 12
  f,2\< a,2 | % 13
  a,4-. c4-. d2 \breathe | % 14
  d2 c8-. d8-. bes,4-. | % 15
  bes,2\! a,8-. bes,8-. bes,4-. | % 16
  \break
  \mark \default bes,4-.\mf a,2. \breathe | % 17
  a,2 bes,2 | % 18
  bes,4-. d4-. c4-. a,8-. g,8-. | % 19
  g,2 \breathe f,4-. g,4-. | % 20
  f,2\< a,2 | % 21
  a,4-. c4-. d2 \breathe | % 22
  d2 c8-. d8-. bes,4-. | % 23
  bes,2\! a,8-. bes,8-. bes,4-. | % 24
  \break
  \mark \default bes,4-.\f a,2. \breathe | % 25
  a,2 bes,2 | % 26
  bes,4-. d4-. c4-. a,8-. g,8-. | % 27
  g,2 \breathe f,4-. g,4-. | % 28
  f,4-.\> f,4-. f,4-. g,8-. bes,8-. | % 29
  bes,4-. c4-. bes,8-. g,8-. a,4-. \breathe | % 30
  a,2^\markup { \italic "rit." } g,4-. bes,4-. | % 31
  bes,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g2--\mp g2-- | % 9
  g1-- \breathe | % 10
  a2-- a4 f4 | % 11
  f4 f4 a2-- \breathe | % 12
  e1--\< | % 13
  f2-- f4 f4 \breathe | % 14
  g4 g4 g2-- | % 15
  g2--\! g4 g4 \breathe | % 16
  \break
  \mark \default e2--\f e2-- | % 17
  g1-- \breathe | % 18
  g2-- g4 g4 | % 19
  g4 g4 g2-- \breathe | % 20
  e1--\< | % 21
  e2-- e4 e4 \breathe | % 22
  f4 f4 f2-- | % 23
  g2--\! g4 g4 \breathe | % 24
  \break
  \mark \default e4\mf e4 e4 e4 | % 25
  e4 e4 e2-- \breathe | % 26
  a2-- a4 a4 | % 27
  a4 a4 a4 a4 \breathe | % 28
  f1--\> | % 29
  a2-- f4 f4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 31" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Andante" 4 = 98 \mark \default r4 c4-.\mf r4 c4-. | % 1
  r4 c4-. r4 c4-. | % 2
  r4 a,4-. r4 a,4-. | % 3
  r4 a,4-. r4 a,4-. | % 4
  r4 b,4-. r4 b,4-. | % 5
  r4 c4-. r4 c4-. | % 6
  r4 b,4-. r4 b,4-. | % 7
  r4 c4-. r4 c4-. | % 8
  \break
  \mark \default gis2--\mp gis2-- | % 9
  a4 a4 a2-- | % 10
  a2-- \breathe a4 a4 | % 11
  g4 g4 g4 g4 | % 12
  g1--\< \breathe | % 13
  a2-- a4 a4 | % 14
  a4 a4 a2-- | % 15
  gis2--\! \breathe gis4 gis4 | % 16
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
  \mark \default e2--\f e2-- | % 25
  e4 e4 e2-- | % 26
  f2-- \breathe f4 f4 | % 27
  f4 f4 f4 f4 | % 28
  a1--\> \breathe | % 29
  g2-- g4 g4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- | % 31
  e2--\!\mp \breathe e4 e4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Moderato" 2 = 50 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default ees2--\mp ees2-- | % 9
  ees4 ees4 ees2-- | % 10
  aes2-- \breathe aes4 aes4 | % 11
  bes4 bes4 bes4 bes4 | % 12
  ees1--\< \breathe | % 13
  ees2-- ees4 ees4 | % 14
  ees4 ees4 ees2-- | % 15
  f2--\! \breathe f4 f4 | % 16
  \break
  \mark \default ees2--\f ees2-- | % 17
  f4 f4 f2-- | % 18
  g2-- \breathe g4 g4 | % 19
  bes4 bes4 bes4 bes4 | % 20
  aes1--\< \breathe | % 21
  g4 g4 g4 g4 | % 22
  aes4 aes4 f2-- | % 23
  f2--\! \breathe f4 f4 | % 24
  \break
  \mark \default ees4\ff ees4 ees4 ees4 | % 25
  ees4 ees4 ees2-- \breathe | % 26
  aes2-- aes4 aes4 | % 27
  bes4 bes4 bes4 bes4 | % 28
  g1--\> \breathe | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp \breathe g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 aes4-.\mp r4 aes4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 aes4-. r4 aes4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 aes4-.\< r4 aes4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 bes4-.\! r4 bes4-. | % 16
  \break
  \mark \default aes,2.\mf c4 | % 17
  bes,2 aes,2 \breathe | % 18
  aes,2 bes,4 c4 | % 19
  c2. des4 \breathe | % 20
  des2\< bes,2 | % 21
  c2 ees8 des8 c4 \breathe | % 22
  des4. ees8 des4 f4 | % 23
  ees2.\! f4 \breathe | % 24
  \break
  \mark \default aes2\f f4 g4 | % 25
  g4 g4 f4 g4 \breathe | % 26
  f1 | % 27
  g4 f4 f2 \breathe | % 28
  f4\> f4 f4 f4 | % 29
  aes4 f4 f2 \breathe | % 30
  g2^\markup { \italic "rit." } bes4 aes4 | % 31
  aes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \minor \tempo "Moderato waltz" 4 = 132 \mark \default r4 a4-.\mp a4-. | % 1
  r4 a4-. a4-. | % 2
  r4 a4-. a4-. | % 3
  r4 bes4-. bes4-. | % 4
  r4 a4-. a4-. | % 5
  r4 a4-. a4-. | % 6
  r4 a4-. a4-. | % 7
  r4 a4-. a4-. | % 8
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
  \mark \default a4\f a4 a4 | % 17
  a4 a4 a4 | % 18
  f4 f4 f4 | % 19
  e4 e4 e4 | % 20
  a4\< a4 a4 \breathe | % 21
  f4 bes4 f4 | % 22
  g4 g4 g4 | % 23
  e4\! e4 e4 | % 24
  \break
  \mark \default e4\mf e4 e4 | % 25
  f4 f4 f4 \breathe | % 26
  f4 f4 f4 | % 27
  e4 e4 e4 | % 28
  f4\> f4 f4 | % 29
  bes4 bes4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e4 \breathe | % 31
  f4\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 96 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes,4.\mp g,8-. a,2 | % 9
  a,8-. bes,8-. g,4-. a,2 | % 10
  bes,4-. g,4-. f,4-. f,8-. f,8-. \breathe | % 11
  g,4. bes,8-. c4-. ees4-. | % 12
  bes,4-.\< a,4-. bes,4. c8-. | % 13
  c4-. bes,4-. d8-. ees8-. d4-. \breathe | % 14
  d4-. ees4-. d4-. c8-. bes,8-. | % 15
  bes,4-.\! a,4-. bes,4-. bes,8-. a,8-. | % 16
  \break
  \mark \default bes,4.\mf g,8-. a,2 \breathe | % 17
  a,8-. bes,8-. g,4-. a,2 | % 18
  bes,4-. g,4-. f,4-. f,8-. f,8-. | % 19
  g,4. bes,8-. c4-. ees4-. \breathe | % 20
  bes,4-.\< a,4-. bes,4. c8-. | % 21
  c4-. bes,4-. d8-. ees8-. d4-. | % 22
  d4-. ees4-. d4-. c8-. bes,8-. \breathe | % 23
  bes,4-.\! a,4-. bes,4-. bes,8-. a,8-. | % 24
  \break
  \mark \default bes,4.\f g,8-. a,2 | % 25
  a,8-. bes,8-. g,4-. a,2 \breathe | % 26
  bes,4-. g,4-. f,4-. f,8-. f,8-. | % 27
  g,4. bes,8-. c4-. ees4-. | % 28
  d4-.\> ees4-. f4-. ees4-. \breathe | % 29
  ees4-. f4-. ees4-. f4-. | % 30
  f8-.^\markup { \italic "rit." } g8-. ees4-. d2 | % 31
  bes,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Allegretto" 4 = 106 \mark \default g4--\mf g2-- g4-- | % 1
  f4-- f2-- f4-- | % 2
  f4-- f2-- \breathe f4-- | % 3
  g4-- g2-- g4-- | % 4
  c'4-- c'2-- c'4-- | % 5
  a4-- a2-- \breathe a4-- | % 6
  b4-- b2-- b4-- | % 7
  c'4-- c'2-- c'4-- | % 8
  \break
  \mark \default e4\mp e4 e4 e4 \breathe | % 9
  a1-- | % 10
  a2-- a4 a4 | % 11
  g4 g4 g2-- \breathe | % 12
  e2--\< e4 e4 | % 13
  f4 f4 f4 f4 | % 14
  f4 f4 f2-- \breathe | % 15
  g2--\! g4 g4 | % 16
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
  \mark \default a4\f a4 a4 a4 | % 25
  g1-- | % 26
  e2-- e4 e4 \breathe | % 27
  e4 e4 e2-- | % 28
  f2--\> f4 f4 | % 29
  a4 a4 a4 a4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 37" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Adagio" 4 = 50 \mark \default r4 c2--\pp c4-- | % 1
  r4 c2-- c4-- | % 2
  r4 bes,2-- bes,4-- | % 3
  r4 b,2-- b,4-- | % 4
  r4 g,2-- g,4-- | % 5
  r4 aes,2-- aes,4-- | % 6
  r4 b,2-- b,4-- | % 7
  r4 c2-- c4-- | % 8
  \break
  \mark \default ees2--\p \breathe g2-- | % 9
  g4 g4 g2-- \breathe | % 10
  aes2-- f4 f4 | % 11
  f4 f4 f4 f4 \breathe | % 12
  ees1--\< | % 13
  f2-- \breathe aes4 f4 | % 14
  f4 f4 f2-- \breathe | % 15
  g2--\! g4 g4 | % 16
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
  \mark \default ees4 ees4 ees4 ees4 | % 25
  ees4 ees4 ees2-- \breathe | % 26
  aes2-- aes4 aes4 | % 27
  g4 g4 g4 g4 \breathe | % 28
  ees1--\> | % 29
  f2-- \breathe f4 f4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- \breathe | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \minor \tempo "Moderato" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default aes2.--\mp | % 9
  bes2.-- \breathe | % 10
  g2.-- | % 11
  aes2.-- \breathe | % 12
  f2.--\< | % 13
  f2.-- \breathe | % 14
  g2.-- | % 15
  g2.--\! \breathe | % 16
  \break
  \mark \default c4\mf c2 | % 17
  bes,4 g,8 f,8 g,4 \breathe | % 18
  g,2 f,4 | % 19
  aes,2. \breathe | % 20
  aes,8\< bes,8 aes,4 aes,4 | % 21
  bes,2 des8 f8 \breathe | % 22
  e4 des2 | % 23
  c4.\! des8 e4 \breathe | % 24
  \break
  \mark \default f,4\f aes,4 f,4 | % 25
  f,2 f,4 \breathe | % 26
  g,2. | % 27
  aes,2 c4 \breathe | % 28
  des4\> ees2 | % 29
  f4 g2 \breathe | % 30
  g2^\markup { \italic "rit." } f4 | % 31
  f2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 94 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c2\mp a,4. c8-. | % 9
  c2 d2 | % 10
  d2 \breathe bes,8-. d8-. e4-. | % 11
  e2 d8-. bes,8-. c4-. | % 12
  a,4-.\< f,8-. g,8-. f,4-. g,4-. \breathe | % 13
  g,8-. a,8-. g,4-. f,2 | % 14
  f,2. g,4-. | % 15
  g,2\! \breathe a,4. c8-. | % 16
  \break
  \mark \default c2\mf a,4. c8-. | % 17
  c2 d2 \breathe | % 18
  d2 bes,8-. d8-. e4-. | % 19
  e2 d8-. bes,8-. c4-. | % 20
  a,4-.\< f,8-. g,8-. f,4-. g,4-. \breathe | % 21
  g,8-. a,8-. g,4-. f,2 | % 22
  f,2. g,4-. | % 23
  g,2\! \breathe a,4. c8-. | % 24
  \break
  \mark \default c2\f a,4. c8-. | % 25
  c2 d2 \breathe | % 26
  d2 bes,8-. d8-. e4-. | % 27
  e2 d8-. bes,8-. c4-. | % 28
  c2.\> \breathe d4-. | % 29
  d2 e2 | % 30
  e2.^\markup { \italic "rit." } f4-. | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \minor \tempo "Adagio" 4 = 64 \mark \default r4 g2--\p g4-- | % 1
  r4 a2-- a4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 g2-- g4-- | % 4
  r4 g2-- g4-- | % 5
  r4 fis2-- fis4-- | % 6
  r4 fis2-- fis4-- | % 7
  r4 bes2-- bes4-- | % 8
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
  \mark \default g2--\f g2-- | % 17
  fis4 fis4 fis2-- \breathe | % 18
  bes2-- bes4 bes4 | % 19
  a4 a4 a4 a4 \breathe | % 20
  bes1--\< | % 21
  g4 g4 g4 g4 \breathe | % 22
  g4 ees4 ees2-- | % 23
  fis2--\! fis4 fis4 \breathe | % 24
  \break
  \mark \default g4\mf g4 g4 g4 | % 25
  g4 g4 g2-- \breathe | % 26
  fis2-- fis4 fis4 | % 27
  fis4 fis4 fis4 fis4 \breathe | % 28
  g1--\> | % 29
  g2-- g4 g4 \breathe | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 41" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Moderato" 2 = 50 \mark \default f2\f f4 f4 | % 1
  f2 f2 | % 2
  f2 \breathe f4 f4 | % 3
  f2 f2 | % 4
  f4 f4 f4 f4 | % 5
  f2 \breathe f2 | % 6
  f2 f4 f4 | % 7
  f1 \breathe | % 8
  \break
  \key f \major \mark \default e2--\mp g2-- | % 9
  a4 a4 a2-- | % 10
  f2-- \breathe f4 bes4 | % 11
  f4 f4 f4 f4 | % 12
  a1--\< \breathe | % 13
  bes2-- f4 bes4 | % 14
  bes4 bes4 bes2-- | % 15
  a2--\! \breathe a4 a4 | % 16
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
  \mark \default f4\ff f4 f4 f4 | % 25
  bes4 bes4 g2-- | % 26
  g2-- \breathe g4 g4 | % 27
  a4 a4 a4 a4 | % 28
  bes1--\> \breathe | % 29
  g2-- ees4 ees4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp \breathe f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 62 \mark \default r4 g2--\p g4-- | % 1
  r4 f2-- f4-- | % 2
  r4 g2-- g4-- | % 3
  r4 g2-- g4-- | % 4
  r4 a2-- a4-- | % 5
  r4 a2-- a4-- | % 6
  r4 b2-- b4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default e2--\mp e2-- \breathe | % 9
  e1-- | % 10
  g2-- e4 e4 \breathe | % 11
  a4 a4 f2-- | % 12
  e1--\< \breathe | % 13
  f2-- a4 f4 | % 14
  e4 e4 e2-- \breathe | % 15
  g2--\! g4 g4 | % 16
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
  \mark \default e4\mf e4 e4 e4 | % 25
  e4 e4 e2-- \breathe | % 26
  g2-- g4 g4 | % 27
  f4 f4 a4 a4 \breathe | % 28
  f1--\> | % 29
  a2-- a4 a4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \minor \tempo "Andante" 4 = 76 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c2.--\mp | % 9
  bes,2.-- | % 10
  c2.-- \breathe | % 11
  b,2.-- | % 12
  c2.--\< | % 13
  c2.-- \breathe | % 14
  c2.-- | % 15
  b,2.--\! | % 16
  \break
  \mark \default c8\mf d4 bes,4 d8 \breathe | % 17
  d4 c2 | % 18
  c2. | % 19
  d4. c8 ees4 \breathe | % 20
  ees2\< f4 | % 21
  f2. | % 22
  ees2 \breathe d8 d8 | % 23
  d8\! c4 b,4 c8 | % 24
  \break
  \mark \default g,2.\f | % 25
  f,2. \breathe | % 26
  aes,4 bes,2 | % 27
  b,4 c2 | % 28
  c2\> \breathe bes,4 | % 29
  c4 d2 | % 30
  d2.^\markup { \italic "rit." } | % 31
  c2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Tempo di marcia" 4 = 112 \mark \default r4 aes4-.\mf r4 aes4-. | % 1
  r4 g4-. r4 g4-. | % 2
  r4 g4-. r4 g4-. | % 3
  r4 f4-. r4 f4-. | % 4
  r4 f4-. r4 f4-. | % 5
  r4 g4-. r4 g4-. | % 6
  r4 g4-. r4 g4-. | % 7
  r4 aes4-. r4 aes4-. | % 8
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
  \key f \minor \mark \default f4\f f4 f4 f4 | % 17
  g4 g4 bes2-- | % 18
  aes2-- aes4 aes4 \breathe | % 19
  bes4 bes4 f4 f4 | % 20
  f2--\< f4 f4 | % 21
  ees4 ees4 ees4 ees4 \breathe | % 22
  f4 f4 f2-- | % 23
  e2--\! e4 e4 | % 24
  \break
  \mark \default e4\ff e4 e4 e4 \breathe | % 25
  f4 f4 aes2-- | % 26
  f2-- f4 f4 | % 27
  g4 g4 bes4 bes4 \breathe | % 28
  f2--\> f4 aes4 | % 29
  f4 f4 f4 f4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- \breathe | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \major \tempo "Moderato" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default c4-.\mp bes,4-. c2 | % 9
  c2. d4-. | % 10
  d4-. e2. \breathe | % 11
  d2 bes,2 | % 12
  f,4-.\< f,4-. f,4. g,8-. | % 13
  g,4-. bes,8-. a,4-. bes,4. \breathe | % 14
  a,8-. g,8-. bes,4-. a,2 | % 15
  bes,8-.\! c4-. e8-. c2 | % 16
  \break
  \mark \default c4-.\mf bes,4-. c2 \breathe | % 17
  c2. d4-. | % 18
  d4-. e2. | % 19
  d2 \breathe bes,2 | % 20
  f,4-.\< f,4-. f,4. g,8-. | % 21
  g,4-. bes,8-. a,4-. bes,4. \breathe | % 22
  a,8-. g,8-. bes,4-. a,2 | % 23
  bes,8-.\! c4-. e8-. c2 | % 24
  \break
  \mark \default c4-.\f bes,4-. c2 \breathe | % 25
  c2. d4-. | % 26
  d4-. e2. | % 27
  d2 \breathe bes,2 | % 28
  a,2\> g,4. a,8-. | % 29
  bes,4-. a,4-. bes,8-. c8-. e4-. \breathe | % 30
  e2^\markup { \italic "rit." } f2 | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key g \minor \tempo "Allegro" 4. = 68 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \mark \default g4\mp g4 g4 | % 9
  f4 f4 a4 | % 10
  fis4 fis4 fis4 | % 11
  bes4 bes4 g4 \breathe | % 12
  g4\< g4 g4 | % 13
  g4 ees4 ees4 | % 14
  g4 g4 g4 | % 15
  fis4\! fis4 fis4 \breathe | % 16
  \break
  \mark \default g4\f g4 g4 | % 17
  a4 a4 f4 | % 18
  f4 f4 f4 | % 19
  g4 g4 g4 \breathe | % 20
  a4\< a4 a4 | % 21
  bes4 bes4 g4 | % 22
  g4 ees4 ees4 | % 23
  fis4\! fis4 fis4 \breathe | % 24
  \break
  \mark \default fis4\mf fis4 fis4 | % 25
  g4 g4 bes4 | % 26
  g4 g4 g4 | % 27
  a4 a4 f4 \breathe | % 28
  g4\> g4 bes4 | % 29
  a4 a4 f4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis4 | % 31
  bes4\!\mp bes4 bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 47" opus = "Play the off-beats lightly so the groove bounces.  This piece uses syncopation: count them carefully before you play. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 102 \mark \default r4 a,4-.\mf r4 a,4-. | % 1
  b,4.-- b,8-. r2 | % 2
  r4 c4-. r4 c4-. | % 3
  b,4.-- b,8-. r2 | % 4
  r4 c4-. r4 c4-. | % 5
  b,4.-- b,8-. r2 | % 6
  r4 b,4-. r4 b,4-. | % 7
  c4.-- c8-. r2 | % 8
  \break
  \key c \major \mark \default g4\mp g4 g4 g4 | % 9
  g4 g4 g2-- | % 10
  a2-- a4 f4 \breathe | % 11
  g4 g4 g4 g4 | % 12
  e2--\< e4 e4 | % 13
  f4 f4 f4 f4 \breathe | % 14
  g4 g4 g2-- | % 15
  e2--\! e4 e4 | % 16
  \break
  \key a \minor \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default f4\mf f4 f4 f4 | % 25
  a4 a4 a2-- | % 26
  a2-- a4 a4 \breathe | % 27
  e4 e4 e4 gis4 | % 28
  a2--\> a4 f4 | % 29
  f4 f4 f4 f4 \breathe | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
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
  r4 c'4-. r4 c'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 bes4-.\! r4 bes4-. | % 16
  \break
  \mark \default g2\mf ees4. ees8 | % 17
  ees2 \breathe f8 d8 f4 | % 18
  ees2 f4 aes4 | % 19
  bes4 g4 f4 g4 \breathe | % 20
  g2\< f2 | % 21
  ees2 d2 \breathe | % 22
  ees2 c8 d8 f4 | % 23
  f2\! f8 ees8 g4 \breathe | % 24
  \break
  \mark \default bes4\f g4 aes4 g4 | % 25
  g4 bes4 c'2 \breathe | % 26
  c'2 c'2 | % 27
  bes1 \breathe | % 28
  bes2\> c'2 | % 29
  c'2 aes2 \breathe | % 30
  bes4^\markup { \italic "rit." } g4 ees2 | % 31
  ees1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key aes \major \tempo "Allegro" 4 = 100 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default c8-.\mp aes,8-. bes,4-. aes,2 | % 9
  bes,4. c8-. des2 | % 10
  des8-. c8-. bes,8-. aes,8-. g,2 \breathe | % 11
  g,2 bes,2 | % 12
  aes,4-.\< f,8-. aes,4-. aes,8-. bes,4-. | % 13
  bes,4-. c2. \breathe | % 14
  des4-. c8-. bes,8-. c4-. bes,4-. | % 15
  bes,4.\! des8-. c2 | % 16
  \break
  \mark \default c8-.\mf aes,8-. bes,4-. aes,2 \breathe | % 17
  bes,4. c8-. des2 | % 18
  des8-. c8-. bes,8-. aes,8-. g,2 | % 19
  g,2 bes,2 \breathe | % 20
  aes,4-.\< f,8-. aes,4-. aes,8-. bes,4-. | % 21
  bes,4-. c2. | % 22
  des4-. c8-. bes,8-. c4-. bes,4-. \breathe | % 23
  bes,4.\! des8-. c2 | % 24
  \break
  \mark \default c8-.\f aes,8-. bes,4-. aes,2 | % 25
  bes,4. c8-. des2 \breathe | % 26
  des8-. c8-. bes,8-. aes,8-. g,2 | % 27
  g,2 bes,2 | % 28
  aes,2\> \breathe g,4-. aes,4-. | % 29
  aes,4-. bes,4-. aes,4. bes,8-. | % 30
  bes,8-.^\markup { \italic "rit." } aes,4-. g,4-. g,4-. aes,8-. | % 31
  aes,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Moderato" 4 = 64 \mark \default r4 a2--\p a4-- | % 1
  r4 g2-- g4-- | % 2
  r4 a2-- a4-- | % 3
  r4 f2-- f4-- | % 4
  r4 f2-- f4-- | % 5
  r4 c'2-- c'4-- | % 6
  r4 a2-- a4-- | % 7
  r4 a2-- a4-- | % 8
  \break
  \key f \major \mark \default R1*4/4 | % 9
  R1*4/4 | % 10
  R1*4/4 | % 11
  R1*4/4 | % 12
  R1*4/4 | % 13
  R1*4/4 | % 14
  R1*4/4 | % 15
  R1*4/4 | % 16
  \break
  \key d \minor \mark \default a4\f a4 a4 a4 | % 17
  e1-- \breathe | % 18
  f2-- f4 f4 | % 19
  g4 bes4 bes2-- \breathe | % 20
  a2--\< a4 a4 | % 21
  bes2-- f4 f4 \breathe | % 22
  g4 g4 g2-- | % 23
  e2--\! e4 e4 \breathe | % 24
  \break
  \mark \default e4\mf e4 e4 e4 | % 25
  a1-- \breathe | % 26
  bes2-- bes4 bes4 | % 27
  e4 g4 g2-- \breathe | % 28
  f2--\> f4 f4 | % 29
  bes4 bes4 bes4 g4 \breathe | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 51" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  This piece uses sixteenth notes: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key f \major \tempo "Jig tempo" 4. = 60 \mark \default R1*6/8 | % 1
  R1*6/8 | % 2
  R1*6/8 | % 3
  R1*6/8 | % 4
  R1*6/8 | % 5
  R1*6/8 | % 6
  R1*6/8 | % 7
  R1*6/8 | % 8
  \break
  \key c \major \mark \default e4\mp e4 g4 | % 9
  e4 e4 e4 | % 10
  a4 f4 f4 | % 11
  a4 a4 a4 \breathe | % 12
  g4\< g4 g4 | % 13
  e4 a4 a4 | % 14
  f4 f4 a4 | % 15
  e4\! e4 e4 \breathe | % 16
  \break
  \key f \major \mark \default e4\f e4 g4 | % 17
  a4 a4 a4 | % 18
  g4 g4 e4 | % 19
  e4 e4 e4 \breathe | % 20
  bes4\< bes4 g4 | % 21
  bes4 bes4 bes4 | % 22
  bes4 bes4 g4 | % 23
  e4\! e4 e4 \breathe | % 24
  \break
  \mark \default f4\mf bes4 bes4 | % 25
  g4 g4 g4 | % 26
  e4 e4 g4 | % 27
  a4 a4 a4 \breathe | % 28
  bes4\> bes4 bes4 | % 29
  g4 g4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e4 | % 31
  a4\!\mp a4 a4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Easy swing" 4 = 124 \mark \default r4 g4-.\mf r4 g4-. | % 1
  f4.-- f8-. r2 | % 2
  r4 f4-. r4 f4-. | % 3
  ees4.-- ees8-. r2 | % 4
  r4 d4-. r4 d4-. | % 5
  d4.-- d8-. r2 | % 6
  r4 d4-. r4 d4-. | % 7
  d4.-- d8-. r2 | % 8
  \break
  \mark \default g2--\mp g2-- | % 9
  ees1-- | % 10
  f2-- f4 f4 | % 11
  f4 f4 f2-- \breathe | % 12
  g1--\< | % 13
  g2-- g4 g4 | % 14
  g4 ees4 ees2-- | % 15
  fis2--\! fis4 fis4 | % 16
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
  \mark \default g4\mf g4 g4 g4 | % 25
  g4 g4 g2-- | % 26
  fis2-- fis4 fis4 | % 27
  fis4 fis4 fis4 fis4 | % 28
  g1--\> \breathe | % 29
  a2-- f4 f4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- | % 31
  bes2--\!\mp bes4 bes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Moderato" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 e4-.\mp r4 e4-. | % 9
  r4 f4-. r4 f4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 f4-. r4 f4-. | % 14
  r4 e4-. r4 e4-. | % 15
  r4 e4-.\! r4 e4-. | % 16
  \break
  \mark \default a,8\mf g,8 f,4 e,2 | % 17
  f,2 a,4 b,4 \breathe | % 18
  b,4. a,8 c2 | % 19
  c8 a,4 f,4 a,4 f,8 | % 20
  f,4\< e,8 f,8 g,4 a,4 \breathe | % 21
  a,4 c4 c4 d8 c8 | % 22
  b,4 d4 c8 b,8 b,4 | % 23
  b,8\! a,4 c8 b,2 \breathe | % 24
  \break
  \mark \default e2\f e2 | % 25
  f2 e4 g4 | % 26
  g1 \breathe | % 27
  g2 a2 | % 28
  a1\> | % 29
  a2 \breathe g2 | % 30
  gis2^\markup { \italic "rit." } a4 b4 | % 31
  a1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key ees \major \tempo "Allegretto" 4 = 86 \mark \default R1*2/4 | % 1
  R1*2/4 | % 2
  R1*2/4 | % 3
  R1*2/4 | % 4
  R1*2/4 | % 5
  R1*2/4 | % 6
  R1*2/4 | % 7
  R1*2/4 | % 8
  \break
  \key bes \major \mark \default f4\mp f4 | % 9
  f4 f4 | % 10
  g4 g4 | % 11
  bes4 bes4 | % 12
  bes4\< bes4 | % 13
  bes4 g4 \breathe | % 14
  bes4 g4 | % 15
  f4\! f4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 92 \mark \default g4\mf g4 | % 17
  bes4 bes4 | % 18
  bes4 bes4 | % 19
  g4 g4 \breathe | % 20
  g4\< ees4 | % 21
  ees4 ees4 | % 22
  aes4 aes4 | % 23
  f4\! f4 | % 24
  \break
  \mark \default ees4\f ees4 | % 25
  aes4 aes4 \breathe | % 26
  f4 f4 | % 27
  ees4 ees4 | % 28
  ees4\> aes4 | % 29
  f4 f4 | % 30
  f4^\markup { \italic "rit." } f4 | % 31
  g4\!\mp g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Allegro" 4 = 82 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default aes,8-.\mp bes,4-. c8-. des2 | % 9
  des4-. c4-. bes,4. c8-. | % 10
  bes,2 c8-. c8-. des4-. \breathe | % 11
  des4-. c4-. ees2 | % 12
  aes,4-.\< bes,4-. des2 | % 13
  des2 f8-. ees8-. des4-. \breathe | % 14
  ees2. des4-. | % 15
  des2\! c4. bes,8-. | % 16
  \break
  \mark \default aes,8-.\mf bes,4-. c8-. des2 \breathe | % 17
  des4-. c4-. bes,4. c8-. | % 18
  bes,2 c8-. c8-. des4-. | % 19
  des4-. c4-. ees2 \breathe | % 20
  aes,4-.\< bes,4-. des2 | % 21
  des2 f8-. ees8-. des4-. | % 22
  ees2. \breathe des4-. | % 23
  des2\! c4. bes,8-. | % 24
  \break
  \mark \default aes,8-.\f bes,4-. c8-. des2 | % 25
  des4-. c4-. bes,4. c8-. \breathe | % 26
  bes,2 c8-. c8-. des4-. | % 27
  des4-. c4-. ees2 | % 28
  ees4.\> g8-. f2 \breathe | % 29
  f2 g2 | % 30
  g4-.^\markup { \italic "rit." } g8-. ees8-. g4-. aes4-. | % 31
  aes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \minor \tempo "Moderato" 4 = 60 \mark \default r4 a2--\p a4-- | % 1
  r4 bes2-- bes4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 f2-- f4-- | % 4
  r4 f2-- f4-- | % 5
  r4 g2-- g4-- | % 6
  r4 e2-- e4-- | % 7
  r4 f2-- f4-- | % 8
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
  \tempo "Più mosso" 4 = 64 \mark \default f4\f f4 f4 f4 | % 17
  e1-- \breathe | % 18
  a2-- a4 a4 | % 19
  g4 bes4 g2-- \breathe | % 20
  f2--\< a4 a4 | % 21
  a2-- a4 a4 \breathe | % 22
  g4 bes4 bes2-- | % 23
  e2--\! e4 e4 \breathe | % 24
  \break
  \mark \default e4\mf e4 e4 e4 | % 25
  a1-- \breathe | % 26
  f2-- f4 f4 | % 27
  e4 g4 e2-- \breathe | % 28
  f2--\> f4 f4 | % 29
  bes4 g4 g4 g4 \breathe | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 57" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "March" 4 = 114 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \key f \major \mark \default f4\f f4 f4 f4 | % 9
  f4 f4 f2-- | % 10
  bes2-- bes4 g4 | % 11
  a4 a4 e4 e4 \breathe | % 12
  f2--\< f4 f4 | % 13
  f4 f4 f4 bes4 | % 14
  bes4 bes4 bes2-- | % 15
  a2--\! a4 a4 \breathe | % 16
  \break
  \key bes \major \mark \default f4 f4 f4 f4 | % 17
  a4 a4 a2-- | % 18
  bes2-- bes4 bes4 | % 19
  f4 f4 f4 f4 \breathe | % 20
  ees2--\< ees4 ees4 | % 21
  f4 f4 f4 f4 | % 22
  ees4 ees4 ees2-- | % 23
  a2--\! a4 a4 \breathe | % 24
  \break
  \mark \default a4\ff a4 a4 a4 | % 25
  g4 g4 g2-- | % 26
  f2-- f4 f4 | % 27
  a4 a4 a4 a4 \breathe | % 28
  bes2--\> bes4 g4 | % 29
  g4 g4 g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \major \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default e2.--\mp | % 9
  g2.-- | % 10
  e2.-- \breathe | % 11
  g2.-- | % 12
  f2.--\< | % 13
  e2.-- \breathe | % 14
  f2.-- | % 15
  d2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default g,2\mf \breathe a,8 b,8 | % 17
  b,4 b,8 d8 c4 | % 18
  c2 a,4 | % 19
  g,8 b,4 b,4 c8 \breathe | % 20
  c2.\< | % 21
  c2. | % 22
  c4 e4 e4 \breathe | % 23
  d2.\! | % 24
  \break
  \mark \default g,2.\f | % 25
  g,2. \breathe | % 26
  a,2 g,4 | % 27
  g,4 b,4 d4 | % 28
  c2.\> \breathe | % 29
  c2. | % 30
  d2^\markup { \italic "rit." } c4 | % 31
  c2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 80 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c4-.\mp bes,4-. g,4-. aes,4-. | % 9
  aes,2 c4-. d4-. | % 10
  d4-. c4-. bes,4-. c8-. bes,8-. \breathe | % 11
  b,2 aes,8-. g,8-. f,4-. | % 12
  c4-.\< bes,8-. aes,8-. bes,4-. c4-. | % 13
  c8-. bes,8-. c4-. d2 \breathe | % 14
  d2. c4-. | % 15
  b,4-.\! aes,8-. b,4-. b,4. | % 16
  \break
  \mark \default c4-.\mf bes,4-. g,4-. aes,4-. \breathe | % 17
  aes,2 c4-. d4-. | % 18
  d4-. c4-. bes,4-. c8-. bes,8-. | % 19
  b,2 \breathe aes,8-. g,8-. f,4-. | % 20
  c4-.\< bes,8-. aes,8-. bes,4-. c4-. | % 21
  c8-. bes,8-. c4-. d2 \breathe | % 22
  d2. c4-. | % 23
  b,4-.\! aes,8-. b,4-. b,4. | % 24
  \break
  \mark \default c4-.\f bes,4-. g,4-. aes,4-. \breathe | % 25
  aes,2 c4-. d4-. | % 26
  d4-. c4-. bes,4-. c8-. bes,8-. | % 27
  b,2 \breathe aes,8-. g,8-. f,4-. | % 28
  g,4-.\> f,4-. f,2 | % 29
  f,2 f,4. f,8-. \breathe | % 30
  g,8-.^\markup { \italic "rit." } aes,4-. b,8-. c2 | % 31
  c1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Medium swing" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key aes \major \mark \default ees2--\mp ees2-- | % 9
  f4 f4 f2-- | % 10
  g2-- g4 g4 | % 11
  aes4 aes4 aes4 aes4 \breathe | % 12
  aes1--\< | % 13
  f2-- f4 f4 | % 14
  aes4 f4 f2-- | % 15
  ees2--\! \breathe ees4 ees4 | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 114 \mark \default f2--\f f2-- | % 17
  g4 g4 e2-- | % 18
  aes2-- aes4 aes4 | % 19
  bes4 bes4 g4 g4 \breathe | % 20
  f1--\< | % 21
  f4 f4 aes4 aes4 | % 22
  bes4 bes4 f2-- | % 23
  e2--\! e4 e4 \breathe | % 24
  \break
  \mark \default f4\mf f4 f4 f4 | % 25
  f4 f4 f2-- | % 26
  e2-- e4 e4 | % 27
  e4 e4 e4 e4 \breathe | % 28
  f1--\> | % 29
  g2-- bes4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  aes2--\!\mp aes4 aes4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 61" opus = "The dotted rhythms bounce: play the short note short and light.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key aes \major \tempo "Allegro" 4. = 70 \mark \default r8 ees8-.\mf ees8-. r8 ees8-. ees8-. | % 1
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 2
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 3
  r8 des8-. des8-. r8 des8-. des8-. | % 4
  r8 f8-. f8-. r8 f8-. f8-. | % 5
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 6
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 7
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 8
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
  \mark \default f4\f f4 aes4 | % 17
  bes4 bes4 g4 | % 18
  aes4 aes4 ees4 | % 19
  f4 f4 f4 | % 20
  g4\< g4 g4 \breathe | % 21
  f4 f4 aes4 | % 22
  bes4 f4 f4 | % 23
  g4\! g4 g4 | % 24
  \break
  \mark \default ees4\mf ees4 g4 | % 25
  aes4 aes4 f4 \breathe | % 26
  f4 f4 aes4 | % 27
  bes4 bes4 g4 | % 28
  aes4\> f4 f4 | % 29
  f4 bes4 f4 | % 30
  g4^\markup { \italic "rit." } g4 g4 \breathe | % 31
  ees4\!\mp ees4 ees4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \minor \tempo "Tempo di valse" 4 = 108 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ees4\mf ees4 ees4 | % 9
  g4 g4 g4 | % 10
  g4 g4 g4 | % 11
  g4 g4 g4 | % 12
  g4\< g4 g4 \breathe | % 13
  aes4 aes4 aes4 | % 14
  g4 g4 g4 | % 15
  g4\! g4 g4 | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default g4\f g4 g4 | % 17
  aes4 aes4 aes4 \breathe | % 18
  g4 g4 g4 | % 19
  ees4 ees4 ees4 | % 20
  f4\< f4 bes4 | % 21
  g4 g4 g4 | % 22
  f4 f4 f4 \breathe | % 23
  g4\! g4 g4 | % 24
  \break
  \mark \default g4\mf g4 g4 | % 25
  g4 g4 g4 | % 26
  g4 g4 g4 | % 27
  aes4 aes4 aes4 \breathe | % 28
  f4\> f4 f4 | % 29
  aes4 aes4 aes4 | % 30
  g4^\markup { \italic "rit." } g4 g4 | % 31
  g4\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default f2.--\mp | % 9
  g2.-- | % 10
  g2.-- \breathe | % 11
  f2.-- | % 12
  f2.--\< | % 13
  g2.-- \breathe | % 14
  g2.-- | % 15
  a2.--\! | % 16
  \break
  \mark \default f,4\mf g,8 f,4 f,8 \breathe | % 17
  g,2. | % 18
  g,4 f,4 a,4 | % 19
  a,4. f,8 a,4 \breathe | % 20
  bes,4\< g,8 a,8 c4 | % 21
  bes,8 a,16 c16 ees4 c4 | % 22
  bes,8. c16 d4 c4 \breathe | % 23
  c8.\! bes,16 g,4 bes,4 | % 24
  \break
  \mark \default bes,4\f g,2 | % 25
  g,4 bes,4 a,4 \breathe | % 26
  bes,2. | % 27
  a,4 bes,2 | % 28
  bes,4\> d2 \breathe | % 29
  d4 c4 bes,4 | % 30
  a,4^\markup { \italic "rit." } bes,4 bes,4 | % 31
  bes,2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Bossa nova" 4 = 104 \mark \default r8 g8-.\mf r8 g8-. r8 g8-. r8 g8-. | % 1
  r8 g8-. r8 g8-. r4 g4-. | % 2
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 3
  r8 g8-. r8 g8-. r4 g4-. | % 4
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 5
  r8 g8-. r8 g8-. r4 g4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 g8-. r8 g8-. r4 g4-. | % 8
  \break
  \key g \major \mark \default g2--\mp g2-- | % 9
  fis4 fis4 fis2-- | % 10
  e2-- e4 e4 | % 11
  g4 g4 g4 e4 \breathe | % 12
  g1--\< | % 13
  g2-- g4 e4 | % 14
  g4 g4 g2-- | % 15
  g2--\! \breathe g4 g4 | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 112 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default a2--\f a2-- | % 25
  a4 a4 a2-- | % 26
  g2-- g4 g4 | % 27
  g4 g4 g4 e4 \breathe | % 28
  f1--\> | % 29
  a2-- a4 a4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \minor \tempo "Allegretto" 4 = 98 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default d2\mp d2 | % 9
  c8-. bes,4-. d8-. ees2 | % 10
  ees2. c4-. | % 11
  d4-. c2. \breathe | % 12
  d8-.\< c16-. a,16-. c4-. bes,2 | % 13
  c2 d2 | % 14
  ees2 d2 | % 15
  d2.\! \breathe ees4-. | % 16
  \break
  \mark \default d2\mf d2 | % 17
  c8-. bes,4-. d8-. ees2 | % 18
  ees2. c4-. \breathe | % 19
  d4-. c2. | % 20
  d8-.\< c16-. a,16-. c4-. bes,2 | % 21
  c2 d2 | % 22
  ees2 \breathe d2 | % 23
  d2.\! ees4-. | % 24
  \break
  \mark \default d2\f d2 | % 25
  c8-. bes,4-. d8-. ees2 \breathe | % 26
  ees2. c4-. | % 27
  d4-. c2. | % 28
  d4-.\> c8-. bes,4-. c8-. d4-. | % 29
  ees2 \breathe f4-. d4-. | % 30
  d4.^\markup { \italic "rit." } ees8-. ees4-. g4-. | % 31
  g1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Medium swing" 4 = 124 \mark \default r4 e4-.\mf r4 e4-. | % 1
  e4.-- e8-. r2 | % 2
  r4 e4-. r4 e4-. | % 3
  f4.-- f8-. r2 | % 4
  r4 e4-. r4 e4-. | % 5
  e4.-- e8-. r2 | % 6
  r4 e4-. r4 e4-. | % 7
  e4.-- e8-. r2 | % 8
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
  \tempo "Più mosso" 4 = 133 \mark \default e2--\f e2-- | % 17
  g1-- | % 18
  e2-- g4 g4 | % 19
  g4 g4 g2-- | % 20
  g1--\< \breathe | % 21
  a2-- a4 a4 | % 22
  a4 f4 f2-- | % 23
  gis2--\! gis4 gis4 | % 24
  \break
  \mark \default e2--\mf a2-- | % 25
  a4 a4 a2-- \breathe | % 26
  e2-- e4 e4 | % 27
  g4 g4 g4 g4 | % 28
  a1--\> | % 29
  g2-- g4 g4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- \breathe | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 67" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key f \major \tempo "Alla marcia" 4 = 100 \mark \default r8 a8-.\mf r8 a8-. | % 1
  r8 a8-. r8 a8-. | % 2
  r8 g8-. r8 g8-. | % 3
  r8 f8-. r8 f8-. | % 4
  r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. | % 6
  r8 e8-. r8 e8-. | % 7
  r8 f8-. r8 f8-. | % 8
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
  \key f \major \mark \default f4\f f4 | % 17
  a4 a4 | % 18
  e4 g4 | % 19
  f4 f4 | % 20
  g4\< e4 | % 21
  a4 a4 | % 22
  bes4 bes4 \breathe | % 23
  e4\! e4 | % 24
  \break
  \mark \default e4\ff e4 | % 25
  g4 g4 | % 26
  f4 f4 | % 27
  a4 a4 | % 28
  bes4\> bes4 | % 29
  g4 g4 \breathe | % 30
  e4^\markup { \italic "rit." } e4 | % 31
  a4\!\mp a4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \major \tempo "Moderato" 4 = 64 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 d4-.\mp r4 d4-. | % 9
  r4 e4-. r4 e4-. | % 10
  r4 e4-. r4 e4-. | % 11
  r4 fis4-. r4 fis4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 fis4-.\! r4 fis4-. | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default g,2\mf g,2 | % 17
  g,8 a,4 b,8 c2 \breathe | % 18
  b,4 c4 a,2 | % 19
  a,2. c4 | % 20
  d2\< \breathe e8 fis8 e4 | % 21
  e4 d8 c4 b,8 c4 | % 22
  c16 b,16 c8 a,4 fis,2 \breathe | % 23
  fis,4\! g,8 fis,16 a,16 a,2 | % 24
  \break
  \mark \default d2\f c4 a,4 | % 25
  g,4 b,4 c4 d4 \breathe | % 26
  e2 c2 | % 27
  d1 | % 28
  d4\> c4 b,2 \breathe | % 29
  c4 b,4 d4 d4 | % 30
  d2^\markup { \italic "rit." } e4 g4 | % 31
  g1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \minor \tempo "Moderato" 4 = 100 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default b,4-.\mp a,4-. b,2 | % 9
  a,4-. g,4-. e,2 | % 10
  fis,8-. g,4-. a,8-. b,2 | % 11
  b,8-. a,8-. b,4-. dis2 \breathe | % 12
  e,4-.\< e,4-. e,4-. g,8-. a,8-. | % 13
  a,16-. b,16-. c8-. a,4-. g,2 | % 14
  fis,4-. g,4-. e,8-. e,16-. e,16-. fis,4-. | % 15
  fis,2.\! \breathe a,4-. | % 16
  \break
  \mark \default b,4-.\mf a,4-. b,2 | % 17
  a,4-. g,4-. e,2 | % 18
  fis,8-. g,4-. a,8-. b,2 \breathe | % 19
  b,8-. a,8-. b,4-. dis2 | % 20
  e,4-.\< e,4-. e,4-. g,8-. a,8-. | % 21
  a,16-. b,16-. c8-. a,4-. g,2 | % 22
  fis,4-. g,4-. e,8-. e,16-. e,16-. fis,4-. \breathe | % 23
  fis,2.\! a,4-. | % 24
  \break
  \mark \default b,4-.\f a,4-. b,2 | % 25
  a,4-. g,4-. e,2 | % 26
  fis,8-. g,4-. a,8-. b,2 \breathe | % 27
  b,8-. a,8-. b,4-. dis2 | % 28
  e8-.\> c4-. b,8-. d2 | % 29
  c4-. b,4-. a,8.-. g,16-. b,4-. | % 30
  b,8-.^\markup { \italic "rit." } c8-. e4-. fis2 \breathe | % 31
  e1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Moderato waltz" 4 = 116 \mark \default r4 g4-.\mp g4-. | % 1
  r4 g4-. g4-. | % 2
  r4 aes4-. aes4-. | % 3
  r4 f4-. f4-. | % 4
  r4 g4-. g4-. | % 5
  r4 g4-. g4-. | % 6
  r4 bes4-. bes4-. | % 7
  r4 bes4-. bes4-. | % 8
  \break
  \key bes \major \mark \default f4\mf f4 bes4 | % 9
  g4 g4 bes4 | % 10
  g4 g4 g4 | % 11
  f4 f4 a4 | % 12
  bes4\< bes4 bes4 \breathe | % 13
  g4 g4 g4 | % 14
  f4 f4 f4 | % 15
  f4\! f4 f4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 125 \mark \default R1*3/4 | % 17
  R1*3/4 | % 18
  R1*3/4 | % 19
  R1*3/4 | % 20
  R1*3/4 | % 21
  R1*3/4 | % 22
  R1*3/4 | % 23
  R1*3/4 | % 24
  \break
  \mark \default aes4 aes4 aes4 | % 25
  f4 f4 aes4 | % 26
  ees4 ees4 ees4 | % 27
  g4 g4 bes4 | % 28
  aes4\> aes4 aes4 | % 29
  f4 f4 aes4 \breathe | % 30
  f4^\markup { \italic "rit." } f4 f4 | % 31
  g4\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 71" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \major \tempo "Rhumba" 4 = 102 \mark \default r8 g8-.\mf r8 g8-. r8 g8-. r8 g8-. | % 1
  r8 g8-. r8 g8-. r4 g4-. | % 2
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 3
  r8 g8-. r8 g8-. r4 g4-. | % 4
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 5
  r8 a8-. r8 a8-. r4 a4-. | % 6
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 7
  r8 b8-. r8 b8-. r4 b4-. | % 8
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
  \mark \default g2-- g2-- | % 17
  e1-- | % 18
  fis2-- fis4 fis4 | % 19
  g4 g4 e2-- \breathe | % 20
  a1--\< | % 21
  g2-- g4 g4 | % 22
  g4 g4 g2-- | % 23
  fis2--\! \breathe fis4 fis4 | % 24
  \break
  \mark \default g2--\f g2-- | % 25
  g4 g4 g2-- | % 26
  e2-- e4 a4 \breathe | % 27
  a4 a4 e4 e4 | % 28
  g1--\> | % 29
  a2-- a4 e4 | % 30
  fis4^\markup { \italic "rit." } fis4 fis2-- \breathe | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Driving rock" 4 = 126 \mark \default r4 e4->\mf r4 e4-> | % 1
  r4 e4-> r4 e4-> | % 2
  r4 fis4-> r4 fis4-> | % 3
  r4 fis4-> r4 fis8-> fis8-> | % 4
  r4 e4-> r4 e4-> | % 5
  r4 e4-> r4 e4-> | % 6
  r4 fis4-> r4 fis4-> | % 7
  r4 g4-> r4 g8-> g8-> | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 126 \mark \default R1*3/4 | % 9
  R1*3/4 | % 10
  R1*3/4 | % 11
  R1*3/4 | % 12
  R1*3/4 | % 13
  R1*3/4 | % 14
  R1*3/4 | % 15
  R1*3/4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 136 \mark \default e4\f e4 g4 g4 | % 17
  e4 e4 e2-- | % 18
  dis2-- fis4 fis4 | % 19
  g4 g4 g4 g4 | % 20
  fis2--\< \breathe a4 a4 | % 21
  g4 g4 g4 g4 | % 22
  a4 a4 e2-- | % 23
  dis2--\! dis4 dis4 | % 24
  \break
  \mark \default e4\ff e4 e4 e4 \breathe | % 25
  g4 g4 g2-- | % 26
  a2-- a4 a4 | % 27
  e4 e4 e4 e4 | % 28
  e2--\> g4 g4 | % 29
  fis4 fis4 a4 a4 \breathe | % 30
  dis4^\markup { \italic "rit." } dis4 dis2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Andante" 4 = 62 \mark \default R1*4/4 | % 1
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
  r4 d4-. r4 d4-. | % 11
  r4 d4-. r4 d4-. | % 12
  r4 bes,4-.\< r4 bes,4-. | % 13
  r4 bes,4-. r4 bes,4-. | % 14
  r4 bes,4-. r4 bes,4-. | % 15
  r4 a,4-.\! r4 a,4-. | % 16
  \break
  \mark \default d8.\mf c16 d4 bes,2 | % 17
  a,2 c8 d8 c4 \breathe | % 18
  d2 d2 | % 19
  d8 f16 ees16 f4 ees2 \breathe | % 20
  ees2.\< d4 | % 21
  d4 c8. d16 bes,2 \breathe | % 22
  bes,2. a,4 | % 23
  a,8.\! bes,16 c4 c2 \breathe | % 24
  \break
  \mark \default f1\f | % 25
  f2 g2 \breathe | % 26
  g1 | % 27
  a2 bes2 \breathe | % 28
  bes4\> a4 bes2 | % 29
  bes2 c'2 \breathe | % 30
  c'2^\markup { \italic "rit." } bes4 bes4 | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Tempo di marcia" 4 = 112 \mark \default r4 e4-.\mf r4 e4-. | % 1
  r4 e4-. r4 e4-. | % 2
  r4 a4-. r4 a4-. | % 3
  r4 a4-. r4 a4-. | % 4
  r4 g4-. r4 g4-. | % 5
  r4 g4-. r4 g4-. | % 6
  r4 g4-. r4 g4-. | % 7
  r4 g4-. r4 g4-. | % 8
  \break
  \key g \major \mark \default g4\f g4 g4 g4 | % 9
  fis1-- | % 10
  e2-- e4 e4 | % 11
  g4 g4 e2-- \breathe | % 12
  g2--\< g4 g4 | % 13
  g4 g4 g4 g4 | % 14
  g4 g4 e2-- | % 15
  g2--\! g4 g4 | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 120 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default e4\ff e4 e4 g4 | % 25
  e4 e4 e2-- | % 26
  a2-- a4 a4 | % 27
  a4 a4 a4 a4 \breathe | % 28
  f2--\> f4 f4 | % 29
  a4 a4 a4 a4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default bes,16-.\mp c16-. d8-. c4-. a,2 | % 9
  g,4. f,8-. f,2 | % 10
  f,16-. g,16-. bes,8-. d4-. d2 \breathe | % 11
  d2. ees4-. | % 12
  bes,8.-.\< d16-. ees4-. c2 | % 13
  c8-. ees8-. ees4-. f2 \breathe | % 14
  f2 f4-. ees4-. | % 15
  d2\! bes,8-. d8-. c4-. | % 16
  \break
  \mark \default bes,16-.\mf c16-. d8-. c4-. a,2 \breathe | % 17
  g,4. f,8-. f,2 | % 18
  f,16-. g,16-. bes,8-. d4-. d2 | % 19
  d2. \breathe ees4-. | % 20
  bes,8.-.\< d16-. ees4-. c2 | % 21
  c8-. ees8-. ees4-. f2 | % 22
  f2 f4-. ees4-. \breathe | % 23
  d2\! bes,8-. d8-. c4-. | % 24
  \break
  \mark \default bes,16-.\f c16-. d8-. c4-. a,2 | % 25
  g,4. f,8-. f,2 \breathe | % 26
  f,16-. g,16-. bes,8-. d4-. d2 | % 27
  d2. ees4-. | % 28
  d8.-.\> ees16-. f4-. ees2 \breathe | % 29
  ees2 f4-. a4-. | % 30
  a16-.^\markup { \italic "rit." } a16-. g8-. a4-. g2 | % 31
  g1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \minor \tempo "Moderato waltz" 4 = 116 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default gis4\mf gis4 gis4 | % 9
  e4 e4 e4 | % 10
  f4 a4 a4 | % 11
  e4 e4 e4 | % 12
  e4\< e4 e4 \breathe | % 13
  a4 a4 f4 | % 14
  a4 f4 f4 | % 15
  gis4\! gis4 gis4 | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default e4\f e4 e4 | % 17
  g4 g4 g4 \breathe | % 18
  e4 e4 g4 | % 19
  f4 f4 f4 | % 20
  gis4\< gis4 gis4 | % 21
  a4 a4 a4 | % 22
  a4 f4 f4 | % 23
  gis4\! gis4 gis4 \breathe | % 24
  \break
  \mark \default g4\mf g4 g4 | % 25
  e4 e4 e4 | % 26
  e4 e4 e4 | % 27
  gis4 gis4 gis4 | % 28
  a4\> a4 f4 | % 29
  f4 a4 a4 \breathe | % 30
  gis4^\markup { \italic "rit." } gis4 gis4 | % 31
  e4\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 77" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ees \major \tempo "Moderato" 2 = 52 \mark \default g8\f g4. g2 | % 1
  g2 g2 | % 2
  ees8 ees4. ees2 | % 3
  ees2 \breathe ees2 | % 4
  ees8 ees4. ees2 | % 5
  f2 f2 | % 6
  f8 f4. f2 \breathe | % 7
  g1 | % 8
  \break
  \key bes \major \mark \default R1*2/2 | % 9
  R1*2/2 | % 10
  R1*2/2 | % 11
  R1*2/2 | % 12
  R1*2/2 | % 13
  R1*2/2 | % 14
  R1*2/2 | % 15
  R1*2/2 | % 16
  \break
  \key ees \major \mark \default ees2-- g2-- | % 17
  f4 f4 f2-- | % 18
  f2-- f4 f4 | % 19
  f4 f4 f4 f4 \breathe | % 20
  f1--\< | % 21
  f4 f4 aes4 aes4 | % 22
  aes4 aes4 f2-- | % 23
  f2--\! \breathe f4 f4 | % 24
  \break
  \mark \default ees2--\ff ees2-- | % 25
  g4 g4 g2-- | % 26
  aes2-- aes4 aes4 \breathe | % 27
  ees4 ees4 ees4 ees4 | % 28
  ees1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- \breathe | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key aes \major \tempo "Adagio" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ees2.--\mp | % 9
  f2.-- | % 10
  f2.-- \breathe | % 11
  ees2.-- | % 12
  ees2.--\< | % 13
  f2.-- \breathe | % 14
  f2.-- | % 15
  g2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default aes,4\mf f,8 f,4 aes,8 \breathe | % 17
  aes,8 f,4 f,4 f,8 | % 18
  f,2. | % 19
  g,2. \breathe | % 20
  aes,4\< bes,4. c8 | % 21
  des4. c8 des4 | % 22
  des4 des2 \breathe | % 23
  ees4\! c2 | % 24
  \break
  \mark \default ees2.\f | % 25
  f2. \breathe | % 26
  f2. | % 27
  ees2. | % 28
  ees2\> \breathe ees4 | % 29
  f4 f4 g4 | % 30
  g4^\markup { \italic "rit." } aes2 | % 31
  aes2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 90 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default c4-.\mp bes,4-. aes,8-. c16-. bes,16-. c4-. | % 9
  c8-. d4-. ees8-. d2 | % 10
  c8-. bes,4-. aes,8-. g,2 \breathe | % 11
  g,4-. aes,4-. b,4-. d4-. | % 12
  g,8.-.\< aes,16-. c4-. c2 | % 13
  c2 bes,4. c8-. \breathe | % 14
  c2 d2 | % 15
  d2\! c4. b,8-. | % 16
  \break
  \mark \default c4-.\mf bes,4-. aes,8-. c16-. bes,16-. c4-. \breathe | % 17
  c8-. d4-. ees8-. d2 | % 18
  c8-. bes,4-. aes,8-. g,2 | % 19
  g,4-. aes,4-. b,4-. d4-. \breathe | % 20
  g,8.-.\< aes,16-. c4-. c2 | % 21
  c2 bes,4. c8-. | % 22
  c2 d2 \breathe | % 23
  d2\! c4. b,8-. | % 24
  \break
  \mark \default c4-.\f bes,4-. aes,8-. c16-. bes,16-. c4-. | % 25
  c8-. d4-. ees8-. d2 \breathe | % 26
  c8-. bes,4-. aes,8-. g,2 | % 27
  g,4-. aes,4-. b,4-. d4-. | % 28
  c4-.\> aes,4-. c4-. aes,4-. \breathe | % 29
  aes,4-. c4-. bes,8.-. bes,16-. d4-. | % 30
  d8-.^\markup { \italic "rit." } ees4-. d4-. b,4-. c8-. | % 31
  c1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Straight eighths" 4 = 126 \mark \default r4 f4->\mf r4 f4-> | % 1
  r4 f4-> r4 f4-> | % 2
  r4 g4-> r4 g4-> | % 3
  r4 g4-> r4 g8-> g8-> | % 4
  r4 f4-> r4 f4-> | % 5
  r4 e4-> r4 e4-> | % 6
  r4 e4-> r4 e4-> | % 7
  r4 f4-> r4 f8-> f8-> | % 8
  \break
  \key f \major \mark \default e2--\mp e2-- | % 9
  f4 f4 f2-- | % 10
  g2-- bes4 g4 | % 11
  e4 e4 e4 g4 \breathe | % 12
  a1--\< | % 13
  a2-- a4 a4 | % 14
  bes4 bes4 bes2-- | % 15
  a2--\! a4 a4 | % 16
  \break
  \key d \minor \tempo "Più mosso" 4 = 136 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default bes2--\ff g2-- | % 25
  g4 g4 g2-- | % 26
  f2-- a4 a4 | % 27
  a4 a4 a4 e4 | % 28
  f1--\> \breathe | % 29
  bes2-- g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 81" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "March" 4 = 108 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \key ees \major \mark \default ees4\f ees4 ees4 ees4 | % 9
  g1-- | % 10
  f2-- f4 f4 | % 11
  f4 f4 aes2-- \breathe | % 12
  bes2--\< bes4 bes4 | % 13
  ees4 ees4 ees4 ees4 | % 14
  ees4 ees4 ees2-- | % 15
  g2--\! \breathe g4 g4 | % 16
  \break
  \key c \minor \mark \default g4 g4 g4 g4 | % 17
  g1-- | % 18
  g2-- g4 g4 \breathe | % 19
  g4 g4 ees2-- | % 20
  ees2--\< ees4 ees4 | % 21
  aes2-- f4 f4 | % 22
  f4 f4 aes2-- \breathe | % 23
  g2--\! g4 g4 | % 24
  \break
  \mark \default g4\ff g4 g4 ees4 | % 25
  g4 g4 g2-- | % 26
  f2-- \breathe f4 f4 | % 27
  ees4 ees4 ees4 ees4 | % 28
  f2--\> f4 f4 | % 29
  f4 f4 f4 f4 \breathe | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \minor \tempo "Allegro moderato" 4 = 100 \mark \default f4--\mf f2-- f4-- | % 1
  e4-- e2-- e4-- | % 2
  d4-- d2-- d4-- | % 3
  d4-- d2-- \breathe d4-- | % 4
  d4-- d2-- d4-- | % 5
  e4-- e2-- e4-- | % 6
  e4-- e2-- e4-- \breathe | % 7
  f4-- f2-- f4-- | % 8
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
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default f2-- f2-- | % 17
  e4 e4 e2-- | % 18
  a2-- a4 a4 | % 19
  g4 g4 g4 e4 \breathe | % 20
  f1--\< | % 21
  f4 f4 f4 f4 | % 22
  g4 g4 g2-- | % 23
  e2--\! \breathe e4 e4 | % 24
  \break
  \mark \default f4\f f4 f4 f4 | % 25
  f4 f4 f2-- | % 26
  bes2-- g4 g4 \breathe | % 27
  bes4 bes4 bes4 bes4 | % 28
  f1--\> | % 29
  bes2-- g4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- \breathe | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key f \major \tempo "Moderato" 4 = 60 \mark \default R1*3/4 | % 1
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
  a2.-- \breathe | % 11
  g2.-- | % 12
  a2.--\< | % 13
  bes2.-- \breathe | % 14
  bes2.-- | % 15
  g2.--\! | % 16
  \break
  \mark \default a,4\mf g,8 a,4 bes,8 \breathe | % 17
  bes,4 g,4 a,4 | % 18
  a,4 bes,4 d4 | % 19
  e4 d8 e4 d8 \breathe | % 20
  c2\< d4 | % 21
  d4 c8 d8 c4 | % 22
  bes,4. a,8 bes,4 \breathe | % 23
  c8.\! d16 bes,4 d4 | % 24
  \break
  \mark \default c4\f bes,2 | % 25
  bes,4 c4 e4 \breathe | % 26
  f4 e2 | % 27
  e2. | % 28
  f4\> e2 \breathe | % 29
  f2. | % 30
  g2^\markup { \italic "rit." } f4 | % 31
  f2.\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \major \tempo "Maestoso" 2 = 52 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \key a \major \mark \default e4\mp e4 e4 a4 | % 9
  fis1-- | % 10
  fis2-- fis4 fis4 | % 11
  e4 e4 gis2-- \breathe | % 12
  a2--\< a4 a4 | % 13
  fis4 fis4 fis4 fis4 | % 14
  a4 a4 a2-- | % 15
  a2--\! \breathe a4 a4 | % 16
  \break
  \key d \major \tempo "Più mosso" 2 = 56 \mark \default a4\f a4 a4 a4 | % 17
  fis1-- | % 18
  fis2-- fis4 fis4 \breathe | % 19
  e4 e4 e2-- | % 20
  e2--\< e4 e4 | % 21
  e2-- e4 e4 | % 22
  fis4 fis4 fis2-- \breathe | % 23
  e2--\! e4 e4 | % 24
  \break
  \mark \default g4\ff g4 g4 g4 | % 25
  e1-- | % 26
  fis2-- \breathe fis4 fis4 | % 27
  fis4 fis4 a2-- | % 28
  g2--\> g4 g4 | % 29
  e4 e4 e4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- \breathe | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \minor \tempo "Allegro" 4 = 92 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default b,4-.\mp c4-. b,8-. c8-. d4-. | % 9
  d4-. c4-. e8-. d8-. e4-. | % 10
  e4-. d4-. e8-. d16-. b,16-. g,4-. \breathe | % 11
  fis,4-. g,8-. a,4-. g,4. | % 12
  g,8-.\< a,16-. fis,16-. g,4-. fis,2 | % 13
  fis,4-. a,4-. b,4. g,8-. \breathe | % 14
  g,8-. fis,4-. a,8-. b,2 | % 15
  b,8-.\! c8-. b,4-. a,2 | % 16
  \break
  \mark \default b,4-.\mf c4-. b,8-. c8-. d4-. \breathe | % 17
  d4-. c4-. e8-. d8-. e4-. | % 18
  e4-. d4-. e8-. d16-. b,16-. g,4-. | % 19
  fis,4-. g,8-. a,4-. g,4. \breathe | % 20
  g,8-.\< a,16-. fis,16-. g,4-. fis,2 | % 21
  fis,4-. a,4-. b,4. g,8-. | % 22
  g,8-. fis,4-. a,8-. b,2 \breathe | % 23
  b,8-.\! c8-. b,4-. a,2 | % 24
  \break
  \mark \default b,4-.\f c4-. b,8-. c8-. d4-. | % 25
  d4-. c4-. e8-. d8-. e4-. \breathe | % 26
  e4-. d4-. e8-. d16-. b,16-. g,4-. | % 27
  fis,4-. g,8-. a,4-. g,4. | % 28
  g,8-.\> a,16-. g,16-. g,4-. a,2 \breathe | % 29
  a,8.-. b,16-. b,4-. d2 | % 30
  dis4-.^\markup { \italic "rit." } c4-. dis8-. dis8-. e4-. | % 31
  e1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Rhumba" 4 = 114 \mark \default r8 f8-.\mf r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 3
  r8 f8-. r8 f8-. r4 f4-. | % 4
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. r4 f4-. | % 6
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 7
  r8 f8-. r8 f8-. r4 f4-. | % 8
  \break
  \mark \default f4\mp f4 f4 f4 | % 9
  f1-- | % 10
  g2-- g4 g4 | % 11
  ees4 ees4 g2-- \breathe | % 12
  a2--\< a4 a4 | % 13
  bes4 bes4 bes4 g4 | % 14
  ees4 ees4 ees2-- | % 15
  a2--\! a4 a4 | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default R1*4/4 | % 17
  R1*4/4 | % 18
  R1*4/4 | % 19
  R1*4/4 | % 20
  R1*4/4 | % 21
  R1*4/4 | % 22
  R1*4/4 | % 23
  R1*4/4 | % 24
  \break
  \mark \default g4\f g4 g4 bes4 | % 25
  g1-- | % 26
  a2-- a4 a4 | % 27
  bes4 bes4 bes2-- \breathe | % 28
  bes2--\> bes4 g4 | % 29
  g4 g4 g4 g4 | % 30
  a4^\markup { \italic "rit." } a4 a2-- | % 31
  f2--\!\mp f4 f4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 87" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Driving rock" 4 = 112 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key g \major \mark \default fis2--\mp a2-- | % 9
  g1-- | % 10
  e2-- g4 g4 | % 11
  g4 g4 g2-- \breathe | % 12
  g1--\< | % 13
  g2-- e4 e4 | % 14
  g4 e4 e2-- | % 15
  g2--\! g4 g4 \breathe | % 16
  \break
  \key c \major \mark \default e2--\f g2-- | % 17
  a1-- | % 18
  g2-- e4 e4 | % 19
  e4 e4 e2-- \breathe | % 20
  a1--\< | % 21
  g2-- g4 g4 | % 22
  f4 f4 a2-- | % 23
  g2--\! g4 g4 \breathe | % 24
  \break
  \mark \default g2--\ff g2-- | % 25
  g4 g4 g2-- | % 26
  a2-- a4 a4 | % 27
  a4 a4 a4 a4 \breathe | % 28
  f1--\> | % 29
  a2-- a4 a4 | % 30
  g4^\markup { \italic "rit." } g4 g2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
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
  r4 a4-. r4 a4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default g4\mf f4 f4 f4 | % 17
  g2 a2 \breathe | % 18
  a8 g4 f8 a2 | % 19
  bes4 c'4 d'8. c'16 c'4 | % 20
  bes2\< \breathe a4 f4 | % 21
  g2 f2 | % 22
  fis4 fis8 g4 a4. \breathe | % 23
  a4\! bes8. g16 fis2 | % 24
  \break
  \mark \default bes,2\f c2 | % 25
  c4 d4 f2 \breathe | % 26
  f4 g4 f4 ees4 | % 27
  f2 g4 a4 | % 28
  g2\> \breathe a2 | % 29
  g1 | % 30
  fis2^\markup { \italic "rit." } g2 \breathe | % 31
  g1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \minor \tempo "Allegretto" 4 = 86 \mark \default R1*2/2 | % 1
  R1*2/2 | % 2
  R1*2/2 | % 3
  R1*2/2 | % 4
  R1*2/2 | % 5
  R1*2/2 | % 6
  R1*2/2 | % 7
  R1*2/2 | % 8
  \break
  \mark \default d2\mp cis4. a,8-. | % 9
  b,2 cis2 | % 10
  b,8-. cis4-. d8-. fis2 \breathe | % 11
  fis2 g2 | % 12
  b,2\< d2 | % 13
  d4-. b,8-. a,4-. b,4. \breathe | % 14
  b,8-. b,16-. a,16-. b,4-. d2 | % 15
  cis4-.\! b,4-. cis8-. e8-. d4-. | % 16
  \break
  \mark \default d2\mf cis4. a,8-. \breathe | % 17
  b,2 cis2 | % 18
  b,8-. cis4-. d8-. fis2 | % 19
  fis2 g2 \breathe | % 20
  b,2\< d2 | % 21
  d4-. b,8-. a,4-. b,4. | % 22
  b,8-. b,16-. a,16-. b,4-. d2 \breathe | % 23
  cis4-.\! b,4-. cis8-. e8-. d4-. | % 24
  \break
  \mark \default d2\f cis4. a,8-. | % 25
  b,2 cis2 \breathe | % 26
  b,8-. cis4-. d8-. fis2 | % 27
  fis2 g2 | % 28
  fis8.-.\> e16-. d4-. e2 \breathe | % 29
  e8-. g16-. fis16-. g4-. e2 | % 30
  fis4-.^\markup { \italic "rit." } d8-. d16-. cis16-. ais,2 | % 31
  b,1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 106 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \key bes \major \mark \default a2--\mp f2-- | % 9
  ees1-- | % 10
  g2-- bes4 bes4 | % 11
  bes4 bes4 bes2-- \breathe | % 12
  bes1--\< | % 13
  bes2-- g4 g4 | % 14
  bes4 g4 g2-- | % 15
  f2--\! \breathe f4 f4 | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 114 \mark \default g2--\mf bes2-- | % 17
  ees1-- | % 18
  bes2-- g4 g4 | % 19
  g4 g4 g2-- \breathe | % 20
  aes1--\< | % 21
  bes2-- bes4 bes4 | % 22
  aes4 aes4 f2-- | % 23
  f2--\! f4 f4 \breathe | % 24
  \break
  \mark \default f2--\f f2-- | % 25
  ees4 ees4 ees2-- | % 26
  ees2-- ees4 ees4 | % 27
  aes4 aes4 aes4 aes4 \breathe | % 28
  aes1--\> | % 29
  f2-- aes4 aes4 | % 30
  f4^\markup { \italic "rit." } f4 f2-- | % 31
  g2--\!\mp g4 g4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 91" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key e \minor \tempo "Alla marcia" 4 = 106 \mark \default r8 e8-.\mf r8 e8-. | % 1
  r8 e8-. r8 e8-. | % 2
  r8 e8-. r8 e8-. | % 3
  r8 e8-. r8 e8-. | % 4
  r8 dis8-. r8 dis8-. | % 5
  r8 b,8-. r8 b,8-. | % 6
  r8 b,8-. r8 b,8-. | % 7
  r8 b,8-. r8 b,8-. \breathe | % 8
  \break
  \key g \major \mark \default fis4\f fis4 | % 9
  g4 g4 | % 10
  e4 e4 | % 11
  e4 e4 | % 12
  g4\< g4 | % 13
  g4 g4 | % 14
  g4 g4 \breathe | % 15
  g4\! g4 | % 16
  \break
  \key e \minor \mark \default R1*2/4 | % 17
  R1*2/4 | % 18
  R1*2/4 | % 19
  R1*2/4 | % 20
  R1*2/4 | % 21
  R1*2/4 | % 22
  R1*2/4 | % 23
  R1*2/4 | % 24
  \break
  \mark \default e4\ff e4 | % 25
  e4 e4 | % 26
  dis4 dis4 | % 27
  g4 g4 | % 28
  e4\> e4 | % 29
  e4 e4 | % 30
  dis4^\markup { \italic "rit." } dis4 \breathe | % 31
  g4\!\mp g4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Vivace" 4 = 110 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default gis4\mp gis4 gis4 | % 9
  a4 a4 a4 | % 10
  a4 a4 a4 | % 11
  g4 g4 g4 | % 12
  g4\< g4 g4 \breathe | % 13
  a4 a4 a4 | % 14
  a4 a4 a4 | % 15
  gis4\! gis4 gis4 | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default e4\mf e4 e4 e4 | % 17
  e4 e4 g2-- \breathe | % 18
  g2-- g4 g4 | % 19
  gis4 gis4 e4 e4 | % 20
  e2--\< e4 a4 | % 21
  a4 a4 f4 f4 \breathe | % 22
  a4 a4 a2-- | % 23
  gis2--\! gis4 gis4 | % 24
  \break
  \mark \default f4\f f4 f4 f4 | % 25
  a4 a4 a2-- \breathe | % 26
  a2-- a4 a4 | % 27
  e4 e4 gis4 gis4 | % 28
  a2--\> a4 f4 | % 29
  f4 f4 f4 f4 \breathe | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- | % 31
  e2--\!\mp e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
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
  r4 g4-. r4 g4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \mark \default a,4.\mf g,8 e,4 f,4 | % 17
  f,2. \breathe e,4 | % 18
  f,8 g,8 f,4 e,2 | % 19
  e,4 e,4 e,2 \breathe | % 20
  f,2\< a,2 | % 21
  bes,4 g,8 f,16 e,16 e,2 \breathe | % 22
  g,2 a,4. c8 | % 23
  c8\! bes,4 d4 f4 d8 \breathe | % 24
  \break
  \mark \default f,4\f g,4 f,2 | % 25
  f,1 \breathe | % 26
  f,4 f,4 e,4 e,4 | % 27
  e,4 e,4 f,2 \breathe | % 28
  f,4\> a,4 a,2 | % 29
  bes,4 c4 e2 \breathe | % 30
  e2^\markup { \italic "rit." } f4 e4 | % 31
  f1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key d \major \tempo "Allegro maestoso" 2 = 50 \mark \default fis2.\f fis4 | % 1
  fis2 fis2 | % 2
  fis2. fis4 | % 3
  g2 \breathe g2 | % 4
  fis2. fis4 | % 5
  e2 e2 | % 6
  e2. \breathe e4 | % 7
  fis1 | % 8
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
  \key d \major \tempo "Più mosso" 2 = 54 \mark \default fis4 fis4 fis4 fis4 | % 17
  e4 e4 e2-- | % 18
  e2-- e4 e4 | % 19
  e4 e4 e4 e4 \breathe | % 20
  fis2--\< fis4 fis4 | % 21
  fis4 fis4 fis4 fis4 | % 22
  g4 g4 g2-- | % 23
  e2--\! \breathe e4 e4 | % 24
  \break
  \mark \default g4\ff g4 g4 g4 | % 25
  g4 g4 g2-- | % 26
  fis2-- fis4 fis4 \breathe | % 27
  a4 a4 fis4 fis4 | % 28
  g2--\> g4 g4 | % 29
  e4 e4 e4 g4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- \breathe | % 31
  fis2--\!\mp fis4 fis4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Allegretto" 4 = 84 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default g,2\mp a,4. c8-. | % 9
  c4-. d4-. c2 | % 10
  c2 b,2 \breathe | % 11
  b,2 c4-. dis4-. | % 12
  g,8.-.\< b,16-. a,4-. g,2 | % 13
  g,8-. a,8-. g,4-. a,2 \breathe | % 14
  a,2 c4-. a,4-. | % 15
  b,2\! c4. a,8-. | % 16
  \break
  \mark \default g,2\mf a,4. c8-. \breathe | % 17
  c4-. d4-. c2 | % 18
  c2 b,2 | % 19
  b,2 c4-. dis4-. \breathe | % 20
  g,8.-.\< b,16-. a,4-. g,2 | % 21
  g,8-. a,8-. g,4-. a,2 | % 22
  a,2 c4-. a,4-. \breathe | % 23
  b,2\! c4. a,8-. | % 24
  \break
  \mark \default g,2\f a,4. c8-. | % 25
  c4-. d4-. c2 \breathe | % 26
  c2 b,2 | % 27
  b,2 c4-. dis4-. | % 28
  e2\> fis8-. e8-. fis4-. \breathe | % 29
  e8-. c4-. d8-. fis2 | % 30
  fis8-.^\markup { \italic "rit." } g4-. fis8-. e2 | % 31
  e1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \minor \tempo "Andante" 4 = 70 \mark \default r4 e2--\p e4-- | % 1
  r4 f2-- f4-- | % 2
  r4 e2-- e4-- | % 3
  r4 e2-- e4-- | % 4
  r4 f2-- f4-- | % 5
  r4 e2-- e4-- | % 6
  r4 e2-- e4-- | % 7
  r4 e2-- e4-- | % 8
  \break
  \mark \default f4\mp f4 f4 f4 | % 9
  f1-- \breathe | % 10
  g2-- g4 g4 | % 11
  e4 g4 g2-- | % 12
  f2--\< \breathe f4 f4 | % 13
  gis4 gis4 gis4 gis4 | % 14
  a4 a4 a2-- \breathe | % 15
  gis2--\! gis4 gis4 | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default R1*2/2 | % 17
  R1*2/2 | % 18
  R1*2/2 | % 19
  R1*2/2 | % 20
  R1*2/2 | % 21
  R1*2/2 | % 22
  R1*2/2 | % 23
  R1*2/2 | % 24
  \break
  \mark \default e4\mf e4 e4 e4 | % 25
  e1-- | % 26
  e2-- \breathe e4 e4 | % 27
  f4 a4 a2-- | % 28
  a2--\> a4 f4 \breathe | % 29
  f4 f4 f4 f4 | % 30
  gis4^\markup { \italic "rit." } gis4 gis2-- | % 31
  e2--\!\mp \breathe e4 e4 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 97" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Bossa nova" 4 = 108 \mark \default r8 f8-.\mf r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 3
  r8 e8-. r8 e8-. r4 e4-. | % 4
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. r4 f4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 a8-. r8 a8-. r4 a4-. | % 8
  \break
  \key c \major \mark \default g2--\mp e2-- | % 9
  e4 e4 e2-- | % 10
  f2-- a4 f4 | % 11
  g4 g4 g4 g4 \breathe | % 12
  g1--\< | % 13
  a2-- a4 f4 | % 14
  f4 f4 f2-- | % 15
  e2--\! \breathe e4 e4 | % 16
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
  \mark \default f4\f f4 f4 f4 | % 25
  f4 f4 f2-- | % 26
  bes2-- bes4 bes4 | % 27
  g4 g4 g4 g4 \breathe | % 28
  f1--\> | % 29
  g2-- g4 bes4 | % 30
  e4^\markup { \italic "rit." } e4 e2-- | % 31
  a2--\!\mp \breathe a4 a4 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key d \major \tempo "Moderato" 4 = 60 \mark \default R1*3/4 | % 1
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
  fis2.-- \breathe | % 11
  fis2.-- | % 12
  g2.--\< | % 13
  fis2.-- \breathe | % 14
  g2.-- | % 15
  e2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default fis8\mf e8 e4 e4 \breathe | % 17
  e4 g4 a8 g8 | % 18
  fis8 e4 e4 fis8 | % 19
  fis4 g4 g8 fis8 \breathe | % 20
  g8\< a4 g4 a8 | % 21
  a4 b8 a4 b8 | % 22
  b4 g8. fis16 e4 \breathe | % 23
  e2\! g4 | % 24
  \break
  \mark \default fis,4\f g,2 | % 25
  a,4 b,2 \breathe | % 26
  b,2 d4 | % 27
  cis4 b,4 cis4 | % 28
  d4\> cis2 \breathe | % 29
  d2 e4 | % 30
  e4^\markup { \italic "rit." } d2 | % 31
  d2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Euphonium (bass clef) — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Moderato" 4 = 88 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default e4-.\mp fis8-. a16-. g16-. e2 | % 9
  e4. g8-. b4-. c'4-. | % 10
  c'4. b8-. a4-. b4-. \breathe | % 11
  b2. a4-. | % 12
  e4-.\< g8-. b4-. g4. | % 13
  g4-. a4-. c'8.-. b16-. a4-. \breathe | % 14
  a2 g4-. fis4-. | % 15
  fis8-.\! fis4-. e8-. e2 | % 16
  \break
  \mark \default e4-.\mf fis8-. a16-. g16-. e2 \breathe | % 17
  e4. g8-. b4-. c'4-. | % 18
  c'4. b8-. a4-. b4-. | % 19
  b2. \breathe a4-. | % 20
  e4-.\< g8-. b4-. g4. | % 21
  g4-. a4-. c'8.-. b16-. a4-. | % 22
  a2 \breathe g4-. fis4-. | % 23
  fis8-.\! fis4-. e8-. e2 | % 24
  \break
  \mark \default e,4-.\f fis,8-. a,16-. g,16-. e,2 | % 25
  e,4. g,8-. b,4-. c4-. \breathe | % 26
  c4. b,8-. a,4-. b,4-. | % 27
  b,2. a,4-. | % 28
  b,2.\> \breathe d4-. | % 29
  c4. e8-. d2 | % 30
  dis4-.^\markup { \italic "rit." } c4-. e8-. g8-. e4-. | % 31
  e1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key a \minor \tempo "Alla marcia" 4 = 116 \mark \default r8 c8-.\mf r8 c8-. | % 1
  r8 c8-. r8 c8-. | % 2
  r8 d8-. r8 d8-. | % 3
  r8 d8-. r8 d8-. | % 4
  r8 e8-. r8 e8-. | % 5
  r8 e8-. r8 e8-. | % 6
  r8 e8-. r8 e8-. | % 7
  r8 e8-. r8 e8-. | % 8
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
  \key a \minor \tempo "Più mosso" 4 = 125 \mark \default e4\f e4 | % 17
  e4 e4 | % 18
  e4 g4 | % 19
  e4 e4 | % 20
  g4\< g4 | % 21
  g4 g4 | % 22
  a4 a4 | % 23
  gis4\! gis4 \breathe | % 24
  \break
  \mark \default g4\ff g4 | % 25
  g4 g4 | % 26
  g4 e4 | % 27
  e4 e4 | % 28
  a4\> f4 | % 29
  g4 g4 | % 30
  gis4^\markup { \italic "rit." } gis4 | % 31
  e4\!\mp e4 | % 32
 \bar "|." } }
 } }

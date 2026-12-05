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

\bookpart {  \header { title = "No. 1" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Andante" 4 = 66 \mark \default r4 f2--\p f4-- | % 1
  r4 g2-- g4-- | % 2
  r4 g2-- g4-- | % 3
  r4 f2-- f4-- | % 4
  r4 f2-- f4-- | % 5
  r4 g2-- g4-- | % 6
  r4 f2-- f4-- | % 7
  r4 f2-- f4-- | % 8
  \break
  \mark \default r4 a4-.\mp r4 a4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \mark \default f1--\f | % 17
  g1-- \breathe | % 18
  f1-- | % 19
  bes1-- \breathe | % 20
  g1--\< | % 21
  f1-- \breathe | % 22
  g1-- | % 23
  a1--\! \breathe | % 24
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
  \mark \default r4 bes4-.\mp r4 bes4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 f4-.\! r4 f4-. | % 16
  \break
  \mark \default bes1--\mf | % 17
  bes1-- \breathe | % 18
  c'1-- | % 19
  bes1-- \breathe | % 20
  c'1--\< | % 21
  bes1-- \breathe | % 22
  aes1-- | % 23
  f1--\! \breathe | % 24
  \break
  \mark \default bes4--\f bes2-- bes4-- | % 25
  bes4-- bes2-- \breathe bes4-- | % 26
  g4-- g2-- g4-- | % 27
  g4-- g2-- \breathe g4-- | % 28
  c'4--\> c'2-- c'4-- | % 29
  bes4-- bes2-- \breathe bes4-- | % 30
  bes4--^\markup { \italic "rit." } bes2-- bes4-- | % 31
  bes4--\!\mp bes2-- \breathe bes4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default r4 a2--\mp a4-- | % 1
  r4 a2-- a4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 g2-- g4-- | % 4
  r4 a2-- a4-- | % 5
  r4 a2-- a4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 g2-- g4-- | % 8
  \break
  \mark \default r4 a4-. r4 a4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \mark \default a1--\mf | % 17
  a1-- \breathe | % 18
  bes1-- | % 19
  g1-- | % 20
  a1--\< \breathe | % 21
  a1-- | % 22
  bes1-- | % 23
  g1--\! \breathe | % 24
  \break
  \mark \default a4--\f a2-- a4-- | % 25
  a4-- a2-- a4-- | % 26
  bes4-- bes2-- \breathe bes4-- | % 27
  c'4-- c'2-- c'4-- | % 28
  c'4--\> c'2-- c'4-- \breathe | % 29
  bes4-- bes2-- bes4-- | % 30
  g4--^\markup { \italic "rit." } g2-- g4-- | % 31
  a4--\!\mp a2-- \breathe a4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "March" 2 = 54 \mark \default r4 bes4-.\mf r4 bes4-. | % 1
  r4 bes4-. r4 bes4-. | % 2
  r4 a4-. r4 a4-. | % 3
  r4 f4-. r4 f4-. | % 4
  r4 f4-. r4 f4-. | % 5
  r4 f4-. r4 f4-. | % 6
  r4 f4-. r4 f4-. | % 7
  r4 f4-. r4 f4-. | % 8
  \break
  \mark \default r4 bes4-.\f r4 bes4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 f4-. r4 f4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \mark \default r4 f4-. r4 f4-. | % 17
  r4 f4-. r4 f4-. | % 18
  r4 f4-. r4 f4-. | % 19
  r4 f4-. r4 f4-. | % 20
  r4 bes4-.\< r4 bes4-. | % 21
  r4 g4-. r4 g4-. | % 22
  r4 c'4-. r4 c'4-. | % 23
  r4 a4-.\! r4 a4-. | % 24
  \break
  \mark \default r4 f4-.\ff r4 f4-. | % 25
  r4 f4-. r4 f4-. | % 26
  r4 g4-. r4 g4-. | % 27
  r4 g4-. r4 g4-. | % 28
  r4 g4-.\> r4 g4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  r4 f4-.\!\mp r4 f4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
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
  \mark \default f1--\f | % 17
  g1-- \breathe | % 18
  a1-- | % 19
  a1-- \breathe | % 20
  f1--\< | % 21
  a1-- \breathe | % 22
  bes1-- | % 23
  g1--\! \breathe | % 24
  \break
  \mark \default a4--\mf a2-- a4-- | % 25
  g4-- g2-- g4-- \breathe | % 26
  a4-- a2-- a4-- | % 27
  a4-- a2-- a4-- \breathe | % 28
  f4--\> f2-- f4-- | % 29
  f4-- f2-- f4-- \breathe | % 30
  g4--^\markup { \italic "rit." } g2-- g4-- | % 31
  f4--\!\mp f2-- f4-- | % 32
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
  \mark \default r4 g4-.\mp r4 g4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 aes4-. r4 aes4-. | % 11
  r4 aes4-. r4 aes4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 bes4-.\! r4 bes4-. | % 16
  \break
  \mark \default bes4--\mf bes2-- bes4-- | % 17
  bes4-- bes2-- bes4-- | % 18
  bes4-- bes2-- \breathe bes4-- | % 19
  bes4-- bes2-- bes4-- | % 20
  g4--\< g2-- g4-- | % 21
  aes4-- aes2-- \breathe aes4-- | % 22
  aes4-- aes2-- aes4-- | % 23
  bes4--\! bes2-- bes4-- | % 24
  \break
  \mark \default g1--\f \breathe | % 25
  g1-- | % 26
  aes1-- | % 27
  bes1-- \breathe | % 28
  c'1--\> | % 29
  c'1-- | % 30
  bes1--^\markup { \italic "rit." } \breathe | % 31
  bes1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Lento" 4 = 54 \mark \default r4 a2--\pp a4-- | % 1
  r4 a2-- a4-- | % 2
  r4 a2-- a4-- | % 3
  r4 g2-- g4-- | % 4
  r4 f2-- f4-- | % 5
  r4 f2-- f4-- | % 6
  r4 g2-- g4-- | % 7
  r4 a2-- a4-- | % 8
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
  \mark \default r4 a4-.\mp r4 a4-. | % 17
  r4 a4-. r4 a4-. | % 18
  r4 a4-. r4 a4-. | % 19
  r4 a4-. r4 a4-. | % 20
  r4 bes4-.\< r4 bes4-. | % 21
  r4 bes4-. r4 bes4-. | % 22
  r4 bes4-. r4 bes4-. | % 23
  r4 c'4-.\! r4 c'4-. | % 24
  \break
  \mark \default r4 a2--\p a4-- | % 25
  r4 bes2-- bes4-- | % 26
  r4 bes2-- bes4-- | % 27
  r4 a2-- a4-- | % 28
  r4 bes2--\> bes4-- | % 29
  r4 g2-- g4-- | % 30
  r4 g2--^\markup { \italic "rit." } g4-- | % 31
  r4 a2--\!\mp a4-- | % 32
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
  \mark \default bes4--\mp bes2-- \breathe bes4-- | % 9
  bes4-- bes2-- bes4-- | % 10
  bes4-- bes2-- bes4-- | % 11
  bes4-- bes2-- \breathe bes4-- | % 12
  bes4--\< bes2-- bes4-- | % 13
  aes4-- aes2-- aes4-- | % 14
  aes4-- aes2-- \breathe aes4-- | % 15
  bes4--\! bes2-- bes4-- | % 16
  \break
  \mark \default bes1--\f | % 17
  bes1-- \breathe | % 18
  bes1-- | % 19
  g1-- | % 20
  g1--\< \breathe | % 21
  aes1-- | % 22
  aes1-- | % 23
  bes1--\! | % 24
  \break
  \mark \default r4 bes,4-.\ff r4 bes,4-. | % 25
  r4 bes,4-. r4 bes,4-. | % 26
  r4 c4-. r4 c4-. | % 27
  r4 c4-. r4 c4-. | % 28
  r4 c4-.\> r4 c4-. | % 29
  r4 c4-. r4 c4-. | % 30
  r4 bes,4-.^\markup { \italic "rit." } r4 bes,4-. | % 31
  r4 bes,4-.\!\mp r4 bes,4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegro" 2 = 58 \mark \default r4 bes2--\mf bes4-- | % 1
  r4 a2-- a4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 a2-- a4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 a2-- a4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 a2-- a4-- | % 8
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \mark \default bes1--\f | % 17
  a1-- | % 18
  bes1-- \breathe | % 19
  a1-- | % 20
  bes1--\< | % 21
  a1-- \breathe | % 22
  bes1-- | % 23
  a1--\! | % 24
  \break
  \mark \default bes4--\ff bes2-- bes4-- \breathe | % 25
  a4-- a2-- a4-- | % 26
  bes4-- bes2-- bes4-- | % 27
  a4-- a2-- a4-- \breathe | % 28
  bes4--\> bes2-- bes4-- | % 29
  g4-- g2-- g4-- | % 30
  f4--^\markup { \italic "rit." } f2-- f4-- \breathe | % 31
  f4--\!\mp f2-- f4-- | % 32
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
  \mark \default f4--\mp f2-- \breathe f4-- | % 9
  g4-- g2-- g4-- | % 10
  g4-- g2-- g4-- | % 11
  a4-- a2-- \breathe a4-- | % 12
  bes4--\< bes2-- bes4-- | % 13
  g4-- g2-- g4-- | % 14
  f4-- f2-- \breathe f4-- | % 15
  g4--\! g2-- g4-- | % 16
  \break
  \mark \default r4 a4-.\f r4 a4-. | % 17
  r4 a4-. r4 a4-. | % 18
  r4 a4-. r4 a4-. | % 19
  r4 a4-. r4 a4-. | % 20
  r4 f4-.\< r4 f4-. | % 21
  r4 bes4-. r4 bes4-. | % 22
  r4 bes4-. r4 bes4-. | % 23
  r4 g4-.\! r4 g4-. | % 24
  \break
  \mark \default a2\ff a2 | % 25
  a1 | % 26
  a2 \breathe a2 | % 27
  a1 | % 28
  f4\> f4 f2 \breathe | % 29
  g4 g4 g2 | % 30
  g2^\markup { \italic "rit." } g2 | % 31
  a1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 11" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 64 \mark \default r4 c2--\p c4-- | % 1
  r4 g,2-- g,4-- | % 2
  r4 c2-- c4-- | % 3
  r4 c2-- c4-- | % 4
  r4 b,2-- b,4-- | % 5
  r4 g,2-- g,4-- | % 6
  r4 b,2-- b,4-- | % 7
  r4 c2-- c4-- | % 8
  \break
  \mark \default r4 c4-.\mp r4 c4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 bes,4-. r4 bes,4-. | % 11
  r4 bes,4-. r4 bes,4-. | % 12
  r4 bes,4-.\< r4 bes,4-. | % 13
  r4 c4-. r4 c4-. | % 14
  r4 c4-. r4 c4-. | % 15
  r4 b,4-.\! r4 b,4-. | % 16
  \break
  \mark \default b,1--\f | % 17
  g,1-- \breathe | % 18
  g,1-- | % 19
  b,1-- \breathe | % 20
  c1--\< | % 21
  c1-- \breathe | % 22
  c1-- | % 23
  b,1--\! \breathe | % 24
  \break
  \mark \default c'1\mf | % 25
  g2 g2 \breathe | % 26
  aes1 | % 27
  aes2 aes2 \breathe | % 28
  aes2\> aes4 aes4 | % 29
  aes2 aes4 aes4 \breathe | % 30
  b2.^\markup { \italic "rit." } b4 | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key ees \major \tempo "Waltz" 4 = 116 \mark \default r4 bes4-.\mp bes4-. | % 1
  r4 c'4-. c'4-. | % 2
  r4 c'4-. c'4-. | % 3
  r4 g4-. g4-. | % 4
  r4 g4-. g4-. | % 5
  r4 aes4-. aes4-. | % 6
  r4 bes4-. bes4-. | % 7
  r4 bes4-. bes4-. | % 8
  \break
  \mark \default r4 c4-.\mf c4-. | % 9
  r4 c4-. c4-. | % 10
  r4 bes,4-. bes,4-. | % 11
  r4 bes,4-. bes,4-. | % 12
  r4 c4-.\< c4-. | % 13
  r4 c4-. c4-. | % 14
  r4 aes,4-. aes,4-. | % 15
  r4 bes,4-.\! bes,4-. | % 16
  \break
  \mark \default r4 bes4-.\f bes4-. | % 17
  r4 bes4-. bes4-. | % 18
  r4 bes4-. bes4-. | % 19
  r4 c'4-. c'4-. | % 20
  r4 bes4-.\< bes4-. | % 21
  r4 aes4-. aes4-. | % 22
  r4 aes4-. aes4-. | % 23
  r4 bes4-.\! bes4-. | % 24
  \break
  \mark \default f4\mf f2 | % 25
  g4 g2 | % 26
  g4 g2 | % 27
  aes4 aes2 \breathe | % 28
  aes4\> aes2 | % 29
  aes4 aes2 | % 30
  f2^\markup { \italic "rit." } f4 | % 31
  g2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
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
  \mark \default c1--\mf | % 17
  c1-- \breathe | % 18
  c1-- | % 19
  b,1-- \breathe | % 20
  c1--\< | % 21
  c1-- \breathe | % 22
  c1-- | % 23
  g,1--\! \breathe | % 24
  \break
  \mark \default c4--\f c2-- c4-- | % 25
  c4-- c2-- c4-- \breathe | % 26
  c4-- c2-- c4-- | % 27
  b,4-- b,2-- b,4-- \breathe | % 28
  c4--\> c2-- c4-- | % 29
  c4-- c2-- c4-- \breathe | % 30
  b,4--^\markup { \italic "rit." } b,2-- b,4-- | % 31
  c4--\!\mp c2-- c4-- | % 32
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
  \mark \default r4 bes,4-.\mp r4 bes,4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 c4-. r4 c4-. | % 11
  r4 bes,4-. r4 bes,4-. | % 12
  r4 bes,4-.\< r4 bes,4-. | % 13
  r4 aes,4-. r4 aes,4-. | % 14
  r4 aes,4-. r4 aes,4-. | % 15
  r4 bes,4-.\! r4 bes,4-. | % 16
  \break
  \mark \default bes4--\mf bes2-- bes4-- | % 17
  bes4-- bes2-- bes4-- | % 18
  bes4-- bes2-- \breathe bes4-- | % 19
  bes4-- bes2-- bes4-- | % 20
  c'4--\< c'2-- c'4-- | % 21
  c'4-- c'2-- \breathe c'4-- | % 22
  f4-- f2-- f4-- | % 23
  f4--\! f2-- f4-- | % 24
  \break
  \mark \default bes1--\f \breathe | % 25
  c'1-- | % 26
  c'1-- | % 27
  bes1-- \breathe | % 28
  g1--\> | % 29
  aes1-- | % 30
  f1--^\markup { \italic "rit." } \breathe | % 31
  g1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 82 \mark \default r4 c2--\mp c4-- | % 1
  r4 c2-- c4-- | % 2
  r4 aes,2-- aes,4-- | % 3
  r4 g,2-- g,4-- | % 4
  r4 c2-- c4-- | % 5
  r4 c2-- c4-- | % 6
  r4 c2-- c4-- | % 7
  r4 b,2-- b,4-- | % 8
  \break
  \mark \default r4 c4-. r4 c4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 aes,4-. r4 aes,4-. | % 11
  r4 g,4-. r4 g,4-. | % 12
  r4 c4-.\< r4 c4-. | % 13
  r4 c4-. r4 c4-. | % 14
  r4 c4-. r4 c4-. | % 15
  r4 b,4-.\! r4 b,4-. | % 16
  \break
  \mark \default c1--\mf | % 17
  c1-- \breathe | % 18
  aes,1-- | % 19
  g,1-- | % 20
  c1--\< \breathe | % 21
  c1-- | % 22
  c1-- | % 23
  b,1--\! \breathe | % 24
  \break
  \mark \default c'4--\f c'2-- c'4-- | % 25
  c'4-- c'2-- c'4-- | % 26
  aes4-- aes2-- \breathe aes4-- | % 27
  g4-- g2-- g4-- | % 28
  g4--\> g2-- g4-- \breathe | % 29
  f4-- f2-- f4-- | % 30
  g4--^\markup { \italic "rit." } g2-- g4-- | % 31
  g4--\!\mp g2-- \breathe g4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Andante" 4 = 92 \mark \default r4 g4-.\mf r4 g4-. | % 1
  r4 aes4-. r4 aes4-. | % 2
  r4 aes4-. r4 aes4-. | % 3
  r4 f4-. r4 f4-. | % 4
  r4 g4-. r4 g4-. | % 5
  r4 aes4-. r4 aes4-. | % 6
  r4 f4-. r4 f4-. | % 7
  r4 g4-. r4 g4-. | % 8
  \break
  \mark \default g4--\mp g2-- g4-- | % 9
  aes4-- aes2-- aes4-- | % 10
  aes4-- aes2-- \breathe aes4-- | % 11
  bes4-- bes2-- bes4-- | % 12
  g4--\< g2-- g4-- | % 13
  aes4-- aes2-- \breathe aes4-- | % 14
  bes4-- bes2-- bes4-- | % 15
  bes4--\! bes2-- bes4-- | % 16
  \break
  \mark \default g1--\mf \breathe | % 17
  aes1-- | % 18
  f1-- | % 19
  g1-- \breathe | % 20
  bes1--\< | % 21
  bes1-- | % 22
  aes1-- \breathe | % 23
  bes1--\! | % 24
  \break
  \mark \default r4 g2--\f g4-- | % 25
  r4 g2-- g4-- | % 26
  r4 aes2-- aes4-- | % 27
  r4 aes2-- aes4-- | % 28
  r4 aes2--\> aes4-- | % 29
  r4 aes2-- aes4-- | % 30
  r4 f2--^\markup { \italic "rit." } f4-- | % 31
  r4 g2--\!\mp g4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 17" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Moderato" 4 = 66 \mark \default r4 g2--\p g4-- | % 1
  r4 g2-- g4-- | % 2
  r4 aes2-- aes4-- | % 3
  r4 aes2-- aes4-- | % 4
  r4 g2-- g4-- | % 5
  r4 g2-- g4-- | % 6
  r4 b2-- b4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 c'4-.\mp r4 c'4-. | % 9
  r4 c'4-. r4 c'4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \mark \default c1--\f | % 17
  c1-- \breathe | % 18
  bes,1-- | % 19
  bes,1-- \breathe | % 20
  c1--\< | % 21
  c1-- \breathe | % 22
  c1-- | % 23
  b,1--\! \breathe | % 24
  \break
  \mark \default c1\mf | % 25
  bes,1 \breathe | % 26
  bes,1 | % 27
  c1 \breathe | % 28
  c2\> c2 | % 29
  bes,2 bes,2 \breathe | % 30
  b,2.^\markup { \italic "rit." } b,4 | % 31
  c1\!\mp | % 32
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
  \mark \default g2.--\mf \breathe | % 17
  g2.-- | % 18
  aes2.-- | % 19
  f2.-- \breathe | % 20
  g2.--\< | % 21
  g2.-- | % 22
  aes2.-- \breathe | % 23
  f2.--\! | % 24
  \break
  \mark \default g2.--\f | % 25
  g2.-- \breathe | % 26
  aes2.-- | % 27
  f2.-- | % 28
  bes2.--\> \breathe | % 29
  c'2.-- | % 30
  f2.--^\markup { \italic "rit." } | % 31
  g2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 80 \mark \default r4 g2--\mp g4-- | % 1
  r4 aes2-- aes4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 b2-- b4-- | % 4
  r4 g2-- g4-- | % 5
  r4 aes2-- aes4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 b2-- b4-- | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  r4 aes4-. r4 aes4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \mark \default g1--\mf | % 17
  aes1-- \breathe | % 18
  bes1-- | % 19
  b1-- \breathe | % 20
  g1--\< | % 21
  aes1-- \breathe | % 22
  bes1-- | % 23
  b1--\! \breathe | % 24
  \break
  \mark \default g4--\f g2-- g4-- | % 25
  aes4-- aes2-- aes4-- \breathe | % 26
  bes4-- bes2-- bes4-- | % 27
  b4-- b2-- b4-- \breathe | % 28
  g4--\> g2-- g4-- | % 29
  aes4-- aes2-- aes4-- \breathe | % 30
  g4--^\markup { \italic "rit." } g2-- g4-- | % 31
  g4--\!\mp g2-- g4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" opus = "Short notes, bright sound: do not let the tempo drag." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Vivace" 4 = 98 \mark \default bes4--\mf bes2-- bes4-- | % 1
  c'4-- c'2-- c'4-- | % 2
  c'4-- c'2-- \breathe c'4-- | % 3
  g4-- g2-- g4-- | % 4
  g4-- g2-- g4-- | % 5
  aes4-- aes2-- \breathe aes4-- | % 6
  bes4-- bes2-- bes4-- | % 7
  bes4-- bes2-- bes4-- | % 8
  \break
  \mark \default r4 c4-.\mp r4 c4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 bes,4-. r4 bes,4-. | % 11
  r4 bes,4-. r4 bes,4-. | % 12
  r4 c4-.\< r4 c4-. | % 13
  r4 c4-. r4 c4-. | % 14
  r4 aes,4-. r4 aes,4-. | % 15
  r4 bes,4-.\! r4 bes,4-. | % 16
  \break
  \mark \default bes4--\mf bes2-- bes4-- | % 17
  bes4-- bes2-- bes4-- | % 18
  bes4-- bes2-- \breathe bes4-- | % 19
  c'4-- c'2-- c'4-- | % 20
  bes4--\< bes2-- bes4-- | % 21
  aes4-- aes2-- \breathe aes4-- | % 22
  aes4-- aes2-- aes4-- | % 23
  bes4--\! bes2-- bes4-- | % 24
  \break
  \mark \default g1--\f \breathe | % 25
  g1-- | % 26
  aes1-- | % 27
  bes1-- \breathe | % 28
  c'1--\> | % 29
  c'1-- | % 30
  bes1--^\markup { \italic "rit." } \breathe | % 31
  bes1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 21" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 108 \mark \default c4--\mf c2-- c4-- | % 1
  bes,4-- bes,2-- bes,4-- | % 2
  aes,4-- aes,2-- \breathe aes,4-- | % 3
  aes,4-- aes,2-- aes,4-- | % 4
  c4-- c2-- c4-- | % 5
  g,4-- g,2-- \breathe g,4-- | % 6
  b,4-- b,2-- b,4-- | % 7
  c4-- c2-- c4-- | % 8
  \break
  \mark \default r4 b,4-.\mp r4 b,4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 c4-. r4 c4-. | % 11
  r4 bes,4-. r4 bes,4-. | % 12
  r4 bes,4-.\< r4 bes,4-. | % 13
  r4 aes,4-. r4 aes,4-. | % 14
  r4 c4-. r4 c4-. | % 15
  r4 b,4-.\! r4 b,4-. | % 16
  \break
  \mark \default c4--\mf c2-- c4-- | % 17
  bes,4-- bes,2-- bes,4-- | % 18
  bes,4-- bes,2-- \breathe bes,4-- | % 19
  b,4-- b,2-- b,4-- | % 20
  c4--\< c2-- c4-- | % 21
  c4-- c2-- \breathe c4-- | % 22
  c4-- c2-- c4-- | % 23
  b,4--\! b,2-- b,4-- | % 24
  \break
  \mark \default aes,1--\f \breathe | % 25
  aes,1-- | % 26
  c1-- | % 27
  g,1-- \breathe | % 28
  c1--\> | % 29
  c1-- | % 30
  b,1--^\markup { \italic "rit." } \breathe | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Adagio" 4 = 50 \mark \default r4 aes2--\pp aes4-- | % 1
  r4 g2-- g4-- | % 2
  r4 aes2-- aes4-- | % 3
  r4 bes2-- bes4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 g2-- g4-- | % 6
  r4 g2-- g4-- | % 7
  r4 aes2-- aes4-- | % 8
  \break
  \mark \default r4 f2--\p f4-- | % 9
  r4 f2-- f4-- | % 10
  r4 g2-- g4-- | % 11
  r4 aes2-- aes4-- | % 12
  r4 f2--\< f4-- | % 13
  r4 f2-- f4-- | % 14
  r4 f2-- f4-- | % 15
  r4 g2--\! g4-- | % 16
  \break
  \mark \default r4 aes4-.\mp r4 aes4-. | % 17
  r4 g4-. r4 g4-. | % 18
  r4 aes4-. r4 aes4-. | % 19
  r4 bes4-. r4 bes4-. | % 20
  r4 c'4-.\< r4 c'4-. | % 21
  r4 bes4-. r4 bes4-. | % 22
  r4 bes4-. r4 bes4-. | % 23
  r4 g4-.\! r4 g4-. | % 24
  \break
  \mark \default r4 g2--\p g4-- | % 25
  r4 f2-- f4-- | % 26
  r4 f2-- f4-- | % 27
  r4 g2-- g4-- | % 28
  r4 f2--\> f4-- | % 29
  r4 f2-- f4-- | % 30
  r4 g2--^\markup { \italic "rit." } g4-- | % 31
  r4 aes2--\!\mp aes4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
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
  \mark \default a2.--\mf \breathe | % 17
  a2.-- | % 18
  bes2.-- | % 19
  g2.-- \breathe | % 20
  a2.--\< | % 21
  a2.-- | % 22
  bes2.-- \breathe | % 23
  g2.--\! | % 24
  \break
  \mark \default a2.--\f | % 25
  a2.-- \breathe | % 26
  bes2.-- | % 27
  g2.-- | % 28
  a2.--\> \breathe | % 29
  a2.-- | % 30
  c'2.--^\markup { \italic "rit." } | % 31
  c'2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Andante" 4 = 72 \mark \default r4 bes2--\p bes4-- | % 1
  r4 bes2-- bes4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 g2-- g4-- | % 4
  r4 g2-- g4-- | % 5
  r4 a2-- a4-- | % 6
  r4 a2-- a4-- | % 7
  r4 bes2-- bes4-- | % 8
  \break
  \mark \default r4 bes4-.\mp r4 bes4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 bes4-. r4 bes4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \mark \default g1--\f | % 17
  a1-- \breathe | % 18
  g1-- | % 19
  fis1-- \breathe | % 20
  g1--\< | % 21
  a1-- \breathe | % 22
  g1-- | % 23
  a1--\! \breathe | % 24
  \break
  \mark \default g1\mf | % 25
  g1 \breathe | % 26
  a1 | % 27
  bes1 \breathe | % 28
  bes2\> bes2 | % 29
  a2 a2 \breathe | % 30
  a2.^\markup { \italic "rit." } a4 | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key a \minor \tempo "Allegro" 4 = 84 \mark \default r4 a2--\mp a4-- | % 1
  r4 a2-- a4-- | % 2
  r4 a2-- a4-- | % 3
  r4 b2-- b4-- | % 4
  r4 a2-- a4-- | % 5
  r4 a2-- a4-- | % 6
  r4 a2-- a4-- | % 7
  r4 b2-- b4-- | % 8
  \break
  \mark \default r4 a4-. r4 a4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \mark \default a1--\mf | % 17
  a1-- \breathe | % 18
  a1-- | % 19
  b1-- | % 20
  a1--\< \breathe | % 21
  a1-- | % 22
  a1-- | % 23
  b1--\! \breathe | % 24
  \break
  \mark \default a4--\f a2-- a4-- | % 25
  a4-- a2-- a4-- | % 26
  a4-- a2-- \breathe a4-- | % 27
  b4-- b2-- b4-- | % 28
  a4--\> a2-- a4-- \breathe | % 29
  a4-- a2-- a4-- | % 30
  gis4--^\markup { \italic "rit." } gis2-- gis4-- | % 31
  c'4--\!\mp c'2-- \breathe c'4-- | % 32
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
  \mark \default r4 c4-.\f r4 c4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 bes,4-. r4 bes,4-. | % 11
  r4 bes,4-. r4 bes,4-. | % 12
  r4 bes,4-.\< r4 bes,4-. | % 13
  r4 aes,4-. r4 aes,4-. | % 14
  r4 aes,4-. r4 aes,4-. | % 15
  r4 bes,4-.\! r4 bes,4-. | % 16
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 17
  r4 bes4-. r4 bes4-. | % 18
  r4 g4-. r4 g4-. | % 19
  r4 aes4-. r4 aes4-. | % 20
  r4 aes4-.\< r4 aes4-. | % 21
  r4 g4-. r4 g4-. | % 22
  r4 f4-. r4 f4-. | % 23
  r4 f4-.\! r4 f4-. | % 24
  \break
  \mark \default r4 g4-.\ff r4 g4-. | % 25
  r4 g4-. r4 g4-. | % 26
  r4 aes4-. r4 aes4-. | % 27
  r4 bes4-. r4 bes4-. | % 28
  r4 c'4-.\> r4 c'4-. | % 29
  r4 c'4-. r4 c'4-. | % 30
  r4 bes4-.^\markup { \italic "rit." } r4 bes4-. | % 31
  r4 bes4-.\!\mp r4 bes4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 27" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Allegretto" 4 = 96 \mark \default aes4--\mf aes2-- aes4-- | % 1
  f4-- f2-- f4-- | % 2
  g4-- g2-- \breathe g4-- | % 3
  aes4-- aes2-- aes4-- | % 4
  aes4-- aes2-- aes4-- | % 5
  bes4-- bes2-- \breathe bes4-- | % 6
  bes4-- bes2-- bes4-- | % 7
  c'4-- c'2-- c'4-- | % 8
  \break
  \mark \default r4 aes4-.\mp r4 aes4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 aes4-. r4 aes4-. | % 12
  r4 aes4-.\< r4 aes4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \mark \default aes4--\mf aes2-- aes4-- | % 17
  g4-- g2-- g4-- | % 18
  aes4-- aes2-- \breathe aes4-- | % 19
  f4-- f2-- f4-- | % 20
  f4--\< f2-- f4-- | % 21
  c'4-- c'2-- \breathe c'4-- | % 22
  bes4-- bes2-- bes4-- | % 23
  bes4--\! bes2-- bes4-- | % 24
  \break
  \mark \default aes1--\f \breathe | % 25
  aes1-- | % 26
  bes1-- | % 27
  bes1-- \breathe | % 28
  aes1--\> | % 29
  bes1-- | % 30
  bes1--^\markup { \italic "rit." } \breathe | % 31
  c'1--\!\mp | % 32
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
  \mark \default r4 a4-.\mp r4 a4-. | % 9
  r4 c'4-. r4 c'4-. | % 10
  r4 f4-. r4 f4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 bes4-. r4 bes4-. | % 14
  r4 f4-. r4 f4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \mark \default a1--\mf | % 17
  c'1-- \breathe | % 18
  f1-- | % 19
  a1-- \breathe | % 20
  a1--\< | % 21
  bes1-- \breathe | % 22
  f1-- | % 23
  a1--\! \breathe | % 24
  \break
  \mark \default f4--\f f2-- f4-- | % 25
  g4-- g2-- \breathe g4-- | % 26
  f4-- f2-- f4-- | % 27
  a4-- a2-- \breathe a4-- | % 28
  a4--\> a2-- a4-- | % 29
  bes4-- bes2-- \breathe bes4-- | % 30
  a4--^\markup { \italic "rit." } a2-- a4-- | % 31
  a4--\!\mp a2-- \breathe a4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "Allegretto" 4 = 92 \mark \default r4 bes,2--\mp bes,4-- | % 1
  r4 c2-- c4-- | % 2
  r4 bes,2-- bes,4-- | % 3
  r4 bes,2-- bes,4-- | % 4
  r4 bes,2-- bes,4-- | % 5
  r4 c2-- c4-- | % 6
  r4 bes,2-- bes,4-- | % 7
  r4 bes,2-- bes,4-- | % 8
  \break
  \mark \default r4 bes,4-. r4 bes,4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 bes,4-. r4 bes,4-. | % 11
  r4 bes,4-. r4 bes,4-. | % 12
  r4 bes,4-.\< r4 bes,4-. | % 13
  r4 c4-. r4 c4-. | % 14
  r4 bes,4-. r4 bes,4-. | % 15
  r4 bes,4-.\! r4 bes,4-. | % 16
  \break
  \mark \default bes,1--\mf | % 17
  c1-- | % 18
  bes,1-- \breathe | % 19
  bes,1-- | % 20
  bes,1--\< | % 21
  c1-- \breathe | % 22
  bes,1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default bes4--\f bes2-- \breathe bes4-- | % 25
  c'4-- c'2-- c'4-- | % 26
  bes4-- bes2-- bes4-- | % 27
  bes4-- bes2-- \breathe bes4-- | % 28
  bes4--\> bes2-- bes4-- | % 29
  g4-- g2-- g4-- | % 30
  f4--^\markup { \italic "rit." } f2-- \breathe f4-- | % 31
  f4--\!\mp f2-- f4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 76 \mark \default r4 c'2--\p c'4-- | % 1
  r4 g2-- g4-- | % 2
  r4 g2-- g4-- | % 3
  r4 b2-- b4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 g2-- g4-- | % 6
  r4 b2-- b4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 b,4-.\mp r4 b,4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 a,4-. r4 a,4-. | % 11
  r4 a,4-. r4 a,4-. | % 12
  r4 g,4-.\< r4 g,4-. | % 13
  r4 c4-. r4 c4-. | % 14
  r4 c4-. r4 c4-. | % 15
  r4 b,4-.\! r4 b,4-. | % 16
  \break
  \mark \default g1--\f | % 17
  g1-- \breathe | % 18
  g1-- | % 19
  b1-- \breathe | % 20
  c'1--\< | % 21
  c'1-- \breathe | % 22
  a1-- | % 23
  b1--\! \breathe | % 24
  \break
  \mark \default g1\mf | % 25
  g2 g2 \breathe | % 26
  a1 | % 27
  a2 a2 \breathe | % 28
  a2\> a4 a4 | % 29
  a2 a4 a4 \breathe | % 30
  b2.^\markup { \italic "rit." } b4 | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 31" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Andante" 4 = 98 \mark \default r4 c4-.\mf r4 c4-. | % 1
  r4 c4-. r4 c4-. | % 2
  r4 a,4-. r4 a,4-. | % 3
  r4 a,4-. r4 a,4-. | % 4
  r4 b,4-. r4 b,4-. | % 5
  r4 c4-. r4 c4-. | % 6
  r4 b,4-. r4 b,4-. | % 7
  r4 c4-. r4 c4-. | % 8
  \break
  \mark \default gis4--\mp gis2-- gis4-- | % 9
  c'4-- c'2-- c'4-- | % 10
  a4-- a2-- \breathe a4-- | % 11
  b4-- b2-- b4-- | % 12
  c'4--\< c'2-- c'4-- | % 13
  a4-- a2-- \breathe a4-- | % 14
  a4-- a2-- a4-- | % 15
  gis4--\! gis2-- gis4-- | % 16
  \break
  \mark \default c1--\mf \breathe | % 17
  c1-- | % 18
  b,1-- | % 19
  c1-- \breathe | % 20
  a,1--\< | % 21
  a,1-- | % 22
  a,1-- \breathe | % 23
  b,1--\! | % 24
  \break
  \mark \default r4 c2--\f c4-- | % 25
  r4 c2-- c4-- | % 26
  r4 a,2-- a,4-- | % 27
  r4 a,2-- a,4-- | % 28
  r4 a,2--\> a,4-- | % 29
  r4 b,2-- b,4-- | % 30
  r4 b,2--^\markup { \italic "rit." } b,4-- | % 31
  r4 c2--\!\mp c4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Moderato" 2 = 50 \mark \default bes,4\f bes,4 bes,2 | % 1
  bes,2 bes,2 | % 2
  c4 c4 c2 \breathe | % 3
  c2 c2 | % 4
  bes,2 bes,2 | % 5
  bes,2 \breathe bes,2 | % 6
  bes,4 bes,4 bes,2 | % 7
  bes,1 \breathe | % 8
  \break
  \mark \default g4--\mp g2-- g4-- | % 9
  aes4-- aes2-- aes4-- | % 10
  aes4-- aes2-- \breathe aes4-- | % 11
  bes4-- bes2-- bes4-- | % 12
  c'4--\< c'2-- c'4-- | % 13
  c'4-- c'2-- \breathe c'4-- | % 14
  bes4-- bes2-- bes4-- | % 15
  bes4--\! bes2-- bes4-- | % 16
  \break
  \mark \default bes1--\f \breathe | % 17
  bes1-- | % 18
  g1-- | % 19
  g1-- \breathe | % 20
  aes1--\< | % 21
  g1-- | % 22
  aes1-- \breathe | % 23
  bes1--\! | % 24
  \break
  \mark \default r4 g4-.\ff r4 g4-. | % 25
  r4 g4-. r4 g4-. | % 26
  r4 aes4-. r4 aes4-. | % 27
  r4 bes4-. r4 bes4-. | % 28
  r4 c'4-.\> r4 c'4-. | % 29
  r4 c'4-. r4 c'4-. | % 30
  r4 bes4-.^\markup { \italic "rit." } r4 bes4-. | % 31
  r4 bes4-.\!\mp r4 bes4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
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
  \mark \default aes1--\mf | % 17
  g1-- \breathe | % 18
  aes1-- | % 19
  g1-- \breathe | % 20
  aes1--\< | % 21
  aes1-- \breathe | % 22
  aes1-- | % 23
  bes1--\! \breathe | % 24
  \break
  \mark \default aes4--\f aes2-- aes4-- | % 25
  bes4-- bes2-- bes4-- \breathe | % 26
  aes4-- aes2-- aes4-- | % 27
  g4-- g2-- g4-- \breathe | % 28
  aes4--\> aes2-- aes4-- | % 29
  aes4-- aes2-- aes4-- \breathe | % 30
  bes4--^\markup { \italic "rit." } bes2-- bes4-- | % 31
  c'4--\!\mp c'2-- c'4-- | % 32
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
  \mark \default r4 bes4-.\mf bes4-. | % 9
  r4 bes4-. bes4-. | % 10
  r4 a4-. a4-. | % 11
  r4 a4-. a4-. | % 12
  r4 bes4-.\< bes4-. | % 13
  r4 bes4-. bes4-. | % 14
  r4 a4-. a4-. | % 15
  r4 a4-.\! a4-. | % 16
  \break
  \mark \default r4 a4-.\f a4-. | % 17
  r4 a4-. a4-. | % 18
  r4 a4-. a4-. | % 19
  r4 c'4-. c'4-. | % 20
  r4 a4-.\< a4-. | % 21
  r4 bes4-. bes4-. | % 22
  r4 g4-. g4-. | % 23
  r4 a4-.\! a4-. | % 24
  \break
  \mark \default a2.\mf | % 25
  f4 f2 | % 26
  f2. | % 27
  a4 a2 \breathe | % 28
  bes2.\> | % 29
  bes2. | % 30
  a2^\markup { \italic "rit." } a4 | % 31
  a2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 96 \mark \default r4 bes,2--\mp bes,4-- | % 1
  r4 a,2-- a,4-- | % 2
  r4 bes,2-- bes,4-- | % 3
  r4 bes,2-- bes,4-- | % 4
  r4 bes,2-- bes,4-- | % 5
  r4 c2-- c4-- | % 6
  r4 bes,2-- bes,4-- | % 7
  r4 bes,2-- bes,4-- | % 8
  \break
  \mark \default r4 bes,4-. r4 bes,4-. | % 9
  r4 a,4-. r4 a,4-. | % 10
  r4 bes,4-. r4 bes,4-. | % 11
  r4 bes,4-. r4 bes,4-. | % 12
  r4 bes,4-.\< r4 bes,4-. | % 13
  r4 c4-. r4 c4-. | % 14
  r4 bes,4-. r4 bes,4-. | % 15
  r4 bes,4-.\! r4 bes,4-. | % 16
  \break
  \mark \default bes,1--\mf | % 17
  a,1-- | % 18
  bes,1-- \breathe | % 19
  bes,1-- | % 20
  bes,1--\< | % 21
  c1-- \breathe | % 22
  bes,1-- | % 23
  bes,1--\! | % 24
  \break
  \mark \default bes4--\f bes2-- \breathe bes4-- | % 25
  a4-- a2-- a4-- | % 26
  bes4-- bes2-- bes4-- | % 27
  bes4-- bes2-- \breathe bes4-- | % 28
  bes4--\> bes2-- bes4-- | % 29
  bes4-- bes2-- bes4-- | % 30
  a4--^\markup { \italic "rit." } a2-- \breathe a4-- | % 31
  bes4--\!\mp bes2-- bes4-- | % 32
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
  \mark \default r4 g4-.\mp r4 g4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 f4-. r4 f4-. | % 14
  r4 f4-. r4 f4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \mark \default c'4--\mf c'2-- c'4-- | % 17
  a4-- a2-- a4-- | % 18
  g4-- g2-- \breathe g4-- | % 19
  g4-- g2-- g4-- | % 20
  b4--\< b2-- b4-- | % 21
  c'4-- c'2-- \breathe c'4-- | % 22
  a4-- a2-- a4-- | % 23
  b4--\! b2-- b4-- | % 24
  \break
  \mark \default a,1--\f \breathe | % 25
  b,1-- | % 26
  c1-- | % 27
  c1-- \breathe | % 28
  a,1--\> | % 29
  a,1-- | % 30
  b,1--^\markup { \italic "rit." } \breathe | % 31
  c1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 37" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Adagio" 4 = 50 \mark \default r4 c2--\pp c4-- | % 1
  r4 c2-- c4-- | % 2
  r4 bes,2-- bes,4-- | % 3
  r4 b,2-- b,4-- | % 4
  r4 g,2-- g,4-- | % 5
  r4 aes,2-- aes,4-- | % 6
  r4 b,2-- b,4-- | % 7
  r4 c2-- c4-- | % 8
  \break
  \mark \default r4 g2--\p g4-- | % 9
  r4 g2-- g4-- | % 10
  r4 aes2-- aes4-- | % 11
  r4 aes2-- aes4-- | % 12
  r4 c'2--\< c'4-- | % 13
  r4 c'2-- c'4-- | % 14
  r4 c'2-- c'4-- | % 15
  r4 b2--\! b4-- | % 16
  \break
  \mark \default r4 c4-.\mp r4 c4-. | % 17
  r4 c4-. r4 c4-. | % 18
  r4 g,4-. r4 g,4-. | % 19
  r4 c4-. r4 c4-. | % 20
  r4 c4-.\< r4 c4-. | % 21
  r4 c4-. r4 c4-. | % 22
  r4 c4-. r4 c4-. | % 23
  r4 b,4-.\! r4 b,4-. | % 24
  \break
  \mark \default r4 g2--\p g4-- | % 25
  r4 aes2-- aes4-- | % 26
  r4 aes2-- aes4-- | % 27
  r4 b2-- b4-- | % 28
  r4 c'2--\> c'4-- | % 29
  r4 bes2-- bes4-- | % 30
  r4 b2--^\markup { \italic "rit." } b4-- | % 31
  r4 c'2--\!\mp c'4-- | % 32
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
  \mark \default aes2.--\mf | % 17
  bes2.-- \breathe | % 18
  g2.-- | % 19
  aes2.-- \breathe | % 20
  f2.--\< | % 21
  f2.-- \breathe | % 22
  g2.-- | % 23
  g2.--\! \breathe | % 24
  \break
  \mark \default aes2.--\f | % 25
  bes2.-- \breathe | % 26
  g2.-- | % 27
  aes2.-- \breathe | % 28
  f2.--\> | % 29
  f2.-- \breathe | % 30
  g2.--^\markup { \italic "rit." } | % 31
  aes2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 4 = 94 \mark \default r4 f2--\mp f4-- | % 1
  r4 g2-- g4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 g2-- g4-- | % 4
  r4 a2-- a4-- | % 5
  r4 g2-- g4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 f4-. r4 f4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \mark \default f1--\mf | % 17
  g1-- | % 18
  bes1-- \breathe | % 19
  g1-- | % 20
  a1--\< | % 21
  g1-- \breathe | % 22
  bes1-- | % 23
  c'1--\! | % 24
  \break
  \mark \default f4--\f f2-- \breathe f4-- | % 25
  g4-- g2-- g4-- | % 26
  bes4-- bes2-- bes4-- | % 27
  g4-- g2-- \breathe g4-- | % 28
  a4--\> a2-- a4-- | % 29
  bes4-- bes2-- bes4-- | % 30
  g4--^\markup { \italic "rit." } g2-- \breathe g4-- | % 31
  f4--\!\mp f2-- f4-- | % 32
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
  \mark \default r4 g4-.\mp r4 g4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \mark \default g1--\f | % 17
  fis1-- \breathe | % 18
  g1-- | % 19
  a1-- \breathe | % 20
  bes1--\< | % 21
  bes1-- \breathe | % 22
  c'1-- | % 23
  a1--\! \breathe | % 24
  \break
  \mark \default g2\mf g2 | % 25
  g2 g2 \breathe | % 26
  a2 a2 | % 27
  a2 a2 \breathe | % 28
  g4\> g4 g4 g4 | % 29
  g4 g4 g4 g4 \breathe | % 30
  a2.^\markup { \italic "rit." } a4 | % 31
  bes1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 41" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key bes \major \tempo "Moderato" 2 = 50 \mark \default f2\f f4 f4 | % 1
  f2 f2 | % 2
  f2 \breathe f4 f4 | % 3
  f2 f2 | % 4
  f4 f4 f4 f4 | % 5
  f2 \breathe f2 | % 6
  f2 f4 f4 | % 7
  f1 \breathe | % 8
  \break
  \key f \major \mark \default g4--\mp g2-- g4-- | % 9
  a4-- a2-- a4-- | % 10
  bes4-- bes2-- \breathe bes4-- | % 11
  bes4-- bes2-- bes4-- | % 12
  a4--\< a2-- a4-- | % 13
  bes4-- bes2-- \breathe bes4-- | % 14
  bes4-- bes2-- bes4-- | % 15
  a4--\! a2-- a4-- | % 16
  \break
  \key bes \major \mark \default f1--\f \breathe | % 17
  f1-- | % 18
  f1-- | % 19
  f1-- \breathe | % 20
  a1--\< | % 21
  a1-- | % 22
  bes1-- \breathe | % 23
  a1--\! | % 24
  \break
  \mark \default r4 f4-.\ff r4 f4-. | % 25
  r4 g4-. r4 g4-. | % 26
  r4 g4-. r4 g4-. | % 27
  r4 a4-. r4 a4-. | % 28
  r4 g4-.\> r4 g4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  r4 f4-.\!\mp r4 f4-. | % 32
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
  \mark \default r4 a4-.\mp r4 a4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \mark \default g1--\f | % 17
  a1-- \breathe | % 18
  g1-- | % 19
  a1-- \breathe | % 20
  b1--\< | % 21
  a1-- \breathe | % 22
  a1-- | % 23
  b1--\! \breathe | % 24
  \break
  \mark \default c'1\mf | % 25
  c'2 c'2 \breathe | % 26
  g1 | % 27
  a2 a2 \breathe | % 28
  a2\> a4 a4 | % 29
  a2 a4 a4 \breathe | % 30
  b2.^\markup { \italic "rit." } b4 | % 31
  c'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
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
  \mark \default c2.--\mf \breathe | % 17
  bes,2.-- | % 18
  c2.-- | % 19
  b,2.-- \breathe | % 20
  c2.--\< | % 21
  c2.-- | % 22
  c2.-- \breathe | % 23
  b,2.--\! | % 24
  \break
  \mark \default c'2.--\f | % 25
  f2.-- \breathe | % 26
  aes2.-- | % 27
  b2.-- | % 28
  c'2.--\> \breathe | % 29
  aes2.-- | % 30
  g2.--^\markup { \italic "rit." } | % 31
  g2.--\!\mp | % 32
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
  \key aes \major \mark \default r4 aes4-.\f r4 aes4-. | % 9
  r4 f4-. r4 f4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 aes4-. r4 aes4-. | % 12
  r4 aes4-.\< r4 aes4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 aes4-.\! r4 aes4-. | % 16
  \break
  \key f \minor \mark \default r4 aes4-. r4 aes4-. | % 17
  r4 g4-. r4 g4-. | % 18
  r4 aes4-. r4 aes4-. | % 19
  r4 f4-. r4 f4-. | % 20
  r4 f4-.\< r4 f4-. | % 21
  r4 aes4-. r4 aes4-. | % 22
  r4 f4-. r4 f4-. | % 23
  r4 g4-.\! r4 g4-. | % 24
  \break
  \mark \default r4 c'4-.\ff r4 c'4-. | % 25
  r4 aes4-. r4 aes4-. | % 26
  r4 aes4-. r4 aes4-. | % 27
  r4 g4-. r4 g4-. | % 28
  r4 f4-.\> r4 f4-. | % 29
  r4 f4-. r4 f4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 aes4-.\!\mp r4 aes4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key f \major \tempo "Moderato" 4 = 98 \mark \default r4 a2--\mp a4-- | % 1
  r4 g2-- g4-- | % 2
  r4 f2-- f4-- | % 3
  r4 f2-- f4-- | % 4
  r4 a2-- a4-- | % 5
  r4 g2-- g4-- | % 6
  r4 f2-- f4-- | % 7
  r4 f2-- f4-- | % 8
  \break
  \mark \default r4 a4-. r4 a4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 f4-. r4 f4-. | % 11
  r4 f4-. r4 f4-. | % 12
  r4 a4-.\< r4 a4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 f4-. r4 f4-. | % 15
  r4 f4-.\! r4 f4-. | % 16
  \break
  \mark \default a1--\mf | % 17
  g1-- | % 18
  f1-- \breathe | % 19
  f1-- | % 20
  a1--\< | % 21
  g1-- \breathe | % 22
  f1-- | % 23
  f1--\! | % 24
  \break
  \mark \default a4--\f a2-- \breathe a4-- | % 25
  g4-- g2-- g4-- | % 26
  f4-- f2-- f4-- | % 27
  f4-- f2-- \breathe f4-- | % 28
  f4--\> f2-- f4-- | % 29
  f4-- f2-- f4-- | % 30
  g4--^\markup { \italic "rit." } g2-- \breathe g4-- | % 31
  f4--\!\mp f2-- f4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key g \minor \tempo "Allegro" 4. = 68 \mark \default r8 bes8-.\mf bes8-. r8 bes8-. bes8-. | % 1
  r8 a8-. a8-. r8 a8-. a8-. | % 2
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 3
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 4
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 5
  r8 a8-. a8-. r8 a8-. a8-. | % 6
  r8 a8-. a8-. r8 a8-. a8-. | % 7
  r8 bes8-. bes8-. r8 bes8-. bes8-. \breathe | % 8
  \break
  \mark \default g4.\mp g4. | % 9
  a4. a4. | % 10
  a4. a4. | % 11
  bes4. bes4. \breathe | % 12
  g4.\< g4. | % 13
  g4. g4. | % 14
  g4. g4. | % 15
  a2.\! | % 16
  \break
  \mark \default r8 bes8-.\f bes8-. r8 bes8-. bes8-. | % 17
  r8 a8-. a8-. r8 a8-. a8-. | % 18
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 19
  r8 g8-. g8-. r8 g8-. g8-. | % 20
  r8 a8-.\< a8-. r8 a8-. a8-. | % 21
  r8 g8-. g8-. r8 g8-. g8-. | % 22
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 23
  r8 a8-.\! a8-. r8 a8-. a8-. | % 24
  \break
  \mark \default r8 a8-.\mf a8-. r8 a8-. a8-. | % 25
  r8 g8-. g8-. r8 g8-. g8-. | % 26
  r8 g8-. g8-. r8 g8-. g8-. | % 27
  r8 a8-. a8-. r8 a8-. a8-. | % 28
  r8 bes8-.\> bes8-. r8 bes8-. bes8-. | % 29
  r8 a8-. a8-. r8 a8-. a8-. | % 30
  r8 a8-.^\markup { \italic "rit." } a8-. r8 a8-. a8-. | % 31
  r8 bes8-.\!\mp bes8-. r8 bes8-. bes8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 47" opus = "Play the off-beats lightly so the groove bounces.  This piece uses syncopation: count them carefully before you play. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 102 \mark \default r4 a,4-.\mf r4 a,4-. | % 1
  b,4.-- b,8-. r2 | % 2
  r4 c4-. r4 c4-. | % 3
  b,4.-- b,8-. r2 | % 4
  r4 c4-. r4 c4-. | % 5
  b,4.-- b,8-. r2 | % 6
  r4 b,4-. r4 b,4-. | % 7
  c4.-- c8-. r2 | % 8
  \break
  \key c \major \mark \default r4 b,4-.\mp r4 b,4-. | % 9
  c4.-- c8-. r2 | % 10
  r4 a,4-. r4 a,4-. | % 11
  b,4.-- b,8-. r2 | % 12
  r4 c4-.\< r4 c4-. | % 13
  c4.-- c8-. r2 | % 14
  r4 c4-. r4 c4-. | % 15
  c4.--\! c8-. r2 | % 16
  \break
  \key a \minor \mark \default r4 a4-.\f r4 a4-. | % 17
  b4.-- b8-. r2 | % 18
  r4 g4-. r4 g4-. | % 19
  g4.-- g8-. r2 | % 20
  r4 g4-.\< r4 g4-. | % 21
  f4.-- f8-. r2 | % 22
  r4 a4-. r4 a4-. | % 23
  b4.--\! b8-. r2 | % 24
  \break
  \mark \default r4 a,4-.\mf r4 a,4-. | % 25
  a,4.-- a,8-. r2 | % 26
  r4 c4-. r4 c4-. | % 27
  b,4.-- b,8-. r2 | % 28
  r4 a,4-.\> r4 a,4-. | % 29
  a,4.-- a,8-. r2 | % 30
  r4 b,4-.^\markup { \italic "rit." } r4 b,4-. | % 31
  c4.--\!\mp c8-. r2 | % 32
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
  \mark \default g1--\mf | % 17
  g1-- \breathe | % 18
  aes1-- | % 19
  f1-- \breathe | % 20
  g1--\< | % 21
  c'1-- \breathe | % 22
  c'1-- | % 23
  bes1--\! \breathe | % 24
  \break
  \mark \default g4--\f g2-- g4-- | % 25
  g4-- g2-- \breathe g4-- | % 26
  aes4-- aes2-- aes4-- | % 27
  f4-- f2-- \breathe f4-- | % 28
  g4--\> g2-- g4-- | % 29
  c'4-- c'2-- \breathe c'4-- | % 30
  bes4--^\markup { \italic "rit." } bes2-- bes4-- | % 31
  bes4--\!\mp bes2-- \breathe bes4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key aes \major \tempo "Allegro" 4 = 100 \mark \default r4 aes2--\mp aes4-- | % 1
  r4 g2-- g4-- | % 2
  r4 aes2-- aes4-- | % 3
  r4 g2-- g4-- | % 4
  r4 aes2-- aes4-- | % 5
  r4 g2-- g4-- | % 6
  r4 f2-- f4-- | % 7
  r4 bes2-- bes4-- | % 8
  \break
  \mark \default r4 aes4-. r4 aes4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 aes4-. r4 aes4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 aes4-.\< r4 aes4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 f4-. r4 f4-. | % 15
  r4 bes4-.\! r4 bes4-. | % 16
  \break
  \mark \default aes1--\mf | % 17
  g1-- | % 18
  aes1-- \breathe | % 19
  g1-- | % 20
  aes1--\< | % 21
  g1-- \breathe | % 22
  f1-- | % 23
  bes1--\! | % 24
  \break
  \mark \default aes4--\f aes2-- \breathe aes4-- | % 25
  g4-- g2-- g4-- | % 26
  aes4-- aes2-- aes4-- | % 27
  g4-- g2-- \breathe g4-- | % 28
  aes4--\> aes2-- aes4-- | % 29
  aes4-- aes2-- aes4-- | % 30
  g4--^\markup { \italic "rit." } g2-- \breathe g4-- | % 31
  aes4--\!\mp aes2-- aes4-- | % 32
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
  \key f \major \mark \default r4 a4-.\mp r4 a4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 f4-. r4 f4-. | % 14
  r4 f4-. r4 f4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \key d \minor \mark \default a1--\f | % 17
  c'1-- \breathe | % 18
  c'1-- | % 19
  bes1-- \breathe | % 20
  a1--\< | % 21
  f1-- \breathe | % 22
  g1-- | % 23
  a1--\! \breathe | % 24
  \break
  \mark \default a2.\mf a4 | % 25
  a8 a4. a2 \breathe | % 26
  bes2. bes4 | % 27
  g8 g4. g2 \breathe | % 28
  f2.\> f4 | % 29
  bes2. \breathe bes4 | % 30
  a2.^\markup { \italic "rit." } a4 | % 31
  a1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 51" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  This piece uses sixteenth notes: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key f \major \tempo "Jig tempo" 4. = 60 \mark \default r8 f8-.\mf f8-. r8 f8-. f8-. | % 1
  r8 f8-. f8-. r8 f8-. f8-. | % 2
  r8 f8-. f8-. r8 f8-. f8-. | % 3
  r8 g8-. g8-. r8 g8-. g8-. | % 4
  r8 g8-. g8-. r8 g8-. g8-. | % 5
  r8 a8-. a8-. r8 a8-. a8-. | % 6
  r8 g8-. g8-. r8 g8-. g8-. | % 7
  r8 a8-. a8-. r8 a8-. a8-. \breathe | % 8
  \break
  \key c \major \mark \default e4.\mp e4. | % 9
  e2. | % 10
  d4. d4. | % 11
  d2. \breathe | % 12
  d4.\< d4. | % 13
  e4. e4. | % 14
  f4. f4. | % 15
  e2.\! | % 16
  \break
  \key f \major \mark \default r8 e8-.\f e8-. r8 e8-. e8-. | % 17
  r8 a8-. a8-. r8 a8-. a8-. | % 18
  r8 g8-. g8-. r8 g8-. g8-. | % 19
  r8 a8-. a8-. r8 a8-. a8-. | % 20
  r8 bes8-.\< bes8-. r8 bes8-. bes8-. | % 21
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 22
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 23
  r8 g8-.\! g8-. r8 g8-. g8-. | % 24
  \break
  \mark \default r8 f8-.\mf f8-. r8 f8-. f8-. | % 25
  r8 g8-. g8-. r8 g8-. g8-. | % 26
  r8 g8-. g8-. r8 g8-. g8-. | % 27
  r8 a8-. a8-. r8 a8-. a8-. | % 28
  r8 bes8-.\> bes8-. r8 bes8-. bes8-. | % 29
  r8 bes8-. bes8-. r8 bes8-. bes8-. | % 30
  r8 g8-.^\markup { \italic "rit." } g8-. r8 g8-. g8-. | % 31
  r8 a8-.\!\mp a8-. r8 a8-. a8-. | % 32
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
  \mark \default r4 g4-.\mp r4 g4-. | % 9
  g4.-- g8-. r2 | % 10
  r4 f4-. r4 f4-. | % 11
  f4.-- f8-. r2 | % 12
  r4 g4-.\< r4 g4-. | % 13
  g4.-- g8-. r2 | % 14
  r4 g4-. r4 g4-. | % 15
  fis4.--\! fis8-. r2 | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default r4 g4-.\f r4 g4-. | % 17
  fis4.-- fis8-. r2 | % 18
  r4 g4-. r4 g4-. | % 19
  a4.-- a8-. r2 | % 20
  r4 bes4-.\< r4 bes4-. | % 21
  a4.-- a8-. r2 | % 22
  r4 g4-. r4 g4-. | % 23
  fis4.--\! fis8-. r2 | % 24
  \break
  \mark \default r4 g4-.\mf r4 g4-. | % 25
  g4.-- g8-. r2 | % 26
  r4 a4-. r4 a4-. | % 27
  a4.-- a8-. r2 | % 28
  r4 g4-.\> r4 g4-. | % 29
  a4.-- a8-. r2 | % 30
  r4 a4-.^\markup { \italic "rit." } r4 a4-. | % 31
  bes4.--\!\mp bes8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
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
  \mark \default e1--\mf | % 17
  f1-- \breathe | % 18
  g1-- | % 19
  g1-- | % 20
  f1--\< \breathe | % 21
  f1-- | % 22
  e1-- | % 23
  e1--\! \breathe | % 24
  \break
  \mark \default c4--\f c2-- c4-- | % 25
  d4-- d2-- d4-- | % 26
  d4-- d2-- \breathe d4-- | % 27
  e4-- e2-- e4-- | % 28
  f4--\> f2-- f4-- \breathe | % 29
  d4-- d2-- d4-- | % 30
  b,4--^\markup { \italic "rit." } b,2-- b,4-- | % 31
  c4--\!\mp c2-- \breathe c4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key ees \major \tempo "Allegretto" 4 = 86 \mark \default r4 ees4-.\mf | % 1
  r4 ees4-. | % 2
  r4 ees4-. | % 3
  r4 f4-. | % 4
  r4 d4-. | % 5
  r4 ees4-. | % 6
  r4 f4-. | % 7
  r4 g4-. | % 8
  \break
  \key bes \major \mark \default f2\mp | % 9
  f2 | % 10
  g2 | % 11
  ees2 | % 12
  d2\< \breathe | % 13
  d2 | % 14
  ees2 | % 15
  d2\! | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 92 \mark \default g2--\mf | % 17
  g2-- | % 18
  f2-- \breathe | % 19
  g2-- | % 20
  g2--\< | % 21
  aes2-- | % 22
  aes2-- | % 23
  bes2--\! | % 24
  \break
  \mark \default r4 c4--\f | % 25
  r4 c4-- | % 26
  r4 d4-- | % 27
  r4 ees4-- | % 28
  r4 ees4--\> | % 29
  r4 f4-- | % 30
  r4 f4--^\markup { \italic "rit." } | % 31
  r4 g4--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key aes \major \tempo "Allegro" 4 = 82 \mark \default r4 aes2--\mp aes4-- | % 1
  r4 aes2-- aes4-- | % 2
  r4 g2-- g4-- | % 3
  r4 f2-- f4-- | % 4
  r4 ees2-- ees4-- | % 5
  r4 f2-- f4-- | % 6
  r4 ees2-- ees4-- | % 7
  r4 f2-- f4-- | % 8
  \break
  \mark \default r4 aes4-. r4 aes4-. | % 9
  r4 aes4-. r4 aes4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 f4-. r4 f4-. | % 12
  r4 ees4-.\< r4 ees4-. | % 13
  r4 f4-. r4 f4-. | % 14
  r4 ees4-. r4 ees4-. | % 15
  r4 f4-.\! r4 f4-. | % 16
  \break
  \mark \default aes1--\mf | % 17
  aes1-- | % 18
  g1-- \breathe | % 19
  f1-- | % 20
  ees1--\< | % 21
  f1-- \breathe | % 22
  ees1-- | % 23
  f1--\! | % 24
  \break
  \mark \default aes4--\f aes2-- \breathe aes4-- | % 25
  aes4-- aes2-- aes4-- | % 26
  g4-- g2-- g4-- | % 27
  f4-- f2-- \breathe f4-- | % 28
  aes4--\> aes2-- aes4-- | % 29
  aes4-- aes2-- aes4-- | % 30
  bes4--^\markup { \italic "rit." } bes2-- \breathe bes4-- | % 31
  aes4--\!\mp aes2-- aes4-- | % 32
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
  \mark \default r4 f4-.\mp r4 f4-. | % 9
  r4 f4-. r4 f4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 e4-. r4 e4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 f4-. r4 f4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 e4-.\! r4 e4-. | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default f1--\f | % 17
  g1-- \breathe | % 18
  a1-- | % 19
  bes1-- \breathe | % 20
  a1--\< | % 21
  a1-- \breathe | % 22
  g1-- | % 23
  e1--\! \breathe | % 24
  \break
  \mark \default e4\mf e2. | % 25
  f2 f4 f4 \breathe | % 26
  f4 f2. | % 27
  e2 e4 e4 \breathe | % 28
  d4\> d2. | % 29
  d4 d2. \breathe | % 30
  e2.^\markup { \italic "rit." } e4 | % 31
  f1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 57" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key bes \major \tempo "March" 4 = 114 \mark \default r4 f4-.\mf r4 f4-. | % 1
  r4 f4-. r4 f4-. | % 2
  r4 f4-. r4 f4-. | % 3
  r4 g4-. r4 g4-. | % 4
  r4 f4-. r4 f4-. | % 5
  r4 f4-. r4 f4-. | % 6
  r4 f4-. r4 f4-. | % 7
  r4 f4-. r4 f4-. | % 8
  \break
  \key f \major \mark \default r4 c4-.\f r4 c4-. | % 9
  r4 d4-. r4 d4-. | % 10
  r4 d4-. r4 d4-. | % 11
  r4 c4-. r4 c4-. | % 12
  r4 d4-.\< r4 d4-. | % 13
  r4 d4-. r4 d4-. | % 14
  r4 d4-. r4 d4-. | % 15
  r4 a,4-.\! r4 a,4-. | % 16
  \break
  \key bes \major \mark \default r4 f4-. r4 f4-. | % 17
  r4 f4-. r4 f4-. | % 18
  r4 f4-. r4 f4-. | % 19
  r4 f4-. r4 f4-. | % 20
  r4 ees4-.\< r4 ees4-. | % 21
  r4 d4-. r4 d4-. | % 22
  r4 ees4-. r4 ees4-. | % 23
  r4 f4-.\! r4 f4-. | % 24
  \break
  \mark \default r4 a4-.\ff r4 a4-. | % 25
  r4 bes4-. r4 bes4-. | % 26
  r4 bes4-. r4 bes4-. | % 27
  r4 a4-. r4 a4-. | % 28
  r4 bes4-.\> r4 bes4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 f4-.^\markup { \italic "rit." } r4 f4-. | % 31
  r4 f4-.\!\mp r4 f4-. | % 32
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
  \tempo "Più mosso" 4 = 66 \mark \default e2.--\mf \breathe | % 17
  g2.-- | % 18
  e2.-- | % 19
  g2.-- \breathe | % 20
  f2.--\< | % 21
  e2.-- | % 22
  f2.-- \breathe | % 23
  d2.--\! | % 24
  \break
  \mark \default g2.--\f | % 25
  g2.-- \breathe | % 26
  e2.-- | % 27
  g2.-- | % 28
  f2.--\> \breathe | % 29
  e2.-- | % 30
  g2.--^\markup { \italic "rit." } | % 31
  g2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegretto" 4 = 80 \mark \default r4 ees2--\mp ees4-- | % 1
  r4 f2-- f4-- | % 2
  r4 d2-- d4-- | % 3
  r4 d2-- d4-- | % 4
  r4 ees2-- ees4-- | % 5
  r4 c2-- c4-- | % 6
  r4 d2-- d4-- | % 7
  r4 d2-- d4-- | % 8
  \break
  \mark \default r4 ees4-. r4 ees4-. | % 9
  r4 f4-. r4 f4-. | % 10
  r4 d4-. r4 d4-. | % 11
  r4 d4-. r4 d4-. | % 12
  r4 ees4-.\< r4 ees4-. | % 13
  r4 c4-. r4 c4-. | % 14
  r4 d4-. r4 d4-. | % 15
  r4 d4-.\! r4 d4-. | % 16
  \break
  \mark \default ees1--\mf | % 17
  f1-- | % 18
  d1-- \breathe | % 19
  d1-- | % 20
  ees1--\< | % 21
  c1-- \breathe | % 22
  d1-- | % 23
  d1--\! | % 24
  \break
  \mark \default ees4--\f ees2-- \breathe ees4-- | % 25
  f4-- f2-- f4-- | % 26
  f4-- f2-- f4-- | % 27
  g4-- g2-- \breathe g4-- | % 28
  g4--\> g2-- g4-- | % 29
  aes4-- aes2-- aes4-- | % 30
  g4--^\markup { \italic "rit." } g2-- \breathe g4-- | % 31
  g4--\!\mp g2-- g4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \minor \tempo "Medium swing" 4 = 106 \mark \default r4 aes4-.\mf r4 aes4-. | % 1
  g4.-- g8-. r2 | % 2
  r4 g4-. r4 g4-. | % 3
  f4.-- f8-. r2 | % 4
  r4 f4-. r4 f4-. | % 5
  g4.-- g8-. r2 | % 6
  r4 g4-. r4 g4-. | % 7
  aes4.-- aes8-. r2 | % 8
  \break
  \key aes \major \mark \default r4 c4-.\mp r4 c4-. | % 9
  des4.-- des8-. r2 | % 10
  r4 ees4-. r4 ees4-. | % 11
  ees4.-- ees8-. r2 | % 12
  r4 f4-.\< r4 f4-. | % 13
  f4.-- f8-. r2 | % 14
  r4 f4-. r4 f4-. | % 15
  c4.--\! c8-. r2 | % 16
  \break
  \key f \minor \tempo "Più mosso" 4 = 114 \mark \default r4 aes4-.\f r4 aes4-. | % 17
  g4.-- g8-. r2 | % 18
  r4 aes4-. r4 aes4-. | % 19
  g4.-- g8-. r2 | % 20
  r4 f4-.\< r4 f4-. | % 21
  f4.-- f8-. r2 | % 22
  r4 f4-. r4 f4-. | % 23
  e4.--\! e8-. r2 | % 24
  \break
  \mark \default r4 f4-.\mf r4 f4-. | % 25
  f4.-- f8-. r2 | % 26
  r4 g4-. r4 g4-. | % 27
  g4.-- g8-. r2 | % 28
  r4 f4-.\> r4 f4-. | % 29
  g4.-- g8-. r2 | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  aes4.--\!\mp aes8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 61" opus = "The dotted rhythms bounce: play the short note short and light.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 6/8 \key aes \major \tempo "Allegro" 4. = 70 \mark \default r8 ees8-.\mf ees8-. r8 ees8-. ees8-. | % 1
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 2
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 3
  r8 des8-. des8-. r8 des8-. des8-. | % 4
  r8 f8-. f8-. r8 f8-. f8-. | % 5
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 6
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 7
  r8 ees8-. ees8-. r8 ees8-. ees8-. \breathe | % 8
  \break
  \mark \default c4.\mp c4. | % 9
  bes,4. bes,4. | % 10
  bes,4. bes,4. | % 11
  f4. f4. | % 12
  f4.\< f4. \breathe | % 13
  ees4. ees4. | % 14
  des4. des4. | % 15
  ees2.\! | % 16
  \break
  \mark \default r8 c8-.\f c8-. r8 c8-. c8-. | % 17
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 18
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 19
  r8 des8-. des8-. r8 des8-. des8-. | % 20
  r8 ees8-.\< ees8-. r8 ees8-. ees8-. | % 21
  r8 f8-. f8-. r8 f8-. f8-. | % 22
  r8 f8-. f8-. r8 f8-. f8-. | % 23
  r8 g8-.\! g8-. r8 g8-. g8-. | % 24
  \break
  \mark \default r8 bes,8-.\mf bes,8-. r8 bes,8-. bes,8-. | % 25
  r8 f8-. f8-. r8 f8-. f8-. | % 26
  r8 f8-. f8-. r8 f8-. f8-. | % 27
  r8 ees8-. ees8-. r8 ees8-. ees8-. | % 28
  r8 c8-.\> c8-. r8 c8-. c8-. | % 29
  r8 des8-. des8-. r8 des8-. des8-. | % 30
  r8 ees8-.^\markup { \italic "rit." } ees8-. r8 ees8-. ees8-. | % 31
  r8 ees8-.\!\mp ees8-. r8 ees8-. ees8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key c \minor \tempo "Tempo di valse" 4 = 108 \mark \default r4 g4-.\mp g4-. | % 1
  r4 aes4-. aes4-. | % 2
  r4 f4-. f4-. | % 3
  r4 g4-. g4-. | % 4
  r4 g4-. g4-. | % 5
  r4 aes4-. aes4-. | % 6
  r4 g4-. g4-. | % 7
  r4 g4-. g4-. | % 8
  \break
  \mark \default r4 aes4-.\mf aes4-. | % 9
  r4 g4-. g4-. | % 10
  r4 g4-. g4-. | % 11
  r4 g4-. g4-. | % 12
  r4 g4-.\< g4-. | % 13
  r4 aes4-. aes4-. | % 14
  r4 g4-. g4-. | % 15
  r4 g4-.\! g4-. | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default r4 ees4-.\f ees4-. | % 17
  r4 c4-. c4-. | % 18
  r4 d4-. d4-. | % 19
  r4 ees4-. ees4-. | % 20
  r4 f4-.\< f4-. | % 21
  r4 g4-. g4-. | % 22
  r4 f4-. f4-. | % 23
  r4 d4-.\! d4-. | % 24
  \break
  \mark \default g2.\mf | % 25
  g2. | % 26
  g2. | % 27
  aes2. | % 28
  aes2.\> \breathe | % 29
  aes2. | % 30
  g2^\markup { \italic "rit." } g4 | % 31
  g2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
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
  \mark \default f2.--\mf \breathe | % 17
  g2.-- | % 18
  g2.-- | % 19
  f2.-- \breathe | % 20
  f2.--\< | % 21
  g2.-- | % 22
  g2.-- \breathe | % 23
  a2.--\! | % 24
  \break
  \mark \default d2.--\f | % 25
  d2.-- \breathe | % 26
  ees2.-- | % 27
  c2.-- | % 28
  bes,2.--\> \breathe | % 29
  bes,2.-- | % 30
  c2.--^\markup { \italic "rit." } | % 31
  d2.--\!\mp | % 32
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
  \key g \major \mark \default r8 d8-.\mp r8 d8-. r8 d8-. r8 d8-. | % 9
  r8 d8-. r8 d8-. r4 d4-. | % 10
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 11
  r8 e8-. r8 e8-. r4 e4-. | % 12
  r8 g8-.\< r8 g8-. r8 g8-. r8 g8-. | % 13
  r8 g8-. r8 g8-. r4 g4-. | % 14
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 15
  r8 g8-.\! r8 g8-. r4 g4-. | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 112 \mark \default r8 g8-.\mf r8 g8-. r8 g8-. r8 g8-. | % 17
  r8 g8-. r8 g8-. r4 g4-. | % 18
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 19
  r8 g8-. r8 g8-. r4 g4-. | % 20
  r8 f8-.\< r8 f8-. r8 f8-. r8 f8-. | % 21
  r8 g8-. r8 g8-. r4 g4-. | % 22
  r8 e8-. r8 e8-. r8 e8-. r8 e8-. | % 23
  r8 d8-.\! r8 d8-. r4 d4-. | % 24
  \break
  \mark \default r8 a8-.\f r8 a8-. r8 a8-. r8 a8-. | % 25
  r8 a8-. r8 a8-. r4 a4-. | % 26
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 27
  r8 g8-. r8 g8-. r4 g4-. | % 28
  r8 a8-.\> r8 a8-. r8 a8-. r8 a8-. | % 29
  r8 a8-. r8 a8-. r4 a4-. | % 30
  r8 g8-.^\markup { \italic "rit." } r8 g8-. r8 g8-. r8 g8-. | % 31
  r8 g8-.\!\mp r8 g8-. r4 g4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key g \minor \tempo "Allegretto" 4 = 98 \mark \default r4 bes2--\mp bes4-- | % 1
  r4 a2-- a4-- | % 2
  r4 bes2-- bes4-- | % 3
  r4 a2-- a4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 a2-- a4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 a2-- a4-- | % 8
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 a4-. r4 a4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \mark \default bes1--\mf | % 17
  a1-- | % 18
  bes1-- \breathe | % 19
  a1-- | % 20
  bes1--\< | % 21
  a1-- | % 22
  bes1-- \breathe | % 23
  a1--\! | % 24
  \break
  \mark \default d4--\f d2-- d4-- | % 25
  f4-- f2-- f4-- | % 26
  g4-- g2-- \breathe g4-- | % 27
  fis4-- fis2-- fis4-- | % 28
  g4--\> g2-- g4-- | % 29
  g4-- g2-- g4-- \breathe | % 30
  a4--^\markup { \italic "rit." } a2-- a4-- | % 31
  bes4--\!\mp bes2-- bes4-- | % 32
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
  \mark \default r4 f4-.\mp r4 f4-. | % 9
  d4.-- d8-. r2 | % 10
  r4 e4-. r4 e4-. | % 11
  f4.-- f8-. r2 | % 12
  r4 e4-.\< r4 e4-. | % 13
  g4.-- g8-. r2 | % 14
  r4 e4-. r4 e4-. | % 15
  e4.--\! e8-. r2 | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default r4 e4-.\f r4 e4-. | % 17
  g4.-- g8-. r2 | % 18
  r4 g4-. r4 g4-. | % 19
  g4.-- g8-. r2 | % 20
  r4 g4-.\< r4 g4-. | % 21
  a4.-- a8-. r2 | % 22
  r4 a4-. r4 a4-. | % 23
  gis4.--\! gis8-. r2 | % 24
  \break
  \mark \default r4 c4-.\mf r4 c4-. | % 25
  c4.-- c8-. r2 | % 26
  r4 c4-. r4 c4-. | % 27
  b,4.-- b,8-. r2 | % 28
  r4 c4-.\> r4 c4-. | % 29
  b,4.-- b,8-. r2 | % 30
  r4 b,4-.^\markup { \italic "rit." } r4 b,4-. | % 31
  c4.--\!\mp c8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 67" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key f \major \tempo "Alla marcia" 4 = 100 \mark \default r8 a8-.\mf r8 a8-. | % 1
  r8 a8-. r8 a8-. | % 2
  r8 g8-. r8 g8-. | % 3
  r8 f8-. r8 f8-. | % 4
  r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. | % 6
  r8 e8-. r8 e8-. | % 7
  r8 f8-. r8 f8-. | % 8
  \break
  \key c \major \mark \default r8 e8-.\f r8 e8-. | % 9
  r8 e8-. r8 e8-. | % 10
  r8 f8-. r8 f8-. | % 11
  r8 f8-. r8 f8-. | % 12
  r8 g8-.\< r8 g8-. | % 13
  r8 a8-. r8 a8-. | % 14
  r8 f8-. r8 f8-. | % 15
  r8 e8-.\! r8 e8-. | % 16
  \break
  \key f \major \mark \default r8 a8-. r8 a8-. | % 17
  r8 a8-. r8 a8-. | % 18
  r8 g8-. r8 g8-. | % 19
  r8 f8-. r8 f8-. | % 20
  r8 g8-.\< r8 g8-. | % 21
  r8 f8-. r8 f8-. | % 22
  r8 d8-. r8 d8-. | % 23
  r8 e8-.\! r8 e8-. | % 24
  \break
  \mark \default r8 e8-.\ff r8 e8-. | % 25
  r8 g8-. r8 g8-. | % 26
  r8 f8-. r8 f8-. | % 27
  r8 f8-. r8 f8-. | % 28
  r8 f8-.\> r8 f8-. | % 29
  r8 g8-. r8 g8-. | % 30
  r8 g8-.^\markup { \italic "rit." } r8 g8-. | % 31
  r8 a8-.\!\mp r8 a8-. | % 32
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
  \tempo "Più mosso" 4 = 69 \mark \default d1--\mf | % 17
  e1-- \breathe | % 18
  e1-- | % 19
  fis1-- | % 20
  g1--\< \breathe | % 21
  g1-- | % 22
  a1-- | % 23
  fis1--\! \breathe | % 24
  \break
  \mark \default g4--\f g2-- g4-- | % 25
  g4-- g2-- g4-- | % 26
  g4-- g2-- \breathe g4-- | % 27
  a4-- a2-- a4-- | % 28
  g4--\> g2-- g4-- \breathe | % 29
  g4-- g2-- g4-- | % 30
  fis4--^\markup { \italic "rit." } fis2-- fis4-- | % 31
  g4--\!\mp g2-- \breathe g4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \minor \tempo "Moderato" 4 = 100 \mark \default r4 b,2--\mp b,4-- | % 1
  r4 c2-- c4-- | % 2
  r4 d2-- d4-- | % 3
  r4 dis2-- dis4-- | % 4
  r4 e2-- e4-- | % 5
  r4 e2-- e4-- | % 6
  r4 fis2-- fis4-- | % 7
  r4 fis2-- fis4-- | % 8
  \break
  \mark \default r4 b,4-. r4 b,4-. | % 9
  r4 c4-. r4 c4-. | % 10
  r4 d4-. r4 d4-. | % 11
  r4 dis4-. r4 dis4-. | % 12
  r4 e4-.\< r4 e4-. | % 13
  r4 e4-. r4 e4-. | % 14
  r4 fis4-. r4 fis4-. | % 15
  r4 fis4-.\! r4 fis4-. | % 16
  \break
  \mark \default b,1--\mf | % 17
  c1-- | % 18
  d1-- \breathe | % 19
  dis1-- | % 20
  e1--\< | % 21
  e1-- | % 22
  fis1-- \breathe | % 23
  fis1--\! | % 24
  \break
  \mark \default e4--\f e2-- e4-- | % 25
  e4-- e2-- e4-- | % 26
  fis4-- fis2-- \breathe fis4-- | % 27
  fis4-- fis2-- fis4-- | % 28
  g4--\> g2-- g4-- | % 29
  a4-- a2-- a4-- \breathe | % 30
  fis4--^\markup { \italic "rit." } fis2-- fis4-- | % 31
  g4--\!\mp g2-- g4-- | % 32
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
  \key bes \major \mark \default r4 d4-.\mf d4-. | % 9
  r4 d4-. d4-. | % 10
  r4 ees4-. ees4-. | % 11
  r4 f4-. f4-. | % 12
  r4 f4-.\< f4-. | % 13
  r4 g4-. g4-. | % 14
  r4 d4-. d4-. | % 15
  r4 d4-.\! d4-. | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 125 \mark \default r4 g4-.\f g4-. | % 17
  r4 g4-. g4-. | % 18
  r4 g4-. g4-. | % 19
  r4 g4-. g4-. | % 20
  r4 g4-.\< g4-. | % 21
  r4 aes4-. aes4-. | % 22
  r4 aes4-. aes4-. | % 23
  r4 bes4-.\! bes4-. | % 24
  \break
  \mark \default aes2\mf aes4 | % 25
  f8 f4 f4. | % 26
  ees2 ees4 | % 27
  d8 d4 d4. | % 28
  c2\> \breathe c4 | % 29
  c2 c4 | % 30
  bes,2^\markup { \italic "rit." } bes,4 | % 31
  bes,2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 71" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \major \tempo "Rhumba" 4 = 102 \mark \default r8 g8-.\mf r8 g8-. r8 g8-. r8 g8-. | % 1
  r8 g8-. r8 g8-. r4 g4-. | % 2
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 3
  r8 g8-. r8 g8-. r4 g4-. | % 4
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 5
  r8 a8-. r8 a8-. r4 a4-. | % 6
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 7
  r8 b8-. r8 b8-. r4 b4-. | % 8
  \break
  \mark \default r8 g8-.\mp r8 g8-. r8 g8-. r8 g8-. | % 9
  r8 a8-. r8 a8-. r4 a4-. | % 10
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 11
  r8 g8-. r8 g8-. r4 g4-. | % 12
  r8 g8-.\< r8 g8-. r8 g8-. r8 g8-. | % 13
  r8 g8-. r8 g8-. r4 g4-. | % 14
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 15
  r8 fis8-.\! r8 fis8-. r4 fis4-. | % 16
  \break
  \mark \default r8 g8-.\mf r8 g8-. r8 g8-. r8 g8-. | % 17
  r8 e8-. r8 e8-. r4 e4-. | % 18
  r8 fis8-. r8 fis8-. r8 fis8-. r8 fis8-. | % 19
  r8 e8-. r8 e8-. r4 e4-. | % 20
  r8 d8-.\< r8 d8-. r8 d8-. r8 d8-. | % 21
  r8 b,8-. r8 b,8-. r4 b,4-. | % 22
  r8 b,8-. r8 b,8-. r8 b,8-. r8 b,8-. | % 23
  r8 a,8-.\! r8 a,8-. r4 a,4-. | % 24
  \break
  \mark \default r8 b,8-.\f r8 b,8-. r8 b,8-. r8 b,8-. | % 25
  r8 b,8-. r8 b,8-. r4 b,4-. | % 26
  r8 c8-. r8 c8-. r8 c8-. r8 c8-. | % 27
  r8 c8-. r8 c8-. r4 c4-. | % 28
  r8 e8-.\> r8 e8-. r8 e8-. r8 e8-. | % 29
  r8 e8-. r8 e8-. r4 e4-. | % 30
  r8 fis8-.^\markup { \italic "rit." } r8 fis8-. r8 fis8-. r8 fis8-. | % 31
  r8 g8-.\!\mp r8 g8-. r4 g4-. | % 32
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
  \time 3/4 \tempo "Tempo" 4 = 126 \mark \default r4 e4-.\mp e4-. | % 9
  r4 d4-. d4-. | % 10
  r4 d4-. d4-. | % 11
  r4 d4-. d4-. | % 12
  r4 d4-.\< d4-. | % 13
  r4 e4-. e4-. | % 14
  r4 e4-. e4-. | % 15
  r4 dis4-.\! dis4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 136 \mark \default r4 e4->\f r4 e4-> | % 17
  r4 e4-> r4 e4-> | % 18
  r4 fis4-> r4 fis4-> | % 19
  r4 g4-> r4 g8-> g8-> | % 20
  r4 a4->\< r4 a4-> | % 21
  r4 b4-> r4 b4-> | % 22
  r4 a4-> r4 a4-> | % 23
  r4 fis4->\! r4 fis8-> fis8-> | % 24
  \break
  \mark \default r4 g4->\ff r4 g4-> | % 25
  r4 g4-> r4 g4-> | % 26
  r4 a4-> r4 a4-> | % 27
  r4 a4-> r4 a8-> a8-> | % 28
  r4 g4->\> r4 g4-> | % 29
  r4 fis4-> r4 fis4-> | % 30
  r4 fis4->^\markup { \italic "rit." } r4 fis4-> | % 31
  r4 g4->\!\mp r4 g8-> g8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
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
  \mark \default f1--\mf | % 17
  f1-- \breathe | % 18
  d1-- | % 19
  d1-- \breathe | % 20
  bes,1--\< | % 21
  bes,1-- \breathe | % 22
  bes,1-- | % 23
  a,1--\! \breathe | % 24
  \break
  \mark \default f4--\f f2-- f4-- | % 25
  f4-- f2-- f4-- \breathe | % 26
  bes4-- bes2-- bes4-- | % 27
  a4-- a2-- a4-- \breathe | % 28
  g4--\> g2-- g4-- | % 29
  f4-- f2-- f4-- \breathe | % 30
  f4--^\markup { \italic "rit." } f2-- f4-- | % 31
  f4--\!\mp f2-- f4-- | % 32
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
  \key g \major \mark \default r4 d4-.\f r4 d4-. | % 9
  r4 d4-. r4 d4-. | % 10
  r4 e4-. r4 e4-. | % 11
  r4 e4-. r4 e4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \key c \major \tempo "Più mosso" 4 = 120 \mark \default r4 e4-. r4 e4-. | % 17
  r4 e4-. r4 e4-. | % 18
  r4 e4-. r4 e4-. | % 19
  r4 e4-. r4 e4-. | % 20
  r4 f4-.\< r4 f4-. | % 21
  r4 d4-. r4 d4-. | % 22
  r4 d4-. r4 d4-. | % 23
  r4 b,4-.\! r4 b,4-. | % 24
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

\bookpart {  \header { title = "No. 75" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 88 \mark \default r4 g2--\mp g4-- | % 1
  r4 g2-- g4-- | % 2
  r4 a2-- a4-- | % 3
  r4 a2-- a4-- | % 4
  r4 g2-- g4-- | % 5
  r4 g2-- g4-- | % 6
  r4 a2-- a4-- | % 7
  r4 a2-- a4-- | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  r4 g4-. r4 g4-. | % 10
  r4 a4-. r4 a4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 a4-.\! r4 a4-. | % 16
  \break
  \mark \default g1--\mf | % 17
  g1-- | % 18
  a1-- \breathe | % 19
  a1-- | % 20
  g1--\< | % 21
  g1-- \breathe | % 22
  a1-- | % 23
  a1--\! | % 24
  \break
  \mark \default g4--\f g2-- g4-- \breathe | % 25
  g4-- g2-- g4-- | % 26
  a4-- a2-- a4-- | % 27
  a4-- a2-- a4-- \breathe | % 28
  bes4--\> bes2-- bes4-- | % 29
  g4-- g2-- g4-- | % 30
  a4--^\markup { \italic "rit." } a2-- a4-- \breathe | % 31
  bes4--\!\mp bes2-- bes4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 3/4 \key a \minor \tempo "Moderato waltz" 4 = 116 \mark \default r4 c4-.\mp c4-. | % 1
  r4 b,4-. b,4-. | % 2
  r4 a,4-. a,4-. | % 3
  r4 c4-. c4-. | % 4
  r4 c4-. c4-. | % 5
  r4 e4-. e4-. | % 6
  r4 e4-. e4-. | % 7
  r4 e4-. e4-. | % 8
  \break
  \mark \default r4 e4-.\mf e4-. | % 9
  r4 e4-. e4-. | % 10
  r4 f4-. f4-. | % 11
  r4 e4-. e4-. | % 12
  r4 c4-.\< c4-. | % 13
  r4 c4-. c4-. | % 14
  r4 d4-. d4-. | % 15
  r4 b,4-.\! b,4-. | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default r4 c4-.\f c4-. | % 17
  r4 d4-. d4-. | % 18
  r4 e4-. e4-. | % 19
  r4 f4-. f4-. | % 20
  r4 e4-.\< e4-. | % 21
  r4 c4-. c4-. | % 22
  r4 d4-. d4-. | % 23
  r4 b,4-.\! b,4-. | % 24
  \break
  \mark \default b,4\mf b,2 | % 25
  c2 c4 | % 26
  c4 c2 | % 27
  b,2 b,4 | % 28
  a,4\> a,2 \breathe | % 29
  a,4 a,2 | % 30
  b,2^\markup { \italic "rit." } b,4 | % 31
  c2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 77" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key ees \major \tempo "Moderato" 2 = 52 \mark \default g8\f g4. g2 | % 1
  g2 g2 | % 2
  ees8 ees4. ees2 | % 3
  ees2 \breathe ees2 | % 4
  ees8 ees4. ees2 | % 5
  f2 f2 | % 6
  f8 f4. f2 \breathe | % 7
  g1 | % 8
  \break
  \key bes \major \mark \default f4--\mp f2-- f4-- | % 9
  g4-- g2-- g4-- | % 10
  f4-- f2-- \breathe f4-- | % 11
  f4-- f2-- f4-- | % 12
  f4--\< f2-- f4-- | % 13
  g4-- g2-- g4-- | % 14
  d4-- d2-- \breathe d4-- | % 15
  d4--\! d2-- d4-- | % 16
  \break
  \key ees \major \mark \default ees1--\f | % 17
  f1-- | % 18
  d1-- \breathe | % 19
  d1-- | % 20
  f1--\< | % 21
  f1-- | % 22
  f1-- \breathe | % 23
  d1--\! | % 24
  \break
  \mark \default r4 bes,4-.\ff r4 bes,4-. | % 25
  r4 bes,4-. r4 bes,4-. | % 26
  r4 c4-. r4 c4-. | % 27
  r4 c4-. r4 c4-. | % 28
  r4 c4-.\> r4 c4-. | % 29
  r4 c4-. r4 c4-. | % 30
  r4 bes,4-.^\markup { \italic "rit." } r4 bes,4-. | % 31
  r4 bes,4-.\!\mp r4 bes,4-. | % 32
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
  \tempo "Più mosso" 4 = 62 \mark \default ees2.--\mf \breathe | % 17
  f2.-- | % 18
  f2.-- | % 19
  ees2.-- \breathe | % 20
  ees2.--\< | % 21
  f2.-- | % 22
  f2.-- \breathe | % 23
  g2.--\! | % 24
  \break
  \mark \default c2.--\f | % 25
  des2.-- \breathe | % 26
  f2.-- | % 27
  g2.-- | % 28
  aes2.--\> \breathe | % 29
  aes2.-- | % 30
  bes2.--^\markup { \italic "rit." } | % 31
  aes2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \minor \tempo "Allegro" 4 = 90 \mark \default r4 ees2--\mp ees4-- | % 1
  r4 ees2-- ees4-- | % 2
  r4 f2-- f4-- | % 3
  r4 d2-- d4-- | % 4
  r4 ees2-- ees4-- | % 5
  r4 aes2-- aes4-- | % 6
  r4 aes2-- aes4-- | % 7
  r4 g2-- g4-- | % 8
  \break
  \mark \default r4 ees4-. r4 ees4-. | % 9
  r4 ees4-. r4 ees4-. | % 10
  r4 f4-. r4 f4-. | % 11
  r4 d4-. r4 d4-. | % 12
  r4 ees4-.\< r4 ees4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \mark \default ees1--\mf | % 17
  ees1-- | % 18
  f1-- \breathe | % 19
  d1-- | % 20
  ees1--\< | % 21
  aes1-- \breathe | % 22
  aes1-- | % 23
  g1--\! | % 24
  \break
  \mark \default ees4--\f ees2-- ees4-- \breathe | % 25
  ees4-- ees2-- ees4-- | % 26
  f4-- f2-- f4-- | % 27
  d4-- d2-- d4-- \breathe | % 28
  ees4--\> ees2-- ees4-- | % 29
  f4-- f2-- f4-- | % 30
  d4--^\markup { \italic "rit." } d2-- d4-- \breathe | % 31
  ees4--\!\mp ees2-- ees4-- | % 32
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
  \key f \major \mark \default r4 g4->\mp r4 g4-> | % 9
  r4 a4-> r4 a4-> | % 10
  r4 g4-> r4 g4-> | % 11
  r4 g4-> r4 g8-> g8-> | % 12
  r4 a4->\< r4 a4-> | % 13
  r4 a4-> r4 a4-> | % 14
  r4 bes4-> r4 bes4-> | % 15
  r4 a4->\! r4 a8-> a8-> | % 16
  \break
  \key d \minor \tempo "Più mosso" 4 = 136 \mark \default r4 f4->\f r4 f4-> | % 17
  r4 e4-> r4 e4-> | % 18
  r4 a4-> r4 a4-> | % 19
  r4 g4-> r4 g8-> g8-> | % 20
  r4 g4->\< r4 g4-> | % 21
  r4 g4-> r4 g4-> | % 22
  r4 g4-> r4 g4-> | % 23
  r4 e4->\! r4 e8-> e8-> | % 24
  \break
  \mark \default r4 d4->\ff r4 d4-> | % 25
  r4 d4-> r4 d4-> | % 26
  r4 f4-> r4 f4-> | % 27
  r4 e4-> r4 e8-> e8-> | % 28
  r4 d4->\> r4 d4-> | % 29
  r4 d4-> r4 d4-> | % 30
  r4 e4->^\markup { \italic "rit." } r4 e4-> | % 31
  r4 f4->\!\mp r4 f8-> f8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 81" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key c \minor \tempo "March" 4 = 108 \mark \default r4 ees4-.\mf r4 ees4-. | % 1
  r4 ees4-. r4 ees4-. | % 2
  r4 f4-. r4 f4-. | % 3
  r4 f4-. r4 f4-. | % 4
  r4 g4-. r4 g4-. | % 5
  r4 g4-. r4 g4-. | % 6
  r4 g4-. r4 g4-. | % 7
  r4 g4-. r4 g4-. | % 8
  \break
  \key ees \major \mark \default r4 bes4-.\f r4 bes4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 bes4-. r4 bes4-. | % 11
  r4 aes4-. r4 aes4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 aes4-. r4 aes4-. | % 14
  r4 aes4-. r4 aes4-. | % 15
  r4 g4-.\! r4 g4-. | % 16
  \break
  \key c \minor \mark \default r4 g4-. r4 g4-. | % 17
  r4 g4-. r4 g4-. | % 18
  r4 g4-. r4 g4-. | % 19
  r4 g4-. r4 g4-. | % 20
  r4 aes4-.\< r4 aes4-. | % 21
  r4 aes4-. r4 aes4-. | % 22
  r4 f4-. r4 f4-. | % 23
  r4 d4-.\! r4 d4-. | % 24
  \break
  \mark \default r4 g4-.\ff r4 g4-. | % 25
  r4 g4-. r4 g4-. | % 26
  r4 f4-. r4 f4-. | % 27
  r4 aes4-. r4 aes4-. | % 28
  r4 aes4-.\> r4 aes4-. | % 29
  r4 bes4-. r4 bes4-. | % 30
  r4 g4-.^\markup { \italic "rit." } r4 g4-. | % 31
  r4 g4-.\!\mp r4 g4-. | % 32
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
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default r4 a4-.\mp a4-. | % 9
  r4 a4-. a4-. | % 10
  r4 bes4-. bes4-. | % 11
  r4 a4-. a4-. | % 12
  r4 f4-.\< f4-. | % 13
  r4 f4-. f4-. | % 14
  r4 g4-. g4-. | % 15
  r4 e4-.\! e4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default f4--\mf f2-- f4-- | % 17
  e4-- e2-- e4-- | % 18
  f4-- f2-- f4-- \breathe | % 19
  e4-- e2-- e4-- | % 20
  f4--\< f2-- f4-- | % 21
  f4-- f2-- f4-- | % 22
  g4-- g2-- \breathe g4-- | % 23
  e4--\! e2-- e4-- | % 24
  \break
  \mark \default f1--\f | % 25
  f1-- | % 26
  d1-- \breathe | % 27
  d1-- | % 28
  d1--\> | % 29
  d1-- | % 30
  e1--^\markup { \italic "rit." } \breathe | % 31
  f1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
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
  \mark \default a2.--\mf \breathe | % 17
  bes2.-- | % 18
  a2.-- | % 19
  g2.-- \breathe | % 20
  a2.--\< | % 21
  bes2.-- | % 22
  bes2.-- \breathe | % 23
  g2.--\! | % 24
  \break
  \mark \default f2.--\f | % 25
  f2.-- \breathe | % 26
  f2.-- | % 27
  e2.-- | % 28
  f2.--\> \breathe | % 29
  f2.-- | % 30
  g2.--^\markup { \italic "rit." } | % 31
  a2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key d \major \tempo "Maestoso" 2 = 52 \mark \default a2.\f a4 | % 1
  a4 a4 a2 | % 2
  a2. a4 | % 3
  a4 a4 a2 \breathe | % 4
  a2. a4 | % 5
  a4 a4 a2 | % 6
  a2. a4 | % 7
  fis1 \breathe | % 8
  \break
  \key a \major \mark \default cis4--\mp cis2-- cis4-- | % 9
  cis4-- cis2-- cis4-- | % 10
  d4-- d2-- d4-- | % 11
  e4-- e2-- \breathe e4-- | % 12
  e4--\< e2-- e4-- | % 13
  fis4-- fis2-- fis4-- | % 14
  d4-- d2-- d4-- | % 15
  cis4--\! cis2-- \breathe cis4-- | % 16
  \break
  \key d \major \tempo "Più mosso" 2 = 56 \mark \default a1--\f | % 17
  a1-- | % 18
  a1-- | % 19
  a1-- \breathe | % 20
  a1--\< | % 21
  a1-- | % 22
  fis1-- | % 23
  e1--\! | % 24
  \break
  \mark \default r4 b4-.\ff r4 b4-. | % 25
  r4 b4-. r4 b4-. | % 26
  r4 b4-. r4 b4-. | % 27
  r4 a4-. r4 a4-. | % 28
  r4 g4-.\> r4 g4-. | % 29
  r4 g4-. r4 g4-. | % 30
  r4 e4-.^\markup { \italic "rit." } r4 e4-. | % 31
  r4 fis4-.\!\mp r4 fis4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key e \minor \tempo "Allegro" 4 = 92 \mark \default r4 e2--\mp e4-- | % 1
  r4 fis2-- fis4-- | % 2
  r4 e2-- e4-- | % 3
  r4 fis2-- fis4-- | % 4
  r4 g2-- g4-- | % 5
  r4 fis2-- fis4-- | % 6
  r4 g2-- g4-- | % 7
  r4 b2-- b4-- | % 8
  \break
  \mark \default r4 e4-. r4 e4-. | % 9
  r4 fis4-. r4 fis4-. | % 10
  r4 e4-. r4 e4-. | % 11
  r4 fis4-. r4 fis4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 fis4-. r4 fis4-. | % 14
  r4 g4-. r4 g4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \mark \default e1--\mf | % 17
  fis1-- | % 18
  e1-- \breathe | % 19
  fis1-- | % 20
  g1--\< | % 21
  fis1-- \breathe | % 22
  g1-- | % 23
  b1--\! | % 24
  \break
  \mark \default e4--\f e2-- e4-- \breathe | % 25
  fis4-- fis2-- fis4-- | % 26
  e4-- e2-- e4-- | % 27
  b4-- b2-- b4-- \breathe | % 28
  b4--\> b2-- b4-- | % 29
  a4-- a2-- a4-- | % 30
  fis4--^\markup { \italic "rit." } fis2-- fis4-- \breathe | % 31
  g4--\!\mp g2-- g4-- | % 32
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
  \mark \default r8 f8-.\mp r8 f8-. r8 f8-. r8 f8-. | % 9
  r8 f8-. r8 f8-. r4 f4-. | % 10
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 11
  r8 g8-. r8 g8-. r4 g4-. | % 12
  r8 a8-.\< r8 a8-. r8 a8-. r8 a8-. | % 13
  r8 g8-. r8 g8-. r4 g4-. | % 14
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 15
  r8 a8-.\! r8 a8-. r4 a4-. | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default r8 f8-.\mf r8 f8-. r8 f8-. r8 f8-. | % 17
  r8 f8-. r8 f8-. r4 f4-. | % 18
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 19
  r8 f8-. r8 f8-. r4 f4-. | % 20
  r8 f8-.\< r8 f8-. r8 f8-. r8 f8-. | % 21
  r8 g8-. r8 g8-. r4 g4-. | % 22
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 23
  r8 a8-.\! r8 a8-. r4 a4-. | % 24
  \break
  \mark \default r8 ees8-.\f r8 ees8-. r8 ees8-. r8 ees8-. | % 25
  r8 ees8-. r8 ees8-. r4 ees4-. | % 26
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 27
  r8 f8-. r8 f8-. r4 f4-. | % 28
  r8 g8-.\> r8 g8-. r8 g8-. r8 g8-. | % 29
  r8 g8-. r8 g8-. r4 g4-. | % 30
  r8 f8-.^\markup { \italic "rit." } r8 f8-. r8 f8-. r8 f8-. | % 31
  r8 f8-.\!\mp r8 f8-. r4 f4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 87" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key c \major \tempo "Driving rock" 4 = 112 \mark \default r4 e4->\mf r4 e4-> | % 1
  r4 f4-> r4 f4-> | % 2
  r4 f4-> r4 f4-> | % 3
  r4 g4-> r4 g8-> g8-> | % 4
  r4 e4-> r4 e4-> | % 5
  r4 d4-> r4 d4-> | % 6
  r4 d4-> r4 d4-> | % 7
  r4 e4-> r4 e8-> e8-> | % 8
  \break
  \key g \major \mark \default r4 fis4->\mp r4 fis4-> | % 9
  r4 e4-> r4 e4-> | % 10
  r4 e4-> r4 e4-> | % 11
  r4 g4-> r4 g8-> g8-> | % 12
  r4 g4->\< r4 g4-> | % 13
  r4 g4-> r4 g4-> | % 14
  r4 g4-> r4 g4-> | % 15
  r4 g4->\! r4 g8-> g8-> | % 16
  \break
  \key c \major \mark \default r4 e4->\f r4 e4-> | % 17
  r4 c4-> r4 c4-> | % 18
  r4 e4-> r4 e4-> | % 19
  r4 e4-> r4 e8-> e8-> | % 20
  r4 f4->\< r4 f4-> | % 21
  r4 d4-> r4 d4-> | % 22
  r4 d4-> r4 d4-> | % 23
  r4 b,4->\! r4 b,8-> b,8-> | % 24
  \break
  \mark \default r4 g4->\ff r4 g4-> | % 25
  r4 g4-> r4 g4-> | % 26
  r4 a4-> r4 a4-> | % 27
  r4 a4-> r4 a8-> a8-> | % 28
  r4 a4->\> r4 a4-> | % 29
  r4 a4-> r4 a4-> | % 30
  r4 g4->^\markup { \italic "rit." } r4 g4-> | % 31
  r4 g4->\!\mp r4 g8-> g8-> | % 32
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
  \tempo "Più mosso" 4 = 71 \mark \default d1--\mf | % 17
  ees1-- \breathe | % 18
  f1-- | % 19
  f1-- | % 20
  g1--\< \breathe | % 21
  g1-- | % 22
  a1-- | % 23
  a1--\! \breathe | % 24
  \break
  \mark \default d4--\f d2-- d4-- | % 25
  ees4-- ees2-- ees4-- | % 26
  f4-- f2-- \breathe f4-- | % 27
  f4-- f2-- f4-- | % 28
  ees4--\> ees2-- ees4-- \breathe | % 29
  ees4-- ees2-- ees4-- | % 30
  d4--^\markup { \italic "rit." } d2-- d4-- | % 31
  d4--\!\mp d2-- \breathe d4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/2 \key b \minor \tempo "Allegretto" 4 = 86 \mark \default r4 b,2--\mp b,4-- | % 1
  r4 b,2-- b,4-- | % 2
  r4 b,2-- b,4-- | % 3
  r4 ais,2-- ais,4-- | % 4
  r4 b,2-- b,4-- | % 5
  r4 b,2-- b,4-- | % 6
  r4 b,2-- b,4-- | % 7
  r4 ais,2-- ais,4-- | % 8
  \break
  \mark \default r4 b,4-. r4 b,4-. | % 9
  r4 b,4-. r4 b,4-. | % 10
  r4 b,4-. r4 b,4-. | % 11
  r4 ais,4-. r4 ais,4-. | % 12
  r4 b,4-.\< r4 b,4-. | % 13
  r4 b,4-. r4 b,4-. | % 14
  r4 b,4-. r4 b,4-. | % 15
  r4 ais,4-.\! r4 ais,4-. | % 16
  \break
  \mark \default b,1--\mf | % 17
  b,1-- | % 18
  b,1-- \breathe | % 19
  ais,1-- | % 20
  b,1--\< | % 21
  b,1-- \breathe | % 22
  b,1-- | % 23
  ais,1--\! | % 24
  \break
  \mark \default d4--\f d2-- \breathe d4-- | % 25
  d4-- d2-- d4-- | % 26
  e4-- e2-- e4-- | % 27
  cis4-- cis2-- \breathe cis4-- | % 28
  b,4--\> b,2-- b,4-- | % 29
  b,4-- b,2-- b,4-- | % 30
  cis4--^\markup { \italic "rit." } cis2-- \breathe cis4-- | % 31
  d4--\!\mp d2-- d4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 106 \mark \default g4--\mf g2-- g4-- | % 1
  aes4-- aes2-- aes4-- | % 2
  aes4-- aes2-- aes4-- | % 3
  bes4-- bes2-- \breathe bes4-- | % 4
  g4-- g2-- g4-- | % 5
  f4-- f2-- f4-- | % 6
  f4-- f2-- f4-- | % 7
  g4-- g2-- \breathe g4-- | % 8
  \break
  \key bes \major \mark \default r4 c4-.\mp r4 c4-. | % 9
  r4 ees4-. r4 ees4-. | % 10
  r4 ees4-. r4 ees4-. | % 11
  r4 d4-. r4 d4-. | % 12
  r4 d4-.\< r4 d4-. | % 13
  r4 ees4-. r4 ees4-. | % 14
  r4 ees4-. r4 ees4-. | % 15
  r4 d4-.\! r4 d4-. | % 16
  \break
  \key ees \major \tempo "Più mosso" 4 = 114 \mark \default bes,4--\mf bes,2-- bes,4-- | % 17
  c4-- c2-- c4-- | % 18
  bes,4-- bes,2-- bes,4-- | % 19
  ees4-- ees2-- \breathe ees4-- | % 20
  aes4--\< aes2-- aes4-- | % 21
  f4-- f2-- f4-- | % 22
  f4-- f2-- f4-- | % 23
  d4--\! d2-- \breathe d4-- | % 24
  \break
  \mark \default d1--\f | % 25
  ees1-- | % 26
  ees1-- | % 27
  f1-- \breathe | % 28
  ees1--\> | % 29
  f1-- | % 30
  f1--^\markup { \italic "rit." } | % 31
  g1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 91" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 2/4 \key e \minor \tempo "Alla marcia" 4 = 106 \mark \default r8 e8-.\mf r8 e8-. | % 1
  r8 e8-. r8 e8-. | % 2
  r8 e8-. r8 e8-. | % 3
  r8 e8-. r8 e8-. | % 4
  r8 dis8-. r8 dis8-. | % 5
  r8 b,8-. r8 b,8-. | % 6
  r8 b,8-. r8 b,8-. | % 7
  r8 b,8-. r8 b,8-. | % 8
  \break
  \key g \major \mark \default r8 fis8-.\f r8 fis8-. | % 9
  r8 g8-. r8 g8-. | % 10
  r8 e8-. r8 e8-. | % 11
  r8 e8-. r8 e8-. | % 12
  r8 g8-.\< r8 g8-. | % 13
  r8 g8-. r8 g8-. | % 14
  r8 g8-. r8 g8-. | % 15
  r8 g8-.\! r8 g8-. | % 16
  \break
  \key e \minor \mark \default r8 g8-. r8 g8-. | % 17
  r8 g8-. r8 g8-. | % 18
  r8 a8-. r8 a8-. | % 19
  r8 b8-. r8 b8-. | % 20
  r8 a8-.\< r8 a8-. | % 21
  r8 g8-. r8 g8-. | % 22
  r8 a8-. r8 a8-. | % 23
  r8 fis8-.\! r8 fis8-. | % 24
  \break
  \mark \default r8 e8-.\ff r8 e8-. | % 25
  r8 e8-. r8 e8-. | % 26
  r8 fis8-. r8 fis8-. | % 27
  r8 g8-. r8 g8-. | % 28
  r8 e8-.\> r8 e8-. | % 29
  r8 e8-. r8 e8-. | % 30
  r8 fis8-.^\markup { \italic "rit." } r8 fis8-. | % 31
  r8 g8-.\!\mp r8 g8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key a \minor \tempo "Vivace" 4 = 110 \mark \default c4--\mf c2-- c4-- | % 1
  b,4-- b,2-- b,4-- | % 2
  f4-- f2-- f4-- | % 3
  f4-- f2-- \breathe f4-- | % 4
  e4-- e2-- e4-- | % 5
  e4-- e2-- e4-- | % 6
  e4-- e2-- e4-- | % 7
  e4-- e2-- \breathe e4-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default r4 e4-.\mp e4-. | % 9
  r4 e4-. e4-. | % 10
  r4 f4-. f4-. | % 11
  r4 g4-. g4-. | % 12
  r4 g4-.\< g4-. | % 13
  r4 a4-. a4-. | % 14
  r4 a4-. a4-. | % 15
  r4 gis4-.\! gis4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default c4--\mf c2-- c4-- | % 17
  c4-- c2-- c4-- | % 18
  b,4-- b,2-- b,4-- | % 19
  b,4-- b,2-- \breathe b,4-- | % 20
  c4--\< c2-- c4-- | % 21
  c4-- c2-- c4-- | % 22
  d4-- d2-- d4-- | % 23
  b,4--\! b,2-- \breathe b,4-- | % 24
  \break
  \mark \default f1--\f | % 25
  d1-- | % 26
  c1-- | % 27
  b,1-- \breathe | % 28
  f1--\> | % 29
  f1-- | % 30
  e1--^\markup { \italic "rit." } | % 31
  e1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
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
  \mark \default f1--\mf | % 17
  f1-- \breathe | % 18
  f1-- | % 19
  e1-- \breathe | % 20
  f1--\< | % 21
  f1-- \breathe | % 22
  g1-- | % 23
  g1--\! \breathe | % 24
  \break
  \mark \default f4--\f f2-- f4-- | % 25
  f4-- f2-- f4-- \breathe | % 26
  f4-- f2-- f4-- | % 27
  e4-- e2-- e4-- \breathe | % 28
  f4--\> f2-- f4-- | % 29
  f4-- f2-- f4-- \breathe | % 30
  e4--^\markup { \italic "rit." } e2-- e4-- | % 31
  f4--\!\mp f2-- f4-- | % 32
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
  \key a \major \mark \default e4--\mp e2-- e4-- | % 9
  e4-- e2-- e4-- \breathe | % 10
  fis4-- fis2-- fis4-- | % 11
  fis4-- fis2-- fis4-- | % 12
  gis4--\< gis2-- gis4-- | % 13
  a4-- a2-- \breathe a4-- | % 14
  a4-- a2-- a4-- | % 15
  a4--\! a2-- a4-- | % 16
  \break
  \key d \major \tempo "Più mosso" 2 = 54 \mark \default fis1--\f \breathe | % 17
  e1-- | % 18
  e1-- | % 19
  cis1-- | % 20
  d1--\< \breathe | % 21
  b,1-- | % 22
  b,1-- | % 23
  cis1--\! | % 24
  \break
  \mark \default r4 b,4-.\ff r4 b,4-. | % 25
  r4 b,4-. r4 b,4-. | % 26
  r4 d4-. r4 d4-. | % 27
  r4 a,4-. r4 a,4-. | % 28
  r4 b,4-.\> r4 b,4-. | % 29
  r4 b,4-. r4 b,4-. | % 30
  r4 cis4-.^\markup { \italic "rit." } r4 cis4-. | % 31
  r4 d4-.\!\mp r4 d4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Allegretto" 4 = 84 \mark \default r4 e2--\mp e4-- | % 1
  r4 e2-- e4-- | % 2
  r4 e2-- e4-- | % 3
  r4 fis2-- fis4-- | % 4
  r4 g2-- g4-- | % 5
  r4 g2-- g4-- | % 6
  r4 a2-- a4-- | % 7
  r4 fis2-- fis4-- | % 8
  \break
  \mark \default r4 e4-. r4 e4-. | % 9
  r4 e4-. r4 e4-. | % 10
  r4 e4-. r4 e4-. | % 11
  r4 fis4-. r4 fis4-. | % 12
  r4 g4-.\< r4 g4-. | % 13
  r4 g4-. r4 g4-. | % 14
  r4 a4-. r4 a4-. | % 15
  r4 fis4-.\! r4 fis4-. | % 16
  \break
  \mark \default e1--\mf | % 17
  e1-- | % 18
  e1-- \breathe | % 19
  fis1-- | % 20
  g1--\< | % 21
  g1-- \breathe | % 22
  a1-- | % 23
  fis1--\! | % 24
  \break
  \mark \default e4--\f e2-- \breathe e4-- | % 25
  e4-- e2-- e4-- | % 26
  e4-- e2-- e4-- | % 27
  fis4-- fis2-- \breathe fis4-- | % 28
  g4--\> g2-- g4-- | % 29
  a4-- a2-- a4-- | % 30
  fis4--^\markup { \italic "rit." } fis2-- \breathe fis4-- | % 31
  g4--\!\mp g2-- g4-- | % 32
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
  \mark \default r4 f4-.\mp r4 f4-. | % 9
  r4 f4-. r4 f4-. | % 10
  r4 g4-. r4 g4-. | % 11
  r4 g4-. r4 g4-. | % 12
  r4 f4-.\< r4 f4-. | % 13
  r4 e4-. r4 e4-. | % 14
  r4 e4-. r4 e4-. | % 15
  r4 e4-.\! r4 e4-. | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default c1--\f | % 17
  c1-- | % 18
  c1-- \breathe | % 19
  c1-- | % 20
  f1--\< | % 21
  f1-- \breathe | % 22
  d1-- | % 23
  b,1--\! | % 24
  \break
  \mark \default e2.\mf \breathe e4 | % 25
  e4 e4 e2 | % 26
  e2. e4 | % 27
  f4 f4 f2 \breathe | % 28
  f2.\> f4 | % 29
  f2. f4 | % 30
  e2.^\markup { \italic "rit." } \breathe e4 | % 31
  e1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 97" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key f \major \tempo "Bossa nova" 4 = 108 \mark \default r8 f8-.\mf r8 f8-. r8 f8-. r8 f8-. | % 1
  r8 f8-. r8 f8-. r4 f4-. | % 2
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 3
  r8 e8-. r8 e8-. r4 e4-. | % 4
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 5
  r8 f8-. r8 f8-. r4 f4-. | % 6
  r8 g8-. r8 g8-. r8 g8-. r8 g8-. | % 7
  r8 a8-. r8 a8-. r4 a4-. | % 8
  \break
  \key c \major \mark \default r8 e8-.\mp r8 e8-. r8 e8-. r8 e8-. | % 9
  r8 e8-. r8 e8-. r4 e4-. | % 10
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 11
  r8 g8-. r8 g8-. r4 g4-. | % 12
  r8 g8-.\< r8 g8-. r8 g8-. r8 g8-. | % 13
  r8 f8-. r8 f8-. r4 f4-. | % 14
  r8 f8-. r8 f8-. r8 f8-. r8 f8-. | % 15
  r8 e8-.\! r8 e8-. r4 e4-. | % 16
  \break
  \key f \major \mark \default r8 a8-.\mf r8 a8-. r8 a8-. r8 a8-. | % 17
  r8 a8-. r8 a8-. r4 a4-. | % 18
  r8 a8-. r8 a8-. r8 a8-. r8 a8-. | % 19
  r8 a8-. r8 a8-. r4 a4-. | % 20
  r8 a8-.\< r8 a8-. r8 a8-. r8 a8-. | % 21
  r8 a8-. r8 a8-. r4 a4-. | % 22
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 23
  r8 g8-.\! r8 g8-. r4 g4-. | % 24
  \break
  \mark \default r8 a8-.\f r8 a8-. r8 a8-. r8 a8-. | % 25
  r8 bes8-. r8 bes8-. r4 bes4-. | % 26
  r8 bes8-. r8 bes8-. r8 bes8-. r8 bes8-. | % 27
  r8 g8-. r8 g8-. r4 g4-. | % 28
  r8 f8-.\> r8 f8-. r8 f8-. r8 f8-. | % 29
  r8 g8-. r8 g8-. r4 g4-. | % 30
  r8 g8-.^\markup { \italic "rit." } r8 g8-. r8 g8-. r8 g8-. | % 31
  r8 a8-.\!\mp r8 a8-. r4 a4-. | % 32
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
  \tempo "Più mosso" 4 = 64 \mark \default a2.--\mf \breathe | % 17
  a2.-- | % 18
  fis2.-- | % 19
  fis2.-- \breathe | % 20
  g2.--\< | % 21
  fis2.-- | % 22
  g2.-- \breathe | % 23
  e2.--\! | % 24
  \break
  \mark \default a2.--\f | % 25
  a2.-- \breathe | % 26
  fis2.-- | % 27
  fis2.-- | % 28
  b2.--\> \breathe | % 29
  a2.-- | % 30
  a2.--^\markup { \italic "rit." } | % 31
  fis2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Bassoon 1 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef bass \compressMMRests { \time 4/4 \key e \minor \tempo "Moderato" 4 = 88 \mark \default r4 g2--\mp g4-- | % 1
  r4 e2-- e4-- | % 2
  r4 e2-- e4-- | % 3
  r4 dis2-- dis4-- | % 4
  r4 e2-- e4-- | % 5
  r4 e2-- e4-- | % 6
  r4 e2-- e4-- | % 7
  r4 dis2-- dis4-- | % 8
  \break
  \mark \default r4 g4-. r4 g4-. | % 9
  r4 e4-. r4 e4-. | % 10
  r4 e4-. r4 e4-. | % 11
  r4 dis4-. r4 dis4-. | % 12
  r4 e4-.\< r4 e4-. | % 13
  r4 e4-. r4 e4-. | % 14
  r4 e4-. r4 e4-. | % 15
  r4 dis4-.\! r4 dis4-. | % 16
  \break
  \mark \default g1--\mf | % 17
  e1-- | % 18
  e1-- \breathe | % 19
  dis1-- | % 20
  e1--\< | % 21
  e1-- \breathe | % 22
  e1-- | % 23
  dis1--\! | % 24
  \break
  \mark \default g4--\f g2-- g4-- \breathe | % 25
  e4-- e2-- e4-- | % 26
  e4-- e2-- e4-- | % 27
  fis4-- fis2-- fis4-- \breathe | % 28
  g4--\> g2-- g4-- | % 29
  a4-- a2-- a4-- | % 30
  fis4--^\markup { \italic "rit." } fis2-- fis4-- \breathe | % 31
  g4--\!\mp g2-- g4-- | % 32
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
  \key c \major \mark \default r8 d8-.\f r8 d8-. | % 9
  r8 e8-. r8 e8-. | % 10
  r8 f8-. r8 f8-. | % 11
  r8 f8-. r8 f8-. | % 12
  r8 e8-.\< r8 e8-. | % 13
  r8 f8-. r8 f8-. | % 14
  r8 f8-. r8 f8-. | % 15
  r8 e8-.\! r8 e8-. | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 125 \mark \default r8 e8-. r8 e8-. | % 17
  r8 e8-. r8 e8-. | % 18
  r8 e8-. r8 e8-. | % 19
  r8 e8-. r8 e8-. | % 20
  r8 d8-.\< r8 d8-. | % 21
  r8 d8-. r8 d8-. | % 22
  r8 d8-. r8 d8-. | % 23
  r8 b,8-.\! r8 b,8-. | % 24
  \break
  \mark \default r8 g8-.\ff r8 g8-. | % 25
  r8 g8-. r8 g8-. | % 26
  r8 g8-. r8 g8-. | % 27
  r8 a8-. r8 a8-. | % 28
  r8 a8-.\> r8 a8-. | % 29
  r8 g8-. r8 g8-. | % 30
  r8 gis8-.^\markup { \italic "rit." } r8 gis8-. | % 31
  r8 a8-.\!\mp r8 a8-. | % 32
 \bar "|." } }
 } }

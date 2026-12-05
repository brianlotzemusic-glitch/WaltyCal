\version "2.24.3"
#(set-global-staff-size 15.5)

\paper { paper-width = 8.5\in paper-height = 11\in left-margin = 0.55\in right-margin = 0.55\in top-margin = 0.45\in bottom-margin = 0.5\in
  indent = 0 ragged-right = ##f ragged-bottom = ##t ragged-last-bottom = ##t page-breaking = #ly:minimal-breaking
  system-system-spacing = #'((basic-distance . 15) (minimum-distance . 11) (padding . 3) (stretchability . 3))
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
    \override BarNumber.font-size = #-3 \override RehearsalMark.stencil = #(make-stencil-boxer 0.1 0.8 ly:text-interface::print)
    \override RehearsalMark.font-size = #1 \override MultiMeasureRest.expand-limit = #1 \override MetronomeMark.padding = #1.2
    \override RehearsalMark.padding = #0.8 \override StaffGrouper.staff-staff-spacing.basic-distance = #7 \override StaffGrouper.staff-staff-spacing.minimum-distance = #5 \override StaffGrouper.staff-staff-spacing.padding = #0.5 }
  \context { \Staff \override TimeSignature.break-align-anchor-alignment = #CENTER } }

\header { tagline = ##f }

\bookpart { \header { title = "No. 1" instrument = \markup { Bassoon 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef bass \compressMMRests \time 4/4 \key bes \major \tempo "Andante" 4 = 66 \mark \default r4 f2--\p f4-- | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Bassoon 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 84 \mark \default r4 a2--\mp a4-- | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef bass \compressMMRests \time 2/2 \key bes \major \tempo "March" 2 = 54 \mark \default r4 bes4-.\mf r4 bes4-. | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Bassoon 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef bass \compressMMRests \time 4/4 \key ees \major \tempo "Allegretto" 4 = 104 \mark \default bes,4--\mf bes,2-- bes,4-- | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Bassoon 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Lento" 4 = 54 \mark \default r4 a2--\pp a4-- | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Open with a big, proud brass sound, answer softly in the woodwinds, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef bass \compressMMRests \time 2/2 \key ees \major \tempo "Maestoso" 2 = 50 \mark \default g4\f g4 g2 | % 1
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Bassoon 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef bass \compressMMRests \time 2/2 \key bes \major \tempo "Allegro" 2 = 58 \mark \default r4 bes2--\mf bes4-- | % 1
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
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef bass \compressMMRests \time 4/4 \key f \major \tempo "Moderato" 4 = 92 \mark \default a1--\mf | % 1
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
 \bar "|." }
 } }

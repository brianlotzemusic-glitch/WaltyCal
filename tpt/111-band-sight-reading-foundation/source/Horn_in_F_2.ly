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

\bookpart {  \header { title = "No. 1" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Andante" 4 = 66 \mark \default r4 c'2--\p c'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 d'2-- d'4-- | % 3
  r4 c'2-- c'4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 e'4-.\mp r4 e'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 f'4-. r4 f'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \mark \default c'1--\f | % 17
  d'1-- \breathe | % 18
  c'1-- | % 19
  f'1-- \breathe | % 20
  d'1--\< | % 21
  c'1-- \breathe | % 22
  d'1-- | % 23
  e'1--\! \breathe | % 24
  \break
  \mark \default a'2\mf a'2 | % 25
  a'1 \breathe | % 26
  g'2 g'2 | % 27
  g'1 \breathe | % 28
  a'4\> a'4 a'2 | % 29
  g'4 g'4 g'2 \breathe | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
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
  r4 g'4-. r4 g'4-. | % 11
  r4 f'4-. r4 f'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 f'4-. r4 f'4-. | % 14
  r4 ees'4-. r4 ees'4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \mark \default f'1--\mf | % 17
  f'1-- \breathe | % 18
  g'1-- | % 19
  f'1-- \breathe | % 20
  g'1--\< | % 21
  f'1-- \breathe | % 22
  ees'1-- | % 23
  c'1--\! \breathe | % 24
  \break
  \mark \default d''4--\f d''2-- d''4-- | % 25
  c''4-- c''2-- \breathe c''4-- | % 26
  d''4-- d''2-- d''4-- | % 27
  d''4-- d''2-- \breathe d''4-- | % 28
  bes'4--\> bes'2-- bes'4-- | % 29
  bes'4-- bes'2-- \breathe bes'4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  d''4--\!\mp d''2-- \breathe d''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 3" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Moderato" 4 = 84 \mark \default r4 e'2--\mp e'4-- | % 1
  r4 e'2-- e'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 d'2-- d'4-- | % 4
  r4 e'2-- e'4-- | % 5
  r4 e'2-- e'4-- | % 6
  r4 f'2-- f'4-- | % 7
  r4 d'2-- d'4-- | % 8
  \break
  \mark \default r4 e'4-. r4 e'4-. | % 9
  r4 e'4-. r4 e'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 e'4-.\< r4 e'4-. | % 13
  r4 e'4-. r4 e'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \mark \default g'1--\mf | % 17
  a'1-- \breathe | % 18
  a'1-- | % 19
  g'1-- | % 20
  g'1--\< \breathe | % 21
  a'1-- | % 22
  a'1-- | % 23
  g'1--\! \breathe | % 24
  \break
  \mark \default g'4--\f g'2-- g'4-- | % 25
  a'4-- a'2-- a'4-- | % 26
  a'4-- a'2-- \breathe a'4-- | % 27
  d''4-- d''2-- d''4-- | % 28
  c''4--\> c''2-- c''4-- \breathe | % 29
  a'4-- a'2-- a'4-- | % 30
  g'4--^\markup { \italic "rit." } g'2-- g'4-- | % 31
  g'4--\!\mp g'2-- \breathe g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \major \tempo "March" 2 = 54 \mark \default r4 f'4-.\mf r4 f'4-. | % 1
  r4 f'4-. r4 f'4-. | % 2
  r4 e'4-. r4 e'4-. | % 3
  r4 c'4-. r4 c'4-. | % 4
  r4 c'4-. r4 c'4-. | % 5
  r4 c'4-. r4 c'4-. | % 6
  r4 c'4-. r4 c'4-. | % 7
  r4 c'4-. r4 c'4-. | % 8
  \break
  \mark \default r4 f'4-.\f r4 f'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 17
  r4 c'4-. r4 c'4-. | % 18
  r4 c'4-. r4 c'4-. | % 19
  r4 c'4-. r4 c'4-. | % 20
  r4 f'4-.\< r4 f'4-. | % 21
  r4 d'4-. r4 d'4-. | % 22
  r4 g'4-. r4 g'4-. | % 23
  r4 e'4-.\! r4 e'4-. | % 24
  \break
  \mark \default r4 a'4-.\ff r4 a'4-. | % 25
  r4 a'4-. r4 a'4-. | % 26
  r4 bes'4-. r4 bes'4-. | % 27
  r4 bes'4-. r4 bes'4-. | % 28
  r4 bes'4-.\> r4 bes'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 5" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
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
  r4 e'4-. r4 e'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 e'4-. r4 e'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \mark \default c'1--\f | % 17
  d'1-- \breathe | % 18
  e'1-- | % 19
  e'1-- \breathe | % 20
  c'1--\< | % 21
  e'1-- \breathe | % 22
  f'1-- | % 23
  d'1--\! \breathe | % 24
  \break
  \mark \default c''4--\mf c''2-- c''4-- | % 25
  d''4-- d''2-- d''4-- \breathe | % 26
  c''4-- c''2-- c''4-- | % 27
  b'4-- b'2-- b'4-- \breathe | % 28
  a'4--\> a'2-- a'4-- | % 29
  g'4-- g'2-- g'4-- \breathe | % 30
  g'4--^\markup { \italic "rit." } g'2-- g'4-- | % 31
  g'4--\!\mp g'2-- g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 104 \mark \default f'4--\mf f'2-- f'4-- | % 1
  g'4-- g'2-- g'4-- | % 2
  g'4-- g'2-- \breathe g'4-- | % 3
  f'4-- f'2-- f'4-- | % 4
  f'4-- f'2-- f'4-- | % 5
  f'4-- f'2-- \breathe f'4-- | % 6
  f'4-- f'2-- f'4-- | % 7
  f'4-- f'2-- f'4-- | % 8
  \break
  \mark \default r4 d'4-.\mp r4 d'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  r4 ees'4-. r4 ees'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 f'4-.\! r4 f'4-. | % 16
  \break
  \mark \default d''4--\mf d''2-- d''4-- | % 17
  d''4-- d''2-- d''4-- | % 18
  c''4-- c''2-- \breathe c''4-- | % 19
  bes'4-- bes'2-- bes'4-- | % 20
  g'4--\< g'2-- g'4-- | % 21
  g'4-- g'2-- \breathe g'4-- | % 22
  g'4-- g'2-- g'4-- | % 23
  a'4--\! a'2-- a'4-- | % 24
  \break
  \mark \default d'1--\f \breathe | % 25
  d'1-- | % 26
  ees'1-- | % 27
  f'1-- \breathe | % 28
  g'1--\> | % 29
  g'1-- | % 30
  f'1--^\markup { \italic "rit." } \breathe | % 31
  f'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 7" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Lento" 4 = 54 \mark \default r4 e'2--\pp e'4-- | % 1
  r4 e'2-- e'4-- | % 2
  r4 e'2-- e'4-- | % 3
  r4 d'2-- d'4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 c'2-- c'4-- | % 6
  r4 d'2-- d'4-- | % 7
  r4 e'2-- e'4-- | % 8
  \break
  \mark \default r4 e'2--\p e'4-- | % 9
  r4 e'2-- e'4-- | % 10
  r4 f'2-- f'4-- | % 11
  r4 g'2-- g'4-- | % 12
  r4 g'2--\< g'4-- | % 13
  r4 f'2-- f'4-- | % 14
  r4 g'2-- g'4-- | % 15
  r4 g'2--\! g'4-- | % 16
  \break
  \mark \default r4 e'4-.\mp r4 e'4-. | % 17
  r4 e'4-. r4 e'4-. | % 18
  r4 e'4-. r4 e'4-. | % 19
  r4 e'4-. r4 e'4-. | % 20
  r4 f'4-.\< r4 f'4-. | % 21
  r4 f'4-. r4 f'4-. | % 22
  r4 f'4-. r4 f'4-. | % 23
  r4 g'4-.\! r4 g'4-. | % 24
  \break
  \mark \default g'2--\p g'2-- | % 25
  a'2-- \breathe a'2-- | % 26
  a'2-- a'2-- \breathe | % 27
  g'2-- g'2-- | % 28
  a'2--\> \breathe a'2-- | % 29
  a'2-- a'2-- \breathe | % 30
  g'2--^\markup { \italic "rit." } g'2-- | % 31
  g'2--\!\mp \breathe g'2-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 8" opus = "Open with a big, proud brass sound, answer softly in the woodwinds, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "Maestoso" 2 = 50 \mark \default d'4\f d'4 d'2 | % 1
  d'1 | % 2
  ees'4 ees'4 ees'2 \breathe | % 3
  f'1 | % 4
  f'2 f'2 | % 5
  f'1 \breathe | % 6
  f'4 f'4 f'2 | % 7
  f'1 | % 8
  \break
  \mark \default f'4--\mp f'2-- \breathe f'4-- | % 9
  f'4-- f'2-- f'4-- | % 10
  f'4-- f'2-- f'4-- | % 11
  f'4-- f'2-- \breathe f'4-- | % 12
  f'4--\< f'2-- f'4-- | % 13
  ees'4-- ees'2-- ees'4-- | % 14
  ees'4-- ees'2-- \breathe ees'4-- | % 15
  f'4--\! f'2-- f'4-- | % 16
  \break
  \mark \default f'1--\f | % 17
  f'1-- \breathe | % 18
  f'1-- | % 19
  d'1-- | % 20
  d'1--\< \breathe | % 21
  ees'1-- | % 22
  ees'1-- | % 23
  f'1--\! | % 24
  \break
  \mark \default r4 d''4-.\ff r4 d''4-. | % 25
  r4 d''4-. r4 d''4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 bes'4-. r4 bes'4-. | % 28
  r4 bes'4-.\> r4 bes'4-. | % 29
  r4 c''4-. r4 c''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 d''4-.\!\mp r4 d''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 9" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \major \tempo "Allegro" 2 = 58 \mark \default r4 f'2--\mf f'4-- | % 1
  r4 e'2-- e'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 e'2-- e'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 e'2-- e'4-- | % 6
  r4 f'2-- f'4-- | % 7
  r4 e'2-- e'4-- | % 8
  \break
  \mark \default r4 f'4-. r4 f'4-. | % 9
  r4 e'4-. r4 e'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 e'4-. r4 e'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \mark \default a'1--\f | % 17
  g'1-- | % 18
  bes'1-- \breathe | % 19
  g'1-- | % 20
  a'1--\< | % 21
  g'1-- \breathe | % 22
  bes'1-- | % 23
  g'1--\! | % 24
  \break
  \mark \default a'4--\ff a'2-- a'4-- \breathe | % 25
  g'4-- g'2-- g'4-- | % 26
  bes'4-- bes'2-- bes'4-- | % 27
  g'4-- g'2-- g'4-- \breathe | % 28
  a'4--\> a'2-- a'4-- | % 29
  bes'4-- bes'2-- bes'4-- | % 30
  g'4--^\markup { \italic "rit." } g'2-- g'4-- \breathe | % 31
  a'4--\!\mp a'2-- a'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Moderato" 4 = 92 \mark \default e'1--\mf | % 1
  e'1-- | % 2
  e'1-- \breathe | % 3
  d'1-- | % 4
  e'1-- | % 5
  e'1-- \breathe | % 6
  d'1-- | % 7
  e'1-- | % 8
  \break
  \mark \default c'4--\mp c'2-- \breathe c'4-- | % 9
  d'4-- d'2-- d'4-- | % 10
  d'4-- d'2-- d'4-- | % 11
  e'4-- e'2-- \breathe e'4-- | % 12
  f'4--\< f'2-- f'4-- | % 13
  d'4-- d'2-- d'4-- | % 14
  c'4-- c'2-- \breathe c'4-- | % 15
  d'4--\! d'2-- d'4-- | % 16
  \break
  \mark \default r4 e'4-.\f r4 e'4-. | % 17
  r4 e'4-. r4 e'4-. | % 18
  r4 e'4-. r4 e'4-. | % 19
  r4 e'4-. r4 e'4-. | % 20
  r4 c'4-.\< r4 c'4-. | % 21
  r4 f'4-. r4 f'4-. | % 22
  r4 f'4-. r4 f'4-. | % 23
  r4 d'4-.\! r4 d'4-. | % 24
  \break
  \mark \default g'2\ff g'2 | % 25
  a'1 | % 26
  g'2 \breathe g'2 | % 27
  g'1 | % 28
  a'4\> a'4 a'2 \breathe | % 29
  a'4 a'4 a'2 | % 30
  g'2^\markup { \italic "rit." } g'2 | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 11" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 11" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 64 \mark \default r4 g'2--\p g'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 g'2-- g'4-- | % 3
  r4 g'2-- g'4-- | % 4
  r4 fis'2-- fis'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 fis'2-- fis'4-- | % 7
  r4 g'2-- g'4-- | % 8
  \break
  \mark \default r4 bes'4-.\mp r4 bes'4-. | % 9
  r4 bes'4-. r4 bes'4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 a'4-. r4 a'4-. | % 12
  r4 bes'4-.\< r4 bes'4-. | % 13
  r4 bes'4-. r4 bes'4-. | % 14
  r4 c''4-. r4 c''4-. | % 15
  r4 a'4-.\! r4 a'4-. | % 16
  \break
  \mark \default fis'1--\f | % 17
  d'1-- \breathe | % 18
  d'1-- | % 19
  fis'1-- \breathe | % 20
  g'1--\< | % 21
  g'1-- \breathe | % 22
  g'1-- | % 23
  fis'1--\! \breathe | % 24
  \break
  \mark \default bes'1\mf | % 25
  bes'2 bes'2 \breathe | % 26
  g'1 | % 27
  g'2 g'2 \breathe | % 28
  g'2\> g'4 g'4 | % 29
  g'2 g'4 g'4 \breathe | % 30
  a'2.^\markup { \italic "rit." } a'4 | % 31
  bes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 12" opus = "Feel one big beat to the bar: a light first beat, then two soft ones." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Waltz" 4 = 116 \mark \default r4 f'4-.\mp f'4-. | % 1
  r4 g'4-. g'4-. | % 2
  r4 g'4-. g'4-. | % 3
  r4 d'4-. d'4-. | % 4
  r4 d'4-. d'4-. | % 5
  r4 ees'4-. ees'4-. | % 6
  r4 f'4-. f'4-. | % 7
  r4 f'4-. f'4-. | % 8
  \break
  \mark \default r4 g'4-.\mf g'4-. | % 9
  r4 g'4-. g'4-. | % 10
  r4 f'4-. f'4-. | % 11
  r4 f'4-. f'4-. | % 12
  r4 g'4-.\< g'4-. | % 13
  r4 g'4-. g'4-. | % 14
  r4 ees'4-. ees'4-. | % 15
  r4 f'4-.\! f'4-. | % 16
  \break
  \mark \default r4 bes'4-.\f bes'4-. | % 17
  r4 a'4-. a'4-. | % 18
  r4 bes'4-. bes'4-. | % 19
  r4 bes'4-. bes'4-. | % 20
  r4 d''4-.\< d''4-. | % 21
  r4 bes'4-. bes'4-. | % 22
  r4 c''4-. c''4-. | % 23
  r4 a'4-.\! a'4-. | % 24
  \break
  \mark \default c'4\mf c'2 | % 25
  d'4 d'2 | % 26
  d'4 d'2 | % 27
  ees'4 ees'2 \breathe | % 28
  ees'4\> ees'2 | % 29
  ees'4 ees'2 | % 30
  c'2^\markup { \italic "rit." } c'4 | % 31
  d'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 13" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 13" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Andante" 4 = 74 \mark \default R1*4/4 | % 1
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
  r4 g'4-. r4 g'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \mark \default g'1--\mf | % 17
  g'1-- \breathe | % 18
  g'1-- | % 19
  fis'1-- \breathe | % 20
  g'1--\< | % 21
  g'1-- \breathe | % 22
  g'1-- | % 23
  d'1--\! \breathe | % 24
  \break
  \mark \default bes'4--\f bes'2-- bes'4-- | % 25
  bes'4-- bes'2-- bes'4-- \breathe | % 26
  c''4-- c''2-- c''4-- | % 27
  a'4-- a'2-- a'4-- \breathe | % 28
  bes'4--\> bes'2-- bes'4-- | % 29
  bes'4-- bes'2-- bes'4-- \breathe | % 30
  d''4--^\markup { \italic "rit." } d''2-- d''4-- | % 31
  d''4--\!\mp d''2-- d''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 14" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Vivace" 4 = 108 \mark \default f'4--\mf f'2-- f'4-- | % 1
  f'4-- f'2-- f'4-- | % 2
  f'4-- f'2-- \breathe f'4-- | % 3
  f'4-- f'2-- f'4-- | % 4
  f'4-- f'2-- f'4-- | % 5
  f'4-- f'2-- \breathe f'4-- | % 6
  f'4-- f'2-- f'4-- | % 7
  f'4-- f'2-- f'4-- | % 8
  \break
  \mark \default r4 f'4-.\mp r4 f'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 g'4-. r4 g'4-. | % 11
  r4 f'4-. r4 f'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 ees'4-. r4 ees'4-. | % 14
  r4 ees'4-. r4 ees'4-. | % 15
  r4 f'4-.\! r4 f'4-. | % 16
  \break
  \mark \default f'4--\mf f'2-- f'4-- | % 17
  f'4-- f'2-- f'4-- | % 18
  f'4-- f'2-- \breathe f'4-- | % 19
  f'4-- f'2-- f'4-- | % 20
  g'4--\< g'2-- g'4-- | % 21
  g'4-- g'2-- \breathe g'4-- | % 22
  c'4-- c'2-- c'4-- | % 23
  c'4--\! c'2-- c'4-- | % 24
  \break
  \mark \default d''1--\f \breathe | % 25
  d''1-- | % 26
  c''1-- | % 27
  c''1-- \breathe | % 28
  d''1--\> | % 29
  c''1-- | % 30
  c''1--^\markup { \italic "rit." } \breathe | % 31
  bes'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 15" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 15" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 82 \mark \default r4 g'2--\mp g'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 ees'2-- ees'4-- | % 3
  r4 d'2-- d'4-- | % 4
  r4 g'2-- g'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 g'2-- g'4-- | % 7
  r4 fis'2-- fis'4-- | % 8
  \break
  \mark \default r4 g'4-. r4 g'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \mark \default bes'1--\mf | % 17
  bes'1-- \breathe | % 18
  c''1-- | % 19
  a'1-- | % 20
  bes'1--\< \breathe | % 21
  bes'1-- | % 22
  c''1-- | % 23
  d''1--\! \breathe | % 24
  \break
  \mark \default bes'4--\f bes'2-- bes'4-- | % 25
  bes'4-- bes'2-- bes'4-- | % 26
  c''4-- c''2-- \breathe c''4-- | % 27
  a'4-- a'2-- a'4-- | % 28
  g'4--\> g'2-- g'4-- \breathe | % 29
  g'4-- g'2-- g'4-- | % 30
  d''4--^\markup { \italic "rit." } d''2-- d''4-- | % 31
  d''4--\!\mp d''2-- \breathe d''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 16" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Andante" 4 = 92 \mark \default r4 d'4-.\mf r4 d'4-. | % 1
  r4 ees'4-. r4 ees'4-. | % 2
  r4 ees'4-. r4 ees'4-. | % 3
  r4 c'4-. r4 c'4-. | % 4
  r4 d'4-. r4 d'4-. | % 5
  r4 ees'4-. r4 ees'4-. | % 6
  r4 c'4-. r4 c'4-. | % 7
  r4 d'4-. r4 d'4-. | % 8
  \break
  \mark \default d'4--\mp d'2-- d'4-- | % 9
  ees'4-- ees'2-- ees'4-- | % 10
  ees'4-- ees'2-- \breathe ees'4-- | % 11
  f'4-- f'2-- f'4-- | % 12
  d'4--\< d'2-- d'4-- | % 13
  ees'4-- ees'2-- \breathe ees'4-- | % 14
  f'4-- f'2-- f'4-- | % 15
  f'4--\! f'2-- f'4-- | % 16
  \break
  \mark \default d'1--\mf \breathe | % 17
  ees'1-- | % 18
  c'1-- | % 19
  d'1-- \breathe | % 20
  f'1--\< | % 21
  f'1-- | % 22
  ees'1-- \breathe | % 23
  f'1--\! | % 24
  \break
  \mark \default bes'2--\f bes'2-- | % 25
  bes'2-- \breathe bes'2-- | % 26
  g'2-- g'2-- | % 27
  g'2-- g'2-- \breathe | % 28
  g'2--\> g'2-- | % 29
  g'2-- g'2-- | % 30
  a'2--^\markup { \italic "rit." } \breathe a'2-- | % 31
  bes'2--\!\mp bes'2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 17" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 17" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Moderato" 4 = 66 \mark \default r4 d'2--\p d'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 ees'2-- ees'4-- | % 3
  r4 ees'2-- ees'4-- | % 4
  r4 d'2-- d'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 fis'2-- fis'4-- | % 7
  r4 g'2-- g'4-- | % 8
  \break
  \mark \default r4 bes'4-.\mp r4 bes'4-. | % 9
  r4 c''4-. r4 c''4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 a'4-. r4 a'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 d''4-.\! r4 d''4-. | % 16
  \break
  \mark \default g'1--\f | % 17
  g'1-- \breathe | % 18
  f'1-- | % 19
  f'1-- \breathe | % 20
  g'1--\< | % 21
  g'1-- \breathe | % 22
  g'1-- | % 23
  fis'1--\! \breathe | % 24
  \break
  \mark \default bes'1\mf | % 25
  bes'1 \breathe | % 26
  c''1 | % 27
  c''1 \breathe | % 28
  bes'2\> bes'2 | % 29
  a'2 a'2 \breathe | % 30
  a'2.^\markup { \italic "rit." } a'4 | % 31
  bes'1\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 18" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Adagio" 4 = 64 \mark \default R1*3/4 | % 1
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
  ees'2.-- \breathe | % 11
  c'2.-- | % 12
  d'2.--\< | % 13
  d'2.-- \breathe | % 14
  ees'2.-- | % 15
  c'2.--\! | % 16
  \break
  \mark \default d'2.--\mf \breathe | % 17
  d'2.-- | % 18
  ees'2.-- | % 19
  c'2.-- \breathe | % 20
  d'2.--\< | % 21
  d'2.-- | % 22
  ees'2.-- \breathe | % 23
  c'2.--\! | % 24
  \break
  \mark \default bes'2.--\f | % 25
  g'2.-- \breathe | % 26
  g'2.-- | % 27
  c''2.-- | % 28
  bes'2.--\> \breathe | % 29
  bes'2.-- | % 30
  a'2.--^\markup { \italic "rit." } | % 31
  bes'2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 19" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 19" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted half notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro" 4 = 80 \mark \default r4 d'2--\mp d'4-- | % 1
  r4 ees'2-- ees'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 fis'2-- fis'4-- | % 4
  r4 d'2-- d'4-- | % 5
  r4 ees'2-- ees'4-- | % 6
  r4 f'2-- f'4-- | % 7
  r4 fis'2-- fis'4-- | % 8
  \break
  \mark \default r4 d'4-. r4 d'4-. | % 9
  r4 ees'4-. r4 ees'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 fis'4-. r4 fis'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 ees'4-. r4 ees'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \mark \default g'1--\mf | % 17
  g'1-- \breathe | % 18
  a'1-- | % 19
  a'1-- \breathe | % 20
  g'1--\< | % 21
  g'1-- \breathe | % 22
  a'1-- | % 23
  a'1--\! \breathe | % 24
  \break
  \mark \default g'4--\f g'2-- g'4-- | % 25
  g'4-- g'2-- g'4-- \breathe | % 26
  a'4-- a'2-- a'4-- | % 27
  a'4-- a'2-- a'4-- \breathe | % 28
  g'4--\> g'2-- g'4-- | % 29
  g'4-- g'2-- g'4-- \breathe | % 30
  d''4--^\markup { \italic "rit." } d''2-- d''4-- | % 31
  d''4--\!\mp d''2-- d''4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 20" opus = "Short notes, bright sound: do not let the tempo drag." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Vivace" 4 = 98 \mark \default f'4--\mf f'2-- f'4-- | % 1
  g'4-- g'2-- g'4-- | % 2
  g'4-- g'2-- \breathe g'4-- | % 3
  d'4-- d'2-- d'4-- | % 4
  d'4-- d'2-- d'4-- | % 5
  ees'4-- ees'2-- \breathe ees'4-- | % 6
  f'4-- f'2-- f'4-- | % 7
  f'4-- f'2-- f'4-- | % 8
  \break
  \mark \default r4 g'4-.\mp r4 g'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 f'4-. r4 f'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 ees'4-. r4 ees'4-. | % 15
  r4 f'4-.\! r4 f'4-. | % 16
  \break
  \mark \default f'4--\mf f'2-- f'4-- | % 17
  f'4-- f'2-- f'4-- | % 18
  f'4-- f'2-- \breathe f'4-- | % 19
  g'4-- g'2-- g'4-- | % 20
  f'4--\< f'2-- f'4-- | % 21
  ees'4-- ees'2-- \breathe ees'4-- | % 22
  ees'4-- ees'2-- ees'4-- | % 23
  f'4--\! f'2-- f'4-- | % 24
  \break
  \mark \default bes'1--\f \breathe | % 25
  g'1-- | % 26
  g'1-- | % 27
  a'1-- \breathe | % 28
  d''1--\> | % 29
  c''1-- | % 30
  c''1--^\markup { \italic "rit." } \breathe | % 31
  d''1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 21" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 21" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Allegretto" 4 = 108 \mark \default g'4--\mf g'2-- g'4-- | % 1
  f'4-- f'2-- f'4-- | % 2
  ees'4-- ees'2-- \breathe ees'4-- | % 3
  ees'4-- ees'2-- ees'4-- | % 4
  g'4-- g'2-- g'4-- | % 5
  d'4-- d'2-- \breathe d'4-- | % 6
  fis'4-- fis'2-- fis'4-- | % 7
  g'4-- g'2-- g'4-- | % 8
  \break
  \mark \default r4 fis'4-.\mp r4 fis'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 g'4-. r4 g'4-. | % 11
  r4 f'4-. r4 f'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 ees'4-. r4 ees'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \mark \default g'4--\mf g'2-- g'4-- | % 17
  f'4-- f'2-- f'4-- | % 18
  f'4-- f'2-- \breathe f'4-- | % 19
  fis'4-- fis'2-- fis'4-- | % 20
  g'4--\< g'2-- g'4-- | % 21
  g'4-- g'2-- \breathe g'4-- | % 22
  g'4-- g'2-- g'4-- | % 23
  fis'4--\! fis'2-- fis'4-- | % 24
  \break
  \mark \default c''1--\f \breathe | % 25
  c''1-- | % 26
  d''1-- | % 27
  d''1-- \breathe | % 28
  bes'1--\> | % 29
  c''1-- | % 30
  a'1--^\markup { \italic "rit." } \breathe | % 31
  bes'1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 22" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Adagio" 4 = 50 \mark \default r4 ees'2--\pp ees'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 ees'2-- ees'4-- | % 3
  r4 f'2-- f'4-- | % 4
  r4 g'2-- g'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 d'2-- d'4-- | % 7
  r4 ees'2-- ees'4-- | % 8
  \break
  \mark \default aes'2--\p \breathe aes'2-- | % 9
  aes'2-- aes'2-- \breathe | % 10
  g'2-- g'2-- | % 11
  g'2-- \breathe g'2-- | % 12
  aes'2--\< aes'2-- \breathe | % 13
  aes'2-- aes'2-- | % 14
  g'2-- \breathe g'2-- | % 15
  g'2--\! g'2-- | % 16
  \break
  \mark \default r4 ees'4-.\mp r4 ees'4-. | % 17
  r4 d'4-. r4 d'4-. | % 18
  r4 ees'4-. r4 ees'4-. | % 19
  r4 f'4-. r4 f'4-. | % 20
  r4 g'4-.\< r4 g'4-. | % 21
  r4 f'4-. r4 f'4-. | % 22
  r4 f'4-. r4 f'4-. | % 23
  r4 d'4-.\! r4 d'4-. | % 24
  \break
  \mark \default g'2--\p g'2-- \breathe | % 25
  aes'2-- aes'2-- | % 26
  g'2-- \breathe g'2-- | % 27
  g'2-- g'2-- \breathe | % 28
  aes'2--\> aes'2-- | % 29
  aes'2-- \breathe aes'2-- | % 30
  g'2--^\markup { \italic "rit." } g'2-- \breathe | % 31
  g'2--\!\mp g'2-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 23" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 23" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Moderato" 4 = 66 \mark \default R1*3/4 | % 1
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
  f'2.-- \breathe | % 11
  d'2.-- | % 12
  e'2.--\< | % 13
  e'2.-- \breathe | % 14
  f'2.-- | % 15
  d'2.--\! | % 16
  \break
  \mark \default e'2.--\mf \breathe | % 17
  e'2.-- | % 18
  f'2.-- | % 19
  d'2.-- \breathe | % 20
  e'2.--\< | % 21
  e'2.-- | % 22
  f'2.-- \breathe | % 23
  d'2.--\! | % 24
  \break
  \mark \default c''2.--\f | % 25
  c''2.-- \breathe | % 26
  a'2.-- | % 27
  g'2.-- | % 28
  c''2.--\> \breathe | % 29
  c''2.-- | % 30
  d''2.--^\markup { \italic "rit." } | % 31
  c''2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 24" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Andante" 4 = 72 \mark \default r4 f'2--\p f'4-- | % 1
  r4 f'2-- f'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 d'2-- d'4-- | % 4
  r4 d'2-- d'4-- | % 5
  r4 e'2-- e'4-- | % 6
  r4 e'2-- e'4-- | % 7
  r4 f'2-- f'4-- | % 8
  \break
  \mark \default r4 f'4-.\mp r4 f'4-. | % 9
  r4 e'4-. r4 e'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 f'4-. r4 f'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 e'4-. r4 e'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \mark \default d'1--\f | % 17
  e'1-- \breathe | % 18
  d'1-- | % 19
  cis'1-- \breathe | % 20
  d'1--\< | % 21
  e'1-- \breathe | % 22
  d'1-- | % 23
  e'1--\! \breathe | % 24
  \break
  \mark \default a'1\mf | % 25
  g'1 \breathe | % 26
  a'1 | % 27
  a'1 \breathe | % 28
  d''2\> d''2 | % 29
  c''2 c''2 \breathe | % 30
  a'2.^\markup { \italic "rit." } a'4 | % 31
  a'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 25" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 25" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Allegro" 4 = 84 \mark \default r4 e'2--\mp e'4-- | % 1
  r4 e'2-- e'4-- | % 2
  r4 e'2-- e'4-- | % 3
  r4 fis'2-- fis'4-- | % 4
  r4 e'2-- e'4-- | % 5
  r4 e'2-- e'4-- | % 6
  r4 e'2-- e'4-- | % 7
  r4 fis'2-- fis'4-- | % 8
  \break
  \mark \default r4 e'4-. r4 e'4-. | % 9
  r4 e'4-. r4 e'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 fis'4-. r4 fis'4-. | % 12
  r4 e'4-.\< r4 e'4-. | % 13
  r4 e'4-. r4 e'4-. | % 14
  r4 e'4-. r4 e'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \mark \default g'1--\mf | % 17
  g'1-- \breathe | % 18
  a'1-- | % 19
  b'1-- | % 20
  b'1--\< \breathe | % 21
  c''1-- | % 22
  c''1-- | % 23
  b'1--\! \breathe | % 24
  \break
  \mark \default g'4--\f g'2-- g'4-- | % 25
  g'4-- g'2-- g'4-- | % 26
  a'4-- a'2-- \breathe a'4-- | % 27
  b'4-- b'2-- b'4-- | % 28
  b'4--\> b'2-- b'4-- \breathe | % 29
  a'4-- a'2-- a'4-- | % 30
  b'4--^\markup { \italic "rit." } b'2-- b'4-- | % 31
  b'4--\!\mp b'2-- \breathe b'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 26" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Tempo di marcia" 4 = 100 \mark \default r4 d'4-.\mf r4 d'4-. | % 1
  r4 ees'4-. r4 ees'4-. | % 2
  r4 f'4-. r4 f'4-. | % 3
  r4 d'4-. r4 d'4-. | % 4
  r4 d'4-. r4 d'4-. | % 5
  r4 ees'4-. r4 ees'4-. | % 6
  r4 f'4-. r4 f'4-. | % 7
  r4 f'4-. r4 f'4-. | % 8
  \break
  \mark \default r4 g'4-.\f r4 g'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 f'4-. r4 f'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 ees'4-. r4 ees'4-. | % 14
  r4 ees'4-. r4 ees'4-. | % 15
  r4 f'4-.\! r4 f'4-. | % 16
  \break
  \mark \default r4 bes'4-. r4 bes'4-. | % 17
  r4 a'4-. r4 a'4-. | % 18
  r4 bes'4-. r4 bes'4-. | % 19
  r4 g'4-. r4 g'4-. | % 20
  r4 g'4-.\< r4 g'4-. | % 21
  r4 bes'4-. r4 bes'4-. | % 22
  r4 g'4-. r4 g'4-. | % 23
  r4 a'4-.\! r4 a'4-. | % 24
  \break
  \mark \default r4 d'4-.\ff r4 d'4-. | % 25
  r4 d'4-. r4 d'4-. | % 26
  r4 ees'4-. r4 ees'4-. | % 27
  r4 f'4-. r4 f'4-. | % 28
  r4 g'4-.\> r4 g'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 f'4-.^\markup { \italic "rit." } r4 f'4-. | % 31
  r4 f'4-.\!\mp r4 f'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 27" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 27" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegretto" 4 = 96 \mark \default ees'4--\mf ees'2-- ees'4-- | % 1
  c'4-- c'2-- c'4-- | % 2
  d'4-- d'2-- \breathe d'4-- | % 3
  ees'4-- ees'2-- ees'4-- | % 4
  ees'4-- ees'2-- ees'4-- | % 5
  f'4-- f'2-- \breathe f'4-- | % 6
  f'4-- f'2-- f'4-- | % 7
  g'4-- g'2-- g'4-- | % 8
  \break
  \mark \default r4 ees'4-.\mp r4 ees'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 ees'4-. r4 ees'4-. | % 12
  r4 ees'4-.\< r4 ees'4-. | % 13
  r4 ees'4-. r4 ees'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \mark \default ees'4--\mf ees'2-- ees'4-- | % 17
  d'4-- d'2-- d'4-- | % 18
  ees'4-- ees'2-- \breathe ees'4-- | % 19
  c'4-- c'2-- c'4-- | % 20
  c'4--\< c'2-- c'4-- | % 21
  g'4-- g'2-- \breathe g'4-- | % 22
  f'4-- f'2-- f'4-- | % 23
  f'4--\! f'2-- f'4-- | % 24
  \break
  \mark \default g'1--\f \breathe | % 25
  g'1-- | % 26
  aes'1-- | % 27
  d''1-- \breathe | % 28
  c''1--\> | % 29
  c''1-- | % 30
  bes'1--^\markup { \italic "rit." } \breathe | % 31
  bes'1--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 28" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 e'4-.\mp r4 e'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 e'4-.\< r4 e'4-. | % 13
  r4 f'4-. r4 f'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \mark \default e'1--\mf | % 17
  g'1-- \breathe | % 18
  c'1-- | % 19
  e'1-- \breathe | % 20
  e'1--\< | % 21
  f'1-- \breathe | % 22
  c'1-- | % 23
  e'1--\! \breathe | % 24
  \break
  \mark \default a'4--\f a'2-- a'4-- | % 25
  g'4-- g'2-- \breathe g'4-- | % 26
  a'4-- a'2-- a'4-- | % 27
  b'4-- b'2-- \breathe b'4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  d''4-- d''2-- \breathe d''4-- | % 30
  b'4--^\markup { \italic "rit." } b'2-- b'4-- | % 31
  c''4--\!\mp c''2-- \breathe c''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 29" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 29" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses eighth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \major \tempo "Allegretto" 4 = 92 \mark \default r4 f'2--\mp f'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 f'2-- f'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 f'2-- f'4-- | % 7
  r4 f'2-- f'4-- | % 8
  \break
  \mark \default r4 f'4-. r4 f'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 f'4-. r4 f'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 f'4-.\! r4 f'4-. | % 16
  \break
  \mark \default a'1--\mf | % 17
  c''1-- | % 18
  a'1-- \breathe | % 19
  bes'1-- | % 20
  a'1--\< | % 21
  c''1-- \breathe | % 22
  a'1-- | % 23
  bes'1--\! | % 24
  \break
  \mark \default a'4--\f a'2-- \breathe a'4-- | % 25
  c''4-- c''2-- c''4-- | % 26
  a'4-- a'2-- a'4-- | % 27
  bes'4-- bes'2-- \breathe bes'4-- | % 28
  a'4--\> a'2-- a'4-- | % 29
  bes'4-- bes'2-- bes'4-- | % 30
  g'4--^\markup { \italic "rit." } g'2-- \breathe g'4-- | % 31
  a'4--\!\mp a'2-- a'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 30" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Andante" 4 = 76 \mark \default r4 g'2--\p g'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 d'2-- d'4-- | % 3
  r4 fis'2-- fis'4-- | % 4
  r4 g'2-- g'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 fis'2-- fis'4-- | % 7
  r4 g'2-- g'4-- | % 8
  \break
  \mark \default r4 fis'4-.\mp r4 fis'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \mark \default d'1--\f | % 17
  d'1-- \breathe | % 18
  d'1-- | % 19
  fis'1-- \breathe | % 20
  g'1--\< | % 21
  g'1-- \breathe | % 22
  e'1-- | % 23
  fis'1--\! \breathe | % 24
  \break
  \mark \default g'1\mf | % 25
  g'2 g'2 \breathe | % 26
  g'1 | % 27
  a'2 a'2 \breathe | % 28
  g'2\> g'4 g'4 | % 29
  a'2 a'4 a'4 \breathe | % 30
  a'2.^\markup { \italic "rit." } a'4 | % 31
  b'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 31" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 31" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Andante" 4 = 98 \mark \default r4 g'4-.\mf r4 g'4-. | % 1
  r4 g'4-. r4 g'4-. | % 2
  r4 e'4-. r4 e'4-. | % 3
  r4 e'4-. r4 e'4-. | % 4
  r4 fis'4-. r4 fis'4-. | % 5
  r4 g'4-. r4 g'4-. | % 6
  r4 fis'4-. r4 fis'4-. | % 7
  r4 g'4-. r4 g'4-. | % 8
  \break
  \mark \default dis'4--\mp dis'2-- dis'4-- | % 9
  g'4-- g'2-- g'4-- | % 10
  e'4-- e'2-- \breathe e'4-- | % 11
  fis'4-- fis'2-- fis'4-- | % 12
  g'4--\< g'2-- g'4-- | % 13
  e'4-- e'2-- \breathe e'4-- | % 14
  e'4-- e'2-- e'4-- | % 15
  dis'4--\! dis'2-- dis'4-- | % 16
  \break
  \mark \default b'1--\mf \breathe | % 17
  b'1-- | % 18
  a'1-- | % 19
  b'1-- \breathe | % 20
  c''1--\< | % 21
  g'1-- | % 22
  a'1-- \breathe | % 23
  b'1--\! | % 24
  \break
  \mark \default r4 g'2--\f g'4-- | % 25
  r4 g'2-- g'4-- | % 26
  r4 e'2-- e'4-- | % 27
  r4 e'2-- e'4-- | % 28
  r4 e'2--\> e'4-- | % 29
  r4 fis'2-- fis'4-- | % 30
  r4 fis'2--^\markup { \italic "rit." } fis'4-- | % 31
  r4 g'2--\!\mp g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 32" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Moderato" 2 = 50 \mark \default f'4\f f'4 f'2 | % 1
  f'2 f'2 | % 2
  g'4 g'4 g'2 \breathe | % 3
  g'2 g'2 | % 4
  f'2 f'2 | % 5
  f'2 \breathe f'2 | % 6
  f'4 f'4 f'2 | % 7
  f'1 \breathe | % 8
  \break
  \mark \default d'4--\mp d'2-- d'4-- | % 9
  ees'4-- ees'2-- ees'4-- | % 10
  ees'4-- ees'2-- \breathe ees'4-- | % 11
  f'4-- f'2-- f'4-- | % 12
  g'4--\< g'2-- g'4-- | % 13
  g'4-- g'2-- \breathe g'4-- | % 14
  f'4-- f'2-- f'4-- | % 15
  f'4--\! f'2-- f'4-- | % 16
  \break
  \mark \default f'1--\f \breathe | % 17
  f'1-- | % 18
  d'1-- | % 19
  d'1-- \breathe | % 20
  ees'1--\< | % 21
  d'1-- | % 22
  ees'1-- \breathe | % 23
  f'1--\! | % 24
  \break
  \mark \default r4 bes'4-.\ff r4 bes'4-. | % 25
  r4 g'4-. r4 g'4-. | % 26
  r4 g'4-. r4 g'4-. | % 27
  r4 a'4-. r4 a'4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 c''4-. r4 c''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 d''4-.\!\mp r4 d''4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 33" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 33" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Adagio" 4 = 76 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 ees'4-.\mp r4 ees'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 ees'4-.\< r4 ees'4-. | % 13
  r4 ees'4-. r4 ees'4-. | % 14
  r4 ees'4-. r4 ees'4-. | % 15
  r4 f'4-.\! r4 f'4-. | % 16
  \break
  \mark \default ees'1--\mf | % 17
  d'1-- \breathe | % 18
  ees'1-- | % 19
  d'1-- \breathe | % 20
  ees'1--\< | % 21
  ees'1-- \breathe | % 22
  ees'1-- | % 23
  f'1--\! \breathe | % 24
  \break
  \mark \default bes'4--\f bes'2-- bes'4-- | % 25
  bes'4-- bes'2-- bes'4-- \breathe | % 26
  g'4-- g'2-- g'4-- | % 27
  g'4-- g'2-- g'4-- \breathe | % 28
  c''4--\> c''2-- c''4-- | % 29
  bes'4-- bes'2-- bes'4-- \breathe | % 30
  bes'4--^\markup { \italic "rit." } bes'2-- bes'4-- | % 31
  bes'4--\!\mp bes'2-- bes'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 34" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key a \minor \tempo "Moderato waltz" 4 = 132 \mark \default r4 e'4-.\mp e'4-. | % 1
  r4 e'4-. e'4-. | % 2
  r4 e'4-. e'4-. | % 3
  r4 f'4-. f'4-. | % 4
  r4 e'4-. e'4-. | % 5
  r4 e'4-. e'4-. | % 6
  r4 e'4-. e'4-. | % 7
  r4 e'4-. e'4-. | % 8
  \break
  \mark \default r4 f'4-.\mf f'4-. | % 9
  r4 f'4-. f'4-. | % 10
  r4 e'4-. e'4-. | % 11
  r4 e'4-. e'4-. | % 12
  r4 f'4-.\< f'4-. | % 13
  r4 f'4-. f'4-. | % 14
  r4 e'4-. e'4-. | % 15
  r4 e'4-.\! e'4-. | % 16
  \break
  \mark \default r4 a'4-.\f a'4-. | % 17
  r4 gis'4-. gis'4-. | % 18
  r4 c''4-. c''4-. | % 19
  r4 d''4-. d''4-. | % 20
  r4 c''4-.\< c''4-. | % 21
  r4 c''4-. c''4-. | % 22
  r4 d''4-. d''4-. | % 23
  r4 b'4-.\! b'4-. | % 24
  \break
  \mark \default e'2.\mf | % 25
  c'4 c'2 | % 26
  c'2. | % 27
  e'4 e'2 \breathe | % 28
  f'2.\> | % 29
  f'2. | % 30
  e'2^\markup { \italic "rit." } e'4 | % 31
  e'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 35" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 35" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Allegretto" 4 = 96 \mark \default r4 f'2--\mp f'4-- | % 1
  r4 e'2-- e'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 f'2-- f'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 f'2-- f'4-- | % 7
  r4 f'2-- f'4-- | % 8
  \break
  \mark \default r4 f'4-. r4 f'4-. | % 9
  r4 e'4-. r4 e'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 f'4-. r4 f'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 f'4-.\! r4 f'4-. | % 16
  \break
  \mark \default a'1--\mf | % 17
  c''1-- | % 18
  d''1-- \breathe | % 19
  d''1-- | % 20
  c''1--\< | % 21
  c''1-- \breathe | % 22
  a'1-- | % 23
  bes'1--\! | % 24
  \break
  \mark \default a'4--\f a'2-- \breathe a'4-- | % 25
  c''4-- c''2-- c''4-- | % 26
  d''4-- d''2-- d''4-- | % 27
  d''4-- d''2-- \breathe d''4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  bes'4-- bes'2-- bes'4-- | % 30
  g'4--^\markup { \italic "rit." } g'2-- \breathe g'4-- | % 31
  a'4--\!\mp a'2-- a'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 36" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Allegretto" 4 = 106 \mark \default d'4--\mf d'2-- d'4-- | % 1
  c'4-- c'2-- c'4-- | % 2
  c'4-- c'2-- \breathe c'4-- | % 3
  d'4-- d'2-- d'4-- | % 4
  g'4-- g'2-- g'4-- | % 5
  e'4-- e'2-- \breathe e'4-- | % 6
  fis'4-- fis'2-- fis'4-- | % 7
  g'4-- g'2-- g'4-- | % 8
  \break
  \mark \default r4 d'4-.\mp r4 d'4-. | % 9
  r4 e'4-. r4 e'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \mark \default g'4--\mf g'2-- g'4-- | % 17
  e'4-- e'2-- e'4-- | % 18
  d'4-- d'2-- \breathe d'4-- | % 19
  d'4-- d'2-- d'4-- | % 20
  fis'4--\< fis'2-- fis'4-- | % 21
  g'4-- g'2-- \breathe g'4-- | % 22
  e'4-- e'2-- e'4-- | % 23
  fis'4--\! fis'2-- fis'4-- | % 24
  \break
  \mark \default a'1--\f \breathe | % 25
  a'1-- | % 26
  b'1-- | % 27
  b'1-- \breathe | % 28
  c''1--\> | % 29
  c''1-- | % 30
  a'1--^\markup { \italic "rit." } \breathe | % 31
  b'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 37" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 37" opus = "Listen so no one sticks out: the tune should float and everyone else should support.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Adagio" 4 = 50 \mark \default r4 g'2--\pp g'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 fis'2-- fis'4-- | % 4
  r4 d'2-- d'4-- | % 5
  r4 ees'2-- ees'4-- | % 6
  r4 fis'2-- fis'4-- | % 7
  r4 g'2-- g'4-- | % 8
  \break
  \mark \default r4 d'2--\p d'4-- | % 9
  r4 d'2-- d'4-- | % 10
  r4 ees'2-- ees'4-- | % 11
  r4 ees'2-- ees'4-- | % 12
  r4 g'2--\< g'4-- | % 13
  r4 g'2-- g'4-- | % 14
  r4 g'2-- g'4-- | % 15
  r4 fis'2--\! fis'4-- | % 16
  \break
  \mark \default r4 bes'4-.\mp r4 bes'4-. | % 17
  r4 bes'4-. r4 bes'4-. | % 18
  r4 d''4-. r4 d''4-. | % 19
  r4 d''4-. r4 d''4-. | % 20
  r4 bes'4-.\< r4 bes'4-. | % 21
  r4 c''4-. r4 c''4-. | % 22
  r4 c''4-. r4 c''4-. | % 23
  r4 a'4-.\! r4 a'4-. | % 24
  \break
  \mark \default r4 d'2--\p d'4-- | % 25
  r4 ees'2-- ees'4-- | % 26
  r4 ees'2-- ees'4-- | % 27
  r4 fis'2-- fis'4-- | % 28
  r4 g'2--\> g'4-- | % 29
  r4 f'2-- f'4-- | % 30
  r4 fis'2--^\markup { \italic "rit." } fis'4-- | % 31
  r4 g'2--\!\mp g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 38" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \minor \tempo "Moderato" 4 = 58 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default ees'2.--\mp | % 9
  f'2.-- \breathe | % 10
  d'2.-- | % 11
  ees'2.-- \breathe | % 12
  c'2.--\< | % 13
  c'2.-- \breathe | % 14
  d'2.-- | % 15
  d'2.--\! \breathe | % 16
  \break
  \mark \default ees'2.--\mf | % 17
  f'2.-- \breathe | % 18
  d'2.-- | % 19
  ees'2.-- \breathe | % 20
  c'2.--\< | % 21
  c'2.-- \breathe | % 22
  d'2.-- | % 23
  d'2.--\! \breathe | % 24
  \break
  \mark \default c''2.--\f | % 25
  c''2.-- \breathe | % 26
  bes'2.-- | % 27
  bes'2.-- \breathe | % 28
  aes'2.--\> | % 29
  aes'2.-- \breathe | % 30
  g'2.--^\markup { \italic "rit." } | % 31
  g'2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 39" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 39" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted quarters: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Moderato" 4 = 94 \mark \default r4 c'2--\mp c'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 d'2-- d'4-- | % 4
  r4 e'2-- e'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 f'2-- f'4-- | % 7
  r4 g'2-- g'4-- | % 8
  \break
  \mark \default r4 c'4-. r4 c'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 e'4-.\< r4 e'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \mark \default g'1--\mf | % 17
  g'1-- | % 18
  a'1-- \breathe | % 19
  g'1-- | % 20
  g'1--\< | % 21
  g'1-- \breathe | % 22
  c''1-- | % 23
  b'1--\! | % 24
  \break
  \mark \default g'4--\f g'2-- \breathe g'4-- | % 25
  g'4-- g'2-- g'4-- | % 26
  a'4-- a'2-- a'4-- | % 27
  g'4-- g'2-- \breathe g'4-- | % 28
  c''4--\> c''2-- c''4-- | % 29
  a'4-- a'2-- a'4-- | % 30
  g'4--^\markup { \italic "rit." } g'2-- \breathe g'4-- | % 31
  g'4--\!\mp g'2-- g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 40" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \minor \tempo "Adagio" 4 = 64 \mark \default r4 d'2--\p d'4-- | % 1
  r4 e'2-- e'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 d'2-- d'4-- | % 4
  r4 d'2-- d'4-- | % 5
  r4 cis'2-- cis'4-- | % 6
  r4 cis'2-- cis'4-- | % 7
  r4 f'2-- f'4-- | % 8
  \break
  \mark \default r4 d'4-.\mp r4 d'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \mark \default a'1--\f | % 17
  a'1-- \breathe | % 18
  a'1-- | % 19
  c''1-- \breathe | % 20
  c''1--\< | % 21
  d''1-- \breathe | % 22
  d''1-- | % 23
  cis''1--\! \breathe | % 24
  \break
  \mark \default d'2\mf d'2 | % 25
  d'2 d'2 \breathe | % 26
  e'2 e'2 | % 27
  e'2 e'2 \breathe | % 28
  d'4\> d'4 d'4 d'4 | % 29
  d'4 d'4 d'4 d'4 \breathe | % 30
  e'2.^\markup { \italic "rit." } e'4 | % 31
  f'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 41" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 41" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Moderato" 2 = 50 \mark \default c'2\f c'4 c'4 | % 1
  c'2 c'2 | % 2
  c'2 \breathe c'4 c'4 | % 3
  c'2 c'2 | % 4
  c'4 c'4 c'4 c'4 | % 5
  c'2 \breathe c'2 | % 6
  c'2 c'4 c'4 | % 7
  c'1 \breathe | % 8
  \break
  \key c \major \mark \default d'4--\mp d'2-- d'4-- | % 9
  e'4-- e'2-- e'4-- | % 10
  f'4-- f'2-- \breathe f'4-- | % 11
  f'4-- f'2-- f'4-- | % 12
  e'4--\< e'2-- e'4-- | % 13
  f'4-- f'2-- \breathe f'4-- | % 14
  f'4-- f'2-- f'4-- | % 15
  e'4--\! e'2-- e'4-- | % 16
  \break
  \key f \major \mark \default c'1--\f \breathe | % 17
  c'1-- | % 18
  c'1-- | % 19
  c'1-- \breathe | % 20
  e'1--\< | % 21
  e'1-- | % 22
  f'1-- \breathe | % 23
  e'1--\! | % 24
  \break
  \mark \default r4 a'4-.\ff r4 a'4-. | % 25
  r4 a'4-. r4 a'4-. | % 26
  r4 g'4-. r4 g'4-. | % 27
  r4 g'4-. r4 g'4-. | % 28
  r4 a'4-.\> r4 a'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 42" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Andante" 4 = 62 \mark \default r4 d'2--\p d'4-- | % 1
  r4 c'2-- c'4-- | % 2
  r4 d'2-- d'4-- | % 3
  r4 d'2-- d'4-- | % 4
  r4 e'2-- e'4-- | % 5
  r4 e'2-- e'4-- | % 6
  r4 fis'2-- fis'4-- | % 7
  r4 g'2-- g'4-- | % 8
  \break
  \mark \default r4 e'4-.\mp r4 e'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 e'4-. r4 e'4-. | % 14
  r4 e'4-. r4 e'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \mark \default b1--\f | % 17
  c'1-- \breathe | % 18
  d'1-- | % 19
  c'1-- \breathe | % 20
  d'1--\< | % 21
  c'1-- \breathe | % 22
  c'1-- | % 23
  d'1--\! \breathe | % 24
  \break
  \mark \default g'1\mf | % 25
  g'2 g'2 \breathe | % 26
  d'1 | % 27
  e'2 e'2 \breathe | % 28
  e'2\> e'4 e'4 | % 29
  e'2 e'4 e'4 \breathe | % 30
  fis'2.^\markup { \italic "rit." } fis'4 | % 31
  g'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 43" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 43" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \minor \tempo "Andante" 4 = 76 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default g'2.--\mp | % 9
  f'2.-- | % 10
  g'2.-- \breathe | % 11
  fis'2.-- | % 12
  g'2.--\< | % 13
  g'2.-- \breathe | % 14
  g'2.-- | % 15
  fis'2.--\! | % 16
  \break
  \mark \default g'2.--\mf \breathe | % 17
  f'2.-- | % 18
  g'2.-- | % 19
  fis'2.-- \breathe | % 20
  g'2.--\< | % 21
  g'2.-- | % 22
  g'2.-- \breathe | % 23
  fis'2.--\! | % 24
  \break
  \mark \default d''2.--\f | % 25
  a'2.-- \breathe | % 26
  g'2.-- | % 27
  d''2.-- | % 28
  d''2.--\> \breathe | % 29
  c''2.-- | % 30
  a'2.--^\markup { \italic "rit." } | % 31
  bes'2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 44" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Tempo di marcia" 4 = 112 \mark \default r4 ees'4-.\mf r4 ees'4-. | % 1
  r4 d'4-. r4 d'4-. | % 2
  r4 d'4-. r4 d'4-. | % 3
  r4 c'4-. r4 c'4-. | % 4
  r4 c'4-. r4 c'4-. | % 5
  r4 d'4-. r4 d'4-. | % 6
  r4 d'4-. r4 d'4-. | % 7
  r4 ees'4-. r4 ees'4-. | % 8
  \break
  \key ees \major \mark \default r4 g'4-.\f r4 g'4-. | % 9
  r4 aes'4-. r4 aes'4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 c''4-. r4 c''4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \key c \minor \mark \default r4 ees'4-. r4 ees'4-. | % 17
  r4 d'4-. r4 d'4-. | % 18
  r4 ees'4-. r4 ees'4-. | % 19
  r4 c'4-. r4 c'4-. | % 20
  r4 c'4-.\< r4 c'4-. | % 21
  r4 ees'4-. r4 ees'4-. | % 22
  r4 c'4-. r4 c'4-. | % 23
  r4 d'4-.\! r4 d'4-. | % 24
  \break
  \mark \default r4 d''4-.\ff r4 d''4-. | % 25
  r4 c''4-. r4 c''4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 bes'4-. r4 bes'4-. | % 28
  r4 aes'4-.\> r4 aes'4-. | % 29
  r4 aes'4-. r4 aes'4-. | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  r4 g'4-.\!\mp r4 g'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 45" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 45" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key c \major \tempo "Moderato" 4 = 98 \mark \default r4 e'2--\mp e'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 c'2-- c'4-- | % 4
  r4 e'2-- e'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 e'4-. r4 e'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 e'4-.\< r4 e'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \mark \default g'1--\mf | % 17
  g'1-- | % 18
  a'1-- \breathe | % 19
  a'1-- | % 20
  g'1--\< | % 21
  g'1-- \breathe | % 22
  c''1-- | % 23
  c''1--\! | % 24
  \break
  \mark \default g'4--\f g'2-- \breathe g'4-- | % 25
  g'4-- g'2-- g'4-- | % 26
  a'4-- a'2-- a'4-- | % 27
  a'4-- a'2-- \breathe a'4-- | % 28
  g'4--\> g'2-- g'4-- | % 29
  a'4-- a'2-- a'4-- | % 30
  g'4--^\markup { \italic "rit." } g'2-- \breathe g'4-- | % 31
  g'4--\!\mp g'2-- g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 46" opus = "The dotted rhythms bounce: play the short note short and light.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key d \minor \tempo "Allegro" 4. = 68 \mark \default r8 f'8-.\mf f'8-. r8 f'8-. f'8-. | % 1
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 2
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 3
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 4
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 5
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 6
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 7
  r8 f'8-. f'8-. r8 f'8-. f'8-. \breathe | % 8
  \break
  \mark \default d'4.\mp d'4. | % 9
  e'4. e'4. | % 10
  e'4. e'4. | % 11
  f'4. f'4. \breathe | % 12
  d'4.\< d'4. | % 13
  d'4. d'4. | % 14
  d'4. d'4. | % 15
  e'2.\! | % 16
  \break
  \mark \default r8 f'8-.\f f'8-. r8 f'8-. f'8-. | % 17
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 18
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 19
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 20
  r8 e'8-.\< e'8-. r8 e'8-. e'8-. | % 21
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 22
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 23
  r8 e'8-.\! e'8-. r8 e'8-. e'8-. | % 24
  \break
  \mark \default r8 cis'8-.\mf cis'8-. r8 cis'8-. cis'8-. | % 25
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 26
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 27
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 28
  r8 d'8-.\> d'8-. r8 d'8-. d'8-. | % 29
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 30
  r8 cis'8-.^\markup { \italic "rit." } cis'8-. r8 cis'8-. cis'8-. | % 31
  r8 d'8-.\!\mp d'8-. r8 d'8-. d'8-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 47" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 47" opus = "Play the off-beats lightly so the groove bounces.  This piece uses syncopation: count them carefully before you play. It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo \markup { \bold "Swing!" \concat { "(" \note {8} #UP \note {8} #UP " = " \note {4} #UP \raise #1 \tiny "3" \note {8} #UP ")" } } 4 = 102 \mark \default r4 e'4-.\mf r4 e'4-. | % 1
  fis'4.-- fis'8-. r2 | % 2
  r4 g'4-. r4 g'4-. | % 3
  fis'4.-- fis'8-. r2 | % 4
  r4 g'4-. r4 g'4-. | % 5
  fis'4.-- fis'8-. r2 | % 6
  r4 fis'4-. r4 fis'4-. | % 7
  g'4.-- g'8-. r2 | % 8
  \break
  \key g \major \mark \default r4 fis'4-.\mp r4 fis'4-. | % 9
  g'4.-- g'8-. r2 | % 10
  r4 e'4-. r4 e'4-. | % 11
  fis'4.-- fis'8-. r2 | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  g'4.-- g'8-. r2 | % 14
  r4 g'4-. r4 g'4-. | % 15
  g'4.--\! g'8-. r2 | % 16
  \break
  \key e \minor \mark \default r4 e'4-.\f r4 e'4-. | % 17
  fis'4.-- fis'8-. r2 | % 18
  r4 d'4-. r4 d'4-. | % 19
  d'4.-- d'8-. r2 | % 20
  r4 d'4-.\< r4 d'4-. | % 21
  c'4.-- c'8-. r2 | % 22
  r4 e'4-. r4 e'4-. | % 23
  fis'4.--\! fis'8-. r2 | % 24
  \break
  \mark \default r4 c''4-.\mf r4 c''4-. | % 25
  a'4.-- a'8-. r2 | % 26
  r4 b'4-. r4 b'4-. | % 27
  b'4.-- b'8-. r2 | % 28
  r4 g'4-.\> r4 g'4-. | % 29
  c''4.-- c''8-. r2 | % 30
  r4 b'4-.^\markup { \italic "rit." } r4 b'4-. | % 31
  b'4.--\!\mp b'8-. r2 | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 48" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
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
  r4 ees'4-. r4 ees'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 f'4-.\! r4 f'4-. | % 16
  \break
  \mark \default d'1--\mf | % 17
  d'1-- \breathe | % 18
  ees'1-- | % 19
  c'1-- \breathe | % 20
  d'1--\< | % 21
  g'1-- \breathe | % 22
  g'1-- | % 23
  f'1--\! \breathe | % 24
  \break
  \mark \default bes'4--\f bes'2-- bes'4-- | % 25
  g'4-- g'2-- \breathe g'4-- | % 26
  g'4-- g'2-- g'4-- | % 27
  c''4-- c''2-- \breathe c''4-- | % 28
  bes'4--\> bes'2-- bes'4-- | % 29
  bes'4-- bes'2-- \breathe bes'4-- | % 30
  c''4--^\markup { \italic "rit." } c''2-- c''4-- | % 31
  d''4--\!\mp d''2-- \breathe d''4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 49" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 49" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses syncopation: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key ees \major \tempo "Allegro" 4 = 100 \mark \default r4 ees'2--\mp ees'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 ees'2-- ees'4-- | % 3
  r4 d'2-- d'4-- | % 4
  r4 ees'2-- ees'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 c'2-- c'4-- | % 7
  r4 f'2-- f'4-- | % 8
  \break
  \mark \default r4 ees'4-. r4 ees'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 ees'4-. r4 ees'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 ees'4-.\< r4 ees'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 c'4-. r4 c'4-. | % 15
  r4 f'4-.\! r4 f'4-. | % 16
  \break
  \mark \default g'1--\mf | % 17
  bes'1-- | % 18
  c''1-- \breathe | % 19
  bes'1-- | % 20
  bes'1--\< | % 21
  bes'1-- \breathe | % 22
  c''1-- | % 23
  bes'1--\! | % 24
  \break
  \mark \default g'4--\f g'2-- \breathe g'4-- | % 25
  bes'4-- bes'2-- bes'4-- | % 26
  c''4-- c''2-- c''4-- | % 27
  bes'4-- bes'2-- \breathe bes'4-- | % 28
  g'4--\> g'2-- g'4-- | % 29
  aes'4-- aes'2-- aes'4-- | % 30
  bes'4--^\markup { \italic "rit." } bes'2-- \breathe bes'4-- | % 31
  g'4--\!\mp g'2-- g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 50" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Moderato" 4 = 64 \mark \default r4 e'2--\p e'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 e'2-- e'4-- | % 3
  r4 c'2-- c'4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 e'2-- e'4-- | % 7
  r4 e'2-- e'4-- | % 8
  \break
  \key c \major \mark \default r4 c''4-.\mp r4 c''4-. | % 9
  r4 a'4-. r4 a'4-. | % 10
  r4 g'4-. r4 g'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 a'4-. r4 a'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 c''4-.\! r4 c''4-. | % 16
  \break
  \key a \minor \mark \default e'1--\f | % 17
  g'1-- \breathe | % 18
  g'1-- | % 19
  f'1-- \breathe | % 20
  e'1--\< | % 21
  c'1-- \breathe | % 22
  d'1-- | % 23
  e'1--\! \breathe | % 24
  \break
  \mark \default gis'2.\mf gis'4 | % 25
  a'8 a'4. a'2 \breathe | % 26
  a'2. a'4 | % 27
  g'8 g'4. g'2 \breathe | % 28
  a'2.\> a'4 | % 29
  a'2. \breathe a'4 | % 30
  b'2.^\markup { \italic "rit." } b'4 | % 31
  c''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 51" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 51" opus = "Feel two big beats to the bar, each in three: lilting and light, never heavy.  This piece uses sixteenth notes: count them carefully before you play. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key c \major \tempo "Jig tempo" 4. = 60 \mark \default r8 c'8-.\mf c'8-. r8 c'8-. c'8-. | % 1
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 2
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 3
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 4
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 5
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 6
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 7
  r8 e'8-. e'8-. r8 e'8-. e'8-. \breathe | % 8
  \break
  \key g \major \mark \default b'4.\mp b'4. | % 9
  b'2. | % 10
  a'4. a'4. | % 11
  a'2. \breathe | % 12
  a'4.\< a'4. | % 13
  b'4. b'4. | % 14
  c''4. c''4. | % 15
  b'2.\! | % 16
  \break
  \key c \major \mark \default r8 b8-.\f b8-. r8 b8-. b8-. | % 17
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 18
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 19
  r8 e'8-. e'8-. r8 e'8-. e'8-. | % 20
  r8 f'8-.\< f'8-. r8 f'8-. f'8-. | % 21
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 22
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 23
  r8 d'8-.\! d'8-. r8 d'8-. d'8-. | % 24
  \break
  \mark \default r8 a8-.\mf a8-. r8 a8-. a8-. | % 25
  r8 a8-. a8-. r8 a8-. a8-. | % 26
  r8 b8-. b8-. r8 b8-. b8-. | % 27
  r8 c'8-. c'8-. r8 c'8-. c'8-. | % 28
  r8 c'8-.\> c'8-. r8 c'8-. c'8-. | % 29
  r8 d'8-. d'8-. r8 d'8-. d'8-. | % 30
  r8 d'8-.^\markup { \italic "rit." } d'8-. r8 d'8-. d'8-. | % 31
  r8 c'8-.\!\mp c'8-. r8 c'8-. c'8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 52" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Easy swing" 4 = 124 \mark \default r4 d''4-.\mf r4 d''4-. | % 1
  c''4.-- c''8-. r2 | % 2
  r4 c''4-. r4 c''4-. | % 3
  bes'4.-- bes'8-. r2 | % 4
  r4 a'4-. r4 a'4-. | % 5
  a'4.-- a'8-. r2 | % 6
  r4 a'4-. r4 a'4-. | % 7
  a'4.-- a'8-. r2 | % 8
  \break
  \mark \default r4 d'4-.\mp r4 d'4-. | % 9
  d'4.-- d'8-. r2 | % 10
  r4 c'4-. r4 c'4-. | % 11
  c'4.-- c'8-. r2 | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  d'4.-- d'8-. r2 | % 14
  r4 d'4-. r4 d'4-. | % 15
  cis'4.--\! cis'8-. r2 | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default r4 d'4-.\f r4 d'4-. | % 17
  cis'4.-- cis'8-. r2 | % 18
  r4 d'4-. r4 d'4-. | % 19
  e'4.-- e'8-. r2 | % 20
  r4 f'4-.\< r4 f'4-. | % 21
  e'4.-- e'8-. r2 | % 22
  r4 d'4-. r4 d'4-. | % 23
  cis'4.--\! cis'8-. r2 | % 24
  \break
  \mark \default r4 a4-.\mf r4 a4-. | % 25
  bes4.-- bes8-. r2 | % 26
  r4 cis'4-. r4 cis'4-. | % 27
  cis'4.-- cis'8-. r2 | % 28
  r4 d'4-.\> r4 d'4-. | % 29
  c'4.-- c'8-. r2 | % 30
  r4 cis'4-.^\markup { \italic "rit." } r4 cis'4-. | % 31
  d'4.--\!\mp d'8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 53" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 53" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Moderato" 4 = 72 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 b4-.\mp r4 b4-. | % 9
  r4 c'4-. r4 c'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 b4-. r4 b4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \mark \default b1--\mf | % 17
  c'1-- \breathe | % 18
  d'1-- | % 19
  d'1-- | % 20
  c'1--\< \breathe | % 21
  c'1-- | % 22
  b1-- | % 23
  b1--\! \breathe | % 24
  \break
  \mark \default e'4--\f e'2-- e'4-- | % 25
  e'4-- e'2-- e'4-- | % 26
  fis'4-- fis'2-- \breathe fis'4-- | % 27
  g'4-- g'2-- g'4-- | % 28
  e'4--\> e'2-- e'4-- \breathe | % 29
  e'4-- e'2-- e'4-- | % 30
  dis'4--^\markup { \italic "rit." } dis'2-- dis'4-- | % 31
  e'4--\!\mp e'2-- \breathe e'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 54" opus = "Sing this like a folk song: relaxed, with the tune clear and the accompaniment never louder than the tune.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key bes \major \tempo "Allegretto" 4 = 86 \mark \default r4 bes'4-.\mf | % 1
  r4 bes'4-. | % 2
  r4 bes'4-. | % 3
  r4 c''4-. | % 4
  r4 a'4-. | % 5
  r4 bes'4-. | % 6
  r4 c''4-. | % 7
  r4 d''4-. | % 8
  \break
  \key f \major \mark \default c''2\mp | % 9
  c''2 | % 10
  d''2 | % 11
  bes'2 | % 12
  a'2\< \breathe | % 13
  a'2 | % 14
  bes'2 | % 15
  a'2\! | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 92 \mark \default d'2--\mf | % 17
  d'2-- | % 18
  c'2-- \breathe | % 19
  d'2-- | % 20
  d'2--\< | % 21
  ees'2-- | % 22
  ees'2-- | % 23
  f'2--\! | % 24
  \break
  \mark \default g'2--\f \breathe | % 25
  g'2-- | % 26
  f'2-- | % 27
  f'2-- | % 28
  g'2--\> | % 29
  g'2-- | % 30
  a'2--^\markup { \italic "rit." } \breathe | % 31
  bes'2--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 55" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 55" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key ees \major \tempo "Allegro" 4 = 82 \mark \default r4 ees'2--\mp ees'4-- | % 1
  r4 ees'2-- ees'4-- | % 2
  r4 d'2-- d'4-- | % 3
  r4 c'2-- c'4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 c'2-- c'4-- | % 6
  r4 bes2-- bes4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 ees'4-. r4 ees'4-. | % 9
  r4 ees'4-. r4 ees'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 bes4-. r4 bes4-. | % 15
  r4 c'4-.\! r4 c'4-. | % 16
  \break
  \mark \default g'1--\mf | % 17
  aes'1-- | % 18
  f'1-- \breathe | % 19
  ees'1-- | % 20
  ees'1--\< | % 21
  ees'1-- \breathe | % 22
  d'1-- | % 23
  ees'1--\! | % 24
  \break
  \mark \default g'4--\f g'2-- \breathe g'4-- | % 25
  aes'4-- aes'2-- aes'4-- | % 26
  f'4-- f'2-- f'4-- | % 27
  aes'4-- aes'2-- \breathe aes'4-- | % 28
  g'4--\> g'2-- g'4-- | % 29
  aes'4-- aes'2-- aes'4-- | % 30
  bes'4--^\markup { \italic "rit." } bes'2-- \breathe bes'4-- | % 31
  g'4--\!\mp g'2-- g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 56" opus = "Shape each phrase: grow toward the middle and settle at the end, and keep your tone even.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \minor \tempo "Moderato" 4 = 60 \mark \default r4 e'2--\p e'4-- | % 1
  r4 f'2-- f'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 c'2-- c'4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 b2-- b4-- | % 7
  r4 c'2-- c'4-- | % 8
  \break
  \mark \default r4 c'4-.\mp r4 c'4-. | % 9
  r4 c'4-. r4 c'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default c''1--\f | % 17
  b'1-- \breathe | % 18
  c''1-- | % 19
  a'1-- \breathe | % 20
  c''1--\< | % 21
  c''1-- \breathe | % 22
  a'1-- | % 23
  gis'1--\! \breathe | % 24
  \break
  \mark \default b'4\mf b'2. | % 25
  c''2 c''4 c''4 \breathe | % 26
  c''4 c''2. | % 27
  b'2 b'4 b'4 \breathe | % 28
  a'4\> a'2. | % 29
  a'4 a'2. \breathe | % 30
  b'2.^\markup { \italic "rit." } b'4 | % 31
  c''1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 57" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 57" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key f \major \tempo "March" 4 = 114 \mark \default r4 c'4-.\mf r4 c'4-. | % 1
  r4 c'4-. r4 c'4-. | % 2
  r4 c'4-. r4 c'4-. | % 3
  r4 d'4-. r4 d'4-. | % 4
  r4 c'4-. r4 c'4-. | % 5
  r4 c'4-. r4 c'4-. | % 6
  r4 c'4-. r4 c'4-. | % 7
  r4 c'4-. r4 c'4-. | % 8
  \break
  \key c \major \mark \default r4 g'4-.\f r4 g'4-. | % 9
  r4 a'4-. r4 a'4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 a'4-. r4 a'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \key f \major \mark \default r4 c'4-. r4 c'4-. | % 17
  r4 c'4-. r4 c'4-. | % 18
  r4 c'4-. r4 c'4-. | % 19
  r4 c'4-. r4 c'4-. | % 20
  r4 bes4-.\< r4 bes4-. | % 21
  r4 a4-. r4 a4-. | % 22
  r4 bes4-. r4 bes4-. | % 23
  r4 c'4-.\! r4 c'4-. | % 24
  \break
  \mark \default r4 c''4-.\ff r4 c''4-. | % 25
  r4 d''4-. r4 d''4-. | % 26
  r4 c''4-. r4 c''4-. | % 27
  r4 c''4-. r4 c''4-. | % 28
  r4 a'4-.\> r4 a'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 58" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \major \tempo "Andante" 4 = 62 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default b2.--\mp | % 9
  d'2.-- | % 10
  b2.-- \breathe | % 11
  d'2.-- | % 12
  c'2.--\< | % 13
  b2.-- \breathe | % 14
  c'2.-- | % 15
  a2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 66 \mark \default b2.--\mf \breathe | % 17
  d'2.-- | % 18
  b2.-- | % 19
  d'2.-- \breathe | % 20
  c'2.--\< | % 21
  b2.-- | % 22
  c'2.-- \breathe | % 23
  a2.--\! | % 24
  \break
  \mark \default g'2.--\f | % 25
  fis'2.-- \breathe | % 26
  g'2.-- | % 27
  fis'2.-- | % 28
  g'2.--\> \breathe | % 29
  g'2.-- | % 30
  a'2.--^\markup { \italic "rit." } | % 31
  b'2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 59" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 59" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses sixteenth notes: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Allegretto" 4 = 80 \mark \default r4 bes'2--\mp bes'4-- | % 1
  r4 c''2-- c''4-- | % 2
  r4 a'2-- a'4-- | % 3
  r4 a'2-- a'4-- | % 4
  r4 bes'2-- bes'4-- | % 5
  r4 g'2-- g'4-- | % 6
  r4 a'2-- a'4-- | % 7
  r4 a'2-- a'4-- | % 8
  \break
  \mark \default r4 bes'4-. r4 bes'4-. | % 9
  r4 c''4-. r4 c''4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 a'4-. r4 a'4-. | % 12
  r4 bes'4-.\< r4 bes'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 a'4-.\! r4 a'4-. | % 16
  \break
  \mark \default d'1--\mf | % 17
  ees'1-- | % 18
  c'1-- \breathe | % 19
  d'1-- | % 20
  d'1--\< | % 21
  c'1-- \breathe | % 22
  c'1-- | % 23
  d'1--\! | % 24
  \break
  \mark \default d'4--\f d'2-- \breathe d'4-- | % 25
  ees'4-- ees'2-- ees'4-- | % 26
  f'4-- f'2-- f'4-- | % 27
  a'4-- a'2-- \breathe a'4-- | % 28
  bes'4--\> bes'2-- bes'4-- | % 29
  c''4-- c''2-- c''4-- | % 30
  a'4--^\markup { \italic "rit." } a'2-- \breathe a'4-- | % 31
  bes'4--\!\mp bes'2-- bes'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 60" opus = "Swing the eighth notes: long, then short, over a relaxed, steady quarter-note pulse.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \minor \tempo "Medium swing" 4 = 106 \mark \default r4 ees'4-.\mf r4 ees'4-. | % 1
  d'4.-- d'8-. r2 | % 2
  r4 d'4-. r4 d'4-. | % 3
  c'4.-- c'8-. r2 | % 4
  r4 c'4-. r4 c'4-. | % 5
  d'4.-- d'8-. r2 | % 6
  r4 d'4-. r4 d'4-. | % 7
  ees'4.-- ees'8-. r2 | % 8
  \break
  \key ees \major \mark \default r4 g'4-.\mp r4 g'4-. | % 9
  aes'4.-- aes'8-. r2 | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  bes'4.-- bes'8-. r2 | % 12
  r4 c''4-.\< r4 c''4-. | % 13
  c''4.-- c''8-. r2 | % 14
  r4 c''4-. r4 c''4-. | % 15
  g'4.--\! g'8-. r2 | % 16
  \break
  \key c \minor \tempo "Più mosso" 4 = 114 \mark \default r4 ees'4-.\f r4 ees'4-. | % 17
  d'4.-- d'8-. r2 | % 18
  r4 ees'4-. r4 ees'4-. | % 19
  d'4.-- d'8-. r2 | % 20
  r4 c'4-.\< r4 c'4-. | % 21
  c'4.-- c'8-. r2 | % 22
  r4 c'4-. r4 c'4-. | % 23
  b4.--\! b8-. r2 | % 24
  \break
  \mark \default r4 g'4-.\mf r4 g'4-. | % 25
  aes'4.-- aes'8-. r2 | % 26
  r4 b'4-. r4 b'4-. | % 27
  b'4.-- b'8-. r2 | % 28
  r4 c''4-.\> r4 c''4-. | % 29
  bes'4.-- bes'8-. r2 | % 30
  r4 g'4-.^\markup { \italic "rit." } r4 g'4-. | % 31
  g'4.--\!\mp g'8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 61" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 61" opus = "The dotted rhythms bounce: play the short note short and light.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 6/8 \key ees \major \tempo "Allegro" 4. = 70 \mark \default r8 bes'8-.\mf bes'8-. r8 bes'8-. bes'8-. | % 1
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. | % 2
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. | % 3
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. | % 4
  r8 c''8-. c''8-. r8 c''8-. c''8-. | % 5
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. | % 6
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. | % 7
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. \breathe | % 8
  \break
  \mark \default g'4.\mp g'4. | % 9
  f'4. f'4. | % 10
  f'4. f'4. | % 11
  c''4. c''4. | % 12
  c''4.\< c''4. \breathe | % 13
  bes'4. bes'4. | % 14
  aes'4. aes'4. | % 15
  bes'2.\! | % 16
  \break
  \mark \default r8 ees'8-.\f ees'8-. r8 ees'8-. ees'8-. | % 17
  r8 f'8-. f'8-. r8 f'8-. f'8-. | % 18
  r8 g'8-. g'8-. r8 g'8-. g'8-. | % 19
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. | % 20
  r8 g'8-.\< g'8-. r8 g'8-. g'8-. | % 21
  r8 c''8-. c''8-. r8 c''8-. c''8-. | % 22
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. | % 23
  r8 bes'8-.\! bes'8-. r8 bes'8-. bes'8-. | % 24
  \break
  \mark \default r8 f'8-.\mf f'8-. r8 f'8-. f'8-. | % 25
  r8 c''8-. c''8-. r8 c''8-. c''8-. | % 26
  r8 c''8-. c''8-. r8 c''8-. c''8-. | % 27
  r8 bes'8-. bes'8-. r8 bes'8-. bes'8-. | % 28
  r8 g'8-.\> g'8-. r8 g'8-. g'8-. | % 29
  r8 aes'8-. aes'8-. r8 aes'8-. aes'8-. | % 30
  r8 bes'8-.^\markup { \italic "rit." } bes'8-. r8 bes'8-. bes'8-. | % 31
  r8 bes'8-.\!\mp bes'8-. r8 bes'8-. bes'8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 62" opus = "Keep the accompaniment short and soft so the tune floats on top.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key g \minor \tempo "Tempo di valse" 4 = 108 \mark \default r4 d'4-.\mp d'4-. | % 1
  r4 ees'4-. ees'4-. | % 2
  r4 c'4-. c'4-. | % 3
  r4 d'4-. d'4-. | % 4
  r4 d'4-. d'4-. | % 5
  r4 ees'4-. ees'4-. | % 6
  r4 d'4-. d'4-. | % 7
  r4 d'4-. d'4-. | % 8
  \break
  \mark \default r4 ees'4-.\mf ees'4-. | % 9
  r4 d'4-. d'4-. | % 10
  r4 d'4-. d'4-. | % 11
  r4 d'4-. d'4-. | % 12
  r4 d'4-.\< d'4-. | % 13
  r4 ees'4-. ees'4-. | % 14
  r4 d'4-. d'4-. | % 15
  r4 d'4-.\! d'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 116 \mark \default r4 bes'4-.\f bes'4-. | % 17
  r4 g'4-. g'4-. | % 18
  r4 a'4-. a'4-. | % 19
  r4 bes'4-. bes'4-. | % 20
  r4 c''4-.\< c''4-. | % 21
  r4 d''4-. d''4-. | % 22
  r4 c''4-. c''4-. | % 23
  r4 a'4-.\! a'4-. | % 24
  \break
  \mark \default fis'2.\mf | % 25
  fis'2. | % 26
  g'2. | % 27
  g'2. | % 28
  g'2.\> \breathe | % 29
  g'2. | % 30
  a'2^\markup { \italic "rit." } a'4 | % 31
  bes'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 63" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 63" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key f \major \tempo "Adagio" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default c'2.--\mp | % 9
  d'2.-- | % 10
  d'2.-- \breathe | % 11
  c'2.-- | % 12
  c'2.--\< | % 13
  d'2.-- \breathe | % 14
  d'2.-- | % 15
  e'2.--\! | % 16
  \break
  \mark \default c'2.--\mf \breathe | % 17
  d'2.-- | % 18
  d'2.-- | % 19
  c'2.-- \breathe | % 20
  c'2.--\< | % 21
  d'2.-- | % 22
  d'2.-- \breathe | % 23
  e'2.--\! | % 24
  \break
  \mark \default f'2.--\f | % 25
  f'2.-- \breathe | % 26
  f'2.-- | % 27
  e'2.-- | % 28
  f'2.--\> \breathe | % 29
  f'2.-- | % 30
  e'2.--^\markup { \italic "rit." } | % 31
  f'2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 64" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Bossa nova" 4 = 104 \mark \default r8 d'8-.\mf r8 d'8-. r8 d'8-. r8 d'8-. | % 1
  r8 d'8-. r8 d'8-. r4 d'4-. | % 2
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 3
  r8 d'8-. r8 d'8-. r4 d'4-. | % 4
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 5
  r8 d'8-. r8 d'8-. r4 d'4-. | % 6
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 7
  r8 d'8-. r8 d'8-. r4 d'4-. | % 8
  \break
  \key d \major \mark \default r8 a8-.\mp r8 a8-. r8 a8-. r8 a8-. | % 9
  r8 a8-. r8 a8-. r4 a4-. | % 10
  r8 b8-. r8 b8-. r8 b8-. r8 b8-. | % 11
  r8 b8-. r8 b8-. r4 b4-. | % 12
  r8 d'8-.\< r8 d'8-. r8 d'8-. r8 d'8-. | % 13
  r8 d'8-. r8 d'8-. r4 d'4-. | % 14
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 15
  r8 d'8-.\! r8 d'8-. r4 d'4-. | % 16
  \break
  \key g \major \tempo "Più mosso" 4 = 112 \mark \default r8 b'8-.\mf r8 b'8-. r8 b'8-. r8 b'8-. | % 17
  r8 b'8-. r8 b'8-. r4 b'4-. | % 18
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 19
  r8 b'8-. r8 b'8-. r4 b'4-. | % 20
  r8 a'8-.\< r8 a'8-. r8 a'8-. r8 a'8-. | % 21
  r8 a'8-. r8 a'8-. r4 a'4-. | % 22
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 23
  r8 a'8-.\! r8 a'8-. r4 a'4-. | % 24
  \break
  \mark \default r8 e'8-.\f r8 e'8-. r8 e'8-. r8 e'8-. | % 25
  r8 e'8-. r8 e'8-. r4 e'4-. | % 26
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 27
  r8 d'8-. r8 d'8-. r4 d'4-. | % 28
  r8 e'8-.\> r8 e'8-. r8 e'8-. r8 e'8-. | % 29
  r8 e'8-. r8 e'8-. r4 e'4-. | % 30
  r8 d'8-.^\markup { \italic "rit." } r8 d'8-. r8 d'8-. r8 d'8-. | % 31
  r8 d'8-.\!\mp r8 d'8-. r4 d'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 65" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 65" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key d \minor \tempo "Allegretto" 4 = 98 \mark \default r4 f'2--\mp f'4-- | % 1
  r4 e'2-- e'4-- | % 2
  r4 f'2-- f'4-- | % 3
  r4 e'2-- e'4-- | % 4
  r4 f'2-- f'4-- | % 5
  r4 e'2-- e'4-- | % 6
  r4 f'2-- f'4-- | % 7
  r4 e'2-- e'4-- | % 8
  \break
  \mark \default r4 f'4-. r4 f'4-. | % 9
  r4 e'4-. r4 e'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 e'4-. r4 e'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \mark \default d'1--\mf | % 17
  c'1-- | % 18
  d'1-- \breathe | % 19
  cis'1-- | % 20
  d'1--\< | % 21
  c'1-- | % 22
  d'1-- \breathe | % 23
  cis'1--\! | % 24
  \break
  \mark \default f'4--\f f'2-- f'4-- | % 25
  e'4-- e'2-- e'4-- | % 26
  f'4-- f'2-- \breathe f'4-- | % 27
  e'4-- e'2-- e'4-- | % 28
  f'4--\> f'2-- f'4-- | % 29
  g'4-- g'2-- g'4-- \breathe | % 30
  a'4--^\markup { \italic "rit." } a'2-- a'4-- | % 31
  a'4--\!\mp a'2-- a'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 66" opus = "Play the off-beats lightly so the groove bounces.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Medium swing" 4 = 124 \mark \default r4 b4-.\mf r4 b4-. | % 1
  b4.-- b8-. r2 | % 2
  r4 b4-. r4 b4-. | % 3
  c'4.-- c'8-. r2 | % 4
  r4 b4-. r4 b4-. | % 5
  b4.-- b8-. r2 | % 6
  r4 b4-. r4 b4-. | % 7
  b4.-- b8-. r2 | % 8
  \break
  \mark \default r4 g'4-.\mp r4 g'4-. | % 9
  fis'4.-- fis'8-. r2 | % 10
  r4 g'4-. r4 g'4-. | % 11
  a'4.-- a'8-. r2 | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  fis'4.-- fis'8-. r2 | % 14
  r4 e'4-. r4 e'4-. | % 15
  dis'4.--\! dis'8-. r2 | % 16
  \break
  \tempo "Più mosso" 4 = 133 \mark \default r4 b4-.\f r4 b4-. | % 17
  d'4.-- d'8-. r2 | % 18
  r4 d'4-. r4 d'4-. | % 19
  d'4.-- d'8-. r2 | % 20
  r4 d'4-.\< r4 d'4-. | % 21
  e'4.-- e'8-. r2 | % 22
  r4 e'4-. r4 e'4-. | % 23
  dis'4.--\! dis'8-. r2 | % 24
  \break
  \mark \default r4 e'4-.\mf r4 e'4-. | % 25
  e'4.-- e'8-. r2 | % 26
  r4 d'4-. r4 d'4-. | % 27
  d'4.-- d'8-. r2 | % 28
  r4 e'4-.\> r4 e'4-. | % 29
  fis'4.-- fis'8-. r2 | % 30
  r4 fis'4-.^\markup { \italic "rit." } r4 fis'4-. | % 31
  e'4.--\!\mp e'8-. r2 | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 67" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 67" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key c \major \tempo "Alla marcia" 4 = 100 \mark \default r8 e'8-.\mf r8 e'8-. | % 1
  r8 e'8-. r8 e'8-. | % 2
  r8 d'8-. r8 d'8-. | % 3
  r8 c'8-. r8 c'8-. | % 4
  r8 c'8-. r8 c'8-. | % 5
  r8 c'8-. r8 c'8-. | % 6
  r8 b8-. r8 b8-. | % 7
  r8 c'8-. r8 c'8-. | % 8
  \break
  \key g \major \mark \default r8 b8-.\f r8 b8-. | % 9
  r8 b8-. r8 b8-. | % 10
  r8 c'8-. r8 c'8-. | % 11
  r8 c'8-. r8 c'8-. | % 12
  r8 d'8-.\< r8 d'8-. | % 13
  r8 e'8-. r8 e'8-. | % 14
  r8 c'8-. r8 c'8-. | % 15
  r8 b8-.\! r8 b8-. | % 16
  \break
  \key c \major \mark \default r8 g'8-. r8 g'8-. | % 17
  r8 g'8-. r8 g'8-. | % 18
  r8 g'8-. r8 g'8-. | % 19
  r8 g'8-. r8 g'8-. | % 20
  r8 g'8-.\< r8 g'8-. | % 21
  r8 g'8-. r8 g'8-. | % 22
  r8 f'8-. r8 f'8-. | % 23
  r8 g'8-.\! r8 g'8-. | % 24
  \break
  \mark \default r8 b8-.\ff r8 b8-. | % 25
  r8 d'8-. r8 d'8-. | % 26
  r8 c'8-. r8 c'8-. | % 27
  r8 c'8-. r8 c'8-. | % 28
  r8 c'8-.\> r8 c'8-. | % 29
  r8 d'8-. r8 d'8-. | % 30
  r8 d'8-.^\markup { \italic "rit." } r8 d'8-. | % 31
  r8 e'8-.\!\mp r8 e'8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 68" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Moderato" 4 = 64 \mark \default R1*4/4 | % 1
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
  r4 cis'4-. r4 cis'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 e'4-. r4 e'4-. | % 15
  r4 cis'4-.\! r4 cis'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 69 \mark \default a1--\mf | % 17
  b1-- \breathe | % 18
  b1-- | % 19
  cis'1-- | % 20
  d'1--\< \breathe | % 21
  d'1-- | % 22
  e'1-- | % 23
  cis'1--\! \breathe | % 24
  \break
  \mark \default fis'4--\f fis'2-- fis'4-- | % 25
  g'4-- g'2-- g'4-- | % 26
  fis'4-- fis'2-- \breathe fis'4-- | % 27
  a'4-- a'2-- a'4-- | % 28
  fis'4--\> fis'2-- fis'4-- \breathe | % 29
  g'4-- g'2-- g'4-- | % 30
  a'4--^\markup { \italic "rit." } a'2-- a'4-- | % 31
  fis'4--\!\mp fis'2-- \breathe fis'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 69" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 69" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  This piece uses dotted-eighth and sixteenth rhythms: count them carefully before you play." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \minor \tempo "Moderato" 4 = 100 \mark \default r4 fis'2--\mp fis'4-- | % 1
  r4 g'2-- g'4-- | % 2
  r4 a'2-- a'4-- | % 3
  r4 ais'2-- ais'4-- | % 4
  r4 b'2-- b'4-- | % 5
  r4 b'2-- b'4-- | % 6
  r4 cis''2-- cis''4-- | % 7
  r4 cis''2-- cis''4-- | % 8
  \break
  \mark \default r4 fis'4-. r4 fis'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 ais'4-. r4 ais'4-. | % 12
  r4 b'4-.\< r4 b'4-. | % 13
  r4 b'4-. r4 b'4-. | % 14
  r4 cis''4-. r4 cis''4-. | % 15
  r4 cis''4-.\! r4 cis''4-. | % 16
  \break
  \mark \default b1--\mf | % 17
  b1-- | % 18
  cis'1-- \breathe | % 19
  cis'1-- | % 20
  d'1--\< | % 21
  g'1-- | % 22
  a'1-- \breathe | % 23
  ais'1--\! | % 24
  \break
  \mark \default fis'4--\f fis'2-- fis'4-- | % 25
  g'4-- g'2-- g'4-- | % 26
  a'4-- a'2-- \breathe a'4-- | % 27
  ais'4-- ais'2-- ais'4-- | % 28
  b'4--\> b'2-- b'4-- | % 29
  b'4-- b'2-- b'4-- \breathe | % 30
  ais'4--^\markup { \italic "rit." } ais'2-- ais'4-- | % 31
  b'4--\!\mp b'2-- b'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 70" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key bes \major \tempo "Moderato waltz" 4 = 116 \mark \default r4 d'4-.\mp d'4-. | % 1
  r4 d'4-. d'4-. | % 2
  r4 ees'4-. ees'4-. | % 3
  r4 c'4-. c'4-. | % 4
  r4 d'4-. d'4-. | % 5
  r4 d'4-. d'4-. | % 6
  r4 f'4-. f'4-. | % 7
  r4 f'4-. f'4-. | % 8
  \break
  \key f \major \mark \default r4 a'4-.\mf a'4-. | % 9
  r4 a'4-. a'4-. | % 10
  r4 bes'4-. bes'4-. | % 11
  r4 c''4-. c''4-. | % 12
  r4 c''4-.\< c''4-. | % 13
  r4 d''4-. d''4-. | % 14
  r4 a'4-. a'4-. | % 15
  r4 a'4-.\! a'4-. | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 125 \mark \default r4 d'4-.\f d'4-. | % 17
  r4 d'4-. d'4-. | % 18
  r4 d'4-. d'4-. | % 19
  r4 d'4-. d'4-. | % 20
  r4 bes4-.\< bes4-. | % 21
  r4 bes4-. bes4-. | % 22
  r4 c'4-. c'4-. | % 23
  r4 a4-.\! a4-. | % 24
  \break
  \mark \default ees''2\mf ees''4 | % 25
  c''8 c''4 c''4. | % 26
  bes'2 bes'4 | % 27
  a'8 a'4 a'4. | % 28
  g'2\> \breathe g'4 | % 29
  g'2 g'4 | % 30
  f'2^\markup { \italic "rit." } f'4 | % 31
  f'2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 71" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 71" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \major \tempo "Rhumba" 4 = 102 \mark \default r8 d'8-.\mf r8 d'8-. r8 d'8-. r8 d'8-. | % 1
  r8 d'8-. r8 d'8-. r4 d'4-. | % 2
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 3
  r8 d'8-. r8 d'8-. r4 d'4-. | % 4
  r8 cis'8-. r8 cis'8-. r8 cis'8-. r8 cis'8-. | % 5
  r8 e'8-. r8 e'8-. r4 e'4-. | % 6
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 7
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 8
  \break
  \mark \default r8 fis'8-.\mp r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 9
  r8 g'8-. r8 g'8-. r4 g'4-. | % 10
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 11
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 12
  r8 fis'8-.\< r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 13
  r8 b'8-. r8 b'8-. r4 b'4-. | % 14
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 15
  r8 a'8-.\! r8 a'8-. r4 a'4-. | % 16
  \break
  \mark \default r8 d''8-.\mf r8 d''8-. r8 d''8-. r8 d''8-. | % 17
  r8 b'8-. r8 b'8-. r4 b'4-. | % 18
  r8 cis''8-. r8 cis''8-. r8 cis''8-. r8 cis''8-. | % 19
  r8 b'8-. r8 b'8-. r4 b'4-. | % 20
  r8 a'8-.\< r8 a'8-. r8 a'8-. r8 a'8-. | % 21
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 22
  r8 fis'8-. r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 23
  r8 e'8-.\! r8 e'8-. r4 e'4-. | % 24
  \break
  \mark \default r8 fis'8-.\f r8 fis'8-. r8 fis'8-. r8 fis'8-. | % 25
  r8 fis'8-. r8 fis'8-. r4 fis'4-. | % 26
  r8 e'8-. r8 e'8-. r8 e'8-. r8 e'8-. | % 27
  r8 e'8-. r8 e'8-. r4 e'4-. | % 28
  r8 d'8-.\> r8 d'8-. r8 d'8-. r8 d'8-. | % 29
  r8 e'8-. r8 e'8-. r4 e'4-. | % 30
  r8 e'8-.^\markup { \italic "rit." } r8 e'8-. r8 e'8-. r8 e'8-. | % 31
  r8 fis'8-.\!\mp r8 fis'8-. r4 fis'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 72" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Driving rock" 4 = 126 \mark \default r4 b4->\mf r4 b4-> | % 1
  r4 b4-> r4 b4-> | % 2
  r4 cis'4-> r4 cis'4-> | % 3
  r4 cis'4-> r4 cis'8-> cis'8-> | % 4
  r4 b4-> r4 b4-> | % 5
  r4 b4-> r4 b4-> | % 6
  r4 cis'4-> r4 cis'4-> | % 7
  r4 d'4-> r4 d'8-> d'8-> | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 126 \mark \default r4 b'4-.\mp b'4-. | % 9
  r4 a'4-. a'4-. | % 10
  r4 a'4-. a'4-. | % 11
  r4 a'4-. a'4-. | % 12
  r4 a'4-.\< a'4-. | % 13
  r4 b'4-. b'4-. | % 14
  r4 b'4-. b'4-. | % 15
  r4 ais'4-.\! ais'4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 136 \mark \default r4 b4->\f r4 b4-> | % 17
  r4 b4-> r4 b4-> | % 18
  r4 ais4-> r4 ais4-> | % 19
  r4 b4-> r4 b8-> b8-> | % 20
  r4 cis'4->\< r4 cis'4-> | % 21
  r4 d'4-> r4 d'4-> | % 22
  r4 b4-> r4 b4-> | % 23
  r4 ais4->\! r4 ais8-> ais8-> | % 24
  \break
  \mark \default r4 d'4->\ff r4 d'4-> | % 25
  r4 d'4-> r4 d'4-> | % 26
  r4 e'4-> r4 e'4-> | % 27
  r4 e'4-> r4 e'8-> e'8-> | % 28
  r4 d'4->\> r4 d'4-> | % 29
  r4 cis'4-> r4 cis'4-> | % 30
  r4 cis'4->^\markup { \italic "rit." } r4 cis'4-> | % 31
  r4 d'4->\!\mp r4 d'8-> d'8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 73" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 73" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Andante" 4 = 62 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 c''4-.\mp r4 c''4-. | % 9
  r4 c''4-. r4 c''4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 a'4-. r4 a'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 f'4-. r4 f'4-. | % 14
  r4 f'4-. r4 f'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \mark \default c''1--\mf | % 17
  c''1-- \breathe | % 18
  a'1-- | % 19
  a'1-- \breathe | % 20
  f'1--\< | % 21
  f'1-- \breathe | % 22
  f'1-- | % 23
  e'1--\! \breathe | % 24
  \break
  \mark \default c''4--\f c''2-- c''4-- | % 25
  c''4-- c''2-- c''4-- \breathe | % 26
  d''4-- d''2-- d''4-- | % 27
  c''4-- c''2-- c''4-- \breathe | % 28
  bes'4--\> bes'2-- bes'4-- | % 29
  a'4-- a'2-- a'4-- \breathe | % 30
  g'4--^\markup { \italic "rit." } g'2-- g'4-- | % 31
  a'4--\!\mp a'2-- a'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 74" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Tempo di marcia" 4 = 112 \mark \default r4 b4-.\mf r4 b4-. | % 1
  r4 b4-. r4 b4-. | % 2
  r4 e'4-. r4 e'4-. | % 3
  r4 e'4-. r4 e'4-. | % 4
  r4 d'4-. r4 d'4-. | % 5
  r4 d'4-. r4 d'4-. | % 6
  r4 d'4-. r4 d'4-. | % 7
  r4 d'4-. r4 d'4-. | % 8
  \break
  \key d \major \mark \default r4 a4-.\f r4 a4-. | % 9
  r4 a4-. r4 a4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \key g \major \tempo "Più mosso" 4 = 120 \mark \default r4 b'4-. r4 b'4-. | % 17
  r4 b'4-. r4 b'4-. | % 18
  r4 b'4-. r4 b'4-. | % 19
  r4 b'4-. r4 b'4-. | % 20
  r4 c''4-.\< r4 c''4-. | % 21
  r4 a'4-. r4 a'4-. | % 22
  r4 a'4-. r4 a'4-. | % 23
  r4 fis'4-.\! r4 fis'4-. | % 24
  \break
  \mark \default r4 b4-.\ff r4 b4-. | % 25
  r4 b4-. r4 b4-. | % 26
  r4 c'4-. r4 c'4-. | % 27
  r4 c'4-. r4 c'4-. | % 28
  r4 c'4-.\> r4 c'4-. | % 29
  r4 c'4-. r4 c'4-. | % 30
  r4 a4-.^\markup { \italic "rit." } r4 a4-. | % 31
  r4 b4-.\!\mp r4 b4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 75" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 75" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Moderato" 4 = 88 \mark \default r4 d'2--\mp d'4-- | % 1
  r4 d'2-- d'4-- | % 2
  r4 e'2-- e'4-- | % 3
  r4 e'2-- e'4-- | % 4
  r4 d'2-- d'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 e'2-- e'4-- | % 7
  r4 e'2-- e'4-- | % 8
  \break
  \mark \default r4 d'4-. r4 d'4-. | % 9
  r4 d'4-. r4 d'4-. | % 10
  r4 e'4-. r4 e'4-. | % 11
  r4 e'4-. r4 e'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 e'4-. r4 e'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \mark \default a'1--\mf | % 17
  bes'1-- | % 18
  g'1-- \breathe | % 19
  a'1-- | % 20
  a'1--\< | % 21
  bes'1-- \breathe | % 22
  c''1-- | % 23
  cis''1--\! | % 24
  \break
  \mark \default a4--\f a2-- a4-- \breathe | % 25
  bes4-- bes2-- bes4-- | % 26
  c'4-- c'2-- c'4-- | % 27
  cis'4-- cis'2-- cis'4-- \breathe | % 28
  d'4--\> d'2-- d'4-- | % 29
  d'4-- d'2-- d'4-- | % 30
  cis'4--^\markup { \italic "rit." } cis'2-- cis'4-- \breathe | % 31
  d'4--\!\mp d'2-- d'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 76" opus = "Feel one big beat to the bar: a light first beat, then two soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key e \minor \tempo "Moderato waltz" 4 = 116 \mark \default r4 g'4-.\mp g'4-. | % 1
  r4 fis'4-. fis'4-. | % 2
  r4 e'4-. e'4-. | % 3
  r4 g'4-. g'4-. | % 4
  r4 g'4-. g'4-. | % 5
  r4 b'4-. b'4-. | % 6
  r4 b'4-. b'4-. | % 7
  r4 b'4-. b'4-. | % 8
  \break
  \mark \default r4 b'4-.\mf b'4-. | % 9
  r4 b'4-. b'4-. | % 10
  r4 c''4-. c''4-. | % 11
  r4 b'4-. b'4-. | % 12
  r4 g'4-.\< g'4-. | % 13
  r4 g'4-. g'4-. | % 14
  r4 a'4-. a'4-. | % 15
  r4 fis'4-.\! fis'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 125 \mark \default r4 g'4-.\f g'4-. | % 17
  r4 a'4-. a'4-. | % 18
  r4 b'4-. b'4-. | % 19
  r4 c''4-. c''4-. | % 20
  r4 b'4-.\< b'4-. | % 21
  r4 g'4-. g'4-. | % 22
  r4 a'4-. a'4-. | % 23
  r4 fis'4-.\! fis'4-. | % 24
  \break
  \mark \default fis'4\mf fis'2 | % 25
  e'2 e'4 | % 26
  e'4 e'2 | % 27
  dis'2 dis'4 | % 28
  c'4\> c'2 \breathe | % 29
  c'4 c'2 | % 30
  b2^\markup { \italic "rit." } b4 | % 31
  b2.\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 77" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 77" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key bes \major \tempo "Moderato" 2 = 52 \mark \default d'8\f d'4. d'2 | % 1
  d'2 d'2 | % 2
  bes8 bes4. bes2 | % 3
  bes2 \breathe bes2 | % 4
  bes8 bes4. bes2 | % 5
  c'2 c'2 | % 6
  c'8 c'4. c'2 \breathe | % 7
  d'1 | % 8
  \break
  \key f \major \mark \default f'4--\mp f'2-- f'4-- | % 9
  f'4-- f'2-- f'4-- | % 10
  e'4-- e'2-- \breathe e'4-- | % 11
  e'4-- e'2-- e'4-- | % 12
  f'4--\< f'2-- f'4-- | % 13
  f'4-- f'2-- f'4-- | % 14
  f'4-- f'2-- \breathe f'4-- | % 15
  f'4--\! f'2-- f'4-- | % 16
  \break
  \key bes \major \mark \default bes'1--\f | % 17
  c''1-- | % 18
  a'1-- \breathe | % 19
  a'1-- | % 20
  c''1--\< | % 21
  c''1-- | % 22
  c''1-- \breathe | % 23
  a'1--\! | % 24
  \break
  \mark \default r4 d'4-.\ff r4 d'4-. | % 25
  r4 d'4-. r4 d'4-. | % 26
  r4 ees'4-. r4 ees'4-. | % 27
  r4 ees'4-. r4 ees'4-. | % 28
  r4 ees'4-.\> r4 ees'4-. | % 29
  r4 ees'4-. r4 ees'4-. | % 30
  r4 c'4-.^\markup { \italic "rit." } r4 c'4-. | % 31
  r4 d'4-.\!\mp r4 d'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 78" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key ees \major \tempo "Adagio" 4 = 58 \mark \default R1*3/4 | % 1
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
  c'2.-- \breathe | % 11
  bes2.-- | % 12
  bes2.--\< | % 13
  c'2.-- \breathe | % 14
  c'2.-- | % 15
  d'2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 62 \mark \default bes2.--\mf \breathe | % 17
  c'2.-- | % 18
  c'2.-- | % 19
  bes2.-- \breathe | % 20
  bes2.--\< | % 21
  c'2.-- | % 22
  c'2.-- \breathe | % 23
  d'2.--\! | % 24
  \break
  \mark \default ees'2.--\f | % 25
  ees'2.-- \breathe | % 26
  ees'2.-- | % 27
  f'2.-- | % 28
  g'2.--\> \breathe | % 29
  aes'2.-- | % 30
  bes'2.--^\markup { \italic "rit." } | % 31
  g'2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 79" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 79" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \minor \tempo "Allegro" 4 = 90 \mark \default r4 bes2--\mp bes4-- | % 1
  r4 bes2-- bes4-- | % 2
  r4 c'2-- c'4-- | % 3
  r4 a2-- a4-- | % 4
  r4 bes2-- bes4-- | % 5
  r4 ees'2-- ees'4-- | % 6
  r4 ees'2-- ees'4-- | % 7
  r4 d'2-- d'4-- | % 8
  \break
  \mark \default r4 bes4-. r4 bes4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 a4-. r4 a4-. | % 12
  r4 bes4-.\< r4 bes4-. | % 13
  r4 ees'4-. r4 ees'4-. | % 14
  r4 ees'4-. r4 ees'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \mark \default g'1--\mf | % 17
  g'1-- | % 18
  g'1-- \breathe | % 19
  fis'1-- | % 20
  g'1--\< | % 21
  g'1-- \breathe | % 22
  g'1-- | % 23
  fis'1--\! | % 24
  \break
  \mark \default g'4--\f g'2-- g'4-- \breathe | % 25
  g'4-- g'2-- g'4-- | % 26
  g'4-- g'2-- g'4-- | % 27
  fis'4-- fis'2-- fis'4-- \breathe | % 28
  g'4--\> g'2-- g'4-- | % 29
  g'4-- g'2-- g'4-- | % 30
  fis'4--^\markup { \italic "rit." } fis'2-- fis'4-- \breathe | % 31
  g'4--\!\mp g'2-- g'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 80" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Straight eighths" 4 = 126 \mark \default r4 c'4->\mf r4 c'4-> | % 1
  r4 c'4-> r4 c'4-> | % 2
  r4 d'4-> r4 d'4-> | % 3
  r4 d'4-> r4 d'8-> d'8-> | % 4
  r4 c'4-> r4 c'4-> | % 5
  r4 b4-> r4 b4-> | % 6
  r4 b4-> r4 b4-> | % 7
  r4 c'4-> r4 c'8-> c'8-> | % 8
  \break
  \key c \major \mark \default r4 d'4->\mp r4 d'4-> | % 9
  r4 e'4-> r4 e'4-> | % 10
  r4 d'4-> r4 d'4-> | % 11
  r4 d'4-> r4 d'8-> d'8-> | % 12
  r4 e'4->\< r4 e'4-> | % 13
  r4 e'4-> r4 e'4-> | % 14
  r4 f'4-> r4 f'4-> | % 15
  r4 e'4->\! r4 e'8-> e'8-> | % 16
  \break
  \key a \minor \tempo "Più mosso" 4 = 136 \mark \default r4 c'4->\f r4 c'4-> | % 17
  r4 b4-> r4 b4-> | % 18
  r4 e'4-> r4 e'4-> | % 19
  r4 d'4-> r4 d'8-> d'8-> | % 20
  r4 d'4->\< r4 d'4-> | % 21
  r4 d'4-> r4 d'4-> | % 22
  r4 d'4-> r4 d'4-> | % 23
  r4 b4->\! r4 b8-> b8-> | % 24
  \break
  \mark \default r4 f'4->\ff r4 f'4-> | % 25
  r4 d'4-> r4 d'4-> | % 26
  r4 e'4-> r4 e'4-> | % 27
  r4 e'4-> r4 e'8-> e'8-> | % 28
  r4 a'4->\> r4 a'4-> | % 29
  r4 a'4-> r4 a'4-> | % 30
  r4 gis'4->^\markup { \italic "rit." } r4 gis'4-> | % 31
  r4 a'4->\!\mp r4 a'8-> a'8-> | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 81" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 81" opus = "Every beat 1 is the strongest: lean into it, and match your note lengths exactly.  It is in a minor key, so listen for the darker colour and watch for accidentals. Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key g \minor \tempo "March" 4 = 108 \mark \default r4 bes4-.\mf r4 bes4-. | % 1
  r4 bes4-. r4 bes4-. | % 2
  r4 c'4-. r4 c'4-. | % 3
  r4 c'4-. r4 c'4-. | % 4
  r4 d'4-. r4 d'4-. | % 5
  r4 d'4-. r4 d'4-. | % 6
  r4 d'4-. r4 d'4-. | % 7
  r4 d'4-. r4 d'4-. | % 8
  \break
  \key bes \major \mark \default r4 f'4-.\f r4 f'4-. | % 9
  r4 f'4-. r4 f'4-. | % 10
  r4 f'4-. r4 f'4-. | % 11
  r4 ees'4-. r4 ees'4-. | % 12
  r4 f'4-.\< r4 f'4-. | % 13
  r4 ees'4-. r4 ees'4-. | % 14
  r4 ees'4-. r4 ees'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \key g \minor \mark \default r4 d'4-. r4 d'4-. | % 17
  r4 d'4-. r4 d'4-. | % 18
  r4 d'4-. r4 d'4-. | % 19
  r4 d'4-. r4 d'4-. | % 20
  r4 ees'4-.\< r4 ees'4-. | % 21
  r4 ees'4-. r4 ees'4-. | % 22
  r4 c'4-. r4 c'4-. | % 23
  r4 a4-.\! r4 a4-. | % 24
  \break
  \mark \default r4 bes'4-.\ff r4 bes'4-. | % 25
  r4 bes'4-. r4 bes'4-. | % 26
  r4 a'4-. r4 a'4-. | % 27
  r4 g'4-. r4 g'4-. | % 28
  r4 g'4-.\> r4 g'4-. | % 29
  r4 a'4-. r4 a'4-. | % 30
  r4 a'4-.^\markup { \italic "rit." } r4 a'4-. | % 31
  r4 bes'4-.\!\mp r4 bes'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 82" opus = "Keep it light and bouncy, with a steady pulse and the off-beats placed exactly between the beats.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \minor \tempo "Allegro moderato" 4 = 100 \mark \default c''4--\mf c''2-- c''4-- | % 1
  b'4-- b'2-- b'4-- | % 2
  a'4-- a'2-- a'4-- | % 3
  a'4-- a'2-- \breathe a'4-- | % 4
  a'4-- a'2-- a'4-- | % 5
  b'4-- b'2-- b'4-- | % 6
  b'4-- b'2-- b'4-- \breathe | % 7
  c''4-- c''2-- c''4-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 100 \mark \default r4 gis'4-.\mp gis'4-. | % 9
  r4 a'4-. a'4-. | % 10
  r4 a'4-. a'4-. | % 11
  r4 gis'4-. gis'4-. | % 12
  r4 a'4-.\< a'4-. | % 13
  r4 a'4-. a'4-. | % 14
  r4 a'4-. a'4-. | % 15
  r4 gis'4-.\! gis'4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 108 \mark \default c'4--\mf c'2-- c'4-- | % 17
  b4-- b2-- b4-- | % 18
  c'4-- c'2-- c'4-- \breathe | % 19
  b4-- b2-- b4-- | % 20
  c'4--\< c'2-- c'4-- | % 21
  c'4-- c'2-- c'4-- | % 22
  d'4-- d'2-- \breathe d'4-- | % 23
  b4--\! b2-- b4-- | % 24
  \break
  \mark \default e'1--\f | % 25
  e'1-- | % 26
  f'1-- \breathe | % 27
  f'1-- | % 28
  f'1--\> | % 29
  f'1-- | % 30
  gis'1--^\markup { \italic "rit." } \breathe | % 31
  a'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 83" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 83" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key c \major \tempo "Moderato" 4 = 60 \mark \default R1*3/4 | % 1
  R1*3/4 | % 2
  R1*3/4 | % 3
  R1*3/4 | % 4
  R1*3/4 | % 5
  R1*3/4 | % 6
  R1*3/4 | % 7
  R1*3/4 | % 8
  \break
  \mark \default e'2.--\mp | % 9
  f'2.-- | % 10
  e'2.-- \breathe | % 11
  d'2.-- | % 12
  e'2.--\< | % 13
  f'2.-- \breathe | % 14
  f'2.-- | % 15
  d'2.--\! | % 16
  \break
  \mark \default e'2.--\mf \breathe | % 17
  f'2.-- | % 18
  e'2.-- | % 19
  d'2.-- \breathe | % 20
  e'2.--\< | % 21
  f'2.-- | % 22
  f'2.-- \breathe | % 23
  d'2.--\! | % 24
  \break
  \mark \default e'2.--\f | % 25
  a'2.-- \breathe | % 26
  a'2.-- | % 27
  g'2.-- | % 28
  g'2.--\> \breathe | % 29
  f'2.-- | % 30
  g'2.--^\markup { \italic "rit." } | % 31
  g'2.--\!\mp | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 84" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key a \major \tempo "Maestoso" 2 = 52 \mark \default e'2.\f e'4 | % 1
  e'4 e'4 e'2 | % 2
  e'2. e'4 | % 3
  e'4 e'4 e'2 \breathe | % 4
  e'2. e'4 | % 5
  e'4 e'4 e'2 | % 6
  e'2. e'4 | % 7
  cis'1 \breathe | % 8
  \break
  \key e \major \mark \default gis'4--\mp gis'2-- gis'4-- | % 9
  gis'4-- gis'2-- gis'4-- | % 10
  a'4-- a'2-- a'4-- | % 11
  b'4-- b'2-- \breathe b'4-- | % 12
  b'4--\< b'2-- b'4-- | % 13
  cis''4-- cis''2-- cis''4-- | % 14
  a'4-- a'2-- a'4-- | % 15
  gis'4--\! gis'2-- \breathe gis'4-- | % 16
  \break
  \key a \major \tempo "Più mosso" 2 = 56 \mark \default e'1--\f | % 17
  e'1-- | % 18
  e'1-- | % 19
  e'1-- \breathe | % 20
  e'1--\< | % 21
  e'1-- | % 22
  cis'1-- | % 23
  b1--\! | % 24
  \break
  \mark \default r4 d''4-.\ff r4 d''4-. | % 25
  r4 b'4-. r4 b'4-. | % 26
  r4 a'4-. r4 a'4-. | % 27
  r4 gis'4-. r4 gis'4-. | % 28
  r4 fis'4-.\> r4 fis'4-. | % 29
  r4 fis'4-. r4 fis'4-. | % 30
  r4 gis'4-.^\markup { \italic "rit." } r4 gis'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 85" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 85" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key b \minor \tempo "Allegro" 4 = 92 \mark \default r4 b2--\mp b4-- | % 1
  r4 cis'2-- cis'4-- | % 2
  r4 b2-- b4-- | % 3
  r4 cis'2-- cis'4-- | % 4
  r4 d'2-- d'4-- | % 5
  r4 cis'2-- cis'4-- | % 6
  r4 d'2-- d'4-- | % 7
  r4 fis'2-- fis'4-- | % 8
  \break
  \mark \default r4 b4-. r4 b4-. | % 9
  r4 cis'4-. r4 cis'4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 cis'4-. r4 cis'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 cis'4-. r4 cis'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 fis'4-.\! r4 fis'4-. | % 16
  \break
  \mark \default fis'1--\mf | % 17
  a'1-- | % 18
  b'1-- \breathe | % 19
  ais'1-- | % 20
  b'1--\< | % 21
  cis''1-- \breathe | % 22
  b'1-- | % 23
  ais'1--\! | % 24
  \break
  \mark \default fis'4--\f fis'2-- fis'4-- \breathe | % 25
  a'4-- a'2-- a'4-- | % 26
  b'4-- b'2-- b'4-- | % 27
  ais'4-- ais'2-- ais'4-- \breathe | % 28
  b'4--\> b'2-- b'4-- | % 29
  g'4-- g'2-- g'4-- | % 30
  fis'4--^\markup { \italic "rit." } fis'2-- fis'4-- \breathe | % 31
  fis'4--\!\mp fis'2-- fis'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 86" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key f \major \tempo "Rhumba" 4 = 114 \mark \default r8 c'8-.\mf r8 c'8-. r8 c'8-. r8 c'8-. | % 1
  r8 c'8-. r8 c'8-. r4 c'4-. | % 2
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 3
  r8 c'8-. r8 c'8-. r4 c'4-. | % 4
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 5
  r8 c'8-. r8 c'8-. r4 c'4-. | % 6
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 7
  r8 c'8-. r8 c'8-. r4 c'4-. | % 8
  \break
  \mark \default r8 c'8-.\mp r8 c'8-. r8 c'8-. r8 c'8-. | % 9
  r8 c'8-. r8 c'8-. r4 c'4-. | % 10
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 11
  r8 d'8-. r8 d'8-. r4 d'4-. | % 12
  r8 e'8-.\< r8 e'8-. r8 e'8-. r8 e'8-. | % 13
  r8 d'8-. r8 d'8-. r4 d'4-. | % 14
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 15
  r8 e'8-.\! r8 e'8-. r4 e'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 123 \mark \default r8 a'8-.\mf r8 a'8-. r8 a'8-. r8 a'8-. | % 17
  r8 a'8-. r8 a'8-. r4 a'4-. | % 18
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 19
  r8 g'8-. r8 g'8-. r4 g'4-. | % 20
  r8 a'8-.\< r8 a'8-. r8 a'8-. r8 a'8-. | % 21
  r8 a'8-. r8 a'8-. r4 a'4-. | % 22
  r8 bes'8-. r8 bes'8-. r8 bes'8-. r8 bes'8-. | % 23
  r8 c''8-.\! r8 c''8-. r4 c''4-. | % 24
  \break
  \mark \default r8 bes8-.\f r8 bes8-. r8 bes8-. r8 bes8-. | % 25
  r8 bes8-. r8 bes8-. r4 bes4-. | % 26
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 27
  r8 c'8-. r8 c'8-. r4 c'4-. | % 28
  r8 d'8-.\> r8 d'8-. r8 d'8-. r8 d'8-. | % 29
  r8 d'8-. r8 d'8-. r4 d'4-. | % 30
  r8 c'8-.^\markup { \italic "rit." } r8 c'8-. r8 c'8-. r8 c'8-. | % 31
  r8 c'8-.\!\mp r8 c'8-. r4 c'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 87" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 87" opus = "Keep the eighth notes straight and drive with the drums' backbeat on 2 and 4; make the loud sections bigger than the soft ones.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key g \major \tempo "Driving rock" 4 = 112 \mark \default r4 b4->\mf r4 b4-> | % 1
  r4 c'4-> r4 c'4-> | % 2
  r4 c'4-> r4 c'4-> | % 3
  r4 d'4-> r4 d'8-> d'8-> | % 4
  r4 b4-> r4 b4-> | % 5
  r4 a4-> r4 a4-> | % 6
  r4 a4-> r4 a4-> | % 7
  r4 b4-> r4 b8-> b8-> | % 8
  \break
  \key d \major \mark \default r4 cis'4->\mp r4 cis'4-> | % 9
  r4 b4-> r4 b4-> | % 10
  r4 b4-> r4 b4-> | % 11
  r4 d'4-> r4 d'8-> d'8-> | % 12
  r4 d'4->\< r4 d'4-> | % 13
  r4 d'4-> r4 d'4-> | % 14
  r4 d'4-> r4 d'4-> | % 15
  r4 d'4->\! r4 d'8-> d'8-> | % 16
  \break
  \key g \major \mark \default r4 b'4->\f r4 b'4-> | % 17
  r4 g'4-> r4 g'4-> | % 18
  r4 b'4-> r4 b'4-> | % 19
  r4 b'4-> r4 b'8-> b'8-> | % 20
  r4 c''4->\< r4 c''4-> | % 21
  r4 a'4-> r4 a'4-> | % 22
  r4 a'4-> r4 a'4-> | % 23
  r4 fis'4->\! r4 fis'8-> fis'8-> | % 24
  \break
  \mark \default r4 fis'4->\ff r4 fis'4-> | % 25
  r4 g'4-> r4 g'4-> | % 26
  r4 g'4-> r4 g'4-> | % 27
  r4 a'4-> r4 a'8-> a'8-> | % 28
  r4 g'4->\> r4 g'4-> | % 29
  r4 a'4-> r4 a'4-> | % 30
  r4 a'4->^\markup { \italic "rit." } r4 a'4-> | % 31
  r4 b'4->\!\mp r4 b'8-> b'8-> | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 88" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key d \minor \tempo "Andante" 4 = 66 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 a4-.\mp r4 a4-. | % 9
  r4 bes4-. r4 bes4-. | % 10
  r4 c'4-. r4 c'4-. | % 11
  r4 c'4-. r4 c'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 e'4-. r4 e'4-. | % 15
  r4 e'4-.\! r4 e'4-. | % 16
  \break
  \tempo "Più mosso" 4 = 71 \mark \default a1--\mf | % 17
  bes1-- \breathe | % 18
  c'1-- | % 19
  c'1-- | % 20
  d'1--\< \breathe | % 21
  d'1-- | % 22
  e'1-- | % 23
  e'1--\! \breathe | % 24
  \break
  \mark \default f'4--\f f'2-- f'4-- | % 25
  g'4-- g'2-- g'4-- | % 26
  e'4-- e'2-- \breathe e'4-- | % 27
  f'4-- f'2-- f'4-- | % 28
  d'4--\> d'2-- d'4-- \breathe | % 29
  d'4-- d'2-- d'4-- | % 30
  cis'4--^\markup { \italic "rit." } cis'2-- cis'4-- | % 31
  f'4--\!\mp f'2-- \breathe f'4-- | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 89" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 89" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key fis \minor \tempo "Allegretto" 4 = 86 \mark \default r4 fis'2--\mp fis'4-- | % 1
  r4 fis'2-- fis'4-- | % 2
  r4 fis'2-- fis'4-- | % 3
  r4 eis'2-- eis'4-- | % 4
  r4 fis'2-- fis'4-- | % 5
  r4 fis'2-- fis'4-- | % 6
  r4 fis'2-- fis'4-- | % 7
  r4 eis'2-- eis'4-- | % 8
  \break
  \mark \default r4 fis'4-. r4 fis'4-. | % 9
  r4 fis'4-. r4 fis'4-. | % 10
  r4 fis'4-. r4 fis'4-. | % 11
  r4 eis'4-. r4 eis'4-. | % 12
  r4 fis'4-.\< r4 fis'4-. | % 13
  r4 fis'4-. r4 fis'4-. | % 14
  r4 fis'4-. r4 fis'4-. | % 15
  r4 eis'4-.\! r4 eis'4-. | % 16
  \break
  \mark \default a1--\mf | % 17
  a1-- | % 18
  b1-- \breathe | % 19
  cis'1-- | % 20
  cis'1--\< | % 21
  d'1-- \breathe | % 22
  d'1-- | % 23
  cis'1--\! | % 24
  \break
  \mark \default fis'4--\f fis'2-- \breathe fis'4-- | % 25
  fis'4-- fis'2-- fis'4-- | % 26
  fis'4-- fis'2-- fis'4-- | % 27
  eis'4-- eis'2-- \breathe eis'4-- | % 28
  fis'4--\> fis'2-- fis'4-- | % 29
  fis'4-- fis'2-- fis'4-- | % 30
  eis'4--^\markup { \italic "rit." } eis'2-- \breathe eis'4-- | % 31
  fis'4--\!\mp fis'2-- fis'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 90" opus = "Short notes, bright sound: do not let the tempo drag.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key bes \major \tempo "Allegretto" 4 = 106 \mark \default d'4--\mf d'2-- d'4-- | % 1
  ees'4-- ees'2-- ees'4-- | % 2
  ees'4-- ees'2-- ees'4-- | % 3
  f'4-- f'2-- \breathe f'4-- | % 4
  d'4-- d'2-- d'4-- | % 5
  c'4-- c'2-- c'4-- | % 6
  c'4-- c'2-- c'4-- | % 7
  d'4-- d'2-- \breathe d'4-- | % 8
  \break
  \key f \major \mark \default r4 g'4-.\mp r4 g'4-. | % 9
  r4 bes'4-. r4 bes'4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 a'4-. r4 a'4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 bes'4-. r4 bes'4-. | % 14
  r4 bes'4-. r4 bes'4-. | % 15
  r4 a'4-.\! r4 a'4-. | % 16
  \break
  \key bes \major \tempo "Più mosso" 4 = 114 \mark \default f'4--\mf f'2-- f'4-- | % 17
  g'4-- g'2-- g'4-- | % 18
  f'4-- f'2-- f'4-- | % 19
  bes'4-- bes'2-- \breathe bes'4-- | % 20
  ees''4--\< ees''2-- ees''4-- | % 21
  c''4-- c''2-- c''4-- | % 22
  c''4-- c''2-- c''4-- | % 23
  a'4--\! a'2-- \breathe a'4-- | % 24
  \break
  \mark \default f'1--\f | % 25
  f'1-- | % 26
  g'1-- | % 27
  g'1-- \breathe | % 28
  g'1--\> | % 29
  g'1-- | % 30
  a'1--^\markup { \italic "rit." } | % 31
  bes'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 91" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 91" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key b \minor \tempo "Alla marcia" 4 = 106 \mark \default r8 b'8-.\mf r8 b'8-. | % 1
  r8 b'8-. r8 b'8-. | % 2
  r8 b'8-. r8 b'8-. | % 3
  r8 b'8-. r8 b'8-. | % 4
  r8 ais'8-. r8 ais'8-. | % 5
  r8 fis'8-. r8 fis'8-. | % 6
  r8 fis'8-. r8 fis'8-. | % 7
  r8 fis'8-. r8 fis'8-. | % 8
  \break
  \key d \major \mark \default r8 cis'8-.\f r8 cis'8-. | % 9
  r8 d'8-. r8 d'8-. | % 10
  r8 b8-. r8 b8-. | % 11
  r8 b8-. r8 b8-. | % 12
  r8 d'8-.\< r8 d'8-. | % 13
  r8 d'8-. r8 d'8-. | % 14
  r8 d'8-. r8 d'8-. | % 15
  r8 d'8-.\! r8 d'8-. | % 16
  \break
  \key b \minor \mark \default r8 d'8-. r8 d'8-. | % 17
  r8 d'8-. r8 d'8-. | % 18
  r8 cis'8-. r8 cis'8-. | % 19
  r8 d'8-. r8 d'8-. | % 20
  r8 b8-.\< r8 b8-. | % 21
  r8 b8-. r8 b8-. | % 22
  r8 b8-. r8 b8-. | % 23
  r8 ais8-.\! r8 ais8-. | % 24
  \break
  \mark \default r8 b8-.\ff r8 b8-. | % 25
  r8 b8-. r8 b8-. | % 26
  r8 cis'8-. r8 cis'8-. | % 27
  r8 d'8-. r8 d'8-. | % 28
  r8 b8-.\> r8 b8-. | % 29
  r8 b8-. r8 b8-. | % 30
  r8 cis'8-.^\markup { \italic "rit." } r8 cis'8-. | % 31
  r8 d'8-.\!\mp r8 d'8-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 92" opus = "Short notes, bright sound: do not let the tempo drag.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key e \minor \tempo "Vivace" 4 = 110 \mark \default g'4--\mf g'2-- g'4-- | % 1
  fis'4-- fis'2-- fis'4-- | % 2
  c''4-- c''2-- c''4-- | % 3
  c''4-- c''2-- \breathe c''4-- | % 4
  b'4-- b'2-- b'4-- | % 5
  b'4-- b'2-- b'4-- | % 6
  b'4-- b'2-- b'4-- | % 7
  b'4-- b'2-- \breathe b'4-- | % 8
  \break
  \time 3/4 \tempo "Tempo" 4 = 110 \mark \default r4 b4-.\mp b4-. | % 9
  r4 b4-. b4-. | % 10
  r4 c'4-. c'4-. | % 11
  r4 d'4-. d'4-. | % 12
  r4 d'4-.\< d'4-. | % 13
  r4 e'4-. e'4-. | % 14
  r4 e'4-. e'4-. | % 15
  r4 dis'4-.\! dis'4-. | % 16
  \break
  \time 4/4 \tempo "Più mosso" 4 = 118 \mark \default g'4--\mf g'2-- g'4-- | % 17
  g'4-- g'2-- g'4-- | % 18
  fis'4-- fis'2-- fis'4-- | % 19
  fis'4-- fis'2-- \breathe fis'4-- | % 20
  g'4--\< g'2-- g'4-- | % 21
  g'4-- g'2-- g'4-- | % 22
  a'4-- a'2-- a'4-- | % 23
  fis'4--\! fis'2-- \breathe fis'4-- | % 24
  \break
  \mark \default e'1--\f | % 25
  e'1-- | % 26
  e'1-- | % 27
  fis'1-- \breathe | % 28
  e'1--\> | % 29
  e'1-- | % 30
  dis'1--^\markup { \italic "rit." } | % 31
  e'1--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 93" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 93" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Adagio" 4 = 62 \mark \default R1*4/4 | % 1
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
  r4 c'4-. r4 c'4-. | % 11
  r4 b4-. r4 b4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 c'4-. r4 c'4-. | % 14
  r4 d'4-. r4 d'4-. | % 15
  r4 d'4-.\! r4 d'4-. | % 16
  \break
  \mark \default c'1--\mf | % 17
  c'1-- \breathe | % 18
  c'1-- | % 19
  b1-- \breathe | % 20
  c'1--\< | % 21
  c'1-- \breathe | % 22
  d'1-- | % 23
  d'1--\! \breathe | % 24
  \break
  \mark \default e'4--\f e'2-- e'4-- | % 25
  f'4-- f'2-- f'4-- \breathe | % 26
  e'4-- e'2-- e'4-- | % 27
  g'4-- g'2-- g'4-- \breathe | % 28
  g'4--\> g'2-- g'4-- | % 29
  f'4-- f'2-- f'4-- \breathe | % 30
  d'4--^\markup { \italic "rit." } d'2-- d'4-- | % 31
  e'4--\!\mp e'2-- e'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 94" opus = "Open with a big, proud brass sound, answer softly, and bring everyone together for the grand finish: accent the first note of each bar.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key a \major \tempo "Allegro maestoso" 2 = 50 \mark \default cis'2.\f cis'4 | % 1
  cis'2 cis'2 | % 2
  cis'2. cis'4 | % 3
  d'2 \breathe d'2 | % 4
  cis'2. cis'4 | % 5
  b2 b2 | % 6
  b2. \breathe b4 | % 7
  cis'1 | % 8
  \break
  \key e \major \mark \default b4--\mp b2-- b4-- | % 9
  b4-- b2-- b4-- \breathe | % 10
  cis'4-- cis'2-- cis'4-- | % 11
  cis'4-- cis'2-- cis'4-- | % 12
  dis'4--\< dis'2-- dis'4-- | % 13
  e'4-- e'2-- \breathe e'4-- | % 14
  e'4-- e'2-- e'4-- | % 15
  e'4--\! e'2-- e'4-- | % 16
  \break
  \key a \major \tempo "Più mosso" 2 = 54 \mark \default e'1--\f \breathe | % 17
  e'1-- | % 18
  e'1-- | % 19
  e'1-- | % 20
  cis'1--\< \breathe | % 21
  cis'1-- | % 22
  d'1-- | % 23
  e'1--\! | % 24
  \break
  \mark \default r4 fis'4-.\ff r4 fis'4-. | % 25
  r4 fis'4-. r4 fis'4-. | % 26
  r4 a'4-. r4 a'4-. | % 27
  r4 e'4-. r4 e'4-. | % 28
  r4 fis'4-.\> r4 fis'4-. | % 29
  r4 fis'4-. r4 fis'4-. | % 30
  r4 gis'4-.^\markup { \italic "rit." } r4 gis'4-. | % 31
  r4 a'4-.\!\mp r4 a'4-. | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 95" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 95" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Allegretto" 4 = 84 \mark \default r4 b2--\mp b4-- | % 1
  r4 b2-- b4-- | % 2
  r4 b2-- b4-- | % 3
  r4 cis'2-- cis'4-- | % 4
  r4 d'2-- d'4-- | % 5
  r4 d'2-- d'4-- | % 6
  r4 e'2-- e'4-- | % 7
  r4 cis'2-- cis'4-- | % 8
  \break
  \mark \default r4 b4-. r4 b4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 cis'4-. r4 cis'4-. | % 12
  r4 d'4-.\< r4 d'4-. | % 13
  r4 d'4-. r4 d'4-. | % 14
  r4 e'4-. r4 e'4-. | % 15
  r4 cis'4-.\! r4 cis'4-. | % 16
  \break
  \mark \default b'1--\mf | % 17
  b'1-- | % 18
  b'1-- \breathe | % 19
  ais'1-- | % 20
  b'1--\< | % 21
  b'1-- \breathe | % 22
  b'1-- | % 23
  ais'1--\! | % 24
  \break
  \mark \default fis'4--\f fis'2-- \breathe fis'4-- | % 25
  g'4-- g'2-- g'4-- | % 26
  g'4-- g'2-- g'4-- | % 27
  fis'4-- fis'2-- \breathe fis'4-- | % 28
  fis'4--\> fis'2-- fis'4-- | % 29
  g'4-- g'2-- g'4-- | % 30
  fis'4--^\markup { \italic "rit." } fis'2-- \breathe fis'4-- | % 31
  fis'4--\!\mp fis'2-- fis'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 96" opus = "Sing every long note with a warm, connected sound, and let the tune pass between sections like a conversation.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/2 \key e \minor \tempo "Andante" 4 = 70 \mark \default r4 b2--\p b4-- | % 1
  r4 c'2-- c'4-- | % 2
  r4 b2-- b4-- | % 3
  r4 b2-- b4-- | % 4
  r4 c'2-- c'4-- | % 5
  r4 b2-- b4-- | % 6
  r4 b2-- b4-- | % 7
  r4 b2-- b4-- | % 8
  \break
  \mark \default r4 c'4-.\mp r4 c'4-. | % 9
  r4 c'4-. r4 c'4-. | % 10
  r4 d'4-. r4 d'4-. | % 11
  r4 d'4-. r4 d'4-. | % 12
  r4 c'4-.\< r4 c'4-. | % 13
  r4 b4-. r4 b4-. | % 14
  r4 b4-. r4 b4-. | % 15
  r4 b4-.\! r4 b4-. | % 16
  \break
  \tempo "Più mosso" 4 = 75 \mark \default g'1--\f | % 17
  g'1-- | % 18
  g'1-- \breathe | % 19
  g'1-- | % 20
  c''1--\< | % 21
  c''1-- \breathe | % 22
  a'1-- | % 23
  fis'1--\! | % 24
  \break
  \mark \default fis'2.\mf \breathe fis'4 | % 25
  fis'4 fis'4 fis'2 | % 26
  g'2. g'4 | % 27
  e'4 e'4 e'2 \breathe | % 28
  e'2.\> e'4 | % 29
  e'2. e'4 | % 30
  dis'2.^\markup { \italic "rit." } \breathe dis'4 | % 31
  e'1\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 97" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 97" opus = "Lock your notes to the rhythm section and keep the anticipations on the 'and' of 2 and 4 light and short.  Watch for the key change in the second phrase." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key c \major \tempo "Bossa nova" 4 = 108 \mark \default r8 c'8-.\mf r8 c'8-. r8 c'8-. r8 c'8-. | % 1
  r8 c'8-. r8 c'8-. r4 c'4-. | % 2
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 3
  r8 b8-. r8 b8-. r4 b4-. | % 4
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 5
  r8 c'8-. r8 c'8-. r4 c'4-. | % 6
  r8 d'8-. r8 d'8-. r8 d'8-. r8 d'8-. | % 7
  r8 e'8-. r8 e'8-. r4 e'4-. | % 8
  \break
  \key g \major \mark \default r8 b8-.\mp r8 b8-. r8 b8-. r8 b8-. | % 9
  r8 b8-. r8 b8-. r4 b4-. | % 10
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 11
  r8 d'8-. r8 d'8-. r4 d'4-. | % 12
  r8 d'8-.\< r8 d'8-. r8 d'8-. r8 d'8-. | % 13
  r8 c'8-. r8 c'8-. r4 c'4-. | % 14
  r8 c'8-. r8 c'8-. r8 c'8-. r8 c'8-. | % 15
  r8 b8-.\! r8 b8-. r4 b4-. | % 16
  \break
  \key c \major \mark \default r8 g'8-.\mf r8 g'8-. r8 g'8-. r8 g'8-. | % 17
  r8 g'8-. r8 g'8-. r4 g'4-. | % 18
  r8 g'8-. r8 g'8-. r8 g'8-. r8 g'8-. | % 19
  r8 g'8-. r8 g'8-. r4 g'4-. | % 20
  r8 g'8-.\< r8 g'8-. r8 g'8-. r8 g'8-. | % 21
  r8 g'8-. r8 g'8-. r4 g'4-. | % 22
  r8 a'8-. r8 a'8-. r8 a'8-. r8 a'8-. | % 23
  r8 b'8-.\! r8 b'8-. r4 b'4-. | % 24
  \break
  \mark \default r8 e'8-.\f r8 e'8-. r8 e'8-. r8 e'8-. | % 25
  r8 f'8-. r8 f'8-. r4 f'4-. | % 26
  r8 f'8-. r8 f'8-. r8 f'8-. r8 f'8-. | % 27
  r8 d'8-. r8 d'8-. r4 d'4-. | % 28
  r8 c'8-.\> r8 c'8-. r8 c'8-. r8 c'8-. | % 29
  r8 d'8-. r8 d'8-. r4 d'4-. | % 30
  r8 d'8-.^\markup { \italic "rit." } r8 d'8-. r8 d'8-. r8 d'8-. | % 31
  r8 e'8-.\!\mp r8 e'8-. r4 e'4-. | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 98" opus = "A short bass theme repeats four times and every time another layer joins; keep your own line steady and in balance." } \new Staff { \clef treble \compressMMRests { \time 3/4 \key a \major \tempo "Moderato" 4 = 60 \mark \default R1*3/4 | % 1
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
  cis'2.-- \breathe | % 11
  cis'2.-- | % 12
  d'2.--\< | % 13
  cis'2.-- \breathe | % 14
  d'2.-- | % 15
  b2.--\! | % 16
  \break
  \tempo "Più mosso" 4 = 64 \mark \default e'2.--\mf \breathe | % 17
  e'2.-- | % 18
  cis'2.-- | % 19
  cis'2.-- \breathe | % 20
  d'2.--\< | % 21
  cis'2.-- | % 22
  d'2.-- \breathe | % 23
  b2.--\! | % 24
  \break
  \mark \default cis''2.--\f | % 25
  b'2.-- \breathe | % 26
  a'2.-- | % 27
  gis'2.-- | % 28
  a'2.--\> \breathe | % 29
  a'2.-- | % 30
  gis'2.--^\markup { \italic "rit." } | % 31
  a'2.--\!\mp | % 32
 \bar "|." } }
 } }

\bookpart {  \header { title = "No. 99" instrument = \markup { Horn in F 2 — The Daily Read: Foundation } footer = "Hudson Beat · The Daily Read · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 99" opus = "The same tune enters again four bars later, so you are always on a different bar from your neighbours: count your entrance.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 4/4 \key b \minor \tempo "Moderato" 4 = 88 \mark \default r4 d'2--\mp d'4-- | % 1
  r4 b2-- b4-- | % 2
  r4 b2-- b4-- | % 3
  r4 ais2-- ais4-- | % 4
  r4 b2-- b4-- | % 5
  r4 b2-- b4-- | % 6
  r4 b2-- b4-- | % 7
  r4 ais2-- ais4-- | % 8
  \break
  \mark \default r4 d'4-. r4 d'4-. | % 9
  r4 b4-. r4 b4-. | % 10
  r4 b4-. r4 b4-. | % 11
  r4 ais4-. r4 ais4-. | % 12
  r4 b4-.\< r4 b4-. | % 13
  r4 b4-. r4 b4-. | % 14
  r4 b4-. r4 b4-. | % 15
  r4 ais4-.\! r4 ais4-. | % 16
  \break
  \mark \default fis'1--\mf | % 17
  g'1-- | % 18
  g'1-- \breathe | % 19
  fis'1-- | % 20
  d'1--\< | % 21
  d'1-- \breathe | % 22
  e'1-- | % 23
  cis'1--\! | % 24
  \break
  \mark \default b'4--\f b'2-- b'4-- \breathe | % 25
  b'4-- b'2-- b'4-- | % 26
  b'4-- b'2-- b'4-- | % 27
  ais'4-- ais'2-- ais'4-- \breathe | % 28
  b'4--\> b'2-- b'4-- | % 29
  g'4-- g'2-- g'4-- | % 30
  fis'4--^\markup { \italic "rit." } fis'2-- fis'4-- \breathe | % 31
  fis'4--\!\mp fis'2-- fis'4-- | % 32
 \bar "|." } }
 }
\score { \header { piece = "No. 100" opus = "Play the short notes short and the accented notes strong, and keep the tempo steady: the drums set the pace.  It is in a minor key, so listen for the darker colour and watch for accidentals." } \new Staff { \clef treble \compressMMRests { \time 2/4 \key e \minor \tempo "Alla marcia" 4 = 116 \mark \default r8 g'8-.\mf r8 g'8-. | % 1
  r8 g'8-. r8 g'8-. | % 2
  r8 a'8-. r8 a'8-. | % 3
  r8 a'8-. r8 a'8-. | % 4
  r8 b'8-. r8 b'8-. | % 5
  r8 b'8-. r8 b'8-. | % 6
  r8 b'8-. r8 b'8-. | % 7
  r8 b'8-. r8 b'8-. | % 8
  \break
  \key g \major \mark \default r8 a8-.\f r8 a8-. | % 9
  r8 b8-. r8 b8-. | % 10
  r8 c'8-. r8 c'8-. | % 11
  r8 c'8-. r8 c'8-. | % 12
  r8 b8-.\< r8 b8-. | % 13
  r8 c'8-. r8 c'8-. | % 14
  r8 c'8-. r8 c'8-. | % 15
  r8 b8-.\! r8 b8-. | % 16
  \break
  \key e \minor \tempo "Più mosso" 4 = 125 \mark \default r8 g'8-. r8 g'8-. | % 17
  r8 g'8-. r8 g'8-. | % 18
  r8 g'8-. r8 g'8-. | % 19
  r8 g'8-. r8 g'8-. | % 20
  r8 fis'8-.\< r8 fis'8-. | % 21
  r8 fis'8-. r8 fis'8-. | % 22
  r8 e'8-. r8 e'8-. | % 23
  r8 dis'8-.\! r8 dis'8-. | % 24
  \break
  \mark \default r8 d'8-.\ff r8 d'8-. | % 25
  r8 d'8-. r8 d'8-. | % 26
  r8 d'8-. r8 d'8-. | % 27
  r8 e'8-. r8 e'8-. | % 28
  r8 e'8-.\> r8 e'8-. | % 29
  r8 d'8-. r8 d'8-. | % 30
  r8 dis'8-.^\markup { \italic "rit." } r8 dis'8-. | % 31
  r8 e'8-.\!\mp r8 e'8-. | % 32
 \bar "|." } }
 } }

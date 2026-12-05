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

\bookpart { \header { title = "No. 1" instrument = \markup { Horn in F 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 1" opus = "Sing every long note with a warm, connected sound, and let the tune pass from the woodwinds to the brass like a conversation." } \new Staff { \clef treble \compressMMRests \time 4/4 \key f \major \tempo "Andante" 4 = 66 \mark \default a'2--\p a'2-- | % 1
  bes'2-- bes'2-- \breathe | % 2
  g'2-- g'2-- | % 3
  a'2-- a'2-- \breathe | % 4
  a'2-- a'2-- | % 5
  g'2-- g'2-- \breathe | % 6
  g'2-- g'2-- | % 7
  a'2-- a'2-- | % 8
  \break
  \mark \default r4 c''4-.\mp r4 c''4-. | % 9
  r4 bes'4-. r4 bes'4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 a'4-. r4 a'4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 bes'4-. r4 bes'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \mark \default a'1--\f | % 17
  bes'1-- \breathe | % 18
  c''1-- | % 19
  a'1-- \breathe | % 20
  bes'1--\< | % 21
  g'1-- \breathe | % 22
  g'1-- | % 23
  g'1--\! \breathe | % 24
  \break
  \mark \default c'2\mf c'2 | % 25
  d'1 \breathe | % 26
  d'2 d'2 | % 27
  e'1 \breathe | % 28
  d'4\> d'4 d'2 | % 29
  d'4 d'4 d'2 \breathe | % 30
  c'2^\markup { \italic "rit." } c'2 | % 31
  c'1\!\mp | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 2" opus = "A short bass theme repeats four times and every time another layer joins. Keep your own line steady and in balance, and hear the bass underneath everything." } \new Staff { \clef treble \compressMMRests \time 4/4 \key bes \major \tempo "Adagio" 4 = 58 \mark \default R1*4/4 | % 1
  R1*4/4 | % 2
  R1*4/4 | % 3
  R1*4/4 | % 4
  R1*4/4 | % 5
  R1*4/4 | % 6
  R1*4/4 | % 7
  R1*4/4 | % 8
  \break
  \mark \default r4 d''4-.\mp r4 d''4-. | % 9
  r4 c''4-. r4 c''4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 d''4-. r4 d''4-. | % 12
  r4 bes'4-.\< r4 bes'4-. | % 13
  r4 d''4-. r4 d''4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 c''4-.\! r4 c''4-. | % 16
  \break
  \mark \default d''1--\mf | % 17
  c''1-- \breathe | % 18
  bes'1-- | % 19
  d''1-- \breathe | % 20
  bes'1--\< | % 21
  d''1-- \breathe | % 22
  g'1-- | % 23
  c''1--\! \breathe | % 24
  \break
  \mark \default f'4--\f f'2-- f'4-- | % 25
  f'4-- f'2-- \breathe f'4-- | % 26
  d'4-- d'2-- d'4-- | % 27
  d'4-- d'2-- \breathe d'4-- | % 28
  g'4--\> g'2-- g'4-- | % 29
  f'4-- f'2-- \breathe f'4-- | % 30
  f'4--^\markup { \italic "rit." } f'2-- f'4-- | % 31
  f'4--\!\mp f'2-- \breathe f'4-- | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 3" instrument = \markup { Horn in F 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 3" opus = "The same tune enters again four bars later, so you are always playing a different bar from your neighbours. Count your entrance and listen across the band." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Moderato" 4 = 84 \mark \default g'2--\mp g'2-- | % 1
  a'2-- a'2-- | % 2
  a'2-- \breathe a'2-- | % 3
  g'2-- g'2-- | % 4
  g'2-- g'2-- \breathe | % 5
  a'2-- a'2-- | % 6
  a'2-- a'2-- | % 7
  g'2-- \breathe g'2-- | % 8
  \break
  \mark \default r4 g'4-. r4 g'4-. | % 9
  r4 a'4-. r4 a'4-. | % 10
  r4 a'4-. r4 a'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 g'4-.\< r4 g'4-. | % 13
  r4 a'4-. r4 a'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \mark \default e'1--\mf | % 17
  e'1-- \breathe | % 18
  f'1-- | % 19
  d'1-- | % 20
  e'1--\< \breathe | % 21
  e'1-- | % 22
  f'1-- | % 23
  d'1--\! \breathe | % 24
  \break
  \mark \default e'4--\f e'2-- e'4-- | % 25
  e'4-- e'2-- e'4-- | % 26
  f'4-- f'2-- \breathe f'4-- | % 27
  g'4-- g'2-- g'4-- | % 28
  g'4--\> g'2-- g'4-- \breathe | % 29
  f'4-- f'2-- f'4-- | % 30
  d'4--^\markup { \italic "rit." } d'2-- d'4-- | % 31
  e'4--\!\mp e'2-- \breathe e'4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 4" opus = "Play the quarter notes short and crisp, with a strong beat 1 in every bar, and keep the tempo steady: the drums set the pace." } \new Staff { \clef treble \compressMMRests \time 2/2 \key f \major \tempo "March" 2 = 54 \mark \default r4 a'4-.\mf r4 a'4-. | % 1
  r4 a'4-. r4 a'4-. | % 2
  r4 g'4-. r4 g'4-. | % 3
  r4 g'4-. r4 g'4-. | % 4
  r4 a'4-. r4 a'4-. | % 5
  r4 a'4-. r4 a'4-. | % 6
  r4 g'4-. r4 g'4-. | % 7
  r4 a'4-. r4 a'4-. | % 8
  \break
  \mark \default r4 a'4-.\f r4 a'4-. | % 9
  r4 a'4-. r4 a'4-. | % 10
  r4 c''4-. r4 c''4-. | % 11
  r4 c''4-. r4 c''4-. | % 12
  r4 c''4-.\< r4 c''4-. | % 13
  r4 bes'4-. r4 bes'4-. | % 14
  r4 g'4-. r4 g'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 17
  r4 a'4-. r4 a'4-. | % 18
  r4 a'4-. r4 a'4-. | % 19
  r4 a'4-. r4 a'4-. | % 20
  r4 a'4-.\< r4 a'4-. | % 21
  r4 bes'4-. r4 bes'4-. | % 22
  r4 bes'4-. r4 bes'4-. | % 23
  r4 g'4-.\! r4 g'4-. | % 24
  \break
  \mark \default r4 c''4-.\ff r4 c''4-. | % 25
  r4 c''4-. r4 c''4-. | % 26
  r4 d''4-. r4 d''4-. | % 27
  r4 d''4-. r4 d''4-. | % 28
  r4 d''4-.\> r4 d''4-. | % 29
  r4 d''4-. r4 d''4-. | % 30
  r4 c''4-.^\markup { \italic "rit." } r4 c''4-. | % 31
  r4 c''4-.\!\mp r4 c''4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 5" instrument = \markup { Horn in F 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 5" opus = "Listen for the bass theme coming round again under a different tune each time, and match the length of your notes to the players around you." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Andante" 4 = 76 \mark \default R1*4/4 | % 1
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
  r4 a'4-. r4 a'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 a'4-. r4 a'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \mark \default g'1--\f | % 17
  g'1-- \breathe | % 18
  a'1-- | % 19
  g'1-- \breathe | % 20
  a'1--\< | % 21
  g'1-- \breathe | % 22
  a'1-- | % 23
  g'1--\! \breathe | % 24
  \break
  \mark \default e'4--\mf e'2-- e'4-- | % 25
  d'4-- d'2-- d'4-- \breathe | % 26
  e'4-- e'2-- e'4-- | % 27
  e'4-- e'2-- e'4-- \breathe | % 28
  c'4--\> c'2-- c'4-- | % 29
  c'4-- c'2-- c'4-- \breathe | % 30
  d'4--^\markup { \italic "rit." } d'2-- d'4-- | % 31
  c'4--\!\mp c'2-- c'4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 6" opus = "Keep it light and bouncy: short notes, a steady pulse, and the off-beat notes in the accompaniment placed exactly between the beats." } \new Staff { \clef treble \compressMMRests \time 4/4 \key bes \major \tempo "Allegretto" 4 = 104 \mark \default d''4--\mf d''2-- d''4-- | % 1
  d''4-- d''2-- d''4-- | % 2
  c''4-- c''2-- \breathe c''4-- | % 3
  c''4-- c''2-- c''4-- | % 4
  d''4-- d''2-- d''4-- | % 5
  d''4-- d''2-- \breathe d''4-- | % 6
  c''4-- c''2-- c''4-- | % 7
  d''4-- d''2-- d''4-- | % 8
  \break
  \mark \default r4 g'4-.\mp r4 g'4-. | % 9
  r4 a'4-. r4 a'4-. | % 10
  r4 c''4-. r4 c''4-. | % 11
  r4 c''4-. r4 c''4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 bes'4-. r4 bes'4-. | % 14
  r4 bes'4-. r4 bes'4-. | % 15
  r4 a'4-.\! r4 a'4-. | % 16
  \break
  \mark \default f'4--\mf f'2-- f'4-- | % 17
  f'4-- f'2-- f'4-- | % 18
  f'4-- f'2-- \breathe f'4-- | % 19
  f'4-- f'2-- f'4-- | % 20
  d'4--\< d'2-- d'4-- | % 21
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
 \bar "|." }
 } }

\bookpart { \header { title = "No. 7" instrument = \markup { Horn in F 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 7" opus = "Play very softly and smoothly, as if rocking a baby: no accents, just long, even, gentle sounds that blend into one." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Lento" 4 = 54 \mark \default g'2--\pp g'2-- | % 1
  g'2-- \breathe g'2-- | % 2
  g'2-- g'2-- \breathe | % 3
  g'2-- g'2-- | % 4
  g'2-- \breathe g'2-- | % 5
  g'2-- g'2-- \breathe | % 6
  g'2-- g'2-- | % 7
  g'2-- \breathe g'2-- | % 8
  \break
  \mark \default c''2--\p c''2-- \breathe | % 9
  c''2-- c''2-- | % 10
  d''2-- \breathe d''2-- | % 11
  d''2-- d''2-- \breathe | % 12
  c''2--\< c''2-- | % 13
  a'2-- \breathe a'2-- | % 14
  c''2-- c''2-- \breathe | % 15
  d''2--\! d''2-- | % 16
  \break
  \mark \default r4 c''4-.\mp r4 c''4-. | % 17
  r4 c''4-. r4 c''4-. | % 18
  r4 c''4-. r4 c''4-. | % 19
  r4 c''4-. r4 c''4-. | % 20
  r4 c''4-.\< r4 c''4-. | % 21
  r4 c''4-. r4 c''4-. | % 22
  r4 d''4-. r4 d''4-. | % 23
  r4 d''4-.\! r4 d''4-. | % 24
  \break
  \mark \default r4 e'2--\p e'4-- | % 25
  r4 f'2-- f'4-- | % 26
  r4 f'2-- f'4-- | % 27
  r4 e'2-- e'4-- | % 28
  r4 f'2--\> f'4-- | % 29
  r4 d'2-- d'4-- | % 30
  r4 d'2--^\markup { \italic "rit." } d'4-- | % 31
  r4 e'2--\!\mp e'4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 8" opus = "Open with a big, proud brass sound, answer softly in the woodwinds, and bring everyone together for the grand finish: accent the first note of each bar." } \new Staff { \clef treble \compressMMRests \time 2/2 \key bes \major \tempo "Maestoso" 2 = 50 \mark \default bes'4\f bes'4 bes'2 | % 1
  g'1 | % 2
  g'4 g'4 g'2 \breathe | % 3
  a'1 | % 4
  bes'2 bes'2 | % 5
  bes'1 \breathe | % 6
  c''4 c''4 c''2 | % 7
  d''1 | % 8
  \break
  \mark \default bes'4--\mp bes'2-- \breathe bes'4-- | % 9
  bes'4-- bes'2-- bes'4-- | % 10
  a'4-- a'2-- a'4-- | % 11
  a'4-- a'2-- \breathe a'4-- | % 12
  bes'4--\< bes'2-- bes'4-- | % 13
  g'4-- g'2-- g'4-- | % 14
  g'4-- g'2-- \breathe g'4-- | % 15
  a'4--\! a'2-- a'4-- | % 16
  \break
  \mark \default bes'1--\f | % 17
  bes'1-- \breathe | % 18
  a'1-- | % 19
  bes'1-- | % 20
  bes'1--\< \breathe | % 21
  bes'1-- | % 22
  c''1-- | % 23
  a'1--\! | % 24
  \break
  \mark \default r4 f'4-.\ff r4 f'4-. | % 25
  r4 f'4-. r4 f'4-. | % 26
  r4 g'4-. r4 g'4-. | % 27
  r4 g'4-. r4 g'4-. | % 28
  r4 g'4-.\> r4 g'4-. | % 29
  r4 g'4-. r4 g'4-. | % 30
  r4 f'4-.^\markup { \italic "rit." } r4 f'4-. | % 31
  r4 f'4-.\!\mp r4 f'4-. | % 32
 \bar "|." }
 } }

\bookpart { \header { title = "No. 9" instrument = \markup { Horn in F 1 — Band Sight-Reading: Foundation } footer = "Hudson Beat · Band Sight-Reading · licensed for one director's own ensembles · original music" }
\score { \header { piece = "No. 9" opus = "This round moves fast, so keep your notes short and your count exact. Know which bar of the tune you are on, and do not rush your entrance." } \new Staff { \clef treble \compressMMRests \time 2/2 \key f \major \tempo "Allegro" 2 = 58 \mark \default a'2--\mf a'2-- | % 1
  g'2-- g'2-- | % 2
  bes'2-- bes'2-- \breathe | % 3
  g'2-- g'2-- | % 4
  a'2-- a'2-- | % 5
  g'2-- g'2-- \breathe | % 6
  bes'2-- bes'2-- | % 7
  g'2-- g'2-- | % 8
  \break
  \mark \default r4 a'4-. r4 a'4-. | % 9
  r4 g'4-. r4 g'4-. | % 10
  r4 bes'4-. r4 bes'4-. | % 11
  r4 g'4-. r4 g'4-. | % 12
  r4 a'4-.\< r4 a'4-. | % 13
  r4 g'4-. r4 g'4-. | % 14
  r4 bes'4-. r4 bes'4-. | % 15
  r4 g'4-.\! r4 g'4-. | % 16
  \break
  \mark \default f'1--\f | % 17
  e'1-- | % 18
  f'1-- \breathe | % 19
  e'1-- | % 20
  f'1--\< | % 21
  e'1-- \breathe | % 22
  f'1-- | % 23
  e'1--\! | % 24
  \break
  \mark \default f'4--\ff f'2-- f'4-- \breathe | % 25
  e'4-- e'2-- e'4-- | % 26
  f'4-- f'2-- f'4-- | % 27
  e'4-- e'2-- e'4-- \breathe | % 28
  f'4--\> f'2-- f'4-- | % 29
  d'4-- d'2-- d'4-- | % 30
  c'4--^\markup { \italic "rit." } c'2-- c'4-- \breathe | % 31
  c'4--\!\mp c'2-- c'4-- | % 32
 \bar "|." }
 }
\score { \header { piece = "No. 10" opus = "Build from a steady walking bass to the big ending: watch how the tune keeps coming back in a new setting and save your loudest playing for the last phrase." } \new Staff { \clef treble \compressMMRests \time 4/4 \key c \major \tempo "Moderato" 4 = 92 \mark \default c''1--\mf | % 1
  c''1-- | % 2
  g'1-- \breathe | % 3
  g'1-- | % 4
  g'1-- | % 5
  g'1-- \breathe | % 6
  g'1-- | % 7
  g'1-- | % 8
  \break
  \mark \default a'4--\mp a'2-- \breathe a'4-- | % 9
  a'4-- a'2-- a'4-- | % 10
  g'4-- g'2-- g'4-- | % 11
  g'4-- g'2-- \breathe g'4-- | % 12
  a'4--\< a'2-- a'4-- | % 13
  g'4-- g'2-- g'4-- | % 14
  g'4-- g'2-- \breathe g'4-- | % 15
  g'4--\! g'2-- g'4-- | % 16
  \break
  \mark \default r4 c''4-.\f r4 c''4-. | % 17
  r4 c''4-. r4 c''4-. | % 18
  r4 c''4-. r4 c''4-. | % 19
  r4 b'4-. r4 b'4-. | % 20
  r4 a'4-.\< r4 a'4-. | % 21
  r4 a'4-. r4 a'4-. | % 22
  r4 a'4-. r4 a'4-. | % 23
  r4 g'4-.\! r4 g'4-. | % 24
  \break
  \mark \default e'2\ff e'2 | % 25
  e'1 | % 26
  e'2 \breathe e'2 | % 27
  e'1 | % 28
  c'4\> c'4 c'2 \breathe | % 29
  d'4 d'4 d'2 | % 30
  d'2^\markup { \italic "rit." } d'2 | % 31
  e'1\!\mp | % 32
 \bar "|." }
 } }
